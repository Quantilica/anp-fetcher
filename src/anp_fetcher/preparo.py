"""Ajustes de um arquivo bruto antes de aplicar o contrato de colunas.

``corrigir_milhar_vendas_2017`` devolve o valor da coluna ``Quantidade de Produto
(mil m³)`` do histórico de vendas de combustíveis líquidos (2007 a 2017) às linhas de
2017, que a fonte escreve de outra forma (ver a função).
"""

from __future__ import annotations

import polars as pl
from quantilica.analytics.schema import fold_name

__all__ = ["corrigir_milhar_vendas_2017"]

#: Dataset do histórico de vendas de líquidos, cujo membro de 2007 a 2017 traz o ano.
_VENDAS_HISTORICO = "movimentacao-derivados-liquidos-vendas-historico"

_COLUNA_ANO = fold_name("Ano")
_COLUNA_QUANTIDADE = fold_name("Quantidade de Produto (mil m³)")

#: Só o ano em que a fonte escreve a quantidade assim.
_ANO = "2017"

#: Dígitos agrupados de três em três com ponto, em pelo menos dois grupos
#: (``1.149.000``, ``169.258.381``); com um grupo só (``0.015000``) é decimal.
_MILHAR_2017 = r"^-?\d{1,3}(\.\d{3}){2,}$"

#: Os seis últimos dígitos são a parte decimal.
_SEIS_DECIMAIS = r"^(-?\d+)(\d{6})$"


def corrigir_milhar_vendas_2017(dataset_id: str, frame: pl.DataFrame) -> pl.DataFrame:
    """Devolve o ponto decimal às quantidades de 2017 escritas com milhar.

    Em 2017 a fonte grava a quantidade (mil m³) com seis casas depois do ponto
    (``0.015000``) enquanto o valor é menor que 1 e, a partir de 1, como o inteiro
    ``valor x 10^6`` com ponto a cada três dígitos (``15.625.000`` é 15,625 mil m³;
    ``169.258.381`` é 169,258381). Lido como número, ``15.625.000`` não é válido e
    vira nulo: o ano de 2017 perdia 88% do volume (13.497,5 mil m³ contra
    115.953,6 recuperáveis; 2016 soma 114.344,5 e 2018, 115.749,9). Em 2017 todo
    valor em dois ou mais grupos de três dígitos
    (``^-?\\d{1,3}(\\.\\d{3}){2,}$``) é desse tipo: perde os pontos e os seis últimos
    dígitos viram a parte decimal (``15.625000``). Os demais valores, e os demais
    anos, seguem como vieram.

    Args:
        dataset_id: O dataset do arquivo.
        frame: O arquivo lido (cabeçalhos da fonte, texto).

    Returns:
        O mesmo ``frame``, ou uma cópia com a coluna de quantidade corrigida nas linhas
        de 2017, no histórico de vendas de líquidos.
    """
    if dataset_id != _VENDAS_HISTORICO:
        return frame
    ano = next((c for c in frame.columns if fold_name(c) == _COLUNA_ANO), None)
    quantidade = next(
        (c for c in frame.columns if fold_name(c) == _COLUNA_QUANTIDADE), None
    )
    if ano is None or quantidade is None or frame.schema[quantidade] != pl.String:
        return frame
    texto = pl.col(quantidade).str.strip_chars()
    do_ano = pl.col(ano).cast(pl.String).str.strip_chars() == _ANO
    return frame.with_columns(
        pl.when(do_ano & texto.str.contains(_MILHAR_2017))
        .then(
            texto.str.replace_all(".", "", literal=True).str.replace(
                _SEIS_DECIMAIS, "${1}.${2}"
            )
        )
        .otherwise(pl.col(quantidade))
        .alias(quantidade)
    )
