---
dataset:
  id: amostras-rochas-fluidos-depositarias
  fonte: anp
  colecao: amostras-rochas-fluidos
  titulo: 'Amostras de rochas e fluidos: acervo e valores das depositárias — tabela `depositarias`'
  resumo: 'Variante `amostras-rochas-fluidos-depositarias` do grupo `amostras-rochas-fluidos` (partição `ano`): Consolidação anual das amostras de rochas e fluidos declaradas pelas depositárias (calha, testemunhos, plugues, laterais, lâminas e fluidos) e os valores que elas cobram pelo acesso.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/amostras-de-rochas-e-fluidos
  licenca: Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: 'anual (metadados da ANP): a consolidação do acervo e os valores das depositárias'
  cobertura:
    inicio: '2016'
    fim: '2026'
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
    valor: moeda de `moeda` (BRL, USD ou EUR) por unidade do serviço
    valor_2: moeda de `moeda_2` (BRL, USD ou EUR) por unidade do serviço
    valor_3: moeda de `moeda_3` (BRL, USD ou EUR) por unidade do serviço
  dados_pessoais: nenhum
  eras:
  - desde: '2017'
    mudanca: 'consolidação 2017: cabeçalhos de calha, lâminas, laterais e testemunhos sem espaços (`Nomedopoço(ANP)`, `Baciasedimentar`); sem `Identificador da caixa` (calha, laterais e plugues) e sem `Tipo de container` (fluidos)'
  - desde: '2018'
    mudanca: entram `Identificador da caixa` e `Tipo de container`; cabeçalhos com espaços
  - desde: '2021'
    mudanca: '`Município/Estado` passa a vir antes de `Depositária`; `Tipo de fluido` e `Quantidade de amostra` (singular) substituem `Tipo fluido` e `Quantidade de amostras`; o pacote de 2021 tem a tabela de células no lugar da de lâminas'
  - desde: '2024'
    mudanca: plugues com `Município` em vez de `Município/Estado`; testemunhos com `Profundidade bas (m)`; lâminas com duas colunas sem nome (`coluna_11` e `coluna_12`); em 2025 a coluna `Município` dos plugues permanece, e as lâminas voltam a 10 colunas
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Amostras de rochas e fluidos: acervo e valores das depositárias — tabela `depositarias`

## Resumo

