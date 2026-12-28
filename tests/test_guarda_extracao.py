"""A guarda de sessão (``conftest.py``) confere as sobras ``quantilica_extract_*``.

Este teste de propósito não isola o ``TMPDIR`` (como faz
``test_extracao_sem_residuo.py``): usa o da sessão, e a guarda falha a suíte ao fim
se a conversão do ZIP com subpasta deixar a raiz da extração para trás.
"""

from __future__ import annotations

import tempfile
import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

from anp_fetcher.lake import converter  # noqa: E402
from anp_fetcher.storage import _GROUP_DIRS  # noqa: E402

HEADER = "Estado;Bacia;Nome Poço;Período;Óleo (bbl/dia)"
LINHAS = "\n".join(f"BA;Recôncavo;P-{i}-BA;2005/01;{i},5" for i in range(3))


def test_lake_zip_com_subpasta_no_temp_da_sessao(
    tmp_path: Path, guarda_extracao_sem_residuo: Path
) -> None:
    assert Path(tempfile.gettempdir()) == guarda_extracao_sem_residuo
    raw = tmp_path / "raw" / _GROUP_DIRS["producao-poco-abertos"]
    raw.mkdir(parents=True)
    with zipfile.ZipFile(raw / "producao-poco-da_2005@20261105.zip", "w") as zf:
        zf.writestr("2005/2005_producao_mar.csv", f"{HEADER}\n{LINHAS}\n")
    res = converter.convert(tmp_path / "raw", tmp_path / "lake")
    assert not res.errors, res.errors
    assert res.converted == 1
