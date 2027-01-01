"""ANP Fase de Exploração catalog.

Dados mensais (CSV) da fase de exploração de contratos de E&P: blocos sob
contrato, declarações de comercialidade, PADs (concluídos/em andamento),
poços exploratórios, prorrogações de prazos e processos sancionadores.

Publicados em ``gov.br/anp/.../gcep/arquivos-fase-de-exploracao`` desde
2023-02. O mapeamento de URLs abaixo foi extraído do HTML real do portal
(2026-08-29) — a nomenclatura muda por grupo/mês (2023 usa nomes de mês,
2026 usa separadores e sufixos irregulares, há typos e links duplicados),
por isso é literal e não gerado por fórmula. Em 25/12/2026 o nome antigo de
fevereiro a abril de 2026 de quatro grupos já dava 404 (a ANP o renomeou): os literais
seguem o que a página lista, e ``anp discover`` acusa a próxima mudança. Arquivos
que apontam para o dado errado (ex.: blocos-2023-03 aponta para poços) ficam de fora.

Depois do último mês literal de cada grupo (julho/2026), os meses vêm de uma regra,
``<prefixo do grupo>-<mês abreviado>.csv`` (``-ago``, ``-set``, ``-out``, ``-nov``...),
que é o nome que a ANP publicou de agosto a novembro de 2026 (página conferida em
23/12/2026), com a exceção de ``_NOME_FORA_DA_REGRA``. O catálogo vai até o mês
corrente menos a defasagem de publicação; o último mês esperado leva
``pending_publication`` (um 404 nele é "ainda não publicado"). Se a ANP sair da regra,
o mês confirmado que der 404 vira erro e o nome entra em ``_NOME_FORA_DA_REGRA``.
"""

import datetime as dt
from importlib import resources

from ._catalog_base import (
    DatasetEntry,
    GroupInfo,
    _last_expected_period,
    _last_published_month,
)

_SOURCE = "dados-abertos"
_BASE = (
    "https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/"
    "arquivos/gcep/arquivos-fase-de-exploracao"
)

_ARQUIVO = "catalog_fase_exploracao.tsv"
_COLUNAS = ("grupo", "ano", "mes", "caminho")


def _ler_urls(texto: str) -> dict[tuple[str, int, int], str]:
    """``(grupo, ano, mês) -> caminho``, na ordem do arquivo de dados.

    Raises:
        ValueError: cabeçalho diferente de :data:`_COLUNAS`; linha com número de
            campos errado, campo vazio ou com espaço nas pontas; ano ou mês que
            não é número, ou mês fora de 1 a 12; caminho que não termina em
            ``csv`` (há um publicado como ``...-mar-csv``, sem o ponto);
            ``(grupo, ano, mês)`` repetido.
    """
    cabecalho, *linhas = texto.splitlines() or [""]
    if tuple(cabecalho.split("\t")) != _COLUNAS:
        raise ValueError(f"{_ARQUIVO}: cabeçalho inesperado: {cabecalho!r}")
    urls: dict[tuple[str, int, int], str] = {}
    for numero, linha in enumerate(linhas, start=2):
        campos = linha.split("\t")
        onde = f"{_ARQUIVO}, linha {numero}"
        if len(campos) != len(_COLUNAS) or any(not c or c != c.strip() for c in campos):
            raise ValueError(f"{onde}: esperados {len(_COLUNAS)} campos preenchidos")
        grupo, ano, mes, caminho = campos
        if not (ano.isdecimal() and mes.isdecimal() and 1 <= int(mes) <= 12):
            raise ValueError(f"{onde}: ano ou mês inválido: {ano!r}, {mes!r}")
        if not caminho.endswith("csv"):
            raise ValueError(f"{onde}: o caminho não termina em csv")
        chave = (grupo, int(ano), int(mes))
        if chave in urls:
            raise ValueError(f"{onde}: entrada repetida: {chave}")
        urls[chave] = caminho
    return urls


# Mapeamento (group, year, month) -> caminho relativo sob _BASE, lido do arquivo de
# dados do pacote: uma linha por mês publicado, junto das outras do grupo.
_URLS: dict[tuple[str, int, int], str] = _ler_urls(
    resources.files(__package__).joinpath(_ARQUIVO).read_text(encoding="utf-8")
)

