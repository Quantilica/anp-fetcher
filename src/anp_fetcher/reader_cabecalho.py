"""Achar e limpar o cabeçalho de uma tabela.

Parte de :mod:`anp_fetcher.reader`, que reexporta estes nomes.
"""

from __future__ import annotations

import logging
import re
from collections.abc import Callable
from typing import Any

import polars as pl
from quantilica.analytics.lake_comum import (
    corrigir_nome_invalido,
    sanear_nomes_de_colunas,
)

from anp_fetcher.depositarias import normalize_depositarias
from anp_fetcher.reader_comum import (
    _NUMBER,
    _RELEASED,
    _blank,
    _blank_name,
    _cell,
    _data_like,
    _levels_names,
    _note,
    _unique,
)
from anp_fetcher.reader_paineis import _stacked_tables

# ``[SIGLA DA INSTALAÇÃO]``: colchetes em volta do nome inteiro (e sem outros dentro)
_BRACKETED = re.compile(r"\[([^\[\]]*[^\[\]\s][^\[\]]*)\]")


def _promote_header(df: pl.DataFrame) -> pl.DataFrame:
    """Usa como cabeçalho a primeira linha de nomes quando o topo é preâmbulo.

    Alguns CSV começam por título e linhas em branco (``multas``: "ANP - Agência
    Nacional..." e "RELAÇÃO DE MULTAS ..." antes do cabeçalho) ou por uma linha
    de grupos mesclados (``acervo-dados-tecnicos``). O leitor tomava essa
    primeira linha como nomes de colunas. Só age quando:

    - menos da metade dos nomes lidos tem conteúdo (a linha é preâmbulo);
    - toda linha entre ela e a candidata também é esparsa (menos da metade
      preenchida), para nunca pular dado;
    - a candidata tem ao menos 80% das células preenchidas e nenhuma numérica
      (um cabeçalho de dados reais, como ``A;;;`` seguido de ``1;x;y;z``, fica).
    """
    width = df.width
    if width < 2 or not all(t == pl.String for t in df.schema.values()):
        return df
    if sum(1 for c in df.columns if not _blank_name(c)) >= width * 0.5:
        return df
    for i, row in enumerate(df.head(30).rows()):
        filled = sum(1 for v in row if not _blank(v))
        if filled < width * 0.5:
            continue  # mais preâmbulo
        if filled < width * 0.8 or any(
            not _blank(v) and _NUMBER.fullmatch(str(v).strip()) for v in row
        ):
            return df
        # vazio vira marcador único: o DataFrame não aceita nomes repetidos
        header = [f"__blank_{j}" if _blank(v) else str(v) for j, v in enumerate(row)]
        body = df.slice(i + 1)
        body.columns = _unique(header)
        return body
    return df


_HEADER_SCAN = 15  # linhas do topo em que se procura o cabeçalho
_MAX_SUBHEADERS = 3
_MIN_REPETIDAS = 3  # células iguais ao cabeçalho para a linha ser uma repetição
_FRACAO_REPETIDA = 0.6  # e a fração das células preenchidas que elas são
_MIN_FALLBACK_WIDTH = 8  # folhas estreitas (formulários de preço) só pelo âncora


def _locate_header(rows: list[list[str]], width: int, anchor: str | None) -> int | None:
    """Índice da linha de cabeçalho nas primeiras linhas, ou ``None``.

    Com ``anchor`` (regex), é a primeira linha cuja primeira célula preenchida casa.
    Sem âncora (ou sem achar uma, em folha larga), é a primeira com 40% ou mais
    das células preenchidas (célula mesclada deixa o resto vazio) e só texto: o
    título e a data acima têm uma ou duas.
    """
    top = rows[:_HEADER_SCAN]
    if anchor:
        pattern = re.compile(anchor, re.IGNORECASE)
        for i, row in enumerate(top):
            cells = [c for c in row if c]
            if cells and pattern.search(cells[0]):
                return i
    if width < _MIN_FALLBACK_WIDTH and anchor:
        return None
    for i, row in enumerate(top):
        cells = [c for c in row if c]
        if len(cells) >= max(4, 0.4 * width) and not any(_data_like(c) for c in cells):
            return i
    return None


