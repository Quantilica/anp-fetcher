"""Especificação de leitura dos arquivos brutos da ANP, por grupo e por arquivo.

``spec_for`` devolve o dicionário que ``reader.read_file`` e o conversor do lake
(``anp_fetcher.lake``) usam para ler cada arquivo: separador, codificação, cabeçalho,
colunas numéricas e de data (lidas como texto; o tipo vem do contrato de colunas
``contratos/<dataset>.columns.toml``) e normalizadores.
"""

from __future__ import annotations

import re
from typing import Any

DEFAULT_SPEC: dict[str, Any] = {
    "encoding": None,  # None = tenta utf-8, cai para latin-1
    "separator": ";",
    "sheet": None,  # None = primeira aba; "all" = todas (dict); N = N-ésima
    "numeric_columns": [],
    "skip_rows": 0,
    "infer_schema_length": 0,
}

# Overrides por grupo. O padrão sãos cobre a maioria (CSV `;` latin-1).
_SHPC_SPEC: dict[str, Any] = {
    "encoding": "utf-8",
    "numeric_columns": ["Valor de Venda", "Valor de Compra"],
    "date_columns": {"Data da Coleta": "%d/%m/%Y"},
}

# Colunas de valor dos CSV de dados abertos de vendas, comércio exterior e
# produção; cada arquivo tem só algumas delas.
_ABERTOS_NUMERIC = [
    "VENDAS",
    "Vendas de Biodiesel",
    "P13",
    "OUTROS",
    "PRODUÇÃO",
    "PROCESSADO",
    "IMPORTADO",
    "IMPORTADO / EXPORTADO",
    "DISPÊNDIO",
    "DISPÊNDIO / RECEITA",
]

# Planilhas e CSV que começam por título e data (``ANP - Agência...``,
# ``Data: 15/03/2019``) e têm o cabeçalho em até três níveis (célula mesclada).
_POCO_HEADER_SPEC: dict[str, Any] = {"header": {"levels": True}}
# Consolidação de amostras (CSV com título) e depositárias (formulário de preços:
# o cabeçalho é a linha que começa por "Serviço").
_ARF_SPEC: dict[str, Any] = {"header": {"anchor": r"^servi[cç]o"}}

# Painéis estatísticos (planilha com várias tabelas empilhadas, ``Mês`` e os anos no
# cabeçalho): cada tabela vira linhas, com a coluna ``tabela`` de origem.
_PAINEL_TABLES = r"^m[eê]s(es)?$"
_PAINEL_SPEC: dict[str, Any] = {"header": {"tables": _PAINEL_TABLES}}
# Vendas: o painel mensal e as planilhas municipais (título, unidade e ano acima do
# cabeçalho ``CÓDIGO IBGE``, com ``IBGE`` repetido na linha de baixo).
_VENDAS_SPEC: dict[str, Any] = {
    "header": {
        "tables": _PAINEL_TABLES,
        "anchor": r"^c[oó]digo ibge",
        "levels": 1,  # só o ``IBGE`` repetido; a linha de baixo já é o 1º estado
        "drop_blank": True,
    },
    # nomes canônicos: a fonte alterna Município/Municípios e Vendas/Total/TOTAL GERAL
    "rename": {
        "Município": r"munic[ií]pios?",
        "Vendas": r"vendas|total|total geral",
    },
    # produto (slug do nome do arquivo, estável), produto_fonte e unidade (o texto
    # do preâmbulo da planilha, como vem)
    "preamble": {
        "produto": r"^vendas de (.+?)(?: por .*)?$",
        "unidade": r"^unidade de medida:\s*(.+)$",
    },
    "preamble_from_name": {"produto": r"^vendas-municipais-(.+)$"},
}

# Movimentação de gás natural em gasodutos: uma coluna por dia do mês (28 a 31, e um
# esquema diferente por arquivo) vira ``data``/``valor``. Os nomes das colunas de
# identificação são os da safra mais recente; a fonte os escreveu de outras formas
# (``Tipo da Instalação do Gasoduto``, ``Nome do Operador da Instalação``), e o
# casamento ignora acento, caixa e ``do``/``de``.
_MOVIMENTACAO_GN_SPEC: dict[str, Any] = {
    "wide_dates": {
        "ids": [
            "Código da Instalação de Transporte",
            "Nome da Instalação de Transporte",
            "Nome da Instalação de Gasoduto",
            "Código da Instalação de Gasoduto",
            "Tipo da instalação de Gasoduto",
            "Nome do Município da Instalação de Gasoduto",
            "Nome da UF da Instalação de Gasoduto",
            "Nome do Operador da instalação de Gasoduto",
            "Código do Operador da Instalação de Gasoduto",
            "Nome do Carregador que usa a Instalação de Gasoduto",
            "Código do Carregador que usa a Instalação de Gasoduto",
            "Nome do Contrato da Instalação de Gasoduto",
        ],
        "variable": "Nome da Variável",
        # Unidade das variáveis cujo rótulo vem sem parêntese (a safra de 2021:
        # ``Alocação``, ``Pressão Média``), tirada das safras seguintes, que a trazem
        # (``Alocação (%)``). ``alocacao`` fica em 0-100 também em 2021.
        "units": {
            "alocacao": "%",
            "desequilibrio-diario": "mil m³",
            "desequilibrio-diario-acumulado": "mil m³",
            "empacotamento": "mil m³",
            "gas-de-uso-no-sistema": "mil m³",
            "gas-nao-contado": "mil m³",
            "perdas-extraordinarias": "mil m³",
            "perdas-operacionais": "mil m³",
            "pressao-media": "kgf/cm²",
            "volume-programado": "mil m³",
            "volume-realizado": "mil m³",
            "volume-solicitado": "mil m³",
        },
    }
}

