"""Colunas de data no cabeçalho (formato largo) viram linhas.

Parte de :mod:`anp_fetcher.reader`, que reexporta estes nomes.
"""

from __future__ import annotations

import logging
import re
from calendar import monthrange
from datetime import date, timedelta
from typing import Any

import polars as pl

from anp_fetcher.reader_comum import (
    _NULL_TOKENS,
    _TRAILING_UNIT,
    _blank_name,
    _note,
    _plain,
)

_DATE_HEADER = re.compile(r"^\s*(\d{1,2})/(\d{1,2})/(\d{4})\s*$")
# data repetida no cabeçalho: o leitor renomeia a 2ª (``_duplicated_0``, ``_2``)
_DATE_COPY = re.compile(r"^\s*\d{1,2}/\d{1,2}/\d{4}(_duplicated_\d+|_\d+)$")
_UNNAMED_HEADER = re.compile(r"^coluna_\d+$")
# uma nota de rodapé colada numa palavra minúscula (``Contado5``); ``CO2`` fica
_FOOTNOTE_DIGIT = re.compile(r"(?<=[a-zà-öø-ÿ])\d$")
# O Excel que gerou a planilha deixou o erro como texto: vale como célula sem valor.
_WIDE_NULLS = _NULL_TOKENS | {"#n/d", "#n/a", "#valor!", "#div/0!"}
_EXP = r"([eE][-+]?\d+)?"
# formatos de número aceitos (sem espaços): 1113,52 | 13.927,30 | 209.97 | 1.234.567
_DECIMAL_COMMA = rf"^[-+]?\d+(,\d+)?{_EXP}$"
_THOUSANDS_COMMA = rf"^[-+]?\d{{1,3}}(\.\d{{3}})+,\d+{_EXP}$"
_DECIMAL_DOT = rf"^[-+]?\d+\.\d+{_EXP}$"
_AMBIGUOUS_DOT = rf"^[-+]?[1-9]\d{{0,2}}\.\d{{3}}{_EXP}$"  # 1.234: milhar ou decimal?
_THOUSANDS_DOT = rf"^[-+]?\d{{1,3}}(\.\d{{3}}){{2,}}{_EXP}$"


def _slug(text: str) -> str:
    """Texto em kebab-case ASCII (``Gás Não`` -> ``gas-nao``)."""
    return re.sub(r"[^0-9a-z]+", "-", _plain(text)).strip("-")


def _id_key(name: str) -> str:
    """Chave de um nome de coluna entre safras: sem acento, caixa nem ``do``/``de``."""
    return re.sub(r"\bdo\b", "de", _plain(name))


def _split_variable(text: str) -> tuple[str, str | None]:
    """``(variável estável, unidade)`` de ``Gás Não Contado5 (mil m³)``.

    A unidade é o parêntese final (sem os espaços de dentro; ``None`` sem ele). A
    variável sai em kebab-case ASCII, sem a nota de rodapé colada numa palavra
    minúscula (``Contado5``; ``CO2`` fica), então ``Desequilibrio``/
    ``Desequilíbrio`` e ``Petrobras(%)``/``Petrobras (%)`` são a mesma variável; o
    texto original fica em ``variavel_fonte``.
    """
    unit = None
    match = _TRAILING_UNIT.search(text)
    if match:
        unit = match.group(1).strip() or None
        text = text[: match.start()]
    return _slug(_FOOTNOTE_DIGIT.sub("", text.strip())), unit


def _to_float(raw: pl.Series, label: str) -> pl.Series:
    """Coluna de texto em ``Float64``; vazio e ``-``/``#N/D`` viram nulo.

    Aceita vírgula decimal (``1113,52``), sinal separado do número (``- 153,85``),
    espaços, milhar com vírgula (``13.927,30``), ponto decimal sem vírgula
    (``209.97``, ``0.123``), dois ou mais pontos sem vírgula como milhar
    (``1.234.567``) e notação científica (``5,78439E-13``). ``1.234`` (um ponto e
    três casas, sem vírgula) é ambíguo, e ``1,234.56``, ``inf`` e texto são erro.

    Raises:
        ValueError: Se alguma célula com conteúdo não for número nem "sem valor".
    """
    frame = pl.DataFrame({"raw": raw}).with_columns(
        pl.col("raw").str.replace_all(r"\s+", "").alias("text")
    )
    text = pl.col("text")
    empty = (
        text.is_null()
        | (text == "")
        | text.str.to_lowercase().is_in(sorted(_WIDE_NULLS))
    )
    comma = text.str.contains(_THOUSANDS_COMMA) | text.str.contains(_DECIMAL_COMMA)
    dotted = text.str.contains(_DECIMAL_DOT) & ~text.str.contains(_AMBIGUOUS_DOT)
    millions = text.str.contains(_THOUSANDS_DOT)
    thousands = text.str.contains(_THOUSANDS_COMMA) | millions
    ok = comma | dotted | millions
    parsed = frame.select(
        empty.alias("empty"),
        ok.fill_null(False).alias("ok"),
        pl.when(thousands)
        .then(text.str.replace_all(r"\.", ""))
        .otherwise(text)
        .str.replace(",", ".")
        .cast(pl.Float64, strict=False)
        .alias("value"),
    )
    bad = ~parsed["empty"] & ~parsed["ok"]
    if bad.any():
        examples = raw.filter(bad).unique().head(5).to_list()
        raise ValueError(
            f"{label}: {int(bad.sum())} valor(es) não convertido(s) ou ambíguo(s), "
            f"ex.: {examples}"
        )
    return (
        parsed.select(
            pl.when(pl.col("empty") | ~pl.col("ok")).then(None).otherwise("value")
        )
        .to_series()
        .alias(raw.name)
    )


