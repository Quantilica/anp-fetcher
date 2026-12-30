---
dataset:
  id: autorizacoes-gn
  fonte: anp
  titulo: Autorizações de construção e operação de instalações de gás natural
  resumo: Autorizações concedidas pela ANP para construção e operação de instalações de gás natural (gasodutos de transporte, pontos de entrega, compressão e outras), desde 1998, em um arquivo atualizado semestralmente.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-autorizacoes-gas-natural
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: semestral, segundo os metadados da ANP (de 22/04/2025); a página oficial indica o arquivo atualizado em 20/10/2026
  cobertura:
    inicio: '1998'
    fim: '2026'
  unidade: um ato administrativo (autorização ou despacho) sobre uma instalação de gás natural
  granularidade:
    espacial: instalação (gasoduto, trecho e nome); sem coordenadas, às vezes com o município no texto do trecho
    temporal: data da outorga e data da publicação no D.O.U. (`dd/mm/aaaa`)
  formato_bruto: CSV com separador `,` e UTF-8, com cabeçalho e campos de texto entre aspas (alguns com quebras de linha); a ANP publica também um `.xlsx`
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 14
  unidades_de_medida:
    extensao: km
    diametro: polegadas
    capacidade: milhões de m³ por dia (Mm³/dia)
  dados_pessoais:
  - coluna: nome_empresa
    categoria: razão social de pessoa jurídica
  eras:
  - desde: '1998'
    mudanca: 'ato mais antigo: outorga de 23/12/1998 (autorização de operação provisória do Gasoduto Guamaré-Pecém, da Petrobras); o arquivo vai até outorgas de setembro de 2026'
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Autorizações de construção e operação de instalações de gás natural

## Resumo

Relação das autorizações que a ANP concedeu para construção e operação de instalações de transporte e movimentação de gás natural, segregadas por empresa, tipo de instalação, tipo de autorização (construção ou operação) e características, como extensão, diâmetro e capacidade. Cada linha é um ato administrativo (autorização ou despacho) com seu número, a data da outorga e a publicação no Diário Oficial da União, e uma observação sobre atos correlatos (por exemplo, revogações). A fonte publica o mesmo conteúdo em CSV e em XLSX; o lake converte só o CSV.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/autorizacoes-gn` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-autorizacoes-gas-natural |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | semestral, segundo os metadados da ANP (de 22/04/2025); a página oficial indica o arquivo atualizado em 20/10/2026 |
| Cobertura | 1998 a 2026 |
| Unidade (uma linha) | um ato administrativo (autorização ou despacho) sobre uma instalação de gás natural |
| Granularidade | espacial: instalação (gasoduto, trecho e nome); sem coordenadas, às vezes com o município no texto do trecho; temporal: data da outorga e data da publicação no D.O.U. (`dd/mm/aaaa`) |
| Formato bruto | CSV com separador `,` e UTF-8, com cabeçalho e campos de texto entre aspas (alguns com quebras de linha); a ANP publica também um `.xlsx` |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 14 |
| Unidades de medida | `extensao`: km; `diametro`: polegadas; `capacidade`: milhões de m³ por dia (Mm³/dia) |
| Dados pessoais | `nome_empresa` (razão social de pessoa jurídica) |
| Eras | 1998: ato mais antigo: outorga de 23/12/1998 (autorização de operação provisória do Gasoduto Guamaré-Pecém, da Petrobras); o arquivo vai até outorgas de setembro de 2026 |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/autorizacoes-gas-natural/autorizacoes-construcao-operacao-gas-natural.csv` e a versão `.xlsx` do mesmo conteúdo; o lake converte só o CSV (a versão `.xlsx` fica no bruto). A página oficial indica ambos atualizados em 20/10/2026.
- O CSV lido em 2026-11-15 tem 313.251 bytes e 981 linhas de dados; o `.xlsx`, 128.206 bytes. No bruto, os nomes são `autorizacoes-gn-csv@AAAAMMDD.csv` e `autorizacoes-gn-xlsx@AAAAMMDD.xlsx`, em que o sufixo é a data de modificação informada pela fonte ou, se o servidor não informa, a data do download.
- Metadados em PDF (de 22/04/2025): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/autorizacoes-gas-natural/metadados-autorizacoes-gas-natural.pdf; fonte: Superintendência de Infraestrutura e Movimentação (SIM/ANP); escopo nacional; codificação UTF-8.

## Conteúdo

