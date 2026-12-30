---
dataset:
  id: producao-poco-abertos-presal
  fonte: anp
  titulo: Produção de petróleo e gás natural por poço (dados abertos) — campos do pré-sal
  resumo: 'Variante `producao-poco-abertos-presal` do grupo `producao-poco-abertos` (partições `ano`, `mes`): Produção mensal de petróleo e gás natural por poço, com campo, operador, instalação e características do óleo e do gás, de 2005 a 2023, em ZIP anuais e mensais da ANP.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco
  licenca: Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal (publicado com dois meses de defasagem); o fetcher lê ZIP anuais de 2005 a 2020 e ZIP mensais de 2021 a 2023
  cobertura:
    inicio: 2021-01
    fim: 2023-12
  unidade: um registro de produção de um poço em um mês (`competencia`), com instalação de destino e, quando há, a corrente de petróleo; um mesmo poço pode ter mais de uma linha no mês
  granularidade:
    espacial: poço (nome ANP), com campo, bacia e estado; ambiente terra, mar ou pré-sal
    temporal: mês de referência (`competencia`, AAAA/MM)
  formato_bruto: ZIP com CSV por ambiente (terra, mar e, desde 2020, pré-sal), separados por vírgula, com decimal em vírgula e ponto de milhar; os ZIP anuais contêm um CSV por ambiente por ano (2005 a 2019) ou por mês (2020)
  lake:
    estado: convertido
    particoes:
    - ano
    - mes
    chave: []
    colunas: 52
  unidades_de_medida:
    vazao_oleo: bbl/dia
    vazao_condensado: bbl/dia
    vazao_petroleo: bbl/dia
    vazao_agua: bbl/dia
    vazao_gas_natural_associado: mil m³/dia
    vazao_gas_natural_nao_associado: mil m³/dia
    vazao_gas_natural_total: mil m³/dia
    vazao_gas_royalties: mil m³/dia
    quantidade_horas_producao: horas por mês
    grau_api: °API
    poder_calorifico_superior: kJ/m³
    densidade_glp_gas: kg/m³
    densidade_glp_liquido: kg/m³
  dados_pessoais:
  - coluna: nome_operador
    categoria: nome fantasia de empresa operadora (pessoa jurídica)
  eras:
  - desde: '2005'
    mudanca: ZIP anuais de 2005 a 2020 com 20 colunas no lake (produção em bbl/dia e Mm³/dia, instalação de destino a partir de 2009 e tempo de produção); o ZIP de 2008 da amostra não preenche `nome_instalacao_destino` nem `tipo_instalacao`
  - desde: '2020'
    mudanca: o ZIP de 2020 traz 12 CSV por ambiente e passa a ter 48 colunas, com corrente, grau API, frações de destilados, composição do gás, densidades e PCS; de setembro de 2020 em diante entra `data_hora_atualizacao` (49 colunas); aparece o arquivo de pré-sal
  - desde: '2021'
    mudanca: arquivos mensais (um ZIP por mês, com `producao_Mar`, `producao_Presal` e `producao_Terra`), 49 colunas
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Produção de petróleo e gás natural por poço (dados abertos) — campos do pré-sal

## Resumo

