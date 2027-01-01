"""Leitura das planilhas Excel.

Parte de :mod:`anp_fetcher.reader`, que reexporta estes nomes.
"""

from __future__ import annotations

import re
import shutil
import tempfile
from collections.abc import Callable
from pathlib import Path
from typing import Any

import fastexcel
import polars as pl

from anp_fetcher.reader_arquivos import parse_filename, scratch_dir
from anp_fetcher.reader_cabecalho import (
    _HEADER_SCAN,
    _apply_rename,
    _clean_columns,
    _drop_empty_rows,
    _real_header,
)
from anp_fetcher.reader_comum import _cell, logger


def _excel_path(path: Path, tmp_dir: Path) -> Path:
    """O caminho a ler como planilha, com a extensão que bate com o conteúdo.

    A ANP publica xlsx com extensão ``.xls``; o leitor escolhe o formato pela
    extensão e recusa o arquivo ("Invalid OLE").
    """
    with open(path, "rb") as fh:
        is_zip = fh.read(4) == b"PK\x03\x04"
    want = ".xlsx" if is_zip else ".xls"
    if path.suffix.lower() == want:
        return path
    fixed = tmp_dir / (path.stem + want)
    shutil.copyfile(path, fixed)
    return fixed


def _with_preamble(
    frame: pl.DataFrame, raw: pl.DataFrame, path: Path, spec: dict[str, Any]
) -> pl.DataFrame:
    """Nomes canônicos e colunas literais de uma planilha municipal.

    As planilhas municipais abrem com o título (``VENDAS DE ASFALTO POR ESTADO E
    MUNICÍPIO``) e a unidade (``UNIDADE DE MEDIDA: QUILO``), e o nome das colunas
    muda de ano para ano (``Município``/``Municípios``, ``Vendas``/``Total``/
    ``TOTAL GERAL``). ``spec["rename"]`` mapeia o nome canônico para a regex dos
    nomes da fonte.

    ``spec["preamble"]`` mapeia o nome da coluna literal para uma regex cujo 1º
    grupo é o valor, aplicada às primeiras linhas do topo; o valor sai como vem. Com
    ``spec["preamble_from_name"]`` (coluna -> regex no ``base_id`` do arquivo), a
    coluna é o grupo da regex no nome do arquivo (``produto``: o slug estável) e o
    texto do preâmbulo vai para ``<coluna>_fonte``. Dado que não consta do
    preâmbulo (ou do nome) fica nulo, com aviso.
    """
    frame = _apply_rename(frame, spec)
    top = [c for row in raw.head(_HEADER_SCAN).rows() for v in row if (c := _cell(v))]
    from_name = spec.get("preamble_from_name", {})
    base_id = parse_filename(path)["base_id"]
    columns = []
    for name, pattern in spec["preamble"].items():
        match = next((m for t in top if (m := re.search(pattern, t, re.I))), None)
        value = match.group(1).strip() if match else None
        if value is None:
            logger.warning("%s: %s não consta do preâmbulo", path.name, name)
        if name in from_name:
            named = re.search(from_name[name], base_id)
            if named is None:
                logger.warning("%s: %s não consta do nome do arquivo", path.name, name)
            columns.append(
                pl.lit(named.group(1) if named else None, dtype=pl.String).alias(name)
            )
            name = f"{name}_fonte"
        columns.append(pl.lit(value, dtype=pl.String).alias(name))
    return frame.with_columns(columns)


def read_excel(
    path: Path, spec: dict[str, Any]
) -> pl.DataFrame | dict[str, pl.DataFrame]:
    """Lê uma planilha XLS/XLSX.

    Args:
        path (Path): Caminho do arquivo de planilha.
        spec (dict[str, Any]): Especificação de processamento. ``sheet=None``
            lê a primeira aba; ``sheet=0`` lê todas as abas (dict); ``sheet=N``
            lê a N-ésima aba.

    Returns:
        pl.DataFrame | dict[str, pl.DataFrame]: DataFrame único ou dict de
            DataFrames por nome de aba.
    """
    sheet = spec.get("sheet")
    header = spec.get("header")
    # Com cabeçalho de verdade a achar, a planilha vem sem cabeçalho e tudo texto.
    extra: dict[str, Any] = {"has_header": False, "infer_schema_length": 0}
    kwargs = extra if header else {}

    def tidy(frame: pl.DataFrame, source: Path, index: int) -> pl.DataFrame:
        if header:
            raw = frame
            options = header
            numbers: Callable[[], pl.DataFrame | None] | None = None
            if header.get("tables"):
                options = {**header, "origin": parse_filename(path)["base_id"]}

                def read_typed_sheet() -> pl.DataFrame | None:
                    return _typed_sheet(source, index)

                numbers = read_typed_sheet

            frame = _real_header(
                frame, headerless=True, options=options, numbers=numbers
            )
            # antes das colunas literais do preâmbulo: elas não são dado da linha
            frame = _drop_empty_rows(frame)
            if spec.get("preamble") and "tabela" not in frame.columns:
                frame = _with_preamble(frame, raw, path, spec)
            return _clean_columns(frame)
        return _drop_empty_rows(_clean_columns(frame))

    with tempfile.TemporaryDirectory(
        dir=scratch_dir(), ignore_cleanup_errors=True
    ) as tmp:
        source = _excel_path(path, Path(tmp))
        if sheet == "all":
            frames = pl.read_excel(source, sheet_id=0, **kwargs)
            assert isinstance(frames, dict), "sheet_id=0 deve retornar dict"
            return {
                name: tidy(f, source, i) for i, (name, f) in enumerate(frames.items())
            }
        if sheet is None:
            return tidy(pl.read_excel(source, sheet_id=None, **kwargs), source, 0)
        return tidy(pl.read_excel(source, sheet_id=sheet, **kwargs), source, sheet - 1)


def _typed_sheet(source: Path, index: int) -> pl.DataFrame | None:
    """A aba lida com tipos (célula numérica = ``Float64``), alinhada à lida como texto.

    O leitor de texto arredonda os números a nove casas (``-37.605363514`` para
    ``-37.605363514406264``). Aqui cada célula numérica vem inteira e a que não é
    número vem nula; as linhas e colunas vazias saem como no leitor de texto, para
    as duas leituras terem as mesmas células nas mesmas posições.
    """
    try:
        reader = fastexcel.read_excel(str(source))
        text = reader.load_sheet(index, header_row=None, dtypes="string").to_polars()
        typed = reader.load_sheet(
            index, header_row=None, dtypes="float", dtype_coercion="coerce"
        ).to_polars()
    except Exception as exc:  # sem a leitura tipada, vale o texto
        logger.debug("leitura tipada de %s falhou: %s", source.name, exc)
        return None
    if text.shape != typed.shape:
        return None
    rows = text.select(pl.any_horizontal(pl.all().is_not_null())).to_series()
    cols = [c for c in text.columns if text[c].null_count() < text.height]
    return typed.filter(rows).select(cols)
