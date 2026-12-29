"""Valores REGISTRADOS dos tres JSONs de resultado que faltam na maquina do
trabalho. Fonte unica para dois usos:

  _gerar_com_substituto.py  gera o artigo sem os JSONs (maquina do trabalho);
  validar_em_casa.py        confere estes valores contra os JSONs verdadeiros
                            (maquina de casa) e regenera o artigo com eles.

Mesmos nomes de chave que os scripts gravam (06, testar_teto, 10). Origem de
cada valor -- nenhum inventado:

  SIG: PLANEJAMENTO.md sec. 5 (copiado do JSON em 10/12/2026); p da binomial
       conferido por scipy (336/653, unilateral = 0,2406).
  TET: PLANEJAMENTO.md sec. 5; acertos = taxa x n (91/183 e 84/165); p e IC
       da binomial RECALCULADOS por scipy a partir de k e n -- o humano
       reproduz o 0,876 registrado. O p e o IC do rotulo do modelo sao os
       valores mais frageis desta lista: conferir primeiro.
  CONFERIDO NA MAQUINA DE CASA em 29/12/2026, contra os tres JSONs reais:
       os 42 valores batem. Seis deles estavam na versao ARREDONDADA do
       PLANEJAMENTO.md e foram trocados pelo valor exato do JSON -- razao
       0,965 -> 0,9651; p do humano 0,098 -> 0,0984; e os quatro MAE 0,897 ->
       0,8965, 0,761 -> 0,7609, 0,769 -> 0,7687 e 1,274 -> 1,2738. O desvio
       passava na tolerancia do validador, mas o gerador formatava 0,8965
       como 0,896 e a tabela do artigo saia diferente conforme a maquina.
       Daqui em diante: valor novo sai do JSON, nunca do PLANEJAMENTO.md.

  VOL: PLANEJAMENTO.md sec. 5; AUDITORIA_ABSTRACT.md (Q1 = 10,87); Tabela
       tab:vol_quantilica da dissertacao (4-resultados.tex). Q0 = 10,92 e
       Q1 = 10,87 sao coerentes com ganho_sentimento = -0,05%.
"""

SUBSTITUTO = {
    "resultados_significancia_petr4.json": {
        "n_teste": 653, "classe_majoritaria": 1, "acc_classe_majoritaria": 53.14,
        "acc_apenas_precos": 51.61, "acc_data_fusion": 51.45, "acertos_fusion": 336,
        "p_binomial_vs_50": 0.2406, "mcnemar_precos_acerta_fusion_erra": 53,
        "mcnemar_fusion_acerta_precos_erra": 52, "p_mcnemar_fusion_vs_precos": 1.0},
    "teto_do_classificador.json": {
        "n": 300, "baseline_alta": 0.528,
        "direcao": {
            "Label_Sentimento": {"n_pregoes": 183, "acertos": 91, "taxa": 0.4973,
                                 "p_valor": 1.0, "ic95": [0.4227, 0.572]},
            "humano": {"n_pregoes": 165, "acertos": 84, "taxa": 0.5091,
                       "p_valor": 0.8763, "ic95": [0.4302, 0.5876]}},
        "ganho_direcao_pp": 1.18,
        "volatilidade": {"Label_Sentimento": {"razao": 0.9651, "p_valor": 0.502},
                         "humano": {"razao": 1.2049, "p_valor": 0.0984}}},
    "resultados_vol_quantilica_petr4.json": {
        "n": 1964, "n_teste": 491,
        "MAE": {"B0_HAR": 0.8653, "B1_HAR_sent": 0.8965, "Q0_quantil_pesos": 0.7609,
                "Q1_quantil_pesos_sent": 0.7687, "media_historica": 1.2738},
        "R2_OS_vs_B0_pct": {"B1_HAR_sent": -4.12, "Q0_quantil_pesos": 10.92,
                            "Q1_quantil_pesos_sent": 10.87,
                            "Q1_pesos_iguais_sent": 3.76},
        "R2_OS_vs_media_hist_pct": {"B0_HAR": 37.65},
        "ganho_sentimento_no_quantil_pct": -0.05},
}

# Os numeros do SVM e do XGBoost da rodada do script 04, como o artigo os le
# da tab:resultados_direcao do Cap. 4 (o CSV falta na maquina do trabalho).
# Rotulo da coluna 'Modelo' do resultados_modelos_petr4.csv -> (acuracia, AUC)
CAP4_DIRECAO = {
    "SVM (Apenas Preços)": (51.91, 0.484),
    "XGBoost (Apenas Preços)": (49.77, 0.501),
    "SVM (Data Fusion — GARCH + NLP)": (51.91, 0.518),
    "XGBoost (Data Fusion — GARCH + NLP)": (52.22, 0.514),
}
