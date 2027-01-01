"""Logger, notas de leitura e o que se decide olhando uma célula.

Parte de :mod:`anp_fetcher.reader`, que reexporta estes nomes.
"""

from __future__ import annotations

import logging
import re
import unicodedata
from collections.abc import Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any

logger = logging.getLogger("anp_fetcher.reader")
_NUMBER = re.compile(r"[-+]?\d+([.,]\d+)*(e[-+]?\d+)?%?", re.IGNORECASE)
_BLANK_NAME = re.compile(r"(_duplicated_\d+|__blank_\d+)?")


#: Marcadores de ausência que a leitura em curso deixa passar como texto (grupos com
#: colunas tipadas, ver :func:`_read_na_values`). Para a estrutura do arquivo
#: (cabeçalho, coluna sem nome, preâmbulo) valem como célula vazia, como valiam quando
#: o leitor os anulava.
_RELEASED: ContextVar[frozenset[str]] = ContextVar("anp_released", default=frozenset())


def _blank(value: Any) -> bool:
    """Célula sem conteúdo: nula, só espaços ou marcador de ausência liberado."""
    return value is None or str(value).strip() == "" or str(value) in _RELEASED.get()


def _blank_name(name: str) -> bool:
    """Nome de coluna sem conteúdo: vazio ou o ``_duplicated_N`` do polars.

    O polars dá ``_duplicated_N`` à segunda coluna de nome vazio (célula
    mesclada, delimitador sobrando); o nome em si continua vazio.
    """
    return _BLANK_NAME.fullmatch(name.strip()) is not None


def _unique(names: list[str]) -> list[str]:
    """Nomes sem repetição (a segunda ocorrência ganha ``_2``, a terceira ``_3``)."""
    seen: dict[str, int] = {}
    out = []
    for name in names:
        seen[name] = seen.get(name, 0) + 1
        out.append(name if seen[name] == 1 else f"{name}_{seen[name]}")
    return out


_DATE_LIKE = re.compile(r"\d{1,4}[/.-]\d{1,2}([/.-]\d{1,4})?([ T]\d.*)?")


def _cell(value: Any) -> str:
    """Texto da célula: espaços repetidos e quebras viram um espaço; vazio é ``""``."""
    if value is None or str(value) in _RELEASED.get():
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def _data_like(text: str) -> bool:
    """Número, data ou período (``2005/01``): valor de linha de dados, não de nome."""
    return bool(_NUMBER.fullmatch(text) or _DATE_LIKE.fullmatch(text))


def _levels_names(levels: list[list[str]]) -> list[str]:
    """Nome de cada coluna a partir dos níveis do cabeçalho (cima para baixo).

    Célula mesclada vira vazia à direita: o nível herda o texto da esquerda, mas só
    nas colunas que têm texto em algum nível abaixo (``Gás Natural (Mm³/dia)`` sobre
    ``Associado``, ``Não Associado`` e ``Gás Total``).
    """
    width = len(levels[0])
    filled: list[list[str]] = []
    for r, row in enumerate(levels):
        out, current = [], ""
        for j in range(width):
            deeper = any(levels[k][j] for k in range(r + 1, len(levels)))
            if row[j]:
                current = row[j]
                out.append(row[j])
            elif deeper:
                out.append(current)
            else:
                current = ""
                out.append("")
        filled.append(out)
    return [
        _join_levels([filled[r][j] for r in range(len(levels))]) for j in range(width)
    ]


def _join_levels(parts: list[str]) -> str:
    """Junta os níveis de um nome; o nível que repete o que já está no nome some.

    ``CÓDIGO IBGE`` com ``IBGE`` embaixo (célula mesclada em duas linhas) é só
    ``CÓDIGO IBGE``.
    """
    name = ""
    for part in parts:
        if part and not re.search(
            rf"(?<!\w){re.escape(part.casefold())}(?!\w)", name.casefold()
        ):
            name = f"{name} {part}".strip()
    return name


# célula que diz "sem valor" no lugar de um número
_NULL_TOKENS = frozenset(
    {"-", "--", "–", "—", "...", "…", "n/d", "(n/d)", "n/a", "nd", "n.d.", "(n.d.)"}
)


def _plain(text: str) -> str:
    """Texto sem acento, em minúsculas e com espaços normalizados."""
    folded = unicodedata.normalize("NFKD", text)
    stripped = "".join(c for c in folded if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", stripped).strip().casefold()


_TRAILING_UNIT = re.compile(r"\s*\(([^()]*)\)\s*$")

#: Avisos da leitura em curso (o ``lake build`` os leva para ``ConvertResult``).
_NOTES: ContextVar[list[str] | None] = ContextVar("anp_reader_notes", default=None)


@contextmanager
def collect_notes() -> Iterator[list[str]]:
    """Junta os avisos que a leitura emite (coluna descartada) numa lista."""
    notes: list[str] = []
    token = _NOTES.set(notes)
    try:
        yield notes
    finally:
        _NOTES.reset(token)


def _note(message: str, level: int = logging.WARNING) -> None:
    """Registra um aviso de leitura: no log e na lista de :func:`collect_notes`."""
    logger.log(level, "%s", message)
    notes = _NOTES.get()
    if notes is not None:
        notes.append(message)
