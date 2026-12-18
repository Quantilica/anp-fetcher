---
dataset:
  id: previsao-pat-pap
  fonte: anp
  titulo: Previsão de atividade, investimento e produção (PAT/PAP), por bacia
  resumo: Previsões para o quinquênio 2025-2029 de atividades físicas, investimentos e produção de petróleo e gás por bacia e ambiente, conforme os Programas Anuais de Trabalho e Orçamento (PAT) e de Produção (PAP) dos contratados.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao
  licenca: Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual, segundo o metadado da ANP; cada arquivo é substituído a cada atualização do quinquênio
  cobertura:
    inicio: '2025'
    fim: '2029'
  unidade: 'depende do arquivo: um tipo de atividade em uma bacia e ambiente, em um ano (`previsao-pat-pap-atividade-bacia`); um tipo de atividade em um ano (`previsao-pat-pap-investimento-atividade`); uma bacia e ambiente em um ano (`previsao-pat-pap-investimento-bacia` e `previsao-pat-pap-producao`)'
  granularidade:
    espacial: bacia sedimentar (17) e ambiente, terra ou mar (22 pares), exceto no arquivo de investimento por atividade, que não tem recorte espacial
    temporal: ano previsto (2025 a 2029), na coluna `ano`; sem partição no lake
  formato_bruto: quatro CSV em UTF-8 com marca de ordem de bytes (BOM), separados por vírgula, com os decimais entre aspas
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 27
  unidades_de_medida:
    ano: ano civil (AAAA)
    valor_investimento_reais: R$ (reais; texto, ponto de milhar e vírgula decimal)
    valor_investimento_dolares: US$ (dólares; texto, ponto de milhar e vírgula decimal)
    quantidade_atividade: 'depende de `unidade_atividade`: unidade, km ou km² (texto, vírgula decimal)'
    percentual_injecao_total: '% (texto, vírgula decimal)'
    percentual_injecao_sem_co2: '% (texto, vírgula decimal)'
    volume_petroleo: m³ (texto, ponto de milhar e vírgula decimal)
    vazao_petroleo: m³ por dia (texto, ponto de milhar e vírgula decimal)
    volume_gas: mil m³ (texto, ponto de milhar e vírgula decimal)
    vazao_gas: mil m³ por dia (texto, ponto de milhar e vírgula decimal)
    volume_gas_sem_co2: mil m³ (texto, ponto de milhar e vírgula decimal)
    vazao_gas_sem_co2: mil m³ por dia (texto, ponto de milhar e vírgula decimal)
    volume_petroleo_equivalente: m³ (texto, ponto de milhar e vírgula decimal)
    vazao_petroleo_equivalente: m³ por dia (texto, ponto de milhar e vírgula decimal)
    volume_injecao_agua: m³ (texto, ponto de milhar e vírgula decimal)
    vazao_injecao_agua: m³ por dia (texto, ponto de milhar e vírgula decimal)
    volume_injecao_gas: mil m³ (texto, ponto de milhar e vírgula decimal)
    vazao_injecao_gas: mil m³ por dia (texto, ponto de milhar e vírgula decimal)
    volume_injecao_gas_sem_co2: mil m³ (texto, ponto de milhar e vírgula decimal)
    vazao_injecao_gas_sem_co2: mil m³ por dia (texto, ponto de milhar e vírgula decimal)
    volume_queima: mil m³ (texto, ponto de milhar e vírgula decimal)
    vazao_queima: mil m³ por dia (texto, ponto de milhar e vírgula decimal)
  dados_pessoais: nenhum
  eras:
  - desde: '2024'
    mudanca: a previsão de investimento por bacia e por atividade foi divulgada em um único arquivo, depois desdobrado em três (a página da ANP não informa a data da mudança); esse arquivo antigo não está no catálogo do fetcher
  - desde: '2026'
    mudanca: os quatro arquivos atuais e seus metadados foram criados em junho de 2026, com a previsão 2025-2029 coletada em 2026-11-15
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Previsão de atividade, investimento e produção (PAT/PAP), por bacia

