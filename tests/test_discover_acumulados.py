"""O ``sync`` baixa o nome que a página publica para os arquivos acumulados.

Sem rede: a página é um HTML sintético com os links do catálogo (um deles renomeado) e
o servidor, um ``httpx2.MockTransport``.
"""

from __future__ import annotations

import datetime as dt
import logging
from pathlib import Path
from typing import Any

import httpx2
import pytest
from quantilica.core.exceptions import FetchError
from quantilica.core.http import HttpClient, HttpStatusError
from quantilica.core.retry import RetryError

from anp_fetcher import discover as d
from anp_fetcher import plugin
from anp_fetcher.acumulados import _accumulated_id, resolve_accumulated
from anp_fetcher.catalog import list_datasets
from anp_fetcher.plugin import fetcher
from anp_fetcher.storage import DataRepository

GRUPO = "vdpb-abertos"
ALVO = "vdpb-a-combustiveis-m3"
BASE = "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos"


@pytest.fixture(autouse=True)
def _cache_limpo():
    d.reset_cache()
    yield
    d.reset_cache()


def _catalogo() -> list[Any]:
    return list_datasets(GRUPO)


def _entrada(id_: str = ALVO) -> Any:
    return next(e for e in _catalogo() if e["id"] == id_)


def _renomeado(url: str, fim: int = 2027) -> str:
    return url.replace("-2025.", f"-{fim}.")


def _pagina(trocas: dict[str, str] | None = None, *, sem: set[str] | None = None):
    """HTML com os links acumulados do grupo; ``trocas`` (id -> URL) e ``sem`` (ids)."""
    trocas, sem = trocas or {}, sem or set()
    links = [
        trocas.get(e["id"], e["url"])
        for e in _catalogo()
        if e["id"] not in sem and d._accumulated_key(e["url"])
    ]
    return "<ul>" + "".join(f'<li><a href="{u}">x</a></li>' for u in links) + "</ul>"


def _com_pagina(monkeypatch: pytest.MonkeyPatch, html: str | Exception) -> list[str]:
    baixadas: list[str] = []

    def baixa(client: object, url: str) -> str:
        baixadas.append(url)
        if isinstance(html, Exception):
            raise html
        return html

    monkeypatch.setattr(d, "_download_page", baixa)
    return baixadas


def _descobertas() -> dict[str, Any]:
    return {e["id"]: e for e in plugin.list_datasets_descoberto(GRUPO)}


# --- (a) página com nome novo ------------------------------------------------------


def test_pagina_com_o_ano_novo_vira_o_endereco_da_entrada(monkeypatch):
    antigo = _entrada()
    novo = _renomeado(antigo["url"])
    _com_pagina(monkeypatch, _pagina({ALVO: novo}))
    achada = _descobertas()[ALVO]
    assert achada["url"] == novo
    # o nome do catálogo (confirmado) fica de reserva; os palpites com ano final
    # que a página não publica caem
    assert achada["fallback_urls"] == [antigo["url"]]
    # o que dá o nome do arquivo guardado e a chave do lake não muda
    for campo in ("id", "base_id", "group", "year", "semester", "month", "ext", "name"):
        assert achada[campo] == antigo[campo]


def test_so_a_entrada_renomeada_muda(monkeypatch):
    _com_pagina(monkeypatch, _pagina({ALVO: _renomeado(_entrada()["url"])}))
    achadas = _descobertas()
    for id_, entrada in {e["id"]: e for e in _catalogo()}.items():
        if id_ == ALVO:
            continue
        assert achadas[id_]["url"] == entrada["url"]
        if d._accumulated_key(entrada["url"]):
            # confirmada pela página: os palpites que ela não lista caem
            assert achadas[id_].get("fallback_urls", []) == []
        else:
            assert achadas[id_].get("fallback_urls") == entrada.get("fallback_urls")
    assert len(achadas) == len(_catalogo())


def test_resolve_so_o_que_tem_o_mesmo_ano_inicial(monkeypatch):
    # a página lista o intervalo de outro início (``2000-2027`` no lugar de
    # ``1990-2025``): não é este arquivo, e o nome do catálogo fica
    antigo = _entrada()["url"]
    outro = antigo.replace("-1990-2025.", "-2000-2027.")
    _com_pagina(monkeypatch, _pagina({ALVO: outro}))
    assert _descobertas()[ALVO]["url"] == antigo


