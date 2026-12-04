"""Reparo sem perda de linhas de CSV que não casam com a largura do cabeçalho.

Dois defeitos de exportação aparecem nos CSV da ANP e fazem o leitor estrito do
polars recusar o arquivo (``found more fields than defined in 'Schema'``):

* **Separador dentro de texto sem aspas.** O campo ``SOL-T-169, SOL-T-170 e
  SOL-T-192`` de um CSV separado por vírgula vira dois campos e a linha fica com
  uma coluna a mais.
* **Linha inteira entre aspas.** O registro todo vira um único campo, com as
  aspas internas dobradas; as demais colunas ficam vazias.

Cortar o excesso (``truncate_ragged_lines``) perde conteúdo. Aqui a linha é
refeita sem perda: os campos a mais são reunidos, com o separador original, numa
só coluna, e a linha entre aspas é separada nas colunas. O conteúdo nunca muda
(juntar as células com o separador devolve a linha de origem); só a coluna que
recebe o texto pode ser uma escolha.

Qual coluna recebe o texto? O perfil das linhas bem formadas do mesmo arquivo
diz que natureza de valor (vazio, número, data ou texto) cada coluna tem, e
uma posição só vale se todos os valores da linha cabem nas colunas onde cairiam.
Isso afasta o texto de colunas numéricas ou de data e mantém o resto da linha
alinhado. Sobrando mais de uma posição, vale a mais à esquerda e a linha é contada
como ambígua; acima de :data:`MAX_AMBIGUOUS_FRACTION` das linhas o palpite
sistemático não é confiável e o arquivo não é refeito.
"""

from __future__ import annotations

import csv
import io
import re
from collections.abc import Iterator
from dataclasses import dataclass, field
from pathlib import Path

#: Linhas bem formadas lidas para montar o perfil de cada coluna.
PROFILE_ROWS = 50_000
#: Perfil abaixo disso é pouca evidência: nenhuma linha é refeita.
MIN_PROFILE_ROWS = 5
#: Fração máxima de linhas de posição ambígua; acima disso o arquivo não é refeito.
MAX_AMBIGUOUS_FRACTION = 0.10

_NUMBER = re.compile(r"[-+]?\d+([.,]\d+)*%?")
_DATE = re.compile(r"\d{1,4}[-/.]\d{1,2}[-/.]\d{1,4}([ T].*)?")


def _kind(cell: str) -> str:
    """Natureza do valor: vazio, número, data ou texto."""
    cell = cell.strip()
    if not cell:
        return "blank"
    if _NUMBER.fullmatch(cell):
        return "number"
    if _DATE.fullmatch(cell):
        return "date"
    return "text"


@dataclass
class RepairStats:
    """Contagem do reparo de um arquivo."""

    merged: int = 0  #: linhas com campos a mais reunidos numa coluna
    ambiguous: int = 0  #: das ``merged``, as com mais de uma coluna possível
    unwrapped: int = 0  #: linhas inteiras entre aspas separadas em colunas
    trimmed: int = 0  #: linhas só com campos vazios a mais no fim (nada se perde)
    untouched: int = (
        0  #: linhas com campos a mais sem coluna possível (seguem como vêm)
    )
    rows: int = 0  #: registros de dados do arquivo
    lines: list[int] = field(
        default_factory=list
    )  #: refeitas (1 é a primeira de dados)

    @property
    def changed(self) -> bool:
        return bool(self.merged or self.unwrapped or self.trimmed)


def _records(fh: io.TextIOBase, separator: str) -> Iterator[tuple[list[str], str, int]]:
    """Registros do CSV com o texto bruto e o número de linhas físicas de cada um."""
    buf: list[str] = []

    def lines() -> Iterator[str]:
        for line in fh:
            buf.append(line)
            yield line

    for record in csv.reader(lines(), delimiter=separator):
        raw = "".join(buf)
        count = len(buf)
        buf.clear()
        yield record, raw, count


def _profile(
    path: Path, *, encoding: str, separator: str, skip_rows: int, has_header: bool
) -> tuple[int, list[set[str]], int]:
    """Largura do cabeçalho, naturezas de valor de cada coluna e linhas usadas."""
    with open(path, encoding=encoding, newline="") as fh:
        for _ in range(skip_rows):
            fh.readline()
        records = _records(fh, separator)
        first = next(records, None)
        if first is None:
            return 0, [], 0
        width = len(first[0])
        kinds: list[set[str]] = [set() for _ in range(width)]
        used = 0
        if not has_header:
            for column, cell in zip(kinds, first[0], strict=True):
                column.add(_kind(cell))
            used += 1
        for record, _raw, count in records:
            if used >= PROFILE_ROWS:
                break
            if len(record) == width and count == 1:
                for column, cell in zip(kinds, record, strict=True):
                    column.add(_kind(cell))
                used += 1
    return width, kinds, used


