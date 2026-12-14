"""Ids que o conversor pode gravar: lista fixa, e erro para o que fica fora dela."""

from __future__ import annotations

import zipfile
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")

from anp_fetcher.lake import (  # noqa: E402
    _AMBIENTE_GROUPS,
    _ARF_TABLES,
    _COARSER_SUFFIX,
    _MDPG_TABLES,
    DATASET_ROUTES,
    GRUPOS_SO_ROTAS,
    NUNCA_GRAVADOS,
    SOURCE_ID,
    VARIANTES_DECLARADAS,
    catalog_layouts,
    converter,
    dataset_for_granularity,
    finest_layout,
    known_outputs,
    route_group,
)
from anp_fetcher.storage import _GROUP_DIRS  # noqa: E402

CABECALHO = "Ano;Mês;Agente Regulado;Quantidade\n"
LINHA = "2024;1;A;1,5\n"


def _zip(path: Path, members: dict[str, str | bytes]) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(path, "w") as zf:
        for name, content in members.items():
            zf.writestr(name, content)
    return path


def _possiveis() -> set[str]:
    """Os ids que o roteamento consegue produzir (catálogo e tabelas de ZIP)."""
    ids = set(converter.groups())
    for group in converter.groups():
        layouts = catalog_layouts(group)
        finest = finest_layout([list(k) for k in layouts])
        if group in DATASET_ROUTES:
            ids |= set(DATASET_ROUTES[group].values())
            continue
        ids |= {
            group + _COARSER_SUFFIX[layout]
            for layout in layouts
            if list(layout) != finest
        }
    ids |= {
        f"amostras-rochas-fluidos-{suffix}"
        for suffix in [*(s for _, s in _ARF_TABLES), "depositarias"]
    }
    ids |= {
        f"movimentacao-derivados-{tabela}"
        for tabelas in _MDPG_TABLES.values()
        for _, tabela in tabelas
        if "\\" not in tabela  # o anexo de lubrificante leva a letra do membro
    }
    ids |= {f"movimentacao-derivados-lubrificante-anexo-{c}" for c in "abcdefghij"}
    for group in _AMBIENTE_GROUPS:
        layouts = catalog_layouts(group)
        finest = finest_layout([list(k) for k in layouts])
        bases = {group}
        if ("ano",) in layouts and finest != ["ano"]:
            bases.add(group + _COARSER_SUFFIX[("ano",)])
        ids |= {f"{base}-presal" for base in bases}
    return ids


def test_a_lista_fixa_e_exatamente_o_que_o_roteamento_pode_gravar() -> None:
    assert known_outputs() == _possiveis()
    assert known_outputs() == set(converter.groups()) | VARIANTES_DECLARADAS
    assert not VARIANTES_DECLARADAS & set(converter.groups())
    assert len(VARIANTES_DECLARADAS) == 73  # 72 de 09/12 no lake + pmqc-anual


def test_datasets_sao_os_ids_que_o_conversor_grava() -> None:
    gravados = (set(converter.groups()) - GRUPOS_SO_ROTAS) | (
        VARIANTES_DECLARADAS - NUNCA_GRAVADOS
    )
    assert set(converter.datasets()) == gravados
    assert GRUPOS_SO_ROTAS == {"royalties"}
    assert NUNCA_GRAVADOS == {"pmqc-anual"}
    # 62 grupos com Parquet no id + 72 variantes; ``royalties`` e ``pmqc-anual`` não
    assert len(converter.datasets()) == 134
    assert len(converter.groups()) == 63


def test_todo_dataset_declarado_e_aceito_na_selecao(tmp_path: Path) -> None:
    """``convert(datasets=[id])`` não chama de desconhecido um id declarado, mesmo
    sem arquivo bruto que o renda no momento."""
    raw = tmp_path / "raw"
    raw.mkdir()
    for dataset in converter.datasets():
        res = converter.convert(raw, tmp_path / "lake", datasets=[dataset])
        assert res.errors == [], dataset
    res = converter.convert(raw, tmp_path / "lake", datasets=["nao-existe"])
    assert res.errors == ["dataset desconhecido: nao-existe"]


def test_anexos_de_lubrificante_sao_a_a_j_item_a_item() -> None:
    anexos = {i for i in VARIANTES_DECLARADAS if "lubrificante-anexo" in i}
    assert anexos == {
        f"movimentacao-derivados-lubrificante-anexo-{c}" for c in "abcdefghij"
    }


def test_nenhum_grupo_do_catalogo_perde_o_nome_para_um_layout_novo() -> None:
    for group in converter.groups():
        finest = finest_layout([list(k) for k in catalog_layouts(group)])
        assert dataset_for_granularity(group, finest, finest) == group


