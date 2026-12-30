---
dataset:
  id: concessionarios
  fonte: anp
  titulo: Relação de concessionários
  resumo: Contratos de E&P ativos com suas empresas signatárias e participações, por rodada e fase, e a tabela do grupo e do país de origem de cada concessionário.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/relacao-de-concessionarios
  licenca: Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: semestral (metadados da ANP para a tabela de países de origem)
  cobertura:
    inicio: 2026-07
    fim: 2026-07
  unidade: uma empresa signatária de um contrato (`rc-relacao`) ou um concessionário com seu grupo e país (`rc-pais-origem`)
  granularidade:
    espacial: bacia sedimentar e ambiente (terra ou mar) do contrato; país de origem do grupo
    temporal: situação dos contratos na data de atualização do arquivo (1/7/2026 segundo a página); sem série temporal
  formato_bruto: dois CSV (relacao-concessionarios.csv e relacao-pais-origem-concessionarios.csv), separador ponto e vírgula, ISO-8859-1, uma linha de cabeçalho
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 12
  unidades_de_medida:
    percentual_participacao: '% (percentual, 0 a 100)'
  dados_pessoais:
  - coluna: cnpj
    categoria: CNPJ de pessoa jurídica
  - coluna: nome_fantasia
    categoria: nome de empresa ou grupo empresarial (pessoa jurídica)
  - coluna: razao_social
    categoria: nome de empresa ou grupo empresarial (pessoa jurídica)
  - coluna: nome_grupo_economico
    categoria: nome de empresa ou grupo empresarial (pessoa jurídica)
  - coluna: nome_participante
    categoria: nome de empresa ou grupo empresarial (pessoa jurídica)
  eras: []
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Relação de concessionários

## Resumo

A relação dos concessionários consolida os contratos ativos de exploração e produção na ANP, organizados por rodada de licitação, com a fase em que cada contrato se encontra, as empresas signatárias e suas participações. O grupo traz duas tabelas: a relação de contratos e signatárias (`rc-relacao`, uma linha por contrato e empresa) e a relação do grupo e do país de origem de cada concessionário ou contratado (`rc-pais-origem`), que cobre contratos de concessão, partilha de produção e cessão onerosa.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/concessionarios` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/relacao-de-concessionarios |
| Licença | Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | semestral (metadados da ANP para a tabela de países de origem) |
| Cobertura | 2026-07 a 2026-07 |
| Unidade (uma linha) | uma empresa signatária de um contrato (`rc-relacao`) ou um concessionário com seu grupo e país (`rc-pais-origem`) |
| Granularidade | espacial: bacia sedimentar e ambiente (terra ou mar) do contrato; país de origem do grupo; temporal: situação dos contratos na data de atualização do arquivo (1/7/2026 segundo a página); sem série temporal |
| Formato bruto | dois CSV (relacao-concessionarios.csv e relacao-pais-origem-concessionarios.csv), separador ponto e vírgula, ISO-8859-1, uma linha de cabeçalho |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 12 |
| Unidades de medida | `percentual_participacao`: % (percentual, 0 a 100) |
| Dados pessoais | `cnpj` (CNPJ de pessoa jurídica); `nome_fantasia` (nome de empresa ou grupo empresarial (pessoa jurídica)); `razao_social` (nome de empresa ou grupo empresarial (pessoa jurídica)); `nome_grupo_economico` (nome de empresa ou grupo empresarial (pessoa jurídica)); `nome_participante` (nome de empresa ou grupo empresarial (pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Fonte:** a tabela de países de origem é da Superintendência de Promoção de Licitações (SPL), com dados do SIGEP (Sistema de Informações Gerenciais de Exploração e Produção); contato rodadas@anp.gov.br (metadados da ANP).
- **Catálogo do fetcher:** 2 arquivos, `rc-relacao` e `rc-pais-origem` (conferido em 2026-11-15). A página oficial indica atualização em 1/7/2026 para os dois arquivos.
- **Metadados da tabela de relação:** o arquivo «metadados-relacao-concessionarios.pdf» da página oficial traz o mesmo texto dos metadados da tabela de países de origem (título «Relação do País de origem dos Concessionários» e colunas `nome_fantasia`, `razao_social`, `nome_grupo_economico` e `nome_pais`); o dicionário das colunas de `rc-relacao` (`nome_rodada`, `numero_contrato`, `fase_contrato`...) não é publicado, e suas descrições aqui são deduzidas do nome e dos valores observados (conferido em 2026-11-15).

## Conteúdo

| Arquivo no lake | Conteúdo | Linhas |
|---|---|---|
| `rc-relacao` | contratos ativos: rodada de origem (`nome_rodada`), número do contrato, fase, nome fantasia, bacia, signatária (CNPJ e nome), participação e ambiente | 1.102 |
| `rc-pais-origem` | concessionários e contratados com razão social, grupo e país de origem do grupo | 118 |

- **Contratos:** 883 contratos em 44 identificadores de rodada ou ciclo (`nome_rodada`); cada um tem exatamente uma linha de operador (prefixo `(Operador) -` em `nome_participante`) e a soma das participações é 100% em todos.
- **Fase e ambiente:** 589 linhas em `Exploração`, 508 em `Produção` e 5 em `Avaliação`; 645 em terra e 457 no mar.
- **País de origem:** 75 dos 118 concessionários têm grupo brasileiro (`BRASIL`); os demais se distribuem em 18 países (Noruega 6; China, Reino Unido e Estados Unidos 4 cada).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `rc-pais-origem` (4); `rc-relacao` (9) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/concessionarios.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições de `rc-pais-origem` vêm dos metadados da ANP; as de `rc-relacao` são deduzidas do nome da coluna e dos valores observados, porque o dicionário dessa tabela não está acessível (ver Origem). O lake guarda `percentual_participacao` como `float64` e o resto como texto. A coluna *Arquivos* diz em qual tabela a coluna aparece; `nome_fantasia` está nas duas, com sentidos diferentes.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_fantasia` | `Nome Fantasia` | texto | Nome fantasia do concessionário, como a fonte publica (em linhas antigas traz o nome do bloco). | — | — |
| `razao_social` | `Razão Social` | texto | Razão social da empresa, como a fonte publica. | — | — |
| `nome_grupo_economico` | `Grupo` | texto | Grupo econômico do concessionário. | — | — |
| `nome_pais` | `País` | texto | País da sede do concessionário, como a fonte publica. | — | — |
| `nome_rodada` | `BID` | texto | Rodada de licitações (BID) em que o contrato foi assinado, como a fonte publica. | — | — |
| `numero_contrato` | `Número Contrato` | texto | Número do contrato, como a fonte publica. | — | — |
| `fase_contrato` | `Fase` | texto | Fase do contrato: exploração, avaliação ou produção. | — | — |
| `nome_bacia` | `Bacia` | texto | Nome da bacia sedimentar, como a fonte publica. | — | — |
| `cnpj` | `CNPJ` | texto | CNPJ, como a fonte publica (com ou sem máscara conforme o arquivo; a máscara não é removida). | — | — |
| `nome_participante` | `Nome` | texto | Nome do participante do consórcio; o operador vem marcado com o prefixo (Operador). | — | — |
| `percentual_participacao` | `% Participação` | número | Participação do concessionário no contrato. | % | — |
| `ambiente` | `Ambiente` | texto | Ambiente (mar ou terra), como a fonte publica. | — | — |

