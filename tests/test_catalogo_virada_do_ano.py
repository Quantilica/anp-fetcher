"""Catálogos sem ano final fixo: a virada para 2027 (e 2028) sem editar código.

Congela o relógio por argumento (``today``) e prova que o catálogo cobre o ano novo,
que o arquivo que a ANP ainda não publicou entra como ``pending_publication`` e que o
acumulado com o ano final no nome ganha como reserva os nomes mais novos. Sem rede.
"""

from __future__ import annotations

import ast
import copy
import datetime as dt
from pathlib import Path

import pytest

from anp_fetcher import catalog_dados_abertos as cda
from anp_fetcher import catalog_dados_estatisticos as cde
from anp_fetcher import catalog_fase_producao as cfp
from anp_fetcher import catalog_reservas as cr

D = dt.date


def _ids(entries):
    return [e["id"] for e in entries]


def _pendentes(entries):
    return [e["id"] for e in entries if e.get("pending_publication")]


# --- arquivos acumulados com o ano final no nome ------------------------------------


def _acumulados(grupo: str, hoje: dt.date):
    entradas = copy.deepcopy(cda.GROUPS_DA[grupo]["entries"])
    for entrada in entradas:
        entrada.pop("fallback_urls", None)
    return cda.add_range_fallbacks(entradas, hoje)


def _nomes(entrada):
    return [u.rsplit("/", 1)[1] for u in entrada.get("fallback_urls", [])]


def test_acumulado_ganha_o_nome_do_ano_novo_como_reserva() -> None:
    por_id = {e["id"]: e for e in _acumulados("vdpb-abertos", D(2027, 1, 15))}
    assert _nomes(por_id["vdpb-a-combustiveis-m3"]) == [
        "vendas-combustiveis-m3-1990-2027.csv",
        "vendas-combustiveis-m3-1990-2026.csv",
    ]
    # o nome confirmado continua sendo o principal e o id não muda
    assert por_id["vdpb-a-combustiveis-m3"]["url"].endswith(
        "vendas-combustiveis-m3-1990-2025.csv"
    )


def test_acumulado_de_2028_funciona_sem_editar_o_catalogo() -> None:
    por_id = {e["id"]: e for e in _acumulados("pp-abertos", D(2028, 2, 1))}
    assert _nomes(por_id["pp-a-processamento-m3"]) == [
        "processamento-petroleo-m3-1990-2028.csv",
        "processamento-petroleo-m3-1990-2027.csv",
        "processamento-petroleo-m3-1990-2026.csv",
    ]


def test_acumulado_aberto_em_2026_so_ganha_o_ano_seguinte() -> None:
    por_id = {e["id"]: e for e in _acumulados("pb-abertos", D(2027, 1, 15))}
    assert _nomes(por_id["pba-biodiesel-2024-2026"]) == [
        "producao-biodiesel-m3-2024-2027.csv"
    ]
    assert _nomes(por_id["pba-etanol"]) == [
        "producao-etanol-anidro-hidratado-m3-2012-2027.csv"
    ]


def test_acumulado_fechado_e_serie_historica_nao_ganham_reserva() -> None:
    biodiesel = {e["id"]: e for e in _acumulados("pb-abertos", D(2027, 1, 15))}
    # 2005-2023 tem sucessor (2024-2026): está fechado
    assert any(
        e["url"].endswith("m3-2005-2023.csv") and not e.get("fallback_urls")
        for e in biodiesel.values()
    )
    vdpb = _acumulados("vdpb-abertos", D(2027, 1, 15))
    historicos = [e for e in vdpb if e["url"].endswith("-1989.csv")]
    assert historicos
    assert not any(e.get("fallback_urls") for e in historicos)


def test_catalogo_real_ja_traz_as_reservas_do_ano_corrente() -> None:
    ano = dt.date.today().year
    por_id = {e["id"]: e for e in cda.GROUPS_DA["ie-abertos"]["entries"]}
    entrada = por_id["iea-petroleo"]
    assert entrada["url"].endswith("importacoes-exportacoes-petroleo-2000-2025.csv")
    if ano > 2025:
        assert _nomes(entrada)[0].endswith(f"petroleo-2000-{ano}.csv")


# --- producao-fdp-terra: trimestres por regra depois do literal de 2026 --------------


