"""Catálogos que geram o período recente marcam ``pending_publication`` (sem rede)."""

from __future__ import annotations

import datetime as dt

from anp_fetcher import catalog_dados_abertos as cda

D = dt.date


def _pendentes(entries):
    return [e for e in entries if e.get("pending_publication")]


def test_royalties_so_o_ano_corrente_e_pendente() -> None:
    entries = cda._royalties_entries_list(D(2026, 11, 28))
    anuais = [e for e in entries if e["year"] is not None]
    assert max(e["year"] for e in anuais) == 2026
    pendentes = _pendentes(entries)
    assert pendentes and all(e["year"] == 2026 for e in pendentes)
    # uma por tabela anual: união, estados, municípios, preço do gás e do petróleo
    assert sorted(e["base_id"] for e in pendentes) == [
        "preco-ref-gn",
        "preco-ref-petroleo",
        "royalties-estado",
        "royalties-municipio",
        "royalties-uniao",
    ]
    # até 2025 tudo confirmado: 79 arquivos, sem marca
    assert len([e for e in entries if not e.get("pending_publication")]) == 79
    # as estáticas (participação especial) nunca são pendentes
    assert not any(
        e.get("pending_publication") for e in entries if e["id"].startswith("pe-")
    )


def test_royalties_ano_anterior_segue_pendente_ate_o_corte_de_marco() -> None:
    # o anual do ano Y só sai depois do fim do ano: janeiro a março de 2027 ainda
    # esperam o de 2026
    for hoje in (D(2027, 1, 1), D(2027, 3, 31)):
        entries = cda._royalties_entries_list(hoje)
        assert sorted({e["year"] for e in _pendentes(entries)}) == [2026, 2027]
    assert cda._PG_PREVIOUS_YEAR_CUTOFF_MONTH == 3


def test_royalties_ano_encerrado_volta_a_ser_confirmado_a_partir_de_abril() -> None:
    entries = cda._royalties_entries_list(D(2027, 4, 1))
    assert sorted({e["year"] for e in _pendentes(entries)}) == [2027]
    por_id = {e["id"]: e for e in entries}
    assert "pending_publication" not in por_id["royalties-uniao-2026"]
    assert por_id["royalties-uniao-2027"]["pending_publication"] is True


def test_royalties_urls_de_2026_seguem_o_padrao_recente() -> None:
    por_id = {e["id"]: e["url"] for e in cda._royalties_entries_list(D(2026, 6, 1))}
    assert por_id["royalties-uniao-2026"].endswith(
        "royalties-uniao/royalties-uniao-2026.csv"
    )
    assert por_id["royalties-estado-2026"].endswith("royalties-estado-2026.csv")
    assert por_id["royalties-municipio-2026"].endswith("royalties-municipio-2026.csv")
    assert por_id["preco-ref-gn-2026"].endswith("preco-referencia-gn-2026.csv")
    assert por_id["preco-ref-petroleo-2026"].endswith(
        "preco-referencia-petroleo-2026.csv"
    )


def test_semestres_vao_ate_o_semestre_corrente() -> None:
    assert cda._semesters(D(2026, 11, 28))[:3] == [(2026, 2), (2026, 1), (2025, 2)]
    assert cda._semesters(D(2026, 3, 1))[:2] == [(2026, 1), (2025, 2)]
    assert cda._semesters(D(2026, 7, 1))[0] == (2026, 2)
    assert cda._semesters(D(2026, 11, 28))[-1] == (2004, 1)


def test_shpc_semestral_marca_so_o_semestre_corrente_e_o_anterior() -> None:
    for fabrica in (cda._shpc_ca_entries_list, cda._shpc_glp_entries_list):
        entries = fabrica(D(2026, 11, 28))
        pendentes = _pendentes(entries)
        assert [(e["year"], e["semester"]) for e in pendentes] == [(2026, 2), (2026, 1)]
        confirmadas = [e for e in entries if not e.get("pending_publication")]
        assert len(confirmadas) == 44
        assert (confirmadas[0]["year"], confirmadas[0]["semester"]) == (2025, 2)


def test_shpc_semestral_periodo_encerrado_volta_a_ser_confirmado() -> None:
    entries = cda._shpc_glp_entries_list(D(2027, 3, 1))  # corrente 2027-1
    assert [(e["year"], e["semester"]) for e in _pendentes(entries)] == [
        (2027, 1),
        (2026, 2),
    ]
    por_id = {e["id"]: e for e in entries}
    assert "pending_publication" not in por_id["shpc-glp-2026-01"]
    entries = cda._shpc_ca_entries_list(D(2027, 8, 1))  # corrente 2027-2
    assert [(e["year"], e["semester"]) for e in _pendentes(entries)] == [
        (2027, 2),
        (2027, 1),
    ]


def test_shpc_semestral_em_marco_marca_o_corrente_e_o_anterior() -> None:
    entries = cda._shpc_glp_entries_list(D(2026, 3, 1))
    assert [(e["year"], e["semester"]) for e in _pendentes(entries)] == [
        (2026, 1),
        (2025, 2),
    ]


def test_catalogo_do_modulo_traz_as_marcas() -> None:
    from anp_fetcher.catalog import GROUPS

    for group in ("royalties", "shpc-ca", "shpc-glp"):
        assert _pendentes(GROUPS[group]["entries"]), group


def test_ano_encerrado_em_404_entra_na_conta_de_grupo_morto() -> None:
    from anp_fetcher import alerts

    hoje = D(2027, 4, 1)
    entries = [dict(e) for e in cda._royalties_entries_list(hoje)]
    # todas as confirmadas (inclusive 2026, já encerrado) deram 404; a de 2027 é
    # pendente e o host nem a põe nos erros
    erros = [
        (e["id"], "HTTP 404 while fetching x")
        for e in entries
        if not e.get("pending_publication")
    ]
    assert any(eid.endswith("-2026") for eid, _ in erros)
    assert alerts.dead_groups_from_errors(entries, erros, hoje) == ["royalties"]
