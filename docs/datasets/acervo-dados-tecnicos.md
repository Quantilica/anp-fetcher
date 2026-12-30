---
dataset:
  id: acervo-dados-tecnicos
  fonte: anp
  titulo: Acervo de dados técnicos (BDEP)
  resumo: 'Listagens do acervo de dados técnicos da ANP: programas geofísicos, dados e levantamentos geoquímicos, estudos, dados do PROMAR e poços e sísmicas que se tornaram públicos a cada ano.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/acervo-de-dados-tecnicos
  licenca: Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: 'varia por tabela: «conforme a demanda» para programas geofísicos, geoquímica, estudos e PROMAR; anual para as listagens públicas desde 2023; série histórica, sem atualização salvo correções, para 2019 a 2022'
  cobertura:
    inicio: '1961'
    fim: '2026'
  unidade: 'uma entrada do acervo: um programa geofísico, um dado ou levantamento geoquímico, um estudo, um item do PROMAR, um poço ou um levantamento sísmico (conforme a tabela)'
  granularidade:
    espacial: bacia sedimentar, bloco, campo, estado; coordenadas latitude e longitude nos dados geoquímicos e poços
    temporal: 'data de aquisição (programas: de 1961 a 2026-07 no arquivo; levantamentos geoquímicos: de 1999 a 2020), ano de conclusão (estudos) e ano em que o dado se tornou público (listagens de 2019 a 2023)'
  formato_bruto: 15 CSV, separador ponto e vírgula, UTF-8 com BOM ou UTF-16, uma linha de cabeçalho; metadados em PDF por tabela
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 115
  unidades_de_medida:
    profundidade_topo: m (metros)
    profundidade_base: m (metros)
    latitude: graus decimais
    longitude: graus decimais
    tamanho: GB (gigabytes)
    volume_dados: MB (megabytes)
    latitude_base: graus decimais
    longitude_base: graus decimais
    profundidade_vertical: m (metros)
    profundidade_sondador: m (metros)
    profundidade_medida: m (metros)
    altura_mesa_rotativa: m (metros)
    cota_altimetrica: m (metros)
    lamina_dagua: m (metros)
  dados_pessoais:
  - coluna: nome_operador
    categoria: nome de empresa (pessoa jurídica) operadora, contratada ou responsável pelo estudo
  - coluna: nome_empresa
    categoria: nome de empresa (pessoa jurídica) operadora, contratada ou responsável pelo estudo
  - coluna: nome_empresa_aquisicao_dados
    categoria: nome de empresa (pessoa jurídica) operadora, contratada ou responsável pelo estudo
  - coluna: nome_operadora
    categoria: nome de empresa (pessoa jurídica) operadora, contratada ou responsável pelo estudo
  eras:
  - desde: '2019'
    mudanca: listagens de poços públicos de 2019 a 2021 com `data_hora_inicio`, `data_hora_termino` e `data_hora_conclusao` com hora (`dd/mm/aaaa 00:00`) e `tipo` em texto; só o arquivo de 2019 tem `titularidade`
  - desde: '2022'
    mudanca: 'poços públicos de 2022 e 2023: datas sem hora; `tipo` passa a trazer o código da categoria (`7`, `8`, `9`, `1`) em vez do texto'
  - desde: '2023'
    mudanca: 'poços públicos de 2023: entra `atingiu_pre_sal`; sísmicos públicos de 2023 passam a ter a estrutura dos programas geofísicos (15 colunas)'
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Acervo de dados técnicos (BDEP)

## Resumo

