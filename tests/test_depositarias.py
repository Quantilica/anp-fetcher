"""Formulário de preços das depositárias: os 12 leiautes de colunas, num esquema só."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest

pl = pytest.importorskip("polars")

from anp_fetcher.depositarias import normalize_depositarias  # noqa: E402
from anp_fetcher.reader import read_file  # noqa: E402
from anp_fetcher.wrangling import spec_for  # noqa: E402

ESQUEMA = [
    "servico",
    "detalhes",
    "unidade",
    "valor",
    "valor_texto",
    "moeda",
    "valor_2",
    "valor_2_texto",
    "moeda_2",
    "valor_3",
    "valor_3_texto",
    "moeda_3",
]

TITULO = "FORMULÁRIO DE TARIFAÇÃO DE ATENDIMENTOS DAS SAAs 2024;;"

# O formulário de 2 a 3 colunas de serviço tem número, nome e detalhes.
DETALHE = "processamento de processo SAA; verificação de inventários"


def _ler(tmp_path: Path, texto: str) -> pl.DataFrame:
    """Grava o CSV com as linhas completadas até a largura do arquivo, como a fonte."""
    rows = list(csv.reader(io.StringIO(texto), delimiter=";"))
    width = max(len(r) for r in rows)
    path = tmp_path / "x.csv"
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, delimiter=";", lineterminator="\n")
        writer.writerows(r + [""] * (width - len(r)) for r in rows)
    spec = spec_for("amostras-rochas-fluidos", "arf-depositarias-2024")
    return read_file(path, spec)


def _linha(df: pl.DataFrame, servico: str) -> dict:
    achadas = df.filter(pl.col("servico") == servico)
    assert achadas.height == 1, (servico, df["servico"].to_list())
    return achadas.to_dicts()[0]


def _confere(linha: dict, **esperado: object) -> None:
    for chave, valor in esperado.items():
        assert linha[chave] == valor, (chave, linha)


def test_sem_o_override_do_arquivo_o_grupo_nao_normaliza() -> None:
    assert "normalizer" not in spec_for("amostras-rochas-fluidos")
    assert "normalizer" not in spec_for(
        "amostras-rochas-fluidos", "arf-consolidacao-2024"
    )
    assert spec_for("amostras-rochas-fluidos", "arf-depositarias-2031")["normalizer"]


# 1. SERVIÇOS / UNIDADE / VALOR (R$)   (214 arquivos)
def test_leiaute_1_servicos_unidade_valor_reais(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        f"""{TITULO}
SERVIÇOS;UNIDADE;VALOR (R$)
1. Amostra de Calha;;
Disponibilizar amostra na bancada;caixa;R$ 901
Coleta (obtenção) de amostras ;unidade;"1.234,56"
Perfuração;metro;Sob Consulta
""",
    )
    assert df.columns == ESQUEMA
    _confere(_linha(df, "1. Amostra de Calha"), unidade=None, valor=None, moeda=None)
    _confere(
        _linha(df, "Disponibilizar amostra na bancada"),
        unidade="caixa",
        valor=901.0,
        moeda="BRL",
        valor_texto=None,
    )
    _confere(_linha(df, "Coleta (obtenção) de amostras"), valor=1234.56, moeda="BRL")
    _confere(
        _linha(df, "Perfuração"), valor=None, valor_texto="Sob Consulta", moeda=None
    )


# 2. SERVIÇO / coluna_2 / Detalhes / UNIDADE / Valor unitário (R$)   (30)
def test_leiaute_2_numero_nome_detalhes(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        f"""{TITULO}
;;;;;
SERVIÇO;;Detalhes;UNIDADE;Valor unitário (R$)
;;;;incl. impostos
1.;Serviços administrativos;;;
1.1;Processamento e documentação de processo;"{DETALHE}";SAA;25 % valor serviços
1.2;Documentação do estado de amostra | calha;foto digital | peso;caixa;"96,60"
""",
    )
    assert df.columns == ESQUEMA
    _confere(_linha(df, "1. Serviços administrativos"), detalhes=None, valor=None)
    _confere(
        _linha(df, "1.1 Processamento e documentação de processo"),
        detalhes=DETALHE,
        unidade="SAA",
        valor=None,
        valor_texto="25 % valor serviços",
        moeda=None,
    )
    _confere(
        _linha(df, "1.2 Documentação do estado de amostra | calha"),
        detalhes="foto digital | peso",
        valor=96.6,
        moeda="BRL",
    )
    # o rótulo ``incl. impostos`` da linha de baixo do cabeçalho fica como texto
    assert df.filter(pl.col("valor_texto") == "incl. impostos").height == 1


# 3. SERVIÇO / coluna_2 / Detalhes / UNIDADE / Valores unitários (R$) / coluna_6   (10)
def test_leiaute_3_duas_colunas_de_preco_sem_iss_e_com_iss(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        f"""{TITULO}
SERVIÇO;;Detalhes;UNIDADE;Valores unitários (R$);
;;;;sem ISS;com ISS
1,;Serviços administrativos;;;;
1.2;Documentação | calha;foto digital;caixa;"92,00";"96,60"
""",
    )
    assert df.columns == ESQUEMA
    linha = _linha(df, "1.2 Documentação | calha")
    _confere(linha, valor=92.0, moeda="BRL", valor_2=96.6, moeda_2="BRL")
    # a coluna sem rótulo herda a moeda da anterior
    assert df.filter(pl.col("valor_texto") == "sem ISS")["valor_2_texto"].to_list() == [
        "com ISS"
    ]


# 4. SERVIÇO [Detalhes] / UNIDADE / coluna_3   (6): o serviço e o detalhe numa célula
def test_leiaute_4_servico_com_detalhe_entre_colchetes(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        """FORMULÁRIO DE TARIFAÇÃO  - Serviços e Custos 2022;;Solintec
;;Valores unitários (R$)
SERVIÇO  [Detalhes];UNIDADE;
;;
1. Serviços administrativos;;
"1.2 Documentação do estado de preservação | calha [foto digital (luz) | peso]";\
caixa;"96,60"
""",
    )
    assert df.columns == ESQUEMA
    linha = _linha(df, "1.2 Documentação do estado de preservação | calha")
    _confere(linha, detalhes="foto digital (luz) | peso", unidade="caixa", valor=96.6)
    # a moeda está no título acima do cabeçalho, não na coluna: fica nula
    assert linha["moeda"] is None
    _confere(_linha(df, "1. Serviços administrativos"), detalhes=None)


# 5. SERVIÇOS / UNIDADE / VALOR, com ``R$`` na célula   (2)
def test_leiaute_5_moeda_pelo_prefixo_da_celula(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        f"""Petrobras (SAA 2021);;
{TITULO}
SERVIÇOS;UNIDADE;VALOR
1. Amostra de Calha;;
Disponibilizar amostra na bancada;caixa; R$ 118,67
""",
    )
    _confere(_linha(df, "Disponibilizar amostra na bancada"), valor=118.67, moeda="BRL")


# 6. SERVIÇOS / UNIDADE / VALOR (USD)   (2)
def test_leiaute_6_valor_em_dolares(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        f"""{TITULO}
SERVIÇOS;UNIDADE;VALOR (USD)
1. Amostra de Calha;;
Disponibilizar amostra na bancada;caixa;na
Coleta;unidade;12,5
""",
    )
    _confere(
        _linha(df, "Disponibilizar amostra na bancada"),
        valor=None,
        valor_texto="na",
        moeda=None,
    )
    _confere(_linha(df, "Coleta"), valor=12.5, moeda="USD")


# 7. SERVIÇOS / UNIDADE / z   (2): rótulo sem sentido, sem moeda
def test_leiaute_7_rotulo_z_sem_moeda(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        f"""{TITULO}
SERVIÇOS;UNIDADE;z
1. Amostra de Calha;;
Disponibilizar amostra na bancada;caixa;122,78
""",
    )
    _confere(_linha(df, "Disponibilizar amostra na bancada"), valor=122.78, moeda=None)


# 8. SERVIÇO / Detalhes / UNIDADE / Valor unitário (R$) incl. impostos / coluna_5   (2)
def test_leiaute_8_cabecalho_com_uma_coluna_a_menos(tmp_path: Path) -> None:
    # o cabeçalho perdeu a coluna em branco: os rótulos ficam uma coluna à esquerda do
    # dado (número, nome, detalhes, unidade, valor)
    df = _ler(
        tmp_path,
        """FORMULÁRIO DE TARIFAÇÃO;Serviços e Custos 2024;;BW Energy;
