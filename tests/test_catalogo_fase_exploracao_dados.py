"""Arquivo de dados do catálogo da fase de exploração."""

from __future__ import annotations

import pytest

from anp_fetcher.catalog_fase_exploracao import _ler_urls

_CAB = "grupo\tano\tmes\tcaminho\n"


def test_ler_urls_devolve_na_ordem_do_arquivo() -> None:
    texto = _CAB + "b\t2026\t2\tx.csv\na\t2026\t1\ty-csv\n"
    assert list(_ler_urls(texto).items()) == [
        (("b", 2026, 2), "x.csv"),
        (("a", 2026, 1), "y-csv"),
    ]


@pytest.mark.parametrize(
    "texto",
    [
        "",
        "grupo\tano\n",
        _CAB + "a\t2026\t1\n",
        _CAB + "a\t2026\t1\t x.csv\n",
        _CAB + "a\t2026\t13\tx.csv\n",
        _CAB + "a\tdois\t1\tx.csv\n",
        _CAB + "a\t2026\t1\tx.xlsx\n",
        _CAB + "a\t2026\t1\tx.csv\na\t2026\t1\ty.csv\n",
    ],
)
def test_ler_urls_recusa_arquivo_malformado(texto: str) -> None:
    with pytest.raises(ValueError, match="catalog_fase_exploracao.tsv"):
        _ler_urls(texto)
