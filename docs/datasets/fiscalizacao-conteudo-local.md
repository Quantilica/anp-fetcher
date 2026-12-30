---
dataset:
  id: fiscalizacao-conteudo-local
  fonte: anp
  titulo: Fiscalização de conteúdo local em E&P
  resumo: Resultado dos processos de fiscalização do cumprimento do conteúdo local nos contratos de E&P, por rodada, bloco ou campo e operador, nas fases de exploração e desenvolvimento.
  orgao: Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP)
  pagina_oficial: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-fiscalizacao-de-conteudo-local
  licenca: Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15).
  periodicidade: anual (metadados da ANP); a página indica atualização até dezembro/2022
  cobertura:
    inicio: 2018-08
    fim: 2022-12
  unidade: um processo de fiscalização de conteúdo local finalizado para um bloco (exploração) ou um campo (desenvolvimento)
  granularidade:
    espacial: bloco ou campo, com bacia sedimentar; sem coordenadas
    temporal: processo de fiscalização finalizado; as datas de abertura do processo vão de 2004 a 2022 e as de emissão do relatório, de 2008 a 2022 (conferido nas tabelas); o conjunto foi criado em 08/2018 e atualizado até 12/2022 segundo a ANP
  formato_bruto: sete CSV (um por tabela), separador ponto e vírgula, UTF-8 com BOM, uma linha de cabeçalho
  lake:
    estado: convertido
    particoes: []
    chave: []
    colunas: 171
  unidades_de_medida:
    compromisso_cl_construcao_de_pocos: '% (percentual, texto como `60,00%`)'
    compromisso_cl_sistema_de_coleta_e_escoamento_da_producao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_uep_construcao_integracao_e_montagem: '% (percentual, texto como `60,00%`)'
    compromisso_cl_uep_engenharia: '% (percentual, texto como `60,00%`)'
    compromisso_cl_uep_maquinas_e_equipamentos: '% (percentual, texto como `60,00%`)'
    realizado_cl_construcao_de_pocos: '% (percentual, texto como `60,00%`)'
    realizado_cl_sistema_de_coleta_e_escoamento_da_producao: '% (percentual, texto como `60,00%`)'
    realizado_cl_uep_construcao_integracao_e_montagem: '% (percentual, texto como `60,00%`)'
    realizado_cl_uep_engenharia: '% (percentual, texto como `60,00%`)'
    realizado_cl_uep_maquinas_e_equipamentos: '% (percentual, texto como `60,00%`)'
    compromisso_cl_total_na_etapa_de_desenvolvimento: '% (percentual, texto como `60,00%`)'
    realizado_cl_total_na_etapa_de_desenvolvimento: '% (percentual, texto como `60,00%`)'
    compromisso_cl_area_1: '% (percentual, texto como `60,00%`)'
    compromisso_cl_area_2: '% (percentual, texto como `60,00%`)'
    realizado_cl_area_1: '% (percentual, texto como `60,00%`)'
    realizado_cl_area_2: '% (percentual, texto como `60,00%`)'
    realizado_cl_total_na_etapa_de_desenvolvimento: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_1_afretamento_de_sonda: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_2_1_cabeca_de_poco: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_2_2_revestimento: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_2_3_coluna_de_producao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_2_4_equipamentos_de_poco: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_2_5_brocas: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_3_1_sistema_eletrico: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_3_2_sistema_de_automacao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_3_3_sistema_de_telecomunicacoes: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_3_4_sistema_de_medicao_fiscal: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_3_5_instrumentacao_de_campo: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_4_apoio_logistico: '% (percentual, texto como `60,00%`)'
    compromisso_cl_i_5_arvore_de_natal: '% (percentual, texto como `60,00%`)'
    compromisso_cl_ii_10_gerenciamento_construcao_e_montagem: '% (percentual, texto como `60,00%`)'
    compromisso_cl_ii_2_manifolds: '% (percentual, texto como `60,00%`)'
    compromisso_cl_ii_5_dutos_de_escoamento: '% (percentual, texto como `60,00%`)'
    compromisso_cl_ii_6_sistema_de_bombeio: '% (percentual, texto como `60,00%`)'
    compromisso_cl_ii_8_engenharia_basica: '% (percentual, texto como `60,00%`)'
    compromisso_cl_ii_9_engenharia_de_detalhamento: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_1_engenharia_basica: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_2_engenharia_de_detalhamento: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_3_gerenciamento_de_servico: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_1_vasos_de_pressao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_10_compressores_alternativos: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_11_motores_a_diesel: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_12_valvulas_ate_24: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_13_filtros: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_14_queimadores: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_15_protecao_catodica: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iil_11_4_16_sistema_eletrico: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iil_11_4_17_sistema_de_automacao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_18_sistema_de_telecomunicacao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_19_sistema_de_medicao_fiscal: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_2_fornos: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_20_instrumentacao_de_campo: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_3_tanques: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_4_torres_de_processo: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_5_torres_de_resfriamento: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_6_trocadores_de_calor: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_7_bombas: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_8_turbinas_a_vapor: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_4_9_compressores_parafusos: '% (percentual, texto como `60,00%`)'
    compromisso_cl_iii_11_5_construcao_e_montagem: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_1_afretamento_de_sonda: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_2_1_cabeca_de_poco: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_2_2_revestimento: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_2_3_coluna_de_producao: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_2_4_equipamentos_de_poco: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_2_5_brocas: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_3_1_sistema_eletrico: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_3_2_sistema_de_automacao: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_3_3_sistema_de_telecomunicacoes: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_3_4_sistema_de_medicao_fiscal: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_3_5_instrumentacao_de_campo: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_4_apoio_logistico: '% (percentual, texto como `60,00%`)'
    realizado_cl_i_5_arvore_de_natal: '% (percentual, texto como `60,00%`)'
    realizado_cl_ii_10_gerenciamento_construcao_e_montagem: '% (percentual, texto como `60,00%`)'
    realizado_cl_ii_2_manifolds: '% (percentual, texto como `60,00%`)'
    realizado_cl_ii_5_dutos_de_escoamento: '% (percentual, texto como `60,00%`)'
    realizado_cl_ii_6_sistema_de_bombeio: '% (percentual, texto como `60,00%`)'
    realizado_cl_ii_8_engenharia_basica: '% (percentual, texto como `60,00%`)'
    realizado_cl_ii_9_engenharia_de_detalhamento: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_1_engenharia_basica: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_2_engenharia_de_detalhamento: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_3_gerenciamento_de_servico: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_1_vasos_de_pressao: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_10_compressores_alternativos: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_11_motores_a_diesel: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_12_valvulas_ate_24: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_13_filtros: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_14_queimadores: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_15_protecao_catodica: '% (percentual, texto como `60,00%`)'
    realizado_cl_iil_11_4_16_sistema_eletrico: '% (percentual, texto como `60,00%`)'
    realizado_cl_iil_11_4_17_sistema_de_automacao: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_18_sistema_de_telecomunicacao: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_19_sistema_de_medicao_fiscal: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_2_fornos: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_20_instrumentacao_de_campo: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_3_tanques: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_4_torres_de_processo: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_5_torres_de_resfriamento: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_6_trocadores_de_calor: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_7_bombas: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_8_turbinas_a_vapor: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_4_9_compressores_parafusos: '% (percentual, texto como `60,00%`)'
    realizado_cl_iii_11_5_construcao_e_montagem: '% (percentual, texto como `60,00%`)'
    compromisso_cl_aquisicao_de_dados_de_geologia_e_geofisica: '% (percentual, texto como `60,00%`)'
    compromisso_cl_interpretacao_e_processamento: '% (percentual, texto como `60,00%`)'
    compromisso_cl_perfuracao_completacao_avaliacao_de_pocos: '% (percentual, texto como `60,00%`)'
    compromisso_cl_total_na_fase_de_exploracao: '% (percentual, texto como `60,00%`)'
    realizado_cl_aquisicao_de_dados_de_geologia_e_geofisica: '% (percentual, texto como `60,00%`)'
    realizado_cl_interpretacao_e_processamento: '% (percentual, texto como `60,00%`)'
    realizado_cl_perfuracao_completacao_avaliacao_de_pocos: '% (percentual, texto como `60,00%`)'
    realizado_cl_total_na_fase_de_exploracao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_aquisicao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_processamento_e_interpretacao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_afretamento_sonda_sonda_perfuracao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_perfuracao_completacao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_cabeca_de_poco: '% (percentual, texto como `60,00%`)'
    compromisso_cl_revestimento: '% (percentual, texto como `60,00%`)'
    compromisso_cl_coluna_de_producao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_equipamentos_do_poco: '% (percentual, texto como `60,00%`)'
    compromisso_cl_brocas: '% (percentual, texto como `60,00%`)'
    compromisso_cl_sistemas_auxiliares: '% (percentual, texto como `60,00%`)'
    compromisso_cl_sistema_eletrico: '% (percentual, texto como `60,00%`)'
    compromisso_cl_sistema_de_automacao: '% (percentual, texto como `60,00%`)'
    compromisso_cl_sistema_de_telecomunicacoes: '% (percentual, texto como `60,00%`)'
    compromisso_cl_sistema_de_medicao_fiscal: '% (percentual, texto como `60,00%`)'
    compromisso_cl_instrumentacao_de_campo: '% (percentual, texto como `60,00%`)'
    compromisso_cl_apoio_logistico: '% (percentual, texto como `60,00%`)'
    realizado_cl_aquisicao: '% (percentual, texto como `60,00%`)'
    realizado_cl_processamento_e_interpretacao: '% (percentual, texto como `60,00%`)'
    realizado_cl_afretamento_sonda_sonda_perfuracao: '% (percentual, texto como `60,00%`)'
    realizado_cl_perfuracao_completacao: '% (percentual, texto como `60,00%`)'
    realizado_cl_cabeca_de_poco: '% (percentual, texto como `60,00%`)'
    realizado_cl_revestimento: '% (percentual, texto como `60,00%`)'
    realizado_cl_coluna_de_producao: '% (percentual, texto como `60,00%`)'
    realizado_cl_equipamentos_do_poco: '% (percentual, texto como `60,00%`)'
    realizado_cl_brocas: '% (percentual, texto como `60,00%`)'
    realizado_cl_sistemas_auxiliares: '% (percentual, texto como `60,00%`)'
    realizado_cl_sistema_eletrico: '% (percentual, texto como `60,00%`)'
    realizado_cl_sistema_de_automacao: '% (percentual, texto como `60,00%`)'
    realizado_cl_sistema_de_telecomunicacoes: '% (percentual, texto como `60,00%`)'
    realizado_cl_sistema_de_medicao_fiscal: '% (percentual, texto como `60,00%`)'
    realizado_cl_instrumentacao_de_campo: '% (percentual, texto como `60,00%`)'
    realizado_cl_apoio_logistico: '% (percentual, texto como `60,00%`)'
    valor_multa_auto_infracao: R$ (reais)
    valor_multa_apos_julgamento: R$ (reais)
    valor_multa_recolhida: R$ (reais)
  dados_pessoais:
  - coluna: nome_operador
    categoria: razão social e CNPJ do operador (pessoa jurídica)
  - coluna: cnpj
    categoria: razão social e CNPJ do operador (pessoa jurídica)
  eras: []
  revisado_em: '2026-12-15'
  versao_fetcher: 2.15.1
