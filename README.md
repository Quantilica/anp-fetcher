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

### Arquivos acumulados: o nome vem da página

Os acumulados dos dados abertos de vendas, processamento, biocombustíveis e
importação/exportação levam o intervalo de anos no nome (`...-1990-2025.csv`), e a ANP troca
o ano final quando republica. A cada `sync`/`check`, o fetcher lê a página do tema e, se ela
publica o arquivo com outro intervalo, baixa esse nome. O arquivo guardado, o id e o conjunto
no lake são os mesmos de antes: só o endereço muda. Se a página também
ainda listar o nome antigo, vale o de ano final maior. Se a página não responder, não listar
nenhum arquivo do grupo ou não disser nada sobre um arquivo, o fetcher avisa no log e usa o
nome do catálogo, com os nomes de ano final mais novo como reserva para o 404. Para o que a
página confirma ou renomeia, a reserva fica só com os nomes que ela lista.

```bash
# Meses publicados que o catálogo não tem, links não reconhecidos e atraso da ANP
# (mês anterior ausente depois do dia 15); também arquivo da fase de exploração ou das
# vendas municipais que a ANP renomeou (o nome do catálogo some da página)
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

A conversão é **idempotente** (pula o que já foi convertido), lê CSV/XLS/XLSX/JSON/ZIP/7z
e injeta a proveniência do `DownloadManifest` nos metadados do Parquet (`quantilica.*`). O
Parquet é **tipado por um contrato de colunas** (abaixo).

#### Contrato de colunas

Cada um dos 134 datasets tem um contrato de colunas, o arquivo
`src/anp_fetcher/contratos/<dataset>.columns.toml` empacotado com o fetcher (2.337 colunas no
total). Ele é a fonte única de nomes e tipos do Parquet: diz o nome da coluna no lake, o nome
dela na fonte em cada era (o casamento ignora caixa, acento, espaço e pontuação), o tipo, o
formato das datas, as sentinelas que viram nulo, a descrição e a unidade que alimentam a
documentação. O conversor o lê por `anp_fetcher.lake.contrato("<dataset>")`, e o rodapé de
cada Parquet registra `quantilica.schema_version`, a versão e o SHA-256 do contrato.

- Os nomes são `snake_case` sem acento (`nome_municipio`, `sigla_uf`, `data_coleta`,
  `valor_venda`, `competencia`, `ano`, `mes`), com os prefixos da norma do lake. Cabeçalhos
  diferentes da mesma coluna em eras diferentes (`Preço`/`preco`, `Período`/`PERIODO`) são uma
  coluna só.
- Tipos: preços e valores em reais são `decimal(p,s)` com a escala medida no bruto
  (`valor_venda` `decimal(12,4)`, `valor_compra` `decimal(12,5)`, royalties `decimal(20,2)` a
  `decimal(22,8)`); volumes, vazões e composições são `float64` com a unidade no contrato;
  contagens são `int32`; datas são `date` (com `formato`), instantes `timestamp`, e as marcas
  `Sim`/`Não` de domínio fechado, `bool`. Códigos, CNPJ e CEP ficam texto, como a fonte os
  publica (com máscara quando ela a traz; a máscara não é removida).
- O número de série do Excel que a fonte grava em `competencia` e `caixa` (royalties) e em
  `data` (preços de referência) vira `date` (formato `serial_excel`); o mês por extenso (`JUL`)
  das planilhas estatísticas vira o número em `mes`; o prefixo `R$` dos valores sai antes da
  conversão numérica.
- Os cabeçalhos de 2019 da produção por poço (`ANP`, `Operador`, `Operadora`) têm sentido
  trocado em relação aos demais arquivos; o conversor os traduz antes do contrato.
- Coluna da fonte que o contrato não declara, ou valor que não converte para o tipo (acima da
  tolerância `max_invalid_frac`, 0,1% por padrão), **faz a conversão do arquivo falhar**, com a
  coluna e exemplos na mensagem. Os painéis estatísticos largos (`ie`, `pb`, `pp`,
  `ppg-historico`, `vdpb-historico`) têm uma coluna `valor_ano_AAAA` por ano: quando a ANP
  publicar um ano novo, o contrato precisa ganhar a coluna.
- Mudar o contrato (versão ou conteúdo) faz o próximo `convert` reconverter os arquivos, sem
  `--force`. Os que o lake tem de antes do contrato (nomes e tipos antigos) precisam ser
  reconstruídos.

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