def _real_header(
    df: pl.DataFrame,
    *,
    headerless: bool,
    options: dict[str, Any],
    numbers: Callable[[], pl.DataFrame | None] | None = None,
) -> pl.DataFrame:
    """Põe o cabeçalho de verdade nos nomes e tira o resto do topo.

    Planilhas da ANP começam por título e data (``ANP - Agência...``,
    ``Data: 15/03/2019``), têm o cabeçalho em até três níveis (célula mesclada) e às
    vezes repetem o cabeçalho no meio dos dados. Aqui o cabeçalho é a primeira linha
    de texto com boa parte das células preenchidas (:func:`_locate_header`); as linhas
    de só texto logo abaixo, com menos de 60% preenchidas, são os níveis seguintes
    (``options["levels"]``); linhas em branco entre eles somem; e as linhas de dados
    que repetem um nível do cabeçalho são descartadas. Sem cabeçalho achado, o
    DataFrame passa como veio.

    Args:
        df (pl.DataFrame): O que o leitor devolveu, tudo texto.
        headerless (bool): ``True`` quando a primeira linha ainda é dado (planilha
            lida sem cabeçalho); ``False`` quando já virou nome de coluna (CSV).
        options (dict[str, Any]): ``anchor`` (regex da primeira célula do
            cabeçalho), ``levels`` (aceita níveis abaixo do cabeçalho: ``True`` até
            três, ou o número máximo), ``drop_blank`` (descarta linhas sem nenhuma
            célula preenchida) e ``tables``
            (regex do cabeçalho de planilha de painel, com várias tabelas
            empilhadas: :func:`_stacked_tables`), com ``origin`` (nome da planilha).
        numbers (Callable | None): Lê a mesma planilha com tipos (só se há tabela de
            painel), para os valores sem o arredondamento do texto.
    """
    width = df.width
    if width < 2 or not all(t == pl.String for t in df.schema.values()):
        return df
    if headerless and options.get("tables"):
        stacked = _stacked_tables(
            df, options["tables"], numbers=numbers, origin=options.get("origin")
        )
        if stacked is not None:
            return stacked
    names = [] if headerless else [None if _blank_name(c) else c for c in df.columns]
    rows = ([] if headerless else [[_cell(v) for v in names]]) + [
        [_cell(v) for v in row] for row in df.head(_HEADER_SCAN).rows()
    ]
    header = _locate_header(rows, width, options.get("anchor"))
    if header is None:
        return df
    consumed = header + 1
    levels = [rows[header]]
    sublevels = options.get("levels")
    if sublevels:
        # ``True``: até ``_MAX_SUBHEADERS`` níveis; um número: no máximo esse tanto
        limit = _MAX_SUBHEADERS if sublevels is True else int(sublevels)
        while consumed < len(rows) and len(levels) <= limit:
            cells = [c for c in rows[consumed] if c]
            if not cells:
                consumed += 1  # linha em branco dentro do cabeçalho
                continue
            if len(cells) <= 0.6 * width and not any(_data_like(c) for c in cells):
                levels.append(rows[consumed])
                consumed += 1
                continue
            break
    final = [n if n else f"__blank_{j}" for j, n in enumerate(_levels_names(levels))]
    offset = consumed - (0 if headerless else 1)
    body = df.slice(offset)
    body.columns = _unique(final)
    # descarta as linhas que repetem um nível do cabeçalho
    repeats = [[c.casefold() for c in lv] for lv in levels]

    def is_repeat(row: tuple[Any, ...]) -> bool:
        cells = [_cell(v).casefold() for v in row]
        used = [c for c in cells if c]
        if not used:
            return False
        if any(all(not c or c == lv[j] for j, c in enumerate(cells)) for lv in repeats):
            return True
        # cabeçalho plano com outros rótulos no meio dos níveis (a produção por poço de
        # 2020-06 repete a linha de 2019, ``Site_Mar_Jun_Campo``, ``Operadora``):
        # quase todas as células são o rótulo de algum nível naquela posição
        achados = sum(
            1 for j, c in enumerate(cells) if c and any(c == lv[j] for lv in repeats)
        )
        return achados >= _MIN_REPETIDAS and achados >= _FRACAO_REPETIDA * len(used)

    drop_blank = bool(options.get("drop_blank"))
    keep = [
        not (drop_blank and all(_blank(v) for v in row)) and not is_repeat(row)
        for row in body.rows()
    ]
    return body.filter(pl.Series(keep)) if not all(keep) else body


