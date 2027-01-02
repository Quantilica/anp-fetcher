# Changelog

Todas as mudanças notáveis deste projeto serão documentadas neste arquivo.

O formato segue [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/),
e este projeto adere ao [Semantic Versioning](https://semver.org/lang/pt-BR/).

## [4.0.4] - 2027-01-01

### Removido

- Código interno sem chamador sai: `plugin._resolve_groups`. Nada muda nos comandos, no catálogo nem no que chega ao lake.

## [4.0.3] - 2027-01-01

### Alterado

- `anp_fetcher.lake` e `anp_fetcher.reader` foram divididos por assunto nos módulos `lake_*` e `reader_*`, e o catálogo da fase de exploração passa a ler os caminhos de `catalog_fase_exploracao.tsv`; os nomes importáveis, os loggers e o que chega ao lake não mudam.

## [4.0.2] - 2027-01-01

### Alterado

- O saneamento dos nomes de coluna passa a vir do `quantilica-analytics`; o que chega ao lake não muda. O extra `analysis` passa a exigir `quantilica-analytics>=0.32.0`.

## [4.0.1] - 2027-01-01

### Alterado

- **O que era cópia local passa a vir do `quantilica-core` e do `quantilica-analytics` (kit do fetcher).** `cli.py` usa `load_host_app`/`standalone_main`; o `convert` do plugin vem de `lazy_lake_convert`; `contrato()` e a mensagem de erro em uma linha usam `load_packaged_contract` e `one_line` do `quantilica-analytics`; o `ConvertResult` local dá lugar ao de `quantilica.analytics.lake`. Os testes de molde (identidade, CLI autônoma, `convert` sem o extra e documentação) viram uma classe de `quantilica.core.testing`; o que é próprio da fonte continua nos testes daqui. Nada muda na saída dos comandos; a CLI autônoma deixa de alterar `sys.argv`. O piso sobe para `quantilica-core>=0.45.0`.

## [4.0.0] - 2026-12-30

**Esta versão tem quebras para quem lê o lake** (marcadas BREAKING abaixo): `campos-producao` troca o nome de duas colunas e `situacao-pocos` muda o tipo de duas; `amostras-rochas-fluidos-fluidos` e as profundidades de calha, testemunhos, plugues e laterais trocam o texto de nome (`descricao_*` vira `texto_*`) e ganham a coluna tipada ao lado. Os datasets afetados são reconvertidos no próximo build, pelo `contract_version`; um lake gerado antes precisa ser reconstruído neles. Exige `quantilica-analytics>=0.28.0`.

### Adicionado

- **`texto_data_conclusao_poco`: o texto da data de conclusão do poço como a fonte o publica, ao lado de `data_conclusao_poco`, nas seis tabelas de amostras (`amostras-rochas-fluidos-calha`, `-celulas`, `-laminas`, `-laterais`, `-plugues` e `-testemunhos`).** A fonte mistura `dd/mm/aaaa` e `mm/dd/aaaa` no mesmo campo em poucas linhas, e a coluna de data lê sempre dia/mês (mais de 99,99% das datas decidíveis são dia/mês; 95 linhas são mês/dia sem dúvida): a data ambígua (`04/09/2014`) é lida como 4 de setembro, sem aviso. A coluna de texto guarda a grafia exata (inclusive `Sem data`, `#N/D`, `00/01/1900` e a observação junto da data, que ficam nulos na coluna de data), sem os espaços das pontas; um `-` sozinho chega nulo, porque o leitor do conversor o lê como vazio. Datas impossíveis da fonte ficam como vieram: o poço `1-DEV-15A-ESS` de testemunhos tem 29/01 de cada ano de 2010 a 2039 (471 linhas, 39 delas depois de 2026). A data não muda (mesmo tipo, mesmos valores, mesmas linhas), então só quem lê todas as colunas com `SELECT *` vê uma coluna a mais. `contract_version` sobe a 5 nas seis tabelas, o que reconverte os arquivos delas no próximo build. O conversor copia o texto da coluna da fonte para a irmã `texto_<x>` antes de qualquer outro preparo (a irmã não declara `nome_na_fonte`), sem regra nova no motor.

### Alterado

- **`acervo-dados-tecnicos.volume_dados` declara a unidade `MB`.** A fonte não declara a unidade (o cabeçalho é só `VOLUME`); antes o contrato dizia só que os valores sugeriam megabytes, sem confirmação. A unidade foi confirmada por cruzamento com a listagem PROMAR da própria ANP (`adt-promar`, que declara o tamanho em GB): em 33 de 52 projetos comparáveis a razão entre `VOLUME` e o tamanho em GB fica entre 900 e 1.100, com mediana de 1.000 e nenhuma acima de 1.104 (megabytes decimais). Só a unidade e a descrição mudam: o tipo, os valores e o `sha256` do contrato são os mesmos, então nada é reconvertido. `volume_dados` (MB) e `tamanho` (GB) não se somam sem converter.
- **BREAKING (para quem lê o lake): as coordenadas em graus, minutos e segundos com dois-pontos viram `float64` (graus decimais) em `campos-producao` e `situacao-pocos`.** A fonte as escreve como `-21:20:01,787` (e `+00:21:46,990` ao norte); o formato `dms_lat_dp`/`dms_lon_dp` do `quantilica-analytics` as lê. Em `campos-producao-vertices`, `latitude_graus_minutos_segundos` e `longitude_graus_minutos_segundos` (texto) passam a se chamar `latitude` e `longitude` (`float64`, unidade `graus`): um nome com "graus_minutos_segundos" mentiria sobre uma coluna de graus decimais, e `latitude` e `longitude` são os nomes do glossário do lake. Em `situacao-pocos`, `latitude_base` e `longitude_base` mantêm o nome e mudam de `string` para `float64`. Conferido com o bruto: as 9.769 coordenadas de vértice e as 27.213 de poço leem sem nenhuma falha, iguais a um leitor independente (diferença abaixo de 1e-9 grau); as linhas sem coordenada (141 em `situacao-pocos`) seguem nulas. `contract_version` sobe a 3 nos dois datasets, que são reconvertidos no próximo build. O datum não é WGS84: `situacao-pocos` não o declara, mas confere com `acervo-dados-tecnicos`, que declara SIRGAS2000 (770 pares de poço, diferença de cerca de 1e-9 grau), então é SIRGAS 2000; `campos-producao` também não o declara e é provavelmente SIRGAS 2000, como as demais tabelas da ANP. Quem lia o texto passa a ler graus decimais; a grafia exata em graus, minutos e segundos deixa de ser gravada nesses dois datasets (o valor se preserva: três casas decimais de segundo cabem em `float64`).
- **BREAKING (para quem lê o lake): `amostras-rochas-fluidos-fluidos` passa a ter a data de conclusão do poço como `date`, e a coluna de texto muda de nome.** `descricao_data_conclusao_poco` (texto) vira `texto_data_conclusao_poco`, com o mesmo texto, e `data_conclusao_poco` (`date`, o nome das outras seis tabelas) entra ao lado, com `formato = ["dmy", "dmy2", "dmy_mmm4", "dmy_mmm2", "serial_excel"]` (`dd/mm/aaaa`, `dd/mm/aa`, `14-Dez-2007`, `5-jul-10` e o serial do Excel; `Sem data`, `#N/D`, `#REF!` e `00/01/1900` ficam nulos). O `dmy_mmm4` é o formato do `quantilica-analytics` que lê o ano de quatro dígitos depois do mês abreviado (336 linhas de `14-Dez-2007`). A fonte traz uma data impossível, `24/06/2103` (2 linhas), que fica como veio. Como nas outras tabelas, a fonte mistura dia/mês e mês/dia: só a data cujo segundo campo passa de 12 é detectada e fica nula. Conferido com o bruto: das 40.033 linhas, 37.902 viram data (iguais a um leitor independente), 2.083 são vazias ou `Sem data` e 48 não são data (42 delas de 2023, 1,16% desse arquivo: `5/13/2011`; o ano `02014` e o cabeçalho repetido como dado), que ficam nulas e contam em `cast_nulls`; por isso `max_invalid_frac` da coluna é 0,02. `contract_version` sobe a 3, e o dataset é reconvertido no próximo build.
- **BREAKING (para quem lê o lake): as profundidades de calha, testemunhos, plugues e laterais viram `float64` em metros, e o texto da fonte muda de nome.** `descricao_profundidade_topo` e `descricao_profundidade_base` (calha e testemunhos), `descricao_profundidade_plugue` (plugues) e `descricao_profundidade` (laterais) deixam de existir como texto: o mesmo texto fica em `texto_profundidade_topo`, `texto_profundidade_base`, `texto_profundidade_plugue` e `texto_profundidade`, e o número entra em `profundidade_topo`, `profundidade_base`, `profundidade_plugue` e `profundidade` (`float64`, unidade `m`, sem perda de casas: `1115,800049` é lido inteiro). A fonte mistura `1.008,00`, `1.008,00 m`, `2 154,00` (espaço como milhar), `2,797.00` e `116.0` na mesma coluna: o contrato declara `separador_milhar = "espaco"` (formato novo do `quantilica-analytics`), `remover_sufixo = ["m", "M"]` e deixa o modo decimal automático, que lê as quatro grafias e recusa o que é ambíguo (`4.813`, `423,650`: milhar ou decimal?) em vez de adivinhar. As sentinelas são só os marcadores de "sem valor" da fonte, numa **lista única nas quatro tabelas** (`SUP`, `No ID` e todas as grafias de caixa e pontuação vistas, `N/I`, `n/a`, `não identificado`, `Não informado`, `Sem identificação`; nenhum é número): 235 e 66 valores em calha (topo e base), 21 e 18 em testemunhos, 467 em plugues e 37 em laterais ficam nulos, com o texto ao lado. `SUP` quer dizer superfície (165 linhas em calha): fica nulo e o número não é preenchido, para não reinterpretar a fonte. **`0,00` não vira nulo, embora a fonte o use também como "sem informação"** (5.656 linhas em plugues, 479 em laterais, 495 no topo e 496 na base de testemunhos): anular seria reinterpretar o que a fonte publicou. A descrição das colunas traz as contagens e como reconhecê-lo (as outras profundidades do poço, no mesmo ano, passam de 100 m em 3.193 das 5.656 de plugues; em 2.463 todas são 0). Em calha, topo 0 é plausível (19.527 linhas, topo na superfície). O que não é um metro único (intervalo como `1105 a 1579`, letra de amostra como `1528,00B`, `1,502,30`, `1.74,00`, observação) fica nulo e conta em `cast_nulls`: 15 e 26 valores em calha, 0 e 1 em testemunhos, 240 em plugues e 330 em laterais, no máximo 0,128% de um arquivo (laterais de 2019: 88 de 68.901); o limite de falhas é 0,5% nas quatro tabelas. Conferido com o bruto contra um leitor independente: nenhuma divergência (o único valor que o leitor independente lia e o motor recusa é `423,650`, ambíguo). Valores impossíveis da fonte (60.212 m em calha, 18.824 m em plugues) seguem como vieram. A profundidade de lâminas e células (`descricao_profundidade_lamina`) continua texto: é intervalo. `contract_version` sobe a 6 nas quatro tabelas, reconvertidas no próximo build.
- **`acervo-dados-tecnicos`: `latitude_base_graus_minutos_segundos` e `longitude_base_graus_minutos_segundos` seguem texto, de propósito.** Aqui a fonte traz a mesma posição em graus decimais ao lado (`latitude_base`, `longitude_base`); nas 852 linhas dos poços públicos a diferença entre as duas notações é de no máximo 5e-9 grau (arredondamento da fonte). Converter o texto criaria duas colunas numéricas iguais, então ele fica como a fonte publica, e só a descrição passa a dizer isso. Nenhum dado muda e nada é reconvertido.
- O piso do extra `analysis` sobe a `quantilica-analytics>=0.28.0`, a primeira versão que lê `dms_lat_dp` e `dms_lon_dp`.

### Corrigido

- **Documentação dos datasets: a prosa que ainda dizia que as colunas são texto passa a dizer o tipo do contrato.** 119 páginas de `docs/datasets` repetiam que "o lake guarda tudo como texto", que "todas as colunas são texto", ou mandavam converter com `try_cast` e `replace(...)::DOUBLE` colunas que o contrato já tipa (`float64`, `decimal`, `date`, `timestamp`, inteiro): as 48 páginas de `movimentacao-derivados*`, as de produção por poço e por campo (`producao-*`, `producao-poco-abertos*`, `ppg*`), as de preços e royalties (datas em série do Excel e valores em reais), os acervos de amostras de rochas e fluidos, e as de `autorizacoes-gn`, `blocos-contrato`, `armazenagem-terminais`, `comercializacao-gn`, `distribuidores`, `incidentes`, `multas`, `pdi`, `pmqc`, `rodadas`, `vdpb*` e outras. As unidades em `unidades_de_medida` que diziam "(texto, vírgula decimal)" para coluna numérica perdem o parêntese, e o `lake.colunas` das páginas tocadas confere com o `schema.json`. Onde a coluna é texto de fato (percentuais com `%` em `fiscalizacao-conteudo-local`, códigos, profundidade de lâmina), a página diz por quê. O `lake.colunas` de 19 páginas passa a conferir com o `schema.json` (as chaves de partição não entram na conta), com um teste novo que compara os dois em todas as páginas, e os esquemas de quatro datasets são regenerados do lake. Só documentação: nenhum dado nem contrato muda neste item.

## [3.0.0] - 2026-12-28

**Esta versão tem duas quebras.** (1) Para quem lê o lake: `data_referencia` vira `competencia` em `preco_referencia_gn`, `preco_referencia_petroleo` e `producao-zona`, e `data_retrato` em `tancagem`; os quatro datasets são reconvertidos no próximo build (ver *Alterado*). (2) Para quem importa o pacote em Python: saem `anp_fetcher.contracts`, `wrangling.convert_one`, `wrangling.convert_group`, `wrangling.extract_schema`, `reader.normalize_dtypes`, `reader.QualityReport`, `reader.write_parquet` e afins; use `anp_fetcher.lake.converter` (ver *Removido*).

### Adicionado

- **`anp discover` confere as listas de nomes literais contra a página.** Para a fase de exploração e para as vendas municipais dos dados estatísticos, relata a entrada confirmada que a página já não lista (a ANP renomeou o arquivo) e o link recente da página que o catálogo não conhece. Os dois contam como mudança (`has_changes`, `--fail-on-change`). As URLs são comparadas sem esquema, query, âncora, barra final e caixa. O link de ano pendente que a ANP publicou com outro nome (outra extensão, pasta nova como `asfalto/2025/`) é relatado durante toda a espera de dois anos, não só no ano seguinte. Página que não carrega, ou que não lista nenhum link das pastas do catálogo (resposta vazia, bloqueio), vira aviso (`catalog_page_errors`), como nos acumulados, e não renomeação em massa.

### Alterado

- **Arquivos acumulados: o `sync` baixa o nome que a página da ANP publica.** Nos grupos `vdpb-abertos`, `pp-abertos`, `pb-abertos` e `ie-abertos`, os arquivos com o intervalo de anos no nome (`vendas-combustiveis-m3-1990-2025.csv`) passam a ser resolvidos a cada `sync`/`check` pela página do tema (lida uma vez por processo, com o mesmo parser do `discover`): se a página publica o arquivo com outro ano final (`...-1990-2026.csv`), o endereço da entrada passa a ser esse, e o nome do catálogo vira reserva para o 404. Só o endereço muda: `id`, `base_id` e ano da entrada seguem os mesmos, então o arquivo guardado (`<base_id>@AAAAMMDD.csv`), a deduplicação por sha256 contra a versão vigente e o conjunto no lake são os da série de antes, sem arquivo em duplicata. A página precisa publicar o mesmo prefixo, a mesma pasta, a mesma extensão e o mesmo ano inicial, com ano final maior que o do catálogo; o de maior ano final vale, mesmo que a página ainda liste o nome antigo ao lado (nunca se anda para trás). Para o arquivo que a página confirma ou renomeia, os nomes de reserva que ela não publica (o palpite do ano final mais novo da 2.19.1) deixam de ser tentados. Se a página não responde, não lista nenhum arquivo do grupo (resposta vazia, bloqueio, layout novo) ou não diz nada sobre um arquivo (nem o nome do catálogo nem outro da mesma série), o `sync` avisa no log e usa o nome do catálogo exatamente como estava, com as reservas de antes, que só são tentadas depois de um 404. Duas entradas de mesma série e anos finais diferentes não passam a apontar para o mesmo arquivo novo: só a de ano final maior troca. A lista de reservas nunca repete a URL escolhida nem a si mesma. Só falha de leitura da página (rede, HTTP, texto ilegível) cai para o catálogo com aviso; erro de programação sobe. O `list` não consulta a página. `anp discover` continua relatando a diferença (`accumulated_differs`).
- **BREAKING (para quem lê o lake): quatro colunas de data mudam de nome.** `data_referencia` vira `competencia` em `preco_referencia_gn`, `preco_referencia_petroleo` e `producao-zona` (nos três é sempre o primeiro dia do mês, a competência mensal) e vira `data_retrato` em `tancagem` (é a data em que o retrato foi disponibilizado, um dia qualquer, e não o mês do nome do arquivo). O tipo (`date`) e os valores não mudam; o `nome_na_fonte` também não. `contract_version` sobe a 3 nos três primeiros e a 4 em `tancagem`, o que reconverte os arquivos desses quatro datasets no próximo build; um lake gerado antes precisa ser reconstruído nesses datasets, e consultas que citam `data_referencia` neles passam a citar o nome novo. `data_referencia_situacao`, de `situacao-pocos`, e os demais datasets não mudam.
- O piso de `quantilica-core` (e o de `quantilica-core[docs]`, usado nos testes) sobe a `>=0.40.0`, a primeira versão que registra no sidecar o endereço novo de um arquivo já guardado (`confirmed_urls`). Com a 0.39.0, o acumulado renomeado na página seria baixado de novo a cada rodada de coleta, porque o planejamento não reconheceria o endereço novo como confirmado.

### Removido

- **BREAKING (para quem importa o pacote em Python): conversão antiga para Parquet, sem uso desde que o lake passou a ler o contrato de colunas.** Saem `wrangling.convert_one`, `wrangling.convert_group` e `wrangling.extract_schema`; o módulo `anp_fetcher.contracts` (`CONTRACTS`, os `DataContract` Python de SHPC e reservas); em `anp_fetcher.reader`, `normalize_dtypes`, `QualityReport`, `ColumnQuality`, `write_parquet`, `DEFAULT_NULL_VALUES`, `META_QUALITY` e `META_CAST_NULLS`; e as chaves de especificação que só eles liam (`null_values`, `max_invalid_frac`, `numeric_prefix`). O que o `convert`/`pipeline` e o lake usam não muda: `wrangling.spec_for` e `DEFAULT_SPEC` seguem em `anp_fetcher.wrangling` (que não exige mais o extra `analysis`), e o Parquet gravado é o mesmo. Quem importava essas funções de fora do pacote deve usar `anp_fetcher.lake.converter` (`anp-fetcher convert`).

### Corrigido

- **Acumulados renomeados na página davam 404 até alguém editar o catálogo.** Só o ano final de reserva (até o ano do relógio) cobria a troca, e nenhum nome fora desse padrão. A resolução pela página (acima) cobre qualquer ano final que a ANP publicar.
- **Fase de exploração: dez arquivos de fevereiro a abril de 2026 davam 404.** A ANP renomeou os arquivos de `declaracoes-comercialidade` (fev, mar, abr), `pads-concluidos` (fev, mar, abr), `pocos-exploratorios` (fev, mar, abr) e `blocos-contrato` (abr) para o nome regular da página (`pads-concluidos-fev.csv` no lugar de `pads-concluidos_fev_2026.csv`, e assim por diante; o de março de `declaracoes-comercialidade` termina em `-mar-csv`, sem ponto, como a página o lista). O nome antigo dá 404 (sem redirecionamento) e o novo, 200 (conferido em 25/12/2026); até 20/12 o nome antigo redirecionava para o novo. O conteúdo dos dez nomes novos é idêntico (sha256) ao do arquivo vigente no bruto, baixado pelo nome antigo: não há duplicata, órfão nem versão nova. Os identificadores não mudam.
- **Vendas municipais anuais (`vendas-municipais-asfalto`, `-etanol-hidratado`, `-gasolina-c` e `-gasolina-aviacao`): o catálogo não parava mais em 2024.** A lista de anos era fixa (`range(2000, 2025)`). Passa a ir até o ano anterior ao de hoje; os anos depois de 2024 (o último que a página dos dados estatísticos lista) entram com `pending_publication`, de modo que o 404 do ano ainda não publicado não é erro. A tolerância dura dois anos: passada ela, o 404 volta a ser erro e acusa a ANP parada ou o catálogo defasado. Para os anos de 2000 a 2024 o catálogo é idêntico ao anterior. Em janeiro de 2027 entram 2025 e 2026; em dezembro de 2026 já entra 2025.

## [2.20.1] - 2026-12-25

### Corrigido

- **`distribuidores`: a data de término do contrato lê o serial do Excel.** O `ce-cr.csv` da ANP (`distribuidores-cessao-espaco`) grava a coluna `TÉRMINO CONTRATO` ora como o número serial do Excel (`46387` é 31/12/2026; as versões de 07/11 a 05/12 e a de 19/12/2026), ora como texto `dd/mm/aaaa` (a de 12/12/2026), e às vezes as duas formas no mesmo arquivo; o contrato só lia o texto e o build de 25/12/2026 derrubou o arquivo (2024 de 2024 valores com falha de cast), e com ele todo o `anp`. `data_termino_contrato` passa a declarar `formato = ["dmy", "serial_excel"]`. Conferido com o bruto: nas 2.011 linhas da versão de 19/12 que têm par na de 12/12, o serial dá exatamente a data em texto. Datas impossíveis (`31/11/2027`) e seriais acima de 31/12/2099 (`413194` e `413256`, o ano 3031, que o motor leria como data; o conversor os recusa com o prefixo `serial fora da faixa`) ficam nulos, dentro do limite de 1% de falhas (8 nulos em 2.026 linhas na versão de 19/12). `contract_version` 4; as três linhas do dataset (`distribuidores-cessao-espaco`, `-filiais` e `-inutilizadores-glp`) são reconvertidas no próximo build.
- **`vdpb-abertos`: o cabeçalho `Vendas de Biodiesel (m³)`.** A ANP renomeou a coluna de `Vendas de Biodiesel` entre as versões de 02/12 e 19/12/2026 (`vendas-biodiesel-b100-m3.csv`); a conversão falhava com "colunas da fonte que o contrato 'vdpb-abertos' não declara". O contrato aceita os dois cabeçalhos para `vendas_biodiesel`. O Parquet não muda; como o hash do contrato muda, os 23 arquivos do dataset são reconvertidos uma vez.

## [2.20.0] - 2026-12-24

### Alterado

- **Colunas por ano declaradas como série.** Os contratos de colunas de `ie`, `pp`, `vdpb-historico`, `ppg-historico`, `pb` e `pdi` declaravam uma entrada por ano (`ANO 2000` a `ANO 2026`; `2019` a `2026` no `pdi`) e a conversão falharia com "colunas da fonte que o contrato não declara" quando a ANP publicasse o ano seguinte. Cada contrato passa a ter uma única entrada de série (`anos = [2000, 2099]`, `[2005, 2099]` no `pb` e `[2019, 2099]` no `pdi`, com o marcador `{ano}` no nome, no cabeçalho da fonte e na descrição): a coluna de cada ano novo entra sozinha, na posição da série, e um ano fora da faixa falha com o nome da coluna e a faixa. O Parquet gerado hoje não muda (mesmo esquema e mesmos dados, conferidos contra os arquivos reais dos seis datasets); só muda o `quantilica.contract.sha256` do rodapé, e por isso o `convert` sem `--force` regrava uma vez os arquivos desses seis datasets. `contract_version` continua em 2.
- O piso do extra `analysis` sobe a `quantilica-analytics>=0.25.0` e o de `quantilica-core` (e de `quantilica-core[docs]`, usado nos testes) a `>=0.39.0`, as versões que entendem a série anual no contrato de colunas. Com versões anteriores, a leitura dos contratos falha com `chaves desconhecidas ['anos']`.

## [2.19.1] - 2026-12-23

### Corrigido

- **Catálogos sem ano final fixo, para a virada para 2027 e as seguintes.** `producao-fdp-terra` passa a gerar por regra os trimestres encerrados de 2026 em diante (parava no 1º trimestre de 2026; o id e a URL dele não mudam). Arquivos que a ANP publica depois do fim do período entram como `pending_publication` (o 404 vira "ainda não publicado" e não derruba a coleta): `producao-mar` do ano corrente, os dois últimos trimestres de `producao-terra`, `sondas-operacao` do ano anterior até junho, o biênio novo de `intervencoes-pocos`, o BAR de `reservas-nacionais` do ano anterior até agosto. `arf-depositarias` e `arf-consolidacao` passam a incluir o ano novo sem editar o catálogo.
- **Acumulados com o intervalo de anos no nome** (`...-1990-2025.csv`) ganham como reserva (`fallback_urls`) os nomes com o ano final mais novo, até o ano corrente: se a ANP republicar o arquivo como `...-1990-2026.csv` e o nome antigo der 404, o `sync` baixa o novo, no mesmo arquivo do acervo e com o mesmo id. O nome confirmado segue sendo o principal, e `anp discover` continua relatando a diferença.
- Um teste passa a recusar ano final literal em `catalog*.py`, e os testes de contagem deixam de depender do ano do relógio.

## [2.19.0] - 2026-12-23

### Adicionado

- `anp discover` passa a relatar (`accumulated_differs` no `--json`, linhas `ACUMULADO` no texto) os arquivos acumulados dos dados abertos de vendas, processamento, biocombustíveis e importação/exportação cujo nome na página da ANP traz outro intervalo de anos que o do catálogo (`...-1990-2025.csv` republicado como `...-1990-2026.csv`). É só relatório: o `sync` segue baixando o nome do catálogo, e a diferença não entra em `has_changes`. Se a página de um grupo não puder ser lida, o motivo vai para `accumulated_errors` no `--json` (linha `Não consegui ler a página de <grupo>` no texto), sem derrubar o `discover`.

### Corrigido

- `movimentacao-gn` e `producao-fdp-mar` deixam de ter ano e mês de corte fixos (junho/2026 e 2026): o catálogo vai até o mês corrente menos a defasagem de publicação (um mês) e ganha o ano novo sozinho, e o último período esperado leva `pending_publication`. Com isso, julho a novembro de 2026 de `movimentacao-gn` passam a ser coletados.
- Fase de exploração: agosto a novembro de 2026 passam a ser coletados nos nove grupos. Depois do último mês literal de cada grupo, os meses vêm de uma regra (`<prefixo do grupo>-<mês abreviado>.csv`, nomes lidos da página da ANP, com a exceção de agosto dos processos sancionadores), até o mês corrente menos um mês; o último mês esperado leva `pending_publication`, e o ano novo aparece sem mexer no código.

## [2.18.0] - 2026-12-22

### Adicionado

- **Contrato de colunas** (`src/anp_fetcher/contratos/<dataset>.columns.toml`, 134 arquivos empacotados com o fetcher e lidos por `anp_fetcher.lake.contrato()`): nome do lake, nome na fonte (por era), tipo, formato, sentinelas, descrição e unidade de cada uma das 2.337 colunas. A tabela Variáveis de cada página em `docs/datasets/` passa a derivar deles.
- `lake`: mensagens de erro de conversão com todas as linhas do erro do motor (coluna, contagem e exemplos), em vez de só a primeira.

### Alterado

- **BREAKING (para quem lê o lake): o Parquet passa a ser tipado pelo contrato** (`contract_version` 2, `quantilica.schema_version` 2). Os nomes de coluna e os tipos mudam em todos os datasets (o mapa completo, antigo para novo, está em cada página de `docs/datasets/`, na coluna *Na fonte* da tabela Variáveis); um lake gerado por versões anteriores precisa ser reconstruído (`convert --force` não basta: misturaria colunas antigas e novas). As regras:
  - nomes em `snake_case` sem acento, com os prefixos da norma do lake: `Valor de Venda` vira `valor_venda`, `Data da Coleta` vira `data_coleta`, `Estado - Sigla` vira `sigla_uf`, `Municipio` vira `nome_municipio`, `CNPJ da Revenda` vira `cnpj`, `Produção de Óleo (m³)` vira `producao_oleo` (a unidade passa ao contrato), `Mês/Ano` vira `competencia`, `Nome Poço ANP` vira `nome_poco_anp`, `Óleo (bbl/dia)` vira `vazao_oleo`, `Quantidade de Produto (mil m³)` vira `quantidade_produto`;
  - cabeçalhos de eras diferentes da mesma coluna são uma coluna só (`preco`/`preço`, `Período`/`PERIODO`, `Gás Natural (Mm³/dia) Total`/`Total Gás Natural (Mm³/dia)`...);
  - o ano e o mês das planilhas estatísticas ficam `ano` e `mes` (`int32`; o mês por extenso `JUL` vira 7), e o mês de referência em texto (`MM/AAAA`, `mmm/AAAA`, `AAAA/MM`) vira `competencia` (`date`, primeiro dia do mês).
- **BREAKING: tipos.** Preços e valores em reais passam de `double` ou texto a `decimal(p,s)` exato (`valor_venda` `decimal(12,4)`, `valor_compra` `decimal(12,5)`, multas e investimentos `decimal(20,2)`, royalties de 2 a 8 casas conforme a medida no bruto); volumes, vazões, composições e coordenadas, de texto a `float64`; contagens e anos, de texto a `int32`; datas, de texto a `date` e instantes a `timestamp`; as marcas `Sim`/`Não` e `S`/`N` de domínio fechado, a `bool`. Códigos, CNPJ, CEP e números de contrato seguem texto, como a fonte publica (a máscara não é removida).
- **O serial do Excel de `royalties_*`, `participacoes_especiais` e `preco_referencia_*` vira data** (`competencia`, `data_caixa`, `data_referencia`): o lake guardava o número (`40817`) como texto.
- **Mais colunas tipadas com os parsers novos do motor** (`contract_version` 3 em 14 contratos; o Parquet gravado antes é reconvertido sozinho):
  - frações de destilados leves, médios e pesados (`fracao_volume_destilados_*`) de `ppg`, `ppg-presal` e das quatro variantes de `producao-poco-abertos`: `float64` em `%`, lendo `20.1%`, `20,1%` e `.46%` (o símbolo sai com `remover_sufixo`; o `%` solto, que a fonte escreve em 5% das linhas, é nulo);
  - `pml.descricao_data_fabricacao` passa a `data_fabricacao` (`date`: `dd/mm/aaaa` e `dd/mm/aa` com pivô 50; `NÃO IDENTIFICADO` é nulo);
  - `descricao_data_conclusao_poco` passa a `data_conclusao_poco` (`date`) em `amostras-rochas-fluidos-calha`, `-celulas`, `-laminas`, `-laterais`, `-plugues` e `-testemunhos`: `dd/mm/aaaa`, `dd/mm/aa`, `dd-mmm-aa` (`5-jul-10`) e o serial do Excel; `Sem data`, `#N/D`, `#REF!` e `00/01/1900` (a data zero do Excel) são nulos. Uma data com observação no mesmo campo (`8/01/2011 (data de partida da sonda)`) ou com o mês acima de 12 (`1/21/2020`, um `mm/dd` que só se reconhece assim) vira nulo e conta em `cast_nulls`; a data `mm/dd` com os dois campos até 12 é lida como `dd/mm`, sem aviso (ver Corrigido); em `-laterais`, `-plugues` e `-testemunhos` o limite da coluna é 0,5%, porque num arquivo de 2017 a observação chega a 0,3% das linhas;
  - `amostras-rochas-fluidos-laminas`: `descricao_quantidade_laminas_delgadas` e `descricao_quantidade_laminas_bioestratigraficas` passam a `quantidade_laminas_delgadas` e `quantidade_laminas_bioestratigraficas` (`int32`; `-` e `Não informado` são nulos); `amostras-rochas-fluidos-calha`: `descricao_total_caixas` passa a `quantidade_caixas` (`int32`; `#REF!` é nulo);
  - `acervo-dados-tecnicos.descricao_volume` passa a `volume_dados` (`float64`; `Não informado` é nulo; a unidade não é declarada, ver Corrigido).
  Conferido sobre o bruto inteiro dessas colunas (cerca de 770 mil frações, 13,7 mil datas do `pml`, 1,3 milhão de datas de `calha`, 3,2 milhões de linhas de `laminas`): 99,99% ou mais dos valores convertem em todas; as falhas são observações e erros da planilha, e nenhum arquivo passa do limite da coluna.
- O conversor não aplica mais `normalize_dtypes` nem os `DataContract` Python (`contracts.py`) ao gravar o lake: só aparam os espaços das pontas do texto, tiram o prefixo `R$` e trocam o mês por extenso; o resto é do contrato. `wrangling.convert_group`/`convert_one` (rotina antiga, fora do lake) seguem como estavam.
- Os cabeçalhos de 2019 da produção por poço (`ANP`, `Operador`, `Operadora`) têm o sentido trocado em relação aos demais arquivos (`Operador` é o nome do poço no operador, e `Operadora` a empresa): o conversor os traduz antes do contrato, e `nome_operador` passa a ser sempre a empresa.
- **Mais rigor.** Uma coluna nova na fonte, ou um valor que não converte (acima de `max_invalid_frac`, 0,1% por padrão), faz a conversão do arquivo falhar, com a coluna e exemplos na mensagem; antes, a coluna entrava como texto e o valor virava nulo. As tolerâncias que existem estão no contrato, por coluna: `incidentes.volume`, `distribuidores.data_termino_contrato` (data impossível `31/11/2027`) e três colunas de `fiscalizacao-conteudo-local` e `preco_referencia_petroleo`.
- Os painéis estatísticos largos (`ie`, `pb`, `pp`, `ppg-historico`, `vdpb-historico`) têm uma coluna `valor_ano_AAAA` por ano da fonte: um ano novo na planilha pede a coluna no contrato.
- O atalho que dispensa abrir um ZIP já gravado inteiro no lake (`_recorded_whole_zips`) passa a comparar a versão e o SHA-256 do contrato do dataset; com o Parquet tipado, a comparação sem eles nunca dava "em dia".
- O extra `analysis` passa a depender de um `quantilica-analytics` (e de um `quantilica-core`) com contrato de colunas tipado (`DataContract.from_toml`, `SCHEMA_VERSION`); os pisos de versão são fixados na release.

### Corrigido

- `movimentacao-derivados-liquidos-vendas-historico.quantidade_produto`: em 2017 a fonte escreve as quantidades a partir de 1 mil m³ como o inteiro `valor x 10^6` com ponto a cada três dígitos (`15.625.000` é 15,625; `169.258.381` é 169,258381), e o contrato as anulava (17.951 de 92.431 linhas de 2017; o limite de 3% da coluna escondia a perda): o total de 2017 no lake era 13.497,5 mil m³ contra 115.953,6 de fato (2016 soma 114.344,5; 2018, 115.749,9). O conversor (`anp_fetcher.preparo.corrigir_milhar_vendas_2017`) devolve o ponto decimal a esses valores, só neste dataset e só nas linhas de 2017, antes do contrato; o valor não se perde e o limite da coluna volta a 0,1%. `contract_version` 3.
- **Separador decimal de cada coluna conferido no bruto** (`contract_version` 3 em `distribuidores`, `incidentes`, `tancagem`, `reservas-nacionais`, `pmqc` e `blocos-contrato`). `distribuidores`: as 18 colunas `volume_*` liam vírgula ou ponto como decimal (`separador_decimal = "ambos"`), mas a fonte só escreve vírgula decimal (`96,459`, `1688,75`) e, em dois valores, ponto de milhar (`10.500`, `30.307`, conferidos pela soma dos produtos igual ao `VOLUME` da linha); `10.500` virava 10,5 m³ e agora é 10500. Passam a declarar `","`. `incidentes.latitude` e `longitude`, `pmqc.latitude` e `longitude`, `tancagem.capacidade_tancagem` e as cinco colunas de `reservas-nacionais` só trazem ponto decimal (ou número da planilha): passam a declarar `"."`. Seguem em `"ambos"` só as colunas em que a fonte mistura os dois sem milhar: `blocos-contrato.area` (três arquivos com ponto, os outros com vírgula), `movimentacao-derivados-liquidos-vendas-historico.quantidade_produto` (2017 com ponto, os demais anos com vírgula) e as frações de destilados (`20.1%` e `20,1%`). Nenhum valor das demais colunas muda; conferido sobre o bruto inteiro de cada uma, sem novo valor nulo.
- Produção por poço (`ppg`, `producao-poco-abertos-anual`): o membro `2020_06_producao_mar` (CSV e planilha) traz o cabeçalho de três níveis seguido da linha de cabeçalho plano de 2019 (`Estado;Bacia;ANP;Operador;Site_Mar_Jun_Campo;Operadora;...;FrDestLEvV;...`), que o leitor gravava como uma linha de dado (UF `Estado`, campo `Site_Mar_Jun_Campo`, poço `ANP`, e os rótulos nas colunas numéricas, que a conversão de `fracao_volume_destilados_*` apontava como `FrDestLEvV`). O leitor passa a descartar a linha em que quase todas as células (três ou mais, 60% das preenchidas) são o rótulo de algum nível do cabeçalho na mesma posição; varridos todos os membros de `ppg` e `producao-poco-abertos*` (cerca de 4,6 milhões de linhas), só esse membro tinha a linha repetida.
- `acervo-dados-tecnicos.volume_dados` declarava `unidade = "GB"` sem evidência: o cabeçalho `VOLUME` das listagens de sísmicos de 2019, 2020 e 2021 não traz unidade (a coluna `TAMANHO (GB)` do PROMAR é a que diz GB) e não há dicionário que a informe. A unidade sai do contrato e da página (`contract_version` 4); a descrição diz que a fonte não a publica e registra, como hipótese, que os valores sugerem megabytes (a mediana dos levantamentos 3D é 2.689 e o maior valor, 16.656.683,74, seria 16 petabytes em GB).
- `amostras-rochas-fluidos-calha`, `-celulas`, `-laminas`, `-laterais`, `-plugues` e `-testemunhos`, `data_conclusao_poco`: a descrição, as páginas de `docs/datasets` e este CHANGELOG diziam que uma data com mês e dia trocados vira nula. A fonte mistura `dd/mm/aaaa` e `mm/dd/aaaa` no mesmo campo e o contrato lê tudo como `dd/mm`: só a data em que o segundo campo passa de 12 é detectada (7 casos no bruto inteiro); a data ambígua, com os dois campos até 12, é lida como `dd/mm` sem aviso (71.863 das 180.661 combinações distintas de arquivo, poço e data do bruto). No bruto, 32 poços têm datas diferentes entre tabelas e anos por essa troca (`1-PGN-1-MA`: `09/04/2014` em calha e em laterais de 2020 a 2025, `04/09/2014` em laterais de 2018 e 2019). A descrição passa a dizer isso (`contract_version` 4); o valor lido não muda. Uma coluna com o texto bruto ao lado da data fica como decisão de desenho, não feita aqui.

### Removido

- `_QualityLakeWriter` e o rodapé `anp.quality` do Parquet do lake: a contagem do que virou nulo passa a ser a do motor (`quantilica.cast_nulls` e `quantilica.cast_report`). `QualityReport` e `normalize_dtypes` continuam em `reader` para a rotina antiga.

### Limitações conhecidas

Colunas com texto misto ou sujo na fonte ficam `string`, com a descrição dizendo o motivo, porque um parser que as lesse perderia valores reais:

- **Profundidades das amostras de rochas e fluidos** (`descricao_profundidade_*`): a fonte escreve o milhar com espaço (`2 154,00`; 0,4% das linhas em `-testemunhos`), a vírgula como milhar com ponto decimal (`2,963.26`, em `-plugues`, 0,8%), intervalos (`1.470,00 - 1.500,00`, `4512.00 a 4513.00`), letra junto do número (`1528,00B`) e observações (`SUP`, `No ID`, `Total de caixas`); o `m` do fim (`1.008,00 m`) o motor já tira, mas o milhar com espaço e o milhar-vírgula ainda não têm parser.
- **Data de conclusão em `amostras-rochas-fluidos-fluidos`**: `14-Dez-2007` (dia, mês abreviado e ano de quatro dígitos, 0,9% das linhas) não tem formato; as outras seis tabelas já leem a coluna como data.
- **Porcentagens de conteúdo local de `fiscalizacao-conteudo-local`** (142 colunas, `50,00%`): o `%` o motor tira, mas a coluna traz `*` em 55% das células, uma legenda de "não se aplica" que não pode virar número nem nulo sem perder o sentido. `rodadas` (`80%` ou `Definido no edital`) está no mesmo caso.
- **Coordenadas em graus, minutos e segundos com dois-pontos** (`-12:29:43,653`, em `acervo-dados-tecnicos`, `campos-producao` e `situacao-pocos`): `dms_lat` e `dms_lon` leem `°`, `'` e `"` ou espaços, não dois-pontos.
- **Datas com mais de um valor na célula** (`rodadas.descricao_data_aprovacao`, `pdi.descricao_data_publicacao`) e campos que misturam número e texto (`pmqc.resultado_ensaio`, `amostras-rochas-fluidos-fluidos.descricao_volume`, `descricao_total_caixas` de `-testemunhos`, com frações como `1/9`).

## [2.17.1] - 2026-12-16

### Corrigido

- Documentação: o grupo `royalties` não tem página própria; removidos 6 links quebrados para `royalties.md` nas páginas de dataset, que quebravam o build estrito do site.

## [2.17.0] - 2026-12-15

### Alterado

- **Mudança de contrato:** o conversor reduz a um só os espaços repetidos no meio do nome de coluna (`Valor  da Multa Aplicada` vira `Valor da Multa Aplicada`), além de tirar os das pontas, como já fazia. Mudam 6 datasets:
  - `multas`: `Valor  da Multa Aplicada` (dois espaços, nos arquivos de 2020 e 2021) passa a `Valor da Multa Aplicada`, a mesma coluna dos arquivos de 2016 a 2019; as colunas passam de 17 a 16.
  - `fiscalizacao-conteudo-local`: 39 colunas `Realizado  CL - <item>` (de `I.2.4 Equipamentos de Poço` a `Total na Etapa de Desenvolvimento`) passam a `Realizado CL - <item>`; `Compromisso CL -  Aquisição de Dados de Geologia e Geofísica`, `Compromisso CL -  Interpretação e Processamento`, `CL Realizado -  Aquisição de Dados de Geologia e Geofísica`, `CL Realizado -  Interpretação e Processamento` e `Data de Recolhimento  da Multa` passam ao nome com um espaço só. As duas grafias do total (`Realizado  CL - Total na Etapa de Desenvolvimento` e `Realizado CL -  Total na Etapa de Desenvolvimento`) viram a coluna `Realizado CL - Total na Etapa de Desenvolvimento`; as colunas passam de 172 a 171.
  - `rodadas`: `Conteúlo Local  - Exploração` passa a `Conteúlo Local - Exploração` e `Conteúdo Local Médio -  Desenvolvimento` a `Conteúdo Local Médio - Desenvolvimento`.
  - `movimentacao-derivados-logistica-abastecimento-nacional`, `movimentacao-derivados-logistica-vendas-congeneres` e `movimentacao-derivados-logistica-vendas-mercado`: `Qtd  Produto Líquido` passa a `Qtd Produto Líquido`.

  Quem cita essas colunas (consultas, `rename`, esquemas salvos) passa a citar o nome com um espaço só. Nenhum arquivo conhecido tem dois nomes que colidam depois da redução; se houvesse, o segundo ganharia o sufixo `_2` (a regra dos nomes repetidos). **Reconversão:** os 6 datasets declaram a revisão 2 do conversor (os 3 de `movimentacao-derivados-logistica-*` passam a declarar revisão; os outros 3 subiram da 1), e o `convert` sem `--force` regrava todos os arquivos deles, venham de um lake sem revisão ou da revisão 1, e nenhum outro dataset: os 8 datasets que só tinham espaço nas pontas ficam na revisão 1 e não são regravados.

### Documentação

- Esquemas e dicionários dos 6 datasets acima regerados de uma conversão das amostras com os nomes sem espaço repetido.

## [2.16.0] - 2026-12-15

### Adicionado

- `LakeConverter.build_units()` e `LakeConverter.build_unit_of(dataset_id)`, ganchos do `lake build` que o `quantilica-analytics` 0.21.0 lê: o build planeja **uma tarefa por grupo do catálogo** (63, como antes de `datasets()` listar os datasets finos), e `--datasets <id fino>` (`ppg-presal`, `royalties_uniao`, `movimentacao-derivados-trr-vendas-trr-atual`...) planeja a tarefa do grupo que o grava. As variantes e as rotas são gravadas pela tarefa do grupo, que também poda os órfãos dele (inclusive os de `royalties_*`, que `datasets()` não lista), e a variante deixa de ser convertida duas vezes. O piso do extra `analysis` sobe a `quantilica-analytics>=0.21.0`; com um analytics anterior o build planejaria uma tarefa por id de `datasets()` (134), cada variante refazendo o trabalho do grupo.
- Revisão do conversor por dataset (`REVISAO_DO_CONVERSOR`): o escritor grava a revisão em cada Parquet (`quantilica.converter_revision`) e o `convert` seguinte regrava, sem `--force`, o que foi gravado com revisão menor. Hoje só os 11 datasets da mudança de contrato abaixo declaram a revisão 1; os demais não mudam.

### Alterado

- **Mudança de contrato:** esta versão muda os ids dos datasets, as tarefas do build e os nomes de coluna de 11 datasets; reconverta o lake (o `convert` sem `--force` já regrava o que mudou nos nomes de coluna).
  - **Ids:** `LakeConverter.datasets()` passa a listar os 134 datasets finos que o conversor grava (um por pasta do lake), no lugar dos 63 grupos do catálogo. Sai da lista o grupo `royalties` (só grava pelas rotas, `royalties_uniao` etc.) e entram 72 ids que antes não constavam dela: as 6 rotas (`participacoes_especiais`, `preco_referencia_gn`, `preco_referencia_petroleo`, `royalties_estado`, `royalties_municipio`, `royalties_uniao`), as 8 tabelas `amostras-rochas-fluidos-*`, as 46 tabelas `movimentacao-derivados-*` e 12 variantes de layout (`ppg-historico`, `ppg-presal`, `vdpb-historico`, `producao-fdp-mar-historico`, `producao-fdp-terra-{anual,historico,semestral}`, `producao-poco-abertos-{anual,anual-presal,presal}`, `producao-terra-{anual,historico}`). O `pmqc-anual`, que o conversor nunca grava (o ZIP anual do `pmqc` vira os meses do dataset `pmqc`), segue só como id aceito pelo roteamento. Os grupos do catálogo ficam em `LakeConverter.groups()` (63), que `convert()` e `inventory()` percorrem.
  - **Tarefas do build:** uma por grupo (`build_units()`, 63), e não mais uma por id de `datasets()`; `--datasets <id fino>` planeja a tarefa do grupo dono do id.
  - **Nomes de coluna sem espaço nas pontas:** o conversor tira os espaços do início e do fim de todo nome de coluna (`" Ano"` vira `"Ano"`); os espaços repetidos no meio do nome ficam. Mudam 11 datasets: `fiscalizacao-conteudo-local` (33 colunas de percentual, como `Compromisso CL - Área 1 `, `CL Realizado - UEP Engenharia ` e `Realizado  CL - I.4 Apoio Logístico `; 174 colunas passam a 172), `multas` (`Vencimento `, ` Valor  da Multa Aplicada `, ` Valor Total Pago (*) (**)  `, `Valor Total Pago (*) (**) `, ` Valor da Multa `, ` Valor Total Pago `; 23 passam a 17), `pdi` (`EMPRESA PETROLÍFERA EXECUTORA `, ` VALOR CLAUSULA `), `processos-sancionadores` (` MULTA APLICADA   `, `MULTA APLICADA  `, ` RECURSO `; 11 passam a 9), `prorrogacoes-815` (`Etapa Prorrogada `; 8 passam a 7), `rodadas` (` Bonus Mínimo `, ` Bônus `, ` PEM (R$) `), `preco_referencia_petroleo` (`campo  `; 9 passam a 8) e a coluna ` Ano` das tabelas `movimentacao-derivados-aviacao-vendas-uf-atual`, `movimentacao-derivados-lubrificante-anexo-b`, `movimentacao-derivados-solvente-vendas-distribuidor-uf-atual` e `movimentacao-derivados-trr-vendas-distribuidor-uf-atual`. Quem cita as colunas com espaço (consultas, `rename`, esquemas salvos) passa a citar o nome sem espaço.
  - **Nomes que passam a coincidir:** a mesma coluna que a fonte escrevia com e sem espaço de uma safra a outra vira uma coluna só, sem fusão a fazer: cada Parquet leva o nome já cortado, e a leitura do dataset junta pelo nome (`multas`: `Vencimento`, `Valor Total Pago (*) (**)`, `Valor da Multa` e `Valor Total Pago` passam a ter todos os anos numa coluna, e `Valor  da Multa Aplicada` junta 2020 e 2021; `prorrogacoes-815`: `Etapa Prorrogada`; `processos-sancionadores`: `RECURSO` e `MULTA APLICADA`; `fiscalizacao-conteudo-local`: os dois `Total na Etapa de Desenvolvimento`; `preco_referencia_petroleo`: `campo`). Se os dois nomes aparecessem no mesmo arquivo, o segundo ganharia o sufixo `_2` (a regra dos nomes repetidos, que já existia); nenhum arquivo conhecido tem os dois. Nomes que diferem só por espaço repetido no meio seguem distintos (`Valor  da Multa Aplicada`, com dois espaços, em `multas`-2020 e 2021, e `Valor da Multa Aplicada`, em 2016-2019).
  - **Reconversão:** os 11 datasets declaram a revisão 1 do conversor, e o `convert` sem `--force` regrava todos os arquivos deles e nenhum outro dataset. A revisão do conversor exige `quantilica-analytics>=0.18.0`; o piso do extra `analysis` sobe para `>=0.21.0` por causa dos ganchos do build.
- `convert(datasets=[...])` aceita todo id declarado em `datasets()`, mesmo quando nenhum arquivo bruto o rende naquele momento; só o que o conversor não conhece é "dataset desconhecido".

### Documentação

- Uma página e um esquema de referência por dataset do lake (134), no lugar de uma página por grupo; as páginas dos datasets de um grupo compartilham os textos de origem, conteúdo e cuidados de uso. Os esquemas passam a sair do lake construído pelo conversor 2.14.0 (rodapés dos Parquet), e, depois da mudança de nomes de coluna acima, os 11 esquemas afetados saem de uma conversão com os nomes sem espaço nas pontas. O dicionário de cada página foi conferido contra esse esquema, o que atualizou as colunas que mudaram desde a 2.10.0 (colchetes que saem dos nomes, coluna `unidade` dos painéis, esquema fixo das depositárias, `pdi-prh` com cabeçalho e tipos numéricos, `ano_dado`, tipos de `tancagem`) e acrescentou as colunas dos arquivos de 2019 e 2023 de `ppg` e `producao-poco-abertos`.

## [2.15.2] - 2026-12-15

### Corrigido

- Piso do extra `analysis`: `polars>=1.32.0` (antes `>=1.0.0`). Antes da 1.30 o escritor do lake falha (`write_parquet(metadata=)` não existe) e, antes da 1.32, a leitura de CSV com vírgula decimal e separador vírgula é recusada; a suíte quebrava na resolução mínima.
- `pdi-unidades-pesquisa`: o servidor passou a entregar `dados-abertos-unidades-pesquisa-area-tema-subtema.xlsx` como CSV em texto (ISO-8859-1, separado por ponto e vírgula, 4.765 linhas), e a validação do download, que segue a extensão do nome salvo, o recusava como ZIP inválido; a coleta diária saía parcial (exit 3) e, sem outro arquivo novo, com falha (exit 1). A entrada agora salva o arquivo como `pdi-unidades-pesquisa@AAAAMMDD.csv` (a URL de origem não muda); o leitor e o conversor do lake leem o conteúdo como CSV, e o CSV tem preferência sobre as planilhas `.xlsx` que a pasta já guarda.

## [2.15.1] - 2026-12-09

### Alterado

- O conversor do lake deixa de criar datasets novos em silêncio. Os ids que ele pode gravar são os dos grupos declarados mais uma lista fixa de variantes (`VARIANTES_DECLARADAS`: rotas de `royalties`, layouts mais grossos que o do grupo como `-anual`, `-historico` e `-semestral`, o `-presal`, as tabelas de `amostras-rochas-fluidos` e de `movimentacao-derivados`, com os anexos de lubrificante de A a J). Um arquivo que levaria a qualquer outro id (um layout de partição fora da tabela, que antes virava `<grupo>-<chaves>`, ou um anexo de lubrificante fora de A a J) gera um erro claro do arquivo no `convert`, e o inventário o mantém esperado para a auditoria apontar a lacuna. Nada muda para os arquivos que já eram convertidos.

## [2.15.0] - 2026-12-06

### Adicionado

- O sidecar de cada arquivo passa a registrar `source_meta.modified_source = "coleta"`: o servidor da ANP não manda `Last-Modified` nem `ETag`, e assim a ausência de data deixa de parecer "não sabemos". Exige um `quantilica-cli` com `FetcherApp.default_modified_source`; com um mais antigo, o atributo é ignorado e nada muda.

## [2.14.0] - 2026-12-04

**Aviso de esquema: esta versão muda nomes de coluna e pede reconstrução do lake.** Os nomes mudam em `plataformas-operacao`, `producao-terra`, `producao-mar`, `producao-fdp-terra` e `producao-fdp-mar` (colchetes saem), em `amostras-rochas-fluidos-depositarias` (esquema novo) e nos painéis `ie`, `pb`, `pp`, `vdpb` e `ppg` (coluna `unidade`); o número de linhas cai em quase todos os grupos (linhas vazias saem) e os tipos mudam em `tancagem` e `pdi-prh`. Reconstrua o lake (`--force`).

### Alterado

- **Colchetes em volta do nome inteiro da coluna saem.** `[SIGLA DA INSTALAÇÃO]` passa a `SIGLA DA INSTALAÇÃO` (`plataformas-operacao`, `producao-terra`, `producao-mar`, `producao-fdp-terra`, `producao-fdp-mar`); colchete no meio do nome (`Vazão [m³]`) fica.
- **Depositárias (`amostras-rochas-fluidos-depositarias`) saem num esquema só.** Os 274 formulários tinham 12 conjuntos de colunas (`SERVIÇOS`, `SERVIÇO [Detalhes]`, número+nome+detalhes em três colunas; `VALOR (R$)`, `VALOR 2018 (R$)`, `Valor unitário (R$)`, `Valores unitários (R$)`, `VALOR (USD)`, `VALOR`, `z`, uma segunda ou terceira coluna de preço). Agora: `servico` (com o número à frente quando ele vem em coluna própria), `detalhes`, `unidade`, `valor`/`valor_2`/`valor_3` em `Float64`, `valor_texto`/`valor_2_texto`/`valor_3_texto` com a célula quando não é número (`25 % valor serviços`, `Não se aplica`) e `moeda`/`moeda_2`/`moeda_3` (`BRL`, `USD`, `EUR`, tirada do parêntese do rótulo ou do prefixo da célula; nula quando nada a diz). Em dólar o formato americano vale primeiro (`1,300` é 1300, não 1,3). Um leiaute com mais de três colunas de preço ou sem `UNIDADE` é erro do arquivo, não descarte silencioso.
- **Painéis (`ie`, `pb`, `pp`, `vdpb`, `ppg`) ganham a coluna `unidade`**, o parêntese final do título da tabela (`b`, `m³`, `10³ m³`, `US$ FOB`, `bep`...), em todas as tabelas.
- **`movimentacao-gn` de 2021 passa a ter `unidade`.** A safra de 2021 escreve o nome da variável sem parêntese (`Alocação`, `Pressão Média`) e a unidade saía nula nos 12 arquivos. Agora vem do mapa das safras seguintes (`alocacao` em `%`, as demais em `mil m³`, `pressao-media` em `kgf/cm²`); `alocacao` de 2021 fica entre 0 e 100, como nas outras safras, e o aviso da conversão diz quando o mapa foi usado.
- **`tancagem` tem tipos e cabeçalho iguais em todos os meses.** `Data` é data e `TancagemM3` é `Float64`; a safra 2026-09 (data `dd/mm/aaaa`, separador `;`) e a planilha de 2022-10 (linha em branco e colunas intercaladas no topo) leem como as demais. `date_columns` aceita uma lista de formatos tentados em ordem, e a hora zerada de uma data de planilha (`2022-10-03 00:00:00`) vale como a data.
- **`pdi-prh` tem cabeçalho e valores numéricos.** O cabeçalho (`Empresa` e os anos) ia para o dado porque os anos são números; agora há um override de especificação por arquivo (`FILE_SPECS`, por grupo e `base_id`), que não muda os outros arquivos do `pdi`. Os valores `R$ 1.700.649,95` viram `Float64`; `R$ -` é nulo e entra na contagem de sentinelas da qualidade.
- **`spec_for(group, base_id=None)`** aceita o `base_id` do arquivo para o override por arquivo.

### Corrigido

- **CSV que termina as linhas só com CR (Mac antigo) é lido linha a linha.** `prorrogacoes-708_2024-05` saía com 0 linhas e 342 colunas; agora, 85 linhas e 5 colunas (84 de dado e a nota de rodapé que todos os meses trazem). A normalização para LF só dispara quando o início do arquivo não tem LF sem CR e tem mais CR soltos que pares CRLF; um arquivo CRLF com um CR a mais no fim não muda, nem um com CR dentro de campo entre aspas (só o que está fora das aspas conta).
- **Linhas totalmente vazias não viram registros.** A fonte exporta linhas só de separadores e de espaços (processos sancionadores: 70,8% das linhas; `shpc-ca`, `amostras-rochas-fluidos`, `producao-poco-abertos`, `pdi` e outros). A leitura as descarta (célula nula ou só com espaços; fora do `wide_dates`) e o aviso da conversão traz a contagem (`N de M linhas totalmente vazias descartadas`). A linha só com um marcador de coluna tipada (`-`) fica: é sentinela contada, não linha vazia.
- **Linha inteira entre aspas lida como um campo só é separada em colunas.** A fonte grava às vezes o registro todo entre aspas (aspas internas dobradas); o leitor aceitava a linha curta, completava as demais colunas com nulos e deixava o registro inteiro na primeira. Isso atingia 36 arquivos e 562.261 linhas, sem erro nem aviso: `producao-fdp-terra` (303.337 de 465.355 linhas), `producao-terra` (175.078), `producao-mar` e `producao-fdp-mar` (41.675 cada), `tancagem` (290, em 6 meses), `blocos-contrato` (122), `pads-concluidos` (47), `declaracoes-comercialidade` (25), `pads-andamento` (7) e `prorrogacoes-815` (5). Agora o reparo sem perda de `anp_fetcher.ragged` as separa em colunas; as demais linhas não mudam. Com menos de cinco linhas bem formadas a linha inteira entre aspas ainda é separada (só reunir campos a mais exige o perfil das colunas); se a linha não puder ser separada (largura interna diferente da do cabeçalho, registro em mais de uma linha física), a leitura avisa quantas linhas seguem inteiras na primeira coluna, em vez de entregar o quadro em silêncio.
- **`rename` da especificação vale também para o CSV**, não só para a planilha com preâmbulo.

## [2.13.0] - 2026-12-04

Esta versão muda o layout do lake e pede reconstrução completa.

### Corrigido

- **Coluna de dados com o nome da partição fica a cargo do quantilica-analytics.** O conversor descartava toda coluna com o nome de uma chave de partição (`Ano` sob `ano=`), mesmo quando os valores diferiam da partição. Agora o escritor do quantilica-analytics 0.17.0 decide: renomeia para `ano_dado` a coluna que só difere no caso e descarta a de mesmo nome quando repete a partição. Requer `quantilica-analytics>=0.17.0`.
- **O semestre gravado como `-01`/`-02` já não vira mês nem duplica o lake.** Até novembro de 2026 o storage escrevia o semestre como `<base>_<ano>-01`/`-02`, igual a um mês, e esses arquivos ficaram no bruto ao lado dos `-S1`/`-S2` de hoje, com o mesmo conteúdo. O conversor os lia como `ano=/mes=`: `shpc-ca`, `shpc-glp`, `producao-terra` e `producao-fdp-terra` saíam com dois layouts no mesmo dataset (`ano=/mes=` e `ano=/semestre=`) e cada semestre duas vezes. Agora o catálogo diz o que o `-NN` numera (semestre numa série semestral; mês numa mensal; nas séries que têm os dois, vale o ano) e o semestre legado e o de hoje são o mesmo conteúdo: fica a versão mais recente e, no empate, o nome de hoje; o outro volta do inventário como `superado`.
- **Um dataset nunca mistura layouts.** `producao-fdp-terra` publica trimestres (2016 em diante, `ano=/mes=`), semestres (1989 a 2015) e anos. O dataset do grupo fica com o layout mais fino (`ano=/mes=`) e os semestres vão para `producao-fdp-terra-semestral`, ao lado do `-anual` que já existia. Antes só a profundidade das partições separava os datasets, e `ano=/mes=` e `ano=/semestre=` têm a mesma.
- **Faixa de anos não é um ano.** Os arquivos que cobrem vários anos (`producao-fdp-terra_1974` é o 1970-1974; `producao-fdp-mar_1979`, o 1941-1979) levam no nome só o último ano e saíam como `ano=<último ano>`, com a coluna `Ano` descartada: em `producao-fdp-terra` 178.923 das 267.587 linhas de faixa (67%) ficavam com `ano` errado. O catálogo diz quais ids são faixa (`-AAAA-AAAA`); esses arquivos vão sem partição para o dataset `-historico` do grupo (`producao-fdp-terra-historico`, `producao-fdp-mar-historico`), com a coluna `Ano` preservada, como `producao-terra-historico`. Vale para qualquer grupo, sem lista de arquivos.
- **O Parquet leva a chave canônica do período.** `shpc-glp_2004-01.csv` grava `shpc-glp_2004-S1.parquet`, igual ao arquivo de nome de hoje. Antes, o vencedor de uma rodada e o da seguinte (nome legado e atual, ou versão mais nova sob o outro nome) gravavam arquivos de nomes diferentes na mesma partição e as linhas dobravam, sem a auditoria perceber. Agora o novo vencedor sobrescreve o antigo.
- **O dataset que leva o nome do grupo vem do catálogo, não dos arquivos que o bruto tem.** Um bruto parcial (só `producao-fdp-terra_2004-S1` e `_1988`, por exemplo) não manda mais os semestres para o dataset do grupo e depois para `-semestral` quando chegam os trimestres.
- **A conversão do grupo remove os Parquets órfãos de um roteamento anterior** (o semestre legado em `mes=`, a faixa de anos em `ano=`): os que o rodapé (`quantilica.file_key`) atribui a um arquivo bruto do grupo e que o roteamento de hoje não produz. Só nos datasets do grupo, só em conversão completa e sem erro (nunca com `--dataset` parcial), e cada remoção sai no log e nos avisos. A limpeza reconhece o que o escritor grava além de `<chave>.parquet` (`<chave>__<aba>.parquet` e as partes `<chave>-NNN.parquet`), roda sob o lock do dataset, trata como órfão também o Parquet de um nome legado que já saiu do bruto, e um arquivo que não dá para apagar (preso por outro processo) vira aviso, sem derrubar a conversão. Um bruto que só tem o nome legado não sobrescreve o Parquet que já veio de uma versão mais nova do nome de hoje. Mesmo assim, **esta versão pede reconstruir o lake inteiro** (`--force`/reconstrução): é o caminho que não depende de adivinhar o que sobrou.
- **Datasets por cadência aceitam `--dataset`.** `producao-fdp-terra-semestral`, `-anual`, `-historico` e `-trimestral` selecionam o grupo e gravam só aquele dataset. A revisão de roteamento sobe para 2, e os ZIPs gravados antes são reabertos.
- **`convert_group` (Parquet plano, fora do lake) também deixa de converter o semestre legado e o atual como dois arquivos**, e só converte a versão mais recente de cada conteúdo. Não há partições nesse caminho, então a regra da faixa de anos não se aplica.
- **Período que não existe no nome (mês 13, semestre 3) é erro do arquivo**, não uma partição com valor sem sentido. O inventário segue esperando o Parquet, e a auditoria aponta a lacuna.

## [2.12.1] - 2026-12-03

### Corrigido

- **Linhas com campos a mais ou inteiras entre aspas são lidas sem perda.** Dois defeitos de exportação (visto em `prorrogacoes-815`) faziam o leitor estrito recusar o arquivo e a releitura tolerante cortar conteúdo, o que acima de 1% das linhas virava erro do arquivo: texto com vírgula (ou o separador do arquivo) sem aspas, que ganha uma coluna a mais, e o registro inteiro entre aspas, que cai todo na primeira coluna. O novo módulo `anp_fetcher.ragged` refaz essas linhas antes da releitura tolerante: reúne os campos a mais, com o separador original, numa só coluna, separa a linha entre aspas nas colunas e apara campos vazios no fim. O conteúdo nunca muda (juntar as células com o separador devolve a linha de origem). A coluna que recebe o texto vem do perfil das linhas bem formadas do mesmo arquivo (vazio, número, data ou texto): só vale a posição em que todos os valores cabem nas colunas onde cairiam e que aceita texto, o que afasta o excesso de colunas numéricas e de data. Sobrando mais de uma posição, vale a mais à esquerda, e a linha é contada como ambígua; acima de 10% das linhas ambíguas, ou com menos de 5 linhas de perfil, o arquivo não é refeito. O reparo só roda no recuo (depois de a leitura estrita falhar), registra em WARNING quantas linhas refez, de que tipo e quais, e só vale se a leitura estrita do resultado passar; do contrário segue a releitura tolerante de sempre, com a contagem e o limite de 1% do que corta.

### Alterado

- Piso do extra `quantilica-core[docs]` sobe de 0.19.0 para 0.22.0, o mesmo da dependência base.

## [2.12.0] - 2026-11-28

### Corrigido

- **Releitura tolerante do CSV conta o que corta.** O recuo que relê o CSV com `truncate_ragged_lines` (e sem tratar aspas) cortava as linhas com campos a mais sem dizer quantas. Agora conta, num segundo passo só nesse recuo, as linhas que perderam conteúdo (campo a mais não vazio; separador sobrando no fim da linha não conta) e as registra em WARNING com o arquivo. Acima de 1% (`MAX_DROPPED_FRACTION`) vira `DroppedRowsError`, erro do arquivo (no lake, erro do `ConvertResult`, com o cabeçalho lido na mensagem). Um arquivo cujo cabeçalho tem coluna a menos que os dados agora falha por aqui, antes da conferência de colunas ausentes.
- **Royalties, preços de referência e SHPC semestral não congelam mais em 2025.** O catálogo passa a gerar os anos (royalties, preço de referência do gás e do petróleo) até o ano corrente e os semestres (`shpc-ca`, `shpc-glp`) até o semestre corrente. Só o período corrente leva `pending_publication`. Nos anuais são o ano corrente e, até o fim de março (`_PG_PREVIOUS_YEAR_CUTOFF_MONTH`), o ano anterior, porque o arquivo do ano Y só sai depois do fim do ano. Nos semestrais são o semestre corrente e o anterior. O que a ANP já publicou é coletado sem mudar o código e o que ainda não existe vira "ainda não publicado" (404 tolerado pelo host, sem erro). Passado o corte, o período encerrado volta a ser confirmado e deixa de ficar pendente para sempre. O que isso muda na prática: no `sync` direto o 404 de um arquivo confirmado é erro do arquivo (saída 3, ou 1 se nada baixou). No modo de plano (`check` e depois `sync --from-plan`) o 404 vira `skip-unavailable`/`remote-404` e o `sync --from-plan` só baixa itens `download`, então **não há erro nem saída diferente de 0 por um arquivo isolado**. O alerta de grupo morto, que só dispara com o grupo inteiro em 404, é a única proteção contra uma URL que mudou.
- **O aviso de grupo morto ignora as entradas pendentes.** Entradas `pending_publication` (e o motivo `pending-publication` do plano) saem da conta de `alerts`: o 404 esperado delas não dispara o alerta e também não o esconde quando todas as demais entradas do grupo somem.

### Alterado

- Requer `quantilica-cli>=0.30.0` (marca `pending_publication`). Com host anterior a marca é ignorada e o 404 dessas entradas volta a ser erro.

## [2.11.2] - 2026-11-19

### Alterado

- **Build do lake sem mudança não lê o bruto.** O sha256 do bruto vem do sidecar `.manifest.json` (`quantilica.analytics.lake.sha256_file`) em vez de uma leitura completa do arquivo, e o roteamento não abre mais um ZIP que o lake já tem inteiro e em dia (nem `is_zipfile`, nem o índice de membros, nem os 64 bytes de checagem de JSON): o rodapé do Parquet prova que ele é um ZIP de membro único. ZIP com vários membros (e o ZIP anual do PMQC) ainda tem o índice aberto para rotear, mas nenhum membro é extraído nem lido quando está em dia.
- **Revisão de roteamento no rodapé.** O Parquet passa a gravar `quantilica.converter` como `anp-fetcher <versão> roteamento=<revisão>`, e o ZIP que o lake tem inteiro só deixa de ser aberto para rotear se a revisão gravada é **igual** à do conversor (antes, bastava a versão do pacote ser `>= 2.10.0`, o que daria por boa uma regra de roteamento futura). Rodapés de `2.7.0` a `2.11.x`, sem revisão, valem como revisão 1 (o roteamento é idêntico desde a `2.7.0`, a primeira versão que separa os membros do ZIP, conferido por comparação do código e do resultado de `route_group` em ZIPs de todos os grupos de roteamento); qualquer outra versão sem revisão não vale e o ZIP é aberto.
- Piso do `quantilica-analytics` em 0.14.0 (sha256 pelo sidecar).

### Corrigido

- `convert(force=True)` não reroteia mais com o registro do lake: o ZIP que o lake tem inteiro e em dia era dado por roteado sem ser aberto, e um ZIP de vários membros gravado inteiro por versão anterior não era separado em um Parquet por membro. Com `force` todo ZIP é aberto.
- Erro de E/S ao calcular o sha256 do ZIP durante o roteamento não derruba mais o `convert`: o ZIP é roteado abrindo-o e o erro vai para o item.
- CI e infraestrutura alinhados ao template (fetcher-template v0.2.1).

## [2.11.1] - 2026-11-16
### Corrigido
- `multas-2021`: o servidor entrega `multas-2021-junho22.xlsx` como CSV em texto (BOM e título "ANP - Agência..."), e a validação do download, que segue a extensão do nome salvo, o recusava como ZIP inválido; a coleta diária saía parcial (exit 3). A entrada agora salva o arquivo como `multas-2021@AAAAMMDD.csv` (a URL de origem não muda); o leitor e o conversor do lake já liam o conteúdo como CSV. Declarar só o formato esperado não bastava: a checagem por extensão roda antes dele.

## [2.11.0] - 2026-11-16
### Adicionado
- Documentação dos dados em `docs/`, conforme a norma de documentação dos dados: página da fonte e, para cada um dos 63 datasets (grupos do catálogo), página e esquema de referência com o dicionário de todas as variáveis. Os esquemas vêm de conversão local de amostras, com a união dos datasets finos do lake de cada grupo. O teste `tests/test_docs.py` a verifica; `quantilica-core[docs]` entra no grupo `dev`.
- `anp-fetcher discover` e `anp_fetcher.discover`: leem a página "Série histórica de preços de combustíveis", extraem os links `shpc/dsan/{ano}/` e classificam cada um por (ano, mês, produto) com uma regra tolerante (mês no início do nome, `glp`, `diesel-gnv` ou `gasolina-etanol` no fim, extensão opcional, qualquer coisa no meio). O comando lista os meses publicados que o catálogo não tem, os links de `shpc/dsan` que a regra não reconhece (nome fora da regra, `AAAA-MM` que não bate com a pasta e o mês) e avisa quando o mês anterior ao corrente ainda não está na página depois do dia 15 (atraso da ANP); aceita `--json` e `--fail-on-change` (mês novo, atraso e link não reconhecido contam como mudança). Em duplicata do mês vale o csv, depois xlsx e zip, e os outros ficam em `fallback_urls`; extensão que não é de dados é descartada.
- Testes com um recorte salvo da página (2025 e 2026), sem rede: os nomes de abril a setembro de 2026 geram as mesmas 18 URLs que o catálogo trazia à mão, e um mês novo com nome inventado entra sem mudar código.
- Valores inválidos não derrubam mais o arquivo inteiro, e nada vira nulo sem registro. Nas colunas numéricas e de data (`numeric_columns`, `date_columns`), a especificação do grupo ganha:
  - `null_values` (padrão: vazio, `-`, `--`, `N/D`, `ND`, `...`, `*`, mais `NA`, `n.a.`, `n.d.`, `não disp` e `-9999`, que o leitor comum de CSV já anulava sem registro): viram nulo e são contados, por valor e por coluna; o campo vazio vale sempre;
  - `max_invalid_frac` (padrão 0): fração dos valores não nulos de uma coluna (depois das sentinelas) que pode virar nulo por não converter. Dentro dela o arquivo converte e os valores são contados, com até cinco exemplos; acima, continua o `ValueError` com a coluna, a quantidade e os exemplos (agora também com a fração e a tolerância).
- Registro do que virou nulo: `anp.quality` no rodapé do Parquet (JSON com `rows`, `null_sentinels` e `invalid_to_null`), `quantilica.cast_nulls` (a mesma chave do core, só com os inválidos), aviso no log e em `ConvertResult.warnings`. Arquivo sem nada convertido não ganha chave nenhuma; célula vazia é contada mas não avisa. Os Parquets já convertidos só ganham o registro quando reconvertidos (`--force`).
- `anp_fetcher.reader`: `QualityReport`, `ColumnQuality` e `DEFAULT_NULL_VALUES`; `normalize_dtypes(df, spec, report=None)` preenche o relatório (sem `report`, o retorno e o erro seguem como antes).

### Alterado
- Em grupos com colunas numéricas ou de data, a leitura do CSV só anula o campo vazio; `-`, `N/D`, `NA` e os demais marcadores do leitor comum chegam como texto à conversão, que conta os declarados em `null_values` e trata os outros como valor inválido (tolerância ou erro), em vez de anulá-los sem registro. Nas colunas de texto nada muda: continuam virando nulo, e para a estrutura do arquivo (cabeçalho, coluna sem nome) valem como célula vazia.
- `ie-abertos` e `pb-abertos` não tratam mais `-9999` como ausência: nas colunas com sinal (`IMPORTADO / EXPORTADO`, `DISPÊNDIO / RECEITA`) é número.
- `shpc-diesel-gnv`, `shpc-gasolina-etanol` e `shpc-glp-mensal`: de 2026 em diante o `sync` e o `check` usam os links da página (uma consulta por execução; o `list` não consulta); meses que a página traz e o catálogo não tem entram sozinhos. Se a página falhar (nova tentativa só depois de 5 minutos), não trouxer nada de 2026 em diante ou não listar um arquivo, o log avisa e valem as URLs presumidas pelo padrão (`MM-dados-abertos-precos-{produto}.csv`), com `.xlsx` e os nomes irregulares já conhecidos de 2026 como `fallback_urls`. 2023 a 2025 continuam no catálogo estático.
- Os nomes irregulares de 2026 (abril sem extensão, `AAAA-MM` repetido em junho, agosto e setembro, outubro curto, o erro de digitação de fevereiro em gasolina e etanol) deixam de ser a URL principal do catálogo: ficam só como reserva (`fallback_urls`) e como gabarito do teste da regra.

### Corrigido
- Outubro de 2026 (`10-glp.csv`, `10-diesel-gnv.csv`, `10-gasolina-etanol.csv`) dava 404 com a URL presumida; a descoberta lê o nome real.
- CI: o pyproject declara o PyPI antes do índice Quantilica (`[[tool.uv.index]]`), e o workflow perde `--index` e `--index-strategy`. Com a estratégia padrão `first-index`, o `uv sync` só consulta o índice para o que não está no PyPI (`quantilica-analytics`) e deixa de receber o 503 intermitente que o GitHub Pages devolve a caminhos inexistentes.

## [2.10.0] - 2026-11-14

### Corrigido
- `convert_one` (`wrangling`) não deixa mais a pasta `quantilica_extract_*` no temp do sistema quando o ZIP tem subpasta: removia só a pasta do arquivo extraído, não a raiz da extração. A extração passa a ficar sob um gerenciador de contexto (`extracted_data`, novo em `anp_fetcher.reader`), que remove a raiz inteira em sucesso, em erro e em interrupção. Nenhum caminho do fetcher chama mais `decompress_archive` sem `output_dir` (que o core 0.22.0 passa a avisar com `DeprecationWarning`).

### Alterado
- Depende de `quantilica-core>=0.22.0` (era `>=0.19.0`), que traz `extracted_archive`.

### Adicionado
- `anp_fetcher.reader.extracted_data(path)`: gerenciador de contexto que descompacta um ZIP/7z e sempre remove a raiz da extração; falhas sobem como `RuntimeError`, como em `decompress`.
- Testes: ZIP com subpasta sem resíduo de `quantilica_extract_*` no `TMPDIR` (`convert_one`, `read_file` e `lake build`) e sem `DeprecationWarning` do core.
- Testes: identidade do registro conferida.

## [2.9.0] - 2026-11-14

### Alterado
- `movimentacao-gn` passa de tabela larga (13 colunas de identificação e uma coluna por dia: de 28 a 31, e 66 esquemas diferentes em 66 arquivos) para tabela longa com um esquema só em todas as partições (os `file_key` e os caminhos não mudam, então o `--force` substitui os Parquets no lugar, sem poda). Colunas, na ordem:
  - as 12 de identificação (`Código da Instalação de Transporte`, `Nome da Instalação de Transporte`, `Nome da Instalação de Gasoduto`, `Código da Instalação de Gasoduto`, `Tipo da instalação de Gasoduto`, `Nome do Município da Instalação de Gasoduto`, `Nome da UF da Instalação de Gasoduto`, `Nome do Operador da instalação de Gasoduto`, `Código do Operador da Instalação de Gasoduto`, `Nome do Carregador que usa a Instalação de Gasoduto`, `Código do Carregador que usa a Instalação de Gasoduto`, `Nome do Contrato da Instalação de Gasoduto`), todas texto, com o nome da safra mais recente. Entre as safras a fonte mudou só a grafia: `Tipo da Instalação do Gasoduto`/`Tipo da instalação de Gasoduto`, `Nome do Contrato da Instalação do Gasoduto`/`... de Gasoduto`, `Nome do Operador da Instalação de Gasoduto`/`Nome do Operador da instalação de Gasoduto` (só a caixa) e `Nome da variável`/`Nome da Variável`. O casamento ignora acento, caixa e `do`/`de`;
  - `variavel`, `unidade` e `variavel_fonte` (texto): `variavel_fonte` é o `Nome da Variável` como vem; `unidade` é o parêntese final (`mil m³`, `kgf/cm²`, `%`; nula quando a fonte não traz, como em todo o 2021); `variavel` é o resto em kebab-case ASCII, sem a nota de rodapé colada numa palavra minúscula (`Contado5`; `CO2` fica), então `Desequilibrio`/`Desequilíbrio`, `Gás Não Contado5`/`Gás não contado` e `Petrobras(%)`/`Petrobras (%)` são cada um uma variável só (`desequilibrio-diario`, `gas-nao-contado`, `alocacao-petrobras`). Variável sem unidade em 2021 e com unidade depois fica com `variavel` igual e `unidade` nula nos meses sem ela;
  - `data` (`Date`) e `valor` (`Float64`): uma linha por linha da fonte e por dia do mês. O valor aceita vírgula decimal, sinal separado do número (`- 153,85`), espaços, milhar com vírgula (`13.927,30`), ponto decimal sem vírgula (`209.97`, `0.123`), dois ou mais pontos sem vírgula como milhar (`1.234.567`) e notação científica (`5,78439E-13`). É erro do item, com mensagem clara: `1.234` (um ponto e três casas, sem vírgula: milhar ou decimal?), `1,234.56`, `inf`/`nan` e qualquer texto. Célula vazia e `-` (1.444 células nos arquivos atuais) viram `valor` nulo e a linha fica, porque o fetcher espelha a fonte; o texto original dessas células não é guardado. `#N/D` e `#N/A` do Excel também são lidos como nulo, por defesa: não há nenhum nos arquivos que o lake lê hoje (só nas revisões antigas, superadas, de 2025-01 a 2025-09).
- O cabeçalho precisa fechar com o mês do arquivo, senão o item falha, em vez de gerar um esquema à parte: coluna de identificação desconhecida (`Nome do Operador da Instalacao`) ou ausente, data de outro mês, repetida ou fora de ordem, e coluna sem nome em posição que não dá para resolver (antes da 1ª data, ou duas seguidas para um só dia que falta) levantam `ValueError` com a lista do que não casou.
- Coluna sem nome entre as de dia:
  - o trecho de colunas sem nome ganha datas só quando cobre exatamente o buraco até a próxima data do cabeçalho (ou até o fim do mês, quando vem depois da última). É a defesa para a revisão antiga de `2025-03`, em que o cabeçalho de `02/03/2025` vinha em branco (a coluna ficava como `coluna_15`) e o dado era desse dia; o build lê hoje a revisão `@20261111`, de cabeçalho correto. Uma coluna de dia com cabeçalho em branco e toda vazia continua na tabela, com `valor` nulo;
  - a coluna sem nome **depois do último dia do mês** é **descartada**: em `2026-04` e `2026-06` há uma 31ª coluna sem cabeçalho num mês de 30 dias, com valores idênticos nos dois arquivos (resíduo de planilha), e o esquema longo só tem linhas com `data`. O descarte vai para `ConvertResult.warnings` (e para o log) quando a coluna tem valores; a coluna vazia que sobra no fim do cabeçalho some em silêncio.
- A leitura de CSV decide UTF-8 ou latin-1 olhando os bytes, em vez de tentar UTF-8 e cair no latin-1 pela exceção do leitor: essa exceção deixava um ciclo de referências que prendia as tabelas lidas até o coletor de lixo passar, e a conversão do `movimentacao-gn` chegava a 5 GB de memória. Vale para todos os datasets em CSV latin-1 (no `movimentacao-gn` o pico dos 66 meses caiu de 5,1 GB para 0,65 GB).
- O dataset `movimentacao-gn` precisa de `quantilica lake build --force --datasets movimentacao-gn`.

## [2.8.0] - 2026-11-14

### Corrigido
- Cabeçalhos mal lidos que restavam no lake (1º Parquet de cada dataset: `ie` 28, `pp` 28, `pb` 23, `vdpb` 2, `vdpb-historico` 29 colunas `__UNNAMED__N`; `ppg-historico` com `column_N`):
  - Painéis estatísticos (`ie`, `pp`, `pb`, `vdpb-historico` e `ppg-historico`, que é a mesma planilha no `ppg`): cada planilha é uma única aba com várias tabelas uma sobre a outra (título, filtros, faixa de `xxxx`, cabeçalho com `ANO` mesclado sobre os anos, 12 meses, `Total do Ano`, notas e `Voltar ao índice`); o leitor tomava a 1ª linha (o nome da agência) como cabeçalho e deixava títulos, faixas e notas como linhas de dado. Agora cada tabela é achada pela linha `Mês` e entra só com as suas linhas de dado (meses e `Total do Ano`), com nomes legíveis (`Mês`, `ANO 2000`, ..., `VARIAÇÃO DO ACUMULADO NO ANO (%)`); título, filtros, faixa, notas e rodapé ficam fora. As tabelas começam em anos diferentes (`ANO 2012`) e as colunas se juntam pelo nome, não pela posição. Colunas novas à frente do dado: `planilha` (o arquivo de origem sem a data: `ie-b`, `ie-m3`...), `tabela` (o título da tabela sem marcas de nota nem o período `- 2000-2026`, que mudam a cada edição) e `tabela_fonte` (o título como vem); sem elas, as linhas `Janeiro` de 19 tabelas não se distinguiam. Os valores numéricos saem como `Float64` (antes, texto misturado com número), lidos com o tipo da planilha e não como texto arredondado a 9 casas (`-37.605363514` por `-37.605363514406264`); `-`, `...`, `n/d` e equivalentes são nulos, então a variação do `vdpb-historico` também é numérica. A tabela acaba na primeira linha que não é mês, `Total do Ano` ou `Média do Ano` (aceita a grafia errada da fonte, `Feveiro`; sem rótulo reconhecido, a linha só vale se as demais células forem número ou `-`/`n/d`, então filtros como `REFINARIA | (Tudo)` e notas ficam de fora; mês com todos os anos em branco não corta a tabela), e o cabeçalho pode ter `Mês` e um ano só. As nove tabelas em US$ do `ie` (dispêndio e receita) são idênticas em `ie-b` e `ie-m3`: aparecem nas duas planilhas, e `planilha` é o que as distingue (filtrar por uma delas evita contar em dobro). O título da 1ª tabela é a linha que repete uma entrada do `Índice:` (antes, `GÁS NATURAL TOTAL (mil m3)`, um filtro, no `producao-gas-natural-m3`). A marca de nota (`¹`) e os anos da variação (`NO ANO 2026 / 2025`) saem do nome da coluna, para o esquema não mudar a cada edição.
  - `vdpb` (vendas municipais por produto e ano): título, unidade e ano acima do cabeçalho (`CÓDIGO IBGE`/`IBGE` em duas linhas mescladas) deixam de ser nome de coluna e de dado. As colunas passam a ser `CÓDIGO IBGE`, `Município` e `Vendas` (a fonte alterna `Município`/`Municípios` e `Vendas`/`Total`/`TOTAL GERAL`; os nomes são canônicos), mais `produto` (o slug do nome do arquivo: `asfalto`, `etanol-hidratado`, `gasolina-aviacao`, `gasolina-c`; estável, ao contrário do título, que trocou `ALCOOL` por `ETANOL` HIDRATADO entre edições), `produto_fonte` (o produto do título da planilha, como vem) e `unidade` (`LITRO` ou `QUILO`, sem o rótulo `UNIDADE DE MEDIDA:`). Dado que não consta do preâmbulo fica nulo, com aviso. O estado que abre a lista (uma linha só com o nome) segue como dado e linhas totalmente vazias saem.
  - `movimentacao-derivados-liquidos-vendas-historico`: o membro `Liquidos_Vendas_Historico_2007_a_2017.csv` vinha sem a linha de cabeçalho em algumas edições do ZIP (a 1ª linha de dados virava nome de coluna: `2007`, `1`, `810101001`...). Num ZIP com vários CSV do mesmo dataset, o membro sem cabeçalho (1ª linha com números e datas) ganha os nomes de um irmão com cabeçalho (`..._2018_a_2023`); quando o irmão tem colunas a mais (`Descrição do Produto`), vale o alinhamento que casa na posição o tipo e os valores de cada coluna, e largura que não fecha ou alinhamento ambíguo é erro claro do item. Os dois membros ficam com o mesmo esquema, exceto a coluna extra do irmão. Com a mesma largura o irmão também é conferido: se o tipo de alguma coluna (número ou texto) não bate na posição, ou se a troca de duas colunas vizinhas casa melhor com os valores (`Região Origem`/`UF Origem` invertidas no irmão), é erro claro (`a ordem das colunas não bate`).
- Os datasets afetados precisam de `quantilica lake build --force`.

## [2.7.0] - 2026-11-14

### Corrigido
- O lake lia só o primeiro membro de cada ZIP (`producao-poco-da_2005.zip`: só o mar, 10.500 de 120.718 linhas). Agora todo ZIP com mais de um membro de dados (csv/xls/xlsx) rende um Parquet por membro, com `file_key` `<zip>__<membro>` (o padrão do PMQC e do transparencia-sp; colisão de nome ganha `_2`, `_3` antes da extensão). ZIP de um membro só não muda. O JSON gêmeo do CSV (PMQC) e o ruído (`Thumbs.db`, PDF, `__MACOSX/`) ficam de fora.
  - `ppg` e `producao-poco-abertos`: o membro leva a coluna `ambiente` (`mar`, `terra` ou `presal`; o nome do arquivo era a única fonte). O `presal` é um recorte do `mar` (as mesmas linhas já estão no `mar`): vai para o dataset próprio `<dataset>-presal` (`ppg-presal`, `producao-poco-abertos-presal`, `producao-poco-abertos-anual-presal`), então `ppg` e `producao-poco-abertos*` ficam só com mar e terra e somá-los não duplica o pré-sal. Nos ZIPs de 2010 a 2015, que trazem o ano inteiro e o mesmo ano em meses, vale só o anual consolidado (os meses repetem linhas e, em 2010, têm colunas deslocadas).
  - `movimentacao-derivados`: cada tabela do ZIP vai para o dataset `movimentacao-derivados-<tabela>`, pelo mapa explícito `_MDPG_TABLES` (ZIP + nome do membro, sem acento, caixa nem ano: os históricos `..._2007_a_2017` e `..._2018_a_2023` são `liquidos-vendas-historico`). O índice dos anexos de lubrificante fica fora; membro que o mapa não conhece é erro do item, não dataset novo. `mdpg-fornecedores` (um membro) segue no dataset do grupo.
  - `amostras-rochas-fluidos`: cada tabela do `arf-consolidacao-AAAA` vai para `amostras-rochas-fluidos-<tabela>` (calha, celulas, fluidos, laminas, laterais, plugues, testemunhos) e as depositárias para `amostras-rochas-fluidos-depositarias` (com a coluna `membro`: o arquivo é a empresa); todos particionados por `ano=`, tirado do nome do ZIP.
  - Cabeçalho real em `ppg`, `producao-poco-abertos` e `amostras-rochas-fluidos`: o título e a data acima (`ANP - Agência...`, `Data: 15/03/2019`) não viram mais nome de coluna (`__UNNAMED__N`); o cabeçalho de dois ou três níveis (célula mesclada) vira um nome só (`Nome Poço ANP`, `Gás Natural (Mm³/dia) Associado`), igual em CSV e XLSX; as linhas de sub-cabeçalho e as que repetem o cabeçalho no meio dos dados saem. Nas depositárias o cabeçalho é a linha que começa por "Serviço". O `ppg` tinha 28 esquemas de colunas distintos; passa a ter um por layout da fonte.
  - `pmqc-json_2024-02.zip` (JSON com extensão `.zip`) deixa de ser lido como ZIP e de tomar o lugar de fevereiro de 2024, que vem em CSV do ZIP anual.
  - Upgrade: quando todos os itens de um ZIP foram convertidos ou estavam em dia, saem dos datasets que o roteamento do grupo usa os Parquets desse ZIP que a conversão não produziu mais (rodapé `quantilica.file_key` igual a `<zip>` ou `<zip>__*`): o layout antigo, o membro que sumiu ou mudou de nome numa edição nova do ZIP e os membros de um ZIP que passou a ter um só. O dataset que ficar sem dados sai junto. Sem isso o `--force` duplicaria as linhas. Outro grupo cujo id comece pelo mesmo prefixo (`pp` e `pp-abertos`) não é tocado.
  - Membro que nenhuma tabela declarada cobre (a edição antiga que ficou no ZIP `mdpg-logistica`) é ignorado com aviso (`ConvertResult.warnings` e log), não é erro, e não impede a conversão dos demais nem a limpeza. Em `mdpg-logistica` os padrões são ancorados na edição atual (`LOGISTICA 01`, `02`, `03`).
  - Um membro em dia (mesmo `sha256` do ZIP) é pulado sem extrair nem ler, e o ZIP é hasheado uma vez por conversão, não uma por membro.
  - A extração de ZIP/7z deixava a pasta temporária (`quantilica_extract_*`) para trás a cada arquivo; agora tudo vai para o scratch do lake e some ao fim de cada item.
- `convert(datasets=[...])` com o id de uma tabela que nenhum arquivo rende devolve `dataset desconhecido`; os ids derivados (`ppg-presal`, `amostras-rochas-fluidos-calha`) selecionam o grupo.
- Os datasets já convertidos precisam de `quantilica lake build --force`.

## [2.6.2] - 2026-11-14

### Corrigido
- Nomes de coluna válidos na conversão de CSV: UTF-16 (com ou sem BOM), cp850 e mac_roman são detectados (pela contagem de letras acentuadas, com margem mínima; o apóstrofo 0x92 do cp1252 não vira cp850) e regravados em UTF-8 num temporário do scratch do lake; o separador sai da consistência do número de campos nas primeiras linhas; preâmbulo (título ou linha de grupos mesclados antes do cabeçalho) é pulado só quando toda linha até o cabeçalho é esparsa e a candidata não tem números; nomes vazios viram `coluna_<posição>` (ou a coluna sai, se toda nula), quebras de linha e caracteres de controle viram espaço, nomes acima de 128 caracteres são cortados e repetidos ganham `_2`. Espaços nas pontas e `__UNNAMED__N` não mudam. No lake de 13/11/2026 isso afetava `comercializacao-gn` (UTF-16), `multas` (cp850), `prorrogacoes-708` (mac_roman), `acervo-dados-tecnicos`, `amostras-rochas-fluidos`, `producao-poco-abertos`, `distribuidores` e outros; os datasets já convertidos precisam de `quantilica lake build --force`.

### Alterado
- `FetcherInfo.licenca` passa a declarar a licença da fonte: Sem licença declarada; dados públicos pela Lei 12.527/2011 (LAI) e Decreto 8.777/2016.

## [2.6.1] - 2026-11-11

### Alterado
- Os testes exigem `quantilica-cli>=0.19.0`, a versão em que o `sync` sai com código diferente de zero quando algum arquivo falha; o aviso de grupo removido depende desse comportamento do host.

## [2.6.0] - 2026-11-11

### Adicionado
- O fetcher declara os fatos da fonte (`FetcherInfo`: id canônico, apelidos, órgão, licença, página e cadência) para o registro de fetchers da Quantilica.

### Alterado
- Requer `quantilica-core>=0.19.0` (e `quantilica-cli>=0.17.0` como host).

### Corrigido
- O aviso de grupo inteiro em HTTP 404 continua saindo quando o `sync` do host termina com erro de arquivo. **Mudança de contrato:** o código de saída do `sync` com grupo morto passa de 3 para **4** (`ANP_DEAD_GROUP_EXIT` continua valendo; `0` deixa só o aviso), porque o `quantilica-cli` passa a usar o 3 para "download parcial" (parte dos arquivos baixou e parte falhou). Precedência: 1 (nada baixou) > 4 (grupo morto) > 3 (parcial) > 0. Instale este fetcher antes ou junto do `quantilica-cli` 0.19.0: o cli novo com este fetcher antigo perde o alerta de grupo morto quando há erro de arquivo.

## [2.5.0] - 2026-11-06

### Adicionado

- `sync` avisa e sai com código 3 (a partir da próxima versão, 4) quando todas as entradas de um grupo respondem
  HTTP 404 (a ANP provavelmente mudou o endereço e o grupo parou de ser coletado
  sem ninguém notar). Vale para o sync completo e para `sync --from-plan`. O
  `check` registra o aviso mas mantém o código 0, para não derrubar o modo de
  plano. `ANP_DEAD_GROUP_EXIT=0` deixa só o aviso, sem o código. Grupo que só
  tem entradas do ano corrente não alerta (o primeiro mês do ano ainda não saiu).
- `reader.read_file` lê ZIP com vários CSV (um por mês), empilhando-os em ordem
  de nome; os JSON gêmeos do ZIP são ignorados.

### Corrigido

- `pmqc`: a ANP mudou o endereço e todos os arquivos antigos davam 404. O catálogo
  passa a usar os ZIP atuais: um por ano de 2016 a 2025 (`pmqc_AAAA.zip`, com os
  CSV e JSON de cada mês) e um por mês em 2026 (`pmqc_2026_MM.zip`). Os ids
  (`pmqc-csv-AAAA-MM`) e o prefixo `pmqc-csv` dos arquivos do mês seguem os mesmos;
  os ZIP anuais entram como `pmqc-csv-AAAA`. O JSON deixa de ser baixado à parte
  (vem dentro do ZIP).
- `anp convert`: o ZIP anual do `pmqc` vira os meses do dataset `pmqc` (partições
  `ano=/mes=` iguais às dos mensais, um Parquet por CSV do ZIP). Mês que já existe
  como arquivo mensal avulso fica com o avulso, sem duplicar linhas.
- Listas fixas no catálogo agora acompanham a data: `pmqc` (meses do ano
  corrente, com defasagem de um mês), `producao-terra` (trimestres encerrados do
  ano corrente) e `reservas-nacionais` (um boletim por ano até o anterior ao
  corrente). O que a ANP ainda não publicou continua sendo 404 pulado.
- Mais listas fixas passam a seguir a data, sem mudar ids nem caminhos:
  SHPC mensal (diesel-GNV, gasolina-etanol e GLP, até o mês anterior),
  `producao-zona` (até dois meses atrás), `producao-mar` (um arquivo por ano até o
  corrente), `sondas-operacao`, `intervencoes-pocos` (novo biênio a cada dois
  anos) e `situacao-pocos`, cujo arquivo traz o ano no nome
  (`situacao-pocos-1939-AAAA.csv`; os dois anos anteriores ficam como alternativa).
- `tancagem`: acrescenta 2026-09 (`maio-a-setembro.csv`, que a ANP publicou num
  arquivo só para maio a setembro).

## [2.4.1] - 2026-11-05

### Corrigido

- Dados abertos: URLs renomeadas pela ANP. `vdpb-a-segmento` passa a
  `vendas-combustiveis-segmento-m3.csv` (sem sufixo de anos) e
  `pp-a-outros-produtores` a `producao-derivados-outros-produtores-m3-2001-2026.csv`;
  ambas davam 404.

## [2.4.0] - 2026-11-05

### Corrigido

- `anp convert` sem o extra `analysis` agora explica como instalá-lo
  (`quantilica install anp --extra analysis`) em vez de um `ImportError` cru.
- `reader.normalize_dtypes`: valor não vazio que não converte para número ou
  data agora levanta `ValueError` com a coluna e exemplos; antes virava nulo
  sem aviso. Valor vazio continua nulo.
- `reader.read_csv`: arquivo separado por vírgula num grupo de `;` (ex.:
  `vendas-biodiesel-b100-m3.csv`) era lido como uma coluna só; o separador
  agora é detectado pelo cabeçalho.
- `reader.read_file`: lê o `.zip` com um arquivo de dados (SHPC semestral de
  2022 em diante); antes só o ZIP com nome `.csv`, `.xls` ou `.xlsx` era aberto e
  o `.zip` falhava com "Formato não suportado".
- Catálogo SHPC mensal: acrescenta abril a setembro de 2026 com os nomes que a
  ANP publicou (abril sem extensão; junho, agosto e setembro com `2026-MM` no
  nome), conferidos na página da série histórica em 26/10/2026. O catálogo é
  fixo e para de acompanhar a fonte a cada mês novo; descobrir os links na
  própria página evitaria isso.

### Alterado

- Saída padrão do plugin fixa em `/data/anp`.
- SHPC: `Data da Coleta` passa a `Date` (formato `dd/mm/aaaa`), na
  especificação e no `DataContract`, que sobe para a versão 2. Com isso o lake
  reconverte os arquivos SHPC já convertidos; sem a versão nova eles seriam
  pulados e o dataset ficaria com a data ora texto, ora `Date`.
- `vdpb-abertos`, `ie-abertos`, `pp-abertos` e `pb-abertos`: colunas de valor
  (`VENDAS`, `PRODUÇÃO`, `PROCESSADO`, `IMPORTADO / EXPORTADO`,
  `DISPÊNDIO / RECEITA`, `P13`, `OUTROS` e afins) convertidas para número;
  antes ficavam como texto com vírgula decimal.
  Esses grupos não têm contrato: reconverta-os uma vez com `--force` para
  que os arquivos antigos do lake também fiquem numéricos.

## [2.3.0] - 2026-11-04

### Alterado
- Roteamento do grupo `royalties` explícito por `base_id` (`DATASET_ROUTES` em `lake.py`),
  no lugar de trechos do nome (`"pe_" in name`): `royalties-uniao|estado|municipio` vão para
  `royalties_*`, os quatro `pe-*` para `participacoes_especiais` (nova coluna `recorte`:
  uniao/estado/municipio/campo, pois os esquemas diferem) e `preco-ref-gn|petroleo` para
  `preco_referencia_gn`/`preco_referencia_petroleo`. Base fora da tabela fica no dataset do
  grupo. Reconversão: os parquets `preco-ref-*` que antes caíam em `royalties/` devem ser
  removidos de lá e reconvertidos com `--force`; `participacoes_especiais` ganha `recorte`.

**Sondado e não implementado (TC-05, BDEP):**

- `pocos_exploratorios_bdep`: `bdep.gov.br`, `www.bdep.gov.br`, `bdep.anp.gov.br`,
  `geo.anp.gov.br` e `sigep.anp.gov.br` não resolvem DNS (reverificado em 2026-11-04). A página
  de shapefiles da ANP (`.../dados-tecnicos/shapefile-de-dados`) lista só rodadas/blocos
  (`brc`, `op`, `a3`, `a4`), sem camada de poços; sem fonte, sem geometria L5 nem stub.
  Pista: `situacao-pocos` já traz `Latitude_da_base`/`Longitude_da_base` em graus
  `-18:22:40,186`, mas sem datum declarado (EPSG:4674 seria suposição); depende de decisão.
- Os CSVs reais de royalties/PE têm `competencia`/`caixa` como data serial do Excel e nenhum
  `codigo_ibge` (município só por nome minúsculo sem acento): a junção por IBGE não existe
  na fonte.

## [2.2.0] - 2026-11-04

### Adicionado
- O roteamento do Lake dá prioridade às participações especiais e passa a aceitar aliases canônicos de dataset.
- Sem `Last-Modified` na resposta, o arquivo baixado recebe o carimbo da data do download no nome.

### Alterado
- Exige `quantilica-core>=0.16.0`.

## [2.1.2] - 2026-10-30

### Adicionado
- Método opcional `inventory()` no conversor do lake: para cada arquivo bruto, informa
  o dataset que o `convert` vai alimentar ou o motivo de ignorá-lo — gêmeo de outro
  formato, arquivo não tabular (PDF, imagem, documento, mapa) ou versão anterior do
  mesmo formato. Ferramentas de auditoria de cobertura passam a usar esse mapa em vez
  de heurísticas por extensão e nome.

### Corrigido
- A descoberta de arquivos brutos ignora restos `.tmp` de escrita interrompida, que
  podiam ser lidos como se fossem dados.

## [2.1.1] - 2026-10-29

### Corrigido
- `read_csv` funciona com o polars 2, que removeu o argumento `n_threads` da leitura de
  CSV; a releitura tolerante falhava com `TypeError`.

## [2.1.0] - 2026-10-29

### Corrigido
- `read_file` decide o leitor pelo conteúdo quando a extensão engana: `.csv` que é ZIP
  (`shpc-ca_2014-01.csv`) é descompactado, e `.xlsx` que é texto com separador
  (`multas-2021.xlsx`) é lido como CSV.
- `convert` separa as granularidades de um mesmo grupo em datasets distintos: em
  `producao-terra`, `producao-fdp-terra` e `producao-poco-abertos` a série mensal fica com
  o nome do grupo e os arquivos anuais e históricos vão para `<grupo>-anual` e
  `<grupo>-historico`. Antes, partições de profundidades diferentes no mesmo dataset
  impediam o DuckDB de ler o lake ("Hive partition mismatch").
- `convert` converte um só formato de cada conteúdo publicado em vários (`-csv`,
  `-json`): CSV, depois XLSX, XLS e JSON, na versão mais recente.
- `read_file` lê JSON tabular (PMQC) e planilhas `.xls` que na verdade são xlsx
  (assinatura `PK`), que antes falhavam com "Formato não suportado" e "Invalid OLE".
- `read_csv` relê de forma tolerante (linhas com campo a mais, uma só thread) os CSVs
  que o leitor paralelo recusava.
- `read_file` lê como planilha o `.csv` que é um xlsx (`movterm.csv`), e `read_csv`
  tenta por último sem tratar aspas, que em `revendas-glp` fazem parte do nome
  (`MINA D"AGUA`) e antes engoliam linhas ("CSV malformed").

## [2.0.0] - 2026-10-27

### Alterado
- **Quebra de compatibilidade:** transição da saída analítica legada para o lake Parquet particionado no formato Hive (`ano=/mes=` para séries mensais como Preços de Combustíveis, `ano=` para anuais e sem partição para cadastros estáticos), com descritores `_dataset.json` e locks cooperativos.
- **Quebra de compatibilidade:** substituição das rotinas e flags analíticas anteriores pelos comandos padronizados `convert` e `pipeline` integrados via SDK do `FetcherApp` (`--lake`, `--dataset`, `--force`).

### Adicionado
- Módulo `anp_fetcher.lake` e entry point `quantilica.lake`: conversão direta dos arquivos abertos da ANP para o lake Parquet particionado no formato Hive.
- Comandos CLI `convert` e `pipeline` integrados via SDK do `FetcherApp`, com suporte a `--lake`, `--dataset` e `--force`.
- Extra `analysis` atualizado para `quantilica-analytics>=0.5.0`.
- Dependência de base `quantilica-core` atualizada para `>=0.13.0`.

## [1.4.3] - 2026-10-20

### Removido

- Catálogo `producao-terra` (Fase de Desenvolvimento e Produção): entradas
  trimestrais `producao-terra-2020-01..04` descontinuadas — os arquivos
  `producao-terra-2020-{q}trim.csv` nunca existiram no portal com esse
  nome (404 confirmado por probe GET Range em 2026-10-18); os arquivos
  reais de 2020 usam `producao-terra-{q}-trim.csv` e já são cobertos pelo
  grupo `producao-fdp-terra` (grupo: 86 → 82 entradas).


### Alterado
- Reutilização de `read_manifest_sidecar` e `default_output` de `quantilica-core`.
- Dependências atualizadas: `quantilica-core>=0.12.0` e `quantilica-analytics>=0.4.0`.
- Pin de `pytest-cov>=7.1` no grupo dev.

## [1.4.2] - 2026-10-14

### Corrigido

- `plugin.py`: a dica de instalação do extra `analysis` mandava `pip install anp-fetcher[analysis]`, que não funciona para fetchers do Fluxo B (fora do PyPI), e o Rich ainda engolia o `[analysis]` por tratá-lo como marcação, deixando só `pip install anp-fetcher`. Agora a mensagem é `quantilica install anp --extra analysis`. Nos guards de `reader.py`, `wrangling.py` e `contracts.py`, que atendem quem importa o pacote, a mensagem é `uv add 'anp-fetcher[analysis]' --index https://index.quantilica.com/simple/`.

### Alterado
- `README.md`: a seção de instalação deixa de mandar `pip install` (fetchers do Fluxo B não estão no PyPI) e passa a mostrar `quantilica install anp` (com `--extra analysis`) e `uv add --index` para uso como biblioteca.
- `cli.py` protege o import do plugin; sem o host a CLI standalone sai com
  código 1 e orienta `quantilica install <fonte>`.
- `reader.decompress` agora delega a descompressão de arquivos brutos para `quantilica.core.files.decompress_archive`, eliminando lógica local duplicada.
- `cli.py` ganha o bloco `if __name__ == "__main__": main()` (paridade com
  `bcb-sgs-fetcher`).
- `reader.py`, `contracts.py` e `wrangling.py`: imports de `polars`/
  `quantilica.analytics` agora falham com mensagem acionável orientando o
  extra `analysis` (`uv add 'anp-fetcher[analysis]' --index https://index.quantilica.com/simple/`).
- Extra `analysis` declara `polars>=1.0.0` explicitamente; `openpyxl>=3.1.5`
  sai de `dependencies` para o extra `analysis` (só era usado nos testes de
  leitura XLSX, nunca no núcleo).

## [1.4.1] - 2026-10-02

### Alterado

- **Padronização/deduplicação:** `reader.normalize_dtypes` delega a
  conversão de números brasileiros a
  `quantilica.analytics.reader.normalize_brazilian_numbers` (eliminada a
  reimplantação local de vírgula decimal/sentinela).
- **Padronização/deduplicação:** `reader.write_parquet` delega ao
  `quantilica.analytics.writer.to_parquet` canônico — escrita atômica
  (write-temp-rename) e, com manifest do download reconstruído do sidecar do
  arquivo bruto, proveniência `quantilica.*` injetada no Parquet + sidecar
  `.manifest.json` escrito ao lado do destino.
- **Padronização/deduplicação:** `plugin.py` usa o resolver canônico `make_resolve_groups`
  (`quantilica.cli.sdk`, já instanciado como resolutor de grupos por grupos de
  dados); removido o loop duplicado de resolução de grupos.
- Extra `[analysis]`: pin elevado para `quantilica-analytics>=0.3.0`
  (`normalize_brazilian_numbers` + `to_parquet` + `manifest_to_metadata`).

## [1.4.0] - 2026-08-29

### Adicionado
- Camada de extração e tratamento de dados (padrão `pdet-fetcher`): `reader.py`
  (leitura tipada de CSV/XLS/XLSX/ZIP, normalização de dtypes, Parquet com
  proveniência do manifest) e `wrangling.py` (`convert_group` idempotente por
  grupo + `extract_schema`). Comando `convert` agora aceita `[GROUPS]...` e o
  `pipeline` repassa a seleção ao passo de conversão. Extra `[analysis]` ganhou
  `fastexcel` (leitura XLS/XLSX). Grupos-chave (SHPC, reservas) validados por
  `DataContract`.
- 20 novos grupos de dados de E&P e reservas, ampliando o catálogo de 43 para
  63 grupos (~1.1k para ~1.7k datasets):
  - **Fase de Exploração** (9 grupos, mensal desde 02/2023):
    `blocos-contrato`, `declaracoes-comercialidade`, `pads-concluidos`,
    `pads-andamento`, `pocos-exploratorios`, `prorrogacoes-708`,
    `prorrogacoes-815`, `prorrogacoes-878`, `processos-sancionadores` —
    mapeamento literal extraído do HTML do portal (nomenclatura irregular).
  - **Fase de Desenvolvimento e Produção** (10 grupos): `producao-mar`,
    `producao-terra`, `producao-zona`, `plataformas-operacao`,
    `campos-producao`, `situacao-pocos`, `sondas-operacao`,
    `intervencoes-pocos`, `previsao-pat-pap`, `atividades-investimentos`.
  - **Reservas** (1 grupo): `reservas-nacionais` (XLSX 2020–2025).
- Expansão do catálogo de Dados Abertos com 8 grupos (64 novos datasets):
  - `autorizacoes-gn` (Autorizações de Construção e Operação de Gás Natural - CSV/XLSX)
  - `distribuidores` (Distribuidores de Combustíveis Líquidos e contratos homologados)
  - `multas` (Multas Aplicadas com Vencimento a partir de 2016 - MAV)
  - `fiscalizacao-conteudo-local` (Fiscalização de Conteúdo Local em E&P - Exploração e Desenvolvimento)
  - `aditamento-conteudo-local` (Planilha de Aditamento de Conteúdo Local - Resolução ANP 726/2018)
  - `acervo-dados-tecnicos` (BDEP - Acervo de Dados Técnicos, Sísmica, Geoquímica, PROMAR e Poços Públicos)
  - `amostras-rochas-fluidos` (Declarações Anuais de Acervo de Amostras e Valores Praticados pelas Depositárias)
  - `pdi` (Obrigações e Investimentos em Pesquisa, Desenvolvimento e Inovação - P,D&I)

## [1.3.0] - 2026-08-07

### Alterado
- Refatoração arquitetural: Remoção de dependências (`quantilica-cli` e `quantilica-catalog`) e limpeza de imports. Os fetchers agora são pacotes de extração puros, dependendo estritamente do `quantilica-core`.

## [1.1.2] - 2026-07-24

### Corrigido

- `cli.py` não suprimia os loggers verbosos de terceiros (`quantilica.core`,
  `httpx` via `log_step`) fora do modo `--verbose`, conforme
  `docs/docs/normas/cli-fetchers.md` §2.6 — padronizado com os demais
  fetchers do ecossistema.

## [1.1.1] - 2026-07-21

### Corrigido

- Removido o atalho `-v` de `--verbose` em `cli.py` (`sync` e `discover`),
  que violava `docs/docs/normas/cli-fetchers.md` §11.7 ("Nunca use `-v` como
  atalho de `--verbose`").

## [1.1.0] - 2026-07-17

### Adicionado

- Preparação para publicação no PyPI seguindo o padrão do ecossistema Quantilica:
  `py.typed` + classifier `Typing :: Typed`, licença PEP 639 (`license = "MIT"` +
  `license-files`), configuração de `ruff` (`E/F/I/UP/B`) e `pytest`, workflows de
  CI (teste com `uv` + `ruff` + `pytest`) e de publicação via Trusted Publishing (OIDC).
- README com instalação, uso da CLI e integração com `quantilica-cli`.

### Corrigido

- Dependência de `quantilica-core` trocada de `git+https://...` para
  `quantilica-core>=0.3.1` (versão publicada no PyPI). `typer`/`rich` (usados pelo
  `plugin.py`) são fornecidos pelo host `quantilica-cli`, não declarados pelo fetcher —
  a CLI standalone (`cli.py`) usa `argparse` e não precisa deles.
- Comando `sync` quebrava com `AttributeError: 'int' object has no attribute
  'get_time'`: `make_batch_progress`/`make_download_progress` estavam sendo
  chamadas fora do padrão usado pelos demais fetchers (`total` no lugar de
  `console`, retorno desempacotado como tupla). Corrigido para seguir o mesmo
  padrão de `comex-fetcher`/`pdet-fetcher`/`rtn-fetcher`.
