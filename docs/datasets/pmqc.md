---
dataset:
  id: pmqc
  fonte: anp
  titulo: PMQC — Programa de Monitoramento da Qualidade dos Combustíveis (ensaios por amostra)
  resumo: Resultados dos ensaios físico-químicos de amostras de gasolina, etanol e óleo diesel coletadas em postos pela ANP desde 2016, com a conformidade de cada ensaio.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/pmqc-programa-de-monitoramento-da-qualidade-dos-combustiveis
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal, segundo os metadados da ANP; arquivos anuais de 2016 a 2025 (ZIP com um CSV por mês) e mensais em 2026 (publicados em 13/10/2026 pela página oficial)
  cobertura:
    inicio: 2016-02
    fim: 2026-10
  unidade: um ensaio físico-químico de uma amostra coletada num posto, repetido por ponto de coordenada geográfica (`latitude`, `longitude`)
  granularidade:
    espacial: posto revendedor (CNPJ, endereço, município, UF e coordenadas em SIRGAS 2000)
    temporal: data da coleta da amostra (dia)
  formato_bruto: ZIP (anual de 2016 a 2025; mensal em 2026) com um CSV e um JSON por mês; CSV com separador `;`, UTF-8 e CRLF
  lake:
    estado: convertido
    particoes:
    - ano
    - mes
    chave: []
    colunas: 19
  dados_pessoais:
  - coluna: razao_social_posto
    categoria: razão social de pessoa jurídica (posto)
  - coluna: cnpj_posto
    categoria: CNPJ de pessoa jurídica
  - coluna: endereco
    categoria: localização do posto (endereço e coordenadas)
  - coluna: complemento
    categoria: localização do posto (endereço e coordenadas)
  - coluna: nome_bairro
    categoria: localização do posto (endereço e coordenadas)
  - coluna: nome_municipio
    categoria: localização do posto (endereço e coordenadas)
  - coluna: latitude
    categoria: localização do posto (endereço e coordenadas)
  - coluna: longitude
    categoria: localização do posto (endereço e coordenadas)
  eras:
  - desde: '2016'
    mudanca: arquivo anual com um CSV por mês, a partir de fevereiro de 2016; ensaios auxiliares de campo (`Pres. Bar.`, `Temp. da Amostra`, `ME a 15ºC`, `Ponto de Fulgor estimado`) e `Massa Específica a 20ºC` com grau ordinal aparecem em 2016 e 2017 e não na amostra de 2021
  - desde: '2017'
    mudanca: parte das linhas traz `data_coleta` com hora (`2017-07-20 00:00:00`), como também em 2021; o produto `DMA - MGO` aparece em 2016 e 2017
  - desde: '2026'
    mudanca: arquivos mensais (`pmqc_2026_<MM>.zip`); a ANP publicou em outubro de 2026 a versão revisada com abertura integral dos ensaios conformes e não conformes (antes só o "cadastro positivo", amostras julgadas conformes) e passou a documentar a regra de conformidade da amostra
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# PMQC — Programa de Monitoramento da Qualidade dos Combustíveis (ensaios por amostra)

## Resumo

