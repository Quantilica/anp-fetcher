---
dataset:
  id: incidentes
  fonte: anp
  titulo: Incidentes de segurança operacional em exploração e produção de petróleo e gás (SISO-Incidentes)
  resumo: 'Incidentes de segurança operacional comunicados à ANP nas atividades de exploração e produção de petróleo e gás natural, de 2013 a 2026: tabela principal (30.744 incidentes) e tabelas de classificação, feridos, substâncias e tipo.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/incidentes-seguranca-operacional
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: semestral, segundo o metadado da ANP (dados abertos atualizados em 20/05/2026; metadados em 11/06/2026)
  cobertura:
    inicio: 2013-07
    fim: 2026-05
  unidade: 'depende do arquivo: um incidente (`issm-incidentes`); uma classificação, um ferimento, uma substância ou um tipo de um incidente (`issm-classificacao`, `issm-feridos`, `issm-substancias` e `issm-tipo`)'
  granularidade:
    espacial: instalação (nome e código), com latitude e longitude em graus decimais e endereço em texto livre; sem município ou UF em coluna própria
    temporal: data de registro do incidente (de 2013-07 a 2026-05, no número do incidente e em `data_criacao`) e data e hora estimadas da ocorrência
  formato_bruto: cinco CSV em ISO-8859-1 (Latin-1), separados por ponto e vírgula
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 26
  unidades_de_medida:
    latitude: graus decimais
    longitude: graus decimais
    volume: unidade não informada pela fonte
    quantidade_feridos_graves: pessoas (inteiro)
    quantidade_fatalidades: pessoas (inteiro)
  dados_pessoais:
  - coluna: nome_empresa
    categoria: razão social e CNPJ de empresa (pessoa jurídica) que comunicou o incidente
  - coluna: cnpj
    categoria: razão social e CNPJ de empresa (pessoa jurídica) que comunicou o incidente
  - coluna: descricao_incidente
    categoria: texto livre que às vezes cita o nome de pessoa física (por exemplo, empregado ou comandante, precedido de `Sr.`), apesar de a ANP dizer que divulga os dados sem informações pessoais
  eras:
  - desde: '2013'
    mudanca: série contínua de 2013-07 a 2026-05 na coleta de 2026-11-15, em um único layout de cinco arquivos
  - desde: '2025'
    mudanca: em novembro de 2025 a ANP passou a divulgar a operadora e a instalação logo após a notificação (Decisão de Diretoria nº 319/2025), e não só após a investigação; o fetcher guarda apenas a versão corrente, e a diferença não é visível nas colunas
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Incidentes de segurança operacional em exploração e produção de petróleo e gás (SISO-Incidentes)

## Resumo

