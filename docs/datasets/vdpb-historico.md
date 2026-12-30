---
dataset:
  id: vdpb-historico
  fonte: anp
  titulo: Vendas de derivados de petróleo e biocombustíveis — planilhas dos dados estatísticos — arquivos históricos (sem partição)
  resumo: 'Variante `vdpb-historico` do grupo `vdpb` (sem partição): Vendas municipais anuais de asfalto, etanol hidratado, gasolina C e gasolina de aviação (2000 a 2024) e totais mensais das vendas das distribuidoras (2000 a 2026), em m³ e barris.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/vendas-de-derivados-de-petroleo-e-biocombustiveis
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual nas planilhas municipais (a última é a de 2024); mensal nas planilhas de totais (atualizadas em 29/10/2026, com dados até setembro de 2026)
  cobertura:
    inicio: '2000'
    fim: 2026-09
  unidade: 'duas formas: um município (ou linha de estado ou de total) num ano para um produto, nas planilhas municipais; e um mês (ou o total do ano) de uma tabela, com os anos em colunas, nas planilhas de totais'
  granularidade:
    espacial: município nas planilhas municipais; Brasil nas de totais (só o total geral de cada tabela dinâmica, sem UF)
    temporal: ano (planilhas municipais, partição `ano`) e mês e ano (planilhas de totais)
  formato_bruto: XLS e XLSX; as municipais são uma planilha por produto e ano com cabeçalho de quatro linhas, e as de totais são `vendas-combustiveis-m3.xls` e `vendas-combustiveis-b.xls`, com as 10 tabelas dinâmicas em uma aba
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 33
  unidades_de_medida:
    valor_ano_2000: conforme `nome_tabela`
    valor_ano_2001: conforme `nome_tabela`
    valor_ano_2002: conforme `nome_tabela`
    valor_ano_2003: conforme `nome_tabela`
    valor_ano_2004: conforme `nome_tabela`
    valor_ano_2005: conforme `nome_tabela`
    valor_ano_2006: conforme `nome_tabela`
    valor_ano_2007: conforme `nome_tabela`
    valor_ano_2008: conforme `nome_tabela`
    valor_ano_2009: conforme `nome_tabela`
    valor_ano_2010: conforme `nome_tabela`
    valor_ano_2011: conforme `nome_tabela`
    valor_ano_2012: conforme `nome_tabela`
    valor_ano_2013: conforme `nome_tabela`
    valor_ano_2014: conforme `nome_tabela`
    valor_ano_2015: conforme `nome_tabela`
    valor_ano_2016: conforme `nome_tabela`
    valor_ano_2017: conforme `nome_tabela`
    valor_ano_2018: conforme `nome_tabela`
    valor_ano_2019: conforme `nome_tabela`
    valor_ano_2020: conforme `nome_tabela`
    valor_ano_2021: conforme `nome_tabela`
    valor_ano_2022: conforme `nome_tabela`
    valor_ano_2023: conforme `nome_tabela`
    valor_ano_2024: conforme `nome_tabela`
    valor_ano_2025: conforme `nome_tabela`
    valor_ano_2026: conforme `nome_tabela`
    percentual_variacao_acumulado_ano: '%'
  dados_pessoais: nenhum
  eras:
  - desde: '2000'
    mudanca: primeiros arquivos municipais (2000) e primeiros totais mensais (janeiro de 2000)
  - desde: '2007'
    mudanca: até 2006 a fonte era o Demonstrativo de Controle de Produtos (DCP) e as vendas incluem o consumo próprio das distribuidoras; a partir de 2007 a fonte é o Sistema de Informações de Movimentação de Produtos (SIMP) e só entram as vendas
  - desde: '2010'
    mudanca: o produto de etanol passa a se chamar `ETANOL HIDRATADO` no título da planilha municipal (de 2000 a 2009 é `ALCOOL HIDRATADO`)
  - desde: '2017'
    mudanca: as planilhas municipais passam a ser `.xlsx` (até 2016 são `.xls`, com exceções)
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Vendas de derivados de petróleo e biocombustíveis — planilhas dos dados estatísticos — arquivos históricos (sem partição)

## Resumo

