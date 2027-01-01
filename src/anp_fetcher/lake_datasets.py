"""Os datasets do lake: rotas, nomes declarados e o escritor de cada um.

Parte de :mod:`anp_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from quantilica.analytics.lake import LakeError, LakeWriter
from quantilica.core.lake import DatasetDescriptor

from anp_fetcher.lake_comum import _Plan
from anp_fetcher.lake_periodos import _is_year_range, resolve_partitions
from anp_fetcher.reader import parse_filename


def _novo_writer(
    dataset_dir: Path, descriptor: DatasetDescriptor, *, force: bool = False
) -> LakeWriter:
    """Escritor do dataset, com a revisão do conversor dele (se houver)."""
    return LakeWriter(
        dataset_dir,
        descriptor,
        force=force,
        converter_revision=REVISAO_DO_CONVERSOR.get(descriptor.dataset_id),
        if_converter_older=True,
    )


#: ``base_id`` do catálogo -> dataset do lake, para grupos cujos arquivos têm esquemas
#: diferentes e precisam de datasets próprios. Fonte única do roteamento.
DATASET_ROUTES: dict[str, dict[str, str]] = {
    "royalties": {
        "royalties-uniao": "royalties_uniao",
        "royalties-estado": "royalties_estado",
        "royalties-municipio": "royalties_municipio",
        "pe-uniao": "participacoes_especiais",
        "pe-estado": "participacoes_especiais",
        "pe-municipio": "participacoes_especiais",
        "pe-campo": "participacoes_especiais",
        "preco-ref-gn": "preco_referencia_gn",
        "preco-ref-petroleo": "preco_referencia_petroleo",
    },
}


class DatasetNaoDeclaradoError(LakeError):
    """Um arquivo levaria a um dataset que o conversor não declara."""


#: Revisão do que o conversor grava, por dataset: sobe quando a mudança não toca o
#: bruto, só o nome ou o valor das colunas. O ``LakeWriter`` grava a revisão em cada
#: Parquet e, com ``if_converter_older`` (sempre ligado em :func:`_novo_writer`),
#: reconverte sozinho no ``convert`` seguinte o que foi gravado com revisão menor
#: (ausente vale 0), sem ``--force``. Dataset fora do mapa não declara revisão e
#: nada muda para ele. A revisão vale para o dataset inteiro: todas as partições e
#: todos os arquivos dele são regravados, tenham ou não o que mudou.
#:
#: 1: os espaços das pontas saem dos nomes de coluna (``" Ano"`` vira ``"Ano"``;
#: ``reader._clean_columns``). 2: os espaços repetidos no meio do nome viram um só
#: (``"Valor  da Multa"`` vira ``"Valor da Multa"``). Cada dataset declara a última
#: revisão que o afetou; um lake gravado com a 1 (ou sem revisão) é regravado inteiro
#: nos datasets da 2, e os da 1 que não têm espaço repetido ficam como estão.
_COM_ESPACOS_NAS_PONTAS: tuple[str, ...] = (
    "movimentacao-derivados-aviacao-vendas-uf-atual",
    "movimentacao-derivados-lubrificante-anexo-b",
    "movimentacao-derivados-solvente-vendas-distribuidor-uf-atual",
    "movimentacao-derivados-trr-vendas-distribuidor-uf-atual",
    "pdi",
    "preco_referencia_petroleo",
    "processos-sancionadores",
    "prorrogacoes-815",
)
_COM_ESPACOS_NO_MEIO: tuple[str, ...] = (
    "fiscalizacao-conteudo-local",
    "movimentacao-derivados-logistica-abastecimento-nacional",
    "movimentacao-derivados-logistica-vendas-congeneres",
    "movimentacao-derivados-logistica-vendas-mercado",
    "multas",
    "rodadas",
)
REVISAO_DO_CONVERSOR: dict[str, int] = {
    **dict.fromkeys(_COM_ESPACOS_NAS_PONTAS, 1),
    **dict.fromkeys(_COM_ESPACOS_NO_MEIO, 2),
}

#: Ids que o conversor pode gravar além do id de cada grupo do catálogo. É a lista
#: fixa de tudo o que o roteamento consegue produzir com o catálogo de hoje; um
#: arquivo que levaria a outro id vira erro em :func:`route_group`, nunca um dataset
#: novo em silêncio. Junto com os grupos, são os ids de :func:`known_outputs`; os
#: que o conversor de fato grava formam ``datasets()``. Acrescentar um id aqui
#: exige a página e o esquema dele em ``docs/datasets``.
VARIANTES_DECLARADAS: frozenset[str] = frozenset(
    {
        # rotas do grupo ``royalties`` (``DATASET_ROUTES``)
        "participacoes_especiais",
        "preco_referencia_gn",
        "preco_referencia_petroleo",
        "royalties_estado",
        "royalties_municipio",
        "royalties_uniao",
        # layout mais grosso que o do grupo (``_COARSER_SUFFIX``) e o ``-presal``
        "pmqc-anual",
        "ppg-historico",
        "ppg-presal",
        "producao-fdp-mar-historico",
        "producao-fdp-terra-anual",
        "producao-fdp-terra-historico",
        "producao-fdp-terra-semestral",
        "producao-poco-abertos-anual",
        "producao-poco-abertos-anual-presal",
        "producao-poco-abertos-presal",
        "producao-terra-anual",
        "producao-terra-historico",
        "vdpb-historico",
        # ``amostras-rochas-fluidos``: uma tabela por membro do ZIP (``_ARF_TABLES``)
        "amostras-rochas-fluidos-calha",
        "amostras-rochas-fluidos-celulas",
        "amostras-rochas-fluidos-depositarias",
        "amostras-rochas-fluidos-fluidos",
        "amostras-rochas-fluidos-laminas",
        "amostras-rochas-fluidos-laterais",
        "amostras-rochas-fluidos-plugues",
        "amostras-rochas-fluidos-testemunhos",
        # ``movimentacao-derivados``: uma tabela por membro do ZIP (``_MDPG_TABLES``);
        # os anexos de lubrificante são A a J, item a item
        "movimentacao-derivados-asfalto-vendas-distribuidor-atual",
        "movimentacao-derivados-asfalto-vendas-distribuidor-historico",
        "movimentacao-derivados-asfalto-vendas-distribuidor-uf-atual",
        "movimentacao-derivados-aviacao-entregas-distribuidor-atual",
        "movimentacao-derivados-aviacao-entregas-fornecedor-atual",
        "movimentacao-derivados-aviacao-entregas-historico",
        "movimentacao-derivados-aviacao-vendas-atual",
        "movimentacao-derivados-aviacao-vendas-historico",
        "movimentacao-derivados-aviacao-vendas-uf-atual",
        "movimentacao-derivados-glp-entregas-distribuidor-atual",
        "movimentacao-derivados-glp-entregas-fornecedor-atual",
        "movimentacao-derivados-glp-entregas-historico",
        "movimentacao-derivados-glp-vendas-atual",
        "movimentacao-derivados-glp-vendas-historico",
        "movimentacao-derivados-glp-vendas-uf-atual",
        "movimentacao-derivados-liquidos-entregas-distribuidor-atual",
        "movimentacao-derivados-liquidos-entregas-fornecedor-atual",
        "movimentacao-derivados-liquidos-entregas-historico",
        "movimentacao-derivados-liquidos-importacao-distribuidores",
        "movimentacao-derivados-liquidos-vendas-atual",
        "movimentacao-derivados-liquidos-vendas-historico",
        "movimentacao-derivados-logistica-abastecimento-nacional",
        "movimentacao-derivados-logistica-vendas-congeneres",
        "movimentacao-derivados-logistica-vendas-mercado",
        "movimentacao-derivados-lubrificante-anexo-a",
        "movimentacao-derivados-lubrificante-anexo-b",
        "movimentacao-derivados-lubrificante-anexo-c",
        "movimentacao-derivados-lubrificante-anexo-d",
        "movimentacao-derivados-lubrificante-anexo-e",
        "movimentacao-derivados-lubrificante-anexo-f",
        "movimentacao-derivados-lubrificante-anexo-g",
        "movimentacao-derivados-lubrificante-anexo-h",
        "movimentacao-derivados-lubrificante-anexo-i",
        "movimentacao-derivados-lubrificante-anexo-j",
        "movimentacao-derivados-solvente-vendas-distribuidor-atual",
        "movimentacao-derivados-solvente-vendas-distribuidor-historico",
        "movimentacao-derivados-solvente-vendas-distribuidor-uf-atual",
        "movimentacao-derivados-solvente-vendas-produtor-atual",
        "movimentacao-derivados-solvente-vendas-produtor-historico",
        "movimentacao-derivados-solvente-vendas-produtor-uf-atual",
        "movimentacao-derivados-trr-vendas-distribuidor-atual",
        "movimentacao-derivados-trr-vendas-distribuidor-historico",
        "movimentacao-derivados-trr-vendas-distribuidor-uf-atual",
        "movimentacao-derivados-trr-vendas-trr-atual",
        "movimentacao-derivados-trr-vendas-trr-historico",
        "movimentacao-derivados-trr-vendas-trr-uf-atual",
    }
)


#: Grupos do catálogo que não viram dataset com o próprio id: todos os arquivos vão
#: para as rotas de :data:`DATASET_ROUTES` (``royalties`` grava ``royalties_uniao``,
#: ``royalties_estado``...), e nenhum Parquet usa o id do grupo.
GRUPOS_SO_ROTAS: frozenset[str] = frozenset(DATASET_ROUTES)

#: Ids que o roteamento aceita mas o conversor nunca grava: o ZIP anual do ``pmqc``
#: vira os meses do dataset ``pmqc`` (``dataset_for_granularity`` o chamaria de
#: ``pmqc-anual``, e a conversão o descarta).
NUNCA_GRAVADOS: frozenset[str] = frozenset({"pmqc-anual"})


#: Sufixo do dataset de cada layout que não é o mais fino do grupo. Layout fora da
#: tabela é erro (:class:`DatasetNaoDeclaradoError`): nunca divide o dataset do grupo
#: nem cria um id em silêncio.
_COARSER_SUFFIX = {
    ("ano",): "-anual",
    (): "-historico",
    ("ano", "semestre"): "-semestral",
    ("ano", "trimestre"): "-trimestral",
}


def dataset_for_granularity(
    group: str,
    part_keys: list[str],
    finest: int | Sequence[str],
    path: Path | None = None,
) -> str:
    """Dataset de um arquivo num grupo que mistura granularidades.

    Uma tabela Hive precisa do mesmo layout de partições em todos os arquivos, e
    não só da mesma profundidade: ``ano/mes`` e ``ano/semestre`` no mesmo dataset são
    chaves diferentes. Em ``producao-terra`` convivem séries mensais (``_2000-01``),
    anuais (``_2016``) e históricas (``-1941-1966``); em ``producao-fdp-terra``,
    trimestres (``ano/mes``), semestres (``ano/semestre``) e anos: o mais fino fica
    com o nome do grupo e os demais vão para ``<grupo>-semestral``, ``-anual`` ou
    ``-historico``.

    ``finest`` é o layout mais fino do grupo (:func:`finest_layout`) ou, na forma
    antiga, só a profundidade dele.

    Raises:
        DatasetNaoDeclaradoError: se o layout do arquivo não tem sufixo em
            ``_COARSER_SUFFIX`` (não há mais o ``-`` + chaves de antes). Que o id
            resultante esteja na lista :data:`KNOWN_OUTPUTS` é conferido por
            :func:`route_group`.
    """
    routes = DATASET_ROUTES.get(group)
    if routes is not None and path is not None:
        # Explícito por ``base_id`` (o do catálogo), nunca por trecho do nome.
        # Base não listada fica no dataset do grupo, sem adivinhação.
        return routes.get(parse_filename(path)["base_id"], group)
    if isinstance(finest, int):
        if len(part_keys) >= finest:
            return group
    elif list(part_keys) == list(finest):
        return group
    suffix = _COARSER_SUFFIX.get(tuple(part_keys))
    if suffix is None:
        raise DatasetNaoDeclaradoError(
            f"grupo '{group}': o layout de partições {list(part_keys)} não tem "
            "dataset declarado; declare-o (com página em docs/datasets) antes de "
            "convertê-lo"
        )
    return group + suffix


#: O pré-sal é um recorte do mar (as mesmas linhas já estão no ``mar``): vai para o
#: dataset ``<dataset>-presal``, para somar mar+terra não duplicar nada.
_PRESAL = "presal"


def _dataset_of(group: str, plan: _Plan, finest: int | Sequence[str]) -> str:
    """O dataset de um item: o da tabela, o ``-presal`` ou o da granularidade."""
    if plan.table:
        return plan.table
    dataset = dataset_for_granularity(group, plan.keys, finest, path=plan.path)
    if ("ambiente", _PRESAL) in plan.literals:
        return f"{dataset}-{_PRESAL}"
    return dataset


def _plan_of(group: str, path: Path) -> _Plan:
    """O plano de um arquivo: partições pelo nome, ou o ``error`` do período."""
    meta = parse_filename(path)
    if _is_year_range(group, meta) and meta["part"] is None:
        return _Plan(path, [], {})
    try:
        keys, vals = resolve_partitions(meta, group)
    except ValueError as exc:
        return _Plan(path, [], {}, error=f"{path.name}: {exc}")
    return _Plan(path, keys, vals)


def _checked_dataset(
    group: str, plan: _Plan, finest: int | Sequence[str], known: frozenset[str]
) -> tuple[str, str | None]:
    """``(dataset, erro)`` de um item: o id só vale se estiver em ``known``.

    Um item com erro de período, ou que ``convert`` ignora (membro sem tabela
    declarada), fica no dataset do grupo e não é conferido. Um id fora da lista
    (variante de granularidade, tabela de ZIP, anexo de lubrificante, ``-presal``)
    vira o erro do item: o ``convert`` o conta e não grava, o inventário o mantém
    esperado para a auditoria apontar a lacuna.
    """
    if plan.error:
        return group, plan.error
    label = f"{plan.path.name}[{plan.member}]" if plan.member else plan.path.name
    try:
        dataset = _dataset_of(group, plan, finest)
    except DatasetNaoDeclaradoError as exc:
        return (group, None) if plan.ignored else (group, f"{label}: {exc}")
    if plan.ignored or dataset in known:
        return dataset, None
    return group, (
        f"{label}: levaria ao dataset '{dataset}', que o conversor não declara; "
        "declare-o (com página em docs/datasets) antes de convertê-lo"
    )


LAKE_DATASET_ALIASES: dict[str, str] = {
    "royalties_municipio": "royalties",
    "royalties-municipio": "royalties",
    "royalties_uniao": "royalties",
    "royalties-uniao": "royalties",
    "royalties_estado": "royalties",
    "royalties-estado": "royalties",
    "participacoes_especiais": "royalties",
    "participacoes-especiais": "royalties",
    "participacao_especial": "royalties",
    "participacao-especial": "royalties",
    "preco_referencia_gn": "royalties",
    "preco-referencia-gn": "royalties",
    "preco_referencia_petroleo": "royalties",
    "preco-referencia-petroleo": "royalties",
}
