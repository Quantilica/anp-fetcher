"""Duas mudanças da fonte em 19/12/2026 que derrubaram o build do lake.

``distribuidores``: a coluna ``TÉRMINO CONTRATO`` do ``ce-cr.csv`` da ANP traz o número
serial do Excel (``46387``) em vez de ``dd/mm/aaaa`` (a versão de 12/12 trouxe texto; as
de 07/11 a 05/12 e a de 19/12, serial). ``vdpb-abertos``: o cabeçalho ``Vendas de
Biodiesel`` virou ``Vendas de Biodiesel (m³)``. As fixtures são linhas recortadas dos
arquivos reais.
"""

from __future__ import annotations

import datetime as dt
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")
import polars as pl  # noqa: E402

from anp_fetcher.lake import converter  # noqa: E402
from anp_fetcher.storage import _GROUP_DIRS  # noqa: E402

FIXTURES = Path(__file__).parent / "fixtures"
NL = b"\r\n"

#: As quatro primeiras linhas do serial e as mesmas linhas no texto (versão de 12/12),
#: com as datas conferidas à mão: 46387 é 31/12/2026 (1899-12-30 + 46387 dias).
DATAS = [
    dt.date(2026, 12, 31),
    dt.date(2027, 11, 26),
    dt.date(2027, 2, 17),
    dt.date(2031, 5, 7),
]


def _linhas(nome: str) -> tuple[bytes, list[bytes]]:
    cabecalho, *linhas = (FIXTURES / nome).read_bytes().split(NL)
    return cabecalho, [x for x in linhas if x]


def _bruto(tmp_path: Path, grupo: str, nome: str, conteudo: bytes) -> Path:
    raw = tmp_path / "raw"
    pasta = raw / _GROUP_DIRS[grupo]
    pasta.mkdir(parents=True)
    (pasta / nome).write_bytes(conteudo)
    return raw


def _distribuidores(tmp_path: Path, linhas: list[bytes]) -> tuple[Path, list[str]]:
    """Converte ``linhas`` (com o cabeçalho real) e devolve o lake e os erros."""
    cabecalho, _ = _linhas("distribuidores-cessao-espaco-serial.csv")
    raw = _bruto(
        tmp_path,
        "distribuidores",
        "distribuidores-cessao-espaco@20261219.csv",
        NL.join([cabecalho, *linhas]) + NL,
    )
    lake = tmp_path / "lake"
    resultado = converter.convert(raw, lake, datasets=["distribuidores"])
    return lake, resultado.errors


def _quadro(lake: Path, dataset: str) -> pl.DataFrame:
    return pl.read_parquet(sorted(lake.rglob(f"{dataset}/**/*.parquet")))


def test_serial_do_excel_vira_data(tmp_path: Path) -> None:
    _, serial = _linhas("distribuidores-cessao-espaco-serial.csv")
    lake, erros = _distribuidores(tmp_path, serial[:4])
    assert erros == []
    quadro = _quadro(lake, "distribuidores")
    assert quadro.schema["data_termino_contrato"] == pl.Date
    assert quadro["data_termino_contrato"].to_list() == DATAS


def test_data_em_texto_segue_lida(tmp_path: Path) -> None:
    _, texto = _linhas("distribuidores-cessao-espaco-texto.csv")
    lake, erros = _distribuidores(tmp_path, texto)
    assert erros == []
    assert _quadro(lake, "distribuidores")["data_termino_contrato"].to_list() == DATAS


def test_as_duas_formas_no_mesmo_arquivo(tmp_path: Path) -> None:
    _, serial = _linhas("distribuidores-cessao-espaco-serial.csv")
    _, texto = _linhas("distribuidores-cessao-espaco-texto.csv")
    lake, erros = _distribuidores(tmp_path, [*serial[:2], *texto[2:]])
    assert erros == []
    assert _quadro(lake, "distribuidores")["data_termino_contrato"].to_list() == DATAS


def test_invalidos_ficam_nulos_dentro_do_limite(tmp_path: Path) -> None:
    """``31/11/2027`` (data impossível) e ``413194`` (serial do ano 3031): nulos."""
    _, serial = _linhas("distribuidores-cessao-espaco-serial.csv")
    validas, invalidas = serial[:4], serial[4:]
    assert len(invalidas) == 2
    lake, erros = _distribuidores(tmp_path, validas * 60 + invalidas)  # 2 em 242
    assert erros == []
    datas = _quadro(lake, "distribuidores")["data_termino_contrato"]
    assert datas.null_count() == 2
    assert datas.drop_nulls().to_list() == DATAS * 60
    assert datas.max() < dt.date(2100, 1, 1)


def test_invalidos_acima_do_limite_derrubam_o_arquivo(tmp_path: Path) -> None:
    _, serial = _linhas("distribuidores-cessao-espaco-serial.csv")
    lake, erros = _distribuidores(tmp_path, serial)  # 2 em 6, o limite é 1%
    assert len(erros) == 1
    assert "data_termino_contrato" in erros[0]
    assert "serial fora da faixa: 413194" in erros[0]
    assert not list(lake.rglob("*.parquet"))


def _biodiesel(tmp_path: Path, fixture: str) -> pl.DataFrame:
    raw = _bruto(
        tmp_path,
        "vdpb-abertos",
        "vdpb-a-biodiesel@20261219.csv",
        (FIXTURES / fixture).read_bytes(),
    )
    resultado = converter.convert(raw, tmp_path / "lake", datasets=["vdpb-abertos"])
    assert resultado.errors == []
    return _quadro(tmp_path / "lake", "vdpb-abertos")


@pytest.mark.parametrize(
    ("fixture", "primeiro"),
    [
        ("vdpb-a-biodiesel-cabecalho-antigo.csv", 155363.767),
        ("vdpb-a-biodiesel-cabecalho-novo.csv", 136177.271),
    ],
)
def test_biodiesel_com_o_cabecalho_antigo_e_o_novo(
    fixture: str, primeiro: float, tmp_path: Path
) -> None:
    quadro = _biodiesel(tmp_path, fixture)
    assert quadro.height == 4
    assert quadro["vendas_biodiesel"][0] == pytest.approx(primeiro)
    assert quadro.schema["vendas_biodiesel"] == pl.Float64


def test_biodiesel_tem_o_mesmo_esquema_nos_dois_cabecalhos(tmp_path: Path) -> None:
    antigo = _biodiesel(tmp_path / "a", "vdpb-a-biodiesel-cabecalho-antigo.csv")
    novo = _biodiesel(tmp_path / "b", "vdpb-a-biodiesel-cabecalho-novo.csv")
    assert antigo.schema == novo.schema
