---
dataset:
  id: shpc-glp
  fonte: anp
  titulo: SHPC — Preços do GLP P13 (botijão de 13 kg), série semestral (2004 em diante)
  resumo: Preços de revenda do gás de cozinha em botijão de 13 kg coletados semanalmente pela ANP, em arquivos semestrais desde o 1º semestre de 2004.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: semestral (arquivos por semestre, com preços coletados semanalmente); o catálogo do fetcher vai do 1º semestre de 2004 ao 2º de 2025, e a página oficial já lista o 1º semestre de 2026
  cobertura:
    inicio: '2004'
    fim: '2025'
  unidade: um preço de venda de um produto, coletado em uma revenda em uma data (uma linha por revenda, produto e data de coleta)
  granularidade:
    espacial: revenda (CNPJ e endereço completo), com município, UF e região
    temporal: data da coleta (dia)
  formato_bruto: CSV (44 arquivos), um por semestre, em `.../shpc/dsas/glp/`; separador `;`, UTF-8 com BOM, CRLF
  lake:
    estado: convertido
    particoes:
    - ano
    - semestre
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
  - desde: '2004'
    mudanca: 'arquivo do 1º semestre de 2004 (amostra: preços de 10/05/2004 a 30/06/2004), com `valor_compra` preenchido em parte das linhas e `nome_bandeira` com um único valor distinto'
  - desde: '2020'
    mudanca: 'amostra do 1º semestre de 2020: `nome_bandeira` passa a ter 16 valores distintos e `valor_compra` ainda traz preço em parte das linhas, até 30/06/2020'
  - desde: '2025'
    mudanca: 'amostra de 2025: `valor_compra` vem vazio em todas as linhas; no 2º semestre de 2025 o CNPJ passa a vir só com os 14 dígitos, sem pontuação'
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# SHPC — Preços do GLP P13 (botijão de 13 kg), série semestral (2004 em diante)

## Resumo

Série histórica dos preços de revenda do gás liquefeito de petróleo envasilhado em botijão de 13 quilos (GLP P13), o gás de cozinha, levantados pela ANP numa pesquisa semanal em revendas, publicada em um arquivo por semestre desde 2004. Cada linha é o preço cobrado ao consumidor numa revenda identificada (CNPJ e endereço) em uma data de coleta, em reais por botijão de 13 kg. Os mesmos preços, de 2023 em diante, também aparecem nos arquivos mensais (`shpc-glp-mensal`).

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/shpc-glp` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | semestral (arquivos por semestre, com preços coletados semanalmente); o catálogo do fetcher vai do 1º semestre de 2004 ao 2º de 2025, e a página oficial já lista o 1º semestre de 2026 |
| Cobertura | 2004 a 2025 |
| Unidade (uma linha) | um preço de venda de um produto, coletado em uma revenda em uma data (uma linha por revenda, produto e data de coleta) |
| Granularidade | espacial: revenda (CNPJ e endereço completo), com município, UF e região; temporal: data da coleta (dia) |
| Formato bruto | CSV (44 arquivos), um por semestre, em `.../shpc/dsas/glp/`; separador `;`, UTF-8 com BOM, CRLF |
| Estado no lake | convertido |
| Partições | `ano`, `semestre` |
| Chave | `cnpj`, `nome_produto`, `data_coleta` |
| Colunas | 16 |
| Unidades de medida | `valor_venda`: R$ por litro (gasolina, etanol, diesel), R$ por m³ (GNV) ou R$ por botijão de 13 kg (GLP), conforme `unidade_medida`; `valor_compra`: R$ por litro, R$ por m³ ou R$ por botijão de 13 kg, conforme `unidade_medida` |
| Dados pessoais | `nome_revenda` (razão social de pessoa jurídica (revenda)); `cnpj` (CNPJ de pessoa jurídica); `nome_rua` (endereço do estabelecimento da revenda); `numero_rua` (endereço do estabelecimento da revenda); `complemento` (endereço do estabelecimento da revenda); `nome_bairro` (endereço do estabelecimento da revenda); `cep` (endereço do estabelecimento da revenda) |
| Eras | 2004: arquivo do 1º semestre de 2004 (amostra: preços de 10/05/2004 a 30/06/2004), com `valor_compra` preenchido em parte das linhas e `nome_bandeira` com um único valor distinto; 2020: amostra do 1º semestre de 2020: `nome_bandeira` passa a ter 16 valores distintos e `valor_compra` ainda traz preço em parte das linhas, até 30/06/2020; 2025: amostra de 2025: `valor_compra` vem vazio em todas as linhas; no 2º semestre de 2025 o CNPJ passa a vir só com os 14 dígitos, sem pontuação |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/dsas/glp/glp-<AAAA>-<SS>.csv` (`<SS>` = 01 ou 02), 44 arquivos de 2004-01 a 2025-02; o 1º semestre de 2022 se chama `precos-semestrais-glp-2022-01.csv` e há outra variação de nome (`precos-semestrais-glp<AAAA>-01.csv`).
- Tamanhos conferidos na amostra (2026-11-15): 2004-S1 7.158.338 bytes; 2009-S1 31.632.444; 2014-S2 33.979.109; 2020-S1 18.844.490; 2025-S1 12.008.451; 2025-S2 8.692.179.
- Cada arquivo traz a pesquisa de preços de revenda (Levantamento de Preços de Combustíveis, LPC) da Superintendência de Defesa da Concorrência (SDC), feita semanalmente por empresa contratada; a pesquisa abrange gasolina C, etanol hidratado, óleo diesel B, GNV e GLP P13 (metadados da ANP, conferidos em 2026-11-15).
- A página oficial foi atualizada em 13/11/2026 e a ANP indica periodicidade "semanal, mensal e semestral" para a série, conforme o tipo de arquivo.
- Os arquivos da ANP (CSV com separador `;`, UTF-8 com BOM e CRLF) têm uma linha de cabeçalho com 16 colunas; os decimais usam vírgula e as datas, `dd/mm/aaaa`. No bruto do fetcher o nome é `<base>_<período>@AAAAMMDD.<ext>`, em que o sufixo é a data de modificação informada pela fonte ou, se o servidor não informa, a data do download.
- A página oficial lista também o 1º semestre de 2026 (`glp-2026-01.csv`), que o catálogo do fetcher ainda não inclui; de 2023 em diante os mesmos preços estão nos arquivos mensais (`shpc-glp-mensal`).