Dois conjuntos de planilhas da ANP sobre as vendas de combustíveis pelas distribuidoras. O primeiro são as vendas anuais por município de quatro produtos (asfalto, etanol hidratado, gasolina C e gasolina de aviação), uma planilha por produto e ano, de 2000 a 2024. O segundo são duas planilhas de totais mensais (em m³ e em barris), com 10 tabelas cada (derivados por produto, óleo diesel por tipo e por segmento, GLP por vasilhame, etanol e gasolina por segmento, óleo diesel das produtoras), com meses nas linhas e anos nas colunas, de 2000 a 2026. Os mesmos dados, em CSV com mais recortes, estão em `vdpb-abertos`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/vdpb-historico` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/vendas-de-derivados-de-petroleo-e-biocombustiveis |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual nas planilhas municipais (a última é a de 2024); mensal nas planilhas de totais (atualizadas em 29/10/2026, com dados até setembro de 2026) |
| Cobertura | 2000 a 2026-09 |
| Unidade (uma linha) | duas formas: um município (ou linha de estado ou de total) num ano para um produto, nas planilhas municipais; e um mês (ou o total do ano) de uma tabela, com os anos em colunas, nas planilhas de totais |
| Granularidade | espacial: município nas planilhas municipais; Brasil nas de totais (só o total geral de cada tabela dinâmica, sem UF); temporal: ano (planilhas municipais, partição `ano`) e mês e ano (planilhas de totais) |
| Formato bruto | XLS e XLSX; as municipais são uma planilha por produto e ano com cabeçalho de quatro linhas, e as de totais são `vendas-combustiveis-m3.xls` e `vendas-combustiveis-b.xls`, com as 10 tabelas dinâmicas em uma aba |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 33 |
| Unidades de medida | `valor_ano_2000`: conforme `nome_tabela`; `valor_ano_2001`: conforme `nome_tabela`; `valor_ano_2002`: conforme `nome_tabela`; `valor_ano_2003`: conforme `nome_tabela`; `valor_ano_2004`: conforme `nome_tabela`; `valor_ano_2005`: conforme `nome_tabela`; `valor_ano_2006`: conforme `nome_tabela`; `valor_ano_2007`: conforme `nome_tabela`; `valor_ano_2008`: conforme `nome_tabela`; `valor_ano_2009`: conforme `nome_tabela`; `valor_ano_2010`: conforme `nome_tabela`; `valor_ano_2011`: conforme `nome_tabela`; `valor_ano_2012`: conforme `nome_tabela`; `valor_ano_2013`: conforme `nome_tabela`; `valor_ano_2014`: conforme `nome_tabela`; `valor_ano_2015`: conforme `nome_tabela`; `valor_ano_2016`: conforme `nome_tabela`; `valor_ano_2017`: conforme `nome_tabela`; `valor_ano_2018`: conforme `nome_tabela`; `valor_ano_2019`: conforme `nome_tabela`; `valor_ano_2020`: conforme `nome_tabela`; `valor_ano_2021`: conforme `nome_tabela`; `valor_ano_2022`: conforme `nome_tabela`; `valor_ano_2023`: conforme `nome_tabela`; `valor_ano_2024`: conforme `nome_tabela`; `valor_ano_2025`: conforme `nome_tabela`; `valor_ano_2026`: conforme `nome_tabela`; `percentual_variacao_acumulado_ano`: % |
| Dados pessoais | nenhum |
| Eras | 2000: primeiros arquivos municipais (2000) e primeiros totais mensais (janeiro de 2000); 2007: até 2006 a fonte era o Demonstrativo de Controle de Produtos (DCP) e as vendas incluem o consumo próprio das distribuidoras; a partir de 2007 a fonte é o Sistema de Informações de Movimentação de Produtos (SIMP) e só entram as vendas; 2010: o produto de etanol passa a se chamar `ETANOL HIDRATADO` no título da planilha municipal (de 2000 a 2009 é `ALCOOL HIDRATADO`); 2017: as planilhas municipais passam a ser `.xlsx` (até 2016 são `.xls`, com exceções) |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa duas planilhas de totais de `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/de/vdpb/` (`vendas-combustiveis-m3.xls` e `vendas-combustiveis-b.xls`) e 100 planilhas municipais de `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/de/arquivos-vendas-de-derivados-de-petroleo-e-biocombustiveis/<produto>/` (`asfalto-municipio-<AAAA>.xls`, `etanol-hidratado-municipio-<AAAA>.xls`, `gasolina-c-municipio-<AAAA>.xls` e `gasolina-aviacao-municipio-<AAAA>.xls`, de 2000 a 2024).
- Fonte do dado, segundo as notas das planilhas: ANP, conforme a Resolução ANP nº 729/2018; até 2006 a fonte foi o DCP e daí em diante o SIMP; até 2006 incluem consumo próprio das distribuidoras. As planilhas de totais trazem também as misturas obrigatórias de biodiesel ao diesel e de etanol anidro à gasolina C ao longo do tempo.
- Nas notas das planilhas de totais: «vasilhame: Até P13 inclui P2, P5, P7, P8 e P13; Outros inclui P20, P45, P90 e granel», e as informações são preliminares e podem sofrer ajustes. A conversão de m³ para barril usa o fator 6,28981.
- Os metadados em PDF existem para os arquivos de dados abertos (`vdpb-abertos`); para as planilhas não há dicionário à parte, e as descrições vêm dos títulos e das notas das próprias planilhas.

## Conteúdo

- **Planilhas municipais** (dataset `anp/vdpb`, partição `ano`): 100 arquivos (4 produtos × 25 anos, 2000 a 2024), 306.650 linhas. Cada planilha tem quatro linhas de título (órgão, produto, `UNIDADE DE MEDIDA` e `ANO`), o cabeçalho (`CÓDIGO IBGE`, `Município`, `Vendas`) e as linhas de dados; o conversor acrescenta `produto`, `produto_fonte` e `unidade`.
- **Linhas que não são município.** Das 306.650 linhas, 303.499 têm código IBGE de 7 dígitos (5.978 municípios distintos); as demais são linhas de estado (nome do estado, da UF ou `ESTADO <nome>`, sem código) e de total (`TOTAL BRASIL`, `Total TO`, `TOTAL GERAL`). Em 83 das 97 combinações de ano e produto cuja linha de total do Brasil foi identificada pelo nome, a soma de `Vendas` das linhas com código de 7 dígitos coincide com esse total; nas outras 14 há diferenças (por exemplo, etanol de 2000 a 2002 e asfalto de 2011 e 2012); outras três combinações trazem o total com outro rótulo (`Total Geral` na coluna de código, por exemplo) e não entraram na comparação.
- **Unidades.** Asfalto em quilos (`QUILO`); etanol hidratado, gasolina C e gasolina de aviação em litros (`LITRO`).
- **Três planilhas repetidas pela fonte.** `gasolina-c` de 2004, `asfalto` de 2006 e `gasolina-aviacao` de 2014 são idênticas (byte a byte) às de 2003, 2007 e 2015, respectivamente, e trazem o ano dessas no título (`valor_ano_2003`, `ANO: 2007`, `ANO: 2015`). Na partição `ano` do lake, esses três anos de cada produto repetem os dados do ano vizinho.
- **Planilhas de totais** (dataset `anp/vdpb-historico`, sem partição): duas planilhas, `vendas-combustiveis-m3` e `vendas-combustiveis-b`, com 10 tabelas de 13 linhas cada (260 linhas no total), em formato largo (uma coluna por ano, de `valor_ano_2000` a `valor_ano_2026`). O lake só tem o total geral de cada tabela dinâmica (filtros em «Tudo»): não há abertura por UF, produto, segmento ou vasilhame. Os pares «por Unidade da Federação» e «por Grande Região» têm valores idênticos (conferido nos derivados por produto).

| Tabela (`nome_tabela`, sem a unidade) | Planilhas e unidades | Anos com dado | Último mês do último ano | `Total do Ano` (ou `Média do Ano`) do último ano vazio em |
|---|---|---|---|---|
| Vendas, pelas distribuidoras, dos derivados combustíveis de petróleo por Unidade da Federação e produto | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2000 a 2026 | setembro | — |
| Vendas, pelas distribuidoras, dos derivados combustíveis de petróleo por Grande Região e produto | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2000 a 2026 | setembro | — |
| Vendas, pelas distribuidoras, de óleo diesel por tipo e Unidade da Federação | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2013 a 2026 | setembro | — |
| Vendas, pelas distribuidoras, de óleo diesel por tipo e Grande Região | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2013 a 2026 | setembro | — |
| Vendas, pelas distribuidoras, de GLP por Unidade da Federação e Vasilhame | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2007 a 2026 | setembro | — |
| Vendas, pelas distribuidoras, de GLP por Região e Vasilhame | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2007 a 2026 | setembro | — |
| Vendas, pelas distribuidoras, de etanol hidratado por segmento e Unidade da Federação | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2012 a 2026 | setembro | — |
| Vendas, pelas distribuidoras, de gasolina C por segmento e Unidade da Federação | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2012 a 2026 | setembro | — |
| Vendas, pelas distribuidoras, de óleo diesel por segmento e Unidade da Federação | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2012 a 2026 | setembro | — |
| Vendas, pelas produtoras, de óleo diesel por Unidade da Federação | `vendas-combustiveis-b` (b), `vendas-combustiveis-m3` (m³) | 2025 a 2026 | setembro | — |

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2000 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2001 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2002 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2003 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2004 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2005 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2006 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2007 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2008 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2009 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2010 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2011 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2012 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2013 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2014 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2015 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2016 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2017 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2018 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2019 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2020 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2021 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2022 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2023 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |
| 2024 | `vdpb` (6); `vdpb` (6); `vdpb` (6); `vdpb` (6) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/vdpb-historico.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições das colunas municipais vêm dos títulos e do cabeçalho das planilhas (e dos metadados do arquivo CSV equivalente); as das planilhas de totais, do índice e das notas. As colunas de ano e a variação são `float64`.
Os nomes `CÓDIGO IBGE`, `Município`, `Vendas`, `produto`, `produto_fonte`, `unidade` e `ano` são das planilhas municipais; `nome_planilha`, `nome_tabela`, `nome_tabela_fonte`, `nome_mes`, `ANO AAAA` e `percentual_variacao_acumulado_ano` são das de totais (veja a coluna Arquivos).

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

- **Este dataset.** `anp/vdpb-historico` é uma variante do grupo `vdpb` (página [`vdpb`](vdpb.md)), que reúne 2 tabelas no lake: `vdpb`. O lake tem 2 arquivo(s) Parquet neste dataset, com 33 colunas; as seções Origem e coleta, Conteúdo e Cuidados de uso valem para o grupo todo.
- Dois datasets: `anp/vdpb`, particionado por `ano`, um Parquet por planilha municipal (`ano=<AAAA>/vendas-municipais-<produto>_<AAAA>.parquet`), e `anp/vdpb-historico`, sem partição, um Parquet por planilha de totais (`vendas-combustiveis-m3.parquet` e `vendas-combustiveis-b.parquet`).
- As colunas `produto`, `produto_fonte`, `unidade` (e `nome_planilha`, `nome_tabela`, `nome_tabela_fonte`) são acrescentadas pelo conversor. `ano` vem do nome do arquivo.

## Cuidados de uso

- **Linhas de estado e de total no meio dos municípios.** Somar `Vendas` sem filtro conta cada venda duas ou três vezes (município, estado, total). Filtre `regexp_full_match("CÓDIGO IBGE", '[0-9]{7}')`; duas linhas de gasolina de aviação (2001 e 2003) têm Brasília como `53000108`, com 8 dígitos, e ficam de fora do filtro.
- **Anos repetidos.** As partições `ano=2004` de gasolina C, `ano=2006` de asfalto e `ano=2014` de gasolina de aviação contêm os dados de 2003, 2007 e 2015. Use os arquivos CSV (`vdpb-abertos`) para esses anos: lá os valores de 2004, 2006 e 2014 são outros (por exemplo, gasolina C de 2004: 23,17 bilhões de litros contra 21,79 bilhões de 2003).
- **`vendas`, nas tabelas municipais (`vdpb`), é `float64`.** Está vazia em 354 linhas, quase todas de estado (sem código); as unidades mudam entre produtos (`unidade`).
- **Município repetido.** A combinação `ano`, `produto` e `CÓDIGO IBGE` repete-se em 45 casos entre as linhas com código válido.
- **Quebra de série em 2007.** Até 2006 os volumes incluem o consumo próprio das distribuidoras e vêm de outra fonte (DCP).
- **Planilhas de totais.** Não some tabelas diferentes nem as duas planilhas (m³ e barris); em `Total do Ano`, o ano corrente cobre só os meses publicados; em barris, os valores são os de m³ multiplicados por 6,28981 (conferido nos totais anuais das 10 tabelas).
- **Dados pessoais.** Nenhum: são totais por município, estado e Brasil.

## Exemplos

Linhas por arquivo de origem do dataset `vdpb-historico`; as colunas variam de um arquivo para outro, então a leitura une os arquivos pelo nome da coluna (`union_by_name`):

```python
import duckdb

duckdb.sql("""
    SELECT count(*) AS linhas
    FROM read_parquet('lake/anp/vdpb-historico/**/*.parquet',
                      hive_partitioning = true, union_by_name = true)
""").show()
```

## Referências

- Página dos dados abertos: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/vendas-de-derivados-de-petroleo-e-biocombustiveis
- Página dos dados estatísticos: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos
- Grupo `vdpb-abertos`: os mesmos dados em CSV, com mais produtos e recortes.