Produção mensal de petróleo (óleo e condensado, em barris por dia), gás natural (em milhares de m³ por dia) e água de cada poço em produção no Brasil, com localização (campo, bacia, estado), titularidade (operador e número do contrato), instalação de destino, tempo de produção e, desde 2020, características físico-químicas do petróleo (grau API, frações de destilados) e do gás (composição em volume, densidades e poder calorífico). Os dados vêm do SIGEP e são publicados com defasagem de dois meses: as operadoras enviam os Boletins Mensais de Produção (BMP) na primeira quinzena do mês seguinte, a ANP confere e valida na segunda quinzena e publica no mês subsequente. Cada ZIP traz um CSV por ambiente: terra, mar e pré-sal (este último é um subconjunto de mar).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/producao-poco-abertos-presal` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco |
| Licença | Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal (publicado com dois meses de defasagem); o fetcher lê ZIP anuais de 2005 a 2020 e ZIP mensais de 2021 a 2023 |
| Cobertura | 2021-01 a 2023-12 |
| Unidade (uma linha) | um registro de produção de um poço em um mês (`competencia`), com instalação de destino e, quando há, a corrente de petróleo; um mesmo poço pode ter mais de uma linha no mês |
| Granularidade | espacial: poço (nome ANP), com campo, bacia e estado; ambiente terra, mar ou pré-sal; temporal: mês de referência (`competencia`, AAAA/MM) |
| Formato bruto | ZIP com CSV por ambiente (terra, mar e, desde 2020, pré-sal), separados por vírgula, com decimal em vírgula e ponto de milhar; os ZIP anuais contêm um CSV por ambiente por ano (2005 a 2019) ou por mês (2020) |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | — |
| Colunas | 52 |
| Unidades de medida | `vazao_oleo`: bbl/dia; `vazao_condensado`: bbl/dia; `vazao_petroleo`: bbl/dia; `vazao_agua`: bbl/dia; `vazao_gas_natural_associado`: mil m³/dia; `vazao_gas_natural_nao_associado`: mil m³/dia; `vazao_gas_natural_total`: mil m³/dia; `vazao_gas_royalties`: mil m³/dia; `quantidade_horas_producao`: horas por mês; `grau_api`: °API; `poder_calorifico_superior`: kJ/m³; `densidade_glp_gas`: kg/m³; `densidade_glp_liquido`: kg/m³ |
| Dados pessoais | `nome_operador` (nome fantasia de empresa operadora (pessoa jurídica)) |
| Eras | 2005: ZIP anuais de 2005 a 2020 com 20 colunas no lake (produção em bbl/dia e Mm³/dia, instalação de destino a partir de 2009 e tempo de produção); o ZIP de 2008 da amostra não preenche `nome_instalacao_destino` nem `tipo_instalacao`; 2020: o ZIP de 2020 traz 12 CSV por ambiente e passa a ter 48 colunas, com corrente, grau API, frações de destilados, composição do gás, densidades e PCS; de setembro de 2020 em diante entra `data_hora_atualizacao` (49 colunas); aparece o arquivo de pré-sal; 2021: arquivos mensais (um ZIP por mês, com `producao_Mar`, `producao_Presal` e `producao_Terra`), 49 colunas |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa 52 ZIP de `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-producao-de-petroleo-e-gas-natural-por-poco/`: um por ano de 2005 a 2020 (`producao-por-poco-<ano>.zip`, na pasta de cada período) e um por mês de 2021 a 2023 (`2021/`, `2022/` e `2023/`, com nomes que variam, como `2021_01_producao.zip`, `producao-2022-01.zip` e `producao-01.zip`). A página oficial diz "Produção por Poço 2024 em diante" e remete à Consulta de Dados Públicos da ANP, que o fetcher não coleta.
- Fonte do dado, segundo o metadado "Dados de Produção por Poço" (PDF, atualizado em 11/3/2026): Superintendência de Dados Técnicos (SDT) da ANP, a partir do SIGEP; periodicidade mensal; contato consulta_pocos@anp.gov.br. Há um segundo metadado para a série 2005-2017 (com as 20 primeiras colunas).
- **Dois conjuntos independentes de ZIP anuais:** o grupo `ppg` baixa ZIP por poço de 2005 a 2023 da página de dados estatísticos (`.../dados-estatisticos/de/ppg/pp/producao-pocos-<ano>.zip`), com decimal em ponto; as duas coleções cobrem os mesmos anos e podem se sobrepor. Não foi conferida a igualdade de conteúdo.
- No bruto: `producao-poco-abertos/producao-poco-da_<ano>@AAAAMMDD.zip` (anual) ou `producao-poco-da_<ano>-<mês>@AAAAMMDD.zip` (mensal); o sufixo é a data da coleta. Na amostra, de 0,3 MB (um mês) a 4,3 MB (2020).

## Conteúdo

- **Uma linha por registro de produção.** Cada linha traz a vazão média do mês de um poço (`vazao_petroleo`, gás em Mm³/dia, água em bbl/dia), com a instalação de destino. Na amostra de janeiro de 2023 em mar, 601 poços ocupam 839 linhas: o mesmo poço pode repetir (por exemplo, `7-OATP-1-RJS` tem quatro linhas, com `Petróleo` de 275 a 14.373 bbl/dia, mesma instalação e mesma corrente). O metadado da ANP não explica a repetição.
- **Terra, mar e pré-sal.** O CSV de pré-sal contém só poços do polígono do pré-sal, que também estão no CSV de mar (em janeiro de 2023, os 346 poços de pré-sal estão todos em mar). Somar mar e pré-sal conta duas vezes.
- **Características do óleo e do gás (a partir de 2020).** `nome_corrente`, `grau_api`, as frações de destilados e a composição do gás vêm preenchidas só em parte das linhas (1.080 de 6.310 linhas de janeiro de 2023 não têm `nome_corrente`).

Quatro datasets do lake, por granularidade do arquivo e por ambiente:

| Dataset do lake | Partições | Conteúdo | Amostra |
|---|---|---|---|
| `producao-poco-abertos` | `ano`, `mes` | terra e mar de ZIP mensais (2021 a 2023) | 2021-03, 2022-02, 2023-01 e 2023-02 |
| `producao-poco-abertos-presal` | `ano`, `mes` | pré-sal de ZIP mensais | os mesmos quatro meses |
| `producao-poco-abertos-anual` | `ano` | terra e mar de ZIP anuais (2005 a 2020) | 2008 e 2020 (12 meses) |
| `producao-poco-abertos-anual-presal` | `ano` | pré-sal do ZIP de 2020 | 12 meses de 2020 |

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2008 | `producao-poco-abertos-anual` (20); `producao-poco-abertos-anual` (20) |
| 2020 | 36 arquivos, de 48 a 49 colunas |
| 2021 | `producao-poco-abertos` (49); `producao-poco-abertos` (49); `producao-poco-abertos-presal` (49) |
| 2022 | `producao-poco-abertos` (49); `producao-poco-abertos` (49); `producao-poco-abertos-presal` (49) |
| 2023 | `producao-poco-abertos` (49); `producao-poco-abertos` (49); `producao-poco-abertos` (49); `producao-poco-abertos` (49); `producao-poco-abertos-presal` (49); `producao-poco-abertos-presal` (49) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/producao-poco-abertos-presal.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do metadado "Dados de Produção por Poço" (PDF da ANP, atualizado em 11/3/2026, que traz também o nome antigo e o atual de cada coluna). O metadado dá `numero_contrato` como texto, o período como `AAAA/MM` e os percentuais como número; no lake `competencia` e `competencia_carga` são `date`; `data_hora_atualizacao` é `timestamp`; `quantidade_horas_producao` é inteiro; 32 colunas são `float64`; as demais (16) são texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_uf` | `Estado` | texto | Nome da unidade da federação do poço, como a fonte publica. | — | 2021-01 a 2023-12 |
| `nome_bacia` | `Bacia` | texto | Nome da bacia sedimentar do poço (ou do campo, no arquivo de produção por campo de 2016). | — | 2021-01 a 2023-12 |
| `nome_poco_anp` | `Nome Poço ANP` | texto | Nome do poço na ANP; nos arquivos de 2019 a fonte o grava sob o cabeçalho ANP, que o conversor traduz. | — | 2021-01 a 2023-12 |
| `nome_poco_operador` | `Nome Poço Operador` | texto | Nome do poço no operador; nos arquivos de 2019 a fonte o grava sob o cabeçalho Operador, que o conversor traduz. | — | 2021-01 a 2023-12 |
| `nome_campo` | `Campo` | texto | Nome do campo de produção, como a fonte publica. | — | 2021-01 a 2023-12 |
| `nome_operador` | `Operador` | texto | Nome da empresa operadora do campo; nos arquivos de 2019 a fonte o grava sob o cabeçalho Operadora, que o conversor traduz. | — | 2021-01 a 2023-12 |
| `numero_contrato` | `Número do Contrato` | texto | Número do contrato de concessão ou partilha do campo. | — | 2021-01 a 2023-12 |
| `competencia` | `Período` | data | Mês de referência da produção (primeiro dia do mês); a fonte grava AAAA/MM. | — | 2021-01 a 2023-12 |
| `vazao_oleo` | `Óleo (bbl/dia)` | número | Vazão média de óleo do poço no mês. | bbl/d | 2021-01 a 2023-12 |
| `vazao_condensado` | `Condensado (bbl/dia)` | número | Vazão média de condensado do poço no mês. | bbl/d | 2021-01 a 2023-12 |
| `vazao_petroleo` | `Petróleo (bbl/dia)` | número | Vazão média de petróleo (óleo mais condensado) do poço no mês. | bbl/d | 2021-01 a 2023-12 |
| `vazao_gas_natural_associado` | `Gás Natural (Mm³/dia) Associado` / `Gás Natural (Mm³/dia) Assoc` | número | Vazão média de gás natural associado do poço no mês. | Mm³/d | 2021-01 a 2023-12 |
| `vazao_gas_natural_nao_associado` | `Gás Natural (Mm³/dia) Não Associado` / `Gás Natural (Mm³/dia) N Assoc` | número | Vazão média de gás natural não associado do poço no mês. | Mm³/d | 2021-01 a 2023-12 |
| `vazao_gas_natural_total` | `Gás Natural (Mm³/dia) Gás Total` / `Gás Natural (Mm³/dia) Total` | número | Vazão média total de gás natural do poço no mês. | Mm³/d | 2021-01 a 2023-12 |
| `vazao_gas_royalties` | `Volume Gás Royalties (Mm³/dia)` | número | Vazão média do gás sujeito a royalties do poço no mês. | Mm³/d | 2021-01 a 2023-12 |
| `vazao_agua` | `Água (bbl/dia)` | número | Vazão média de água produzida do poço no mês. | bbl/d | 2021-01 a 2023-12 |
| `nome_instalacao_destino` | `Instalação Destino` | texto | Instalação para onde a produção do poço vai (UEP, estação coletora, tanque...). | — | 2021-01 a 2023-12 |
| `tipo_instalacao` | `Tipo Instalação` | texto | Tipo da instalação de destino (UEP, instalação em terra...). | — | 2021-01 a 2023-12 |
| `quantidade_horas_producao` | `Tempo de Produção (hs por mês)` | inteiro | Horas em que o poço produziu no mês. | h/mês | 2021-01 a 2023-12 |
| `competencia_carga` | `Período da Carga` | data | Mês da carga cuja caracterização (corrente, grau API, frações, composição) o arquivo traz; a fonte grava AAAA/MM ou MM/AAAA. | — | 2021-01 a 2023-12 |
| `nome_corrente` | `Corrente` | texto | Corrente (tipo) de petróleo do campo, como a fonte publica. | — | 2021-01 a 2023-12 |
| `grau_api` | `Grau API` | número | Grau API do petróleo da corrente. | °API | 2021-01 a 2023-12 |
| `faixa_corte_destilados_leves` | `Fração de Destilados Leves Corte` / `Fração de Destilados\|Lev\|Cort` | texto | Faixa de temperatura de corte da fração de destilados leves (por exemplo < 290ºC), como a fonte publica. | — | 2021-01 a 2023-12 |
| `fracao_volume_destilados_leves` | `Fração de Destilados Leves Volume` / `Fração de Destilados\|Lev\|Vol` | número | Fração em volume dos destilados leves, em percentual; a fonte escreve 20.1% ou 20,1% (o símbolo % é tirado) e, em parte das linhas, só %, que fica nulo. | % | 2021-01 a 2023-12 |
| `faixa_corte_destilados_medios` | `Fração de Destilados Médios Corte` / `Fração de Destilados\|Méd\|Corte` | texto | Faixa de temperatura de corte da fração de destilados medios (por exemplo < 290ºC), como a fonte publica. | — | 2021-01 a 2023-12 |
| `fracao_volume_destilados_medios` | `Fração de Destilados Médios Volume` / `Fração de Destilados\|Méd\|Vol` | número | Fração em volume dos destilados médios, em percentual; a fonte escreve 20.1% ou 20,1% (o símbolo % é tirado) e, em parte das linhas, só %, que fica nulo. | % | 2021-01 a 2023-12 |
| `faixa_corte_destilados_pesados` | `Fração de Destilados Pesados Corte` / `Fração de Destilados\|Pes\|Corte` | texto | Faixa de temperatura de corte da fração de destilados pesados (por exemplo < 290ºC), como a fonte publica. | — | 2021-01 a 2023-12 |
| `fracao_volume_destilados_pesados` | `Fração de Destilados Pesados Volume` / `Fração de Destilados\|Pes\|Vol` | número | Fração em volume dos destilados pesados, em percentual; a fonte escreve 20.1% ou 20,1% (o símbolo % é tirado) e, em parte das linhas, só %, que fica nulo. | % | 2021-01 a 2023-12 |
| `percentual_volume_metano` | `% em Volumes Metano` | número | Composição do gás natural: percentual em volume de metano. | % | 2021-01 a 2023-12 |
| `percentual_volume_etano` | `% em Volumes Etano` | número | Composição do gás natural: percentual em volume de etano. | % | 2021-01 a 2023-12 |
| `percentual_volume_propano` | `% em Volumes Propano` | número | Composição do gás natural: percentual em volume de propano. | % | 2021-01 a 2023-12 |
| `percentual_volume_iso_butano` | `% em Volumes Iso-Butano` | número | Composição do gás natural: percentual em volume de iso-butano. | % | 2021-01 a 2023-12 |
| `percentual_volume_butano` | `% em Volumes Butano` | número | Composição do gás natural: percentual em volume de butano. | % | 2021-01 a 2023-12 |
| `percentual_volume_iso_pentano` | `% em Volumes Iso-Pentano` | número | Composição do gás natural: percentual em volume de iso-pentano. | % | 2021-01 a 2023-12 |
| `percentual_volume_n_pentano` | `% em Volumes n-Pentano` | número | Composição do gás natural: percentual em volume de n-pentano. | % | 2021-01 a 2023-12 |
| `percentual_volume_hexanos` | `% em Volumes Hexanos` | número | Composição do gás natural: percentual em volume de hexanos. | % | 2021-01 a 2023-12 |
| `percentual_volume_heptanos` | `% em Volumes Heptanos` | número | Composição do gás natural: percentual em volume de heptanos. | % | 2021-01 a 2023-12 |
| `percentual_volume_octanos` | `% em Volumes Octanos` | número | Composição do gás natural: percentual em volume de octanos. | % | 2021-01 a 2023-12 |
| `percentual_volume_nonanos` | `% em Volumes Nonanos` | número | Composição do gás natural: percentual em volume de nonanos. | % | 2021-01 a 2023-12 |
| `percentual_volume_decanos` | `% em Volumes Decanos` | número | Composição do gás natural: percentual em volume de decanos. | % | 2021-01 a 2023-12 |
| `percentual_volume_undecanos` | `% em Volumes Undecanos` | número | Composição do gás natural: percentual em volume de undecanos. | % | 2021-01 a 2023-12 |
| `percentual_volume_oxigenio` | `% em Volumes Oxigênio` | número | Composição do gás natural: percentual em volume de oxigênio. | % | 2021-01 a 2023-12 |
| `percentual_volume_nitrogenio` | `% em Volumes Nitrogênio` | número | Composição do gás natural: percentual em volume de nitrogênio. | % | 2021-01 a 2023-12 |
| `percentual_volume_gas_carbonico` | `% em Volumes Gás Carbônico` | número | Composição do gás natural: percentual em volume de gás carbônico. | % | 2021-01 a 2023-12 |
| `densidade_glp_gas` | `Densidade GLP Gás` | número | Densidade do GLP em fase gás. | kg/m³ | 2021-01 a 2023-12 |
| `densidade_glp_liquido` | `Densidade GLP Líquido` | número | Densidade do GLP em fase líquida. O arquivo de fevereiro de 2019 (terra) tem o cabeçalho sem os nomes de duas colunas do meio, e o conversor o realinha antes do contrato (coluna_48 era esta). | kg/m³ | 2021-01 a 2023-12 |
| `poder_calorifico_superior` | `PCS GP (kJ/m³)` / `PCS GP(kJ/m³)` | número | Poder calorífico superior (PCS) do gás (coluna_49 no arquivo de fevereiro de 2019, realinhado pelo conversor). | kJ/m³ | 2021-01 a 2023-12 |
| `data_hora_atualizacao` | `Data de atualização` | data e hora | Data e hora da atualização do registro na fonte (os arquivos antigos só têm a data). | — | 2021-01 a 2023-12 |
| `ambiente` | `ambiente` | texto | Ambiente do arquivo: mar, terra ou presal; vem do nome do arquivo da fonte. | — | 2021-01 a 2023-12 |
| `volume_gas_royalties_mes` | `Volume Gás Royalties (m³/mês)` | número | Volume do gás sujeito a royalties do poço no mês, em m³ por mês (cabeçalho de parte dos arquivos; os demais dão a vazão em Mm³ por dia). | m³/mês | 2021-01 a 2023-12 |
| `nome_campo_coeficiente_fracao` | `Fr_Coef122018.Campo` | texto | Nome do campo a que se refere o coeficiente da fração de destilados, como a fonte publica (só em arquivos de 2019). | — | 2021-01 a 2023-12 |
| `nome_campo_volume_fracao` | `Fr_Volum122018.Campo` | texto | Nome do campo a que se refere o volume da fração de destilados, como a fonte publica (só em arquivos de 2019). | — | 2021-01 a 2023-12 |