def test_fdp_terra_em_dezembro_de_2026_mantem_o_trimestre_1_e_acrescenta_2_e_3() -> (
    None
):
    entradas = cda._fdp_terra_entries_list(D(2026, 12, 23))
    ids = _ids(entradas)
    assert len(ids) == len(set(ids))
    assert [i for i in ids if "-2026-" in i] == [
        "producao-fdp-terra-2026-q3",
        "producao-fdp-terra-2026-q2",
        "producao-fdp-terra-2026-q1",
    ]
    q1 = next(e for e in entradas if e["id"] == "producao-fdp-terra-2026-q1")
    assert q1["url"].endswith("/2026/producao_por_poco_terra_2026_1_trim.csv")
    assert q1["month"] == 3
    # os dois trimestres mais novos podem não estar publicados; o 1º está confirmado
    assert _pendentes(entradas) == [
        "producao-fdp-terra-2026-q3",
        "producao-fdp-terra-2026-q2",
    ]


def test_fdp_terra_em_janeiro_de_2027_fecha_2026() -> None:
    entradas = cda._fdp_terra_entries_list(D(2027, 1, 15))
    assert [i for i in _ids(entradas) if "-2026-" in i] == [
        f"producao-fdp-terra-2026-q{q}" for q in (4, 3, 2, 1)
    ]
    assert not [i for i in _ids(entradas) if "-2027-" in i]
    assert _pendentes(entradas) == [
        "producao-fdp-terra-2026-q4",
        "producao-fdp-terra-2026-q3",
    ]


def test_fdp_terra_2027_e_2028_aparecem_sem_editar_o_codigo() -> None:
    abril = cda._fdp_terra_entries_list(D(2027, 4, 10))
    assert "producao-fdp-terra-2027-q1" in _ids(abril)
    por_id = {e["id"]: e for e in cda._fdp_terra_entries_list(D(2028, 7, 15))}
    assert por_id["producao-fdp-terra-2028-q2"]["url"].endswith(
        "/2028/producao_por_poco_terra_2028_2_trim.csv"
    )
    assert por_id["producao-fdp-terra-2028-q2"]["pending_publication"] is True
    assert not por_id["producao-fdp-terra-2027-q4"].get("pending_publication")
    # a história anterior fica como estava
    assert "producao-fdp-terra-2025-q4" in por_id
    assert "producao-fdp-terra-1941-1966" in por_id


# --- fase de produção (grupos antigos) -----------------------------------------------


def test_producao_mar_do_ano_novo_e_pendente() -> None:
    entradas = cfp._producao_mar_anuais(D(2027, 1, 15))
    assert "producao-mar-2027" in _ids(entradas)
    assert _pendentes(entradas) == ["producao-mar-2027"]
    assert _pendentes(cfp._producao_mar_anuais(D(2028, 1, 15))) == ["producao-mar-2028"]


def test_producao_terra_marca_os_dois_ultimos_trimestres_encerrados() -> None:
    entradas = cfp._terra_entries(D(2027, 1, 15))
    assert _pendentes(entradas) == ["producao-terra-2026-03", "producao-terra-2026-04"]
    entradas = cfp._terra_entries(D(2027, 7, 15))
    assert _pendentes(entradas) == ["producao-terra-2027-01", "producao-terra-2027-02"]


def test_sondas_do_ano_que_acabou_e_pendente_ate_o_corte() -> None:
    janeiro = cfp._sondas_lista(D(2027, 1, 15))
    assert [e["year"] for e in janeiro][-1] == 2026
    assert _pendentes(janeiro) == ["sondas-operacao-2026"]
    julho = cfp._sondas_lista(D(2027, 7, 1))
    assert _pendentes(julho) == []
    assert [e["year"] for e in cfp._sondas_lista(D(2028, 1, 15))][-1] == 2027
    # dezembro de 2026: o de 2025 já deveria estar publicado
    assert _pendentes(cfp._sondas_lista(D(2026, 12, 23))) == []


