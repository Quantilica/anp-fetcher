"""Defeitos de formato de arquivo: fim de linha, linhas vazias, colchetes, tancagem."""

from __future__ import annotations

from pathlib import Path

import pytest

pl = pytest.importorskip("polars")
pytest.importorskip("fastexcel")
xlsxwriter = pytest.importorskip("xlsxwriter")

from anp_fetcher.reader import (  # noqa: E402
    QualityReport,
    _cr_only,
    collect_notes,
    normalize_dtypes,
    read_csv,
    read_file,
)
from anp_fetcher.wrangling import spec_for  # noqa: E402

LINHAS = ["Bloco;Contrato;Operador", "A-1;A-1_R1;Petrobras", "B-2;B-2_R1;Shell"]


def _bytes(path: Path, text: str, eol: str) -> Path:
    path.write_bytes(text.replace("\n", eol).encode("latin-1"))
    return path


# --- fim de linha só com CR -------------------------------------------------------


def test_csv_so_com_cr_le_as_linhas(tmp_path: Path) -> None:
    # como prorrogacoes-708_2024-05: CR entre as linhas e um CRLF no fim
    texto = "\r".join(LINHAS) + "\r;;\r\n"
    path = tmp_path / "p.csv"
    path.write_bytes(texto.encode("latin-1"))
    df = read_csv(path, spec_for("prorrogacoes-708"))
    assert df.columns == ["Bloco", "Contrato", "Operador"]
    assert df.rows() == [("A-1", "A-1_R1", "Petrobras"), ("B-2", "B-2_R1", "Shell")]


@pytest.mark.parametrize("eol", ["\n", "\r\n"])
def test_eol_usual_segue_como_esta(tmp_path: Path, eol: str) -> None:
    path = _bytes(tmp_path / "p.csv", "\n".join(LINHAS) + "\n", eol)
    assert read_csv(path, {}).height == 2


def test_crlf_com_um_cr_solto_no_fim_nao_e_so_cr(tmp_path: Path) -> None:
    # tancagem_2022-08, shpc-diesel-gnv_2023-10: CRLF e um CR a mais no fim
    path = tmp_path / "p.csv"
    path.write_bytes(("\r\n".join(LINHAS) + "\r\n\r").encode("latin-1"))
    df = read_csv(path, {})
    assert df.height == 2
    assert df["Operador"].to_list() == ["Petrobras", "Shell"]


def test_csv_so_com_cr_em_utf16(tmp_path: Path) -> None:
    path = tmp_path / "p.csv"
    path.write_bytes(("\r".join(LINHAS) + "\r").encode("utf-16"))
    assert read_csv(path, {}).height == 2


# --- linhas totalmente vazias -----------------------------------------------------


def test_csv_descarta_linhas_vazias_e_conta(tmp_path: Path) -> None:
    path = tmp_path / "p.csv"
    path.write_text("a;b;c\n1;x;y\n;;\n  ; ;\n2;;\n;;\n", encoding="utf-8")
    with collect_notes() as notes:
        df = read_csv(path, {})
    assert df.rows() == [("1", "x", "y"), ("2", None, None)]
    assert notes == ["3 de 5 linhas totalmente vazias descartadas"]


def test_csv_sem_linha_vazia_nao_avisa(tmp_path: Path) -> None:
    path = tmp_path / "p.csv"
    path.write_text("a;b\n1;2\n", encoding="utf-8")
    with collect_notes() as notes:
        assert read_csv(path, {}).height == 1
    assert notes == []


def test_csv_tipado_so_com_marcador_nao_e_linha_vazia(tmp_path: Path) -> None:
    # ``-`` numa coluna numérica é sentinela contada, não ausência de linha
    path = tmp_path / "p.csv"
    path.write_text("a;v\nx;1,5\n;-\n;\n", encoding="utf-8")
    spec = {**spec_for("shpc-ca"), "numeric_columns": ["v"], "date_columns": {}}
    with collect_notes() as notes:
        df = read_csv(path, spec)
    assert df["v"].to_list() == ["1,5", "-"]
    assert notes == ["1 de 3 linhas totalmente vazias descartadas"]


def test_planilha_descarta_linhas_vazias(tmp_path: Path) -> None:
    path = tmp_path / "x.xlsx"
    book = xlsxwriter.Workbook(str(path))
    sheet = book.add_worksheet()
    for i, row in enumerate([["a", "b"], [1, 2], [None, None], ["  ", None], [3, 4]]):
        for j, value in enumerate(row):
            if value is not None:
                sheet.write(i, j, value)
    book.close()
    with collect_notes() as notes:
        df = read_file(path, {})
    assert df.height == 2
    assert notes == ["1 de 3 linhas totalmente vazias descartadas"]  # a só com espaços