O acervo de dados técnicos da ANP, armazenado no BDEP (Banco de Dados de Exploração e Produção), reúne dados de poços, dados sísmicos e não sísmicos, levantamentos geoquímicos, estudos de interpretação e seus relatórios. A página dos dados abertos publica só as informações sobre os dados (metadados do acervo), não os dados em si. Os dados técnicos se tornam públicos ao fim de um período de sigilo, de dois a dez anos conforme o tipo, e desde 2019 a ANP publica a cada ano as listagens de poços e sísmicas que se tornaram públicos. O grupo traz 15 tabelas: programas geofísicos, dados geoquímicos, levantamentos geoquímicos, estudos, dados marítimos do PROMAR, e as listagens anuais de poços públicos e de levantamentos sísmicos públicos de 2019 a 2023.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/acervo-dados-tecnicos` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/acervo-de-dados-tecnicos |
| Licença | Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | varia por tabela: «conforme a demanda» para programas geofísicos, geoquímica, estudos e PROMAR; anual para as listagens públicas desde 2023; série histórica, sem atualização salvo correções, para 2019 a 2022 |
| Cobertura | 1961 a 2026 |
| Unidade (uma linha) | uma entrada do acervo: um programa geofísico, um dado ou levantamento geoquímico, um estudo, um item do PROMAR, um poço ou um levantamento sísmico (conforme a tabela) |
| Granularidade | espacial: bacia sedimentar, bloco, campo, estado; coordenadas latitude e longitude nos dados geoquímicos e poços; temporal: data de aquisição (programas: de 1961 a 2026-07 no arquivo; levantamentos geoquímicos: de 1999 a 2020), ano de conclusão (estudos) e ano em que o dado se tornou público (listagens de 2019 a 2023) |
| Formato bruto | 15 CSV, separador ponto e vírgula, UTF-8 com BOM ou UTF-16, uma linha de cabeçalho; metadados em PDF por tabela |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 115 |
| Unidades de medida | `profundidade_topo`: m (metros); `profundidade_base`: m (metros); `latitude`: graus decimais; `longitude`: graus decimais; `tamanho`: GB (gigabytes); `volume_dados`: MB (megabytes); `latitude_base`: graus decimais; `longitude_base`: graus decimais; `profundidade_vertical`: m (metros); `profundidade_sondador`: m (metros); `profundidade_medida`: m (metros); `altura_mesa_rotativa`: m (metros); `cota_altimetrica`: m (metros); `lamina_dagua`: m (metros) |
| Dados pessoais | `nome_operador` (nome de empresa (pessoa jurídica) operadora, contratada ou responsável pelo estudo); `nome_empresa` (nome de empresa (pessoa jurídica) operadora, contratada ou responsável pelo estudo); `nome_empresa_aquisicao_dados` (nome de empresa (pessoa jurídica) operadora, contratada ou responsável pelo estudo); `nome_operadora` (nome de empresa (pessoa jurídica) operadora, contratada ou responsável pelo estudo) |
| Eras | 2019: listagens de poços públicos de 2019 a 2021 com `data_hora_inicio`, `data_hora_termino` e `data_hora_conclusao` com hora (`dd/mm/aaaa 00:00`) e `tipo` em texto; só o arquivo de 2019 tem `titularidade`; 2022: poços públicos de 2022 e 2023: datas sem hora; `tipo` passa a trazer o código da categoria (`7`, `8`, `9`, `1`) em vez do texto; 2023: poços públicos de 2023: entra `atingiu_pre_sal`; sísmicos públicos de 2023 passam a ter a estrutura dos programas geofísicos (15 colunas) |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Fonte:** ANP, Superintendência de Dados Técnicos (SDT), a partir do BDEP; contato geofisica_sdt@anp.gov.br e sdt_crf@anp.gov.br (metadados da ANP). As listagens públicas por ano têm contato geoprocessamento@anp.gov.br.
- **Catálogo do fetcher:** 15 arquivos, `adt-programas-geofisicos`, `adt-dados-geoquimicos`, `adt-levantamentos-geoquimicos`, `adt-estudos`, `adt-promar`, `adt-pocos-publicos-2019` a `-2023` e `adt-sismicos-publicos-2019` a `-2023` (conferido em 2026-11-15). A amostra do lake tinha 6; os outros 9 foram baixados e convertidos à parte.
- **Datas de atualização (página oficial):** programas geofísicos, 14/8/2026; PROMAR, 22/7/2026; dados de geoquímica e estudos, 6/8/2021; levantamentos geoquímicos, 20/4/2022; metadados do acervo, 11/3/2026.
- **Poços públicos:** a tabela de poços do acervo está no sistema de consulta de dados públicos da ANP, fora do conjunto; as listagens por ano aqui incluem só os que se tornaram públicos naquele ano.
- **Metadados:** cada tabela tem um PDF com a ficha e as colunas. Há metadados para poços (2023 e 2019-2022), sísmicos (2023, 2022, 2021 e 2019-2020), programas geofísicos, geoquímica, levantamentos, estudos e PROMAR.

## Conteúdo

As 15 tabelas e seus formatos:

| Arquivo no lake | Conteúdo | Linhas | Colunas |
|---|---|---|---|
| `adt-programas-geofisicos` | programas geofísicos não sísmicos e sísmicos (aquisição, tecnologia, confidencialidade e bloco) | 3.908 | 15 |
| `adt-dados-geoquimicos` | análises geoquímicas de poço, com o tipo de análise marcado em colunas `X` | 4.665 | 36 |
| `adt-levantamentos-geoquimicos` | levantamentos geoquímicos (nome, bacia, natureza, datas, ambiente e shapefile) | 69 | 8 |
| `adt-estudos` | estudos geológicos, geofísicos e geoquímicos do acervo | 43 | 7 |
| `adt-promar` | dados técnicos marítimos gratuitos do PROMAR (poços e sísmica 2D e 3D, com tamanho em GB) | 5.417 | 4 |
| `adt-pocos-publicos-2019` a `-2023` | poços perfurados que se tornaram públicos em cada ano | 213, 218, 174, 141 e 106 | 58 a 59 |
| `adt-sismicos-publicos-2019` a `-2023` | levantamentos sísmicos que se tornaram públicos em cada ano | 138, 340, 225, 155 e 52 | 5, 7, 7, 5 e 15 |

- **Ano nos nomes dos arquivos de poços e sísmicas** é o ano em que o dado se tornou público, e não o ano da perfuração ou da aquisição: o arquivo de poços de 2023 tem poços concluídos em 2021 (`data_hora_conclusao` em 2021) e o de 2022, poços concluídos em 2020, na amostra.
- **Programas geofísicos:** 3.908 programas, 3.610 nomes distintos; a coluna `tipo` é `Exclusivo` (1.595), `Não-Exclusivo` (1.015), `Exclusivo (Pré-98)` (1.184) ou `de Fomento` (114); `data_hora_inicio` vai de 01/01/1961 a 31/07/2026 e `data_publico_em`, até 25/02/2041.
- **Dados geoquímicos:** 4.665 linhas para 3.598 poços; `carbono_organico_total` e `pirolise` são as análises mais marcadas (3.711 e 3.704 linhas).
- **PROMAR:** 5.417 itens (poços e sísmica 2D e 3D) das bacias marítimas Camamu-Almada, Campos, Ceará, Cumuruxatiba, Espírito Santo, Jequitinhonha, Potiguar, Santos e Sergipe-Alagoas.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | 15 arquivos, de 4 a 59 colunas |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/acervo-dados-tecnicos.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados da ANP de cada tabela; nos casos em que o nome da coluna do arquivo difere do dicionário (por exemplo, `tipo` em programas geofísicos, que o dicionário chama de «Natureza»), vale a descrição do dicionário para o campo correspondente. Colunas sem dicionário têm descrição deduzida do nome e dos valores. A coluna *Arquivos* diz em quais tabelas a coluna aparece (os poços e sísmicas de cada ano têm os nomes `adt-pocos-publicos-AAAA` e `adt-sismicos-publicos-AAAA`). Os tipos de cada coluna no Parquet seguem a coluna *Tipo* da tabela abaixo, conforme o contrato `contratos/acervo-dados-tecnicos.columns.toml`.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_poco` | `Poço` / `POCO` | texto | Nome do poço, como a fonte publica. | — | — |
| `extensao_arquivo` | `Extensão do Arquivo` | texto | Extensão do arquivo do dado (xls, pdf, xlsx...). | — | — |
| `nome_fonte_dados` | `Fonte dos Dados` | texto | Sistema de onde o dado vem (SIGEP, Litoteca). | — | — |
| `tipo_geoquimica` | `Tipo de Geoquímica` | texto | Tipo de geoquímica (de rocha ou de fluido). | — | — |
| `profundidade_topo` | `Topo (m)` | número | Profundidade do topo do intervalo analisado. | m | — |
| `profundidade_base` | `Base (m)` | número | Profundidade da base do intervalo analisado. | m | — |
| `cromatografia_gasosa` | `Cromatografia Gasosa` | texto | Marca X quando o poço tem o dado de cromatografia gasosa no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `cromatografia_liquida` | `Cromatografia Líquida` | texto | Marca X quando o poço tem o dado de cromatografia líquida no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `relatorio` | `Relatório` | texto | Marca X quando o poço tem o dado de relatório no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `analise_de_oleo` | `Análise de Óleo` | texto | Marca X quando o poço tem o dado de análise de óleo no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `analise_de_gas` | `Análise de Gás` | texto | Marca X quando o poço tem o dado de análise de gás no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `analise_de_fluidos` | `Análise de Fluidos` | texto | Marca X quando o poço tem o dado de análise de fluidos no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `analise_de_agua` | `Análise de Água` | texto | Marca X quando o poço tem o dado de análise de água no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `biomarcadores` | `Biomarcadores` | texto | Marca X quando o poço tem o dado de biomarcadores no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `aromaticos` | `Aromáticos` | texto | Marca X quando o poço tem o dado de aromáticos no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `saturados` | `Saturados` | texto | Marca X quando o poço tem o dado de saturados no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `isotopos` | `Isótopos` | texto | Marca X quando o poço tem o dado de isótopos no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `espectrometria_de_massas` | `Espectrometria de Massas` | texto | Marca X quando o poço tem o dado de espectrometria de massas no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `diamantoides` | `Diamantoides` | texto | Marca X quando o poço tem o dado de diamantoides no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `carbono_organico_total` | `Carbono Orgânico Total` | texto | Marca X quando o poço tem o dado de carbono orgânico total no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `pirolise` | `Pirólise` | texto | Marca X quando o poço tem o dado de pirólise no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `inclusoes_fluidas` | `Inclusões Fluidas` | texto | Marca X quando o poço tem o dado de inclusões fluidas no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `sumario_de_oleo_cru` | `Sumário de Óleo Cru` | texto | Marca X quando o poço tem o dado de sumário de óleo cru no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `pvt` | `PVT` | texto | Marca X quando o poço tem o dado de pvt no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `re_os_de_asfaltenos` | `Re/Os de Asfaltenos` | texto | Marca X quando o poço tem o dado de re/os de asfaltenos no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `litogeoquimica` | `Litogeoquímica` | texto | Marca X quando o poço tem o dado de litogeoquímica no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `reflectancia_de_vitrinita` | `Reflectância de Vitrinita` | texto | Marca X quando o poço tem o dado de reflectância de vitrinita no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `viscosidade` | `Viscosidade` | texto | Marca X quando o poço tem o dado de viscosidade no acervo; vazio quando não tem (o X é uma legenda e fica como veio). | — | — |
| `codigo_cadastro` | `CADASTRO` | texto | Código de cadastro do poço na ANP. | — | — |
| `nome_operador` | `OPERADOR` | texto | Nome da empresa operadora, como a fonte publica. | — | — |
| `sigla_uf` | `ESTADO` | texto | Sigla da unidade da federação. | — | — |
| `nome_bacia` | `BACIA` / `Bacia` | texto | Nome da bacia sedimentar, como a fonte publica. | — | — |
| `nome_campo` | `CAMPO` / `Campo` | texto | Nome do campo de produção, como a fonte publica. | — | — |
| `titularidade` | `TITULARIDADE` | texto | Titularidade do dado: público ou confidencial. | — | — |
| `latitude` | `LATITUDE` | número | Latitude do poço, em graus decimais. | graus | — |
| `longitude` | `LONGITUDE` | número | Longitude do poço, em graus decimais. | graus | — |
| `datum` | `DATUM` | texto | Datum das coordenadas (SIRGAS2000). | — | — |
| `direcao_poco` | `DIRECAO` | texto | Direção do poço (vertical, direcional, horizontal). | — | — |
| `nome_estudo` | `NOME DO ESTUDO` | texto | Nome do estudo geoquímico ou geológico. | — | — |
| `tipo_estudo` | `ESTUDO` | texto | Tipo de estudo (geológico, geoquímico, misto). | — | — |
| `nome_empresa` | `EMPRESA` | texto | Empresa que fez o estudo. | — | — |
| `natureza_aquisicao` | `NATUREZA DA AQUISIÇÃO` | texto | Natureza da aquisição do estudo (exclusivo, não exclusivo, fomento). | — | — |
| `descricao_conclusao_estudo` | `DATA CONCLUSÃO` | texto | Conclusão do estudo, em texto: em geral o ano (2005), em poucas linhas uma data completa, como a fonte publica. | — | — |
| `nome_levantamento` | `Nome` / `NOME` | texto | Nome do levantamento ou do poço, como a fonte publica. | — | — |
| `natureza_atividade` | `Natureza da atividade` | texto | Natureza da atividade de aquisição (exclusivo, fomento, não exclusivo). | — | — |
| `data_inicio_aquisicao` | `Início Aquisição` | data | Data de início da aquisição. | — | — |
| `data_termino_aquisicao` | `Término Aquisição` | data | Data de término da aquisição. | — | — |
| `ambiente` | `Ambiente` / `TERRA_MAR` | texto | Ambiente (mar ou terra), como a fonte publica. | — | — |
| `confidencialidade` | `Confidencialidade` / `CONFIDENCIALIDADE` / `CONF` | texto | Situação de confidencialidade do dado (público, confidencial, público em uma data). | — | — |
| `possui_shape` | `Shape` | lógico | Se o levantamento tem arquivo shape. | — | — |
| `nome_poco_operador` | `POCO_OPERADOR` | texto | Nome do poço no operador. | — | — |
| `nome_bloco` | `BLOCO` / `Bloco` | texto | Nome (código) do bloco. | — | — |
| `sigla_campo` | `SIG_CAMPO` | texto | Sigla do campo (ou código numérico, em parte das linhas). | — | — |
| `poco_pos_anp` | `POCO_POS_ANP` | texto | Marca S nos poços perfurados depois da criação da ANP, como a fonte publica. | — | — |
| `tipo` | `TIPO` / `Tipo` | texto | Tipo do registro (poço, ou a natureza do levantamento sísmico), como a fonte publica. | — | — |
| `categoria` | `CATEGORIA` / `Categoria` | texto | Categoria do poço ou do levantamento (desenvolvimento, reprocessamento, levantamento geofísico...). | — | — |
| `reclassificacao` | `RECLASSIFICACAO` | texto | Reclassificação do poço (extensão para gás, seco com indícios...). | — | — |
| `situacao_poco` | `SITUACAO` | texto | Situação do poço (produzindo, abandonado permanentemente, fechado...). | — | — |
| `data_hora_inicio` | `INICIO` / `Inicio` | data e hora | Início da perfuração do poço; a fonte grava a data com a hora em parte das linhas. | — | — |
| `data_hora_termino` | `TERMINO` | data e hora | Término da perfuração do poço; a fonte grava a data com a hora em parte das linhas. | — | — |
| `data_hora_conclusao` | `CONCLUSAO` | data e hora | Conclusão do poço; a fonte grava a data com a hora em parte das linhas. | — | — |
| `latitude_base_graus_minutos_segundos` | `LATITUDE_BASE_4C` | texto | Latitude da base do poço, em graus, minutos e segundos com dois-pontos (-12:29:43,653), em texto, como a fonte publica. Fica texto de propósito: `latitude_base` já traz a mesma posição em graus decimais (a diferença entre as duas é de no máximo 5e-9 grau nas 852 linhas, arredondamento da fonte), e uma segunda coluna numérica repetiria a primeira. | — | — |
| `longitude_base_graus_minutos_segundos` | `LONGITUDE_BASE_4C` | texto | Longitude da base do poço, em graus, minutos e segundos com dois-pontos (-38:11:11,569), em texto, como a fonte publica. Fica texto de propósito: `longitude_base` já traz a mesma posição em graus decimais (a diferença entre as duas é de no máximo 5e-9 grau nas 852 linhas, arredondamento da fonte), e uma segunda coluna numérica repetiria a primeira. | — | — |
| `latitude_base` | `LATITUDE_BASE_DD` | número | Latitude da base do poço, em graus decimais. | graus | — |
| `longitude_base` | `LONGITUDE_BASE_DD` | número | Longitude da base do poço, em graus decimais. | graus | — |
| `datum_horizontal` | `DATUM_HORIZONTAL` | texto | Datum horizontal das coordenadas da base do poço. | — | — |
| `tipo_coordenada_base` | `TIPO_DE_COORDENADA_DE_BASE` | texto | Tipo da coordenada da base do poço (definitiva). | — | — |
| `profundidade_vertical` | `PROFUNDIDADE_VERTICAL_M` | número | Profundidade vertical final do poço. | m | — |
| `profundidade_sondador` | `PROFUNDIDADE_SONDADOR_M` | número | Profundidade final do poço pelo sondador. | m | — |
| `profundidade_medida` | `PROFUNDIDADE_MEDIDA_M` | número | Profundidade final medida do poço. | m | — |
| `referencia_profundidade` | `REFERENCIA_DE_PROFUNDIDADE` | texto | Referência das profundidades (MR: mesa rotativa). | — | — |
| `altura_mesa_rotativa` | `MESA_ROTATIVA` | número | Altura da mesa rotativa. | m | — |
| `cota_altimetrica` | `COTA_ALTIMETRICA_M` | número | Cota altimétrica do poço. | m | — |
| `lamina_dagua` | `LAMINA_D_AGUA_M` | número | Lâmina d'água no local do poço. | m | — |
| `datum_vertical` | `DATUM_VERTICAL` | texto | Datum vertical das cotas (NM: nível do mar). | — | — |
| `unidade_estratigrafica` | `UNIDADE_ESTRATIGRAFICA` | texto | Unidade estratigráfica atingida pelo poço. | — | — |
| `nome_grupo_geologico_final` | `GEOLOGIA_GRUPO_FINAL` | texto | Grupo geológico em que o poço terminou. | — | — |
| `nome_formacao_geologica_final` | `GEOLOGIA_FORMACAO_FINAL` | texto | Formação geológica em que o poço terminou. | — | — |
| `nome_membro_geologico_final` | `GEOLOGIA_MEMBRO_FINAL` | texto | Membro geológico em que o poço terminou. | — | — |
| `cdpe` | `CDPE` | texto | Marca Existe quando o poço tem o dado cdpe no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `agp` | `AGP` | texto | Marca Existe quando o poço tem o dado agp no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `pc` | `PC` | texto | Marca Existe quando o poço tem o dado pc no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `pag` | `PAG` | texto | Marca Existe quando o poço tem o dado pag no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `perfis_convencionais` | `PERFIS_CONVENCIONAIS` | texto | Marca Existe quando o poço tem o dado perfis convencionais no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `durante_perfuracao` | `DURANTE_PERFURACAO` | texto | Marca Existe quando o poço tem o dado durante perfuracao no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `perfis_digitais` | `PERFIS_DIGITAIS` | texto | Marca Existe quando o poço tem o dado perfis digitais no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `perfis_processados` | `PERFIS_PROCESSADOS` | texto | Marca Existe quando o poço tem o dado perfis processados no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `perfis_especiais` | `PERFIS_ESPECIAIS` | texto | Marca Existe quando o poço tem o dado perfis especiais no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `amostra_lateral` | `AMOSTRA_LATERAL` | texto | Marca Existe quando o poço tem o dado amostra lateral no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `sismica` | `SISMICA` | texto | Marca Existe quando o poço tem o dado sismica no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `tabela_tempo_profundidade` | `TABELA_TEMPO_PROFUNDIDADE` | texto | Marca Existe quando o poço tem o dado tabela tempo profundidade no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `dados_direcionais` | `DADOS_DIRECIONAIS` | texto | Marca Existe quando o poço tem o dado dados direcionais no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `teste_a_cabo` | `TESTE_A_CABO` | texto | Marca Existe quando o poço tem o dado teste a cabo no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `teste_de_formacao` | `TESTE_DE_FORMACAO` | texto | Marca Existe quando o poço tem o dado teste de formacao no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `canhoneio` | `CANHONEIO` | texto | Marca Existe quando o poço tem o dado canhoneio no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `testemunho` | `TESTEMUNHO` | texto | Marca Existe quando o poço tem o dado testemunho no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `geoquimica` | `GEOQUIMICA` | texto | Marca Existe quando o poço tem o dado geoquimica no acervo; vazio quando não tem (a legenda fica como veio). | — | — |
| `sigla_sonda` | `SIG_SONDA` | texto | Sigla da sonda que perfurou o poço. | — | — |
| `nome_sonda` | `NOM_SONDA` | texto | Nome da sonda que perfurou o poço. | — | — |
| `data_hora_atualizacao` | `DHA_ATUALIZACAO` | data e hora | Data e hora da atualização do registro na fonte. | — | — |
| `atingiu_pre_sal` | `ATINGIU_PRESAL` | texto | Se o poço atingiu o pré-sal: S, N ou I (indefinido), como a fonte publica. | — | — |
| `numero_autorizacao` | `Autorização` | texto | Número (número/ano) da autorização do levantamento. | — | — |
| `data_termino_real` | `Término Real` | data | Data de término real do levantamento. | — | — |
| `data_publico_em` | `Público em` / `PÚBLICO EM` | data | Data a partir da qual o dado é público. | — | — |
| `ato_normativo` | `Ato Normativo` | texto | Ato normativo que rege o sigilo do dado (normal, portaria, resolução). | — | — |
| `tecnologia` | `Tecnologia` | texto | Tecnologia de aquisição do levantamento (eletromagnético, gravimetria...). | — | — |
| `nome_empresa_aquisicao_dados` | `E.A.D` | texto | Empresa de aquisição de dados (E.A.D.) do levantamento. | — | — |
| `nome_operadora` | `Operadora` | texto | Empresa operadora do levantamento. | — | — |
| `tamanho` | `TAMANHO (GB)` | número | Tamanho dos dados do levantamento. | GB | — |
| `data_geracao` | `DT_GERACAO` | data | Data de geração do registro. | — | — |
| `volume_dados` | `VOLUME` | número | Volume do dado do acervo, em megabytes (MB); Não informado, que a fonte escreve onde não há volume, fica nulo. A fonte não declara a unidade (o cabeçalho é só VOLUME). MB foi confirmada por cruzamento com a listagem PROMAR da própria ANP (adt-promar), que declara o tamanho em GB: em 33 de 52 projetos comparáveis a razão entre VOLUME e o tamanho em GB fica entre 900 e 1.100, com mediana de 1.000 e nenhuma acima de 1.104 (VOLUME = GB x 1.000, ou seja, megabytes decimais). | MB | — |
| `nome_projeto` | `PROJETO` | texto | Nome do projeto de aquisição sísmica. | — | — |
| `tipo_processamento` | `TIPO_PROCESSAMENTO` / `TIPO_PROC` | texto | Tipo de processamento sísmico (PSTM, PSDM, dados de campo). | — | — |
| `nome_levantamento_sismico` | `LEVANTAMENTO` / `LEVANT` | texto | Nome do levantamento sísmico. | — | — |
| `nome_programa_sismico` | `PROGRAMA SÍSMICO` | texto | Nome do programa sísmico. | — | — |