## Conteúdo

- **Uma linha é o preço do botijão P13 numa revenda em uma data de coleta.** O único produto é `GLP`, sempre em `R$ / 13 kg`.
- **Dimensão da amostra do lake.** Os 6 arquivos amostrados (2004-S1, 2009-S1, 2014-S2, 2020-S1, 2025-S1 e 2025-S2) somam 698.761 linhas, de 45.925 a 213.453 por semestre, com 33.999 CNPJs distintos; a série completa tem 44 semestres.
- **Chave.** Na amostra, a combinação `cnpj`, `nome_produto` e `data_coleta` não se repete (698.761 linhas e 698.761 combinações).
- **Faixa de preços na amostra.** O preço mediano passa de R$ 30 em 2004 para R$ 35 em 2009, R$ 44 em 2014, R$ 70 em 2020 e R$ 110 em 2025; o máximo de 2025 é R$ 170.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2004 | `shpc-glp-S1` (16) |
| 2009 | `shpc-glp-S1` (16) |
| 2014 | `shpc-glp-S2` (16) |
| 2020 | `shpc-glp-S1` (16) |
| 2025 | `shpc-glp-S1` (16); `shpc-glp-S2` (16) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/shpc-glp.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do dicionário de campos do documento de metadados da ANP (`metadados-serie-historica-precos-combustiveis-1.pdf`, atualizado em 06/03/2026), comum a todos os arquivos da série.
A fonte não traz tabela de códigos; as listas de `nome_produto`, `unidade_medida` e `sigla_regiao` abaixo são os valores conferidos na amostra do lake.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `sigla_regiao` | `Regiao - Sigla` | texto | Sigla da região do país em que fica a revenda pesquisada (CO, N, NE, S ou SE). | — | — |
| `sigla_uf` | `Estado - Sigla` | texto | Sigla da unidade da federação da revenda pesquisada. | — | — |
| `nome_municipio` | `Municipio` | texto | Nome do município da revenda pesquisada, em caixa alta, como a fonte publica. | — | — |
| `nome_revenda` | `Revenda` | texto | Razão social ou nome fantasia da revenda pesquisada, como a fonte publica. | — | — |
| `cnpj` | `CNPJ da Revenda` | texto | CNPJ da revenda pesquisada, como a fonte publica: com máscara (99.999.999/9999-99) na maior parte dos arquivos e só com os 14 dígitos em parte dos de 2025; a máscara não é removida. | — | — |
| `nome_rua` | `Nome da Rua` | texto | Logradouro do endereço da revenda, como a fonte publica. | — | — |
| `numero_rua` | `Numero Rua` | texto | Número do endereço da revenda (texto: admite S/N e complementos). | — | — |
| `complemento` | `Complemento` | texto | Complemento do endereço da revenda, como a fonte publica. | — | — |
| `nome_bairro` | `Bairro` | texto | Bairro do endereço da revenda, como a fonte publica. | — | — |
| `cep` | `Cep` | texto | CEP da revenda, como a fonte publica, com hífen (99999-999). | — | — |
| `nome_produto` | `Produto` | texto | Produto pesquisado (GASOLINA, GASOLINA ADITIVADA, ETANOL, DIESEL, DIESEL S10, GNV, GLP). | — | — |
| `data_coleta` | `Data da Coleta` | data | Data em que o preço foi coletado na revenda. | — | — |
| `valor_venda` | `Valor de Venda` | decimal | Preço de venda ao consumidor final, na unidade de unidade_medida. | R$ | — |
| `valor_compra` | `Valor de Compra` | decimal | Preço de compra (distribuição) pago pela revenda, na unidade de unidade_medida; só consta de parte dos arquivos até 2020 e fica nulo nos demais. | R$ | — |
| `unidade_medida` | `Unidade de Medida` | texto | Unidade a que se refere o preço (R$ / litro, R$ / m³, R$ / 13Kg), como a fonte publica; a grafia do GNV varia entre arquivos (R$ / m3 e R$ / m³). | — | — |
| `nome_bandeira` | `Bandeira` | texto | Bandeira (distribuidora de que a revenda é vinculada) ou BRANCA, como a fonte publica. | — | — |