# Fim de caminho, sem o mês, dos meses gerados por regra:
# ``{_BASE}/<prefixo>-<mês abreviado>.csv``.
_PREFIXOS_REGRA: dict[str, str] = {
    "blocos-contrato": "painel-dinamico-da-fase-de-exploracao/bsc/{ano}/blocos-sob-contrato",
    "declaracoes-comercialidade": (
        "painel-dinamico-da-fase-de-exploracao/dcfe/{ano}/"
        "declaracoes-comercialidade-fase-exploracao"
    ),
    "pads-andamento": (
        "painel-dinamico-da-fase-de-exploracao/pads-andamento/{ano}/pads-andamento"
    ),
    "pads-concluidos": (
        "painel-dinamico-da-fase-de-exploracao/pads-concluidos/{ano}/pads-concluidos"
    ),
    "pocos-exploratorios": (
        "painel-dinamico-da-fase-de-exploracao/pocos-exploratorios/{ano}/"
        "pocos-exploratorios"
    ),
    "processos-sancionadores": "processos-sancionadores/{ano}/processos-sancionadores",
    "prorrogacoes-708": (
        "prorrogacao-prazos-fase-exploracao/ranp-708-2017/{ano}/ranp-708-2017"
    ),
    "prorrogacoes-815": (
        "prorrogacao-prazos-fase-exploracao/ranp-815-2020/{ano}/ranp-815-2020"
    ),
    "prorrogacoes-878": (
        "prorrogacao-prazos-fase-exploracao/ranp-878-2022/{ano}/ranp-878-2022"
    ),
}

_MES_ABREVIADO = {
    1: "jan",
    2: "fev",
    3: "mar",
    4: "abr",
    5: "mai",
    6: "jun",
    7: "jul",
    8: "ago",
    9: "set",
    10: "out",
    11: "nov",
    12: "dez",
}

# Meses gerados por regra cujo nome a ANP publicou fora dela (caminho completo, sob
# ``_BASE``).
_NOME_FORA_DA_REGRA: dict[tuple[str, int, int], str] = {
    (
        "processos-sancionadores",
        2026,
        8,
    ): "processos-sancionadores/2026/processos-sancionadores-sep-ago.csv",
}

_PUBLICATION_LAG_MONTHS = 1  # nov/2026 estava publicado em 23/12/2026

_GROUP_NAMES: dict[str, str] = {
    "blocos-contrato": "Blocos sob Contrato",
    "declaracoes-comercialidade": "Declarações de Comercialidade",
    "pads-concluidos": "PADs Concluídos",
    "pads-andamento": "PADs em Andamento",
    "pocos-exploratorios": "Poços Exploratórios",
    "prorrogacoes-708": "Prorrogação de Prazos — RANP 708/2017",
    "prorrogacoes-815": "Prorrogação de Prazos — RANP 815/2020",
    "prorrogacoes-878": "Prorrogação de Prazos — RANP 878/2022",
    "processos-sancionadores": "Processos Sancionadores",
}


def _gerados_por_regra(today: dt.date) -> dict[tuple[str, int, int], str]:
    """Meses depois do último literal de cada grupo, até ``hoje - defasagem``."""
    ultimo_literal: dict[str, tuple[int, int]] = {}
    for group, year, month in _URLS:
        ultimo_literal[group] = max(ultimo_literal.get(group, (0, 0)), (year, month))
    gerados: dict[tuple[str, int, int], str] = {}
    for group, prefixo in _PREFIXOS_REGRA.items():
        depois_de = ultimo_literal[group]
        for year in range(depois_de[0], today.year + 1):
            last = _last_published_month(
                today, year, lag_months=_PUBLICATION_LAG_MONTHS
            )
            for month in range(1, last + 1):
                if (year, month) <= depois_de:
                    continue
                gerados[(group, year, month)] = _NOME_FORA_DA_REGRA.get(
                    (group, year, month),
                    f"{prefixo.format(ano=year)}-{_MES_ABREVIADO[month]}.csv",
                )
    return gerados


def _build_groups(today: dt.date | None = None) -> dict[str, list[DatasetEntry]]:
    today = today or dt.date.today()
    pending = _last_expected_period(today, lag_months=_PUBLICATION_LAG_MONTHS)
    gerados = _gerados_por_regra(today)
    groups: dict[str, list[DatasetEntry]] = {}
    for (group, year, month), tail in sorted({**_URLS, **gerados}.items()):
        entries = groups.setdefault(group, [])
        entry = DatasetEntry(
            id=f"{group}-{year}-{month:02d}",
            base_id=group,
            name=f"{_GROUP_NAMES[group]} — {year}-{month:02d}",
            url=f"{_BASE}/{tail}",
            ext="csv",
            group=group,
            source=_SOURCE,
            year=year,
            semester=None,
            month=month,
        )
        if (group, year, month) in gerados and (year, month) == pending:
            entry["pending_publication"] = True
        entries.append(entry)
    return groups


_GROUPS: dict[str, list[DatasetEntry]] = _build_groups()

GROUPS_FASE_EXPLORACAO: dict[str, GroupInfo] = {
    key: {"name": _GROUP_NAMES[key], "entries": entries}
    for key, entries in _GROUPS.items()
}

GROUP_ALIASES_FASE_EXPLORACAO: dict[str, str] = {
    "blocos": "blocos-contrato",
    "comercialidade": "declaracoes-comercialidade",
    "pads": "pads-concluidos",
    "pocos": "pocos-exploratorios",
    "sancionadores": "processos-sancionadores",
    "prorrogacoes": "prorrogacoes-708",
}
