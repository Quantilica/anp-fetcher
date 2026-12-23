"""ANP Dados Abertos catalog.

Covers all datasets published under "dados abertos" at the ANP website.
"""

import datetime as dt
import re
from collections.abc import Callable

from ._catalog_base import (
    PREVIOUS_YEAR_PENDING_CUTOFF_MONTH,
    DatasetEntry,
    GroupInfo,
    _last_expected_period,
    _last_published_month,
    _quarters_ended,
    _static,
)

_SOURCE = "dados-abertos"
_BASE = "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos"
_ANP = "https://www.gov.br/anp/pt-br"

# Shared helper constants and functions for dados-abertos entries
_PT_LOWER = {
    1: "janeiro",
    2: "fevereiro",
    3: "marco",
    4: "abril",
    5: "maio",
    6: "junho",
    7: "julho",
    8: "agosto",
    9: "setembro",
    10: "outubro",
    11: "novembro",
    12: "dezembro",
}


def _sem_entry(
    group: str,
    base_id: str,
    name_prefix: str,
    year: int,
    sem: int,
    url: str,
    ext: str,
) -> DatasetEntry:
    return DatasetEntry(
        id=f"{base_id}-{year}-{sem:02d}",
        base_id=base_id,
        name=f"{name_prefix} — {sem}º sem. {year}",
        url=url,
        ext=ext,
        group=group,
        source=_SOURCE,
        year=year,
        semester=sem,
        month=None,
    )


def _mon_entry(
    group: str,
    base_id: str,
    name_prefix: str,
    year: int,
    month: int,
    url: str,
    ext: str,
) -> DatasetEntry:
    _PT = {
        1: "Janeiro",
        2: "Fevereiro",
        3: "Março",
        4: "Abril",
        5: "Maio",
        6: "Junho",
        7: "Julho",
        8: "Agosto",
        9: "Setembro",
        10: "Outubro",
        11: "Novembro",
        12: "Dezembro",
    }
    return DatasetEntry(
        id=f"{base_id}-{year}-{month:02d}",
        base_id=base_id,
        name=f"{name_prefix} — {_PT[month]} {year}",
        url=url,
        ext=ext,
        group=group,
        source=_SOURCE,
        year=year,
        semester=None,
        month=month,
    )


# ===========================================================================
# SHPC (Sistema de Levantamento de Preços) — Ondas 2
# ===========================================================================

_SHPC_DSAS = f"{_BASE}/shpc/dsas"
_SHPC_DSAN = f"{_BASE}/shpc/dsan"
_SHPC_QUS = f"{_BASE}/shpc/qus"

# ---------------------------------------------------------------------------
# shpc-ca — SHPC Combustíveis Automotivos (Semestral desde 2004)
# ---------------------------------------------------------------------------


def _ca_entry(year: int, sem: int) -> DatasetEntry:
    ext = "zip" if year >= 2022 else "csv"
    if (year, sem) == (2022, 1):
        url = f"{_SHPC_DSAS}/ca/precos-semestrais-ca.zip"
    else:
        url = f"{_SHPC_DSAS}/ca/ca-{year}-{sem:02d}.{ext}"
    return _sem_entry(
        "shpc-ca", "shpc-ca", "Preços combustíveis automotivos", year, sem, url, ext
    )


# Catálogo semestral (shpc-ca e shpc-glp): vai até o semestre que contém a data de
# hoje. SÓ o semestre corrente e o anterior levam ``pending_publication`` (a ANP
# pode ainda não os ter publicado: o 404 vira "ainda não publicado", sem erro). Um
# semestre mais antigo está encerrado: se der 404, é erro do arquivo e entra na
# conta de grupo morto, em vez de ficar pendente para sempre.


def _semesters(today: dt.date | None = None) -> list[tuple[int, int]]:
    """Semestres (ano, sem) de 2004 até o que contém ``today``, do mais novo."""
    today = today or dt.date.today()
    current = (today.year, 1 if today.month <= 6 else 2)
    return [
        (year, sem)
        for year in range(today.year, 2003, -1)
        for sem in (2, 1)
        if (year, sem) <= current
    ]


def _mark_pending_semester(
    entry: DatasetEntry, today: dt.date | None = None
) -> DatasetEntry:
    if (entry["year"], entry["semester"]) in _semesters(today)[:2]:
        entry["pending_publication"] = True
    return entry


def _shpc_ca_entries_list(today: dt.date | None = None) -> list[DatasetEntry]:
    return [
        _mark_pending_semester(_ca_entry(year, sem), today)
        for year, sem in _semesters(today)
    ]


_shpc_ca_entries: list[DatasetEntry] = _shpc_ca_entries_list()

# ---------------------------------------------------------------------------
# shpc-glp — SHPC GLP P13 (Semestral desde 2004)
# ---------------------------------------------------------------------------


def _glp_sem_entry(year: int, sem: int) -> DatasetEntry:
    if (year, sem) == (2022, 1):
        url = f"{_SHPC_DSAS}/glp/precos-semestrais-glp-2022-01.csv"
    elif (year, sem) == (2021, 1):
        url = f"{_SHPC_DSAS}/glp/precos-semestrais-glp2021-01.csv"
    else:
        url = f"{_SHPC_DSAS}/glp/glp-{year}-{sem:02d}.csv"
    return _sem_entry("shpc-glp", "shpc-glp", "Preços GLP P13", year, sem, url, "csv")


def _shpc_glp_entries_list(today: dt.date | None = None) -> list[DatasetEntry]:
    return [
        _mark_pending_semester(_glp_sem_entry(year, sem), today)
        for year, sem in _semesters(today)
    ]


_shpc_glp_entries: list[DatasetEntry] = _shpc_glp_entries_list()

# ---------------------------------------------------------------------------
# Monthly SHPC helpers and definitions
# ---------------------------------------------------------------------------


# Nomes de 2026 fora do padrão, conferidos na página em novembro de 2026: abril sem
# extensão; junho, agosto e setembro com ``AAAA-MM`` repetido; outubro curto;
# fevereiro de gasolina e etanol com erro de digitação. Só reserva: a fonte é a página
# (``anp_fetcher.discover``), e estes nomes entram em ``fallback_urls`` para o caso de
# ela não responder. A chave é (mês, produto); ``None`` vale para os três produtos.
_DSAN_2026_KNOWN_NAMES: dict[tuple[int, str | None], str] = {
    (2, "gasolina-etanol"): "02-cados-abertos-preco-gasolina-etanol.csv",
    (4, None): "04-dados-abertos-precos-{product}",
    (6, None): "06-dados-abertos-precos-2026-06-{product}.csv",
    (8, None): "08-dados-abertos-precos-2026-08-{product}.csv",
    (9, None): "09-dados-abertos-precos-2026-09-{product}.csv",
    (10, None): "10-{product}.csv",
}


def _dsan_url(
    year: int, month: int, product_old: str, product_new: str
) -> tuple[str, str, list[str]]:
    """URL presumida do arquivo mensal do SHPC (padrão da ANP, sem consultar a página).

    De 2026 em diante os nomes saem do padrão sem aviso: ``anp_fetcher.discover`` lê os
    links reais da página e o ``sync`` usa esses. Esta URL é a reserva para quando a
    página não responde; as reservas dela (``fallback_urls``) são o mesmo nome em xlsx
    e os nomes irregulares já conhecidos do mês.
    """
    if year <= 2025:
        return f"{_SHPC_DSAN}/{year}/precos-{product_old}-{month:02d}.csv", "csv", []
    base = f"{_SHPC_DSAN}/{year}"
    url = f"{base}/{month:02d}-dados-abertos-precos-{product_new}.csv"
    fallbacks = [f"{base}/{month:02d}-dados-abertos-precos-{product_new}.xlsx"]
    if year == 2026:
        for key in ((month, product_new), (month, None)):
            known = _DSAN_2026_KNOWN_NAMES.get(key)
            if known is not None:
                known_url = f"{base}/{known.format(product=product_new)}"
                if known_url != url:
                    fallbacks.append(known_url)
    return url, "csv", fallbacks


_SHPC_PUBLICATION_LAG_MONTHS = 1  # o mês corrente ainda não foi publicado


def _monthly_dates(today: dt.date | None = None) -> list[tuple[int, int]]:
    """(ano, mês) do SHPC mensal de 2023 até ``hoje - defasagem`` meses.

    O mês ainda não publicado dá 404, que o sync trata como pulado.
    """
    today = today or dt.date.today()
    dates: list[tuple[int, int]] = []
    for year in range(2023, today.year + 1):
        last = _last_published_month(
            today, year, lag_months=_SHPC_PUBLICATION_LAG_MONTHS
        )
        dates.extend((year, month) for month in range(1, last + 1))
    return dates


_MONTHLY_DATES: list[tuple[int, int]] = _monthly_dates()

# Produto no nome do arquivo da ANP -> (grupo do catálogo, prefixo do nome).
SHPC_MONTHLY_PRODUCTS: dict[str, tuple[str, str]] = {
    "diesel-gnv": ("shpc-diesel-gnv", "Preços diesel (S-500, S-10) + GNV"),
    "gasolina-etanol": ("shpc-gasolina-etanol", "Preços gasolina C + etanol hidratado"),
    "glp": ("shpc-glp-mensal", "Preços GLP P13 (mensal)"),
}


def shpc_monthly_entry(
    product: str, year: int, month: int, url: str, ext: str
) -> DatasetEntry:
    """Entrada do SHPC mensal de ``product`` (chave de ``SHPC_MONTHLY_PRODUCTS``)."""
    group, prefix = SHPC_MONTHLY_PRODUCTS[product]
    return _mon_entry(group, group, prefix, year, month, url, ext)


def _shpc_monthly_entries(product: str) -> list[DatasetEntry]:
    entries: list[DatasetEntry] = []
    for year, month in _MONTHLY_DATES:
        url, ext, fallbacks = _dsan_url(year, month, product, product)
        entry = shpc_monthly_entry(product, year, month, url, ext)
        if fallbacks:
            entry["fallback_urls"] = fallbacks
        entries.append(entry)
    return entries


_shpc_diesel_entries = _shpc_monthly_entries("diesel-gnv")
_shpc_gas_etanol_entries = _shpc_monthly_entries("gasolina-etanol")
_shpc_glp_mensal_entries = _shpc_monthly_entries("glp")

# ---------------------------------------------------------------------------
# shpc-4s — Últimas 4 Semanas
# ---------------------------------------------------------------------------

