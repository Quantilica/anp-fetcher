"""Tests for anp_fetcher.reader."""

import datetime as dt
import json
import zipfile
from pathlib import Path

import polars as pl
import pytest

from anp_fetcher.reader import (
    DroppedRowsError,
    decompress,
    normalize_dtypes,
    parse_filename,
    provenance_metadata,
    read_csv,
    read_excel,
    read_file,
    write_parquet,
)


def test_parse_filename_static():
    meta = parse_filename(Path("/data/anp/ie/ie-m3@20260529.xlsx"))
    assert meta["base_id"] == "ie-m3"
    assert meta["year"] is None
    assert meta["part"] is None
    assert meta["partition"] is None
    assert meta["modification"] == 20260529
    assert meta["ext"] == "xlsx"


def test_parse_filename_annual():
    meta = parse_filename(Path("vendas-municipais-asfalto_2020@20260101.xls"))
    assert meta["base_id"] == "vendas-municipais-asfalto"
    assert meta["year"] == 2020
    assert meta["part"] is None
    assert meta["partition"] == "2020"
    assert meta["modification"] == 20260101


def test_parse_filename_monthly():
    meta = parse_filename(Path("shpc-ca_2025-05@20250601.csv"))
    assert meta["base_id"] == "shpc-ca"
    assert meta["year"] == 2025
    assert meta["part"] == 5
    assert meta["partition"] == "2025-05"
    assert meta["ext"] == "csv"


def test_parse_filename_semestral():
    meta = parse_filename(Path("producao-terra-s1_2010-01@20260101.csv"))
    assert meta["base_id"] == "producao-terra-s1"
    assert meta["year"] == 2010
    assert meta["part"] == 1
    assert meta["partition"] == "2010-01"


def test_parse_filename_unrecognized():
    meta = parse_filename(Path("arquivo_estranho.csv"))
    assert meta["base_id"] == "arquivo_estranho"
    assert meta["partition"] is None
    assert meta["modification"] is None


def test_normalize_dtypes(tmp_path):
    df = pl.DataFrame(
        {
            "Valor de Venda": ["1.234,56", "2,5", "  "],
            "Municipio": ["  SAO PAULO ", "  RIO  ", "  SP  "],
            "Ano": [2020, 2021, 2022],
        }
    )
    spec = {"numeric_columns": ["Valor de Venda"]}
    out = normalize_dtypes(df, spec)
    assert out["Valor de Venda"].dtype == pl.Float64
    assert out["Valor de Venda"].to_list() == [1234.56, 2.5, None]
    assert out["Municipio"].dtype == pl.Utf8
    assert out["Municipio"].to_list() == ["SAO PAULO", "RIO", "SP"]
    assert out["Ano"].dtype == pl.Int64


def test_normalize_dtypes_rejects_unparsable_number():
    df = pl.DataFrame({"VENDAS": ["10,5", "abc"]})
    with pytest.raises(ValueError, match="VENDAS"):
        normalize_dtypes(df, {"numeric_columns": ["VENDAS"]})


def test_normalize_dtypes_dates():
    df = pl.DataFrame({"Data da Coleta": ["03/01/2019", " 31/12/2019 ", ""]})
    out = normalize_dtypes(df, {"date_columns": {"Data da Coleta": "%d/%m/%Y"}})
    assert out["Data da Coleta"].dtype == pl.Date
    assert out["Data da Coleta"].to_list() == [
        dt.date(2019, 1, 3),
        dt.date(2019, 12, 31),
        None,
    ]


def test_normalize_dtypes_rejects_unparsable_date():
    df = pl.DataFrame({"Data da Coleta": ["2019-01-03"]})
    with pytest.raises(ValueError, match="Data da Coleta"):
        normalize_dtypes(df, {"date_columns": {"Data da Coleta": "%d/%m/%Y"}})


def test_read_csv_comma_separated_file_in_semicolon_group(tmp_path):
    path = tmp_path / "vendas-biodiesel-b100-m3.csv"
    path.write_text(
        "Mês/Ano,Região Origem,Região Destino,Vendas de Biodiesel\n"
        '08/2026,SUL,NORTE,"2243,443"\n',
        encoding="utf-8",
    )
    df = read_csv(path, {"separator": ";"})
    assert df.columns == [
        "Mês/Ano",
        "Região Origem",
        "Região Destino",
        "Vendas de Biodiesel",
    ]
    assert df["Vendas de Biodiesel"][0] == "2243,443"


def test_read_csv_utf8(tmp_path):
    path = tmp_path / "dados.csv"
    path.write_text("produto;valor\nGasolina;5,49\nEtanol;4,12\n", encoding="utf-8")
    df = read_csv(path, {"separator": ";", "encoding": "utf-8"})
    assert df.shape == (2, 2)
    # com infer_schema_length=0 o decimal vírgula permanece String no raw;
    # a conversão tipada é responsabilidade de normalize_dtypes (numeric_columns)
    assert df["valor"].dtype == pl.Utf8
    assert df["valor"][0] == "5,49"


def test_read_csv_latin1_fallback(tmp_path):
    path = tmp_path / "dados.csv"
    path.write_bytes("produto;valor\nGasolina;5,49\n".encode("latin-1"))
    df = read_csv(path, {})  # encoding None -> fallback latin-1
    assert df.shape == (1, 2)
    assert df["produto"][0] == "Gasolina"


def test_read_excel_single_sheet(tmp_path):
    import openpyxl

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Dados"
    ws.append(["ano", "valor"])
    ws.append([2020, 10.5])
    path = tmp_path / "dados.xlsx"
    wb.save(path)
    df = read_excel(path, {})
    assert isinstance(df, pl.DataFrame)
    assert df.shape == (1, 2)


