---
dataset:
  id: amostras-rochas-fluidos-testemunhos
  fonte: anp
  colecao: amostras-rochas-fluidos
  titulo: 'Amostras de rochas e fluidos: acervo e valores das depositárias — tabela `testemunhos`'
  resumo: 'Variante `amostras-rochas-fluidos-testemunhos` do grupo `amostras-rochas-fluidos` (partição `ano`): Consolidação anual das amostras de rochas e fluidos declaradas pelas depositárias (calha, testemunhos, plugues, laterais, lâminas e fluidos) e os valores que elas cobram pelo acesso.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/amostras-de-rochas-e-fluidos
  licenca: Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: 'anual (metadados da ANP): a consolidação do acervo e os valores das depositárias'
  cobertura:
    inicio: '2017'
    fim: '2025'
  unidade: uma caixa, um intervalo ou uma amostra declarada por uma depositária (conforme o tipo), ou uma linha de serviço com valor numa tabela de depositária
  granularidade:
    espacial: poço e bacia sedimentar; município e estado do depósito (não do poço)
    temporal: ano da consolidação (`ano`) e, nas DAAs de 2015 e 2016, o ano da declaração; data de conclusão do poço dentro da tabela
  formato_bruto: ZIPs anuais com um CSV por tipo de amostra (consolidação) e um CSV por depositária (valores); CSV soltos para as DAAs de 2015 e 2016; separador ponto e vírgula
  lake:
    estado: convertido
    particoes:
    - ano
    chave: []
    colunas: 13
  unidades_de_medida:
    profundidade_topo: m (metros)
    profundidade_base: m (metros)
    profundidade_base: m (metros)
  dados_pessoais: nenhum
  eras:
  - desde: '2017'
    mudanca: 'consolidação 2017: cabeçalhos de calha, lâminas, laterais e testemunhos sem espaços (`nome_poco_anp`, `Baciasedimentar`); sem `Identificador da caixa` (calha, laterais e plugues) e sem `Tipo de container` (fluidos)'
  - desde: '2018'
    mudanca: entram `Identificador da caixa` e `Tipo de container`; cabeçalhos com espaços
  - desde: '2021'
    mudanca: '`descricao_municipio_estado` passa a vir antes de `nome_depositaria`; `Tipo de fluido` e `Quantidade de amostra` (singular) substituem `Tipo fluido` e `Quantidade de amostras`; o pacote de 2021 tem a tabela de células no lugar da de lâminas'
  - desde: '2024'
    mudanca: plugues com `Município` em vez de `descricao_municipio_estado`; testemunhos com `Profundidade bas (m)`; lâminas com duas colunas sem nome (`coluna_11` e `coluna_12`); em 2025 a coluna `Município` dos plugues permanece, e as lâminas voltam a 10 colunas
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Amostras de rochas e fluidos: acervo e valores das depositárias — tabela `testemunhos`

## Resumo

