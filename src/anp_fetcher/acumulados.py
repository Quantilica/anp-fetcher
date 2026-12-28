"""Arquivos acumulados dos dados abertos: o ``sync`` usa o nome que a página publica.

Os acumulados de vendas, processamento, biocombustíveis e importação/exportação levam
o intervalo de anos no nome (``vendas-combustiveis-m3-1990-2025.csv``), e a ANP troca o
ano final quando republica. O catálogo fixa o nome; aqui o ``sync`` o confere com a
página do tema (:data:`anp_fetcher.discover.ACCUMULATED_PAGES`, lida com o mesmo leitor
do ``anp discover``) e baixa o que ela publica. Só o endereço muda: ``id``, ``base_id``
e ano da entrada, de onde saem o nome do arquivo guardado (``<base_id>@AAAAMMDD.csv``)
e a chave do lake, continuam os mesmos, de modo que o arquivo novo é a mesma série do
antigo e a deduplicação por sha256 o compara com a versão vigente.

O nome do catálogo só vale quando a página não pode ser lida, não lista nenhum arquivo
do grupo ou não diz nada sobre a entrada, sempre com aviso no log; nesses casos a
entrada sai como veio do catálogo, com as reservas de ano final mais novo
(``add_range_fallbacks``), que só são tentadas depois de um 404. Para o que a página
confirma ou renomeia, as reservas que ela não lista saem. A página vence mesmo quando
ainda lista o nome antigo ao lado de um de ano final maior.
"""

from __future__ import annotations

import logging
from collections.abc import Iterable
from urllib.parse import unquote

from quantilica.core.exceptions import QuantilicaError

from . import discover
from ._catalog_base import DatasetEntry

__all__ = ["accumulated_entries", "resolve_accumulated"]

logger = logging.getLogger(__name__)

# Falha de leitura da página: rede, HTTP e política do cliente do core
# (``QuantilicaError``: ``FetchError``, ``RetryError``...), erro do sistema
# (``OSError``) e texto ilegível (``ValueError``, ``UnicodeDecodeError``). Erro de
# programação (``AssertionError``, ``TypeError``, ``KeyError``...) sobe.
_PAGE_READ_ERRORS = (QuantilicaError, OSError, ValueError)

# (pasta, prefixo, início, extensão): o que não muda quando a ANP troca o ano final.
_AccumulatedId = tuple[str, str, int, str]


def _accumulated_id(url: str) -> tuple[_AccumulatedId, int] | None:
    """(identidade, ano final) de um arquivo com intervalo de anos no nome."""
    folder, _, name = unquote(url).rpartition("/")
    match = discover._RANGE_NAME.match(name)
    if match is None:
        return None
    ident = (
        folder.lower(),
        match["stem"].lower(),
        int(match["start"]),
        match["ext"].lower(),
    )
    return ident, int(match["end"])


