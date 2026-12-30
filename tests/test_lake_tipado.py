"""Parquet tipado pelo contrato de colunas: nomes, tipos e falhas de cast."""

from __future__ import annotations

import datetime as dt
import json
import zipfile
from importlib import resources
from pathlib import Path
from typing import Any

import pytest

pytest.importorskip("quantilica.analytics.lake")
pytest.importorskip("duckdb")
import polars as pl  # noqa: E402
import pyarrow as pa  # noqa: E402
import pyarrow.parquet as pq  # noqa: E402
from quantilica.analytics.lake import (  # noqa: E402
    LakeError,
    LakeWriter,
    check_dataset,
    scan_dataset,
)
from quantilica.analytics.schema import DataContract  # noqa: E402
from quantilica.core.lake import (  # noqa: E402
    SCHEMA_VERSION,
    DatasetDescriptor,
    partition_types_for,
)

from anp_fetcher import lake as lake_mod  # noqa: E402
from anp_fetcher.lake import SOURCE_ID, contrato, converter  # noqa: E402
from anp_fetcher.storage import _GROUP_DIRS  # noqa: E402

pytestmark = pytest.mark.contrato_estrito

DATASETS = converter.datasets()

#: Formatos de coordenada em graus, minutos e segundos com dois-pontos.
COORDENADAS_DP = ("dms_lat_dp", "dms_lon_dp")

#: Um valor de exemplo para cada formato de data, de instante e de hora.
EXEMPLO_DATA = {
    "dmy": "15/03/2026",
    "ymd": "2026-03-15",
    "aaaamm": "202603",
    "mmaaaa": "03/2026",
    "mmm-aaaa": "mar-2026",
    "serial_excel": "46096",
    "ymd_zero": "2026-03-15 00:00:00",
    "dmy_zero": "15/03/2026 00:00:00",
}
EXEMPLO_INSTANTE = {
    "iso": "2026-03-15T10:00:00",
    "dmy_hms": "15/03/2026 10:00",
    "dmy_opt_hms": "15/03/2026",
    "ymd_opt_hms": "2026-03-15",
}
EXEMPLO_HORA = {"hms": "10:00:00", "hm": "10:00", "hms_ou_hm": "10:00"}

#: Contratos acima da versão 2: a 3 pelos parsers do motor novo (percentual com ``%``,
#: ano de dois dígitos, contagens e volume com marcador), pela correção do separador
#: decimal e do milhar, pela troca do nome de uma coluna de data (``competencia``
#: em vez de ``data_referencia``) ou pela coluna irmã de texto (``texto_*``); os
#: demais seguem em 2.
VERSAO_DO_CONTRATO = {
    "acervo-dados-tecnicos": 4,
    "amostras-rochas-fluidos-fluidos": 3,
    "campos-producao": 3,
    "situacao-pocos": 3,
    "blocos-contrato": 3,
    "distribuidores": 4,
    "incidentes": 3,
    "pmqc": 3,
    "reservas-nacionais": 3,
    "tancagem": 4,
    "preco_referencia_gn": 3,
    "preco_referencia_petroleo": 3,
    "producao-zona": 3,
    "amostras-rochas-fluidos-calha": 6,
    "amostras-rochas-fluidos-celulas": 5,
    "amostras-rochas-fluidos-laminas": 5,
    "amostras-rochas-fluidos-laterais": 6,
    "amostras-rochas-fluidos-plugues": 6,
    "amostras-rochas-fluidos-testemunhos": 6,
    "pml": 3,
    "ppg": 3,
    "movimentacao-derivados-liquidos-vendas-historico": 3,
    "ppg-presal": 3,
    "producao-poco-abertos": 3,
    "producao-poco-abertos-anual": 3,
    "producao-poco-abertos-anual-presal": 3,
    "producao-poco-abertos-presal": 3,
}


def _primeiro(formato: Any) -> str:
    return formato if isinstance(formato, str) else formato[0]


def _exemplo(campo: Any) -> str:
    """Um texto que o campo do contrato converte, na grafia da fonte."""
    tipo = campo.tipo
    if tipo == "string":
        return "texto"
    if tipo in ("int32", "int64"):
        return "7"
    if tipo == "float64" and campo.formato in ("dms_lat_dp", "dms_lon_dp"):
        return "-12:29:43,653"
    if tipo == "float64" or tipo.startswith("decimal"):
        return "1,25" if campo.separador_decimal == "," else "1.25"
    if tipo == "bool":
        return campo.verdadeiro[0]
    if tipo == "date":
        return EXEMPLO_DATA[_primeiro(campo.formato)]
    if tipo in ("timestamp", "timestamp_utc"):
        return EXEMPLO_INSTANTE[_primeiro(campo.formato)]
    if tipo == "time":
        return EXEMPLO_HORA[_primeiro(campo.formato)]
    raise AssertionError(tipo)


def _cabecalhos(campo: Any) -> list[str]:
    """Os cabeçalhos da fonte do campo: um, ou os dois primeiros anos de uma série.

    A irmã de texto (``texto_*``) não tem cabeçalho: o conversor a copia da principal.
    """
    if not campo.nome_na_fonte:
        return []
    if campo.anos is None:
        return [campo.nome_na_fonte[0]]
    return [
        campo.nome_na_fonte[0].replace("{ano}", str(ano))
        for ano in (campo.anos[0], campo.anos[0] + 1)
    ]


def _escrever(tmp_path: Path, dataset_id: str, quadro: pl.DataFrame) -> Path:
    contract = contrato(dataset_id)
    bruto = tmp_path / "bruto.csv"
    bruto.write_text("x\n1\n", encoding="utf-8")
    destino = tmp_path / "lake" / SOURCE_ID / dataset_id
    LakeWriter(
        destino,
        DatasetDescriptor(
            source_id=SOURCE_ID,
            dataset_id=dataset_id,
            alias=dataset_id,
            partition_keys=[],
            partition_types=partition_types_for([]),
            schema_version=SCHEMA_VERSION,
        ),
    ).write_polars(lake_mod._texto_original(quadro, contract), bruto, contract=contract)
    return destino


