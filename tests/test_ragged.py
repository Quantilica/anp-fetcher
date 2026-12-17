"""Reparo sem perda de linhas com campos a mais ou inteiras entre aspas."""

from __future__ import annotations

import csv
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")
import polars as pl  # noqa: E402

from anp_fetcher.lake import converter  # noqa: E402
from anp_fetcher.ragged import repair_ragged_csv  # noqa: E402
from anp_fetcher.storage import _GROUP_DIRS  # noqa: E402

GRUPO = "prorrogacoes-815"
CABECALHO = "Bloco,Contrato,Operador,Etapa,Efetivacao\n"


def _boas(n: int) -> str:
    return "".join(
        f"A-{i} e B-{i},C-{i},Op{i % 4},PAD {i}-X,2020-01-{i % 28 + 1:02d} 00:00:00\n"
        for i in range(n)
    )


def _bruto(tmp_path: Path, texto: str) -> Path:
    raw = tmp_path / "raw"
    pasta = raw / _GROUP_DIRS[GRUPO]
    pasta.mkdir(parents=True)
    (pasta / f"{GRUPO}_2023-10@20261202.csv").write_text(texto, encoding="utf-8")
    return raw


def _lido(lake: Path) -> pl.DataFrame:
    (arquivo,) = lake.rglob("*.parquet")
    return pl.read_parquet(arquivo)


def test_separador_sem_aspas_em_texto_e_linha_inteira_entre_aspas(
    tmp_path: Path,
) -> None:
    """Nada é cortado: o texto com vírgula fica inteiro e a linha entre aspas separa."""
    texto = (
        CABECALHO
        + _boas(60)
        + "X-1, X-2 e X-3,C-9,Op1,PAD 9-X,2020-02-01 00:00:00\n"
        + '"Y-1 e Y-2,C-8,Op2,""PAD 1-A, 2-B e 3-C"",2020-02-02 00:00:00"\n'
        + _boas(60)
    )
    result = converter.convert(
        _bruto(tmp_path, texto), tmp_path / "lake", datasets=[GRUPO]
    )
    assert (result.converted, result.errors) == (1, [])
    df = _lido(tmp_path / "lake")
    assert df.height == 122
    linhas = {r["nome_bloco"]: r for r in df.iter_rows(named=True)}
    mista = linhas["X-1, X-2 e X-3"]
    # Etapa e Efetivacao não são cabeçalhos do contrato: vêm como texto (leniente)
    assert (mista["nome_contrato"], mista["nome_operador"], mista["etapa"]) == (
        "C-9",
        "Op1",
        "PAD 9-X",
    )
    quebrada = linhas["Y-1 e Y-2"]
    assert (quebrada["nome_contrato"], quebrada["etapa"]) == (
        "C-8",
        "PAD 1-A, 2-B e 3-C",
    )
    assert quebrada["efetivacao"] == "2020-02-02 00:00:00"


def test_texto_a_mais_nao_cai_em_coluna_de_data(tmp_path: Path) -> None:
    """Campo a mais que só caberia numa coluna de data não é reunido: segue o erro."""
    texto = CABECALHO + _boas(30) + "A-1,C-1,Op1,PAD,2020-01-01,SOBRA\n" + _boas(30)
    result = converter.convert(
        _bruto(tmp_path, texto), tmp_path / "lake", datasets=[GRUPO]
    )
    assert result.converted == 0
    assert "mais campos que o cabeçalho" in result.errors[0]


def _repara(tmp_path: Path, texto: str, **kw: object) -> tuple[object, str]:
    src, dest = tmp_path / "in.csv", tmp_path / "out.csv"
    src.write_text(texto, encoding="utf-8", newline="")
    stats = repair_ragged_csv(src, dest, encoding="utf-8", separator=",", **kw)  # type: ignore[arg-type]
    return stats, dest.read_bytes().decode("utf-8") if dest.exists() else ""


def test_campos_vazios_a_mais_no_fim_sao_aparados(tmp_path: Path) -> None:
    texto = CABECALHO + _boas(10) + "A-1,C-1,Op1,PAD,2020-01-01 00:00:00,,\n"
    stats, saida = _repara(tmp_path, texto)
    assert stats is not None and stats.trimmed == 1  # type: ignore[attr-defined]
    assert saida.splitlines()[-1] == "A-1,C-1,Op1,PAD,2020-01-01 00:00:00"


def test_linhas_certas_e_finais_de_linha_passam_inalterados(tmp_path: Path) -> None:
    texto = (CABECALHO + _boas(10) + "A,B, C,D,2020-01-01 00:00:00\n").replace(
        "\n", "\r\n"
    )
    stats, saida = _repara(tmp_path, texto)
    assert stats is not None and not stats.changed  # type: ignore[attr-defined]
    assert saida == texto


def test_ambiguidade_conta_e_vale_a_coluna_mais_a_esquerda(tmp_path: Path) -> None:
    texto = CABECALHO + _boas(30) + "A, B,C,Op1,PAD,2020-01-01 00:00:00\n"
    stats, saida = _repara(tmp_path, texto)
    assert stats is not None
    assert (stats.merged, stats.ambiguous) == (1, 1)  # type: ignore[attr-defined]
    ultima = next(csv.reader([saida.splitlines()[-1]]))
    assert ultima == ["A, B", "C", "Op1", "PAD", "2020-01-01 00:00:00"]


def test_ambiguidade_demais_nao_refaz_o_arquivo(tmp_path: Path) -> None:
    texto = CABECALHO + _boas(10) + "A, B,C,Op1,PAD,2020-01-01 00:00:00\n" * 5
    stats, _ = _repara(tmp_path, texto)
    assert stats is None