def resolve_accumulated(
    entries: Iterable[DatasetEntry], hrefs: Iterable[str]
) -> tuple[list[DatasetEntry], int, list[str]]:
    """Troca, nas entradas acumuladas, o nome do catálogo pelo que a página publica.

    Para cada entrada com intervalo de anos no nome (``...-1990-2025.csv``), a página
    pode listar outro arquivo da mesma pasta, do mesmo prefixo, da mesma extensão e do
    mesmo ano inicial que nenhuma entrada do catálogo tem, com ano final **maior** que o
    do catálogo (o de maior ano final, se houver mais de um). Então:

    - há esse arquivo, esteja o nome do catálogo na página ou não (a ANP costuma deixar
      o link antigo por um tempo): a ``url`` passa a ser a dele e a do catálogo vira a
      primeira de ``fallback_urls``. Nunca se anda para trás: nome de ano final menor
      ou igual não troca nada;
    - não há, e a página lista a URL do catálogo: a entrada fica com o nome dela;
    - não há nem isso: a entrada é **não resolvida** (a página não disse nada sobre ela)
      e sai exatamente como veio do catálogo, com a mesma ``url`` e as mesmas
      ``fallback_urls`` na mesma ordem; o ``id`` vai para a lista de não resolvidas.

    Nas entradas confirmadas ou renomeadas pela página, as reservas que a página não
    lista (palpites com o ano final mais novo, ``add_range_fallbacks``) caem. Nas não
    resolvidas ficam: a reserva só é tentada depois de um 404 do nome principal.

    Se duas entradas do catálogo têm a mesma identidade (pasta, prefixo, ano inicial e
    extensão) com anos finais diferentes, só a de maior ano final pode ser renomeada: as
    demais ficam com o nome do catálogo, para as duas não passarem a apontar para o
    mesmo arquivo novo.

    Só muda ``url`` e ``fallback_urls``: ``id``, ``base_id``, ``year`` e ``group``
    seguem iguais, e é deles que saem o nome do arquivo guardado e a chave do lake.

    Args:
        entries: Entradas de um grupo, do catálogo.
        hrefs: ``href`` absolutos da página do grupo.

    Returns:
        (entradas, quantas a página confirmou ou renomeou, ids não resolvidos).
    """
    hrefs = list(hrefs)
    entries = list(entries)
    listed = {discover._norm_url(h) for h in hrefs}
    known = {discover._norm_url(e["url"]) for e in entries}
    on_page: dict[_AccumulatedId, list[tuple[int, str]]] = {}
    for href in hrefs:
        parsed = _accumulated_id(href)
        if parsed is not None and discover._norm_url(href) not in known:
            on_page.setdefault(parsed[0], []).append((parsed[1], href))
    newest: dict[_AccumulatedId, int] = {}
    for entry in entries:
        parsed = _accumulated_id(entry["url"])
        if parsed is not None:
            newest[parsed[0]] = max(newest.get(parsed[0], 0), parsed[1])
    result: list[DatasetEntry] = []
    unresolved: list[str] = []
    confirmed = 0
    for entry in entries:
        parsed = _accumulated_id(entry["url"])
        if parsed is None:
            result.append(entry)
            continue
        ident, end = parsed
        found = on_page.get(ident) if end == newest[ident] else None
        newer = max(found) if found else None
        own_listed = discover._norm_url(entry["url"]) in listed
        if newer is None or newer[0] <= end:
            if not own_listed:
                unresolved.append(entry["id"])
                result.append(entry)  # a página não disse nada: como veio
                continue
            newer = None
        confirmed += 1
        kept = DatasetEntry(**entry)
        kept.pop("fallback_urls", None)  # type: ignore[misc]
        reserves = [
            u for u in entry.get("fallback_urls", []) if discover._norm_url(u) in listed
        ]
        if newer is not None:
            kept["url"] = newer[1]
            reserves = [entry["url"], *reserves]
            logger.info(
                "ANP: %s: a página publica %s no lugar de %s; o sync baixa o novo.",
                entry["id"],
                kept["url"],
                entry["url"],
            )
        # a reserva nunca repete a ``url`` escolhida nem a si mesma (ordem preservada)
        reserves = [
            u
            for i, u in enumerate(reserves)
            if discover._norm_url(u) != discover._norm_url(kept["url"])
            and discover._norm_url(u)
            not in {discover._norm_url(r) for r in reserves[:i]}
        ]
        if reserves:
            kept["fallback_urls"] = reserves
        result.append(kept)
    return result, confirmed, unresolved


def _accumulated_hrefs(group: str) -> list[str] | None:
    """Os ``href`` da página do grupo, lida uma vez por processo; ``None`` se falhou.

    Como em :func:`_page`, a falha não fica para sempre: depois de
    ``discover.FAILURE_RETRY_SECONDS`` tenta de novo.
    """
    if (found := discover._cache.get(f"acumulado:{group}")) is not None:
        return found
    failed_at = discover._cache.get(f"acumulado-falha:{group}")
    if (
        failed_at is not None
        and discover._monotonic() - failed_at < discover.FAILURE_RETRY_SECONDS
    ):
        return None
    url = discover.ACCUMULATED_PAGES[group]
    try:
        hrefs = discover.extract_hrefs(discover._download_page(None, url), base_url=url)
    except _PAGE_READ_ERRORS as exc:  # cai para o nome do catálogo
        discover._cache[f"acumulado-falha:{group}"] = discover._monotonic()
        logger.warning(
            "ANP: %s: não consegui ler a página %s (%s); usando os nomes do catálogo, "
            "que dão 404 se a ANP trocou o ano final do nome do arquivo.",
            group,
            url,
            exc,
        )
        return None
    discover._cache.pop(f"acumulado-falha:{group}", None)
    discover._cache[f"acumulado:{group}"] = hrefs
    return hrefs


def accumulated_entries(group: str, entries: list[DatasetEntry]) -> list[DatasetEntry]:
    """As entradas do grupo acumulado com o nome da página; o catálogo se ela falha."""
    hrefs = _accumulated_hrefs(group)
    if hrefs is None:
        return entries
    resolved, confirmed, unresolved = resolve_accumulated(entries, hrefs)
    if not confirmed:
        # Nenhum arquivo do grupo na página: resposta vazia, bloqueio ou layout novo.
        # Sem nada a que se agarrar, vale o catálogo, não "todos os nomes sumiram".
        if f"sem-links:{group}" not in discover._cache:
            discover._cache[f"sem-links:{group}"] = True
            logger.warning(
                "ANP: %s: a página %s não lista nenhum arquivo do grupo (layout "
                "irreconhecível?); usando os nomes do catálogo.",
                group,
                discover.ACCUMULATED_PAGES[group],
            )
        return entries
    if unresolved and f"nao-resolvidos:{group}" not in discover._cache:
        discover._cache[f"nao-resolvidos:{group}"] = True
        logger.warning(
            "ANP: %s: a página não lista %d arquivo(s) acumulado(s) nem outro nome "
            "para eles; ficam com o nome do catálogo (podem dar 404): %s",
            group,
            len(unresolved),
            ", ".join(unresolved),
        )
    return resolved