## Resumo

Quatro arquivos da fase de desenvolvimento e produção da ANP com as previsões consolidadas para o quinquênio, apresentadas pelos contratados nos Programas Anuais de Trabalho e Orçamento (PAT) e Programas Anuais de Produção (PAP): o quantitativo de atividades por bacia e tipo de atividade, o investimento por bacia, o investimento por tipo de atividade e a produção, injeção e queima previstas por bacia. Os valores vão de 2025 a 2029 e são previsões, não realizações. A ANP também os apresenta no Painel Dinâmico de Consulta das Previsões de Atividades, Investimentos e Produções na Fase de Produção. O dataset irmão com o que foi realizado é `atividades-investimentos`.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/previsao-pat-pap` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao |
| Licença | Não informada especificamente para este conjunto; o rodapé do portal gov.br/anp declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual, segundo o metadado da ANP; cada arquivo é substituído a cada atualização do quinquênio |
| Cobertura | 2025 a 2029 |
| Unidade (uma linha) | depende do arquivo: um tipo de atividade em uma bacia e ambiente, em um ano (`previsao-pat-pap-atividade-bacia`); um tipo de atividade em um ano (`previsao-pat-pap-investimento-atividade`); uma bacia e ambiente em um ano (`previsao-pat-pap-investimento-bacia` e `previsao-pat-pap-producao`) |
| Granularidade | espacial: bacia sedimentar (17) e ambiente, terra ou mar (22 pares), exceto no arquivo de investimento por atividade, que não tem recorte espacial; temporal: ano previsto (2025 a 2029), na coluna `ano`; sem partição no lake |
| Formato bruto | quatro CSV em UTF-8 com marca de ordem de bytes (BOM), separados por vírgula, com os decimais entre aspas |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 27 |
| Unidades de medida | `ano`: ano civil (AAAA); `valor_investimento_reais`: R$ (reais; texto, ponto de milhar e vírgula decimal); `valor_investimento_dolares`: US$ (dólares; texto, ponto de milhar e vírgula decimal); `quantidade_atividade`: depende de `unidade_atividade`: unidade, km ou km² (texto, vírgula decimal); `percentual_injecao_total`: % (texto, vírgula decimal); `percentual_injecao_sem_co2`: % (texto, vírgula decimal); `volume_petroleo`: m³ (texto, ponto de milhar e vírgula decimal); `vazao_petroleo`: m³ por dia (texto, ponto de milhar e vírgula decimal); `volume_gas`: mil m³ (texto, ponto de milhar e vírgula decimal); `vazao_gas`: mil m³ por dia (texto, ponto de milhar e vírgula decimal); `volume_gas_sem_co2`: mil m³ (texto, ponto de milhar e vírgula decimal); `vazao_gas_sem_co2`: mil m³ por dia (texto, ponto de milhar e vírgula decimal); `volume_petroleo_equivalente`: m³ (texto, ponto de milhar e vírgula decimal); `vazao_petroleo_equivalente`: m³ por dia (texto, ponto de milhar e vírgula decimal); `volume_injecao_agua`: m³ (texto, ponto de milhar e vírgula decimal); `vazao_injecao_agua`: m³ por dia (texto, ponto de milhar e vírgula decimal); `volume_injecao_gas`: mil m³ (texto, ponto de milhar e vírgula decimal); `vazao_injecao_gas`: mil m³ por dia (texto, ponto de milhar e vírgula decimal); `volume_injecao_gas_sem_co2`: mil m³ (texto, ponto de milhar e vírgula decimal); `vazao_injecao_gas_sem_co2`: mil m³ por dia (texto, ponto de milhar e vírgula decimal); `volume_queima`: mil m³ (texto, ponto de milhar e vírgula decimal); `vazao_queima`: mil m³ por dia (texto, ponto de milhar e vírgula decimal) |
| Dados pessoais | nenhum |
| Eras | 2024: a previsão de investimento por bacia e por atividade foi divulgada em um único arquivo, depois desdobrado em três (a página da ANP não informa a data da mudança); esse arquivo antigo não está no catálogo do fetcher; 2026: os quatro arquivos atuais e seus metadados foram criados em junho de 2026, com a previsão 2025-2029 coletada em 2026-11-15 |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- Quatro arquivos CSV na página de dados abertos da fase de desenvolvimento e produção da ANP, subseção "Previsão de Atividade, Investimento e Produção", em `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-fase-de-desenvolvimento-e-producao/arquivos-previsao/`: `previsao-atividade-bacia.csv` (52.453 bytes), `investimento-bacia.csv` (5.499), `investimento-atividade.csv` (11.795) e `previsao-producao.csv` (20.868). Tamanhos conferidos na coleta de 2026-11-15.
- Fonte do dado, segundo os metadados (`.docx`, criados em junho de 2026): ANP/SDP (Superintendência de Desenvolvimento e Produção), a partir do SIGEP e do Do Poço ao Posto, com relatórios em Power BI; periodicidade anual; contato demandas_sdp@anp.gov.br.
- Segundo a página oficial, a forma de divulgação mudou porque a previsão de investimentos detalhada ao mesmo tempo por atividade e por bacia poderia afetar a vantagem competitiva dos operadores; o arquivo único de investimento/atividade de 2024 foi desdobrado em investimento por bacia, investimento por tipo de atividade e quantitativo de atividades por bacia e atividade (o quantitativo não tem restrição, segundo a ANP).
- O servidor não informa a data de modificação; o sufixo `@AAAAMMDD` do bruto é a data da coleta (2026-11-15).

## Conteúdo

- **`previsao-pat-pap-atividade-bacia` (764 linhas):** quantidade prevista por bacia, ambiente, ano e tipo de atividade, com a unidade física. As linhas `Sem Atividade` (104, com quantidade 0,00 e `sem unidade`) marcam bacia e ano sem atividade prevista.
- **`previsao-pat-pap-investimento-bacia` (110 linhas):** investimento previsto por bacia, ambiente e ano, em reais e dólares: 22 pares bacia-ambiente (17 bacias) por 5 anos. A soma anual é de R$ 139,9 bilhões (2025), 153,2 (2026), 127,5 (2027), 107,8 (2028) e 81,1 (2029).
- **`previsao-pat-pap-investimento-atividade` (156 linhas):** investimento previsto por tipo de atividade e ano (34 tipos). A soma anual é igual à do arquivo por bacia (conferido na amostra), então os dois arquivos reapresentam o mesmo total em recortes diferentes.
- **`previsao-pat-pap-producao` (110 linhas):** produção prevista de petróleo, gás, gás sem CO2 e petróleo equivalente, injeção de água e de gás (inclusive sem CO2), percentuais de injeção e queima, em volume anual e em vazão diária, por bacia, ambiente e ano. A soma do volume de petróleo previsto vai de 217,3 milhões de m³ em 2025 a 266,0 milhões em 2028 e 257,7 milhões em 2029; Santos em mar concentra a maior parte (189,4 milhões de m³ em 2027).
- **Previsão, não observação.** Os valores vêm de programas apresentados pelos contratados; a comparação com o realizado deve usar `producao-mar`, `producao-terra` e `atividades-investimentos`.

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/previsao-pat-pap.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados `.docx` da ANP de cada arquivo ("Atividades por Bacia", "Investimentos por Bacia", "Investimentos por Atividades" e "Previsão de Produção"); os valores observados vêm da amostra do lake (2026-11-15), que cobre os quatro arquivos inteiros. O metadado dá os valores como número, mas o lake os guarda como texto.
A coluna *Arquivos* diz em quais arquivos a coluna aparece.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_bacia` | `BACIA` | texto | Nome da bacia sedimentar, como a fonte publica. | — | — |
| `ambiente` | `AMBIENTE` | texto | Ambiente (mar ou terra), como a fonte publica. | — | — |
| `ano` | `ANO` | inteiro | Ano de referência do registro. | — | — |
| `nome_tipo_atividade` | `TIPO ATIVIDADE` | texto | Tipo da atividade prevista (perfuração, coleta sísmica, sem atividade...). | — | — |
| `quantidade_atividade` | `QUANTIDADE ATIVIDADE` | número | Quantidade prevista da atividade, na unidade de unidade_atividade. | — | — |
| `unidade_atividade` | `UNIDADE DA ATIVIDADE` | texto | Unidade em que se mede a quantidade da atividade. | — | — |
| `nome_atividade` | `ATIVIDADE` | texto | Atividade prevista, como a fonte publica. | — | — |
| `valor_investimento_reais` | `INVESTIMENTO R$` | decimal | Investimento previsto na atividade. | R$ | — |
| `valor_investimento_dolares` | `INVESTIMENTO US$` | decimal | Investimento previsto na atividade. | US$ | — |
| `volume_petroleo` | `VOLUME PETRÓLEO` | número | Volume de petróleo previsto no ano, na unidade da fonte (m³). | m³ | — |
| `vazao_petroleo` | `VAZÃO PETRÓLEO` | número | Vazão de petróleo prevista, na unidade da fonte (m³ por dia). | m³/d | — |
| `volume_gas` | `VOLUME GÁS` | número | Volume de gás natural previsto no ano, na unidade da fonte (mil m³). | mil m³ | — |
| `vazao_gas` | `VAZÃO GÁS` | número | Vazão de gás natural prevista, na unidade da fonte (mil m³ por dia). | mil m³/d | — |
| `volume_gas_sem_co2` | `VOLUME GÁS SEM CO2` | número | Volume de gás natural previsto no ano, sem o CO2 (mil m³). | mil m³ | — |
| `vazao_gas_sem_co2` | `VAZÃO GÁS SEM CO2` | número | Vazão de gás natural prevista, sem o CO2 (mil m³ por dia). | mil m³/d | — |
| `volume_petroleo_equivalente` | `VOLUME PETRÓLEO EQUIVALENTE` | número | Volume de petróleo equivalente previsto no ano (m³ de óleo equivalente). | m³ | — |
| `vazao_petroleo_equivalente` | `VAZÃO PETRÓLEO EQUIVALENTE` | número | Vazão de petróleo equivalente prevista (m³ por dia). | m³/d | — |
| `volume_injecao_agua` | `VOLUME INJEÇÃO ÁGUA` | número | Volume de água injetada previsto no ano (m³). | m³ | — |
| `vazao_injecao_agua` | `VAZÃO INJEÇÃO ÁGUA` | número | Vazão de injeção de água prevista (m³ por dia). | m³/d | — |
| `volume_injecao_gas` | `VOLUME INJEÇÃO GÁS` | número | Volume de gás injetado previsto no ano (mil m³). | mil m³ | — |
| `vazao_injecao_gas` | `VAZÃO INJEÇÃO GÁS` | número | Vazão de injeção de gás prevista (mil m³ por dia). | mil m³/d | — |
| `percentual_injecao_total` | `PERCENTUAL INJEÇÃO TOTAL` | número | Percentual do gás produzido que é reinjetado. | % | — |
| `volume_injecao_gas_sem_co2` | `VOLUME INJEÇÃO GÁS SEM CO2` | número | Volume de gás injetado previsto no ano, sem o CO2 (mil m³). | mil m³ | — |
| `vazao_injecao_gas_sem_co2` | `VAZÃO INJEÇAÕ GÁS SEM CO2` | número | Vazão de injeção de gás prevista, sem o CO2 (mil m³ por dia); o cabeçalho da fonte tem erro de grafia (INJEÇAÕ). | mil m³/d | — |
| `percentual_injecao_sem_co2` | `PERCENTUAL INJEÇÃO SEM CO2` | número | Percentual do gás produzido, sem o CO2, que é reinjetado. | % | — |
| `volume_queima` | `VOLUME QUEIMA` | número | Volume de gás queimado previsto no ano (mil m³). | mil m³ | — |
| `vazao_queima` | `VAZÃO QUEIMA` | número | Vazão de queima de gás prevista (mil m³ por dia). | mil m³/d | — |

