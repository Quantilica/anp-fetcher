---
dataset:
  id: revendas-glp
  fonte: anp
  titulo: Cadastro de revendas de GLP (gás de cozinha)
  resumo: Cadastro das revendas de GLP autorizadas pela ANP, com autorização, endereço, distribuidora vinculada e classe de armazenamento, em um arquivo único atualizado diariamente.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-cadastrais-das-revendas-de-gas-liquefeito-de-petroleo
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: diária, segundo os metadados da ANP; um único arquivo reescrito a cada atualização (página oficial atualizada em 13/11/2026)
  cobertura:
    inicio: '2004'
    fim: em-curso
  unidade: uma vinculação entre uma revenda de GLP (autorização, CNPJ e endereço) e uma distribuidora
  granularidade:
    espacial: estabelecimento (endereço completo, município e UF)
    temporal: retrato da data da publicação; as datas de autorização e de vinculação vão de 2004 a 2026 (com algumas datas inválidas)
  formato_bruto: CSV com separador `;`, UTF-8 sem BOM e CRLF, com cabeçalho na primeira linha
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 14
  dados_pessoais:
  - coluna: razao_social
    categoria: razão social de pessoa jurídica (revenda), às vezes com o nome do titular
  - coluna: cnpj
    categoria: CNPJ de pessoa jurídica
  - coluna: endereco
    categoria: endereço do estabelecimento
  - coluna: complemento
    categoria: endereço do estabelecimento
  - coluna: nome_bairro
    categoria: endereço do estabelecimento
  - coluna: cep
    categoria: endereço do estabelecimento
  eras:
  - desde: '2026'
    mudanca: formato único observado no arquivo de 15/11/2026, com 14 colunas (não foi possível conferir versões antigas do arquivo)
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Cadastro de revendas de GLP (gás de cozinha)

## Resumo

Cadastro dos revendedores de gás liquefeito de petróleo (GLP, o gás de cozinha) mantido pela ANP no SIMP. Cada linha é a vinculação de uma revenda a uma distribuidora (ou a condição `INDEPENDENTE`): traz o código SIMP, a autorização e sua data, a razão social, o CNPJ, o endereço, a distribuidora, a data da vinculação e a classe de armazenamento de GLP do estabelecimento. Uma revenda vinculada a mais de uma distribuidora aparece em mais de uma linha.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/revendas-glp` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-cadastrais-das-revendas-de-gas-liquefeito-de-petroleo |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | diária, segundo os metadados da ANP; um único arquivo reescrito a cada atualização (página oficial atualizada em 13/11/2026) |
| Cobertura | 2004 a em-curso |
| Unidade (uma linha) | uma vinculação entre uma revenda de GLP (autorização, CNPJ e endereço) e uma distribuidora |
| Granularidade | espacial: estabelecimento (endereço completo, município e UF); temporal: retrato da data da publicação; as datas de autorização e de vinculação vão de 2004 a 2026 (com algumas datas inválidas) |
| Formato bruto | CSV com separador `;`, UTF-8 sem BOM e CRLF, com cabeçalho na primeira linha |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 14 |
| Unidades de medida | — |
| Dados pessoais | `razao_social` (razão social de pessoa jurídica (revenda), às vezes com o nome do titular); `cnpj` (CNPJ de pessoa jurídica); `endereco` (endereço do estabelecimento); `complemento` (endereço do estabelecimento); `nome_bairro` (endereço do estabelecimento); `cep` (endereço do estabelecimento) |
| Eras | 2026: formato único observado no arquivo de 15/11/2026, com 14 colunas (não foi possível conferir versões antigas do arquivo) |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-dados-cadastrais-das-revendas-de-gas-liquefeito-de-petroleo-glp/cadastro-revendas-glp.csv`, o único arquivo do catálogo; a página oficial indica "atualizado em 13/11/2026" e frequência diária (metadados).
- O arquivo lido em 2026-11-15 tem 11.808.891 bytes e 57.243 linhas (cabeçalho mais 57.242 linhas de dados). No bruto, o nome é `revendas-glp@AAAAMMDD.csv`, em que o sufixo é a data de modificação informada pela fonte ou, se o servidor não informa, a data do download.
- Metadados em PDF (imagem, sem texto selecionável): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-dados-cadastrais-das-revendas-de-gas-liquefeito-de-petroleo-glp/metadados-revenda-glp.pdf, que descreve 13 colunas; o arquivo traz também a coluna `classe`, descrita como "Classe de Armazenamento".

## Conteúdo

