"""Colunas por ano (``ANO 2026``) de seis contratos: o ano novo entra sozinho."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")
import polars as pl  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402
from quantilica.analytics.lake import LakeError, LakeWriter  # noqa: E402
from quantilica.analytics.schema import ContratoInvalido  # noqa: E402
from quantilica.core.lake import (  # noqa: E402
    SCHEMA_VERSION,
    DatasetDescriptor,
    partition_types_for,
)

from anp_fetcher.lake import SOURCE_ID, _sem_prefixo_moeda, contrato  # noqa: E402

pytestmark = pytest.mark.contrato_estrito

#: Último ano que a fonte publica hoje.
ULTIMO_ANO = 2026

#: dataset -> (cabeçalho do ano na fonte, coluna no lake, primeiro ano da série).
SERIES = {
    "ie": ("ANO {}", "valor_ano_{}", 2000),
    "pp": ("ANO {}", "valor_ano_{}", 2000),
    "vdpb-historico": ("ANO {}", "valor_ano_{}", 2000),
    "ppg-historico": ("ANO {}", "valor_ano_{}", 2000),
    "pb": ("ANO {}", "valor_ano_{}", 2005),
    "pdi": ("{}", "valor_aporte_{}", 2019),
}


def _exemplo(campo: Any) -> str:
    """Um texto que a coluna converte, na grafia da fonte."""
    if campo.tipo == "string":
        return "texto"
    if campo.tipo in ("int32", "int64"):
        return "7"
    if campo.tipo == "date":
        return "15/03/2026"
    return "1,25"


def _quadro(dataset_id: str, extras: tuple[str, ...] = ()) -> pl.DataFrame:
    """Um quadro no formato do contrato, com os anos até 2026 e mais ``extras``.

    ``extras`` são cabeçalhos acrescentados ao fim (a coluna de um ano que a ANP ainda
    não publicou) e repetem o valor da coluna do último ano.
    """
    contract = contrato(dataset_id)
    cabecalho, _, _ = SERIES[dataset_id]
    dados: dict[str, list[str]] = {}
    for c in contract.fields:
        if c.anos is not None:
            for ano in range(c.anos[0], ULTIMO_ANO + 1):
                dados[c.nome_na_fonte[0].replace("{ano}", str(ano))] = [_exemplo(c)]
        else:
            dados[c.nome_na_fonte[0]] = [_exemplo(c)]
    valor = dados[cabecalho.format(ULTIMO_ANO)]
    for extra in extras:
        dados[extra] = valor
    return pl.DataFrame(dados)


def _converter(tmp_path: Path, dataset_id: str, quadro: pl.DataFrame) -> list[str]:
    """Grava o quadro com o contrato do dataset e devolve os nomes do Parquet."""
    tmp_path.mkdir(parents=True, exist_ok=True)
    bruto = tmp_path / "bruto.csv"
    bruto.write_text("x\n1\n", encoding="utf-8")
    destino = tmp_path / "lake" / SOURCE_ID / dataset_id
    LakeWriter(
        destino,
        DatasetDescriptor(
            source_id=SOURCE_ID,
            dataset_id=dataset_id,
            alias=dataset_id,
            partition_keys=[],
            partition_types=partition_types_for([]),
            schema_version=SCHEMA_VERSION,
        ),
    ).write_polars(quadro, bruto, contract=contrato(dataset_id))
    return pq.ParquetFile(next(destino.rglob("*.parquet"))).schema_arrow.names


@pytest.mark.parametrize("dataset_id", SERIES)
def test_ano_novo_da_fonte_vira_coluna_na_posicao_da_serie(
    dataset_id: str, tmp_path: Path
) -> None:
    cabecalho, nome, primeiro = SERIES[dataset_id]
    antes = _converter(tmp_path / "hoje", dataset_id, _quadro(dataset_id))
    com_2027 = _converter(
        tmp_path / "futuro", dataset_id, _quadro(dataset_id, (cabecalho.format(2027),))
    )
    anos = [nome.format(a) for a in range(primeiro, ULTIMO_ANO + 1)]
    assert antes[antes.index(anos[0]) : antes.index(anos[-1]) + 1] == anos
    novo = list(antes)
    novo.insert(antes.index(anos[-1]) + 1, nome.format(2027))
    assert com_2027 == novo


@pytest.mark.parametrize("dataset_id", SERIES)
@pytest.mark.parametrize("onde", ["acima", "abaixo", "um_antes_do_primeiro"])
def test_ano_fora_da_faixa_falha_com_a_coluna_e_a_faixa(
    dataset_id: str, onde: str, tmp_path: Path
) -> None:
    cabecalho, _, primeiro = SERIES[dataset_id]
    ano = {"acima": 2100, "abaixo": 1999, "um_antes_do_primeiro": primeiro - 1}[onde]
    quadro = _quadro(dataset_id, (cabecalho.format(ano),))
    with pytest.raises(LakeError) as erro:
        _converter(tmp_path, dataset_id, quadro)
    texto = str(erro.value)
    assert repr(cabecalho.format(ano)) in texto
    assert f"{primeiro} a 2099" in texto


def test_prefixo_de_moeda_sai_tambem_da_coluna_do_ano_novo() -> None:
    quadro = pl.DataFrame(
        {
            "Valor da Obrigação": ["R$ 1.000,00"],
            "2026": ["R$ 5.000,00"],
            "2027": ["R$ -"],
        }
    )
    saida = _sem_prefixo_moeda(quadro, contrato("pdi"))
    assert saida.row(0) == ("1.000,00", "5.000,00", "-")


def test_prefixo_de_moeda_com_ano_fora_da_faixa_diz_a_coluna_e_a_faixa() -> None:
    quadro = pl.DataFrame({"Valor da Obrigação": ["R$ 1,00"], "2100": ["R$ 5,00"]})
    with pytest.raises(ContratoInvalido, match=r"'2100'.*2019 a 2099"):
        _sem_prefixo_moeda(quadro, contrato("pdi"))