_shpc_4s_entries: list[DatasetEntry] = [
    _static(
        "shpc-4s",
        _SOURCE,
        "shpc-4s-diesel-gnv",
        "Preços últimas 4 semanas — Diesel + GNV",
        f"{_SHPC_QUS}/ultimas-4-semanas-diesel-gnv.csv",
        "csv",
    ),
    _static(
        "shpc-4s",
        _SOURCE,
        "shpc-4s-gasolina-etanol",
        "Preços últimas 4 semanas — Gasolina C + Etanol",
        f"{_SHPC_QUS}/ultimas-4-semanas-gasolina-etanol.csv",
        "csv",
    ),
    _static(
        "shpc-4s",
        _SOURCE,
        "shpc-4s-glp",
        "Preços últimas 4 semanas — GLP P13",
        f"{_SHPC_QUS}/ultimas-4-semanas-glp.csv",
        "csv",
    ),
]


# ===========================================================================
# Vendas e Processamento — Onda 2
# ===========================================================================

_VDPB = f"{_BASE}/vdpb"
_VDPB_MUNI = f"{_VDPB}/vaehdpm"
_VDPB_HIST = (
    f"{_BASE}/arquivos-vendas-anuais-de-etanol-hidratado"
    "-e-derivados-de-petroleo-por-estado"
)
_PPPD = f"{_BASE}/pppd"

# ---------------------------------------------------------------------------
# vdpb-abertos — Vendas de Derivados e Biocombustíveis
# ---------------------------------------------------------------------------