def test_largo_por_dia_nao_perde_linha(tmp_path: Path) -> None:
    # ``wide_dates`` guarda a linha com todos os dias vazios (valor nulo)
    path = tmp_path / "movimentacao-gn_2026-02.csv"
    dias = [f"{d:02d}/02/2026" for d in range(1, 29)]
    ids = spec_for("movimentacao-gn")["wide_dates"]["ids"]
    cab = ";".join([*ids, "Nome da Variável", *dias])
    linha = ";".join([*(["x"] * len(ids)), "Volume Realizado (mil m³)", *([""] * 28)])
    path.write_text(f"{cab}\n{linha}\n", encoding="utf-8")
    df = read_file(path, spec_for("movimentacao-gn"))
    assert df.height == 28
    assert df["valor"].null_count() == 28


# --- colchetes no nome da coluna --------------------------------------------------


def test_colchetes_em_volta_do_nome_inteiro_saem(tmp_path: Path) -> None:
    path = tmp_path / "p.csv"
    path.write_text(
        "[SIGLA DA INSTALAÇÃO];[NOME];Vazão [m³];[];[a] [b]\n1;2;3;4;5\n",
        encoding="utf-8",
    )
    df = read_csv(path, {})
    assert df.columns == ["SIGLA DA INSTALAÇÃO", "NOME", "Vazão [m³]", "[]", "[a] [b]"]


def test_colchetes_nao_duplicam_nome(tmp_path: Path) -> None:
    path = tmp_path / "p.csv"
    path.write_text("[A];A\n1;2\n", encoding="utf-8")
    assert read_csv(path, {}).columns == ["A", "A_2"]


# --- linha inteira entre aspas ----------------------------------------------------


def test_linha_inteira_entre_aspas_vira_colunas(tmp_path: Path) -> None:
    path = tmp_path / "p.csv"
    path.write_text(
        "Data,Nome,Uf,Municipio,Volume\n"
        + "2022-06-01,ACME,SP,CAMPINAS,10\n" * 5
        + '"2022-06-01,""D\'PADUA - DESTILACAO, PRODUCAO"",PB,RIO TINTO,3000"\n'
        "2022-06-01,OUTRA,MT,SORRISO,5\n",
        encoding="utf-8",
    )
    df = read_csv(path, {"separator": ","})
    assert df.height == 7
    assert df["Nome"].to_list()[5:] == ["D'PADUA - DESTILACAO, PRODUCAO", "OUTRA"]
    assert df["Volume"].to_list()[5:] == ["3000", "5"]
    assert df["Uf"].null_count() == 0


CAB_ASPAS = "Data,Nome,Uf,Municipio,Volume\n"


def _embrulhada(i: int) -> str:
    return f'"2022-06-01,""EMPRESA {i}, FILIAL"",PB,RIO TINTO,{i}"\n'


@pytest.mark.parametrize("boas", [0, 3])
def test_linhas_entre_aspas_com_pouca_linha_bem_formada(
    tmp_path: Path, boas: int
) -> None:
    """Separar a linha inteira não precisa do perfil das colunas."""
    path = tmp_path / "p.csv"
    path.write_text(
        CAB_ASPAS
        + "2022-06-01,ACME,SP,CAMPINAS,10\n" * boas
        + "".join(_embrulhada(i) for i in range(10)),
        encoding="utf-8",
    )
    with collect_notes() as notes:
        df = read_csv(path, {"separator": ","})
    assert df.height == boas + 10
    assert df["Uf"].null_count() == 0
    assert df["Nome"].to_list()[boas:] == [f"EMPRESA {i}, FILIAL" for i in range(10)]
    assert notes == []


def test_linha_entre_aspas_de_largura_errada_avisa(tmp_path: Path) -> None:
    path = tmp_path / "p.csv"
    path.write_text(
        CAB_ASPAS
        + "2022-06-01,ACME,SP,CAMPINAS,10\n" * 6
        + '"2022-06-01,ACME,SP"\n' * 2,
        encoding="utf-8",
    )
    with collect_notes() as notes:
        df = read_csv(path, {"separator": ","})
    assert df.height == 8  # nada se perde
    assert len(notes) == 1
    assert "2 linha(s)" in notes[0] and "primeira coluna" in notes[0]


def test_cr_dentro_de_aspas_num_arquivo_crlf_nao_reescreve_o_texto(
    tmp_path: Path,
) -> None:
    linhas = [f'{i};"um\rdois\rtres {i}";x' for i in range(4)]
    path = tmp_path / "p.csv"
    path.write_bytes(("a;b;c\r\n" + "\r\n".join(linhas) + "\r\n").encode("latin-1"))
    assert not _cr_only(path)
    df = read_csv(path, {})
    assert df["b"].to_list() == [f"um\rdois\rtres {i}" for i in range(4)]


# --- tancagem ---------------------------------------------------------------------

TANCAGEM = [
    "Data",
    "NomeEmpresarial",
    "Uf",
    "Municipio",
    "Cnpj",
    "CodInstalacao",
    "Segmento",
    "DetalheInstalacao",
    "Tag",
    "TipoDaUnidade",
    "GrupoDeProdutos",
    "TancagemM3",
]


