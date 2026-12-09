"""O período do nome do bruto: semestre legado, trimestre, mês inválido.

Os nomes vêm do bruto real. Até novembro de 2026 o semestre era gravado como
``-01``/``-02`` (igual a um mês) e esses arquivos continuam ao lado dos ``-S1``/``-S2``
de hoje, com o mesmo conteúdo. O lake deve ter um só layout por dataset e cada
período uma só vez.
"""

from __future__ import annotations

import itertools
import re
from collections import defaultdict
from pathlib import Path

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")
import polars as pl  # noqa: E402
from quantilica.analytics.lake import check_dataset, scan_dataset  # noqa: E402

from anp_fetcher.catalog import GROUPS  # noqa: E402
from anp_fetcher.lake import (  # noqa: E402
    SOURCE_ID,
    DatasetNaoDeclaradoError,
    converter,
    dataset_for_granularity,
    finest_layout,
    resolve_partitions,
    route_group,
)
from anp_fetcher.reader import parse_filename  # noqa: E402
from anp_fetcher.storage import _GROUP_DIRS, DataRepository  # noqa: E402

CSV = "Regiao;Estado;Municipio;Produto;Valor de Venda\nSE;SP;SAO PAULO;GLP;105,50\n"


def _touch(directory: Path, *names: str, content: str = CSV) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    for name in names:
        (directory / name).write_text(content, encoding="utf-8")
    return directory


def _route(group: str, directory: Path) -> dict[str, tuple[str, list[str], dict]]:
    routed, _ = route_group(group, directory)
    return {
        r.path.name: (r.dataset_id, r.partition_keys, r.partition_values)
        for r in routed
    }


FDP = "producao-fdp-terra"
PT = "producao-terra"
S1, S2 = "ano=2004/semestre=S1", "ano=2004/semestre=S2"


@pytest.mark.parametrize(
    ("group", "name", "partition"),
    [
        # semestre legado (-01/-02) e o de hoje (-S1/-S2): a mesma partição
        ("shpc-glp", "shpc-glp_2004-01.csv", S1),
        ("shpc-glp", "shpc-glp_2004-02.csv", S2),
        ("shpc-glp", "shpc-glp_2004-S1@20261202.csv", S1),
        ("shpc-ca", "shpc-ca_2025-01.zip", "ano=2025/semestre=S1"),
        ("shpc-ca", "shpc-ca_2026-S1@20261203.zip", "ano=2026/semestre=S1"),
        (PT, "producao-terra-s2_2015-02.csv", "ano=2015/semestre=S2"),
        (PT, "producao-terra-s1_2015-S1@20261202.csv", "ano=2015/semestre=S1"),
        # trimestre no base_id, ano, faixa de anos
        (PT, "producao-terra-01_2016.csv", "ano=2016"),
        (PT, "producao-terra_1983.csv", "ano=1983"),
        (PT, "producao-terra-1941-1966.csv", ""),
        # fdp-terra: semestre legado e de hoje, "mês" do trimestre, ano
        (FDP, "producao-fdp-terra_1989-01.csv", "ano=1989/semestre=S1"),
        (FDP, "producao-fdp-terra_1989-02.csv", "ano=1989/semestre=S2"),
        (FDP, "producao-fdp-terra_2015-S2@20261202.csv", "ano=2015/semestre=S2"),
        (FDP, "producao-fdp-terra_2016-03@20261202.csv", "ano=2016/mes=03"),
        (FDP, "producao-fdp-terra_2019-12.csv", "ano=2019/mes=12"),
        (FDP, "producao-fdp-terra_1988@20261202.csv", "ano=1988"),
        # faixa de anos com o último ano no nome: não é o ano, vai sem partição
        (FDP, "producao-fdp-terra_1966@20261202.csv", ""),
        (FDP, "producao-fdp-terra_1974@20261202.csv", ""),
        ("producao-fdp-mar", "producao-fdp-mar_1979@20261202.csv", ""),
        ("producao-fdp-mar", "producao-fdp-mar_2019@20261202.csv", "ano=2019"),
        # séries mensais de verdade: -01 e -02 seguem sendo janeiro e fevereiro
        ("shpc-glp-mensal", "shpc-glp-mensal_2026-01@20260301.csv", "ano=2026/mes=01"),
        ("shpc-glp-mensal", "shpc-glp-mensal_2026-02@20260301.csv", "ano=2026/mes=02"),
        ("blocos-contrato", "blocos-contrato_2025-02@20260301.csv", "ano=2025/mes=02"),
    ],
)
def test_nomes_reais_do_bruto(
    tmp_path: Path, group: str, name: str, partition: str
) -> None:
    directory = _touch(tmp_path / _GROUP_DIRS[group], name)
    _, keys, values = _route(group, directory)[name]
    assert "/".join(f"{k}={values[k]}" for k in keys) == partition