_vdpb_abertos_entries: list[DatasetEntry] = [
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-combustiveis-m3",
        "Vendas de derivados de petróleo e etanol (m³) 1990-2025",
        f"{_VDPB}/vendas-derivados-petroleo-e-etanol/vendas-combustiveis-m3-1990-2025.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-segmento",
        "Vendas de combustíveis por segmento (m³)",
        f"{_VDPB}/vcs/vendas-combustiveis-segmento-m3.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-glp-tipo",
        "Vendas de GLP por tipo de vasilhame (m³) 2007-2025",
        f"{_VDPB}/vct/vendas-glp-tipo-vasilhame-m3-2007-2025.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-diesel-tipo",
        "Vendas de óleo diesel por tipo (m³) 2013-2025",
        f"{_VDPB}/vct/vendas-oleo-diesel-tipo-m3-2013-2025.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-diesel-produtor",
        "Vendas de óleo diesel por produtor (m³) 2025-2026",
        f"{_VDPB}/vendas-por-produtor/vendas-oleo-diesel-produtores-m3-2025-2026.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-biodiesel",
        "Vendas de biodiesel B100 (m³)",
        f"{_VDPB}/vendas-de-biodiesel/vendas-biodiesel-b100-m3.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-muni-asfalto",
        "Vendas anuais de asfalto por município 1992-2024",
        f"{_VDPB_MUNI}/asfalto/vendas-anuais-de-asfalto-por-municipio.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-muni-etanol-hidratado",
        "Vendas anuais de etanol hidratado por município 1990-2024",
        f"{_VDPB_MUNI}/etanol-hidratado/vendas-anuais-de-etanol-hidratado-por-municipio.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-muni-gasolina-c",
        "Vendas anuais de gasolina C por município 1990-2024",
        f"{_VDPB_MUNI}/gasolina-c/vendas-anuais-de-gasolina-c-por-municipio.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-muni-gasolina-aviacao",
        "Vendas anuais de gasolina de aviação por município 1990-2024",
        f"{_VDPB_MUNI}/gasolina-de-aviacao/vendas-anuais-de-gasolina-de-aviacao-por-municipio.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-muni-glp",
        "Vendas anuais de GLP por município 1990-2024",
        f"{_VDPB_MUNI}/glp/vendas-anuais-de-glp-por-municipio.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-muni-oleo-combustivel",
        "Vendas anuais de óleo combustível por município 1990-2024",
        f"{_VDPB_MUNI}/oleo-combustivel/vendas-anuais-de-oleo-combustivel-por-municipio.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-muni-oleo-diesel",
        "Vendas anuais de óleo diesel por município 1990-2024",
        f"{_VDPB_MUNI}/oleo-diesel/vendas-anuais-de-oleo-diesel-por-municipio.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-muni-querosene-aviacao",
        "Vendas anuais de querosene de aviação por município 1990-2024",
        f"{_VDPB_MUNI}/querosene-de-aviacao/vendas-anuais-de-querosene-de-aviacao-por-municipio.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-muni-querosene-iluminante",
        "Vendas anuais de querosene iluminante por município 1990-2024",
        f"{_VDPB_MUNI}/querosene-iluminante/vendas-anuais-de-querosene-iluminante-por-municipio.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-hist-etanol",
        "Vendas de etanol hidratado por estado 1980-1989",
        f"{_VDPB_HIST}/vendas-etanol-hidratado-por-estado-1980-1989.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-hist-gasolina-c",
        "Vendas de gasolina C por estado 1947-1989",
        f"{_VDPB_HIST}/vendas-gasolina-c-por-estado-1947-1989.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-hist-gasolina-aviacao",
        "Vendas de gasolina de aviação por estado 1947-1989",
        f"{_VDPB_HIST}/vendas-gasolina-aviacao-por-estado-1947-1989.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-hist-glp",
        "Vendas de GLP por estado 1953-1989",
        f"{_VDPB_HIST}/vendas-glp-por-estado-1953-1989.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-hist-oleo-combustivel",
        "Vendas de óleo combustível por estado 1947-1989",
        f"{_VDPB_HIST}/vendas-oleo-combustivel-por-estado-1947-1989.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-hist-oleo-diesel",
        "Vendas de óleo diesel por estado 1947-1989",
        f"{_VDPB_HIST}/vendas-oleo-diesel-por-estado-1947-1989.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-hist-querosene-aviacao",
        "Vendas de querosene de aviação por estado 1959-1989",
        f"{_VDPB_HIST}/vendas-querosene-aviacao-por-estado-1959-1989.csv",
        "csv",
    ),
    _static(
        "vdpb-abertos",
        _SOURCE,
        "vdpb-a-hist-querosene-iluminante",
        "Vendas de querosene iluminante por estado 1947-1989",
        f"{_VDPB_HIST}/vendas-querosene-iluminante-por-estado-1947-1989.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# pp-abertos — Processamento de Petróleo e Produção de Derivados
# ---------------------------------------------------------------------------

_pp_abertos_entries: list[DatasetEntry] = [
    _static(
        "pp-abertos",
        _SOURCE,
        "pp-a-processamento-m3",
        "Processamento de petróleo (m³) 1990-2025",
        f"{_PPPD}/processamento-petroleo-m3-1990-2025.csv",
        "csv",
    ),
    _static(
        "pp-abertos",
        _SOURCE,
        "pp-a-derivados-refinaria",
        "Produção de derivados por refinaria (m³) 1990-2025",
        f"{_PPPD}/producao-derivados-petroleo-por-refinaria-m3-1990-2025.csv",
        "csv",
    ),
    _static(
        "pp-abertos",
        _SOURCE,
        "pp-a-gas-combustivel",
        "Produção de gás combustível por refinaria (mil m³) 2000-2025",
        f"{_PPPD}/producao-gas-combustivel-1000m3-2000-2025.csv",
        "csv",
    ),
    _static(
        "pp-abertos",
        _SOURCE,
        "pp-a-petroquimica",
        "Produção de derivados por central petroquímica (m³) 2001-2025",
        f"{_PPPD}/producao-derivados-centrais-petroquimicas-m3-2001-2025.csv",
        "csv",
    ),
    _static(
        "pp-abertos",
        _SOURCE,
        "pp-a-xisto",
        "Produção de derivados de xisto (m³) 2001-2025",
        f"{_PPPD}/producao-derivados-xisto-m3-2001-2025.csv",
        "csv",
    ),
    _static(
        "pp-abertos",
        _SOURCE,
        "pp-a-outros-produtores",
        "Produção de derivados por outros produtores (m³) 2001-2026",
        f"{_PPPD}/producao-derivados-outros-produtores-m3-2001-2026.csv",
        "csv",
    ),
]


# ===========================================================================
# Logística, Infraestrutura e Regulação — Onda 3a
# ===========================================================================

# ---------------------------------------------------------------------------
# producao-el — Produção por Estado e Localização
# ---------------------------------------------------------------------------

_PPGN_EL = f"{_BASE}/ppgn-el"
_producao_el_entries: list[DatasetEntry] = [
    _static(
        "producao-el",
        _SOURCE,
        "pel-petroleo",
        "Produção de petróleo por estado e localização (m³) 1997-2026",
        f"{_PPGN_EL}/producao-petroleo-m3.csv",
        "csv",
    ),
    _static(
        "producao-el",
        _SOURCE,
        "pel-lgn",
        "Produção de LGN por estado e localização (m³) 1997-2026",
        f"{_PPGN_EL}/producao-lgn-m3.csv",
        "csv",
    ),
    _static(
        "producao-el",
        _SOURCE,
        "pel-gas-natural",
        "Produção de gás natural por estado e localização (mil m³) 1997-2026",
        f"{_PPGN_EL}/producao-gas-natural-1000m3.csv",
        "csv",
    ),
    # A ANP não publica mais pel-reinjecao, removido para evitar 404
    # _static(
    #     "producao-el",
    #     _SOURCE,
    #     "pel-reinjecao",
    #     "Reinjeção de gás natural por estado e localização (mil m³) 2000-2026",
    #     f"{_PPGN_EL}/reinjecao-gn-1000m3.csv",
    #     "csv",
    # ),
    _static(
        "producao-el",
        _SOURCE,
        "pel-queima-perda",
        "Queima e perda de gás natural por estado e localização (mil m³) 2000-2026",
        f"{_PPGN_EL}/queima-e-perda-gn-1000m3.csv",
        "csv",
    ),
    _static(
        "producao-el",
        _SOURCE,
        "pel-consumo-proprio",
        "Consumo próprio de gás natural por estado e localização (mil m³) 2000-2026",
        f"{_PPGN_EL}/consumo-proprio-gn1000m3.csv",
        "csv",
    ),
    _static(
        "producao-el",
        _SOURCE,
        "pel-gn-disponivel",
        "Gás natural disponível por estado e localização (mil m³) 2000-2026",
        f"{_PPGN_EL}/gn-disponivel-1000m3.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# pb-abertos — Produção de Biocombustíveis
# ---------------------------------------------------------------------------

_PB_ABERTOS = f"{_BASE}/arquivos-producao-de-biocombustiveis"
_pb_abertos_entries: list[DatasetEntry] = [
    _static(
        "pb-abertos",
        _SOURCE,
        "pba-biodiesel-2005-2023",
        "Produção de biodiesel B100 (m³) 2005-2023",
        f"{_PB_ABERTOS}/producao-biodiesel-m3-2005-2023.csv",
        "csv",
    ),
    _static(
        "pb-abertos",
        _SOURCE,
        "pba-biodiesel-2024-2026",
        "Produção de biodiesel B100 (m³) 2024-2026",
        f"{_PB_ABERTOS}/producao-biodiesel-m3-2024-2026.csv",
        "csv",
    ),
    _static(
        "pb-abertos",
        _SOURCE,
        "pba-etanol",
        "Produção de etanol anidro e hidratado (m³) 2012-2026",
        f"{_PB_ABERTOS}/producao-etanol-anidro-hidratado-m3-2012-2026.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# ie-abertos — Importações e Exportações (dados abertos CSV)
# ---------------------------------------------------------------------------

_IE_BASE = f"{_BASE}/ie"
_ie_abertos_entries: list[DatasetEntry] = [
    _static(
        "ie-abertos",
        _SOURCE,
        "iea-petroleo",
        "Importações e exportações de petróleo (m³) 2000-2025",
        f"{_IE_BASE}/petroleo/importacoes-exportacoes-petroleo-2000-2025.csv",
        "csv",
    ),
    _static(
        "ie-abertos",
        _SOURCE,
        "iea-gas-natural",
        "Importação de gás natural (mil m³) 2000-2025",
        f"{_IE_BASE}/gn/importacao-gas-natural-2000-2025.csv",
        "csv",
    ),
    _static(
        "ie-abertos",
        _SOURCE,
        "iea-derivados",
        "Importações e exportações de derivados de petróleo (m³) 2000-2025",
        f"{_IE_BASE}/derivados/importacoes-exportacoes-derivados-2000-2025.csv",
        "csv",
    ),
    _static(
        "ie-abertos",
        _SOURCE,
        "iea-etanol",
        "Importações e exportações de etanol (m³) 2012-2025",
        f"{_IE_BASE}/etanol/importacoes-exportacoes-etanol-2012-2025.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# comercializacao-gn — Comercialização de Gás Natural
# ---------------------------------------------------------------------------

_COM_GN = (
    f"{_ANP}/assuntos/movimentacao-estocagem-e-comercializacao-de-gas-natural"
    "/acompanhamento-do-mercado-de-gas-natural/ppg"
)
_comercializacao_gn_entries: list[DatasetEntry] = [
    _static(
        "comercializacao-gn",
        _SOURCE,
        "cgn-distribuidoras",
        "Comercialização de gás natural — distribuidoras e consumidores livres",
        f"{_COM_GN}/distribuidoras-consumidores-livres.csv",
        "csv",
    ),
    _static(
        "comercializacao-gn",
        _SOURCE,
        "cgn-produtores",
        "Comercialização de gás natural — vendas entre produtores",
        f"{_COM_GN}/vendas-entre-produtores.csv",
        "csv",
    ),
    _static(
        "comercializacao-gn",
        _SOURCE,
        "cgn-comercializadores",
        "Comercialização de gás natural — vendas aos comercializadores",
        f"{_COM_GN}/vendas-aos-comercializadores.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# movimentacao-terminais — Movimentação dos Terminais Aquaviários
# ---------------------------------------------------------------------------

_MOV_TERM = f"{_BASE}/arquivos-movimentacao-dos-terminais-aquaviarios"
_movimentacao_terminais_entries: list[DatasetEntry] = [
    _static(
        "movimentacao-terminais",
        _SOURCE,
        "movterm",
        "Movimentação dos terminais aquaviários de derivados de petróleo",
        f"{_MOV_TERM}/dados-abertos-movimentacao-terminais-aquaviarios.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# armazenagem-terminais — Capacidade de Armazenagem de Terminais
# ---------------------------------------------------------------------------

_CAT = f"{_BASE}/cat"
_armazenagem_terminais_entries: list[DatasetEntry] = [
    _static(
        "armazenagem-terminais",
        _SOURCE,
        "armazterm",
        "Capacidade de armazenagem de terminais de derivados de petróleo",
        f"{_CAT}/capacidade-armazenagem-terminais.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# incidentes — Incidentes de Segurança Operacional (E&P)
# ---------------------------------------------------------------------------

_ISSM = f"{_BASE}/issm"
_incidentes_entries: list[DatasetEntry] = [
    _static(
        "incidentes",
        _SOURCE,
        "issm-incidentes",
        "Incidentes de segurança operacional em E&P — tabela principal",
        f"{_ISSM}/incidentes.csv",
        "csv",
    ),
    _static(
        "incidentes",
        _SOURCE,
        "issm-classificacao",
        "Incidentes de segurança operacional — classificação",
        f"{_ISSM}/incidentes-classificacao.csv",
        "csv",
    ),
    _static(
        "incidentes",
        _SOURCE,
        "issm-feridos",
        "Incidentes de segurança operacional — feridos",
        f"{_ISSM}/incidentes-feridos.csv",
        "csv",
    ),
    _static(
        "incidentes",
        _SOURCE,
        "issm-substancias",
        "Incidentes de segurança operacional — substâncias envolvidas",
        f"{_ISSM}/incidentes-substancias.csv",
        "csv",
    ),
    _static(
        "incidentes",
        _SOURCE,
        "issm-tipo",
        "Incidentes de segurança operacional — tipos de incidente",
        f"{_ISSM}/incidentes-tipo.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# rodadas — Rodadas de Licitações
# ---------------------------------------------------------------------------

_RLPGN = f"{_BASE}/rlpgn"
_rodadas_entries: list[DatasetEntry] = [
    _static(
        "rodadas",
        _SOURCE,
        "rlpgn-blocos",
        "Rodadas de licitações — blocos ofertados (9ª–17ª rodadas)",
        f"{_RLPGN}/blocos-ofertados-rodadas.csv",
        "csv",
    ),
    _static(
        "rodadas",
        _SOURCE,
        "rlpgn-vencedoras",
        "Rodadas de licitações — ofertas vencedoras",
        f"{_RLPGN}/ofertas-vencedoras-rodadas.csv",
        "csv",
    ),
    _static(
        "rodadas",
        _SOURCE,
        "rlpgn-cessao",
        "Rodadas de licitações — processos de cessão de contratos",
        f"{_RLPGN}/processos-cessao-contratos.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# concessionarios — Relação de Concessionários
# ---------------------------------------------------------------------------

_RC = f"{_BASE}/rc"
_concessionarios_entries: list[DatasetEntry] = [
    _static(
        "concessionarios",
        _SOURCE,
        "rc-relacao",
        "Relação de concessionários — contratos ativos com percentuais por empresa",
        f"{_RC}/relacao-concessionarios.csv",
        "csv",
    ),
    _static(
        "concessionarios",
        _SOURCE,
        "rc-pais-origem",
        "Relação de concessionários — país de origem",
        f"{_RC}/relacao-pais-origem-concessionarios.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# revendedores — Cadastro Revendedores Varejistas
# ---------------------------------------------------------------------------

_REVENDEDORES = (
    f"{_BASE}/arquivos-dados-cadastrais-dos-revendedores-varejistas"
    "-de-combustiveis-automotivos"
)
_revendedores_entries: list[DatasetEntry] = [
    _static(
        "revendedores",
        _SOURCE,
        "revendedores-varejistas",
        "Cadastro de revendedores varejistas de combustíveis automotivos",
        f"{_REVENDEDORES}/dados-cadastrais-revendedores-varejistas-combustiveis-automoveis.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# revendas-glp — Cadastro de Revendas de GLP
# ---------------------------------------------------------------------------

_REVENDAS_GLP = (
    f"{_BASE}/arquivos-dados-cadastrais-das-revendas-de-gas-liquefeito-de-petroleo-glp"
)
_revendas_glp_entries: list[DatasetEntry] = [
    _static(
        "revendas-glp",
        _SOURCE,
        "revendas-glp",
        "Cadastro de revendas de GLP (distribuidoras e revendedores)",
        f"{_REVENDAS_GLP}/cadastro-revendas-glp.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# registro-lubrificantes — Registro de Óleos e Graxas Lubrificantes
# ---------------------------------------------------------------------------

_REG_LUB = f"{_BASE}/arquivos-registro"
_registro_lubrificantes_entries: list[DatasetEntry] = [
    _static(
        "registro-lubrificantes",
        _SOURCE,
        "registro-lubrificantes",
        "Registro de óleos e graxas lubrificantes autorizados pela ANP",
        f"{_REG_LUB}/dados-abertos-registro-produtos.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# pml — Programa de Monitoramento dos Lubrificantes
# ---------------------------------------------------------------------------

_PML = f"{_BASE}/arquivos-pml"
_pml_entries: list[DatasetEntry] = [
    _static(
        "pml",
        _SOURCE,
        "pml",
        "PML — resultados do monitoramento de qualidade de lubrificantes",
        f"{_PML}/dados-abertos-pml.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# fiscalizacao — Ações de Fiscalização do Abastecimento
# ---------------------------------------------------------------------------

_FISC = (
    f"{_ANP}/centrais-de-conteudo/paineis-dinamicos-da-anp"
    "/arquivos-dados-brutos-do-painel-dinamico-da-fiscalizacao"
    "-do-abastecimento-da-sfi"
)
_fiscalizacao_entries: list[DatasetEntry] = [
    _static(
        "fiscalizacao",
        _SOURCE,
        "fisc-1998-2018",
        "Ações de fiscalização do abastecimento — histórico 1998-2018",
        f"{_FISC}/dados-fisc-1998-2018.xlsx",
        "xlsx",
    ),
    _static(
        "fiscalizacao",
        _SOURCE,
        "fisc-2019",
        "Ações de fiscalização do abastecimento — a partir de 2019",
        f"{_FISC}/dados-fisc-a-partir-2019.xlsx",
        "xlsx",
    ),
]

# ---------------------------------------------------------------------------
# royalties — Participações Governamentais
# ---------------------------------------------------------------------------

_PG = f"{_BASE}/pg"


def _ru_url(year: int) -> str:
    if year == 2020:
        return f"{_PG}/2020/royalties-uniao-2020.csv"
    base = f"{_PG}/royalties-uniao"
    if year <= 2018:
        return f"{base}/royalties_uniao_{year}.csv"
    return f"{base}/royalties-uniao-{year}.csv"


def _re_url(year: int) -> str:
    base = f"{_PG}/royalties-estados"
    if year <= 2018:
        return f"{base}/royalties_estado_{year}.csv"
    if year in (2022, 2023):
        return f"{base}/royalties-estados-{year}.csv"
    return f"{base}/royalties-estado-{year}.csv"


def _rm_url(year: int) -> str:
    base = f"{_PG}/royalties-municipios"
    if year <= 2018:
        return f"{base}/royalties_municipio_{year}.csv"
    if year in (2022, 2023):
        return f"{base}/royalties-municipios-{year}.csv"
    return f"{base}/royalties-municipio-{year}.csv"


def _gn_ref_url(year: int) -> str:
    base = f"{_PG}/preco-referencia-gas-natural"
    if year <= 2019:
        return f"{base}/precorefgn_{year}.csv"
    if year == 2020:
        return f"{base}/precoref-gn-2020.csv"
    return f"{base}/preco-referencia-gn-{year}.csv"


def _petro_ref_url(year: int) -> str:
    base = f"{_PG}/preco-referencia-petroleo"
    if year <= 2019:
        return f"{base}/precorefpetro_{year}.csv"
    if year == 2020:
        return f"{base}/precoref-petro-2020-1.csv"
    return f"{base}/preco-referencia-petroleo-{year}.csv"


# Arquivos anuais de participações governamentais (royalties e preços de
# referência): o catálogo vai até o ano corrente. O arquivo do ano Y só sai depois
# do fim do ano, então levam ``pending_publication`` o ano corrente e, até o fim do
# mês de corte (``_PG_PREVIOUS_YEAR_CUTOFF_MONTH``, março), o ano anterior: o 404
# vira "ainda não publicado", sem erro. Passado o corte, o ano encerrado volta a ser
# confirmado: um 404 nele é erro do arquivo e não fica pendente para sempre.
_PG_PREVIOUS_YEAR_CUTOFF_MONTH = 3
_PG_MIN_LAST_YEAR = 2025  # último ano do histórico fixo do catálogo


def _royalties_annual(
    base_id: str,
    name_prefix: str,
    years: list[int],
    url_fn: Callable[[int], str],
    pending_years: frozenset[int] = frozenset(),
) -> list[DatasetEntry]:
    entries: list[DatasetEntry] = []
    for y in years:
        entry = DatasetEntry(
            id=f"{base_id}-{y}",
            base_id=base_id,
            name=f"{name_prefix} {y}",
            url=url_fn(y),
            ext="csv",
            group="royalties",
            source=_SOURCE,
            year=y,
            semester=None,
            month=None,
        )
        if y in pending_years:
            entry["pending_publication"] = True
        entries.append(entry)
    return entries


def _royalties_statics() -> list[DatasetEntry]:
    return [
        _static(
            "royalties",
            _SOURCE,
            "pe-uniao",
            "Participação especial — acumulado por União",
            f"{_PG}/participacao-especial/pe_uniao.csv",
            "csv",
        ),
        _static(
            "royalties",
            _SOURCE,
            "pe-estado",
            "Participação especial — acumulado por estado",
            f"{_PG}/participacao-especial/pe_estado.csv",
            "csv",
        ),
        _static(
            "royalties",
            _SOURCE,
            "pe-municipio",
            "Participação especial — acumulado por município",
            f"{_PG}/participacao-especial/pe_municipio.csv",
            "csv",
        ),
        _static(
            "royalties",
            _SOURCE,
            "pe-campo",
            "Participação especial — acumulado por campo",
            f"{_PG}/participacao-especial/pe_campo.csv",
            "csv",
        ),
    ]


def _pending_years(today: dt.date) -> frozenset[int]:
    """Anos anuais ainda pendentes: o corrente e, até o mês de corte, o anterior."""
    years = {today.year}
    if today.month <= _PG_PREVIOUS_YEAR_CUTOFF_MONTH:
        years.add(today.year - 1)
    return frozenset(years)


def _royalties_entries_list(today: dt.date | None = None) -> list[DatasetEntry]:
    today = today or dt.date.today()
    current = today.year
    last = max(current, _PG_MIN_LAST_YEAR)
    pending = _pending_years(today)
    pg_years = list(range(2009, last + 1))
    return (
        _royalties_annual(
            "royalties-uniao", "Royalties — União", pg_years, _ru_url, pending
        )
        + _royalties_annual(
            "royalties-estado", "Royalties — Estados", pg_years, _re_url, pending
        )
        + _royalties_annual(
            "royalties-municipio", "Royalties — Municípios", pg_years, _rm_url, pending
        )
        + _royalties_statics()
        + _royalties_annual(
            "preco-ref-gn",
            "Preço de referência gás natural",
            list(range(2010, last + 1)),
            _gn_ref_url,
            pending,
        )
        + _royalties_annual(
            "preco-ref-petroleo",
            "Preço de referência petróleo",
            list(range(2018, last + 1)),
            _petro_ref_url,
            pending,
        )
    )


_royalties_entries: list[DatasetEntry] = _royalties_entries_list()


# ===========================================================================
# Logística, Qualidade e Poços — Onda 3b
# ===========================================================================

# ---------------------------------------------------------------------------
# movimentacao-gn — Movimentação de Gás Natural em Gasodutos
# ---------------------------------------------------------------------------

_MOV_GN_BASE = (
    f"{_BASE}/arquivos-movimentacao-de-gas-natural-em-gasodutos-de-transporte"
)


def _mov_gn_url(year: int, month: int) -> str:
    m_name = _PT_LOWER[month]
    if year >= 2026:
        return f"{_MOV_GN_BASE}/{year}/gn_{m_name}_{year}.csv"
    elif year == 2025:
        if month in (1, 2):
            return f"{_MOV_GN_BASE}/2025/gn-{m_name}.csv"
        return f"{_MOV_GN_BASE}/2025/gn_{m_name}_2025.csv"
    elif year == 2024:
        if month == 12:
            return f"{_MOV_GN_BASE}/2024/gn_dezembro_2024.csv"
        return f"{_MOV_GN_BASE}/2024/gn-{m_name}.csv"
    elif year == 2023:
        if month == 11:
            return f"{_MOV_GN_BASE}/2023/gn_novembro_2023.csv"
        return f"{_MOV_GN_BASE}/2023/gn-{m_name}-2023.csv"
    elif year == 2022:
        return f"{_MOV_GN_BASE}/2022/gn-{m_name}.csv"
    else:  # 2021
        if month <= 4:
            return f"{_MOV_GN_BASE}/2021/gn-{m_name}-2021_rev1.csv"
        return f"{_MOV_GN_BASE}/2021/gn-{m_name}-2021.csv"


_MOV_GN_PUBLICATION_LAG_MONTHS = 1  # nov/2026 estava publicado em 23/12/2026


def _mov_gn_entries_list(today: dt.date | None = None) -> list[DatasetEntry]:
    """Meses de 2021 até ``hoje - defasagem``; o último leva ``pending_publication``.

    O mês ainda não publicado dá 404, que o sync trata como "ainda não publicado".
    """
    today = today or dt.date.today()
    pending = _last_expected_period(today, lag_months=_MOV_GN_PUBLICATION_LAG_MONTHS)
    entries: list[DatasetEntry] = []
    for year in range(2021, today.year + 1):
        last = _last_published_month(
            today, year, lag_months=_MOV_GN_PUBLICATION_LAG_MONTHS
        )
        for month in range(1, last + 1):
            entry = _mon_entry(
                "movimentacao-gn",
                "movimentacao-gn",
                "Movimentação de gás natural em gasodutos",
                year,
                month,
                _mov_gn_url(year, month),
                "csv",
            )
            if (year, month) == pending:
                entry["pending_publication"] = True
            entries.append(entry)
    return entries


_mov_gn_entries: list[DatasetEntry] = _mov_gn_entries_list()

# ---------------------------------------------------------------------------
# tancagem — Tancagem do Abastecimento Nacional de Combustíveis
# ---------------------------------------------------------------------------

_TANC_BASE = (
    f"{_BASE}/arquivos-tancagem-do-abastecimento-nacional-de-combustiveis/dados-abertos"
)


def _tancagem_entries_list() -> list[DatasetEntry]:
    entries = []
    # 2026: Jan-Apr e maio-a-setembro (month=9)
    for m in range(1, 5):
        m_name = _PT_LOWER[m]
        entries.append(
            _mon_entry(
                "tancagem",
                "tancagem",
                "Tancagem do abastecimento",
                2026,
                m,
                f"{_TANC_BASE}/2026/{m_name}.csv",
                "csv",
            )
        )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2026,
            9,
            f"{_TANC_BASE}/2026/maio-a-setembro.csv",
            "csv",
        )
    )
    # 2025: Jan-Mar, maio-junho (month=6), julho-agosto (month=8),
    # setembro-a-novembro (month=11), dezembro
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2025,
            1,
            f"{_TANC_BASE}/2025/janeiro.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2025,
            2,
            f"{_TANC_BASE}/2025/fevereiro.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2025,
            3,
            f"{_TANC_BASE}/2025/marco.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento (Maio a Junho)",
            2025,
            6,
            f"{_TANC_BASE}/2025/maio-junho.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento (Julho a Agosto)",
            2025,
            8,
            f"{_TANC_BASE}/2025/julho-agosto.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento (Setembro a Novembro)",
            2025,
            11,
            f"{_TANC_BASE}/2025/setembro-a-novembro.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2025,
            12,
            f"{_TANC_BASE}/2025/dezembro.csv",
            "csv",
        )
    )

    # 2024: Jan, Feb, marco-julho (month=7), Aug, setembro-outubro (month=10), Nov, Dec
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2024,
            1,
            f"{_TANC_BASE}/2024/janeiro.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2024,
            2,
            f"{_TANC_BASE}/2024/fevereiro.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento (Março a Julho)",
            2024,
            7,
            f"{_TANC_BASE}/2024/marco-julho.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2024,
            8,
            f"{_TANC_BASE}/2024/agosto.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento (Setembro e Outubro)",
            2024,
            10,
            f"{_TANC_BASE}/2024/setembro-outubro.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2024,
            11,
            f"{_TANC_BASE}/2024/novembro.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2024,
            12,
            f"{_TANC_BASE}/2024/dezembro.csv",
            "csv",
        )
    )

    # 2023: Jan-Dec (except Jul)
    for m in (1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12):
        m_name = _PT_LOWER[m]
        entries.append(
            _mon_entry(
                "tancagem",
                "tancagem",
                "Tancagem do abastecimento",
                2023,
                m,
                f"{_TANC_BASE}/2023/{m_name}.csv",
                "csv",
            )
        )

    # 2022: Jun-Dec
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2022,
            6,
            f"{_TANC_BASE}/2022/tancagem_terminais_dados_abertos_junho_2022.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2022,
            7,
            f"{_TANC_BASE}/2022/tancagem_terminais_dados_abertos_julho_2022.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2022,
            8,
            f"{_TANC_BASE}/2022/tancagem_terminais_dados_abertos_v1.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2022,
            9,
            f"{_TANC_BASE}/2022/tancagem_terminais_dados_abertos_2022_09_01.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2022,
            10,
            f"{_TANC_BASE}/2022/tancagem_terminais_dados_abertos_outubro_2022-csv.xlsx",
            "xlsx",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2022,
            11,
            f"{_TANC_BASE}/2022/tancagem_terminais_dados_abertos_novembro_2022.csv",
            "csv",
        )
    )
    entries.append(
        _mon_entry(
            "tancagem",
            "tancagem",
            "Tancagem do abastecimento",
            2022,
            12,
            f"{_TANC_BASE}/2022/tancagem_terminais_dados_abertos_dezembro_2022.csv",
            "csv",
        )
    )

    return entries


_tancagem_entries = _tancagem_entries_list()

# ---------------------------------------------------------------------------
# pmqc — Monitoramento da Qualidade dos Combustíveis
# ---------------------------------------------------------------------------

_PMQC_BASE = f"{_BASE}/pmqc"

# Desde nov/2026 a ANP publica o PMQC em ZIP: um por ano (2016-2025, com os CSV e
# JSON de cada mês dentro) e um por mês em 2026 (um CSV e um JSON). Antes eram
# arquivos mensais soltos, hoje todos em 404. O ZIP mensal mantém o ``base_id``
# ``pmqc-csv`` (e o caminho ``pmqc-csv_AAAA-MM``) para o lake seguir o mesmo layout.
_PMQC_FIRST_YEAR = 2016
_PMQC_LAST_ZIP_YEAR = 2025  # a partir de 2026 o arquivo é mensal
_PMQC_PUBLICATION_LAG_MONTHS = 1  # o mês corrente ainda não foi publicado


def _pmqc_entries_list(today: dt.date | None = None) -> list[DatasetEntry]:
    """Entradas do PMQC: ZIP anual até 2025 e ZIP mensal do ano corrente.

    O ano corrente vai até ``hoje - defasagem`` meses; um mês ainda não publicado
    dá 404, que o sync trata como pulado.
    """
    today = today or dt.date.today()
    entries: list[DatasetEntry] = []
    for year in range(_PMQC_FIRST_YEAR, _PMQC_LAST_ZIP_YEAR + 1):
        entries.append(
            DatasetEntry(
                id=f"pmqc-csv-{year}",
                base_id="pmqc-csv",
                name=f"Qualidade combustíveis PMQC (CSV e JSON, ano) — {year}",
                url=f"{_PMQC_BASE}/pmqc_{year}.zip",
                ext="zip",
                group="pmqc",
                source=_SOURCE,
                year=year,
                semester=None,
                month=None,
            )
        )
    last_month = _last_published_month(
        today, today.year, lag_months=_PMQC_PUBLICATION_LAG_MONTHS
    )
    for year in range(_PMQC_LAST_ZIP_YEAR + 1, today.year + 1):
        max_month = last_month if year == today.year else 12
        for month in range(1, max_month + 1):
            entries.append(
                _mon_entry(
                    "pmqc",
                    "pmqc-csv",
                    "Qualidade combustíveis PMQC (CSV e JSON)",
                    year,
                    month,
                    f"{_PMQC_BASE}/pmqc_{year}_{month:02d}.zip",
                    "zip",
                )
            )
    return entries


_pmqc_entries = _pmqc_entries_list()

# ---------------------------------------------------------------------------
# movimentacao-derivados — Logística de Derivados (ZIPs)
# ---------------------------------------------------------------------------

_MDPG_BASE = f"{_BASE}/mdpg"
_movimentacao_derivados_entries: list[DatasetEntry] = [
    _static(
        "movimentacao-derivados",
        _SOURCE,
        "mdpg-asfalto",
        "Movimentação de asfalto",
        f"{_MDPG_BASE}/asfalto.zip",
        "zip",
    ),
    _static(
        "movimentacao-derivados",
        _SOURCE,
        "mdpg-aviacao",
        "Movimentação de combustível de aviação",
        f"{_MDPG_BASE}/aviacao.zip",
        "zip",
    ),
    _static(
        "movimentacao-derivados",
        _SOURCE,
        "mdpg-liquidos",
        "Movimentação de combustíveis líquidos",
        f"{_MDPG_BASE}/liquidos.zip",
        "zip",
    ),
    _static(
        "movimentacao-derivados",
        _SOURCE,
        "mdpg-glp",
        "Movimentação de GLP",
        f"{_MDPG_BASE}/glp.zip",
        "zip",
    ),
    _static(
        "movimentacao-derivados",
        _SOURCE,
        "mdpg-lubrificante",
        "Movimentação de lubrificantes",
        f"{_MDPG_BASE}/lubrificante.zip",
        "zip",
    ),
    _static(
        "movimentacao-derivados",
        _SOURCE,
        "mdpg-solvente",
        "Movimentação de solventes",
        f"{_MDPG_BASE}/solvente.zip",
        "zip",
    ),
    _static(
        "movimentacao-derivados",
        _SOURCE,
        "mdpg-trr",
        "Movimentação TRR",
        f"{_MDPG_BASE}/trr.zip",
        "zip",
    ),
    _static(
        "movimentacao-derivados",
        _SOURCE,
        "mdpg-fornecedores",
        "Fornecedores e vendas diretas",
        f"{_MDPG_BASE}/fornecedores-vendas-diretas.zip",
        "zip",
    ),
    _static(
        "movimentacao-derivados",
        _SOURCE,
        "mdpg-logistica",
        "Movimentação logística de abastecimento",
        f"{_MDPG_BASE}/movimentacaologistica.zip",
        "zip",
    ),
]

# ---------------------------------------------------------------------------
# producao-poco-abertos — Produção por Poço
# ---------------------------------------------------------------------------

_POCOS_BASE = f"{_BASE}/arquivos-producao-de-petroleo-e-gas-natural-por-poco"


def _producao_poco_abertos_list() -> list[DatasetEntry]:
    entries = []
    # 2023: Jan-Dec (monthly)
    for m in range(1, 13):
        entries.append(
            _mon_entry(
                "producao-poco-abertos",
                "producao-poco-da",
                "Produção por poço",
                2023,
                m,
                f"{_POCOS_BASE}/2023/producao-{m:02d}.zip",
                "zip",
            )
        )
    # 2022: Jan-Dec (monthly)
    for m in range(1, 13):
        if m == 5:
            url = f"{_POCOS_BASE}/2022/2022_05_producao.zip"
        elif m == 11:
            url = f"{_POCOS_BASE}/2022/2022_11_producao.zip"
        elif m == 12:
            url = f"{_POCOS_BASE}/2022/2022_12_producao.zip"
        else:
            url = f"{_POCOS_BASE}/2022/producao-2022-{m:02d}.zip"
        entries.append(
            _mon_entry(
                "producao-poco-abertos",
                "producao-poco-da",
                "Produção por poço",
                2022,
                m,
                url,
                "zip",
            )
        )
    # 2021: Jan-Dec (monthly)
    for m in range(1, 13):
        if m <= 7:
            url = f"{_POCOS_BASE}/2021_{m:02d}_producao.zip"
        else:
            url = f"{_POCOS_BASE}/2021-{m:02d}-producao.zip"
        entries.append(
            _mon_entry(
                "producao-poco-abertos",
                "producao-poco-da",
                "Produção por poço",
                2021,
                m,
                url,
                "zip",
            )
        )
    # 2005-2020: annual
    for y in range(2005, 2021):
        entries.append(
            DatasetEntry(
                id=f"producao-poco-da-{y}",
                base_id="producao-poco-da",
                name=f"Produção por poço — {y}",
                url=f"{_POCOS_BASE}/producao-por-poco-{y}.zip",
                ext="zip",
                group="producao-poco-abertos",
                source=_SOURCE,
                year=y,
                semester=None,
                month=None,
            )
        )
    return entries


_producao_poco_abertos_entries = _producao_poco_abertos_list()


# ===========================================================================
# Fase de Desenvolvimento e Produção (FDP) — Onda 3c
# ===========================================================================

_FDP_BASE = (
    f"{_BASE}/arquivos-fase-de-desenvolvimento-e-producao/"
    "arquivos-producao-de-petroleo-e-gas-natural-nacional"
)

# ---------------------------------------------------------------------------
# producao-fdp-mar — Produção em Mar
# ---------------------------------------------------------------------------

_FDP_MAR_BASE = f"{_FDP_BASE}/pm"


_FDP_MAR_FIRST_YEAR = 2019
_FDP_MAR_MIN_LAST_YEAR = 2026  # último ano do histórico fixo do catálogo


def _fdp_mar_entries_list(today: dt.date | None = None) -> list[DatasetEntry]:
    today = today or dt.date.today()
    entries = []
    # 2019 até o ano corrente: anual. O do ano corrente pode ainda não existir
    # (``pending_publication``: o 404 vira "ainda não publicado").
    for y in range(_FDP_MAR_FIRST_YEAR, max(_FDP_MAR_MIN_LAST_YEAR, today.year) + 1):
        if y == 2024:
            url = f"{_FDP_MAR_BASE}/producao_por_poco_2024.csv"
        else:
            url = f"{_FDP_MAR_BASE}/producao-mar-{y}.csv"
        entry = DatasetEntry(
            id=f"producao-fdp-mar-{y}",
            base_id="producao-fdp-mar",
            name=f"Produção em mar — {y}",
            url=url,
            ext="csv",
            group="producao-fdp-mar",
            source=_SOURCE,
            year=y,
            semester=None,
            month=None,
        )
        if y == today.year:
            entry["pending_publication"] = True
        entries.append(entry)

    # Consolidated ranges
    consolidations = [
        ("2016-2018", 2018),
        ("2013-2015", 2015),
        ("2010-2012", 2012),
        ("2005-2009", 2009),
        ("2001-2004", 2004),
        ("1998-2000", 2000),
        ("1994-1997", 1997),
        ("1989-1993", 1993),
        ("1980-1988", 1988),
        ("1941-1979", 1979),
    ]
    for range_str, end_year in consolidations:
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-mar-{range_str}",
                base_id="producao-fdp-mar",
                name=f"Produção em mar consolidada — {range_str}",
                url=f"{_FDP_MAR_BASE}/producao-mar-{range_str}.csv",
                ext="csv",
                group="producao-fdp-mar",
                source=_SOURCE,
                year=end_year,
                semester=None,
                month=None,
            )
        )
    return entries


_fdp_mar_entries = _fdp_mar_entries_list()

# ---------------------------------------------------------------------------
# producao-fdp-terra — Produção em Terra
# ---------------------------------------------------------------------------

_FDP_TERRA_BASE = f"{_FDP_BASE}/pt"


# Trimestres encerrados mais recentes que ainda podem não estar publicados
# (estimativa: a ANP publica o trimestre depois do fechamento, sem prazo fixo).
_FDP_TERRA_PENDING_QUARTERS = 2
_FDP_TERRA_RULE_FROM_YEAR = 2026  # primeiro ano gerado por regra (antes, literal)


def _fdp_terra_recent(today: dt.date) -> list[DatasetEntry]:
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
                    url=f"{_FDP_TERRA_BASE}/{year}/"
                    f"producao_por_poco_terra_{year}_{q}_trim.csv",
                    ext="csv",
                    group="producao-fdp-terra",
                    source=_SOURCE,
                    year=year,
                    semester=None,
                    month=q * 3,
                )
            )
    for entry in entries[:_FDP_TERRA_PENDING_QUARTERS]:
        entry["pending_publication"] = True
    return entries


def _fdp_terra_entries_list(today: dt.date | None = None) -> list[DatasetEntry]:
    today = today or dt.date.today()
    entries = _fdp_terra_recent(today)

    # 2025: Q1-Q4 (months: 3, 6, 9, 12)
    for q in range(1, 5):
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-terra-2025-q{q}",
                base_id="producao-fdp-terra",
                name=f"Produção em terra — {q}º trim. 2025",
                url=f"{_FDP_TERRA_BASE}/2025/producao_por_poco_terra_2025_{q}_trim.csv",
                ext="csv",
                group="producao-fdp-terra",
                source=_SOURCE,
                year=2025,
                semester=None,
                month=q * 3,
            )
        )

    # 2024: Q1-Q4
    for q in range(1, 5):
        if q == 4:
            url = f"{_FDP_TERRA_BASE}/2024/producao_por_poco_terra_trim_4.csv"
        else:
            url = f"{_FDP_TERRA_BASE}/2024/producao-por-poco-terra-trim-{q}.csv"
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-terra-2024-q{q}",
                base_id="producao-fdp-terra",
                name=f"Produção em terra — {q}º trim. 2024",
                url=url,
                ext="csv",
                group="producao-fdp-terra",
                source=_SOURCE,
                year=2024,
                semester=None,
                month=q * 3,
            )
        )

    # 2023: Q1-Q4
    for q in range(1, 5):
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-terra-2023-q{q}",
                base_id="producao-fdp-terra",
                name=f"Produção em terra — {q}º trim. 2023",
                url=f"{_FDP_TERRA_BASE}/2023/producao-terra-{q}-trim.csv",
                ext="csv",
                group="producao-fdp-terra",
                source=_SOURCE,
                year=2023,
                semester=None,
                month=q * 3,
            )
        )

    # 2022: Q1-Q4
    for q in range(1, 5):
        if q in (1, 2):
            url = f"{_FDP_TERRA_BASE}/2022/producao-terra-2022-{q}-trim.csv"
        else:
            url = f"{_FDP_TERRA_BASE}/2022/producao-terra-{q}-trim.csv"
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-terra-2022-q{q}",
                base_id="producao-fdp-terra",
                name=f"Produção em terra — {q}º trim. 2022",
                url=url,
                ext="csv",
                group="producao-fdp-terra",
                source=_SOURCE,
                year=2022,
                semester=None,
                month=q * 3,
            )
        )

    # 2021: Q1-Q4
    for q in range(1, 5):
        if q == 2:
            url = f"{_FDP_TERRA_BASE}/2021/producao-terra-2021-2-trim-ago21.csv"
        else:
            url = f"{_FDP_TERRA_BASE}/2021/producao-terra-2021-{q}-trim.csv"
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-terra-2021-q{q}",
                base_id="producao-fdp-terra",
                name=f"Produção em terra — {q}º trim. 2021",
                url=url,
                ext="csv",
                group="producao-fdp-terra",
                source=_SOURCE,
                year=2021,
                semester=None,
                month=q * 3,
            )
        )

    # 2020: Q1-Q4
    for q in range(1, 5):
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-terra-2020-q{q}",
                base_id="producao-fdp-terra",
                name=f"Produção em terra — {q}º trim. 2020",
                url=f"{_FDP_TERRA_BASE}/2020/producao-terra-2020-{q}-trim.csv",
                ext="csv",
                group="producao-fdp-terra",
                source=_SOURCE,
                year=2020,
                semester=None,
                month=q * 3,
            )
        )

    # 2019: Q1-Q4
    for q in range(1, 5):
        if q == 1:
            url = f"{_FDP_TERRA_BASE}/2019/producaoterra20191trim.csv"
        elif q in (2, 3):
            url = f"{_FDP_TERRA_BASE}/2019/producao-terra-2019-{q}trim.csv"
        else:
            url = f"{_FDP_TERRA_BASE}/2019/producao-terra-2019-4-trim.csv"
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-terra-2019-q{q}",
                base_id="producao-fdp-terra",
                name=f"Produção em terra — {q}º trim. 2019",
                url=url,
                ext="csv",
                group="producao-fdp-terra",
                source=_SOURCE,
                year=2019,
                semester=None,
                month=q * 3,
            )
        )

    # 2018-2016: Q1-Q4
    for y in (2018, 2017, 2016):
        for q in range(1, 5):
            entries.append(
                DatasetEntry(
                    id=f"producao-fdp-terra-{y}-q{q}",
                    base_id="producao-fdp-terra",
                    name=f"Produção em terra — {q}º trim. {y}",
                    url=f"{_FDP_TERRA_BASE}/{y}/producao-terra-{y}-{q}trim.csv",
                    ext="csv",
                    group="producao-fdp-terra",
                    source=_SOURCE,
                    year=y,
                    semester=None,
                    month=q * 3,
                )
            )

    # 2015-1989: Semestrais
    for y in range(1989, 2016):
        for s in (1, 2):
            entries.append(
                DatasetEntry(
                    id=f"producao-fdp-terra-{y}-s{s}",
                    base_id="producao-fdp-terra",
                    name=f"Produção em terra — {s}º sem. {y}",
                    url=f"{_FDP_TERRA_BASE}/{y}/producao-terra-{y}-{s}sem.csv",
                    ext="csv",
                    group="producao-fdp-terra",
                    source=_SOURCE,
                    year=y,
                    semester=s,
                    month=None,
                )
            )

    # 1988-1983: Anual under pt/1988-1983/
    for y in range(1983, 1989):
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-terra-{y}",
                base_id="producao-fdp-terra",
                name=f"Produção em terra — {y}",
                url=f"{_FDP_TERRA_BASE}/1988-1983/producao-terra-{y}.csv",
                ext="csv",
                group="producao-fdp-terra",
                source=_SOURCE,
                year=y,
                semester=None,
                month=None,
            )
        )

    # Older consolidated ranges under pt/1982-1941/
    consolidations = [
        ("1981-1982", 1982),
        ("1978-1980", 1980),
        ("1975-1977", 1977),
        ("1970-1974", 1974),
        ("1967-1970", 1970),
        ("1941-1966", 1966),
    ]
    for range_str, end_year in consolidations:
        entries.append(
            DatasetEntry(
                id=f"producao-fdp-terra-{range_str}",
                base_id="producao-fdp-terra",
                name=f"Produção em terra consolidada — {range_str}",
                url=f"{_FDP_TERRA_BASE}/1982-1941/producao-terra-{range_str}.csv",
                ext="csv",
                group="producao-fdp-terra",
                source=_SOURCE,
                year=end_year,
                semester=None,
                month=None,
            )
        )
    return entries