def test_todo_dataset_tem_contrato_empacotado_e_nenhum_sobra() -> None:
    pasta = resources.files("anp_fetcher") / "contratos"
    achados = sorted(
        p.name.removesuffix(".columns.toml")
        for p in pasta.iterdir()
        if p.name.endswith(".columns.toml")
    )
    assert achados == sorted(DATASETS)


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_contrato_valido_com_descricao_e_nomes_do_lake(dataset_id: str) -> None:
    contract = contrato(dataset_id)
    assert contract.dataset_id == dataset_id
    assert contract.version == VERSAO_DO_CONTRATO.get(dataset_id, 2)
    assert contract.colunas_extras == "erro"
    contract.check_definition()
    for campo in contract.fields:
        assert campo.description and campo.description.endswith("."), campo.name
        assert len(campo.name) <= 63
        if campo.name.startswith("texto_"):  # irmã de texto: copiada da principal
            assert not campo.nome_na_fonte, campo.name
            assert campo.name.removeprefix("texto_") in {
                f.name for f in contract.fields
            }
            assert campo.tipo == "string", campo.name
        else:
            assert campo.nome_na_fonte, campo.name
    # os numéricos declaram o separador decimal: o modo automático falha em 1.234
    for campo in contract.fields:
        if campo.tipo in ("float64", "int32", "int64") or campo.tipo.startswith(
            "decimal"
        ):
            if campo.formato in COORDENADAS_DP:  # graus:min:seg, sem separador
                assert campo.separador_decimal is None, campo.name
            elif campo.name in PROFUNDIDADES.get(dataset_id, ((),))[0]:
                # a fonte mistura 1.008,00, 2,797.00, 116.0 e 2 154,00 na coluna: só o
                # modo automático (sem separador_decimal) lê as quatro formas, e o
                # que ele não decide (4.813) falha em vez de ser adivinhado
                assert campo.separador_decimal is None, campo.name
                assert campo.separador_milhar == "espaco", campo.name
            elif campo.tipo in ("float64",) or campo.tipo.startswith("decimal"):
                assert campo.separador_decimal in (",", ".", "ambos"), campo.name


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_parquet_tipado_de_cada_dataset(dataset_id: str, tmp_path: Path) -> None:
    quadro = pl.DataFrame(
        {
            cabecalho: [_exemplo(c)]
            for c in contrato(dataset_id).fields
            for cabecalho in _cabecalhos(c)
        }
    )
    contract = contrato(dataset_id).resolve(quadro.columns)
    destino = _escrever(tmp_path, dataset_id, quadro)
    arquivo = next(destino.rglob("*.parquet"))
    esquema = pq.ParquetFile(arquivo).schema_arrow
    assert esquema.names == [c.name for c in contract.fields]
    for campo in esquema:
        assert not pa.types.is_large_string(campo.type), campo.name
        assert not pa.types.is_null(campo.type), campo.name

    def _gravado(tipo: pa.DataType) -> pa.DataType:
        if pa.types.is_large_string(tipo):
            return pa.string()
        return pa.time64("us") if pa.types.is_time64(tipo) else tipo

    esperado = [_gravado(f.type) for f in contract.to_arrow_schema()]
    assert [f.type for f in esquema] == esperado
    tabela = scan_dataset(destino).collect()
    assert tabela.height == 1
    assert all(tabela[c.name][0] is not None for c in contract.fields), dataset_id
    meta = pq.ParquetFile(arquivo).metadata.metadata
    assert meta[b"quantilica.schema_version"] == b"2"
    assert meta[b"quantilica.contract.id"] == dataset_id.encode()
    assert check_dataset(destino) == []


@pytest.mark.parametrize("dataset_id", ["shpc-ca", "royalties_uniao", "ppg"])
def test_coluna_que_o_contrato_nao_declara_falha_o_arquivo(
    dataset_id: str, tmp_path: Path
) -> None:
    contract = contrato(dataset_id)
    dados = {c.nome_na_fonte[0]: [_exemplo(c)] for c in contract.fields}
    dados["coluna_nova_da_fonte"] = ["x"]
    with pytest.raises(LakeError, match="coluna_nova_da_fonte"):
        _escrever(tmp_path, dataset_id, pl.DataFrame(dados))


def test_valor_que_nao_converte_falha_com_coluna_e_exemplo(tmp_path: Path) -> None:
    contract = contrato("shpc-glp")
    dados = {c.nome_na_fonte[0]: [_exemplo(c)] for c in contract.fields}
    dados["Valor de Venda"] = ["muito caro"]
    with pytest.raises(LakeError, match="valor_venda") as erro:
        _escrever(tmp_path, "shpc-glp", pl.DataFrame(dados))
    assert "muito caro" in str(erro.value)


def _bruto(tmp_path: Path, grupo: str, nome: str, texto: str) -> Path:
    pasta = tmp_path / "raw" / _GROUP_DIRS[grupo]
    pasta.mkdir(parents=True, exist_ok=True)
    (pasta / nome).write_text(texto, encoding="utf-8")
    return tmp_path / "raw"


def _ler(tmp_path: Path, dataset: str) -> pl.DataFrame:
    return scan_dataset(tmp_path / "lake" / SOURCE_ID / dataset).collect()


def test_precos_de_combustivel_decimal_data_e_zeros_a_esquerda(
    tmp_path: Path,
) -> None:
    raw = _bruto(
        tmp_path,
        "shpc-glp-mensal",
        "shpc-glp-mensal_2024-05@20240601.csv",
        "Regiao - Sigla;Estado - Sigla;Municipio;Revenda;CNPJ da Revenda;Nome da Rua;"
        "Numero Rua;Complemento;Bairro;Cep;Produto;Data da Coleta;Valor de Venda;"
        "Valor de Compra;Unidade de Medida;Bandeira\n"
        "SE;SP;SAO PAULO;POSTO X; 49.051.667/0001-02;RUA A;S/N;;CENTRO;01001-000;"
        "GLP;03/05/2024;105,50;;R$ / 13Kg;BRANCA\n",
    )
    res = converter.convert(raw, tmp_path / "lake")
    assert res.errors == []
    df = _ler(tmp_path, "shpc-glp-mensal")
    assert df.schema["valor_venda"] == pl.Decimal(12, 4)
    assert str(df["valor_venda"][0]) == "105.5000"
    assert df["valor_compra"][0] is None
    assert df["data_coleta"][0].isoformat() == "2024-05-03"
    assert df["cep"][0] == "01001-000"  # a máscara e o zero à esquerda ficam
    assert df["cnpj"][0] == "49.051.667/0001-02"  # sem espaço nas pontas


def test_serial_do_excel_vira_data_no_royalties(tmp_path: Path) -> None:
    raw = _bruto(
        tmp_path,
        "royalties",
        "royalties-uniao_2011@20240101.csv",
        "competencia;caixa;estados;municipios;fundo especial;comando da marinha;mct;"
        "fundo social;educacao e saude\n"
        "40817;40878;364855063,6;418067490,1;97191162,21;194382324,4;150681938,4;0;0\n",
    )
    res = converter.convert(raw, tmp_path / "lake", datasets=["royalties"])
    assert res.errors == []
    df = _ler(tmp_path, "royalties_uniao")
    assert df["competencia"][0].isoformat() == "2011-10-01"
    assert df["data_caixa"][0].isoformat() == "2011-12-01"
    assert df.schema["valor_estados"] == pl.Decimal(20, 2)
    assert str(df["valor_estados"][0]) == "364855063.60"