A ANP recebe a Comunicação Inicial dos incidentes das atividades de exploração e produção pelo Sistema Integrado de Segurança Operacional (SISO-Incidentes), nos termos da Resolução ANP nº 882/2022, e divulga os dados em cinco tabelas CSV ligadas pela coluna `numero_incidente`: a principal (`INCIDENTES`: empresa, instalação, datas, localização, feridos graves, fatalidades e descrição) e quatro secundárias (classificação, feridos, substâncias e tipos do incidente). Cada incidente tem um registro na principal e zero ou mais nas secundárias. Segundo a página, os dados são divulgados nos termos da Lei de Acesso à Informação, sem informações pessoais; a ANP também publica os relatórios de investigação dos incidentes, fora deste dataset.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/incidentes` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/incidentes-seguranca-operacional |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | semestral, segundo o metadado da ANP (dados abertos atualizados em 20/05/2026; metadados em 11/06/2026) |
| Cobertura | 2013-07 a 2026-05 |
| Unidade (uma linha) | depende do arquivo: um incidente (`issm-incidentes`); uma classificação, um ferimento, uma substância ou um tipo de um incidente (`issm-classificacao`, `issm-feridos`, `issm-substancias` e `issm-tipo`) |
| Granularidade | espacial: instalação (nome e código), com latitude e longitude em graus decimais e endereço em texto livre; sem município ou UF em coluna própria; temporal: data de registro do incidente (de 2013-07 a 2026-05, no número do incidente e em `data_criacao`) e data e hora estimadas da ocorrência |
| Formato bruto | cinco CSV em ISO-8859-1 (Latin-1), separados por ponto e vírgula |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 26 |
| Unidades de medida | `latitude`: graus decimais; `longitude`: graus decimais; `volume`: unidade não informada pela fonte; `quantidade_feridos_graves`: pessoas (inteiro); `quantidade_fatalidades`: pessoas (inteiro) |
| Dados pessoais | `nome_empresa` (razão social e CNPJ de empresa (pessoa jurídica) que comunicou o incidente); `cnpj` (razão social e CNPJ de empresa (pessoa jurídica) que comunicou o incidente); `descricao_incidente` (texto livre que às vezes cita o nome de pessoa física (por exemplo, empregado ou comandante, precedido de `Sr.`), apesar de a ANP dizer que divulga os dados sem informações pessoais) |
| Eras | 2013: série contínua de 2013-07 a 2026-05 na coleta de 2026-11-15, em um único layout de cinco arquivos; 2025: em novembro de 2025 a ANP passou a divulgar a operadora e a instalação logo após a notificação (Decisão de Diretoria nº 319/2025), e não só após a investigação; o fetcher guarda apenas a versão corrente, e a diferença não é visível nas colunas |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- Cinco arquivos CSV na página de dados abertos de incidentes de segurança operacional da ANP, em `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/issm/`: `incidentes.csv` (16.539.231 bytes), `incidentes-classificacao.csv` (1.949.472), `incidentes-feridos.csv` (418.999), `incidentes-substancias.csv` (572.112) e `incidentes-tipo.csv` (2.667.913). Tamanhos conferidos na coleta de 2026-11-15.
- Fonte do dado, segundo o metadado (`metadados-incidentes.pdf`, atualizado em 11/06/2026): ANP/Superintendência de Segurança Operacional, a partir do SISO-Incidentes (https://siso.anp.gov.br/); periodicidade de extração semestral; contato cdados_sso@anp.gov.br. A página informa que cada arquivo foi atualizado em 20/05/2026.
- A página explica que, em novembro de 2025, a ANP mudou a forma de apresentação: operadora e instalação passam a ser divulgadas logo após a notificação, e não só nos relatórios de investigação (Decisão de Diretoria nº 319/2025).
- O servidor não informa a data de modificação dos arquivos; o sufixo `@AAAAMMDD` do bruto é a data da coleta (2026-11-15).

## Conteúdo

- **`issm-incidentes` (tabela principal, 30.744 linhas):** um incidente por linha, com 19 colunas. `numero_incidente` é único. Incidentes por ano de registro: 1.646 (2013, a partir de julho), 1.811 (2014), 2.197 (2015), 2.881 (2016), 2.090 (2017), 1.984 (2018), 2.325 (2019), 1.846 (2020), 2.697 (2021), 2.415 (2022), 2.414 (2023), 2.686 (2024), 2.715 (2025) e 1.037 (2026, até maio).
- **`issm-classificacao` (45.240 linhas, 30.741 incidentes):** classificação do incidente; os valores mais frequentes são `Risco de dano à saúde humana` (19.200), `Risco de dano ao meio ambiente` (15.780) e `Dano ao meio ambiente` (5.440).
- **`issm-feridos` (30.821 linhas):** tipo de ferimento ou fatalidade; 579 linhas têm tipo (`Fratura (excluíndo de dedos)` em 237 e `Fatalidade` em 36) e 30.242 são linhas vazias de incidentes sem ferido.
- **`issm-substancias` (31.534 linhas):** substância e volume derramados ou vazados; só 6.281 linhas têm substância, e o resto são linhas vazias (por exemplo, `Óleo` em 1.543 e `Fluido hidráulico` em 1.342).
- **`issm-tipo` (35.597 linhas, 30.744 incidentes):** tipo, gravidade e ocorrência (acidente ou quase acidente). Por linha: `LEVE` em 28.721, `MODERADO` em 3.953, `GRAVE` em 588 e vazio em 2.335 (`Reclassificação`); `Quase acidente` em 22.849 e `Acidente` em 10.413.
- **Gravidade humana:** 752 incidentes registram feridos graves (801 pessoas) e 34 registram fatalidades (45 mortes).

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/incidentes.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do metadado `metadados-incidentes.pdf` da ANP; os contadores e as irregularidades vêm da amostra do lake (2026-11-15), que cobre os cinco arquivos inteiros. O metadado dá `data_criacao` e datas como "Data", horas como "Hora" e contagens como número inteiro, e o lake os guarda assim: datas como `date`, horas como `time`, contagens como inteiro e `latitude`, `longitude` e `volume` como `float64`.
O metadado grafa `Numero_de_fatalidades` e `Hora_ da_primeira_observacao`; o CSV traz `quantidade_fatalidades` e `hora_primeira_observacao`. A coluna *Arquivos* diz em quais tabelas cada coluna aparece (`numero_incidente` está em todas).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `numero_incidente` | `Numero` | texto | Número do incidente na ANP, no formato AAMM/NNNNNN. | — | — |
| `classificacao_incidente` | `Classificacao_do_incidente` | texto | Classificação do incidente quanto ao dano (à saúde, ao meio ambiente, à instalação...). | — | — |
| `tipo_ferimento_fatalidade` | `Tipo_de_Ferimento_barra_Fatalidade` | texto | Tipo de ferimento ou de fatalidade do incidente com vítimas. | — | — |
| `nome_empresa` | `Empresa` | texto | Empresa que comunicou o incidente. | — | — |
| `cnpj` | `CNPJ` | texto | CNPJ, como a fonte publica (com ou sem máscara conforme o arquivo; a máscara não é removida). | — | — |
| `data_criacao` | `Data_de_criacao` | data | Data de criação do registro do incidente. | — | — |
| `autoridades_comunicadas` | `Autoridades_comunicadas` | texto | Autoridades comunicadas do incidente, como a fonte publica. | — | — |
| `nome_instalacao` | `Instalacao` | texto | Nome da instalação, como a fonte publica. | — | — |
| `data_primeira_observacao` | `Data_da_primeira_observacao` | data | Data da primeira observação do incidente. | — | — |
| `hora_primeira_observacao` | `Hora_da_primeira_observacao` | hora | Hora da primeira observação do incidente. | — | — |
| `latitude` | `Latitude` | número | Latitude do incidente, em graus decimais. | graus | — |
| `longitude` | `Longitude` | número | Longitude do incidente, em graus decimais. | graus | — |
| `descricao_localizacao` | `Endereco` | texto | Localização do incidente em texto (bacia, campo, instalação), como a fonte publica. | — | — |
| `situacao_descarga` | `Situacao_atual_descarga` | texto | Situação atual da comunicação de descarga (fechada, aprovada, retificada...). | — | — |
| `data_estimada_incidente` | `Data_estimada_do_incidente` | data | Data estimada do incidente. | — | — |
| `hora_incidente` | `Hora_do_incidente` | hora | Hora estimada do incidente. | — | — |
| `quantidade_feridos_graves` | `Numero_de_feridos_graves` | inteiro | Número de feridos graves no incidente. | — | — |
| `quantidade_fatalidades` | `Numero_Fatalidades` | inteiro | Número de fatalidades no incidente. | — | — |
| `descricao_incidente` | `Breve_Descricao_Incidente` | texto | Breve descrição do incidente, como a fonte publica. | — | — |
| `codigo_incidente` | `Codigo` | texto | Código interno do incidente. | — | — |
| `numero_imo` | `Numero_IMO` | texto | Número IMO da embarcação envolvida (0 quando não se aplica). | — | — |
| `nome_substancias` | `Substancias` | texto | Substâncias envolvidas (óleo, fluido hidráulico, água produzida...). | — | — |
| `volume` | `Volume` | número | Volume da substância liberada, na unidade da fonte (m³); poucos valores vêm com vírgula no fim (1428,), que não são número e ficam nulos. | m³ | — |
| `tipo_incidente` | `Tipo_de_incidente` | texto | Tipo do incidente (SSO: segurança operacional e saúde, e outros), como a fonte publica. | — | — |
| `classificacao_gravidade` | `DSC_GRAVIDADE_TIPO` | texto | Gravidade do tipo de incidente (leve, moderado, grave). | — | — |
| `classificacao_quase_acidente_acidente` | `DSC_QUASE_ACIDENTE_ACIDENTE` | texto | Se o incidente foi quase acidente ou acidente. | — | — |

## No lake

- Dataset `anp/incidentes`, sem partição: um Parquet por arquivo, `issm-incidentes.parquet`, `issm-classificacao.parquet`, `issm-feridos.parquet`, `issm-substancias.parquet` e `issm-tipo.parquet`.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).

## Cuidados de uso

- **Cinco tabelas, não uma.** Empilhar os cinco Parquet com `union_by_name` mistura granularidades e deixa muitos nulos; leia cada arquivo e ligue por `numero_incidente`. Ligar a tabela principal a `issm-classificacao` ou `issm-tipo` multiplica as linhas do incidente; agregue antes de juntar.
- **Linhas vazias nas tabelas secundárias.** `issm-feridos` tem uma linha por incidente mesmo sem ferido (30.242 vazias) e `issm-substancias` também (25.253 vazias); filtre `Tipo_de_Ferimento_barra_Fatalidade IS NOT NULL` e `Substancias IS NOT NULL` para contar eventos.
- **Valores de preenchimento em datas e horas.** A fonte escreve as datas como `DD-MM-AAAA` (o lake as lê como `date`) e as horas viram `time`; `data_estimada_incidente` vale `01-01-1900` em 2.723 incidentes e deve ser tratada como ausente; `hora_incidente` está vazia em 2.724.
- **Coordenadas com defeitos.** `latitude`/`longitude` valem 0 em 1.027 incidentes, 31 longitudes são positivas (o Brasil tem longitude negativa) e 18 latitudes passam de 10 graus; valide a caixa geográfica antes de mapear.
- **`volume` sem unidade.** O metadado não diz a unidade, e os valores vão de 0,0003 a 858.000; alguns valores têm formato irregular (`1428,`, com vírgula no fim, não é número) e ficam nulos e contados em `cast_nulls` (limite de falhas da coluna: 1%); `,045` e `1e-005` são lidos como número. Não some volumes de substâncias diferentes sem saber a unidade.
- **Nomes não padronizados.** `nome_empresa` varia na razão social (`PETRÓLEO BRASILEIRO S.A.` e `... - PETROBRAS`; use `cnpj` para agrupar); `nome_instalacao` tem 5.231 grafias; `tipo_incidente` mistura `SSO - Reclassificação` e `Reclassificação`.
- **Mudança de divulgação em novembro de 2025.** Operadora e instalação são divulgadas logo após a notificação; incidentes recentes podem ter descrições e classificações ainda sem a investigação concluída e ser revistos nas atualizações semestrais.
- **Dados pessoais.** `nome_empresa` e `cnpj` são de pessoas jurídicas, públicos; `descricao_incidente` é texto livre e, em ao menos cinco registros da amostra, cita nome de pessoa física (precedido de `Sr.`); trate o texto como potencialmente identificável. Números de inscrição de embarcações aparecem na descrição, mas não foram encontrados CPFs.
- **Chave.** `numero_incidente` é único só na tabela principal; nas demais, repete por incidente. Por serem cinco tabelas, a chave do dataset fica vazia.

## Exemplos

Incidentes, feridos graves e fatalidades por ano de registro (o ano vem dos dois primeiros dígitos de `numero_incidente`; 2013 começa em julho e 2026 vai até maio):

```python
import duckdb

duckdb.sql("""
    SELECT '20' || substr(numero_incidente, 1, 2) AS ano,
           count(*) AS incidentes,
           sum(quantidade_feridos_graves::INTEGER) AS feridos_graves,
           sum(quantidade_fatalidades::INTEGER) AS fatalidades
    FROM read_parquet('lake/anp/incidentes/issm-incidentes.parquet')
    GROUP BY 1
    ORDER BY 1
""").show()
```

## Referências

- Dados de incidentes de exploração e produção (ANP): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/incidentes-seguranca-operacional
- Metadados (PDF): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/issm/metadados-incidentes.pdf
- Sistema Integrado de Segurança Operacional (SISO): https://siso.anp.gov.br/; Manual de Comunicação de Incidentes e Resolução ANP nº 882/2022, citados na página da ANP.
