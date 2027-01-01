"""Extração e leitura tipada de arquivos brutos da ANP.

Camada de leitura dos dados coletados para Polars. Lê CSV (latin-1/utf-8, separador
``;``, decimal vírgula), XLS/XLSX (via ``pl.read_excel`` + fastexcel) e arquivos
ZIP/7z, sempre como texto nas colunas tipadas: o tipo vem do contrato de colunas do
lake (``anp_fetcher.lake``). Também lê a proveniência do sidecar ``DownloadManifest``.

Este módulo é a fachada: guarda :func:`read_file`, o JSON e a proveniência e
reexporta o que mora nos módulos ``reader_*``, divididos por assunto. Trocar um nome
aqui não muda o que aqueles módulos enxergam; troque onde ele é usado.
"""

from __future__ import annotations

import codecs  # noqa: F401
import csv  # noqa: F401
import difflib  # noqa: F401
import io  # noqa: F401
import itertools  # noqa: F401
import logging  # noqa: F401
import os  # noqa: F401
import re  # noqa: F401
import shutil
import tempfile
import unicodedata  # noqa: F401
import zipfile
from calendar import monthrange  # noqa: F401
from collections.abc import Callable, Iterator  # noqa: F401
from contextlib import ExitStack, contextmanager  # noqa: F401
from contextvars import ContextVar  # noqa: F401
from datetime import date, timedelta  # noqa: F401
from pathlib import Path
from typing import Any

try:
    import fastexcel  # noqa: F401
    import polars as pl
    from quantilica.analytics.lake_comum import (
        corrigir_nome_invalido,  # noqa: F401
        sanear_nomes_de_colunas,  # noqa: F401
    )
    from quantilica.analytics.reader import (
        DEFAULT_BR_NA,  # noqa: F401
        read_brazilian_csv,  # noqa: F401
    )
    from quantilica.analytics.writer import manifest_to_metadata
except ImportError as exc:
    raise ImportError(
        "anp_fetcher.reader requer o extra 'analysis': "
        "uv add 'anp-fetcher[analysis]' "
        "--index https://index.quantilica.com/simple/"
    ) from exc
from quantilica.core.exceptions import StorageError  # noqa: F401
from quantilica.core.files import decompress_archive, extracted_archive  # noqa: F401
from quantilica.core.manifests import DownloadManifest, read_manifest_sidecar

