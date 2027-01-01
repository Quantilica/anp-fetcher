"""Leitura do texto de um CSV: reparos, linhas perdidas e fim de linha.

Parte de :mod:`anp_fetcher.reader`, que reexporta estes nomes.
"""

from __future__ import annotations

import csv
import itertools
import tempfile
from pathlib import Path
from typing import Any

import polars as pl
from quantilica.analytics.reader import DEFAULT_BR_NA, read_brazilian_csv

from anp_fetcher.ragged import repair_ragged_csv
from anp_fetcher.reader_arquivos import scratch_dir
from anp_fetcher.reader_codificacao import (
    _is_utf8,
    _sniff_separator,
    _transcode_codec,
    _transcode_to_utf8,
)
from anp_fetcher.reader_comum import _note, logger


def _typed(spec: dict[str, Any]) -> bool:
    """O grupo tem colunas numéricas ou de data?"""
    return bool(
        spec.get("numeric_columns")
        or spec.get("numeric_pattern")
        or spec.get("date_columns")
    )


def _read_na_values(spec: dict[str, Any]) -> list[str] | None:
    """Marcadores que o leitor de CSV transforma em nulo na leitura.

    O leitor comum (``DEFAULT_BR_NA``) anula ``-``, ``N/D``, ``NA`` etc. em qualquer
    coluna, sem registro. Num grupo com colunas numéricas ou de data, só o campo vazio
    continua nulo já na leitura (a estrutura do arquivo depende disso); os marcadores
    chegam como texto ao contrato de colunas do lake, que conta os declarados como
    ausência e trata os demais como valor inválido (tolerância ou erro). Nas
    colunas de texto :func:`_null_text_markers` os anula depois. Sem colunas tipadas,
    devolve ``None``: a leitura fica como era.

    Args:
        spec (dict[str, Any]): Especificação de processamento do grupo.

    Returns:
        list[str] | None: ``na_values`` para o leitor, ou ``None`` para o padrão dele.
    """
    return [""] if _typed(spec) else None


def _released_markers(spec: dict[str, Any]) -> frozenset[str]:
    """Marcadores do leitor comum que a leitura deste grupo deixa passar como texto."""
    if not _typed(spec):
        return frozenset()
    return frozenset(v for v in DEFAULT_BR_NA if v != "")


# Fração máxima de linhas que a leitura tolerante pode cortar, com conteúdo, sem que
# o arquivo vire erro (acima disso o dado está estragado, não só imperfeito).
MAX_DROPPED_FRACTION = 0.01


class DroppedRowsError(ValueError):
    """A leitura tolerante cortou linhas com conteúdo demais (erro do arquivo)."""


def _count_ragged_rows(
    path: Path,
    *,
    encoding: str,
    separator: str,
    skip_rows: int,
    quoted: bool,
    has_header: bool,
) -> tuple[int, int, list[str]] | None:
    """Conta ``(linhas de dados, linhas que perderam conteúdo, cabeçalho)``.

    Uma linha perde conteúdo quando tem mais campos que o cabeçalho e algum dos
    campos a mais não é vazio (separador sobrando no fim da linha não perde nada).
    Só roda depois de a leitura tolerante ter sido necessária. ``None`` se a
    contagem não foi possível (campo maior que o limite do ``csv``).
    """
    rows = lossy = 0
    try:
        with open(path, encoding=encoding, errors="replace", newline="") as fh:
            for _ in range(skip_rows):
                fh.readline()
            reader = (
                csv.reader(fh, delimiter=separator)
                if quoted
                else csv.reader(fh, delimiter=separator, quoting=csv.QUOTE_NONE)
            )
            first = next(reader, None)
            if first is None:
                return 0, 0, []
            width = len(first)
            records = itertools.chain([first], reader) if not has_header else reader
            for record in records:
                if not record:
                    continue
                rows += 1
                if len(record) > width and any(c.strip() for c in record[width:]):
                    lossy += 1
    except (csv.Error, OSError):
        return None
    return rows, lossy, first


