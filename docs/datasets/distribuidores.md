---
dataset:
  id: distribuidores
  fonte: anp
  titulo: 'Distribuidores de combustíveis líquidos: autorizações, contratos de cessão de espaço e inutilizadores de GLP'
  resumo: 'Três tabelas da ANP sobre a distribuição de combustíveis líquidos: distribuidores autorizados (e suas situações), contratos de cessão de espaço ou carregamento homologados e agentes inutilizadores de botijões de GLP.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-distribuidores-de-combustiveis-liquidos
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: 'varia por tabela, segundo os metadados da ANP: distribuidores mensal (arquivo gerado em 08/05/2026), cessão de espaço semanal (atualizado em 13/11/2026) e inutilizadores semestral (gerado em 09/04/2026)'
  cobertura:
    inicio: '1996'
    fim: em-curso
  unidade: 'depende da tabela: um estabelecimento (CNPJ) de distribuidor em `distribuidores-filiais`, um contrato homologado em `distribuidores-cessao-espaco` e um agente inutilizador em `distribuidores-inutilizadores-glp`'
  granularidade:
    espacial: estabelecimento (município e UF; endereço da matriz) e, nos contratos, município e UF da cedente
    temporal: data do ato de autorização ou situação (`dd/mm/aaaa`) e, nos contratos, data do ofício de homologação e término do contrato
  formato_bruto: 3 CSV com separador `;` e CRLF, em codificação Windows/ISO-8859 (não UTF-8); `distribuidores-filiais` e `distribuidores-inutilizadores-glp` têm 4 linhas de cabeçalho institucional antes da linha de colunas
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 47
  unidades_de_medida:
    volume_contratado: m³
    volume_gasolina_a: m³
    volume_gasolina_a_premium: m³
    volume_gasolina_c: m³
    volume_b100: m³
    volume_eac: m³
    volume_ehc: m³
    volume_oleo_diesel_a_s500: m³
    volume_oleo_diesel_a_s10: m³
    volume_oleo_diesel_b_s500: m³
    volume_oleo_diesel_b_s10: m³
    volume_oleo_diesel_c_s10: m³
    volume_oleo_diesel_mar: m³
    volume_oleo_combustivel_1a: m³
    volume_oleo_combustivel_1b: m³
    volume_gav: m³
    volume_qav: m³
    volume_querosene_iluminante: m³
  dados_pessoais:
  - coluna: razao_social_cedente
    categoria: razão social de pessoa jurídica
  - coluna: razao_social_cessionaria
    categoria: razão social de pessoa jurídica
  - coluna: nome_reduzido
    categoria: razão social de pessoa jurídica
  - coluna: razao_social
    categoria: razão social de pessoa jurídica
  - coluna: cnpj_cedente
    categoria: CNPJ de pessoa jurídica
  - coluna: cnpj_cessionaria
    categoria: CNPJ de pessoa jurídica
  - coluna: cnpj
    categoria: CNPJ de pessoa jurídica
  - coluna: endereco_matriz
    categoria: endereço da empresa
  - coluna: nome_bairro
    categoria: endereço da empresa
  - coluna: cep
    categoria: endereço da empresa
  eras:
  - desde: '2026'
    mudanca: formato único observado nos arquivos de 15/11/2026; os metadados em PDF (de 2021) descrevem colunas diferentes das dos arquivos atuais, sobretudo nos inutilizadores (veja Cuidados de uso)
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Distribuidores de combustíveis líquidos: autorizações, contratos de cessão de espaço e inutilizadores de GLP

## Resumo

