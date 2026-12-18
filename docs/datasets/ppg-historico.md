---
dataset:
  id: ppg-historico
  fonte: anp
  titulo: Produção de petróleo e gás natural — séries nacionais, por poço e por campo — arquivos históricos (sem partição)
  resumo: 'Variante `ppg-historico` do grupo `ppg` (sem partição): Produção nacional mensal de petróleo, LGN e gás natural (2000 em diante), produção por poço (2005 a 2023) e por campo (2009 a 2016), publicadas nos dados estatísticos da ANP.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/dados-estatisticos
  licenca: Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal para as séries nacionais (atualizadas até 29/10/2026 na coleta); anual (ZIP por ano) para poços; as planilhas por campo cobrem 2009 a 2016 e não são mais atualizadas
  cobertura:
    inicio: '2000'
    fim: em-curso
  unidade: 'depende da tabela: um mês de um bloco de série nacional por ano (colunas `ANO <aaaa>`, em `ppg-historico`); um poço em um mês (`ppg` e `ppg-presal`); um campo em um mês (`ppg`, planilhas de campo)'
  granularidade:
    espacial: Brasil (total nacional, nas séries; os filtros por estado e localização da planilha ficam em `(Tudo)`); poço, com campo, bacia e estado (por poço); campo, bacia e estado (por campo)
    temporal: 'mês: coluna `nome_mes` e uma coluna por ano (séries nacionais); `Período` AAAA/MM (por poço e por campo, 2009)'
  formato_bruto: XLSX (as séries nacionais, com extensão `.xls`, e as planilhas por campo, `.xls` em 2009 e `.xlsx` em 2016) e ZIP anual de XLSX por ambiente (por poço)
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 33
  unidades_de_medida:
    percentual_variacao_acumulado_ano: '%'
    valor_ano_2000: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2001: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2002: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2003: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2004: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2005: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2006: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2007: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2008: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2009: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2010: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2011: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2012: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2013: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2014: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2015: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2016: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2017: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2018: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2019: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2020: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2021: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2022: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2023: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2024: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2025: m³, barris ou mil m³ (conforme `nome_tabela`)
    valor_ano_2026: m³, barris ou mil m³ (conforme `nome_tabela`)
  dados_pessoais:
  - coluna: Operador
    categoria: nome fantasia de empresa operadora (pessoa jurídica)
  eras:
  - desde: '2000'
    mudanca: 'séries nacionais: uma coluna por ano de 2000 a 2026 e variação do acumulado do ano; cada planilha empilha vários blocos (petróleo e LGN; no gás, produção, reinjeção, queima e perda, consumo próprio e disponível)'
  - desde: '2005'
    mudanca: 'produção por poço em ZIP anual de XLSX (2005 a 2023): o de 2009 tem mar e terra; o de 2017 acrescenta pré-sal; `Instalação Destino` vazia em terra em 2009'
  - desde: '2009'
    mudanca: 'produção por campo: planilha de 2009 com `Estado`, `Bacia`, `Campo`, `Operador`, `Número do Contrato`, `Período`, petróleo em bbl/dia e gás total em Mm³/dia'
  - desde: '2016'
    mudanca: 'produção por campo: cabeçalho em caixa alta e volumes em m³ (`NOM_BACIA`, `NOM_CAMPO`, `PERIODO`, `OLEO_M3`, ...)'
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Produção de petróleo e gás natural — séries nacionais, por poço e por campo — arquivos históricos (sem partição)

## Resumo