## No lake

- Dataset `anp/previsao-pat-pap`, sem partição: um Parquet por arquivo, `previsao-pat-pap-atividade-bacia.parquet`, `previsao-pat-pap-investimento-atividade.parquet`, `previsao-pat-pap-investimento-bacia.parquet` e `previsao-pat-pap-producao.parquet`.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).

## Cuidados de uso

- **Números em texto.** Quantidades, volumes, vazões, percentuais e valores vêm como `1.045,68` ou `7.243.187.751,60`; tire o ponto de milhar, troque a vírgula por ponto e converta (`replace(replace(col, '.', ''), ',', '.')::DOUBLE`).
- **Unidades diferentes.** Petróleo e petróleo equivalente em m³; gás, gás sem CO2, injeção de gás e queima em mil m³; vazões em m³/dia ou mil m³/dia; não some petróleo e gás sem converter. O petróleo equivalente é uma conversão da própria fonte; a regra de conversão não é informada nos metadados.
- **Nome de coluna com erro.** O CSV traz `vazao_injecao_gas_sem_co2`; o metadado da ANP grafa `VAZÃO INJEÇÃO GÁS SEM CO2`. O lake preserva a grafia do CSV.
- **Empilhar mistura tabelas.** Ler os quatro Parquet com `union_by_name` deixa nulos nas colunas dos outros arquivos (por exemplo, `nome_bacia` e `ambiente` nulos no investimento por atividade). Leia cada arquivo separadamente ou una por (`nome_bacia`, `ambiente`, `ano`).
- **Investimento por bacia e por atividade repete o total.** Somar os dois arquivos conta cada real duas vezes.
- **`Sem Atividade`.** É um valor de `nome_tipo_atividade` com quantidade zero, não um tipo de atividade real; exclua ao contar tipos de atividade.
- **Horizonte móvel.** A previsão é de cinco anos e é substituída a cada atualização anual (a edição anterior sai da página); a coleta de 2026-11-15 cobre 2025-2029. Para comparar edições diferentes, use as coletas datadas guardadas no bruto.
- **Detalhe restrito.** Por decisão da ANP, o investimento não é divulgado ao mesmo tempo por bacia e atividade.
- **Sem dados pessoais.** Não há nomes de pessoas nem de empresas.