from anp_fetcher.depositarias import normalize_depositarias  # noqa: F401
from anp_fetcher.ragged import repair_ragged_csv  # noqa: F401
from anp_fetcher.reader_arquivos import (
    _DECOMPRESSIBLE,  # noqa: F401
    _FILENAME_RE,  # noqa: F401
    _MEMBER_SUFFIXES,  # noqa: F401
    _is_junk_member,  # noqa: F401
    decompress,
    extract_zip_member,  # noqa: F401
    extracted_data,  # noqa: F401
    parse_filename,  # noqa: F401
    scratch_dir,
    zip_data_members,  # noqa: F401
)
from anp_fetcher.reader_cabecalho import (
    _BRACKETED,  # noqa: F401
    _FRACAO_REPETIDA,  # noqa: F401
    _HEADER_SCAN,  # noqa: F401
    _MAX_SUBHEADERS,  # noqa: F401
    _MIN_FALLBACK_WIDTH,  # noqa: F401
    _MIN_REPETIDAS,  # noqa: F401
    _NORMALIZERS,  # noqa: F401
    _SPACE_RUN,  # noqa: F401
    _apply_rename,  # noqa: F401
    _clean_columns,
    _drop_empty_rows,  # noqa: F401
    _locate_header,  # noqa: F401
    _padronizar_nome,  # noqa: F401
    _promote_header,  # noqa: F401
    _real_header,  # noqa: F401
)
from anp_fetcher.reader_codificacao import (
    _EIGHT_BIT,  # noqa: F401
    _MIN_LETRAS,  # noqa: F401
    _PT_LETTERS,  # noqa: F401
    _eight_bit_codec,  # noqa: F401
    _field_counts,  # noqa: F401
    _is_utf8,  # noqa: F401
    _sniff_separator,  # noqa: F401
    _transcode_codec,  # noqa: F401
    _transcode_to_utf8,  # noqa: F401
)
from anp_fetcher.reader_comum import (
    _BLANK_NAME,  # noqa: F401
    _DATE_LIKE,  # noqa: F401
    _NOTES,  # noqa: F401
    _NULL_TOKENS,  # noqa: F401
    _NUMBER,  # noqa: F401
    _RELEASED,  # noqa: F401
    _TRAILING_UNIT,  # noqa: F401
    _blank,  # noqa: F401
    _blank_name,  # noqa: F401
    _cell,  # noqa: F401
    _data_like,  # noqa: F401
    _join_levels,  # noqa: F401
    _levels_names,  # noqa: F401
    _note,  # noqa: F401
    _plain,  # noqa: F401
    _unique,  # noqa: F401
    collect_notes,  # noqa: F401
    logger,  # noqa: F401
)
from anp_fetcher.reader_csv import (
    _EOL_SAMPLE,  # noqa: F401
    MAX_DROPPED_FRACTION,  # noqa: F401
    DroppedRowsError,  # noqa: F401
    _check_truncated,  # noqa: F401
    _count_ragged_rows,  # noqa: F401
    _count_unwrapped,  # noqa: F401
    _cr_only,  # noqa: F401
    _csv_kwargs,  # noqa: F401
    _read_csv_8bit,  # noqa: F401
    _read_csv_8bit_as_is,  # noqa: F401
    _read_csv_lf,  # noqa: F401
    _read_csv_text,  # noqa: F401
    _read_na_values,  # noqa: F401
    _read_repaired,  # noqa: F401
    _released_markers,  # noqa: F401
    _rewrite_lf,  # noqa: F401
    _typed,  # noqa: F401
    _unwrapped_rows,  # noqa: F401
)
from anp_fetcher.reader_datas import (
    _AMBIGUOUS_DOT,  # noqa: F401
    _DATE_COPY,  # noqa: F401
    _DATE_HEADER,  # noqa: F401
    _DECIMAL_COMMA,  # noqa: F401
    _DECIMAL_DOT,  # noqa: F401
    _EXP,  # noqa: F401
    _FOOTNOTE_DIGIT,  # noqa: F401
    _THOUSANDS_COMMA,  # noqa: F401
    _THOUSANDS_DOT,  # noqa: F401
    _UNNAMED_HEADER,  # noqa: F401
    _WIDE_NULLS,  # noqa: F401
    _date_columns,  # noqa: F401
    _dates_to_rows,  # noqa: F401
    _days_between,  # noqa: F401
    _has_values,  # noqa: F401
    _id_key,  # noqa: F401
    _iso,  # noqa: F401
    _keep_blank_days,  # noqa: F401
    _slug,  # noqa: F401
    _split_variable,  # noqa: F401
    _to_float,  # noqa: F401
)
from anp_fetcher.reader_excel import (
    _excel_path,  # noqa: F401
    _typed_sheet,  # noqa: F401
    _with_preamble,  # noqa: F401
    read_excel,
)
from anp_fetcher.reader_paineis import (
    _FILLER_ROW,  # noqa: F401
    _FOOTNOTE_ANYWHERE,  # noqa: F401
    _FOOTNOTE_MARK,  # noqa: F401
    _NOT_A_TITLE,  # noqa: F401
    _ROW_LABELS,  # noqa: F401
    _TITLE_MIN_CHARS,  # noqa: F401
    _YEAR_COLUMN,  # noqa: F401
    _YEAR_PAIR,  # noqa: F401
    _YEAR_RANGE,  # noqa: F401
    _block_end,  # noqa: F401
    _block_title,  # noqa: F401
    _clean_title,  # noqa: F401
    _is_row_label,  # noqa: F401
    _is_table_row,  # noqa: F401
    _number,  # noqa: F401
    _stacked_tables,  # noqa: F401
    _table_names,  # noqa: F401
    _title_candidates,  # noqa: F401
    _title_unit,  # noqa: F401
)
from anp_fetcher.reader_tabela import (
    _MAX_EXTRA_COLUMNS,  # noqa: F401
    _alignment_score,  # noqa: F401
    _file_month,  # noqa: F401
    _first_csv_row,  # noqa: F401
    _is_data_row,  # noqa: F401
    _null_text_markers,  # noqa: F401
    _numeric_column,  # noqa: F401
    _read_csv_frame,  # noqa: F401
    csv_lacks_header,  # noqa: F401
    headerless_columns,  # noqa: F401
    read_csv,
)


