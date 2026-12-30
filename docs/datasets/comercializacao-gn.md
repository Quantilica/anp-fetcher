---
dataset:
  id: comercializacao-gn
  fonte: anp
  titulo: 'Comercialização de gás natural: preços e volumes por agregação (distribuidoras, produtores e comercializadores)'
  resumo: 'Preço médio ponderado e volume diário de venda de gás natural, por mês, em três tabelas: vendas às distribuidoras e consumidores livres, entre produtores e comercializadores de gás rico e entre comercializadores de gás processado.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/comercializacao-de-gas-natural
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal; as três tabelas foram atualizadas em 19/10/2026, segundo a página oficial, e os metadados são de 22/04/2026
  cobertura:
    inicio: 2019-09
    fim: 2026-08
  unidade: o preço médio e o volume diário de venda de gás natural num mês, para uma agregação (região e tipo de mercado, bacia ou total)
  granularidade:
    espacial: região agregada (distribuidoras), bacia agregada (produtores) ou nacional (comercializadores)
    temporal: mês (colunas `ano` e `mes`)
  formato_bruto: 3 CSV em UTF-16 little-endian com BOM, separador `;`, CRLF e cabeçalho entre aspas; decimais com vírgula
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 7
  unidades_de_medida:
    preco_medio: R$ por MMBtu (com impostos)
    volume_medio_diario: mil m³ por dia (média diária do mês)
  dados_pessoais: nenhum
  eras:
  - desde: '2019'
    mudanca: '`cgn-distribuidoras` e `cgn-produtores` começam em setembro de 2019 (84 meses até agosto de 2026)'
  - desde: '2021'
    mudanca: '`cgn-comercializadores` começa em dezembro de 2021 (57 meses até agosto de 2026)'
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Comercialização de gás natural: preços e volumes por agregação (distribuidoras, produtores e comercializadores)

## Resumo

Dados abertos de comercialização de gás natural divulgados mensalmente pela ANP a partir de informações declaradas pelas empresas (art. 12 da Resolução ANP nº 52/2011), em três tabelas: (1) vendas de gás natural às distribuidoras e consumidores livres autorizados pelos estados, agregadas por região e tipo de mercado (térmico ou não térmico); (2) vendas entre produtores e comercializadores de gás rico (não processado), agregadas por bacia sedimentar; e (3) vendas de gás processado entre comercializadores, na saída das unidades de processamento, terminais de GNL ou pontos de entrada e saída do sistema de transporte. As agregações existem para preservar o sigilo comercial dos agentes; cada linha traz o preço médio ponderado pelo volume e o volume médio diário do mês.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/comercializacao-gn` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/comercializacao-de-gas-natural |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal; as três tabelas foram atualizadas em 19/10/2026, segundo a página oficial, e os metadados são de 22/04/2026 |
| Cobertura | 2019-09 a 2026-08 |
| Unidade (uma linha) | o preço médio e o volume diário de venda de gás natural num mês, para uma agregação (região e tipo de mercado, bacia ou total) |
| Granularidade | espacial: região agregada (distribuidoras), bacia agregada (produtores) ou nacional (comercializadores); temporal: mês (colunas `ano` e `mes`) |
| Formato bruto | 3 CSV em UTF-16 little-endian com BOM, separador `;`, CRLF e cabeçalho entre aspas; decimais com vírgula |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 7 |
| Unidades de medida | `preco_medio`: R$ por MMBtu (com impostos); `volume_medio_diario`: mil m³ por dia (média diária do mês) |
| Dados pessoais | nenhum |
| Eras | 2019: `cgn-distribuidoras` e `cgn-produtores` começam em setembro de 2019 (84 meses até agosto de 2026); 2021: `cgn-comercializadores` começa em dezembro de 2021 (57 meses até agosto de 2026) |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa três arquivos de `https://www.gov.br/anp/pt-br/assuntos/movimentacao-estocagem-e-comercializacao-de-gas-natural/acompanhamento-do-mercado-de-gas-natural/ppg/`: `distribuidoras-consumidores-livres.csv` (vendas às distribuidoras e consumidores livres), `vendas-aos-comercializadores.csv` (vendas entre comercializadores de gás processado) e `vendas-entre-produtores.csv` (vendas entre produtores e comercializadores de gás rico); todos atualizados em 19/10/2026 segundo a página oficial.
- No bruto os arquivos se chamam `cgn-distribuidoras@AAAAMMDD.csv` (40.908 bytes, 420 linhas de dados), `cgn-comercializadores@AAAAMMDD.csv` (2.284 bytes, 57 linhas) e `cgn-produtores@AAAAMMDD.csv` (14.906 bytes, 252 linhas), em que o sufixo é a data de modificação informada pela fonte ou, se o servidor não informa, a data do download. Os arquivos estão em UTF-16, o que o conversor lê corretamente.
- Metadados em PDF (22/04/2026, Superintendência de Infraestrutura e Movimentação, SIM/ANP): `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-comercializacao-de-gas-natural/metadados-vendas-distribuidoras-ou-consumidores-livres.pdf`, `.../metadados-vendas-entre-produtores.pdf` e `.../metadados-vendas-aos-comercializadores.pdf`. Fonte do dado: SIM/ANP, dado declaratório das empresas (art. 12 da Resolução ANP nº 52/2011).
- A página oficial remete ao Boletim Mensal de Comercialização de Gás Natural para mais informações.