def _positions(record: list[str], width: int, kinds: list[set[str]]) -> list[int]:
    """Colunas que podem receber os campos a mais sem desalinhar o resto da linha.

    Reunir os campos ``pos..pos+extra`` numa célula só vale quando a coluna ``pos``
    aceita texto (a célula reunida contém o separador) e cada um dos outros valores
    cabe, pela natureza (vazio, número, data, texto), na coluna onde cairia.
    """
    extra = len(record) - width
    positions = []
    for pos in range(width):
        cells = record[:pos] + record[pos + extra + 1 :]
        columns = [*range(pos), *range(pos + 1, width)]
        # a célula reunida contém o separador, logo é texto
        if "text" not in kinds[pos]:
            continue
        if all(_kind(c) in kinds[i] for c, i in zip(cells, columns, strict=True)):
            positions.append(pos)
    return positions


def _repair(
    record: list[str],
    width: int,
    kinds: list[set[str]],
    separator: str,
    *,
    profiled: bool = True,
) -> tuple[list[str], str] | None:
    """Linha refeita e o que se fez (``trimmed``, ``unwrapped``, ``merged``...).

    ``None`` quando a linha não tem como ser refeita. Separar a linha inteira entre
    aspas e aparar campos vazios no fim não dependem do perfil das colunas; reunir
    campos a mais numa coluna sim, e só vale com ``profiled`` (evidência bastante).
    """
    if len(record) == 1 and width > 1 and separator in record[0]:
        try:
            inner = next(csv.reader([record[0]], delimiter=separator), [])
        except csv.Error:
            return None
        return (inner, "unwrapped") if len(inner) == width else None
    if len(record) <= width:
        return None
    trimmed = list(record)
    while len(trimmed) > width and not trimmed[-1].strip():
        trimmed.pop()
    if len(trimmed) == width:
        return trimmed, "trimmed"
    if not profiled:
        return None
    positions = _positions(trimmed, width, kinds)
    if not positions:
        return None
    pos = positions[0]
    end = pos + len(trimmed) - width + 1
    cells = trimmed[:pos] + [separator.join(trimmed[pos:end])] + trimmed[end:]
    return cells, "merged" if len(positions) == 1 else "ambiguous"


def repair_ragged_csv(
    src: Path,
    dest: Path,
    *,
    encoding: str,
    separator: str,
    skip_rows: int = 0,
    has_header: bool = True,
) -> RepairStats | None:
    """Regrava ``src`` em ``dest`` (UTF-8) com as linhas fora da largura refeitas.

    Linhas que já têm a largura do cabeçalho, as de mais de uma linha física e as
    que não têm como ser refeitas passam inalteradas.

    Returns:
        RepairStats | None: A contagem do reparo, ou ``None`` se o arquivo não pode
            ser refeito: não percorre como CSV (aspas que engolem o resto, campo
            gigante) ou tem palpites demais. Com menos de :data:`MIN_PROFILE_ROWS`
            linhas bem formadas só se separa a linha inteira entre aspas e se
            aparam campos vazios; reunir campos a mais exige o perfil.

    Raises:
        UnicodeDecodeError: Se ``encoding`` não decodifica o arquivo.
    """
    try:
        width, kinds, used = _profile(
            src,
            encoding=encoding,
            separator=separator,
            skip_rows=skip_rows,
            has_header=has_header,
        )
        if not width:
            return None
        profiled = used >= MIN_PROFILE_ROWS
        stats = RepairStats()
        with (
            open(src, encoding=encoding, newline="") as fh,
            open(dest, "w", encoding="utf-8", newline="") as out,
        ):
            for _ in range(skip_rows):
                out.write(fh.readline())
            for number, (record, raw, count) in enumerate(_records(fh, separator)):
                is_data = number > 0 or not has_header
                stats.rows += is_data
                fixed = None
                if is_data and count == 1 and len(record) != width:
                    fixed = _repair(record, width, kinds, separator, profiled=profiled)
                    if fixed is None and len(record) > width:
                        stats.untouched += 1
                if fixed is None:
                    out.write(raw)
                    continue
                cells, kind = fixed
                ending = raw[len(raw.rstrip("\r\n")) :]
                buf = io.StringIO()
                csv.writer(buf, delimiter=separator, lineterminator=ending).writerow(
                    cells
                )
                out.write(buf.getvalue())
                stats.lines.append(number)
                if kind == "ambiguous":
                    stats.ambiguous += 1
                    kind = "merged"
                setattr(stats, kind, getattr(stats, kind) + 1)
    except csv.Error:
        return None
    if stats.ambiguous > MAX_AMBIGUOUS_FRACTION * stats.rows:
        return None
    return stats
