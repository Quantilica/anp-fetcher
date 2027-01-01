"""Um CSV como tabela, com ou sem linha de cabeçalho.

Parte de :mod:`anp_fetcher.reader`, que reexporta estes nomes.
"""

from __future__ import annotations

import csv
import itertools
import re
from pathlib import Path
from typing import Any

import polars as pl

from anp_fetcher.reader_arquivos import parse_filename
from anp_fetcher.reader_cabecalho import (
    _NORMALIZERS,
    _apply_rename,
    _clean_columns,
    _drop_empty_rows,
    _promote_header,
    _real_header,
)
from anp_fetcher.reader_codificacao import _sniff_separator, _transcode_codec
from anp_fetcher.reader_comum import _NUMBER, _RELEASED, _data_like, _unique
from anp_fetcher.reader_csv import _read_csv_text, _released_markers
from anp_fetcher.reader_datas import _dates_to_rows, _keep_blank_days


def read_csv(path: Path, spec: dict[str, Any]) -> pl.DataFrame:
    """Lê um CSV da ANP e devolve colunas com nomes válidos.

    Nas colunas que não são numéricas nem de data, os marcadores de ausência do leitor
    comum (``-``, ``N/D``, ``NA``...) continuam virando nulo, como sempre; nas colunas
    tipadas eles chegam intactos ao contrato de colunas do lake, que conta os declarados
    como ausência e trata os outros como valor inválido.

    Args:
        path (Path): Caminho do arquivo CSV.
        spec (dict[str, Any]): Especificação de processamento do grupo.

    Returns:
        pl.DataFrame: O DataFrame lido com tipos inferidos.
    """
    token = _RELEASED.set(_released_markers(spec))
    try:
        df = _read_csv_frame(path, spec)
    finally:
        _RELEASED.reset(token)
    df = _null_text_markers(df, spec)
    # Largo por dia: a linha que o ``wide_dates`` já tratou não se descarta aqui.
    df = df if spec.get("wide_dates") else _drop_empty_rows(df)
    normalizer = spec.get("normalizer")
    return _NORMALIZERS[normalizer](df) if normalizer else df


def _null_text_markers(df: pl.DataFrame, spec: dict[str, Any]) -> pl.DataFrame:
    """Anula, nas colunas de texto, os marcadores que a leitura deixou passar.

    Em grupos com colunas tipadas a leitura não anula ``DEFAULT_BR_NA`` (ver
    :func:`_read_na_values`). Nas colunas que não são numéricas nem de data o leitor
    comum o anulava; esta função refaz isso (comparação exata, como o leitor) para a
    saída de texto não mudar. As colunas tipadas ficam como texto, para o contrato de
    colunas do lake contar ou rejeitar cada valor.
    """
    released = sorted(_released_markers(spec))
    typed = {*spec.get("numeric_columns", []), *spec.get("date_columns", {})}
    like = (
        re.compile(spec["numeric_pattern"], re.IGNORECASE)
        if spec.get("numeric_pattern")
        else None
    )
    cols = [
        c
        for c in df.columns
        if c not in typed
        and df[c].dtype == pl.Utf8
        and not (like and like.fullmatch(c))
    ]
    if not released or not cols:
        return df
    return df.with_columns(
        [
            pl.when(pl.col(c).is_in(released)).then(None).otherwise(pl.col(c)).alias(c)
            for c in cols
        ]
    )


def _read_csv_frame(path: Path, spec: dict[str, Any]) -> pl.DataFrame:
    """Lê um CSV da ANP e devolve colunas com nomes válidos (sem anular texto).

    Aceita UTF-8 (com ou sem BOM), latin-1 e, regravados em UTF-8 antes da
    leitura, UTF-16, cp850 e mac_roman; o separador (``;`` ou ``,``) sai da
    consistência das colunas. Preâmbulo no topo é descartado
    (:func:`_promote_header`) e os nomes inválidos passam por
    :func:`_clean_columns`.

    Args:
        path (Path): Caminho do arquivo CSV.
        spec (dict[str, Any]): Especificação de processamento do grupo.

    Returns:
        pl.DataFrame: O DataFrame lido com tipos inferidos.
    """
    columns = spec.get("columns")
    df = _read_csv_text(path, spec, **({"has_header": False} if columns else {}))
    if columns:
        if df.width != len(columns):
            raise ValueError(
                f"CSV sem cabeçalho com {df.width} colunas; os nomes dados são "
                f"{len(columns)}"
            )
        df.columns = _unique(list(columns))
    elif spec.get("header"):
        df = _real_header(df, headerless=False, options=spec["header"])
    elif not spec.get("skip_rows"):
        df = _promote_header(df)
    if spec.get("wide_dates"):
        df = _clean_columns(_keep_blank_days(df))
        return _dates_to_rows(df, spec["wide_dates"], _file_month(path))
    return _apply_rename(_clean_columns(df), spec)


def _file_month(path: Path) -> str | None:
    """O ``AAAA-MM`` do nome do arquivo bruto; ``None`` se o nome não o traz."""
    partition = parse_filename(path)["partition"]
    return partition if partition and re.fullmatch(r"\d{4}-\d{2}", partition) else None