# Tancagem: o CSV mensal já traz o cabeçalho na primeira linha; a planilha de
# 2022-10 abre por linha em branco e coluna de preenchimento (célula mesclada), e o
# cabeçalho é a linha que começa por ``Data``. Tipos iguais em todos os meses
# (``Data`` é a data do mês, ``TancagemM3`` o volume em m³).
_TANCAGEM_SPEC: dict[str, Any] = {
    "header": {"anchor": r"^data$"},
    "numeric_columns": ["TancagemM3"],
    # a safra de 2026-09 traz ``30/09/2026`` e ponto e vírgula
    "date_columns": {"Data": ["%Y-%m-%d", "%d/%m/%Y"]},
}

PROCESSING_SPECS: dict[str, dict[str, Any]] = {
    "movimentacao-gn": _MOVIMENTACAO_GN_SPEC,
    "tancagem": _TANCAGEM_SPEC,
    "ie": _PAINEL_SPEC,
    "pp": _PAINEL_SPEC,
    "pb": _PAINEL_SPEC,
    "vdpb": _VENDAS_SPEC,
    "ppg": {"header": {**_POCO_HEADER_SPEC["header"], "tables": _PAINEL_TABLES}},
    "producao-poco-abertos": _POCO_HEADER_SPEC,
    "amostras-rochas-fluidos": _ARF_SPEC,
    "shpc-ca": _SHPC_SPEC,
    "shpc-glp": _SHPC_SPEC,
    "shpc-diesel-gnv": _SHPC_SPEC,
    "shpc-gasolina-etanol": _SHPC_SPEC,
    "shpc-glp-mensal": _SHPC_SPEC,
    "shpc-4s": _SHPC_SPEC,
    "vdpb-abertos": {"numeric_columns": _ABERTOS_NUMERIC},
    "ie-abertos": {"numeric_columns": _ABERTOS_NUMERIC},
    "pp-abertos": {"numeric_columns": _ABERTOS_NUMERIC},
    "pb-abertos": {"numeric_columns": _ABERTOS_NUMERIC},
}


# Overrides por arquivo: ``(grupo, regex do base_id, especificação)``. Um arquivo do
# grupo que a especificação do grupo não lê, sem estragar os outros do mesmo grupo; o
# que casa se soma ao grupo, na ordem.
#
# ``pdi-prh``: aportes por empresa e ano, em ``R$ 1.700.649,95`` (``R$ -`` é zero
# aportado, que a fonte escreve assim). Acima do cabeçalho há o título e o rótulo
# ``Ano/Aporte``; os anos (numéricos) fazem o detector comum não achar o cabeçalho.
#
# ``arf-depositarias-*``: cada empresa tem o seu formulário de preços; todos vão para o
# esquema fixo de :mod:`anp_fetcher.depositarias`.
FILE_SPECS: list[tuple[str, str, dict[str, Any]]] = [
    (
        "pdi",
        r"pdi-prh",
        {
            "header": {"anchor": r"^empresa$"},
            "numeric_pattern": r"\d{4}|total.*",
        },
    ),
    ("amostras-rochas-fluidos", r"arf-depositarias-.*", {"normalizer": "depositarias"}),
]


def spec_for(group: str, base_id: str | None = None) -> dict[str, Any]:
    """Devolve a especificação de processamento de um grupo (default + overrides).

    Args:
        group (str): O id canônico do grupo.
        base_id (str | None): O ``base_id`` do arquivo, para o override por arquivo
            (:data:`FILE_SPECS`); sem ele vale a especificação do grupo.

    Returns:
        dict[str, Any]: A especificação efetiva do grupo (ou do arquivo).
    """
    spec = {**DEFAULT_SPEC, **PROCESSING_SPECS.get(group, {})}
    for file_group, pattern, override in FILE_SPECS:
        if file_group == group and re.fullmatch(pattern, base_id or ""):
            spec.update(override)
    return spec