## Conteúdo

- **Três tabelas num dataset.** O lake guarda um Parquet por tabela, e a coluna *Arquivos* do dicionário mostra a que tabela cada coluna pertence; `ano`, `mes`, o preço e o volume existem nas três.

| Tabela (Parquet) | O que é uma linha | Linhas | Período | Colunas próprias |
|---|---|---|---|---|
| `cgn-distribuidoras` | vendas a distribuidoras e consumidores livres, num mês, por tipo de mercado e região agregada | 420 | 2019-09 a 2026-08 | `tipo_mercado`, `nome_regiao_agregada` |
| `cgn-produtores` | vendas entre produtores e comercializadores de gás rico, num mês, por bacia agregada | 252 | 2019-09 a 2026-08 | `nome_bacia_agregada` |
| `cgn-comercializadores` | vendas de gás processado entre comercializadores, num mês (total nacional) | 57 | 2021-12 a 2026-08 | nenhuma |

- **Agregações.** Em `cgn-distribuidoras` há cinco grupos por mês: mercado Não Térmico em Norte-Nordeste, Sudeste e Sul-Centro-Oeste e mercado Térmico em Norte-Nordeste e Sudeste-Sul-Centro-Oeste (84 meses vezes 5 grupos = 420 linhas). Em `cgn-produtores` há três por mês: Santos, Campos e Demais Bacias (84 vezes 3 = 252).
- **Chaves.** Em cada tabela, `ano`, `mes` e as colunas de agregação identificam a linha (420, 252 e 57 combinações distintas em 420, 252 e 57 linhas).
- **Preço ausente.** `preco_medio` vem vazio em 94 das 420 linhas de `cgn-distribuidoras` e em 13 das 252 de `cgn-produtores`; as 57 linhas de `cgn-comercializadores` têm preço.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `cgn-comercializadores` (4); `cgn-distribuidoras` (6); `cgn-produtores` (5) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/comercializacao-gn.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos três documentos de metadados da ANP (22/04/2026), que descrevem as mesmas variáveis. Os nomes das colunas do lake são os do cabeçalho de cada arquivo (por exemplo, o metadado "Tipo Mercado" é a coluna `tipo_mercado`).
`ano` e `mes` são inteiros, o preço (`preco_medio`, com vírgula decimal na fonte) e o volume (`volume_medio_diario`) são `float64` e as demais colunas são texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `ano` | `Ano` | inteiro | Ano de referência do registro. | — | — |
| `mes` | `Mês` | inteiro | Mês de referência do registro (1 a 12). | — | — |
| `preco_medio` | `Preço em Reais por MMBtu` | número | Preço médio da comercialização de gás natural. | R$/MMBtu | — |
| `volume_medio_diario` | `Volume em mil metros cúbicos/dia` | número | Volume médio diário comercializado. | mil m³/dia | — |
| `tipo_mercado` | `TipoMercado` | texto | Tipo de mercado: térmico ou não térmico. | — | — |
| `nome_regiao_agregada` | `RegiãoAgregada` | texto | Região agregada (Norte-Nordeste, Sudeste, Sul-Centro-Oeste), como a fonte publica. | — | — |
| `nome_bacia_agregada` | `BaciaAgregada` | texto | Bacia ou grupo de bacias de origem do gás (Campos, Santos, demais bacias), como a fonte publica. | — | — |

