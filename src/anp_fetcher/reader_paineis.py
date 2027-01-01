"""Planilhas com tabelas empilhadas, títulos e unidades.

Parte de :mod:`anp_fetcher.reader`, que reexporta estes nomes.
"""

from __future__ import annotations

import difflib
import re
from collections.abc import Callable
from typing import Any

import polars as pl

from anp_fetcher.reader_comum import (
    _NULL_TOKENS,
    _TRAILING_UNIT,
    _cell,
    _data_like,
    _levels_names,
    _plain,
    _unique,
)

_FILLER_ROW = re.compile(r"x{3,}", re.IGNORECASE)
# linha de nota/rodapé/filtro: nunca é o título de uma tabela
_NOT_A_TITLE = re.compile(
    r"^(selecione|fonte|notas?:|dados atualizados|voltar|periodicidade|\W*\d?\W*varia)",
    re.IGNORECASE,
)
_TITLE_MIN_CHARS = 25
# rótulos de uma linha de tabela de painel: os meses e os totais (sem acento)
_ROW_LABELS = frozenset(
    {
        "janeiro",
        "fevereiro",
        "marco",
        "abril",
        "maio",
        "junho",
        "julho",
        "agosto",
        "setembro",
        "outubro",
        "novembro",
        "dezembro",
        "total do ano",
        "media do ano",
    }
)


def _is_row_label(label: str) -> bool:
    """Rótulo de linha de tabela de painel: mês, ``Total do Ano`` ou ``Média do Ano``.

    Aceita a grafia errada da fonte (``Feveiro``) por semelhança com o rótulo.
    """
    plain = _plain(label)
    return plain in _ROW_LABELS or bool(
        difflib.get_close_matches(plain, _ROW_LABELS, n=1, cutoff=0.8)
    )


def _is_table_row(row: list[str]) -> bool:
    """Linha de dado de uma tabela de painel.

    É a de rótulo reconhecido (mês, ``Total do Ano``, ``Média do Ano``, mesmo com
    todos os anos em branco). Sem rótulo reconhecido, só se as demais células forem
    número ou marcador de "sem valor" (``-``, ``n/d``): filtro (``REFINARIA |
    (Tudo)``) e nota (``Fonte: ANP | x``) não entram. A faixa de ``xxxx`` com que a
    planilha separa as tabelas nunca é dado.
    """
    cells = [c for c in row if c]
    if not cells or all(_FILLER_ROW.fullmatch(c) for c in cells):
        return False
    if _is_row_label(cells[0]):
        return True
    rest = cells[1:]
    return bool(rest) and all(
        c.casefold() in _NULL_TOKENS or _number(c) is not None for c in rest
    )


def _block_end(rows: list[list[str]], start: int) -> int:
    """Primeira linha, a partir de ``start``, que já não é dado da tabela."""
    end = start
    while end < len(rows) and _is_table_row(rows[end]):
        end += 1
    return end


def _title_candidates(rows: list[list[str]], start: int, stop: int) -> list[str]:
    """Linhas de uma célula só, de texto longo, que não sejam nota nem filtro."""
    found = []
    for i in range(start, stop):
        cells = [c for c in rows[i] if c]
        if (
            len(cells) == 1
            and len(cells[0]) >= _TITLE_MIN_CHARS
            and not _NOT_A_TITLE.match(cells[0])
        ):
            found.append(cells[0])
    return found


