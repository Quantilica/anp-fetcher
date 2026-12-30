---
dataset:
  id: pdi
  fonte: anp
  titulo: Pesquisa, Desenvolvimento e Inovação (PD&I) — obrigação, PRH-ANP, projetos e unidades credenciadas
  resumo: 'Dados abertos da cláusula de PD&I dos contratos de exploração e produção: obrigação anual por campo, aportes ao PRH-ANP, projetos pelos regulamentos RT 3/2015 e RT 5/2005 e áreas, temas e subtemas das unidades de pesquisa credenciadas.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-pesquisa-e-desenvolvimento-e-inovacao-pd-i
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: 'varia por arquivo: obrigação anual; PRH-ANP semestral; projetos RT 3/2015 e unidades de pesquisa trimestral; RT 5/2005 sem atualização (segundo os metadados da ANP)'
  cobertura:
    inicio: 1992-09
    fim: 2026-07
  unidade: 'depende do arquivo: uma obrigação de um campo e grupo econômico em um ano (`pdi-obrigacao`); um aporte de empresa, em linha de uma tabela larga (`pdi-prh`); um projeto (`pdi-projetos-rt-3-2015`, `pdi-projetos-rt-5-2005`); uma área, tema e subtema de um credenciamento (`pdi-unidades-pesquisa`)'
  granularidade:
    espacial: campo (obrigação), empresa e instituição executora (projetos); UF da unidade de pesquisa (credenciamentos); sem município
    temporal: ano da obrigação (1998 a 2025), data de início e de término dos projetos (1992 a 2026) e ano do credenciamento (de 2013); sem partição no lake
  formato_bruto: quatro CSV (obrigação em UTF-8 com BOM, separado por vírgula; os outros três em ISO-8859-1, separados por ponto e vírgula) e, até dezembro de 2026, uma planilha XLSX (unidades de pesquisa; desde então o servidor entrega o mesmo endereço `.xlsx` como CSV em ISO-8859-1, separado por ponto e vírgula)
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 37
  unidades_de_medida:
    valor_obrigacao: R$ (reais; a fonte escreve `R$ ` antes do número)
    valor_clausula: R$ (reais)
    quantidade_prazo_meses: não informada pelo metadado (provavelmente meses; inteiro)
    ano: ano civil (AAAA)
    valor_aporte_2019: R$ (reais) por ano
    valor_aporte_2020: R$ (reais) por ano
    valor_aporte_2021: R$ (reais) por ano
    valor_aporte_2022: R$ (reais) por ano
    valor_aporte_2023: R$ (reais) por ano
    valor_aporte_2024: R$ (reais) por ano
    valor_aporte_2025: R$ (reais) por ano
    valor_aporte_2026: R$ (reais) por ano
    valor_total_aportes: R$ (reais), de 2019 em diante
  dados_pessoais:
  - coluna: nome_grupo_economico
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  - coluna: nome_empresa
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  - coluna: nome_empresa_responsavel
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  - coluna: nome_demais_proponentes
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  - coluna: 'EMPRESA PETROLÍFERA EXECUTORA '
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  - coluna: nome_empresa_brasileira_executora
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  - coluna: nome_instituicao_executora
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  - coluna: nome_unidade_pesquisa_executora
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  - coluna: nome_empresa_petrolifera
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  - coluna: nome_instituicao_credenciada_executora
    categoria: nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)
  eras:
  - desde: '1992'
    mudanca: projetos pelo Regulamento Técnico ANP nº 5/2005 (datas de início de 1992 a 2017); revogado pela Resolução ANP nº 50/2015, com regra de transição que permitiu contratar projetos por ele até 31/03/2017, e por isso sem nova atualização
  - desde: '2016'
    mudanca: projetos pelo Regulamento Técnico ANP nº 3/2015 (datas de início de 2016 a 2026, atualizados trimestralmente), com áreas, temas e subtemas conforme o Anexo I da Resolução ANP nº 918/2023
  - desde: '2023'
    mudanca: 'credenciamento de unidades de pesquisa conforme a Resolução ANP nº 917/2023; o PRH-ANP traz os aportes de 2019 a 2026, conforme a Resolução ANP nº 918/2023 (metadado: RANP nº 918/23)'
  revisado_em: '2026-12-15'
  versao_fetcher: 2.15.1
---

# Pesquisa, Desenvolvimento e Inovação (PD&I) — obrigação, PRH-ANP, projetos e unidades credenciadas

