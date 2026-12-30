---
dataset:
  id: blocos-contrato
  fonte: anp
  titulo: Blocos sob contrato na fase de exploração
  resumo: 'Relação mensal dos blocos exploratórios sob contrato de E&P: operador, consórcio, bacia, rodada, período exploratório, vencimentos e poços perfurados.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-exploracao
  licenca: Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal (metadados da ANP); o lake guarda uma fotografia por mês
  cobertura:
    inicio: 2023-04
    fim: em-curso
  unidade: um bloco exploratório sob contrato em um mês de referência (uma linha por bloco em cada arquivo mensal)
  granularidade:
    espacial: bloco exploratório, com bacia, ambiente (terra ou mar) e grupo de bacias; sem coordenadas
    temporal: mês do arquivo (fotografia); as datas dentro do arquivo são datas de contrato
  formato_bruto: CSV mensal, separador ponto e vírgula, ISO-8859-1 ou UTF-8 com BOM, uma linha de cabeçalho
  lake:
    estado: convertido
    particoes:
    - ano
    - mes
    chave:
    - ano
    - mes
    - nome_bloco
    colunas: 22
  unidades_de_medida:
    area: mil km²
    quantidade_uts_compromissadas: unidades de trabalho (UT)
    quantidade_pocos_perfurados: poços (contagem)
  dados_pessoais:
  - coluna: nome_operador
    categoria: nome de empresas (pessoas jurídicas) operadoras e contratadas
  - coluna: descricao_contratados
    categoria: nome de empresas (pessoas jurídicas) operadoras e contratadas
  eras:
  - desde: 2023-04
    mudanca: '20 colunas: sem `nome_bacias_agrupadas` nem `regime_contratual`, e `nome_bacia` vem antes de `ambiente`'
  - desde: 2024-02
    mudanca: '22 colunas: entram `nome_bacias_agrupadas` e `regime_contratual` e a ordem passa a `ambiente`, `nome_bacias_agrupadas`, `nome_bacia`; a amostra não tem os meses entre 2023-05 e 2024-02, então o mês exato da mudança não foi conferido'
  - desde: 2024-12
    mudanca: '`regime_contratual` passa a trazer também `OP4_BE` e `OPartilha` (valores de rodada/ciclo da oferta permanente no lugar do regime) em parte dos blocos'
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Blocos sob contrato na fase de exploração

## Resumo

