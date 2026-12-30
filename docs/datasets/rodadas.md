---
dataset:
  id: rodadas
  fonte: anp
  titulo: Rodadas de licitações de petróleo e gás natural
  resumo: Blocos ofertados e ofertas vencedoras nas 9ª a 17ª Rodadas de Licitações e o histórico dos processos de cessão de contratos de E&P desde 2001.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/rodadas-de-licitacoes-de-petroleo-e-gas-natural
  licenca: Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: 'blocos ofertados e ofertas vencedoras: após cada rodada; cessão de contratos: semestral (metadados da ANP)'
  cobertura:
    inicio: '2001'
    fim: '2026'
  unidade: um bloco ofertado numa rodada (rlpgn-blocos), uma oferta vencedora para um bloco (rlpgn-vencedoras) ou um processo de cessão de contrato (rlpgn-cessao)
  granularidade:
    espacial: bloco, setor e bacia sedimentar; ambiente (terra, águas rasas, águas profundas)
    temporal: rodada de licitação; na cessão, data de aprovação da decisão (2001 a 2026 na amostra)
  formato_bruto: 'três CSV (rlpgn: blocos-ofertados-rodadas, ofertas-vencedoras-rodadas e processos-cessao-contratos), separador ponto e vírgula, ISO-8859-1, um por tabela'
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 30
  unidades_de_medida:
    valor_bonus_minimo: R$ (reais)
    valor_bonus: R$ (reais)
    valor_pem: R$ (reais)
    quantidade_pem_unidades_trabalho: unidades de trabalho (UT)
    descricao_conteudo_local_exploracao: '%'
    descricao_conteudo_local_medio_desenvolvimento: '%'
    pontos: pontos
    quantidade_dias_prazo: dias
  dados_pessoais:
  - coluna: descricao_consorcio_antes_cessao
    categoria: nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos
  - coluna: nome_cedente
    categoria: nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos
  - coluna: nome_cessionaria
    categoria: nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos
  - coluna: descricao_consorcio_apos_cessao
    categoria: nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos
  - coluna: descricao_empresa_consorcio
    categoria: nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos
  eras: []
  revisado_em: '2026-12-15'
  versao_fetcher: 2.15.1
---

# Rodadas de licitações de petróleo e gás natural

## Resumo