---

# Fiscalização de conteúdo local em E&P

## Resumo

A ANP fiscaliza o cumprimento dos percentuais de conteúdo local (CL) definidos nos contratos de exploração e produção de petróleo e gás natural, nos regimes de concessão, cessão onerosa e partilha. O conteúdo local é a proporção do valor de bens e serviços nacionais no valor total gasto nas operações de exploração e desenvolvimento, calculada ao fim da fase de exploração e da etapa de desenvolvimento. O grupo reúne sete tabelas de processos de fiscalização finalizados: duas da fase de exploração (1ª a 6ª rodada; 7ª em diante e contratos aditados) e cinco da etapa de desenvolvimento (rodadas 1 a 4, 5 e 6, 7 em diante, aditados em terra e aditados no mar). Cada linha traz o bloco ou campo, o operador, o processo, o resultado da fiscalização, a multa (quando houve) e, para cada item de bens e serviços, o percentual comprometido e o realizado.

## Ficha técnica

<!-- gerado:ficha -->

| Campo | Valor |
|---|---|
| Dataset | `anp/fiscalizacao-conteudo-local` |
| Órgão | Agência Nacional do Petróleo, Gás Natural e Biocombustíveis (ANP) |
| Página oficial | https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-fiscalizacao-de-conteudo-local |
| Licença | Não informada especificamente para este conjunto nos metadados; o rodapé do portal da ANP declara que todo o conteúdo do site está publicado sob a licença Creative Commons Atribuição-SemDerivações 3.0 Não Adaptada (conferido em 2026-11-15). |
| Periodicidade | anual (metadados da ANP); a página indica atualização até dezembro/2022 |
| Cobertura | 2018-08 a 2022-12 |
| Unidade (uma linha) | um processo de fiscalização de conteúdo local finalizado para um bloco (exploração) ou um campo (desenvolvimento) |
| Granularidade | espacial: bloco ou campo, com bacia sedimentar; sem coordenadas; temporal: processo de fiscalização finalizado; as datas de abertura do processo vão de 2004 a 2022 e as de emissão do relatório, de 2008 a 2022 (conferido nas tabelas); o conjunto foi criado em 08/2018 e atualizado até 12/2022 segundo a ANP |
| Formato bruto | sete CSV (um por tabela), separador ponto e vírgula, UTF-8 com BOM, uma linha de cabeçalho |
| Estado no lake | convertido |
| Partições | — |
| Chave | — |
| Colunas | 171 |
| Unidades de medida | `compromisso_cl_construcao_de_pocos`: % (percentual, texto como `60,00%`); `compromisso_cl_sistema_de_coleta_e_escoamento_da_producao`: % (percentual, texto como `60,00%`); `compromisso_cl_uep_construcao_integracao_e_montagem`: % (percentual, texto como `60,00%`); `compromisso_cl_uep_engenharia`: % (percentual, texto como `60,00%`); `compromisso_cl_uep_maquinas_e_equipamentos`: % (percentual, texto como `60,00%`); `realizado_cl_construcao_de_pocos`: % (percentual, texto como `60,00%`); `realizado_cl_sistema_de_coleta_e_escoamento_da_producao`: % (percentual, texto como `60,00%`); `realizado_cl_uep_construcao_integracao_e_montagem`: % (percentual, texto como `60,00%`); `realizado_cl_uep_engenharia`: % (percentual, texto como `60,00%`); `realizado_cl_uep_maquinas_e_equipamentos`: % (percentual, texto como `60,00%`); `compromisso_cl_total_na_etapa_de_desenvolvimento`: % (percentual, texto como `60,00%`); `realizado_cl_total_na_etapa_de_desenvolvimento`: % (percentual, texto como `60,00%`); `compromisso_cl_area_1`: % (percentual, texto como `60,00%`); `compromisso_cl_area_2`: % (percentual, texto como `60,00%`); `realizado_cl_area_1`: % (percentual, texto como `60,00%`); `realizado_cl_area_2`: % (percentual, texto como `60,00%`); `compromisso_cl_i_1_afretamento_de_sonda`: % (percentual, texto como `60,00%`); `compromisso_cl_i_2_1_cabeca_de_poco`: % (percentual, texto como `60,00%`); `compromisso_cl_i_2_2_revestimento`: % (percentual, texto como `60,00%`); `compromisso_cl_i_2_3_coluna_de_producao`: % (percentual, texto como `60,00%`); `compromisso_cl_i_2_4_equipamentos_de_poco`: % (percentual, texto como `60,00%`); `compromisso_cl_i_2_5_brocas`: % (percentual, texto como `60,00%`); `compromisso_cl_i_3_1_sistema_eletrico`: % (percentual, texto como `60,00%`); `compromisso_cl_i_3_2_sistema_de_automacao`: % (percentual, texto como `60,00%`); `compromisso_cl_i_3_3_sistema_de_telecomunicacoes`: % (percentual, texto como `60,00%`); `compromisso_cl_i_3_4_sistema_de_medicao_fiscal`: % (percentual, texto como `60,00%`); `compromisso_cl_i_3_5_instrumentacao_de_campo`: % (percentual, texto como `60,00%`); `compromisso_cl_i_4_apoio_logistico`: % (percentual, texto como `60,00%`); `compromisso_cl_i_5_arvore_de_natal`: % (percentual, texto como `60,00%`); `compromisso_cl_ii_10_gerenciamento_construcao_e_montagem`: % (percentual, texto como `60,00%`); `compromisso_cl_ii_2_manifolds`: % (percentual, texto como `60,00%`); `compromisso_cl_ii_5_dutos_de_escoamento`: % (percentual, texto como `60,00%`); `compromisso_cl_ii_6_sistema_de_bombeio`: % (percentual, texto como `60,00%`); `compromisso_cl_ii_8_engenharia_basica`: % (percentual, texto como `60,00%`); `compromisso_cl_ii_9_engenharia_de_detalhamento`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_1_engenharia_basica`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_2_engenharia_de_detalhamento`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_3_gerenciamento_de_servico`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_1_vasos_de_pressao`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_10_compressores_alternativos`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_11_motores_a_diesel`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_12_valvulas_ate_24`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_13_filtros`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_14_queimadores`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_15_protecao_catodica`: % (percentual, texto como `60,00%`); `compromisso_cl_iil_11_4_16_sistema_eletrico`: % (percentual, texto como `60,00%`); `compromisso_cl_iil_11_4_17_sistema_de_automacao`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_18_sistema_de_telecomunicacao`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_19_sistema_de_medicao_fiscal`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_2_fornos`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_20_instrumentacao_de_campo`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_3_tanques`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_4_torres_de_processo`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_5_torres_de_resfriamento`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_6_trocadores_de_calor`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_7_bombas`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_8_turbinas_a_vapor`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_4_9_compressores_parafusos`: % (percentual, texto como `60,00%`); `compromisso_cl_iii_11_5_construcao_e_montagem`: % (percentual, texto como `60,00%`); `realizado_cl_i_1_afretamento_de_sonda`: % (percentual, texto como `60,00%`); `realizado_cl_i_2_1_cabeca_de_poco`: % (percentual, texto como `60,00%`); `realizado_cl_i_2_2_revestimento`: % (percentual, texto como `60,00%`); `realizado_cl_i_2_3_coluna_de_producao`: % (percentual, texto como `60,00%`); `realizado_cl_i_2_4_equipamentos_de_poco`: % (percentual, texto como `60,00%`); `realizado_cl_i_2_5_brocas`: % (percentual, texto como `60,00%`); `realizado_cl_i_3_1_sistema_eletrico`: % (percentual, texto como `60,00%`); `realizado_cl_i_3_2_sistema_de_automacao`: % (percentual, texto como `60,00%`); `realizado_cl_i_3_3_sistema_de_telecomunicacoes`: % (percentual, texto como `60,00%`); `realizado_cl_i_3_4_sistema_de_medicao_fiscal`: % (percentual, texto como `60,00%`); `realizado_cl_i_3_5_instrumentacao_de_campo`: % (percentual, texto como `60,00%`); `realizado_cl_i_4_apoio_logistico`: % (percentual, texto como `60,00%`); `realizado_cl_i_5_arvore_de_natal`: % (percentual, texto como `60,00%`); `realizado_cl_ii_10_gerenciamento_construcao_e_montagem`: % (percentual, texto como `60,00%`); `realizado_cl_ii_2_manifolds`: % (percentual, texto como `60,00%`); `realizado_cl_ii_5_dutos_de_escoamento`: % (percentual, texto como `60,00%`); `realizado_cl_ii_6_sistema_de_bombeio`: % (percentual, texto como `60,00%`); `realizado_cl_ii_8_engenharia_basica`: % (percentual, texto como `60,00%`); `realizado_cl_ii_9_engenharia_de_detalhamento`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_1_engenharia_basica`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_2_engenharia_de_detalhamento`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_3_gerenciamento_de_servico`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_1_vasos_de_pressao`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_10_compressores_alternativos`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_11_motores_a_diesel`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_12_valvulas_ate_24`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_13_filtros`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_14_queimadores`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_15_protecao_catodica`: % (percentual, texto como `60,00%`); `realizado_cl_iil_11_4_16_sistema_eletrico`: % (percentual, texto como `60,00%`); `realizado_cl_iil_11_4_17_sistema_de_automacao`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_18_sistema_de_telecomunicacao`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_19_sistema_de_medicao_fiscal`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_2_fornos`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_20_instrumentacao_de_campo`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_3_tanques`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_4_torres_de_processo`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_5_torres_de_resfriamento`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_6_trocadores_de_calor`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_7_bombas`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_8_turbinas_a_vapor`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_4_9_compressores_parafusos`: % (percentual, texto como `60,00%`); `realizado_cl_iii_11_5_construcao_e_montagem`: % (percentual, texto como `60,00%`); `compromisso_cl_aquisicao_de_dados_de_geologia_e_geofisica`: % (percentual, texto como `60,00%`); `compromisso_cl_interpretacao_e_processamento`: % (percentual, texto como `60,00%`); `compromisso_cl_perfuracao_completacao_avaliacao_de_pocos`: % (percentual, texto como `60,00%`); `compromisso_cl_total_na_fase_de_exploracao`: % (percentual, texto como `60,00%`); `realizado_cl_aquisicao_de_dados_de_geologia_e_geofisica`: % (percentual, texto como `60,00%`); `realizado_cl_interpretacao_e_processamento`: % (percentual, texto como `60,00%`); `realizado_cl_perfuracao_completacao_avaliacao_de_pocos`: % (percentual, texto como `60,00%`); `realizado_cl_total_na_fase_de_exploracao`: % (percentual, texto como `60,00%`); `compromisso_cl_aquisicao`: % (percentual, texto como `60,00%`); `compromisso_cl_processamento_e_interpretacao`: % (percentual, texto como `60,00%`); `compromisso_cl_afretamento_sonda_sonda_perfuracao`: % (percentual, texto como `60,00%`); `compromisso_cl_perfuracao_completacao`: % (percentual, texto como `60,00%`); `compromisso_cl_cabeca_de_poco`: % (percentual, texto como `60,00%`); `compromisso_cl_revestimento`: % (percentual, texto como `60,00%`); `compromisso_cl_coluna_de_producao`: % (percentual, texto como `60,00%`); `compromisso_cl_equipamentos_do_poco`: % (percentual, texto como `60,00%`); `compromisso_cl_brocas`: % (percentual, texto como `60,00%`); `compromisso_cl_sistemas_auxiliares`: % (percentual, texto como `60,00%`); `compromisso_cl_sistema_eletrico`: % (percentual, texto como `60,00%`); `compromisso_cl_sistema_de_automacao`: % (percentual, texto como `60,00%`); `compromisso_cl_sistema_de_telecomunicacoes`: % (percentual, texto como `60,00%`); `compromisso_cl_sistema_de_medicao_fiscal`: % (percentual, texto como `60,00%`); `compromisso_cl_instrumentacao_de_campo`: % (percentual, texto como `60,00%`); `compromisso_cl_apoio_logistico`: % (percentual, texto como `60,00%`); `realizado_cl_aquisicao`: % (percentual, texto como `60,00%`); `realizado_cl_processamento_e_interpretacao`: % (percentual, texto como `60,00%`); `realizado_cl_afretamento_sonda_sonda_perfuracao`: % (percentual, texto como `60,00%`); `realizado_cl_perfuracao_completacao`: % (percentual, texto como `60,00%`); `realizado_cl_cabeca_de_poco`: % (percentual, texto como `60,00%`); `realizado_cl_revestimento`: % (percentual, texto como `60,00%`); `realizado_cl_coluna_de_producao`: % (percentual, texto como `60,00%`); `realizado_cl_equipamentos_do_poco`: % (percentual, texto como `60,00%`); `realizado_cl_brocas`: % (percentual, texto como `60,00%`); `realizado_cl_sistemas_auxiliares`: % (percentual, texto como `60,00%`); `realizado_cl_sistema_eletrico`: % (percentual, texto como `60,00%`); `realizado_cl_sistema_de_automacao`: % (percentual, texto como `60,00%`); `realizado_cl_sistema_de_telecomunicacoes`: % (percentual, texto como `60,00%`); `realizado_cl_sistema_de_medicao_fiscal`: % (percentual, texto como `60,00%`); `realizado_cl_instrumentacao_de_campo`: % (percentual, texto como `60,00%`); `realizado_cl_apoio_logistico`: % (percentual, texto como `60,00%`); `valor_multa_auto_infracao`: R$ (reais); `valor_multa_apos_julgamento`: R$ (reais); `valor_multa_recolhida`: R$ (reais) |
| Dados pessoais | `nome_operador` (razão social e CNPJ do operador (pessoa jurídica)); `cnpj` (razão social e CNPJ do operador (pessoa jurídica)) |
| Eras | nenhuma |
| Revisado em | 2026-12-15 |
| Versão do fetcher | 2.15.1 |

