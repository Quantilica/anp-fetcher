---
dataset:
  id: producao-mar
  fonte: anp
  titulo: Produção de petróleo e gás natural em mar, por poço e mês
  resumo: Produção e injeção mensais por poço marítimo no Brasil, de 1954 em diante, em 18 arquivos históricos e anuais da ANP.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao
  licenca: Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal na fonte (o arquivo corrente é atualizado a cada mês, com defasagem de dois meses após o mês de produção); os arquivos são publicados por trimestre (2016 em diante), semestre, ano ou faixa de anos
  cobertura:
    inicio: 1954-12
    fim: em-curso
  unidade: 'um poço marítimo em um mês de referência: uma linha de produção ou de injeção, com os volumes do mês'
  granularidade:
    espacial: poço (nome ANP), com campo, bacia, estado e instalação; ambiente mar
    temporal: mês de referência (`competencia`, MM/AAAA)
  formato_bruto: CSV (UTF-8 com BOM ou, no arquivo de 2019 em mar, Latin-1), separado por vírgula, com decimal em vírgula e CRLF
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 21
  unidades_de_medida:
    producao_oleo: m³ por mês
    producao_condensado: m³ por mês
    producao_agua: m³ por mês
    injecao_agua_recuperacao_secundaria: m³ por mês
    injecao_agua_descarte: m³ por mês
    injecao_polimeros: m³ por mês
    injecao_outros_fluidos: m³ por mês
    producao_gas_associado: mil m³ por mês
    producao_gas_nao_associado: mil m³ por mês
    injecao_gas: mil m³ por mês
    injecao_gas_carbonico: mil m³ por mês
    injecao_nitrogenio: mil m³ por mês
    injecao_vapor_agua: t por mês
  dados_pessoais: nenhum
  eras:
  - desde: '1954'
    mudanca: arquivos plurianuais (1941-1979 a 2016-2018) e anuais (2019 a 2021) com cabeçalho `ano`, `competencia`, ... sem colchetes; o de 1941-1979 não informa a instalação
  - desde: '2019'
    mudanca: o arquivo de 2019 está em Latin-1, e os de 2019 e 2020 trazem a maior parte das linhas inteiras entre aspas (veja Cuidados de uso)
  - desde: '2022'
    mudanca: os cabeçalhos passam a vir entre colchetes (`[Ano]`, `[Mês/Ano]`, ...) nos arquivos de 2022 a 2026; `ambiente` passa de `Mar` a `MAR`
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Produção de petróleo e gás natural em mar, por poço e mês

## Resumo

