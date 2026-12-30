"""Convert raw ANP open data into the Hive-partitioned lake.

Each raw file lands in
``<lake>/anp/<group>/[ano=<ano>/][mes=<mes>/]<file_key>.parquet``, typed by the column
contract of its dataset (:func:`contrato`; ``quantilica.schema_version`` 2).
Monthly datasets (e.g. Preços de Combustíveis) are partitioned by ``ano=/mes=``;
semestral series by ``ano=/semestre=``; annual statistical reports by ``ano=``; and
static datasets are stored unpartitioned. A dataset has one layout only: a group
that publishes in more than one cadence (``producao-fdp-terra``: quarterly,
semestral, annual) puts each cadence in its own dataset (``-semestral``,
``-anual``, ``-historico``). Data contracts are validated and cast when available.

Um ZIP com vários membros de dados rende um Parquet por membro
(``<zip>__<membro>.parquet``); ver :func:`route_group`.
"""

from __future__ import annotations

import functools
import glob
import logging
import re
import tempfile
import threading
import unicodedata
import zipfile
from collections import defaultdict
from collections.abc import Iterable, Iterator, Sequence
from contextlib import contextmanager
from dataclasses import dataclass, field
from importlib import resources
from pathlib import Path
from typing import TYPE_CHECKING, Any

try:
    import polars as pl
    import pyarrow.parquet as pq
    from pyarrow import ArrowException
    from quantilica.analytics import lake as analytics_lake
    from quantilica.analytics.lake import (
        META_FILE_KEY,
        LakeError,
        LakeWriter,
        origin_matches,
    )
    from quantilica.analytics.schema import DataContract, fold_name
    from quantilica.core.lake import (
        SCHEMA_VERSION,
        DatasetDescriptor,
        composite_file_key,
        dataset_lock,
        file_key,
        partition_dir,
        partition_types_for,
    )
except ImportError as exc:
    raise ImportError(
        "anp_fetcher.lake requer o extra 'analysis': "
        "uv add 'anp-fetcher[analysis]' "
        "--index https://index.quantilica.com/simple/"
    ) from exc

from anp_fetcher import __version__
from anp_fetcher.catalog import ALL_GROUP_KEYS, GROUPS, resolve_group
from anp_fetcher.preparo import corrigir_milhar_vendas_2017
from anp_fetcher.reader import (
    collect_notes,
    csv_lacks_header,
    decompress,
    extract_zip_member,
    headerless_columns,
    parse_filename,
    read_file,
    scratch_dir,
    zip_data_members,
)
from anp_fetcher.storage import _GROUP_DIRS
from anp_fetcher.wrangling import spec_for

if TYPE_CHECKING:  # só tipagem: o core publicado antes do contrato não tem Planned
    from quantilica.core.lake import Planned

SOURCE_ID = "anp"

logger = logging.getLogger(__name__)


CONTRACTS_PACKAGE = "anp_fetcher"
CONTRACTS_DIR = "contratos"
CONTRACT_SUFFIX = ".columns.toml"


@functools.cache
def contrato(dataset_id: str) -> DataContract:
    """Contrato de colunas empacotado de ``dataset_id`` (em cache).

    O contrato é ``contratos/<dataset_id>.columns.toml`` dentro do pacote, lido por
    :mod:`importlib.resources` para valer também a partir de uma wheel.

    Raises:
        FileNotFoundError: O dataset não tem contrato empacotado.
        ContratoInvalido: O contrato quebra as regras de um contrato tipado.
    """
    resource = (
        resources.files(CONTRACTS_PACKAGE)
        / CONTRACTS_DIR
        / f"{dataset_id}{CONTRACT_SUFFIX}"
    )
    if not resource.is_file():
        raise FileNotFoundError(
            f"sem contrato de colunas empacotado para {dataset_id!r}"
        )
    return DataContract.from_toml(resource.read_text(encoding="utf-8"))


def _uma_linha(exc: BaseException, limite: int = 1500) -> str:
    """A mensagem de erro em uma linha, sem perder a coluna e os exemplos do motor.

    A mensagem do escritor lista as colunas nas linhas depois da primeira; ficar só
    com a primeira esconderia qual coluna quebrou.
    """
    partes = [linha.strip() for linha in str(exc).splitlines() if linha.strip()]
    texto = " ".join(partes) if partes else repr(exc)
    return texto if len(texto) <= limite else texto[: limite - 1] + "…"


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


_YM = re.compile(r"^(?P<ano>\d{4})-(?P<mes>\d{2})$")
_YS = re.compile(r"^(?P<ano>\d{4})-S(?P<semestre>[12])$")
_Y = re.compile(r"^(?P<ano>\d{4})$")


@dataclass
class ConvertResult:
    """Counts of a conversion run; ``errors`` holds one message per failure.

    ``warnings`` lists what was deliberately left out without failing the run
    (a ZIP member that no declared table covers).
    """

    converted: int = 0
    skipped: int = 0
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


# A ANP publica o mesmo conteúdo em vários formatos ("pmqc-csv_2024-01@...",
# "pmqc-json_2024-01@..."); só um vira Parquet, nesta ordem de preferência.
_FORMAT_TAG = re.compile(r"-(csv|json|xlsx?)(?=_|$)", re.IGNORECASE)
_FORMAT_RANK = {".csv": 0, ".zip": 1, ".7z": 1, ".xlsx": 2, ".xls": 3, ".json": 4}
# Formatos que o conversor sabe ler: direto (csv/json/xls/xlsx) ou depois de
# descompactar (zip/7z com um deles dentro). O resto é documentação, mapa ou
# imagem — o leitor não abre.
_TABULAR_SUFFIXES = frozenset({".csv", ".json", ".xls", ".xlsx", ".zip", ".7z"})
# Sidecar de manifest e resto de escrita interrompida: nunca dados brutos.
_MANIFEST_SUFFIX = ".manifest.json"
_TEMP_SUFFIX = ".tmp"


def is_tabular(path: Path) -> bool:
    """Se o conversor consegue ler o arquivo (``read_file`` ou ``decompress``)."""
    return path.suffix.lower() in _TABULAR_SUFFIXES


def _is_sidecar(path: Path) -> bool:
    """Se o arquivo é sidecar de manifest ou resto ``.tmp``, não dado bruto."""
    return path.name.endswith(_MANIFEST_SUFFIX) or path.name.endswith(_TEMP_SUFFIX)


def raw_files(src_group_dir: Path) -> list[Path]:
    """Arquivos de um diretório de grupo, sem sidecars nem restos ``.tmp``.

    É a descoberta compartilhada por :meth:`LakeConverter.convert` e
    :meth:`LakeConverter.inventory`, para os dois enxergarem o mesmo conjunto.
    """
    return sorted(
        p for p in src_group_dir.iterdir() if p.is_file() and not _is_sidecar(p)
    )


def _format_rank(path: Path) -> tuple[str, int, str]:
    """``(base, rank, stamp)`` de um arquivo: o conteúdo, o formato e a versão.

    O formato vem da extensão, mas a marca ``-json`` no nome (``pmqc-json_...zip``)
    vale mais: a ANP já publicou JSON com extensão ``.zip``, e o CSV é o que fica.
    """
    stem = path.name.split("@", 1)[0].rsplit(".", 1)[0]
    base = _FORMAT_TAG.sub("", stem)
    stamp = path.name.split("@", 1)[1] if "@" in path.name else ""
    tag = _FORMAT_TAG.search(stem)
    if tag and tag.group(1).lower() == "json":
        return base, _FORMAT_RANK[".json"], stamp
    return base, _FORMAT_RANK.get(path.suffix.lower(), 5), stamp


def _canonical_key(group: str | None, path: Path) -> str | None:
    """O ``file_key`` canônico do arquivo, ou ``None`` se o dele já é o canônico.

    O Parquet leva o nome do ``file_key``. Gravar cada período sob a chave canônica
    (``shpc-glp_2004-S1`` também para ``shpc-glp_2004-01.csv``) faz o nome vencedor
    de uma rodada sobrescrever o da anterior, em vez de deixar os dois no lake.
    """
    key = file_key(path)
    canonical = _canonical_base(group, path, key)
    return canonical if canonical != key else None


def _best_by_base(
    files: list[Path], group: str | None = None
) -> dict[str, tuple[int, str, Path]]:
    """Arquivo escolhido de cada conteúdo: ``base -> (rank, stamp, path)``.

    Com ``group``, o semestre legado (``x_2004-01``) e o de hoje (``x_2004-S1``) são
    o mesmo conteúdo (:func:`_canonical_base`) e só um fica. Vence o formato
    preferido; no mesmo formato, a versão mais recente (a sem versão é a mais
    antiga); empatados, o nome de hoje; por fim o primeiro da lista (``raw_files``
    ordena, e a escolha não depende de quem chegou primeiro).
    """
    best: dict[str, tuple[int, str, Path]] = {}
    legacy: dict[str, bool] = {}
    for path in files:
        base, rank, stamp = _format_rank(path)
        canonical = _canonical_base(group, path, base)
        old = canonical != base
        current = best.get(canonical)
        if current is None or (rank, current[1], not legacy[canonical]) < (
            current[0],
            stamp,
            not old,
        ):
            best[canonical] = (rank, stamp, path)
            legacy[canonical] = old
    return best


def pick_one_format(files: list[Path]) -> list[Path]:
    """Um arquivo por conteúdo: o formato preferido, na versão mais recente.

    Arquivos da mesma pasta que diferem só no formato (sufixo ``-csv``/``-json`` na
    base e extensão) são o mesmo dado; converter todos duplica linhas no lake.
    """
    return sorted(path for _, _, path in _best_by_base(files).values())


@dataclass(frozen=True)
class _Cadence:
    """Como o catálogo numera os períodos de uma série: meses, semestres ou os dois."""

    months: frozenset[int] = frozenset()
    semestral: bool = False