## Origem e coleta

- **Fonte:** ANP, Superintendência de Conteúdo Local (SCL); os dados são consolidados do SIGEP, do Oracle BI e do i-Engine, e o conjunto foi criado em 03/08/2018 (metadados da ANP). Contato: scl@anp.gov.br.
- **Catálogo do fetcher:** 7 arquivos, `fisc-cl-exploracao-r1-r6`, `fisc-cl-exploracao-r7-aditados`, `fisc-cl-desenv-mar`, `fisc-cl-desenv-terra`, `fisc-cl-desenv-r1-r4`, `fisc-cl-desenv-r5-r6` e `fisc-cl-desenv-r7` (conferido em 2026-11-15). A amostra do lake tinha 5; `fisc-cl-desenv-mar` e `fisc-cl-desenv-r1-r4` foram baixados e convertidos à parte.
- **Atualização:** anual; a página e os metadados dizem «atualizado até 12/2022» (mês de competência informado no arquivo), e a ANP atualizou os metadados em 9/3/2026.
- **Metadados:** cada arquivo tem um PDF com nome, tipo e tamanho dos campos; o PDF da etapa de desenvolvimento em terra traz também a descrição de cada campo, e os PDFs de exploração repetem a mesma lista de descrições.

## Conteúdo

Os sete arquivos do catálogo:

