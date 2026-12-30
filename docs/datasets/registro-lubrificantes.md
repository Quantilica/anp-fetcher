---
dataset:
  id: registro-lubrificantes
  fonte: anp
  titulo: Registro de óleos e graxas lubrificantes autorizados pela ANP
  resumo: Relação dos registros ativos de óleos e graxas lubrificantes na ANP, com marca, detentor, produtor, finalidade, viscosidade e embalagens, em um arquivo atualizado semanalmente.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/registro-de-oleos-e-graxas-lubrificantes
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: semanal, segundo a página oficial (atualizada em 23/10/2026 e metadados de 15/06/2026); um único arquivo reescrito a cada atualização
  cobertura:
    inicio: '2008'
    fim: em-curso
  unidade: uma marca comercial de lubrificante com seu registro e uma variante de classificação de viscosidade (SAE, ISO ou NLGI)
  granularidade:
    espacial: nacional (sem localização; só o país do produto em `origem`)
    temporal: ano de publicação do registro (`ano`, de 2008 a 2026) sobre um retrato dos registros ativos
  formato_bruto: CSV com separador `;`, UTF-8 com BOM e CRLF, com campos de texto entre aspas quando contêm `;`
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 20
  dados_pessoais:
  - coluna: nome_detentor
    categoria: razão social de pessoa jurídica
  - coluna: nome_produtor
    categoria: razão social de pessoa jurídica
  - coluna: cnpj_detentor
    categoria: CNPJ de pessoa jurídica
  eras:
  - desde: '2008'
    mudanca: primeiro `ano` de registro da amostra; o arquivo é um retrato dos registros ativos em 2026, não um histórico (todas as linhas têm `situacao` `ATIVO`)
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Registro de óleos e graxas lubrificantes autorizados pela ANP

## Resumo

Relação dos registros de óleos e graxas lubrificantes concedidos pela ANP segundo a Resolução ANP nº 804/2019, que fixa os critérios do registro e as obrigações de produtores e importadores. Por meio do registro a ANP obtém as especificações dos produtos, que usa para avaliar a qualidade no mercado comparando os testes de seu laboratório com os valores registrados. Cada linha descreve uma marca comercial registrada com seu detentor, produtor, finalidade, classificação de viscosidade (SAE, ISO ou NLGI), nível de desempenho, composição e embalagens; um mesmo número de registro se repete quando há mais de um grau de viscosidade.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/registro-lubrificantes` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/registro-de-oleos-e-graxas-lubrificantes |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | semanal, segundo a página oficial (atualizada em 23/10/2026 e metadados de 15/06/2026); um único arquivo reescrito a cada atualização |
| Cobertura | 2008 a em-curso |
| Unidade (uma linha) | uma marca comercial de lubrificante com seu registro e uma variante de classificação de viscosidade (SAE, ISO ou NLGI) |
| Granularidade | espacial: nacional (sem localização; só o país do produto em `origem`); temporal: ano de publicação do registro (`ano`, de 2008 a 2026) sobre um retrato dos registros ativos |
| Formato bruto | CSV com separador `;`, UTF-8 com BOM e CRLF, com campos de texto entre aspas quando contêm `;` |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 20 |
| Unidades de medida | — |
| Dados pessoais | `nome_detentor` (razão social de pessoa jurídica); `nome_produtor` (razão social de pessoa jurídica); `cnpj_detentor` (CNPJ de pessoa jurídica) |
| Eras | 2008: primeiro `ano` de registro da amostra; o arquivo é um retrato dos registros ativos em 2026, não um histórico (todas as linhas têm `situacao` `ATIVO`) |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-registro/dados-abertos-registro-produtos.csv`, o único arquivo do catálogo; a página oficial indica "atualizado em 23/10/2026" e atualização semanal.
- O arquivo lido em 2026-11-15 tem 7.492.582 bytes. No bruto, o nome é `registro-lubrificantes@AAAAMMDD.csv`, em que o sufixo é a data de modificação informada pela fonte ou, se o servidor não informa, a data do download.
- Metadados: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-registro/metadados-registro-produtos.pdf (apesar da extensão, é um documento Word), que descreve 20 colunas; origem dos dados: Consulta de Lubrificantes e Microsoft Power BI. A página remete também à consulta pública de lubrificantes (cdp.anp.gov.br) e ao Painel Dinâmico de Registro de Óleos e Graxas Lubrificantes.

## Conteúdo