def test_variante_de_layout_conhecida_passa(tmp_path: Path) -> None:
    pasta = tmp_path / "raw" / _GROUP_DIRS["producao-terra"]
    pasta.mkdir(parents=True)
    (pasta / "producao-terra_2016@20261105.csv").write_text("A;B\n1;2\n")
    (pasta / "producao-terra_2020-S1@20261105.csv").write_text("A;B\n1;2\n")
    routed, _ = route_group("producao-terra", pasta)
    assert {r.dataset_id for r in routed} == {"producao-terra", "producao-terra-anual"}
    assert all(r.error is None for r in routed)


def test_layout_fora_da_lista_vira_erro_e_nao_grava_dataset(tmp_path: Path) -> None:
    # o catálogo de ``vdpb-abertos`` só prevê arquivo sem ano: um ``_2024`` levaria
    # a ``vdpb-abertos-anual``, que o conversor não declara
    pasta = tmp_path / "raw" / _GROUP_DIRS["vdpb-abertos"]
    pasta.mkdir(parents=True)
    (pasta / "vdpb-abertos_2024@20240601.csv").write_text(CABECALHO + LINHA)
    lake = tmp_path / "lake"
    res = converter.convert(tmp_path / "raw", lake)
    assert res.converted == 0
    assert len(res.errors) == 1
    assert "vdpb-abertos-anual" in res.errors[0]
    assert "não declara" in res.errors[0]
    assert not (lake / SOURCE_ID / "vdpb-abertos-anual").exists()
    # o inventário mantém o arquivo esperado, para a auditoria apontar a lacuna
    itens = {Path(i.path).name: i for i in converter.inventory(tmp_path / "raw")}
    assert itens["vdpb-abertos_2024@20240601.csv"].skip_reason is None


@pytest.mark.parametrize("letra", list("abcdefghij"))
def test_anexo_de_lubrificante_de_a_a_j_converte(tmp_path: Path, letra: str) -> None:
    outra = "B" if letra == "a" else "A"
    _zip(
        tmp_path
        / "raw"
        / _GROUP_DIRS["movimentacao-derivados"]
        / "mdpg-lubrificante@20261104.zip",
        {
            f"Lubrificante_Anexo_{letra.upper()}.csv": CABECALHO + LINHA,
            f"Lubrificante_Anexo_{outra}.csv": CABECALHO + LINHA,
        },
    )
    res = converter.convert(tmp_path / "raw", tmp_path / "lake")
    assert res.errors == []
    assert (
        tmp_path
        / "lake"
        / SOURCE_ID
        / f"movimentacao-derivados-lubrificante-anexo-{letra}"
    ).is_dir()


@pytest.mark.parametrize("letra", ["K", "L", "Z"])
def test_anexo_de_lubrificante_fora_de_a_a_j_vira_erro(
    tmp_path: Path, letra: str
) -> None:
    _zip(
        tmp_path
        / "raw"
        / _GROUP_DIRS["movimentacao-derivados"]
        / "mdpg-lubrificante@20261104.zip",
        {
            "Lubrificante_Anexo_A.csv": CABECALHO + LINHA,
            f"Lubrificante_Anexo_{letra}.csv": CABECALHO + LINHA,
        },
    )
    lake = tmp_path / "lake"
    res = converter.convert(tmp_path / "raw", lake)
    assert len(res.errors) == 1
    assert f"lubrificante-anexo-{letra.lower()}" in res.errors[0]
    assert "não declara" in res.errors[0]
    assert (lake / SOURCE_ID / "movimentacao-derivados-lubrificante-anexo-a").is_dir()
    assert not (
        lake / SOURCE_ID / f"movimentacao-derivados-lubrificante-anexo-{letra.lower()}"
    ).exists()


# --- unidades do build: uma tarefa por grupo -------------------------------------


def test_build_units_sao_os_grupos():
    assert converter.build_units() == converter.groups()
    assert len(converter.build_units()) == 63


def test_build_unit_of_leva_cada_dataset_declarado_ao_seu_grupo():
    unidades = set(converter.build_units())
    for dataset_id in converter.datasets():
        assert converter.build_unit_of(dataset_id) in unidades, dataset_id
    # grupos são a própria unidade; rotas e variantes vão para o grupo
    assert converter.build_unit_of("ppg") == "ppg"
    assert converter.build_unit_of("ppg-presal") == "ppg"
    assert converter.build_unit_of("ppg-historico") == "ppg"
    assert converter.build_unit_of("royalties_uniao") == "royalties"
    assert converter.build_unit_of("preco_referencia_gn") == "royalties"
    assert converter.build_unit_of("participacoes_especiais") == "royalties"
    assert (
        converter.build_unit_of("movimentacao-derivados-trr-vendas-trr-atual")
        == "movimentacao-derivados"
    )
    # o que o conversor não conhece volta como veio (o convert o recusa)
    assert converter.build_unit_of("nao-existe") == "nao-existe"


def test_um_grupo_so_de_rotas_e_unidade_mas_nao_dataset():
    # ``royalties`` não é dataset (só grava pelas rotas), mas é a unidade que as
    # grava e poda os órfãos delas.
    assert "royalties" not in converter.datasets()
    assert "royalties" in converter.build_units()
