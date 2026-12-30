---
dataset:
  id: ppg
  fonte: anp
  titulo: Produção de petróleo e gás natural — séries nacionais, por poço e por campo
  resumo: Produção nacional mensal de petróleo, LGN e gás natural (2000 em diante), produção por poço (2005 a 2023) e por campo (2009 a 2016), publicadas nos dados estatísticos da ANP.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/dados-estatisticos
  licenca: Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal para as séries nacionais (atualizadas até 29/10/2026 na coleta); anual (ZIP por ano) para poços; as planilhas por campo cobrem 2009 a 2016 e não são mais atualizadas
  cobertura:
    inicio: '2005'
    fim: em-curso
  unidade: 'depende da tabela: um mês de um bloco de série nacional por ano (colunas `ANO <aaaa>`, em `ppg-historico`); um poço em um mês (`ppg` e `ppg-presal`); um campo em um mês (`ppg`, planilhas de campo)'
  granularidade:
    espacial: Brasil (total nacional, nas séries; os filtros por estado e localização da planilha ficam em `(Tudo)`); poço, com campo, bacia e estado (por poço); campo, bacia e estado (por campo)
    temporal: 'mês: coluna `Mês` e uma coluna por ano (séries nacionais); `competencia` AAAA/MM (por poço e por campo, 2009)'
  formato_bruto: XLSX (as séries nacionais, com extensão `.xls`, e as planilhas por campo, `.xls` em 2009 e `.xlsx` em 2016) e ZIP anual de XLSX por ambiente (por poço)
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 59
  unidades_de_medida:
    vazao_oleo: bbl/dia
    vazao_condensado: bbl/dia
    vazao_petroleo: bbl/dia
    vazao_agua: bbl/dia
    vazao_gas_natural_associado: mil m³/dia
    vazao_gas_natural_nao_associado: mil m³/dia
    vazao_gas_natural_total: mil m³/dia
    vazao_gas_royalties: mil m³/dia
    vazao_gas_natural_total: mil m³/dia
    quantidade_horas_producao: horas por mês
    grau_api: °API
    poder_calorifico_superior: kJ/m³
    densidade_glp_gas: kg/m³
    densidade_glp_liquido: kg/m³
    producao_oleo: m³ (período não informado)
    producao_condensado: m³ (período não informado)
    producao_agua: m³ (período não informado)
    producao_gas_associado: unidade não informada pela fonte
    producao_gas_nao_associado: unidade não informada pela fonte
    nome_bacia: —
    nome_campo: —
  dados_pessoais:
  - coluna: nome_operador
    categoria: nome fantasia de empresa operadora (pessoa jurídica)
  eras:
  - desde: '2000'
    mudanca: 'séries nacionais: uma coluna por ano de 2000 a 2026 e variação do acumulado do ano; cada planilha empilha vários blocos (petróleo e LGN; no gás, produção, reinjeção, queima e perda, consumo próprio e disponível)'
  - desde: '2005'
    mudanca: 'produção por poço em ZIP anual de XLSX (2005 a 2023): o de 2009 tem mar e terra; o de 2017 acrescenta pré-sal; `nome_instalacao_destino` vazia em terra em 2009'
  - desde: '2009'
    mudanca: 'produção por campo: planilha de 2009 com `nome_uf`, `nome_bacia`, `nome_campo`, `nome_operador`, `numero_contrato`, `competencia`, petróleo em bbl/dia e gás total em Mm³/dia'
  - desde: '2016'
    mudanca: 'produção por campo: cabeçalho em caixa alta e volumes em m³ (`nome_bacia`, `nome_campo`, `competencia`, `producao_oleo`, ...)'
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Produção de petróleo e gás natural — séries nacionais, por poço e por campo

## Resumo

