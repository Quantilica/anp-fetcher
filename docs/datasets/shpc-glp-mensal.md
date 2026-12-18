---
dataset:
  id: shpc-glp-mensal
  fonte: anp
  titulo: SHPC — Preços do GLP P13 (botijão de 13 kg), arquivos mensais (2023 em diante)
  resumo: Preços de revenda do gás de cozinha em botijão de 13 kg coletados semanalmente pela ANP, em arquivos mensais desde janeiro de 2023.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal (um arquivo por mês, com preços coletados semanalmente); o catálogo vai de janeiro de 2023 a outubro de 2026
  cobertura:
    inicio: 2023-01
    fim: 2026-10
  unidade: um preço de venda de um produto, coletado em uma revenda em uma data (uma linha por revenda, produto e data de coleta)
  granularidade:
    espacial: revenda (CNPJ e endereço completo), com município, UF e região
    temporal: data da coleta (dia)
  formato_bruto: CSV (46 arquivos), um por mês, em `.../shpc/dsan/<AAAA>/`; separador `;`, UTF-8 com BOM, CRLF
  lake:
    estado: convertido
    particoes:
    - ano
    - mes
    chave:
    - cnpj
    - nome_produto
    - data_coleta
    colunas: 16
  unidades_de_medida:
    valor_venda: R$ por litro (gasolina, etanol, diesel), R$ por m³ (GNV) ou R$ por botijão de 13 kg (GLP), conforme `unidade_medida`
    valor_compra: R$ por litro, R$ por m³ ou R$ por botijão de 13 kg, conforme `unidade_medida`
  dados_pessoais:
  - coluna: nome_revenda
    categoria: razão social de pessoa jurídica (revenda)
  - coluna: cnpj
    categoria: CNPJ de pessoa jurídica
  - coluna: nome_rua
    categoria: endereço do estabelecimento da revenda
  - coluna: numero_rua
    categoria: endereço do estabelecimento da revenda
  - coluna: complemento
    categoria: endereço do estabelecimento da revenda
  - coluna: nome_bairro
    categoria: endereço do estabelecimento da revenda
  - coluna: cep
    categoria: endereço do estabelecimento da revenda
  eras:
  - desde: '2023'
    mudanca: primeiro mês do catálogo (janeiro de 2023); desde então a ANP publica a série também em arquivos mensais, que repetem períodos já cobertos pelos arquivos semestrais
  - desde: '2024'
    mudanca: na amostra, dezembro de 2024 tem só 6.666 linhas, contra 15.664 a 18.716 nos meses de 2023, e dezembro de 2025 não foi amostrado; a ANP não explica a queda
  - desde: '2026'
    mudanca: os nomes dos arquivos mudam para `<MM>-dados-abertos-precos-glp.csv` (o catálogo guarda URLs alternativas para o mesmo mês); as colunas da amostra (janeiro de 2023 e outubro de 2026) são as mesmas 16
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# SHPC — Preços do GLP P13 (botijão de 13 kg), arquivos mensais (2023 em diante)

## Resumo