def test_mais_de_um_nome_novo_vale_o_de_maior_ano_final(monkeypatch):
    antigo = _entrada()["url"]
    html = _pagina({ALVO: _renomeado(antigo, 2026)}).replace(
        "</ul>", f'<li><a href="{_renomeado(antigo, 2027)}">x</a></li></ul>'
    )
    _com_pagina(monkeypatch, html)
    assert _descobertas()[ALVO]["url"] == _renomeado(antigo, 2027)


# --- (b) página igual ao catálogo --------------------------------------------------


def test_pagina_igual_ao_catalogo_nao_muda_o_endereco(monkeypatch):
    _com_pagina(monkeypatch, _pagina())
    achadas = _descobertas()
    for entrada in _catalogo():
        assert achadas[entrada["id"]]["url"] == entrada["url"]
    # nome que a página confirma dispensa o palpite de ano final mais novo
    assert "fallback_urls" not in achadas[ALVO]
    assert _entrada().get("fallback_urls"), "o catálogo ainda traz os palpites"


def test_pagina_e_lida_uma_vez_por_processo(monkeypatch):
    baixadas = _com_pagina(monkeypatch, _pagina())
    _descobertas()
    _descobertas()
    assert baixadas == [d.ACCUMULATED_PAGES[GRUPO]]


def test_list_nao_consulta_a_pagina(monkeypatch):
    baixadas = _com_pagina(monkeypatch, _pagina({ALVO: _renomeado(_entrada()["url"])}))
    with d.discovery_disabled():
        assert plugin.list_datasets_descoberto(GRUPO) == _catalogo()
    assert baixadas == []


def test_grupo_sem_acumulado_nao_consulta_a_pagina(monkeypatch):
    baixadas = _com_pagina(monkeypatch, _pagina())
    assert plugin.list_datasets_descoberto("royalties") == list_datasets("royalties")
    assert baixadas == []


# --- (c) página ilegível: o catálogo vale, com aviso ---------------------------------


def _avisos(caplog) -> list[str]:
    return [r.getMessage() for r in caplog.records if r.levelno >= logging.WARNING]


def test_pagina_fora_do_ar_fica_com_o_catalogo_e_avisa(monkeypatch, caplog):
    _com_pagina(monkeypatch, OSError("fora do ar"))
    with caplog.at_level(logging.WARNING, logger="anp_fetcher.acumulados"):
        achadas = plugin.list_datasets_descoberto(GRUPO)
    assert achadas == _catalogo()  # inclusive as reservas do catálogo
    (aviso,) = _avisos(caplog)
    assert "fora do ar" in aviso and GRUPO in aviso and "catálogo" in aviso


def test_falha_da_pagina_so_tenta_de_novo_depois_do_prazo(monkeypatch):
    baixadas = _com_pagina(monkeypatch, OSError("fora do ar"))
    agora = [100.0]
    monkeypatch.setattr(d, "_monotonic", lambda: agora[0])
    assert plugin.list_datasets_descoberto(GRUPO) == _catalogo()
    assert len(baixadas) == 1  # a falha
    agora[0] += d.FAILURE_RETRY_SECONDS - 1
    assert plugin.list_datasets_descoberto(GRUPO) == _catalogo()
    assert len(baixadas) == 1  # dentro do prazo: nenhuma chamada
    agora[0] += 2
    novo = _renomeado(_entrada()["url"])
    baixadas2 = _com_pagina(monkeypatch, _pagina({ALVO: novo}))
    # depois do prazo a página é lida de novo, e o nome dela é o que vale
    assert _descobertas()[ALVO]["url"] == novo
    assert baixadas2 == [d.ACCUMULATED_PAGES[GRUPO]]


@pytest.mark.parametrize("erro", [AssertionError, TypeError, KeyError, AttributeError])
def test_erro_de_programacao_na_leitura_da_pagina_sobe(monkeypatch, erro):
    _com_pagina(monkeypatch, erro("bug"))
    with pytest.raises(erro):
        plugin.list_datasets_descoberto(GRUPO)


@pytest.mark.parametrize(
    "erro",
    [OSError("x"), FetchError("x"), RetryError("x", attempts=2), ValueError("x")],
)
def test_falha_de_leitura_da_pagina_vira_aviso(monkeypatch, erro):
    _com_pagina(monkeypatch, erro)
    assert plugin.list_datasets_descoberto(GRUPO) == _catalogo()


