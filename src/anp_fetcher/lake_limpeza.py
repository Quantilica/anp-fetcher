"""Limpeza dos Parquets que o roteamento atual não gera mais.

Parte de :mod:`anp_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import glob
import re
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path

import pyarrow.parquet as pq
from pyarrow import ArrowException
from quantilica.analytics.lake import META_FILE_KEY
from quantilica.core.lake import dataset_lock, file_key, partition_dir

from anp_fetcher.lake_arquivos import _canonical_key
from anp_fetcher.lake_comum import SOURCE_ID, Routed, logger
from anp_fetcher.lake_datasets import _COARSER_SUFFIX
from anp_fetcher.lake_periodos import _canonical_base
from anp_fetcher.lake_registro import _item_key
from anp_fetcher.storage import _GROUP_DIRS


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
