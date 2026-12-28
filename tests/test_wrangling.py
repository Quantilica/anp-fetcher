"""Tests for anp_fetcher.wrangling (especificação de leitura por grupo)."""

from anp_fetcher.wrangling import spec_for


def test_spec_for_default():
    spec = spec_for("producao-mar")
    assert spec["separator"] == ";"
    assert spec["encoding"] is None
    assert spec["numeric_columns"] == []


def test_spec_for_shpc_override():
    spec = spec_for("shpc-ca")
    assert spec["encoding"] == "utf-8"
    assert spec["numeric_columns"] == ["Valor de Venda", "Valor de Compra"]
    assert spec["date_columns"] == {"Data da Coleta": "%d/%m/%Y"}
    # defaults preservados
    assert spec["separator"] == ";"
