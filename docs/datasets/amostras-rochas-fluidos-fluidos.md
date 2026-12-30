---
dataset:
  id: amostras-rochas-fluidos-fluidos
  fonte: anp
  colecao: amostras-rochas-fluidos
  titulo: 'Amostras de rochas e fluidos: acervo e valores das depositárias — tabela `fluidos`'
  resumo: 'Variante `amostras-rochas-fluidos-fluidos` do grupo `amostras-rochas-fluidos` (partição `ano`): Consolidação anual das amostras de rochas e fluidos declaradas pelas depositárias (calha, testemunhos, plugues, laterais, lâminas e fluidos) e os valores que elas cobram pelo acesso.'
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
    descricao_profundidade_topo: m (metros)
    descricao_profundidade_base: m (metros)
    descricao_volume: L (litros)
  dados_pessoais: nenhum
  eras:
  - desde: '2017'
    mudanca: 'consolidação 2017: cabeçalhos de calha, lâminas, laterais e testemunhos sem espaços (`Nomedopoço(ANP)`, `Baciasedimentar`); sem `Identificador da caixa` (calha, laterais e plugues) e sem `tipo_container` (fluidos)'
  - desde: '2018'
    mudanca: entram `Identificador da caixa` e `tipo_container`; cabeçalhos com espaços
  - desde: '2021'
    mudanca: '`descricao_municipio_estado` passa a vir antes de `nome_depositaria`; `nome_tipo_fluido` e `descricao_quantidade_amostras` (singular) substituem `nome_tipo_fluido` e `descricao_quantidade_amostras`; o pacote de 2021 tem a tabela de células no lugar da de lâminas'
  - desde: '2024'
    mudanca: plugues com `Município` em vez de `descricao_municipio_estado`; testemunhos com `Profundidade bas (m)`; lâminas com duas colunas sem nome (`coluna_11` e `coluna_12`); em 2025 a coluna `Município` dos plugues permanece, e as lâminas voltam a 10 colunas
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Amostras de rochas e fluidos: acervo e valores das depositárias — tabela `fluidos`

## Resumo

