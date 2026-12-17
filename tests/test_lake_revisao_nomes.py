"""Nomes de coluna padronizados: a revisão do conversor reconverte sozinha.

Um lake gravado antes da revisão (nomes como ``" Valor Pago "`` ou
``"Valor  da Multa"``) é regravado no ``convert`` seguinte, sem ``--force``, nos
datasets que a revisão atinge e só neles; os demais ficam como estão.
"""

from __future__ import annotations

import hashlib
import json
import re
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
PRORROGACOES = "prorrogacoes-815"
MULTAS_CSV = (
    "Status Processo;Vencimento ; Valor da Multa ;{multa};Número\n"
    "Pago;10/01/2022;R$ 5.000,00;R$ 7.000,00;{n}\n"
)
PRORROGACOES_CSV = (
    "Bloco;Contrato;Operador;Etapa Prorrogada ;PAD;Efetivação da Prorrogação\n"
    "ES-M-671;ES-M-671_R11;Petrobras;1 e 2 PE;;11/03/2021\n"
)
#: Os datasets de ``REVISAO_DO_CONVERSOR`` antes da revisão 2 (todos na 1).
REVISAO_ANTERIOR = dict.fromkeys(
    (
        "fiscalizacao-conteudo-local",
        "movimentacao-derivados-aviacao-vendas-uf-atual",
        "movimentacao-derivados-lubrificante-anexo-b",
        "movimentacao-derivados-solvente-vendas-distribuidor-uf-atual",
        "movimentacao-derivados-trr-vendas-distribuidor-uf-atual",
        "multas",
        "pdi",
        "preco_referencia_petroleo",
        "processos-sancionadores",
        "prorrogacoes-815",
        "rodadas",
    ),
    1,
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
    # 2022 escreve a coluna com dois espaços no meio, 2023 com um
    colunas = {2022: " Valor  da Multa Aplicada ", 2023: "Valor da Multa Aplicada"}
    for ano, multa in colunas.items():
        _escreve(
            raw / _GROUP_DIRS[MULTAS] / f"multas-{ano}@20261101.csv",
            MULTAS_CSV.format(n=ano, multa=multa),
        )
    _escreve(
        raw / _GROUP_DIRS[PRORROGACOES] / f"{PRORROGACOES}_2023-02.csv",
        PRORROGACOES_CSV,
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
    assert resultado.converted == 4


def _lake_da_revisao_anterior(
    bruto: Path, lake: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Grava o lake como o conversor da revisão 1: pontas cortadas, meio intacto."""
    with monkeypatch.context() as antigo:
        antigo.setattr(lake_mod, "REVISAO_DO_CONVERSOR", REVISAO_ANTERIOR)
        antigo.setattr(reader_mod, "_SPACE_RUN", re.compile(r"(?!)"))
        resultado = converter.convert(bruto, lake)
    assert resultado.errors == []
    assert resultado.converted == 4


def test_lake_com_nomes_antigos_e_regravado_so_nos_datasets_da_revisao(
    bruto: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    lake = tmp_path / "lake"
    _lake_antigo(bruto, lake, monkeypatch)
    # com o contrato de colunas, as pontas e os espaços repetidos do cabeçalho da
    # fonte não chegam ao Parquet: o nome do lake é o do contrato
    assert {"data_vencimento", "valor_multa"} <= _colunas(lake, MULTAS)
    assert _revisao(lake, MULTAS) == {None}
    glp_antes = _impressoes(lake, GLP)

    resultado = converter.convert(bruto, lake)  # sem force

    assert resultado.errors == []
    assert resultado.converted == 3  # os dois anos de multas e as prorrogações
    assert resultado.skipped == 1  # o GLP não declara revisão
    colunas = _colunas(lake, MULTAS)
    assert {"data_vencimento", "valor_multa"} <= colunas
    assert not {c for c in colunas if c != c.strip()}
    assert _revisao(lake, MULTAS) == {"2"}
    assert _revisao(lake, PRORROGACOES) == {"1"}
    assert _impressoes(lake, GLP) == glp_antes
    assert _revisao(lake, GLP) == {None}

    # estável: a segunda conversão não regrava mais nada
    de_novo = converter.convert(bruto, lake)
    assert (de_novo.converted, de_novo.skipped) == (0, 4)


def test_lake_da_revisao_1_regrava_so_os_datasets_com_espaco_no_meio(
    bruto: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    lake = tmp_path / "lake"
    _lake_da_revisao_anterior(bruto, lake, monkeypatch)
    # o contrato casa os dois cabeçalhos (um ou dois espaços no meio) com a mesma coluna
    assert "valor_multa_aplicada" in _colunas(lake, MULTAS)
    assert _revisao(lake, MULTAS) == {"1"}
    arquivos_multas = sorted((lake / "anp" / MULTAS).rglob("*.parquet"))
    assert len(arquivos_multas) == 2  # uma partição por ano
    prorrogacoes_antes = _impressoes(lake, PRORROGACOES)
    glp_antes = _impressoes(lake, GLP)

    resultado = converter.convert(bruto, lake)  # sem force

    assert resultado.errors == []
    assert resultado.converted == 2  # todas as partições de multas, e só elas
    assert resultado.skipped == 2  # prorrogações (revisão 1, sem espaço no meio) e GLP
    colunas = _colunas(lake, MULTAS)
    assert "valor_multa_aplicada" in colunas
    assert not {c for c in colunas if re.search(r"\s{2,}", c)}
    assert _revisao(lake, MULTAS) == {"2"}
    assert _impressoes(lake, PRORROGACOES) == prorrogacoes_antes
    assert _revisao(lake, PRORROGACOES) == {"1"}
    assert _impressoes(lake, GLP) == glp_antes

    de_novo = converter.convert(bruto, lake)
    assert (de_novo.converted, de_novo.skipped) == (0, 4)


def test_datasets_que_a_revisao_1_nao_declarava_entram_na_revisao_2(
    bruto: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Os que a revisão 1 não declarava (lake sem revisão) entram direto na 2."""
    novos = set(REVISAO_DO_CONVERSOR) - set(REVISAO_ANTERIOR)
    assert novos == {
        "movimentacao-derivados-logistica-abastecimento-nacional",
        "movimentacao-derivados-logistica-vendas-congeneres",
        "movimentacao-derivados-logistica-vendas-mercado",
    }
    assert {REVISAO_DO_CONVERSOR[d] for d in novos} == {2}


def test_lake_ja_gravado_com_a_revisao_nao_e_regravado(
    bruto: Path, tmp_path: Path
) -> None:
    lake = tmp_path / "lake"
    primeira = converter.convert(bruto, lake)
    assert (primeira.converted, primeira.skipped) == (4, 0)
    assert _revisao(lake, MULTAS) == {"2"}
    segunda = converter.convert(bruto, lake)
    assert (segunda.converted, segunda.skipped) == (0, 4)


def test_revisao_vale_so_para_datasets_que_o_conversor_grava() -> None:
    declarados = set(converter.datasets())
    assert set(REVISAO_DO_CONVERSOR) <= declarados
    assert len(REVISAO_DO_CONVERSOR) == 14
    assert set(REVISAO_DO_CONVERSOR.values()) == {1, 2}
    assert {d for d, r in REVISAO_DO_CONVERSOR.items() if r == 2} == {
        "fiscalizacao-conteudo-local",
        "movimentacao-derivados-logistica-abastecimento-nacional",
        "movimentacao-derivados-logistica-vendas-congeneres",
        "movimentacao-derivados-logistica-vendas-mercado",
        "multas",
        "rodadas",
    }