@functools.cache
def _cadences(group: str) -> dict[str, tuple[_Cadence, dict[int, _Cadence]]]:
    """``base_id -> (cadência da série, cadência por ano)``, lida do catálogo.

    É daqui que se sabe o que um ``-NN`` do nome quer dizer: até novembro de 2026 o
    semestre era gravado como ``-01``/``-02`` (``shpc-glp_2004-01``), igual a um mês,
    e esses nomes continuam no bruto ao lado dos ``-S1``/``-S2`` de hoje. "Mês ou
    semestre?" não se responde pelos dígitos, e sim pelo que o catálogo declara para a
    série (e para o ano, quando a série muda de cadência).
    """
    months: defaultdict[tuple[str, int | None], set[int]] = defaultdict(set)
    semestral: defaultdict[tuple[str, int | None], bool] = defaultdict(bool)
    info = GROUPS.get(group)
    for entry in info["entries"] if info else ():
        for year in (None, entry["year"]):
            slot = (entry["base_id"], year)
            if entry["semester"]:
                semestral[slot] = True
            elif entry["month"]:
                months[slot].add(entry["month"])
    bases = {base for base, _ in (*months, *semestral)}
    out: dict[str, tuple[_Cadence, dict[int, _Cadence]]] = {}
    for base in bases:
        overall = _Cadence(frozenset(months[base, None]), semestral[base, None])
        years = {
            year for b, year in (*months, *semestral) if b == base and year is not None
        }
        out[base] = (
            overall,
            {
                year: _Cadence(frozenset(months[base, year]), semestral[base, year])
                for year in years
            },
        )
    return out


_YEAR_RANGE_ID = re.compile(r"-(?P<de>\d{4})-(?P<ate>\d{4})$")


@functools.cache
def _year_ranges(group: str) -> frozenset[tuple[str, int]]:
    """``(base_id, ano)`` dos arquivos do catálogo que cobrem uma faixa de anos.

    Esses arquivos levam no nome só o último ano (``producao-fdp-terra_1974`` é
    1970-1974; o ``id`` do catálogo diz ``-1970-1974``). Partir por esse ano grava
    ``ano=1974`` em linhas de 1970 a 1973 e descarta a coluna ``Ano``, que é a única
    a dizer o ano certo. A faixa não é um ano: vai sem partição (``-historico``).
    """
    info = GROUPS.get(group)
    found: set[tuple[str, int]] = set()
    for entry in info["entries"] if info else ():
        match = _YEAR_RANGE_ID.search(entry["id"])
        if match and entry["year"] is not None and match["de"] < match["ate"]:
            found.add((entry["base_id"], entry["year"]))
    return frozenset(found)


@functools.cache
def catalog_layouts(group: str) -> frozenset[tuple[str, ...]]:
    """Os layouts de partição que o catálogo do grupo prevê (o que seus arquivos terão).

    É o que decide qual layout fica com o nome do grupo: a decisão não pode depender
    de quais arquivos o bruto tem hoje (uma visão parcial renomearia o dataset e
    deixaria órfãos). Ano ausente e faixa de anos: sem partição; semestre:
    ``ano/semestre``; mês: ``ano/mes`` (no fdp, o último mês do trimestre); resto:
    ``ano``.
    """
    ranges = _year_ranges(group)
    info = GROUPS.get(group)
    found: set[tuple[str, ...]] = set()
    for entry in info["entries"] if info else ():
        if entry["year"] is None or (entry["base_id"], entry["year"]) in ranges:
            found.add(())
        elif entry["semester"]:
            found.add(("ano", "semestre"))
        elif entry["month"]:
            found.add(("ano", "mes"))
        else:
            found.add(("ano",))
    return frozenset(found)


def _is_year_range(group: str | None, meta: dict[str, Any]) -> bool:
    """Se o arquivo de nome ``meta`` cobre uma faixa de anos, não um ano."""
    return (
        group is not None
        and meta.get("year") is not None
        and (meta["base_id"], meta["year"]) in _year_ranges(group)
    )


def _period_kind(group: str | None, base_id: str | None, year: int, number: int) -> str:
    """``"semestre"`` ou ``"mes"``: o que o ``-NN`` de ``base_id`` numera em ``year``.

    Sem o catálogo dizendo outra coisa, é mês (a leitura literal do nome). Série só de
    semestres: semestre. Série que tem os dois (``producao-fdp-terra``: semestres até
    2015, trimestres a partir de 2016, cujo "mês" é o último do trimestre): vale o
    ano; sem o ano, o número que o catálogo usa como mês é mês, e 1 ou 2 é semestre.
    """
    table = _cadences(group).get(base_id or "") if group else None
    if table is None:
        return "mes"
    overall, by_year = table
    cadence = by_year.get(year, overall)
    if cadence.semestral and not cadence.months:
        return "semestre"
    if cadence.semestral and number not in cadence.months and number in (1, 2):
        return "semestre"
    return "mes"


def resolve_partitions(
    meta: dict[str, Any], group: str | None = None
) -> tuple[list[str], dict[str, str]]:
    """Determine partition keys and values from filename metadata.

    O ``-NN`` de ``2004-01`` é ambíguo (mês ou semestre legado). Com ``group``, o
    catálogo decide (:func:`_period_kind`); sem ele, vale o literal: mês.

    Raises:
        ValueError: Se o período do nome não existe (mês 13, semestre 3): o nome não
            vira partição com um valor que não diz nada.
    """
    partition = meta.get("partition")
    if not partition:
        return [], {}

    m_ys = _YS.match(partition)
    if m_ys:
        return ["ano", "semestre"], {
            "ano": m_ys["ano"],
            "semestre": f"S{m_ys['semestre']}",
        }

    m_ym = _YM.match(partition)
    if m_ym:
        number = int(m_ym["mes"])
        kind = _period_kind(group, meta.get("base_id"), int(m_ym["ano"]), number)
        if kind == "semestre":
            if number not in (1, 2):
                raise ValueError(f"semestre {m_ym['mes']} em {partition!r}: só 1 ou 2")
            return ["ano", "semestre"], {"ano": m_ym["ano"], "semestre": f"S{number}"}
        if not 1 <= number <= 12:
            raise ValueError(f"mês {m_ym['mes']} em {partition!r}: só 01 a 12")
        return ["ano", "mes"], {"ano": m_ym["ano"], "mes": m_ym["mes"]}

    m_y = _Y.match(partition)
    if m_y:
        return ["ano"], {"ano": m_y["ano"]}

    return ["particao"], {"particao": partition}


_PERIOD_TAIL = re.compile(r"^(?P<head>.+)_(?P<ano>\d{4})-(?P<parte>\d{2})$")


def _canonical_base(group: str | None, path: Path, base: str) -> str:
    """``base`` com o semestre legado escrito como hoje: ``x_2004-01`` -> ``x_2004-S1``.

    Dois nomes que dão a mesma partição do mesmo conteúdo são o mesmo arquivo; esta é
    a chave que os junta (ver :func:`_best_by_base`).
    """
    match = _PERIOD_TAIL.match(base)
    if group is None or match is None:
        return base
    try:
        keys, vals = resolve_partitions(parse_filename(path), group)
    except ValueError:
        return base
    if keys == ["ano", "semestre"]:
        return f"{match['head']}_{match['ano']}-{vals['semestre']}"
    return base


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


def known_outputs() -> frozenset[str]:
    """Todo id que o roteamento aceita: os grupos do catálogo e as variantes."""
    return frozenset(LakeConverter().groups()) | VARIANTES_DECLARADAS


#: Sufixo do dataset de cada layout que não é o mais fino do grupo. Layout fora da
#: tabela é erro (:class:`DatasetNaoDeclaradoError`): nunca divide o dataset do grupo
#: nem cria um id em silêncio.
_COARSER_SUFFIX = {
    ("ano",): "-anual",
    (): "-historico",
    ("ano", "semestre"): "-semestral",
    ("ano", "trimestre"): "-trimestral",
}

#: Duração do último nível de partição: desempata layouts de mesma profundidade
#: (``ano/mes`` é mais fino que ``ano/semestre``).
_PERIOD_RANK = {"mes": 0, "trimestre": 1, "semestre": 2, "ano": 3}


def finest_layout(layouts: Iterable[Sequence[str]]) -> list[str]:
    """O layout que fica com o nome do grupo: o mais fundo e, a igual profundidade,
    o de período mais curto (``mes`` < ``trimestre`` < ``semestre`` < ``ano``)."""

    def order(keys: Sequence[str]) -> tuple[int, int]:
        return -len(keys), _PERIOD_RANK.get(keys[-1], 0) if keys else 0

    return list(min(layouts, key=order, default=()))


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


@dataclass(frozen=True)
class Routed:
    """Um arquivo bruto (ou um membro dele) e o dataset/partição que ``convert`` dá."""

    path: Path
    dataset_id: str
    partition_keys: list[str]
    partition_values: dict[str, str]
    #: membro do ZIP que este item converte; ``None`` = arquivo todo
    member: str | None = None
    #: nome do membro no ``file_key``, único dentro do ZIP (``None`` = ``member``)
    key_name: str | None = None
    #: colunas literais acrescentadas ao Parquet (nome, valor): o que só o nome do
    #: membro diz (``ambiente`` mar/terra/presal)
    literals: tuple[tuple[str, str], ...] = ()
    #: motivo de o item ficar fora do lake (membro sem tabela declarada): ``convert``
    #: avisa e segue, sem erro nem dataset novo
    ignored: str | None = None
    #: ``file_key`` com que o Parquet é gravado, quando não é o do arquivo: o semestre
    #: legado (``-01``) grava como o de hoje (``-S1``); ``None`` = o ``file_key`` do
    #: arquivo (ou o do membro, ver ``key_name``)
    canonical_key: str | None = None
    #: período do nome que não existe (mês 13, semestre 3): ``convert`` conta como erro
    #: do arquivo e não grava nada; o inventário o mantém "esperado", para a auditoria
    #: apontar a lacuna em vez de a partição sair com um valor sem sentido
    error: str | None = None


@dataclass(frozen=True)
class _Plan:
    """Um arquivo bruto ou um membro dele, antes de escolher o dataset."""

    path: Path
    keys: list[str]
    vals: dict[str, str]
    member: str | None = None
    key_name: str | None = None
    literals: tuple[tuple[str, str], ...] = ()
    #: dataset próprio da tabela (ZIP com layouts diferentes); ``None`` = do grupo
    table: str | None = None
    ignored: str | None = None
    error: str | None = None


