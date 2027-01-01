"""Nome do arquivo bruto, descompressão e membros de ZIP.

Parte de :mod:`anp_fetcher.reader`, que reexporta estes nomes.
"""

from __future__ import annotations

import os
import re
import shutil
import zipfile
from collections.abc import Iterator
from contextlib import ExitStack, contextmanager
from pathlib import Path
from typing import Any

from quantilica.core.exceptions import StorageError
from quantilica.core.files import decompress_archive, extracted_archive

from anp_fetcher.reader_comum import logger

# Layouts do storage do anp-fetcher (o stamp @YYYYMMDD é opcional — ausente
# quando o servidor não reporta Last-Modified):
#   {base_id}[@{YYYYMMDD}].{ext}                   (estático)
#   {base_id}_{year}[@{YYYYMMDD}].{ext}            (anual)
#   {base_id}_{year}-{part:02d}[@{YYYYMMDD}].{ext} (mensal/semestral)
_FILENAME_RE = re.compile(
    r"^(?P<base_id>.+?)"
    r"(?:_(?P<year>\d{4})(?:-(?P<part>(?:S[12]|\d{2})))?)?"
    r"(?:@(?P<mod>\d{8}))?"
    r"\.(?P<ext>[a-z0-9]+)$"
)

_DECOMPRESSIBLE = {".zip", ".7z"}


def parse_filename(path: Path) -> dict[str, Any]:
    """Extrai metadados de um arquivo no padrão de nome do storage ANP.

    Args:
        path (Path): O caminho do arquivo bruto.

    Returns:
        dict[str, Any]: Metadados com ``base_id``, ``year``, ``part``,
            ``partition`` (string de partição ou None), ``modification``
            (YYYYMMDD) e ``ext``.
    """
    m = _FILENAME_RE.match(path.name)
    if not m:
        return {
            "filepath": path,
            "filename": path.name,
            "base_id": path.stem,
            "year": None,
            "part": None,
            "partition": None,
            "modification": None,
            "ext": path.suffix.lstrip("."),
        }
    g = m.groupdict()
    year = int(g["year"]) if g["year"] else None
    part_raw = g.get("part")
    mod = int(g["mod"]) if g["mod"] else None

    part: int | None = None
    partition: str | None = None
    if part_raw:
        if part_raw.startswith("S") or part_raw.startswith("s"):
            sem = int(part_raw[1:])
            part = sem
            partition = f"{year}-S{sem}"
        else:
            part = int(part_raw)
            partition = f"{year}-{part:02d}"
    elif year is not None:
        partition = str(year)
    else:
        partition = None
    return {
        "filepath": path,
        "filename": path.name,
        "base_id": g["base_id"],
        "year": year,
        "part": part,
        "partition": partition,
        "modification": mod,
        "ext": g["ext"],
    }


def decompress(path: Path, output_dir: Path | None = None) -> Path:
    """Descompacta um arquivo ZIP/7z e retorna o primeiro arquivo de dados.

    A extração é delegada a ``quantilica.core.files.decompress_archive``
    (nativa para ZIP/TAR com proteção contra path traversal, fallback
    ``7z``). O contrato público do módulo é preservado: falhas de extração
    sobem como ``RuntimeError``.

    Args:
        path (Path): O caminho do arquivo compactado.
        output_dir (Path | None): Pasta de destino. Sem ela, a extração vai para
            uma pasta temporária que o chamador precisa remover (o core avisa
            com ``DeprecationWarning``); prefira :func:`extracted_data`.

    Returns:
        Path: O caminho do arquivo extraído (primeiro csv/xls/xlsx encontrado).

    Raises:
        RuntimeError: Se a extração falhar ou não produzir arquivos de dados.
    """
    logger.info("Descompactando %s", path)
    try:
        return decompress_archive(
            path, output_dir, target_extensions=(".csv", ".xls", ".xlsx")
        )
    except StorageError as exc:
        raise RuntimeError(f"falha ao descompactar {path}: {exc}") from exc