## Resumo

A Lei nº 9.478/1997 deu à ANP a atribuição de estimular a pesquisa e a adoção de novas tecnologias, e os contratos de exploração e produção dispõem, desde a Rodada Zero, da Cláusula de PD&I, que obriga a aplicar um percentual da receita bruta da produção, segundo as condições de cada modalidade de contrato. A ANP é responsável por analisar, aprovar, acompanhar e fiscalizar a aplicação desses recursos. Este grupo reúne cinco arquivos da página de dados abertos de PD&I: a obrigação de investimento gerada por campo e empresa (`pdi-obrigacao`), os aportes das petrolíferas ao Programa de Recursos Humanos da ANP (`pdi-prh`), os projetos contratados pelo Regulamento Técnico ANP nº 3/2015 (`pdi-projetos-rt-3-2015`) e pelo anterior, nº 5/2005 (`pdi-projetos-rt-5-2005`), e as áreas, temas e subtemas em que cada unidade de pesquisa está credenciada (`pdi-unidades-pesquisa`).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/pdi` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-pesquisa-e-desenvolvimento-e-inovacao-pd-i |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | varia por arquivo: obrigação anual; PRH-ANP semestral; projetos RT 3/2015 e unidades de pesquisa trimestral; RT 5/2005 sem atualização (segundo os metadados da ANP) |
| Cobertura | 1992-09 a 2026-07 |
| Unidade (uma linha) | depende do arquivo: uma obrigação de um campo e grupo econômico em um ano (`pdi-obrigacao`); um aporte de empresa, em linha de uma tabela larga (`pdi-prh`); um projeto (`pdi-projetos-rt-3-2015`, `pdi-projetos-rt-5-2005`); uma área, tema e subtema de um credenciamento (`pdi-unidades-pesquisa`) |
| Granularidade | espacial: campo (obrigação), empresa e instituição executora (projetos); UF da unidade de pesquisa (credenciamentos); sem município; temporal: ano da obrigação (1998 a 2025), data de início e de término dos projetos (1992 a 2026) e ano do credenciamento (de 2013); sem partição no lake |
| Formato bruto | quatro CSV (obrigação em UTF-8 com BOM, separado por vírgula; os outros três em ISO-8859-1, separados por ponto e vírgula) e, até dezembro de 2026, uma planilha XLSX (unidades de pesquisa; desde então o servidor entrega o mesmo endereço `.xlsx` como CSV em ISO-8859-1, separado por ponto e vírgula) |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 37 |
| Unidades de medida | `valor_obrigacao`: R$ (reais; a fonte escreve `R$ ` antes do número); `valor_clausula`: R$ (reais); `quantidade_prazo_meses`: não informada pelo metadado (provavelmente meses; inteiro); `ano`: ano civil (AAAA); `valor_aporte_2019`: R$ (reais) por ano; `valor_aporte_2020`: R$ (reais) por ano; `valor_aporte_2021`: R$ (reais) por ano; `valor_aporte_2022`: R$ (reais) por ano; `valor_aporte_2023`: R$ (reais) por ano; `valor_aporte_2024`: R$ (reais) por ano; `valor_aporte_2025`: R$ (reais) por ano; `valor_aporte_2026`: R$ (reais) por ano; `valor_total_aportes`: R$ (reais), de 2019 em diante |
| Dados pessoais | `nome_grupo_economico` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)); `nome_empresa` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)); `nome_empresa_responsavel` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)); `nome_demais_proponentes` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)); `EMPRESA PETROLÍFERA EXECUTORA ` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)); `nome_empresa_brasileira_executora` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)); `nome_instituicao_executora` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)); `nome_unidade_pesquisa_executora` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)); `nome_empresa_petrolifera` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)); `nome_instituicao_credenciada_executora` (nome de empresa, instituição ou unidade de pesquisa (pessoa jurídica)) |
| Eras | 1992: projetos pelo Regulamento Técnico ANP nº 5/2005 (datas de início de 1992 a 2017); revogado pela Resolução ANP nº 50/2015, com regra de transição que permitiu contratar projetos por ele até 31/03/2017, e por isso sem nova atualização; 2016: projetos pelo Regulamento Técnico ANP nº 3/2015 (datas de início de 2016 a 2026, atualizados trimestralmente), com áreas, temas e subtemas conforme o Anexo I da Resolução ANP nº 918/2023; 2023: credenciamento de unidades de pesquisa conforme a Resolução ANP nº 917/2023; o PRH-ANP traz os aportes de 2019 a 2026, conforme a Resolução ANP nº 918/2023 (metadado: RANP nº 918/23) |
| Revisado em | 2026-12-15 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- Cinco arquivos na página de dados abertos de PD&I da ANP, em `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-pdi/`: `obrigacaopdi.csv` (32.981 bytes), `investimentos-prh.csv` (1.958), `projetos-rt-3-2015.csv` (4.026.880), `projetos-rt-5-2005.csv` (1.338.674) e `dados-abertos-unidades-pesquisa-area-tema-subtema.xlsx` (137.149; uma aba `Dados_Abertos_Unidades_Pesquisa`). Em 2026-12-14 esse endereço devolvia um CSV de 616.926 bytes (4.765 linhas, ISO-8859-1, `;`), com as mesmas cinco colunas; o fetcher o grava como `.csv`. Tamanhos conferidos na coleta de 2026-11-15.
- Fonte do dado, segundo os metadados em PDF: ANP/STM (Superintendência de Tecnologia e Meio Ambiente). Obrigação: a SPG informa à STM a receita bruta de produção para calcular a obrigação por campo e empresa; periodicidade anual; "até 2025" (atualizado em 02/03/2026). PRH-ANP: aportes registrados no SEI (RANP nº 918/23), semestral, atualizado em 16/06/2026; contato prh@anp.gov.br. Projetos RT 3/2015: I-Engine (https://engine.anp.gov.br), planos de trabalho (PTR) conforme a Resolução ANP nº 918/2023, trimestral, projetos iniciados até 30/06/2026; contato autorizacaopreviaped@anp.gov.br. Projetos RT 5/2005: tabelas da STM, sem atualização (atualizado em 09/03/2026). Unidades de pesquisa: SIPED (https://siped.anp.gov.br/), Resolução ANP nº 917/2023, trimestral; contato credenciamentoped@anp.gov.br.
- A página lista também "Unidades de Pesquisa Credenciadas (PD&I)", com colunas de sigla, instituição, unidade e coordenador, e seu metadado (`metadado-unidades-pesquisa.pdf`), mas o arquivo de dados dessa lista não está no catálogo do fetcher (o link `unidades-pesquisa-credenciadas` respondeu 403 na coleta de 2026-11-15, e a ficha não foi verificada); o catálogo tem só a planilha de áreas, temas e subtemas.
- O servidor não informa a data de modificação dos arquivos; o sufixo `@AAAAMMDD` do bruto é a data da coleta (2026-11-15).

## Conteúdo

Os cinco arquivos do catálogo, todos no lake:

| Arquivo | Linhas | Colunas | Período | Observação |
|---|---|---|---|---|
| `pdi-obrigacao` | 780 | 4 | 1998 a 2025 | uma linha por campo, grupo econômico e ano; 59 campos e 17 grupos; `valor_obrigacao` em texto `R$ 1884529,15` |
| `pdi-prh` | 18 | 10 | 2019 a 2026 | tabela larga de aportes por empresa e ano (`nome_empresa`, `valor_aporte_2019` a `valor_aporte_2026`, `valor_total_aportes`) |
| `pdi-projetos-rt-3-2015` | 7.974 | 17 | início 2016 a 2026 | 5.682 projetos e 2.292 linhas totalmente vazias do fim do arquivo; todos têm `nome_area`, `nome_tema` e `nome_subtema` |
| `pdi-projetos-rt-5-2005` | 10.102 | 9 | início 1992 a 2017 | 10.102 projetos; término de 1996 a 2023; só 1.091 têm autorização |
| `pdi-unidades-pesquisa` | 4.486 | 5 | credenciamentos de 2013 a 2026 | 1.166 credenciamentos em 26 UFs, uma linha por credenciamento, área, tema e subtema |

- **Obrigação (`pdi-obrigacao`):** a soma anual vai de R$ 1,9 milhão (1998) a R$ 4,4 bilhões (2022), com R$ 4,3 bilhões em 2025; o total do arquivo é R$ 38,8 bilhões. O campo com maior obrigação acumulada é `TUPI` (R$ 10,2 bilhões), seguido de `BÚZIOS_ECO` (R$ 3,1) e `RONCADOR` (R$ 3,0). `Petrobras` aparece em 504 das 780 linhas.
- **PRH-ANP (`pdi-prh`):** o total aportado de 2019 a 2026, na linha de totais, é R$ 468.404.806,28; a Petrobras responde por R$ 284 milhões, a Shell por R$ 55,3 milhões e a Equinor por R$ 30,6 milhões, entre 15 empresas.
- **Projetos RT 3/2015:** `PETROBRAS` é a responsável por 4.715 dos 5.682 projetos (`SHELL`, 359; `PETROGAL`, 111; `TOTAL`, 107). A soma de `valor_clausula` é R$ 43,7 bilhões, com 4,3 bilhões em projetos iniciados em 2022, 6,2 em 2023, 12,8 em 2024 e 8,9 em 2025; `PESQUISA APLICADA` (2.898) e `DESENVOLVIMENTO EXPERIMENTAL` (1.158) são as qualificações mais comuns.
- **Projetos RT 5/2005:** `PETROBRAS` responde por 9.823 dos 10.102 projetos; os inícios chegam a 1.047 em 2005.

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/pdi.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados em PDF da ANP de cada arquivo ("Obrigação de Investimentos em PD&I", "Investimentos realizados no PRH-ANP", "Projetos de PD&I - RT 3/2015", "Projetos de PD&I - RT 5/2005" e "Credenciamento de unidades de pesquisa: áreas, temas e subtemas"); as contagens vêm da amostra do lake (2026-11-15), que cobre os cinco arquivos inteiros. Os metadados dão valores e datas como número e data, mas o lake os guarda como texto.
As colunas `nome_area`, `nome_tema` e `nome_subtema` (projetos RT 3/2015 e unidades de pesquisa) e `nome_empresa_brasileira_executora` (RT 3/2015 e RT 5/2005) são compartilhadas; `nome_area`, de `pdi-obrigacao`, é outra coluna (campo). Os nomes das colunas `nome_empresa_petrolifera_executora` e `valor_clausula` têm espaços no início ou no fim na fonte; o conversor os tira, e o lake guarda os nomes sem espaço nas pontas. A coluna *Arquivos* diz em quais tabelas cada coluna aparece.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_area` | `Área` / `ÁREA` | texto | Área de atuação do projeto ou campo de origem da obrigação, como a fonte publica. | — | — |
| `nome_grupo_economico` | `Grupo Econômico` | texto | Grupo econômico da empresa. | — | — |
| `valor_obrigacao` | `Valor da Obrigação` | decimal | Valor da obrigação de investimento em pesquisa, desenvolvimento e inovação (PD&I) do campo ou do ano. | R$ | — |
| `ano` | `Ano` | inteiro | Ano de referência do registro. | — | — |
| `nome_empresa` | `Empresa` | texto | Nome da empresa petrolífera. | — | — |
| `valor_aporte_2019` | `2019` | decimal | Valor aportado pela empresa em 2019 (aporte do ano); R$ - é zero aportado e fica nulo. | R$ | — |
| `valor_aporte_2020` | `2020` | decimal | Valor aportado pela empresa em 2020 (aporte do ano); R$ - é zero aportado e fica nulo. | R$ | — |
| `valor_aporte_2021` | `2021` | decimal | Valor aportado pela empresa em 2021 (aporte do ano); R$ - é zero aportado e fica nulo. | R$ | — |
| `valor_aporte_2022` | `2022` | decimal | Valor aportado pela empresa em 2022 (aporte do ano); R$ - é zero aportado e fica nulo. | R$ | — |
| `valor_aporte_2023` | `2023` | decimal | Valor aportado pela empresa em 2023 (aporte do ano); R$ - é zero aportado e fica nulo. | R$ | — |
| `valor_aporte_2024` | `2024` | decimal | Valor aportado pela empresa em 2024 (aporte do ano); R$ - é zero aportado e fica nulo. | R$ | — |
| `valor_aporte_2025` | `2025` | decimal | Valor aportado pela empresa em 2025 (aporte do ano); R$ - é zero aportado e fica nulo. | R$ | — |
| `valor_aporte_2026` | `2026` | decimal | Valor aportado pela empresa em 2026 (aporte do ano); R$ - é zero aportado e fica nulo. | R$ | — |
| `valor_total_aportes` | `Total por Empresa` | decimal | Total aportado pela empresa nos anos da tabela. | R$ | — |
| `numero_anp` | `Nº ANP` | texto | Número do projeto na ANP. | — | — |
| `titulo` | `TITULO` / `TÍTULO` | texto | Título do projeto. | — | — |
| `nome_empresa_responsavel` | `EMPRESA RESPONSÁVEL` | texto | Empresa responsável pelo projeto. | — | — |
| `nome_demais_proponentes` | `DEMAIS PROPONENTES` | texto | Demais empresas proponentes do projeto. | — | — |
| `qualificacao` | `QUALIFICAÇÃO` | texto | Qualificação do projeto (pesquisa aplicada, desenvolvimento experimental, protótipo...). | — | — |
| `objetivo` | `OBJETIVO` | texto | Objetivo do projeto, como a fonte publica. | — | — |
| `nome_tema` | `TEMA` | texto | Tema do projeto. | — | — |
| `nome_subtema` | `SUBTEMA` | texto | Subtema do projeto. | — | — |
| `nome_empresa_petrolifera_executora` | `EMPRESA PETROLÍFERA EXECUTORA` | texto | Empresa petrolífera que executa o projeto. | — | — |
| `nome_empresa_brasileira_executora` | `EMPRESA BRASILEIRA EXECUTORA` | texto | Empresa brasileira que executa o projeto. | — | — |
| `nome_instituicao_executora` | `INSTITUIÇÃO EXECUTORA` | texto | Instituição que executa o projeto. | — | — |
| `nome_unidade_pesquisa_executora` | `UNIDADE DE PESQUISA EXECUTORA` | texto | Unidade de pesquisa que executa o projeto. | — | — |
| `numero_autorizacao` | `Nº AUTORIZAÇÃO` / `AUTORIZAÇÃO` | texto | Número (número/ano) da autorização do projeto. | — | — |
| `data_inicio` | `DATA INÍCIO` / `DATA DE INÍCIO` | data | Data de início do projeto. | — | — |
| `quantidade_prazo_meses` | `PRAZO` | inteiro | Prazo do projeto, em meses. | meses | — |
| `valor_clausula` | `VALOR CLAUSULA` | decimal | Valor do projeto previsto na cláusula de PD&I. | R$ | — |
| `numero_projeto` | `Nº PROJETO` | texto | Número do projeto. | — | — |
| `nome_empresa_petrolifera` | `EMPRESA PETROLÍFERA` | texto | Empresa petrolífera responsável pelo investimento. | — | — |
| `data_termino` | `DATA DE TÉRMINO` | data | Data de término do projeto. | — | — |
| `nome_instituicao_credenciada_executora` | `INSTITUIÇÃO CREDENCIADA EXECUTORA` | texto | Instituição credenciada que executa o projeto. | — | — |
| `descricao_data_publicacao` | `DATA DE PUBLICAÇÃO` | texto | Data de publicação do credenciamento, em texto: dd/mm/aaaa, mas em parte das linhas a célula traz mais de uma data e quebras de linha, como a fonte publica. | — | — |
| `numero_credenciamento` | `Nº CRED.` | texto | Número (número/ano) do credenciamento da instituição. | — | — |
| `sigla_uf` | `UF` | texto | Sigla da UF da instituição credenciada. | — | — |