_PMQC_MEMBER = re.compile(r"(?P<ano>\d{4})_(?P<mes>\d{2})\.csv$", re.IGNORECASE)


def _pmqc_zip_members(path: Path) -> list[tuple[str, dict[str, str]]]:
    """CSV mensais de um ZIP anual do PMQC: ``(membro, {"ano":…, "mes":…})``."""
    try:
        names = zip_data_members(path)
    except (OSError, zipfile.BadZipFile):
        return []
    members = []
    for name in names:
        m = _PMQC_MEMBER.search(name)
        if m:
            members.append((name, {"ano": m["ano"], "mes": m["mes"]}))
    return members


def _ascii(text: str) -> str:
    """Minúsculas sem acento (``Lâminas`` -> ``laminas``)."""
    folded = unicodedata.normalize("NFKD", text).encode("ascii", "ignore")
    return folded.decode("ascii").lower()


def _kebab(text: str) -> str:
    """Id em kebab-case ASCII (``Asfalto_Vendas UF`` -> ``asfalto-vendas-uf``)."""
    return re.sub(r"[^0-9a-z]+", "-", _ascii(text)).strip("-")


#: Grupos cujos ZIPs trazem várias tabelas de layouts diferentes (uma por membro):
#: cada tabela vira o dataset ``<grupo>-<tabela>``, para o dataset ter um layout só.
#: Vale para ZIP com mais de um membro de dados; ZIP de um membro fica no grupo.
TABLE_DATASET_GROUPS = ("amostras-rochas-fluidos", "movimentacao-derivados")

#: Tabelas do ``arf-consolidacao-AAAA.zip``: trecho do nome do membro -> sufixo do id.
_ARF_TABLES = (
    ("calha", "calha"),
    ("celula", "celulas"),
    ("fluido", "fluidos"),
    ("lamina", "laminas"),
    ("later", "laterais"),  # lateral / laterais
    ("plugue", "plugues"),
    ("testemunho", "testemunhos"),
)


def _norm(text: str) -> str:
    """Nome sem acento, caixa nem pontuação (``Vendas_UF`` -> ``vendas uf``)."""
    return re.sub(r"[^0-9a-z]+", " ", _ascii(text)).strip()


#: ``movimentacao-derivados``: ZIP (``base_id``) -> ``(padrão, tabela)``. O padrão
#: casa o nome do membro sem acento, caixa nem pontuação; a tabela vira o dataset
#: ``movimentacao-derivados-<tabela>``. Ids curtos e sem ano: os históricos de
#: períodos diferentes (``..._2007_a_2017``, ``..._2018_a_2023``) são a mesma tabela.
#: Fonte única do roteamento, como :data:`DATASET_ROUTES`.
_MDPG_TABLES: dict[str, tuple[tuple[str, str], ...]] = {
    "mdpg-asfalto": (
        (r"^asfalto vendas distribuidor atual$", "asfalto-vendas-distribuidor-atual"),
        (
            r"^asfalto vendas distribuidor uf atual$",
            "asfalto-vendas-distribuidor-uf-atual",
        ),
        (
            r"^asfalto vendas distribuidor historico$",
            "asfalto-vendas-distribuidor-historico",
        ),
    ),
    "mdpg-aviacao": tuple(
        (rf"^aviacao {pat}$", f"aviacao-{tab}")
        for pat, tab in (
            ("entregas distribuidor atual", "entregas-distribuidor-atual"),
            ("entregas fornecedor atual", "entregas-fornecedor-atual"),
            ("entregas historico", "entregas-historico"),
            ("vendas atual", "vendas-atual"),
            ("vendas historico", "vendas-historico"),
            ("vendas uf atual", "vendas-uf-atual"),
        )
    ),
    "mdpg-glp": tuple(
        (rf"^glp {pat}$", f"glp-{tab}")
        for pat, tab in (
            ("entregas distribuidor atual", "entregas-distribuidor-atual"),
            ("entregas fornecedor atual", "entregas-fornecedor-atual"),
            ("entregas historico", "entregas-historico"),
            ("vendas atual", "vendas-atual"),
            ("vendas historico", "vendas-historico"),
            ("vendas uf atual", "vendas-uf-atual"),
        )
    ),
    "mdpg-liquidos": (
        (
            r"^liquidos entregas distribuidor atual$",
            "liquidos-entregas-distribuidor-atual",
        ),
        (
            r"^liquidos entregas fornecedor atual$",
            "liquidos-entregas-fornecedor-atual",
        ),
        (r"^liquidos entregas historico$", "liquidos-entregas-historico"),
        (
            r"^liquidos importacao de distribuidores$",
            "liquidos-importacao-distribuidores",
        ),
        (r"^liquidos vendas atual$", "liquidos-vendas-atual"),
        (
            r"^liquidos vendas historico(?: \d{4} a \d{4})?$",
            "liquidos-vendas-historico",
        ),
    ),
    "mdpg-logistica": (
        # só a edição atual (01, 02, 03): a antiga que ficou no ZIP ("LOGISTICA DO
        # ABASTECIMENTO NACIONAL", "VENDAS CONGENERES...") repete 2022 a 2024
        (r"^dados abertos logistica 0?1\b", "logistica-abastecimento-nacional"),
        (r"^dados abertos logistica 0?2\b", "logistica-vendas-mercado"),
        (r"^dados abertos logistica 0?3\b", "logistica-vendas-congeneres"),
    ),
    "mdpg-lubrificante": ((r"^lubrificante anexo ([a-z])$", "lubrificante-anexo-\\1"),),
    "mdpg-solvente": (
        (r"^solvente vendas dist atual$", "solvente-vendas-distribuidor-atual"),
        (r"^solvente vendas dist historico$", "solvente-vendas-distribuidor-historico"),
        (
            r"^solvente vendas distribuidor uf atual$",
            "solvente-vendas-distribuidor-uf-atual",
        ),
        (r"^solvente vendas prod atual$", "solvente-vendas-produtor-atual"),
        (r"^solvente vendas prod historico$", "solvente-vendas-produtor-historico"),
        (r"^solvente vendas produtor uf atual$", "solvente-vendas-produtor-uf-atual"),
    ),
    "mdpg-trr": (
        (r"^trr vendas dist atual$", "trr-vendas-distribuidor-atual"),
        (r"^trr vendas dist historico$", "trr-vendas-distribuidor-historico"),
        (r"^trr vendas distribuidor uf atual$", "trr-vendas-distribuidor-uf-atual"),
        (r"^trr vendas trr atual$", "trr-vendas-trr-atual"),
        (r"^trr vendas trr historico$", "trr-vendas-trr-historico"),
        (r"^trr vendas trr uf atual$", "trr-vendas-trr-uf-atual"),
    ),
}
#: membros que são só índice/documentação do ZIP: ficam fora do lake
_MDPG_SKIPPED = re.compile(r"^indice\b")


def _mdpg_table(base_id: str, member: str) -> str | None:
    """Tabela (sufixo do dataset) de um membro de ZIP do ``movimentacao-derivados``."""
    name = _norm(Path(member).stem)
    for pattern, table in _MDPG_TABLES.get(base_id, ()):
        found = re.search(pattern, name)
        if found:
            return found.expand(table)
    return None


def table_dataset_for_member(group: str, base_id: str, member: str) -> str | None:
    """Dataset de uma tabela de ZIP de ``TABLE_DATASET_GROUPS``, ou ``None``.

    ``movimentacao-derivados``: o mapa :data:`_MDPG_TABLES` (ZIP + padrão do nome do
    membro) dá o id, p.ex. ``Asfalto_Vendas_Distribuidor_UF_Atual.csv`` ->
    ``movimentacao-derivados-asfalto-vendas-distribuidor-uf-atual``.
    ``amostras-rochas-fluidos``: só o ``arf-consolidacao-*`` tem tabelas
    diferentes (calha, fluidos, lâminas, laterais, plugues, testemunhos, células);
    as depositárias são o mesmo formulário de preços, um por empresa, e vão
    todas para ``amostras-rochas-fluidos-depositarias``.
    """
    stem = Path(member).stem
    if group == "movimentacao-derivados":
        table = _mdpg_table(base_id, member)
        return f"{group}-{table}" if table else None
    if group == "amostras-rochas-fluidos":
        if base_id.startswith("arf-depositarias"):
            return f"{group}-depositarias"
        if base_id.startswith("arf-consolidacao"):
            name = _ascii(stem)
            for needle, suffix in _ARF_TABLES:
                if needle in name:
                    return f"{group}-{suffix}"
    return None


#: Grupos com um arquivo por ambiente (mar, terra, pré-sal) dentro do ZIP.
_AMBIENTE_GROUPS = ("ppg", "producao-poco-abertos")
# o nome pode terminar em "(2)" ou "_1": cópia que a ANP deixou no ZIP
_AMBIENTE = re.compile(r"(?:^|[^a-z])(mar|terra|presal)(?:[ _()-]*\d+[ _()-]*)?$")
_MONTHLY_MEMBER = re.compile(r"^\d{4}_\d{2}_")


def _ambiente(member: str) -> str | None:
    """``mar``, ``terra`` ou ``presal``, o último trecho do nome do membro."""
    found = _AMBIENTE.search(_ascii(Path(member).stem))
    return found.group(1) if found else None


def _drop_monthly_overlap(members: list[str]) -> list[str]:
    """Tira os membros mensais de um ambiente que já tem o anual consolidado.

    Os ZIPs de 2010 a 2015 trazem o ano inteiro (``2013_producao_terra.csv``) e
    o mesmo ano partido em meses (``2013_05_producao_terra.csv``): é o mesmo dado
    duas vezes (os mensais ainda repetem linhas e, em 2010, têm colunas
    deslocadas). Vale o anual.
    """
    annual = {
        _ambiente(m)
        for m in members
        if not _MONTHLY_MEMBER.match(Path(m).name) and _ambiente(m)
    }
    return [
        m
        for m in members
        if not (_MONTHLY_MEMBER.match(Path(m).name) and _ambiente(m) in annual)
    ]


