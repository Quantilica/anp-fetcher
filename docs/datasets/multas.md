---
dataset:
  id: multas
  fonte: anp
  titulo: Multas aplicadas com vencimento a partir de 2016
  resumo: 'Relação anual das multas aplicadas pela ANP em ações de fiscalização, com vencimento a partir de 2016: processo, autuado, vencimento, valor aplicado e valor pago.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/multas-aplicadas-com-vencimento-a-partir-de-2016
  licenca: Creative Commons Atribuição (CC BY), segundo os metadados do conjunto («Licença de uso»); o rodapé do portal da ANP declara, para o conteúdo do site, a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual (metadados da ANP), com extração ao fim de cada exercício
  cobertura:
    inicio: '2016'
    fim: '2025'
  unidade: uma multa aplicada (um processo, com o autuado e o valor), por ano de vencimento
  granularidade:
    espacial: federal (unidade da ANP e UF na sigla da superintendência; sem município do autuado)
    temporal: ano de vencimento da multa (um arquivo por ano, e um para 2016 a 2019); status na data da extração
  formato_bruto: CSV anual (a ANP também publica XLSX), separador ponto e vírgula, UTF-8 com BOM ou CP850, com linhas de título antes do cabeçalho
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 14
  unidades_de_medida:
    valor_multa_aplicada: R$ (reais)
    valor_total_pago: R$ (reais)
    valor_multa: R$ (reais)
    valor_total_pago: R$ (reais)
  dados_pessoais:
  - coluna: cnpj_cpf
    categoria: CNPJ de pessoa jurídica e CPF de pessoa física (11 dígitos) do autuado
  - coluna: razao_social
    categoria: razão social de empresa e nome de pessoa física autuada
  eras:
  - desde: '2016'
    mudanca: 10 colunas, com `numero_auto_infracao`, `data_transito_julgado` e valores sem `R$` (`33000,00`); o arquivo 2016-2019 reúne quatro anos de vencimento
  - desde: '2020'
    mudanca: valores com `R$` e pontos de milhar (`R$ 5.000,00`); os nomes das colunas de valor ganham espaços no início e no fim no cabeçalho da fonte (o conversor os tira e reduz a um os espaços repetidos no meio, como os dois de `Valor  da Multa Aplicada`)
  - desde: '2022'
    mudanca: '`numero_duf` substitui `numero_auto_infracao`; `valor_multa_aplicada` passa a `valor_multa` e `valor_total_pago` a `valor_total_pago`'
  - desde: '2023'
    mudanca: '9 colunas: sai `data_transito_julgado`; `data_vencimento` passa a `data_vencimento`; valores `R$ -` para pagamento zero'
  - desde: '2024'
    mudanca: volta o nome `data_vencimento`; os valores perdem o `R$` (`369000,00`); entra uma coluna sem nome com `SIM` em parte das linhas
  - desde: '2025'
    mudanca: '`data_vencimento` passa a `data_vencimento_grm`; a coluna sem nome desaparece'
  revisado_em: '2026-12-15'
  versao_fetcher: 2.15.1
---

# Multas aplicadas com vencimento a partir de 2016

## Resumo