| Arquivo no lake | Escopo | Linhas | Colunas |
|---|---|---|---|
| `fisc-cl-exploracao-r1-r6` | fase de exploração, 1ª a 6ª Rodada de Concessão | 131 | 28 |
| `fisc-cl-exploracao-r7-aditados` | fase de exploração, 7ª Rodada em diante e contratos aditados pela Resolução ANP nº 726/2018 | 279 | 54 |
| `fisc-cl-desenv-r1-r4` | etapa de desenvolvimento, 1ª a 4ª Rodada | 8 | 22 |
| `fisc-cl-desenv-r5-r6` | etapa de desenvolvimento, 5ª e 6ª Rodada | 2 | 26 |
| `fisc-cl-desenv-r7` | etapa de desenvolvimento, 7ª Rodada em diante | 5 | 108 |
| `fisc-cl-desenv-terra` | etapa de desenvolvimento, contratos aditados em terra | 13 | 22 |
| `fisc-cl-desenv-mar` | etapa de desenvolvimento, contratos aditados no mar | 0 (só cabeçalho) | 30 |

- **Estrutura comum:** as primeiras 20 colunas (rodada, bloco ou campo, bacia, contrato, datas, operador, CNPJ, processos, situação, multa) se repetem; o que muda é o detalhamento do conteúdo local: `exploracao-r1-r6` tem 4 itens de compromisso e 4 de realizado (aquisição de dados, interpretação e processamento, perfuração e total); `exploracao-r7-aditados` tem 17 de cada (aquisição, processamento, sonda, perfuração, poço, sistemas e total); `desenv-r7` tem 44 e 44, com o detalhamento por item de equipamento (I.1 a III.11.5); `desenv-r5-r6` tem 3 e 3 (Área 1, Área 2 e total); `desenv-mar`, 5 e 5 (construção de poços, coleta e escoamento, UEP e outros); `desenv-terra` e `desenv-r1-r4`, só o total.
- **Processos em exploração:** 131 em `exploracao-r1-r6` (5ª rodada: 63, 6ª: 41, 4ª: 13, 3ª: 11, 2ª: 3) e 279 em `exploracao-r7-aditados` (7ª: 122, 11ª: 53, 9ª: 41, 12ª: 39, 13ª: 16, 10ª: 6, `AM2`: 2). Em 276 dos 279 processos de exploração r7 a situação é `Arquivado`.
- **Multas:** em `exploracao-r1-r6`, 5 das 131 linhas têm multa paga com desconto legal; em `exploracao-r7-aditados`, 42+10+6 `Paga com desconto legal` (grafias diferentes de caixa) e 212+3 sem multa.
- **`*` no percentual:** em `exploracao-r7-aditados`, `compromisso_cl_aquisicao` é `*` em 109 das 279 linhas e `realizado_cl_aquisicao`, em 147, enquanto o total do compromisso sempre tem valor; em `desenv-r7`, quase todos os itens trazem `*` nas 5 linhas.

Arquivos do lake por ano (conferido em amostra convertida pelo conversor atual, 2026-11-15):

| Ano | Arquivos (colunas) |
|---|---|
| — | 7 arquivos, de 22 a 108 colunas |

## Variáveis

O Parquet é tipado pelo contrato de colunas (`contratos/fiscalizacao-conteudo-local.columns.toml`): os nomes são `snake_case` sem acento, cada coluna tem tipo declarado (texto, inteiro, decimal, data...) e a coluna *Na fonte* mostra o cabeçalho de cada era da fonte, que o conversor casa sem olhar caixa, acento nem espaço. Valor que não converte ao tipo derruba a conversão do arquivo.

As descrições vêm dos metadados da ANP (PDFs «Metadados Fiscalização de Conteúdo Local»), com os nomes das colunas ajustados aos do arquivo. Os itens de conteúdo local são descritos genericamente na fonte («percentual de compromisso de conteúdo local ofertado» e «percentual de conteúdo local efetivamente realizado»); o item de cada coluna vem do nome. O lake guarda os percentuais (`60,00%`) como texto, os valores de multa em reais (`R$ 858.400,70`) como `decimal(20,2)` e as datas (`dd/mm/aaaa`) como `date`. A coluna *Arquivos* diz em quais tabelas a coluna aparece (a lista é cortada em três nomes).