def _unique_key_names(path: Path, members: list[str]) -> dict[str, str]:
    """Nome de cada membro no ``file_key``, sem repetir dentro do ZIP.

    O ``file_key`` usa só o nome do arquivo do membro; dois membros cujos nomes dão
    o mesmo slug (``PETROSYNERGY_2017.csv`` e ``PETROSYNERGY_2017..csv``) ficam
    com o sufixo ``_2``, ``_3`` no nome (antes da extensão), na ordem do nome.
    """
    taken: set[str] = set()
    names: dict[str, str] = {}
    for member in sorted(members):
        name = Path(member).name
        candidate, n = name, 1
        while composite_file_key(path, candidate) in taken:
            n += 1
            candidate = f"{Path(name).stem}_{n}{Path(name).suffix}"
        taken.add(composite_file_key(path, candidate))
        names[member] = candidate
    return names


_NAME_YEAR = re.compile(r"-(\d{4})(?=@|\.)")


def _zip_year(path: Path) -> str | None:
    """O ano no nome do ZIP (``arf-consolidacao-2017@2026….zip`` -> ``2017``)."""
    found = _NAME_YEAR.search(path.name)
    return found.group(1) if found else None


def _zip_parts(group: str, plan: _Plan) -> list[_Plan]:
    """Um item por membro de dados de um ZIP; vazio quando o ZIP vai inteiro.

    O ZIP vai inteiro (como antes) quando tem um membro de dados só, ou nenhum
    (7z, planilha com extensão ``.zip``, ZIP inválido: o erro sai na conversão).
    Com vários membros cada um vira um item, com o ``file_key`` ``<zip>__<membro>``:

    * grupos de produção por poço: o membro leva a coluna ``ambiente`` e o
      ``presal`` vai para o dataset ``<dataset>-presal``;
    * ``movimentacao-derivados``: cada tabela vai para o dataset do mapa
      :data:`_MDPG_TABLES`; membro de índice fica fora e membro que o mapa não
      conhece vira erro do item;
    * ``amostras-rochas-fluidos``: cada tabela do ``arf-consolidacao-AAAA`` e as
      depositárias (que levam a coluna ``membro``: o arquivo é a empresa) vão para
      datasets próprios, partição ``ano=`` tirada do nome do ZIP.
    """
    path = plan.path
    if path.suffix.lower() != ".zip":
        return []
    try:
        members = zip_data_members(path)
    except (OSError, zipfile.BadZipFile):
        return []
    if group in _AMBIENTE_GROUPS:
        members = _drop_monthly_overlap(members)
    if group == "movimentacao-derivados":
        members = [m for m in members if not _MDPG_SKIPPED.match(_norm(Path(m).stem))]
    if len(members) < 2:
        return []
    base_id = parse_filename(path)["base_id"]
    key_names = _unique_key_names(path, members)
    year = _zip_year(path)
    yearly = group == "amostras-rochas-fluidos" and base_id.startswith(
        ("arf-consolidacao", "arf-depositarias")
    )
    keys, vals = (["ano"], {"ano": year}) if yearly and year else (plan.keys, plan.vals)
    parts = []
    for member in members:
        literals: list[tuple[str, str]] = []
        table, ignored = None, None
        if group in _AMBIENTE_GROUPS and (amb := _ambiente(member)):
            literals.append(("ambiente", amb))
        if group in TABLE_DATASET_GROUPS:
            table = table_dataset_for_member(group, base_id, member)
            declared = group == "movimentacao-derivados" or yearly
            if table is None and declared:
                ignored = f"membro sem tabela declarada em {group}: {member}"
        if yearly and base_id.startswith("arf-depositarias"):
            literals.append(("membro", Path(member).stem))
        parts.append(
            _Plan(
                path,
                keys,
                vals,
                member=member,
                key_name=key_names[member],
                literals=tuple(literals),
                table=table,
                ignored=ignored,
            )
        )
    return parts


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


def _is_json_in_zip_clothing(path: Path) -> bool:
    """Se um arquivo ``.zip`` é na verdade JSON (``pmqc-json_2024-02.zip``)."""
    if path.suffix.lower() != ".zip" or zipfile.is_zipfile(path):
        return False
    with open(path, "rb") as fh:
        head = fh.read(64).lstrip()
    return head[:1] in (b"{", b"[")


#: Revisão da regra de roteamento: para onde vai cada arquivo (dataset, partições,
#: chave do Parquet) e como o ZIP é aberto (um Parquet por membro de dados; ZIP de
#: membro único vai inteiro). É gravada no rodapé de cada Parquet
#: (``quantilica.converter``, ``anp-fetcher <versão> roteamento=<revisão>``) e
#: conferida por **igualdade**: um ZIP registrado como inteiro só deixa de ser aberto
#: para rotear se foi gravado com esta mesma revisão. Suba-a quando a regra mudar
#: (membros, chaves, datasets, partições): os ZIPs gravados com outra voltam a ser
#: abertos. A revisão 2 trouxe o semestre legado (``-01``) sob a chave canônica
#: (``-S1``), a faixa de anos sem partição e o layout do grupo vindo do catálogo.
_ROUTING_REVISION = 2
#: Antes de a revisão ir no rodapé, a regra da revisão 1 valia de ``2.7.0`` (o
#: primeiro conversor que separa os membros do ZIP) a ``2.11.x``: o rodapé só trazia
#: ``anp-fetcher <versão>``. O roteamento (``route_group``, ``_zip_parts``,
#: ``zip_data_members`` e os helpers que eles chamam) é idêntico nessas versões; um
#: ZIP gravado inteiro por versão anterior à ``2.7.0`` lia só o primeiro membro e
#: tem de ser reaberto para migrar (``_prune_zip_parts``).
_ROUTING_UNTAGGED_FROM = (2, 7, 0)
_ROUTING_UNTAGGED_UNTIL = (2, 12, 0)
_CONVERTER_VERSION = re.compile(
    r"^anp-fetcher (\d+)\.(\d+)\.(\d+)(?: roteamento=(\d+))?"
)


def _converter_tag() -> str:
    """O ``quantilica.converter`` gravado: versão do pacote e revisão do roteamento."""
    return f"anp-fetcher {__version__} roteamento={_ROUTING_REVISION}"


def _routing_revision(tag: str) -> int | None:
    """Revisão de roteamento de um ``quantilica.converter`` (``None``: desconhecida)."""
    found = _CONVERTER_VERSION.match(tag)
    if not found:
        return None
    if found.group(4) is not None:
        return int(found.group(4))
    version = tuple(map(int, found.groups()[:3]))
    if _ROUTING_UNTAGGED_FROM <= version < _ROUTING_UNTAGGED_UNTIL:
        return 1
    return None


def _written_with_zip_members(part: Path) -> bool:
    """Se o Parquet foi gravado com a revisão de roteamento de agora."""
    try:
        meta = pq.ParquetFile(part).metadata.metadata or {}
    except Exception:
        return False
    revision = _routing_revision(meta.get(b"quantilica.converter", b"").decode())
    return revision == _ROUTING_REVISION


def _origem_em_dia(pasta: Path, dataset_id: str, key: str, digest: str) -> bool:
    """Se ``pasta`` tem ``key`` do bruto de ``digest``, gravado com o contrato de agora.

    Um Parquet tipado registra a versão e o SHA-256 do contrato; sem passá-los,
    ``origin_matches`` o toma por desatualizado. Dataset sem contrato empacotado (um
    resto de lake antigo) nunca está em dia.
    """
    try:
        contract = contrato(dataset_id)
    except FileNotFoundError:
        return False
    return origin_matches(
        pasta, key, digest, contract_version=contract.version, contract=contract
    )


def _recorded_whole_zips(
    group: str, chosen: list[Path], lake_dir: Path | None
) -> set[Path]:
    """ZIPs que o lake já tem inteiros (um só membro), com o sha256 de agora.

    O rodapé de um ZIP convertido por inteiro guarda o ``file_key`` do arquivo e o
    sha256 dele: é a prova de que ele é um ZIP de verdade, de membro único, sem
    abri-lo (nem o ``is_zipfile`` nem o índice de membros), desde que gravado por um
    conversor que já separava os membros e roteava igual a este
    (``_routing_revision``). Só stat, sidecar e rodapés. Os ZIPs anuais do PMQC
    ficam de fora: viram um item por mês e nunca são gravados inteiros.
    """
    if lake_dir is None:
        return set()
    root = lake_dir / SOURCE_ID
    if not root.is_dir():
        return set()
    routed = set(DATASET_ROUTES.get(group, {}).values())
    candidates = sorted(
        d.name
        for d in root.iterdir()
        if d.is_dir()
        and (d.name == group or d.name.startswith(f"{group}-") or d.name in routed)
    )
    found: set[Path] = set()
    for path in chosen:
        if path.suffix.lower() != ".zip":
            continue
        try:
            keys, vals = resolve_partitions(parse_filename(path), group)
        except ValueError:
            continue  # período inválido: ``route_group`` o reporta
        if group == "pmqc" and keys == ["ano"]:
            continue
        key = _canonical_key(group, path) or file_key(path)
        # Só calcula o sha256 de quem já tem Parquet no lake (de um ZIP fora do
        # alvo ou novo nem se fala).
        pastas = []
        for name in candidates:
            d = partition_dir(root / name, {k: vals[k] for k in keys})
            if d.is_dir():
                partes = sorted(d.glob(f"{glob.escape(key)}*.parquet"))
                if partes and all(_written_with_zip_members(p) for p in partes):
                    pastas.append((d, name))
        if pastas:
            try:
                digest = _digest(path)
            except OSError as exc:
                logger.debug("%s: sha256 indisponível (%s); roteado abrindo", path, exc)
                continue
            if any(_origem_em_dia(d, name, key, digest) for d, name in pastas):
                found.add(path)
    return found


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


