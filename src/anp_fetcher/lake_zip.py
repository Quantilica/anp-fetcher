"""ZIPs com várias tabelas: a que dataset vai cada membro.

Parte de :mod:`anp_fetcher.lake`, que reexporta estes nomes.
"""

from __future__ import annotations

import re
import unicodedata
import zipfile
from pathlib import Path

from quantilica.core.lake import composite_file_key

from anp_fetcher.lake_comum import _Plan
from anp_fetcher.lake_datasets import _COARSER_SUFFIX, _PRESAL
from anp_fetcher.reader import parse_filename, zip_data_members
from anp_fetcher.storage import _GROUP_DIRS

_PMQC_MEMBER = re.compile(r"(?P<ano>\d{4})_(?P<mes>\d{2})\.csv$", re.IGNORECASE)


def _pmqc_zip_members(path: Path) -> list[tuple[str, dict[str, str]]]:
    """CSV mensais de um ZIP anual do PMQC: ``(membro, {"ano":…, "mes":…})``."""
    try:
        names = zip_data_members(path)
    except (OSError, zipfile.BadZipFile):
        return []
    members = []
    for name in names:
        m = _PMQC_MEMBER.search(name)
        if m:
            members.append((name, {"ano": m["ano"], "mes": m["mes"]}))
    return members


def _ascii(text: str) -> str:
    """Minúsculas sem acento (``Lâminas`` -> ``laminas``)."""
    folded = unicodedata.normalize("NFKD", text).encode("ascii", "ignore")
    return folded.decode("ascii").lower()


def _kebab(text: str) -> str:
    """Id em kebab-case ASCII (``Asfalto_Vendas UF`` -> ``asfalto-vendas-uf``)."""
    return re.sub(r"[^0-9a-z]+", "-", _ascii(text)).strip("-")


#: Grupos cujos ZIPs trazem várias tabelas de layouts diferentes (uma por membro):
#: cada tabela vira o dataset ``<grupo>-<tabela>``, para o dataset ter um layout só.
#: Vale para ZIP com mais de um membro de dados; ZIP de um membro fica no grupo.
TABLE_DATASET_GROUPS = ("amostras-rochas-fluidos", "movimentacao-derivados")

#: Tabelas do ``arf-consolidacao-AAAA.zip``: trecho do nome do membro -> sufixo do id.
_ARF_TABLES = (
    ("calha", "calha"),
    ("celula", "celulas"),
    ("fluido", "fluidos"),
    ("lamina", "laminas"),
    ("later", "laterais"),  # lateral / laterais
    ("plugue", "plugues"),
    ("testemunho", "testemunhos"),
)


def _norm(text: str) -> str:
    """Nome sem acento, caixa nem pontuação (``Vendas_UF`` -> ``vendas uf``)."""
    return re.sub(r"[^0-9a-z]+", " ", _ascii(text)).strip()


