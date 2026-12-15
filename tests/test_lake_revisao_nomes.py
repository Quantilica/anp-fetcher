"""Nomes de coluna sem espaço nas pontas: a revisão do conversor reconverte sozinha.

Um lake gravado antes da revisão (nomes como ``" Valor Pago "``) é regravado no
``convert`` seguinte, sem ``--force``, nos datasets de ``REVISAO_DO_CONVERSOR`` e só
neles; os demais ficam como estão.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")
import pyarrow.parquet as pq  # noqa: E402

import anp_fetcher.lake as lake_mod  # noqa: E402
import anp_fetcher.reader as reader_mod  # noqa: E402
from anp_fetcher.lake import REVISAO_DO_CONVERSOR, converter  # noqa: E402
from anp_fetcher.storage import _GROUP_DIRS  # noqa: E402

MULTAS = "multas"
GLP = "shpc-glp-mensal"
MULTAS_CSV = (
    "Status Processo;Vencimento ; Valor da Multa ;Número\n"
    "Pago;2022-01-10;R$ 5.000,00;{n}\n"
)
GLP_CSV = (
    "Regiao;Estado;Municipio;Produto;Valor de Venda;Valor de Compra\n"
    "SE;SP;SAO PAULO;GLP;105,50;80,00\n"
)


def _escreve(caminho: Path, texto: str) -> None:
    caminho.parent.mkdir(parents=True, exist_ok=True)
    dados = texto.encode("utf-8")
    caminho.write_bytes(dados)
    caminho.with_name(caminho.name + ".manifest.json").write_text(
        json.dumps(
            {"sha256": hashlib.sha256(dados).hexdigest(), "size_bytes": len(dados)}
        ),
        encoding="utf-8",
    )


@pytest.fixture
def bruto(tmp_path: Path) -> Path:
    raw = tmp_path / "raw"
    for ano in (2022, 2023):
        _escreve(
            raw / _GROUP_DIRS[MULTAS] / f"multas-{ano}@20261101.csv",
            MULTAS_CSV.format(n=ano),
        )
    _escreve(raw / _GROUP_DIRS[GLP] / f"{GLP}_2024-05@20240601.csv", GLP_CSV)
    return raw


def _colunas(lake: Path, dataset: str) -> set[str]:
    nomes: set[str] = set()
    for arquivo in (lake / "anp" / dataset).rglob("*.parquet"):
        nomes.update(pq.ParquetFile(arquivo).schema_arrow.names)
    return nomes


def _revisao(lake: Path, dataset: str) -> set[str | None]:
    achadas: set[str | None] = set()
    for arquivo in (lake / "anp" / dataset).rglob("*.parquet"):
        meta = pq.ParquetFile(arquivo).metadata.metadata or {}
        valor = meta.get(b"quantilica.converter_revision")
        achadas.add(valor.decode() if valor is not None else None)
    return achadas


def _impressoes(lake: Path, dataset: str) -> dict[str, str]:
    return {
        str(a.relative_to(lake)): hashlib.sha256(a.read_bytes()).hexdigest()
        for a in sorted((lake / "anp" / dataset).rglob("*.parquet"))
    }


def _lake_antigo(bruto: Path, lake: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Grava o lake como o conversor anterior: nomes como vêm, sem revisão."""
    with monkeypatch.context() as antigo:
        antigo.setattr(lake_mod, "REVISAO_DO_CONVERSOR", {})
        antigo.setattr(reader_mod, "_clean_columns", lambda df: df)
        resultado = converter.convert(bruto, lake)
    assert resultado.errors == []
    assert resultado.converted == 3


def test_lake_com_nomes_antigos_e_regravado_so_nos_datasets_da_revisao(
    bruto: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    lake = tmp_path / "lake"
    _lake_antigo(bruto, lake, monkeypatch)
    assert {"Vencimento ", " Valor da Multa "} <= _colunas(lake, MULTAS)
    assert _revisao(lake, MULTAS) == {None}
    glp_antes = _impressoes(lake, GLP)

    resultado = converter.convert(bruto, lake)  # sem force

    assert resultado.errors == []
    assert resultado.converted == 2  # os dois anos de multas
    assert resultado.skipped == 1  # o GLP não declara revisão
    colunas = _colunas(lake, MULTAS)
    assert {"Vencimento", "Valor da Multa"} <= colunas
    assert not {c for c in colunas if c != c.strip()}
    assert _revisao(lake, MULTAS) == {"1"}
    assert _impressoes(lake, GLP) == glp_antes
    assert _revisao(lake, GLP) == {None}

    # estável: a segunda conversão não regrava mais nada
    de_novo = converter.convert(bruto, lake)
    assert (de_novo.converted, de_novo.skipped) == (0, 3)


def test_lake_ja_gravado_com_a_revisao_nao_e_regravado(
    bruto: Path, tmp_path: Path
) -> None:
    lake = tmp_path / "lake"
    primeira = converter.convert(bruto, lake)
    assert (primeira.converted, primeira.skipped) == (3, 0)
    assert _revisao(lake, MULTAS) == {"1"}
    segunda = converter.convert(bruto, lake)
    assert (segunda.converted, segunda.skipped) == (0, 3)


def test_revisao_vale_so_para_datasets_que_o_conversor_grava() -> None:
    declarados = set(converter.datasets())
    assert set(REVISAO_DO_CONVERSOR) <= declarados
    assert len(REVISAO_DO_CONVERSOR) == 11
    assert set(REVISAO_DO_CONVERSOR.values()) == {1}
