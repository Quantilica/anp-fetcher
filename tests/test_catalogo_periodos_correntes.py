"""Catálogos de período corrente seguem a data de hoje, sem ano nem mês fixos.

Cobre a fase de exploração (gerada por regra depois do último literal),
``movimentacao-gn`` e ``producao-fdp-mar``: o ano novo aparece sem mexer no código e o
período ainda não publicado entra como ``pending_publication``. Sem rede.
"""

from __future__ import annotations

import datetime as dt

from anp_fetcher import catalog_dados_abertos as cda
from anp_fetcher import catalog_fase_exploracao as cfe

D = dt.date

_MOV_GN = "arquivos-movimentacao-de-gas-natural-em-gasodutos-de-transporte"
_PAINEL = "painel-dinamico-da-fase-de-exploracao"
_PRORROGACAO = "prorrogacao-prazos-fase-exploracao"

# Nomes que a ANP publicou de agosto a novembro de 2026, lidos da página do tema.
_PAGINA_2026 = {
    "blocos-contrato": f"{_PAINEL}/bsc/2026/blocos-sob-contrato-{{m}}.csv",
    "declaracoes-comercialidade": (
        f"{_PAINEL}/dcfe/2026/declaracoes-comercialidade-fase-exploracao-{{m}}.csv"
    ),
    "pads-andamento": f"{_PAINEL}/pads-andamento/2026/pads-andamento-{{m}}.csv",
    "pads-concluidos": f"{_PAINEL}/pads-concluidos/2026/pads-concluidos-{{m}}.csv",
    "pocos-exploratorios": (
        f"{_PAINEL}/pocos-exploratorios/2026/pocos-exploratorios-{{m}}.csv"
    ),
    "processos-sancionadores": (
        "processos-sancionadores/2026/processos-sancionadores-{m}.csv"
    ),
    "prorrogacoes-708": f"{_PRORROGACAO}/ranp-708-2017/2026/ranp-708-2017-{{m}}.csv",
    "prorrogacoes-815": f"{_PRORROGACAO}/ranp-815-2020/2026/ranp-815-2020-{{m}}.csv",
    "prorrogacoes-878": f"{_PRORROGACAO}/ranp-878-2022/2026/ranp-878-2022-{{m}}.csv",
}
_ABREVIACAO = {8: "ago", 9: "set", 10: "out", 11: "nov", 12: "dez"}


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


# --- fase de exploração -----------------------------------------------------


def test_fase_exploracao_em_agosto_de_2026_so_tem_os_literais() -> None:
    grupos = cfe._build_groups(D(2026, 8, 29))
    assert sum(len(v) for v in grupos.values()) == len(cfe._URLS)
    assert not any(e.get("pending_publication") for v in grupos.values() for e in v)


def test_fase_exploracao_cobre_agosto_a_novembro_de_2026_pelos_nomes_da_pagina() -> (
    None
):
    grupos = cfe._build_groups(D(2026, 12, 23))
    assert set(grupos) == set(_PAGINA_2026)
    for grupo, entries in grupos.items():
        assert _periodos(entries)[-4:] == [(2026, m) for m in (8, 9, 10, 11)], grupo
        assert _pendentes(entries) == [(2026, 11)], grupo
        for e in entries[-4:]:
            m = e["month"]
            # o único mês fora da regra: agosto dos processos sancionadores
            sufixo = (
                "sep-ago"
                if (grupo, m)
                == (
                    "processos-sancionadores",
                    8,
                )
                else _ABREVIACAO[m]
            )
            esperado = _PAGINA_2026[grupo].format(m=sufixo)
            assert e["url"] == f"{cfe._BASE}/{esperado}", e["id"]
            assert e["id"] == f"{grupo}-2026-{m:02d}"


def test_fase_exploracao_literais_e_irregularidades_antigas_ficam_como_estavam() -> (
    None
):
    grupos = cfe._build_groups(D(2026, 12, 23))
    por_id = {e["id"]: e["url"] for v in grupos.values() for e in v}
    for (grupo, ano, mes), caminho in cfe._URLS.items():
        assert por_id[f"{grupo}-{ano}-{mes:02d}"] == f"{cfe._BASE}/{caminho}"
    # lacunas deliberadas continuam lacunas
    assert "pads-concluidos-2025-09" not in por_id
    assert "pocos-exploratorios-2023-02" not in por_id


def test_fase_exploracao_ano_novo_aparece_sem_mexer_no_codigo() -> None:
    grupos = cfe._build_groups(D(2027, 2, 10))
    for grupo, entries in grupos.items():
        assert _periodos(entries)[-2:] == [(2026, 12), (2027, 1)], grupo
        assert _pendentes(entries) == [(2027, 1)], grupo
    por_id = {e["id"]: e["url"] for e in grupos["blocos-contrato"]}
    assert por_id["blocos-contrato-2026-12"].endswith(
        "/bsc/2026/blocos-sob-contrato-dez.csv"
    )
    assert por_id["blocos-contrato-2027-01"].endswith(
        "/bsc/2027/blocos-sob-contrato-jan.csv"
    )
    # em janeiro de 2027 o ano novo ainda não tem mês esperado
    grupos = cfe._build_groups(D(2027, 1, 5))
    assert all(_periodos(v)[-1] == (2026, 12) for v in grupos.values())
