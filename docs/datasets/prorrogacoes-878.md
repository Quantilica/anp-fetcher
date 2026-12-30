---
dataset:
  id: prorrogacoes-878
  fonte: anp
  titulo: Prorrogação de prazos da fase de exploração — Resolução ANP nº 878/2022
  resumo: 'Relação mensal dos blocos exploratórios com o período exploratório prorrogado pela Resolução ANP nº 878/2022: bloco, contrato, operador, etapa prorrogada e data da efetivação.'
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-exploracao
  licenca: Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal (metadados da ANP); o lake guarda uma fotografia por mês
  cobertura:
    inicio: 2023-02
    fim: em-curso
  unidade: um bloco com prorrogação do período exploratório, no mês de referência (uma linha por bloco em cada arquivo mensal)
  granularidade:
    espacial: bloco exploratório (sem bacia nem coordenadas neste conjunto)
    temporal: mês do arquivo (fotografia); `data_efetivacao_prorrogacao`/`data_adesao_resolucao` é a data do evento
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
    colunas: 6
  dados_pessoais:
  - coluna: nome_operador
    categoria: nome de empresas (pessoas jurídicas) operadoras
  eras:
  - desde: 2023-02
    mudanca: colunas `nome_bloco`, `nome_contrato`, `nome_operador`, `nome_etapa_prorrogada` e `data_efetivacao_prorrogacao`; a amostra tem 2 linhas de rodapé (ver Cuidados)
  - desde: 2026-07
    mudanca: '`data_efetivacao_prorrogacao` passa a se chamar `data_adesao_resolucao`, que é o nome do dicionário da ANP; a amostra não tem os meses entre 2025-09 e 2026-07, então o mês exato da mudança não foi conferido'
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Prorrogação de prazos da fase de exploração — Resolução ANP nº 878/2022

## Resumo

Fotografia mensal dos contratos de exploração e produção de petróleo e gás natural, na fase de exploração, cujo período exploratório foi prorrogado ao abrigo da Resolução ANP nº 878/2022. Cada linha é um bloco, com o nome do contrato, o operador, a etapa prorrogada e a data de efetivação da prorrogação (adesão à resolução). É o relatório «Resolução ANP nº 878/2022» do painel dinâmico da fase de exploração da ANP.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/prorrogacoes-878` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-exploracao |
| Licença | Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal (metadados da ANP); o lake guarda uma fotografia por mês |
| Cobertura | 2023-02 a em-curso |
| Unidade (uma linha) | um bloco com prorrogação do período exploratório, no mês de referência (uma linha por bloco em cada arquivo mensal) |
| Granularidade | espacial: bloco exploratório (sem bacia nem coordenadas neste conjunto); temporal: mês do arquivo (fotografia); `data_efetivacao_prorrogacao`/`data_adesao_resolucao` é a data do evento |
| Formato bruto | CSV mensal, separador ponto e vírgula, ISO-8859-1 ou UTF-8 com BOM, uma linha de cabeçalho |
| Estado no lake | convertido |
| Partições | `ano`, `mes` |
| Chave | `ano`, `mes`, `nome_bloco` |
| Colunas | 6 |
| Unidades de medida | — |
| Dados pessoais | `nome_operador` (nome de empresas (pessoas jurídicas) operadoras) |
| Eras | 2023-02: colunas `nome_bloco`, `nome_contrato`, `nome_operador`, `nome_etapa_prorrogada` e `data_efetivacao_prorrogacao`; a amostra tem 2 linhas de rodapé (ver Cuidados); 2026-07: `data_efetivacao_prorrogacao` passa a se chamar `data_adesao_resolucao`, que é o nome do dicionário da ANP; a amostra não tem os meses entre 2025-09 e 2026-07, então o mês exato da mudança não foi conferido |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Fonte:** ANP, Superintendência de Exploração (SEP); os dados vêm do SIGEP (Sistema de Informações Gerenciais de Exploração e Produção) e são o extrato do relatório «Resolução ANP nº 878/2022» do painel dinâmico da fase de exploração (metadados da ANP). A página oficial publica um CSV por mês, em ponto e vírgula.
- **Catálogo do fetcher:** 41 arquivos mensais, de 2023-02 a 2026-07 (conferido em 2026-11-15). A página oficial lista arquivos até out/2026 e o catálogo do fetcher vai só até jul/2026; os meses seguintes entram quando o catálogo for atualizado.
- **Metadados:** o link de «Metadados» da página oficial para a Resolução 878 responde «NotFound» (conferido em 2026-11-15). As colunas deste conjunto são as mesmas dos conjuntos 708 e 815 (com a coluna `PAD` da 815 ausente), e as descrições abaixo vêm dos dicionários desses dois.
- O catálogo não tem o arquivo de set/2025.
- **Codificação:** os arquivos variam, e os da amostra são ISO-8859-1 ou UTF-8 com BOM; o conversor lê os dois (conferido na amostra: sem texto corrompido nas colunas).
- **Cada arquivo é uma fotografia do mês, não um incremento:** o arquivo de um mês repete as linhas dos meses anteriores que continuam valendo e acrescenta ou retira as que mudaram.

## Conteúdo

- **O que é uma linha:** um bloco cujo período exploratório foi prorrogado pela Resolução ANP nº 878/2022. O conjunto cresce: de 62 linhas de dados em 2023-02 a 119 em 2026-07 na amostra (sem as linhas de rodapé). Na amostra, `nome_bloco` é único em cada arquivo.
- **Etapa prorrogada:** `Período Único` (297 linhas somadas da amostra, com U maiúsculo), `1º e 2º PE` (128), `2º PE` (62) e `PAD` (52).
- **Operadores:** de 15 operadores distintos em 2023-02 a 23 em 2026-07.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| 2023 | `2023-02` (5); `2023-03` (5); `2023-12` (5) |
| 2024 | `2024-10` (5) |
| 2025 | `2025-08` (5) |
| 2026 | `2026-07` (5) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/prorrogacoes-878.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados da ANP para a Resolução nº 878/2022 (o documento específico da 878 não está acessível, ver Cuidados; as colunas e os valores são os mesmos dos de 708 e 815, e a descrição vem do dicionário dessas). O lake guarda as duas datas (`data_efetivacao_prorrogacao` e `data_adesao_resolucao`) como `date` e o resto como texto.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_bloco` | `Bloco` | texto | Nome (código) do bloco. | — | 2023-02 a 2026-07 |
| `nome_contrato` | `Contrato` | texto | Nome do contrato (identificação curta), como a fonte publica. | — | 2023-02 a 2026-07 |
| `nome_operador` | `Operador` | texto | Nome da empresa operadora, como a fonte publica. | — | 2023-02 a 2026-07 |
| `nome_etapa_prorrogada` | `Etapa Prorrogada` | texto | Etapa do contrato prorrogada (1º período exploratório, PAD, período único...). | — | 2023-02 a 2026-07 |
| `data_efetivacao_prorrogacao` | `Efetivação da Prorrogação` | data | Data de efetivação da prorrogação. | — | 2023-02 a 2026-07 |
| `data_adesao_resolucao` | `Data de Adesão à Resolução` | data | Data de adesão do contrato à resolução que prorroga os prazos. | — | 2023-02 a 2026-07 |

