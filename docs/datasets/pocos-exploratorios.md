---
dataset:
  id: pocos-exploratorios
  fonte: anp
  titulo: Poços exploratórios em blocos
  resumo: Retrato mensal dos poços exploratórios perfurados em blocos sob contrato desde 1998, com bloco, bacia, operador, datas, profundidade e notificação de descoberta.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-exploracao
  licenca: Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal; o fetcher lê um CSV por mês, de 2023-03 a 2026-07 (41 arquivos), cada um com todos os poços exploratórios desde 1998
  cobertura:
    inicio: 2023-03
    fim: 2026-07
  unidade: um poço exploratório em blocos sob contrato, na posição do mês do arquivo (a partição `ano`/`mes` é o mês do retrato)
  granularidade:
    espacial: poço exploratório, com bloco, bacia (e grupo de bacias a partir de 2024), estado (sigla) e ambiente
    temporal: mês do retrato (partições `ano` e `mes`); datas de perfuração, conclusão e descoberta no poço
  formato_bruto: CSV em UTF-8 com BOM, separado por vírgula
  lake:
    estado: convertido
    particoes:
    - ano
    - mes
    chave: []
    colunas: 19
  unidades_de_medida:
    profundidade_final: m
  dados_pessoais:
  - coluna: nome_operador
    categoria: nome fantasia de empresa operadora (pessoa jurídica)
  eras:
  - desde: 2023-03
    mudanca: '10 colunas: sem `nome_bacias_agrupadas`, sem profundidade final e sem a marca de pré-sal; `data_hora_notificacao_descoberta`'
  - desde: 2024-01
    mudanca: '12 colunas: entram `nome_bacias_agrupadas` e `profundidade_final`'
  - desde: 2024-11
    mudanca: '13 colunas: `data_primeira_notificacao_descoberta` e `fluido_notificacao_descoberta`; o arquivo da amostra tem só 129 linhas'
  - desde: 2025-09
    mudanca: '14 colunas: entra `atingiu_pre_sal` e a coluna de data passa a se chamar `data_primeira_descoberta`'
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Poços exploratórios em blocos

## Resumo