## No lake

- Dataset `anp/pdi`, sem partição: um Parquet por arquivo, `pdi-obrigacao.parquet`, `pdi-prh.parquet`, `pdi-projetos-rt-3-2015.parquet`, `pdi-projetos-rt-5-2005.parquet` e `pdi-unidades-pesquisa.parquet`.
- As colunas são tipadas pelo contrato: datas (`data_inicio`, `data_termino`) como `date`, os valores em reais (`valor_obrigacao`, `valor_clausula` e, em `pdi-prh`, `valor_aporte_2019` a `valor_aporte_2026` e `valor_total_aportes`) como `decimal(20,2)`, `ano` e o prazo em meses como inteiro e o resto texto. O conversor casa os cabeçalhos da fonte (com acentos, `º` e espaços, que ele ignora) com os nomes `snake_case` do contrato, tira os espaços do início ou do fim de dois deles (os de `nome_empresa_petrolifera_executora` e `valor_clausula`) e converte o `-` usado como vazio no RT 5/2005 em valor nulo.
- `pdi-prh` tem cabeçalho (`nome_empresa`, os anos de `valor_aporte_2019` a `valor_aporte_2026` e `valor_total_aportes`) e valores numéricos: `R$ 1.700.649,95` vira número (`Float64`) e `R$ -` vira nulo (desde a versão 2.14.0; antes o cabeçalho ia para o dado e as colunas se chamavam `coluna_2` a `coluna_10`).

