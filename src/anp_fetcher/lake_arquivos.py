"""Quais arquivos brutos são tabulares e qual formato vale por período.

Parte de :mod:`anp_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import re
from pathlib import Path

from quantilica.core.lake import file_key

from anp_fetcher.lake_periodos import _canonical_base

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
