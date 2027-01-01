"""Ajustes de valores e cabeçalhos antes de tipar pelo contrato.

Parte de :mod:`anp_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import polars as pl
from quantilica.analytics.schema import DataContract, fold_name


def _texto_aparado(frame: pl.DataFrame) -> pl.DataFrame:
    """O frame com os espaços das pontas tirados das colunas de texto.

    É a única limpeza que o conversor faz: os tipos, as sentinelas e os formatos são do
    contrato de colunas (:func:`contrato`).
    """
    texto = [c for c, dtype in frame.schema.items() if dtype == pl.Utf8]
    if not texto:
        return frame
    return frame.with_columns([pl.col(c).str.strip_chars() for c in texto])


#: Grupos de produção por poço cujos arquivos de 2019 usam outros cabeçalhos para as
#: mesmas colunas, e com uma troca de sentido: ``ANP`` é o nome do poço na ANP,
#: ``Operador`` é o nome do poço no operador (nos demais arquivos é a empresa) e
#: ``Operadora`` é a empresa. O casamento por nome do contrato não resolve
#: (``Operador`` quer dizer duas coisas), então o cabeçalho é traduzido antes, só nos
#: arquivos que têm ``Operadora``.
_CABECALHO_POCO_2019 = {
    "ANP": "Nome Poço ANP",
    "Operador": "Nome Poço Operador",
    "Operadora": "Operador",
}
_GRUPOS_POCO = ("ppg", "producao-poco-abertos")


def _cabecalho_da_era(group: str, frame: pl.DataFrame) -> pl.DataFrame:
    """Dá aos cabeçalhos de uma era da fonte o das demais.

    Dois casos da produção por poço: os arquivos de 2019 que trazem ``Operadora``
    (``_CABECALHO_POCO_2019``) e o de fevereiro de 2019 em terra, cujo cabeçalho perdeu
    os nomes de duas colunas do meio (o campo da corrente e o campo da composição) e
    ficou com ``coluna_48`` e ``coluna_49`` no fim: os nomes de todas as colunas depois
    delas estão deslocados, e a realinhação devolve cada um ao seu lugar.
    """
    if group not in _GRUPOS_POCO:
        return frame
    if {"Operadora", "ANP", "Operador"} <= set(frame.columns):
        return frame.rename(_CABECALHO_POCO_2019)
    nomes = frame.columns
    if (
        nomes[-2:] == ["coluna_48", "coluna_49"]
        and "Corrente" in nomes
        and "% em Volumes Metano" in nomes
    ):
        lidos = nomes[:-2]
        corrente = lidos.index("Corrente")
        metano = lidos.index("% em Volumes Metano")
        certos = (
            lidos[:corrente]
            + ["Fr_Coef122018.Campo"]
            + lidos[corrente:metano]
            + ["Fr_Volum122018.Campo"]
            + lidos[metano:]
        )
        return frame.rename(dict(zip(nomes, certos, strict=True)))
    return frame


_MESES = {
    mes: str(n)
    for n, nomes in enumerate(
        (
            ("JAN", "JANEIRO"),
            ("FEV", "FEVEREIRO"),
            ("MAR", "MARÇO", "MARCO"),
            ("ABR", "ABRIL"),
            ("MAI", "MAIO"),
            ("JUN", "JUNHO"),
            ("JUL", "JULHO"),
            ("AGO", "AGOSTO"),
            ("SET", "SETEMBRO"),
            ("OUT", "OUTUBRO"),
            ("NOV", "NOVEMBRO"),
            ("DEZ", "DEZEMBRO"),
        ),
        start=1,
    )
    for mes in nomes
}


def _mes_em_numero(frame: pl.DataFrame, contract: DataContract) -> pl.DataFrame:
    """Troca o mês por extenso (``JUL``, ``Julho``) pelo número, na coluna ``mes``.

    Os arquivos de dados abertos estatísticos escrevem o mês pelo nome; o glossário do
    lake quer ``mes`` inteiro de 1 a 12, e o motor não lê nome de mês nessa coluna. Só a
    coluna que o contrato nomeia ``mes`` é tocada; texto que não é nome de mês fica como
    veio (o motor o recusa se não for número).
    """
    alvo = {
        fold_name(nome)
        for f in contract.fields
        if f.name == "mes"
        for nome in f.source_names
    }
    colunas = [
        c
        for c, dtype in frame.schema.items()
        if dtype == pl.Utf8 and fold_name(c) in alvo
    ]
    if not colunas:
        return frame
    return frame.with_columns(
        [pl.col(c).str.to_uppercase().replace(_MESES).alias(c) for c in colunas]
    )


_PREFIXO_MOEDA = r"^\s*R\$\s*"


def _sem_prefixo_moeda(frame: pl.DataFrame, contract: DataContract) -> pl.DataFrame:
    """Tira o prefixo ``R$`` do texto das colunas que o contrato declara numéricas.

    A fonte escreve ``R$ 5.000,00`` (e ``R$ -``) em parte dos arquivos e ``5000,00`` nos
    outros; o motor lê número, não moeda. O prefixo só diz a moeda, que o contrato já
    registra em ``unidade``.
    """
    numericos = {
        fold_name(nome)
        for f in contract.resolve(frame.columns).fields
        if f.tipo == "float64" or (f.tipo or "").startswith("decimal")
        for nome in f.source_names
    }
    colunas = [
        c
        for c, dtype in frame.schema.items()
        if dtype == pl.Utf8 and fold_name(c) in numericos
    ]
    if not colunas:
        return frame
    return frame.with_columns(
        [pl.col(c).str.replace(_PREFIXO_MOEDA, "") for c in colunas]
    )


_PREFIXO_TEXTO = "texto_"


def _texto_original(frame: pl.DataFrame, contract: DataContract) -> pl.DataFrame:
    """Grava ao lado de cada coluna tipada o texto que a fonte trouxe nela.

    No contrato, ``texto_<x>`` (``string``, sem ``nome_na_fonte``) é a irmã de ``<x>``
    (data, número): o conversor copia para ela o texto da coluna da fonte de ``<x>``
    antes de qualquer outro preparo, para que o texto que a fonte publicou chegue ao
    lake mesmo quando ``<x>`` o lê como valor, o anula (sentinela) ou o recusa. O
    contrato vê a cópia como uma coluna da fonte de nome ``texto_<x>``, então o motor
    não precisa de nenhuma regra nova. Sem a coluna ``<x>`` no arquivo (uma era sem
    ela), a irmã não é criada e o motor a registra como ausente.
    """
    campos = {f.name: f for f in contract.resolve(frame.columns).fields}
    novas: list[pl.Expr] = []
    for nome in campos:
        principal = campos.get(nome.removeprefix(_PREFIXO_TEXTO))
        if (
            not nome.startswith(_PREFIXO_TEXTO)
            or principal is None
            or nome in frame.columns
        ):
            continue
        alvo = {fold_name(fonte) for fonte in principal.source_names}
        origem = next((c for c in frame.columns if fold_name(c) in alvo), None)
        if origem is not None:
            novas.append(pl.col(origem).cast(pl.Utf8).alias(nome))
    return frame.with_columns(novas) if novas else frame


#: Serial do Excel de 31/12/2099: o teto dos seriais que viram data nas colunas abaixo.
_TETO_SERIAL_EXCEL = 73050
#: Colunas de data que aceitam serial do Excel (``formato`` com ``serial_excel``) e
#: cuja fonte traz, em poucas linhas, seriais sem sentido (``413194``, o ano 3031).
#: Por dataset, o nome da coluna no contrato.
_COLUNAS_COM_TETO_SERIAL = {"distribuidores": ("data_termino_contrato",)}
_SERIAL_NUMERO = r"^\d+([.,]\d+)?$"


def _serial_acima_do_teto(
    frame: pl.DataFrame, contract: DataContract, dataset_id: str
) -> pl.DataFrame:
    """Recusa o serial do Excel acima de ``_TETO_SERIAL_EXCEL`` nas colunas de data.

    O motor lê como data qualquer serial até 9999-12-31, e a fonte traz, em poucas
    linhas de ``distribuidores``, números como ``413194`` (ano 3031) onde a data de
    término seria um serial de 2026 a 2035. Esse valor não é data: o texto ganha o
    prefixo ``serial fora da faixa`` e o motor o conta como falha de cast (nulo, dentro
    do ``max_invalid_frac`` da coluna, com o valor nos exemplos do erro), em vez de
    gravar uma data inventada. As demais linhas seguem como vieram.
    """
    nomes = _COLUNAS_COM_TETO_SERIAL.get(dataset_id)
    if not nomes:
        return frame
    alvo = {
        fold_name(fonte)
        for f in contract.fields
        if f.name in nomes
        for fonte in f.source_names
    }
    colunas = [
        c
        for c, dtype in frame.schema.items()
        if dtype == pl.Utf8 and fold_name(c) in alvo
    ]
    if not colunas:
        return frame
    return frame.with_columns(
        [
            pl.when(
                pl.col(c).str.contains(_SERIAL_NUMERO)
                & (
                    pl.col(c)
                    .str.replace(",", ".", literal=True)
                    .cast(pl.Float64, strict=False)
                    > _TETO_SERIAL_EXCEL
                )
            )
            .then(pl.lit("serial fora da faixa: ") + pl.col(c))
            .otherwise(pl.col(c))
            .alias(c)
            for c in colunas
        ]
    )
