"""Formulário de preços das fiéis depositárias (``arf-depositarias``) em colunas fixas.

Cada empresa publica o seu formulário, em CSV, e o leiaute muda de uma para outra e de
um ano para o outro: o serviço vem numa coluna (``SERVIÇOS``, ``SERVIÇO [Detalhes]``) ou
em três (número, nome e detalhes), o valor tem um rótulo diferente a cada vez
(``VALOR (R$)``, ``Valores unitários (R$)``, ``VALOR (USD)``, ``z``...) e há arquivo
com duas ou três colunas de preço. Esta etapa leva todos ao mesmo esquema:

``servico``
    O texto do serviço como a fonte escreve, com o número à frente quando ele vem em
    coluna própria (``1.1 Processamento e documentação de processo``).
``detalhes``
    Os detalhes do serviço: a coluna ``Detalhes`` ou o texto entre colchetes no fim de
    ``SERVIÇO [Detalhes]``; nulo sem eles.
``unidade``
    A coluna ``UNIDADE``.
``valor``, ``valor_2``, ``valor_3``
    As até três colunas de preço, em ``Float64``. O valor pode vir como ``R$ 118,67``,
    ``96,60`` ou ``1.234,56``.
``valor_texto``, ``valor_2_texto``, ``valor_3_texto``
    A célula como veio quando não é número (``25 % valor serviços``, ``na``,
    ``sem ISS``); nulo quando o valor foi lido.
``moeda``, ``moeda_2``, ``moeda_3``
    ``BRL``, ``USD`` ou ``EUR``, do parêntese do rótulo da coluna (``VALOR (R$)``), do
    prefixo da célula (``R$ 118,67``) ou, na coluna sem rótulo (``coluna_N``), da coluna
    de preço anterior. Nula quando o valor não é número ou nada diz a moeda.

A coluna de preço sem nenhum valor some; mais de três, ou um leiaute sem ``UNIDADE``,
é erro (``ValueError``): o conteúdo não se descarta em silêncio.
"""

from __future__ import annotations

import re

import polars as pl

MAX_PRECOS = 3

_UNIDADE = re.compile(r"unidade", re.IGNORECASE)
_DETALHES = re.compile(r"detalhes", re.IGNORECASE)
_SEM_ROTULO = re.compile(r"coluna_\d+|__blank_\d+|")
_COM_COLCHETES = re.compile(r"(.*?)\s*\[(.*)\]", re.DOTALL)
_MOEDA_ROTULO = re.compile(r"\(\s*(R\$|US\$|USD|EUR|€)\s*\)", re.IGNORECASE)
_MOEDA_CELULA = re.compile(r"(R\$|US\$|USD|EUR|€|\$)\s*(.*)", re.IGNORECASE | re.DOTALL)
# ``$`` sozinho não diz a moeda
_MOEDAS = {"r$": "BRL", "us$": "USD", "usd": "USD", "eur": "EUR", "€": "EUR", "$": None}
_DECIMAL_VIRGULA = re.compile(r"[-+]?\d{1,3}(\.\d{3})*(,\d+)?|[-+]?\d+(,\d+)?")
_DECIMAL_PONTO = re.compile(r"[-+]?\d+\.\d{1,2}")
_DECIMAL_US = re.compile(r"[-+]?\d{1,3}(,\d{3})+(\.\d+)?")  # 1,300.00 ou 1,300


def _text(value: str | None) -> str | None:
    """A célula sem espaços nas pontas nem quebras de linha; vazio é nulo."""
    if value is None:
        return None
    return re.sub(r"\s+", " ", value).strip() or None


def _parte_de_unidade(values: list[str | None]) -> float:
    """Fração dos valores que parecem unidade (curtos, sem dígito): ``caixa``."""
    cells = [t for v in values if (t := _text(v))]
    if not cells:
        return 0.0
    return sum(1 for t in cells if len(t) <= 12 and not re.search(r"\d", t)) / len(
        cells
    )


def _unit_index(df: pl.DataFrame) -> int:
    """Posição da coluna de unidade.

    É a de nome ``UNIDADE``, salvo quando o cabeçalho perdeu uma coluna em branco e o
    rótulo ficou uma coluna à esquerda do dado (``bw-energy-stratum``): se a coluna
    seguinte é a que parece unidade e a rotulada não, vale a seguinte.
    """
    named = [i for i, c in enumerate(df.columns) if _UNIDADE.fullmatch(c.strip())]
    if not named:
        raise ValueError(f"depositárias sem coluna UNIDADE: {df.columns}")
    at = named[0]
    if at + 1 < df.width:
        here = _parte_de_unidade(df[df.columns[at]].to_list())
        after = _parte_de_unidade(df[df.columns[at + 1]].to_list())
        if here < 0.6 and after > here + 0.3:
            return at + 1
    return at