Conjunto da ANP sobre distribuidores de combustíveis líquidos, reunindo três tabelas pequenas: a relação de distribuidores com autorização de exercício de atividade (e o histórico de situações), os contratos de cessão de espaço de tancagem ou de carregamento rodoviário homologados pela ANP entre cedentes (bases, refinarias, terminais, produtoras) e cessionárias (distribuidores), e os agentes cadastrados para inutilizar botijões de GLP. O lake mantém as três tabelas num mesmo dataset, sem partições; a coluna *Arquivos* do dicionário mostra a que tabela cada coluna pertence.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/distribuidores` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-distribuidores-de-combustiveis-liquidos |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | varia por tabela, segundo os metadados da ANP: distribuidores mensal (arquivo gerado em 08/05/2026), cessão de espaço semanal (atualizado em 13/11/2026) e inutilizadores semestral (gerado em 09/04/2026) |
| Cobertura | 1996 a em-curso |
| Unidade (uma linha) | depende da tabela: um estabelecimento (CNPJ) de distribuidor em `distribuidores-filiais`, um contrato homologado em `distribuidores-cessao-espaco` e um agente inutilizador em `distribuidores-inutilizadores-glp` |
| Granularidade | espacial: estabelecimento (município e UF; endereço da matriz) e, nos contratos, município e UF da cedente; temporal: data do ato de autorização ou situação (`dd/mm/aaaa`) e, nos contratos, data do ofício de homologação e término do contrato |
| Formato bruto | 3 CSV com separador `;` e CRLF, em codificação Windows/ISO-8859 (não UTF-8); `distribuidores-filiais` e `distribuidores-inutilizadores-glp` têm 4 linhas de cabeçalho institucional antes da linha de colunas |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 47 |
| Unidades de medida | `volume_contratado`: m³; `volume_gasolina_a`: m³; `volume_gasolina_a_premium`: m³; `volume_gasolina_c`: m³; `volume_b100`: m³; `volume_eac`: m³; `volume_ehc`: m³; `volume_oleo_diesel_a_s500`: m³; `volume_oleo_diesel_a_s10`: m³; `volume_oleo_diesel_b_s500`: m³; `volume_oleo_diesel_b_s10`: m³; `volume_oleo_diesel_c_s10`: m³; `volume_oleo_diesel_mar`: m³; `volume_oleo_combustivel_1a`: m³; `volume_oleo_combustivel_1b`: m³; `volume_gav`: m³; `volume_qav`: m³; `volume_querosene_iluminante`: m³ |
| Dados pessoais | `razao_social_cedente` (razão social de pessoa jurídica); `razao_social_cessionaria` (razão social de pessoa jurídica); `nome_reduzido` (razão social de pessoa jurídica); `razao_social` (razão social de pessoa jurídica); `cnpj_cedente` (CNPJ de pessoa jurídica); `cnpj_cessionaria` (CNPJ de pessoa jurídica); `cnpj` (CNPJ de pessoa jurídica); `endereco_matriz` (endereço da empresa); `nome_bairro` (endereço da empresa); `cep` (endereço da empresa) |
| Eras | 2026: formato único observado nos arquivos de 15/11/2026; os metadados em PDF (de 2021) descrevem colunas diferentes das dos arquivos atuais, sobretudo nos inutilizadores (veja Cuidados de uso) |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa três arquivos de `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/dcl/`: `planilha-aea-filiais.csv` (distribuidores autorizados, "atualizado em 8/5/2026"), `ce-cr.csv` (contratos de cessão de espaço e carregamento homologados, atualizado em 13/11/2026) e `inutilizadores.csv` (agentes inutilizadores de botijões de GLP, atualizado em 9/4/2026), conforme a página oficial.
- No bruto os arquivos se chamam `distribuidores-filiais@AAAAMMDD.csv`, `distribuidores-cessao-espaco@AAAAMMDD.csv` e `distribuidores-inutilizadores-glp@AAAAMMDD.csv`, em que o sufixo é a data de modificação informada pela fonte ou, se o servidor não informa, a data do download.
- Os arquivos de distribuidores e de inutilizadores começam com um cabeçalho institucional de quatro linhas (`Agência Nacional do Petroleo - ANP`, a data de geração, `SIMP` e o nome do cadastro), que o conversor descarta; a primeira linha dos dados fica na quinta linha.
- Metadados em PDF (2021): `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/dcl/metadados-aea-distliq-27out21.pdf` (distribuidores; fonte SIMP; órgão SDL/CRAT), `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/dcl/metadados-ce-cr-26ago21.pdf` (cessão; fonte processos concluídos do SEI) e `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/dcl/metadados-inutilizadora-26ago21.pdf` (inutilizadores; fonte SIMP e SEI).

## Conteúdo

- **Três tabelas num dataset.** O lake guarda um Parquet por tabela, e a coluna *Arquivos* do dicionário indica de qual tabela vem cada coluna; 13 colunas (de `codigo_agente` a `data_publicacao`) são comuns a `distribuidores-filiais` e `distribuidores-inutilizadores-glp`.

| Tabela (Parquet) | O que é uma linha | Linhas | Colunas | Atualização na fonte |
|---|---|---|---|---|
| `distribuidores-filiais` | um estabelecimento (CNPJ) de distribuidor de combustíveis líquidos, com a situação de sua autorização | 713 | 16 | mensal (metadados); arquivo de 08/05/2026 |
| `distribuidores-cessao-espaco` | um contrato de cessão de espaço ou de carregamento rodoviário homologado, com volume por produto | 1.960 | 30 | semanal (metadados); atualizado em 13/11/2026 |
| `distribuidores-inutilizadores-glp` | um agente cadastrado para inutilizar botijões de GLP | 36 | 14 | semestral (metadados); arquivo de 09/04/2026 |

- **Distribuidores (`distribuidores-filiais`).** Apesar do título "autorizados ao exercício da atividade", o arquivo traz o histórico: 346 linhas CANCELADA, 181 AUTORIZADA, 147 AUTORIZAÇÃO REVOGADA, 23 HABILITAÇÃO REVOGADA, 7 HABILITADA, 5 AUTORIZADA POR DECISÃO JUDICIAL e 1 INOPERANTE (3 sem situação). Os 713 CNPJs são únicos e estão em 25 UFs, com SP (268), PR (100) e RJ (62) à frente.
- **Contratos (`distribuidores-cessao-espaco`).** 1.338 contratos de CESSÃO DE ESPAÇO e 622 de CARREGAMENTO, com 137 cedentes (244 CNPJs) e 173 cessionárias (864 CNPJs); a maior cedente é a Transpetro (426 contratos). Cada contrato traz o volume total e o volume por produto (17 colunas de produto, de `volume_gasolina_a` a `volume_querosene_iluminante`). `numero_processo` tem 1.948 valores distintos em 1.960 linhas, isto é, alguns processos aparecem em mais de uma linha (possivelmente aditivos, o que não foi verificado). As datas dos ofícios de homologação vão de 20/06/2004 a 29/10/2026.
- **Inutilizadores (`distribuidores-inutilizadores-glp`).** 36 agentes (30 CADASTRADA e 6 OPERAÇÃO) em 11 UFs, com SP (8), CE (5) e PA (4) à frente; `data_fim` e `data_publicacao` vêm vazias em todas as linhas.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `distribuidores-cessao-espaco` (30); `distribuidores-filiais` (16); `distribuidores-inutilizadores-glp` (14) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/distribuidores.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos três documentos de metadados da ANP (2021) e, quando o arquivo atual difere do metadado, dos valores observados na amostra. Os nomes das colunas do lake são os do cabeçalho de cada arquivo (`distribuidores-cessao-espaco` em maiúsculas e com grau `N°`; as demais com acento e espaços).
As colunas de volume são `float64`, `data_termino_contrato` e as outras duas datas são `date` e o resto é texto. As siglas dos produtos do contrato (EAC, EHC, GAV, QAV) não são expandidas nos metadados; a expansão registrada é a dedução a partir da sigla.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `tipo_contrato` | `TIPO DE CONTRATO` | texto | Tipo do contrato de cessão de espaço ou de carregamento. | — | — |
| `razao_social_cedente` | `RAZÃO SOCIAL DA CEDENTE` | texto | Razão social da empresa cedente do espaço. | — | — |
| `cnpj_cedente` | `CNPJ DA CEDENTE` | texto | CNPJ da cedente, como a fonte publica, com máscara. | — | — |
| `numero_autorizacao_operacao_cedente` | `N° AO DA CEDENTE` | texto | Número da autorização de operação (AO) da cedente, no formato número/ano. | — | — |
| `nome_municipio_cedente` | `MUNICÍPIO DA CEDENTE` | texto | Município da cedente. | — | — |
| `sigla_uf_cedente` | `UF DA CEDENTE` | texto | Sigla da unidade da federação da cedente. | — | — |
| `razao_social_cessionaria` | `RAZÃO SOCIAL DA CESSIONÁRIA` | texto | Razão social da empresa cessionária do espaço. | — | — |
| `cnpj_cessionaria` | `CNPJ DA CESSIONÁRIA` | texto | CNPJ da cessionária, como a fonte publica, com máscara. | — | — |
| `numero_autorizacao_exercicio_cessionaria` | `N° DA AEA CESSIONÁRIA` | texto | Número da autorização de exercício de atividade (AEA) da cessionária, no formato número/ano. | — | — |
| `descricao_ato_homologacao_inicio_contrato` | `INÍCIO CONTRATO (ATO DE HOMOLOGAÇÃO)` | texto | Ato de homologação que marca o início do contrato (ofício e data), como a fonte publica. | — | — |
| `numero_processo` | `PROCESSO` | texto | Número do processo administrativo, como a fonte publica. | — | — |
| `data_termino_contrato` | `TÉRMINO CONTRATO` | data | Data de término do contrato. A fonte (ce-cr.csv) grava ora texto dd/mm/aaaa (versão de 12/12/2026), ora o número serial do Excel (46387 é 31/12/2026; demais versões, incluindo a de 19/12/2026), às vezes as duas formas no mesmo arquivo; as duas são lidas. A fonte traz ainda datas impossíveis (31/11/2027) e seriais sem sentido (413194, que dá o ano 3031; o conversor recusa serial acima de 31/12/2099): ficam nulos, dentro do limite de falhas. | — | — |
| `volume_contratado` | `VOLUME (m³)` | número | Volume total contratado. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_gasolina_a` | `Gasolina A` | número | Volume contratado de gasolina A. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_gasolina_a_premium` | `Gasolina A - Premium` | número | Volume contratado de gasolina A premium. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_gasolina_c` | `Gasolina C` | número | Volume contratado de gasolina C. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_b100` | `B100` | número | Volume contratado de biodiesel (B100). A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_eac` | `EAC` | número | Volume contratado de etanol anidro combustível (EAC). A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_ehc` | `EHC` | número | Volume contratado de etanol hidratado combustível (EHC). A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_oleo_diesel_a_s500` | `Óleo Diesel A S500` | número | Volume contratado de óleo diesel A S500. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_oleo_diesel_a_s10` | `Óleo Diesel A S10` | número | Volume contratado de óleo diesel A S10. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_oleo_diesel_b_s500` | `Óleo Diesel B S500` | número | Volume contratado de óleo diesel B S500. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_oleo_diesel_b_s10` | `Óleo Diesel B S10` | número | Volume contratado de óleo diesel B S10. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_oleo_diesel_c_s10` | `Diesel C S10` | número | Volume contratado de óleo diesel C S10. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_oleo_diesel_mar` | `Óleo Diesel Mar` | número | Volume contratado de óleo diesel marítimo. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_oleo_combustivel_1a` | `OC - 1A` | número | Volume contratado de óleo combustível 1A. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_oleo_combustivel_1b` | `OC - 1B` | número | Volume contratado de óleo combustível 1B. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_gav` | `GAV` | número | Volume contratado de gasolina de aviação (GAV). A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_qav` | `QAV` | número | Volume contratado de querosene de aviação (QAV). A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `volume_querosene_iluminante` | `Querosene Iluminante` | número | Volume contratado de querosene iluminante. A fonte escreve vírgula decimal (96,459) e, em raros valores, ponto de milhar (10.500 é 10500). | m³ | — |
| `codigo_agente` | `Código Agente` | texto | Código do agente (distribuidor) na ANP. | — | — |
| `codigo_agente_isimp` | `Código Agente i-SIMP` | texto | Código do agente no sistema i-SIMP da ANP. | — | — |
| `cnpj` | `CNPJ` | texto | CNPJ, como a fonte publica (com ou sem máscara conforme o arquivo; a máscara não é removida). | — | — |
| `nome_reduzido` | `Nome Reduzido` | texto | Nome reduzido (curto) do distribuidor. | — | — |
| `razao_social` | `Razão Social` | texto | Razão social da empresa, como a fonte publica. | — | — |
| `endereco_matriz` | `Endereço da Matriz` | texto | Endereço da matriz do distribuidor, como a fonte publica. | — | — |
| `nome_bairro` | `Bairro` | texto | Bairro do endereço, como a fonte publica. | — | — |
| `nome_municipio` | `Municipio` | texto | Nome do município, como a fonte publica. | — | — |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação. | — | — |
| `cep` | `CEP` | texto | CEP, como a fonte publica. | — | — |
| `situacao` | `Situação` | texto | Situação da autorização do distribuidor (autorizada, cancelada, revogada...). | — | — |
| `data_inicio_situacao` | `Início da Situação` | data | Data de início da situação atual da autorização. | — | — |
| `data_publicacao` | `Data Publicação` | data | Data de publicação do ato de autorização. | — | — |
| `tipo_ato` | `Tipo de Ato` | texto | Tipo do ato (autorização, despacho). | — | — |
| `tipo_autorizacao` | `Tipo de Autorização` | texto | Tipo da autorização (autorização de exercício de atividade, autorização de operação...). | — | — |
| `numero_autorizacao` | `Número da Autorização` | texto | Número da autorização, como a fonte publica (pode trazer o ofício). | — | — |
| `data_fim` | `Data Fim` | data | Data de fim da autorização; vazia em todas as linhas do lake. | — | — |

## No lake

- Dataset `anp/distribuidores`, sem partições: três Parquet, `distribuidores-filiais.parquet`, `distribuidores-cessao-espaco.parquet` e `distribuidores-inutilizadores-glp.parquet`, cada um com as colunas do respectivo CSV (volumes `float64`, datas `date`, o resto texto).
- O conversor pula as quatro linhas de cabeçalho institucional dos arquivos de distribuidores e de inutilizadores e lê os acentos corretamente (os CSV não estão em UTF-8).

## Cuidados de uso

- **Não é só "autorizados".** `distribuidores-filiais` tem mais linhas canceladas (346) do que autorizadas (181); para a lista de distribuidores ativos filtre `situacao` em `AUTORIZADA` e `AUTORIZADA POR DECISÃO JUDICIAL`.
- **`data_inicio_situacao` = `01/01/1900`** em 171 linhas de `distribuidores-filiais` (169 CANCELADA) é um valor-padrão, não uma data real.
- **Chaves não são únicas.** `codigo_agente` se repete em dois CNPJs (por exemplo, o código 1288 da TIC TRANSPORTES LTDA., matriz e filial) e `codigo_agente_isimp` falta em 36 linhas; em `distribuidores-cessao-espaco`, `numero_processo` tem 12 repetições. Use `cnpj` em `distribuidores-filiais`.
- **`data_termino_contrato` vem da fonte em duas formas, e o conversor lê as duas.** O `ce-cr.csv` da ANP traz o número de série de data do Excel (`46387` é 31/12/2026: 30/12/1899 mais o número de dias) na maior parte das versões e o texto `dd/mm/aaaa` em outras (a de 12/12/2026 inteira); conferidas linha a linha, as duas versões dão a mesma data. A coluna do lake é `date`. Ficam nulos, dentro do limite de 1% de falhas, `31/11/2027` e `31/09/2027` (datas inexistentes) e `413194` e `413256` (serial do ano 3031, provável erro de digitação; o conversor recusa serial acima de 31/12/2099). Há também linhas sem data.
- **`descricao_ato_homologacao_inicio_contrato` é texto livre**, no formato `Ofício SDL <número> de <data>`; extraia a data com expressão regular (duas linhas trazem `Oficío`).
- **Volumes com vírgula decimal e, raramente, ponto de milhar.** A fonte escreve `96,459` e `1688,75` (cerca de 150 valores) e, em dois valores do arquivo de dezembro de 2026, o ponto de milhar (`10.500` é 10500 m³ e `30.307` é 30307 m³, conferidos pela soma dos produtos igual ao `VOLUME`); o contrato lê a coluna com vírgula decimal e ponto de milhar, sem conversão a fazer. A coluna `volume_contratado` é o total declarado e pode diferir da soma dos produtos em contratos com fração. Os produtos EAC, EHC, GAV e QAV usam siglas não expandidas nos metadados.
- **Metadados desatualizados.** Os metadados de 2021 listam colunas que o arquivo atual não tem (`Processo Relacionado` e `Óleo Diesel Não Rodoviário`, nos contratos; `Código Instalação i-SIMP`, `Nome da Instalação` e `Número` nos inutilizadores) e o arquivo de contratos traz `volume_oleo_diesel_c_s10`, que não consta nos metadados.
- **Dados pessoais.** Só há razões sociais e CNPJ de empresas (distribuidores, cedentes, cessionárias, requalificadoras) e o endereço da matriz; em empresas individuais a razão social pode trazer o nome do titular.

## Exemplos

Situação dos distribuidores de combustíveis líquidos por UF, mostrando só os autorizados:

```python
import duckdb