SERVIÇO;Detalhes;UNIDADE;"Valor unitário (R$)
incl. impostos";
1.;Serviços administrativos;;;
1.2;Documentação | calha;foto digital (luz branca) | registro de peso;caixa;120,17
1.4;Documentação | plugue;foto digital | comprimento;amostra;86,21
1.5;Documentação | lâmina;foto digital (luz branca) | lâmina;lâmina;50,00
1.6;Documentação | outra;foto digital (luz branca);caixa;51,00
""",
    )
    assert df.columns == ESQUEMA
    linha = _linha(df, "1.2 Documentação | calha")
    _confere(
        linha,
        detalhes="foto digital (luz branca) | registro de peso",
        unidade="caixa",
        valor=120.17,
        moeda="BRL",
    )


# 9. SERVIÇOS / UNIDADE / VALOR / coluna_4   (2): dois preços sem rótulo de moeda
def test_leiaute_9_duas_colunas_de_preco_com_prefixo(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        """Petrobras (SAA 2021);;;Petrobras (SAA 2025);;
SERVIÇOS;UNIDADE;VALOR;;;
1. Amostra de Calha;;;;;
Disponibilizar amostra na bancada;caixa; R$ 118,67 ; R$ 143,34 ;;
""",
    )
    _confere(
        _linha(df, "Disponibilizar amostra na bancada"),
        valor=118.67,
        moeda="BRL",
        valor_2=143.34,
        moeda_2="BRL",
    )


# 10. SERVIÇOS / coluna_2 / Detalhes / UNIDADE / Valor unitário (R$)   (2)
def test_leiaute_10_servicos_no_plural_com_tres_colunas(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        f"""{TITULO}
SERVIÇOS;;Detalhes;UNIDADE;Valor unitário (R$)
;;;;incl. impostos
1.1;Processamento;"{DETALHE}";SAA;"1.234,56"
1.2;Documentação;foto;caixa;"96,60"
""",
    )
    _confere(
        _linha(df, "1.1 Processamento"), detalhes=DETALHE, valor=1234.56, moeda="BRL"
    )


# 11. SERVIÇOS / UNIDADE / VALOR 2018 (R$)   (1)
def test_leiaute_11_ano_no_rotulo_do_valor(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        f"""{TITULO}
SERVIÇOS;UNIDADE;VALOR 2018 (R$)
1. Amostra de Calha;;
Disponibilizar amostra na bancada;caixa; R$ 195,00
""",
    )
    _confere(_linha(df, "Disponibilizar amostra na bancada"), valor=195.0, moeda="BRL")


# 12. SERVIÇOS / UNIDADE / VALOR (R$) / VALOR (R$)_2 / VALOR 2020 (R$)   (1)
def test_leiaute_12_tres_colunas_de_preco(tmp_path: Path) -> None:
    df = _ler(
        tmp_path,
        f"""{TITULO};;;
