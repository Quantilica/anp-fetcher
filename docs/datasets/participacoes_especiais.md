---
dataset:
  id: participacoes_especiais
  fonte: anp
  titulo: Participações governamentais — royalties, participação especial e preços de referência do petróleo e do gás natural — participação especial
  resumo: Participação especial por beneficiário (União, estados, municípios) e por campo, em valores trimestrais, a partir de 2006.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/participacoes-governamentais
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: 'anual (metadado da ANP: cada arquivo de royalties e de preços cobre um ano; a participação especial é um arquivo por recorte, sem ano, com valores trimestrais; o metadado dá `Anual` para todas as tabelas)'
  cobertura:
    inicio: 2006-09
    fim: 2025-12
  unidade: um beneficiário (União, estado, município) ou campo em um trimestre de participação especial; a coluna `recorte` diz de qual dos quatro recortes vem a linha
  granularidade:
    espacial: federal (União), estado (UF, em coluna por estado), município (nome e sigla da UF) e campo produtor; os preços de referência têm um preço por campo, e o petróleo, por corrente
    temporal: mês de competência (produção) e mês de caixa (repasse), em número de série de data do Excel, nos royalties e na participação especial (trimestral); mês de referência (`data`) nos preços; o ano do arquivo (`ano`) é o ano do caixa
  formato_bruto: 79 CSV em ASCII ou ISO-8859-1, separados por ponto e vírgula, com decimais em vírgula e datas como número de série do Excel; os arquivos de royalties têm linhas em branco no fim
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 8
  unidades_de_medida:
    competencia: data (primeiro dia do mês; a fonte escreve o número de série do Excel)
    data_caixa: data (primeiro dia do mês; a fonte escreve o número de série do Excel)
    valor: R$ (reais; unidade deduzida)
  dados_pessoais: nenhum
  eras:
  - desde: '2009'
    mudanca: royalties por ente, por estado e por município de 2009 em diante (competência de 2008-11 em diante); preços de referência do gás natural de 2010 e do petróleo de 2018; participação especial desde a competência de 2006-09
  - desde: '2012'
    mudanca: '`royalties_uniao` passa de 12 a 15 linhas por ano (3 em branco no fim) e o repasse ao Fundo Social começa em 2012-01 (`educacao e saude` só em 2013-10)'
  - desde: '2016'
    mudanca: o arquivo de estados de 2016 inclui a coluna `distrito federal` e ordem diferente de colunas; o arquivo de preços de gás de 2016 traz um mês com data errada (2018-09 no lugar de 2016-09)
  - desde: '2019'
    mudanca: o arquivo de municípios de 2019 tem duas colunas a mais (`coluna_8` e `coluna_9`, com uma linha de verificação e `#REF!`) e 742 valores `-`; o de estados tem 24 linhas em branco no fim
  - desde: '2021'
    mudanca: o preço do petróleo troca a coluna `preco` por `preço` (acentuada) e os nomes de campo passam a vir com iniciais maiúsculas e acento em todas as linhas (em parte das de 2019 e 2020); o cabeçalho do arquivo de 2020 tem espaços no fim do nome de `nome_campo`, que o conversor tira
  - desde: '2022'
    mudanca: 'os nomes de município passam a vir com o sufixo da UF (`anadia-al`): 10 linhas em 2022, 12 em 2023 e 2024 e todas as de 2025'
  - desde: '2024'
    mudanca: os preços de referência (gás e petróleo) trocam `contrato` por `código do campo`; o do petróleo ganha `coluna_7` com notas de rodapé
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Participações governamentais — royalties, participação especial e preços de referência do petróleo e do gás natural — participação especial

## Resumo