def _check_truncated(path: Path, enc: str, quote: str | None, kwargs: dict) -> None:
    """Registra as linhas cortadas pela leitura tolerante; acima de 1% é erro.

    Raises:
        DroppedRowsError: Se mais de ``MAX_DROPPED_FRACTION`` das linhas perderam
            conteúdo no corte.
    """
    if kwargs.get("n_rows") is not None:  # leitura parcial: sem contagem do arquivo
        return
    counted = _count_ragged_rows(
        path,
        encoding=enc,
        separator=kwargs["separator"],
        skip_rows=kwargs.get("skip_rows", 0),
        quoted=quote is not None,
        has_header=kwargs.get("has_header", True),
    )
    if counted is None:
        logger.warning(
            "%s: leitura tolerante cortou linhas com campos a mais; "
            "contagem indisponível",
            path.name,
        )
        return
    rows, lossy, header = counted
    if lossy == 0:
        return
    fraction = lossy / rows if rows else 1.0
    if fraction > MAX_DROPPED_FRACTION:
        raise DroppedRowsError(
            f"{path.name}: {lossy} de {rows} linhas ({fraction:.1%}) cortadas por "
            f"terem mais campos que o cabeçalho de {len(header)} coluna(s) "
            f"({'; '.join(header)[:200]}); acima do limite de "
            f"{MAX_DROPPED_FRACTION:.0%}, arquivo com erro"
        )
    logger.warning(
        "%s: leitura tolerante: %d de %d linhas (%.2f%%) cortadas por terem mais "
        "campos que o cabeçalho",
        path.name,
        lossy,
        rows,
        fraction * 100,
    )


def _read_repaired(path: Path, kwargs: dict[str, Any]) -> pl.DataFrame | None:
    """Lê o CSV depois de refazer, sem perda, as linhas fora da largura do cabeçalho.

    Reúne em texto o separador não protegido por aspas e separa a linha inteira entre
    aspas (:mod:`anp_fetcher.ragged`). Só vale quando o reparo mudou alguma linha e a
    leitura estrita do resultado passa; do contrário devolve ``None`` e o recuo
    tolerante segue com o arquivo original.
    """
    if kwargs.get("n_rows") is not None:  # leitura parcial: o arquivo não é reescrito
        return None
    with tempfile.TemporaryDirectory(
        prefix=".anp-ragged-", dir=scratch_dir(), ignore_cleanup_errors=True
    ) as tmp:
        dest = Path(tmp) / "repaired.csv"
        for enc in ("utf-8", "latin-1"):
            try:
                stats = repair_ragged_csv(
                    path,
                    dest,
                    encoding=enc,
                    separator=kwargs["separator"],
                    skip_rows=kwargs.get("skip_rows", 0),
                    has_header=kwargs.get("has_header", True),
                )
            except UnicodeDecodeError:
                continue
            break
        else:
            return None
        if stats is None or not stats.changed:
            return None
        try:
            df = read_brazilian_csv(dest, encoding="utf-8", decimal=",", **kwargs)
        except Exception:
            return None
    lines = ", ".join(map(str, stats.lines[:20])) + (
        ", ..." if len(stats.lines) > 20 else ""
    )
    logger.warning(
        "%s: %d de %d linhas fora da largura do cabeçalho refeitas sem perda de "
        "conteúdo (linhas de dados %s): %d com separador dentro do texto reunido "
        "numa coluna (%d com mais de uma coluna possível, valendo a mais à esquerda), "
        "%d inteiras entre aspas separadas em colunas, %d com campos vazios a mais",
        path.name,
        len(stats.lines),
        stats.rows,
        lines,
        stats.merged,
        stats.ambiguous,
        stats.unwrapped,
        stats.trimmed,
    )
    return df


