# anp-fetcher: Coletor de dados estatísticos da ANP

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg?style=flat-square) ![Python](https://img.shields.io/badge/python-3.12+-blue.svg?style=flat-square)

Utilitário de linha de comando para baixar dados públicos da [ANP](https://www.gov.br/anp/) (Agência Nacional do Petróleo, Gás Natural e Biocombustíveis) — séries estatísticas e datasets de dados abertos. Descobre datasets a partir de um catálogo declarativo e faz o download organizado por grupo, com manifestos de proveniência via `quantilica-core`.

Para a documentação completa, consulte [https://docs.quantilica.com](https://docs.quantilica.com).

## Instalação

Pela CLI unificada (recomendado):

```bash
quantilica install anp
# com o extra de análise (comandos convert e pipeline):
quantilica install anp --extra analysis
```

Como biblioteca num projeto, a partir do índice próprio (este pacote não é publicado no PyPI):

```bash
uv add anp-fetcher --index https://index.quantilica.com/simple/
# com o extra de análise:
uv add 'anp-fetcher[analysis]' --index https://index.quantilica.com/simple/
```

**Requisitos:** Python 3.12+

## Uso

### Listar os datasets disponíveis

```bash
anp-fetcher list
```

### Sincronizar (baixar) datasets

```bash
# Baixar todos os grupos
anp-fetcher sync

# Baixar grupos específicos (estatísticos: ie, pp, pb, ppg, vdpb)
anp-fetcher sync ie pp -o ./dados/anp

# Listar os arquivos que seriam baixados, sem baixar
anp-fetcher sync --dry-run
```

Grupos de dados abertos incluem os grupos do SHPC (Sistema de Levantamento de Preços:
`shpc-ca`, `shpc-glp`, `shpc-diesel-gnv`, `shpc-gasolina-etanol`, `shpc-glp-mensal`,
`shpc-4s`), `vdpb-abertos` e `pp-abertos`,
além dos grupos de E&P: fase de exploração (`blocos-contrato`, `pocos-exploratorios`,
`pads-concluidos`, `pads-andamento`, `declaracoes-comercialidade`, `prorrogacoes-708`,
`prorrogacoes-815`, `prorrogacoes-878`, `processos-sancionadores`), fase de produção
(`producao-mar`, `producao-terra`, `producao-zona`, `plataformas-operacao`,
`campos-producao`, `situacao-pocos`, `sondas-operacao`, `intervencoes-pocos`,
`previsao-pat-pap`, `atividades-investimentos`) e `reservas-nacionais`.

Use `anp-fetcher list` para ver todos os grupos e aliases (ex.: `blocos` → `blocos-contrato`,
`reservas` → `reservas-nacionais`).

### Série histórica de preços mensal (SHPC): links descobertos

A ANP muda os nomes dos arquivos mensais de preços sem aviso (extensão ausente, `AAAA-MM`
repetido no meio, nomes curtos). Por isso, de 2026 em diante os grupos `shpc-diesel-gnv`,
`shpc-gasolina-etanol` e `shpc-glp-mensal` usam os links lidos da página "Série histórica de
preços de combustíveis" a cada `sync`/`check` (o `list` só mostra o catálogo); 2023 a 2025
seguem o catálogo estático. Se a página não responder, ou não listar um arquivo de 2026 em
diante, o fetcher avisa no log e usa a URL presumida pelo padrão, com os nomes irregulares já
conhecidos como reserva. Links de `shpc/dsan` que a regra de nomes não reconhece também são
avisados.

```bash
# Meses publicados que o catálogo não tem, links não reconhecidos e atraso da ANP
# (mês anterior ausente depois do dia 15)
anp-fetcher discover
anp-fetcher discover --json --fail-on-change
```

### Converter para Parquet

Após o `sync`, os dados brutos podem ser convertidos para Parquet (requer o
extra `[analysis]`):

```bash
# Converter todos os grupos
anp-fetcher convert -i ./dados/anp --lake ./lake

# Converter datasets ou grupos específicos
anp-fetcher convert -i ./dados/anp --lake ./lake --dataset reservas-nacionais --dataset shpc-ca

# Pipeline completo: sync + convert dos grupos escolhidos
anp-fetcher pipeline reservas-nacionais -o ./dados/anp --lake ./lake
```

A conversão é **idempotente** (pula o que já foi convertido), lê CSV/XLS/XLSX/JSON/ZIP/7z,
normaliza dtypes (números com vírgula decimal, strings sem espaços) e injeta a
proveniência do `DownloadManifest` nos metadados do Parquet (`quantilica.*`).
Grupos-chave (SHPC, reservas) têm `DataContract` de validação aplicado.

#### Valores que viram nulo

Nas colunas numéricas e de data, a conversão separa ausência declarada de lixo:

- `null_values` (padrão: vazio, `-`, `--`, `N/D`, `ND`, `...`, `*`, mais `NA`, `n.a.`, `n.d.`,
  `não disp` e `-9999`, que o leitor comum de CSV já anulava) viram nulo e são **contados**;
- qualquer outro valor que não converte derruba o arquivo, com a coluna, a quantidade e até
  cinco exemplos, a menos que o grupo declare `max_invalid_frac` (fração dos valores não nulos
  da coluna, depois das sentinelas; padrão 0): dentro dela os valores viram nulo e também são
  contados. Nos grupos `ie-abertos` e `pb-abertos` (colunas com sinal), `-9999` é número, não
  marcador.

Nada vira nulo sem registro: a contagem por coluna (e até cinco exemplos dos inválidos) vai
para o rodapé do Parquet (`anp.quality`, JSON; `quantilica.cast_nulls` repete só os inválidos),
para o log e para `ConvertResult.warnings` (o comando `convert` grava o rodapé; a rotina antiga
`wrangling.convert_group`/`convert_one` só registra no log). Célula vazia entra na contagem,
mas não gera aviso.
Colunas de texto não passam por isso: `-` num texto é conteúdo.

### Integração com `quantilica-cli`

Se o `quantilica-cli` estiver instalado no mesmo ambiente, o `anp-fetcher` é detectado
automaticamente como plugin:

```bash
quantilica anp list
```

## API Python

```python
from anp_fetcher.catalog import list_datasets

for entry in list_datasets(group="ie"):
    print(entry["id"], entry["url"])
```

## Desenvolvimento

```bash
git clone https://github.com/Quantilica/anp-fetcher.git
cd anp-fetcher
uv sync --group dev
uv run ruff check src/ tests/
uv run pytest
```

## Licença

MIT — veja [LICENSE](LICENSE).