def _first_csv_row(path: Path, spec: dict[str, Any]) -> list[str]:
    """Células da primeira linha de um CSV de 8 bits (UTF-8 com BOM ou latin-1)."""
    separator = _sniff_separator(path, spec.get("separator", ";"))
    for encoding in ("utf-8-sig", "latin-1"):
        try:
            with open(path, encoding=encoding, newline="") as fh:
                return next(csv.reader(fh, delimiter=separator), [])
        except UnicodeDecodeError:
            continue
    return []


def _is_data_row(cells: list[str]) -> bool:
    """Linha de registro, não de cabeçalho: tem números ou datas em boa parte."""
    filled = [c.strip() for c in cells if c.strip()]
    numeric = [c for c in filled if _data_like(c)]
    return len(numeric) >= 2 and len(numeric) >= 0.25 * len(filled)


def csv_lacks_header(path: Path, spec: dict[str, Any]) -> bool:
    """``True`` quando a primeira linha do CSV já é um registro (sem cabeçalho)."""
    if _transcode_codec(path, eight_bit=spec.get("encoding") is None) is not None:
        return False
    return _is_data_row(_first_csv_row(path, spec))


def _numeric_column(values: list[str | None]) -> bool:
    """Coluna em que todo valor preenchido é número (e há algum)."""
    filled = [v.strip() for v in values if v is not None and v.strip()]
    return bool(filled) and all(_NUMBER.fullmatch(v) for v in filled)


_MAX_EXTRA_COLUMNS = 2


def headerless_columns(
    path: Path, reference: Path, spec: dict[str, Any], *, sample: int = 100_000
) -> list[str] | None:
    """Nomes das colunas de um CSV sem cabeçalho, tirados de um CSV irmão.

    Há membros de ZIP em que a ANP publica o arquivo sem a linha de cabeçalho
    (``Liquidos_Vendas_Historico_2007_a_2017``): a primeira linha de dados virava
    o nome das colunas (``2007``, ``1``, ``810101001``...). O irmão com cabeçalho
    (``..._2018_a_2023``, do mesmo dataset) dá os nomes. Quando o irmão tem colunas
    a mais (``Descrição do Produto``), vale o alinhamento que casa na posição o
    tipo (número ou texto) e os valores de cada coluna com os do irmão. Largura
    que não fecha, ordem que não bate (mesma largura) ou alinhamento sem vencedor
    claro é erro.

    Args:
        path (Path): O CSV a conferir.
        reference (Path): O CSV irmão, com cabeçalho.
        spec (dict[str, Any]): Especificação de processamento do grupo.
        sample (int, optional): Linhas do irmão que servem de amostra.

    Returns:
        list[str] | None: Os nomes, ou ``None`` se ``path`` tem cabeçalho (ou se
            ``reference`` não tem).

    Raises:
        ValueError: Se a largura não bate ou o alinhamento é ambíguo.
    """
    first = _first_csv_row(path, spec)
    names = _first_csv_row(reference, spec)
    if not _is_data_row(first) or not names or _is_data_row(names):
        return None
    width, ref_width = len(first), len(names)
    if not 0 <= ref_width - width <= _MAX_EXTRA_COLUMNS:
        raise ValueError(
            f"CSV sem cabeçalho com {width} colunas; o irmão {reference.name} tem "
            f"{ref_width}: nomes não inferíveis"
        )
    head = _read_csv_text(path, spec, has_header=False, n_rows=2000)
    ref = _read_csv_text(reference, spec, n_rows=sample)
    if width == ref_width:
        # mesma largura: os nomes valem se a ordem das colunas do irmão é a deste
        # membro. O tipo de cada coluna tem de bater na posição, e a troca de duas
        # colunas vizinhas não pode casar melhor com os valores (Região/UF)
        identity = tuple(range(width))
        score = _alignment_score(head, ref, identity)
        swapped = [
            _alignment_score(head, ref, (*identity[:i], i + 1, i, *identity[i + 2 :]))
            for i in range(width - 1)
        ]
        if score < 0 or max(swapped, default=-1.0) > score:
            raise ValueError(
                f"CSV sem cabeçalho com {width} colunas, como o irmão "
                f"{reference.name}, mas a ordem das colunas não bate: nomes não "
                "inferíveis"
            )
        return names
    scored = sorted(
        (
            (_alignment_score(head, ref, kept), kept)
            for kept in itertools.combinations(range(ref_width), width)
        ),
        reverse=True,
    )
    best, kept = scored[0]
    if best < 0 or (len(scored) > 1 and scored[1][0] >= best):
        raise ValueError(
            f"CSV sem cabeçalho com {width} colunas; o alinhamento com o irmão "
            f"{reference.name} ({ref_width} colunas) é ambíguo: nomes não inferíveis"
        )
    return [names[i] for i in kept]


def _alignment_score(
    head: pl.DataFrame, ref: pl.DataFrame, kept: tuple[int, ...]
) -> float:
    """Quanto as colunas de ``head`` casam com as colunas ``kept`` de ``ref``.

    ``-1`` quando o tipo (número ou texto) de alguma coluna não bate; senão, a soma,
    nas colunas de texto, da fração dos valores distintos de ``head`` que o irmão
    também tem na coluna.
    """
    score = 0.0
    for i, k in enumerate(kept):
        mine = head.to_series(i).to_list()
        theirs = ref.to_series(k).to_list()
        if _numeric_column(mine) != _numeric_column(theirs):
            return -1.0
        if _numeric_column(mine):
            continue
        values = {v for v in mine if v}
        known = {v for v in theirs if v}
        if values:
            score += len(values & known) / len(values)
    return score