def _block_title(rows: list[list[str]], start: int, header: int) -> str | None:
    """Título da tabela cujo cabeçalho está em ``header``.

    Depois do ``Voltar ao índice`` da tabela anterior o título é a primeira
    candidata (as notas ``ATENÇÃO`` vêm depois dele). Na primeira tabela, antes da
    qual há o índice e as notas da planilha, é a candidata que repete uma entrada
    do ``Índice:`` (o título é uma delas); sem repetição, a que vem logo antes do
    ``Selecione...``; sem isso, a última.
    """
    back = [
        i
        for i in range(start, header)
        if (cells := [c for c in rows[i] if c])
        and _plain(cells[0]).startswith("voltar")
    ]
    if back:
        titles = _title_candidates(rows, back[-1] + 1, header)
        return titles[0] if titles else None
    titles = _title_candidates(rows, start, header)
    seen: set[str] = set()
    for title in titles:
        key = _plain(_FOOTNOTE_ANYWHERE.sub("", title))
        if key in seen:
            return title
        seen.add(key)
    select = next(
        (
            i
            for i in range(start, header)
            if (cells := [c for c in rows[i] if c])
            and _plain(cells[0]).startswith("selecione")
        ),
        None,
    )
    if select is not None:
        before = _title_candidates(rows, start, select)
        if before:
            return before[-1]
    return titles[-1] if titles else None


_FOOTNOTE_MARK = re.compile(r"\s*[¹²³⁴⁵⁶⁷⁸⁹⁰]+$")
# marca de nota, menos o expoente de unidade (``m³``, ``10³ m³``)
_FOOTNOTE_ANYWHERE = re.compile(r"(?<![mM])(?<!10)[¹²³⁴⁵⁶⁷⁸⁹⁰]+")
_YEAR_PAIR = re.compile(r"\s*\d{4}\s*/\s*\d{4}")
_YEAR_RANGE = re.compile(r"\s*-\s*\d{4}\s*-\s*\d{4}")
_YEAR_COLUMN = re.compile(r"ANO (\d{4})$")


def _clean_title(title: str | None) -> str | None:
    """Título sem marcas de nota nem o período (``- 2000-2026``) de cada ano."""
    if title is None:
        return None
    title = _YEAR_RANGE.sub("", _FOOTNOTE_ANYWHERE.sub("", title))
    return re.sub(r"\s+", " ", title).strip()


def _table_names(rows: list[list[str]], header: int, width: int) -> list[str]:
    """Nomes das colunas de uma tabela de painel (``Mês``, ``ANO 2000``, ...).

    A linha de cima entra como primeiro nível quando tem texto de cabeçalho (``ANO``
    mesclado sobre os anos, ``VARIAÇÃO DO ACUMULADO``). A marca de nota (``¹``) e
    os anos da variação (``NO ANO 2026 / 2025 (%)``, que mudam por tabela e por
    ano) saem do nome; o primeiro nome (``MÊS``, ``Meses``) é sempre ``Mês``.
    """
    above = rows[header - 1] if header else [""] * width
    cells = [c for c in above if c]
    has_above = (
        0 < len(cells) <= 0.6 * width
        and not any(_data_like(c) for c in cells)
        and not all(_FILLER_ROW.fullmatch(c) for c in cells)
    )
    levels = [above, rows[header]] if has_above else [rows[header]]
    names = []
    for j, name in enumerate(_levels_names(levels)):
        name = _YEAR_PAIR.sub("", _FOOTNOTE_MARK.sub("", name)).strip()
        name = re.sub(r"\s+", " ", name)
        names.append("Mês" if j == 0 else name or f"__blank_{j}")
    return _unique(names)


def _number(text: str | None) -> float | None:
    """Número de uma célula de texto; ``None`` se vazia, sem valor ou não numérica."""
    if text is None or text.strip().casefold() in _NULL_TOKENS:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def _title_unit(title: str | None) -> str | None:
    """A unidade do título de uma tabela de painel: o parêntese final, ou ``None``.

    Marcas de nota depois do parêntese (``(m³)¹``) não contam.
    """
    if not title:
        return None
    match = _TRAILING_UNIT.search(_FOOTNOTE_MARK.sub("", title))
    return (match.group(1).strip() or None) if match else None