def test_mes_por_extenso_vira_numero_e_prefixo_de_moeda_sai(tmp_path: Path) -> None:
    raw = _bruto(
        tmp_path,
        "pb-abertos",
        "pb-a-produtor@20240101.csv",
        "ANO;MÊS;GRANDE REGIÃO;UNIDADE DA FEDERAÇÃO;PRODUTOR;PRODUTO;PRODUÇÃO\n"
        "2023;JUL;REGIÃO SUDESTE;SÃO PAULO;ABDIESEL;BIODIESEL;1234,5\n",
    )
    res = converter.convert(raw, tmp_path / "lake", datasets=["pb-abertos"])
    assert res.errors == []
    df = _ler(tmp_path, "pb-abertos")
    assert (df["ano"][0], df["mes"][0]) == (2023, 7)
    assert df["producao"][0] == 1234.5

    raw = _bruto(
        tmp_path / "m",
        "multas",
        "multas-2023@20240101.csv",
        "Status Processo;Número do Processo;Valor da Multa Aplicada;Valor Total Pago\n"
        "Pago;486110004251541;R$ 5.000,00;-\n",
    )
    res = converter.convert(raw, tmp_path / "m" / "lake", datasets=["multas"])
    assert res.errors == [], res.errors
    frame = scan_dataset(tmp_path / "m" / "lake" / SOURCE_ID / "multas").collect()
    assert str(frame["valor_multa_aplicada"][0]) == "5000.00"
    assert frame["valor_total_pago"][0] is None  # o hífen é sentinela declarada


def test_cabecalho_de_2019_da_producao_por_poco_troca_operador_e_operadora(
    tmp_path: Path,
) -> None:
    raw = _bruto(
        tmp_path,
        "ppg",
        "producao-poco_2019@20240101.csv",
        "Estado;Bacia;ANP;Operador;Site_Mar_Nov_Campo;Operadora;Número do Contrato;"
        "Período;Óleo (bbl/dia)\n"
        "Rio de Janeiro;Santos;1-BRSA-1116-RJS;1RJS704;ITAPU;Petrobras;48610012913;"
        "2019/11;12.4218\n",
    )
    res = converter.convert(raw, tmp_path / "lake", datasets=["ppg"])
    assert res.errors == [], res.errors
    df = scan_dataset(tmp_path / "lake" / SOURCE_ID / "ppg").collect()
    linha = df.row(0, named=True)
    assert linha["nome_poco_anp"] == "1-BRSA-1116-RJS"
    assert linha["nome_poco_operador"] == "1RJS704"
    assert linha["nome_operador"] == "Petrobras"
    assert linha["nome_campo"] == "ITAPU"
    assert linha["competencia"].isoformat() == "2019-11-01"
    assert float(linha["vazao_oleo"]) == 12.4218


def test_mudar_o_contrato_reconverte_sem_force(tmp_path: Path) -> None:
    raw = _bruto(
        tmp_path,
        "comercializacao-gn",
        "comercializacao-gn@20240101.csv",
        "Ano;Mês;Preço em Reais por MMBtu;Volume em mil metros cúbicos/dia;"
        "TipoMercado;RegiãoAgregada;BaciaAgregada\n"
        "2023;9;206,6;5322;Térmico;Norte-Nordeste;Campos\n",
    )
    lake = tmp_path / "lake"
    assert converter.convert(raw, lake, datasets=["comercializacao-gn"]).converted == 1
    de_novo = converter.convert(raw, lake, datasets=["comercializacao-gn"])
    assert (de_novo.converted, de_novo.skipped) == (0, 1)
    arquivo = next((lake / SOURCE_ID / "comercializacao-gn").rglob("*.parquet"))
    meta = pq.ParquetFile(arquivo).metadata.metadata
    assert meta[b"quantilica.contract.sha256"].startswith(b"h1:")
    assert json.loads(meta.get(b"quantilica.cast_nulls", b"{}")) == {}


def test_contrato_tem_o_mesmo_objeto_em_cache() -> None:
    assert contrato("shpc-ca") is contrato("shpc-ca")
    assert isinstance(contrato("shpc-ca"), DataContract)
    assert lake_mod.contrato is contrato


def _linhas(dataset_id: str, **colunas: list[str]) -> pl.DataFrame:
    """Um quadro do dataset com o exemplo de cada coluna e as dadas por nome do lake."""
    contract = contrato(dataset_id)
    n = len(next(iter(colunas.values())))
    dados: dict[str, list[str]] = {}
    for campo in contract.fields:
        if not campo.nome_na_fonte:  # irmã de texto: sai do conversor
            continue
        valores = colunas.get(campo.name)
        dados[campo.nome_na_fonte[0]] = (
            valores if valores is not None else [_exemplo(campo)] * n
        )
    return pl.DataFrame(dados)


def _cast_nulls(destino: Path) -> dict[str, int]:
    arquivo = next(destino.rglob("*.parquet"))
    meta = pq.ParquetFile(arquivo).metadata.metadata
    return json.loads(meta.get(b"quantilica.cast_nulls", b"{}"))


DESTILADOS = [
    "ppg",
    "ppg-presal",
    "producao-poco-abertos",
    "producao-poco-abertos-presal",
    "producao-poco-abertos-anual",
    "producao-poco-abertos-anual-presal",
]


@pytest.mark.parametrize("dataset_id", DESTILADOS)
def test_fracao_de_destilados_tira_o_simbolo_percentual(
    dataset_id: str, tmp_path: Path
) -> None:
    """O ``%`` sai; ``20.1%`` e ``20,1%`` valem igual e o ``%`` solto é nulo."""
    textos = ["20.1%", "20,1%", ".46%", "100%", "%", "0%"]
    nomes = ("leves", "medios", "pesados")
    quadro = _linhas(
        dataset_id, **{f"fracao_volume_destilados_{n}": textos for n in nomes}
    )
    destino = _escrever(tmp_path, dataset_id, quadro)
    tabela = scan_dataset(destino).collect()
    for n in nomes:
        coluna = tabela[f"fracao_volume_destilados_{n}"]
        assert coluna.dtype == pl.Float64
        assert coluna.to_list() == [20.1, 20.1, 0.46, 100.0, None, 0.0]
    assert _cast_nulls(destino) == {}
    campo = next(
        f
        for f in contrato(dataset_id).fields
        if f.name == "fracao_volume_destilados_leves"
    )
    assert (tuple(campo.remover_sufixo), campo.unidade) == (("%",), "%")