def _count_unwrapped(df: pl.DataFrame, separator: str) -> int:
    """Quantas linhas têm o registro inteiro na primeira coluna (as demais nulas)?

    O leitor aceita a linha curta e a completa com nulos: o registro todo
    (``2022-06-01,"D'PADUA - ...",PB,...``) fica na primeira coluna. O reparo
    (:mod:`anp_fetcher.ragged`) separa essa linha sem perda.
    """
    if df.width < 3 or df.height == 0 or df.schema[df.columns[0]] != pl.String:
        return 0
    first, rest = df.columns[0], df.columns[1:]
    return int(
        df.select(
            (
                pl.col(first).str.contains(separator, literal=True)
                & pl.all_horizontal(pl.col(c).is_null() for c in rest)
            ).sum()
        ).item()
    )


def _unwrapped_rows(df: pl.DataFrame, separator: str) -> bool:
    """Há linha inteira entre aspas lida como um campo só (as demais colunas vazias)?"""
    return _count_unwrapped(df, separator) > 0


def _read_csv_8bit(path: Path, spec: dict[str, Any], **extra: Any) -> pl.DataFrame:
    """Lê um CSV da ANP de 8 bits (utf-8 com fallback latin-1).

    Linha inteira entre aspas (defeito de exportação que o leitor aceita sem erro)
    é separada em colunas (:func:`_unwrapped_rows`).

    Args:
        path (Path): Caminho do arquivo CSV.
        spec (dict[str, Any]): Especificação de processamento do grupo.
        **extra: Opções do leitor do polars (``has_header``, ``n_rows``).

    Returns:
        pl.DataFrame: O DataFrame lido com tipos inferidos.
    """
    df = _read_csv_8bit_as_is(path, spec, **extra)
    separator = _sniff_separator(path, spec.get("separator", ";"))
    if extra.get("n_rows") is not None or not _unwrapped_rows(df, separator):
        return df
    repaired = _read_repaired(path, _csv_kwargs(path, spec, extra))
    if repaired is not None:
        df = repaired
    left = _count_unwrapped(df, separator)
    if left:
        # Nada se perde (o registro segue inteiro na primeira coluna), mas as
        # colunas ficam erradas: avisa em vez de entregar o quadro em silêncio.
        _note(
            f"{path.name}: {left} linha(s) com o registro inteiro na primeira coluna "
            "e as demais vazias que não foi possível separar em colunas "
            "(largura interna diferente da do cabeçalho, registro em mais de uma "
            "linha física ou campos a mais ambíguos)"
        )
    return df


def _csv_kwargs(path: Path, spec: dict[str, Any], extra: dict[str, Any]) -> dict:
    """Opções do leitor do polars para o CSV do grupo."""
    kwargs: dict[str, Any] = {
        "separator": _sniff_separator(path, spec.get("separator", ";")),
        "infer_schema_length": spec.get("infer_schema_length", 0),
    }
    na_values = _read_na_values(spec)
    if na_values is not None:
        kwargs["na_values"] = na_values
    if spec.get("skip_rows"):
        kwargs["skip_rows"] = spec["skip_rows"]
    kwargs.update(extra)
    return kwargs


def _read_csv_8bit_as_is(
    path: Path, spec: dict[str, Any], **extra: Any
) -> pl.DataFrame:
    """A leitura de :func:`_read_csv_8bit` sem o reparo de linhas entre aspas."""
    kwargs = _csv_kwargs(path, spec, extra)
    encoding = spec.get("encoding")
    try:
        return read_brazilian_csv(
            path,
            encoding=encoding or ("utf-8" if _is_utf8(path) else "latin-1"),
            decimal=",",
            **kwargs,
        )
    except Exception as exc:  # fallback latin-1
        if encoding is not None:
            raise
        logger.debug("UTF-8 falhou (%s); tentando latin-1", exc)
        try:
            return read_brazilian_csv(path, encoding="latin-1", decimal=",", **kwargs)
        except Exception as exc2:
            # Linhas com um campo a mais (separador no fim) ou CSV que o leitor
            # paralelo do polars recusa ("CSV malformed: expected N rows"). Por
            # último, sem tratar aspas: em revendas-glp elas fazem parte do texto
            # (D"AGUA, "O EDGAR") e, lidas como delimitador, engolem linhas.
            repaired = _read_repaired(path, kwargs)
            if repaired is not None:
                return repaired
            logger.warning("%s: %s; relendo de forma tolerante", path, exc2)
            attempts = [(q, enc) for q in ('"', None) for enc in ("utf-8", "latin-1")]
            for quote, enc in attempts:
                try:
                    df = read_brazilian_csv(
                        path,
                        encoding=enc,
                        decimal=",",
                        truncate_ragged_lines=True,
                        quote_char=quote,
                        **kwargs,
                    )
                except Exception:
                    if (quote, enc) == attempts[-1]:
                        raise
                    continue
                _check_truncated(path, enc, quote, kwargs)
                return df
            raise