## No lake

- Dataset `anp/prorrogacoes-878`, particionado por `ano` e `mes` (mês do arquivo no catálogo); um Parquet por arquivo, `prorrogacoes-878_AAAA-MM.parquet`.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).
- O conversor não descarta as linhas em branco nem a linha de rodapé do painel (ver Cuidados).

## Cuidados de uso

- **Empilhar meses duplica linhas.** Cada arquivo repete o estado completo do mês; para a situação atual use só a partição `ano`/`mes` mais recente, e para uma série compare os meses entre si. Não some linhas de meses diferentes.
- **Linhas de rodapé e linhas vazias viram dados.** Os arquivos do painel trazem, depois dos dados, uma linha em branco e uma linha de texto com os filtros do painel (por exemplo, «Nenhum filtro aplicado» ou «Filtros aplicados: ...»), que o conversor grava como duas linhas quase totalmente nulas, uma delas com o texto na primeira coluna. Na amostra, os rodapés estão nos arquivos de 2023-02, 2023-03, 2023-12 e 2024-10 e não estão nos de 2025-08 e 2026-07. Descarte as linhas em que a coluna de identificação seja nula ou comece por «Filtro»/«Nenhum filtro».
- **Formato de data muda entre meses.** O mesmo campo aparece como `dd/mm/aaaa`, como `aaaa-mm-dd hh:mm:ss` e como `dd/mm/aaaa hh:mm`, conforme o arquivo (ver as eras). Normalize antes de converter para data.
- **Colunas entram e saem com o tempo** (ver as eras); ao empilhar meses use `union_by_name` e espere nulos nas colunas novas.

## Exemplos

Número de blocos por etapa prorrogada na fotografia de 2026-07 (Resolução 878):

```python
import duckdb

duckdb.sql("""
    SELECT "nome_etapa_prorrogada" AS etapa, count(*) AS blocos
    FROM read_parquet('lake/anp/prorrogacoes-878/**/*.parquet', hive_partitioning = true, union_by_name = true)
    WHERE ano = 2026 AND mes = 7 AND "nome_contrato" IS NOT NULL
    GROUP BY ALL
    ORDER BY blocos DESC
""").show()
```

## Referências

- Dados abertos da ANP, Fase de Exploração (Prorrogação de Prazos da Fase de Exploração): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-exploracao
- Metadados da Resolução ANP nº 878/2022: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/gcep/arquivos-fase-de-exploracao/prorrogacao-prazos-fase-exploracao/metadado-ranp-n878-2022.pdf (o endereço devolve «NotFound» em 2026-11-15)