Três famílias de planilhas da página de dados estatísticos da ANP: as séries mensais nacionais de produção de petróleo e LGN (em m³ e em barris) e de gás natural (mil m³, com reinjeção, queima e perda, consumo próprio e gás disponível), por ano de 2000 em diante; a produção anual detalhada por poço, em ZIP de XLSX por ambiente (terra, mar e, a partir de 2017, pré-sal); e a produção por campo, em planilhas de 2009 a 2016. As séries nacionais vêm do Boletim Mensal de Produção (Decreto nº 2.705/1998) e os dados por poço do SIGEP.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/ppg-historico` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/dados-estatisticos |
| Licença | Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal para as séries nacionais (atualizadas até 29/10/2026 na coleta); anual (ZIP por ano) para poços; as planilhas por campo cobrem 2009 a 2016 e não são mais atualizadas |
| Cobertura | 2000 a em-curso |
| Unidade (uma linha) | depende da tabela: um mês de um bloco de série nacional por ano (colunas `ANO <aaaa>`, em `ppg-historico`); um poço em um mês (`ppg` e `ppg-presal`); um campo em um mês (`ppg`, planilhas de campo) |
| Granularidade | espacial: Brasil (total nacional, nas séries; os filtros por estado e localização da planilha ficam em `(Tudo)`); poço, com campo, bacia e estado (por poço); campo, bacia e estado (por campo); temporal: mês: coluna `nome_mes` e uma coluna por ano (séries nacionais); `Período` AAAA/MM (por poço e por campo, 2009) |
| Formato bruto | XLSX (as séries nacionais, com extensão `.xls`, e as planilhas por campo, `.xls` em 2009 e `.xlsx` em 2016) e ZIP anual de XLSX por ambiente (por poço) |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 33 |
| Unidades de medida | `percentual_variacao_acumulado_ano`: %; `valor_ano_2000`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2001`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2002`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2003`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2004`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2005`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2006`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2007`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2008`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2009`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2010`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2011`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2012`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2013`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2014`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2015`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2016`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2017`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2018`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2019`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2020`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2021`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2022`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2023`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2024`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2025`: m³, barris ou mil m³ (conforme `nome_tabela`); `valor_ano_2026`: m³, barris ou mil m³ (conforme `nome_tabela`) |
| Dados pessoais | `Operador` (nome fantasia de empresa operadora (pessoa jurídica)) |
| Eras | 2000: séries nacionais: uma coluna por ano de 2000 a 2026 e variação do acumulado do ano; cada planilha empilha vários blocos (petróleo e LGN; no gás, produção, reinjeção, queima e perda, consumo próprio e disponível); 2005: produção por poço em ZIP anual de XLSX (2005 a 2023): o de 2009 tem mar e terra; o de 2017 acrescenta pré-sal; `Instalação Destino` vazia em terra em 2009; 2009: produção por campo: planilha de 2009 com `Estado`, `Bacia`, `Campo`, `Operador`, `Número do Contrato`, `Período`, petróleo em bbl/dia e gás total em Mm³/dia; 2016: produção por campo: cabeçalho em caixa alta e volumes em m³ (`NOM_BACIA`, `NOM_CAMPO`, `PERIODO`, `OLEO_M3`, ...) |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Séries nacionais:** três planilhas em `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/de/ppg/`: `producao-petroleo-m3.xls` (150.265 bytes), `producao-petroleo-b.xls` (181.177) e `producao-gas-natural-m3.xls` (373.070). A extensão é `.xls`, mas os arquivos são XLSX (ZIP/OOXML). Cada uma traz blocos empilhados: petróleo e LGN (as de petróleo) e, na de gás, produção, reinjeção, queima e perda, consumo próprio na E&P e gás disponível. As notas da planilha dão a fonte: ANP, Boletim Mensal de Produção, Decreto nº 2.705/1998; petróleo é óleo mais condensado, sem LGN; volumes do gás à temperatura de 20 °C e pressão de 1 atm.
- **Por poço:** 19 ZIP anuais de 2005 a 2023 em `.../de/ppg/pp/producao-pocos-<ano>.zip`; cada ZIP traz um XLSX por ambiente (`<ano>_producao_mar.xlsx`, `<ano>_producao_terra.xlsx` e, em 2017, `<ano>_producao_presal.xlsx`). Na amostra, o ZIP de 2009 tem 13,8 MB e o de 2017, 19,1 MB. Metadados da ANP para a série 2005-2017 (PDF) e para a posterior (a mesma lista de colunas, ampliada).
- **Por campo:** 8 planilhas de 2009 a 2016 em `.../de/ppg/pc/producao-campo-<ano>.xls` (2009 a 2015) e `.xlsx` (2016); a página oficial as chama de "panorama anual da produção por campo". Não foi encontrado metadado da ANP para elas.
- Três coisas que a ANP tem na mesma página e o fetcher não baixa: a série de reinjeção como arquivo próprio (ela vem como bloco dentro da planilha de gás), os meses de 2024 em diante por poço (a página manda usar a Consulta de Dados Públicos) e a produção por poço em CSV nos dados abertos (veja `producao-poco-abertos`).
- No bruto, o arquivo é `producao-petroleo-gas/<nome>@AAAAMMDD.<ext>`, com o sufixo da data da coleta. A amostra tem 2 das 3 séries nacionais (a de gás natural foi lida à parte, fora da amostra), os ZIP de 2009 e 2017 e as planilhas por campo de 2009 e 2016.

## Conteúdo