O Programa de Monitoramento da Qualidade dos Combustíveis (PMQC) monitora a conformidade da gasolina, do etanol e do óleo diesel comercializados na revenda, por meio de laboratórios contratados pela ANP. O programa não tem caráter fiscalizatório e não gera autuações: seu objetivo é levantar os indicadores gerais da qualidade dos combustíveis e identificar focos de não conformidade. Os arquivos trazem os resultados integrais das amostras, conformes e não conformes (desde a revisão de outubro de 2026, a abertura integral dos dados). Cada linha é um ensaio de uma amostra, com o posto, o produto, o resultado e a coluna `conforme` por ensaio; atenção, as linhas se repetem por coordenada geográfica (veja Cuidados de uso).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/pmqc` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/pmqc-programa-de-monitoramento-da-qualidade-dos-combustiveis |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal, segundo os metadados da ANP; arquivos anuais de 2016 a 2025 (ZIP com um CSV por mês) e mensais em 2026 (publicados em 13/10/2026 pela página oficial) |
| Cobertura | 2016-02 a 2026-10 |
| Unidade (uma linha) | um ensaio físico-químico de uma amostra coletada num posto, repetido por ponto de coordenada geográfica (`latitude`, `longitude`) |
| Granularidade | espacial: posto revendedor (CNPJ, endereço, município, UF e coordenadas em SIRGAS 2000); temporal: data da coleta da amostra (dia) |
| Formato bruto | ZIP (anual de 2016 a 2025; mensal em 2026) com um CSV e um JSON por mês; CSV com separador `;`, UTF-8 e CRLF |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | — |
| Colunas | 19 |
| Unidades de medida | — |
| Dados pessoais | `razao_social_posto` (razão social de pessoa jurídica (posto)); `cnpj_posto` (CNPJ de pessoa jurídica); `endereco` (localização do posto (endereço e coordenadas)); `complemento` (localização do posto (endereço e coordenadas)); `nome_bairro` (localização do posto (endereço e coordenadas)); `nome_municipio` (localização do posto (endereço e coordenadas)); `latitude` (localização do posto (endereço e coordenadas)); `longitude` (localização do posto (endereço e coordenadas)) |
| Eras | 2016: arquivo anual com um CSV por mês, a partir de fevereiro de 2016; ensaios auxiliares de campo (`Pres. Bar.`, `Temp. da Amostra`, `ME a 15ºC`, `Ponto de Fulgor estimado`) e `Massa Específica a 20ºC` com grau ordinal aparecem em 2016 e 2017 e não na amostra de 2021; 2017: parte das linhas traz `data_coleta` com hora (`2017-07-20 00:00:00`), como também em 2021; o produto `DMA - MGO` aparece em 2016 e 2017; 2026: arquivos mensais (`pmqc_2026_<MM>.zip`); a ANP publicou em outubro de 2026 a versão revisada com abertura integral dos ensaios conformes e não conformes (antes só o "cadastro positivo", amostras julgadas conformes) e passou a documentar a regra de conformidade da amostra |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/pmqc/pmqc_<AAAA>.zip` (2016 a 2025, um ZIP anual) e `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/pmqc/pmqc_2026_<MM>.zip` (2026, um ZIP por mês), 20 entradas de 2016 a 2026-10; a página oficial indica publicação em 13/10/2026 para os arquivos até setembro de 2026.
- Cada ZIP traz um CSV e um JSON por mês (por exemplo, `2016/PMQC_2016_02.csv` e `.json`; o ZIP de 2016 começa em fevereiro); o conversor lê só os CSV, e os JSON não entram no lake. Tamanhos conferidos na amostra (2026-11-15): 2016, 15.421.851 bytes; 2017, 27.420.985; 2021, 15.952.024; 2026-01, 1.156.082; 2026-06, 839.339.
- No bruto, os arquivos se chamam `pmqc-csv_<AAAA>@AAAAMMDD.zip` e `pmqc-csv_2026-<MM>@AAAAMMDD.zip`, em que o sufixo é a data de modificação informada pela fonte ou, se o servidor não informa, a data do download.
- Documentação (versão revisada de outubro de 2026, ANP/SBQ): metadados e "Orientações para análise dos dados abertos do PMQC", ambos documentos Word (https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/pmqc/pmqc-metadados e https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/pmqc/orientacoes-analises-pmqc.docx), mais um tutorial para carregar os dados no Excel (https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/pmqc/pmqc-tutorial.pdf). Dados oriundos do sistema laboratorial (LIMS) da ANP.

## Conteúdo