def route_group(
    group: str, src_group_dir: Path, lake_dir: Path | None = None
) -> tuple[list[Routed], list[tuple[Path, str]]]:
    """Roteia os arquivos de um grupo: os convertidos e os ignorados, com motivo.

    Regra única de :meth:`LakeConverter.convert` e :meth:`LakeConverter.inventory`:
    um arquivo por conteúdo (:func:`pick_one_format`; o semestre ``-01`` de antes de
    novembro de 2026 e o ``-S1`` de hoje são o mesmo conteúdo), partições pelo nome
    (:func:`resolve_partitions`, com o catálogo dizendo o que o ``-NN`` numera) e
    dataset pelo layout do grupo (:func:`dataset_for_granularity`): um dataset nunca
    mistura layouts. Nome com período que não existe rende um item com ``error``. ZIP
    com vários membros de dados rende um item por membro (:func:`_zip_parts`). Os
    arquivos descartados voltam com o motivo do inventário: ``"gemeo"`` (mesmo
    conteúdo em outro formato), ``"nao_tabular"`` (formato que o leitor não abre) ou
    ``"superado"`` (versão anterior do mesmo conteúdo, inclusive sob o nome antigo).

    Com ``lake_dir``, um ZIP que o lake já tem inteiro e em dia não é aberto para
    rotear (ver :func:`_recorded_whole_zips`); sem ele, todo ZIP é aberto.
    """
    files = raw_files(src_group_dir)
    best = _best_by_base(files, group)

    chosen = sorted(path for _, _, path in best.values())
    # JSON com extensão .zip: o leitor não abre, e não pode tomar o lugar do mês
    # que o ZIP anual traz em CSV.
    whole = _recorded_whole_zips(group, chosen, lake_dir)
    json_as_zip = {p for p in chosen if p not in whole and _is_json_in_zip_clothing(p)}
    chosen = [p for p in chosen if p not in json_as_zip]
    resolved = [_plan_of(group, f) for f in chosen]
    expanded_away: set[Path] = set()
    if group == "pmqc":
        # ZIP anual (um CSV por mês): vira os meses do mesmo dataset dos mensais.
        # Mês que já existe como arquivo mensal avulso fica com o avulso, para não
        # duplicar linhas na partição.
        monthly = {
            (plan.vals["ano"], plan.vals["mes"])
            for plan in resolved
            if plan.keys == ["ano", "mes"]
        }
        pmqc: list[_Plan] = []
        for plan in resolved:
            members = (
                _pmqc_zip_members(plan.path)
                if plan.keys == ["ano"] and plan.path.suffix.lower() == ".zip"
                else []
            )
            if not members:
                pmqc.append(plan)
                continue
            names = _unique_key_names(plan.path, [name for name, _ in members])
            kept = [
                _Plan(
                    plan.path,
                    ["ano", "mes"],
                    mvals,
                    member=name,
                    key_name=names[name],
                )
                for name, mvals in members
                if (mvals["ano"], mvals["mes"]) not in monthly
            ]
            if not kept:
                expanded_away.add(plan.path)
            pmqc.extend(kept)
        resolved = pmqc
    expanded: list[_Plan] = []
    for plan in resolved:
        parts = (
            _zip_parts(group, plan)
            if plan.member is None and plan.path not in whole and not plan.error
            else []
        )
        expanded.extend(parts or [plan])
    resolved = expanded
    # O layout do nome do grupo vem do catálogo, não dos arquivos que há: o mesmo
    # arquivo cai no mesmo dataset com qualquer subconjunto do bruto. Um layout que o
    # catálogo não prevê nunca toma o nome do grupo (vira ``-<chaves>``); sem catálogo
    # (grupo fora dele), valem os arquivos.
    # Os itens que vêm de abrir um ZIP (um por membro) trazem o layout do próprio ZIP,
    # que o catálogo não vê; entram junto.
    expanded_keys = [p.keys for p in resolved if p.member is not None and not p.table]
    present = [p.keys for p in resolved if not p.table and not p.error]
    declared = [list(k) for k in catalog_layouts(group)]
    finest = finest_layout([*declared, *expanded_keys] or present)
    known = known_outputs()
    routed = [
        Routed(
            path=plan.path,
            dataset_id=dataset,
            partition_keys=plan.keys,
            partition_values=plan.vals,
            member=plan.member,
            key_name=plan.key_name,
            literals=plan.literals,
            ignored=plan.ignored,
            error=error,
            canonical_key=(
                None if plan.member is not None else _canonical_key(group, plan.path)
            ),
        )
        for plan in resolved
        for dataset, error in [_checked_dataset(group, plan, finest, known)]
    ]

    routed_paths = {item.path for item in routed}
    ignored: list[tuple[Path, str]] = []
    for path in files:
        if path in routed_paths:
            continue
        if path in expanded_away:
            ignored.append((path, "gemeo"))
            continue
        if path in json_as_zip:
            # o mesmo mês vem em CSV no ZIP anual; sem a marca -json, JSON é dado
            reason = "gemeo" if _FORMAT_TAG.search(path.name) else "nao_tabular"
            ignored.append((path, reason))
            continue
        if not is_tabular(path):
            ignored.append((path, "nao_tabular"))
            continue
        base = _canonical_base(group, path, _format_rank(path)[0])
        chosen_path = best[base][2]
        reason = (
            "gemeo" if chosen_path.suffix.lower() != path.suffix.lower() else "superado"
        )
        ignored.append((path, reason))
    return routed, ignored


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


_SHA_LOCK = threading.Lock()


@contextmanager
def _sha_cached(path: Path, digest: str) -> Iterator[None]:
    """O ``LakeWriter`` hasheia o bruto a cada escrita; um ZIP com 30 membros seria
    lido 30 vezes. Dentro do bloco o hash de ``path`` já vem pronto. A troca do
    global é um estado do processo: o lock a serializa entre threads.
    """
    with _SHA_LOCK:
        original = analytics_lake.sha256_file

        def cached(target: str | Path, *args: Any, **kwargs: Any) -> str:
            if Path(target) == path:
                return digest
            return original(target, *args, **kwargs)

        analytics_lake.sha256_file = cached
        try:
            yield
        finally:
            analytics_lake.sha256_file = original


def _prune_zip_parts(
    lake_dir: Path,
    datasets: set[str],
    raw_file: Path,
    produced: set[str],
    warnings: list[str] | None = None,
) -> int:
    """Apaga os Parquets de um ZIP que esta conversão não produziu mais.

    O rodapé (``quantilica.file_key``) de cada Parquet diz de que ZIP e membro ele
    veio: ``<zip>`` (layout antigo, só o 1º membro) ou ``<zip>__<membro>``. Cai tudo
    o que é do ZIP e não está em ``produced``, nos ``datasets`` que o roteamento do
    grupo usa: o layout antigo, o membro que sumiu ou mudou de nome numa edição nova
    do ZIP, e os membros de um ZIP que passou a ter um só. Sem isso o ``--force``
    deixaria o antigo ao lado do novo e as linhas dobrariam. Um dataset que fica
    sem dados sai com os arquivos.

    Returns:
        int: Quantos arquivos foram apagados.
    """
    base = lake_dir / SOURCE_ID
    if not base.is_dir() or not produced:
        return 0
    key = file_key(raw_file)
    removed = 0
    for name in sorted(datasets):
        dataset = base / name
        if not dataset.is_dir():
            continue
        dropped = 0
        with dataset_lock(dataset):
            for path in dataset.rglob(f"{glob.escape(key)}*.parquet"):
                if any(
                    part.startswith(".") for part in path.relative_to(dataset).parts
                ):
                    continue  # staging do writer
                try:
                    owner = (pq.ParquetFile(path).metadata.metadata or {}).get(
                        META_FILE_KEY.encode()
                    )
                except (OSError, ArrowException):
                    continue
                if owner is None:
                    continue
                owner_key = owner.decode()
                if owner_key in produced or not (
                    owner_key == key or owner_key.startswith(f"{key}__")
                ):
                    continue
                if _drop_parquet(path, dataset, warnings):
                    removed += 1
                    dropped += 1
        if dropped:
            _drop_dataset_if_empty(dataset)
    return removed


def _drop_parquet(path: Path, dataset: Path, warnings: list[str] | None = None) -> bool:
    """Apaga o Parquet e as partições que ficaram vazias.

    Um arquivo que não dá para apagar (preso por antivírus, por um leitor no Windows)
    vira aviso e o resto segue: a limpeza nunca derruba a conversão.

    Returns:
        bool: Se o Parquet foi apagado.
    """
    try:
        path.unlink()
    except OSError as exc:
        logger.warning(
            "%s: não foi possível apagar (%s); fica para a próxima", path, exc
        )
        if warnings is not None:
            warnings.append(f"{path.name}: não foi possível apagar ({exc})")
        return False
    folder = path.parent
    while folder != dataset:
        try:
            folder.rmdir()
        except OSError:
            break
        folder = folder.parent
    return True


def _drop_dataset_if_empty(dataset: Path) -> None:
    """Dataset sem dados: sai o descritor e a pasta, se nada mais sobrou."""
    if any(dataset.rglob("*.parquet")):
        return
    for leftover in ("_dataset.json", ".lock"):
        (dataset / leftover).unlink(missing_ok=True)
    try:
        dataset.rmdir()
    except OSError:
        pass


def _group_dataset_names(group: str, routed: list[Routed]) -> set[str]:
    """Os datasets do lake que o roteamento do grupo usa ou já usou.

    O do grupo, os de cada cadência (``-semestral``, ``-anual``, ``-historico``...) e
    os que o roteamento devolve agora. Nunca o de outro grupo: ``shpc-glp-mensal`` é
    um grupo, não o ``-mensal`` de ``shpc-glp``.
    """
    names = {group, *(group + suffix for suffix in _COARSER_SUFFIX.values())}
    names |= {item.dataset_id for item in routed}
    return {
        name
        for name in names
        if name == group
        or any(item.dataset_id == name for item in routed)
        or name not in _GROUP_DIRS
    }


_STAMP = re.compile(r"@(\d{8})(?:T(\d{6}))?")


def _stamp_of(name: str) -> str:
    """A versão (``@AAAAMMDD[THHMMSS]``) de um nome bruto como texto ordenável."""
    found = _STAMP.search(name)
    return f"{found[1]}{found[2] or '000000'}" if found else ""


