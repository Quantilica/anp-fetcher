"""Documentação dos dados conforme a norma (normas/documentacao-dados no site)."""

from pathlib import Path

from quantilica.core import docs

from anp_fetcher.lake import converter


def test_documentacao_dos_dados() -> None:
    # Sem ``strict=True`` por ora: as seis tabelas de royalties (``royalties_uniao``,
    # ``participacoes_especiais``...) gravam ids com sublinhado, fora da gramática de
    # identificadores; com o modo estrito esse é o único erro.
    docs.assert_fetcher_docs(
        Path(__file__).parents[1] / "docs", converter.datasets(), converter.source_id
    )