- **15.369 linhas, 8.395 registros (`numero_registro`) e 311 CNPJ de detentores.** Um registro tem em média quase duas linhas, porque as variantes de viscosidade (`grau_sae`, `grau_iso`, `grau_nlgi`) geram linhas separadas (por exemplo, `numero_registro` 6808, `DEITON EXTRA GEAR`, aparece com os graus 85W140 e 140, entre outros); não há chave simples.
- **Produtos.** 14.989 óleos lubrificantes e 380 graxas; por `finalidade`, predominam o inciso I (cárter de motor, 8.272 linhas) e o inciso II (transmissões automotivas, 4.182).
- **Detentores.** `tipo_empresa`: 9.377 linhas de PRODUTOR, 3.301 de TERCEIRIZADOR e 2.691 de IMPORTADOR; `origem`: 12.578 NACIONAL e 2.791 IMPORTADO; `composicao`: 7.222 MINERAL, 5.705 SINTÉTICO e 2.442 SEMISSINTÉTICO.
- **Ano do registro.** `ano` vai de 2008 a 2026; os anos com mais linhas são 2025 (1.960), 2024 (1.513) e 2026 (1.196, parcial).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `registro-lubrificantes` (20) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/registro-lubrificantes.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do documento de metadados da ANP (documento Word com 20 colunas). Os nomes das colunas do lake são os do cabeçalho do arquivo; o metadado chama `acondicionamento` de `ACOND.`, enquanto o arquivo traz o nome por extenso.
`ano` é inteiro e as demais colunas são texto. As colunas `grau_iso` e `grau_nlgi` ficam vazias nas linhas de outro tipo de produto (`grau_iso` só tem valor em 1.399 linhas e `grau_nlgi` em 390).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `numero_registro` | `REG` | texto | Número do registro do lubrificante na ANP. | — | — |
| `situacao` | `SITUACAO` | texto | Situação do registro (ativo). | — | — |
| `numero_processo` | `PROCESSO` | texto | Número do processo administrativo do registro. | — | — |
| `ano` | `ANO` | inteiro | Ano de referência do registro. | — | — |
| `nome_marca_comercial` | `MARCA_COMERCIAL` | texto | Marca comercial do lubrificante. | — | — |
| `nome_detentor` | `DETENTOR` | texto | Detentor do registro. | — | — |
| `cnpj_detentor` | `CNPJ_DETENTOR` | texto | CNPJ do detentor, como a fonte publica (com máscara). | — | — |
| `tipo_empresa` | `TIPO_EMPRESA` | texto | Tipo da empresa detentora (produtor, importador, terceirizador). | — | — |
| `tipo_produto` | `TIPO_PRODUTO` | texto | Tipo do produto (óleo lubrificante, graxa lubrificante). | — | — |
| `finalidade` | `FINALIDADE` | texto | Finalidade do produto, com o inciso do art. 2º da resolução, como a fonte publica. | — | — |
| `aplicacao` | `APLICACAO` | texto | Aplicação do produto (motores marítimos, transmissões...). | — | — |
| `nome_produtor` | `PRODUTOR` | texto | Produtor do lubrificante. | — | — |
| `origem` | `ORIGEM` | texto | Origem do produto: nacional ou importado. | — | — |
| `grau_sae` | `SAE` | texto | Grau de viscosidade SAE (N.A. quando não se aplica). | — | — |
| `grau_iso` | `ISO` | texto | Grau de viscosidade ISO (N.A. quando não se aplica). | — | — |
| `grau_nlgi` | `NLGI` | texto | Grau de consistência NLGI das graxas (N.A. quando não se aplica). | — | — |
| `nivel_desempenho` | `ND` | texto | Nível de desempenho (API, ACEA, outros), como a fonte publica. | — | — |
| `composicao` | `COMPOSICAO` | texto | Composição: mineral, sintético ou semissintético. | — | — |
| `acondicionamento` | `ACONDICIONAMENTO` | texto | Embalagens em que o produto é vendido, separadas por ponto e vírgula. | — | — |
| `observacao` | `OBS.` | texto | Observação do registro. | — | — |

## No lake

- Dataset `anp/registro-lubrificantes`, sem partições: um Parquet, `registro-lubrificantes.parquet`, com as 20 colunas do CSV (`ano` inteiro, o resto texto).
- Um novo download substitui o retrato anterior no bruto; o arquivo só traz registros ativos, então um registro que deixa de ser ativo some do retrato seguinte.

## Cuidados de uso

- **Retrato dos registros ativos.** `situacao` é `ATIVO` em todas as linhas; o arquivo só traz registros ativos, de modo que não serve para estudar o histórico de registros nem a saída de produtos do mercado.
- **`numero_registro` repete.** Conte registros com `count(DISTINCT REG)` (8.395) e marcas com `count(DISTINCT MARCA_COMERCIAL)` (8.339); contar linhas superestima os produtos.
- **Valores `N.A.` e vazios.** `grau_sae` é `N.A.` em 2.343 linhas (graxas e outros produtos sem classificação SAE), `grau_iso` é `N.A.` em 641 e vazio em 13.970, `grau_nlgi` é `N.A.` em 74 e vazio em 14.979. Trate `N.A.` e vazio como ausência.
- **Campos compostos.** `nivel_desempenho`, `acondicionamento` e `nome_produtor` podem listar vários valores no mesmo campo (`;` ou `OU`); 347 linhas têm em `nome_produtor` a forma `[1] ... OU [2] ...`. Divida antes de agrupar.
- **Texto de rótulo livre.** `nome_marca_comercial`, `aplicacao` e `observacao` são digitados pelos detentores e mudam de grafia entre registros.
- **Dados pessoais.** O arquivo trata de pessoas jurídicas (detentores e produtores, com CNPJ); em empresas individuais a razão social pode trazer o nome do titular.

## Exemplos

Número de registros distintos por tipo de produto e tipo de empresa detentora:

```python
import duckdb

duckdb.sql("""
    SELECT tipo_produto, tipo_empresa,
           count(DISTINCT numero_registro) AS registros,
           count(*) AS linhas
    FROM read_parquet('lake/anp/registro-lubrificantes/*.parquet')
    GROUP BY ALL
    ORDER BY registros DESC
""").show()
```

## Referências

- Página oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/registro-de-oleos-e-graxas-lubrificantes
- Metadados (documento Word com extensão .pdf): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-registro/metadados-registro-produtos.pdf
- Resolução ANP nº 804/2019, que estabelece os critérios para o registro de graxas e óleos lubrificantes, citada pela página oficial.
