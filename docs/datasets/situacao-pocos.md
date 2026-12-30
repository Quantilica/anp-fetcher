---
dataset:
  id: situacao-pocos
  fonte: anp
  titulo: Situação dos poços
  resumo: Cadastro de todos os poços perfurados no Brasil desde 1939 com a situação atual, datas de perfuração, operação, produção e injeção, método de elevação e localização da base.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao
  licenca: Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: mensal, segundo o metadado da ANP; cada arquivo é um retrato do cadastro, sem histórico (o da coleta de 2026-11-15 traz atualizações até 20/10/2026)
  cobertura:
    inicio: '1939'
    fim: em-curso
  unidade: um poço perfurado, com a situação e as datas do ciclo de vida do poço
  granularidade:
    espacial: poço (nome ANP), com campo, bacia, estado, ambiente e coordenadas da base
    temporal: 'sem série temporal: datas de perfuração (a partir de 30/09/1939), de operação e da situação (referência até 14/10/2026)'
  formato_bruto: CSV em UTF-8 com BOM, separado por vírgula; datas em DD/MM/AAAA e MM/AAAA
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 24
  unidades_de_medida:
    latitude_base: graus decimais (SIRGAS 2000, pelo cruzamento com o acervo; lida de graus, minutos e segundos)
    longitude_base: graus decimais (SIRGAS 2000, pelo cruzamento com o acervo; lida de graus, minutos e segundos)
  dados_pessoais:
  - coluna: nome_operador_atual
    categoria: nome fantasia de empresa operadora (pessoa jurídica)
  eras:
  - desde: '2026'
    mudanca: layout da coleta de 2026-11-15 (24 colunas), o mesmo descrito no metadado de junho de 2026; só a versão corrente do arquivo é guardada
  revisado_em: '2026-12-14'
  versao_fetcher: 2.15.1
---

# Situação dos poços

## Resumo

