"""Períodos do nome do arquivo: partições, cadência e granularidade.

Parte de :mod:`anp_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import functools
import re
from collections import defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from anp_fetcher.catalog import GROUPS
from anp_fetcher.reader import parse_filename

_YM = re.compile(r"^(?P<ano>\d{4})-(?P<mes>\d{2})$")
_YS = re.compile(r"^(?P<ano>\d{4})-S(?P<semestre>[12])$")
_Y = re.compile(r"^(?P<ano>\d{4})$")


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


#: Duração do último nível de partição: desempata layouts de mesma profundidade
#: (``ano/mes`` é mais fino que ``ano/semestre``).
_PERIOD_RANK = {"mes": 0, "trimestre": 1, "semestre": 2, "ano": 3}


def finest_layout(layouts: Iterable[Sequence[str]]) -> list[str]:
    """O layout que fica com o nome do grupo: o mais fundo e, a igual profundidade,
    o de período mais curto (``mes`` < ``trimestre`` < ``semestre`` < ``ano``)."""

    def order(keys: Sequence[str]) -> tuple[int, int]:
        return -len(keys), _PERIOD_RANK.get(keys[-1], 0) if keys else 0

    return list(min(layouts, key=order, default=()))