## No lake

- Dataset `anp/acervo-dados-tecnicos`, sem partições; um Parquet por tabela, no padrão `adt-<tabela>.parquet`.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).
- As colunas de presença de dados dos poços (`cdpe`, `pc`, `sismica`, etc.) trazem `Existe` ou vazio.

## Cuidados de uso

- **Não são os dados em si.** As tabelas listam o que existe no acervo (e o que está público), com bacia, poço e datas; os dados técnicos exigem pedido de acesso à ANP.
- **A estrutura muda entre tabelas e anos.** As listagens de sísmicos têm quatro estruturas (2019 e 2020, 2021, 2022 e 2023); coalesça `tipo_processamento`/`tipo_processamento`, `nome_levantamento_sismico`/`nome_levantamento_sismico`, `confidencialidade`/`confidencialidade` e `data_publico_em`/`data_publico_em` antes de empilhar. O arquivo de 2022 tem só 5 colunas, sem datas nem volume.
- **`tipo` em poços é inconsistente.** Em 2020 a coluna vem vazia em 203 de 218 linhas, e em 2022 e 2023 traz o código da categoria (`7`, `8`, `9`, `1`) em vez do texto Exploratório/Explotatório; use `categoria` ou o primeiro dígito do nome do poço para classificar.
- **`volume_dados` está em megabytes e `tamanho` em gigabytes.** A fonte não declara a unidade de `VOLUME` (o cabeçalho é só esse); `MB` foi confirmada por cruzamento com a listagem PROMAR da própria ANP (`adt-promar`, que declara o tamanho em GB): em 33 de 52 projetos comparáveis a razão entre os dois fica entre 900 e 1.100, com mediana de 1.000 e nenhuma acima de 1.104. Por isso `volume_dados` e `tamanho` não se somam sem converter (1 GB = 1.000 MB).
- **Campos de presença.** A ausência de dado aparece como campo vazio; só os campos de presença trazem a palavra `Existe`.
- **`nome_bacia`, `nome_bloco`, `nome_campo` com marcadores** `(múltiplas)`, `(não informado)` e `(não informada)` em programas geofísicos e sísmicos de 2023; filtre antes de ligar a tabelas de bacias.
- **Datas e números já tipados.** A fonte escreve `dd/mm/aaaa`, `1.935,00` e `-5,418273000000`; o lake os lê como `date`, `timestamp` e `float64`, sem conversão. Os valores de profundidade podem ser negativos em relação ao nível do mar.
- **Dado geoquímico antigo.** A tabela de dados geoquímicos foi publicada em 26/03/2018, antes do padrão ANP3 (Resolução ANP nº 725/2018, sucedido pela nº 916/2023); atualização em 6/8/2021.
- **Confidencialidade.** A coluna de titularidade indica se o dado ainda está em sigilo; as listagens públicas por ano só têm dados que já se tornaram públicos.
- **Nomes de empresas.** Operador, operadora, EAD e empresa de estudos são pessoas jurídicas; o acervo não traz pessoas físicas.

