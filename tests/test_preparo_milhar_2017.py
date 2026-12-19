"""Quantidade de 2017 do histórico de vendas de líquidos: milhar sem decimal."""

from __future__ import annotations

import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")
import polars as pl  # noqa: E402
from quantilica.analytics.lake import scan_dataset  # noqa: E402

from anp_fetcher.lake import SOURCE_ID, converter  # noqa: E402
from anp_fetcher.preparo import corrigir_milhar_vendas_2017  # noqa: E402
from anp_fetcher.storage import _GROUP_DIRS  # noqa: E402

DATASET = "movimentacao-derivados-liquidos-vendas-historico"
CABECALHO = (
    "Ano;Mês;Agente Regulado;Código do Produto;Nome do Produto;"
    "Quantidade de Produto (mil m³)\n"
)


def _quadro(anos: list[str], quantidades: list[str]) -> pl.DataFrame:
    return pl.DataFrame(
        {"Ano": anos, "Quantidade de Produto (mil m³)": quantidades, "Mês": ["1"] * 3}
    )


def test_2017_com_milhar_vira_decimal_sem_perder_valor() -> None:
    frame = _quadro(["2017", "2017", "2017"], ["15.625.000", "169.258.381", "0.015000"])
    saida = corrigir_milhar_vendas_2017(DATASET, frame)
    assert saida["Quantidade de Produto (mil m³)"].to_list() == [
        "15.625000",
        "169.258381",
        "0.015000",
    ]


def test_so_atua_em_2017_e_so_no_dataset_do_historico() -> None:
    frame = _quadro(["2016", "2018", "2017"], ["1.149.000", "1.149.000", "-0.5"])
    saida = corrigir_milhar_vendas_2017(DATASET, frame)
    assert saida["Quantidade de Produto (mil m³)"].to_list() == [
        "1.149.000",
        "1.149.000",
        "-0.5",
    ]
    outro = corrigir_milhar_vendas_2017(
        "movimentacao-derivados-liquidos-vendas-atual", frame
    )
    assert outro.equals(frame)


def test_regex_estrita_nao_toca_decimais_vazios_nem_milhar_de_um_grupo() -> None:
    quantidades = ["96,459", "1.234", "0.999500", "", "12.34.567", "1.2345.000"]
    frame = pl.DataFrame(
        {
            "Ano": ["2017"] * len(quantidades),
            "Quantidade de Produto (mil m³)": quantidades,
        }
    )
    saida = corrigir_milhar_vendas_2017(DATASET, frame)
    assert saida["Quantidade de Produto (mil m³)"].to_list() == quantidades


def test_valor_negativo_em_milhar_mantem_o_sinal() -> None:
    frame = _quadro(["2017"] * 3, ["-2.500.000", "-0.250000", "1.000.000"])
    saida = corrigir_milhar_vendas_2017(DATASET, frame)
    assert saida["Quantidade de Produto (mil m³)"].to_list() == [
        "-2.500000",
        "-0.250000",
        "1.000000",
    ]


def test_conversao_do_zip_le_2017_sem_nulos_e_o_total_fecha(tmp_path: Path) -> None:
    pasta = tmp_path / "raw" / _GROUP_DIRS["movimentacao-derivados"]
    pasta.mkdir(parents=True)
    with zipfile.ZipFile(pasta / "mdpg-liquidos@20261202.zip", "w") as zf:
        zf.writestr(
            "Liquidos_Vendas_Historico_2007_a_2017.csv",
            CABECALHO
            + "2016;1;A;1;Etanol;15,625000\n"
            + "2017;1;A;1;Etanol;15.625.000\n"
            + "2017;1;B;1;Etanol;169.258.381\n"
            + "2017;2;B;1;Etanol;0.015000\n"
            + "2017;3;B;1;Etanol;-0.250000\n"
            + "2017;4;B;1;Etanol;1.000.000\n",
        )
        # dois membros de dados: cada um é uma tabela (um membro só vira o ZIP inteiro)
        zf.writestr(
            "Liquidos_Vendas_Atual.csv",
            "Ano;Mês;Agente Regulado;Código do Produto;Nome do Produto;"
            "Descrição do Produto;UF Origem;Quantidade de Produto (mil m³)\n"
            "2024;1;A;1;Etanol;E;RJ;1,5\n",
        )
    res = converter.convert(tmp_path / "raw", tmp_path / "lake")
    assert res.errors == [], res.errors
    todos = scan_dataset(tmp_path / "lake" / SOURCE_ID / DATASET).collect()
    assert todos["quantidade_produto"].null_count() == 0
    por_ano = {
        a: round(v, 6)
        for a, v in todos.group_by("ano")
        .agg(pl.col("quantidade_produto").sum())
        .iter_rows()
    }
    assert por_ano == {
        2016: 15.625,
        2017: round(15.625 + 169.258381 + 0.015 - 0.25 + 1.0, 6),
    }