As participações governamentais são compensações financeiras devidas pelas empresas outorgadas do direito de exploração e produção de petróleo e gás natural no território brasileiro. A ANP calcula os valores a distribuir a estados e municípios beneficiários, conforme as Leis nº 9.478/1997 e nº 7.990/1989, regulamentadas pelos Decretos nº 2.705/1998 e nº 1/1991. Este grupo reúne seis tabelas de dados abertos: a distribuição dos royalties por tipo de ente (`royalties_uniao`), por estado (`royalties_estado`) e por município (`royalties_municipio`), em um arquivo por ano; a participação especial por União, estado, município e campo (`participacoes_especiais`, quatro arquivos sem ano); e os preços de referência mensais do gás natural (`preco_referencia_gn`) e do petróleo (`preco_referencia_petroleo`) por campo, que servem de base ao cálculo. A página da ANP também publica o preço mínimo do petróleo (até 2017), que o fetcher não coleta.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/participacoes_especiais` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/participacoes-governamentais |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual (metadado da ANP: cada arquivo de royalties e de preços cobre um ano; a participação especial é um arquivo por recorte, sem ano, com valores trimestrais; o metadado dá `Anual` para todas as tabelas) |
| Cobertura | 2006-09 a 2025-12 |
| Unidade (uma linha) | um beneficiário (União, estado, município) ou campo em um trimestre de participação especial; a coluna `recorte` diz de qual dos quatro recortes vem a linha |
| Granularidade | espacial: federal (União), estado (UF, em coluna por estado), município (nome e sigla da UF) e campo produtor; os preços de referência têm um preço por campo, e o petróleo, por corrente; temporal: mês de competência (produção) e mês de caixa (repasse), em número de série de data do Excel, nos royalties e na participação especial (trimestral); mês de referência (`data`) nos preços; o ano do arquivo (`ano`) é o ano do caixa |
| Formato bruto | 79 CSV em ASCII ou ISO-8859-1, separados por ponto e vírgula, com decimais em vírgula e datas como número de série do Excel; os arquivos de royalties têm linhas em branco no fim |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 8 |
| Unidades de medida | `competencia`: data (primeiro dia do mês; a fonte escreve o número de série do Excel); `data_caixa`: data (primeiro dia do mês; a fonte escreve o número de série do Excel); `valor`: R$ (reais; unidade deduzida) |
| Dados pessoais | nenhum |
| Eras | 2009: royalties por ente, por estado e por município de 2009 em diante (competência de 2008-11 em diante); preços de referência do gás natural de 2010 e do petróleo de 2018; participação especial desde a competência de 2006-09; 2012: `royalties_uniao` passa de 12 a 15 linhas por ano (3 em branco no fim) e o repasse ao Fundo Social começa em 2012-01 (`educacao e saude` só em 2013-10); 2016: o arquivo de estados de 2016 inclui a coluna `distrito federal` e ordem diferente de colunas; o arquivo de preços de gás de 2016 traz um mês com data errada (2018-09 no lugar de 2016-09); 2019: o arquivo de municípios de 2019 tem duas colunas a mais (`coluna_8` e `coluna_9`, com uma linha de verificação e `#REF!`) e 742 valores `-`; o de estados tem 24 linhas em branco no fim; 2021: o preço do petróleo troca a coluna `preco` por `preço` (acentuada) e os nomes de campo passam a vir com iniciais maiúsculas e acento em todas as linhas (em parte das de 2019 e 2020); o cabeçalho do arquivo de 2020 tem espaços no fim do nome de `nome_campo`, que o conversor tira; 2022: os nomes de município passam a vir com o sufixo da UF (`anadia-al`): 10 linhas em 2022, 12 em 2023 e 2024 e todas as de 2025; 2024: os preços de referência (gás e petróleo) trocam `contrato` por `código do campo`; o do petróleo ganha `coluna_7` com notas de rodapé |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- 79 arquivos CSV na página de participações governamentais da ANP (dados abertos), em `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/pg/`: royalties da União (`royalties-uniao/`), dos estados (`royalties-estados/`) e dos municípios (`royalties-municipios/`), um por ano de 2009 a 2025 (17 por tabela); participação especial (`participacao-especial/pe_uniao.csv`, `pe_estado.csv`, `pe_municipio.csv` e `pe_campo.csv`); preço de referência do gás natural de 2010 a 2025 (16) e do petróleo de 2018 a 2025 (8). Tamanhos conferidos na coleta de 2026-11-15: de 1.011 bytes (royalties da União, 2009) a 509.310 (royalties dos municípios, 2019).
- Fonte do dado, segundo o metadado `metadados.docx` da página (e a mesma pasta): ANP/SPG (Superintendência de Participações Governamentais), a partir das tabelas de royalties e participações especiais publicadas na página de assuntos de royalties; contato secretaria_spg@anp.gov.br. Os royalties são recolhidos mensalmente, até o último dia do mês seguinte à produção (página oficial); a participação especial é apurada trimestralmente por campo.
- A página oficial (atualizada em 22/05/2026) lista os arquivos de royalties e de preços até 2025 e a participação especial em quatro arquivos únicos; as páginas de assuntos de royalties (royalties, participação especial, preço de referência do petróleo e do gás natural), atualizadas em outubro e novembro de 2026, trazem os meses de 2026, que o catálogo do fetcher ainda não tem.
- A página oficial também lista o preço mínimo do petróleo (de 2009 a 2017), descontinuado pela Resolução ANP nº 703/2017; o catálogo do fetcher não o inclui.
- O servidor não informa a data de modificação dos arquivos; o sufixo `@AAAAMMDD` do bruto é a data da coleta (2026-11-15). A participação especial é um arquivo por recorte, substituído a cada atualização.