## Exemplos

Número de poços das listagens públicas por ano (arquivo) e por ambiente (terra ou mar), nos arquivos de 2020 a 2023:

```python
import duckdb

duckdb.sql("""
    SELECT regexp_extract(filename, 'pocos-publicos-([0-9]{4})', 1) AS ano_publico,
           "ambiente" AS ambiente, count(*) AS pocos
    FROM read_parquet('lake/anp/acervo-dados-tecnicos/adt-pocos-publicos-202*.parquet', filename = true, union_by_name = true)
    GROUP BY ALL
    ORDER BY ano_publico, ambiente
""").show()
```

## Referências

- Dados abertos da ANP, Acervo de Dados Técnicos: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/acervo-de-dados-tecnicos
- Metadados: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-acervo-de-dados-tecnicos/ (por exemplo, `metadados-pocos-publicos-1.pdf`, `metadados-sismicos-publicos-1.pdf`, `metadados-cgu-shapefile-programas-geofisicos.pdf`, `metadados-tabela-dados-geoquimica.pdf`)
- Dados técnicos que se tornam públicos no ano (ANP): https://www.gov.br/anp/pt-br/assuntos/exploracao-e-producao-de-oleo-e-gas/dados-tecnicos/mapas-e-p/dados-tecnicos-publicos-ano