As amostras de rocha, sedimento e fluido extraídas de poços e da superfície ficam sob a guarda de empresas e instituições (fiéis depositárias), já que a ANP não tem estrutura definitiva para recebê-las. Cada depositária informa anualmente o volume do seu acervo na Declaração Anual de Acervo (DAA), e a ANP publica a consolidação dos dados públicos, segmentada por tipo de amostra (Resolução ANP nº 71/2014, art. 10, § 7º). O acesso é pedido por Solicitação de Acesso a Amostras (SAA), com recuperação de custos pelas depositárias, e os valores cobrados por elas são publicados todo ano (art. 64). O grupo reúne a consolidação de 2017 a 2025 em tabelas por tipo de amostra (calha, fluidos, lâminas, laterais, plugues e testemunhos), as DAAs de 2015 e 2016 e as tabelas de valores das depositárias de 2016 a 2026.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/amostras-rochas-fluidos-testemunhos` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/amostras-de-rochas-e-fluidos |
| Licença | Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual (metadados da ANP): a consolidação do acervo e os valores das depositárias |
| Cobertura | 2017 a 2025 |
| Unidade (uma linha) | uma caixa, um intervalo ou uma amostra declarada por uma depositária (conforme o tipo), ou uma linha de serviço com valor numa tabela de depositária |
| Granularidade | espacial: poço e bacia sedimentar; município e estado do depósito (não do poço); temporal: ano da consolidação (`ano`) e, nas DAAs de 2015 e 2016, o ano da declaração; data de conclusão do poço dentro da tabela |
| Formato bruto | ZIPs anuais com um CSV por tipo de amostra (consolidação) e um CSV por depositária (valores); CSV soltos para as DAAs de 2015 e 2016; separador ponto e vírgula |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 13 |
| Unidades de medida | `profundidade_topo`: m (metros); `profundidade_base`: m (metros) |
| Dados pessoais | nenhum |
| Eras | 2017: consolidação 2017: cabeçalhos de calha, lâminas, laterais e testemunhos sem espaços (`nome_poco_anp`, `Baciasedimentar`); sem `Identificador da caixa` (calha, laterais e plugues) e sem `Tipo de container` (fluidos); 2018: entram `Identificador da caixa` e `Tipo de container`; cabeçalhos com espaços; 2021: `descricao_municipio_estado` passa a vir antes de `nome_depositaria`; `Tipo de fluido` e `Quantidade de amostra` (singular) substituem `Tipo fluido` e `Quantidade de amostras`; o pacote de 2021 tem a tabela de células no lugar da de lâminas; 2024: plugues com `Município` em vez de `descricao_municipio_estado`; testemunhos com `Profundidade bas (m)`; lâminas com duas colunas sem nome (`coluna_11` e `coluna_12`); em 2025 a coluna `Município` dos plugues permanece, e as lâminas voltam a 10 colunas |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Fonte:** ANP, Superintendência de Dados Técnicos (SDT): consolidação das Declarações Anuais de Acervo (DAAs) das depositárias, e valores publicados pelas depositárias (metadados da ANP). Publicação conforme a Resolução ANP nº 71/2014, art. 10, § 7º (consolidação) e art. 64 (valores).
- **Catálogo do fetcher:** 24 arquivos: consolidação em ZIP de 2017 a 2025 (9), DAAs avulsas `arf-consolidacao-daa-2015`, `arf-consolidacao-daa-petrobras-2015`, `arf-consolidacao-daa-2016` e `arf-consolidacao-daa-laminas-2016` (4) e valores das depositárias em ZIP de 2016 a 2026 (11) (conferido em 2026-11-15).
- **O que entrou no lake desta documentação:** as 6 amostras originais mais 15 arquivos baixados à parte: consolidação 2017, 2018, 2021 e 2023, DAA 2015 e 2016 e valores das depositárias de 2017 a 2020 e de 2022 a 2026. **Não conferidos:** a consolidação de 2020 e de 2022 (seguem o padrão dos vizinhos) e o arquivo de lâminas da DAA 2016 (`arf-consolidacao-daa-laminas-2016`, 34 MB), que não foram baixados.
- **Metadados:** cada tipo de amostra tem um PDF próprio (calha, células, fluidos, lâminas, laterais, plugues e testemunhos; versões de 2017 para calha, fluidos, lâminas, laterais, plugues e testemunhos), mais os das DAAs de 2015 e 2016 e o dos valores das depositárias. O PDF das células repete o das lâminas, com a coluna de lâminas delgadas ausente. A página oficial indica atualização em 11/03/2026.

## Conteúdo

O grupo reúne nove tabelas finas, e cada uma tem estrutura própria:

| Dataset fino | Conteúdo | Anos no lake |
|---|---|---|
| `amostras-rochas-fluidos-calha` | consolidação das amostras de calha: poço, bacia, caixas, intervalo de profundidade e depositária | 2017, 2018, 2019, 2021, 2023, 2024, 2025 |
| `amostras-rochas-fluidos-fluidos` | amostras de fluidos: tipo de fluido, quantidade, recipiente e volume | 2017, 2018, 2019, 2021, 2023, 2024, 2025 |
| `amostras-rochas-fluidos-laminas` | lâminas delgadas e bioestratigráficas por profundidade | 2017, 2018, 2019, 2023, 2024, 2025 |
| `amostras-rochas-fluidos-celulas` | «células» (lâminas bioestratigráficas) do pacote de 2021, que no lugar de lâminas traz esta tabela | 2021 |
| `amostras-rochas-fluidos-laterais` | amostras laterais: profundidade e caixas | 2017, 2018, 2019, 2021, 2023, 2024, 2025 |
| `amostras-rochas-fluidos-plugues` | plugues: testemunho de origem, profundidade, orientação e caixas | 2017, 2018, 2019, 2021, 2023, 2024, 2025 |
| `amostras-rochas-fluidos-testemunhos` | testemunhos: número, caixas e intervalo de profundidade | 2017, 2018, 2019, 2021, 2023, 2024, 2025 |
| `amostras-rochas-fluidos` | DAA de 2015 (`daa-2015`, `daa-petrobras-2015`) e de 2016 (`daa-2016`): poços e número de caixas por depositária | sem partição (2015, 2016) |
| `amostras-rochas-fluidos-depositarias` | tabelas de valores que as fiéis depositárias cobram para atender às SAAs, uma por depositária e ano | 2016 a 2026 (274 tabelas) |

Linhas por ano da consolidação, nas tabelas lidas:

| Ano | calha | fluidos | lâminas (células em 2021) | laterais | plugues | testemunhos |
|---|---|---|---|---|---|---|
| 2017 | 165.533 | 1.818 | 175.800 | 61.759 | 157.245 | 34.550 |
| 2018 | 242.034 | 2.617 | 392.496 | 66.175 | 175.228 | 34.630 |
| 2019 | 180.904 | 3.262 | 324.257 | 68.931 | 179.570 | 36.167 |
| 2021 | 194.908 | 3.376 | 155.599 (células) | 73.635 | 181.024 | 45.173 |
| 2023 | 193.949 | 3.697 | 401.955 | 75.284 | 182.167 | 59.425 |
| 2024 | 259.833 | 9.887 | 561.622 | 75.607 | 203.062 | 90.905 |
| 2025 | 281.052 | 8.514 | 653.824 | 77.058 | 192.642 | 152.186 |

- **Cada ano é uma fotografia do acervo declarado,** não um incremento: os mesmos poços reaparecem a cada ano, e o total só cresce ou muda com novas declarações e correções. Não some anos.
- **DAAs de 2015 e 2016:** `daa-2015` tem 2.462 linhas, `daa-petrobras-2015`, 24.102 (poço, caixas e depósito) e `daa-2016`, 22.532 (calha, testemunhos e laterais por poço); as lâminas de 2016 estão em arquivo à parte, não lido.
- **Valores das depositárias:** 274 tabelas (uma por depositária e ano) com 13.585 linhas no total, de 2016 a 2026; o número de tabelas por ano vai de 10 (2018 e 2021) a 42 (2026).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2016 | 25 arquivos, de 4 a 4 colunas |
| 2017 | 32 arquivos, de 4 a 11 colunas |
| 2018 | 16 arquivos, de 4 a 12 colunas |
| 2019 | 22 arquivos, de 4 a 12 colunas |
| 2020 | 19 arquivos, de 4 a 6 colunas |
| 2021 | 16 arquivos, de 4 a 12 colunas |
| 2022 | 24 arquivos, de 4 a 7 colunas |
| 2023 | 30 arquivos, de 4 a 12 colunas |
| 2024 | 45 arquivos, de 4 a 12 colunas |
| 2025 | 45 arquivos, de 4 a 12 colunas |
| 2026 | 42 arquivos, de 4 a 6 colunas |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/amostras-rochas-fluidos-testemunhos.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados da ANP de cada tipo de amostra (e das DAAs de 2015 e 2016), com os nomes variantes de cada ano mapeados para a mesma descrição. As colunas de `amostras-rochas-fluidos-depositarias` (`servico`, `detalhes`, `unidade`, `valor`, `valor_2`, `valor_3` e as de texto e de moeda) são as do esquema fixo que o conversor cria; os rótulos originais dos formulários (`SERVIÇOS`, `VALOR (R$)`, `z`...) não chegam ao lake. No lake, `data_conclusao_poco` é `date`; `profundidade_topo` e `profundidade_base` são `float64`; as demais (10) são texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_bacia` | `Bacia sedimentar` | texto | Bacia sedimentar do poço, como a fonte publica (com o ambiente em parte das linhas: CAMPOS MAR, RECÔNCAVO TERRA). | — | 2017 a 2025 |
| `codigo_api_poco` | `Código do poço (API)` | texto | Código API do poço, como a fonte publica (inclui valores com aspas e nomes de poço colocados na coluna errada). | API | 2017 a 2025 |
| `nome_poco_anp` | `Nomedopoço(ANP)` / `Nome do poço (ANP)` | texto | Nome do poço na ANP; em parte das linhas a fonte o escreve sem hífens (1BRSA132ALS). | ANP | 2017 a 2025 |
| `numero_testemunho` | `Número do testemunho` | texto | Número do testemunho, em texto (8, #2, Testemunho 1), como a fonte publica. | — | 2017 a 2025 |
| `descricao_total_caixas` | `Total de caixas` | texto | Total de caixas do testemunho, em texto como a fonte publica (número ou fração, 1/1). | — | 2017 a 2025 |
| `profundidade_topo` | `Profundidade topo (m)` | número | Profundidade do topo do intervalo, em metros. A fonte mistura `1.008,00`, `1.008,00 m` (o sufixo `m` é tirado), `2 154,00` (espaço como separador de milhar), `2,797.00` (vírgula de milhar e ponto decimal) e `116.0` ou `3409.4`; todas são lidas. São sentinelas e ficam nulos os marcadores de "sem valor" da fonte, numa lista única nas quatro tabelas de profundidade (`SUP`, `No ID` e as grafias parecidas `No Id`, `No id`, `NO ID`, `No id.`, `no id.`, `no.id.`, `NOID`, `NoID` e `noid,`, `N/I`, `n/a`, `não identificado`, `Não informado`, `Sem identificação` e `Semidentificação`) (21 de 525.691 linhas), nenhum deles um número. Atenção: a fonte usa `0,00` também como "sem informação" (495 linhas, 362 em poço e ano cujas outras profundidades passam de 100 m e 130 em poço e ano só de zeros); o contrato NÃO anula o 0, porque seria reinterpretar o que a fonte publicou. Reconheça-o pelas outras profundidades do poço, que passam de 100 m. O que não é um único valor em metros fica nulo e conta em `cast_nulls` (nenhuma linha hoje; o limite de falhas da coluna é 0,5%) (por exemplo, espaço depois da vírgula (`2216, 78`)). `4.813` (milhar ou decimal?) também falha, sem adivinhar. O texto da fonte fica sempre em `texto_profundidade_topo`, ao lado. | m | 2017 a 2025 |
| `texto_profundidade_topo` | — | texto | Texto da profundidade do topo do intervalo exatamente como a fonte o publica, só sem os espaços das pontas, ao lado de `profundidade_topo`. Existe porque a coluna numérica anula o que não é um metro único (`SUP`, `No ID`, intervalo como `1105 a 1579`, letra de amostra como `1528,00B`, observação) e porque a fonte escreve o mesmo número de formas diferentes. Um `-` sozinho, que a fonte usa no lugar de vazio, chega nulo: o leitor do conversor o lê como vazio. Era a coluna `descricao_profundidade_topo`. | — | 2017 a 2025 |
| `profundidade_base` | `Profundidade base (m)` / `Profundidade bas (m)` | número | Profundidade da base do intervalo, em metros. A fonte mistura `1.008,00`, `1.008,00 m` (o sufixo `m` é tirado), `2 154,00` (espaço como separador de milhar), `2,797.00` (vírgula de milhar e ponto decimal) e `116.0` ou `3409.4`; todas são lidas. São sentinelas e ficam nulos os marcadores de "sem valor" da fonte, numa lista única nas quatro tabelas de profundidade (`SUP`, `No ID` e as grafias parecidas `No Id`, `No id`, `NO ID`, `No id.`, `no id.`, `no.id.`, `NOID`, `NoID` e `noid,`, `N/I`, `n/a`, `não identificado`, `Não informado`, `Sem identificação` e `Semidentificação`) (18 de 525.682 linhas), nenhum deles um número. Atenção: a fonte usa `0,00` também como "sem informação" (496 linhas, 363 em poço e ano cujas outras profundidades passam de 100 m e 130 em poço e ano só de zeros); o contrato NÃO anula o 0, porque seria reinterpretar o que a fonte publicou. Reconheça-o pelas outras profundidades do poço, que passam de 100 m. O que não é um único valor em metros fica nulo e conta em `cast_nulls` (1 linha no total, no máximo 0,0011% de um arquivo, abaixo do limite de falhas da coluna, 0,5%): espaço depois da vírgula (`2216, 78`). `4.813` (milhar ou decimal?) também falha, sem adivinhar. Um valor impossível da fonte (15.969 m, em 5 linhas) segue como veio. O texto da fonte fica sempre em `texto_profundidade_base`, ao lado. | m | 2017 a 2025 |
| `texto_profundidade_base` | — | texto | Texto da profundidade da base do intervalo exatamente como a fonte o publica, só sem os espaços das pontas, ao lado de `profundidade_base`. Existe porque a coluna numérica anula o que não é um metro único (`SUP`, `No ID`, intervalo como `1105 a 1579`, letra de amostra como `1528,00B`, observação) e porque a fonte escreve o mesmo número de formas diferentes. Um `-` sozinho, que a fonte usa no lugar de vazio, chega nulo: o leitor do conversor o lê como vazio. Era a coluna `descricao_profundidade_base`. | — | 2017 a 2025 |
| `data_conclusao_poco` | `Data de conclusão do poço` | data | Data de conclusão do poço; a fonte escreve dd/mm/aaaa, dd/mm/aa (ano de dois dígitos: 00 a 49 é 2000 a 2049), dd-mmm-aa (5-jul-10) ou o serial do Excel; Sem data, #N/D, #REF! e 00/01/1900 (a data zero do Excel) ficam nulos, e um valor que não é data (observação junto da data, como 8/01/2011 (data de partida da sonda), que no arquivo de 2017 chega a 0,3% das linhas) fica nulo e conta em cast_nulls; o limite de falhas da coluna é 0,5%. A fonte mistura dd/mm/aaaa e mm/dd/aaaa no mesmo campo e o contrato lê tudo como dd/mm: só a data cujo segundo campo passa de 12 (1/21/2020) é detectada, fica nula e conta em cast_nulls; a data ambígua (04/09/2014, que pode ser 9 de abril) é lida como 4 de setembro, sem aviso. No bruto, 32 poços têm datas diferentes entre tabelas e anos por essa troca (1-PGN-1-MA: 09/04/2014 em calha e em laterais de 2020 a 2025, 04/09/2014 em laterais de 2018 e 2019); confira as outras tabelas antes de usar a data de um poço. A fonte traz datas impossíveis, que ficam como vieram: o poço `1-DEV-15A-ESS` tem 29/01 de cada ano de 2010 a 2039 (471 linhas, 39 delas depois de 2026, até 29/01/2039). O texto da fonte fica em `texto_data_conclusao_poco`, ao lado. | — | 2017 a 2025 |
| `texto_data_conclusao_poco` | — | texto | Texto da data de conclusão do poço exatamente como a fonte o publica, só sem os espaços das pontas (dd/mm/aaaa, 1/21/2020, 5-jul-10, 46096, Sem data, #N/D, uma observação junto da data). Fica ao lado de `data_conclusao_poco` porque a fonte mistura dia/mês e mês/dia no mesmo campo em poucas linhas, e a coluna de data lê sempre dia/mês: com o texto se confere o que a fonte trouxe, se refaz a leitura da data ambígua e se vê o que ficou nulo (sentinela ou observação) na coluna de data. Um `-` sozinho, que a fonte usa no lugar de vazio, chega nulo: o leitor do conversor o lê como vazio. | — | 2017 a 2025 |
| `nome_depositaria` | `Depositária` | texto | Empresa depositária das amostras, como a fonte publica. | — | 2017 a 2025 |
| `descricao_municipio_estado` | `Município/Estado` | texto | Município e estado do depósito em texto livre (Catu/BA, Rio de Janeiro - RJ), como a fonte publica. | — | 2017 a 2025 |

## No lake

- **Este dataset.** `anp/amostras-rochas-fluidos-testemunhos` é uma variante do grupo `amostras-rochas-fluidos` (página [`amostras-rochas-fluidos`](amostras-rochas-fluidos.md)), que reúne 9 tabelas no lake: `amostras-rochas-fluidos`, `amostras-rochas-fluidos-calha`, `amostras-rochas-fluidos-celulas`, `amostras-rochas-fluidos-depositarias`, `amostras-rochas-fluidos-fluidos`, `amostras-rochas-fluidos-laminas`, `amostras-rochas-fluidos-laterais`, `amostras-rochas-fluidos-plugues`. O lake tem 9 arquivo(s) Parquet neste dataset, com 12 colunas; as seções Origem e coleta, Conteúdo e Cuidados de uso valem para o grupo todo.
- Dataset `anp/amostras-rochas-fluidos` e oito datasets finos irmãos (`-calha`, `-celulas`, `-depositarias`, `-fluidos`, `-laminas`, `-laterais`, `-plugues` e `-testemunhos`); os de consolidação são particionados por `ano`, e as DAAs de 2015 e 2016 não têm partição.
- Um Parquet por CSV: o nome é `<arquivo do ZIP>__<csv>.parquet` (por exemplo, `arf-consolidacao-2019__consolidacao_calha_2019.parquet`); nas depositárias, um por depositária e ano (274), com a coluna `membro`.
- Os tipos das tabelas de consolidação são os do contrato de cada uma (seção Variáveis). Nas depositárias, `valor`, `valor_2` e `valor_3` são `decimal(20,2)` (lidos de `R$ 118,67`, `96,60`, `1.234,56`) e o resto é texto.
- Os cabeçalhos das depositárias mudam muito entre anos e entre empresas (cabeçalho em duas linhas, colunas sem nome, `z`). Desde a versão 2.14.0 o conversor leva todos ao mesmo esquema fixo: `servico`, `detalhes`, `unidade`, até três conjuntos `valor`/`valor_texto`/`moeda` e `membro`.

## Cuidados de uso

- **Cada ano repete o acervo.** Cada consolidação é um retrato completo das declarações do ano; para o estado atual use o ano mais recente, e compare anos só para ver mudanças de declaração.
- **`descricao_municipio_estado` é do depósito, não do poço.** A coluna diz onde as amostras estão guardadas; não use como localização geográfica do poço (use a bacia e o código do poço).
- **Cabeçalhos variam entre anos.** Para empilhar anos, use `union_by_name` e junte as variantes (`Tipo fluido`/`Tipo de fluido`, `Quantidade de amostras`/`Quantidade de amostra`, `Município`/`descricao_municipio_estado`, `profundidade_base`/`Profundidade bas (m)`; em 2017 sem espaços nos nomes).
- **Profundidade em metros, com o texto da fonte ao lado.** `profundidade_topo` e `profundidade_base` são `float64`, em metros; o texto exato fica em `texto_profundidade_topo` e `texto_profundidade_base` (antes era a coluna `descricao_profundidade_topo` e `descricao_profundidade_base`, em texto). A fonte escreve `1.008,00`, `1.008,00 m`, `2 154,00` (espaço como milhar), `2,797.00` e `116.0` na mesma coluna, e todas são lidas: o sufixo `m` sai e o espaço de três em três dígitos vale como milhar. Os marcadores de "sem valor" (`SUP`, `No ID` e grafias parecidas, `N/I`, `n/a`, `não identificado`, `Não informado`, `Sem identificação`, a mesma lista nas quatro tabelas) ficam nulos (39 valores em 525.763 linhas por coluna, somados); o que não é um único valor em metros (espaço depois da vírgula (`2216, 78`)) e `4.813` (milhar ou decimal?) ficam nulos e contam em `cast_nulls` (1 valores; limite de falhas 0,5%), sem adivinhar. A fonte usa `0,00` também como "sem informação" (495 linhas no topo e 496 na base; em 362 e 363 delas as outras profundidades do poço, no mesmo ano, passam de 100 m, e em 130 todas são 0): o contrato NÃO anula o 0, porque seria reinterpretar o que a fonte publicou; reconheça-o pelas outras profundidades do poço. Há um valor impossível da fonte (15.969 m, na base, em 5 linhas), que segue como veio; o máximo do topo é 7.012 m.
- **Dados faltantes.** `data_conclusao_poco` está vazia em parte das linhas (por exemplo, na amostra de 2019); `Tipo de fluido` vazia em parte de 2025.
- **A data de conclusão do poço é lida como dia/mês, e o texto da fonte fica ao lado.** A fonte mistura `dd/mm/aaaa` e `mm/dd/aaaa` no mesmo campo, e `data_conclusao_poco` lê tudo como dia/mês (só a data cujo segundo campo passa de 12, como `1/21/2020`, é detectada: fica nula e conta em `cast_nulls`). No bruto, mais de 99,99% das datas decidíveis são dia/mês e 95 linhas são mês/dia sem dúvida; a data ambígua (`04/09/2014`) é lida como 4 de setembro, sem aviso. `texto_data_conclusao_poco` guarda a grafia exata da fonte (inclusive `Sem data`, `#N/D` e observações junto da data, que ficam nulos na data), para conferir ou refazer a leitura; um `-` sozinho chega nulo, porque o leitor do conversor o lê como vazio. Confira as outras tabelas antes de usar a data de um poço: dezenas de poços têm datas diferentes entre tabelas e anos por essa troca.
- **O código do poço não tem tamanho fixo.** `codigo_api_poco` tem de 9 a 13 dígitos (a maioria, 11 ou 12; `81160159500` e `081160406100` aparecem nos exemplos de 2019 como códigos de poços da mesma bacia, um sem e outro com zero à esquerda); normalize antes de ligar a outras tabelas.
- **Colunas sem nome** nas tabelas de lâminas de 2024 (`coluna_11` e `coluna_12`) são artefatos do cabeçalho do CSV da fonte.
- **Os formulários das depositárias têm leiautes diferentes na fonte.** O conversor os leva a um esquema só, mas as até três colunas de preço (`valor`, `valor_2`, `valor_3`) podem ter significados diferentes por empresa e ano (por exemplo, preço com e sem imposto); `membro` identifica a empresa e `valor_texto` guarda as células que não são número (`25 % valor serviços`, `na`). Para comparar preços é preciso conferir o que cada coluna de preço significa em cada formulário.
- **Valores monetários** (`R$ 901,00`, `R$ 72,21`), às vezes vazios para o serviço sem preço, e em dólares (`VALOR (USD)`) em uma tabela: o conversor tira o `R$` e grava o número em `valor`, `valor_2` e `valor_3` (`decimal(20,2)`).
- **Anos que faltam na tabela acima.** A consolidação de 2020 e a de 2022 existem no catálogo, mas não foram lidas; o lake desta documentação não as tem.
- **Dados identificáveis.** Depositárias, empresas e poços; não há dados de pessoas físicas.

## Exemplos

Linhas por ano do dataset `amostras-rochas-fluidos-testemunhos`; as colunas variam de um arquivo para outro, então a leitura une os arquivos pelo nome da coluna (`union_by_name`):

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS linhas
    FROM read_parquet('lake/anp/amostras-rochas-fluidos-testemunhos/**/*.parquet',
                      hive_partitioning = true, union_by_name = true)
    GROUP BY ano ORDER BY ano
""").show()
```

## Referências

- Dados abertos da ANP, Amostras de Rochas e Fluidos: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/amostras-de-rochas-e-fluidos
- Metadados: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-amostras-de-rochas-e-fluidos/acervo-de-amostras/ (por exemplo, `metadados-consolidacao-calha.pdf`) e .../valores-praticados-pelas-fieis-depositarias-para-atendimento-das-saas/metadados-valores-depositarias-saas.pdf
- Resolução ANP nº 71/2014 (procedimentos para coleta e manejo das amostras).