@contextmanager
def extracted_data(path: Path) -> Iterator[Path]:
    """Descompacta um ZIP/7z numa pasta que sempre é removida ao sair do ``with``.

    Faz o que :func:`decompress` faz, com a pasta de extração (a raiz inteira,
    subpastas incluídas) sob a guarda de
    :func:`quantilica.core.files.extracted_archive`: some em sucesso, em exceção
    e em interrupção. O caminho devolvido só vale dentro do bloco. Falhas de
    extração sobem como ``RuntimeError``, como em :func:`decompress`.

    Args:
        path (Path): O caminho do arquivo compactado.

    Yields:
        Path: O arquivo extraído (primeiro csv/xls/xlsx encontrado).

    Raises:
        RuntimeError: Se a extração falhar ou não produzir arquivos de dados.
    """
    logger.info("Descompactando %s", path)
    with ExitStack() as stack:
        try:
            inner = stack.enter_context(
                extracted_archive(path, target_extensions=(".csv", ".xls", ".xlsx"))
            )
        except StorageError as exc:
            raise RuntimeError(f"falha ao descompactar {path}: {exc}") from exc
        yield inner


# Membros de ZIP que o leitor abre. O JSON que a ANP publica ao lado de cada CSV
# (PMQC) é o mesmo dado em outro formato: fica de fora, o CSV é o que vale.
_MEMBER_SUFFIXES = (".csv", ".xls", ".xlsx")


def scratch_dir() -> str | None:
    """Pasta para temporários: o scratch do ``lake build`` ou o temp do sistema.

    Usa ``QUANTILICA_LAKE_SCRATCH`` quando definido e existente; nunca fica ao
    lado do bruto (um worker morto deixaria a pasta dentro da visão vigente).
    """
    scratch = os.environ.get("QUANTILICA_LAKE_SCRATCH") or None
    return scratch if scratch and os.path.isdir(scratch) else None


def _is_junk_member(name: str) -> bool:
    """Ruído de arquivo compactado: ``__MACOSX/``, locks do Office, ``Thumbs.db``."""
    parts = name.replace("\\", "/").split("/")
    base = parts[-1].lower()
    return (
        "__macosx" in (p.lower() for p in parts[:-1])
        or base.startswith(("~$", "."))
        or base == "thumbs.db"
        or base.startswith("md5_")
    )


def zip_data_members(path: Path) -> list[str]:
    """Membros de dados (csv/xls/xlsx) de um ZIP, em ordem de nome.

    Pastas, ruído (``Thumbs.db``, ``__MACOSX/``), PDF e JSON ficam de fora. Um
    ZIP que na verdade é uma planilha (``[Content_Types].xml``) não tem membros:
    é o próprio arquivo de dados.

    Args:
        path (Path): O arquivo ZIP.

    Returns:
        list[str]: Os nomes dos membros, como no ZIP.

    Raises:
        zipfile.BadZipFile: Se o arquivo não for um ZIP.
    """
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
    if "[Content_Types].xml" in names:
        return []
    return sorted(
        n
        for n in names
        if not n.endswith("/")
        and n.lower().endswith(_MEMBER_SUFFIXES)
        and not _is_junk_member(n)
    )


def extract_zip_member(path: Path, member: str, dest_dir: Path) -> Path:
    """Extrai um membro do ZIP para ``dest_dir`` com nome neutro e a mesma extensão.

    O nome neutro evita path traversal e colisão entre membros de pastas
    diferentes; a extensão fica porque o leitor escolhe o formato por ela.

    Args:
        path (Path): O arquivo ZIP.
        member (str): O nome do membro, como no ZIP.
        dest_dir (Path): Pasta de destino (existente).

    Returns:
        Path: O arquivo extraído.
    """
    target = Path(dest_dir) / f"membro{Path(member).suffix.lower()}"
    with zipfile.ZipFile(path) as archive, archive.open(member) as src:
        with open(target, "wb") as dst:
            shutil.copyfileobj(src, dst)
    return target