def test_read_excel_all_sheets(tmp_path):
    import openpyxl

    wb = openpyxl.Workbook()
    ws1 = wb.active
    ws1.title = "Abas_2020"
    ws1.append(["ano", "valor"])
    ws1.append([2020, 10.5])
    ws2 = wb.create_sheet("Abas_2021")
    ws2.append(["ano", "valor"])
    ws2.append([2021, 20.5])
    path = tmp_path / "multi.xlsx"
    wb.save(path)
    frames = read_excel(path, {"sheet": "all"})
    assert isinstance(frames, dict)
    assert set(frames) == {"Abas_2020", "Abas_2021"}
    assert frames["Abas_2020"].shape == (1, 2)


def test_decompress_zip(tmp_path):
    raw = tmp_path / "producao-poco_2005@20260101.zip"
    inner = tmp_path / "producao_poco_2005.xls"
    inner.write_bytes(b"\xd0\xcf\x11\xe0 fake-xls")
    with zipfile.ZipFile(raw, "w") as zf:
        zf.write(inner, "producao_poco_2005.xls")
    extracted = decompress(raw, tmp_path / "saida")
    assert extracted.suffix == ".xls"
    assert extracted.exists()


def test_provenance_metadata(tmp_path):
    raw = tmp_path / "dados.csv"
    raw.write_text("a;b\n1;2\n")
    manifest = tmp_path / "dados.csv.manifest.json"
    manifest.write_text(
        json.dumps(
            {
                "source_id": "anp",
                "dataset_id": "shpc-ca",
                "url": "https://example.org/x.csv",
                "sha256": "abc123",
                "fetched_at": "2026-01-01T00:00:00Z",
                "producer": "anp-fetcher",
            }
        )
    )
    meta = provenance_metadata(raw)
    assert meta["quantilica.dataset_id"] == "shpc-ca"
    assert meta["quantilica.origin_sha256"] == "abc123"


def test_provenance_metadata_missing(tmp_path):
    raw = tmp_path / "dados.csv"
    raw.write_text("a;b\n")
    assert provenance_metadata(raw) == {}


def test_write_parquet(tmp_path):
    df = pl.DataFrame({"a": [1, 2], "b": ["x", "y"]})
    target = tmp_path / "out" / "dados@20260101.parquet"
    result = write_parquet(df, target)
    assert result.exists()
    read = pl.read_parquet(target)
    assert read.shape == (2, 2)


@pytest.mark.parametrize("name", ["shpc-ca_2014-01.csv", "shpc-ca_2023-01.zip"])
def test_read_file_zip(tmp_path, name):
    path = tmp_path / name
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr(
            "Preços semestrais - AUTOMOTIVOS_2014.01.csv",
            "produto;valor\nGasolina;5,49\n",
        )
    df = read_file(path, {"separator": ";", "encoding": "utf-8"})
    assert df.shape == (1, 2)
    assert df["valor"][0] == "5,49"


def test_read_file_zip_anual_com_varios_csv(tmp_path):
    """ZIP anual do PMQC: um CSV (e um JSON gêmeo) por mês; só os CSV entram."""
    zpath = tmp_path / "pmqc-csv_2024@20261105.zip"
    with zipfile.ZipFile(zpath, "w") as zf:
        zf.writestr("2024/PMQC_2024_02.csv", "DataColeta;Produto\n2024-02-01;B\n")
        zf.writestr("2024/PMQC_2024_02.json", '{"UF": {}}')
        zf.writestr("2024/PMQC_2024_01.csv", "DataColeta;Produto\n2024-01-01;A\n")
        zf.writestr("2024/PMQC_2024_01.json", '{"UF": {}}')
    df = read_file(zpath, {"separator": ";", "infer_schema_length": 0})
    assert df.columns == ["DataColeta", "Produto"]
    assert df["Produto"].to_list() == ["A", "B"]  # em ordem de nome


# --- leitura tolerante: linhas cortadas são contadas e o excesso é erro ---------


def test_read_csv_poucas_linhas_cortadas_avisam_com_contagem(tmp_path, caplog):
    path = tmp_path / "dados.csv"
    path.write_text("a;b\n1;2;3\n" + "7;8\n" * 299)  # 1 de 300 (0,3%)
    with caplog.at_level("WARNING", logger="anp_fetcher.reader"):
        df = read_csv(path, {})
    assert df.shape == (300, 2)
    mensagens = [r.getMessage() for r in caplog.records]
    assert any("1 de 300 linhas" in m and "dados.csv" in m for m in mensagens)


def test_read_csv_acima_de_1_por_cento_cortado_e_erro_do_arquivo(tmp_path):
    path = tmp_path / "dados.csv"
    path.write_text("a;b\n" + "1;2;3\n" * 5 + "7;8\n" * 95)  # 5%
    with pytest.raises(DroppedRowsError, match="5 de 100 linhas.*cabeçalho de 2"):
        read_csv(path, {})


def test_read_csv_separador_sobrando_no_fim_nao_perde_nada_nem_falha(tmp_path, caplog):
    path = tmp_path / "dados.csv"
    path.write_text("a;b\n" + "1;2;\n" * 50)  # campo a mais, vazio, em 100% das linhas
    with caplog.at_level("WARNING", logger="anp_fetcher.reader"):
        df = read_csv(path, {})
    assert df.shape == (50, 2)
    assert not [r for r in caplog.records if "linhas (" in r.getMessage()]


def test_read_csv_sem_linha_longa_nao_conta_nada(tmp_path, caplog):
    path = tmp_path / "dados.csv"
    path.write_text("a;b\n1;2\n3;4\n")
    with caplog.at_level("WARNING", logger="anp_fetcher.reader"):
        read_csv(path, {})
    assert not caplog.records
