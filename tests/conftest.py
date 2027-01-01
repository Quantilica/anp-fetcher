"""Guarda da suíte: nenhum teste pode deixar ``quantilica_extract_*`` no temp.

``decompress_archive()`` sem ``output_dir`` cria a pasta com ``mkdtemp`` e deixa a
remoção para o chamador; quem esquece vaza disco (em produção, RAM do ``/tmp``).
A fixture abaixo isola o ``TMPDIR`` da sessão numa pasta própria (assim o lixo de
outros processos no ``/tmp`` real não conta) e, ao fim, falha a suíte se sobrou
alguma raiz ``quantilica_extract_*``. A falha é um erro de teardown, que
``pytest-xdist`` repete em cada worker (cada um tem a sua pasta) e que deixa o
código de saída diferente de zero.
"""

from __future__ import annotations

import dataclasses
import functools
import tempfile
from collections.abc import Iterator
from pathlib import Path

import pytest

from .lake_modulos import remendar

PREFIXO_EXTRACAO = "quantilica_extract_"


@pytest.fixture(scope="session", autouse=True)
def guarda_extracao_sem_residuo(
    tmp_path_factory: pytest.TempPathFactory,
) -> Iterator[Path]:
    pasta = tmp_path_factory.mktemp("tmpdir_sessao")
    original = tempfile.tempdir
    mp = pytest.MonkeyPatch()
    mp.setenv("TMPDIR", str(pasta))
    mp.setattr(tempfile, "tempdir", None)
    try:
        yield pasta
    finally:
        mp.undo()
        tempfile.tempdir = original
    sobras = sorted(p.name for p in pasta.glob(f"{PREFIXO_EXTRACAO}*"))
    if sobras:
        pytest.fail(
            f"{len(sobras)} pasta(s) {PREFIXO_EXTRACAO}* ficaram no TMPDIR da "
            f"sessão ({pasta}): {', '.join(sobras[:10])}"
            f"{' ...' if len(sobras) > 10 else ''}. Use extracted_archive() ou "
            "remova a raiz da extração.",
            pytrace=False,
        )


@pytest.fixture(autouse=True)
def sem_rede_na_descoberta_do_shpc(
    monkeypatch: pytest.MonkeyPatch,
) -> Iterator[None]:
    """Nenhum teste consulta a página da ANP: a descoberta cai para a URL presumida.

    Os testes de ``anp_fetcher.discover`` trocam ``_download_page`` pela fixture salva.
    """
    from anp_fetcher import discover

    def _sem_rede(client: object, url: str) -> str:
        raise OSError("sem rede nos testes")

    discover.reset_cache()
    monkeypatch.setattr(discover, "_download_page", _sem_rede)
    yield
    discover.reset_cache()


@pytest.fixture(autouse=True)
def contrato_leniente(
    request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Os testes de roteamento e de limpeza usam planilhas sintéticas de poucas colunas.

    Com o contrato de colunas de verdade (``colunas_extras = "erro"``), uma coluna que o
    contrato não declara derruba o arquivo, e esses testes não olham os tipos. Aqui o
    contrato de cada dataset é o empacotado, mas deixa passar as colunas extras (como
    texto). Os testes de tipos (``tests/test_lake_tipado.py``) usam o contrato estrito:
    marque com ``@pytest.mark.contrato_estrito``.
    """
    if request.node.get_closest_marker("contrato_estrito"):
        return
    from anp_fetcher import lake

    original = lake.contrato.__wrapped__

    @functools.cache
    def leniente(dataset_id: str):  # type: ignore[no-untyped-def]
        return dataclasses.replace(
            original(dataset_id), colunas_extras="manter_normalizada"
        )

    remendar(monkeypatch, "contrato", leniente)