@pytest.mark.parametrize(
    "html", ["", "<html><body>Acesso negado</body></html>", "<ul></ul>"]
)
def test_pagina_sem_nenhum_arquivo_do_grupo_e_ilegivel(monkeypatch, caplog, html):
    # resposta vazia, bloqueio ou layout novo não são "todos os nomes sumiram"
    _com_pagina(monkeypatch, html)
    with caplog.at_level(logging.WARNING, logger="anp_fetcher.acumulados"):
        assert plugin.list_datasets_descoberto(GRUPO) == _catalogo()
        plugin.list_datasets_descoberto(GRUPO)
    (aviso,) = _avisos(caplog)  # uma vez por processo
    assert "nenhum arquivo" in aviso and "catálogo" in aviso


def test_arquivo_que_a_pagina_nao_publica_fica_como_veio_do_catalogo_e_avisa(
    monkeypatch, caplog
):
    # a página lista os outros, mas nem este nem um irmão dele: ela não disse nada
    _com_pagina(monkeypatch, _pagina(sem={ALVO}))
    with caplog.at_level(logging.WARNING, logger="anp_fetcher.acumulados"):
        achadas = _descobertas()
    assert achadas[ALVO] == _entrada()  # mesma url, mesmas reservas, mesma ordem
    assert _entrada()["fallback_urls"]
    (aviso,) = _avisos(caplog)
    assert ALVO in aviso and "404" in aviso


def test_entrada_confirmada_perde_so_as_reservas_que_a_pagina_nao_lista(monkeypatch):
    _com_pagina(monkeypatch, _pagina())
    assert "fallback_urls" not in _descobertas()[ALVO]


def test_pagina_com_o_nome_antigo_e_um_mais_novo_vale_o_mais_novo(monkeypatch):
    antigo = _entrada()["url"]
    novo = _renomeado(antigo)
    html = _pagina().replace("</ul>", f'<li><a href="{novo}">x</a></li></ul>')
    _com_pagina(monkeypatch, html)
    achada = _descobertas()[ALVO]
    assert achada["url"] == novo
    assert achada["fallback_urls"][0] == antigo


def test_pagina_com_o_nome_antigo_e_um_menor_nao_anda_para_tras(monkeypatch):
    antigo = _entrada()["url"]
    menor = antigo.replace("-2025.", "-2024.")
    html = _pagina().replace("</ul>", f'<li><a href="{menor}">x</a></li></ul>')
    _com_pagina(monkeypatch, html)
    assert _descobertas()[ALVO]["url"] == antigo


def test_so_um_nome_menor_na_pagina_sem_o_do_catalogo_nao_resolve(monkeypatch):
    antigo = _entrada()["url"]
    menor = antigo.replace("-2025.", "-2024.")
    _com_pagina(monkeypatch, _pagina({ALVO: menor}))
    assert _descobertas()[ALVO] == _entrada()


def test_mesma_identidade_com_anos_finais_diferentes_so_a_mais_nova_troca():
    base = f"{BASE}/arquivos/x/serie-1990-"
    entradas = [
        {**_entrada(), "id": "a", "url": f"{base}2024.csv", "fallback_urls": []},
        {**_entrada(), "id": "b", "url": f"{base}2025.csv", "fallback_urls": []},
    ]
    novo = f"{base}2026.csv"
    achadas, confirmadas, nao_resolvidas = resolve_accumulated(entradas, [novo])
    # as duas não podem passar a apontar para o mesmo arquivo novo
    assert [e["url"] for e in achadas] == [f"{base}2024.csv", novo]
    assert achadas[1]["fallback_urls"] == [f"{base}2025.csv"]
    assert (confirmadas, nao_resolvidas) == (1, ["a"])


def test_catalogo_nao_repete_identidade_nos_grupos_acumulados():
    for grupo in d.ACCUMULATED_PAGES:
        ids = [
            parsed[0]
            for e in list_datasets(grupo)
            if (parsed := _accumulated_id(e["url"]))
        ]
        assert len(ids) == len(set(ids)), grupo


# --- (d) o nome antigo dá 404 e o novo existe ---------------------------------------


class _Servidor:
    """Servidor simulado: ``corpos`` (URL -> bytes); o que não está lá dá 404."""

    def __init__(self, corpos: dict[str, bytes]):
        self.corpos = corpos
        self.pedidos: list[tuple[str, str]] = []

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        url = str(request.url)
        self.pedidos.append((request.method, url))
        if url in self.corpos:
            return httpx2.Response(200, content=self.corpos[url])
        return httpx2.Response(404)

    def baixados(self) -> list[str]:
        return [u for m, u in self.pedidos if m == "GET"]