#: Dois ou mais espaços (ou outro branco) seguidos no meio de um nome de coluna.
_SPACE_RUN = re.compile(r"\s{2,}")


def _padronizar_nome(name: str) -> str:
    """A regra de nome da ANP: válido, sem colchetes em volta e sem espaços a mais."""
    name = corrigir_nome_invalido(name).strip()
    wrapped = _BRACKETED.fullmatch(name)
    if wrapped:
        name = wrapped.group(1).strip()
    return _SPACE_RUN.sub(" ", name)


def _clean_columns(df: pl.DataFrame) -> pl.DataFrame:
    """Corrige os nomes de coluna inválidos e padroniza os espaços do nome.

    - Espaços e tabulações no começo e no fim do nome saem (``" Ano"`` vira
      ``"Ano"``) e os repetidos no meio viram um só (``"Valor  da Multa"`` vira
      ``"Valor da Multa"``): a fonte os deixa em colunas de umas safras e não de
      outras, e a mesma coluna não pode ter dois nomes no lake.
    - Controle e quebra de linha (``"PCS GP\\n(kJ/m³)"``) viram um espaço.
    - Nome vazio (delimitador sobrando no fim do cabeçalho, célula mesclada): a
      coluna é descartada quando não tem nenhum valor; com valores, ganha o
      nome estável ``coluna_<posição>`` (posição 1-based no arquivo).
    - Nome com mais de 128 caracteres é cortado; repetido ganha ``_2``, ``_3``. Isso
      vale também para o que a padronização dos espaços torna igual (``"Vencimento "``
      ao lado de ``"Vencimento"``, ou ``"Valor  da Multa"`` ao lado de
      ``"Valor da Multa"``, no mesmo arquivo): a primeira coluna fica com o nome e a
      seguinte ganha ``_2``. Em arquivos diferentes não há o que fundir: cada
      Parquet leva o nome já padronizado, e a leitura do dataset junta pelo nome as
      safras que escreviam a mesma coluna com espaços diferentes.
    - Colchetes em volta do nome inteiro (``[SIGLA DA INSTALAÇÃO]``) saem; colchete
      no meio do nome (``Vazão [m³]``) fica.

    Nomes como ``__UNNAMED__N`` não mudam.
    """
    return sanear_nomes_de_colunas(
        df, _padronizar_nome, sem_nome=_blank_name, ausentes=_RELEASED.get()
    )


#: Normalizadores de esquema do CSV, por nome (``spec["normalizer"]``).
_NORMALIZERS: dict[str, Callable[[pl.DataFrame], pl.DataFrame]] = {
    "depositarias": normalize_depositarias
}


def _drop_empty_rows(df: pl.DataFrame) -> pl.DataFrame:
    """Descarta as linhas sem nenhum valor (célula nula ou só com espaços).

    A fonte exporta linhas só de separadores (``;;;;``), de rodapé e de espaçamento
    entre blocos; viravam registros nulos no lake. Quantas saíram vai para o aviso
    da conversão (:func:`_note`). Frame sem colunas ou sem linhas passa como está.
    """
    if df.width == 0 or df.height == 0:
        return df
    filled = [
        (
            pl.col(c).str.strip_chars().replace("", None).is_not_null()
            if df.schema[c] == pl.String
            else pl.col(c).is_not_null()
        )
        for c in df.columns
    ]
    keep = df.select(pl.any_horizontal(filled)).to_series()
    dropped = df.height - int(keep.sum())
    if not dropped:
        return df
    _note(
        f"{dropped} de {df.height} linhas totalmente vazias descartadas",
        logging.INFO,
    )
    return df.filter(keep)


def _apply_rename(frame: pl.DataFrame, spec: dict[str, Any]) -> pl.DataFrame:
    """Dá os nomes canônicos de ``spec["rename"]`` (nome -> regex dos nomes da fonte).

    Vale para o CSV e para a planilha: a fonte escreve a mesma coluna de formas
    diferentes (``Município``/``Municípios``), e o nome do lake é um só.
    """
    renames = {}
    for canonical, pattern in spec.get("rename", {}).items():
        for col in frame.columns:
            if re.fullmatch(pattern, col.strip(), re.IGNORECASE):
                renames[col] = canonical
    return frame.rename(renames) if renames else frame