def _iso(header: str) -> str | None:
    """A data ISO de um cabeçalho ``dd/mm/aaaa``; ``None`` se não é uma data."""
    match = _DATE_HEADER.match(header)
    if not match:
        return None
    day, month, year = (int(g) for g in match.groups())
    try:
        return date(year, month, day).isoformat()
    except ValueError:
        return None


def _days_between(first: date, last: date) -> list[date]:
    """Os dias estritamente entre duas datas."""
    return [first + timedelta(days=n) for n in range(1, (last - first).days)]


def _has_values(series: pl.Series) -> bool:
    return series.cast(pl.String).str.strip_chars().replace(
        "", None
    ).null_count() < len(series)


def _date_columns(
    df: pl.DataFrame, month: str | None
) -> tuple[dict[str, str], list[str]]:
    """Colunas de data da tabela larga: ``({nome na fonte: data ISO}, descartadas)``.

    Uma coluna sem nome (``coluna_<n>``, ver :func:`_clean_columns`) só ganha data
    quando o trecho de colunas sem nome cobre **exatamente** o buraco até a próxima
    data do cabeçalho, ou até o fim do mês quando vem depois da última (o
    cabeçalho de ``02/03/2025`` em branco numa revisão antiga de ``2025-03``). Uma
    coluna sem nome depois do último dia do mês (a 31ª num mês de 30 dias, em
    ``2026-04``) é resíduo de planilha e é descartada. Qualquer outro caso, data
    de outro mês, repetida ou fora de ordem, é erro.

    Raises:
        ValueError: Cabeçalho de data que não fecha com o mês.
    """
    named = {}
    for col in df.columns:
        if _DATE_COPY.match(col):
            raise ValueError(f"data repetida no cabeçalho: {col!r}")
        if iso := _iso(col):
            named[col] = iso
    if not named:
        raise ValueError("nenhuma coluna de data no cabeçalho")
    if len(set(named.values())) != len(named):
        raise ValueError("data repetida no cabeçalho")
    months = {iso[:7] for iso in named.values()}
    if month is not None and months != {month}:
        raise ValueError(f"datas do cabeçalho fora do mês {month}: {sorted(months)}")
    if len(months) != 1:
        raise ValueError(f"datas de mais de um mês no cabeçalho: {sorted(months)}")

    dates: dict[str, str] = {}
    dropped: list[str] = []
    previous: date | None = None
    pending: list[str] = []

    def fill(missing: list[date], cols: list[str], where: str) -> None:
        if len(missing) != len(cols):
            raise ValueError(
                f"{len(cols)} coluna(s) sem nome {where}, mas faltam "
                f"{len(missing)} dia(s) ({[d.isoformat() for d in missing]})"
            )
        for col, day in zip(cols, missing, strict=True):
            dates[col] = day.isoformat()

    for col in df.columns:
        if col in named:
            current = date.fromisoformat(named[col])
            if previous is not None and current <= previous:
                raise ValueError(f"datas fora de ordem no cabeçalho: {col!r}")
            if pending and previous is not None:
                fill(_days_between(previous, current), pending, f"antes de {col}")
                pending = []
            dates[col] = named[col]
            previous = current
        elif _UNNAMED_HEADER.match(col):
            if previous is None:
                raise ValueError(f"coluna sem nome ({col}) antes da primeira data")
            pending.append(col)
    if pending and previous is not None:
        last_day = monthrange(previous.year, previous.month)[1]
        following = [
            previous + timedelta(days=n) for n in range(1, last_day - previous.day + 1)
        ]
        if following:
            fill(following, pending, "no fim do mês")
        else:
            dropped = pending
    return dates, dropped