def _stacked_tables(
    df: pl.DataFrame,
    anchor: str,
    *,
    numbers: Callable[[], pl.DataFrame | None] | None = None,
    origin: str | None = None,
) -> pl.DataFrame | None:
    """Empilha as tabelas de uma planilha de painel da ANP; ``None`` se não há.

    Os painéis estatísticos (``ie``, ``pp``, ``pb``, ``ppg``, ``vdpb``) são uma
    planilha com várias tabelas uma sobre a outra: título, filtros, a faixa de
    ``xxxx``, o cabeçalho (``Mês`` e os anos, com ``ANO`` mesclado na linha de
    cima), os meses, ``Total do Ano`` e as notas. Cada tabela é achada pela linha
    cuja primeira célula casa ``anchor`` (às vezes na segunda coluna, como em
    ``vendas``) e entra com as suas linhas de dado e os seus próprios nomes: as
    tabelas começam em anos diferentes (``ANO 2012``) e as colunas se juntam pelo
    nome, em vez de pela posição.

    Colunas à frente do dado: ``planilha`` (``origin``: a planilha de onde veio, já
    que ``ie-b`` e ``ie-m3`` repetem as tabelas em US$), ``tabela`` (o título sem
    marcas de nota nem período), ``tabela_fonte`` (o título como vem) e ``unidade`` (o
    parêntese final do título, ``m³`` em ``... - Produção (m³)``; nulo sem ele).
    Colunas só com números viram ``Float64``; ``-``, ``...`` e ``n/d`` são nulos. Com
    ``numbers`` (a mesma planilha lida com tipos, alinhada célula a célula) os
    valores são os do arquivo, não o texto arredondado do leitor.
    """
    rows = [[_cell(v) for v in row] for row in df.rows()]
    pattern = re.compile(anchor, re.IGNORECASE)
    headers: list[tuple[int, int]] = []  # (linha, coluna da célula ``Mês``)
    for i, row in enumerate(rows):
        left = next((j for j, c in enumerate(row) if c), None)
        if (
            left is not None
            and pattern.search(row[left])
            and sum(1 for c in row if c) >= 2  # ``Mês`` e ao menos um ano
        ):
            headers.append((i, left))
    if not headers:
        return None
    exact = numbers() if numbers is not None else None
    typed = exact.rows() if exact is not None and exact.shape == df.shape else None
    order: list[str] = []
    records: list[dict[str, Any]] = []
    previous_end = 0
    for header, left in headers:
        table = [row[left:] for row in rows]
        names = _table_names(table, header, len(table[0]))
        end = _block_end(table, header + 1)
        source = _block_title(rows, previous_end, header)
        order.extend(n for n in names if n not in order)
        for i in range(header + 1, end):
            values: dict[str, Any] = {}
            for j, (name, cell) in enumerate(zip(names, table[i], strict=True)):
                value: Any = cell or None
                if j and value is not None:
                    exact = typed[i][left + j] if typed is not None else None
                    value = exact if isinstance(exact, float) else value
                values[name] = value
            records.append(
                {
                    "planilha": origin,
                    "tabela": _clean_title(source),
                    "tabela_fonte": source,
                    "unidade": _title_unit(source),
                    **values,
                }
            )
        previous_end = end
    if not records:
        return None
    years = sorted((n for n in order if _YEAR_COLUMN.fullmatch(n)), key=lambda n: n[4:])
    columns = ["Mês", *years, *(n for n in order[1:] if n not in years)]
    frame: dict[str, pl.Series] = {
        name: pl.Series(name, [r[name] for r in records], pl.String)
        for name in ("planilha", "tabela", "tabela_fonte", "unidade")
    }
    for name in columns:
        column_values = [r.get(name) for r in records]
        if name == "Mês":
            frame[name] = pl.Series(name, column_values, pl.String)
            continue
        parsed = [v if isinstance(v, float) else _number(v) for v in column_values]
        blank = [
            v is None or str(v).strip().casefold() in _NULL_TOKENS
            for v in column_values
        ]
        if all(p is not None or b for p, b in zip(parsed, blank, strict=True)):
            frame[name] = pl.Series(name, parsed, pl.Float64)
        else:
            frame[name] = pl.Series(
                name,
                [
                    None if b else str(v)
                    for v, b in zip(column_values, blank, strict=True)
                ],
            )
    return pl.DataFrame(frame)