Dados gerais dos poços exploratórios que tiveram a perfuração iniciada a partir de 1998, a cada mês, com o bloco sob contrato, a bacia, o estado, o ambiente, o operador, as datas de início e conclusão, a profundidade final, a indicação de que atingiu o pré-sal e a notificação de descoberta de hidrocarbonetos (data e fluido). Cada arquivo mensal é um retrato completo do painel dinâmico da fase de exploração (todos os poços desde 1998), não só os do mês: as linhas se repetem de um mês para o seguinte.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/pocos-exploratorios` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-exploracao |
| Licença | Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal; o fetcher lê um CSV por mês, de 2023-03 a 2026-07 (41 arquivos), cada um com todos os poços exploratórios desde 1998 |
| Cobertura | 2023-03 a 2026-07 |
| Unidade (uma linha) | um poço exploratório em blocos sob contrato, na posição do mês do arquivo (a partição `ano`/`mes` é o mês do retrato) |
| Granularidade | espacial: poço exploratório, com bloco, bacia (e grupo de bacias a partir de 2024), estado (sigla) e ambiente; temporal: mês do retrato (partições `ano` e `mes`); datas de perfuração, conclusão e descoberta no poço |
| Formato bruto | CSV em UTF-8 com BOM, separado por vírgula |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | — |
| Colunas | 19 |
| Unidades de medida | `profundidade_final`: m |
| Dados pessoais | `nome_operador` (nome fantasia de empresa operadora (pessoa jurídica)) |
| Eras | 2023-03: 10 colunas: sem `nome_bacias_agrupadas`, sem profundidade final e sem a marca de pré-sal; `data_hora_notificacao_descoberta`; 2024-01: 12 colunas: entram `nome_bacias_agrupadas` e `profundidade_final`; 2024-11: 13 colunas: `data_primeira_notificacao_descoberta` e `fluido_notificacao_descoberta`; o arquivo da amostra tem só 129 linhas; 2025-09: 14 colunas: entra `atingiu_pre_sal` e a coluna de data passa a se chamar `data_primeira_descoberta` |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- 41 CSV mensais de 2023-03 a 2026-07 em `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/gcep/arquivos-fase-de-exploracao/painel-dinamico-da-fase-de-exploracao/pocos-exploratorios/<ano>/` (nomes por mês, como `marco.csv` em 2023 e `pocos-exploratorios-jul.csv` em 2026). Os arquivos da amostra têm de 13 KB (2024-11) a 198 KB (2026-07).
- Fonte do dado, segundo o metadado "Poços Exploratórios em Blocos" (DOCX, de dados abertos da Fase de Exploração): ANP/SEP (Superintendência de Exploração), a partir do SIGEP; atualização mensal; contato sigep_sep@anp.gov.br. A página oficial lista os arquivos de 2023-02 a 2026-10; o fetcher tem até 2026-07.
- No bruto: `fase-exploracao-pocos-exploratorios/pocos-exploratorios_<AAAA>-<MM>@AAAAMMDD.csv`, com o sufixo da data da coleta.

## Conteúdo

- **Retrato cumulativo.** Cada mês traz todos os poços exploratórios iniciados desde 25/01/1998: 1.570 (2023-03), 1.732 (2023-04), 1.605 (2024-01), 1.792 (2025-09) e 1.798 (2026-07), com o mais recente iniciado em 23/09/2025 e 14/07/2026 nos dois últimos. A contagem não cresce monotonicamente (2023-04 tem mais que 2024-01).
- **Notificação de descoberta.** Em 2026-07, 882 dos 1.798 poços têm data de primeira descoberta e 1.058 têm fluido notificado (as duas colunas não coincidem em número de linhas preenchidas).
- **Estados e bacias.** O estado vem em sigla (19 valores em 2026-07), e as bacias são 25 em 2026-07 (como `Campos`, `Santos` e `Potiguar`), agrupadas em quatro grupos.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2023 | `pocos-exploratorios-03` (10); `pocos-exploratorios-04` (10) |
| 2024 | `pocos-exploratorios-01` (12); `pocos-exploratorios-11` (13) |
| 2025 | `pocos-exploratorios-09` (14) |
| 2026 | `pocos-exploratorios-07` (14) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/pocos-exploratorios.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do metadado "Poços Exploratórios em Blocos" (DOCX da ANP), que descreve a era mais nova (14 colunas, sem os três nomes de coluna antigos); as colunas anteriores têm a descrição da homônima. A coluna *Período* mostra em que meses cada coluna existe.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_poco_anp` | `POÇO ANP` | texto | Nome do poço na ANP. | — | 2023-03 a 2026-07 |
| `nome_bloco` | `BLOCO` | texto | Nome (código) do bloco. | — | 2023-03 a 2026-07 |
| `nome_bacia` | `BACIA` | texto | Nome da bacia sedimentar, como a fonte publica. | — | 2023-03 a 2026-07 |
| `sigla_uf` | `ESTADO` | texto | Sigla da unidade da federação do poço. | — | 2023-03 a 2026-07 |
| `ambiente` | `AMBIENTE` | texto | Ambiente (mar ou terra), como a fonte publica. | — | 2023-03 a 2026-07 |
| `nome_operador` | `OPERADOR` | texto | Nome da empresa operadora, como a fonte publica. | — | 2023-03 a 2026-07 |
| `data_hora_inicio_perfuracao` | `INÍCIO DA PERFURAÇÃO` | data e hora | Instante de início da perfuração; os arquivos mais novos trazem a hora, os antigos só a data (meia-noite). | — | 2023-03 a 2026-07 |
| `data_hora_conclusao_poco` | `CONCLUSÃO DO POÇO` | data e hora | Instante de conclusão do poço; os arquivos mais novos trazem a hora, os antigos só a data (meia-noite). | — | 2023-03 a 2026-07 |
| `houve_notificacao_descoberta` | `NOTIFICAÇÃO DE DESCOBERTA ?` / `Notificação de Descoberta` | lógico | Se o poço teve notificação de descoberta. | — | 2023-03 a 2026-07 |
| `data_hora_notificacao_descoberta` | `DATA DA NOTIFICAÇÃO DE DESCOBERTA` | data e hora | Instante da notificação de descoberta; os arquivos mais novos trazem a hora, os antigos só a data (meia-noite). | — | 2023-03 a 2026-07 |
| `ano_registro` | `ano` / `ano_dado` | inteiro | Ano do registro dentro do arquivo (o ano da perfuração ou do conjunto agregado), que pode diferir do ano do nome do arquivo (partição ano); por isso não se chama ano. | — | 2023-03 a 2026-07 |
| `quantidade_pocos_exploratorios` | `Quantidade de Poços Exploratórios` | inteiro | Quantidade de poços exploratórios do ano, no arquivo agregado. | — | 2023-03 a 2026-07 |
| `nome_bacias_agrupadas` | `BACIAS AGRUPADAS` | texto | Grupo de bacias (maduras, nova fronteira, margem leste...). | — | 2023-03 a 2026-07 |
| `profundidade_final` | `PROFUNDIDADE FINAL (m)` | número | Profundidade final do poço. | m | 2023-03 a 2026-07 |
| `data_primeira_notificacao_descoberta` | `DATA DA 1ª NOTIFICAÇÃO DE DESCOBERTA` | data | Data da primeira notificação de descoberta do poço. | — | 2023-03 a 2026-07 |
| `fluido_notificacao_descoberta` | `FLUIDO NOTIFICAÇÃO DESCOBERTA` | texto | Fluido da notificação de descoberta (petróleo, gás ou ambos). | — | 2023-03 a 2026-07 |
| `atingiu_pre_sal` | `ATINGIU PRÉ-SAL?` | lógico | Se o poço atingiu o pré-sal. | — | 2023-03 a 2026-07 |
| `data_primeira_descoberta` | `DATA 1ª DESCOBERTA` | data | Data da primeira descoberta do poço. | — | 2023-03 a 2026-07 |