As rodadas de licitação são os leilões em que a União concede o direito de explorar e produzir petróleo e gás natural. O grupo reúne três tabelas da Superintendência de Promoção de Licitações da ANP: os blocos ofertados nas rodadas de licitação de blocos exploratórios (da 9ª à 17ª), as ofertas vencedoras (empresa ou consórcio, bônus de assinatura, conteúdo local, programa exploratório mínimo e pontos) e o histórico dos processos de cessão de contratos (transferência de direitos e obrigações, mudança de operadora, entre outros), com a composição do contrato antes e depois de cada cessão. Não incluem acumulações marginais, contratos de partilha de produção nem os ciclos da Oferta Permanente.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/rodadas` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/rodadas-de-licitacoes-de-petroleo-e-gas-natural |
| Licença | Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | blocos ofertados e ofertas vencedoras: após cada rodada; cessão de contratos: semestral (metadados da ANP) |
| Cobertura | 2001 a 2026 |
| Unidade (uma linha) | um bloco ofertado numa rodada (rlpgn-blocos), uma oferta vencedora para um bloco (rlpgn-vencedoras) ou um processo de cessão de contrato (rlpgn-cessao) |
| Granularidade | espacial: bloco, setor e bacia sedimentar; ambiente (terra, águas rasas, águas profundas); temporal: rodada de licitação; na cessão, data de aprovação da decisão (2001 a 2026 na amostra) |
| Formato bruto | três CSV (rlpgn: blocos-ofertados-rodadas, ofertas-vencedoras-rodadas e processos-cessao-contratos), separador ponto e vírgula, ISO-8859-1, um por tabela |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 30 |
| Unidades de medida | `valor_bonus_minimo`: R$ (reais); `valor_bonus`: R$ (reais); `valor_pem`: R$ (reais); `quantidade_pem_unidades_trabalho`: unidades de trabalho (UT); `descricao_conteudo_local_exploracao`: %; `descricao_conteudo_local_medio_desenvolvimento`: %; `pontos`: pontos; `quantidade_dias_prazo`: dias |
| Dados pessoais | `descricao_consorcio_antes_cessao` (nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos); `nome_cedente` (nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos); `nome_cessionaria` (nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos); `descricao_consorcio_apos_cessao` (nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos); `descricao_empresa_consorcio` (nomes de empresas (pessoas jurídicas) que ofertaram, ganharam ou cederam participação em contratos) |
| Eras | nenhuma |
| Revisado em | 2026-12-15 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Fonte:** ANP, Superintendência de Promoção de Licitações (SPL); os blocos ofertados e as ofertas vêm do Sistema de Análise de Ofertas (SAOF), e as cessões do histórico de processos da SPL (metadados da ANP). Contato: rodadas@anp.gov.br.
- **Catálogo do fetcher:** 3 arquivos: `rlpgn-blocos`, `rlpgn-vencedoras` e `rlpgn-cessao` (conferido em 2026-11-15). A página oficial indica atualização em 6/3/2026 para blocos ofertados e ofertas vencedoras e em 1/7/2026 para as cessões.
- **Escopo:** só blocos ofertados em rodadas de licitação de blocos exploratórios (sem acumulações marginais, partilha de produção ou ciclos da Oferta Permanente), segundo os metadados.
- **Texto da página:** a página diz que o histórico de cessões vai «de 2001 a 2017», mas o arquivo vai até 2026 (as datas de aprovação da amostra vão de 2001 a 2026).

## Conteúdo

O grupo tem três tabelas independentes:

| Arquivo no lake | Conteúdo | Linhas na amostra |
|---|---|---|
| `rlpgn-blocos` | blocos ofertados nas rodadas 9ª a 17ª: rodada, bacia, setor, bloco, habilitação mínima, bônus mínimo, localização e se foi arrematado | 1.681 |
| `rlpgn-vencedoras` | ofertas vencedoras nas rodadas 9ª a 17ª: empresa ou consórcio, bônus, conteúdo local, programa exploratório mínimo e pontos | 498 |
| `rlpgn-cessao` | histórico dos processos de cessão de contratos, desde 2001: tipo, contrato, bacia, composição antes e depois, cedente, cessionária, decisão e data | 1.294, das quais 147 vazias (1.147 de dados) |

- **Blocos ofertados e arrematados:** na amostra, de 1.681 blocos ofertados, 498 foram arrematados (`foi_arrematado` = `Sim`), o mesmo número de linhas de `rlpgn-vencedoras`; o 17ª Rodada tem 92 blocos ofertados e 5 arrematados.
- **Rodadas cobertas:** 9ª a 17ª nos blocos e nas vencedoras (as rodadas 1 a 8 não estão neste conjunto).
- **Localização dos blocos ofertados:** 964 de terra, 337 em água profunda ou ultraprofunda, 251 em água rasa de 100 a 400 m e 129 em água rasa de 0 a 100 m.
- **Cessões:** 5 tipos de solicitação (códigos 1 a 5, às vezes combinados, como `1 e 3`); 782 pedidos do tipo 1, 176 do tipo `1 e 3` e 106 do tipo 2. A `nome_rodada` do contrato cedido usa códigos como `R0` (317 linhas), `R9` (159) e `R7` (114).

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | `rlpgn-blocos` (8); `rlpgn-cessao` (16); `rlpgn-vencedoras` (11) |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/rodadas.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados da ANP para as três tabelas (documentos «Blocos ofertados», «Ofertas vencedoras» e «Processos de cessão de contratos»), com os nomes das colunas ajustados aos do arquivo. As colunas `data_requerimento`, `data_entrega_documentacao_completa`, `descricao_assinatura_termo_aditivo` e `quantidade_dias_prazo` do arquivo de cessões não constam do dicionário e têm descrição deduzida do nome. O lake os tipa pelo contrato: datas como `date`, bônus e PEM em reais como `decimal(20,2)`, contagens como inteiro, `pontos` como `float64` e o resto como texto. A coluna *Arquivos* diz em quais tabelas a coluna aparece.

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_rodada_licitacoes` | `Rodada de Licitações` | texto | Nome da rodada de licitações em que o bloco foi ofertado (11ª Rodada de Licitações...). | — | — |
| `nome_bacia` | `Bacia` | texto | Nome da bacia sedimentar, como a fonte publica. | — | — |
| `nome_setor` | `Setor` | texto | Setor da bacia a que o bloco pertence (SC-AR4, SREC-T4...). | — | — |
| `nome_bloco` | `Bloco` | texto | Nome (código) do bloco. | — | — |
| `habilitacao_minima` | `Habilitação Mínima` | texto | Habilitação mínima exigida para ofertar pelo bloco (A, B ou C). | — | — |
| `valor_bonus_minimo` | `Bonus Mínimo` | decimal | Bônus de assinatura mínimo do bloco; a fonte escreve em parte das linhas com o prefixo R$. | R$ | — |
| `descricao_localizacao` | `Localização` | texto | Localização do bloco (terra, águas rasas, águas profundas), como a fonte publica. | — | — |
| `foi_arrematado` | `Bloco arrematado` | lógico | Se o bloco foi arrematado na rodada. | — | — |
| `tipo_solicitacao` | `Tipo de solicitação ¹` | texto | Tipo da solicitação de cessão (1, 2, 3 ou combinações como 1 e 3), conforme a nota de rodapé da planilha. | — | — |
| `data_requerimento` | `Data do requerimento` | data | Data do requerimento de cessão. | — | — |
| `data_entrega_documentacao_completa` | `Entrega da documentação completa` | data | Data de entrega da documentação completa da cessão. | — | — |
| `numero_processo_cessao` | `Processo de cessão` | texto | Número do processo de cessão, como a fonte publica. | — | — |
| `nome_rodada` | `Rodada` | texto | Rodada de licitações em forma de código (R0 a R14), como a fonte publica. | — | — |
| `descricao_contrato` | `Contrato` | texto | Número do processo do contrato e identificação do bloco, como a fonte publica. | — | — |
| `ambiente_operacional` | `Ambiente operacional` | texto | Ambiente operacional do bloco (terra, águas rasas, águas profundas). | — | — |
| `descricao_consorcio_antes_cessao` | `Antes da cessão` | texto | Consórcio antes da cessão; o asterisco marca o operador. | — | — |
| `nome_cedente` | `Cedente` | texto | Empresa cedente da participação. | — | — |
| `nome_cessionaria` | `Cessionária` | texto | Empresa cessionária da participação. | — | — |
| `descricao_consorcio_apos_cessao` | `Após efetivação da cessão` | texto | Consórcio após a efetivação da cessão; o asterisco marca o operador. | — | — |
| `numero_decisao_diretoria` | `Decisão de Diretoria nº` | texto | Número (número/ano) da decisão de diretoria da ANP que aprovou a cessão. | — | — |
| `descricao_data_aprovacao` | `Data da aprovação` | texto | Data de aprovação da cessão, em texto: dd/mm/aaaa, mas em parte das linhas a célula traz mais de uma data e quebras de linha, como a fonte publica. | — | — |
| `descricao_assinatura_termo_aditivo` | `Assinatura do Termo Aditivo` | texto | Assinatura do termo aditivo, em texto: uma data (dd/mm/aaaa) ou N/A, Em andamento, Desistente. | — | — |
| `quantidade_dias_prazo` | `Prazo (dias) ²` | inteiro | Prazo da cessão, em dias, conforme a nota de rodapé da planilha; N/A fica nulo. | dias | — |
| `descricao_empresa_consorcio` | `Empresa/Consórcio(*operador)` | texto | Empresa ou consórcio vencedor, com a participação de cada uma; o asterisco marca o operador. | — | — |
| `valor_bonus` | `Bônus` | decimal | Bônus de assinatura ofertado pelo bloco. | R$ | — |
| `descricao_conteudo_local_exploracao` | `Conteúlo Local - Exploração` | texto | Conteúdo local mínimo da fase de exploração, em texto (80%, Definido no edital); o cabeçalho da fonte tem erro de grafia (Conteúlo). | — | — |
| `descricao_conteudo_local_medio_desenvolvimento` | `Conteúdo Local Médio - Desenvolvimento` | texto | Conteúdo local médio da fase de desenvolvimento, em texto (85%, Definido no edital). | — | — |
| `quantidade_pem_unidades_trabalho` | `PEM (UT)` | inteiro | Programa exploratório mínimo ofertado, em unidades de trabalho (UT); a fonte usa o ponto como separador de milhar (1.000). | UT | — |
| `valor_pem` | `PEM (R$)` | decimal | Programa exploratório mínimo ofertado, em reais. | R$ | — |
| `pontos` | `Pontos` | número | Pontuação da oferta vencedora. | pontos | — |

