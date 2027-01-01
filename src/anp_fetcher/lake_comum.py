"""Constantes, logger, contratos e os itens do roteamento.

Parte de :mod:`anp_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import functools
import logging
from dataclasses import dataclass
from pathlib import Path

from quantilica.analytics.lake_comum import load_packaged_contract
from quantilica.analytics.schema import DataContract

SOURCE_ID = "anp"

logger = logging.getLogger("anp_fetcher.lake")


CONTRACTS_PACKAGE = "anp_fetcher"


@functools.cache
def contrato(dataset_id: str) -> DataContract:
    """Contrato de colunas empacotado de ``dataset_id`` (em cache).

    O contrato é ``contratos/<dataset_id>.columns.toml`` dentro do pacote, lido por
    :mod:`importlib.resources` para valer também a partir de uma wheel.

    Raises:
        FileNotFoundError: O dataset não tem contrato empacotado.
        ContratoInvalido: O contrato quebra as regras de um contrato tipado.
    """
    return load_packaged_contract(CONTRACTS_PACKAGE, dataset_id)


@dataclass(frozen=True)
class Routed:
    """Um arquivo bruto (ou um membro dele) e o dataset/partição que ``convert`` dá."""

    path: Path
    dataset_id: str
    partition_keys: list[str]
    partition_values: dict[str, str]
    #: membro do ZIP que este item converte; ``None`` = arquivo todo
    member: str | None = None
    #: nome do membro no ``file_key``, único dentro do ZIP (``None`` = ``member``)
    key_name: str | None = None
    #: colunas literais acrescentadas ao Parquet (nome, valor): o que só o nome do
    #: membro diz (``ambiente`` mar/terra/presal)
    literals: tuple[tuple[str, str], ...] = ()
    #: motivo de o item ficar fora do lake (membro sem tabela declarada): ``convert``
    #: avisa e segue, sem erro nem dataset novo
    ignored: str | None = None
    #: ``file_key`` com que o Parquet é gravado, quando não é o do arquivo: o semestre
    #: legado (``-01``) grava como o de hoje (``-S1``); ``None`` = o ``file_key`` do
    #: arquivo (ou o do membro, ver ``key_name``)
    canonical_key: str | None = None
    #: período do nome que não existe (mês 13, semestre 3): ``convert`` conta como erro
    #: do arquivo e não grava nada; o inventário o mantém "esperado", para a auditoria
    #: apontar a lacuna em vez de a partição sair com um valor sem sentido
    error: str | None = None


@dataclass(frozen=True)
class _Plan:
    """Um arquivo bruto ou um membro dele, antes de escolher o dataset."""

    path: Path
    keys: list[str]
    vals: dict[str, str]
    member: str | None = None
    key_name: str | None = None
    literals: tuple[tuple[str, str], ...] = ()
    #: dataset próprio da tabela (ZIP com layouts diferentes); ``None`` = do grupo
    table: str | None = None
    ignored: str | None = None
    error: str | None = None