Produção mensal de petróleo, condensado, gás natural e água, e injeção de fluidos, por poço marítimos no Brasil, com campo, bacia, estado e instalação. Cada linha é um poço em um mês (produção ou injeção). Os volumes vêm dos Boletins Mensais de Produção que as operadoras enviam à ANP, extraídos do SIGEP e do Do Poço ao Posto, e cobrem de meados do século XX até o mês corrente. Os arquivos mais recentes são trimestrais, os do começo dos anos 2000 semestrais e os históricos plurianuais.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/producao-mar` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao |
| Licença | Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal na fonte (o arquivo corrente é atualizado a cada mês, com defasagem de dois meses após o mês de produção); os arquivos são publicados por trimestre (2016 em diante), semestre, ano ou faixa de anos |
| Cobertura | 1954-12 a em-curso |
| Unidade (uma linha) | um poço marítimo em um mês de referência: uma linha de produção ou de injeção, com os volumes do mês |
| Granularidade | espacial: poço (nome ANP), com campo, bacia, estado e instalação; ambiente mar; temporal: mês de referência (`competencia`, MM/AAAA) |
| Formato bruto | CSV (UTF-8 com BOM ou, no arquivo de 2019 em mar, Latin-1), separado por vírgula, com decimal em vírgula e CRLF |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 21 |
| Unidades de medida | `producao_oleo`: m³ por mês; `producao_condensado`: m³ por mês; `producao_agua`: m³ por mês; `injecao_agua_recuperacao_secundaria`: m³ por mês; `injecao_agua_descarte`: m³ por mês; `injecao_polimeros`: m³ por mês; `injecao_outros_fluidos`: m³ por mês; `producao_gas_associado`: mil m³ por mês; `producao_gas_nao_associado`: mil m³ por mês; `injecao_gas`: mil m³ por mês; `injecao_gas_carbonico`: mil m³ por mês; `injecao_nitrogenio`: mil m³ por mês; `injecao_vapor_agua`: t por mês |
| Dados pessoais | nenhum |
| Eras | 1954: arquivos plurianuais (1941-1979 a 2016-2018) e anuais (2019 a 2021) com cabeçalho `ano`, `competencia`, ... sem colchetes; o de 1941-1979 não informa a instalação; 2019: o arquivo de 2019 está em Latin-1, e os de 2019 e 2020 trazem a maior parte das linhas inteiras entre aspas (veja Cuidados de uso); 2022: os cabeçalhos passam a vir entre colchetes (`[Ano]`, `[Mês/Ano]`, ...) nos arquivos de 2022 a 2026; `ambiente` passa de `Mar` a `MAR` |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa 18 CSV de `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-fase-de-desenvolvimento-e-producao/arquivos-producao-de-petroleo-e-gas-natural-nacional/pm/`: um por ano de 2019 a 2026 (`producao-mar-<ano>.csv`; o de 2024 se chama `producao_por_poco_2024.csv`) e dez históricos plurianuais (`producao-mar-1941-1979.csv`, `1980-1988`, `1989-1993`, `1994-1997`, `1998-2000`, `2001-2004`, `2005-2009`, `2010-2012`, `2013-2015` e `2016-2018`). A ANP marcou a seção "Produção em mar" como atualizada em 3/11/2026.
- Fonte do dado, segundo o metadado "Produção poço - MAR" (criado em junho de 2026): ANP/SDP (Superintendência de Desenvolvimento e Produção), a partir do SIGEP e do Do Poço ao Posto, em Power BI; atualização mensal; contato demandas_sdp@anp.gov.br. Os BMPs (Boletins Mensais de Produção) são a origem dos volumes (Decreto nº 2.705/1998, citado nos metadados dos conjuntos por estado).
- **Mesma fonte do dataset `producao-fdp-mar`:** o catálogo tem os mesmos 18 URLs sob os dois grupos (`producao-mar` na lista de dados abertos e `producao-fdp-mar` na da fase de desenvolvimento e produção); a diferença é só o esquema de partições no lake. Veja Cuidados de uso.
- No bruto, o arquivo é `producao-mar/producao-mar-<período>@AAAAMMDD.csv`, em que o sufixo é a data da coleta (o servidor não informa a data de modificação). Tamanhos conferidos em 2026-11-15: de 1,8 MB (2023) a 6,5 MB (1941-1979).

## Conteúdo

- **Um poço em um mês.** Cada linha traz a produção (óleo, condensado, gás associado e não associado, água) ou a injeção (gás, água, CO2, nitrogênio, vapor, polímeros, outros) de um poço marítimo, com campo, bacia, estado e instalação de destino.
- **Séries.** O primeiro arquivo (1941-1979) começa em dezembro de 1954 na amostra (301 meses, até 12/1979); os plurianuais seguintes cobrem 1980 a 2018 em faixas de 3 a 9 anos e os anuais, 2019 a 2026. Contagens de linhas na amostra: 61.295 (1941-1979), 28.095 (1998-2000), 38.758 (2013-2015), 22.173 (2019), 21.815 (2020) e 14.824 (2023).
- **Poços e campos.** Em 2023 a amostra tem 1.013 poços em 75 campos de 8 bacias (Alagoas a Sergipe), com `ambiente` sempre `MAR`.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `producao-mar` (21); `producao-mar` (21); `producao-mar` (21); `producao-mar` (21); `producao-mar` (21); `producao-mar` (21) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/producao-mar.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados `.docx` da ANP "Produção poço - MAR" (criados em junho de 2026), um por ambiente, com colunas idênticas; a observação sobre as unidades e as grafias vem da amostra do lake (2026-11-15).
Os metadados descrevem a era mais nova, dos nomes sem colchetes, que é o nome que o lake guarda (a fonte escreve os nomes entre colchetes nos arquivos de 2022 em diante; o conversor os tira). O metadado diz que o ano é número e o mês/ano é data MM/AAAA; no lake todas as colunas são texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` / `ano_dado` | inteiro | Ano de referência da produção. | — | — |
| `competencia` | `Mês/Ano` | data | Mês de referência da produção (primeiro dia do mês); a fonte grava MM/AAAA e, em parte dos arquivos recentes, mmm/AAAA (out/2025). | — | — |
| `nome_uf` | `Estado` | texto | Nome da unidade da federação onde fica o poço, como a fonte publica (Bahia, Rio de Janeiro...). | — | — |
| `nome_bacia` | `Bacia` | texto | Nome da bacia sedimentar do poço. | — | — |
| `nome_campo` | `Campo` | texto | Nome do campo de produção do poço. | — | — |
| `nome_poco` | `Poço` | texto | Nome (código) do poço na ANP, no padrão 7-ABC-12-UF. | — | — |
| `ambiente` | `Ambiente` | texto | Ambiente do poço: Mar ou Terra. | — | — |
| `nome_instalacao` | `Instalação` | texto | Nome da instalação a que o poço está ligado (plataforma, estação de coleta), ou Não Informado. | — | — |
| `producao_oleo` | `Produção de Óleo (m³)` | número | Volume de óleo produzido no mês. | m³ | — |
| `producao_condensado` | `Produção de Condensado (m³)` | número | Volume de condensado produzido no mês. | m³ | — |
| `producao_gas_associado` | `Produção de Gás Associado (Mm³)` | número | Volume de gás natural associado produzido no mês. | Mm³ | — |
| `producao_gas_nao_associado` | `Produção de Gás Não Associado (Mm³)` | número | Volume de gás natural não associado produzido no mês. | Mm³ | — |
| `producao_agua` | `Produção de Água (m³)` | número | Volume de água produzida no mês. | m³ | — |
| `injecao_gas` | `Injeção de Gás (Mm³)` | número | Volume de gás injetado no mês. | Mm³ | — |
| `injecao_agua_recuperacao_secundaria` | `Injeção de Água para Recuperação Secundária (m³)` | número | Volume de água injetada no mês para recuperação secundária. | m³ | — |
| `injecao_agua_descarte` | `Injeção de Água para Descarte (m³)` | número | Volume de água injetada no mês para descarte. | m³ | — |
| `injecao_gas_carbonico` | `Injeção de Gás Carbônico (Mm³)` | número | Volume de gás carbônico injetado no mês. | Mm³ | — |
| `injecao_nitrogenio` | `Injeção de Nitrogênio (Mm³)` | número | Volume de nitrogênio injetado no mês. | Mm³ | — |
| `injecao_vapor_agua` | `Injeção de Vapor de Água (t)` | número | Massa de vapor de água injetada no mês. | t | — |
| `injecao_polimeros` | `Injeção de Polímeros (m³)` | número | Volume de polímeros injetado no mês. | m³ | — |
| `injecao_outros_fluidos` | `Injeção de Outros Fluidos (m³)` | número | Volume de outros fluidos injetado no mês. | m³ | — |