## Cuidados de uso

- **`pdi-prh` é uma tabela larga.** Há uma coluna por ano de aporte (`valor_aporte_2019` a `valor_aporte_2026`) e `valor_total_aportes`, e a fonte traz também uma linha de totais; confira a coluna `nome_empresa` antes de somar por empresa, para não contar o total duas vezes. `R$ -` (nada aportado) é nulo, e `CNOOC` não tem valor antes de 2026.
- **Linhas vazias em `pdi-projetos-rt-3-2015`.** Das 7.974 linhas, 2.292 não têm nenhum campo (o CSV termina com linhas `;;;;`); filtre `numero_anp IS NOT NULL`. A coluna `valor_clausula` (`decimal(20,2)`) fica nula nessas linhas.
- **Valores monetários em dois formatos na fonte.** `valor_obrigacao` vem como `R$ 1884529,15` (sem ponto de milhar) e `valor_clausula` como `R$ 3.012.578,00` (com ponto de milhar); o PRH já vem como número. O contrato tira o `R$ ` e lê todos como `decimal(20,2)`.
- **`nome_area` e `nome_area` não são a mesma coisa.** Em `pdi-obrigacao` é o nome do campo; nos projetos RT 3/2015 e nas unidades é a área temática do Anexo I da Resolução 918/2023. Como diferem só na caixa, cuidado com consultas que ignoram caixa (o DuckDB, por exemplo, une as duas ao empilhar com `union_by_name`).
- **Datas fora da faixa.** `data_inicio` e as datas do RT 5/2005 vêm em `DD/MM/AAAA`; no RT 3/2015, a data mais recente (01/07/2026) é posterior ao rótulo "projetos iniciados até 30/06/2026" da página; as datas são `date`, então ordenam direto, mas confira essa data antes de tratá-la como "iniciada até 30/06/2026".
- **`quantidade_prazo_meses` sem unidade.** O metadado não diz a unidade; os valores (12, 24, 36, 48, 60) sugerem meses, mas isso é dedução.
- **Texto livre e empresas repetidas.** `nome_demais_proponentes` e `nome_empresa_petrolifera` listam empresas separadas por `; `; a grafia varia (`TOTAL`, `Total Energies`, `TotalEnergies`), e `titulo`/`titulo` e `objetivo` não são padronizados. Os dois regulamentos usam colunas diferentes (`titulo`, com acento, no RT 5/2005 e `titulo`, sem acento, no RT 3/2015).
- **Obrigação não é gasto.** A obrigação é o valor devido pela receita da produção; o quanto foi efetivamente aplicado em projetos está em `pdi-projetos-rt-3-2015` (valor estimado no PTR) e no PRH; não são séries comparáveis diretamente.
- **Dados pessoais.** Há nomes de empresas, instituições e unidades de pesquisa (pessoas jurídicas); os arquivos do catálogo não trazem coordenadores nem outras pessoas físicas (os coordenadores estão em arquivo não coletado).
- **Chave.** `numero_anp` e `numero_projeto` são únicos em seus arquivos (nas linhas não vazias), mas, por serem cinco tabelas, a chave do dataset fica vazia.

## Exemplos

Obrigação de investimento em PD&I por ano (a coluna vem como `R$ 1884529,15`, sem ponto de milhar, e é convertida em número):

```python
import duckdb

duckdb.sql("""
    SELECT "ano",
           count(*) AS campos_com_obrigacao,
           round(sum("valor_obrigacao") / 1e6, 1) AS milhoes_reais
    FROM read_parquet('lake/anp/pdi/pdi-obrigacao.parquet')
    WHERE "ano" >= 2020
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Dados abertos de PD&I (ANP): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-pesquisa-e-desenvolvimento-e-inovacao-pd-i
- Metadados (PDF), na pasta https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-pdi/: `metadado-obrigacao-pdi.pdf`, `metadado-investimento-prh.pdf`, `metadado-projeto-rt-3-2015.pdf`, `metadado-projeto-rt-5-2005.pdf`, `metadados-unidades-pesquisa-area-tema-subtema.pdf` e `metadado-unidades-pesquisa.pdf`.
- Regulamento Técnico ANP nº 3/2015; Resoluções ANP nº 50/2015, nº 917/2023 e nº 918/2023, citadas nos metadados.
