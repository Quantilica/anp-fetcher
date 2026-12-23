"""Catálogos de período corrente seguem a data de hoje, sem ano nem mês fixos.

Cobre ``movimentacao-gn`` e ``producao-fdp-mar``: o ano novo aparece sem mexer no
código e o período ainda não publicado entra como ``pending_publication``. Sem rede.
"""

from __future__ import annotations

import datetime as dt

from anp_fetcher import catalog_dados_abertos as cda

D = dt.date

_MOV_GN = "arquivos-movimentacao-de-gas-natural-em-gasodutos-de-transporte"


def _periodos(entries):
    return [(e["year"], e["month"]) for e in entries]


def _pendentes(entries):
    return [(e["year"], e["month"]) for e in entries if e.get("pending_publication")]


# --- movimentacao-gn --------------------------------------------------------


def test_movimentacao_gn_cobre_ate_o_mes_corrente_menos_a_defasagem() -> None:
    entries = cda._mov_gn_entries_list(D(2026, 12, 23))
    periodos = _periodos(entries)
    assert periodos[0] == (2021, 1) and periodos[-1] == (2026, 11)
    assert len(entries) == 12 * 5 + 11
    assert len(set(periodos)) == len(periodos)
    assert _pendentes(entries) == [(2026, 11)]
    por_periodo = {(e["year"], e["month"]): e["url"] for e in entries}
    assert por_periodo[(2026, 7)].endswith(f"{_MOV_GN}/2026/gn_julho_2026.csv")
    assert por_periodo[(2026, 11)].endswith(f"{_MOV_GN}/2026/gn_novembro_2026.csv")


def test_movimentacao_gn_aparece_o_ano_novo_sem_mexer_no_codigo() -> None:
    entries = cda._mov_gn_entries_list(D(2027, 2, 10))
    assert _periodos(entries)[-2:] == [(2026, 12), (2027, 1)]
    assert _pendentes(entries) == [(2027, 1)]
    por_periodo = {(e["year"], e["month"]): e["url"] for e in entries}
    assert por_periodo[(2027, 1)].endswith(f"{_MOV_GN}/2027/gn_janeiro_2027.csv")
    # janeiro de 2027: o ano novo ainda não tem mês esperado; dezembro é o pendente
    entries = cda._mov_gn_entries_list(D(2027, 1, 5))
    assert _periodos(entries)[-1] == (2026, 12)
    assert _pendentes(entries) == [(2026, 12)]


def test_movimentacao_gn_em_agosto_de_2026_ainda_vai_ate_julho() -> None:
    entries = cda._mov_gn_entries_list(D(2026, 8, 29))
    assert _periodos(entries)[-1] == (2026, 7)


# --- producao-fdp-mar -------------------------------------------------------


def test_producao_fdp_mar_inclui_o_ano_corrente_como_pendente() -> None:
    entries = cda._fdp_mar_entries_list(D(2027, 2, 10))
    anuais = {e["year"]: e for e in entries if e["id"].count("-") == 3}
    assert max(anuais) == 2027
    assert anuais[2027]["url"].endswith("/pm/producao-mar-2027.csv")
    assert _pendentes(entries) == [(2027, None)]
    assert 2026 in anuais and not anuais[2026].get("pending_publication")


def test_producao_fdp_mar_em_dezembro_de_2026_vai_ate_2026() -> None:
    entries = cda._fdp_mar_entries_list(D(2026, 12, 23))
    anuais = [e["year"] for e in entries if e["id"].count("-") == 3]
    assert max(anuais) == 2026
    assert len(entries) == 18