## Conteúdo

| Tabela (dataset fino) | Arquivos | Linhas na amostra | Colunas | Observação |
|---|---|---|---|---|
| `royalties_uniao` | 17 (2009 a 2025) | 246 (204 com dados) | 9 | um mês de caixa por linha, em colunas por tipo de ente (estados, municípios, fundo especial, Comando da Marinha, MCT, Fundo Social, educação e saúde) |
| `royalties_estado` | 17 | 241 (204 com dados) | 28 (29 em 2016) | um mês por linha, com uma coluna por UF; só 11 UFs têm valores diferentes de zero |
| `royalties_municipio` | 17 | 186.501 | 6 (8 em 2019) | um município em um mês; 10.406 a 11.844 linhas por ano |
| `participacoes_especiais` | 4 (sem ano) | 3.912 (197 União, 417 estados, 2.002 municípios, 1.296 campos) | 8 no conjunto (5 a 6 por recorte) | coluna `recorte` (criada pelo conversor) identifica a tabela de origem; 73 trimestres, de 2006-09 a 2024-09 (caixa 2006-11 a 2024-11) |
| `preco_referencia_gn` | 16 (2010 a 2025) | 72.803 | 4 (5 no conjunto) | um campo em um mês, em R$/m³; 3.712 a 5.119 linhas por ano |
| `preco_referencia_petroleo` | 8 (2018 a 2025) | 38.694 | 5 a 6 | um campo e uma corrente em um mês, em R$/m³; 4.550 a 5.117 linhas por ano |