def _newer_recorded(lake_dir: Path, item: Routed) -> bool:
    """Se o Parquet canônico do item já vem de uma versão mais nova do bruto.

    O item de nome legado (``-01``, sem versão) grava sob a chave de hoje
    (``-S1``). Se a visão só tem o legado, ele não pode sobrescrever o Parquet que
    veio de ``-S1@AAAAMMDD`` com conteúdo mais antigo.
    """
    if item.canonical_key is None or item.member is not None:
        return False
    target = (
        partition_dir(
            lake_dir / SOURCE_ID / item.dataset_id,
            {key: item.partition_values[key] for key in item.partition_keys},
        )
        / f"{item.canonical_key}.parquet"
    )
    try:
        meta = pq.ParquetFile(target).metadata.metadata or {}
    except (OSError, ArrowException):
        return False
    recorded = meta.get(b"quantilica.origin_file", b"").decode()
    return _stamp_of(recorded) > _stamp_of(item.path.name)


def _is_expected_part(path: Path, keys: Iterable[str]) -> bool:
    """Se ``path`` é um Parquet que o roteamento atual produz para algum de ``keys``.

    Um item vira ``<chave>.parquet``; uma aba (``sheet: all``) ou um membro de ZIP,
    ``<chave>__<aba>.parquet``; um arquivo grande dividido em partes
    (``max_part_bytes``), ``<chave>-NNN.parquet`` (e ``<chave>__<aba>-NNN``).
    Comparar só o nome exato apagaria, logo depois de gravar, tudo o que não é o
    caso simples.
    """
    stem = path.stem
    return any(
        stem == key
        or stem.startswith(f"{key}__")
        or re.fullmatch(rf"{re.escape(key)}-\d{{3}}", stem)
        for key in keys
    )


def _prune_orphans(
    lake_dir: Path, group: str, files: list[Path], routed: list[Routed]
) -> tuple[list[Path], list[str]]:
    """Apaga os Parquets de um arquivo do grupo que agora vai para outro caminho.

    Um lake construído por uma versão que roteava de outro jeito (o semestre legado
    como ``mes=``, a faixa de anos em ``ano=``) fica com Parquets que o roteamento de
    hoje não produz mais, ao lado dos novos, e as linhas dobram. O rodapé de cada
    Parquet (``quantilica.file_key``) diz de que arquivo bruto ele veio; só cai o que
    é de um arquivo bruto **deste grupo** (qualquer versão ou nome, mesmo um nome
    legado que já saiu da visão: vale a chave canônica) e não está entre os
    caminhos que o roteamento atual produz (:func:`_is_expected_part`). O que é de
    outro arquivo, de um arquivo que sumiu do bruto ou de outro grupo, não se toca.
    Só nos datasets do grupo, cada um sob o lock que o escritor usa.

    Returns:
        tuple[list[Path], list[str]]: Os Parquets apagados e os avisos dos que não
            deu para apagar.
    """
    base = lake_dir / SOURCE_ID
    if not base.is_dir():
        return [], []
    expected: dict[Path, set[str]] = defaultdict(set)
    for item in routed:
        if item.ignored or item.error:
            continue
        folder = partition_dir(
            base / item.dataset_id,
            {key: item.partition_values[key] for key in item.partition_keys},
        )
        expected[folder].add(_item_key(item) or file_key(item.path))
    known: set[str] = set()
    for path in files:
        known.add(file_key(path))
        canonical = _canonical_key(group, path)
        if canonical:
            known.add(canonical)

    def is_known(owner_key: str) -> bool:
        stem = owner_key.split("__", 1)[0]
        canonical = _canonical_base(group, Path(f"{stem}.csv"), stem)
        return stem in known or canonical in known

    removed: list[Path] = []
    warnings: list[str] = []
    for name in sorted(_group_dataset_names(group, routed)):
        dataset = base / name
        if not dataset.is_dir():
            continue
        dropped = 0
        with dataset_lock(dataset):
            for path in sorted(dataset.rglob("*.parquet")):
                if any(
                    part.startswith(".") for part in path.relative_to(dataset).parts
                ) or _is_expected_part(path, expected.get(path.parent, ())):
                    continue
                try:
                    owner = (pq.ParquetFile(path).metadata.metadata or {}).get(
                        META_FILE_KEY.encode()
                    )
                except (OSError, ArrowException):
                    continue
                if owner is None or not is_known(owner.decode()):
                    continue
                if _drop_parquet(path, dataset, warnings):
                    logger.warning("%s: órfão de roteamento anterior, removido", path)
                    removed.append(path)
                    dropped += 1
        if dropped:
            _drop_dataset_if_empty(dataset)
    return removed, warnings


_DIGESTS: dict[Path, tuple[tuple[int, int], str]] = {}


def _digest(path: Path) -> str:
    """O sha256 do bruto, calculado uma vez por arquivo (e por versão dele)."""
    stat = path.stat()
    signature = (stat.st_size, stat.st_mtime_ns)
    cached = _DIGESTS.get(path)
    if cached is None or cached[0] != signature:
        # Com sidecar válido o arquivo não é lido (pode estar numa montagem lenta).
        _DIGESTS[path] = (signature, analytics_lake.sha256_file(path))
    return _DIGESTS[path][1]


def _item_key(item: Routed) -> str | None:
    """O ``file_key`` de um item que não é o do arquivo; ``None`` = o do arquivo.

    Um membro de ZIP tem o composto; um arquivo inteiro de nome legado, o canônico.
    """
    if item.member is None:
        return item.canonical_key
    return composite_file_key(item.path, item.key_name or Path(item.member).name)


def _derived_group(dataset: str) -> str | None:
    """O grupo de um dataset por cadência (``<grupo>-semestral``, ``-anual``...)."""
    name = dataset.removesuffix(f"-{_PRESAL}")
    for suffix in _COARSER_SUFFIX.values():
        group = name.removesuffix(suffix)
        if group != name and group in _GROUP_DIRS:
            return group
    return None


def _table_group(dataset: str) -> str | None:
    """O grupo de um dataset derivado (``ppg-presal``, ``...-calha``)."""
    for group in (*TABLE_DATASET_GROUPS, *_AMBIENTE_GROUPS):
        if dataset.startswith(f"{group}-"):
            return group
    return None


def _materialize(item: Routed, tmp_dir: Path) -> Path:
    """O arquivo a ler de um item: o bruto, o membro extraído ou o ZIP aberto.

    A extração vai para ``tmp_dir``, que o chamador descarta: nada fica no temp.
    """
    raw_file = item.path
    if item.member is not None:
        return extract_zip_member(raw_file, item.member, tmp_dir)
    suffix = raw_file.suffix.lower()
    if suffix == ".zip":
        if not zipfile.is_zipfile(raw_file):
            raise RuntimeError("não é um arquivo ZIP válido")
        members = zip_data_members(raw_file)
        if len(members) == 1:
            return extract_zip_member(raw_file, members[0], tmp_dir)
    if suffix in (".zip", ".7z"):
        try:
            return decompress(raw_file, tmp_dir)
        except RuntimeError as exc:
            raise RuntimeError(f"erro na descompressão: {exc}") from exc
    return raw_file


def _texto_aparado(frame: pl.DataFrame) -> pl.DataFrame:
    """O frame com os espaços das pontas tirados das colunas de texto.

    É a única limpeza que o conversor faz: os tipos, as sentinelas e os formatos são do
    contrato de colunas (:func:`contrato`).
    """
    texto = [c for c, dtype in frame.schema.items() if dtype == pl.Utf8]
    if not texto:
        return frame
    return frame.with_columns([pl.col(c).str.strip_chars() for c in texto])


#: Grupos de produção por poço cujos arquivos de 2019 usam outros cabeçalhos para as
#: mesmas colunas, e com uma troca de sentido: ``ANP`` é o nome do poço na ANP,
#: ``Operador`` é o nome do poço no operador (nos demais arquivos é a empresa) e
#: ``Operadora`` é a empresa. O casamento por nome do contrato não resolve
#: (``Operador`` quer dizer duas coisas), então o cabeçalho é traduzido antes, só nos
#: arquivos que têm ``Operadora``.
_CABECALHO_POCO_2019 = {
    "ANP": "Nome Poço ANP",
    "Operador": "Nome Poço Operador",
    "Operadora": "Operador",
}
_GRUPOS_POCO = ("ppg", "producao-poco-abertos")


def _cabecalho_da_era(group: str, frame: pl.DataFrame) -> pl.DataFrame:
    """Dá aos cabeçalhos de uma era da fonte o das demais.

    Dois casos da produção por poço: os arquivos de 2019 que trazem ``Operadora``
    (``_CABECALHO_POCO_2019``) e o de fevereiro de 2019 em terra, cujo cabeçalho perdeu
    os nomes de duas colunas do meio (o campo da corrente e o campo da composição) e
    ficou com ``coluna_48`` e ``coluna_49`` no fim: os nomes de todas as colunas depois
    delas estão deslocados, e a realinhação devolve cada um ao seu lugar.
    """
    if group not in _GRUPOS_POCO:
        return frame
    if {"Operadora", "ANP", "Operador"} <= set(frame.columns):
        return frame.rename(_CABECALHO_POCO_2019)
    nomes = frame.columns
    if (
        nomes[-2:] == ["coluna_48", "coluna_49"]
        and "Corrente" in nomes
        and "% em Volumes Metano" in nomes
    ):
        lidos = nomes[:-2]
        corrente = lidos.index("Corrente")
        metano = lidos.index("% em Volumes Metano")
        certos = (
            lidos[:corrente]
            + ["Fr_Coef122018.Campo"]
            + lidos[corrente:metano]
            + ["Fr_Volum122018.Campo"]
            + lidos[metano:]
        )
        return frame.rename(dict(zip(nomes, certos, strict=True)))
    return frame


_MESES = {
    mes: str(n)
    for n, nomes in enumerate(
        (
            ("JAN", "JANEIRO"),
            ("FEV", "FEVEREIRO"),
            ("MAR", "MARÇO", "MARCO"),
            ("ABR", "ABRIL"),
            ("MAI", "MAIO"),
            ("JUN", "JUNHO"),
            ("JUL", "JULHO"),
            ("AGO", "AGOSTO"),
            ("SET", "SETEMBRO"),
            ("OUT", "OUTUBRO"),
            ("NOV", "NOVEMBRO"),
            ("DEZ", "DEZEMBRO"),
        ),
        start=1,
    )
    for mes in nomes
}