- **Uma vinculação por linha.** São 57.242 linhas, 57.239 CNPJs distintos e 50.329 razões sociais distintas: três CNPJs aparecem duas vezes, com distribuidoras diferentes ou datas de vinculação diferentes. Por isso não há chave simples.
- **Distribuidoras.** 19 valores de `nome_distribuidora`; `INDEPENDENTE` tem 15.616 linhas, seguida de SUPERGASBRAS ENERGIA (8.453), NACIONAL GAS BUTANO (8.060), LIQUIGAS (5.956) e ULTRAGAZ (5.738).
- **Classe de armazenamento.** `classe` tem 114 combinações distintas; as mais frequentes são `1 AREA  - Classe II - NBR 15514` (18.546), `1 AREA  - Classe III - NBR 15514` (14.150) e `1 AREA  - Classe I - NBR 15514` (9.877); parte dos registros cita a Portaria DNC 27/96 em vez da NBR 15514.
- **Geografia.** Todas as 27 UFs, com SP (9.503), MG (6.735) e RS (4.650) à frente, e 5.161 nomes de município distintos.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `revendas-glp` (14) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/revendas-glp.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do documento de metadados da ANP (PDF em imagem, 13 colunas) e dos valores observados; os nomes das colunas do lake são os do cabeçalho do arquivo, em maiúsculas e sem espaços (o metadado "Código SIMP" é `codigo_isimp`). O metadado chama `classe` de "Classe de Armazenamento" e `nome_distribuidora` de "Distribuidora".
`data_publicacao` e `data_vinculacao` são `date` e as demais colunas são texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `codigo_isimp` | `CODIGOISIMP` | texto | Código do agente no sistema i-SIMP da ANP. | — | — |
| `numero_autorizacao` | `AUTORIZACAO` | texto | Número da autorização de exercício da atividade, como a fonte publica. | — | — |
| `data_publicacao` | `DATAPUBLICACAO` | data | Data de publicação da autorização. | — | — |
| `razao_social` | `RAZAOSOCIAL` | texto | Razão social da empresa, como a fonte publica. | — | — |
| `cnpj` | `CNPJ` | texto | CNPJ da revenda, como a fonte publica (sem máscara nesta fonte). | — | — |
| `endereco` | `ENDERECO` | texto | Endereço, como a fonte publica. | — | — |
| `complemento` | `COMPLEMENTO` | texto | Complemento do endereço, como a fonte publica. | — | — |
| `nome_bairro` | `BAIRRO` | texto | Bairro do endereço, como a fonte publica. | — | — |
| `cep` | `CEP` | texto | CEP, como a fonte publica. | — | — |
| `sigla_uf` | `UF` | texto | Sigla da unidade da federação. | — | — |
| `nome_municipio` | `MUNICIPIO` | texto | Nome do município, como a fonte publica. | — | — |
| `nome_distribuidora` | `DISTRIBUIDORA` | texto | Distribuidora a que a revenda de GLP é vinculada. | — | — |
| `data_vinculacao` | `DATAVINCULACAO` | data | Data de vinculação da revenda à distribuidora ou à bandeira. | — | — |
| `classe` | `CLASSE` | texto | Classe da revenda de GLP, como a fonte publica. | — | — |

## No lake

- Dataset `anp/revendas-glp`, sem partições: um Parquet, `revendas-glp.parquet`, com as 14 colunas do CSV (duas `date`, o resto texto).
- Um novo download substitui o retrato anterior no bruto; o lake não guarda histórico de revendas que saíram do cadastro.

## Cuidados de uso

- **É um retrato, não uma série.** O arquivo traz o cadastro do dia; revendas desligadas somem e vinculações anteriores a distribuidoras não aparecem.
- **Datas inválidas em `data_vinculacao`.** Oito linhas têm ano anterior a 2000, entre elas anos impossíveis como `11/09/0204`, `03/03/0205` e `16/12/1208` (digitação errada na fonte); desconsidere vinculações com ano menor que 2000 ou valide com o ano da autorização.
- **Linhas sem código SIMP.** 14 linhas têm `codigo_isimp` vazio e uma mesma revenda pode ter dois registros (por exemplo, `codigo_isimp` 1052732, com vinculações a COPA ENERGIA em 2007 e INDEPENDENTE em 2021); não use `codigo_isimp` nem `cnpj` isoladamente como chave.
- **`classe` composta.** Em revendas com mais de uma área, a coluna repete a classe separada por vírgula (por exemplo, `1 AREA  - Classe II - NBR 15514 , 1 AREA  - Classe II - NBR 15514`).
- **CEP sem zero à esquerda.** Há CEPs com 7 dígitos (o zero inicial se perdeu) e valores como `0`; complete com zeros até 8 dígitos antes de juntar com outras bases.
- **Dados pessoais.** A razão social e o endereço identificam a revenda (pessoa jurídica); em empresas individuais a razão social pode trazer o nome do titular. Dados públicos da ANP, mas evite divulgação que exponha pessoa física.

## Exemplos

Número de revendas de GLP por distribuidora e UF do estabelecimento, mostrando só as cinco maiores distribuidoras:

```python
import duckdb

duckdb.sql("""
    SELECT nome_distribuidora, count(*) AS vinculacoes, count(DISTINCT cnpj) AS revendas,
           count(DISTINCT sigla_uf) AS ufs
    FROM read_parquet('lake/anp/revendas-glp/*.parquet')
    GROUP BY nome_distribuidora
    ORDER BY vinculacoes DESC
    LIMIT 5
""").show()
```

## Referências

- Página oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-cadastrais-das-revendas-de-gas-liquefeito-de-petroleo
- Metadados (PDF): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-dados-cadastrais-das-revendas-de-gas-liquefeito-de-petroleo-glp/metadados-revenda-glp.pdf
- Lei nº 9.847/1999, citada pela página como base da regulação do abastecimento nacional de combustíveis pela ANP.