- **Ordens de grandeza (soma dos arquivos de royalties de cada ano de caixa):** a distribuição total por ente passa de R$ 7,96 bilhões em 2009 para R$ 62,16 bilhões em 2025; os estados recebem R$ 2,4 bilhões em 2009 e R$ 16,6 bilhões em 2025 (a soma das 27 colunas de `royalties_estado` coincide com `estados` de `royalties_uniao`), e os municípios, R$ 2,7 bilhões e R$ 20,9 bilhões (a soma por município fica de 98% a 100% da coluna `municipios`).
- **Participação especial (soma de todos os trimestres):** recortes `nome_campo` R$ 390,8 bilhões (maior: Tupi, R$ 151,5 bilhões), `uniao` R$ 193,0 bilhões (fundo social, R$ 128,3 bilhões; Ministério de Minas e Energia, R$ 52,1 bilhões; Ministério do Meio Ambiente, R$ 12,6 bilhões), `nome_uf` R$ 156,3 bilhões e `nome_municipio` R$ 38,9 bilhões; a soma da União, dos estados e dos municípios (R$ 388,3 bilhões) é próxima à dos campos. A unidade (reais) é deduzida.
- **Preços:** o preço de referência do gás vai de R$ 0,45 a R$ 3,85 por m³ em 2025 (R$ 0 a 5,31 em todo o lake); o do petróleo vai de centenas de R$/m³ (2018) a milhares (2025), por campo e corrente.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2009 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6) |
| 2010 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4) |
| 2011 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4) |
| 2012 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4) |
| 2013 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4) |
| 2014 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4) |
| 2015 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4) |
| 2016 | `royalties_uniao` (9); `royalties_estado` (29); `royalties_municipio` (6); `preco_referencia_gn` (4) |
| 2017 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4) |
| 2018 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4); `preco_referencia_petroleo` (5) |
| 2019 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (8); `preco_referencia_gn` (4); `preco_referencia_petroleo` (5) |
| 2020 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4); `preco_referencia_petroleo` (5) |
| 2021 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4); `preco_referencia_petroleo` (5) |
| 2022 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4); `preco_referencia_petroleo` (5) |
| 2023 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4); `preco_referencia_petroleo` (5) |
| 2024 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4); `preco_referencia_petroleo` (6) |
| 2025 | `royalties_uniao` (9); `royalties_estado` (28); `royalties_municipio` (6); `preco_referencia_gn` (4); `preco_referencia_petroleo` (6) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/participacoes_especiais.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do metadado da ANP (`metadados.docx`, uma ficha por tabela); as unidades dos preços (R$/m³) vêm da página oficial do preço de referência do petróleo e do gás natural, e as dos royalties (R$), da página de royalties da ANP. Os contadores vêm do lake de todos os 79 arquivos convertidos (2026-11-15), mais amplo que a amostra padrão deste lote. O metadado dá datas e valores como `Data em formato 'Geral'` e `Número em formato 'Geral'`, e o lake os guarda como `date` (`competencia` e `data_caixa`) e `decimal(22,9)` (`valor`).
Os nomes de coluna seguem os arquivos da fonte (minúsculas, sem acento nos royalties; com acento em parte dos preços).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `competencia` | `competencia` | data | Mês de referência do pagamento (primeiro dia do mês); a fonte grava a data como número de série do Excel. | — | — |
| `data_caixa` | `caixa` | data | Mês em que o valor entrou no caixa (primeiro dia do mês); a fonte grava a data como número de série do Excel. | — | — |
| `nome_campo` | `campo` | texto | Nome do campo de produção, em caixa baixa, como a fonte publica (recortes campo, estado e município; nulo no recorte união). | — | — |
| `valor` | `valor` | decimal | Participação especial paga no mês, na unidade da fonte (R$); chega a nove casas decimais. | R$ | — |
| `recorte` | `recorte` | texto | Recorte da participação especial: uniao, estado, municipio ou campo; vem do nome do arquivo (pe-uniao, pe-estado, pe-municipio, pe-campo). | — | — |
| `nome_uf` | `estado` | texto | Nome do estado beneficiário, em caixa baixa (recortes estado e município). | — | — |
| `nome_municipio` | `municipio` | texto | Nome do município beneficiário, em caixa baixa (recorte município). | — | — |
| `nome_conta` | `conta` | texto | Conta da União que recebe o repasse (fundo social, ministério de minas e energia ou do meio ambiente), no recorte união. | — | — |

## No lake

- **Este dataset.** `anp/participacoes_especiais` é uma variante do grupo `royalties` (grupo `royalties`), que reúne 6 tabelas no lake: `preco_referencia_gn`, `preco_referencia_petroleo`, `royalties_estado`, `royalties_municipio`, `royalties_uniao`. O lake tem 4 arquivo(s) Parquet neste dataset, com 8 colunas; as seções Origem e coleta, Conteúdo e Cuidados de uso valem para o grupo todo.
- Dataset `anp/royalties`, composto por seis datasets finos no lake: `royalties_uniao`, `royalties_estado`, `royalties_municipio`, `preco_referencia_gn` e `preco_referencia_petroleo`, particionados por `ano` (ano do arquivo, que é o ano do caixa nos royalties e o do `data` nos preços), e `participacoes_especiais`, sem partição, com os quatro recortes no mesmo Parquet.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).
- A coluna `recorte` de `participacoes_especiais` não existe na fonte: o conversor a cria a partir do nome do arquivo.

## Cuidados de uso