#: ``movimentacao-derivados``: ZIP (``base_id``) -> ``(padrão, tabela)``. O padrão
#: casa o nome do membro sem acento, caixa nem pontuação; a tabela vira o dataset
#: ``movimentacao-derivados-<tabela>``. Ids curtos e sem ano: os históricos de
#: períodos diferentes (``..._2007_a_2017``, ``..._2018_a_2023``) são a mesma tabela.
#: Fonte única do roteamento, como :data:`DATASET_ROUTES`.
_MDPG_TABLES: dict[str, tuple[tuple[str, str], ...]] = {
    "mdpg-asfalto": (
        (r"^asfalto vendas distribuidor atual$", "asfalto-vendas-distribuidor-atual"),
        (
            r"^asfalto vendas distribuidor uf atual$",
            "asfalto-vendas-distribuidor-uf-atual",
        ),
        (
            r"^asfalto vendas distribuidor historico$",
            "asfalto-vendas-distribuidor-historico",
        ),
    ),
    "mdpg-aviacao": tuple(
        (rf"^aviacao {pat}$", f"aviacao-{tab}")
        for pat, tab in (
            ("entregas distribuidor atual", "entregas-distribuidor-atual"),
            ("entregas fornecedor atual", "entregas-fornecedor-atual"),
            ("entregas historico", "entregas-historico"),
            ("vendas atual", "vendas-atual"),
            ("vendas historico", "vendas-historico"),
            ("vendas uf atual", "vendas-uf-atual"),
        )
    ),
    "mdpg-glp": tuple(
        (rf"^glp {pat}$", f"glp-{tab}")
        for pat, tab in (
            ("entregas distribuidor atual", "entregas-distribuidor-atual"),
            ("entregas fornecedor atual", "entregas-fornecedor-atual"),
            ("entregas historico", "entregas-historico"),
            ("vendas atual", "vendas-atual"),
            ("vendas historico", "vendas-historico"),
            ("vendas uf atual", "vendas-uf-atual"),
        )
    ),
    "mdpg-liquidos": (
        (
            r"^liquidos entregas distribuidor atual$",
            "liquidos-entregas-distribuidor-atual",
        ),
        (
            r"^liquidos entregas fornecedor atual$",
            "liquidos-entregas-fornecedor-atual",
        ),
        (r"^liquidos entregas historico$", "liquidos-entregas-historico"),
        (
            r"^liquidos importacao de distribuidores$",
            "liquidos-importacao-distribuidores",
        ),
        (r"^liquidos vendas atual$", "liquidos-vendas-atual"),
        (
            r"^liquidos vendas historico(?: \d{4} a \d{4})?$",
            "liquidos-vendas-historico",
        ),
    ),
    "mdpg-logistica": (
        # só a edição atual (01, 02, 03): a antiga que ficou no ZIP ("LOGISTICA DO
        # ABASTECIMENTO NACIONAL", "VENDAS CONGENERES...") repete 2022 a 2024
        (r"^dados abertos logistica 0?1\b", "logistica-abastecimento-nacional"),
        (r"^dados abertos logistica 0?2\b", "logistica-vendas-mercado"),
        (r"^dados abertos logistica 0?3\b", "logistica-vendas-congeneres"),
    ),
    "mdpg-lubrificante": ((r"^lubrificante anexo ([a-z])$", "lubrificante-anexo-\\1"),),
    "mdpg-solvente": (
        (r"^solvente vendas dist atual$", "solvente-vendas-distribuidor-atual"),
        (r"^solvente vendas dist historico$", "solvente-vendas-distribuidor-historico"),
        (
            r"^solvente vendas distribuidor uf atual$",
            "solvente-vendas-distribuidor-uf-atual",
        ),
        (r"^solvente vendas prod atual$", "solvente-vendas-produtor-atual"),
        (r"^solvente vendas prod historico$", "solvente-vendas-produtor-historico"),
        (r"^solvente vendas produtor uf atual$", "solvente-vendas-produtor-uf-atual"),
    ),
    "mdpg-trr": (
        (r"^trr vendas dist atual$", "trr-vendas-distribuidor-atual"),
        (r"^trr vendas dist historico$", "trr-vendas-distribuidor-historico"),
        (r"^trr vendas distribuidor uf atual$", "trr-vendas-distribuidor-uf-atual"),
        (r"^trr vendas trr atual$", "trr-vendas-trr-atual"),
        (r"^trr vendas trr historico$", "trr-vendas-trr-historico"),
        (r"^trr vendas trr uf atual$", "trr-vendas-trr-uf-atual"),
    ),
}
#: membros que são só índice/documentação do ZIP: ficam fora do lake
_MDPG_SKIPPED = re.compile(r"^indice\b")


def _mdpg_table(base_id: str, member: str) -> str | None:
    """Tabela (sufixo do dataset) de um membro de ZIP do ``movimentacao-derivados``."""
    name = _norm(Path(member).stem)
    for pattern, table in _MDPG_TABLES.get(base_id, ()):
        found = re.search(pattern, name)
        if found:
            return found.expand(table)
    return None