Fotografia mensal dos blocos exploratórios que estão sob contrato de exploração e produção de petróleo e gás natural com a ANP. Para cada bloco, traz o número do contrato, o operador e as empresas contratadas com sua participação, a bacia, o ambiente (terra ou mar), a rodada de licitação de origem, o período exploratório em curso, se há ou houve plano de avaliação de descobertas (PAD), as datas de assinatura, suspensão e vencimento dos períodos exploratórios, as unidades de trabalho comprometidas e os poços já perfurados. É o relatório «Blocos sob Contrato» do painel dinâmico da fase de exploração da ANP.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/blocos-contrato` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-exploracao |
| Licença | Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal (metadados da ANP); o lake guarda uma fotografia por mês |
| Cobertura | 2023-04 a em-curso |
| Unidade (uma linha) | um bloco exploratório sob contrato em um mês de referência (uma linha por bloco em cada arquivo mensal) |
| Granularidade | espacial: bloco exploratório, com bacia, ambiente (terra ou mar) e grupo de bacias; sem coordenadas; temporal: mês do arquivo (fotografia); as datas dentro do arquivo são datas de contrato |
| Formato bruto | CSV mensal, separador ponto e vírgula, ISO-8859-1 ou UTF-8 com BOM, uma linha de cabeçalho |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | `ano`, `mes`, `nome_bloco` |
| Colunas | 22 |
| Unidades de medida | `area`: mil km²; `quantidade_uts_compromissadas`: unidades de trabalho (UT); `quantidade_pocos_perfurados`: poços (contagem) |
| Dados pessoais | `nome_operador` (nome de empresas (pessoas jurídicas) operadoras e contratadas); `descricao_contratados` (nome de empresas (pessoas jurídicas) operadoras e contratadas) |
| Eras | 2023-04: 20 colunas: sem `nome_bacias_agrupadas` nem `regime_contratual`, e `nome_bacia` vem antes de `ambiente`; 2024-02: 22 colunas: entram `nome_bacias_agrupadas` e `regime_contratual` e a ordem passa a `ambiente`, `nome_bacias_agrupadas`, `nome_bacia`; a amostra não tem os meses entre 2023-05 e 2024-02, então o mês exato da mudança não foi conferido; 2024-12: `regime_contratual` passa a trazer também `OP4_BE` e `OPartilha` (valores de rodada/ciclo da oferta permanente no lugar do regime) em parte dos blocos |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Fonte:** ANP, Superintendência de Exploração (SEP); os dados vêm do SIGEP (Sistema de Informações Gerenciais de Exploração e Produção) e são o extrato do relatório «Blocos sob Contrato» do painel dinâmico da fase de exploração (metadados da ANP). A página oficial publica um CSV por mês, em ponto e vírgula.
- **Catálogo do fetcher:** 40 arquivos mensais, de 2023-04 a 2026-07 (conferido em 2026-11-15). A página oficial lista arquivos até out/2026 e o catálogo do fetcher vai só até jul/2026; os meses seguintes entram quando o catálogo for atualizado.
- A página oficial lista também fev/2023 e mar/2023 (endereço diferente, `blocos-sob-contrato.csv`); o catálogo do fetcher começa em abr/2023.
- **Codificação:** os arquivos variam, e os da amostra são ISO-8859-1 ou UTF-8 com BOM; o conversor lê os dois (conferido na amostra: sem texto corrompido nas colunas).
- **Cada arquivo é uma fotografia do mês, não um incremento:** o arquivo de um mês repete as linhas dos meses anteriores que continuam valendo e acrescenta ou retira as que mudaram.

## Conteúdo

- **O que é uma linha:** um bloco sob contrato num mês. Na amostra, `nome_bloco` é único dentro de cada arquivo (275 linhas de dados em 2023-04, 251 em 2024-02, 420 em 2024-12, 400 em 2025-10 e 419 em 2026-07, sem as 2 linhas de rodapé que os quatro primeiros arquivos carregam), enquanto `numero_contrato` repete quando um contrato reúne mais de um bloco (400 linhas e 398 contratos distintos em 2025-10).
- **Fase e período:** `nome_periodo_exploratorio` diz em que etapa o bloco está (valores observados: 1º PE, 2º PE, SUSPENSO e PRORROGADO POR PAD) e `data_vencimento_fase_exploratoria` o prazo final; `possui_pad` marca blocos com plano de avaliação de descobertas (266 de 2.043 linhas da amostra).
- **Ambiente:** 1.261 linhas de terra e 782 de mar na amostra (soma dos seis arquivos da amostra, sem as linhas de rodapé).
- **Metadados da ANP:** descrevem 21 campos (inclusive `nome_bacias_agrupadas`); o arquivo atual tem 22 colunas, e `regime_contratual` não consta do dicionário deste conjunto.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2023 | `2023-04` (20); `2023-05` (20) |
| 2024 | `2024-02` (22); `2024-12` (22) |
| 2025 | `2025-10` (22) |
| 2026 | `2026-07` (22) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/blocos-contrato.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados da ANP (documento «Blocos sob contrato», seção Colunas); onde o nome da coluna do arquivo difere do nome do dicionário, vale a descrição do dicionário para o campo correspondente. A descrição de `regime_contratual`, ausente deste dicionário, vem dos dicionários dos demais conjuntos da fase de exploração (PADs e declarações de comercialidade).
O dicionário define o tipo como texto, data, número inteiro e número decimal, e o lake o segue: as datas são `date`, os números são `float64` ou inteiros, `possui_pad` é lógico e o resto é texto (tipos na tabela abaixo).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_bloco` | `BLOCO` | texto | Nome (código) do bloco exploratório. | — | 2023-04 a 2026-07 |
| `numero_contrato` | `CONTRATO` | texto | Número do contrato de exploração, como a fonte publica. | — | 2023-04 a 2026-07 |
| `nome_operador` | `OPERADOR` | texto | Nome da empresa operadora, como a fonte publica. | — | 2023-04 a 2026-07 |
| `descricao_contratados` | `CONTRATADOS` | texto | Empresas contratadas e suas participações (o operador vem marcado com asterisco), como a fonte publica. | — | 2023-04 a 2026-07 |
| `nome_bacia` | `BACIA` | texto | Nome da bacia sedimentar, como a fonte publica. | — | 2023-04 a 2026-07 |
| `ambiente` | `AMBIENTE` | texto | Ambiente (mar ou terra), como a fonte publica. | — | 2023-04 a 2026-07 |
| `area` | `ÁREA (MIL km²)` | número | Área do bloco. A fonte usa vírgula decimal, exceto em três arquivos (2023-08, 2023-10 e 2024-07), que usam ponto (1.300193); a coluna lê as duas porque não há separador de milhar (a maior área é 4,4757 mil km²). | mil km² | 2023-04 a 2026-07 |
| `nome_rodada` | `RODADA` | texto | Rodada de licitações a que o bloco ou o campo pertence, como a fonte publica. | — | 2023-04 a 2026-07 |
| `nome_periodo_exploratorio` | `PERÍODO` | texto | Período exploratório em que o bloco está (1º PE, 2º PE, suspenso, prorrogado por PAD...). | — | 2023-04 a 2026-07 |
| `possui_pad` | `PRESENÇA PAD` | lógico | Se há ou houve Programa de Avaliação de Descoberta (PAD) no bloco. | — | 2023-04 a 2026-07 |
| `data_assinatura_contrato` | `DATA ASSINATURA CONTRATO` | data | Data de assinatura do contrato. | — | 2023-04 a 2026-07 |
| `data_inicio_suspensao` | `DATA INÍCIO SUSPENSÃO` | data | Data de início da suspensão do prazo do contrato. | — | 2023-04 a 2026-07 |
| `data_vencimento_1o_periodo_exploratorio` | `1º PE VENCIMENTO` | data | Data de vencimento do 1º período exploratório. | — | 2023-04 a 2026-07 |
| `data_vencimento_2o_periodo_exploratorio` | `2º PE VENCIMENTO` | data | Data de vencimento do 2º período exploratório. | — | 2023-04 a 2026-07 |
| `data_vencimento_3o_periodo_exploratorio` | `3º PE VENCIMENTO` | data | Data de vencimento do 3º período exploratório. | — | 2023-04 a 2026-07 |
| `data_vencimento_ultimo_pad` | `ÚLTIMO PAD VENCIMENTO` | data | Data de vencimento do último Programa de Avaliação de Descoberta. | — | 2023-04 a 2026-07 |
| `data_vencimento_fase_exploratoria` | `FASE EXPLORATÓRIA VENCIMENTO` | data | Data de vencimento da fase exploratória. | — | 2023-04 a 2026-07 |
| `quantidade_uts_compromissadas` | `UTs COMPROMISSADAS` | número | Unidades de trabalho (UT) compromissadas no programa exploratório mínimo. | UT | 2023-04 a 2026-07 |
| `quantidade_pocos_perfurados` | `QTD POÇOS PERFURADOS` | inteiro | Quantidade de poços perfurados no bloco. | — | 2023-04 a 2026-07 |
| `nomes_pocos_perfurados` | `POÇOS PERFURADOS` | texto | Nomes dos poços perfurados, separados por vírgula, como a fonte publica. | — | 2023-04 a 2026-07 |
| `nome_bacias_agrupadas` | `BACIAS AGRUPADAS` | texto | Grupo de bacias a que o bloco pertence (maduras, nova fronteira, margem leste...). | — | 2023-04 a 2026-07 |
| `regime_contratual` | `REGIME CONTRATUAL` | texto | Regime contratual: concessão, partilha, cessão onerosa. | — | 2023-04 a 2026-07 |