| Coluna no lake | Na fonte | Tipo | Descrição | Unidade / códigos | Período |
|---|---|---|---|---|---|
| `nome_rodada` | `Rodada` | texto | Rodada de licitações do contrato, como a fonte publica (7ª Rodada). | — | — |
| `nome_campo` | `Campo` | texto | Nome do campo de produção, como a fonte publica. | — | — |
| `nome_bacia` | `Bacia` | texto | Nome da bacia sedimentar, como a fonte publica. | — | — |
| `numero_contrato_concessao` | `Contrato de Concessão` / `Contrato de Concessão:` | texto | Número do processo do contrato de concessão, como a fonte publica. | — | — |
| `data_declaracao_comercialidade` | `Data da Declaração de Comercialidade:` / `Data de Declaração de Comercialidade:` / `Data da Declaração de Comercialidade` / `Data da Declarção de Comercialidade` | data | Data da declaração de comercialidade do campo. | — | — |
| `data_termino_etapa_desenvolvimento` | `Término da Etapa de Desenvolvimento:` / `Término da Etapa de Desenvolvimento` | data | Data de término da etapa de desenvolvimento; um valor com ano de cinco dígitos (31/05/20219) fica nulo. | — | — |
| `nome_operador` | `Operador` | texto | Nome da empresa operadora, como a fonte publica. | — | — |
| `cnpj` | `CNPJ` | texto | CNPJ, como a fonte publica (com ou sem máscara conforme o arquivo; a máscara não é removida). | — | — |
| `numero_processo_analise` | `Número do Processo de Análise` | texto | Número do processo de análise do conteúdo local. | — | — |
| `data_abertura_processo_fiscalizacao` | `Data Abertura do Processo de Fiscalização` | data | Data de abertura do processo de fiscalização. | — | — |
| `data_emissao_relatorio_fiscalizacao` | `Data de Emissão do Relatório Fiscalização` | data | Data de emissão do relatório de fiscalização. | — | — |
| `situacao_processo` | `Situação Atual do Processo` | texto | Situação atual do processo de fiscalização. | — | — |
| `valor_multa_auto_infracao` | `Multa Aplicada Auto de Infração` | decimal | Multa aplicada no auto de infração; N/A (sem multa) fica nulo. | R$ | — |
| `numero_processo_auto_infracao` | `Número do Processo de Auto de Infração` | texto | Número do processo do auto de infração, ou N/A. | — | — |
| `numero_auto_infracao` | `Número do Auto de Infração` | texto | Número do auto de infração, ou N/A. | — | — |
| `data_emissao_auto_infracao` | `Data de Emissão do Auto de Infração` | data | Data de emissão do auto de infração; N/A fica nulo. | — | — |
| `valor_multa_apos_julgamento` | `Multa Aplicada após Decisão de Julgamento` | decimal | Multa aplicada após a decisão de julgamento; N/A fica nulo, e um valor malformado (157.117.68) também. | R$ | — |
| `valor_multa_recolhida` | `Multa Recolhida (R$)` | decimal | Multa efetivamente recolhida; N/A fica nulo. | R$ | — |
| `data_recolhimento_multa` | `Data de Recolhimento da Multa` | data | Data de recolhimento da multa; N/A fica nulo. | — | — |
| `situacao_multa` | `Situação da Multa` | texto | Situação da multa (sem multa, paga com desconto legal...). | — | — |
| `compromisso_cl_construcao_de_pocos` | `Compromisso CL - Construção de Poços` | texto | Percentual de conteúdo local comprometido no item Construção de Poços, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_sistema_de_coleta_e_escoamento_da_producao` | `Compromisso CL - Sistema de Coleta e Escoamento da Produção` | texto | Percentual de conteúdo local comprometido no item Sistema de Coleta e Escoamento da Produção, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_uep_construcao_integracao_e_montagem` | `Compromisso CL - UEP Construção, Integração e Montagem` | texto | Percentual de conteúdo local comprometido no item UEP Construção, Integração e Montagem, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_uep_engenharia` | `Compromisso CL - UEP Engenharia` | texto | Percentual de conteúdo local comprometido no item UEP Engenharia, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_uep_maquinas_e_equipamentos` | `Compromisso CL - UEP Máquinas e Equipamentos` | texto | Percentual de conteúdo local comprometido no item UEP Máquinas e Equipamentos, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_construcao_de_pocos` | `CL Realizado - Construção de Poços` | texto | Percentual de conteúdo local realizado no item Construção de Poços, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_sistema_de_coleta_e_escoamento_da_producao` | `CL Realizado - Sistema de Coleta e Escoamento da Produção` | texto | Percentual de conteúdo local realizado no item Sistema de Coleta e Escoamento da Produção, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_uep_construcao_integracao_e_montagem` | `CL Realizado - UEP Construção, Integração e Montagem` | texto | Percentual de conteúdo local realizado no item UEP Construção, Integração e Montagem, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_uep_engenharia` | `CL Realizado - UEP Engenharia` | texto | Percentual de conteúdo local realizado no item UEP Engenharia, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_uep_maquinas_e_equipamentos` | `CL Realizado - UEP Máquinas e Equipamentos` | texto | Percentual de conteúdo local realizado no item UEP Máquinas e Equipamentos, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_total_na_etapa_de_desenvolvimento` | `Compromisso CL - Total na Etapa de Desenvolvimento` | texto | Percentual de conteúdo local comprometido no item Total na Etapa de Desenvolvimento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_total_na_etapa_de_desenvolvimento` | `Realizado CL - Total na Etapa de Desenvolvimento` / `CL Realizado - Total na Etapa de Desenvolvimento` | texto | Percentual de conteúdo local realizado no item Total na Etapa de Desenvolvimento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_area_1` | `Compromisso CL - Área 1` | texto | Percentual de conteúdo local comprometido no item Área 1, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_area_2` | `Compromisso CL - Área 2` | texto | Percentual de conteúdo local comprometido no item Área 2, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_area_1` | `CL Realizado - Área 1` | texto | Percentual de conteúdo local realizado no item Área 1, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_area_2` | `CL Realizado - Área 2` | texto | Percentual de conteúdo local realizado no item Área 2, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_1_afretamento_de_sonda` | `Compromisso CL - I.1 Afretamento de Sonda` | texto | Percentual de conteúdo local comprometido no item I.1 Afretamento de Sonda, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_2_1_cabeca_de_poco` | `Compromisso CL - I.2.1 Cabeça de Poço` | texto | Percentual de conteúdo local comprometido no item I.2.1 Cabeça de Poço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_2_2_revestimento` | `Compromisso CL - I.2.2 Revestimento` | texto | Percentual de conteúdo local comprometido no item I.2.2 Revestimento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_2_3_coluna_de_producao` | `Compromisso CL - I.2.3 Coluna de Produção` | texto | Percentual de conteúdo local comprometido no item I.2.3 Coluna de Produção, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_2_4_equipamentos_de_poco` | `Compromisso CL - I.2.4 Equipamentos de Poço` | texto | Percentual de conteúdo local comprometido no item I.2.4 Equipamentos de Poço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_2_5_brocas` | `Compromisso CL - I.2.5 Brocas` | texto | Percentual de conteúdo local comprometido no item I.2.5 Brocas, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_3_1_sistema_eletrico` | `Compromisso CL - I.3.1 Sistema Elétrico` | texto | Percentual de conteúdo local comprometido no item I.3.1 Sistema Elétrico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_3_2_sistema_de_automacao` | `Compromisso CL - I.3.2 Sistema de Automação` | texto | Percentual de conteúdo local comprometido no item I.3.2 Sistema de Automação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_3_3_sistema_de_telecomunicacoes` | `Compromisso CL - I.3.3 Sistema de Telecomunicações` | texto | Percentual de conteúdo local comprometido no item I.3.3 Sistema de Telecomunicações, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_3_4_sistema_de_medicao_fiscal` | `Compromisso CL - I.3.4 Sistema de Medição Fiscal` | texto | Percentual de conteúdo local comprometido no item I.3.4 Sistema de Medição Fiscal, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_3_5_instrumentacao_de_campo` | `Compromisso CL - I.3.5 Instrumentação de Campo` | texto | Percentual de conteúdo local comprometido no item I.3.5 Instrumentação de Campo, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_4_apoio_logistico` | `Compromisso CL - I.4 Apoio Logístico` | texto | Percentual de conteúdo local comprometido no item I.4 Apoio Logístico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_i_5_arvore_de_natal` | `Compromisso CL - I.5 Árvore de Natal` | texto | Percentual de conteúdo local comprometido no item I.5 Árvore de Natal, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_ii_10_gerenciamento_construcao_e_montagem` | `Compromisso CL - II.10 Gerenciamento, Construção e Montagem` | texto | Percentual de conteúdo local comprometido no item II.10 Gerenciamento, Construção e Montagem, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_ii_2_manifolds` | `Compromisso CL - II.2 Manifolds` | texto | Percentual de conteúdo local comprometido no item II.2 Manifolds, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_ii_5_dutos_de_escoamento` | `Compromisso CL - II.5 Dutos de Escoamento` | texto | Percentual de conteúdo local comprometido no item II.5 Dutos de Escoamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_ii_6_sistema_de_bombeio` | `Compromisso CL - II.6 Sistema de Bombeio` | texto | Percentual de conteúdo local comprometido no item II.6 Sistema de Bombeio, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_ii_8_engenharia_basica` | `Compromisso CL - II.8 Engenharia Básica` | texto | Percentual de conteúdo local comprometido no item II.8 Engenharia Básica, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_ii_9_engenharia_de_detalhamento` | `Compromisso CL - II.9 Engenharia de Detalhamento` | texto | Percentual de conteúdo local comprometido no item II.9 Engenharia de Detalhamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_1_engenharia_basica` | `Compromisso CL - III.11.1 Engenharia Básica` | texto | Percentual de conteúdo local comprometido no item III.11.1 Engenharia Básica, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_2_engenharia_de_detalhamento` | `Compromisso CL - III.11.2 Engenharia de Detalhamento` | texto | Percentual de conteúdo local comprometido no item III.11.2 Engenharia de Detalhamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_3_gerenciamento_de_servico` | `Compromisso CL - III.11.3 Gerenciamento de Serviço` | texto | Percentual de conteúdo local comprometido no item III.11.3 Gerenciamento de Serviço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_1_vasos_de_pressao` | `Compromisso CL - III.11.4.1 Vasos de Pressão` | texto | Percentual de conteúdo local comprometido no item III.11.4.1 Vasos de Pressão, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_10_compressores_alternativos` | `Compromisso CL - III.11.4.10 Compressores Alternativos` | texto | Percentual de conteúdo local comprometido no item III.11.4.10 Compressores Alternativos, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_11_motores_a_diesel` | `Compromisso CL - III.11.4.11 Motores a Diesel (até 600 HP)` | texto | Percentual de conteúdo local comprometido no item III.11.4.11 Motores a Diesel (até 600 HP), em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | até 600 HP | — |
| `compromisso_cl_iii_11_4_12_valvulas_ate_24` | `Compromisso CL - III.11.4.12 Válvulas até 24''` | texto | Percentual de conteúdo local comprometido no item III.11.4.12 Válvulas até 24'', em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_13_filtros` | `Compromisso CL - III.11.4.13 Filtros` | texto | Percentual de conteúdo local comprometido no item III.11.4.13 Filtros, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_14_queimadores` | `Compromisso CL - III.11.4.14 Queimadores` | texto | Percentual de conteúdo local comprometido no item III.11.4.14 Queimadores, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_15_protecao_catodica` | `Compromisso CL - III.11.4.15 Proteção Catódica` | texto | Percentual de conteúdo local comprometido no item III.11.4.15 Proteção Catódica, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iil_11_4_16_sistema_eletrico` | `Compromisso CL - IIL.11.4.16 Sistema Elétrico` | texto | Percentual de conteúdo local comprometido no item IIL.11.4.16 Sistema Elétrico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iil_11_4_17_sistema_de_automacao` | `Compromisso CL - IIL.11.4.17 Sistema de Automação` | texto | Percentual de conteúdo local comprometido no item IIL.11.4.17 Sistema de Automação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_18_sistema_de_telecomunicacao` | `Compromisso CL - III.11.4.18 Sistema de Telecomunicação` | texto | Percentual de conteúdo local comprometido no item III.11.4.18 Sistema de Telecomunicação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_19_sistema_de_medicao_fiscal` | `Compromisso CL -III.11.4.19 Sistema de Medição Fiscal` | texto | Percentual de conteúdo local comprometido no item III.11.4.19 Sistema de Medição Fiscal, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_2_fornos` | `Compromisso CL - III.11.4.2 Fornos` | texto | Percentual de conteúdo local comprometido no item III.11.4.2 Fornos, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_20_instrumentacao_de_campo` | `Compromisso CL - III.11.4.20 Instrumentação de Campo` | texto | Percentual de conteúdo local comprometido no item III.11.4.20 Instrumentação de Campo, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_3_tanques` | `Compromisso CL - III.11.4.3 Tanques` | texto | Percentual de conteúdo local comprometido no item III.11.4.3 Tanques, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_4_torres_de_processo` | `Compromisso CL - III.11.4.4 Torres de Processo` | texto | Percentual de conteúdo local comprometido no item III.11.4.4 Torres de Processo, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_5_torres_de_resfriamento` | `Compromisso CL - III.11.4.5 Torres de Resfriamento` | texto | Percentual de conteúdo local comprometido no item III.11.4.5 Torres de Resfriamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_6_trocadores_de_calor` | `Compromisso CL - III.11.4.6 Trocadores de Calor` | texto | Percentual de conteúdo local comprometido no item III.11.4.6 Trocadores de Calor, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_7_bombas` | `Compromisso CL - III.11.4.7 Bombas` | texto | Percentual de conteúdo local comprometido no item III.11.4.7 Bombas, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_8_turbinas_a_vapor` | `Compromisso CL - III.11.4.8 Turbinas a vapor` | texto | Percentual de conteúdo local comprometido no item III.11.4.8 Turbinas a vapor, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_4_9_compressores_parafusos` | `Compromisso CL - III.11.4.9 Compressores Parafusos` | texto | Percentual de conteúdo local comprometido no item III.11.4.9 Compressores Parafusos, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_iii_11_5_construcao_e_montagem` | `Compromisso CL - III.11.5 Construção e Montagem` | texto | Percentual de conteúdo local comprometido no item III.11.5 Construção e Montagem, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_1_afretamento_de_sonda` | `Realizado CL - I.1 Afretamento de Sonda` | texto | Percentual de conteúdo local realizado no item I.1 Afretamento de Sonda, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_2_1_cabeca_de_poco` | `Realizado CL - I.2.1 Cabeça de Poço` | texto | Percentual de conteúdo local realizado no item I.2.1 Cabeça de Poço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_2_2_revestimento` | `Realizado CL - I.2.2 Revestimento` | texto | Percentual de conteúdo local realizado no item I.2.2 Revestimento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_2_3_coluna_de_producao` | `Realizado CL - I.2.3 Coluna de Produção` | texto | Percentual de conteúdo local realizado no item I.2.3 Coluna de Produção, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_2_4_equipamentos_de_poco` | `Realizado CL - I.2.4 Equipamentos de Poço` | texto | Percentual de conteúdo local realizado no item I.2.4 Equipamentos de Poço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_2_5_brocas` | `Realizado CL - I.2.5 Brocas` | texto | Percentual de conteúdo local realizado no item I.2.5 Brocas, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_3_1_sistema_eletrico` | `Realizado CL - I.3.1 Sistema Elétrico` | texto | Percentual de conteúdo local realizado no item I.3.1 Sistema Elétrico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_3_2_sistema_de_automacao` | `Realizado CL - I.3.2 Sistema de Automação` | texto | Percentual de conteúdo local realizado no item I.3.2 Sistema de Automação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_3_3_sistema_de_telecomunicacoes` | `Realizado CL - I.3.3 Sistema de Telecomunicações` | texto | Percentual de conteúdo local realizado no item I.3.3 Sistema de Telecomunicações, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_3_4_sistema_de_medicao_fiscal` | `Realizado CL - I.3.4 Sistema de Medição Fiscal` | texto | Percentual de conteúdo local realizado no item I.3.4 Sistema de Medição Fiscal, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_3_5_instrumentacao_de_campo` | `Realizado CL - I.3.5 Instrumentação de Campo` | texto | Percentual de conteúdo local realizado no item I.3.5 Instrumentação de Campo, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_4_apoio_logistico` | `Realizado CL - I.4 Apoio Logístico` | texto | Percentual de conteúdo local realizado no item I.4 Apoio Logístico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_i_5_arvore_de_natal` | `Realizado CL - I.5 Árvore de Natal` | texto | Percentual de conteúdo local realizado no item I.5 Árvore de Natal, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_ii_10_gerenciamento_construcao_e_montagem` | `Realizado CL - II.10 Gerenciamento, Construção e Montagem` | texto | Percentual de conteúdo local realizado no item II.10 Gerenciamento, Construção e Montagem, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_ii_2_manifolds` | `Realizado CL - II.2 Manifolds` | texto | Percentual de conteúdo local realizado no item II.2 Manifolds, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_ii_5_dutos_de_escoamento` | `Realizado CL - II.5 Dutos de Escoamento` | texto | Percentual de conteúdo local realizado no item II.5 Dutos de Escoamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_ii_6_sistema_de_bombeio` | `Realizado CL - II.6 Sistema de Bombeio` | texto | Percentual de conteúdo local realizado no item II.6 Sistema de Bombeio, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_ii_8_engenharia_basica` | `Realizado CL - II.8 Engenharia Básica` | texto | Percentual de conteúdo local realizado no item II.8 Engenharia Básica, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_ii_9_engenharia_de_detalhamento` | `Realizado CL - II.9 Engenharia de Detalhamento` | texto | Percentual de conteúdo local realizado no item II.9 Engenharia de Detalhamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_1_engenharia_basica` | `Realizado CL - III.11.1 Engenharia Básica` | texto | Percentual de conteúdo local realizado no item III.11.1 Engenharia Básica, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_2_engenharia_de_detalhamento` | `Realizado CL - III.11.2 Engenharia de Detalhamento` | texto | Percentual de conteúdo local realizado no item III.11.2 Engenharia de Detalhamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_3_gerenciamento_de_servico` | `Realizado CL - III.11.3 Gerenciamento de Serviço` | texto | Percentual de conteúdo local realizado no item III.11.3 Gerenciamento de Serviço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_1_vasos_de_pressao` | `Realizado CL - III.11.4.1 Vasos de Pressão` | texto | Percentual de conteúdo local realizado no item III.11.4.1 Vasos de Pressão, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_10_compressores_alternativos` | `Realizado CL - III.11.4.10 Compressores Alternativos` | texto | Percentual de conteúdo local realizado no item III.11.4.10 Compressores Alternativos, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_11_motores_a_diesel` | `Realizado CL - III.11.4.11 Motores a Diesel (até 600 HP)` | texto | Percentual de conteúdo local realizado no item III.11.4.11 Motores a Diesel (até 600 HP), em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | até 600 HP | — |
| `realizado_cl_iii_11_4_12_valvulas_ate_24` | `Realizado CL - III.11.4.12 Válvulas até 24''` | texto | Percentual de conteúdo local realizado no item III.11.4.12 Válvulas até 24'', em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_13_filtros` | `Realizado CL - III.11.4.13 Filtros` | texto | Percentual de conteúdo local realizado no item III.11.4.13 Filtros, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_14_queimadores` | `Realizado CL - III.11.4.14 Queimadores` | texto | Percentual de conteúdo local realizado no item III.11.4.14 Queimadores, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_15_protecao_catodica` | `Realizado CL - III.11.4.15 Proteção Catódica` | texto | Percentual de conteúdo local realizado no item III.11.4.15 Proteção Catódica, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iil_11_4_16_sistema_eletrico` | `Realizado CL - IIL.11.4.16 Sistema Elétrico` | texto | Percentual de conteúdo local realizado no item IIL.11.4.16 Sistema Elétrico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iil_11_4_17_sistema_de_automacao` | `Realizado CL - IIL.11.4.17 Sistema de Automação` | texto | Percentual de conteúdo local realizado no item IIL.11.4.17 Sistema de Automação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_18_sistema_de_telecomunicacao` | `Realizado CL - III.11.4.18 Sistema de Telecomunicação` | texto | Percentual de conteúdo local realizado no item III.11.4.18 Sistema de Telecomunicação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_19_sistema_de_medicao_fiscal` | `Realizado CL -III.11.4.19 Sistema de Medição Fiscal` | texto | Percentual de conteúdo local realizado no item III.11.4.19 Sistema de Medição Fiscal, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_2_fornos` | `Realizado CL - III.11.4.2 Fornos` | texto | Percentual de conteúdo local realizado no item III.11.4.2 Fornos, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_20_instrumentacao_de_campo` | `Realizado CL - III.11.4.20 Instrumentação de Campo` | texto | Percentual de conteúdo local realizado no item III.11.4.20 Instrumentação de Campo, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_3_tanques` | `Realizado CL - III.11.4.3 Tanques` | texto | Percentual de conteúdo local realizado no item III.11.4.3 Tanques, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_4_torres_de_processo` | `Realizado CL - III.11.4.4 Torres de Processo` | texto | Percentual de conteúdo local realizado no item III.11.4.4 Torres de Processo, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_5_torres_de_resfriamento` | `Realizado CL - III.11.4.5 Torres de Resfriamento` | texto | Percentual de conteúdo local realizado no item III.11.4.5 Torres de Resfriamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_6_trocadores_de_calor` | `Realizado CL - III.11.4.6 Trocadores de Calor` | texto | Percentual de conteúdo local realizado no item III.11.4.6 Trocadores de Calor, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_7_bombas` | `Realizado CL - III.11.4.7 Bombas` | texto | Percentual de conteúdo local realizado no item III.11.4.7 Bombas, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_8_turbinas_a_vapor` | `Realizado CL - III.11.4.8 Turbinas a vapor` | texto | Percentual de conteúdo local realizado no item III.11.4.8 Turbinas a vapor, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_4_9_compressores_parafusos` | `Realizado CL - III.11.4.9 Compressores Parafusos` | texto | Percentual de conteúdo local realizado no item III.11.4.9 Compressores Parafusos, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_iii_11_5_construcao_e_montagem` | `Realizado CL - III.11.5 Construção e Montagem` | texto | Percentual de conteúdo local realizado no item III.11.5 Construção e Montagem, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `nome_bloco` | `Bloco` | texto | Nome (código) do bloco. | — | — |
| `data_assinatura_contrato` | `Data de Assinatura do Contrato:` | data | Data de assinatura do contrato. | — | — |
| `data_termino_fase_exploracao` | `Término da Fase de Exploração:` | data | Data de término da fase de exploração. | — | — |
| `compromisso_cl_aquisicao_de_dados_de_geologia_e_geofisica` | `Compromisso CL - Aquisição de Dados de Geologia e Geofísica` | texto | Percentual de conteúdo local comprometido no item Aquisição de Dados de Geologia e Geofísica, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_interpretacao_e_processamento` | `Compromisso CL - Interpretação e Processamento` | texto | Percentual de conteúdo local comprometido no item Interpretação e Processamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_perfuracao_completacao_avaliacao_de_pocos` | `Compromisso CL - Perfuração + Completação + Avaliação de Poços` | texto | Percentual de conteúdo local comprometido no item Perfuração + Completação + Avaliação de Poços, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_total_na_fase_de_exploracao` | `Compromisso CL - Total na Fase de Exploração` | texto | Percentual de conteúdo local comprometido no item Total na Fase de Exploração, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_aquisicao_de_dados_de_geologia_e_geofisica` | `CL Realizado - Aquisição de Dados de Geologia e Geofísica` | texto | Percentual de conteúdo local realizado no item Aquisição de Dados de Geologia e Geofísica, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_interpretacao_e_processamento` | `CL Realizado - Interpretação e Processamento` | texto | Percentual de conteúdo local realizado no item Interpretação e Processamento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_perfuracao_completacao_avaliacao_de_pocos` | `CL Realizado - Perfuração + Completação + Avaliação de Poços` | texto | Percentual de conteúdo local realizado no item Perfuração + Completação + Avaliação de Poços, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_total_na_fase_de_exploracao` | `CL Realizado - Total na Fase de Exploração` | texto | Percentual de conteúdo local realizado no item Total na Fase de Exploração, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_aquisicao` | `Compromisso CL - Aquisição` | texto | Percentual de conteúdo local comprometido no item Aquisição, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_processamento_e_interpretacao` | `Compromisso CL - Processamento e Interpretação` | texto | Percentual de conteúdo local comprometido no item Processamento e Interpretação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_afretamento_sonda_sonda_perfuracao` | `Compromisso CL - Afretamento Sonda/Sonda Perfuração` | texto | Percentual de conteúdo local comprometido no item Afretamento Sonda/Sonda Perfuração, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_perfuracao_completacao` | `Compromisso CL - Perfuração + Completação` | texto | Percentual de conteúdo local comprometido no item Perfuração + Completação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_cabeca_de_poco` | `Compromisso CL - Cabeça de Poço` | texto | Percentual de conteúdo local comprometido no item Cabeça de Poço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_revestimento` | `Compromisso CL - Revestimento` | texto | Percentual de conteúdo local comprometido no item Revestimento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_coluna_de_producao` | `Compromisso CL - Coluna de Produção` | texto | Percentual de conteúdo local comprometido no item Coluna de Produção, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_equipamentos_do_poco` | `Compromisso CL - Equipamentos do Poço` | texto | Percentual de conteúdo local comprometido no item Equipamentos do Poço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_brocas` | `Compromisso CL - Brocas` | texto | Percentual de conteúdo local comprometido no item Brocas, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_sistemas_auxiliares` | `Compromisso CL - Sistemas Auxiliares` | texto | Percentual de conteúdo local comprometido no item Sistemas Auxiliares, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_sistema_eletrico` | `Compromisso CL - Sistema Elétrico` | texto | Percentual de conteúdo local comprometido no item Sistema Elétrico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_sistema_de_automacao` | `Compromisso CL - Sistema de Automação` | texto | Percentual de conteúdo local comprometido no item Sistema de Automação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_sistema_de_telecomunicacoes` | `Compromisso CL - Sistema de Telecomunicações` | texto | Percentual de conteúdo local comprometido no item Sistema de Telecomunicações, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_sistema_de_medicao_fiscal` | `Compromisso CL - Sistema de Medição Fiscal` | texto | Percentual de conteúdo local comprometido no item Sistema de Medição Fiscal, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_instrumentacao_de_campo` | `Compromisso CL - Instrumentação de Campo` | texto | Percentual de conteúdo local comprometido no item Instrumentação de Campo, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `compromisso_cl_apoio_logistico` | `Compromisso CL - Apoio Logístico` | texto | Percentual de conteúdo local comprometido no item Apoio Logístico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_aquisicao` | `CL Realizado - Aquisição` | texto | Percentual de conteúdo local realizado no item Aquisição, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_processamento_e_interpretacao` | `CL Realizado - Processamento e Interpretação` | texto | Percentual de conteúdo local realizado no item Processamento e Interpretação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_afretamento_sonda_sonda_perfuracao` | `CL Realizado - Afretamento Sonda/Sonda Perfuração` | texto | Percentual de conteúdo local realizado no item Afretamento Sonda/Sonda Perfuração, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_perfuracao_completacao` | `CL Realizado - Perfuração + Completação` | texto | Percentual de conteúdo local realizado no item Perfuração + Completação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_cabeca_de_poco` | `CL Realizado - Cabeça de Poço` | texto | Percentual de conteúdo local realizado no item Cabeça de Poço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_revestimento` | `CL Realizado - Revestimento` | texto | Percentual de conteúdo local realizado no item Revestimento, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_coluna_de_producao` | `CL Realizado - Coluna de Produção` | texto | Percentual de conteúdo local realizado no item Coluna de Produção, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_equipamentos_do_poco` | `CL Realizado - Equipamentos do Poço` | texto | Percentual de conteúdo local realizado no item Equipamentos do Poço, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_brocas` | `CL Realizado - Brocas` | texto | Percentual de conteúdo local realizado no item Brocas, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_sistemas_auxiliares` | `CL Realizado - Sistemas Auxiliares` | texto | Percentual de conteúdo local realizado no item Sistemas Auxiliares, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_sistema_eletrico` | `CL Realizado - Sistema Elétrico` | texto | Percentual de conteúdo local realizado no item Sistema Elétrico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_sistema_de_automacao` | `CL Realizado - Sistema de Automação` | texto | Percentual de conteúdo local realizado no item Sistema de Automação, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_sistema_de_telecomunicacoes` | `CL Realizado - Sistema de Telecomunicações` | texto | Percentual de conteúdo local realizado no item Sistema de Telecomunicações, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_sistema_de_medicao_fiscal` | `CL Realizado - Sistema de Medição Fiscal` | texto | Percentual de conteúdo local realizado no item Sistema de Medição Fiscal, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_instrumentacao_de_campo` | `CL Realizado - Instrumentação de Campo` | texto | Percentual de conteúdo local realizado no item Instrumentação de Campo, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |
| `realizado_cl_apoio_logistico` | `CL Realizado - Apoio Logístico` | texto | Percentual de conteúdo local realizado no item Apoio Logístico, em texto (50,00%) ou * quando não se aplica, como a fonte publica. Fica texto: o * é uma legenda com sentido (não se aplica), que um número não guarda. | — | — |

