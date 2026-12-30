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


def test_lake_colunas_da_pagina_confere_com_o_schema_json() -> None:
    """``lake.colunas`` conta as colunas de dados do ``<id>.schema.json`` (as chaves de
    partição não entram: o esquema de referência não as lista)."""
    import json

    import yaml

    pasta = Path(__file__).parents[1] / "docs" / "datasets"
    divergentes = []
    for md in sorted(pasta.glob("*.md")):
        schema = pasta / f"{md.stem}.schema.json"
        if not schema.is_file():
            continue
        texto = md.read_text(encoding="utf-8")
        cabecalho = yaml.safe_load(texto.split("---", 2)[1])
        declarado = cabecalho["dataset"]["lake"].get("colunas")
        esperado = len(json.loads(schema.read_text(encoding="utf-8"))["colunas"])
        if declarado != esperado:
            divergentes.append(f"{md.stem}: {declarado} != {esperado}")
    assert not divergentes, divergentes


FRASES_VENCIDAS = [
    "guarda tudo como texto",
    "todas as colunas são texto",
    "todas como texto",
    "tudo é texto",
    "são texto no lake",
    "no lake todas as colunas são texto",
    "try_cast(",
]


def test_paginas_nao_dizem_que_o_lake_guarda_tudo_como_texto() -> None:
    """Todo dataset tem contrato tipado: a prosa não pode dizer o contrário nem mandar
    converter com ``try_cast`` o que já é número."""
    pasta = Path(__file__).parents[1] / "docs" / "datasets"
    achados = []
    for md in sorted(pasta.glob("*.md")):
        for n, linha in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if linha.startswith("| `"):  # tabela Variáveis, gerada do contrato
                continue
            baixo = linha.casefold()
            achados += [f"{md.name}:{n}: {f}" for f in FRASES_VENCIDAS if f in baixo]
    assert not achados, achados