## No lake

- Dataset `anp/comercializacao-gn`, sem partições: três Parquet, `cgn-distribuidoras.parquet`, `cgn-comercializadores.parquet` e `cgn-produtores.parquet`, cada um com as colunas do respectivo CSV (`ano` e `mes` inteiros, preço e volume `float64`, o resto texto).
- O conversor lê o UTF-16 e remove as aspas do cabeçalho; os números são lidos como `float64` (`preco_medio`, que a fonte escreve com vírgula decimal, e `volume_medio_diario`).

## Cuidados de uso

- **Números com vírgula decimal na fonte.** O preço e o volume são `float64`, e `mes` é inteiro (sem zero à esquerda na fonte): ordene e some direto, sem `replace` nem cast.
- **O preço é médio ponderado de uma agregação, não um preço de contrato.** Os dados são declaratórios, agregados para preservar o sigilo comercial; o preço inclui impostos e o volume é uma média diária do mês.
- **Preço vazio.** 94 linhas de `cgn-distribuidoras` e 13 de `cgn-produtores` não têm preço; não use zero no lugar.
- **Agregações diferentes em cada mercado.** `Sudeste` e `Sul-Centro-Oeste` só existem no mercado Não Térmico, e `Sudeste-Sul-Centro-Oeste` só no Térmico; compare regiões dentro do mesmo tipo de mercado.
- **Valor atípico em `cgn-comercializadores`.** O preço de dezembro de 2021 (206,6 R$/MMBtu) é mais que o dobro do de janeiro de 2022 (99,2); a fonte não comenta, e o valor não foi verificado.
- **Defasagem.** As tabelas vão até agosto de 2026 e foram atualizadas em 19/10/2026; o último mês pode ser revisado.
- **Dados pessoais.** Não há identificação de empresas (os dados são agregados por região, bacia ou total).

## Exemplos

Preço médio ponderado simples do gás vendido às distribuidoras no mercado não térmico por região agregada, em 2025:

```python
import duckdb

duckdb.sql("""
    SELECT "nome_regiao_agregada" AS regiao,
           count(*) AS meses,
           round(avg("preco_medio"), 2) AS preco_medio_rs_mmbtu,
           round(avg("volume_medio_diario")) AS volume_medio_mil_m3_dia
    FROM read_parquet('lake/anp/comercializacao-gn/cgn-distribuidoras.parquet')
    WHERE "ano" = 2025 AND "tipo_mercado" = 'Não Térmico'
    GROUP BY regiao
    ORDER BY regiao
""").show()
```

## Referências

- Página oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/comercializacao-de-gas-natural
- Metadados das vendas às distribuidoras ou consumidores livres: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-comercializacao-de-gas-natural/metadados-vendas-distribuidoras-ou-consumidores-livres.pdf
- Metadados das vendas entre produtores: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-comercializacao-de-gas-natural/metadados-vendas-entre-produtores.pdf
- Metadados das vendas aos comercializadores: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-comercializacao-de-gas-natural/metadados-vendas-aos-comercializadores.pdf
- Resolução ANP nº 52/2011 (art. 12), citada nos metadados como base da natureza declaratória dos dados.