- **Linha = ensaio × amostra × ponto de coordenada.** A fonte repete cada ensaio de uma amostra para cada ponto de coordenada registrado: no arquivo de setembro de 2017, a amostra 322995 (um posto de Brasília, gasolina aditivada) tem 288 linhas, 18 ensaios por 16 pares `latitude` e `longitude`. Sem as colunas de coordenada, as 4.644.955 linhas da amostra viram 2.194.423 linhas distintas (47%).
- **Dimensão da amostra do lake (37 arquivos mensais).** 230.253 amostras (`codigo_amostra`) coletadas em 34.593 CNPJs de posto, de 2016-02 a 2026-06: 2016 (11 meses), 2017 (12), 2021 (12) e 2026 (janeiro e junho); 42 nomes de ensaio.
- **Produtos.** 3 grupos (Gasolina, Etanol e Óleo Diesel) e 10 valores de `nome_produto`; os mais frequentes são GASOLINA C COMUM (1.564.805 linhas), ETANOL HIDRATADO COMUM (980.878) e ÓLEO DIESEL B S10 - COMUM (840.832).
- **Conformidade.** `conforme` é `Não` em 16.640 linhas (0,36%), que correspondem a 8.055 ensaios distintos; os ensaios com mais `Não` são Teor de Biodiesel (3.885 linhas), Teor de Etanol (1.662), Ponto de Fulgor (1.562) e Teor Alcoólico (1.452). A amostra tem 6.527 amostras com ao menos um ensaio `Não`.
- **Resultado.** Tipo misto: números com ponto decimal, textos qualitativos (`LII`, `Amarelo`, `Incolor`, `Não detectado`) e limites (`<2`, `< 1.5`, `<1.5`, `<0.1`).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2016 | 11 arquivos, de 19 a 19 colunas |
| 2017 | 12 arquivos, de 19 a 19 colunas |
| 2021 | 12 arquivos, de 19 a 19 colunas |
| 2026 | `pmqc-csv-01` (19); `pmqc-csv-06` (19) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/pmqc.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do documento de metadados revisado da ANP (outubro de 2026), que traz também a tabela de tipo de `resultado_ensaio` por ensaio. Os nomes das colunas do lake são os do cabeçalho do CSV, com maiúsculas e acentos (`endereco`, `nome_municipio`).
`data_hora_coleta` é `timestamp`, `latitude` e `longitude` são `float64`, `conforme` é lógico; `codigo_amostra` e `resultado_ensaio` (número e texto na mesma coluna) seguem texto, como as demais.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `data_hora_coleta` | `DataColeta` | data e hora | Instante da coleta da amostra no posto; os arquivos de 2022 em diante trazem a hora em parte das linhas, os demais só a data (meia-noite). | — | 2016-01 a 2026-09 |
| `codigo_amostra` | `IdNumeric` | texto | Identificador numérico da amostra. | — | 2016-01 a 2026-09 |
| `nome_grupo_produto` | `GrupoProduto` | texto | Grupo do produto (gasolina, óleo diesel, etanol). | — | 2016-01 a 2026-09 |
| `nome_produto` | `Produto` | texto | Produto, como a fonte publica. | — | 2016-01 a 2026-09 |
| `razao_social_posto` | `RazaoSocialPosto` | texto | Razão social do posto onde a amostra foi coletada. | — | 2016-01 a 2026-09 |
| `cnpj_posto` | `CnpjPosto` | texto | CNPJ do posto, como a fonte publica (com máscara). | — | 2016-01 a 2026-09 |
| `nome_distribuidora` | `Distribuidora` | texto | Distribuidora (bandeira) do posto, ou BANDEIRA BRANCA. | — | 2016-01 a 2026-09 |
| `endereco` | `Endereço` | texto | Endereço, como a fonte publica. | — | 2016-01 a 2026-09 |
| `complemento` | `Complemento` | texto | Complemento do endereço, como a fonte publica. | — | 2016-01 a 2026-09 |
| `nome_bairro` | `Bairro` | texto | Bairro do endereço, como a fonte publica. | — | 2016-01 a 2026-09 |
| `nome_municipio` | `Município` | texto | Nome do município, como a fonte publica. | — | 2016-01 a 2026-09 |
| `latitude` | `Latitude` | número | Latitude do posto, em graus decimais. | graus | 2016-01 a 2026-09 |
| `longitude` | `Longitude` | número | Longitude do posto, em graus decimais. | graus | 2016-01 a 2026-09 |
| `sigla_uf` | `Uf` | texto | Sigla da unidade da federação. | — | 2016-01 a 2026-09 |
| `nome_regiao_politica` | `RegiaoPolitica` | texto | Região política do posto (Norte, Nordeste, Sudeste, Sul, Centro-Oeste). | — | 2016-01 a 2026-09 |
| `nome_ensaio` | `Ensaio` | texto | Ensaio de qualidade realizado (destilação, aspecto, teor de biodiesel...). | — | 2016-01 a 2026-09 |
| `resultado_ensaio` | `Resultado` | texto | Resultado do ensaio, como a fonte publica: número (com ponto decimal) ou texto (límpido e isento de impurezas, cor...); fica texto porque a mesma coluna mistura os dois. | — | 2016-01 a 2026-09 |
| `unidade_ensaio` | `UnidadeEnsaio` | texto | Unidade do resultado do ensaio. | — | 2016-01 a 2026-09 |
| `conforme` | `Conforme` | lógico | Se o resultado do ensaio está conforme a especificação. | — | 2016-01 a 2026-09 |

## No lake