- **Datas são seriais do Excel na fonte e `date` no lake.** A fonte escreve `39753` em `competencia` e `data_caixa`; o contrato as lê como data (o primeiro dia do mês), sem conversão. A `competencia` é o mês da produção, e o `data_caixa`, dois meses depois (o do repasse); `ano` é o ano do caixa, não o da competência.
- **Linhas em branco viram linhas nulas.** `royalties_uniao` tem 3 linhas nulas por arquivo desde 2012, `royalties_estado` tem 24 em 2019 e 13 em 2025; filtre `competencia IS NOT NULL` antes de contar ou somar.
- **Valores em reais, já numéricos.** A fonte escreve a vírgula decimal; o contrato os lê como número (`decimal`, ou `float64` nos preços de referência), sem `replace` nem cast; `royalties_municipio` tem `-` como valor em 742 linhas de 2019 (54 em `royalties minimos` e 688 em `royalties excedentes`), que o contrato lê como nulo (sentinela); trate-o como 0 ou ausência, conforme a análise. Há valores negativos (2 em royalties de municípios, 1 por coluna; 8 em participação especial por campo).
- **Colunas que mudam entre os anos.** Preço do petróleo: `preco` (2018 a 2020) e `preço` (2021 a 2025); `contrato` até 2023 e `código do campo` em 2024 e 2025; `coluna_7` em 2024 e 2025 só traz notas. Estado: o arquivo de 2016 tem `distrito federal` e ordem diferente. Empilhe com `union_by_name` e junte as duas colunas de preço com `coalesce`.
- **Nomes de município e de campo não são padronizados.** Município: o sufixo da UF (`anadia-al`) aparece de 2022 a 2025 (todas as linhas de 2025); remova `-[a-z]{2}$` antes de ligar entre anos. Há 12 pares de linhas duplicadas por mês para `embu`/`sp` em 2018 (possivelmente dois municípios homônimos abreviados). Campo: minúsculas sem acento até 2018, com acento em parte das linhas de 2019, com iniciais maiúsculas em parte das de 2020 e em todas de 2021 em diante; compare nomes com `lower()` e remoção de acentos.
- **`corrente` com `-1` e `-2`.** Em parte das linhas de petróleo, a coluna traz esses códigos no lugar do nome da corrente, e o preço foi fixado por regra (Resolução ANP nº 874/2022, arts. 5º, 8º e 12); não os trate como nomes.
- **Valores de erro de planilha.** `#REF!` (1 linha de petróleo de 2018 e 1 de municípios de 2019), `#N/D` (13 linhas de 2021 no preço do petróleo, mais `contrato` e `corrente` em alguns campos) e `Área Não Contratada` em `contrato`; descarte antes de converter.
- **Mês errado.** O arquivo de gás natural de 2016 tem um mês com `data` `43344` (2018-09) no lugar de `42614` (2016-09); corrija ou descarte.
- **Participação especial não é mensal e é só até 2024.** Os quatro arquivos cobrem 73 trimestres (competência de 2006-09 a 2024-09, caixa de 2006-11 a 2024-11), não há recorte de 2025 na coleta de 2026-11-15.
- **Chave.** Em `royalties_municipio`, (`data_caixa`, `nome_municipio`, `nome_uf`) repete em 12 casos; por serem seis tabelas, a chave do dataset fica vazia.
- **Dados pessoais.** Não há; só valores por ente federativo, município, campo e corrente.

## Exemplos

Linhas por arquivo de origem do dataset `participacoes_especiais`; as colunas variam de um arquivo para outro, então a leitura une os arquivos pelo nome da coluna (`union_by_name`):

```python
import duckdb

duckdb.sql("""
    SELECT count(*) AS linhas
    FROM read_parquet('lake/anp/participacoes_especiais/**/*.parquet',
                      hive_partitioning = true, union_by_name = true)
""").show()
```

## Referências

- Participações governamentais (dados abertos): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/participacoes-governamentais
- Metadados (.docx): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/pg/metadados.docx
- Royalties, participação especial e preços de referência (ANP): https://www.gov.br/anp/pt-br/assuntos/royalties-e-outras-participacoes/royalties, https://www.gov.br/anp/pt-br/assuntos/royalties-e-outras-participacoes/participacao-especial, https://www.gov.br/anp/pt-br/assuntos/royalties-e-outras-participacoes/preco-de-referencia-do-petroleo e https://www.gov.br/anp/pt-br/assuntos/royalties-e-outras-participacoes/preco-de-referencia-do-gas-natural
