---
dataset:
  id: pp
  fonte: anp
  titulo: Processamento de petróleo e produção de derivados — planilhas dos dados estatísticos
  resumo: Totais mensais do petróleo refinado e da produção de derivados, gases combustíveis, derivados de xisto e de centrais petroquímicas e de outros produtores, de 2000 em diante, em m³ e barris.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/processamento-de-petroleo-e-producao-de-derivados
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal; planilhas atualizadas em 29/10/2026, com dados até setembro de 2026
  cobertura:
    inicio: 2000-01
    fim: 2026-09
  unidade: uma linha de mês (ou de total do ano) de uma tabela da planilha; os valores de cada ano ficam nas colunas `ANO AAAA`
  granularidade:
    espacial: Brasil (só o total geral de cada tabela dinâmica)
    temporal: mês (linhas) e ano (colunas `ANO AAAA`)
  formato_bruto: 'XLS: uma aba por planilha, com as tabelas dinâmicas em sequência e índice, títulos, notas e rodapés; quatro arquivos (`processamento-petroleo-m3.xls`, `processamento-petroleo-b.xls`, `producao-derivados-m3.xls`, `producao-derivados-b.xls`)'
  lake:
    estado: convertido
    particoes: []
    chave:
    - nome_planilha
    - nome_tabela
    - nome_mes
    colunas: 33
  unidades_de_medida:
    valor_ano_2000: conforme `nome_tabela`
    valor_ano_2001: conforme `nome_tabela`
    valor_ano_2002: conforme `nome_tabela`
    valor_ano_2003: conforme `nome_tabela`
    valor_ano_2004: conforme `nome_tabela`
    valor_ano_2005: conforme `nome_tabela`
    valor_ano_2006: conforme `nome_tabela`
    valor_ano_2007: conforme `nome_tabela`
    valor_ano_2008: conforme `nome_tabela`
    valor_ano_2009: conforme `nome_tabela`
    valor_ano_2010: conforme `nome_tabela`
    valor_ano_2011: conforme `nome_tabela`
    valor_ano_2012: conforme `nome_tabela`
    valor_ano_2013: conforme `nome_tabela`
    valor_ano_2014: conforme `nome_tabela`
    valor_ano_2015: conforme `nome_tabela`
    valor_ano_2016: conforme `nome_tabela`
    valor_ano_2017: conforme `nome_tabela`
    valor_ano_2018: conforme `nome_tabela`
    valor_ano_2019: conforme `nome_tabela`
    valor_ano_2020: conforme `nome_tabela`
    valor_ano_2021: conforme `nome_tabela`
    valor_ano_2022: conforme `nome_tabela`
    valor_ano_2023: conforme `nome_tabela`
    valor_ano_2024: conforme `nome_tabela`
    valor_ano_2025: conforme `nome_tabela`
    valor_ano_2026: conforme `nome_tabela`
    percentual_variacao_acumulado_ano: '%'
  dados_pessoais: nenhum
  eras:
  - desde: '2000'
    mudanca: petróleo refinado, derivados por refinaria e por UF e gases combustíveis desde janeiro de 2000
  - desde: '2001'
    mudanca: derivados de centrais petroquímicas e de xisto desde 2001; derivados de outros produtores desde 2003
  - desde: '2021'
    mudanca: segundo a fonte das planilhas, até 2020 os dados vinham das próprias empresas (Manguinhos, Petrobras, Riograndense, Univen e Dax Oil; Petrobras nos gases combustíveis e no xisto) e, a partir de 2021, da ANP conforme a Resolução ANP nº 729/2018; em 01/10/2021 a operação da Refinaria Landulpho Alves (RLAM) passou da Petrobras para a Refinaria de Mataripe S/A (nota da planilha)
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Processamento de petróleo e produção de derivados — planilhas dos dados estatísticos

## Resumo