_fdp_terra_entries = _fdp_terra_entries_list()


# ===========================================================================
# Regulação, Fiscalização e E&P — Expansão de Dados Abertos
# ===========================================================================

# ---------------------------------------------------------------------------
# autorizacoes-gn — Autorizações de Gás Natural
# ---------------------------------------------------------------------------

_AUT_GN = f"{_BASE}/autorizacoes-gas-natural"
_autorizacoes_gn_entries: list[DatasetEntry] = [
    _static(
        "autorizacoes-gn",
        _SOURCE,
        "autorizacoes-gn-csv",
        "Autorizações de construção e operação de instalações de gás natural (CSV)",
        f"{_AUT_GN}/autorizacoes-construcao-operacao-gas-natural.csv",
        "csv",
    ),
    _static(
        "autorizacoes-gn",
        _SOURCE,
        "autorizacoes-gn-xlsx",
        "Autorizações de construção e operação de instalações de gás natural (Excel)",
        f"{_AUT_GN}/autorizacoes-construcao-operacao-gas-natural.xlsx",
        "xlsx",
    ),
]

# ---------------------------------------------------------------------------
# distribuidores — Distribuidores de Combustíveis Líquidos
# ---------------------------------------------------------------------------

_DCL = f"{_BASE}/dcl"
_distribuidores_entries: list[DatasetEntry] = [
    _static(
        "distribuidores",
        _SOURCE,
        "distribuidores-filiais",
        "Distribuidores de combustíveis líquidos autorizados ao exercício da atividade",
        f"{_DCL}/planilha-aea-filiais.csv",
        "csv",
    ),
    _static(
        "distribuidores",
        _SOURCE,
        "distribuidores-cessao-espaco",
        "Contratos de cessão de espaço ou carregamento homologados pela ANP",
        f"{_DCL}/ce-cr.csv",
        "csv",
    ),
    _static(
        "distribuidores",
        _SOURCE,
        "distribuidores-inutilizadores-glp",
        "Agentes inutilizadores de botijões de GLP cadastrados",
        f"{_DCL}/inutilizadores.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# multas — Multas Aplicadas com Vencimento a partir de 2016
# ---------------------------------------------------------------------------

_MAV = f"{_BASE}/mav"
_multas_entries: list[DatasetEntry] = [
    _static(
        "multas",
        _SOURCE,
        "multas-2016-2019",
        "Multas aplicadas pela ANP — 2016 a 2019",
        f"{_MAV}/multas-aplicadas-2016a2019.csv",
        "csv",
    ),
    _static(
        "multas",
        _SOURCE,
        "multas-2020",
        "Multas aplicadas pela ANP — 2020",
        f"{_MAV}/multas-aplicadas-2020.csv",
        "csv",
    ),
    _static(
        "multas",
        _SOURCE,
        "multas-2021",
        "Multas aplicadas pela ANP — 2021",
        # O servidor entrega este ".xlsx" como CSV em texto (BOM + título). A
        # validação do download segue a extensão do nome salvo, então a entrada
        # grava como ".csv" (ZIP inválido, todo dia, enquanto o nome era ".xlsx").
        f"{_MAV}/multas-2021-junho22.xlsx",
        "csv",
    ),
    _static(
        "multas",
        _SOURCE,
        "multas-2022",
        "Multas aplicadas pela ANP — 2022",
        f"{_MAV}/multas-aplicadas-2022.csv",
        "csv",
    ),
    _static(
        "multas",
        _SOURCE,
        "multas-2023",
        "Multas aplicadas pela ANP — 2023",
        f"{_MAV}/multas-aplicadas-2023.csv",
        "csv",
    ),
    _static(
        "multas",
        _SOURCE,
        "multas-2024",
        "Multas aplicadas pela ANP — 2024",
        f"{_MAV}/multas-aplicadas-2024.csv",
        "csv",
    ),
    _static(
        "multas",
        _SOURCE,
        "multas-2025",
        "Multas aplicadas pela ANP — 2025",
        f"{_MAV}/multas-aplicadas-2025.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# fiscalizacao-conteudo-local — Fiscalização de Conteúdo Local em E&P
# ---------------------------------------------------------------------------

_FISC_CL = f"{_BASE}/fiscalizacao-de-conteudo-local"
_fisc_conteudo_local_entries: list[DatasetEntry] = [
    _static(
        "fiscalizacao-conteudo-local",
        _SOURCE,
        "fisc-cl-exploracao-r1-r6",
        "Fiscalização de Conteúdo Local — Exploração (1ª a 6ª Rodadas)",
        f"{_FISC_CL}/fiscalizacao-exploracao-r1-r6-1.csv",
        "csv",
    ),
    _static(
        "fiscalizacao-conteudo-local",
        _SOURCE,
        "fisc-cl-exploracao-r7-aditados",
        "Fiscalização de Conteúdo Local — Exploração (7ª Rodada em diante / Aditados)",
        f"{_FISC_CL}/fiscalizacao-exploracao-r7-aditados-1.csv",
        "csv",
    ),
    _static(
        "fiscalizacao-conteudo-local",
        _SOURCE,
        "fisc-cl-desenv-mar",
        "Fiscalização de Conteúdo Local — Desenvolvimento Mar (Aditados)",
        f"{_FISC_CL}/fiscalizacao-desenvolvimento-mar.csv",
        "csv",
    ),
    _static(
        "fiscalizacao-conteudo-local",
        _SOURCE,
        "fisc-cl-desenv-terra",
        "Fiscalização de Conteúdo Local — Desenvolvimento Terra (Aditados)",
        f"{_FISC_CL}/fiscalizacao-desenvolvimento-terra.csv",
        "csv",
    ),
    _static(
        "fiscalizacao-conteudo-local",
        _SOURCE,
        "fisc-cl-desenv-r1-r4",
        "Fiscalização de Conteúdo Local — Desenvolvimento (1ª a 4ª Rodadas)",
        f"{_FISC_CL}/fiscalizacao-desenvolvimento-r1-r4.csv",
        "csv",
    ),
    _static(
        "fiscalizacao-conteudo-local",
        _SOURCE,
        "fisc-cl-desenv-r5-r6",
        "Fiscalização de Conteúdo Local — Desenvolvimento (5ª e 6ª Rodadas)",
        f"{_FISC_CL}/fiscalizacao-desenvolvimento-r5-r6.csv",
        "csv",
    ),
    _static(
        "fiscalizacao-conteudo-local",
        _SOURCE,
        "fisc-cl-desenv-r7",
        "Fiscalização de Conteúdo Local — Desenvolvimento (7ª Rodada em diante)",
        f"{_FISC_CL}/fiscalizacao-desenvolvimento-r7.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# aditamento-conteudo-local — Aditamento de Conteúdo Local
# ---------------------------------------------------------------------------

_ADIT_CL = f"{_BASE}/arquivos-aditamento-conteudo-local"
_aditamento_conteudo_local_entries: list[DatasetEntry] = [
    _static(
        "aditamento-conteudo-local",
        _SOURCE,
        "aditamento-conteudo-local",
        "Planilha de aditamento de conteúdo local (Resolução ANP 726/2018)",
        f"{_ADIT_CL}/planilha-aditamento-conteudo-local.csv",
        "csv",
    ),
]

# ---------------------------------------------------------------------------
# acervo-dados-tecnicos — Acervo de Dados Técnicos (BDEP)
# ---------------------------------------------------------------------------

_ADT = f"{_BASE}/arquivos-acervo-de-dados-tecnicos"
_adt_static: list[DatasetEntry] = [
    _static(
        "acervo-dados-tecnicos",
        _SOURCE,
        "adt-programas-geofisicos",
        "Tabela de programas geofísicos (sísmica 2D/3D)",
        f"{_ADT}/tabela-programas-geofisicos.csv",
        "csv",
    ),
    _static(
        "acervo-dados-tecnicos",
        _SOURCE,
        "adt-dados-geoquimicos",
        "Tabela de dados de geoquímica",
        f"{_ADT}/tabela-dados-geoquimicos.csv",
        "csv",
    ),
    _static(
        "acervo-dados-tecnicos",
        _SOURCE,
        "adt-levantamentos-geoquimicos",
        "Tabela de levantamentos geoquímicos",
        f"{_ADT}/tabela-levantamentos-geoquimicos.csv",
        "csv",
    ),
    _static(
        "acervo-dados-tecnicos",
        _SOURCE,
        "adt-estudos",
        "Tabela de estudos geológicos, geofísicos e geoquímicos",
        f"{_ADT}/tabela-de-estudos.csv",
        "csv",
    ),
    _static(
        "acervo-dados-tecnicos",
        _SOURCE,
        "adt-promar",
        "Dados técnicos marítimos do PROMAR",
        f"{_ADT}/dados-tecnicos-maritimos-promar.csv",
        "csv",
    ),
]
_adt_pocos: list[DatasetEntry] = [
    _static(
        "acervo-dados-tecnicos",
        _SOURCE,
        f"adt-pocos-publicos-{y}",
        f"Poços perfurados públicos — {y}",
        f"{_ADT}/pocos-publicos-{y}.csv",
        "csv",
    )
    for y in (2023, 2022, 2021, 2020, 2019)
]
_adt_sismica: list[DatasetEntry] = [
    _static(
        "acervo-dados-tecnicos",
        _SOURCE,
        f"adt-sismicos-publicos-{y}",
        f"Dados sísmicos públicos — {y}",
        f"{_ADT}/sismicos-publicos-{y}.csv",
        "csv",
    )
    for y in (2023, 2022, 2021, 2020, 2019)
]
_acervo_dados_tecnicos_entries: list[DatasetEntry] = (
    _adt_static + _adt_pocos + _adt_sismica
)

# ---------------------------------------------------------------------------
# amostras-rochas-fluidos — Amostras de Rochas e Fluidos
# ---------------------------------------------------------------------------

_ARF = f"{_BASE}/arquivos-amostras-de-rochas-e-fluidos"
_arf_acervo = f"{_ARF}/acervo-de-amostras"
_arf_depositarias = (
    f"{_ARF}/valores-praticados-pelas-fieis-depositarias-para-atendimento-das-saas"
)


def _arf_consolidacao_lista(today: dt.date | None = None) -> list[DatasetEntry]:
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
            _SOURCE,
            f"arf-consolidacao-{y}",
            f"Consolidação de amostras de rochas e fluidos — {y}",
            f"{_arf_acervo}/2019-consolidacao.zip"
            if y == 2019
            else f"{_arf_acervo}/2018-consolidacao.zip"
            if y == 2018
            else f"{_arf_acervo}/consolidacao-{y}.zip",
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


_arf_consolidacao: list[DatasetEntry] = _arf_consolidacao_lista() + [
    _static(
        "amostras-rochas-fluidos",
        _SOURCE,
        "arf-consolidacao-daa-2016",
        "Consolidação DAA — 2016",
        f"{_arf_acervo}/consolidacao-daa-2016.csv",
        "csv",
    ),
    _static(
        "amostras-rochas-fluidos",
        _SOURCE,
        "arf-consolidacao-daa-laminas-2016",
        "Consolidação DAA Lâminas — 2016",
        f"{_arf_acervo}/consolidacao-daa-laminas-2016.csv",
        "csv",
    ),
    _static(
        "amostras-rochas-fluidos",
        _SOURCE,
        "arf-consolidacao-daa-2015",
        "Consolidação DAA — 2015",
        f"{_arf_acervo}/consolidacao-daa-2015.csv",
        "csv",
    ),
    _static(
        "amostras-rochas-fluidos",
        _SOURCE,
        "arf-consolidacao-daa-petrobras-2015",
        "Consolidação DAA Petrobras — 2015",
        f"{_arf_acervo}/consolidacao-daa-petrobras-2015.csv",
        "csv",
    ),
]


def _arf_depositarias_lista(today: dt.date | None = None) -> list[DatasetEntry]:
    """Valores das fiéis depositárias de 2016 ao ano de ``today``, o mais novo antes.

    O do ano corrente leva ``pending_publication``: a ANP pode ainda não o ter aberto.
    """
    today = today or dt.date.today()
    entries = []
    for y in range(max(2026, today.year), 2015, -1):
        entry = _static(
            "amostras-rochas-fluidos",
            _SOURCE,
            f"arf-depositarias-{y}",
            f"Valores praticados pelas fiéis depositárias (SAAs) — {y}",
            f"{_arf_depositarias}/valores-depositarias-saas-2021-1.zip"
            if y == 2021
            else f"{_arf_depositarias}/valores-depositarias-saas-{y}.zip",
            "zip",
        )
        if y == today.year:
            entry["pending_publication"] = True
        entries.append(entry)
    return entries


_arf_dep_entries: list[DatasetEntry] = _arf_depositarias_lista()

_amostras_rochas_fluidos_entries: list[DatasetEntry] = (
    _arf_consolidacao + _arf_dep_entries
)

# ---------------------------------------------------------------------------
# pdi — Pesquisa, Desenvolvimento e Inovação
# ---------------------------------------------------------------------------

_PDI = f"{_BASE}/arquivos-pdi"
_pdi_entries: list[DatasetEntry] = [
    _static(
        "pdi",
        _SOURCE,
        "pdi-obrigacao",
        "Obrigação de investimentos em PD&I por empresa petrolífera",
        f"{_PDI}/obrigacaopdi.csv",
        "csv",
    ),
    _static(
        "pdi",
        _SOURCE,
        "pdi-prh",
        "Investimentos no Programa de Recursos Humanos da ANP (PRH-ANP)",
        f"{_PDI}/investimentos-prh.csv",
        "csv",
    ),
    _static(
        "pdi",
        _SOURCE,
        "pdi-unidades-pesquisa",
        "Credenciamento de unidades de pesquisa — áreas, temas e subtemas",
        # Desde dezembro de 2026 o servidor entrega este ".xlsx" como CSV em texto
        # (ISO-8859-1, separado por ponto e vírgula). A validação do download segue a
        # extensão do nome salvo, então a entrada grava como ".csv" (ZIP inválido, todo
        # dia, enquanto o nome era ".xlsx").
        f"{_PDI}/dados-abertos-unidades-pesquisa-area-tema-subtema.xlsx",
        "csv",
    ),
    _static(
        "pdi",
        _SOURCE,
        "pdi-projetos-rt-3-2015",
        "Projetos RT 3/2015 iniciados até 2026",
        f"{_PDI}/projetos-rt-3-2015.csv",
        "csv",
    ),
    _static(
        "pdi",
        _SOURCE,
        "pdi-projetos-rt-5-2005",
        "Projetos RT 5/2005",
        f"{_PDI}/projetos-rt-5-2005.csv",
        "csv",
    ),
]


# ---------------------------------------------------------------------------
# Arquivos acumulados: o intervalo de anos vai no nome
# ---------------------------------------------------------------------------

# ``<prefixo>-AAAA-AAAA.<ext>`` (``vendas-combustiveis-m3-1990-2025.csv``). Quando
# a ANP republica o acumulado com o ano novo, o nome troca o ano final e o antigo
# deixa de existir (404). O catálogo guarda o nome confirmado e, como reserva, os
# nomes com o ano final mais novo, até o ano de hoje: o 404 do nome confirmado leva
# ao próximo, sem mudar o id nem o nome do arquivo no acervo. ``anp discover``
# continua relatando o nome novo (``accumulated_differs``).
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


for _accumulated in (
    _vdpb_abertos_entries,
    _pp_abertos_entries,
    _pb_abertos_entries,
    _ie_abertos_entries,
):
    add_range_fallbacks(_accumulated)


# ===========================================================================
# Consolidated Exports for all Dados Abertos
# ===========================================================================

GROUPS_DA: dict[str, GroupInfo] = {
    # Wave 2
    "shpc-ca": GroupInfo(
        name="SHPC — Combustíveis Automotivos (semestral)",
        entries=_shpc_ca_entries,
    ),
    "shpc-glp": GroupInfo(
        name="SHPC — GLP P13 (semestral)",
        entries=_shpc_glp_entries,
    ),
    "shpc-diesel-gnv": GroupInfo(
        name="SHPC — Diesel (S-500, S-10) + GNV (mensal)",
        entries=_shpc_diesel_entries,
    ),
    "shpc-gasolina-etanol": GroupInfo(
        name="SHPC — Gasolina C + Etanol Hidratado (mensal)",
        entries=_shpc_gas_etanol_entries,
    ),
    "shpc-glp-mensal": GroupInfo(
        name="SHPC — GLP P13 (mensal)",
        entries=_shpc_glp_mensal_entries,
    ),
    "shpc-4s": GroupInfo(
        name="SHPC — Últimas 4 Semanas",
        entries=_shpc_4s_entries,
    ),
    "vdpb-abertos": GroupInfo(
        name="Vendas de Derivados de Petróleo e Biocombustíveis (dados abertos)",
        entries=_vdpb_abertos_entries,
    ),
    "pp-abertos": GroupInfo(
        name="Processamento de Petróleo e Produção de Derivados (dados abertos)",
        entries=_pp_abertos_entries,
    ),
    # Wave 3a
    "producao-el": GroupInfo(
        name="Produção de Petróleo e Gás Natural por Estado e Localização",
        entries=_producao_el_entries,
    ),
    "pb-abertos": GroupInfo(
        name="Produção de Biocombustíveis (dados abertos)",
        entries=_pb_abertos_entries,
    ),
    "ie-abertos": GroupInfo(
        name="Importações e Exportações de Petróleo e Derivados (dados abertos)",
        entries=_ie_abertos_entries,
    ),
    "comercializacao-gn": GroupInfo(
        name="Comercialização de Gás Natural",
        entries=_comercializacao_gn_entries,
    ),
    "movimentacao-terminais": GroupInfo(
        name="Movimentação dos Terminais Aquaviários",
        entries=_movimentacao_terminais_entries,
    ),
    "armazenagem-terminais": GroupInfo(
        name="Capacidade de Armazenagem de Terminais",
        entries=_armazenagem_terminais_entries,
    ),
    "incidentes": GroupInfo(
        name="Incidentes de Segurança Operacional (E&P)",
        entries=_incidentes_entries,
    ),
    "rodadas": GroupInfo(
        name="Rodadas de Licitações de Petróleo e Gás Natural",
        entries=_rodadas_entries,
    ),
    "concessionarios": GroupInfo(
        name="Relação de Concessionários",
        entries=_concessionarios_entries,
    ),
    "revendedores": GroupInfo(
        name="Cadastro de Revendedores Varejistas de Combustíveis Automotivos",
        entries=_revendedores_entries,
    ),
    "revendas-glp": GroupInfo(
        name="Cadastro de Revendas de GLP",
        entries=_revendas_glp_entries,
    ),
    "registro-lubrificantes": GroupInfo(
        name="Registro de Óleos e Graxas Lubrificantes",
        entries=_registro_lubrificantes_entries,
    ),
    "pml": GroupInfo(
        name="PML — Programa de Monitoramento dos Lubrificantes",
        entries=_pml_entries,
    ),
    "fiscalizacao": GroupInfo(
        name="Ações de Fiscalização do Abastecimento",
        entries=_fiscalizacao_entries,
    ),
    "royalties": GroupInfo(
        name="Participações Governamentais (Royalties e Participação Especial)",
        entries=_royalties_entries,
    ),
    # Wave 3b
    "movimentacao-gn": GroupInfo(
        name="Movimentação de Gás Natural em Gasodutos (dados abertos)",
        entries=_mov_gn_entries,
    ),
    "tancagem": GroupInfo(
        name="Tancagem do Abastecimento Nacional de Combustíveis (dados abertos)",
        entries=_tancagem_entries,
    ),
    "pmqc": GroupInfo(
        name="Programa de Monitoramento da Qualidade dos Combustíveis (dados abertos)",
        entries=_pmqc_entries,
    ),
    "movimentacao-derivados": GroupInfo(
        name="Movimentação de Derivados de Petróleo (dados abertos)",
        entries=_movimentacao_derivados_entries,
    ),
    "producao-poco-abertos": GroupInfo(
        name="Produção de Petróleo e Gás Natural por Poço (dados abertos)",
        entries=_producao_poco_abertos_entries,
    ),
    # Wave 3c
    "producao-fdp-mar": GroupInfo(
        name="Produção de Petróleo e Gás Natural — Mar (FDP, dados abertos)",
        entries=_fdp_mar_entries,
    ),
    "producao-fdp-terra": GroupInfo(
        name="Produção de Petróleo e Gás Natural — Terra (FDP, dados abertos)",
        entries=_fdp_terra_entries,
    ),
    # Expansão — Regulação, Fiscalização e E&P
    "autorizacoes-gn": GroupInfo(
        name="Autorizações de Gás Natural",
        entries=_autorizacoes_gn_entries,
    ),
    "distribuidores": GroupInfo(
        name="Distribuidores de Combustíveis Líquidos",
        entries=_distribuidores_entries,
    ),
    "multas": GroupInfo(
        name="Multas Aplicadas com Vencimento a partir de 2016",
        entries=_multas_entries,
    ),
    "fiscalizacao-conteudo-local": GroupInfo(
        name="Fiscalização de Conteúdo Local em E&P",
        entries=_fisc_conteudo_local_entries,
    ),
    "aditamento-conteudo-local": GroupInfo(
        name="Aditamento de Conteúdo Local",
        entries=_aditamento_conteudo_local_entries,
    ),
    "acervo-dados-tecnicos": GroupInfo(
        name="Acervo de Dados Técnicos (BDEP)",
        entries=_acervo_dados_tecnicos_entries,
    ),
    "amostras-rochas-fluidos": GroupInfo(
        name="Amostras de Rochas e Fluidos",
        entries=_amostras_rochas_fluidos_entries,
    ),
    "pdi": GroupInfo(
        name="Pesquisa, Desenvolvimento e Inovação (P,D&I)",
        entries=_pdi_entries,
    ),
}

GROUP_ALIASES_DA: dict[str, str] = {
    # Wave 2
    "precos-combustiveis": "shpc-ca",
    "vendas-abertos": "vdpb-abertos",
    "processamento-abertos": "pp-abertos",
    # Wave 3a
    "producao-estado": "producao-el",
    "participacoes-governamentais": "royalties",
    "importacoes-exportacoes-csv": "ie-abertos",
    "producao-biocombustiveis-csv": "pb-abertos",
    # Wave 3b
    "mov-gas-gasoduto": "movimentacao-gn",
    "capacidade-tancagem": "tancagem",
    "qualidade-combustivel": "pmqc",
    "mov-derivados": "movimentacao-derivados",
    "producao-poco-da": "producao-poco-abertos",
    # Wave 3c
    "fdp-mar": "producao-fdp-mar",
    "fdp-terra": "producao-fdp-terra",
    # Expansão
    "autorizacoes-gas-natural": "autorizacoes-gn",
    "distribuidores-combustiveis": "distribuidores",
    "multas-aplicadas": "multas",
    "fisc-conteudo-local": "fiscalizacao-conteudo-local",
    "aditamento-cl": "aditamento-conteudo-local",
    "bdep-dados-tecnicos": "acervo-dados-tecnicos",
    "amostras-bdep": "amostras-rochas-fluidos",
    "pesquisa-desenvolvimento": "pdi",
}