def read_json(path: Path) -> pl.DataFrame:
    """Lê um JSON tabular (array de objetos), em UTF-8 (com BOM) ou Latin-1.

    Colunas com tipos mistos ficam como texto, para não perder registros.
    """
    import json as _json

    try:
        text = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        text = path.read_text(encoding="latin-1")
    data = _json.loads(text)
    if isinstance(data, dict):  # {"dados": [...]} e afins
        data = next((v for v in data.values() if isinstance(v, list)), [data])
    try:
        return _clean_columns(pl.from_dicts(data))
    except Exception:
        keys = {k for row in data for k in row}
        return _clean_columns(
            pl.from_dicts(data, schema_overrides={k: pl.String for k in keys})
        )


_OLE_MAGIC = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"


def read_file(
    path: Path, spec: dict[str, Any]
) -> pl.DataFrame | dict[str, pl.DataFrame]:
    """Lê um arquivo bruto conforme o formato e a especificação do grupo.

    Args:
        path (Path): Caminho do arquivo (csv, xls ou xlsx).
        spec (dict[str, Any]): Especificação de processamento do grupo.

    Returns:
        pl.DataFrame | dict[str, pl.DataFrame]: Dados lidos.

    Raises:
        ValueError: Se o formato não for suportado.
    """
    suffix = path.suffix.lower()
    with open(path, "rb") as fh:
        head = fh.read(4096)
    magic = head[:8]
    # Os semestres SHPC de 2022 em diante vêm em .zip com um CSV dentro.
    if suffix in (".zip", ".csv", ".xls", ".xlsx") and magic.startswith(b"PK\x03\x04"):
        # A extensão nem sempre diz o conteúdo: movterm.csv é um xlsx, e
        # shpc-ca_2014-01.csv é um ZIP com o CSV dentro.
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()
        if "[Content_Types].xml" in names:
            return read_excel(path, spec)
        csv_members = sorted(n for n in names if n.lower().endswith(".csv"))
        if len(csv_members) > 1:
            return _read_zip_csvs(path, csv_members, spec)
        with tempfile.TemporaryDirectory(
            prefix=".anp-zip-", dir=scratch_dir(), ignore_cleanup_errors=True
        ) as tmp:
            return read_file(decompress(path, Path(tmp)), spec)
    separator = spec.get("separator", ";").encode()
    if (
        suffix in (".xls", ".xlsx")
        and not magic.startswith(_OLE_MAGIC)
        and separator in head
    ):
        # multas-2021.xlsx é um CSV de texto.
        return read_csv(path, spec)
    if suffix == ".csv":
        return read_csv(path, spec)
    if suffix in (".xls", ".xlsx"):
        return read_excel(path, spec)
    if suffix == ".json":
        return read_json(path)
    raise ValueError(f"Formato não suportado: {suffix}")


def _read_zip_csvs(
    path: Path, members: list[str], spec: dict[str, Any]
) -> pl.DataFrame:
    """Lê e empilha os CSV de um ZIP (ex.: ZIP anual do PMQC, um CSV por mês).

    Os membros entram em ordem de nome; os JSON gêmeos do ZIP são ignorados.
    """
    frames = []
    with zipfile.ZipFile(path) as archive, tempfile.TemporaryDirectory() as tmp:
        for i, member in enumerate(members):
            # nome neutro: evita path traversal e colisão entre pastas do ZIP
            target = Path(tmp) / f"{i:04d}.csv"
            with archive.open(member) as src, open(target, "wb") as dst:
                shutil.copyfileobj(src, dst)
            frames.append(read_csv(target, spec))
    return pl.concat(frames, how="vertical_relaxed")


def provenance_metadata(path: Path) -> dict[str, str]:
    """Lê o sidecar ``{path}.manifest.json`` e devolve metadados de proveniência.

    Args:
        path (Path): Caminho do arquivo de dados bruto.

    Returns:
        dict[str, str]: Metadados ``quantilica.*`` vazios se não houver manifest.
    """
    return manifest_to_metadata(read_manifest_sidecar(path))


def _sidecar_manifest(path: Path) -> DownloadManifest | None:
    """Reconstroi o ``DownloadManifest`` do sidecar ``{path}.manifest.json``.

    Alias fino para ``quantilica.core.manifests.read_manifest_sidecar``.

    Args:
        path (Path): Caminho do arquivo bruto de origem.

    Returns:
        DownloadManifest | None: O manifest reconstruído, ou None quando o
            sidecar não existe ou é inválido.
    """
    return read_manifest_sidecar(path)
