"""Parquet tipado pelo contrato de colunas: nomes, tipos e falhas de cast."""

from __future__ import annotations

import json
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


def _primeiro(formato: Any) -> str:
    return formato if isinstance(formato, str) else formato[0]


def _exemplo(campo: Any) -> str:
    """Um texto que o campo do contrato converte, na grafia da fonte."""
    tipo = campo.tipo
    if tipo == "string":
        return "texto"
    if tipo in ("int32", "int64"):
        return "7"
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
    ).write_polars(quadro, bruto, contract=contract)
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
    assert contract.version == 2
    assert contract.colunas_extras == "erro"
    contract.check_definition()
    for campo in contract.fields:
        assert campo.description and campo.description.endswith("."), campo.name
        assert len(campo.name) <= 63
        assert campo.nome_na_fonte, campo.name
    # os numéricos declaram o separador decimal: o modo automático falha em 1.234
    for campo in contract.fields:
        if campo.tipo in ("float64", "int32", "int64") or campo.tipo.startswith(
            "decimal"
        ):
            if campo.tipo in ("float64",) or campo.tipo.startswith("decimal"):
                assert campo.separador_decimal in (",", ".", "ambos"), campo.name


@pytest.mark.parametrize("dataset_id", DATASETS)
def test_parquet_tipado_de_cada_dataset(dataset_id: str, tmp_path: Path) -> None:
    contract = contrato(dataset_id)
    quadro = pl.DataFrame({c.nome_na_fonte[0]: [_exemplo(c)] for c in contract.fields})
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