def test_fracao_de_destilados_recusa_texto_que_nao_e_numero(tmp_path: Path) -> None:
    quadro = _linhas("ppg", fracao_volume_destilados_leves=["20,1%", "muito"])
    with pytest.raises(LakeError, match="fracao_volume_destilados_leves") as erro:
        _escrever(tmp_path, "ppg", quadro)
    assert "muito" in str(erro.value)


def test_data_de_fabricacao_do_pml_com_ano_de_dois_digitos(tmp_path: Path) -> None:
    """``dd/mm/aa`` com pivô 50, ``dd/mm/aaaa`` e o marcador de data desconhecida."""
    quadro = _linhas(
        "pml",
        data_fabricacao=["26/07/12", "30/04/2021", "15/03/85", "NÃO IDENTIFICADO"],
    )
    destino = _escrever(tmp_path, "pml", quadro)
    datas = scan_dataset(destino).collect()["data_fabricacao"]
    assert datas.dtype == pl.Date
    assert [d.isoformat() if d else None for d in datas] == [
        "2012-07-26",
        "2021-04-30",
        "1985-03-15",
        None,
    ]
    assert _cast_nulls(destino) == {}


DATAS_DE_AMOSTRAS = [
    "amostras-rochas-fluidos-calha",
    "amostras-rochas-fluidos-celulas",
    "amostras-rochas-fluidos-laminas",
    "amostras-rochas-fluidos-laterais",
    "amostras-rochas-fluidos-plugues",
    "amostras-rochas-fluidos-testemunhos",
]


@pytest.mark.parametrize("dataset_id", DATAS_DE_AMOSTRAS)
def test_data_de_conclusao_do_poco_aceita_as_grafias_da_planilha(
    dataset_id: str, tmp_path: Path
) -> None:
    textos = [
        "11/05/1982",
        "12/9/2006",
        "27/12/09",
        "27/12/84",
        "14-nov-10",
        "6-ago-08",
        "40645",
        "Sem data",
        "#N/D",
        "#REF!",
        "00/01/1900",
    ]
    quadro = _linhas(dataset_id, data_conclusao_poco=textos)
    destino = _escrever(tmp_path, dataset_id, quadro)
    datas = scan_dataset(destino).collect()["data_conclusao_poco"]
    assert datas.dtype == pl.Date
    assert [d.isoformat() if d else None for d in datas] == [
        "1982-05-11",
        "2006-09-12",
        "2009-12-27",
        "1984-12-27",
        "2010-11-14",
        "2008-08-06",
        "2011-04-12",
        None,
        None,
        None,
        None,
    ]
    assert _cast_nulls(destino) == {}


def test_data_de_conclusao_com_mes_e_dia_trocados_falha(tmp_path: Path) -> None:
    quadro = _linhas("amostras-rochas-fluidos-calha", data_conclusao_poco=["1/21/2020"])
    with pytest.raises(LakeError, match="data_conclusao_poco") as erro:
        _escrever(tmp_path, "amostras-rochas-fluidos-calha", quadro)
    assert "1/21/2020" in str(erro.value)


@pytest.mark.parametrize("dataset_id", DATAS_DE_AMOSTRAS)
def test_data_ambigua_e_lida_como_dia_mes_sem_aviso_e_a_descricao_diz(
    dataset_id: str, tmp_path: Path
) -> None:
    # a fonte mistura dd/mm e mm/dd: 04/09/2014 pode ser 9 de abril, e o contrato lê
    # 4 de setembro sem avisar; só o "mês" acima de 12 é detectado
    quadro = _linhas(dataset_id, data_conclusao_poco=["04/09/2014", "09/04/2014"])
    destino = _escrever(tmp_path, dataset_id, quadro)
    datas = scan_dataset(destino).collect()["data_conclusao_poco"]
    assert [d.isoformat() for d in datas] == ["2014-09-04", "2014-04-09"]
    assert _cast_nulls(destino) == {}
    campo = next(
        f for f in contrato(dataset_id).fields if f.name == "data_conclusao_poco"
    )
    assert "mm/dd/aaaa" in campo.description
    assert "ambígua" in campo.description
    assert "só a data cujo segundo campo passa de 12" in campo.description


@pytest.mark.parametrize("dataset_id", DATAS_DE_AMOSTRAS)
def test_texto_da_data_de_conclusao_guarda_o_que_a_fonte_publicou(
    dataset_id: str, tmp_path: Path
) -> None:
    """A irmã ``texto_data_conclusao_poco`` leva a grafia da fonte, inclusive o que a
    coluna de data lê como outra data, anula ou recusa."""
    textos = [
        "11/05/1982",
        "04/09/2014",  # ambígua: dia/mês na data, o texto não decide
        "09/04/2014",
        "27/12/09",
        "14-nov-10",
        "40645",
        "Sem data",
        "#N/D",
        "00/01/1900",
        "1/21/2020",  # mês e dia trocados: a data fica nula, o texto fica
    ] + ["15/03/2026"] * 3990  # 1 falha em 4.000: abaixo do limite de falhas
    quadro = _linhas(dataset_id, data_conclusao_poco=textos)
    destino = _escrever(tmp_path, dataset_id, quadro)
    tabela = scan_dataset(destino).collect()
    assert tabela["texto_data_conclusao_poco"].to_list() == textos
    assert tabela["texto_data_conclusao_poco"].dtype == pl.String
    datas = tabela["data_conclusao_poco"]
    assert datas[:3].to_list() == [
        dt.date(1982, 5, 11),
        dt.date(2014, 9, 4),
        dt.date(2014, 4, 9),
    ]
    assert datas[6:10].to_list() == [None, None, None, None]
    assert _cast_nulls(destino) == {"data_conclusao_poco": 1}
    nomes = [f.name for f in contrato(dataset_id).fields]
    assert nomes.index("texto_data_conclusao_poco") == (
        nomes.index("data_conclusao_poco") + 1
    )


@pytest.mark.parametrize("dataset_id", DATAS_DE_AMOSTRAS)
def test_texto_da_data_explica_por_que_existe(dataset_id: str) -> None:
    campo = next(
        f for f in contrato(dataset_id).fields if f.name == "texto_data_conclusao_poco"
    )
    assert campo.tipo == "string"
    assert "mistura dia/mês e mês/dia" in campo.description
    assert "lê sempre dia/mês" in campo.description
    assert campo.nome_na_fonte == ()