def test_datasets_de_um_grupo_que_publica_em_varias_cadencias(
    tmp_path: Path,
) -> None:
    """Cada cadência no seu dataset: o mais fino leva o nome do grupo."""
    names = {
        "producao-fdp-terra_2016-03@20261202.csv": FDP,
        "producao-fdp-terra_2019-12.csv": FDP,
        "producao-fdp-terra_1989-01.csv": f"{FDP}-semestral",
        "producao-fdp-terra_1989-S1@20261202.csv": f"{FDP}-semestral",
        "producao-fdp-terra_1988@20261202.csv": f"{FDP}-anual",
        "producao-fdp-terra_1966@20261202.csv": f"{FDP}-historico",
        "producao-fdp-terra_1982@20261202.csv": f"{FDP}-historico",
    }
    directory = _touch(tmp_path / _GROUP_DIRS[FDP], *names)
    routed = _route(FDP, directory)
    # o legado 1989-01 cede ao 1989-S1 (mesmo conteúdo): só um dos dois é roteado
    assert {n: ds for n, (ds, _, _) in routed.items()} == {
        n: ds for n, ds in names.items() if n != "producao-fdp-terra_1989-01.csv"
    }
    routed = _route(
        PT,
        _touch(
            tmp_path / _GROUP_DIRS[PT],
            *[
                "producao-terra-s1_2000-01.csv",
                "producao-terra-01_2016.csv",
                "producao-terra-1941-1966.csv",
            ],
        ),
    )
    assert {n: ds for n, (ds, _, _) in routed.items()} == {
        "producao-terra-s1_2000-01.csv": PT,
        "producao-terra-01_2016.csv": f"{PT}-anual",
        "producao-terra-1941-1966.csv": f"{PT}-historico",
    }


def test_semestre_legado_e_o_de_hoje_viram_uma_partição(tmp_path: Path) -> None:
    """O 1º semestre de 2004 sob os dois nomes entra no lake uma vez só."""
    directory = _touch(
        tmp_path / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-01.csv",
        "shpc-glp_2004-S1@20261202.csv",
        "shpc-glp_2004-02.csv",
        "shpc-glp_2004-S2@20261202.csv",
        "shpc-glp_2026-S1@20261129.csv",
    )
    routed, ignored = route_group("shpc-glp", directory)
    assert sorted(r.path.name for r in routed) == [
        "shpc-glp_2004-S1@20261202.csv",
        "shpc-glp_2004-S2@20261202.csv",
        "shpc-glp_2026-S1@20261129.csv",
    ]
    assert {r.dataset_id for r in routed} == {"shpc-glp"}
    assert {tuple(r.partition_keys) for r in routed} == {("ano", "semestre")}
    assert sorted((p.name, why) for p, why in ignored) == [
        ("shpc-glp_2004-01.csv", "superado"),
        ("shpc-glp_2004-02.csv", "superado"),
    ]


def test_sem_o_nome_de_hoje_o_legado_vale(tmp_path: Path) -> None:
    """Semestre que só existe sob o nome antigo não some: é o semestre, não o mês."""
    directory = _touch(tmp_path / _GROUP_DIRS["shpc-glp"], "shpc-glp_2004-01.csv")
    routed, ignored = route_group("shpc-glp", directory)
    assert [(r.dataset_id, r.partition_values) for r in routed] == [
        ("shpc-glp", {"ano": "2004", "semestre": "S1"})
    ]
    assert ignored == []


def test_versao_mais_nova_vence_sob_qualquer_nome(tmp_path: Path) -> None:
    """Empate de nome não decide: a versão mais recente do conteúdo é a que fica."""
    directory = _touch(
        tmp_path / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-01@20261205.csv",  # legado, mas mais novo
        "shpc-glp_2004-S1@20261202.csv",
    )
    routed, ignored = route_group("shpc-glp", directory)
    assert [r.path.name for r in routed] == ["shpc-glp_2004-01@20261205.csv"]
    assert [(p.name, why) for p, why in ignored] == [
        ("shpc-glp_2004-S1@20261202.csv", "superado")
    ]
    # o vencedor tem nome legado, mas o Parquet leva a chave canônica: se na rodada
    # seguinte vencer o outro, ele sobrescreve este, não fica ao lado
    result = converter.convert(tmp_path, tmp_path / "lake", datasets=["shpc-glp"])
    assert not result.errors, result.errors
    assert _parquets(tmp_path / "lake") == [
        "shpc-glp/ano=2004/semestre=S1/shpc-glp_2004-S1.parquet"
    ]