Relação das multas aplicadas administrativamente pela ANP, decorrentes de autuações em ações de fiscalização, com vencimento a partir de 2016. Cada linha é uma multa, com o status do processo, a unidade da ANP, o número do processo e do auto de infração ou DUF, o autuado (CNPJ ou CPF e razão social), o vencimento, o valor aplicado e o valor total pago. A fonte esclarece que o status e os demais dados representam a situação no momento da extração, feita anualmente ao final de cada exercício (as datas reais de extração variam, ver Origem). Há um arquivo por ano de vencimento (e um para 2016 a 2019).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/multas` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/multas-aplicadas-com-vencimento-a-partir-de-2016 |
| Licença | Creative Commons Atribuição (CC BY), segundo os metadados do conjunto («Licença de uso»); o rodapé do portal da ANP declara, para o conteúdo do site, a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual (metadados da ANP), com extração ao fim de cada exercício |
| Cobertura | 2016 a 2025 |
| Unidade (uma linha) | uma multa aplicada (um processo, com o autuado e o valor), por ano de vencimento |
| Granularidade | espacial: federal (unidade da ANP e UF na sigla da superintendência; sem município do autuado); temporal: ano de vencimento da multa (um arquivo por ano, e um para 2016 a 2019); status na data da extração |
| Formato bruto | CSV anual (a ANP também publica XLSX), separador ponto e vírgula, UTF-8 com BOM ou CP850, com linhas de título antes do cabeçalho |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 14 |
| Unidades de medida | `valor_multa_aplicada`: R$ (reais); `valor_total_pago`: R$ (reais); `valor_multa`: R$ (reais) |
| Dados pessoais | `cnpj_cpf` (CNPJ de pessoa jurídica e CPF de pessoa física (11 dígitos) do autuado); `razao_social` (razão social de empresa e nome de pessoa física autuada) |
| Eras | 2016: 10 colunas, com `numero_auto_infracao`, `data_transito_julgado` e valores sem `R$` (`33000,00`); o arquivo 2016-2019 reúne quatro anos de vencimento; 2020: valores com `R$` e pontos de milhar (`R$ 5.000,00`); os nomes das colunas de valor ganham espaços no início e no fim no cabeçalho da fonte (o conversor os tira e reduz a um os espaços repetidos no meio, como os dois de `Valor  da Multa Aplicada`); 2022: `numero_duf` substitui `numero_auto_infracao`; `valor_multa_aplicada` passa a `valor_multa` e `valor_total_pago` a `valor_total_pago`; 2023: 9 colunas: sai `data_transito_julgado`; `data_vencimento` passa a `data_vencimento`; valores `R$ -` para pagamento zero; 2024: volta o nome `data_vencimento`; os valores perdem o `R$` (`369000,00`); entra uma coluna sem nome com `SIM` em parte das linhas; 2025: `data_vencimento` passa a `data_vencimento_grm`; a coluna sem nome desaparece |
| Revisado em | 2026-12-15 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Fonte:** ANP, Centro de Gestão de Créditos (CGC); contato cobranca@anp.gov.br (metadados da ANP); os arquivos citam o Sistema de Controle de Multas (SICOM) como fonte. A extração é anual, e o status do processo representa a situação no momento dela.
- **Catálogo do fetcher:** 7 arquivos: `multas-2016-2019`, `multas-2020`, `multas-2021`, `multas-2022`, `multas-2023`, `multas-2024` e `multas-2025` (conferido em 2026-11-15). O arquivo de 2021 é publicado como `multas-2021-junho22.xlsx` mas é um CSV em texto, e o fetcher o grava como `.csv`; a página oficial também publica as versões em Excel de 2024 e 2025.
- **Cobertura:** os metadados dão início em 01/01/2016 e cobertura federal; o arquivo de 2025 é o último da página (conferido em 2026-11-15).
- **Preâmbulo e codificação:** cada arquivo começa com linhas de título (órgão, «RELAÇÃO DE MULTAS APLICADAS EM AAAA», data de extração e a fonte, «Sistema de Controle de Multas - SICOM») antes do cabeçalho. Os arquivos de 2016-2019 a 2022 e 2024 são UTF-8 com BOM; os de 2023 e 2025 estão em CP850 (DOS), e o conversor acha o cabeçalho e lê o texto sem corrupção (conferido na amostra: `PETRÓLEO` e demais acentos corretos).
- **Datas de extração do relatório** (do preâmbulo): 2016-2019, 06/02/2020; 2020, fevereiro/2021; 2021, junho/2022; 2022, abril/2022; 2023, junho/2024; 2024, março/2025; 2025, janeiro/2026. O arquivo de 2022 foi extraído em abril de 2022, antes do fim do ano de vencimento, e portanto não reflete a situação do exercício completo.

## Conteúdo

Os sete arquivos do catálogo, todos no lake:

| Arquivo | Linhas | Colunas | Vencimentos | Observação |
|---|---|---|---|---|
| `multas-2016-2019` | 16.440 | 10 | 2016 a 2019 | formato de valor `33000,00`; o cabeçalho da fonte tem espaço no fim do nome da coluna de vencimento |
| `multas-2020` | 2.026 | 10 | 2020 | valores como `R$ 5.000,00`; cabeçalho da fonte com espaços no início e no fim nos nomes das colunas de valor |
| `multas-2021` | 4.976 | 10 | 2021 | a URL termina em `.xlsx`, mas o arquivo é um CSV em texto (gravado como `.csv`) |
| `multas-2022` | 2.996 | 10 | 2022 | `numero_duf` no lugar de `numero_auto_infracao`; `valor_multa` e `valor_total_pago` |
| `multas-2023` | 3.074 | 9 | 2023 | sem `data_transito_julgado`; `data_vencimento`; valores `R$ -` quando nada foi pago |
| `multas-2024` | 3.004 | 10 | 2024 | sem `data_transito_julgado`; coluna sem nome (`coluna_sem_titulo_10`); valores sem `R$` |
| `multas-2025` | 3.395 | 9 | 2025 | sem `data_transito_julgado`; `data_vencimento_grm`; valores sem `R$` |

- **O que é uma linha:** uma multa. `numero_processo` quase não repete (16.390 distintos em 16.440 linhas em 2016-2019; 3.386 em 3.395 em 2025), porque um processo pode ter mais de uma multa; por isso não há chave.
- **Status:** em 2025, 1.583 processos pagos, 827 encaminhados à dívida ativa ou execução fiscal, 469 aguardando análise de recurso e 351 aguardando pagamento (os quatro maiores status).
- **Pessoas físicas:** o campo `cnpj_cpf` traz CPF (11 dígitos) em 150 linhas de 2016-2019 e 20 de 2025.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | 7 arquivos, de 9 a 10 colunas |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/multas.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

Os metadados da ANP para este conjunto não trazem dicionário de colunas (só a ficha geral: título, descrição, licença, periodicidade). As descrições abaixo são deduzidas do nome das colunas e dos valores observados, e dizem isso quando a dedução é incerta. Os nomes mudam entre os arquivos (ver as eras): o lake mantém uma coluna para cada grafia, e a coluna *Arquivos* diz em quais arquivos ela aparece. O conversor tira os espaços do início e do fim dos nomes, de modo que a grafia com espaço e a sem espaço de uma safra a outra são a mesma coluna (`data_vencimento`, `valor_total_pago`, `valor_multa`, `valor_total_pago`). O lake guarda as datas como `date`, os valores em reais como `decimal(20,2)` e o resto como texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `situacao_processo` | `Status Processo` | texto | Situação do processo (pago, aguardando pagamento, dívida ativa...). | — | — |
| `sigla_superintendencia` | `Superintendência` | texto | Superintendência que aplicou a multa (SFI-BA, SFI-RJ...). | — | — |
| `numero_processo` | `Número do Processo` | texto | Número do processo administrativo. | — | — |
| `numero_auto_infracao` | `Auto de Infração` | texto | Número do auto de infração, como a fonte publica (admite S/Nº e vários números). | — | — |
| `cnpj_cpf` | `CNPJ/CPF` | texto | CNPJ ou CPF do autuado, como a fonte publica. | — | — |
| `razao_social` | `Razão Social` | texto | Razão social da empresa, como a fonte publica. | — | — |
| `data_transito_julgado` | `Data Transito Julgado` | data | Data do trânsito em julgado. | — | — |
| `data_vencimento` | `Vencimento` / `Vencimento da Multa` | data | Data de vencimento da multa. | — | — |
| `valor_multa_aplicada` | `Valor da Multa Aplicada` | decimal | Valor da multa aplicada, na coluna que a fonte chama de Valor da Multa Aplicada; em parte dos arquivos vem com o prefixo R$. | R$ | — |
| `valor_total_pago` | `Valor Total Pago (*) (**)` / `Valor Total Pago` | decimal | Valor total pago da multa; a fonte escreve em parte dos arquivos com o prefixo R$ e o hífen (-) em lugar de zero ou de valor ausente, que fica nulo. | R$ | — |
| `numero_duf` | `Número do DUF` | texto | Número do documento único de arrecadação (DUF), como a fonte publica. | — | — |
| `valor_multa` | `Valor da Multa` | decimal | Valor da multa, na coluna que a fonte chama de Valor da Multa; em parte dos arquivos vem com o prefixo R$. | R$ | — |
| `coluna_sem_titulo_10` | `coluna_10` | texto | Coluna sem cabeçalho da planilha, preenchida com SIM em uma linha. | — | — |
| `data_vencimento_grm` | `Vencimento GRM` | data | Data de vencimento da guia de recolhimento da multa (GRM). | — | — |

## No lake

- Dataset `anp/multas`, sem partições; um Parquet por arquivo, `multas-2016-2019.parquet`, `multas-2020.parquet` e assim por diante até `multas-2025.parquet`. As três datas são `date`, os três valores em reais são `decimal(20,2)` e as demais colunas são texto.
- Os espaços no início e no fim dos nomes de coluna saem na conversão: o cabeçalho de 2016-2019 traz `Vencimento ` (com espaço), o de 2020 traz ` Valor  da Multa Aplicada ` (também com dois espaços no meio) e ` Valor Total Pago (*) (**)  `, o de 2021 traz `Valor Total Pago (*) (**) ` e o de 2023 traz ` Valor da Multa ` e ` Valor Total Pago `, e todos viram o mesmo nome sem espaço nas pontas. Os espaços repetidos no meio do nome também viram um só: `Valor  da Multa Aplicada` (dois espaços, em 2020 e 2021) vira `valor_multa_aplicada`, a mesma coluna de 2016-2019.
- A coluna sem nome do arquivo de 2024 é gravada como `coluna_sem_titulo_10`.

## Cuidados de uso

- **Cada arquivo é uma fotografia do status na data de extração do relatório.** O mesmo processo pode aparecer em arquivos de anos diferentes quando tem multas em anos diferentes, mas o status de cada arquivo vale na data da sua extração, não é uma série.
- **Colunas diferentes entre anos.** Para empilhar os arquivos, mapeie `numero_auto_infracao`/`numero_duf`, `data_vencimento`/`data_vencimento`/`data_vencimento_grm`, `valor_multa_aplicada`/`valor_multa` e `valor_total_pago`/`valor_total_pago`. A coluna `data_transito_julgado` existe só de 2016 a 2022.
- **Valores monetários com três formatos na fonte:** `33000,00`, `R$ 5.000,00` e `R$ -` (pagamento zero). O contrato tira o `R$` e lê `decimal(20,2)`; o `-` de `valor_total_pago` é sentinela e fica nulo, não zero: trate-o como zero antes de somar, se for o caso.
- **Valor pago pode superar a multa** (juros e correção): não calcule «percentual pago» sem ver a nota (*) (**) do arquivo original, que o CSV não traz.
- **`cnpj_cpf` mistura pessoa jurídica e pessoa física** (CPF, 11 dígitos, 150 linhas em 2016-2019). Os CPFs e os nomes das pessoas físicas autuadas são dado pessoal; trate-os conforme a LGPD ao publicar.
- **Status com grafias diferentes** (`Dívida Ativa / Execução Fiscal` e `Encaminhado para Dívida Ativa/Execução Fiscal`; `Parcelamento em andamento` e `em Andamento`); normalize antes de agrupar.
- **A multa aplicada não prova a infração:** a ANP publica as multas, com status, mas o autuado pode recorrer.

## Exemplos

Número de multas, soma aplicada e soma paga em 2025, convertendo os valores (que neste arquivo vêm como `369000,00`):

```python
import duckdb

duckdb.sql("""
    SELECT "situacao_processo" AS status, count(*) AS multas,
           round(sum("valor_multa") / 1e6, 1) AS aplicado_milhoes_rs,
           round(sum("valor_total_pago") / 1e6, 1) AS pago_milhoes_rs
    FROM read_parquet('lake/anp/multas/multas-2025.parquet')
    GROUP BY ALL
    ORDER BY multas DESC
""").show()
```

## Referências

- Dados abertos da ANP, Multas aplicadas com vencimento a partir de 2016: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/multas-aplicadas-com-vencimento-a-partir-de-2016
- Metadados do conjunto: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/mav/metadados-multas-aplicadas-2016a2019.pdf