def _keep_blank_days(df: pl.DataFrame) -> pl.DataFrame:
    """Dá ``coluna_<posição>`` às colunas de nome vazio que vêm depois das de id.

    Sem isso o :func:`_clean_columns` descartaria uma coluna de dia com o cabeçalho
    em branco e toda vazia, e o dia sumiria da tabela longa. As anteriores ao
    último nome que não é data (as de identificação) seguem a regra de sempre.
    """
    last_named = max(
        (i for i, c in enumerate(df.columns) if not _blank_name(c) and _iso(c) is None),
        default=-1,
    )
    renames = {
        c: f"coluna_{i + 1}"
        for i, c in enumerate(df.columns)
        if i > last_named and _blank_name(c)
    }
    return df.rename(renames) if renames else df


def _dates_to_rows(
    df: pl.DataFrame, options: dict[str, Any], month: str | None = None
) -> pl.DataFrame:
    """Tabela larga (uma coluna por dia) em tabela longa, com esquema estável.

    ``options["ids"]`` lista os nomes canônicos das colunas de identificação, que a
    fonte escreve de forma diferente de uma safra para outra (``Nome da variável``/
    ``Nome da Variável``, ``Instalação do Gasoduto``/``de Gasoduto``); o casamento
    ignora acento, caixa e ``do``/``de``. ``options["variable"]`` é a coluna do nome
    da variável, que vira ``variavel`` (estável), ``unidade`` (o parêntese final; sem
    ele, a de ``options["units"]``, variável -> unidade) e ``variavel_fonte`` (o texto
    como vem). As colunas de data viram ``data`` (Date)
    e ``valor`` (Float64); célula vazia, ``-`` ou ``#N/D`` fica como ``valor``
    nulo, a linha não some. Veja :func:`_date_columns` para a coluna sem nome.

    Raises:
        ValueError: Coluna desconhecida ou ausente, cabeçalho de data que não fecha
            com o mês (``month``, ``AAAA-MM``) ou valor que não converte.
    """
    canonical = {_id_key(name): name for name in options["ids"]}
    variable_key = _id_key(options["variable"])
    dates, dropped = _date_columns(df, month)
    for col in dropped:
        if _has_values(df[col]):
            _note(f"coluna {col} sem nome depois do último dia do mês: descartada")
    renames: dict[str, str] = {}
    source_variable = None
    unknown: list[str] = []
    for col in df.columns:
        if col in dates or col in dropped:
            continue
        key = _id_key(col)
        if key == variable_key:
            source_variable = col
        elif key in canonical:
            renames[col] = canonical[key]
        else:
            unknown.append(col)
    missing = [n for n in options["ids"] if n not in renames.values()]
    if source_variable is None:
        missing.append(options["variable"])
    if unknown or missing:
        raise ValueError(
            f"cabeçalho fora do esperado: colunas desconhecidas {unknown}, "
            f"colunas ausentes {missing}"
        )
    # O ``raise`` acima cobre ``source_variable is None`` (entra em ``missing``).
    assert source_variable is not None

    wide = df.select([*renames, source_variable, *dates]).rename(renames)
    texts = [t.strip() for t in wide[source_variable].drop_nulls().unique().to_list()]
    parts = {t: _split_variable(t) for t in texts}
    # rótulo sem parêntese (a safra de 2021 escreve ``Alocação``, as seguintes
    # ``Alocação (%)``): a unidade vem do mapa das safras com parêntese
    known = options.get("units", {})
    filled = sorted(v for v, u in parts.values() if u is None and v in known)
    if filled:
        parts = {t: (v, u or known.get(v)) for t, (v, u) in parts.items()}
        _note(
            f"unidade preenchida pelas safras seguintes: {', '.join(filled)}",
            logging.INFO,
        )
    stripped = pl.col(source_variable).str.strip_chars()
    wide = wide.with_columns(
        stripped.replace_strict(
            {t: v for t, (v, _) in parts.items()}, default=None, return_dtype=pl.String
        ).alias("variavel"),
        stripped.replace_strict(
            {t: u for t, (_, u) in parts.items()}, default=None, return_dtype=pl.String
        ).alias("unidade"),
        stripped.alias("variavel_fonte"),
    ).drop(source_variable)
    # os números saem do texto na tabela larga, uma coluna por vez (a tabela longa
    # só leva Float64, não o texto de 31 colunas)
    for col, iso in dates.items():
        wide = wide.with_columns(_to_float(wide[col], f"valor de {iso}").alias(col))
    wide = wide.rename(dates)
    index = [*options["ids"], "variavel", "unidade", "variavel_fonte"]
    return (
        wide.select([*index, *dates.values()])
        .unpivot(
            index=index,
            on=list(dates.values()),
            variable_name="data",
            value_name="valor",
        )
        .with_columns(pl.col("data").str.strptime(pl.Date, "%Y-%m-%d"))
    )