def _mes_em_numero(frame: pl.DataFrame, contract: DataContract) -> pl.DataFrame:
    """Troca o mês por extenso (``JUL``, ``Julho``) pelo número, na coluna ``mes``.

    Os arquivos de dados abertos estatísticos escrevem o mês pelo nome; o glossário do
    lake quer ``mes`` inteiro de 1 a 12, e o motor não lê nome de mês nessa coluna. Só a
    coluna que o contrato nomeia ``mes`` é tocada; texto que não é nome de mês fica como
    veio (o motor o recusa se não for número).
    """
    alvo = {
        fold_name(nome)
        for f in contract.fields
        if f.name == "mes"
        for nome in f.source_names
    }
    colunas = [
        c
        for c, dtype in frame.schema.items()
        if dtype == pl.Utf8 and fold_name(c) in alvo
    ]
    if not colunas:
        return frame
    return frame.with_columns(
        [pl.col(c).str.to_uppercase().replace(_MESES).alias(c) for c in colunas]
    )


_PREFIXO_MOEDA = r"^\s*R\$\s*"


def _sem_prefixo_moeda(frame: pl.DataFrame, contract: DataContract) -> pl.DataFrame:
    """Tira o prefixo ``R$`` do texto das colunas que o contrato declara numéricas.

    A fonte escreve ``R$ 5.000,00`` (e ``R$ -``) em parte dos arquivos e ``5000,00`` nos
    outros; o motor lê número, não moeda. O prefixo só diz a moeda, que o contrato já
    registra em ``unidade``.
    """
    numericos = {
        fold_name(nome)
        for f in contract.resolve(frame.columns).fields
        if f.tipo == "float64" or (f.tipo or "").startswith("decimal")
        for nome in f.source_names
    }
    colunas = [
        c
        for c, dtype in frame.schema.items()
        if dtype == pl.Utf8 and fold_name(c) in numericos
    ]
    if not colunas:
        return frame
    return frame.with_columns(
        [pl.col(c).str.replace(_PREFIXO_MOEDA, "") for c in colunas]
    )


_PREFIXO_TEXTO = "texto_"


def _texto_original(frame: pl.DataFrame, contract: DataContract) -> pl.DataFrame:
    """Grava ao lado de cada coluna tipada o texto que a fonte trouxe nela.

    No contrato, ``texto_<x>`` (``string``, sem ``nome_na_fonte``) é a irmã de ``<x>``
    (data, número): o conversor copia para ela o texto da coluna da fonte de ``<x>``
    antes de qualquer outro preparo, para que o texto que a fonte publicou chegue ao
    lake mesmo quando ``<x>`` o lê como valor, o anula (sentinela) ou o recusa. O
    contrato vê a cópia como uma coluna da fonte de nome ``texto_<x>``, então o motor
    não precisa de nenhuma regra nova. Sem a coluna ``<x>`` no arquivo (uma era sem
    ela), a irmã não é criada e o motor a registra como ausente.
    """
    campos = {f.name: f for f in contract.resolve(frame.columns).fields}
    novas: list[pl.Expr] = []
    for nome in campos:
        principal = campos.get(nome.removeprefix(_PREFIXO_TEXTO))
        if (
            not nome.startswith(_PREFIXO_TEXTO)
            or principal is None
            or nome in frame.columns
        ):
            continue
        alvo = {fold_name(fonte) for fonte in principal.source_names}
        origem = next((c for c in frame.columns if fold_name(c) in alvo), None)
        if origem is not None:
            novas.append(pl.col(origem).cast(pl.Utf8).alias(nome))
    return frame.with_columns(novas) if novas else frame


#: Serial do Excel de 31/12/2099: o teto dos seriais que viram data nas colunas abaixo.
_TETO_SERIAL_EXCEL = 73050
#: Colunas de data que aceitam serial do Excel (``formato`` com ``serial_excel``) e
#: cuja fonte traz, em poucas linhas, seriais sem sentido (``413194``, o ano 3031).
#: Por dataset, o nome da coluna no contrato.
_COLUNAS_COM_TETO_SERIAL = {"distribuidores": ("data_termino_contrato",)}
_SERIAL_NUMERO = r"^\d+([.,]\d+)?$"


def _serial_acima_do_teto(
    frame: pl.DataFrame, contract: DataContract, dataset_id: str
) -> pl.DataFrame:
    """Recusa o serial do Excel acima de ``_TETO_SERIAL_EXCEL`` nas colunas de data.

    O motor lê como data qualquer serial até 9999-12-31, e a fonte traz, em poucas
    linhas de ``distribuidores``, números como ``413194`` (ano 3031) onde a data de
    término seria um serial de 2026 a 2035. Esse valor não é data: o texto ganha o
    prefixo ``serial fora da faixa`` e o motor o conta como falha de cast (nulo, dentro
    do ``max_invalid_frac`` da coluna, com o valor nos exemplos do erro), em vez de
    gravar uma data inventada. As demais linhas seguem como vieram.
    """
    nomes = _COLUNAS_COM_TETO_SERIAL.get(dataset_id)
    if not nomes:
        return frame
    alvo = {
        fold_name(fonte)
        for f in contract.fields
        if f.name in nomes
        for fonte in f.source_names
    }
    colunas = [
        c
        for c, dtype in frame.schema.items()
        if dtype == pl.Utf8 and fold_name(c) in alvo
    ]
    if not colunas:
        return frame
    return frame.with_columns(
        [
            pl.when(
                pl.col(c).str.contains(_SERIAL_NUMERO)
                & (
                    pl.col(c)
                    .str.replace(",", ".", literal=True)
                    .cast(pl.Float64, strict=False)
                    > _TETO_SERIAL_EXCEL
                )
            )
            .then(pl.lit("serial fora da faixa: ") + pl.col(c))
            .otherwise(pl.col(c))
            .alias(c)
            for c in colunas
        ]
    )


def _headerless_spec(
    spec: dict[str, Any],
    item: Routed,
    routed: list[Routed],
    source_path: Path,
    tmp_dir: Path,
) -> dict[str, Any]:
    """Especificação do item; com ``columns`` quando o membro CSV não tem cabeçalho.

    Num ZIP com vários CSV do mesmo dataset, um membro pode vir sem a linha de
    cabeçalho (``Liquidos_Vendas_Historico_2007_a_2017``). Os nomes saem de um
    irmão com cabeçalho (:func:`~anp_fetcher.reader.headerless_columns`); sem irmão
    que sirva, o membro segue como está.

    Raises:
        ValueError: Se o irmão não tem a mesma largura e os nomes não se inferem.
    """
    if item.member is None or source_path.suffix.lower() != ".csv":
        return spec
    siblings = [
        other
        for other in routed
        if other.path == item.path
        and other.member is not None
        and other.member != item.member
        and other.dataset_id == item.dataset_id
        and not other.ignored
    ]
    if not siblings or not csv_lacks_header(source_path, spec):
        return spec
    for n, sibling in enumerate(siblings):
        # pasta própria: o membro extraído tem sempre o mesmo nome neutro
        sibling_dir = tmp_dir / f"irmao{n}"
        sibling_dir.mkdir()
        reference = _materialize(sibling, sibling_dir)
        columns = headerless_columns(source_path, reference, spec)
        if columns is not None:
            logger.warning(
                "%s[%s]: CSV sem cabeçalho; nomes do irmão %s",
                item.path.name,
                item.member,
                sibling.member,
            )
            return {**spec, "columns": columns}
    return spec