## No lake

- Dataset `anp/concessionarios`, sem partições; um Parquet por tabela, `rc-relacao.parquet` e `rc-pais-origem.parquet`. `percentual_participacao` é `float64` e as demais colunas são texto.
- Os espaços à direita do identificador `nome_rodada` no CSV de origem (`AM1            `) foram removidos na conversão.

## Cuidados de uso

- **Instantâneo, não série.** Cada arquivo reflete o estado na data da atualização; para acompanhar mudanças é preciso guardar arquivos de datas diferentes.
- **CNPJ sem zero à esquerda.** 303 dos 1.102 CNPJs têm 12 ou 13 dígitos, porque a fonte não preserva o zero inicial; complete com zeros à esquerda até 14 dígitos antes de ligar a outras tabelas.
- **Uma linha por empresa, não por contrato.** `numero_contrato` se repete para cada signatária (1.102 linhas para 883 contratos); para contar contratos, use `count(distinct)`.
- **Operador no nome.** O operador é marcado no texto de `nome_participante` com o prefixo `(Operador) - `, e não em coluna própria.
- **Nome fantasia tem dois sentidos.** Em `rc-relacao` identifica o contrato e em `rc-pais-origem`, o concessionário.
- **Metadados da relação ausentes.** O dicionário das colunas de `rc-relacao` não é publicado (o arquivo de metadados da página repete o da tabela de países); trate as descrições como interpretação.
- **Países em maiúsculas e sem padrão de acento** (`CHINA, REPUBLICA POPULAR`); `nome_pais` pode precisar de normalização antes de ligar a tabelas de países.
- **Dados identificáveis.** CNPJ, razão social, grupo e participação são de pessoas jurídicas e públicos; o arquivo não traz pessoas físicas.

## Exemplos

Número de contratos por fase e ambiente na relação de concessionários:

```python
import duckdb

duckdb.sql("""
    SELECT "fase_contrato" AS fase, "ambiente" AS ambiente, count(DISTINCT "numero_contrato") AS contratos
    FROM read_parquet('lake/anp/concessionarios/rc-relacao.parquet')
    GROUP BY ALL
    ORDER BY contratos DESC
""").show()
```

## Referências

- Dados abertos da ANP, Relação de Concessionários: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/relacao-de-concessionarios
- Metadados da tabela de países de origem: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/rc/relacao-pais-origem-concessionarios.pdf