## No lake

- **Este dataset.** `anp/producao-poco-abertos-presal` é uma variante do grupo `producao-poco-abertos` (página [`producao-poco-abertos`](producao-poco-abertos.md)), que reúne 4 tabelas no lake: `producao-poco-abertos`, `producao-poco-abertos-anual`, `producao-poco-abertos-anual-presal`. O lake tem 36 arquivo(s) Parquet neste dataset, com 60 colunas; as seções Origem e coleta, Conteúdo e Cuidados de uso valem para o grupo todo.
- Datasets `anp/producao-poco-abertos` (`ano=<ano>/mes=<mm>/producao-poco-da_<ano>-<mm>__<ano>_<mm>_producao_<ambiente>.parquet`), `anp/producao-poco-abertos-presal` (mesmo padrão), `anp/producao-poco-abertos-anual` (`ano=<ano>/producao-poco-da_<ano>__<ano>[_<mm>]_producao_<ambiente>.parquet`) e `anp/producao-poco-abertos-anual-presal`. Um Parquet por CSV do ZIP.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).

## Cuidados de uso

- **Ponto de milhar e vírgula decimal.** Valores como `2.373,8445` aparecem em 3.269 das 9.672 linhas de mar de 2008 da amostra e nos arquivos mensais; o contrato lê esses valores como `float64`, sem `replace` nem cast. Nos ZIP do `ppg` o decimal é ponto, sem milhar.
- **Percentuais de destilados e cortes.** `Fração de Destilados * Volume` vem como `34.8%` (ponto decimal e `%`): o contrato tira o `%` e lê `float64` (o `%` sozinho, que aparece quando o dado falta, fica nulo); `Corte` fica texto (`< 290ºC`, `290ºC a 380ºC`; `< ºC` quando o dado falta). A composição do gás (`% em Volumes ...`) usa vírgula, sem o `%`.
- **Pré-sal é subconjunto de mar.** Não some o dataset `-presal` com o de mar.
- **Mais de uma linha por poço e mês.** Em janeiro de 2023, `(Nome Poço ANP, Período)` repete (5.909 pares distintos em 6.310 linhas, e 5.951 com a instalação), então a chave do dataset fica vazia e a soma por poço precisa ser confrontada com os totais da ANP.
- **Instalação vazia em parte das linhas.** `nome_instalacao_destino` e `tipo_instalacao` têm lacunas (260 linhas de janeiro de 2023 sem `tipo_instalacao`) e não existem no ZIP de 2008 da amostra; `tipo_instalacao` assume `UEP` e `INSTALACAO EMB/DESEMB` em 2023, sem o termo `EMB/DESEMB` explicado no metadado.
- **Divergência de unidade no metadado.** O nome atual de `Volume Gás Royalties` é `(m³/mês)` no metadado, mas a descrição e o nome no arquivo dizem `(Mm³/dia)`. Os volumes são vazões diárias médias do mês, e `quantidade_horas_producao` dá as horas produzidas.
- **Defasagem de dois meses e 2024 em diante fora.** Os dados saem no segundo mês depois do de produção; o fetcher não coleta os meses de 2024 em diante, que a ANP publica só na Consulta de Dados Públicos.
- **Dados pessoais.** Não há: nomes de poços, campos, instalações e empresas operadoras.

## Exemplos

Linhas por ano do dataset `producao-poco-abertos-presal`; as colunas variam de um arquivo para outro, então a leitura une os arquivos pelo nome da coluna (`union_by_name`):

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS linhas
    FROM read_parquet('lake/anp/producao-poco-abertos-presal/**/*.parquet',
                      hive_partitioning = true, union_by_name = true)
    GROUP BY ano ORDER BY ano
""").show()
```

## Referências

- Produção de petróleo e gás natural por poço (dados abertos): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/producao-de-petroleo-e-gas-natural-por-poco
- Metadados (PDF): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-producao-de-petroleo-e-gas-natural-por-poco/metadados-dados-producao-poco.pdf e `metadados-dados-producao-poco-2005-2017.pdf`, na mesma pasta
