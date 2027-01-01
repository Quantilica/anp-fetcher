"""``anp_fetcher.lake`` e ``anp_fetcher.reader`` seguem sendo as portas de entrada."""

from __future__ import annotations

import ast
import importlib
from pathlib import Path

import pytest

pytest.importorskip("polars")

from anp_fetcher import lake, reader  # noqa: E402

from .lake_modulos import LAKE, READER  # noqa: E402

_PASTA = Path(lake.__file__).parent

#: o que cada módulo único definia; quem importa da fachada conta com estes nomes
_DEFINIDOS = {
    "lake": """
    CONTRACTS_PACKAGE DATASET_ROUTES DatasetNaoDeclaradoError GRUPOS_SO_ROTAS
    LAKE_DATASET_ALIASES LakeConverter NUNCA_GRAVADOS REVISAO_DO_CONVERSOR Routed
    SOURCE_ID TABLE_DATASET_GROUPS VARIANTES_DECLARADAS _AMBIENTE _AMBIENTE_GROUPS
    _ARF_TABLES _CABECALHO_POCO_2019 _COARSER_SUFFIX _COLUNAS_COM_TETO_SERIAL
    _COM_ESPACOS_NAS_PONTAS _COM_ESPACOS_NO_MEIO _CONVERTER_VERSION _Cadence
    _DIGESTS _FORMAT_RANK _FORMAT_TAG _GRUPOS_POCO _MANIFEST_SUFFIX _MDPG_SKIPPED
    _MDPG_TABLES _MESES _MONTHLY_MEMBER _NAME_YEAR _PERIOD_RANK _PERIOD_TAIL
    _PMQC_MEMBER _PREFIXO_MOEDA _PREFIXO_TEXTO _PRESAL _Plan _ROUTING_REVISION
    _ROUTING_UNTAGGED_FROM _ROUTING_UNTAGGED_UNTIL _SERIAL_NUMERO _SHA_LOCK _STAMP
    _TABULAR_SUFFIXES _TEMP_SUFFIX _TETO_SERIAL_EXCEL _Y _YEAR_RANGE_ID _YM _YS
    _ambiente _ascii _best_by_base _cabecalho_da_era _cadences _canonical_base
    _canonical_key _checked_dataset _converter_tag _dataset_of _derived_group
    _digest _drop_dataset_if_empty _drop_monthly_overlap _drop_parquet _format_rank
    _group_dataset_names _headerless_spec _is_expected_part _is_json_in_zip_clothing
    _is_sidecar _is_year_range _item_key _kebab _materialize _mdpg_table
    _mes_em_numero _newer_recorded _norm _novo_writer _origem_em_dia _period_kind
    _plan_of _pmqc_zip_members _prune_orphans _prune_zip_parts _recorded_whole_zips
    _routing_revision _sem_prefixo_moeda _serial_acima_do_teto _sha_cached _stamp_of
    _table_group _texto_aparado _texto_original _unique_key_names
    _written_with_zip_members _year_ranges _zip_parts _zip_year catalog_layouts
    contrato converter dataset_for_granularity finest_layout is_tabular
    known_outputs logger pick_one_format raw_files resolve_partitions route_group
    table_dataset_for_member
""".split(),
    "reader": """
    DroppedRowsError MAX_DROPPED_FRACTION _AMBIGUOUS_DOT _BLANK_NAME _BRACKETED
    _DATE_COPY _DATE_HEADER _DATE_LIKE _DECIMAL_COMMA _DECIMAL_DOT _DECOMPRESSIBLE
    _EIGHT_BIT _EOL_SAMPLE _EXP _FILENAME_RE _FILLER_ROW _FOOTNOTE_ANYWHERE
    _FOOTNOTE_DIGIT _FOOTNOTE_MARK _FRACAO_REPETIDA _HEADER_SCAN _MAX_EXTRA_COLUMNS
    _MAX_SUBHEADERS _MEMBER_SUFFIXES _MIN_FALLBACK_WIDTH _MIN_LETRAS _MIN_REPETIDAS
    _NORMALIZERS _NOTES _NOT_A_TITLE _NULL_TOKENS _NUMBER _OLE_MAGIC _PT_LETTERS
    _RELEASED _ROW_LABELS _SPACE_RUN _THOUSANDS_COMMA _THOUSANDS_DOT
    _TITLE_MIN_CHARS _TRAILING_UNIT _UNNAMED_HEADER _WIDE_NULLS _YEAR_COLUMN
    _YEAR_PAIR _YEAR_RANGE _alignment_score _apply_rename _blank _blank_name
    _block_end _block_title _cell _check_truncated _clean_columns _clean_title
    _count_ragged_rows _count_unwrapped _cr_only _csv_kwargs _data_like
    _date_columns _dates_to_rows _days_between _drop_empty_rows _eight_bit_codec
    _excel_path _field_counts _file_month _first_csv_row _has_values _id_key
    _is_data_row _is_junk_member _is_row_label _is_table_row _is_utf8 _iso
    _join_levels _keep_blank_days _levels_names _locate_header _note
    _null_text_markers _number _numeric_column _padronizar_nome _plain
    _promote_header _read_csv_8bit _read_csv_8bit_as_is _read_csv_frame _read_csv_lf
    _read_csv_text _read_na_values _read_repaired _read_zip_csvs _real_header
    _released_markers _rewrite_lf _sidecar_manifest _slug _sniff_separator
    _split_variable _stacked_tables _table_names _title_candidates _title_unit
    _to_float _transcode_codec _transcode_to_utf8 _typed _typed_sheet _unique
    _unwrapped_rows _with_preamble collect_notes csv_lacks_header decompress
    extract_zip_member extracted_data headerless_columns logger parse_filename
    provenance_metadata read_csv read_excel read_file read_json scratch_dir
    zip_data_members
""".split(),
}
_FAMILIAS = {"lake": LAKE, "reader": READER}