## No lake

- Dataset `anp/fiscalizacao-conteudo-local`, sem partições; um Parquet por tabela, `fisc-cl-exploracao-r1-r6.parquet` e assim por diante. `fisc-cl-desenv-mar.parquet` tem só o cabeçalho (0 linhas), como o CSV da fonte.
- Os tipos e os nomes das colunas vêm do contrato de colunas (veja a seção Variáveis).

## Cuidados de uso

- **Colunas de nome variável.** O mesmo campo muda de grafia entre arquivos (`data_declaracao_comercialidade`, `data_declaracao_comercialidade`, `data_declaracao_comercialidade`; `Compromisso CL` e `Realizado CL`/`CL Realizado`); para empilhar tabelas, normalize os nomes (tire os dois-pontos; os espaços das pontas e os repetidos no meio já saem na conversão, e as grafias `Realizado  CL - Total na Etapa de Desenvolvimento` (r7) e `Realizado CL -  Total na Etapa de Desenvolvimento` (r1-r4) viram a mesma coluna, `realizado_cl_total_na_etapa_de_desenvolvimento`).
- **Percentuais ficam texto.** Os percentuais vêm como `60,00%` e seguem texto, assim como `*` e `N/A`, que marcam itens e campos que não se aplicam; trate-os antes de converter. Os valores de multa (`R$ 858.400,70`) são `decimal(20,2)` e as datas (`dd/mm/aaaa`), `date`.
- **`*` não é zero.** `*` indica que o item não tem compromisso ou não se aplica; `0,00%` é um valor real (por exemplo, `realizado_cl_brocas` 0,00%).
- **Compromisso e realizado.** O compromisso é o percentual ofertado após a neutralização dos pesos da Resolução ANP nº 20/2016; compare com o realizado só para o mesmo item.
- **Cobertura temporal.** Os metadados dizem «atualizado até 12/2022»; processos posteriores não estão neste conjunto.
- **Tabelas pequenas e uma vazia.** `desenv-r5-r6` tem 2 linhas, `desenv-r7`, 5, `desenv-r1-r4`, 8 e `desenv-mar` não tem linhas de dados; não tire conclusões estatísticas.
- **Erros de digitação na fonte.** `Arquvado` numa linha de `exploracao-r1-r6`; `Conteúlo`, `Declarção` e `IIL.11.4.16` nos cabeçalhos.
- **Dados identificáveis.** Operador e CNPJ são de pessoas jurídicas.

## Exemplos

Número de processos de exploração (1ª a 6ª rodada) por rodada e situação da multa:

```python
import duckdb

duckdb.sql("""
    SELECT "nome_rodada" AS rodada, "situacao_multa" AS multa, count(*) AS processos
    FROM read_parquet('lake/anp/fiscalizacao-conteudo-local/fisc-cl-exploracao-r1-r6.parquet')
    GROUP BY ALL
    ORDER BY rodada, processos DESC
""").show()
```

## Referências

- Dados abertos da ANP, Fiscalização de Conteúdo Local: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/dados-abertos-fiscalizacao-de-conteudo-local
- Metadados, por tabela: https://www.gov.br/anp/pt-br/centrais-de-conteudo/dados-abertos/arquivos/fiscalizacao-de-conteudo-local/metadados-fiscalizacao-exploracao-r1-r6.pdf (e arquivos equivalentes `-exploracao-r7-aditados`, `-desenvolvimento-mar`, `-desenvolvimento-terra`, `-desenvolvimento-r1-r4`, `-desenvolvimento-r5-r6` e `-desenvolvimento-r7`)