def _tancagem_xlsx(path: Path) -> Path:
    """Como ``tancagem_2022-10``: linha em branco no topo e colunas intercaladas."""
    book = xlsxwriter.Workbook(str(path))
    sheet = book.add_worksheet()
    data = book.add_format({"num_format": "yyyy-mm-dd"})
    from datetime import datetime

    for j, name in enumerate(TANCAGEM):
        sheet.write(1, 2 * j, name)  # cabeçalho na linha 1, colunas alternadas vazias
    for i in range(3):
        sheet.write_datetime(2 + i, 0, datetime(2022, 10, 3), data)
        for j, value in enumerate(
            ["ACME", "SP", "CAMPINAS", "43544287000123", 1066748]
        ):
            sheet.write(2 + i, 2 * (j + 1), value)
        for j, value in enumerate(["TRR", "EXCLUSIVA", f"TQ {i}", "TANQUE", "DERIV"]):
            sheet.write(2 + i, 2 * (j + 6), value)
        sheet.write(2 + i, 2 * 11, 20 + i)
    book.close()
    return path


def test_tancagem_planilha_com_linha_em_branco_no_topo(tmp_path: Path) -> None:
    spec = spec_for("tancagem")
    with collect_notes() as notes:
        df = read_file(_tancagem_xlsx(tmp_path / "tancagem_2022-10.xlsx"), spec)
    assert df.columns == TANCAGEM
    assert df.height == 3
    out = normalize_dtypes(df, spec, report=QualityReport())
    assert out.schema["Data"] == pl.Date
    assert out.schema["TancagemM3"] == pl.Float64
    assert out["TancagemM3"].to_list() == [20.0, 21.0, 22.0]
    assert not [c for c in df.columns if c.startswith("__UNNAMED")]
    assert notes == []


def test_tancagem_csv_e_planilha_tem_o_mesmo_esquema(tmp_path: Path) -> None:
    spec = spec_for("tancagem")
    csv = tmp_path / "tancagem_2022-09.csv"
    csv.write_text(
        ",".join(TANCAGEM)
        + "\n2022-09-01,ACME,SP,CAMPINAS,43544287000123,1,TRR,EXCLUSIVA,"
        + "TQ 1,TANQUE,D,20\n",
        encoding="utf-8",
    )
    a = normalize_dtypes(read_file(csv, spec), spec)
    b = normalize_dtypes(
        read_file(_tancagem_xlsx(tmp_path / "tancagem_2022-10.xlsx"), spec), spec
    )
    assert a.schema == b.schema


def test_tancagem_data_em_dois_formatos(tmp_path: Path) -> None:
    spec = spec_for("tancagem")
    csv = tmp_path / "tancagem_2026-09.csv"
    csv.write_text(
        ";".join(TANCAGEM)
        + "\n30/09/2026;ACME;SP;CAMPINAS;4,35443E+13;1;TRR;EXCLUSIVA;"
        + "TQ 1;TANQUE;D;20\n",
        encoding="utf-8",
    )
    df = normalize_dtypes(read_file(csv, spec), spec)
    assert df["Data"].to_list()[0].isoformat() == "2026-09-30"


def test_data_de_planilha_com_hora_zerada_so_aceita_meia_noite() -> None:
    spec = {"date_columns": {"d": "%Y-%m-%d"}}
    df = pl.DataFrame({"d": ["2022-10-03 00:00:00"]})
    assert normalize_dtypes(df, spec)["d"].to_list()[0].isoformat() == "2022-10-03"
    with pytest.raises(ValueError, match="não convertido"):
        normalize_dtypes(pl.DataFrame({"d": ["2022-10-03 13:00:00"]}), spec)


# --- pdi-prh (override por arquivo) -----------------------------------------------

PRH = (
    "Aportes realizados pelas Petrolíferas no PRH-ANP - Cláusula PD&I ;;;\r\n"
    ";Ano/Aporte;;\r\n"
    "Empresa;2019;2020;Total por Empresa\r\n"
    "CNODC;R$ -   ;R$ 750.000,00;R$ 750.000,00\r\n"
    "CNOOC;;R$ 1.500.000,00;R$ 1.500.000,00\r\n"
    "Total Aportado / Ano;R$ -   ;R$ 2.250.000,00;R$ 2.250.000,00\r\n"
)


def test_pdi_prh_cabecalho_com_anos_e_valores_em_reais(tmp_path: Path) -> None:
    path = tmp_path / "pdi-prh.csv"
    path.write_bytes(PRH.encode("latin-1"))
    spec = spec_for("pdi", "pdi-prh")
    report = QualityReport()
    df = normalize_dtypes(read_file(path, spec), spec, report=report)
    assert df.columns == ["Empresa", "2019", "2020", "Total por Empresa"]
    assert df.schema["2020"] == pl.Float64
    assert df["2020"].to_list() == [750000.0, 1500000.0, 2250000.0]
    assert df["2019"].to_list() == [None, None, None]  # ``R$ -`` e vazio
    assert report.columns["2019"].sentinels == {"-": 2}


def test_override_por_arquivo_nao_muda_o_resto_do_grupo() -> None:
    assert "header" not in spec_for("pdi")
    assert "header" not in spec_for("pdi", "pdi-projetos-rt-3-2015")
    assert spec_for("pdi", "pdi-prh")["header"] == {"anchor": r"^empresa$"}