## No lake

- Dataset `anp/rodadas`, sem partições; um Parquet por tabela: `rlpgn-blocos.parquet`, `rlpgn-vencedoras.parquet` e `rlpgn-cessao.parquet`.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).
- As 147 linhas vazias do final do arquivo de cessões são mantidas pelo conversor (ver Cuidados).

## Cuidados de uso

- **Valores numéricos com separadores na fonte.** Bônus e PEM (R$) vêm como `237.241.063,00` (pontos de milhar, vírgula decimal), PEM (UT) como `4.088`, e os percentuais de conteúdo local como `60%`. O contrato lê bônus e PEM em reais como `decimal(20,2)` e a PEM em UT como inteiro (os percentuais seguem texto). O bônus mínimo dos blocos tem o prefixo `R$ ` nas 92 linhas da 17ª Rodada, que o conversor tira; e o conteúdo local exploratório traz o texto `Definido no edital` em 76 das 498 ofertas vencedoras.
- **Linhas vazias em `rlpgn-cessao`.** 147 das 1.294 linhas não têm nenhum campo preenchido; descarte as de `numero_processo_cessao` nulo.
- **`nome_cedente` e `nome_cessionaria` vazios** nas 12 linhas de tipo 5 (divisão da área de concessão), que não têm cedente nem cessionária (1.135 de 1.147 preenchidos).
- **Composição do contrato em texto de várias linhas.** `descricao_consorcio_antes_cessao` e `descricao_consorcio_apos_cessao` juntam os participantes com quebra de linha dentro do campo (por exemplo, `(*) Petróleo Brasileiro S/A 40%` e na linha seguinte o outro participante); separe antes de analisar. Os nomes de empresas variam de grafia entre linhas (`Petróleo Brasileiro S/A` nas composições e `Petróleo Brasileiro S.A. - Petrobras` em `nome_cedente`).
- **`numero_processo_cessao` não é único** (730 valores distintos em 1.147 linhas de dados): o mesmo processo cobre vários contratos.
- **Texto corrompido em três linhas.** `nome_cedente` traz `Petróleo Brasileiro S.A.  Petrobras` (caractere de controle U+0096 no lugar do travessão) em 3 linhas: o arquivo de origem usa o travessão do Windows-1252 e o conversor o lê como ISO-8859-1. Troque `` por `-`.
- **Escopo parcial.** Só rodadas 9 a 17 de blocos exploratórios, sem as rodadas anteriores nem partilha ou oferta permanente; não some bônus e programa exploratório de rodadas diferentes sem checar o regime.
- **Dados identificáveis.** Os nomes de empresas e consórcios são pessoas jurídicas; o arquivo não traz pessoas físicas.

## Exemplos

Número de blocos ofertados e arrematados em cada rodada, com o bônus mínimo médio, a partir da tabela de blocos:

```python
import duckdb

duckdb.sql("""
    SELECT "nome_rodada_licitacoes" AS rodada, count(*) AS ofertados,
           count(*) FILTER (WHERE "foi_arrematado") AS arrematados,
           round(avg("valor_bonus_minimo") / 1e6, 1) AS bonus_minimo_medio_milhoes_rs
    FROM read_parquet('lake/anp/rodadas/rlpgn-blocos.parquet')
    GROUP BY ALL
    ORDER BY rodada
""").show()
```

## Referências

- Dados abertos da ANP, Rodadas de Licitações de Petróleo e Gás Natural: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/rodadas-de-licitacoes-de-petroleo-e-gas-natural
- Metadados: blocos ofertados (https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/rlpgn/metadado-blocos-ofertados-rodadas.pdf), ofertas vencedoras (.../rlpgn/metadado-ofertas-vencedoras-rodadas.pdf) e processos de cessão (.../rlpgn/metadado-processos-cessao-contratos.pdf)
- Rodadas de licitações da ANP: https://www.gov.br/anp/pt-br/rodadas-anp