## No lake

- Dataset `anp/pocos-exploratorios`, particionado por `ano` e `mes`: um Parquet por CSV, `ano=<AAAA>/mes=<MM>/pocos-exploratorios_<AAAA>-<MM>.parquet`.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).

## Cuidados de uso

- **Todos os poços em cada arquivo.** Não some os arquivos mensais: cada um repete os poços do anterior. Para uma série de poços perfurados por ano, use um único arquivo (o mais recente) e agrupe por ano de `data_hora_inicio_perfuracao`.
- **Arquivo incompleto em 2024-11.** O da amostra tem só 129 linhas (13 KB), com início de perfuração de 27/01/1998 a 15/11/2017, enquanto os outros meses têm 1.570 a 1.798; não é um retrato completo, e a causa não é explicada pela fonte. Não use 2024-11 para contagens.
- **Colunas mudam com o tempo.** Os arquivos de 2023 têm 10 colunas; o de 2026-07, 14. A coluna da data de descoberta tem três nomes (`data_hora_notificacao_descoberta`, `data_primeira_notificacao_descoberta`, `data_primeira_descoberta`); ao empilhar, una por nome e normalize os três. Use `union_by_name` e `coalesce`.
- **Linha sem nome de poço.** Cada um dos arquivos de 2023-03 a 2025-09 da amostra tem uma linha com `nome_poco_anp` vazio (1.569 nomes distintos em 1.570 linhas, em 2023-03); o de 2026-07 não tem. Fora essa linha, `nome_poco_anp` é único dentro do arquivo; a chave do dataset fica vazia.
- **Poços que tiveram descoberta, mas não fluido.** Em 2026-07, 882 poços têm data de descoberta e 1.058 têm fluido preenchido; a diferença não é explicada pela fonte.
- **Estado em sigla, ambiente em maiúsculas.** Em outros datasets da ANP, o estado vem por extenso; use uma tabela de siglas.
- **Dados pessoais.** Não há: poços, blocos e empresas operadoras.

## Exemplos

Poços exploratórios por ano de início da perfuração, com a proporção de poços com notificação de descoberta, no retrato de 2026-07 (as datas vêm em texto, como DD/MM/AAAA):

```python
import duckdb

duckdb.sql("""
    SELECT year(strptime("INÍCIO DA PERFURAÇÃO", '%d/%m/%Y')) AS ano_perfuracao,
           count(*) AS pocos,
           count(*) FILTER (WHERE "NOTIFICAÇÃO DE DESCOBERTA ?" = 'Sim') AS com_descoberta
    FROM read_parquet('lake/anp/pocos-exploratorios/ano=2026/mes=07/*.parquet')
    GROUP BY 1
    ORDER BY 1 DESC
    LIMIT 10
""").show()
```

## Referências

- Fase de exploração (dados abertos): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-exploracao
- Metadado "Poços Exploratórios em Blocos": https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/gcep/arquivos-fase-de-exploracao/painel-dinamico-da-fase-de-exploracao/pocos-exploratorios/metadado-pocos-exploratorios.pdf (o arquivo é um DOCX apesar da extensão)
