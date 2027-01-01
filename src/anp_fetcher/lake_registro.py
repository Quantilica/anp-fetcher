"""O que o lake já registra: revisão do roteamento, origem em dia e sha256.

Parte de :mod:`anp_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import glob
import re
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import pyarrow.parquet as pq
from quantilica.analytics import lake as analytics_lake
from quantilica.analytics.lake import origin_matches
from quantilica.core.lake import composite_file_key, file_key, partition_dir

from anp_fetcher import __version__
from anp_fetcher.lake_arquivos import _canonical_key
from anp_fetcher.lake_comum import SOURCE_ID, Routed, contrato, logger
from anp_fetcher.lake_datasets import DATASET_ROUTES
from anp_fetcher.lake_periodos import resolve_partitions
from anp_fetcher.reader import parse_filename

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
