"""Lógica da virada de ano dos catálogos de dados abertos.

Gera, por regra e a partir do relógio, as entradas que não têm ano final fixo: os
trimestres de ``producao-fdp-terra``, a consolidação e as depositárias do acervo de
amostras e os nomes alternativos dos acumulados com o intervalo de anos no nome.
Não importa ``catalog_dados_abertos``: o que mora lá (fonte, endereços-base) chega
por parâmetro.
"""

import datetime as dt
import re

from ._catalog_base import (
    PREVIOUS_YEAR_PENDING_CUTOFF_MONTH,
    DatasetEntry,
    _quarters_ended,
    _static,
)

# Trimestres encerrados mais recentes que ainda podem não estar publicados
# (estimativa: a ANP publica o trimestre depois do fechamento, sem prazo fixo).
_FDP_TERRA_PENDING_QUARTERS = 2
_FDP_TERRA_RULE_FROM_YEAR = 2026  # primeiro ano gerado por regra (antes, literal)


def fdp_terra_recent(
    today: dt.date, *, base_url: str, source: str
) -> list[DatasetEntry]:
    """Trimestres de 2026 em diante, do mais novo ao mais antigo.

    Um por trimestre encerrado (``producao_por_poco_terra_{ano}_{N}_trim.csv``); os
    dois mais novos levam ``pending_publication``.
    """
    entries = []
    for year in range(
        max(_FDP_TERRA_RULE_FROM_YEAR, today.year), _FDP_TERRA_RULE_FROM_YEAR - 1, -1
    ):
        for q in range(_quarters_ended(today, year), 0, -1):
            entries.append(
                DatasetEntry(
                    id=f"producao-fdp-terra-{year}-q{q}",
                    base_id="producao-fdp-terra",
                    name=f"Produção em terra — {q}º trim. {year}",
                    url=f"{base_url}/{year}/"
                    f"producao_por_poco_terra_{year}_{q}_trim.csv",
                    ext="csv",
                    group="producao-fdp-terra",
                    source=source,
                    year=year,
                    semester=None,
                    month=q * 3,
                )
            )
    for entry in entries[:_FDP_TERRA_PENDING_QUARTERS]:
        entry["pending_publication"] = True
    return entries


def arf_consolidacao_lista(
    today: dt.date | None = None, *, source: str, acervo: str
) -> list[DatasetEntry]:
    """Consolidação do acervo de cada ano, do mais novo (até o anterior a ``today``).

    O arquivo de um ano sai depois do fim dele: o do ano anterior leva
    ``pending_publication`` (404 é "ainda não publicado") até o mês de corte; 2025 e
    antes, e passado o corte, o 404 é erro.
    """
    today = today or dt.date.today()
    entries = []
    for y in range(max(2025, today.year - 1), 2016, -1):
        entry = _static(
            "amostras-rochas-fluidos",
            source,
            f"arf-consolidacao-{y}",
            f"Consolidação de amostras de rochas e fluidos — {y}",
            f"{acervo}/2019-consolidacao.zip"
            if y == 2019
            else f"{acervo}/2018-consolidacao.zip"
            if y == 2018
            else f"{acervo}/consolidacao-{y}.zip",
            "zip",
        )
        if (
            y > 2025
            and y == today.year - 1
            and today.month <= PREVIOUS_YEAR_PENDING_CUTOFF_MONTH
        ):
            entry["pending_publication"] = True
        entries.append(entry)
    return entries


def arf_depositarias_lista(
    today: dt.date | None = None, *, source: str, depositarias: str
) -> list[DatasetEntry]:
    """Valores das fiéis depositárias de 2016 ao ano de ``today``, o mais novo antes.

    O do ano corrente leva ``pending_publication``: a ANP pode ainda não o ter aberto.
    """
    today = today or dt.date.today()
    entries = []
    for y in range(max(2026, today.year), 2015, -1):
        entry = _static(
            "amostras-rochas-fluidos",
            source,
            f"arf-depositarias-{y}",
            f"Valores praticados pelas fiéis depositárias (SAAs) — {y}",
            f"{depositarias}/valores-depositarias-saas-2021-1.zip"
            if y == 2021
            else f"{depositarias}/valores-depositarias-saas-{y}.zip",
            "zip",
        )
        if y == today.year:
            entry["pending_publication"] = True
        entries.append(entry)
    return entries


# ---------------------------------------------------------------------------
# Arquivos acumulados: o intervalo de anos vai no nome
# ---------------------------------------------------------------------------

# ``<prefixo>-AAAA-AAAA.<ext>`` (``vendas-combustiveis-m3-1990-2025.csv``). Quando
# a ANP republica o acumulado com o ano novo, o nome troca o ano final e o antigo
# deixa de existir (404). O ``sync`` usa o nome que a página publica
# (``discover.resolve_accumulated``). O catálogo guarda o nome confirmado e, como
# reserva para quando a página não pode ser lida, os nomes com o ano final mais novo,
# até o ano de hoje: o 404 do nome confirmado leva ao próximo, sem mudar o id nem o
# nome do arquivo no acervo. ``anp discover`` relata o nome novo
# (``accumulated_differs``).
_ACCUMULATED_NAME = re.compile(
    r"^(?P<head>.+[-_])(?P<start>\d{4})-(?P<end>\d{4})(?P<ext>\.[A-Za-z0-9]+)$"
)


def add_range_fallbacks(
    entries: list[DatasetEntry], today: dt.date | None = None
) -> list[DatasetEntry]:
    """Acrescenta, às entradas acumuladas abertas, os nomes de ano final mais novo.

    Uma entrada está aberta quando nenhuma outra de mesmo prefixo e extensão tem ano
    final maior (``2005-2023`` fica fechada ao lado de ``2024-2026``) e o ano final
    dela é o mais novo da lista ou o anterior a ele (séries históricas encerradas,
    como ``1947-1989``, ficam de fora). Para uma aberta com ano final ``E``, entram
    em ``fallback_urls`` os nomes ``E+1`` até o ano de ``today``, do mais novo ao
    mais antigo. Altera ``entries`` no lugar.

    Returns:
        A própria lista ``entries``.
    """
    today = today or dt.date.today()
    parsed = {}
    latest: dict[tuple[str, str], int] = {}
    for entry in entries:
        match = _ACCUMULATED_NAME.match(entry["url"])
        if match is not None:
            parsed[entry["id"]] = match
            key = (match["head"], match["ext"])
            latest[key] = max(latest.get(key, 0), int(match["end"]))
    newest = max((int(m["end"]) for m in parsed.values()), default=0)
    for entry in entries:
        match = parsed.get(entry["id"])
        if match is None:
            continue
        end = int(match["end"])
        if end < latest[(match["head"], match["ext"])] or end < newest - 1:
            continue
        names = [
            f"{match['head']}{match['start']}-{year}{match['ext']}"
            for year in range(today.year, end, -1)
        ]
        if names:
            entry["fallback_urls"] = [*entry.get("fallback_urls", []), *names]
    return entries