def test_intervencoes_do_novo_bienio_e_pendente() -> None:
    em_2026 = cfp._intervencoes_lista(D(2026, 12, 23))
    assert _ids(em_2026)[-1] == "intervencoes-pocos-2025-2026"
    assert _pendentes(em_2026) == []
    em_2027 = cfp._intervencoes_lista(D(2027, 1, 15))
    assert _ids(em_2027)[-1] == "intervencoes-pocos-2027-2028"
    assert _pendentes(em_2027) == ["intervencoes-pocos-2027-2028"]
    em_2029 = cfp._intervencoes_lista(D(2029, 1, 15))
    assert _ids(em_2029)[-1] == "intervencoes-pocos-2029-2030"
    assert _pendentes(em_2029) == ["intervencoes-pocos-2029-2030"]


def test_reservas_do_ano_anterior_e_pendente_ate_o_corte() -> None:
    janeiro = cr._reservas_entries_list(D(2027, 1, 15))
    assert "reservas-nacionais-2026" in _ids(janeiro)
    assert _pendentes(janeiro) == ["reservas-nacionais-2026"]
    assert _pendentes(cr._reservas_entries_list(D(2027, 9, 1))) == []
    assert _pendentes(cr._reservas_entries_list(D(2026, 12, 23))) == []
    assert "reservas-nacionais-2027" in _ids(cr._reservas_entries_list(D(2028, 1, 15)))


# --- amostras de rochas e fluidos ----------------------------------------------------


def test_depositarias_do_ano_corrente_e_pendente() -> None:
    em_2026 = cda._arf_depositarias_lista(D(2026, 12, 23))
    assert _ids(em_2026)[0] == "arf-depositarias-2026"
    em_2027 = cda._arf_depositarias_lista(D(2027, 1, 15))
    assert _ids(em_2027)[0] == "arf-depositarias-2027"
    assert _pendentes(em_2027) == ["arf-depositarias-2027"]
    assert _ids(cda._arf_depositarias_lista(D(2028, 1, 15)))[0] == (
        "arf-depositarias-2028"
    )


def test_consolidacao_do_ano_anterior_e_pendente_ate_o_corte() -> None:
    assert _ids(cda._arf_consolidacao_lista(D(2026, 12, 23)))[0] == (
        "arf-consolidacao-2025"
    )
    assert _pendentes(cda._arf_consolidacao_lista(D(2026, 12, 23))) == []
    janeiro = cda._arf_consolidacao_lista(D(2027, 1, 15))
    assert _ids(janeiro)[0] == "arf-consolidacao-2026"
    assert _pendentes(janeiro) == ["arf-consolidacao-2026"]
    assert _pendentes(cda._arf_consolidacao_lista(D(2027, 7, 1))) == []


# --- vendas municipais anuais (dados estatísticos) -----------------------------------

_MUNICIPAIS = (
    "vendas-municipais-asfalto",
    "vendas-municipais-etanol-hidratado",
    "vendas-municipais-gasolina-c",
    "vendas-municipais-gasolina-aviacao",
)


def _municipais(hoje: dt.date):
    entradas = cde._vdpb_entries_list(hoje)
    return [e for e in entradas if e["base_id"] in _MUNICIPAIS]


def _anos_municipais(hoje: dt.date, *, pendentes: bool | None = None) -> set[int]:
    return {
        e["year"]
        for e in _municipais(hoje)
        if pendentes is None or bool(e.get("pending_publication")) is pendentes
    }


def test_vendas_municipais_confirmadas_vao_ate_2024_e_nada_antes_e_pendente() -> None:
    # a página dos dados estatísticos (25/12/2026) lista 2000 a 2024 nos quatro produtos
    assert _anos_municipais(D(2026, 12, 25), pendentes=False) == set(range(2000, 2025))
    assert _anos_municipais(D(2025, 1, 15)) == set(range(2000, 2025))


def test_vendas_municipais_em_dezembro_de_2026_esperam_2025() -> None:
    assert _anos_municipais(D(2026, 12, 25), pendentes=True) == {2025}
    assert _anos_municipais(D(2026, 12, 25)) == set(range(2000, 2026))


def test_vendas_municipais_em_janeiro_de_2027_esperam_2025_e_2026() -> None:
    # o ano que acabou de fechar entra sem editar o catálogo e sem virar erro
    assert _anos_municipais(D(2027, 1, 15), pendentes=True) == {2025, 2026}
    assert _anos_municipais(D(2027, 1, 15), pendentes=False) == set(range(2000, 2025))
    por_id = {e["id"]: e for e in _municipais(D(2027, 1, 15))}
    nova = por_id["vendas-municipais-asfalto-2026"]
    assert nova["ext"] == "xlsx"
    assert nova["url"].endswith("/asfalto/asfalto-municipio-2026.xlsx")
    assert nova["pending_publication"] is True


