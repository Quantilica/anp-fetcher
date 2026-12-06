"""O servidor da ANP não informa data: o sidecar declara a procedência "coleta"."""

from __future__ import annotations

import inspect
import io
import zipfile

import httpx2
import pytest
from quantilica.cli.sdk import FetcherApp
from quantilica.core.http import HttpClient

from anp_fetcher.catalog import list_datasets
from anp_fetcher.plugin import fetcher

_NOVO = hasattr(FetcherApp, "default_modified_source") and (
    "modified_source" in inspect.signature(HttpClient.download_with_manifest).parameters
)


def test_declara_a_procedencia_padrao() -> None:
    assert fetcher.default_modified_source == "coleta"


@pytest.mark.skipif(not _NOVO, reason="exige quantilica-cli/core com a procedência")
def test_sidecar_registra_coleta_sem_data(tmp_path) -> None:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as zf:
        zf.writestr("dados.csv", "a;b\n1;2\n")
    payload = buf.getvalue()

    def handler(request: httpx2.Request) -> httpx2.Response:
        return httpx2.Response(
            200,
            content=payload,
            headers={"Content-Type": "application/zip"},
        )

    entry = next(e for e in list_datasets("ppg") if e["year"] == 2023)
    entry = {**entry, "ext": "zip"}
    original = fetcher.client
    fetcher.client = HttpClient(attempts=1, transport=httpx2.MockTransport(handler))
    try:
        out = fetcher.download_entry(entry, tmp_path, force=True)
    finally:
        fetcher.client = original
    from quantilica.core.manifests import read_sidecar_source_meta

    meta = read_sidecar_source_meta(out)
    assert meta is not None
    assert meta.last_modified is None
    assert meta.modified_source == "coleta"