Relação dos poços já perfurados em território nacional, com a situação atual de cada um (produzindo, injetando, fechado, abandonado, arrasado, devolvido etc.), as datas de perfuração, conclusão, início e fim de operação, produção e injeção, o método de elevação, a última intervenção e as coordenadas da base. Cada atualização substitui a anterior: o arquivo é um retrato do cadastro do SIGEP, e não uma série temporal.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/situacao-pocos` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao |
| Licença | Não informada especificamente para este conjunto nos metadados da ANP; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | mensal, segundo o metadado da ANP; cada arquivo é um retrato do cadastro, sem histórico (o da coleta de 2026-11-15 traz atualizações até 20/10/2026) |
| Cobertura | 1939 a em-curso |
| Unidade (uma linha) | um poço perfurado, com a situação e as datas do ciclo de vida do poço |
| Granularidade | espacial: poço (nome ANP), com campo, bacia, estado, ambiente e coordenadas da base; temporal: sem série temporal: datas de perfuração (a partir de 30/09/1939), de operação e da situação (referência até 14/10/2026) |
| Formato bruto | CSV em UTF-8 com BOM, separado por vírgula; datas em DD/MM/AAAA e MM/AAAA |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 24 |
| Unidades de medida | `latitude_base`: graus decimais (SIRGAS 2000, pelo cruzamento com o acervo; lida de graus, minutos e segundos); `longitude_base`: graus decimais (SIRGAS 2000, pelo cruzamento com o acervo; lida de graus, minutos e segundos) |
| Dados pessoais | `nome_operador_atual` (nome fantasia de empresa operadora (pessoa jurídica)) |
| Eras | 2026: layout da coleta de 2026-11-15 (24 colunas), o mesmo descrito no metadado de junho de 2026; só a versão corrente do arquivo é guardada |
| Revisado em | 2026-12-14 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- Um CSV: `https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-fase-de-desenvolvimento-e-producao/informacoes-sobre-pocos/situacao-pocos-1939-2026.csv`, com 6.427.093 bytes na coleta de 2026-11-15. O nome do arquivo no catálogo traz o intervalo `1939-2026`, que pode mudar a cada ano.
- Fonte do dado, segundo o metadado "Situação Poços" (DOCX, criado em junho de 2026): ANP/SDP (Superintendência de Desenvolvimento e Produção), a partir do SIGEP e do Do Poço ao Posto, em Power BI; atualização mensal; contato demandas_sdp@anp.gov.br.
- No bruto: `situacao-pocos/situacao-pocos@AAAAMMDD.csv`, com o sufixo da data da coleta (o servidor não informa a data de modificação).

## Conteúdo

- **27.334 linhas na amostra** (todas as linhas do arquivo): 21.557 poços em terra e 5.777 em mar; os estados com mais poços são Rio Grande do Norte (8.038), Bahia (6.597), Sergipe (4.538), Rio de Janeiro (3.637) e Espírito Santo (1.974), em 13 estados.
- **Situação.** 23 valores; os mais frequentes são `FECHADO` (6.250), `PRODUZINDO` (6.131), `ABANDONADO TEMPORARIAMENTE COM MONITORAMENTO` (4.664), `ABANDONADO PERMANENTEMENTE` (4.522), `ARRASADO` (2.565) e `INJETANDO` (1.817); 152 linhas não têm situação.
- **Datas.** A perfuração mais antiga começa em 30/09/1939 e a mais recente em 18/10/2026; a última referência de situação é 14/10/2026 e a última atualização, 20/10/2026. As datas de operação, produção e injeção vêm só como mês e ano (MM/AAAA).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `situacao-pocos` (24) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/situacao-pocos.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm do metadado "Situação Poços" da ANP (DOCX, criado em junho de 2026); as contagens e os formatos vêm da amostra do lake. O metadado diz que a coluna de latitude e longitude está em "grau, minuto e segundo" e lista as datas como `Data (DD/MM/AAAA)` ou `Data (MM/AAAA)`; no lake as coordenadas são graus decimais (`float64`, lidas do texto com dois-pontos) e as datas, `date` (tipos na tabela abaixo).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_poco_anp` | `Nome_poço_anp` | texto | Nome do poço na ANP. | — | — |
| `nome_campo` | `Campo` | texto | Nome do campo de produção, como a fonte publica. | — | — |
| `nome_bacia` | `Bacia` | texto | Nome da bacia sedimentar, como a fonte publica. | — | — |
| `nome_operador_atual` | `Operador_atual` | texto | Operador atual do poço. | — | — |
| `data_inicio_perfuracao` | `Data_início_perfuração` | data | Data de início da perfuração. | — | — |
| `data_termino_perfuracao` | `Data_término_perfuração` | data | Data de término da perfuração. | — | — |
| `data_conclusao_poco` | `Data_conclusão_poço` | data | Data de conclusão do poço. | — | — |
| `competencia_inicio_operacao` | `Data_início_operação_(mês/ano)` | data | Mês de início da operação do poço (primeiro dia do mês). | — | — |
| `competencia_ultima_operacao` | `Data_última_operação_(mês/ano)` | data | Mês da última operação do poço (primeiro dia do mês). | — | — |
| `competencia_inicio_producao` | `Data_início_produção_(mês/ano)` | data | Mês de início da produção do poço (primeiro dia do mês). | — | — |
| `competencia_ultima_producao` | `Data_última_produçaõ_(mês/ano)` | data | Mês da última produção do poço (primeiro dia do mês); o cabeçalho da fonte tem erro de grafia (produçaõ). | — | — |
| `competencia_inicio_injecao` | `Data_início_injeção_(mês/ano)` | data | Mês de início da injeção no poço (primeiro dia do mês). | — | — |
| `competencia_ultima_injecao` | `Data_última_injeção_(mês/ano)` | data | Mês da última injeção no poço (primeiro dia do mês). | — | — |
| `em_operacao` | `Em_operação_(produção_ou_injeção)` | lógico | Se o poço está em operação (produzindo ou injetando). | — | — |
| `ambiente` | `Ambiente` | texto | Ambiente (mar ou terra), como a fonte publica. | — | — |
| `latitude_base` | `Latitude_da_base` | número | Latitude da base do poço, em graus decimais (SIRGAS 2000; sul negativo), lida da coordenada em graus, minutos e segundos com dois-pontos que a fonte publica (-18:22:40,186; o norte vem com +). Um valor fora desse formato ficaria nulo e contaria em cast_nulls. A tabela não declara o datum: SIRGAS 2000 vem do cruzamento com `acervo-dados-tecnicos`, que o declara (`datum` = SIRGAS2000) e cujas coordenadas de base coincidem com estas em 770 pares de poço, com diferença de cerca de 1e-9 grau. | graus | — |
| `longitude_base` | `Longitude_da_base` | número | Longitude da base do poço, em graus decimais (SIRGAS 2000; oeste negativo), lida da coordenada em graus, minutos e segundos com dois-pontos que a fonte publica (-39:31:29,808). Um valor fora desse formato ficaria nulo e contaria em cast_nulls. A tabela não declara o datum: SIRGAS 2000 vem do cruzamento com `acervo-dados-tecnicos`, que o declara (`datum` = SIRGAS2000) e cujas coordenadas de base coincidem com estas em 770 pares de poço, com diferença de cerca de 1e-9 grau. | graus | — |
| `nome_uf` | `Estado` | texto | Nome da unidade da federação, como a fonte publica. | — | — |
| `data_referencia_situacao` | `Data_de_referência_situação` | data | Data de referência da situação do poço. | — | — |
| `data_atualizacao_situacao` | `Data_atualização_da_situação` | data | Data de atualização da situação do poço. | — | — |
| `situacao_poco` | `Situação_do_poço` | texto | Situação do poço (produzindo, fechado, abandonado temporariamente...). | — | — |
| `metodo_elevacao` | `Método_de_elevação` | texto | Método de elevação do poço (surgente, bombeio mecânico...). | — | — |
| `tipo_ultima_intervencao` | `Última_intervenção` | texto | Tipo da última intervenção no poço (restauração, completação...). | — | — |
| `data_ultima_intervencao` | `Data_última_intervenção` | data | Data da última intervenção no poço. | — | — |