- **981 atos de 71 grafias de empresa (68 em maiúsculas distintas).** As maiores são a Transportadora Associada de Gás (TAG, em nove grafias, 366 linhas somadas), o Consórcio Malhas Sudeste Nordeste (240) e a TBG (73), além da Petrobras (60).
- **Tipos.** `tipo_autorizacao`: 502 `Operação`, 259 `Construção` e variações como `Operação (Renovação)` (64), `Operação (Pré-Operação)` (40) e `Operação (Provisória)` (33); `tipo_ato`: 959 autorizações e 22 despachos.
- **Datas.** `data_outorga` vai de 23/12/1998 a 11/09/2026 e `data_publicacao_dou` de 24/12/1998 a 14/09/2026; o ano com mais atos é 2022 (111), seguido de 2010 (101) e 2009 (88).
- **Características.** `extensao` vem preenchida em 363 linhas, `diametro` em 365 e `capacidade` em 651 (as demais ficam vazias porque se aplicam só a gasodutos e a algumas instalações).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `autorizacoes-gn-csv` (14) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/autorizacoes-gn.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do documento de metadados da ANP (22/04/2025). Os nomes das colunas do lake são os do cabeçalho do CSV. A fonte traz os números como texto com casa decimal (`57.0`, `213.0`); o lake os lê: `extensao`, `diametro` e `capacidade` são `float64`, `data_outorga` e `data_publicacao_dou` são `date` e as demais colunas (inclusive `numero_ato`) ficam texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_empresa` | `Empresa` | texto | Nome da empresa autorizada. | — | — |
| `tipo_autorizacao` | `TipoDaAutorizacao` | texto | Tipo da autorização (construção, operação, renovação...). | — | — |
| `tipo_instalacao` | `TipoDeInstalacao` | texto | Tipo da instalação autorizada (gasoduto de transporte, ponto de entrega, estação de compressão...). | — | — |
| `nome_instalacao` | `NomeDaInstalacao` | texto | Nome da instalação autorizada. | — | — |
| `nome_gasoduto` | `Gasoduto` | texto | Nome do gasoduto ou sistema a que a instalação pertence. | — | — |
| `nome_trecho` | `Trecho` | texto | Trecho do gasoduto, como a fonte publica. | — | — |
| `extensao` | `Extensao` | número | Extensão da instalação. | km | — |
| `diametro` | `Diametro` | número | Diâmetro do gasoduto, na unidade que a fonte usa (polegadas). | pol | — |
| `capacidade` | `Capacidade` | número | Capacidade de transporte da instalação, na unidade que a fonte usa (milhões de m³ por dia). | milhões de m³/dia | — |
| `tipo_ato` | `TipoDoAto` | texto | Tipo do ato que concede a autorização (autorização, despacho). | — | — |
| `numero_ato` | `NumeroDoAto` | texto | Número do ato; a fonte grava o número como decimal (57.0), e o valor fica como veio. | — | — |
| `data_outorga` | `DataDaOutorga` | data | Data de outorga da autorização. | — | — |
| `data_publicacao_dou` | `DataDePublicacaoDOU` | data | Data de publicação do ato no Diário Oficial da União. | — | — |
| `observacao` | `Observacao` | texto | Observação da planilha (por exemplo, a autorização que revoga esta). | — | — |

## No lake

- Dataset `anp/autorizacoes-gn`, sem partições: um Parquet, `autorizacoes-gn-csv.parquet`, com as 14 colunas do CSV (três `float64`, duas `date` e nove texto).
- O arquivo `.xlsx` da mesma página (mesmo conteúdo) não gera Parquet; o lake guarda só a versão CSV.

## Cuidados de uso

- **Cada linha é um ato, não uma instalação.** A mesma instalação aparece em várias linhas (construção, operação, renovação, ampliação, revogação); para saber o que está em vigor é preciso ler `tipo_autorizacao` e a `observacao`, que cita revogações em texto livre (por exemplo, `Revoga a Aut. 321 de 30/05/2022`).
- **Não é só autorização.** `tipo_autorizacao` inclui `Revogação` (7 linhas), `Revogação de Autorização de Operação` (5), `Revogação de Autorização de Construção` (4) e `Reclassificação` (3).
- **`numero_ato` não é único.** A numeração reinicia a cada ano e um mesmo ato aparece em várias linhas (uma por instalação); combine o número com o ano da outorga e a empresa.
- **Nomes de empresa inconsistentes.** A TAG aparece em nove grafias, algumas com nota (`( Incorporou Transportadora Capixaba de Gás S.A – TCG )`); normalize antes de agrupar.
- **Texto livre em `nome_instalacao`, `tipo_instalacao` e `nome_trecho`.** Há 130 tipos de instalação distintos, descrições com typos (`Aautorizada a operar ...`) e três linhas sem `nome_instalacao`.
- **Números com casa decimal na fonte.** `extensao`, `diametro` e `capacidade` vêm como `213.0` e são `float64`; `numero_ato` também vem assim e fica texto (é identificador). As datas vêm como `dd/mm/aaaa` e são `date`, todas válidas na amostra.
- **Dados pessoais.** Só há razões sociais de empresas autorizadas.

## Exemplos

Número de atos por ano de outorga e tipo de ato, nos últimos anos:

```python
import duckdb

duckdb.sql("""
    SELECT year(data_outorga) AS ano, tipo_ato, count(*) AS atos
    FROM read_parquet('lake/anp/autorizacoes-gn/*.parquet')
    WHERE year(data_outorga) >= 2022
    GROUP BY ALL
    ORDER BY ano, tipo_ato
""").show()
```

## Referências

- Página oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-autorizacoes-gas-natural
- Metadados (PDF): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/autorizacoes-gas-natural/metadados-autorizacoes-gas-natural.pdf