@pytest.fixture
def servidor(monkeypatch: pytest.MonkeyPatch):
    """Instala o ``HttpClient`` simulado no fetcher; devolve a fábrica do servidor."""
    original = fetcher.client

    def instala(corpos: dict[str, bytes]) -> _Servidor:
        srv = _Servidor(corpos)
        fetcher.client = HttpClient(attempts=1, transport=httpx2.MockTransport(srv))
        return srv

    yield instala
    fetcher.client = original


def _dia(monkeypatch: pytest.MonkeyPatch, dia: dt.date) -> None:
    """Fixa a data do carimbo do arquivo guardado (``@AAAAMMDD``)."""

    def caminho(output_dir: Path, entry: Any, last_modified: dt.date | None) -> Path:
        return DataRepository(output_dir).path_for_entry(entry, last_modified=dia)

    monkeypatch.setattr(fetcher, "path_builder", caminho)


CSV = 'Mês/Ano,Região Origem,Região Destino,Vendas (m³)\n01/2026,SUL,SUL,"1,5"\n'
CSV_NOVO = CSV + '02/2026,SUL,SUL,"2,5"\n'


def test_sync_baixa_o_nome_novo_quando_o_antigo_deu_404(
    monkeypatch, servidor, tmp_path
):
    antigo = _entrada()["url"]
    novo = _renomeado(antigo)
    _com_pagina(monkeypatch, _pagina({ALVO: novo}))
    srv = servidor({novo: CSV.encode()})  # o nome antigo responde 404
    entrada = _descobertas()[ALVO]
    saida = fetcher.download_entry(entrada, tmp_path / "raw")
    assert saida.read_text(encoding="utf-8") == CSV
    # o nome antigo nem foi pedido: o da página vem primeiro
    assert srv.baixados() == [novo]


def test_pagina_adiantada_o_novo_dar_404_cai_no_antigo(monkeypatch, servidor, tmp_path):
    antigo = _entrada()["url"]
    _com_pagina(monkeypatch, _pagina({ALVO: _renomeado(antigo)}))
    srv = servidor({antigo: CSV.encode()})
    saida = fetcher.download_entry(_descobertas()[ALVO], tmp_path / "raw")
    assert saida.read_text(encoding="utf-8") == CSV
    assert srv.baixados() == [_renomeado(antigo), antigo]


def test_pagina_ilegivel_e_antigo_404_usa_a_reserva_do_catalogo(
    monkeypatch, servidor, tmp_path
):
    antigo = _entrada()["url"]
    reserva = _renomeado(antigo, 2026)
    assert reserva in _entrada()["fallback_urls"]
    _com_pagina(monkeypatch, OSError("fora do ar"))
    srv = servidor({reserva: CSV.encode()})
    saida = fetcher.download_entry(_descobertas()[ALVO], tmp_path / "raw")
    assert saida.read_text(encoding="utf-8") == CSV
    assert srv.baixados()[0] == antigo and srv.baixados()[-1] == reserva


def test_nome_inexistente_dos_dois_lados_continua_erro(monkeypatch, servidor, tmp_path):
    _com_pagina(monkeypatch, _pagina({ALVO: _renomeado(_entrada()["url"])}))
    servidor({})
    with pytest.raises(HttpStatusError) as erro:
        fetcher.download_entry(_descobertas()[ALVO], tmp_path / "raw")
    assert erro.value.status_code == 404


# --- o nome muda na fonte, o recurso é o mesmo --------------------------------------


def _arquivos(raw: Path) -> list[str]:
    pasta = raw / DataRepository(raw).path_for_entry(_entrada()).parent.name
    return sorted(p.name for p in pasta.iterdir() if ".manifest" not in p.name)


def _ate_a_troca(monkeypatch, servidor, raw, *, corpo_novo: bytes):
    """Baixa pelo nome do catálogo em 01/12 e, com a página renomeada, em 02/12."""
    antigo = _entrada()["url"]
    novo = _renomeado(antigo)
    _dia(monkeypatch, dt.date(2026, 12, 1))
    _com_pagina(monkeypatch, _pagina())
    servidor({antigo: CSV.encode()})
    primeiro = fetcher.download_entry(_descobertas()[ALVO], raw)

    d.reset_cache()
    _dia(monkeypatch, dt.date(2026, 12, 2))
    _com_pagina(monkeypatch, _pagina({ALVO: novo}))
    srv = servidor({novo: corpo_novo})  # o antigo some (404)
    entrada = _descobertas()[ALVO]
    assert entrada["url"] == novo
    return primeiro, fetcher.download_entry(entrada, raw), srv


