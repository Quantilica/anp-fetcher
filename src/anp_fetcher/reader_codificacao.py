"""Separador e codificação de um CSV.

Parte de :mod:`anp_fetcher.reader`, que reexporta estes nomes.
"""

from __future__ import annotations

import codecs
import csv
import io
from pathlib import Path


def _field_counts(text: str, separator: str, limit: int) -> list[int]:
    """Quantidade de campos das primeiras linhas (com aspas, como o CSV)."""
    rows = csv.reader(io.StringIO(text), delimiter=separator)
    counts = []
    try:
        for row in rows:
            counts.append(len(row))
            if len(counts) >= limit:
                break
    except csv.Error:
        pass
    return counts


def _sniff_separator(path: Path, default: str) -> str:
    """Escolhe o separador (``;`` padrão ou ``,``) pela consistência das colunas.

    A maioria dos CSV da ANP usa ``;``, mas alguns arquivos do mesmo grupo usam
    ``,`` (``producao-mar``, ``armazenagem-terminais``); lidos com ``;`` eles
    viram uma coluna só ("Ano,Mês/Ano,Estado,..."). Para cada candidato conta
    os campos do cabeçalho e das 20 linhas seguintes: vale o que dá mais de um
    campo no cabeçalho e o mesmo número nas linhas de dados. O padrão fica no
    empate, então vírgulas dentro de nomes (``Preço (R$/l, média)``) ou um ``;``
    solto num nome de CSV com vírgulas não decidem.

    Args:
        path (Path): Caminho do arquivo CSV (já em UTF-8 ou 8 bits).
        default (str): O separador da especificação do grupo.

    Returns:
        str: O separador a usar.
    """
    with path.open("rb") as fh:
        text = fh.read(1 << 16).decode("latin-1").lstrip("\xef\xbb\xbf")
    if default == ",":
        return default

    def score(sep: str) -> tuple[bool, float, int]:
        counts = _field_counts(text, sep, 21)
        if not counts:
            return (False, 0.0, 0)
        head, rest = counts[0], counts[1:]
        same = sum(1 for c in rest if c == head) / len(rest) if rest else 1.0
        return (head > 1, same, head)

    return "," if score(",") > score(default) else default


_PT_LETTERS = frozenset("áàâãéêíóôõúçÁÀÂÃÉÊÍÓÔÕÚÇ")
_EIGHT_BIT = ("cp1252", "cp850", "mac_roman")


_MIN_LETRAS = 3


def _eight_bit_codec(sample: bytes) -> str | None:
    """``cp850`` ou ``mac_roman`` quando decodificam melhor que o latin-1/cp1252.

    Só vale para o que não é UTF-8. Decodifica a amostra nos três codecs e fica
    com o que gera mais letras acentuadas do português; ``cp1252`` (igual ao
    latin-1 fora de 0x80-0x9f) ou empate devolvem ``None``, o caminho de sempre.
    ``multas-*`` vem em cp850 (``ê`` = 0x88, controle em latin-1) e
    ``prorrogacoes-708`` em mac_roman; já o 0x92 de ``ATEM\x92S`` é o apóstrofo
    do cp1252, não uma letra cp850.
    """
    decoder = codecs.getincrementaldecoder("utf-8")()
    try:
        decoder.decode(sample, final=False)
        return None
    except UnicodeDecodeError:
        pass
    scores = {
        enc: sum(ch in _PT_LETTERS for ch in sample.decode(enc, "replace"))
        for enc in _EIGHT_BIT
    }
    best = max(_EIGHT_BIT, key=lambda enc: scores[enc])
    if best == "cp1252":
        return None
    # Margem mínima: um arquivo curto sem acentos e com um apóstrofo cp1252
    # (0x92) daria 1 a 0 para o mac_roman. Só troca com evidência clara.
    if scores[best] < _MIN_LETRAS or scores[best] < 2 * scores["cp1252"]:
        return None
    return best


def _transcode_codec(path: Path, *, eight_bit: bool = True) -> str | None:
    """O codec que o polars não lê sozinho: UTF-16, cp850 ou mac_roman.

    ``comercializacao-gn`` vem em UTF-16 LE com BOM; lido como 8 bits, os NUL
    e o BOM (``ÿþ``) entram nos nomes das colunas.

    Args:
        path (Path): O arquivo.
        eight_bit (bool): Também procura cp850/mac_roman (desligado quando o
            grupo fixa o encoding).

    Returns:
        str | None: ``"utf-16"`` (BOM), ``"utf-16-le"``, ``"utf-16-be"``,
            ``"cp850"``, ``"mac_roman"`` ou ``None`` quando UTF-8/latin-1 servem.
    """
    with path.open("rb") as fh:
        head = fh.read(1 << 20)
    if head[:2] in (codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE):
        return "utf-16"
    probe = head[:4096]
    pairs = len(probe) // 2
    if pairs >= 4:
        even = probe[0 : pairs * 2 : 2].count(0)
        odd = probe[1 : pairs * 2 : 2].count(0)
        # texto latino em UTF-16: o byte alto é NUL em (quase) todos os caracteres
        if odd > pairs * 0.4 and even == 0:
            return "utf-16-le"
        if even > pairs * 0.4 and odd == 0:
            return "utf-16-be"
    return _eight_bit_codec(head) if eight_bit else None


def _transcode_to_utf8(path: Path, codec: str, target: Path) -> Path:
    """Regrava ``path`` em UTF-8 (em blocos, sem carregar o arquivo)."""
    decoder = codecs.getincrementaldecoder(codec)()
    with path.open("rb") as src, target.open("wb") as dst:
        while chunk := src.read(1 << 24):
            dst.write(decoder.decode(chunk).encode("utf-8"))
        dst.write(decoder.decode(b"", final=True).encode("utf-8"))
    return target


def _is_utf8(path: Path) -> bool:
    """Se o arquivo todo é UTF-8 válido (lido em blocos).

    Decidir antes poupa a exceção de decodificação do leitor, que deixa um ciclo de
    referências (traceback e quadros) prendendo as tabelas da leitura até o
    coletor de lixo passar: num CSV latin-1 grande isso empilhava gigabytes.
    """
    decoder = codecs.getincrementaldecoder("utf-8")()
    try:
        with open(path, "rb") as fh:
            while chunk := fh.read(1 << 20):
                decoder.decode(chunk)
        decoder.decode(b"", final=True)
    except UnicodeDecodeError:
        return False
    return True
