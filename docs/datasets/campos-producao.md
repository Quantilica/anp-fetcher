---
dataset:
  id: campos-producao
  fonte: anp
  titulo: Campos em desenvolvimento e produção — cadastro, concessionários, devolvidos e vértices
  resumo: 'Cadastro dos campos de petróleo e gás natural em desenvolvimento e produção no Brasil, em quatro tabelas: campos, concessionários por campo, campos devolvidos e vértices dos polígonos.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao
  licenca: Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal, segundo o metadado da ANP; cada arquivo é um retrato do cadastro na data da coleta (2026-11-15), sem histórico
  cobertura:
    inicio: '1941'
    fim: em-curso
  unidade: 'depende da tabela: um campo (`campos-producao`); um concessionário em um campo (`campos-producao-concessionarios`); um campo devolvido (`campos-producao-devolvidos`); um vértice do polígono de um campo (`campos-producao-vertices`)'
  granularidade:
    espacial: campo de produção (código do campo), com bacia, estado e ambiente (terra ou mar); os vértices dão o polígono do campo
    temporal: 'sem série temporal: datas de assinatura do contrato, início e término da produção são atributos do campo; os devolvidos trazem o mês da última produção'
  formato_bruto: quatro CSV em UTF-8 com marca de ordem de bytes (BOM), separados por vírgula
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 23
  unidades_de_medida:
    percentual_participacao: '%'
    numero_vertice: adimensional (ordem do vértice)
    latitude: graus decimais (datum não declarado pela fonte; lida de graus, minutos e segundos)
    longitude: graus decimais (datum não declarado pela fonte; lida de graus, minutos e segundos)
  dados_pessoais:
  - coluna: razao_social_concessionario
    categoria: razão social e CNPJ de pessoa jurídica (empresa concessionária)
  - coluna: cnpj
    categoria: razão social e CNPJ de pessoa jurídica (empresa concessionária)
  - coluna: nome_operador
    categoria: nome de empresa operadora (pessoa jurídica) ou indicador de operador
  eras:
  - desde: '2026'
    mudanca: layout dos quatro CSV na coleta de 2026-11-15; o metadado da ANP (criado em junho de 2026) descreve as mesmas colunas, e o fetcher só guarda a versão corrente de cada arquivo
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Campos em desenvolvimento e produção — cadastro, concessionários, devolvidos e vértices

## Resumo