- **Séries nacionais (dataset `ppg-historico`, sem partição).** Cada planilha vira uma tabela larga: `nome_planilha`, `nome_tabela`, `nome_tabela_fonte`, `nome_mes` e uma coluna `ANO <aaaa>` por ano (2000 a 2026), mais `percentual_variacao_acumulado_ano`. Cada bloco tem 13 linhas (12 meses e `Total do Ano`): a amostra de petróleo tem 26 linhas por planilha (petróleo e LGN). Os blocos de gás natural, lidos à parte, têm cinco tabelas (produção, reinjeção, queima e perda, consumo próprio e disponível), 13 linhas cada. Os valores são o total do Brasil (filtros `(Tudo)` da planilha).
- **Por poço (dataset `ppg`, partição `ano`).** Um Parquet por ambiente e ano (`producao-poco_<ano>__<ano>_producao_mar|terra.parquet`) com 20 colunas: `Estado`, `Bacia`, `Nome Poço ANP`, `Nome Poço Operador`, `Campo`, `Operador`, `Número do Contrato`, `Período`, `Óleo`, `Condensado`, `Petróleo`, `Gás Natural` (associado, não associado e total), `Volume Gás Royalties`, `Água`, `Instalação Destino`, `Tipo Instalação`, `Tempo de Produção (hs por mês)` e `ambiente`. Amostra: 2009 (mar 9.821 linhas; terra 93.773) e 2017 (mar 16.448; terra 132.668). O pré-sal de 2017 (986 linhas na amostra) fica em `ppg-presal`, partição `ano`.
- **Por campo (dataset `ppg`, partição `ano`).** Um Parquet por planilha: 2009 (3.804 linhas, 8 colunas) e 2016 (3.574 linhas, 8 colunas com outro cabeçalho).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2009 | `ppg` (8); `ppg` (20); `ppg` (20) |
| 2016 | `ppg` (8) |
| 2017 | `ppg` (20); `ppg` (20); `ppg-presal` (20) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/ppg-historico.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições das colunas por poço vêm do metadado "Dados de Produção por Poço (2005-2017)" da ANP; as das planilhas nacionais, das notas da própria planilha; as de campo, dos valores observados e dos nomes das colunas (a ANP não publica metadado para elas), quando indicado "deduzida" ou "não informada". As três famílias compartilham colunas só em parte: veja a coluna *Arquivos*.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_planilha` | `planilha` | texto | Identificador da planilha de origem, vindo do nome do arquivo (por exemplo ie-b, ie-m3). | — | — |
| `nome_tabela` | `tabela` | texto | Título da tabela dentro da planilha, sem o período, com a unidade ao fim (por exemplo Importação de petróleo (b)). | — | — |
| `nome_tabela_fonte` | `tabela_fonte` | texto | Título da tabela como a planilha o escreve, com o período coberto e as notas de rodapé. | — | — |
| `unidade` | `unidade` | texto | Unidade das linhas da tabela (b, m³, 10³ m³, bep, US$ FOB...), tirada do título da tabela. | — | — |
| `nome_mes` | `Mês` | texto | Linha da tabela: nome do mês (Janeiro a Dezembro) ou Total do Ano. | — | — |
| `valor_ano_2000` | `ANO 2000` | número | Valor da linha em 2000, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2001` | `ANO 2001` | número | Valor da linha em 2001, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2002` | `ANO 2002` | número | Valor da linha em 2002, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2003` | `ANO 2003` | número | Valor da linha em 2003, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2004` | `ANO 2004` | número | Valor da linha em 2004, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2005` | `ANO 2005` | número | Valor da linha em 2005, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2006` | `ANO 2006` | número | Valor da linha em 2006, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2007` | `ANO 2007` | número | Valor da linha em 2007, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2008` | `ANO 2008` | número | Valor da linha em 2008, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2009` | `ANO 2009` | número | Valor da linha em 2009, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2010` | `ANO 2010` | número | Valor da linha em 2010, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2011` | `ANO 2011` | número | Valor da linha em 2011, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2012` | `ANO 2012` | número | Valor da linha em 2012, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2013` | `ANO 2013` | número | Valor da linha em 2013, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2014` | `ANO 2014` | número | Valor da linha em 2014, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2015` | `ANO 2015` | número | Valor da linha em 2015, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2016` | `ANO 2016` | número | Valor da linha em 2016, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2017` | `ANO 2017` | número | Valor da linha em 2017, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2018` | `ANO 2018` | número | Valor da linha em 2018, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2019` | `ANO 2019` | número | Valor da linha em 2019, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2020` | `ANO 2020` | número | Valor da linha em 2020, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2021` | `ANO 2021` | número | Valor da linha em 2021, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2022` | `ANO 2022` | número | Valor da linha em 2022, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2023` | `ANO 2023` | número | Valor da linha em 2023, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2024` | `ANO 2024` | número | Valor da linha em 2024, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2025` | `ANO 2025` | número | Valor da linha em 2025, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2026` | `ANO 2026` | número | Valor da linha em 2026, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `percentual_variacao_acumulado_ano` | `VARIAÇÃO DO ACUMULADO NO ANO (%)` | número | Variação do acumulado do ano em relação ao ano anterior. | % | — |

## No lake

- **Este dataset.** `anp/ppg-historico` é uma variante do grupo `ppg` (página [`ppg`](ppg.md)), que reúne 3 tabelas no lake: `ppg`, `ppg-presal`. O lake tem 3 arquivo(s) Parquet neste dataset, com 33 colunas; as seções Origem e coleta, Conteúdo e Cuidados de uso valem para o grupo todo.
- Datasets `anp/ppg` (`ano=<ano>/producao-poco_<ano>__<ano>_producao_<ambiente>.parquet` e `ano=<ano>/producao-campo_<ano>.parquet`), `anp/ppg-presal` (`ano=<ano>/producao-poco_<ano>__<ano>_producao_presal.parquet`) e `anp/ppg-historico` (sem partição: `producao-petroleo-m3.parquet`, `producao-petroleo-b.parquet` e `producao-gas-natural-m3.parquet`).
- Os valores são texto nas tabelas por poço e por campo e `decimal` nas séries nacionais (`ANO <aaaa>` e a variação). A coluna `ambiente` (`mar`, `terra`, `presal`) é acrescentada pelo conversor a partir do nome do XLSX dentro do ZIP.

## Cuidados de uso

- **Três famílias, três esquemas.** As séries nacionais são largas (uma coluna por ano) e empilham blocos de tabelas e de unidades diferentes na mesma tabela; sempre filtre por `nome_tabela` e remova `Total do Ano` antes de somar meses. Poços e campos são longos (uma linha por poço ou campo e mês).
- **Ponto decimal, não vírgula.** Nas planilhas por poço e por campo os números vêm em texto com ponto decimal (`811.3496`, em 101.172 das 132.668 linhas de petróleo de 2017 da amostra), ao contrário dos CSV de `producao-poco-abertos` (vírgula e ponto de milhar).
- **Unidade muda entre as eras de campo.** Em 2009, petróleo em bbl/dia e gás total em Mm³/dia (valores diários); em 2016, `OLEO_M3`, `CONDENSADO_M3`, `GAS_*_M3` e `AGUA_M3` em m³, sem dizer se o período é mês ou dia, e sem dizer a unidade do gás. Não compare as duas eras diretamente.
- **Mais de uma linha por poço e mês.** Em 2017, terra tem 132.668 linhas e 130.465 pares `(Nome Poço ANP, Período)` distintos; a chave do dataset fica vazia.
- **Pré-sal é subconjunto de mar.** `ppg-presal` repete poços que também estão no XLSX de mar; não some os dois.
- **Meses futuros em branco.** Nas séries nacionais, as colunas de 2026 têm valores só até setembro (a coleta é de 2026-11-15, com dados atualizados em 29/10/2026); outubro a dezembro vêm vazios, e o `Total do Ano` de 2026 soma só até setembro.
- **Instalação ausente.** `Instalação Destino` está vazia em todas as 93.773 linhas de terra de 2009 e em 6.018 das 16.448 de mar de 2017.
- **Não coletado pelo fetcher:** os anos de poços a partir de 2024 e a reinjeção como arquivo próprio. Os ZIP de 2018 a 2023 estão no catálogo mas não na amostra.
- **Dados pessoais.** Não há: poços, campos e empresas operadoras.

## Exemplos

Linhas por arquivo de origem do dataset `ppg-historico`; as colunas variam de um arquivo para outro, então a leitura une os arquivos pelo nome da coluna (`union_by_name`):

```python
import duckdb

duckdb.sql("""
    SELECT count(*) AS linhas
    FROM read_parquet('lake/anp/ppg-historico/**/*.parquet',
                      hive_partitioning = true, union_by_name = true)
""").show()
```

## Referências

- Dados estatísticos da ANP (produção de petróleo e gás natural): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/dados-estatisticos
- Metadados da produção por poço: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-producao-de-petroleo-e-gas-natural-por-poco/metadados-dados-producao-poco-2005-2017.pdf