Preços de revenda do gás liquefeito de petróleo envasilhado em botijão de 13 quilos (GLP P13) levantados pela ANP numa pesquisa semanal em revendas, publicados em um arquivo por mês desde janeiro de 2023. Cada linha é o preço cobrado ao consumidor numa revenda identificada (CNPJ e endereço) em uma data de coleta, em reais por botijão de 13 kg. Os mesmos preços também estão nos arquivos semestrais (`shpc-glp`).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/shpc-glp-mensal` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal (um arquivo por mês, com preços coletados semanalmente); o catálogo vai de janeiro de 2023 a outubro de 2026 |
| Cobertura | 2023-01 a 2026-10 |
| Unidade (uma linha) | um preço de venda de um produto, coletado em uma revenda em uma data (uma linha por revenda, produto e data de coleta) |
| Granularidade | espacial: revenda (CNPJ e endereço completo), com município, UF e região; temporal: data da coleta (dia) |
| Formato bruto | CSV (46 arquivos), um por mês, em `.../shpc/dsan/<AAAA>/`; separador `;`, UTF-8 com BOM, CRLF |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | `cnpj`, `nome_produto`, `data_coleta` |
| Colunas | 16 |
| Unidades de medida | `valor_venda`: R$ por litro (gasolina, etanol, diesel), R$ por m³ (GNV) ou R$ por botijão de 13 kg (GLP), conforme `unidade_medida`; `valor_compra`: R$ por litro, R$ por m³ ou R$ por botijão de 13 kg, conforme `unidade_medida` |
| Dados pessoais | `nome_revenda` (razão social de pessoa jurídica (revenda)); `cnpj` (CNPJ de pessoa jurídica); `nome_rua` (endereço do estabelecimento da revenda); `numero_rua` (endereço do estabelecimento da revenda); `complemento` (endereço do estabelecimento da revenda); `nome_bairro` (endereço do estabelecimento da revenda); `cep` (endereço do estabelecimento da revenda) |
| Eras | 2023: primeiro mês do catálogo (janeiro de 2023); desde então a ANP publica a série também em arquivos mensais, que repetem períodos já cobertos pelos arquivos semestrais; 2024: na amostra, dezembro de 2024 tem só 6.666 linhas, contra 15.664 a 18.716 nos meses de 2023, e dezembro de 2025 não foi amostrado; a ANP não explica a queda; 2026: os nomes dos arquivos mudam para `<MM>-dados-abertos-precos-glp.csv` (o catálogo guarda URLs alternativas para o mesmo mês); as colunas da amostra (janeiro de 2023 e outubro de 2026) são as mesmas 16 |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsan/<AAAA>/precos-glp-<MM>.csv` (2023 a 2025) e `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsan/2026/<MM>-dados-abertos-precos-glp.csv` (2026), 46 meses de 2023-01 a 2026-10; para 2026 o catálogo guarda também URLs alternativas, com outro nome de arquivo, que o fetcher tenta se a principal falhar.
- Tamanhos conferidos na amostra (2026-11-15): 2023-01 2.841.474 bytes; 2023-02 2.619.958; 2023-12 3.125.762; 2024-12 1.128.194.
- Cada arquivo traz a pesquisa de preços de revenda (Levantamento de Preços de Combustíveis, LPC) da Superintendência de Defesa da Concorrência (SDC), feita semanalmente por empresa contratada; a pesquisa abrange gasolina C, etanol hidratado, óleo diesel B, GNV e GLP P13 (metadados da ANP, conferidos em 2026-11-15).
- A página oficial foi atualizada em 13/11/2026 e a ANP indica periodicidade "semanal, mensal e semestral" para a série, conforme o tipo de arquivo.
- Os arquivos da ANP (CSV com separador `;`, UTF-8 com BOM e CRLF) têm uma linha de cabeçalho com 16 colunas; os decimais usam vírgula e as datas, `dd/mm/aaaa`. No bruto do fetcher o nome é `<base>_<período>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação informada pela fonte ou, se o servidor não informa, a data do download.

## Conteúdo

- **Uma linha é o preço do botijão P13 numa revenda em uma data de coleta.** O único produto é `GLP`, sempre em `R$ / 13 kg`.
- **Dimensão da amostra do lake.** Os 6 arquivos amostrados (2023-01, 2023-02, 2023-12, 2024-12, 2025-11 e 2026-10) somam 82.792 linhas, de 6.666 a 18.716 por mês, com 7.506 CNPJs distintos.
- **Chave.** Na amostra, a combinação `cnpj`, `nome_produto` e `data_coleta` não se repete (81.556 linhas com preço e 81.556 combinações), exceto pelas 1.236 linhas totalmente vazias de janeiro de 2023.
- **Faixa de preços na amostra.** Entre 2023 e 2026, o `valor_venda` vai de R$ 67 a R$ 161 por botijão; `valor_compra` é vazio em todas as linhas.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2023 | `shpc-glp-mensal-01` (16); `shpc-glp-mensal-02` (16); `shpc-glp-mensal-12` (16) |
| 2024 | `shpc-glp-mensal-12` (16) |
| 2025 | `shpc-glp-mensal-11` (16) |
| 2026 | `shpc-glp-mensal-10` (16) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/shpc-glp-mensal.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do dicionário de campos do documento de metadados da ANP (`metadados-serie-historica-precos-combustiveis-1.pdf`, atualizado em 06/03/2026), comum a todos os arquivos da série.
A fonte não traz tabela de códigos; as listas de `nome_produto`, `unidade_medida` e `sigla_regiao` abaixo são os valores conferidos na amostra do lake.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `sigla_regiao` | `Regiao - Sigla` | texto | Sigla da região do país em que fica a revenda pesquisada (CO, N, NE, S ou SE). | — | 2023-01 a 2026-11 |
| `sigla_uf` | `Estado - Sigla` | texto | Sigla da unidade da federação da revenda pesquisada. | — | 2023-01 a 2026-11 |
| `nome_municipio` | `Municipio` | texto | Nome do município da revenda pesquisada, em caixa alta, como a fonte publica. | — | 2023-01 a 2026-11 |
| `nome_revenda` | `Revenda` | texto | Razão social ou nome fantasia da revenda pesquisada, como a fonte publica. | — | 2023-01 a 2026-11 |
| `cnpj` | `CNPJ da Revenda` | texto | CNPJ da revenda pesquisada, como a fonte publica: com máscara (99.999.999/9999-99) na maior parte dos arquivos e só com os 14 dígitos em parte dos de 2025; a máscara não é removida. | — | 2023-01 a 2026-11 |
| `nome_rua` | `Nome da Rua` | texto | Logradouro do endereço da revenda, como a fonte publica. | — | 2023-01 a 2026-11 |
| `numero_rua` | `Numero Rua` | texto | Número do endereço da revenda (texto: admite S/N e complementos). | — | 2023-01 a 2026-11 |
| `complemento` | `Complemento` | texto | Complemento do endereço da revenda, como a fonte publica. | — | 2023-01 a 2026-11 |
| `nome_bairro` | `Bairro` | texto | Bairro do endereço da revenda, como a fonte publica. | — | 2023-01 a 2026-11 |
| `cep` | `Cep` | texto | CEP da revenda, como a fonte publica, com hífen (99999-999). | — | 2023-01 a 2026-11 |
| `nome_produto` | `Produto` | texto | Produto pesquisado (GASOLINA, GASOLINA ADITIVADA, ETANOL, DIESEL, DIESEL S10, GNV, GLP). | — | 2023-01 a 2026-11 |
| `data_coleta` | `Data da Coleta` | data | Data em que o preço foi coletado na revenda. | — | 2023-01 a 2026-11 |
| `valor_venda` | `Valor de Venda` | decimal | Preço de venda ao consumidor final, na unidade de unidade_medida. | R$ | 2023-01 a 2026-11 |
| `valor_compra` | `Valor de Compra` | decimal | Preço de compra (distribuição) pago pela revenda, na unidade de unidade_medida; só consta de parte dos arquivos até 2020 e fica nulo nos demais. | R$ | 2023-01 a 2026-11 |
| `unidade_medida` | `Unidade de Medida` | texto | Unidade a que se refere o preço (R$ / litro, R$ / m³, R$ / 13Kg), como a fonte publica; a grafia do GNV varia entre arquivos (R$ / m3 e R$ / m³). | — | 2023-01 a 2026-11 |
| `nome_bandeira` | `Bandeira` | texto | Bandeira (distribuidora de que a revenda é vinculada) ou BRANCA, como a fonte publica. | — | 2023-01 a 2026-11 |

## No lake

- Dataset `anp/shpc-glp-mensal`, particionado por `ano` e `mes` (`01` a `12`); um Parquet por arquivo da fonte, no padrão `ano=<AAAA>/mes=<MM>/shpc-glp-mensal_<AAAA>-<MM>.parquet`.
- Todas as 16 colunas da fonte são mantidas, com os mesmos nomes (inclusive espaços e maiúsculas); `data_coleta` vira data, `valor_venda` e `valor_compra` viram decimal (ponto decimal) e as demais ficam como texto. Os espaços sobrando antes do CNPJ na fonte (` 49.051.667/0001-02`) são removidos.

## Cuidados de uso

- **Linhas vazias em janeiro de 2023.** O CSV da fonte termina com 1.236 linhas só de separadores; o lake as guarda como linhas com todas as colunas nulas. Filtre `"Valor de Venda" IS NOT NULL` antes de contar ou agregar.
- **Número de linhas por mês é irregular.** Dezembro de 2024 tem 6.666 linhas e novembro de 2025, 9.872, contra 15.664 a 18.716 nos meses de 2023 da amostra: não use contagens mensais como indicador de cobertura sem checar a pesquisa.
- **Sobreposição com `shpc-glp`.** De 2023 a 2025 os mesmos preços também estão nos arquivos semestrais (em novembro de 2025 a amostra tem 9.872 linhas nos dois); o CNPJ vem com pontuação aqui e, no 2º semestre de 2025, sem pontuação no semestral. Escolha uma série por período.
- **O preço é de botijão, não de quilo.** Divida por 13 para obter o preço por quilo.
- **É uma pesquisa por amostra, não um censo de preços.** A ANP contrata uma empresa que coleta semanalmente os preços numa amostra de revendas; a mesma revenda não aparece em todas as semanas e o número de linhas por data varia muito (cai na sexta e no fim de semana, quando há pouca coleta). Não leia a contagem de linhas como número de postos.
- **Dados pessoais.** As colunas `nome_revenda`, `cnpj` e as de endereço identificam o estabelecimento (pessoa jurídica) em que o preço foi coletado; em revendas individuais, a razão social pode conter o nome do titular. São dados públicos da ANP, mas evite divulgá-los de forma que exponha uma pessoa física.

## Exemplos

Preço mediano do botijão de 13 kg por UF em outubro de 2026 (amostra do lake: `ano=2026`, `mes=10`):

```python
import duckdb

duckdb.sql("""
    SELECT "Estado - Sigla" AS uf,
           count(*) AS coletas,
           median("Valor de Venda") AS preco_mediano
    FROM read_parquet('lake/anp/shpc-glp-mensal/**/*.parquet', hive_partitioning = true, union_by_name = true)
    WHERE ano = 2026 AND mes = '10'
    GROUP BY uf
    ORDER BY preco_mediano DESC
    LIMIT 10
""").show()
```

## Referências

- Página oficial da série: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis
- Metadados (dicionário de campos): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/metadados-serie-historica-precos-combustiveis-1.pdf
- Lei do Petróleo (Lei nº 9.478/1997), art. 8º, que fundamenta o acompanhamento de preços pela ANP, conforme a página oficial.
