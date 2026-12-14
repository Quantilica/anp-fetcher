"""``pdi-unidades-pesquisa``: o servidor entrega o ``.xlsx`` como CSV em texto."""

import http.server
import threading
from collections.abc import Iterator
from pathlib import Path

import pytest

from anp_fetcher.catalog import list_datasets
from anp_fetcher.plugin import fetcher

# Cabeçalho e linhas como o arquivo real: ISO-8859-1, ponto e vírgula, CRLF.
_CSV = (
    "Nº CRED.;UF;ÁREA;TEMA;SUBTEMA\r\n"
    "0001/2013;SP;EXPLORAÇÃO E PRODUÇÃO;PRODUÇÃO;AUTOMAÇÃO\r\n"
    "0002/2013;RJ;ABASTECIMENTO;REFINO;CATÁLISE\r\n"
).encode("latin-1")


class _Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        self.send_response(200)
        self.send_header("Content-Type", "text/csv")
        self.send_header("Content-Length", str(len(_CSV)))
        self.end_headers()
        self.wfile.write(_CSV)

    do_HEAD = do_GET  # noqa: N815

    def log_message(self, *args: object) -> None:
        pass


@pytest.fixture
def url_csv_como_xlsx() -> Iterator[str]:
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), _Handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}/dados-abertos-unidades-pesquisa-area-tema-subtema.xlsx"
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def _entry_unidades_pesquisa() -> dict:
    return dict(
        next(e for e in list_datasets("pdi") if e["id"] == "pdi-unidades-pesquisa")
    )


def test_catalogo_grava_o_csv_como_csv():
    entry = _entry_unidades_pesquisa()
    assert entry["url"].endswith("unidades-pesquisa-area-tema-subtema.xlsx")
    assert entry["ext"] == "csv"


def test_download_aceita_csv_servido_com_url_xlsx(
    tmp_path: Path, url_csv_como_xlsx: str
):
    entry = _entry_unidades_pesquisa()
    entry["url"] = url_csv_como_xlsx
    saved = fetcher.download_entry(entry, tmp_path)
    assert saved.suffix == ".csv"
    assert saved.read_bytes() == _CSV


def test_download_com_nome_xlsx_recusa_o_csv(tmp_path: Path, url_csv_como_xlsx: str):
    """Regressão: com ext xlsx o ZIP inválido derrubava a coleta todo dia."""
    entry = _entry_unidades_pesquisa()
    entry["url"] = url_csv_como_xlsx
    entry["ext"] = "xlsx"
    with pytest.raises(Exception, match="(?i)zip"):
        fetcher.download_entry(entry, tmp_path)


def test_leitor_le_o_download_como_csv(tmp_path: Path, url_csv_como_xlsx: str):
    pytest.importorskip("polars")
    from anp_fetcher.reader import read_file
    from anp_fetcher.wrangling import spec_for

    entry = _entry_unidades_pesquisa()
    entry["url"] = url_csv_como_xlsx
    saved = fetcher.download_entry(entry, tmp_path)
    df = read_file(saved, spec_for("pdi", "pdi-unidades-pesquisa"))
    assert df.height == 2
    assert df.columns == ["Nº CRED.", "UF", "ÁREA", "TEMA", "SUBTEMA"]
    assert df["SUBTEMA"].to_list() == ["AUTOMAÇÃO", "CATÁLISE"]