def test_texto_original_copia_antes_do_resto_e_sem_a_principal_nao_cria() -> None:
    contract = contrato("amostras-rochas-fluidos-calha")
    quadro = pl.DataFrame(
        {
            "Data de conclusão do poço": ["  04/09/2014 ", "Sem data", None],
            "x": ["1"] * 3,
        }
    )
    com = lake_mod._texto_original(lake_mod._texto_aparado(quadro), contract)
    assert com["texto_data_conclusao_poco"].to_list() == [
        "04/09/2014",
        "Sem data",
        None,
    ]
    assert com["Data de conclusão do poço"].to_list() == [
        "04/09/2014",
        "Sem data",
        None,
    ]
    # era sem a coluna de data: nada a copiar (o motor a lista em missing_columns)
    sem = lake_mod._texto_original(pl.DataFrame({"x": ["1"]}), contract)
    assert sem.columns == ["x"]
    # cabeçalho de outra grafia (sem espaços, como em 2017) também é reconhecido
    outra = lake_mod._texto_original(
        pl.DataFrame({"Datadeconclusãodopoço": ["1/2/2003"]}), contract
    )
    assert outra["texto_data_conclusao_poco"].to_list() == ["1/2/2003"]


def test_conversor_grava_a_irma_de_texto_do_zip_da_fonte(tmp_path: Path) -> None:
    csv = (
        "Bacia sedimentar;Código do poço (API);Nome do poço (ANP);Total de caixas;"
        "Profundidade topo (m);Profundidade base (m);Data de conclusão do poço;"
        "Depositária;Município/Estado;Identificador da caixa\n"
        "SANTOS;1;1-ABC-1-SP;3;1.000,00;1.010,00;04/09/2014;Dep;Rio/RJ;C1\n"
        "SANTOS;2;1-ABC-2-SP;4;2.000,00;2.010,00;  Sem data ;Dep;Rio/RJ;C2\n"
    )
    pasta = tmp_path / "raw" / _GROUP_DIRS["amostras-rochas-fluidos"]
    pasta.mkdir(parents=True)
    with zipfile.ZipFile(pasta / "arf-consolidacao-2024@20260101.zip", "w") as zf:
        zf.writestr("consolidacao-2024/consolidacao-daa-2024-calha.csv", csv)
        # um ZIP com mais de um membro rende um Parquet por tabela
        zf.writestr("consolidacao-2024/consolidacao-daa-2024-fluido.csv", "a;b\n1;2\n")
    res = converter.convert(
        tmp_path / "raw", tmp_path / "lake", datasets=["amostras-rochas-fluidos-calha"]
    )
    assert res.errors == [], res.errors
    df = _ler(tmp_path, "amostras-rochas-fluidos-calha")
    assert df["texto_data_conclusao_poco"].to_list() == ["04/09/2014", "Sem data"]
    assert df["data_conclusao_poco"].to_list() == [dt.date(2014, 9, 4), None]


@pytest.mark.parametrize(
    ("dataset_id", "lat", "lon"),
    [
        ("campos-producao", "latitude", "longitude"),
        ("situacao-pocos", "latitude_base", "longitude_base"),
    ],
)
def test_coordenada_com_dois_pontos_vira_graus_decimais(
    dataset_id: str, lat: str, lon: str, tmp_path: Path
) -> None:
    quadro = _linhas(
        dataset_id,
        **{
            lat: ["-21:20:01,787", "+00:21:46,990", "-12:29:43.653", "", "12:29:43S"],
            lon: ["-39:37:22,012", "-35:34:04,931", "-38:11:11,569", "", "38:11:11W"],
        },
    )
    campos = {f.name: f for f in contrato(dataset_id).fields}
    assert (campos[lat].tipo, campos[lat].formato) == ("float64", "dms_lat_dp")
    assert (campos[lon].tipo, campos[lon].formato) == ("float64", "dms_lon_dp")
    assert (campos[lat].unidade, campos[lon].unidade) == ("graus", "graus")
    destino = _escrever(tmp_path, dataset_id, quadro)
    tabela = scan_dataset(destino).collect()
    assert tabela[lat].dtype == pl.Float64
    esperado_lat = [
        -(21 + 20 / 60 + 1.787 / 3600),
        21 / 60 + 46.990 / 3600,
        -(12 + 29 / 60 + 43.653 / 3600),
        None,
        -(12 + 29 / 60 + 43 / 3600),
    ]
    esperado_lon = [
        -(39 + 37 / 60 + 22.012 / 3600),
        -(35 + 34 / 60 + 4.931 / 3600),
        -(38 + 11 / 60 + 11.569 / 3600),
        None,
        -(38 + 11 / 60 + 11 / 3600),
    ]
    for obtido, esperado in (
        (tabela[lat].to_list(), esperado_lat),
        (tabela[lon].to_list(), esperado_lon),
    ):
        assert [x is None for x in obtido] == [x is None for x in esperado]
        assert obtido[0] == pytest.approx(esperado[0], abs=1e-9)
        assert obtido[1] == pytest.approx(esperado[1], abs=1e-9)
        assert obtido[2] == pytest.approx(esperado[2], abs=1e-9)
        assert obtido[4] == pytest.approx(esperado[4], abs=1e-9)
    assert _cast_nulls(destino) == {}


def test_coordenada_fora_do_formato_falha_e_nao_vira_zero(tmp_path: Path) -> None:
    quadro = _linhas(
        "situacao-pocos", latitude_base=["-18:22:40,186", "-18°22'40\"S", "x"]
    )
    with pytest.raises(LakeError, match="latitude_base") as erro:
        _escrever(tmp_path, "situacao-pocos", quadro)
    assert "x" in str(erro.value)


def test_campos_producao_nao_guarda_mais_graus_decimais_com_nome_de_texto() -> None:
    nomes = [f.name for f in contrato("campos-producao").fields]
    assert "latitude" in nomes and "longitude" in nomes
    assert not any("graus_minutos_segundos" in n for n in nomes)
    campo = next(f for f in contrato("campos-producao").fields if f.name == "latitude")
    assert campo.nome_na_fonte == ("LATITUDE",)


def test_acervo_mantem_graus_minutos_segundos_em_texto() -> None:
    """Sem duas colunas numéricas iguais: o texto fica e o número é ``_base``."""
    campos = {f.name: f for f in contrato("acervo-dados-tecnicos").fields}
    for eixo in ("latitude", "longitude"):
        dms = campos[f"{eixo}_base_graus_minutos_segundos"]
        decimal = campos[f"{eixo}_base"]
        assert dms.tipo == "string" and dms.formato is None
        assert (decimal.tipo, decimal.unidade) == ("float64", "graus")
        assert f"`{eixo}_base`" in dms.description
        assert "repetiria" in dms.description
        assert "dois-pontos" in dms.description