def test_semestre_legado_preferencia_do_nome_de_hoje_no_empate(
    tmp_path: Path,
) -> None:
    directory = _touch(
        tmp_path / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-01@20261202.csv",
        "shpc-glp_2004-S1@20261202.csv",
    )
    routed, _ = route_group("shpc-glp", directory)
    assert [r.path.name for r in routed] == ["shpc-glp_2004-S1@20261202.csv"]


def test_mensal_de_verdade_nao_vira_semestre(tmp_path: Path) -> None:
    """``-01`` e ``-S1`` na série mensal seguem sendo coisas diferentes."""
    directory = _touch(
        tmp_path / _GROUP_DIRS["shpc-glp-mensal"],
        "shpc-glp-mensal_2026-01@20260301.csv",
        "shpc-glp-mensal_2026-02@20260301.csv",
    )
    routed, ignored = route_group("shpc-glp-mensal", directory)
    assert len(routed) == 2 and ignored == []
    assert {tuple(r.partition_keys) for r in routed} == {("ano", "mes")}


@pytest.mark.parametrize(
    ("group", "name"),
    [
        ("shpc-glp-mensal", "shpc-glp-mensal_2026-13@20261201.csv"),
        ("shpc-glp-mensal", "shpc-glp-mensal_2026-00@20261201.csv"),
        ("shpc-glp", "shpc-glp_2004-05.csv"),  # semestre 5
        ("producao-fdp-terra", "producao-fdp-terra_2016-00.csv"),
    ],
)
def test_periodo_que_nao_existe_e_erro_e_nao_partição(
    tmp_path: Path, group: str, name: str
) -> None:
    directory = _touch(tmp_path / "raw" / _GROUP_DIRS[group], name)
    with pytest.raises(ValueError, match="só"):
        resolve_partitions(parse_filename(directory / name), group)
    routed, _ = route_group(group, directory)
    assert [(r.path.name, bool(r.error)) for r in routed] == [(name, True)]

    result = converter.convert(tmp_path / "raw", tmp_path / "lake", datasets=[group])
    assert result.converted == 0
    assert len(result.errors) == 1 and name in result.errors[0]
    assert not (tmp_path / "lake" / SOURCE_ID).exists() or not list(
        (tmp_path / "lake" / SOURCE_ID).rglob("*.parquet")
    )