@pytest.mark.parametrize("fachada", _DEFINIDOS)
def test_fachada_tem_todos_os_nomes_do_modulo_unico(fachada: str) -> None:
    modulo = importlib.import_module(f"anp_fetcher.{fachada}")
    assert [n for n in _DEFINIDOS[fachada] if not hasattr(modulo, n)] == []


@pytest.mark.parametrize("fachada", _DEFINIDOS)
def test_fachada_reexporta_o_mesmo_objeto_que_os_modulos_usam(fachada: str) -> None:
    porta = importlib.import_module(f"anp_fetcher.{fachada}")
    for nome in _FAMILIAS[fachada][1:]:
        modulo = importlib.import_module(f"anp_fetcher.{nome}")
        for definido, objeto in vars(modulo).items():
            if definido in _DEFINIDOS[fachada]:
                assert getattr(porta, definido) is objeto, (nome, definido)


@pytest.mark.parametrize("fachada", _DEFINIDOS)
def test_modulos_estao_todos_na_lista_e_abaixo_de_mil_linhas(fachada: str) -> None:
    arquivos = sorted(_PASTA.glob(f"{fachada}*.py"))
    assert sorted(a.stem for a in arquivos) == sorted(_FAMILIAS[fachada])
    for arquivo in arquivos:
        assert len(arquivo.read_text(encoding="utf-8").splitlines()) < 1000, arquivo


def test_loggers_e_nomes_publicos() -> None:
    assert lake.logger.name == "anp_fetcher.lake"
    assert reader.logger.name == "anp_fetcher.reader"
    assert lake.LakeConverter.__module__ == "anp_fetcher.lake"
    assert type(lake.converter) is lake.LakeConverter


@pytest.mark.parametrize("fachada", _DEFINIDOS)
def test_modulos_nao_importam_a_fachada(fachada: str) -> None:
    for nome in _FAMILIAS[fachada][1:]:
        arvore = ast.parse((_PASTA / f"{nome}.py").read_text(encoding="utf-8"))
        for no in ast.walk(arvore):
            if isinstance(no, ast.ImportFrom):
                assert no.module != f"anp_fetcher.{fachada}", nome