def test_data_de_conclusao_dos_fluidos_le_as_grafias_da_planilha(
    tmp_path: Path,
) -> None:
    """Como as outras tabelas, mais ``14-Dez-2007`` (ano de quatro dígitos)."""
    ok = [
        ("11/05/1982", dt.date(1982, 5, 11)),
        ("12/9/2006", dt.date(2006, 9, 12)),
        ("27/12/09", dt.date(2009, 12, 27)),
        ("1/9/10", dt.date(2010, 9, 1)),
        ("14-Dez-2007", dt.date(2007, 12, 14)),
        ("12-set-02", dt.date(2002, 9, 12)),
        ("3-mar-06", dt.date(2006, 3, 3)),
        ("39800", dt.date(2008, 12, 18)),
        ("Sem data", None),
        ("#N/D", None),
        ("#REF!", None),
        ("00/01/1900", None),
    ]
    textos = [x for x, _ in ok] + ["15/03/2026"] * 188 + ["5/13/2011"]
    quadro = _linhas("amostras-rochas-fluidos-fluidos", data_conclusao_poco=textos)
    destino = _escrever(tmp_path, "amostras-rochas-fluidos-fluidos", quadro)
    tabela = scan_dataset(destino).collect()
    assert tabela["data_conclusao_poco"].dtype == pl.Date
    assert tabela["data_conclusao_poco"][: len(ok)].to_list() == [d for _, d in ok]
    assert tabela["data_conclusao_poco"][-1] is None  # mês 13: nulo, não adivinhado
    assert tabela["texto_data_conclusao_poco"].to_list() == textos
    assert _cast_nulls(destino) == {"data_conclusao_poco": 1}
    nomes = [f.name for f in contrato("amostras-rochas-fluidos-fluidos").fields]
    assert "descricao_data_conclusao_poco" not in nomes
    assert nomes.index("texto_data_conclusao_poco") == (
        nomes.index("data_conclusao_poco") + 1
    )


def test_data_de_conclusao_dos_fluidos_tolera_ate_2_por_cento_de_falhas(
    tmp_path: Path,
) -> None:
    """O arquivo de 2023 tem 1,16% de datas com mês e dia trocados (mês acima de 12)."""
    campo = next(
        f
        for f in contrato("amostras-rochas-fluidos-fluidos").fields
        if f.name == "data_conclusao_poco"
    )
    assert campo.max_invalid_frac == 0.02
    textos = ["15/03/2026"] * 99 + ["5/13/2011"]
    quadro = _linhas("amostras-rochas-fluidos-fluidos", data_conclusao_poco=textos)
    destino = _escrever(tmp_path, "amostras-rochas-fluidos-fluidos", quadro)
    assert _cast_nulls(destino) == {"data_conclusao_poco": 1}
    (tmp_path / "x").mkdir()
    quadro = _linhas(
        "amostras-rochas-fluidos-fluidos",
        data_conclusao_poco=["15/03/2026"] * 90 + ["5/13/2011"] * 10,
    )
    with pytest.raises(LakeError, match="data_conclusao_poco"):
        _escrever(tmp_path / "x", "amostras-rochas-fluidos-fluidos", quadro)


#: Marcadores de "sem valor" da fonte, a mesma lista nas quatro tabelas de profundidade
#: (todas as grafias vistas no bruto; nenhuma é número).
SENTINELAS_DE_PROFUNDIDADE = [
    "SUP",
    '"SUP"',
    "No ID",
    "No Id",
    "No id",
    "NO ID",
    "No id.",
    "no id.",
    "no.id.",
    "NOID",
    "NoID",
    "noid,",
    "N/I",
    "n/a",
    "não identificado",
    "Não informado",
    "Sem identificação",
    "Semidentificação",
]

#: Tabelas com profundidade numérica: as colunas novas e um valor que não é metro único.
PROFUNDIDADES = {
    "amostras-rochas-fluidos-calha": (
        ("profundidade_topo", "profundidade_base"),
        "153 / 594",
    ),
    "amostras-rochas-fluidos-testemunhos": (
        ("profundidade_topo", "profundidade_base"),
        "2216, 78",
    ),
    "amostras-rochas-fluidos-plugues": (("profundidade_plugue",), "1,502,30"),
    "amostras-rochas-fluidos-laterais": (("profundidade",), "1528,00B"),
}
LEITURAS_DE_PROFUNDIDADE = [
    ("1.008,00", 1008.0),
    ("1.008,00 m", 1008.0),
    ("1.008,00m", 1008.0),
    ("2486,90 M", 2486.9),
    ("2 154,00", 2154.0),
    ("2\u00a0154,00", 2154.0),  # espaço não separável
    ("2,797.00", 2797.0),
    ("116.0", 116.0),
    ("4813.300", 4813.3),
    ("1115,800049", 1115.800049),
    ("0,00", 0.0),
    ("12", 12.0),
    ("-1.059,00", -1059.0),
]


@pytest.mark.parametrize("dataset_id", list(PROFUNDIDADES))
def test_profundidade_vira_numero_e_o_texto_da_fonte_fica_ao_lado(
    dataset_id: str, tmp_path: Path
) -> None:
    colunas, falha = PROFUNDIDADES[dataset_id]
    sentinelas = SENTINELAS_DE_PROFUNDIDADE
    campos = {f.name: f for f in contrato(dataset_id).fields}
    nomes = list(campos)
    for coluna in colunas:
        c = campos[coluna]
        assert (c.tipo, c.unidade) == ("float64", "m"), coluna
        assert c.separador_milhar == "espaco"
        assert sorted(c.remover_sufixo) == ["M", "m"]
        assert c.separador_decimal is None  # a fonte mistura vírgula e ponto
        assert nomes.index(f"texto_{coluna}") == nomes.index(coluna) + 1
        assert f"descricao_{coluna}" not in nomes
    textos = [t for t, _ in LEITURAS_DE_PROFUNDIDADE] + sentinelas + [falha, "4.813"]
    textos += ["1.000,00"] * 6000  # as falhas ficam abaixo do limite da coluna
    esperados = [v for _, v in LEITURAS_DE_PROFUNDIDADE] + [None] * len(sentinelas)
    quadro = _linhas(dataset_id, **{c: textos for c in colunas})
    destino = _escrever(tmp_path, dataset_id, quadro)
    tabela = scan_dataset(destino).collect()
    for coluna in colunas:
        assert tabela[coluna].dtype == pl.Float64
        assert tabela[coluna][: len(esperados)].to_list() == esperados
        assert tabela[coluna][len(esperados)] is None  # intervalo, letra: nulo
        assert tabela[coluna][len(esperados) + 1] is None  # 4.813: milhar ou decimal?
        assert tabela[coluna][-1] == 1000.0
        assert tabela[f"texto_{coluna}"].to_list() == textos  # nada se perde
    assert _cast_nulls(destino) == {c: 2 for c in colunas}  # só as duas falhas