duckdb.sql("""
    SELECT sigla_uf, count(*) AS distribuidores
    FROM read_parquet('lake/anp/distribuidores/distribuidores-filiais.parquet')
    WHERE situacao IN ('AUTORIZADA', 'AUTORIZADA POR DECISÃO JUDICIAL')
    GROUP BY sigla_uf
    ORDER BY distribuidores DESC
    LIMIT 10
""").show()
```

Volume contratado de cessão de espaço por cedente (m³):

```python
import duckdb

duckdb.sql("""
    SELECT razao_social_cedente AS cedente, count(*) AS contratos,
           round(sum(volume_contratado)) AS volume_m3
    FROM read_parquet('lake/anp/distribuidores/distribuidores-cessao-espaco.parquet')
    GROUP BY ALL
    ORDER BY volume_m3 DESC
    LIMIT 5
""").show()
```

## Referências

- Página oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-distribuidores-de-combustiveis-liquidos
- Metadados dos distribuidores autorizados (PDF): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/dcl/metadados-aea-distliq-27out21.pdf
- Metadados dos contratos de cessão de espaço e carregamento (PDF): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/dcl/metadados-ce-cr-26ago21.pdf
- Metadados dos agentes inutilizadores de GLP (PDF): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/dcl/metadados-inutilizadora-26ago21.pdf
- Lei nº 9.847/1999, citada pela página como base da regulação do abastecimento nacional de combustíveis pela ANP.