Três famílias de planilhas da página de dados estatísticos da ANP: as séries mensais nacionais de produção de petróleo e LGN (em m³ e em barris) e de gás natural (mil m³, com reinjeção, queima e perda, consumo próprio e gás disponível), por ano de 2000 em diante; a produção anual detalhada por poço, em ZIP de XLSX por ambiente (terra, mar e, a partir de 2017, pré-sal); e a produção por campo, em planilhas de 2009 a 2016. As séries nacionais vêm do Boletim Mensal de Produção (Decreto nº 2.705/1998) e os dados por poço do SIGEP.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/ppg` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/dados-estatisticos |
| Licença | Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal para as séries nacionais (atualizadas até 29/10/2026 na coleta); anual (ZIP por ano) para poços; as planilhas por campo cobrem 2009 a 2016 e não são mais atualizadas |
| Cobertura | 2005 a em-curso |
| Unidade (uma linha) | depende da tabela: um mês de um bloco de série nacional por ano (colunas `ANO <aaaa>`, em `ppg-historico`); um poço em um mês (`ppg` e `ppg-presal`); um campo em um mês (`ppg`, planilhas de campo) |
| Granularidade | espacial: Brasil (total nacional, nas séries; os filtros por estado e localização da planilha ficam em `(Tudo)`); poço, com campo, bacia e estado (por poço); campo, bacia e estado (por campo); temporal: mês: coluna `Mês` e uma coluna por ano (séries nacionais); `competencia` AAAA/MM (por poço e por campo, 2009) |
| Formato bruto | XLSX (as séries nacionais, com extensão `.xls`, e as planilhas por campo, `.xls` em 2009 e `.xlsx` em 2016) e ZIP anual de XLSX por ambiente (por poço) |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 59 |
| Unidades de medida | `vazao_oleo`: bbl/dia; `vazao_condensado`: bbl/dia; `vazao_petroleo`: bbl/dia; `vazao_agua`: bbl/dia; `vazao_gas_natural_associado`: mil m³/dia; `vazao_gas_natural_nao_associado`: mil m³/dia; `vazao_gas_natural_total`: mil m³/dia; `vazao_gas_royalties`: mil m³/dia; `quantidade_horas_producao`: horas por mês; `grau_api`: °API; `poder_calorifico_superior`: kJ/m³; `densidade_glp_gas`: kg/m³; `densidade_glp_liquido`: kg/m³; `producao_oleo`: m³ (período não informado); `producao_condensado`: m³ (período não informado); `producao_agua`: m³ (período não informado); `producao_gas_associado`: unidade não informada pela fonte; `producao_gas_nao_associado`: unidade não informada pela fonte; `nome_bacia`: —; `nome_campo`: — |
| Dados pessoais | `nome_operador` (nome fantasia de empresa operadora (pessoa jurídica)) |
| Eras | 2000: séries nacionais: uma coluna por ano de 2000 a 2026 e variação do acumulado do ano; cada planilha empilha vários blocos (petróleo e LGN; no gás, produção, reinjeção, queima e perda, consumo próprio e disponível); 2005: produção por poço em ZIP anual de XLSX (2005 a 2023): o de 2009 tem mar e terra; o de 2017 acrescenta pré-sal; `nome_instalacao_destino` vazia em terra em 2009; 2009: produção por campo: planilha de 2009 com `nome_uf`, `nome_bacia`, `nome_campo`, `nome_operador`, `numero_contrato`, `competencia`, petróleo em bbl/dia e gás total em Mm³/dia; 2016: produção por campo: cabeçalho em caixa alta e volumes em m³ (`nome_bacia`, `nome_campo`, `competencia`, `producao_oleo`, ...) |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Séries nacionais:** três planilhas em `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/de/ppg/`: `producao-petroleo-m3.xls` (150.265 bytes), `producao-petroleo-b.xls` (181.177) e `producao-gas-natural-m3.xls` (373.070). A extensão é `.xls`, mas os arquivos são XLSX (ZIP/OOXML). Cada uma traz blocos empilhados: petróleo e LGN (as de petróleo) e, na de gás, produção, reinjeção, queima e perda, consumo próprio na E&P e gás disponível. As notas da planilha dão a fonte: ANP, Boletim Mensal de Produção, Decreto nº 2.705/1998; petróleo é óleo mais condensado, sem LGN; volumes do gás à temperatura de 20 °C e pressão de 1 atm.
- **Por poço:** 19 ZIP anuais de 2005 a 2023 em `.../de/ppg/pp/producao-pocos-<ano>.zip`; cada ZIP traz um XLSX por ambiente (`<ano>_producao_mar.xlsx`, `<ano>_producao_terra.xlsx` e, em 2017, `<ano>_producao_presal.xlsx`). Na amostra, o ZIP de 2009 tem 13,8 MB e o de 2017, 19,1 MB. Metadados da ANP para a série 2005-2017 (PDF) e para a posterior (a mesma lista de colunas, ampliada).
- **Por campo:** 8 planilhas de 2009 a 2016 em `.../de/ppg/pc/producao-campo-<ano>.xls` (2009 a 2015) e `.xlsx` (2016); a página oficial as chama de "panorama anual da produção por campo". Não foi encontrado metadado da ANP para elas.
- Três coisas que a ANP tem na mesma página e o fetcher não baixa: a série de reinjeção como arquivo próprio (ela vem como bloco dentro da planilha de gás), os meses de 2024 em diante por poço (a página manda usar a Consulta de Dados Públicos) e a produção por poço em CSV nos dados abertos (veja `producao-poco-abertos`).
- No bruto, o arquivo é `producao-petroleo-gas/<nome>@AAAAMMDD.<ext>`, com o sufixo da data da coleta. A amostra tem 2 das 3 séries nacionais (a de gás natural foi lida à parte, fora da amostra), os ZIP de 2009 e 2017 e as planilhas por campo de 2009 e 2016.

## Conteúdo

- **Séries nacionais (dataset `ppg-historico`, sem partição).** Cada planilha vira uma tabela larga: `nome_planilha`, `nome_tabela`, `nome_tabela_fonte`, `nome_mes` e uma coluna `valor_ano_<aaaa>` por ano (2000 a 2026), mais `percentual_variacao_acumulado_ano`. Cada bloco tem 13 linhas (12 meses e `Total do Ano`): a amostra de petróleo tem 26 linhas por planilha (petróleo e LGN). Os blocos de gás natural, lidos à parte, têm cinco tabelas (produção, reinjeção, queima e perda, consumo próprio e disponível), 13 linhas cada. Os valores são o total do Brasil (filtros `(Tudo)` da planilha).
- **Por poço (dataset `ppg`, partição `ano`).** Um Parquet por ambiente e ano (`producao-poco_<ano>__<ano>_producao_mar|terra.parquet`) com 20 colunas: `nome_uf`, `nome_bacia`, `nome_poco_anp`, `nome_poco_operador`, `nome_campo`, `nome_operador`, `numero_contrato`, `competencia`, `Óleo`, `Condensado`, `Petróleo`, `Gás Natural` (associado, não associado e total), `Volume Gás Royalties`, `Água`, `nome_instalacao_destino`, `tipo_instalacao`, `quantidade_horas_producao` e `ambiente`. Amostra: 2009 (mar 9.821 linhas; terra 93.773) e 2017 (mar 16.448; terra 132.668). O pré-sal de 2017 (986 linhas na amostra) fica em `ppg-presal`, partição `ano`.
- **Por campo (dataset `ppg`, partição `ano`).** Um Parquet por planilha: 2009 (3.804 linhas, 8 colunas) e 2016 (3.574 linhas, 8 colunas com outro cabeçalho).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2009 | `ppg` (8); `ppg` (20); `ppg` (20) |
| 2016 | `ppg` (8) |
| 2017 | `ppg` (20); `ppg` (20); `ppg-presal` (20) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/ppg.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições das colunas por poço vêm do metadado "Dados de Produção por Poço (2005-2017)" da ANP; as das planilhas nacionais, das notas da própria planilha; as de campo, dos valores observados e dos nomes das colunas (a ANP não publica metadado para elas), quando indicado "deduzida" ou "não informada". As três famílias compartilham colunas só em parte: veja a coluna *Arquivos*.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_uf` | `Estado` | texto | Nome da unidade da federação do poço, como a fonte publica. | — | 2005 a 2023 |
| `nome_bacia` | `Bacia` / `NOM_BACIA` | texto | Nome da bacia sedimentar do poço (ou do campo, no arquivo de produção por campo de 2016). | — | 2005 a 2023 |
| `nome_poco_anp` | `Nome Poço ANP` | texto | Nome do poço na ANP; nos arquivos de 2019 a fonte o grava sob o cabeçalho ANP, que o conversor traduz. | — | 2005 a 2023 |
| `nome_poco_operador` | `Nome Poço Operador` | texto | Nome do poço no operador; nos arquivos de 2019 a fonte o grava sob o cabeçalho Operador, que o conversor traduz. | — | 2005 a 2023 |
| `nome_campo` | `Campo` / `NOM_CAMPO` / `Site_Mar_Nov_Campo` | texto | Nome do campo de produção, como a fonte publica. | — | 2005 a 2023 |
| `nome_operador` | `Operador` | texto | Nome da empresa operadora do campo; nos arquivos de 2019 a fonte o grava sob o cabeçalho Operadora, que o conversor traduz. | — | 2005 a 2023 |
| `numero_contrato` | `Número do Contrato` | texto | Número do contrato de concessão ou partilha do campo. | — | 2005 a 2023 |
| `competencia` | `Período` / `PERIODO` | data | Mês de referência da produção (primeiro dia do mês); a fonte grava AAAA/MM. | — | 2005 a 2023 |
| `vazao_oleo` | `Óleo (bbl/dia)` | número | Vazão média de óleo do poço no mês. | bbl/d | 2005 a 2023 |
| `vazao_condensado` | `Condensado (bbl/dia)` | número | Vazão média de condensado do poço no mês. | bbl/d | 2005 a 2023 |
| `vazao_petroleo` | `Petróleo (bbl/dia)` | número | Vazão média de petróleo (óleo mais condensado) do poço no mês. | bbl/d | 2005 a 2023 |
| `vazao_gas_natural_associado` | `Gás Natural (Mm³/dia) Associado` / `Associado` / `Gás Natural (Mm³/dia) Assoc` | número | Vazão média de gás natural associado do poço no mês. | Mm³/d | 2005 a 2023 |
| `vazao_gas_natural_nao_associado` | `Gás Natural (Mm³/dia) Não Associado` / `Não Associado` / `Gás Natural (Mm³/dia) N Assoc` | número | Vazão média de gás natural não associado do poço no mês. | Mm³/d | 2005 a 2023 |
| `vazao_gas_natural_total` | `Gás Natural (Mm³/dia) Gás Total` / `Total Gás Natural (Mm³/dia)` / `Gás Total` / `Gás Natural (Mm³/dia) Total` | número | Vazão média total de gás natural do poço no mês. | Mm³/d | 2005 a 2023 |
| `vazao_gas_royalties` | `Volume Gás Royalties (Mm³/dia)` | número | Vazão média do gás sujeito a royalties do poço no mês. | Mm³/d | 2005 a 2023 |
| `vazao_agua` | `Água (bbl/dia)` | número | Vazão média de água produzida do poço no mês. | bbl/d | 2005 a 2023 |
| `nome_instalacao_destino` | `Instalação Destino` | texto | Instalação para onde a produção do poço vai (UEP, estação coletora, tanque...). | — | 2005 a 2023 |
| `tipo_instalacao` | `Tipo Instalação` | texto | Tipo da instalação de destino (UEP, instalação em terra...). | — | 2005 a 2023 |
| `quantidade_horas_producao` | `Tempo de Produção (hs por mês)` | inteiro | Horas em que o poço produziu no mês. | h/mês | 2005 a 2023 |
| `ambiente` | `ambiente` | texto | Ambiente do arquivo: mar, terra ou presal; vem do nome do arquivo da fonte. | — | 2005 a 2023 |
| `producao_oleo` | `OLEO_M3` | número | Produção de óleo do campo no mês, na unidade do cabeçalho da fonte (m³); só existe no arquivo de produção por campo de 2016. | m³ | 2005 a 2023 |
| `producao_condensado` | `CONDENSADO_M3` | número | Produção de condensado do campo no mês (m³); só existe no arquivo de produção por campo de 2016. | m³ | 2005 a 2023 |
| `producao_gas_associado` | `GAS_ASSOCIADO_M3` | número | Produção de gás associado do campo no mês, na unidade do cabeçalho da fonte (m³); só existe no arquivo de produção por campo de 2016. | m³ | 2005 a 2023 |
| `producao_gas_nao_associado` | `GAS_N_ASSOCIADO_M3` | número | Produção de gás não associado do campo no mês (m³); só existe no arquivo de produção por campo de 2016. | m³ | 2005 a 2023 |
| `producao_agua` | `AGUA_M3` | número | Produção de água do campo no mês (m³); só existe no arquivo de produção por campo de 2016. | m³ | 2005 a 2023 |
| `competencia_carga` | `Período da Carga` | data | Mês da carga cuja caracterização (corrente, grau API, frações, composição) o arquivo traz; a fonte grava AAAA/MM ou MM/AAAA. | — | 2005 a 2023 |
| `nome_corrente` | `Corrente` | texto | Corrente (tipo) de petróleo do campo, como a fonte publica. | — | 2005 a 2023 |
| `grau_api` | `Grau API` | número | Grau API do petróleo da corrente. | °API | 2005 a 2023 |
| `faixa_corte_destilados_leves` | `Fração de Destilados Leves Corte` / `FrDestLEvC` / `Fração de Destilados\|Lev\|Cort` | texto | Faixa de temperatura de corte da fração de destilados leves (por exemplo < 290ºC), como a fonte publica. | — | 2005 a 2023 |
| `fracao_volume_destilados_leves` | `Fração de Destilados Leves Volume` / `FrDestLEvV` / `Fração de Destilados\|Lev\|Vol` | número | Fração em volume dos destilados leves, em percentual; a fonte escreve 20.1% ou 20,1% (o símbolo % é tirado) e, em parte das linhas, só %, que fica nulo. | % | 2005 a 2023 |
| `faixa_corte_destilados_medios` | `Fração de Destilados Médios Corte` / `FrDestMedC` / `Fração de Destilados\|Méd\|Corte` | texto | Faixa de temperatura de corte da fração de destilados medios (por exemplo < 290ºC), como a fonte publica. | — | 2005 a 2023 |
| `fracao_volume_destilados_medios` | `Fração de Destilados Médios Volume` / `FrDestMedV` / `Fração de Destilados\|Méd\|Vol` | número | Fração em volume dos destilados médios, em percentual; a fonte escreve 20.1% ou 20,1% (o símbolo % é tirado) e, em parte das linhas, só %, que fica nulo. | % | 2005 a 2023 |
| `faixa_corte_destilados_pesados` | `Fração de Destilados Pesados Corte` / `FrDestPesC` / `Fração de Destilados\|Pes\|Corte` | texto | Faixa de temperatura de corte da fração de destilados pesados (por exemplo < 290ºC), como a fonte publica. | — | 2005 a 2023 |
| `fracao_volume_destilados_pesados` | `Fração de Destilados Pesados Volume` / `FrDestPesV` / `Fração de Destilados\|Pes\|Vol` | número | Fração em volume dos destilados pesados, em percentual; a fonte escreve 20.1% ou 20,1% (o símbolo % é tirado) e, em parte das linhas, só %, que fica nulo. | % | 2005 a 2023 |
| `percentual_volume_metano` | `% em Volumes Metano` / `Metano` | número | Composição do gás natural: percentual em volume de metano. | % | 2005 a 2023 |
| `percentual_volume_etano` | `% em Volumes Etano` / `Etano` | número | Composição do gás natural: percentual em volume de etano. | % | 2005 a 2023 |
| `percentual_volume_propano` | `% em Volumes Propano` / `Propano` | número | Composição do gás natural: percentual em volume de propano. | % | 2005 a 2023 |
| `percentual_volume_iso_butano` | `% em Volumes Iso-Butano` / `Iso-Butano` | número | Composição do gás natural: percentual em volume de iso-butano. | % | 2005 a 2023 |
| `percentual_volume_butano` | `% em Volumes Butano` / `Butano` | número | Composição do gás natural: percentual em volume de butano. | % | 2005 a 2023 |
| `percentual_volume_iso_pentano` | `% em Volumes Iso-Pentano` / `Iso-Pentano` | número | Composição do gás natural: percentual em volume de iso-pentano. | % | 2005 a 2023 |
| `percentual_volume_n_pentano` | `% em Volumes n-Pentano` / `n-Pentano` | número | Composição do gás natural: percentual em volume de n-pentano. | % | 2005 a 2023 |
| `percentual_volume_hexanos` | `% em Volumes Hexanos` / `Hexanos` | número | Composição do gás natural: percentual em volume de hexanos. | % | 2005 a 2023 |
| `percentual_volume_heptanos` | `% em Volumes Heptanos` / `Heptanos` | número | Composição do gás natural: percentual em volume de heptanos. | % | 2005 a 2023 |
| `percentual_volume_octanos` | `% em Volumes Octanos` / `Octanos` | número | Composição do gás natural: percentual em volume de octanos. | % | 2005 a 2023 |
| `percentual_volume_nonanos` | `% em Volumes Nonanos` / `Nonanos` | número | Composição do gás natural: percentual em volume de nonanos. | % | 2005 a 2023 |
| `percentual_volume_decanos` | `% em Volumes Decanos` / `Decanos` | número | Composição do gás natural: percentual em volume de decanos. | % | 2005 a 2023 |
| `percentual_volume_undecanos` | `% em Volumes Undecanos` / `Undecanos` | número | Composição do gás natural: percentual em volume de undecanos. | % | 2005 a 2023 |
| `percentual_volume_oxigenio` | `% em Volumes Oxigênio` / `Oxigênio` | número | Composição do gás natural: percentual em volume de oxigênio. | % | 2005 a 2023 |
| `percentual_volume_nitrogenio` | `% em Volumes Nitrogênio` / `Nitrogênio` | número | Composição do gás natural: percentual em volume de nitrogênio. | % | 2005 a 2023 |
| `percentual_volume_gas_carbonico` | `% em Volumes Gás Carbônico` / `Gás Carbônico` | número | Composição do gás natural: percentual em volume de gás carbônico. | % | 2005 a 2023 |
| `densidade_glp_gas` | `Densidade GLP Gás` | número | Densidade do GLP em fase gás. | kg/m³ | 2005 a 2023 |
| `densidade_glp_liquido` | `Densidade GLP Líquido` / `coluna_48` | número | Densidade do GLP em fase líquida. O arquivo de fevereiro de 2019 (terra) tem o cabeçalho sem os nomes de duas colunas do meio, e o conversor o realinha antes do contrato (coluna_48 era esta). | kg/m³ | 2005 a 2023 |
| `poder_calorifico_superior` | `PCS GP (kJ/m³)` / `coluna_49` / `PCS GP` / `PCS GP(kJ/m³)` | número | Poder calorífico superior (PCS) do gás (coluna_49 no arquivo de fevereiro de 2019, realinhado pelo conversor). | kJ/m³ | 2005 a 2023 |
| `anp` | `ANP` | texto | Anp, como a fonte publica. | — | 2005 a 2023 |
| `operadora` | `Operadora` | texto | Operadora, como a fonte publica. | — | 2005 a 2023 |
| `data_hora_atualizacao` | `Data de atualização` | data e hora | Data e hora da atualização do registro na fonte (os arquivos antigos só têm a data). | — | 2005 a 2023 |
| `volume_gas_royalties_mes` | `Volume Gás Royalties (m³/mês)` | número | Volume do gás sujeito a royalties do poço no mês, em m³ por mês (cabeçalho de parte dos arquivos; os demais dão a vazão em Mm³ por dia). | m³/mês | 2005 a 2023 |
| `nome_campo_coeficiente_fracao` | `Fr_Coef122018.Campo` | texto | Nome do campo a que se refere o coeficiente da fração de destilados, como a fonte publica (só em arquivos de 2019). | — | 2005 a 2023 |
| `nome_campo_volume_fracao` | `Fr_Volum122018.Campo` | texto | Nome do campo a que se refere o volume da fração de destilados, como a fonte publica (só em arquivos de 2019). | — | 2005 a 2023 |