def _service(df: pl.DataFrame, parts: list[str]) -> tuple[list, list]:
    """``(servico, detalhes)`` das colunas que antecedem a unidade.

    Três colunas: número e nome (juntos em ``servico``) e detalhes. Duas: serviço e
    ``Detalhes``, ou número e nome quando a segunda não se chama assim. Uma: o texto
    inteiro, com o detalhe entre colchetes no fim, se houver.
    """
    cells = [[_text(v) for v in df[c].to_list()] for c in parts]
    detail_named = len(parts) == 2 and _DETALHES.fullmatch(parts[1].strip())
    servico: list[str | None] = []
    detalhes: list[str | None] = []
    for row in zip(*cells, strict=True):
        detail = None
        if len(parts) == 3:
            head, detail = row[:2], row[2]
        elif detail_named:
            head, detail = row[:1], row[1]
        else:
            head = row
            found = (
                _COM_COLCHETES.fullmatch(row[0]) if len(parts) == 1 and row[0] else None
            )
            if found:
                head, detail = (_text(found.group(1)),), _text(found.group(2))
        servico.append(" ".join(h for h in head if h) or None)
        detalhes.append(detail)
    return servico, detalhes


def _prefix_currency(text: str) -> tuple[str | None, str]:
    """``(moeda, resto)`` de uma célula que começa por ``R$``/``US$``/``USD``."""
    found = _MOEDA_CELULA.fullmatch(text)
    if found:
        return _MOEDAS[found.group(1).lower()], found.group(2).strip()
    return None, text


def _amount(text: str, currency: str | None = None) -> float | None:
    """O número de ``96,60``, ``1.234,56``, ``122.78`` ou ``1,300.00``; ou ``None``.

    Em dólar (``currency == "USD"``) o formato americano vale primeiro: ``1,300`` é
    mil e trezentos, não 1,3. Nas demais moedas a vírgula é o decimal.
    """
    if currency == "USD" and _DECIMAL_US.fullmatch(text):
        return float(text.replace(",", ""))
    if _DECIMAL_VIRGULA.fullmatch(text):
        return float(text.replace(".", "").replace(",", "."))
    if _DECIMAL_PONTO.fullmatch(text):
        return float(text)
    if _DECIMAL_US.fullmatch(text):
        return float(text.replace(",", ""))
    return None


def _price(
    values: list[str | None], label_currency: str | None
) -> tuple[list[float | None], list[str | None], list[str | None]]:
    """``(valor, valor_texto, moeda)`` de uma coluna de preço."""
    amounts: list[float | None] = []
    texts: list[str | None] = []
    currencies: list[str | None] = []
    for raw in values:
        text = _text(raw)
        if text is None:
            amounts.append(None)
            texts.append(None)
            currencies.append(None)
            continue
        prefix, rest = _prefix_currency(text)
        amount = _amount(rest, prefix or label_currency)
        amounts.append(amount)
        texts.append(None if amount is not None else text)
        currencies.append((prefix or label_currency) if amount is not None else None)
    return amounts, texts, currencies


def normalize_depositarias(df: pl.DataFrame) -> pl.DataFrame:
    """O formulário de uma depositária no esquema fixo do módulo.

    Raises:
        ValueError: Sem coluna ``UNIDADE``, sem coluna de serviço, ou com mais de
            :data:`MAX_PRECOS` colunas de preço.
    """
    unit = _unit_index(df)
    parts = df.columns[:unit]
    if not 1 <= len(parts) <= 3:
        raise ValueError(
            f"depositárias com {len(parts)} colunas de serviço antes de UNIDADE: "
            f"{df.columns}"
        )
    prices = [
        c for c in df.columns[unit + 1 :] if any(_text(v) for v in df[c].to_list())
    ]
    if len(prices) > MAX_PRECOS:
        raise ValueError(f"depositárias com {len(prices)} colunas de preço: {prices}")
    servico, detalhes = _service(df, parts)
    out: dict[str, list] = {
        "servico": servico,
        "detalhes": detalhes,
        "unidade": [_text(v) for v in df[df.columns[unit]].to_list()],
    }
    schema: dict[str, pl.DataType] = {}
    # a coluna de preço sem rótulo herda a moeda da anterior; a primeira, a de qualquer
    # rótulo do cabeçalho (o que ficou uma coluna fora do lugar, ``bw-energy-stratum``)
    previous: str | None = next(
        (
            _MOEDAS[m.group(1).lower()]
            for c in df.columns
            if (m := _MOEDA_ROTULO.search(c))
        ),
        None,
    )
    for slot in range(MAX_PRECOS):
        suffix = "" if slot == 0 else f"_{slot + 1}"
        if slot < len(prices):
            label = prices[slot]
            found = _MOEDA_ROTULO.search(label)
            if found:
                previous = _MOEDAS[found.group(1).lower()]
            elif not _SEM_ROTULO.fullmatch(label.strip()):
                previous = None  # rótulo sem moeda (``VALOR``, ``z``): só a célula diz
            amounts, texts, currencies = _price(df[label].to_list(), previous)
        else:
            amounts = texts = currencies = [None] * df.height
        out[f"valor{suffix}"] = amounts
        out[f"valor{suffix}_texto"] = texts
        out[f"moeda{suffix}"] = currencies
        schema[f"valor{suffix}"] = pl.Float64()
    return pl.DataFrame(
        out,
        schema={
            **{c: pl.String() for c in out},
            **schema,
        },
    )