def test_periodo_invalido_nao_derruba_os_outros_arquivos(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    _touch(
        raw / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-S1@20261202.csv",
        "shpc-glp_2004-07.csv",
    )
    result = converter.convert(raw, tmp_path / "lake", datasets=["shpc-glp"])
    assert result.converted == 1
    assert len(result.errors) == 1 and "shpc-glp_2004-07.csv" in result.errors[0]
    # o inventário segue esperando um Parquet do arquivo com erro: a auditoria o aponta
    items = {Path(i.path).name: i for i in converter.inventory(raw)}
    assert items["shpc-glp_2004-07.csv"].skip_reason is None
    assert items["shpc-glp_2004-07.csv"].dataset == "shpc-glp"


def test_lake_semestral_sem_duplicar_linhas(tmp_path: Path) -> None:
    """Ponta a ponta: legado + atual rendem 1 linha por semestre, em um só layout."""
    raw = tmp_path / "raw"
    directory = raw / _GROUP_DIRS["shpc-ca"]
    _touch(directory, "shpc-ca_2024-01.csv", "shpc-ca_2024-S1@20261202.csv")
    _touch(directory, "shpc-ca_2024-02.csv", "shpc-ca_2024-S2@20261202.csv")
    lake = tmp_path / "lake"
    result = converter.convert(raw, lake, datasets=["shpc-ca"])
    assert not result.errors, result.errors
    assert result.converted == 2

    parquets = sorted(
        p.relative_to(lake / SOURCE_ID).as_posix()
        for p in (lake / SOURCE_ID).rglob("*.parquet")
    )
    assert parquets == [
        "shpc-ca/ano=2024/semestre=S1/shpc-ca_2024-S1.parquet",
        "shpc-ca/ano=2024/semestre=S2/shpc-ca_2024-S2.parquet",
    ]
    assert check_dataset(lake / SOURCE_ID / "shpc-ca") == []
    frame = scan_dataset(lake / SOURCE_ID / "shpc-ca").collect()
    assert frame.height == 2
    assert sorted(frame["semestre"].to_list()) == ["S1", "S2"]

    # segunda rodada: nada a fazer, e o legado continua fora
    again = converter.convert(raw, lake, datasets=["shpc-ca"])
    assert again.converted == 0 and again.skipped == 2 and not again.errors


def test_fdp_terra_um_layout_por_dataset(tmp_path: Path) -> None:
    raw = tmp_path / "raw"
    _touch(
        raw / _GROUP_DIRS["producao-fdp-terra"],
        "producao-fdp-terra_1989-01.csv",
        "producao-fdp-terra_1989-S1@20261202.csv",
        "producao-fdp-terra_2016-03@20261202.csv",
        "producao-fdp-terra_2016-06@20261202.csv",
        "producao-fdp-terra_1988@20261202.csv",
        "producao-fdp-terra_1966@20261202.csv",
    )
    result = converter.convert(raw, tmp_path / "lake", datasets=["producao-fdp-terra"])
    assert not result.errors, result.errors
    assert result.converted == 5
    layouts: dict[str, set[str]] = defaultdict(set)
    for path in (tmp_path / "lake" / SOURCE_ID).rglob("*.parquet"):
        rel = path.relative_to(tmp_path / "lake" / SOURCE_ID).parts
        layouts[rel[0]].add("/".join(p.split("=")[0] for p in rel[1:-1]))
    assert dict(layouts) == {
        "producao-fdp-terra": {"ano/mes"},
        "producao-fdp-terra-semestral": {"ano/semestre"},
        "producao-fdp-terra-anual": {"ano"},
        "producao-fdp-terra-historico": {""},
    }
    for dataset in layouts:
        assert check_dataset(tmp_path / "lake" / SOURCE_ID / dataset) == []


def test_faixa_de_anos_vai_sem_particao_e_mantem_a_coluna_ano(tmp_path: Path) -> None:
    """``producao-fdp-terra_1974`` é 1970-1974: sem ``ano=1974`` em linha de 1971."""
    raw = tmp_path / "raw"
    content = "Ano,Mês/Ano,Campo\n1971,03/1971,X\n1974,12/1974,Y\n"
    _touch(
        raw / _GROUP_DIRS[FDP], "producao-fdp-terra_1974@20261202.csv", content=content
    )
    _touch(raw / _GROUP_DIRS[FDP], "producao-fdp-terra_1988@20261202.csv")
    result = converter.convert(raw, tmp_path / "lake", datasets=[FDP])
    assert not result.errors, result.errors
    parquets = [
        p.relative_to(tmp_path / "lake" / SOURCE_ID).as_posix()
        for p in (tmp_path / "lake" / SOURCE_ID).rglob("*.parquet")
    ]
    assert f"{FDP}-historico/producao-fdp-terra_1974.parquet" in parquets
    frame = pl.read_parquet(
        tmp_path
        / "lake"
        / SOURCE_ID
        / f"{FDP}-historico/producao-fdp-terra_1974.parquet"
    )
    assert frame["Ano"].to_list() == ["1971", "1974"]
    assert "ano" not in frame.columns


def test_catalogo_faixa_de_anos_nunca_particiona_por_ano(tmp_path: Path) -> None:
    """Em todo grupo, o arquivo cujo ``id`` é uma faixa (``-AAAA-AAAA``) sai sem ano."""
    faixas = 0
    for group, info in GROUPS.items():
        if group not in _GROUP_DIRS:
            continue
        ranges = [
            e
            for e in info["entries"]
            if re.search(r"-(\d{4})-(\d{4})$", e["id"]) and e["year"] is not None
        ]
        if not ranges:
            continue
        directory = tmp_path / _GROUP_DIRS[group]
        for entry in ranges:
            _touch(directory, _entry_names(entry, legacy=False))
        routed, _ = route_group(group, directory)
        assert len(routed) == len(ranges), group
        for r in routed:
            assert r.partition_keys == [], (group, r.path.name)
            assert r.dataset_id.endswith("-historico") or not any(
                x.partition_keys for x in routed
            ), (group, r.path.name, r.dataset_id)
        faixas += len(routed)
    assert faixas >= 16  # fdp-terra (6) e fdp-mar (10), hoje


def test_finest_layout_e_sufixos() -> None:
    mes, sem, ano = ["ano", "mes"], ["ano", "semestre"], ["ano"]
    assert finest_layout([ano, sem, mes, []]) == mes
    assert finest_layout([ano, sem, []]) == sem
    assert finest_layout([["ano", "trimestre"], sem]) == ["ano", "trimestre"]
    assert finest_layout([]) == []
    assert dataset_for_granularity("g", sem, mes) == "g-semestral"
    assert dataset_for_granularity("g", mes, mes) == "g"
    assert dataset_for_granularity("g", ["ano", "trimestre"], mes) == "g-trimestral"
    # layout que a tabela não conhece: erro, nunca o dataset do grupo nem um id novo
    with pytest.raises(DatasetNaoDeclaradoError, match="não tem dataset declarado"):
        dataset_for_granularity("g", ["ano", "uf"], mes)
    # forma antiga (profundidade): inalterada
    assert dataset_for_granularity("g", ano, 2) == "g-anual"
    assert dataset_for_granularity("g", mes, 2) == "g"


def _entry_names(entry, *, legacy: bool) -> str:
    """Nome de um arquivo bruto de ``entry``: o de hoje ou o semestral legado."""
    path = DataRepository(Path("raw")).path_for_entry(
        entry, last_modified=__import__("datetime").date(2026, 12, 2)
    )
    name = path.name
    if legacy and entry["semester"]:
        name = name.replace(f"-S{entry['semester']}@", f"-{entry['semester']:02d}@")
        name = name.split("@")[0] + "." + entry["ext"]  # o legado não tinha versão
    return name


def test_catalogo_inteiro_nunca_mistura_layout_nem_repete_periodo(
    tmp_path: Path,
) -> None:
    """Invariante de todos os grupos, com os nomes do catálogo e os semestres legados.

    Em cada dataset: um layout só; e um período não aparece em dois arquivos do mesmo
    conteúdo (o mesmo ``base_id`` e as mesmas partições).
    """
    for group, info in GROUPS.items():
        if group not in _GROUP_DIRS:
            continue
        directory = tmp_path / _GROUP_DIRS[group]
        for entry in info["entries"]:
            if entry["ext"] not in {"csv", "xls", "xlsx"}:
                continue
            _touch(
                directory,
                _entry_names(entry, legacy=False),
                _entry_names(entry, legacy=True),
            )
        if not directory.exists():
            continue
        routed, _ = route_group(group, directory)
        assert not [r.error for r in routed if r.error], group
        layouts: dict[str, set[tuple[str, ...]]] = defaultdict(set)
        seen: dict[tuple, Path] = {}
        for r in routed:
            layouts[r.dataset_id].add(tuple(r.partition_keys))
            meta = parse_filename(r.path)
            period = (
                r.dataset_id,
                meta["base_id"],
                meta["year"],
                tuple(r.partition_values.items()),
            )
            assert period not in seen, (group, seen[period].name, r.path.name)
            seen[period] = r.path
        mixed = {d: k for d, k in layouts.items() if len(k) > 1}
        assert not mixed, (group, mixed)


def test_particoes_do_lake_sao_hive_validas(tmp_path: Path) -> None:
    """``semestre=S1`` volta como texto e ``ano`` como inteiro (tipos do descritor)."""
    raw = tmp_path / "raw"
    _touch(raw / _GROUP_DIRS["shpc-glp"], "shpc-glp_2004-01.csv")
    converter.convert(raw, tmp_path / "lake", datasets=["shpc-glp"])
    frame = scan_dataset(tmp_path / "lake" / SOURCE_ID / "shpc-glp").collect()
    assert frame.schema["semestre"] == pl.String
    assert frame["semestre"].to_list() == ["S1"]


def _glp(value: str) -> str:
    return CSV.replace("105,50", value)


def _parquets(lake: Path) -> list[str]:
    return sorted(
        p.relative_to(lake / SOURCE_ID).as_posix()
        for p in (lake / SOURCE_ID).rglob("*.parquet")
    )


def _valores(lake: Path, dataset: str = "shpc-glp") -> list[str]:
    frame = scan_dataset(lake / SOURCE_ID / dataset).collect()
    return sorted(frame["Valor de Venda"].to_list())


def test_duas_rodadas_legado_depois_atual_nao_deixam_dois_parquets(
    tmp_path: Path,
) -> None:
    """Rodada 1 só com o nome legado; na 2 chega o de hoje: um Parquet, o mais novo."""
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    directory = _touch(raw / _GROUP_DIRS["shpc-glp"], "shpc-glp_2004-01.csv")
    primeiro = converter.convert(raw, lake, datasets=["shpc-glp"])
    assert not primeiro.errors and primeiro.converted == 1
    # o Parquet leva a chave canônica, mesmo vindo do arquivo de nome legado
    alvo = "shpc-glp/ano=2004/semestre=S1/shpc-glp_2004-S1.parquet"
    assert _parquets(lake) == [alvo]

    _touch(directory, "shpc-glp_2004-S1@20261202.csv", content=_glp("99,90"))
    segundo = converter.convert(raw, lake, datasets=["shpc-glp"])
    assert not segundo.errors
    assert _parquets(lake) == [alvo]
    assert _valores(lake) == ["99,90"] or _valores(lake) == [99.9]
    assert check_dataset(lake / SOURCE_ID / "shpc-glp") == []


def test_duas_rodadas_quando_o_vencedor_vira(tmp_path: Path) -> None:
    """O legado fica mais novo que o de hoje na 2ª rodada: ele vence, sem sobra."""
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    directory = _touch(
        raw / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-S1@20261202.csv",
        "shpc-glp_2004-01.csv",
    )
    converter.convert(raw, lake, datasets=["shpc-glp"])
    alvo = "shpc-glp/ano=2004/semestre=S1/shpc-glp_2004-S1.parquet"
    assert _parquets(lake) == [alvo]

    _touch(directory, "shpc-glp_2004-01@20261205.csv", content=_glp("77,70"))
    result = converter.convert(raw, lake, datasets=["shpc-glp"])
    assert not result.errors
    assert _parquets(lake) == [alvo]
    assert _valores(lake) in (["77,70"], [77.7])


def test_o_mesmo_arquivo_cai_no_mesmo_dataset_com_qualquer_subconjunto(
    tmp_path: Path,
) -> None:
    """O destino de um arquivo não depende de quais outros o bruto tem."""
    nomes = {
        FDP: [
            "producao-fdp-terra_1989-S1@20261202.csv",
            "producao-fdp-terra_1989-02.csv",
            "producao-fdp-terra_2016-03@20261202.csv",
            "producao-fdp-terra_1988@20261202.csv",
            "producao-fdp-terra_1974@20261202.csv",
        ],
        PT: [
            "producao-terra-s1_2000-S1@20261124.csv",
            "producao-terra-01_2016.csv",
            "producao-terra-1941-1966.csv",
        ],
        "producao-fdp-mar": [
            "producao-fdp-mar_2019@20261202.csv",
            "producao-fdp-mar_1979@20261202.csv",
        ],
    }
    for group, todos in nomes.items():
        cheio = _route(group, _touch(tmp_path / "todos" / group, *todos))
        for tamanho in (1, 2):
            for subconjunto in itertools.combinations(todos, tamanho):
                nome = "_".join(str(abs(hash(n)))[:6] for n in subconjunto)
                parcial = _route(group, _touch(tmp_path / nome / group, *subconjunto))
                for arquivo, destino in parcial.items():
                    assert destino == cheio[arquivo], (group, subconjunto, arquivo)


def _gravar_antigo(
    lake: Path, dataset: str, keys: list[str], values: dict[str, str], raw: Path
) -> Path:
    """Um Parquet como o conversor anterior o gravava: partição e chave do bruto."""
    from quantilica.analytics.lake import LakeWriter
    from quantilica.core.lake import DatasetDescriptor, partition_types_for

    writer = LakeWriter(
        lake / SOURCE_ID / dataset,
        DatasetDescriptor(
            source_id=SOURCE_ID,
            dataset_id=dataset,
            alias=dataset,
            partition_keys=keys,
            partition_types=partition_types_for(keys),
        ),
    )
    written = writer.write_polars(pl.DataFrame({"x": [1]}), raw, partitions=values)
    return Path(written.outputs[0])


def test_lake_de_roteamento_anterior_perde_os_orfaos(tmp_path: Path) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    glp = _touch(
        raw / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-01.csv",
        "shpc-glp_2004-S1@20261202.csv",
    )
    fdp = _touch(
        raw / _GROUP_DIRS[FDP],
        "producao-fdp-terra_1974@20261202.csv",
        "producao-fdp-terra_1988@20261202.csv",
    )
    antigo_mes = _gravar_antigo(
        lake,
        "shpc-glp",
        ["ano", "mes"],
        {"ano": "2004", "mes": "01"},
        glp / "shpc-glp_2004-01.csv",
    )
    faixa = _gravar_antigo(
        lake,
        f"{FDP}-anual",
        ["ano"],
        {"ano": "1974"},
        fdp / "producao-fdp-terra_1974@20261202.csv",
    )
    # de outro grupo (shpc-glp-mensal não é o ``-mensal`` de shpc-glp) e de arquivo que
    # o bruto não tem mais: ficam
    outro = _touch(raw / "fora", "shpc-glp-mensal_2026-01@20260301.csv")
    mensal = _gravar_antigo(
        lake,
        "shpc-glp-mensal",
        ["ano", "mes"],
        {"ano": "2026", "mes": "01"},
        outro / "shpc-glp-mensal_2026-01@20260301.csv",
    )
    sumido = _touch(raw / "fora", "shpc-glp_1999-S1@20261202.csv")
    de_arquivo_sumido = _gravar_antigo(
        lake,
        "shpc-glp",
        ["ano", "semestre"],
        {"ano": "1999", "semestre": "S1"},
        sumido / "shpc-glp_1999-S1@20261202.csv",
    )

    result = converter.convert(raw, lake, datasets=["shpc-glp", FDP])
    assert not result.errors, result.errors
    assert not antigo_mes.exists() and not faixa.exists()
    assert mensal.exists() and de_arquivo_sumido.exists()
    assert sum("órfão removido" in w for w in result.warnings) == 2
    assert _parquets(lake) == [
        f"{FDP}-anual/ano=1988/producao-fdp-terra_1988.parquet",
        f"{FDP}-historico/producao-fdp-terra_1974.parquet",
        "shpc-glp-mensal/ano=2026/mes=01/shpc-glp-mensal_2026-01.parquet",
        "shpc-glp/ano=1999/semestre=S1/shpc-glp_1999-S1.parquet",
        "shpc-glp/ano=2004/semestre=S1/shpc-glp_2004-S1.parquet",
    ]
    assert not (lake / SOURCE_ID / "producao-fdp-terra-anual" / "ano=1974").exists()


def _glp_com_orfao_legado(tmp_path: Path) -> tuple[Path, Path, Path, Path]:
    """Bruto com o legado e o de hoje, e um lake com o legado gravado em mes=."""
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    glp = _touch(
        raw / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-01.csv",
        "shpc-glp_2004-S1@20261202.csv",
    )
    antigo = _gravar_antigo(
        lake,
        "shpc-glp",
        ["ano", "mes"],
        {"ano": "2004", "mes": "01"},
        glp / "shpc-glp_2004-01.csv",
    )
    return raw, lake, glp, antigo


def test_orfaos_nao_saem_com_selecao_parcial_nem_com_erro(tmp_path: Path) -> None:
    raw, lake, glp, antigo = _glp_com_orfao_legado(tmp_path)
    # dataset derivado: seleção parcial do grupo, não limpa
    converter.convert(raw, lake, datasets=["shpc-glp-historico"])
    assert antigo.exists()
    # arquivo com período inválido no grupo: nada é apagado
    _touch(glp, "shpc-glp_2004-09.csv")
    result = converter.convert(raw, lake, datasets=["shpc-glp"])
    assert len(result.errors) == 1
    assert antigo.exists()
    # conversão completa e sem erro: o órfão sai
    (glp / "shpc-glp_2004-09.csv").unlink()
    result = converter.convert(raw, lake, datasets=["shpc-glp"])
    assert not result.errors, result.errors
    assert not antigo.exists()
    assert _parquets(lake) == ["shpc-glp/ano=2004/semestre=S1/shpc-glp_2004-S1.parquet"]


def test_orfao_de_nome_legado_que_saiu_da_visao_tambem_cai(tmp_path: Path) -> None:
    """A chave do rodapé é canonizada: o ``-01`` saiu do bruto e o ``-S1`` ficou."""
    raw, lake, glp, antigo = _glp_com_orfao_legado(tmp_path)
    (glp / "shpc-glp_2004-01.csv").unlink()
    result = converter.convert(raw, lake, datasets=["shpc-glp"])
    assert not result.errors, result.errors
    assert not antigo.exists()
    assert _parquets(lake) == ["shpc-glp/ano=2004/semestre=S1/shpc-glp_2004-S1.parquet"]


def test_orfao_que_nao_da_para_apagar_vira_aviso_e_o_resto_segue(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    raw, lake, _, antigo = _glp_com_orfao_legado(tmp_path)
    _touch(raw / _GROUP_DIRS[FDP], "producao-fdp-terra_1988@20261202.csv")
    original = Path.unlink

    def preso(self: Path, *args: object, **kwargs: object) -> None:
        if self == antigo:
            raise PermissionError("em uso por outro processo")
        original(self, *args, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(Path, "unlink", preso)
    result = converter.convert(raw, lake, datasets=["shpc-glp", FDP])
    assert not result.errors, result.errors
    assert antigo.exists()
    assert any("não foi possível apagar" in w for w in result.warnings)
    # o grupo seguinte rodou
    assert any(p.startswith(f"{FDP}-anual/") for p in _parquets(lake))
    # solto, a próxima rodada limpa
    monkeypatch.setattr(Path, "unlink", original)
    converter.convert(raw, lake, datasets=["shpc-glp"])
    assert not antigo.exists()


def test_limpeza_de_orfaos_usa_o_lock_do_dataset(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    import anp_fetcher.lake as lake_mod

    raw, lake, _, antigo = _glp_com_orfao_legado(tmp_path)
    travados: list[str] = []
    original = lake_mod.dataset_lock

    def registra(dataset: Path, **kwargs: object):
        travados.append(dataset.name)
        return original(dataset, **kwargs)  # type: ignore[arg-type]

    monkeypatch.setattr(lake_mod, "dataset_lock", registra)
    converter.convert(raw, lake, datasets=["shpc-glp"])
    assert "shpc-glp" in travados and not antigo.exists()


def _duas_abas(monkeypatch: pytest.MonkeyPatch) -> None:
    import anp_fetcher.lake as lake_mod

    def varias(*args: object, **kwargs: object) -> dict[str, pl.DataFrame]:
        return {
            "Aba 1": pl.DataFrame({"x": ["a", "b"]}),
            "Aba 2": pl.DataFrame({"x": ["c"]}),
        }

    monkeypatch.setattr(lake_mod, "read_file", varias)


def test_abas_gravadas_nao_sao_orfas(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """``<chave>__<aba>.parquet`` é saída do roteamento, não sobra a limpar."""
    _duas_abas(monkeypatch)
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    _touch(raw / _GROUP_DIRS["shpc-glp"], "shpc-glp_2004-S1@20261202.csv")
    esperado = [
        "shpc-glp/ano=2004/semestre=S1/shpc-glp_2004-S1__aba_1.parquet",
        "shpc-glp/ano=2004/semestre=S1/shpc-glp_2004-S1__aba_2.parquet",
    ]
    for rodada in range(3):  # a 2ª e a 3ª pulam o item; as abas continuam lá
        result = converter.convert(raw, lake, datasets=["shpc-glp"])
        assert not result.errors, result.errors
        assert _parquets(lake) == esperado, rodada
        assert not any("órfão" in w for w in result.warnings)


def test_partes_de_arquivo_grande_nao_sao_orfas(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """``<chave>-001.parquet`` (``max_part_bytes``) também é saída do roteamento."""
    import anp_fetcher.lake as lake_mod

    inicial = lake_mod._QualityLakeWriter.__init__

    def com_partes(self, *args: object, **kwargs: object) -> None:
        inicial(self, *args, max_part_bytes=2000, **kwargs)  # type: ignore[misc]

    monkeypatch.setattr(lake_mod._QualityLakeWriter, "__init__", com_partes)
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    corpo = "".join(f"SE;SP;SAO PAULO;GLP;{i},50\n" for i in range(3000))
    _touch(
        raw / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-S1@20261202.csv",
        content="Regiao;Estado;Municipio;Produto;Valor de Venda\n" + corpo,
    )
    primeira = converter.convert(raw, lake, datasets=["shpc-glp"])
    assert not primeira.errors, primeira.errors
    partes = _parquets(lake)
    assert len(partes) > 1 and all("-0" in p.rsplit("_", 1)[-1] for p in partes), partes
    segunda = converter.convert(raw, lake, datasets=["shpc-glp"])
    assert _parquets(lake) == partes
    assert not any("órfão" in w for w in segunda.warnings)


def test_legado_sozinho_nao_sobrescreve_parquet_de_versao_mais_nova(
    tmp_path: Path,
) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    directory = _touch(
        raw / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-S1@20261202.csv",
        content=_glp("99,90"),
    )
    converter.convert(raw, lake, datasets=["shpc-glp"])
    # a visão perde o nome de hoje e fica só com o legado, sem versão e mais antigo
    (directory / "shpc-glp_2004-S1@20261202.csv").unlink()
    _touch(directory, "shpc-glp_2004-01.csv", content=_glp("11,10"))
    result = converter.convert(raw, lake, datasets=["shpc-glp"])
    assert not result.errors, result.errors
    assert result.converted == 0 and result.skipped == 1
    assert _valores(lake) in (["99,90"], [99.9])


def test_dataset_por_cadencia_e_selecionavel(tmp_path: Path) -> None:
    raw, lake = tmp_path / "raw", tmp_path / "lake"
    _touch(
        raw / _GROUP_DIRS[FDP],
        "producao-fdp-terra_1974@20261202.csv",
        "producao-fdp-terra_1988@20261202.csv",
        "producao-fdp-terra_1989-S1@20261202.csv",
        "producao-fdp-terra_2016-03@20261202.csv",
    )
    result = converter.convert(raw, lake, datasets=[f"{FDP}-historico"])
    assert not result.errors, result.errors
    assert _parquets(lake) == [f"{FDP}-historico/producao-fdp-terra_1974.parquet"]
    result = converter.convert(raw, lake, datasets=[f"{FDP}-semestral", f"{FDP}-anual"])
    assert not result.errors, result.errors
    assert _parquets(lake) == [
        f"{FDP}-anual/ano=1988/producao-fdp-terra_1988.parquet",
        f"{FDP}-historico/producao-fdp-terra_1974.parquet",
        f"{FDP}-semestral/ano=1989/semestre=S1/producao-fdp-terra_1989-S1.parquet",
    ]
    desconhecido = converter.convert(raw, lake, datasets=["producao-fdp-terra-xyz"])
    assert desconhecido.errors


def test_convert_group_sem_arquivo_legado_duplicado(tmp_path: Path) -> None:
    from anp_fetcher.wrangling import convert_group

    raw, out = tmp_path / "raw", tmp_path / "out"
    _touch(
        raw / _GROUP_DIRS["shpc-glp"],
        "shpc-glp_2004-01.csv",
        "shpc-glp_2004-S1@20261202.csv",
    )
    assert convert_group(["shpc-glp"], raw, out) == 1
