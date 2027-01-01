"""As fachadas ``anp_fetcher.lake`` e ``anp_fetcher.reader`` e os seus módulos."""

from __future__ import annotations

import importlib
from typing import Any

import pytest

LAKE = (
    "lake",
    "lake_arquivos",
    "lake_comum",
    "lake_datasets",
    "lake_limpeza",
    "lake_materializa",
    "lake_periodos",
    "lake_registro",
    "lake_valores",
    "lake_zip",
)
READER = (
    "reader",
    "reader_arquivos",
    "reader_cabecalho",
    "reader_codificacao",
    "reader_comum",
    "reader_csv",
    "reader_datas",
    "reader_excel",
    "reader_paineis",
    "reader_tabela",
)


def remendar(
    monkeypatch: pytest.MonkeyPatch,
    nome: str,
    valor: Any,
    familia: tuple[str, ...] = LAKE,
) -> None:
    """Troca ``nome`` em todo módulo da ``familia`` que o tem.

    Cada módulo enxerga os próprios globais: trocar só na fachada não muda o que o
    código dos outros chama.
    """
    modulos = [importlib.import_module(f"anp_fetcher.{m}") for m in familia]
    donos = [m for m in modulos if nome in vars(m)]
    assert donos, nome
    for modulo in donos:
        monkeypatch.setattr(modulo, nome, valor)