_EOL_SAMPLE = 1 << 20


def _cr_only(path: Path) -> bool:
    """O arquivo de 8 bits termina as linhas só com CR (``\\r``, Mac antigo)?

    Vale quando o início do arquivo (1 MiB), sem contar o que está entre aspas, não
    tem LF sem CR antes e tem mais CR sem LF depois que pares CRLF. Um CRLF a mais
    no fim (``...\\r\\n`` depois de ``\\r``) ou um CR solto no fim de um arquivo CRLF
    não mudam a decisão: este segundo, de longe o caso comum, segue como está.
    """
    with path.open("rb") as fh:
        sample = fh.read(_EOL_SAMPLE)
    # Só o que está fora das aspas termina linha: CR ou LF dentro de um campo
    # entre aspas é texto (as aspas dobradas ``""`` mantêm a paridade).
    sample = b"\x00".join(sample.split(b'"')[::2])
    if sample.endswith(b"\r"):
        sample = sample[:-1]  # o LF que o completa pode estar além da amostra
    crlf = sample.count(b"\r\n")
    bare_cr = sample.count(b"\r") - crlf
    bare_lf = sample.count(b"\n") - crlf
    return bare_lf == 0 and bare_cr > crlf


def _rewrite_lf(path: Path, target: Path) -> Path:
    """Regrava ``path`` com ``\\n`` no lugar de ``\\r\\n`` e ``\\r`` (em blocos)."""
    carry = b""
    with path.open("rb") as src, target.open("wb") as dst:
        while chunk := src.read(1 << 24):
            chunk = carry + chunk
            carry = b""
            if chunk.endswith(b"\r"):  # o LF do par pode abrir o próximo bloco
                chunk, carry = chunk[:-1], b"\r"
            dst.write(chunk.replace(b"\r\n", b"\n").replace(b"\r", b"\n"))
        if carry:
            dst.write(b"\n")
    return target


def _read_csv_lf(path: Path, spec: dict[str, Any], **extra: Any) -> pl.DataFrame:
    """Lê o CSV de 8 bits; fim de linha só com CR vira LF antes (senão é 1 linha só).

    O polars só quebra linha em LF ou CRLF: um arquivo com CR puro vira uma linha
    de cabeçalho enorme (``prorrogacoes-708_2024-05``: 0 linhas x 342 colunas).
    """
    if not _cr_only(path):
        return _read_csv_8bit(path, spec, **extra)
    with tempfile.TemporaryDirectory(
        prefix=".anp-eol-", dir=scratch_dir(), ignore_cleanup_errors=True
    ) as tmp:
        clean = _rewrite_lf(path, Path(tmp) / "lf.csv")
        return _read_csv_8bit(clean, spec, **extra)


def _read_csv_text(path: Path, spec: dict[str, Any], **extra: Any) -> pl.DataFrame:
    """Lê o CSV como texto, regravando antes em UTF-8 o que não é de 8 bits."""
    codec = _transcode_codec(path, eight_bit=spec.get("encoding") is None)
    if codec is None:
        return _read_csv_lf(path, spec, **extra)
    # No scratch do `lake build` quando definido, senão no temp do sistema.
    with tempfile.TemporaryDirectory(
        prefix=".anp-utf8-", dir=scratch_dir(), ignore_cleanup_errors=True
    ) as tmp:
        utf8 = _transcode_to_utf8(path, codec, Path(tmp) / "utf8.csv")
        return _read_csv_lf(utf8, {**spec, "encoding": "utf-8"}, **extra)