def table_dataset_for_member(group: str, base_id: str, member: str) -> str | None:
    """Dataset de uma tabela de ZIP de ``TABLE_DATASET_GROUPS``, ou ``None``.

    ``movimentacao-derivados``: o mapa :data:`_MDPG_TABLES` (ZIP + padrão do nome do
    membro) dá o id, p.ex. ``Asfalto_Vendas_Distribuidor_UF_Atual.csv`` ->
    ``movimentacao-derivados-asfalto-vendas-distribuidor-uf-atual``.
    ``amostras-rochas-fluidos``: só o ``arf-consolidacao-*`` tem tabelas
    diferentes (calha, fluidos, lâminas, laterais, plugues, testemunhos, células);
    as depositárias são o mesmo formulário de preços, um por empresa, e vão
    todas para ``amostras-rochas-fluidos-depositarias``.
    """
    stem = Path(member).stem
    if group == "movimentacao-derivados":
        table = _mdpg_table(base_id, member)
        return f"{group}-{table}" if table else None
    if group == "amostras-rochas-fluidos":
        if base_id.startswith("arf-depositarias"):
            return f"{group}-depositarias"
        if base_id.startswith("arf-consolidacao"):
            name = _ascii(stem)
            for needle, suffix in _ARF_TABLES:
                if needle in name:
                    return f"{group}-{suffix}"
    return None


#: Grupos com um arquivo por ambiente (mar, terra, pré-sal) dentro do ZIP.
_AMBIENTE_GROUPS = ("ppg", "producao-poco-abertos")
# o nome pode terminar em "(2)" ou "_1": cópia que a ANP deixou no ZIP
_AMBIENTE = re.compile(r"(?:^|[^a-z])(mar|terra|presal)(?:[ _()-]*\d+[ _()-]*)?$")
_MONTHLY_MEMBER = re.compile(r"^\d{4}_\d{2}_")


def _ambiente(member: str) -> str | None:
    """``mar``, ``terra`` ou ``presal``, o último trecho do nome do membro."""
    found = _AMBIENTE.search(_ascii(Path(member).stem))
    return found.group(1) if found else None


def _drop_monthly_overlap(members: list[str]) -> list[str]:
    """Tira os membros mensais de um ambiente que já tem o anual consolidado.

    Os ZIPs de 2010 a 2015 trazem o ano inteiro (``2013_producao_terra.csv``) e
    o mesmo ano partido em meses (``2013_05_producao_terra.csv``): é o mesmo dado
    duas vezes (os mensais ainda repetem linhas e, em 2010, têm colunas
    deslocadas). Vale o anual.
    """
    annual = {
        _ambiente(m)
        for m in members
        if not _MONTHLY_MEMBER.match(Path(m).name) and _ambiente(m)
    }
    return [
        m
        for m in members
        if not (_MONTHLY_MEMBER.match(Path(m).name) and _ambiente(m) in annual)
    ]


def _unique_key_names(path: Path, members: list[str]) -> dict[str, str]:
    """Nome de cada membro no ``file_key``, sem repetir dentro do ZIP.

    O ``file_key`` usa só o nome do arquivo do membro; dois membros cujos nomes dão
    o mesmo slug (``PETROSYNERGY_2017.csv`` e ``PETROSYNERGY_2017..csv``) ficam
    com o sufixo ``_2``, ``_3`` no nome (antes da extensão), na ordem do nome.
    """
    taken: set[str] = set()
    names: dict[str, str] = {}
    for member in sorted(members):
        name = Path(member).name
        candidate, n = name, 1
        while composite_file_key(path, candidate) in taken:
            n += 1
            candidate = f"{Path(name).stem}_{n}{Path(name).suffix}"
        taken.add(composite_file_key(path, candidate))
        names[member] = candidate
    return names


_NAME_YEAR = re.compile(r"-(\d{4})(?=@|\.)")