Quatro tabelas cadastrais da fase de desenvolvimento e produção publicadas pela ANP: a relação dos campos (contrato, operador, situação e datas), os concessionários de cada campo com a participação no contrato, os campos devolvidos à ANP e as coordenadas dos vértices que delimitam as áreas dos campos. Cada tabela é um retrato do momento da coleta, não uma série histórica: o arquivo é substituído a cada atualização (mensal, segundo a ANP). Os dados vêm do SIGEP e do sistema Do Poço ao Posto, e as quatro tabelas se ligam por `codigo_campo`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/campos-producao` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao |
| Licença | Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal, segundo o metadado da ANP; cada arquivo é um retrato do cadastro na data da coleta (2026-11-15), sem histórico |
| Cobertura | 1941 a em-curso |
| Unidade (uma linha) | depende da tabela: um campo (`campos-producao`); um concessionário em um campo (`campos-producao-concessionarios`); um campo devolvido (`campos-producao-devolvidos`); um vértice do polígono de um campo (`campos-producao-vertices`) |
| Granularidade | espacial: campo de produção (código do campo), com bacia, estado e ambiente (terra ou mar); os vértices dão o polígono do campo; temporal: sem série temporal: datas de assinatura do contrato, início e término da produção são atributos do campo; os devolvidos trazem o mês da última produção |
| Formato bruto | quatro CSV em UTF-8 com marca de ordem de bytes (BOM), separados por vírgula |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 23 |
| Unidades de medida | `percentual_participacao`: %; `numero_vertice`: adimensional (ordem do vértice); `latitude`: graus decimais (datum não declarado pela fonte; lida de graus, minutos e segundos); `longitude`: graus decimais (datum não declarado pela fonte; lida de graus, minutos e segundos) |
| Dados pessoais | `razao_social_concessionario` (razão social e CNPJ de pessoa jurídica (empresa concessionária)); `cnpj` (razão social e CNPJ de pessoa jurídica (empresa concessionária)); `nome_operador` (nome de empresa operadora (pessoa jurídica) ou indicador de operador) |
| Eras | 2026: layout dos quatro CSV na coleta de 2026-11-15; o metadado da ANP (criado em junho de 2026) descreve as mesmas colunas, e o fetcher só guarda a versão corrente de cada arquivo |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- Quatro arquivos CSV na página de dados abertos da fase de desenvolvimento e produção da ANP, subseção de informações sobre campos, em `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-fase-de-desenvolvimento-e-producao/informacoes-sobre-campos/`: `extracao-campo.csv` (61.784 bytes), `extracao-campo-concessionarios.csv` (62.503), `extracao-campo-devolvido.csv` (7.580) e `extracao-vertices.csv` (918.602). Tamanhos conferidos na coleta de 2026-11-15.
- Fonte do dado, segundo os metadados: ANP/SDP (Superintendência de Desenvolvimento e Produção), a partir do SIGEP e do Do Poço ao Posto, com relatórios elaborados em Power BI; contato demandas_sdp@anp.gov.br. Metadados em `.docx` (criados em junho de 2026) um para cada tabela, na mesma página.
- O servidor da ANP não informa a data de modificação dos arquivos (`Last-Modified` ausente); o sufixo `@AAAAMMDD` do bruto é a data da coleta.

## Conteúdo

- **`campos-producao` (444 campos na amostra):** um campo por linha, com contrato (nome e número), rodada de origem, operador, situação e datas. Situações: `Produção` (305), `Em Devolução` (78), `Desenvolvimento` (41) e `Em devolução, licitado` (20).
- **`campos-producao-concessionarios` (536 linhas):** um concessionário por campo, com razão social, CNPJ, participação percentual e indicador de operador (`S`/`N`). Repete os atributos do campo (nome, bacia, ambiente, estado, rodada e situação).
- **`campos-producao-devolvidos` (150 linhas):** campos devolvidos (`Devolvido`) ou em devolução (`Em Devolução`), com o mês do último Boletim Mensal de Produção, quando há. 78 dos 150 códigos também estão em `campos-producao`.
- **`campos-producao-vertices` (9.765 linhas):** coordenadas dos vértices dos polígonos de 460 campos (444 deles são os de `campos-producao`), em `latitude` e `longitude` (graus decimais, lidos dos graus, minutos e segundos com dois-pontos que a fonte publica, como `-21:20:01,787`). Inclui áreas com nome técnico, como `AnC_Jubarte_Sudoeste`.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `campos-producao-concessionarios` (11); `campos-producao-devolvidos` (6); `campos-producao-vertices` (8); `campos-producao` (15) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/campos-producao.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados `.docx` da ANP de cada tabela (títulos "Campos", "Campos Devolvidos", "Campos por Concessionários" e "Lista de coordenadas de vértices de áreas na fase de produção"); as observações sobre o conteúdo observado vêm da amostra do lake (2026-11-15). Os metadados dão `codigo_campo`, `numero_contrato` e `cnpj` como número, mas o lake os guarda como texto.
A coluna *Arquivos* diz em quais tabelas a coluna aparece.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_campo` | `CODIGO_CAMPO` | texto | Código do campo na ANP. | — | — |
| `nome_campo` | `CAMPO` | texto | Nome do campo de produção, como a fonte publica. | — | — |
| `nome_bacia` | `BACIA` | texto | Nome da bacia sedimentar, como a fonte publica. | — | — |
| `ambiente` | `AMBIENTE` | texto | Ambiente (mar ou terra), como a fonte publica. | — | — |
| `nome_uf` | `ESTADO` | texto | Nome da unidade da federação, como a fonte publica. | — | — |
| `nome_rodada` | `RODADA` | texto | Rodada de licitações a que o bloco ou o campo pertence, como a fonte publica. | — | — |
| `situacao` | `SITUACAO` | texto | Situação do campo (produção, em devolução, devolvido, desenvolvimento). | — | — |
| `razao_social_concessionario` | `RAZAO_SOCIAL/CONCESSIONARIO` | texto | Razão social do concessionário. | — | — |
| `cnpj` | `CNPJ` | texto | CNPJ, como a fonte publica (com ou sem máscara conforme o arquivo; a máscara não é removida). | — | — |
| `percentual_participacao` | `PARTICIPACAO (%)` | número | Participação do concessionário no campo. | % | — |
| `nome_operador` | `OPERADOR` | texto | Operador do campo: nome da empresa operadora (no arquivo de campos); na tabela de concessionários a coluna traz S para o concessionário que é o operador. | — | — |
| `ultimo_mes_producao` | `ULTIMO_MES_PRODUCAO` | data | Último mês com produção do campo (primeiro dia do mês). | — | — |
| `numero_vertice` | `NUM_VERTICE` | inteiro | Número do vértice do polígono do campo; cada campo tem uma linha por vértice e por concessionário. | — | — |
| `latitude` | `LATITUDE` | número | Latitude do vértice do polígono do campo, em graus decimais (datum não declarado; sul negativo), lida da coordenada em graus, minutos e segundos com dois-pontos que a fonte publica (-21:20:01,787). Um valor fora desse formato ficaria nulo e contaria em cast_nulls. A fonte não declara o datum; pelas demais tabelas da ANP é provavelmente SIRGAS 2000. | graus | — |
| `longitude` | `LONGITUDE` | número | Longitude do vértice do polígono do campo, em graus decimais (datum não declarado; oeste negativo), lida da coordenada em graus, minutos e segundos com dois-pontos que a fonte publica (-39:37:22,012). Um valor fora desse formato ficaria nulo e contaria em cast_nulls. A fonte não declara o datum; pelas demais tabelas da ANP é provavelmente SIRGAS 2000. | graus | — |
| `sigla_campo` | `SIGLA_CAMPO` | texto | Sigla do campo. | — | — |
| `nome_contrato` | `NOME_CONTRATO` | texto | Nome do contrato (identificação curta, por exemplo BC-60). | — | — |
| `numero_contrato` | `NUMERO_CONTRATO` | texto | Número do contrato, como a fonte publica. | — | — |
| `situacao_campo` | `SITUACAO_CAMPO` | texto | Situação do campo (produção, desenvolvimento, em devolução...). | — | — |
| `data_assinatura` | `DATA_ASSINATURA` | data | Data de assinatura do contrato. | — | — |
| `data_termino_fase` | `TERMINO_FASE` | data | Data de término da fase do contrato. | — | — |
| `data_inicio_producao` | `DATA_INICIO_PRODUCAO` | data | Data de início da produção do campo. | — | — |
| `ano_termino_producao` | `DATA_TERMINO_PRODUCAO` | inteiro | Ano de término da produção previsto no contrato; a fonte grava só o ano, sob o nome DATA_TERMINO_PRODUCAO. | — | — |