## Exemplos

Produção de petróleo e investimento previstos para 2027, por bacia (liga os dois arquivos pela chave e converte os textos em número):

```python
import duckdb

duckdb.sql("""
    SELECT p."BACIA", p."AMBIENTE",
           round(replace(replace(p."VOLUME PETRÓLEO", '.', ''), ',', '.')::DOUBLE / 1e6, 2) AS petroleo_milhoes_m3,
           round(replace(replace(i."INVESTIMENTO R$", '.', ''), ',', '.')::DOUBLE / 1e9, 2) AS investimento_bilhoes_reais
    FROM read_parquet('lake/anp/previsao-pat-pap/previsao-pat-pap-producao.parquet') p
    JOIN read_parquet('lake/anp/previsao-pat-pap/previsao-pat-pap-investimento-bacia.parquet') i
      USING ("BACIA", "AMBIENTE", "ANO")
    WHERE p."ANO" = '2027'
    ORDER BY petroleo_milhoes_m3 DESC
    LIMIT 5
""").show()
```

## Referências

- Fase de desenvolvimento e produção (dados abertos): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao
- Metadados (.docx), na pasta https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-fase-de-desenvolvimento-e-producao/arquivos-previsao/: `metadado-atividade-bacia.docx`, `metadado-investimento-bacia.docx`, `metadado-investimento-atividade.docx` e `metadados-previsao-producao.docx`.
- Painel Dinâmico de Consulta das Previsões de Atividades, Investimentos e Produções na Fase de Produção (ANP), indicado na página de dados abertos.
