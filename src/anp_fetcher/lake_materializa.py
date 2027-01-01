"""Leitura de um item roteado para o disco e o arquivo sem cabeçalho.

Parte de :mod:`anp_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import zipfile
from pathlib import Path
from typing import Any

from anp_fetcher.lake_comum import Routed, logger
from anp_fetcher.reader import (
    csv_lacks_header,
    decompress,
    extract_zip_member,
    headerless_columns,
    zip_data_members,
)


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
