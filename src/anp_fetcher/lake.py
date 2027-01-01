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

Este módulo é a fachada: guarda o :class:`LakeConverter`, o roteamento dos grupos e
reexporta o que mora nos módulos ``lake_*``, divididos por assunto. Trocar um nome
aqui não muda o que aqueles módulos enxergam; troque onde ele é usado.
"""

from __future__ import annotations

import functools  # noqa: F401
import glob  # noqa: F401
import logging  # noqa: F401
import re  # noqa: F401
import tempfile
import threading  # noqa: F401
import unicodedata  # noqa: F401
import zipfile  # noqa: F401
from collections import defaultdict  # noqa: F401
from collections.abc import Iterable, Iterator, Sequence  # noqa: F401
from contextlib import contextmanager  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from pathlib import Path
from typing import TYPE_CHECKING, Any

try:
    import polars as pl
    import pyarrow.parquet as pq  # noqa: F401
    from pyarrow import ArrowException  # noqa: F401
    from quantilica.analytics import lake as analytics_lake  # noqa: F401
    from quantilica.analytics.lake import (
        META_FILE_KEY,  # noqa: F401
        ConvertResult,
        LakeError,  # noqa: F401
        LakeWriter,
        origin_matches,  # noqa: F401
    )
    from quantilica.analytics.lake_comum import load_packaged_contract, one_line  # noqa: F401
    from quantilica.analytics.schema import DataContract, fold_name  # noqa: F401
    from quantilica.core.lake import (
        SCHEMA_VERSION,
        DatasetDescriptor,
        composite_file_key,
        dataset_lock,  # noqa: F401
        file_key,
        partition_dir,  # noqa: F401
        partition_types_for,
    )
except ImportError as exc:
    raise ImportError(
        "anp_fetcher.lake requer o extra 'analysis': "
        "uv add 'anp-fetcher[analysis]' "
        "--index https://index.quantilica.com/simple/"
    ) from exc

from anp_fetcher import __version__  # noqa: F401
from anp_fetcher.catalog import ALL_GROUP_KEYS, GROUPS, resolve_group  # noqa: F401
from anp_fetcher.preparo import corrigir_milhar_vendas_2017
from anp_fetcher.reader import (
    collect_notes,
    csv_lacks_header,  # noqa: F401
    decompress,  # noqa: F401
    extract_zip_member,  # noqa: F401
    headerless_columns,  # noqa: F401
    parse_filename,
    read_file,
    scratch_dir,
    zip_data_members,  # noqa: F401
)
from anp_fetcher.storage import _GROUP_DIRS
from anp_fetcher.wrangling import spec_for

if TYPE_CHECKING:  # só tipagem: o core publicado antes do contrato não tem Planned
    from quantilica.core.lake import Planned

from anp_fetcher.lake_arquivos import (
    _FORMAT_RANK,  # noqa: F401
    _FORMAT_TAG,
    _MANIFEST_SUFFIX,  # noqa: F401
    _TABULAR_SUFFIXES,  # noqa: F401
    _TEMP_SUFFIX,  # noqa: F401
    _best_by_base,
    _canonical_key,
    _format_rank,
    _is_sidecar,
    is_tabular,
    pick_one_format,  # noqa: F401
    raw_files,
)
from anp_fetcher.lake_comum import (
    CONTRACTS_PACKAGE,  # noqa: F401
    SOURCE_ID,
    Routed,
    _Plan,
    contrato,
    logger,
)
from anp_fetcher.lake_datasets import (
    _COARSER_SUFFIX,  # noqa: F401
    _COM_ESPACOS_NAS_PONTAS,  # noqa: F401
    _COM_ESPACOS_NO_MEIO,  # noqa: F401
    _PRESAL,  # noqa: F401
    DATASET_ROUTES,  # noqa: F401
    GRUPOS_SO_ROTAS,
    LAKE_DATASET_ALIASES,
    NUNCA_GRAVADOS,
    REVISAO_DO_CONVERSOR,  # noqa: F401
    VARIANTES_DECLARADAS,
    DatasetNaoDeclaradoError,  # noqa: F401
    _checked_dataset,
    _dataset_of,  # noqa: F401
    _novo_writer,
    _plan_of,
    dataset_for_granularity,  # noqa: F401
)
from anp_fetcher.lake_limpeza import (
    _STAMP,  # noqa: F401
    _drop_dataset_if_empty,  # noqa: F401
    _drop_parquet,  # noqa: F401
    _group_dataset_names,  # noqa: F401
    _is_expected_part,  # noqa: F401
    _newer_recorded,
    _prune_orphans,
    _prune_zip_parts,
    _stamp_of,  # noqa: F401
)
from anp_fetcher.lake_materializa import (
    _headerless_spec,
    _materialize,
)
from anp_fetcher.lake_periodos import (
    _PERIOD_RANK,  # noqa: F401
    _PERIOD_TAIL,  # noqa: F401
    _Y,  # noqa: F401
    _YEAR_RANGE_ID,  # noqa: F401
    _YM,  # noqa: F401
    _YS,  # noqa: F401
    _Cadence,  # noqa: F401
    _cadences,  # noqa: F401
    _canonical_base,
    _is_year_range,  # noqa: F401
    _period_kind,  # noqa: F401
    _year_ranges,  # noqa: F401
    catalog_layouts,
    finest_layout,
    resolve_partitions,  # noqa: F401
)
from anp_fetcher.lake_registro import (
    _CONVERTER_VERSION,  # noqa: F401
    _DIGESTS,  # noqa: F401
    _ROUTING_REVISION,  # noqa: F401
    _ROUTING_UNTAGGED_FROM,  # noqa: F401
    _ROUTING_UNTAGGED_UNTIL,  # noqa: F401
    _SHA_LOCK,  # noqa: F401
    _converter_tag,
    _digest,
    _item_key,
    _origem_em_dia,  # noqa: F401
    _recorded_whole_zips,
    _routing_revision,  # noqa: F401
    _sha_cached,
    _written_with_zip_members,  # noqa: F401
)
from anp_fetcher.lake_valores import (
    _CABECALHO_POCO_2019,  # noqa: F401
    _COLUNAS_COM_TETO_SERIAL,  # noqa: F401
    _GRUPOS_POCO,  # noqa: F401
    _MESES,  # noqa: F401
    _PREFIXO_MOEDA,  # noqa: F401
    _PREFIXO_TEXTO,  # noqa: F401
    _SERIAL_NUMERO,  # noqa: F401
    _TETO_SERIAL_EXCEL,  # noqa: F401
    _cabecalho_da_era,
    _mes_em_numero,
    _sem_prefixo_moeda,
    _serial_acima_do_teto,
    _texto_aparado,
    _texto_original,
)
from anp_fetcher.lake_zip import (
    _AMBIENTE,  # noqa: F401
    _AMBIENTE_GROUPS,  # noqa: F401
    _ARF_TABLES,  # noqa: F401
    _MDPG_SKIPPED,  # noqa: F401
    _MDPG_TABLES,  # noqa: F401
    _MONTHLY_MEMBER,  # noqa: F401
    _NAME_YEAR,  # noqa: F401
    _PMQC_MEMBER,  # noqa: F401
    TABLE_DATASET_GROUPS,  # noqa: F401
    _ambiente,  # noqa: F401
    _ascii,  # noqa: F401
    _derived_group,
    _drop_monthly_overlap,  # noqa: F401
    _is_json_in_zip_clothing,
    _kebab,  # noqa: F401
    _mdpg_table,  # noqa: F401
    _norm,  # noqa: F401
    _pmqc_zip_members,
    _table_group,
    _unique_key_names,
    _zip_parts,
    _zip_year,  # noqa: F401
    table_dataset_for_member,  # noqa: F401
)


def known_outputs() -> frozenset[str]:
    """Todo id que o roteamento aceita: os grupos do catálogo e as variantes."""
    return frozenset(LakeConverter().groups()) | VARIANTES_DECLARADAS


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
                    result.errors.append(f"{label}: {one_line(exc)}")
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
