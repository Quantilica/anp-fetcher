"""Catálogos que geram o período recente marcam ``pending_publication`` (sem rede)."""

from __future__ import annotations

import datetime as dt

from anp_fetcher import catalog_dados_abertos as cda

D = dt.date


def _pendentes(entries):
    return [e for e in entries if e.get("pending_publication")]


def test_royalties_vai_ate_o_ano_corrente_e_marca_os_depois_de_2025() -> None:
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
    # o confirmado não muda: 79 arquivos até 2025, sem marca
    assert len([e for e in entries if not e.get("pending_publication")]) == 79
    # as estáticas (participação especial) nunca são pendentes
    assert not any(
        e.get("pending_publication") for e in entries if e["id"].startswith("pe-")
    )


def test_royalties_em_2027_gera_2026_e_2027_pendentes() -> None:
    entries = cda._royalties_entries_list(D(2027, 3, 1))
    anos = sorted({e["year"] for e in _pendentes(entries)})
    assert anos == [2026, 2027]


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


def test_shpc_semestral_marca_so_o_que_vem_depois_de_2025_2() -> None:
    for fabrica in (cda._shpc_ca_entries_list, cda._shpc_glp_entries_list):
        entries = fabrica(D(2026, 11, 28))
        pendentes = _pendentes(entries)
        assert [(e["year"], e["semester"]) for e in pendentes] == [(2026, 2), (2026, 1)]
        confirmadas = [e for e in entries if not e.get("pending_publication")]
        assert len(confirmadas) == 44
        assert (confirmadas[0]["year"], confirmadas[0]["semester"]) == (2025, 2)


def test_shpc_semestral_em_marco_so_tem_o_primeiro_semestre_pendente() -> None:
    entries = cda._shpc_glp_entries_list(D(2026, 3, 1))
    assert [(e["year"], e["semester"]) for e in _pendentes(entries)] == [(2026, 1)]


def test_catalogo_do_modulo_traz_as_marcas() -> None:
    from anp_fetcher.catalog import GROUPS

    for group in ("royalties", "shpc-ca", "shpc-glp"):
        assert _pendentes(GROUPS[group]["entries"]), group