- Dataset `anp/pmqc`, particionado por `ano` e `mes`; um Parquet por CSV mensal do ZIP, no padrão `ano=<AAAA>/mes=<MM>/pmqc-csv_<AAAA>__pmqc_<AAAA>_<MM>.parquet` (ZIP anual) ou `ano=2026/mes=<MM>/pmqc-csv_2026-<MM>.parquet` (ZIP mensal de 2026).
- As 19 colunas do CSV entram no lake tipadas pelo contrato (`timestamp`, `float64`, lógico e texto); só os JSON do ZIP não entram.

## Cuidados de uso

- **As linhas se repetem por coordenada: deduplique antes de contar.** 53% das linhas da amostra diferem das irmãs só em `latitude` e `longitude` (ver Conteúdo). Para contar ensaios, use `SELECT DISTINCT` sem as colunas de coordenada (ou agregue por `codigo_amostra`, `nome_ensaio`, `resultado_ensaio`); para contar amostras, `count(DISTINCT IdNumeric)`. Os metadados citam apenas replicatas de mesmo `resultado_ensaio`, e não essa repetição por ponto de coordenada.
- **`conforme` vale por ensaio, não por amostra.** Uma amostra só é não conforme se ao menos um ensaio for `Não`, ressalvada a regra dos ensaios complementares do Aspecto para etanol e diesel (documento de orientações da ANP); um `Não` isolado em Aspecto não reprova a amostra. Agregue por `codigo_amostra` antes de contar "amostras reprovadas".
- **Resultado é texto misto.** Não converta cegamente para número: use `try_cast`. Limites (`<2`, `< 1.5`, `<1.5`) e `Não detectado` são valores válidos, e a grafia dos limites varia; há 1.900 linhas com `resultado_ensaio` vazio.
- **Nomes de ensaio mudam de grafia.** `Massa Específica a 20°C` (símbolo de grau) e `Massa Específica a 20ºC` (ordinal) designam o mesmo ensaio, em 2016 e 2017; agrupe os dois.
- **Datas com e sem hora.** `data_coleta` tem 10 caracteres em 2016 e 2026 e, em 2017 e 2021, parte das linhas (36.841 e 42.463) traz `AAAA-MM-DD 00:00:00`; use `CAST(substr(DataColeta, 1, 10) AS DATE)`.
- **Região e localização.** `nome_regiao_politica` grafa `CENTRO OESTE` (sem hífen); `nome_municipio` é `NÃO INFORMADO` em 1.896 linhas e `latitude` e `longitude` faltam em 388.466 (8,4%). Coordenadas em SIRGAS 2000.
- **Regras e teores mudam no tempo.** O teor de etanol na gasolina e o de biodiesel no diesel são definidos pelo CNPE e variam (por exemplo, gasolina C com 30% de etanol anidro a partir de agosto de 2025, e biodiesel acima de 10% no diesel recente); compare o resultado com a data de coleta e a resolução da ANP vigente (RANP nº 807/2020 para gasolina, nº 907/2022 para etanol e nº 968/2024 para diesel).
- **Resumo do que a amostra não cobre.** O lake tem só 37 dos 125 meses do período de 2016 a 2026-10 (amostra); a série completa pode ter outras grafias e coberturas de ensaio.
- **Dados pessoais.** Há razão social, CNPJ, endereço e coordenadas de postos revendedores (pessoas jurídicas); em empresas individuais a razão social pode trazer o nome do titular.

## Exemplos

Número de amostras e de amostras com algum ensaio não conforme por grupo de produto em 2021, com as linhas repetidas por coordenada já eliminadas:

```python
import duckdb

duckdb.sql("""
    WITH ensaios AS (
        SELECT DISTINCT * EXCLUDE (latitude, longitude)
        FROM read_parquet('lake/anp/pmqc/**/*.parquet', hive_partitioning = true, union_by_name = true)
        WHERE ano = 2021
    )
    SELECT nome_grupo_produto,
           count(DISTINCT codigo_amostra) AS amostras,
           count(DISTINCT codigo_amostra) FILTER (WHERE NOT conforme) AS com_ensaio_nao_conforme
    FROM ensaios
    GROUP BY nome_grupo_produto
    ORDER BY nome_grupo_produto
""").show()
```

## Referências

- Página oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/pmqc-programa-de-monitoramento-da-qualidade-dos-combustiveis
- Metadados (Word, versão de outubro de 2026): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/pmqc/pmqc-metadados
- Orientações para análise dos dados abertos do PMQC (Word): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/pmqc/orientacoes-analises-pmqc.docx
- Resoluções ANP nº 807/2020 (gasolina), nº 907/2022 (etanol) e nº 968/2024 (diesel), citadas nos documentos de orientações.
