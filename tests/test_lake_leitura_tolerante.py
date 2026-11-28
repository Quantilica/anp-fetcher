"""Linhas cortadas pela leitura tolerante: erro do arquivo no ``ConvertResult``."""

from __future__ import annotations

from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")
from anp_fetcher.lake import converter  # noqa: E402
from anp_fetcher.storage import _GROUP_DIRS  # noqa: E402

# grupo sem ``encoding`` no spec: é o que cai no recuo tolerante
GLP = "vdpb-abertos"
CABECALHO = "ANO;MES;VENDAS\n"
BOA = "2024;1;105,50\n"
LONGA = "2024;1;105,50;SOBRA\n"


def _bruto(tmp_path: Path, texto: str) -> Path:
    raw = tmp_path / "raw"
    pasta = raw / _GROUP_DIRS[GLP]
    pasta.mkdir(parents=True)
    (pasta / f"{GLP}_2024@20240601.csv").write_text(texto, encoding="utf-8")
    return raw


def test_muitas_linhas_cortadas_viram_erro_do_arquivo(tmp_path: Path) -> None:
    raw = _bruto(tmp_path, CABECALHO + LONGA * 5 + BOA * 95)
    result = converter.convert(raw, tmp_path / "lake", datasets=[GLP])
    assert result.converted == 0
    assert len(result.errors) == 1
    assert "5 de 100 linhas" in result.errors[0]
    assert f"{GLP}_2024@20240601.csv" in result.errors[0]


def test_poucas_linhas_cortadas_convertem_com_aviso(
    tmp_path: Path, caplog: pytest.LogCaptureFixture
) -> None:
    raw = _bruto(tmp_path, CABECALHO + LONGA + BOA * 299)
    with caplog.at_level("WARNING", logger="anp_fetcher.reader"):
        result = converter.convert(raw, tmp_path / "lake", datasets=[GLP])
    assert (result.converted, result.errors) == (1, [])
    assert any("1 de 300 linhas" in r.getMessage() for r in caplog.records)