## No lake

- **Este dataset.** `anp/ppg` é uma das 3 tabelas do lake do grupo `ppg`; cada uma tem página e esquema próprios: `ppg-historico`, `ppg-presal`. O lake tem 150 arquivo(s) Parquet neste dataset, com 100 colunas.
- Datasets `anp/ppg` (`ano=<ano>/producao-poco_<ano>__<ano>_producao_<ambiente>.parquet` e `ano=<ano>/producao-campo_<ano>.parquet`), `anp/ppg-presal` (`ano=<ano>/producao-poco_<ano>__<ano>_producao_presal.parquet`) e `anp/ppg-historico` (sem partição: `producao-petroleo-m3.parquet`, `producao-petroleo-b.parquet` e `producao-gas-natural-m3.parquet`).
- Os valores são `float64` nas tabelas por poço e por campo e nas séries nacionais (`ANO <aaaa>` e a variação). A coluna `ambiente` (`mar`, `terra`, `presal`) é acrescentada pelo conversor a partir do nome do XLSX dentro do ZIP.

## Cuidados de uso

- **Três famílias, três esquemas.** As séries nacionais são largas (uma coluna por ano) e empilham blocos de tabelas e de unidades diferentes na mesma tabela; sempre filtre por `tabela` e remova `Total do Ano` antes de somar meses. Poços e campos são longos (uma linha por poço ou campo e mês).
- **Ponto decimal, não vírgula.** Nas planilhas por poço e por campo os números vêm com ponto decimal (`811.3496`, em 101.172 das 132.668 linhas de petróleo de 2017 da amostra), ao contrário dos CSV de `producao-poco-abertos` (vírgula e ponto de milhar).
- **Unidade muda entre as eras de campo.** Em 2009, petróleo em bbl/dia e gás total em Mm³/dia (valores diários); em 2016, `producao_oleo`, `producao_condensado`, `GAS_*_M3` e `producao_agua` em m³, sem dizer se o período é mês ou dia, e sem dizer a unidade do gás. Não compare as duas eras diretamente.
- **Mais de uma linha por poço e mês.** Em 2017, terra tem 132.668 linhas e 130.465 pares `(Nome Poço ANP, Período)` distintos; a chave do dataset fica vazia.
- **Pré-sal é subconjunto de mar.** `ppg-presal` repete poços que também estão no XLSX de mar; não some os dois.
- **Meses futuros em branco.** Nas séries nacionais, as colunas de 2026 têm valores só até setembro (a coleta é de 2026-11-15, com dados atualizados em 29/10/2026); outubro a dezembro vêm vazios, e o `Total do Ano` de 2026 soma só até setembro.
- **Instalação ausente.** `nome_instalacao_destino` está vazia em todas as 93.773 linhas de terra de 2009 e em 6.018 das 16.448 de mar de 2017.
- **Não coletado pelo fetcher:** os anos de poços a partir de 2024 e a reinjeção como arquivo próprio. Os ZIP de 2018 a 2023 estão no catálogo mas não na amostra.
- **Dados pessoais.** Não há: poços, campos e empresas operadoras.

## Exemplos

Produção nacional de petróleo (m³) por mês de 2025, a partir da série `producao-petroleo-m3` (o bloco de petróleo; o de LGN fica na mesma tabela e é descartado pelo filtro em `nome_tabela`):

```python
import duckdb

duckdb.sql("""
    SELECT "nome_mes" AS mes, round("valor_ano_2025") AS petroleo_m3
    FROM read_parquet('lake/anp/ppg-historico/producao-petroleo-m3.parquet')
    WHERE nome_tabela LIKE 'Produção nacional de petróleo%' AND "nome_mes" <> 'Total do Ano'
""").show()
```

## Referências

- Dados estatísticos da ANP (produção de petróleo e gás natural): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/dados-estatisticos
- Metadados da produção por poço: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-producao-de-petroleo-e-gas-natural-por-poco/metadados-dados-producao-poco-2005-2017.pdf