As amostras de rocha, sedimento e fluido extraídas de poços e da superfície ficam sob a guarda de empresas e instituições (fiéis depositárias), já que a ANP não tem estrutura definitiva para recebê-las. Cada depositária informa anualmente o volume do seu acervo na Declaração Anual de Acervo (DAA), e a ANP publica a consolidação dos dados públicos, segmentada por tipo de amostra (Resolução ANP nº 71/2014, art. 10, § 7º). O acesso é pedido por Solicitação de Acesso a Amostras (SAA), com recuperação de custos pelas depositárias, e os valores cobrados por elas são publicados todo ano (art. 64). O grupo reúne a consolidação de 2017 a 2025 em tabelas por tipo de amostra (calha, fluidos, lâminas, laterais, plugues e testemunhos), as DAAs de 2015 e 2016 e as tabelas de valores das depositárias de 2016 a 2026.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/amostras-rochas-fluidos-fluidos` |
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
| Unidades de medida | `descricao_profundidade_topo`: m (metros); `descricao_profundidade_base`: m (metros); `descricao_volume`: L (litros) |
| Dados pessoais | nenhum |
| Eras | 2017: consolidação 2017: cabeçalhos de calha, lâminas, laterais e testemunhos sem espaços (`Nomedopoço(ANP)`, `Baciasedimentar`); sem `Identificador da caixa` (calha, laterais e plugues) e sem `tipo_container` (fluidos); 2018: entram `Identificador da caixa` e `tipo_container`; cabeçalhos com espaços; 2021: `descricao_municipio_estado` passa a vir antes de `nome_depositaria`; `nome_tipo_fluido` e `descricao_quantidade_amostras` (singular) substituem `nome_tipo_fluido` e `descricao_quantidade_amostras`; o pacote de 2021 tem a tabela de células no lugar da de lâminas; 2024: plugues com `Município` em vez de `descricao_municipio_estado`; testemunhos com `Profundidade bas (m)`; lâminas com duas colunas sem nome (`coluna_11` e `coluna_12`); em 2025 a coluna `Município` dos plugues permanece, e as lâminas voltam a 10 colunas |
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

O Parquet é tipado pelo contrato de colunas (`contratos/amostras-rochas-fluidos-fluidos.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados da ANP de cada tipo de amostra (e das DAAs de 2015 e 2016), com os nomes variantes de cada ano mapeados para a mesma descrição. As colunas de `amostras-rochas-fluidos-depositarias` (`servico`, `detalhes`, `unidade`, `valor`, `valor_2`, `valor_3` e as de texto e de moeda) são as do esquema fixo que o conversor cria; os rótulos originais dos formulários (`SERVIÇOS`, `VALOR (R$)`, `z`...) não chegam ao lake. No lake, `data_conclusao_poco` é `date`; as demais (12) são texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_bacia` | `Bacia sedimentar` | texto | Bacia sedimentar do poço, como a fonte publica (com o ambiente em parte das linhas: CAMPOS MAR, RECÔNCAVO TERRA). | — | 2017 a 2025 |
| `codigo_api_poco` | `Código do poço (API)` | texto | Código API do poço, como a fonte publica (inclui valores com aspas e nomes de poço colocados na coluna errada). | API | 2017 a 2025 |
| `nome_poco_anp` | `Nome do poço (ANP)` | texto | Nome do poço na ANP; em parte das linhas a fonte o escreve sem hífens (1BRSA132ALS). | ANP | 2017 a 2025 |
| `nome_tipo_fluido` | `Tipo fluido` / `Tipo de fluido` | texto | Tipo do fluido da amostra (água, óleo, gás, lama), como a fonte publica; a grafia varia (OLEO, Óleo). | — | 2017 a 2025 |
| `descricao_profundidade_topo` | `Profundidade topo (m)` | texto | Profundidade do topo do intervalo, em metros, em texto: além dos números (1.008,00, 1510), a coluna traz linhas de rodapé (Total de caixas, em 0,5% das linhas); fica texto para não perder nenhum valor. | m | 2017 a 2025 |
| `descricao_profundidade_base` | `Profundidade base (m)` | texto | Profundidade da base do intervalo, em metros, em texto: além dos números (1.008,00, 1111), a coluna traz observações (No Id); fica texto para não perder nenhum valor. | m | 2017 a 2025 |
| `descricao_quantidade_amostras` | `Quantidade de amostras` / `Quantidade de amostra` | texto | Quantidade de amostras, em texto (um número ou um volume como 20L), como a fonte publica. | — | 2017 a 2025 |
| `descricao_volume` | `Volume (L)` | texto | Volume da amostra, em litros, em texto (1, 1L, 500 ml), como a fonte publica. | L | 2017 a 2025 |
| `data_conclusao_poco` | `Data de conclusão do poço` | data | Data de conclusão do poço; a fonte escreve dd/mm/aaaa, dd/mm/aa (ano de dois dígitos: 00 a 49 é 2000 a 2049), 14-Dez-2007 (dia, mês abreviado e ano de quatro dígitos), 5-jul-10 ou o serial do Excel; Sem data, #N/D, #REF! e 00/01/1900 ficam nulos, e um valor que não é data fica nulo e conta em cast_nulls: são 48 valores em 40.033 linhas, a maioria (42 do arquivo de 2023, 1,16% dele) de data com mês e dia trocados e mês acima de 12 (`5/13/2011`), e ainda o ano `02014` (`06/04/02014`) e o cabeçalho repetido como dado (`Data de conclusão do poço`); o limite de falhas da coluna é 2%. A fonte mistura dd/mm/aaaa e mm/dd/aaaa no mesmo campo e o contrato lê tudo como dd/mm: só a data cujo segundo campo passa de 12 é detectada, fica nula e conta em cast_nulls; a data ambígua (04/09/2014, que pode ser 9 de abril) é lida como 4 de setembro, sem aviso. A fonte traz uma data impossível, que fica como veio: `24/06/2103` (2 linhas). O texto da fonte fica em `texto_data_conclusao_poco`, ao lado. | — | 2017 a 2025 |
| `texto_data_conclusao_poco` | — | texto | Texto da data de conclusão do poço exatamente como a fonte o publica, só sem os espaços das pontas (dd/mm/aaaa, 14-Dez-2007, 5-jul-10, 39800, Sem data, uma observação junto da data). Um `-` sozinho, que a fonte usa no lugar de vazio, chega nulo: o leitor do conversor o lê como vazio. Era a coluna `descricao_data_conclusao_poco`. Fica ao lado de `data_conclusao_poco` porque a fonte mistura dia/mês e mês/dia no mesmo campo em poucas linhas, e a coluna de data lê sempre dia/mês: com o texto se confere o que a fonte trouxe, se refaz a leitura da data ambígua e se vê o que ficou nulo (sentinela ou observação) na coluna de data. | — | 2017 a 2025 |
| `nome_depositaria` | `Depositária` | texto | Empresa depositária das amostras, como a fonte publica. | — | 2017 a 2025 |
| `descricao_municipio_estado` | `Município/Estado` | texto | Município e estado do depósito em texto livre (Catu/BA, Rio de Janeiro - RJ), como a fonte publica. | — | 2017 a 2025 |
| `tipo_container` | `Tipo de container` | texto | Tipo de recipiente da amostra (frasco âmbar, isotubo...). | — | 2018 a 2025 |

## No lake

- **Este dataset.** `anp/amostras-rochas-fluidos-fluidos` é uma variante do grupo `amostras-rochas-fluidos` (página [`amostras-rochas-fluidos`](amostras-rochas-fluidos.md)), que reúne 9 tabelas no lake: `amostras-rochas-fluidos`, `amostras-rochas-fluidos-calha`, `amostras-rochas-fluidos-celulas`, `amostras-rochas-fluidos-depositarias`, `amostras-rochas-fluidos-laminas`, `amostras-rochas-fluidos-laterais`, `amostras-rochas-fluidos-plugues`, `amostras-rochas-fluidos-testemunhos`. O lake tem 9 arquivo(s) Parquet neste dataset, com 14 colunas; as seções Origem e coleta, Conteúdo e Cuidados de uso valem para o grupo todo.
- Dataset `anp/amostras-rochas-fluidos` e oito datasets finos irmãos (`-calha`, `-celulas`, `-depositarias`, `-fluidos`, `-laminas`, `-laterais`, `-plugues` e `-testemunhos`); os de consolidação são particionados por `ano`, e as DAAs de 2015 e 2016 não têm partição.
- Um Parquet por CSV: o nome é `<arquivo do ZIP>__<csv>.parquet` (por exemplo, `arf-consolidacao-2019__consolidacao_calha_2019.parquet`); nas depositárias, um por depositária e ano (274), com a coluna `membro`.
- Os tipos das tabelas de consolidação são os do contrato de cada uma (seção Variáveis). Nas depositárias, `valor`, `valor_2` e `valor_3` são `decimal(20,2)` (lidos de `R$ 118,67`, `96,60`, `1.234,56`) e o resto é texto.
- Os cabeçalhos das depositárias mudam muito entre anos e entre empresas (cabeçalho em duas linhas, colunas sem nome, `z`). Desde a versão 2.14.0 o conversor leva todos ao mesmo esquema fixo: `servico`, `detalhes`, `unidade`, até três conjuntos `valor`/`valor_texto`/`moeda` e `membro`.

## Cuidados de uso

- **Cada ano repete o acervo.** Cada consolidação é um retrato completo das declarações do ano; para o estado atual use o ano mais recente, e compare anos só para ver mudanças de declaração.
- **`descricao_municipio_estado` é do depósito, não do poço.** A coluna diz onde as amostras estão guardadas; não use como localização geográfica do poço (use a bacia e o código do poço).
- **Cabeçalhos variam entre anos.** Para empilhar anos, use `union_by_name` e junte as variantes (`nome_tipo_fluido`/`nome_tipo_fluido`, `descricao_quantidade_amostras`/`descricao_quantidade_amostras`, `Município`/`descricao_municipio_estado`, `descricao_profundidade_base`/`Profundidade bas (m)`; em 2017 sem espaços nos nomes).
- **Profundidades e volume ficam texto em `fluidos`.** `descricao_profundidade_topo` e `descricao_profundidade_base` misturam números de formatos diferentes (`2.445,00`, `407,00`, `2956`) com linhas de rodapé e observações (`No Id`), e `descricao_volume` tem valores como `Menos de 5L`; o contrato os mantém texto. As profundidades de calha, testemunhos, plugues e laterais, ao contrário, são `float64`.
- **Dados faltantes.** `data_conclusao_poco` está vazia em parte das linhas (por exemplo, na amostra de 2019); `nome_tipo_fluido` vazia em parte de 2025.
- **A data de conclusão do poço agora é `date`, e o texto da fonte fica em `texto_data_conclusao_poco`.** Antes a coluna se chamava `descricao_data_conclusao_poco` e era texto (a grafia `14-Dez-2007`, de ano com quatro dígitos, o motor não lia); o texto é o mesmo, na coluna nova. A fonte escreve `dd/mm/aaaa`, `dd/mm/aa`, `14-Dez-2007`, `5-jul-10` ou o serial do Excel (`39800`), e `Sem data` no lugar da data. Como nas outras tabelas, ela mistura dia/mês e mês/dia no mesmo campo e a data é lida como dia/mês; só a data cujo segundo campo passa de 12 (`5/13/2011`) é detectada e fica nula (48 valores em 40.033 linhas: 42 no arquivo de 2023, 1,16% dele; mais o ano `02014` e o cabeçalho repetido como dado). Um `-` sozinho chega nulo, porque o leitor do conversor o lê como vazio.
- **O código do poço não tem tamanho fixo.** `codigo_api_poco` tem de 9 a 13 dígitos (a maioria, 11 ou 12; `81160159500` e `081160406100` aparecem nos exemplos de 2019 como códigos de poços da mesma bacia, um sem e outro com zero à esquerda); normalize antes de ligar a outras tabelas.
- **Colunas sem nome** nas tabelas de lâminas de 2024 (`coluna_11` e `coluna_12`) são artefatos do cabeçalho do CSV da fonte.
- **Os formulários das depositárias têm leiautes diferentes na fonte.** O conversor os leva a um esquema só, mas as até três colunas de preço (`valor`, `valor_2`, `valor_3`) podem ter significados diferentes por empresa e ano (por exemplo, preço com e sem imposto); `membro` identifica a empresa e `valor_texto` guarda as células que não são número (`25 % valor serviços`, `na`). Para comparar preços é preciso conferir o que cada coluna de preço significa em cada formulário.
- **Valores monetários** (`R$ 901,00`, `R$ 72,21`), às vezes vazios para o serviço sem preço, e em dólares (`VALOR (USD)`) em uma tabela: o conversor tira o `R$` e grava o número em `valor`, `valor_2` e `valor_3` (`decimal(20,2)`).
- **Anos que faltam na tabela acima.** A consolidação de 2020 e a de 2022 existem no catálogo, mas não foram lidas; o lake desta documentação não as tem.
- **Dados identificáveis.** Depositárias, empresas e poços; não há dados de pessoas físicas.

## Exemplos

Linhas por ano do dataset `amostras-rochas-fluidos-fluidos`; as colunas variam de um arquivo para outro, então a leitura une os arquivos pelo nome da coluna (`union_by_name`):

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS linhas
    FROM read_parquet('lake/anp/amostras-rochas-fluidos-fluidos/**/*.parquet',
                      hive_partitioning = true, union_by_name = true)
    GROUP BY ano ORDER BY ano
""").show()
```

## Referências

- Dados abertos da ANP, Amostras de Rochas e Fluidos: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/amostras-de-rochas-e-fluidos
- Metadados: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-amostras-de-rochas-e-fluidos/acervo-de-amostras/ (por exemplo, `metadados-consolidacao-calha.pdf`) e .../valores-praticados-pelas-fieis-depositarias-para-atendimento-das-saas/metadados-valores-depositarias-saas.pdf
- Resolução ANP nº 71/2014 (procedimentos para coleta e manejo das amostras).