def test_profundidade_sentinela_nao_conta_como_falha_e_falha_conta(
    tmp_path: Path,
) -> None:
    quadro = _linhas(
        "amostras-rochas-fluidos-calha",
        profundidade_topo=["SUP", "No ID", "1.000,00", "1105 a 1579"] * 2000,
        profundidade_base=["1.010,00"] * 8000,
    )
    # 2.000 intervalos em 8.000 linhas: 25% de falha, acima do limite da coluna
    with pytest.raises(LakeError, match="profundidade_topo") as erro:
        _escrever(tmp_path, "amostras-rochas-fluidos-calha", quadro)
    assert "1105 a 1579" in str(erro.value)
    assert "SUP" not in str(erro.value)


@pytest.mark.parametrize("dataset_id", list(PROFUNDIDADES))
def test_profundidade_tem_a_mesma_lista_de_sentinelas_e_o_mesmo_limite(
    dataset_id: str,
) -> None:
    colunas, _ = PROFUNDIDADES[dataset_id]
    campos = {f.name: f for f in contrato(dataset_id).fields}
    for coluna in colunas:
        c = campos[coluna]
        assert list(c.sentinelas) == SENTINELAS_DE_PROFUNDIDADE
        # folga sobre o pior arquivo (0,128% nas laterais de 2019)
        assert c.max_invalid_frac == 0.005
    # sentinela é marcador, nunca número: nenhum tem dígito
    assert not any(any(ch.isdigit() for ch in s) for s in SENTINELAS_DE_PROFUNDIDADE)


@pytest.mark.parametrize("dataset_id", list(PROFUNDIDADES))
def test_profundidade_zero_nao_vira_nulo_e_a_descricao_avisa(
    dataset_id: str, tmp_path: Path
) -> None:
    colunas, _ = PROFUNDIDADES[dataset_id]
    quadro = _linhas(dataset_id, **{c: ["0,00", "0", "1.000,00"] for c in colunas})
    destino = _escrever(tmp_path, dataset_id, quadro)
    tabela = scan_dataset(destino).collect()
    for c in colunas:
        assert tabela[c].to_list() == [0.0, 0.0, 1000.0]
        d = next(f for f in contrato(dataset_id).fields if f.name == c).description
        if dataset_id.endswith("calha"):
            assert "plausível" in d
        else:
            assert "NÃO anula o 0" in d and "sem informação" in d
            assert "passam de 100 m" in d


def test_sup_e_nulo_e_a_descricao_diz_que_e_superficie(tmp_path: Path) -> None:
    ds = "amostras-rochas-fluidos-calha"
    quadro = _linhas(ds, profundidade_topo=["SUP", "0,00", "10,00"])
    tabela = scan_dataset(_escrever(tmp_path, ds, quadro)).collect()
    assert tabela["profundidade_topo"].to_list() == [None, 0.0, 10.0]
    assert tabela["texto_profundidade_topo"].to_list() == ["SUP", "0,00", "10,00"]
    d = next(f for f in contrato(ds).fields if f.name == "profundidade_topo")
    assert "superfície" in d.description and "não é preenchido" in d.description


def test_datum_das_coordenadas_nao_e_wgs84() -> None:
    for ds, cols in (
        ("situacao-pocos", ("latitude_base", "longitude_base")),
        ("campos-producao", ("latitude", "longitude")),
    ):
        campos = {f.name: f for f in contrato(ds).fields}
        for c in cols:
            d = campos[c].description
            assert "WGS" not in d and "SIRGAS 2000" in d
            assert "não declara o datum" in d
    assert (
        "acervo-dados-tecnicos"
        in next(
            f for f in contrato("situacao-pocos").fields if f.name == "latitude_base"
        ).description
    )


def test_datas_impossiveis_da_fonte_estao_nas_descricoes() -> None:
    d = next(
        f
        for f in contrato("amostras-rochas-fluidos-fluidos").fields
        if f.name == "data_conclusao_poco"
    )
    assert "24/06/2103" in d.description
    d = next(
        f
        for f in contrato("amostras-rochas-fluidos-testemunhos").fields
        if f.name == "data_conclusao_poco"
    )
    assert "1-DEV-15A-ESS" in d.description and "2039" in d.description


@pytest.mark.parametrize("dataset_id", list(PROFUNDIDADES))
def test_profundidade_descreve_a_contagem_real_e_o_texto_irmao(
    dataset_id: str,
) -> None:
    colunas, _ = PROFUNDIDADES[dataset_id]
    campos = {f.name: f for f in contrato(dataset_id).fields}
    for coluna in colunas:
        d = campos[coluna].description
        assert "sentinelas" in d and "cast_nulls" in d and "milhar" in d
        assert f"texto_{coluna}" in d
        irma = campos[f"texto_{coluna}"]
        assert irma.tipo == "string" and not irma.nome_na_fonte
        assert f"descricao_{coluna}" in irma.description  # o nome de antes
        assert "exatamente como a fonte o publica" in irma.description


@pytest.mark.parametrize(
    "dataset_id",
    ["amostras-rochas-fluidos-celulas", "amostras-rochas-fluidos-laminas"],
)
def test_profundidade_de_lamina_segue_texto_porque_e_intervalo(
    dataset_id: str,
) -> None:
    campo = next(
        f
        for f in contrato(dataset_id).fields
        if f.name == "descricao_profundidade_lamina"
    )
    assert campo.tipo == "string"
    assert "intervalo" in campo.description


def test_contagens_das_laminas_e_caixas_da_calha(tmp_path: Path) -> None:
    quadro = _linhas(
        "amostras-rochas-fluidos-laminas",
        quantidade_laminas_delgadas=["1", "-", "Não informado", "16"],
        quantidade_laminas_bioestratigraficas=["0", "-", "Não Informado", "243"],
    )
    destino = _escrever(tmp_path, "amostras-rochas-fluidos-laminas", quadro)
    tabela = scan_dataset(destino).collect()
    assert tabela["quantidade_laminas_delgadas"].to_list() == [1, None, None, 16]
    assert tabela["quantidade_laminas_bioestratigraficas"].dtype == pl.Int32
    assert tabela["quantidade_laminas_bioestratigraficas"].to_list() == [
        0,
        None,
        None,
        243,
    ]
    assert _cast_nulls(destino) == {}

    quadro = _linhas(
        "amostras-rochas-fluidos-calha", quantidade_caixas=["18", "#REF!", "7"]
    )
    (tmp_path / "c").mkdir()
    destino = _escrever(tmp_path / "c", "amostras-rochas-fluidos-calha", quadro)
    caixas = scan_dataset(destino).collect()["quantidade_caixas"]
    assert caixas.to_list() == [18, None, 7]