class LakeConverter:
    """Converter registered under the ``quantilica.lake`` entry point."""

    source_id = SOURCE_ID

    def groups(self) -> list[str]:
        """Catalog groups the converter reads (one raw folder each)."""
        return sorted(k for k in ALL_GROUP_KEYS if k in _GROUP_DIRS)

    def datasets(self) -> list[str]:
        """Dataset ids this converter writes to the lake: one per Parquet folder.

        Os grupos do catálogo, menos os que só gravam por rota, mais as variantes
        que o roteamento grava (layout mais grosso, ``-presal``, tabelas de ZIP).
        """
        return sorted(
            (set(self.groups()) - GRUPOS_SO_ROTAS)
            | (VARIANTES_DECLARADAS - NUNCA_GRAVADOS)
        )

    def build_units(self) -> list[str]:
        """Ids que o ``lake build`` converte, uma tarefa cada: os grupos do catálogo.

        ``convert(datasets=[grupo])`` grava o grupo inteiro (todas as suas variantes
        e rotas) e poda os órfãos dele, de modo que uma tarefa por variante de
        :meth:`datasets` repetiria o trabalho do grupo. Gancho opcional do
        ``quantilica-analytics`` que traz o ``build_units``; um analytics anterior
        ignora e planeja uma tarefa por id de :meth:`datasets`, o que funciona
        igual, só com trabalho repetido.
        """
        return self.groups()

    def build_unit_of(self, dataset_id: str) -> str:
        """O grupo que grava ``dataset_id`` (uma variante, uma rota ou o grupo).

        Mesmo caminho de resolução do :meth:`convert`; um id que o conversor não
        conhece volta como veio (o ``convert`` o recusa como desconhecido).
        """
        aliased = LAKE_DATASET_ALIASES.get(dataset_id, dataset_id)
        resolved = (
            resolve_group(aliased)
            or _table_group(aliased)
            or _derived_group(aliased)
            or aliased
        )
        return resolved if resolved in _GROUP_DIRS else dataset_id

    def convert(
        self,
        input_dir: Path,
        lake_dir: Path,
        *,
        datasets: list[str] | None = None,
        force: bool = False,
    ) -> ConvertResult:
        """Convert raw ANP files into ``lake_dir``.

        Args:
            input_dir: Root directory containing raw ANP files.
            lake_dir: Root of the lake.
            datasets: Optional list of group names or aliases to convert.
            force: Reconvert even if sha256 already matches in the lake.

        Returns:
            ConvertResult: Files converted, skipped, and error messages.
        """
        input_dir = Path(input_dir)
        lake_dir = Path(lake_dir)
        result = ConvertResult()
        if not input_dir.is_dir():
            result.errors.append(f"diretório '{input_dir}' não existe")
            return result

        target_groups: list[str] = []
        target_datasets: set[str] | None = None
        if datasets:
            target_datasets = set(datasets)
            for d in datasets:
                aliased = LAKE_DATASET_ALIASES.get(d, d)
                resolved = (
                    resolve_group(aliased)
                    or _table_group(aliased)
                    or _derived_group(aliased)
                    or aliased
                )
                if resolved in _GROUP_DIRS and resolved not in target_groups:
                    target_groups.append(resolved)
                elif resolved not in _GROUP_DIRS:
                    result.errors.append(f"dataset desconhecido: {d}")
            if result.errors:
                return result
        else:
            target_groups = self.groups()

        # Roteia antes de converter: o id de uma tabela só existe se um arquivo o rende.
        routes: dict[str, list[Routed]] = {}
        for group in target_groups:
            src_group_dir = input_dir / _GROUP_DIRS[group]
            if src_group_dir.exists():
                # Com force o ZIP é aberto e roteado de novo: o registro do lake
                # (ZIP inteiro, em dia) não vale para quem pede reconversão.
                routes[group] = route_group(
                    group, src_group_dir, None if force else lake_dir
                )[0]
        if target_datasets:
            # Um id declarado (``datasets()``) existe mesmo sem arquivo bruto que o
            # renda agora; só o que o conversor não conhece é desconhecido.
            known = {item.dataset_id for items in routes.values() for item in items}
            known |= known_outputs()
            for d in sorted(target_datasets):
                aliased = LAKE_DATASET_ALIASES.get(d, d)
                if (
                    not resolve_group(aliased)
                    and aliased not in _GROUP_DIRS
                    and d not in known
                ):
                    result.errors.append(f"dataset desconhecido: {d}")
            if result.errors:
                return result

        writers: dict[str, LakeWriter] = {}

        for group, routed in routes.items():
            spec = spec_for(group)
            # por ZIP: itens que não chegaram ao lake (decide a limpeza) e chaves
            # produzidas (o que a limpeza preserva)
            failed: dict[Path, int] = {}
            produced: dict[Path, set[str]] = {}

            for item in routed:
                part_keys = item.partition_keys
                dataset_id = item.dataset_id
                label = (
                    f"{item.path.name}[{item.member}]"
                    if item.member
                    else item.path.name
                )
                failed.setdefault(item.path, 0)
                produced.setdefault(item.path, set())

                if (
                    target_datasets
                    and dataset_id not in target_datasets
                    and group not in target_datasets
                    and LAKE_DATASET_ALIASES.get(dataset_id) not in target_datasets
                ):
                    failed[item.path] += 1  # fora da seleção: ZIP incompleto
                    continue
                if item.error:
                    result.errors.append(item.error)
                    failed[item.path] += 1
                    continue
                if item.ignored:
                    result.warnings.append(f"{label}: {item.ignored}")
                    logger.warning("%s: %s", label, item.ignored)
                    continue

                produced[item.path].add(_item_key(item) or file_key(item.path))
                writer_key = f"{dataset_id}:" + ",".join(part_keys)
                if writer_key not in writers:
                    writers[writer_key] = _novo_writer(
                        lake_dir / SOURCE_ID / dataset_id,
                        DatasetDescriptor(
                            source_id=SOURCE_ID,
                            dataset_id=dataset_id,
                            alias=dataset_id,
                            partition_keys=part_keys,
                            partition_types=partition_types_for(part_keys),
                            schema_version=SCHEMA_VERSION,
                        ),
                        force=force,
                    )
                writer = writers[writer_key]

                if _newer_recorded(lake_dir, item):
                    # o lake tem este período de uma versão mais nova (outro nome)
                    result.skipped += 1
                    continue
                try:
                    with _sha_cached(item.path, _digest(item.path)):
                        if writer.is_current(
                            item.path,
                            partitions=item.partition_values,
                            file_key_name=_item_key(item),
                            contract=contrato(dataset_id),
                        ):
                            result.skipped += 1  # sem extrair nem ler o membro
                            continue
                        with tempfile.TemporaryDirectory(
                            prefix=".anp-zip-",
                            dir=scratch_dir(),
                            ignore_cleanup_errors=True,
                        ) as tmp:
                            source_path = _materialize(item, Path(tmp))
                            item_spec = _headerless_spec(
                                spec_for(group, parse_filename(item.path)["base_id"]),
                                item,
                                routed,
                                source_path,
                                Path(tmp),
                            )
                            self._write_item(
                                writer, group, item_spec, item, source_path, result
                            )
                except Exception as exc:
                    result.errors.append(f"{label}: {_uma_linha(exc)}")
                    failed[item.path] += 1

            scope = {item.dataset_id for item in routed} | {group}
            for path, count in failed.items():
                if (
                    count == 0
                    and path.suffix.lower() == ".zip"
                    and spec.get("sheet") != "all"
                ):
                    _prune_zip_parts(
                        lake_dir, scope, path, produced[path], result.warnings
                    )

            if (not target_datasets or group in target_datasets) and not any(
                failed.values()
            ):
                # conversão completa do grupo, sem falha: o que sobrou de um
                # roteamento anterior sai (nunca com seleção parcial nem com erro)
                orphans, failures = _prune_orphans(
                    lake_dir, group, raw_files(input_dir / _GROUP_DIRS[group]), routed
                )
                result.warnings.extend(f"{o.name}: órfão removido" for o in orphans)
                result.warnings.extend(failures)

        return result

    @staticmethod
    def _write_item(
        writer: LakeWriter,
        group: str,
        spec: dict[str, Any],
        item: Routed,
        source_path: Path,
        result: ConvertResult,
    ) -> None:
        """Lê ``source_path`` (o arquivo ou o membro já extraído) e grava no lake."""
        raw_file = item.path
        with collect_notes() as notes:
            data = read_file(source_path, spec)
        result.warnings.extend(f"{raw_file.name}: {note}" for note in notes)
        frames = list(data.items()) if isinstance(data, dict) else [(None, data)]
        for sheet, frame in frames:
            contract = contrato(item.dataset_id)
            norm = _mes_em_numero(
                _sem_prefixo_moeda(
                    corrigir_milhar_vendas_2017(
                        item.dataset_id,
                        _serial_acima_do_teto(
                            _texto_original(
                                _texto_aparado(_cabecalho_da_era(group, frame)),
                                contract,
                            ),
                            contract,
                            item.dataset_id,
                        ),
                    ),
                    contract,
                ),
                contract,
            )
            if item.dataset_id == "participacoes_especiais":
                # quatro recortes (uniao/estado/municipio/campo) com
                # colunas diferentes no mesmo dataset: a coluna os separa.
                recorte = parse_filename(raw_file)["base_id"].removeprefix("pe-")
                norm = norm.with_columns(pl.lit(recorte).alias("recorte"))
            # Coluna de dados com o nome de uma chave de partição (``Ano`` sob
            # ``ano=``) fica para o escritor do quantilica-analytics, que a
            # descarta quando repete a partição ou a renomeia (``ano_dado``).
            existing = {c.lower() for c in norm.columns}
            norm = norm.with_columns(
                [
                    pl.lit(value).alias(name)
                    for name, value in item.literals
                    if name.lower() not in existing
                ]
            )
            file_key_override = None
            if item.member is not None:
                label = item.key_name or Path(item.member).name
                if sheet is not None:
                    label = f"{label} {sheet}"
                file_key_override = composite_file_key(raw_file, label)
            elif sheet is not None:
                file_key_override = composite_file_key(raw_file, sheet)
            else:
                file_key_override = item.canonical_key

            written = writer.write_polars(
                norm,
                raw_file,
                partitions=item.partition_values,
                file_key_name=file_key_override,
                contract=contract,
                converter=_converter_tag(),
            )
            if written.status == "skipped":
                result.skipped += 1
            else:
                result.converted += 1

    def inventory(self, input_dir: Path) -> list[Planned]:
        """Um ``Planned`` por arquivo bruto: o dataset ou o motivo de ignorar.

        Espelha a descoberta de :meth:`convert` (mesmas funções de roteamento):
        um arquivo por conteúdo e um dataset por granularidade. Arquivos que o
        leitor não abre (PDF, imagens, documentos, mapas) vêm como
        ``"nao_tabular"``; os gêmeos de outro formato como ``"gemeo"``; as
        versões anteriores do mesmo formato como ``"superado"``. Sidecars
        ``*.manifest.json`` e restos ``*.tmp`` não entram no inventário.

        Args:
            input_dir: Raiz dos arquivos brutos da ANP (a mesma de ``convert``).

        Returns:
            list[Planned]: Um item por arquivo, na ordem dos grupos.
        """
        # Import local: o core publicado antes do contrato não tem ``Planned``.
        from quantilica.core.lake import Planned

        input_dir = Path(input_dir)
        if not input_dir.is_dir():
            return []

        planned: list[Planned] = []
        covered: set[Path] = set()
        for group in self.groups():
            src_group_dir = input_dir / _GROUP_DIRS[group]
            if not src_group_dir.is_dir():
                continue
            routed, ignored = route_group(group, src_group_dir)
            for item in routed:
                if item.path in covered:  # ZIP anual: um item por mês
                    continue
                covered.add(item.path)
                if is_tabular(item.path):
                    planned.append(Planned(item.path, dataset=item.dataset_id))
                else:
                    planned.append(Planned(item.path, skip_reason="nao_tabular"))
            for path, reason in ignored:
                covered.add(path)
                planned.append(Planned(path, skip_reason=reason))

        # Fora dos diretórios de grupo o conversor não procura nada. O não
        # tabular é documentação; o tabular fica sem destino para a auditoria
        # apontar a lacuna em vez de supor um Parquet que nunca existirá.
        for path in sorted(input_dir.rglob("*")):
            if not path.is_file() or path in covered or _is_sidecar(path):
                continue
            planned.append(
                Planned(path, skip_reason=None if is_tabular(path) else "nao_tabular")
            )
        return planned


converter = LakeConverter()