def test_vendas_municipais_2025_nao_publicado_vira_erro_depois_de_dois_anos() -> None:
    # a folga de publicação é de dois anos: passada ela, o 404 do ano deixa de ser
    # "ainda não publicado" e acusa o catálogo defasado (ou a ANP parada)
    em_2028 = _municipais(D(2028, 1, 15))
    assert {e["year"] for e in em_2028 if e.get("pending_publication")} == {2026, 2027}
    assert 2025 in {e["year"] for e in em_2028}
    assert not [
        e for e in em_2028 if e["year"] == 2025 and e.get("pending_publication")
    ]


def test_vendas_municipais_mantem_ids_urls_e_extensoes_dos_anos_confirmados() -> None:
    por_id = {e["id"]: e for e in _municipais(D(2027, 1, 15))}
    assert por_id["vendas-municipais-etanol-hidratado-2000"]["ext"] == "xlsx"
    assert por_id["vendas-municipais-etanol-hidratado-2001"]["ext"] == "xls"
    assert por_id["vendas-municipais-gasolina-c-2010"]["ext"] == "xlsx"
    assert por_id["vendas-municipais-gasolina-c-2011"]["ext"] == "xls"
    assert por_id["vendas-municipais-gasolina-c-2017"]["ext"] == "xlsx"
    assert por_id["vendas-municipais-gasolina-aviacao-2024"]["url"].endswith(
        "/gasolina-de-aviacao/gasolina-aviacao-municipio-2024.xlsx"
    )


def test_vendas_municipais_do_catalogo_real_cobrem_o_ano_corrente() -> None:
    hoje = dt.date.today()
    anos = {
        e["year"]
        for e in cde.GROUPS_DE["vdpb"]["entries"]
        if e["base_id"] in _MUNICIPAIS
    }
    assert anos == set(range(2000, max(hoje.year, 2025)))


# --- fase de exploração: nomes de fevereiro a abril de 2026 -------------------------

_FASE_EXPLORACAO_NOMES_2026 = {
    "blocos-contrato-2026-04": "bsc/2026/blocos-sob-contrato-abr.csv",
    "declaracoes-comercialidade-2026-02": (
        "dcfe/2026/declaracoes-comercialidade-fase-exploracao-fev.csv"
    ),
    "declaracoes-comercialidade-2026-03": (
        "dcfe/2026/declaracoes-comercialidade-fase-exploracao-mar-csv"
    ),
    "declaracoes-comercialidade-2026-04": (
        "dcfe/2026/declaracoes-comercialidade-fase-exploracao-abr-.csv"
    ),
    "pads-concluidos-2026-02": "pads-concluidos/2026/pads-concluidos-fev.csv",
    "pads-concluidos-2026-03": "pads-concluidos/2026/pads-concluidos-mar.csv",
    "pads-concluidos-2026-04": "pads-concluidos/2026/pads-concluidos-abr.csv",
    "pocos-exploratorios-2026-02": (
        "pocos-exploratorios/2026/pocos-exploratorios-fev.csv"
    ),
    "pocos-exploratorios-2026-03": (
        "pocos-exploratorios/2026/pocos-exploratorios-mar.csv"
    ),
    "pocos-exploratorios-2026-04": (
        "pocos-exploratorios/2026/pocos-exploratorios-abr.csv"
    ),
}


def test_fase_exploracao_fevereiro_a_abril_de_2026_usam_os_nomes_da_pagina() -> None:
    """A ANP renomeou estes dez arquivos: os nomes antigos dão 404 (conferido na fonte
    em 25/12/2026) e os que a página lista hoje, 200."""
    from anp_fetcher import catalog_fase_exploracao as cfe

    por_id = {e["id"]: e for g in cfe._build_groups(D(2027, 1, 15)).values() for e in g}
    for id_, final in _FASE_EXPLORACAO_NOMES_2026.items():
        base, _, resto = por_id[id_]["url"].partition(
            "/painel-dinamico-da-fase-de-exploracao/"
        )
        assert resto == final, id_
    assert not [
        e["id"]
        for e in por_id.values()
        if e["year"] == 2026
        and e["url"].endswith("_2026.csv")
        and e["id"] in _FASE_EXPLORACAO_NOMES_2026
    ]