As amostras de rocha, sedimento e fluido extraídas de poços e da superfície ficam sob a guarda de empresas e instituições (fiéis depositárias), já que a ANP não tem estrutura definitiva para recebê-las. Cada depositária informa anualmente o volume do seu acervo na Declaração Anual de Acervo (DAA), e a ANP publica a consolidação dos dados públicos, segmentada por tipo de amostra (Resolução ANP nº 71/2014, art. 10, § 7º). O acesso é pedido por Solicitação de Acesso a Amostras (SAA), com recuperação de custos pelas depositárias, e os valores cobrados por elas são publicados todo ano (art. 64). O grupo reúne a consolidação de 2017 a 2025 em tabelas por tipo de amostra (calha, fluidos, lâminas, laterais, plugues e testemunhos), as DAAs de 2015 e 2016 e as tabelas de valores das depositárias de 2016 a 2026.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/amostras-rochas-fluidos-depositarias` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/amostras-de-rochas-e-fluidos |
| Licença | Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual (metadados da ANP): a consolidação do acervo e os valores das depositárias |
| Cobertura | 2016 a 2026 |
| Unidade (uma linha) | uma caixa, um intervalo ou uma amostra declarada por uma depositária (conforme o tipo), ou uma linha de serviço com valor numa tabela de depositária |
| Granularidade | espacial: poço e bacia sedimentar; município e estado do depósito (não do poço); temporal: ano da consolidação (`ano`) e, nas DAAs de 2015 e 2016, o ano da declaração; data de conclusão do poço dentro da tabela |
| Formato bruto | ZIPs anuais com um CSV por tipo de amostra (consolidação) e um CSV por depositária (valores); CSV soltos para as DAAs de 2015 e 2016; separador ponto e vírgula |
| Estado no lake | convertido |
| Partições | `ano` |
| Chave | — |
| Colunas | 13 |
| Unidades de medida | `valor`: moeda de `moeda` (BRL, USD ou EUR) por unidade do serviço; `valor_2`: moeda de `moeda_2` (BRL, USD ou EUR) por unidade do serviço; `valor_3`: moeda de `moeda_3` (BRL, USD ou EUR) por unidade do serviço |
| Dados pessoais | nenhum |
| Eras | 2017: consolidação 2017: cabeçalhos de calha, lâminas, laterais e testemunhos sem espaços (`Nomedopoço(ANP)`, `Baciasedimentar`); sem `Identificador da caixa` (calha, laterais e plugues) e sem `Tipo de container` (fluidos); 2018: entram `Identificador da caixa` e `Tipo de container`; cabeçalhos com espaços; 2021: `Município/Estado` passa a vir antes de `Depositária`; `Tipo de fluido` e `Quantidade de amostra` (singular) substituem `Tipo fluido` e `Quantidade de amostras`; o pacote de 2021 tem a tabela de células no lugar da de lâminas; 2024: plugues com `Município` em vez de `Município/Estado`; testemunhos com `Profundidade bas (m)`; lâminas com duas colunas sem nome (`coluna_11` e `coluna_12`); em 2025 a coluna `Município` dos plugues permanece, e as lâminas voltam a 10 colunas |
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

As descrições vêm dos metadados da ANP de cada tipo de amostra (e das DAAs de 2015 e 2016), com os nomes variantes de cada ano mapeados para a mesma descrição. As colunas de `amostras-rochas-fluidos-depositarias` (`servico`, `detalhes`, `unidade`, `valor`, `valor_2`, `valor_3` e as de texto e de moeda) são as do esquema fixo que o conversor cria; os rótulos originais dos formulários (`SERVIÇOS`, `VALOR (R$)`, `z`...) não chegam ao lake. O lake guarda as tabelas de consolidação como texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `servico` | `servico` | texto | Serviço oferecido pela depositária, como a fonte escreve, com o número do item à frente quando ele vem em coluna própria (`1.1 Processamento e documentação de processo`). Coluna do esquema fixo do conversor, que une os 12 leiautes dos formulários. | — | — |
| `detalhes` | `detalhes` | texto | Detalhes do serviço: a coluna `Detalhes` ou o texto entre colchetes no fim de `SERVIÇO [Detalhes]`; vazio quando o formulário não os traz. | — | — |
| `unidade` | `unidade` | texto | Forma de contabilização do serviço (caixa, unidade, por metro, SAA etc.), da coluna `UNIDADE` do formulário. | — | — |
| `valor` | `valor` | decimal | 1ª coluna de preço do formulário, em número (o texto `R$ 118,67`, `96,60` ou `1.234,56` vira 118.67, 96.6 e 1234.56; em dólar vale primeiro o formato americano, `1,300` é 1300). Vazio quando a célula não é número (ver `valor_texto`) ou o formulário tem menos colunas de preço. | — | — |
| `valor_texto` | `valor_texto` | texto | Célula da 1ª coluna de preço como veio quando não é número (`25 % valor serviços`, `na`, `sem ISS`); vazio quando o valor foi lido. | — | — |
| `moeda` | `moeda` | texto | Moeda do preço de `valor`: `BRL`, `USD` ou `EUR`, tirada do parêntese do rótulo da coluna (`VALOR (R$)`), do prefixo da célula (`R$ 118,67`) ou, numa coluna sem rótulo, da coluna de preço anterior. Vazia quando o valor não é número ou nada diz a moeda. | — | — |
| `valor_2` | `valor_2` | decimal | 2ª coluna de preço do formulário, em número (o texto `R$ 118,67`, `96,60` ou `1.234,56` vira 118.67, 96.6 e 1234.56; em dólar vale primeiro o formato americano, `1,300` é 1300). Vazio quando a célula não é número (ver `valor_2_texto`) ou o formulário tem menos colunas de preço. | — | — |
| `valor_2_texto` | `valor_2_texto` | texto | Célula da 2ª coluna de preço como veio quando não é número (`25 % valor serviços`, `na`, `sem ISS`); vazio quando o valor foi lido. | — | — |
| `moeda_2` | `moeda_2` | texto | Moeda do preço de `valor_2`: `BRL`, `USD` ou `EUR`, tirada do parêntese do rótulo da coluna (`VALOR (R$)`), do prefixo da célula (`R$ 118,67`) ou, numa coluna sem rótulo, da coluna de preço anterior. Vazia quando o valor não é número ou nada diz a moeda. | — | — |
| `valor_3` | `valor_3` | decimal | 3ª coluna de preço do formulário, em número (o texto `R$ 118,67`, `96,60` ou `1.234,56` vira 118.67, 96.6 e 1234.56; em dólar vale primeiro o formato americano, `1,300` é 1300). Vazio quando a célula não é número (ver `valor_3_texto`) ou o formulário tem menos colunas de preço. | — | — |
| `valor_3_texto` | `valor_3_texto` | texto | Célula da 3ª coluna de preço como veio quando não é número (`25 % valor serviços`, `na`, `sem ISS`); vazio quando o valor foi lido. | — | — |
| `moeda_3` | `moeda_3` | texto | Moeda do preço de `valor_3`: `BRL`, `USD` ou `EUR`, tirada do parêntese do rótulo da coluna (`VALOR (R$)`), do prefixo da célula (`R$ 118,67`) ou, numa coluna sem rótulo, da coluna de preço anterior. Vazia quando o valor não é número ou nada diz a moeda. | — | — |
| `membro` | `membro` | texto | Nome do arquivo de cada depositária dentro do ZIP anual (por exemplo, `ALVOPETRO_2019`), acrescentado pelo conversor; identifica a depositária da tabela | — | todo |

## No lake

- **Este dataset.** `anp/amostras-rochas-fluidos-depositarias` é uma variante do grupo `amostras-rochas-fluidos` (página [`amostras-rochas-fluidos`](amostras-rochas-fluidos.md)), que reúne 9 tabelas no lake: `amostras-rochas-fluidos`, `amostras-rochas-fluidos-calha`, `amostras-rochas-fluidos-celulas`, `amostras-rochas-fluidos-fluidos`, `amostras-rochas-fluidos-laminas`, `amostras-rochas-fluidos-laterais`, `amostras-rochas-fluidos-plugues`, `amostras-rochas-fluidos-testemunhos`. O lake tem 274 arquivo(s) Parquet neste dataset, com 13 colunas; as seções Origem e coleta, Conteúdo e Cuidados de uso valem para o grupo todo.
- Dataset `anp/amostras-rochas-fluidos` e oito datasets finos irmãos (`-calha`, `-celulas`, `-depositarias`, `-fluidos`, `-laminas`, `-laterais`, `-plugues` e `-testemunhos`); os de consolidação são particionados por `ano`, e as DAAs de 2015 e 2016 não têm partição.
- Um Parquet por CSV: o nome é `<arquivo do ZIP>__<csv>.parquet` (por exemplo, `arf-consolidacao-2019__consolidacao_calha_2019.parquet`); nas depositárias, um por depositária e ano (274), com a coluna `membro`.
- As colunas das tabelas de consolidação são texto. Nas depositárias, `valor`, `valor_2` e `valor_3` são números (lidos de `R$ 118,67`, `96,60`, `1.234,56`) e o resto é texto.
- Os cabeçalhos das depositárias mudam muito entre anos e entre empresas (cabeçalho em duas linhas, colunas sem nome, `z`). Desde a versão 2.14.0 o conversor leva todos ao mesmo esquema fixo: `servico`, `detalhes`, `unidade`, até três conjuntos `valor`/`valor_texto`/`moeda` e `membro`.

## Cuidados de uso

- **Cada ano repete o acervo.** Cada consolidação é um retrato completo das declarações do ano; para o estado atual use o ano mais recente, e compare anos só para ver mudanças de declaração.
- **`Município/Estado` é do depósito, não do poço.** A coluna diz onde as amostras estão guardadas; não use como localização geográfica do poço (use a bacia e o código do poço).
- **Cabeçalhos variam entre anos.** Para empilhar anos, use `union_by_name` e junte as variantes (`Tipo fluido`/`Tipo de fluido`, `Quantidade de amostras`/`Quantidade de amostra`, `Município`/`Município/Estado`, `Profundidade base (m)`/`Profundidade bas (m)`; em 2017 sem espaços nos nomes).
- **Números em texto, com formatos diferentes.** `2.445,00` (2019), `407,00` (2017), `2956` (2024) e `516,00` (2025); remova o ponto de milhar só quando ele existir e troque a vírgula por ponto. `Volume (L)` tem valores como `Menos de 5L`.
- **Dados faltantes.** `Data de conclusão do poço` está vazia em parte das linhas (por exemplo, na amostra de 2019); `Tipo de fluido` vazia em parte de 2025.
- **O código do poço não tem tamanho fixo.** `Código do poço (API)` tem de 9 a 13 dígitos (a maioria, 11 ou 12; `81160159500` e `081160406100` aparecem nos exemplos de 2019 como códigos de poços da mesma bacia, um sem e outro com zero à esquerda); normalize antes de ligar a outras tabelas.
- **Colunas sem nome** nas tabelas de lâminas de 2024 (`coluna_11` e `coluna_12`) são artefatos do cabeçalho do CSV da fonte.
- **Os formulários das depositárias têm leiautes diferentes na fonte.** O conversor os leva a um esquema só, mas as até três colunas de preço (`valor`, `valor_2`, `valor_3`) podem ter significados diferentes por empresa e ano (por exemplo, preço com e sem imposto); `membro` identifica a empresa e `valor_texto` guarda as células que não são número (`25 % valor serviços`, `na`). Para comparar preços é preciso conferir o que cada coluna de preço significa em cada formulário.
- **Valores monetários em texto** (`R$ 901,00`, `R$ 72,21`), às vezes vazios para o serviço sem preço, e em dólares (`VALOR (USD)`) em uma tabela.
- **Anos que faltam na tabela acima.** A consolidação de 2020 e a de 2022 existem no catálogo, mas não foram lidas; o lake desta documentação não as tem.
- **Dados identificáveis.** Depositárias, empresas e poços; não há dados de pessoas físicas.

## Exemplos

Linhas por ano do dataset `amostras-rochas-fluidos-depositarias`; as colunas variam de um arquivo para outro, então a leitura une os arquivos pelo nome da coluna (`union_by_name`):

```python
import duckdb

duckdb.sql("""
    SELECT ano, count(*) AS linhas
    FROM read_parquet('lake/anp/amostras-rochas-fluidos-depositarias/**/*.parquet',
                      hive_partitioning = true, union_by_name = true)
    GROUP BY ano ORDER BY ano
""").show()
```

## Referências

- Dados abertos da ANP, Amostras de Rochas e Fluidos: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/amostras-de-rochas-e-fluidos
- Metadados: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-amostras-de-rochas-e-fluidos/acervo-de-amostras/ (por exemplo, `metadados-consolidacao-calha.pdf`) e .../valores-praticados-pelas-fieis-depositarias-para-atendimento-das-saas/metadados-valores-depositarias-saas.pdf
- Resolução ANP nº 71/2014 (procedimentos para coleta e manejo das amostras).