## No lake

- Dataset `anp/campos-producao`, sem partição: um Parquet por tabela, `campos-producao.parquet`, `campos-producao-concessionarios.parquet`, `campos-producao-devolvidos.parquet` e `campos-producao-vertices.parquet`.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).

## Cuidados de uso

- **Retrato, não histórico.** Cada arquivo substitui o anterior; um campo que sai da lista (devolvido, por exemplo) deixa de aparecer em `campos-producao`. Para a evolução, compare as coletas guardadas no bruto.
- **`nome_uf` vazio.** Aparece vazio em 3 campos de `campos-producao` e em 3 linhas de concessionários da amostra (campos em terra novos, como `URUBU-REI LESTE`).
- **`ano_termino_producao` é só o ano.** O metadado fala em "data da previsão de término", mas os valores vão de 2006 a 2072, sem dia e mês; `data_termino_fase` e as demais datas vêm como `DD/MM/AAAA`. O contrato as lê como `date`; só `ano_termino_producao` é inteiro.
- **Grafias diferentes entre tabelas.** `ambiente` é `Mar`/`Terra` em campos e concessionários e `MAR`/`TERRA` em devolvidos e vértices; padronize com `upper()` antes de juntar. Os nomes de campo se repetem (429 nomes para 444 códigos): ligue as tabelas por `codigo_campo`, nunca por `nome_campo`.
- **Campos devolvidos sem produção informada.** `ultimo_mes_producao` está nulo em 51 dos 150 devolvidos; a coluna é `date` (a fonte escreve `MM/AAAA`, e o lake grava o primeiro dia do mês), então mínimos e máximos já saem na ordem do calendário.
- **Participação com vírgula decimal na fonte.** `percentual_participacao` vem como `05,00` e é `float64`. A soma por campo não foi conferida contra 100.
- **Operador em vértices.** `nome_operador` está vazio em parte dos vértices (146 de 9.765), em geral de áreas com nome técnico (`AnC_...`) ou campos sem operador cadastrado.
- **Unicidade (conferida na amostra).** `codigo_campo` é único em `campos-producao` e em `campos-producao-devolvidos`; `(CODIGO_CAMPO, CNPJ)` é único nos concessionários e `(CODIGO_CAMPO, NUM_VERTICE)` nos vértices. Por serem quatro tabelas, a chave do dataset fica vazia.
- **Dados pessoais.** Razão social e CNPJ de empresas concessionárias são dados de pessoas jurídicas, públicos; não há pessoa física.

## Exemplos

Participação do operador em cada campo em produção, ligando o cadastro aos concessionários (a participação é `float64`, lida da vírgula decimal da fonte):

```python
import duckdb

duckdb.sql("""
    SELECT c.codigo_campo, c.nome_campo, c.nome_bacia, k."razao_social_concessionario" AS operador,
           k."percentual_participacao" AS participacao_pct
    FROM read_parquet('lake/anp/campos-producao/campos-producao.parquet') c
    JOIN read_parquet('lake/anp/campos-producao/campos-producao-concessionarios.parquet') k
      ON k.codigo_campo = c.codigo_campo AND k.nome_operador = 'S'
    WHERE c.situacao_campo = 'Produção'
    ORDER BY participacao_pct DESC, c.nome_campo
    LIMIT 10
""").show()
```

Caixa envolvente dos vértices dos polígonos de cada campo (`latitude` e `longitude` são `float64`, em graus decimais):

```python
import duckdb

duckdb.sql("""
    SELECT codigo_campo, nome_campo, count(*) AS vertices,
           min(latitude) AS lat_min, max(latitude) AS lat_max,
           min(longitude) AS lon_min, max(longitude) AS lon_max
    FROM read_parquet('lake/anp/campos-producao/campos-producao-vertices.parquet')
    GROUP BY codigo_campo, nome_campo
    ORDER BY vertices DESC
    LIMIT 10
""").show()
```

## Referências

- Fase de desenvolvimento e produção (dados abertos): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao
- Metadados (.docx) de campos, campos devolvidos, concessionários e vértices: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-fase-de-desenvolvimento-e-producao/informacoes-sobre-campos/metadados-campos.docx (e os demais na mesma pasta)