## No lake

- Dataset `anp/situacao-pocos`, sem partição: um Parquet, `situacao-pocos.parquet`.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).

## Cuidados de uso

- **Vazio é nulo.** Datas e situação ausentes são nulas (por exemplo, 109 linhas sem data de início de perfuração e 153 sem situação, no lake atual); não é preciso `NULLIF` nem `strptime`.
- **Dois formatos de data na fonte.** `DD/MM/AAAA` nas datas de perfuração, conclusão, referência e intervenção, e `MM/AAAA` nas de operação, produção e injeção; o lake lê todas como `date` (as de `MM/AAAA` viram o primeiro dia do mês), então ordenam e comparam direto.
- **Nome do poço ausente.** 109 linhas não têm `nome_poco_anp` (nulo); entre as demais, o nome é único (27.225 nomes distintos), mas a chave do dataset fica vazia por causa das linhas sem nome.
- **Coordenadas em graus decimais, nem sempre presentes.** A fonte as escreve como `-18:22:40,186` (graus:minutos:segundos, vírgula decimal nos segundos, `+` nas 15 linhas de latitude positiva); `latitude_base` e `longitude_base` são `float64` em graus decimais, lidas desse texto, e não há falha de leitura nas 27.213 linhas que têm coordenada. 141 linhas não têm coordenada e ficam nulas. **Datum:** a tabela não o declara; é SIRGAS 2000 pelo cruzamento com `acervo-dados-tecnicos`, que o declara (`datum` = SIRGAS2000) e cujas coordenadas de base coincidem com estas em 770 pares de poço, com diferença de cerca de 1e-9 grau.
- **`Em_operação` e situação não coincidem sempre.** 738 poços `FECHADO` estão com `Em_operação` igual a `SIM`, e 32 `PRODUZINDO`, com `NÃO`: os dois campos vêm de datas e eventos diferentes.
- **Nome de coluna com erro.** A coluna da última produção se chama `competencia_ultima_producao` no arquivo e no lake (o metadado escreve `produção`).
- **Retrato sem histórico.** Cada coleta substitui a anterior; mudanças de situação ao longo do tempo só podem ser reconstruídas guardando coletas sucessivas do bruto.
- **Dados pessoais.** Não há: poços, campos e operadoras.

## Exemplos

Poços por situação e ambiente, restritos aos que estão produzindo ou injetando, com a data mais recente de última produção convertida para data:

```python
import duckdb

duckdb.sql("""
    SELECT "ambiente", "situacao_poco" AS situacao, count(*) AS pocos,
           max("competencia_ultima_producao") AS ultima_producao
    FROM read_parquet('lake/anp/situacao-pocos/situacao-pocos.parquet')
    WHERE "situacao_poco" IN ('PRODUZINDO', 'INJETANDO')
    GROUP BY ALL
    ORDER BY ALL
""").show()
```

Extensão das coordenadas da base dos poços por bacia (as coordenadas são `float64`, em graus decimais):

```python
import duckdb

duckdb.sql("""
    SELECT "nome_bacia", count(*) AS pocos,
           min("latitude_base") AS lat_min, max("latitude_base") AS lat_max,
           min("longitude_base") AS lon_min, max("longitude_base") AS lon_max
    FROM read_parquet('lake/anp/situacao-pocos/situacao-pocos.parquet')
    WHERE "latitude_base" IS NOT NULL
    GROUP BY ALL
    ORDER BY pocos DESC
    LIMIT 10
""").show()
```

## Referências

- Fase de desenvolvimento e produção (dados abertos), informações sobre poços: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/fase-de-desenvolvimento-e-producao
- Metadado "Situação Poços" (DOCX): https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/arquivos-fase-de-desenvolvimento-e-producao/informacoes-sobre-pocos/metadado-situacao-de-poco.docx