Quatro planilhas Excel da ANP: o volume de petróleo refinado nas refinarias nacionais e a produção nacional de derivados de petróleo, cada uma em m³ e em barris. Juntas têm 16 tabelas: petróleo refinado por refinaria e por UF (com a origem nacional ou importada), derivados por refinaria e por UF e produto, gases combustíveis, derivados de centrais petroquímicas, de xisto e de outros produtores. As linhas são os meses (mais o total do ano) e as colunas os anos, de 2000 a 2026. O lake guarda só o total geral de cada tabela dinâmica, sem abertura por refinaria, UF ou produto; os dados detalhados estão em `pp-abertos`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/pp` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/processamento-de-petroleo-e-producao-de-derivados |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal; planilhas atualizadas em 29/10/2026, com dados até setembro de 2026 |
| Cobertura | 2000-01 a 2026-09 |
| Unidade (uma linha) | uma linha de mês (ou de total do ano) de uma tabela da planilha; os valores de cada ano ficam nas colunas `ANO AAAA` |
| Granularidade | espacial: Brasil (só o total geral de cada tabela dinâmica); temporal: mês (linhas) e ano (colunas `ANO AAAA`) |
| Formato bruto | XLS: uma aba por planilha, com as tabelas dinâmicas em sequência e índice, títulos, notas e rodapés; quatro arquivos (`processamento-petroleo-m3.xls`, `processamento-petroleo-b.xls`, `producao-derivados-m3.xls`, `producao-derivados-b.xls`) |
| Estado no lake | convertido |
| Partições | — |
| Chave | `nome_planilha`, `nome_tabela`, `nome_mes` |
| Colunas | 33 |
| Unidades de medida | `valor_ano_2000`: conforme `nome_tabela`; `valor_ano_2001`: conforme `nome_tabela`; `valor_ano_2002`: conforme `nome_tabela`; `valor_ano_2003`: conforme `nome_tabela`; `valor_ano_2004`: conforme `nome_tabela`; `valor_ano_2005`: conforme `nome_tabela`; `valor_ano_2006`: conforme `nome_tabela`; `valor_ano_2007`: conforme `nome_tabela`; `valor_ano_2008`: conforme `nome_tabela`; `valor_ano_2009`: conforme `nome_tabela`; `valor_ano_2010`: conforme `nome_tabela`; `valor_ano_2011`: conforme `nome_tabela`; `valor_ano_2012`: conforme `nome_tabela`; `valor_ano_2013`: conforme `nome_tabela`; `valor_ano_2014`: conforme `nome_tabela`; `valor_ano_2015`: conforme `nome_tabela`; `valor_ano_2016`: conforme `nome_tabela`; `valor_ano_2017`: conforme `nome_tabela`; `valor_ano_2018`: conforme `nome_tabela`; `valor_ano_2019`: conforme `nome_tabela`; `valor_ano_2020`: conforme `nome_tabela`; `valor_ano_2021`: conforme `nome_tabela`; `valor_ano_2022`: conforme `nome_tabela`; `valor_ano_2023`: conforme `nome_tabela`; `valor_ano_2024`: conforme `nome_tabela`; `valor_ano_2025`: conforme `nome_tabela`; `valor_ano_2026`: conforme `nome_tabela`; `percentual_variacao_acumulado_ano`: % |
| Dados pessoais | nenhum |
| Eras | 2000: petróleo refinado, derivados por refinaria e por UF e gases combustíveis desde janeiro de 2000; 2001: derivados de centrais petroquímicas e de xisto desde 2001; derivados de outros produtores desde 2003; 2021: segundo a fonte das planilhas, até 2020 os dados vinham das próprias empresas (Manguinhos, Petrobras, Riograndense, Univen e Dax Oil; Petrobras nos gases combustíveis e no xisto) e, a partir de 2021, da ANP conforme a Resolução ANP nº 729/2018; em 01/10/2021 a operação da Refinaria Landulpho Alves (RLAM) passou da Petrobras para a Refinaria de Mataripe S/A (nota da planilha) |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- O fetcher baixa quatro planilhas de `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos/de/arquivos-processamento-de-petroleo-e-producao-de-derivados/`: `processamento-petroleo-m3.xls`, `processamento-petroleo-b.xls`, `producao-derivados-m3.xls` e `producao-derivados-b.xls` (a página de dados estatísticos as lista como «Volume de petróleo refinado» e «Produção nacional de derivados de petróleo», atualizadas em 29/10/2026).
- Notas das planilhas: as quantidades negativas indicam que a quantidade produzida foi inferior à transferida para compor outros derivados; GLP inclui as UPGNs de LUBNOR, REDUC I e II, Catu e Candeias; coque inclui o energético e o não energético; `Outros não energéticos` inclui diluentes, resíduos não energéticos e GLP não energético; petróleo nacional e importado incluem condensado, e `Outras cargas` incluem resíduos reprocessados nas unidades de destilação.
- Não há metadados de colunas à parte para as planilhas; a descrição vem do índice e das notas. Os metadados em PDF existem para os CSV equivalentes (`pp-abertos`). Órgão responsável: Superintendência de Defesa da Concorrência (ANP/SDC).

## Conteúdo

- **Estrutura.** Quatro planilhas (`nome_planilha`): `processamento-petroleo-m3` e `-b` (2 tabelas cada) e `producao-derivados-m3` e `-b` (6 tabelas cada). Cada tabela tem 13 linhas (`Janeiro` a `Dezembro` e `Total do Ano`); são 208 linhas no total (16 tabelas).
- **Só o total.** Todas as tabelas são dinâmicas com filtros em «Tudo» (refinaria, UF, produto, origem); o lake só tem o total geral. Por isso as tabelas «por refinaria» e «por Unidade da Federação» trazem os mesmos totais (conferido: 115.743.517 m³ de petróleo refinado em 2024 nas duas), e é preciso usar só uma delas.
- **Coerência com o CSV.** O total de 2024 do CSV de processamento de petróleo (`pp-abertos`, 115.743.524 m³) é praticamente o da planilha (115.743.517 m³).
- **Gases combustíveis.** Estão em 10³ m³ na planilha em m³ e em bep (barris equivalentes de petróleo) na de barris; não são comparáveis com as demais tabelas.

| Tabela (`nome_tabela`, sem a unidade) | Planilhas e unidades | Anos com dado | Último mês do último ano | `Total do Ano` (ou `Média do Ano`) do último ano vazio em |
|---|---|---|---|---|
| Volume de petróleo refinado por refinaria e origem (nacional e importada) | `processamento-petroleo-b` (b), `processamento-petroleo-m3` (m³) | 2000 a 2026 | setembro | — |
| Volume de petróleo refinado por Unidade da Federação e origem (nacional e importada) | `processamento-petroleo-b` (b), `processamento-petroleo-m3` (m³) | 2000 a 2026 | setembro | — |
| Produção de derivados de petróleo por refinaria e produto | `producao-derivados-b` (b), `producao-derivados-m3` (m³) | 2000 a 2026 | setembro | — |
| Produção de derivados de petróleo (nas refinarias) por Unidade da Federação e produto | `producao-derivados-b` (b), `producao-derivados-m3` (m³) | 2000 a 2026 | setembro | `producao-derivados-m3` |
| Produção de gases combustíveis por refinaria | `producao-derivados-b` (bep), `producao-derivados-m3` (10³ m³) | 2000 a 2026 | setembro | `producao-derivados-m3` |
| Produção de derivados de petróleo por central petroquímica e produto | `producao-derivados-b` (b), `producao-derivados-m3` (m³) | 2001 a 2026 | setembro | `producao-derivados-m3` |
| Produção de derivados de xisto por produto | `producao-derivados-b` (b), `producao-derivados-m3` (m³) | 2001 a 2026 | setembro | `producao-derivados-m3` |
| Produção de derivados de petróleo por outros tipos de produtores e produto | `producao-derivados-b` (b), `producao-derivados-m3` (m³) | 2003 a 2026 | setembro | `producao-derivados-m3` |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/pp.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

Sem dicionário de dados à parte, as descrições vêm do índice e das notas das planilhas. As colunas `ANO AAAA` são uma por ano (2000 a 2026); o valor é o volume do mês e do ano, na unidade de `nome_tabela`.
`nome_planilha`, `nome_tabela` e `nome_tabela_fonte` são texto; `nome_mes` é texto por extenso; as colunas de ano e a variação são decimais.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_planilha` | `planilha` | texto | Identificador da planilha de origem, vindo do nome do arquivo (por exemplo ie-b, ie-m3). | — | — |
| `nome_tabela` | `tabela` | texto | Título da tabela dentro da planilha, sem o período, com a unidade ao fim (por exemplo Importação de petróleo (b)). | — | — |
| `nome_tabela_fonte` | `tabela_fonte` | texto | Título da tabela como a planilha o escreve, com o período coberto e as notas de rodapé. | — | — |
| `unidade` | `unidade` | texto | Unidade das linhas da tabela (b, m³, 10³ m³, bep, US$ FOB...), tirada do título da tabela. | — | — |
| `nome_mes` | `Mês` | texto | Linha da tabela: nome do mês (Janeiro a Dezembro) ou Total do Ano. | — | — |
| `valor_ano_2000` | `ANO 2000` | número | Valor da linha em 2000, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2001` | `ANO 2001` | número | Valor da linha em 2001, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2002` | `ANO 2002` | número | Valor da linha em 2002, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2003` | `ANO 2003` | número | Valor da linha em 2003, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2004` | `ANO 2004` | número | Valor da linha em 2004, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2005` | `ANO 2005` | número | Valor da linha em 2005, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2006` | `ANO 2006` | número | Valor da linha em 2006, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2007` | `ANO 2007` | número | Valor da linha em 2007, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2008` | `ANO 2008` | número | Valor da linha em 2008, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2009` | `ANO 2009` | número | Valor da linha em 2009, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2010` | `ANO 2010` | número | Valor da linha em 2010, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2011` | `ANO 2011` | número | Valor da linha em 2011, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2012` | `ANO 2012` | número | Valor da linha em 2012, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2013` | `ANO 2013` | número | Valor da linha em 2013, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2014` | `ANO 2014` | número | Valor da linha em 2014, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2015` | `ANO 2015` | número | Valor da linha em 2015, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2016` | `ANO 2016` | número | Valor da linha em 2016, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2017` | `ANO 2017` | número | Valor da linha em 2017, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2018` | `ANO 2018` | número | Valor da linha em 2018, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2019` | `ANO 2019` | número | Valor da linha em 2019, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2020` | `ANO 2020` | número | Valor da linha em 2020, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2021` | `ANO 2021` | número | Valor da linha em 2021, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2022` | `ANO 2022` | número | Valor da linha em 2022, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2023` | `ANO 2023` | número | Valor da linha em 2023, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2024` | `ANO 2024` | número | Valor da linha em 2024, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2025` | `ANO 2025` | número | Valor da linha em 2025, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `valor_ano_2026` | `ANO 2026` | número | Valor da linha em 2026, na unidade da coluna unidade; nulo onde a tabela não cobre o ano ou o mês. | — | — |
| `percentual_variacao_acumulado_ano` | `VARIAÇÃO DO ACUMULADO NO ANO (%)` | número | Variação do acumulado do ano em relação ao ano anterior. | % | — |

## No lake

- Dataset `anp/pp`, sem partições; um Parquet por planilha (`processamento-petroleo-m3.parquet`, `processamento-petroleo-b.parquet`, `producao-derivados-m3.parquet`, `producao-derivados-b.parquet`), cada um com as tabelas empilhadas (`nome_tabela` as distingue).
- As colunas `nome_planilha`, `nome_tabela` e `nome_tabela_fonte` são acrescentadas pelo conversor; os demais nomes vêm do cabeçalho das planilhas.

## Cuidados de uso

- **Tabelas repetidas.** As tabelas «por refinaria e …» e «por Unidade da Federação e …» têm os mesmos totais; as planilhas em m³ e em barris também são a mesma informação (barris = m³ × 6,28981). Use uma só por assunto.
- **`Total do Ano` pode estar vazio no ano corrente.** Na planilha `producao-derivados-m3`, cinco das seis tabelas têm `Total do Ano` de 2026 vazio, embora os meses de janeiro a setembro estejam preenchidos; some os meses.
- **Gases combustíveis em unidade própria** (10³ m³ ou bep), e valores negativos possíveis nas tabelas de derivados (veja Origem e coleta).
- **Tabela larga.** Os anos estão em colunas; desempilhe as colunas `ANO AAAA` para séries longas.
- **Dados pessoais.** Nenhum: são totais nacionais.

## Exemplos

Petróleo refinado por mês (m³) em 2024, 2025 e 2026:

```python
import duckdb

duckdb.sql("""
    SELECT "nome_mes", "valor_ano_2024", "valor_ano_2025", "valor_ano_2026"
    FROM read_parquet('lake/anp/pp/processamento-petroleo-m3.parquet')
    WHERE nome_tabela = 'Volume de petróleo refinado por refinaria e origem (nacional e importada) (m³)'
""").show()
```

## Referências

- Página dos dados abertos: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/processamento-de-petroleo-e-producao-de-derivados
- Página dos dados estatísticos: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-estatisticos
- Grupo `pp-abertos`: os mesmos dados em CSV, com refinaria, UF e produto.