SERVIÇOS;UNIDADE;VALOR (R$);VALOR (R$);VALOR 2020 (R$);;
1. Amostra de Calha;;;;;;
Disponibilizar amostra na bancada;caixa;R$ 68,97;R$ 28,51;R$ 97,48;;
""",
    )
    _confere(
        _linha(df, "Disponibilizar amostra na bancada"),
        valor=68.97,
        valor_2=28.51,
        valor_3=97.48,
        moeda="BRL",
        moeda_2="BRL",
        moeda_3="BRL",
    )


def test_o_esquema_e_o_mesmo_em_todos_os_leiautes(tmp_path: Path) -> None:
    um = _ler(tmp_path, f"{TITULO}\nSERVIÇOS;UNIDADE;VALOR (R$)\nx;caixa;1,5\n")
    tres = _ler(
        tmp_path,
        f"{TITULO}\nSERVIÇOS;UNIDADE;VALOR (R$);VALOR (R$);VALOR (R$)\nx;caixa;1;2;3\n",
    )
    assert um.schema == tres.schema
    assert um.schema["valor"] == pl.Float64
    assert um.schema["moeda_3"] == pl.String


@pytest.mark.parametrize(
    ("celula", "valor", "texto", "moeda"),
    [
        ("96,60", 96.6, None, None),
        ("R$ 1.234,56", 1234.56, None, "BRL"),
        ("R$ 1,300.00", 1300.0, None, "BRL"),
        ("$1.374,57", 1374.57, None, None),
        ("US$ 12,50", 12.5, None, "USD"),
        ("122.78", 122.78, None, None),
        ("US$ 1,300", 1300.0, None, "USD"),
        ("US$ 1,300.50", 1300.5, None, "USD"),
        ("US$ 1.234,56", 1234.56, None, "USD"),
        ("R$ 1,300", 1.3, None, "BRL"),
        ("R$ -", None, "R$ -", None),
        ("25 % valor serviços", None, "25 % valor serviços", None),
        ("Não se aplica", None, "Não se aplica", None),
    ],
)
def test_celula_de_preco(
    celula: str, valor: float | None, texto: str | None, moeda: str | None
) -> None:
    df = pl.DataFrame(
        {"SERVIÇOS": ["x"], "UNIDADE": ["caixa"], "VALOR": [celula]},
        schema=dict.fromkeys(["SERVIÇOS", "UNIDADE", "VALOR"], pl.String),
    )
    out = normalize_depositarias(df).to_dicts()[0]
    assert (out["valor"], out["valor_texto"], out["moeda"]) == (valor, texto, moeda)


def test_leiaute_desconhecido_e_erro_nao_descarte() -> None:
    sem_unidade = pl.DataFrame({"a": ["x"], "b": ["y"]})
    with pytest.raises(ValueError, match="UNIDADE"):
        normalize_depositarias(sem_unidade)
    precos = {f"p{i}": ["1"] for i in range(4)}
    with pytest.raises(ValueError, match="4 colunas de preço"):
        normalize_depositarias(
            pl.DataFrame({"SERVIÇOS": ["x"], "UNIDADE": ["c"], **precos})
        )


def test_virgula_de_milhar_em_coluna_de_dolar() -> None:
    df = pl.DataFrame(
        {"SERVIÇOS": ["x"], "UNIDADE": ["caixa"], "VALOR (US$)": ["1,300"]},
        schema=dict.fromkeys(["SERVIÇOS", "UNIDADE", "VALOR (US$)"], pl.String),
    )
    out = normalize_depositarias(df).to_dicts()[0]
    assert (out["valor"], out["moeda"]) == (1300.0, "USD")