## No lake

- Dataset `anp/producao-mar`, sem partições: um Parquet por CSV, no padrão `producao-mar-<período>.parquet` (`producao-mar-1941-1979.parquet`, `producao-mar-2019.parquet`...). O ano do dado está em `competencia`; as colunas `ano` e `competencia` existem no lake.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).

## Cuidados de uso

- **Valores em texto, com vírgula decimal e, em arquivos recentes, ponto de milhar.** Todas as colunas são texto: `1234,567` precisa de `replace(',', '.')` e cast antes de somar. No arquivo do 1º trimestre de 2026 da amostra (`producao-fdp-terra`), valores a partir de mil vêm com ponto de milhar (`2.229,59`, em 6.628 linhas de água, por exemplo); nos arquivos de 2025 e anteriores da amostra não há ponto algum. Tire o ponto de milhar antes de trocar a vírgula (`replace(replace(x, '.', ''), ',', '.')`), mas só nos arquivos que o usam.
- **Valores negativos.** Há três linhas de produção de água negativa (por exemplo `-0,0268`) no arquivo de 2013 a 2015 de mar da amostra; a fonte não explica.
- **Uma linha por poço, mês e tipo de registro, sem chave.** Em 2023 (amostra de `producao-mar` com 14.824 linhas), `(mês, poço)` aparece em 9.574 pares distintos: as linhas de produção (colunas `Produção...` preenchidas) e as de injeção (colunas `Injeção...` preenchidas) ficam em registros separados, e só 20 linhas têm os dois grupos preenchidos. Por isso a chave do dataset fica vazia; some por poço e mês antes de ligar a outras tabelas.
- **Ausente é diferente de zero.** Em linhas de produção, as colunas de injeção vêm vazias (e vice-versa); `0` é um volume informado. Nos arquivos históricos (1941 a 1979) todas as colunas de injeção estão vazias.
- **Unidades.** `(m³)` é metro cúbico e `(Mm³)` é mil metros cúbicos (milhares de m³), a notação da ANP; gás e líquidos não estão na mesma unidade. O volume é do mês de referência, não uma vazão diária.
- **Defeito do arquivo de origem: linhas inteiras entre aspas.** Em alguns CSV, a maioria das linhas de dados vem com a linha toda dentro de aspas (por exemplo `"2019,01/2019,Alagoas,Alagoas,PARU,..."`), e o leitor do conversor as trata como um único campo. Nas amostras: `producao-mar-2019` (15.155 de 22.173 linhas) e `producao-mar-2020`, e em terra o arquivo trimestral de 2021. Nos datasets sem a coluna `ano` essas linhas viram linhas totalmente vazias; em `producao-mar`, a linha inteira fica dentro da coluna `ano`. Os volumes dessas linhas se perdem no lake. Conferido só nas amostras.
- **Colchetes nos cabeçalhos de 2022 em diante.** A fonte escreve os nomes entre colchetes (`[Ano]`, `[Mês/Ano]`, `[Poço]`...) nos arquivos de 2022 em diante. Desde a versão 2.14.0 o conversor tira os colchetes, e o campo é uma coluna só no lake (`nome_poco`). Um lake construído com uma versão anterior tem as duas grafias (`nome_poco` e `[Poço]`); reconstruí-lo resolve.
- **Duplicata no lake.** `producao-mar` e `producao-fdp-mar` convertem os mesmos 18 arquivos de origem; empilhar os dois dobra os volumes. Use um dos dois (o `producao-fdp-mar` tem a partição `ano`, mas, nos arquivos plurianuais, ela é o último ano da faixa, não o ano do dado).
- **Sem instalação nos arquivos antigos.** No arquivo de 1941-1979, `nome_instalacao` vale `Não Informado` em todas as linhas e as colunas de injeção estão vazias.
- **`ambiente` em duas grafias.** `Mar` nos arquivos até 2021 e `MAR` de 2022 em diante; use `upper()`.
- **Dados pessoais.** Não há dados pessoais: nomes de poços, campos e instalações, sem dados de pessoas.

## Exemplos

Produção mensal de óleo e de gás associado por bacia, no arquivo trimestral mais recente da amostra (os valores vêm em texto, com vírgula decimal):

```python
import duckdb

duckdb.sql("""
    SELECT "Bacia" AS bacia,
           round(sum(replace("Produção de Óleo (m³)", ',', '.')::DOUBLE)) AS oleo_m3,
           round(sum(replace("Produção de Gás Associado (Mm³)", ',', '.')::DOUBLE)) AS gas_associado_mil_m3,
           count(DISTINCT "Poço") AS pocos
    FROM read_parquet('lake/anp/producao-mar/producao-mar-2023.parquet')
    WHERE "Mês/Ano" = '12/2023' AND "Produção de Óleo (m³)" IS NOT NULL
    GROUP BY 1
    ORDER BY oleo_m3 DESC
""").show()
```

## Referências

- Produção de petróleo e gás natural, fase de desenvolvimento e produção (dados abertos): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao
- Metadados (.docx) "Produção poço - MAR": https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-fase-de-desenvolvimento-e-producao/arquivos-producao-de-petroleo-e-gas-natural-nacional/metadados-mar.docx