## No lake

- Dataset `anp/blocos-contrato`, particionado por `ano` e `mes` (mês do arquivo no catálogo); um Parquet por arquivo, `blocos-contrato_AAAA-MM.parquet`.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).
- O conversor não descarta as linhas em branco nem a linha de rodapé do painel (ver Cuidados).

## Cuidados de uso

- **Empilhar meses duplica linhas.** Cada arquivo repete o estado completo do mês; para a situação atual use só a partição `ano`/`mes` mais recente, e para uma série compare os meses entre si. Não some linhas de meses diferentes.
- **Linhas de rodapé e linhas vazias viram dados.** Os arquivos do painel trazem, depois dos dados, uma linha em branco e uma linha de texto com os filtros do painel (por exemplo, «Nenhum filtro aplicado» ou «Filtros aplicados: ...»), que o conversor grava como duas linhas quase totalmente nulas, uma delas com o texto na primeira coluna. Na amostra, os rodapés estão nos arquivos de 2023-04, 2023-05, 2024-02 e 2024-12 e não estão nos de 2025-10 e 2026-07. Descarte as linhas em que a coluna de identificação seja nula ou comece por «Filtro»/«Nenhum filtro».
- **Formato de data muda entre meses.** O mesmo campo aparece como `dd/mm/aaaa`, como `aaaa-mm-dd hh:mm:ss` e como `dd/mm/aaaa hh:mm`, conforme o arquivo (ver as eras). O contrato lê as grafias declaradas e grava `date`; o que não casa fica nulo e conta em `cast_nulls`.
- **Colunas entram e saem com o tempo** (ver as eras); ao empilhar meses use `union_by_name` e espere nulos nas colunas novas.
- **`regime_contratual` com valores que não são regime.** Nos arquivos de 2024-12 e 2025-10 da amostra, 181 e 184 linhas trazem `OP4_BE` (nome do ciclo de oferta permanente, o mesmo valor de `nome_rodada`) e uma traz `OPartilha`, em vez de Concessão ou Partilha; o defeito está no CSV da fonte (conferido no arquivo bruto de 2024-12). Em 2026-07 só restam `Concessão`, `Partilha` e `OPartilha`.
- **Nomes de coluna diferentes do dicionário.** O arquivo traz `data_assinatura_contrato` e `quantidade_pocos_perfurados`, e o dicionário escreve `DATA DA ASSINATURA CONTRATO` e `QTD DE POÇOS PERFURADOS`.
- **`descricao_contratados` é texto composto.** Participações e operador (asterisco) vêm numa só cadeia, por exemplo `*Petrobras - 50%, BP Energy - 50%`; separe por vírgula e extraia os percentuais para analisar o consórcio.
- **Operador e contratados são pessoas jurídicas.** Os nomes de empresas são informação pública do contrato; não há dado de pessoa física na amostra.

## Exemplos

Número de blocos sob contrato em cada ambiente na fotografia mais recente da amostra (2026-07):

```python
import duckdb

duckdb.sql("""
    SELECT "ambiente" AS ambiente, count(*) AS blocos,
           round(sum("area"), 1) AS area_mil_km2
    FROM read_parquet('lake/anp/blocos-contrato/**/*.parquet', hive_partitioning = true, union_by_name = true)
    WHERE ano = 2026 AND mes = 7 AND "nome_bloco" IS NOT NULL
    GROUP BY ALL
    ORDER BY blocos DESC
""").show()
```

## Referências

- Dados abertos da ANP, Fase de Exploração (Blocos sob Contrato): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-exploracao
- Metadados «Blocos sob contrato» (ANP/SEP): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/gcep/arquivos-fase-de-exploracao/painel-dinamico-da-fase-de-exploracao/bsc/metadados-blocos-sob-contrato.pdf