## No lake

- Dataset `anp/shpc-glp`, particionado por `ano` e `semestre` (`S1`, `S2`); um Parquet por arquivo da fonte, no padrão `ano=<AAAA>/semestre=<S1|S2>/shpc-glp_<AAAA>-<S1|S2>.parquet`. Até novembro de 2026 o fetcher gravava o semestre no bruto como `-01`/`-02` (`shpc-glp_2004-01`); esses arquivos têm o mesmo conteúdo dos `-S1`/`-S2` e o conversor os trata como o mesmo semestre: um Parquet por semestre, sem linhas duplicadas.
- Todas as 16 colunas da fonte são mantidas, com os mesmos nomes (inclusive espaços e maiúsculas); `data_coleta` vira data, `valor_venda` e `valor_compra` viram decimal (ponto decimal) e as demais ficam como texto. Os espaços sobrando antes do CNPJ na fonte (` 49.051.667/0001-02`) são removidos.

## Cuidados de uso

- **A pontuação do CNPJ muda no 2º semestre de 2025.** Até o 1º semestre de 2025 o CNPJ vem como `61.602.199/0240-54`; no 2º semestre de 2025, só com os dígitos. Normalize (remova `.`, `/` e `-`) antes de juntar semestres ou com os arquivos mensais.
- **`valor_compra`.** Só aparece em arquivos antigos, de forma parcial (na amostra, 14.836 das 45.925 linhas de 2004, 84.821 das 199.939 de 2009, 53.198 das 213.453 de 2014 e 29.325 das 114.241 de 2020), e termina em 2020; em 2025 a coluna é vazia.
- **`nome_bandeira` de uma só marca em 2004.** Na amostra de 2004 a coluna tem um único valor distinto; nas de 2020 e 2025, de 13 a 16 valores. Não compare participação por bandeira entre épocas sem checar a codificação.
- **Sobreposição com `shpc-glp-mensal`.** De 2023 em diante os mesmos preços também estão nos arquivos mensais (em novembro de 2025 a amostra tem 9.872 linhas nos dois). Escolha uma série por período para não contar duas vezes. Conferido no lake convertido: de 2023-01 a 2026-06 são 42 meses nos dois lados, todos com a mesma contagem de linhas por mês.
- **É uma pesquisa por amostra, não um censo de preços.** A ANP contrata uma empresa que coleta semanalmente os preços numa amostra de revendas; a mesma revenda não aparece em todas as semanas e o número de linhas por data varia muito (cai na sexta e no fim de semana, quando há pouca coleta). Não leia a contagem de linhas como número de postos.
- **O preço é de botijão, não de quilo.** Divida por 13 para obter o preço por quilo.
- **Dados pessoais.** As colunas `nome_revenda`, `cnpj` e as de endereço identificam o estabelecimento (pessoa jurídica) em que o preço foi coletado; em revendas individuais, a razão social pode conter o nome do titular. São dados públicos da ANP, mas evite divulgá-los de forma que exponha uma pessoa física.

## Exemplos

Preço mediano do botijão de 13 kg por UF no 2º semestre de 2025 (amostra do lake: `ano=2025`, `semestre=S2`):

```python
import duckdb

duckdb.sql("""
    SELECT "Estado - Sigla" AS uf,
           count(*) AS coletas,
           median("Valor de Venda") AS preco_mediano
    FROM read_parquet('lake/anp/shpc-glp/**/*.parquet', hive_partitioning = true, union_by_name = true)
    WHERE ano = 2025 AND semestre = 'S2'
    GROUP BY uf
    ORDER BY preco_mediano DESC
    LIMIT 10
""").show()
```

## Referências

- Página oficial da série: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/serie-historica-de-precos-de-combustiveis
- Metadados (dicionário de campos): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/shpc/metadados-serie-historica-precos-combustiveis-1.pdf
- Lei do Petróleo (Lei nº 9.478/1997), art. 8º, que fundamenta o acompanhamento de preços pela ANP, conforme a página oficial.