def test_volume_do_acervo_e_numero_com_virgula(tmp_path: Path) -> None:
    quadro = _linhas(
        "acervo-dados-tecnicos",
        volume_dados=[
            "0",
            "520,7065",
            "42051,0372",
            "Não informado",
            "(não informado)",
        ],
    )
    destino = _escrever(tmp_path, "acervo-dados-tecnicos", quadro)
    volume = scan_dataset(destino).collect()["volume_dados"]
    assert volume.dtype == pl.Float64
    assert volume.to_list() == [0.0, 520.7065, 42051.0372, None, None]
    assert _cast_nulls(destino) == {}


#: Colunas que ainda não têm parser no motor (ou cujo valor real é misto demais) e
#: seguem texto, com o motivo na descrição do contrato: uma mudança aqui é decisão.
SEGUEM_TEXTO = [
    ("fiscalizacao-conteudo-local", "compromisso_cl_area_1"),  # * é legenda com sentido
    ("rodadas", "descricao_conteudo_local_exploracao"),  # Definido no edital
    ("rodadas", "descricao_data_aprovacao"),  # mais de uma data na célula
    ("pdi", "descricao_data_publicacao"),  # mais de uma data na célula
    ("amostras-rochas-fluidos-celulas", "descricao_profundidade_lamina"),  # intervalo
    ("amostras-rochas-fluidos-laminas", "descricao_profundidade_lamina"),  # intervalo
    ("acervo-dados-tecnicos", "latitude_base_graus_minutos_segundos"),  # -12:29:43,653
    ("pmqc", "resultado_ensaio"),  # número e texto na mesma coluna
]


@pytest.mark.parametrize(("dataset_id", "coluna"), SEGUEM_TEXTO)
def test_coluna_sem_parser_segue_texto_e_diz_o_motivo(
    dataset_id: str, coluna: str
) -> None:
    campo = next(f for f in contrato(dataset_id).fields if f.name == coluna)
    assert campo.tipo == "string"
    assert campo.description and len(campo.description) > 20


#: Colunas em que a fonte mistura vírgula e ponto como decimal (``separador_decimal =
#: "ambos"``): uma mudança aqui é decisão, com evidência no bruto. As demais declaram
#: o único separador que o dado real usa (a vírgula com ponto de milhar raro, ou o
#: ponto).
SEPARADOR_AMBOS = {
    # três CSV com ponto decimal (2023-08, 2023-10, 2024-07); os outros, vírgula
    ("blocos-contrato", "area"),
    # 2017 usa ponto com seis casas e os demais anos, vírgula
    ("movimentacao-derivados-liquidos-vendas-historico", "quantidade_produto"),
    # frações de destilados: 20.1% e 20,1% na mesma coluna (336.868 com ponto e 392.463
    # com vírgula em ``ppg``); nenhuma tem milhar
    *{
        (dataset_id, f"fracao_volume_destilados_{faixa}")
        for dataset_id in DESTILADOS
        for faixa in ("leves", "medios", "pesados")
    },
}


def test_separador_ambos_so_onde_a_fonte_mistura() -> None:
    achados = {
        (dataset_id, campo.name)
        for dataset_id in DATASETS
        for campo in contrato(dataset_id).fields
        if campo.separador_decimal == "ambos"
    }
    assert achados == SEPARADOR_AMBOS


def test_volume_de_distribuidores_le_milhar_com_ponto_e_decimal_com_virgula(
    tmp_path: Path,
) -> None:
    # Ofício SDL 3700: Gasolina A escrita 10.500 (dez mil e quinhentos m³, igual ao
    # VOLUME 10500); outras linhas escrevem 96,459 e 1688,75
    quadro = _linhas(
        "distribuidores",
        volume_contratado=["10500", "96,459", "1688,75"],
        volume_gasolina_a=["10.500", "0", "1688,75"],
        volume_oleo_diesel_a_s10=["0", "96,459", "30.307"],
    )
    destino = _escrever(tmp_path, "distribuidores", quadro)
    tabela = scan_dataset(destino).collect()
    assert tabela["volume_contratado"].to_list() == [10500.0, 96.459, 1688.75]
    assert tabela["volume_gasolina_a"].to_list() == [10500.0, 0.0, 1688.75]
    assert tabela["volume_oleo_diesel_a_s10"].to_list() == [0.0, 96.459, 30307.0]
    assert _cast_nulls(destino) == {}


@pytest.mark.parametrize(
    ("dataset_id", "coluna", "bruto"),
    [
        ("incidentes", "latitude", ["-25.877", "-24.150622222222218", "1.0E-9"]),
        ("pmqc", "longitude", ["-47.611", "-49.23004834", "-34"]),
        ("tancagem", "capacidade_tancagem", ["518.576", "5144.2", "30"]),
    ],
)
def test_coluna_so_com_ponto_decimal_declara_ponto(
    dataset_id: str,
    coluna: str,
    bruto: list[str],
    tmp_path: Path,
) -> None:
    campo = next(f for f in contrato(dataset_id).fields if f.name == coluna)
    assert campo.separador_decimal == "."
    quadro = _linhas(dataset_id, **{coluna: bruto})
    destino = _escrever(tmp_path, dataset_id, quadro)
    valores = scan_dataset(destino).collect()[coluna].to_list()
    assert valores == [float(v) for v in bruto]
    assert _cast_nulls(destino) == {}


def test_volume_do_acervo_declara_megabytes_confirmados_pelo_promar() -> None:
    campo = next(
        f for f in contrato("acervo-dados-tecnicos").fields if f.name == "volume_dados"
    )
    assert campo.unidade == "MB"
    # a fonte não declara a unidade: a descrição diz de onde ela vem
    assert "não declara a unidade" in campo.description
    assert "PROMAR" in campo.description
    assert "GB" in campo.description
    assert "mediana de 1.000" in campo.description
    assert "Hipótese" not in campo.description


@pytest.mark.parametrize(
    ("dataset_id", "coluna", "bruto", "esperado"),
    [
        ("preco_referencia_gn", "competencia", "42370", "2016-01-01"),
        ("preco_referencia_petroleo", "competencia", "42370", "2016-01-01"),
        ("producao-zona", "competencia", "01/09/2026", "2026-09-01"),
        ("tancagem", "data_retrato", "2023-12-04", "2023-12-04"),
    ],
)
def test_coluna_de_data_renomeada_sai_com_o_nome_novo(
    dataset_id: str, coluna: str, bruto: str, esperado: str, tmp_path: Path
) -> None:
    nomes = [f.name for f in contrato(dataset_id).fields]
    assert coluna in nomes
    assert "data_referencia" not in nomes
    quadro = _linhas(dataset_id, **{coluna: [bruto]})
    destino = _escrever(tmp_path, dataset_id, quadro)
    resultado = scan_dataset(destino).collect()
    assert coluna in resultado.columns
    assert "data_referencia" not in resultado.columns
    assert str(resultado[coluna].to_list()[0]) == esperado
    assert _cast_nulls(destino) == {}