# --- guarda: nenhum literal de ano final nos módulos do catálogo --------------------

ANO_RECENTE = 2025
"""A partir deste ano um limite literal é um ano final fixo. Anos de início
(``range(2019, ...)``) e séries encerradas antes dele não disparam."""

_NOMES_DE_ANO_FINAL = ("ULTIMO", "LAST", "FIM", "END", "MAX")
# Fronteira de um regime de nomes que já terminou, não um limite que a fonte estende:
# o PMQC é ZIP anual até 2025 e mensal a partir de 2026.
_PERMITIDOS = {"_PMQC_LAST_ZIP_YEAR"}


def _literal(no: ast.expr) -> int | None:
    if isinstance(no, ast.Constant) and isinstance(no.value, int):
        return no.value
    if isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.USub):
        interno = _literal(no.operand)
        return None if interno is None else -interno
    if isinstance(no, ast.BinOp) and isinstance(no.op, ast.Add | ast.Sub):
        esq, dir_ = _literal(no.left), _literal(no.right)
        if esq is not None and dir_ is not None:
            return esq + dir_ if isinstance(no.op, ast.Add) else esq - dir_
    return None


def _ultimo_do_range(no: ast.Call) -> int | None:
    passo = _literal(no.args[2]) if len(no.args) > 2 else 1
    if passo is None:
        return None
    fim = _literal(no.args[0] if passo < 0 else no.args[1])
    if fim is None:
        return None
    return fim if passo < 0 else fim - 1


def _anos_finais_literais(arvore: ast.AST) -> list[tuple[int, int]]:
    """(linha, ano) de cada ``range`` com ano final literal e de cada ``ULTIMO_*``."""
    achados: list[tuple[int, int]] = []
    for no in ast.walk(arvore):
        if (
            isinstance(no, ast.Call)
            and isinstance(no.func, ast.Name)
            and no.func.id == "range"
            and len(no.args) >= 2
        ):
            ultimo = _ultimo_do_range(no)
            if ultimo is not None and ultimo >= ANO_RECENTE:
                achados.append((no.lineno, ultimo))
        elif isinstance(no, ast.Assign | ast.AnnAssign) and no.value is not None:
            valor = _literal(no.value)
            alvos = no.targets if isinstance(no, ast.Assign) else [no.target]
            for alvo in alvos:
                if (
                    isinstance(alvo, ast.Name)
                    and valor is not None
                    and valor >= ANO_RECENTE
                    and any(parte in alvo.id for parte in _NOMES_DE_ANO_FINAL)
                    and "MIN" not in alvo.id
                    and alvo.id not in _PERMITIDOS
                ):
                    achados.append((no.lineno, valor))
    return achados


def test_guarda_pega_ano_final_literal() -> None:
    ruim = ast.parse(
        "a = range(1995, 2026)\nULTIMO_ANO = 2025\nb = range(2026, 2015, -1)"
    )
    assert [ano for _, ano in _anos_finais_literais(ruim)] == [2025, 2025, 2026]
    bom = ast.parse(
        "a = range(1995, hoje.year + 1)\nb = range(2021, 2024)\n"
        "c = range(2019, max(2025, hoje.year) + 1)\n_MIN_LAST_YEAR = 2025\n"
        "d = range(max(2026, hoje.year), 2015, -1)"
    )
    assert _anos_finais_literais(bom) == []


@pytest.mark.parametrize(
    "arquivo",
    sorted(
        {
            *Path(cda.__file__).parent.glob("catalog*.py"),
            *Path(cda.__file__).parent.glob("_catalog*.py"),
        }
    ),
    ids=lambda p: p.name,
)
def test_nenhum_ano_final_literal_nos_catalogos(arquivo: Path) -> None:
    problemas = _anos_finais_literais(ast.parse(arquivo.read_text("utf-8")))
    assert problemas == [], (
        f"ano final literal em {arquivo.name} (linha, ano): derive do relógio ou da "
        f"página, como catalog_fase_exploracao e producao-fdp-mar: {problemas}"
    )