def _zip_year(path: Path) -> str | None:
    """O ano no nome do ZIP (``arf-consolidacao-2017@2026….zip`` -> ``2017``)."""
    found = _NAME_YEAR.search(path.name)
    return found.group(1) if found else None


def _zip_parts(group: str, plan: _Plan) -> list[_Plan]:
    """Um item por membro de dados de um ZIP; vazio quando o ZIP vai inteiro.

    O ZIP vai inteiro (como antes) quando tem um membro de dados só, ou nenhum
    (7z, planilha com extensão ``.zip``, ZIP inválido: o erro sai na conversão).
    Com vários membros cada um vira um item, com o ``file_key`` ``<zip>__<membro>``:

    * grupos de produção por poço: o membro leva a coluna ``ambiente`` e o
      ``presal`` vai para o dataset ``<dataset>-presal``;
    * ``movimentacao-derivados``: cada tabela vai para o dataset do mapa
      :data:`_MDPG_TABLES`; membro de índice fica fora e membro que o mapa não
      conhece vira erro do item;
    * ``amostras-rochas-fluidos``: cada tabela do ``arf-consolidacao-AAAA`` e as
      depositárias (que levam a coluna ``membro``: o arquivo é a empresa) vão para
      datasets próprios, partição ``ano=`` tirada do nome do ZIP.
    """
    path = plan.path
    if path.suffix.lower() != ".zip":
        return []
    try:
        members = zip_data_members(path)
    except (OSError, zipfile.BadZipFile):
        return []
    if group in _AMBIENTE_GROUPS:
        members = _drop_monthly_overlap(members)
    if group == "movimentacao-derivados":
        members = [m for m in members if not _MDPG_SKIPPED.match(_norm(Path(m).stem))]
    if len(members) < 2:
        return []
    base_id = parse_filename(path)["base_id"]
    key_names = _unique_key_names(path, members)
    year = _zip_year(path)
    yearly = group == "amostras-rochas-fluidos" and base_id.startswith(
        ("arf-consolidacao", "arf-depositarias")
    )
    keys, vals = (["ano"], {"ano": year}) if yearly and year else (plan.keys, plan.vals)
    parts = []
    for member in members:
        literals: list[tuple[str, str]] = []
        table, ignored = None, None
        if group in _AMBIENTE_GROUPS and (amb := _ambiente(member)):
            literals.append(("ambiente", amb))
        if group in TABLE_DATASET_GROUPS:
            table = table_dataset_for_member(group, base_id, member)
            declared = group == "movimentacao-derivados" or yearly
            if table is None and declared:
                ignored = f"membro sem tabela declarada em {group}: {member}"
        if yearly and base_id.startswith("arf-depositarias"):
            literals.append(("membro", Path(member).stem))
        parts.append(
            _Plan(
                path,
                keys,
                vals,
                member=member,
                key_name=key_names[member],
                literals=tuple(literals),
                table=table,
                ignored=ignored,
            )
        )
    return parts


def _is_json_in_zip_clothing(path: Path) -> bool:
    """Se um arquivo ``.zip`` é na verdade JSON (``pmqc-json_2024-02.zip``)."""
    if path.suffix.lower() != ".zip" or zipfile.is_zipfile(path):
        return False
    with open(path, "rb") as fh:
        head = fh.read(64).lstrip()
    return head[:1] in (b"{", b"[")


def _derived_group(dataset: str) -> str | None:
    """O grupo de um dataset por cadência (``<grupo>-semestral``, ``-anual``...)."""
    name = dataset.removesuffix(f"-{_PRESAL}")
    for suffix in _COARSER_SUFFIX.values():
        group = name.removesuffix(suffix)
        if group != name and group in _GROUP_DIRS:
            return group
    return None


def _table_group(dataset: str) -> str | None:
    """O grupo de um dataset derivado (``ppg-presal``, ``...-calha``)."""
    for group in (*TABLE_DATASET_GROUPS, *_AMBIENTE_GROUPS):
        if dataset.startswith(f"{group}-"):
            return group
    return None