def test_renomeacao_com_o_mesmo_conteudo_nao_cria_outra_versao(
    monkeypatch, servidor, tmp_path
):
    raw = tmp_path / "raw"
    primeiro, segundo, _ = _ate_a_troca(
        monkeypatch, servidor, raw, corpo_novo=CSV.encode()
    )
    assert primeiro.name == f"{ALVO}@20261201.csv"
    # o conteúdo confere por sha256 com a versão guardada: o arquivo vigente é o mesmo
    assert segundo == primeiro
    assert _arquivos(raw) == [f"{ALVO}@20261201.csv"]
    # a versão guardada passa a registrar o endereço novo como confirmado (é por ele
    # que o planejador da coleta reconhece o arquivo e não o baixa de novo)
    manifests = pytest.importorskip("quantilica.core.manifests")
    confirmados = manifests.read_sidecar_confirmed_urls(primeiro)
    assert _renomeado(_entrada()["url"]) in confirmados


def test_renomeacao_com_conteudo_novo_e_nova_versao_do_mesmo_recurso(
    monkeypatch, servidor, tmp_path
):
    raw = tmp_path / "raw"
    primeiro, segundo, _ = _ate_a_troca(
        monkeypatch, servidor, raw, corpo_novo=CSV_NOVO.encode()
    )
    assert segundo.name == f"{ALVO}@20261202.csv"
    assert segundo.parent == primeiro.parent
    assert _arquivos(raw) == [f"{ALVO}@20261201.csv", f"{ALVO}@20261202.csv"]


def test_conversor_le_a_versao_do_nome_novo_como_o_mesmo_conjunto(
    monkeypatch, servidor, tmp_path
):
    pytest.importorskip("quantilica.analytics.lake")
    from anp_fetcher.lake import converter

    raw = tmp_path / "raw"
    primeiro, segundo, _ = _ate_a_troca(
        monkeypatch, servidor, raw, corpo_novo=CSV_NOVO.encode()
    )
    itens = {Path(i.path).name: i for i in converter.inventory(raw)}
    antigo, novo = itens[primeiro.name], itens[segundo.name]
    # a versão do nome novo é do mesmo conjunto e substitui a anterior (superada)
    assert novo.dataset == GRUPO and novo.skip_reason is None
    assert antigo.skip_reason == "superado"
    resultado = converter.convert(raw, tmp_path / "lake", datasets=[GRUPO])
    assert resultado.errors == []
    parquets = sorted((tmp_path / "lake").rglob("*.parquet"))
    assert [p.stem for p in parquets] == [ALVO]  # uma chave de lake, nome estável


# --- a reserva nunca repete a url principal nem a si mesma ------------------------


def _sintetica(url: str, reservas: list[str]) -> Any:
    return {**_entrada(), "url": url, "fallback_urls": reservas}


def test_reserva_do_catalogo_que_a_pagina_escolhe_como_principal_nao_se_repete():
    base = f"{BASE}/arquivos/x/serie-1990-"
    entrada = _sintetica(f"{base}2025.csv", [f"{base}2026.csv"])
    (achada,), _, _ = resolve_accumulated([entrada], [f"{base}2026.csv"])
    assert achada["url"] == f"{base}2026.csv"
    assert achada["fallback_urls"] == [f"{base}2025.csv"]


def test_reserva_sem_repetidos_na_renomeada_e_na_confirmada():
    base = f"{BASE}/arquivos/x/serie-1990-"
    reservas = [f"{base}2026.csv", f"{base}2026.csv", f"{base}2027.csv"]
    # renomeada para 2027: a principal e o repetido saem, a ordem fica
    renomeada = _sintetica(f"{base}2025.csv", reservas)
    (achada,), _, _ = resolve_accumulated(
        [renomeada], [f"{base}2026.csv", f"{base}2027.csv"]
    )
    assert achada["url"] == f"{base}2027.csv"
    assert achada["fallback_urls"] == [f"{base}2025.csv", f"{base}2026.csv"]
    # confirmada (a página só lista o nome do catálogo e um palpite repetido)
    confirmada = _sintetica(f"{base}2025.csv", [f"{base}2025.csv", f"{base}2025.csv"])
    (achada,), _, _ = resolve_accumulated([confirmada], [f"{base}2025.csv"])
    assert achada["url"] == f"{base}2025.csv"
    assert "fallback_urls" not in achada
