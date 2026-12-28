"""Leitura de colunas tipadas e conversão para o lake: o marcador chega como texto."""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")
import pyarrow.parquet as pq  # noqa: E402

from anp_fetcher.lake import SOURCE_ID, converter  # noqa: E402
from anp_fetcher.reader import _read_na_values, read_csv  # noqa: E402
from anp_fetcher.storage import _GROUP_DIRS  # noqa: E402
from anp_fetcher.wrangling import DEFAULT_SPEC, spec_for  # noqa: E402


def test_leitura_so_anula_o_vazio_em_grupo_tipado():
    # grupo sem colunas tipadas: leitura como era (o leitor comum anula "-" e "N/D")
    assert _read_na_values({"separator": ";"}) is None
    # com colunas tipadas, só o campo vazio é nulo na leitura: o resto chega à
    # conversão, que conta ou rejeita
    assert _read_na_values(spec_for("vdpb-abertos")) == [""]
    assert _read_na_values({"numeric_columns": ["V"]}) == [""]


def test_marcador_chega_como_texto_na_coluna_tipada(tmp_path):
    # "-", "N/D" e "-9999" não são anulados na leitura de uma coluna tipada: chegam como
    # texto ao contrato de colunas do lake, que os conta ou rejeita.
    src = tmp_path / "a.csv"
    src.write_text(
        "PRODUTO;VENDAS\nGLP;-\nGLP;N/D\nGLP;-9999\nGLP;5\n", encoding="utf-8"
    )
    spec = {**DEFAULT_SPEC, "numeric_columns": ["VENDAS"]}
    df = read_csv(src, spec)
    assert df["VENDAS"].to_list() == ["-", "N/D", "-9999", "5"]


def test_coluna_sem_nome_so_com_marcador_continua_descartada(tmp_path):
    # ";" a mais no fim do cabeçalho e "-" numa linha: a coluna sem nome só tem
    # ausência e some, como no leitor antigo (não vira ``coluna_5`` toda nula).
    src = tmp_path / "a.csv"
    src.write_text("ANO;PRODUTO;VENDAS;\n2020;GLP;5;\n2021;GLP;6;-\n", encoding="utf-8")
    spec = {**DEFAULT_SPEC, "numeric_columns": ["VENDAS"]}
    assert read_csv(src, spec).columns == ["ANO", "PRODUTO", "VENDAS"]
    # com valor de verdade, a coluna fica
    src.write_text(
        "ANO;PRODUTO;VENDAS;\n2020;GLP;5;x\n2021;GLP;6;-\n", encoding="utf-8"
    )
    df = read_csv(src, spec)
    assert df.columns == ["ANO", "PRODUTO", "VENDAS", "coluna_4"]
    assert df["coluna_4"].to_list() == ["x", None]


def test_preambulo_com_marcador_ainda_acha_o_cabecalho(tmp_path):
    # a linha de "-" é preâmbulo (para o leitor antigo era vazia), não o cabeçalho
    src = tmp_path / "a.csv"
    src.write_text(
        "TITULO;;;\n-;-;-;-\nANO;PRODUTO;VENDAS;OBS\n2020;GLP;5;a\n",
        encoding="utf-8",
    )
    spec = {**DEFAULT_SPEC, "numeric_columns": ["VENDAS"]}
    assert read_csv(src, spec).columns == ["ANO", "PRODUTO", "VENDAS", "OBS"]


# ---------------------------------------------------------------------------
# conversão para o lake
# ---------------------------------------------------------------------------

CABECALHO = "ANO;MES;PRODUTO;VENDAS\n"


def _raw(tmp_path: Path, linhas: str, group: str = "vdpb-abertos") -> Path:
    raw_dir = tmp_path / "raw"
    group_dir = raw_dir / _GROUP_DIRS[group]
    group_dir.mkdir(parents=True)
    (group_dir / "vdpb-a-segmento.csv").write_text(CABECALHO + linhas, encoding="utf-8")
    return raw_dir


def _footer(lake_dir: Path) -> dict[str, str]:
    parquets = sorted((lake_dir / SOURCE_ID).rglob("*.parquet"))
    assert len(parquets) == 1
    meta = pq.ParquetFile(parquets[0]).metadata.metadata
    return {k.decode(): v.decode() for k, v in meta.items()}


def test_lake_arquivo_limpo_nao_grava_qualidade_nem_avisa(tmp_path):
    raw_dir = _raw(tmp_path, "2020;1;GLP;100,5\n2020;2;GLP;7\n")
    lake_dir = tmp_path / "lake"
    res = converter.convert(raw_dir, lake_dir)
    assert not res.errors and not res.warnings
    footer = _footer(lake_dir)
    assert "anp.quality" not in footer and "quantilica.cast_nulls" not in footer
