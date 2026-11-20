# -*- coding: utf-8 -*-
# ==============================================================================
#  ARTIGO C — o sentimento de divulgacoes obrigatorias acrescenta poder
#  preditivo? Tema 3 da lista dos orientadores.
#
#  OBSERVACAO DE ORIENTACAO: o tema foi enunciado como afirmacao ("usar FinBERT
#  melhora o acerto"). Os dados da pesquisa REFUTAM essa afirmacao. O artigo e
#  portanto escrito como PERGUNTA, com a resposta que foi medida. Escrever o
#  titulo como afirmacao seria insustentavel diante dos proprios resultados.
#
#  Uso: python gerar_artigo_C.py
# ==============================================================================
import statistics as st

from scipy import stats

from _art import (Artigo, FOCO, PGX, TOP, PAN, REX, TICKERS,
                  num, pval, pp, pct, JANELA_TESTE, N_TESTE)

A = Artigo()

# ── agregados dos testes pareados de McNemar ────────────────────────────────
CHAVES_MC = ["SVM-RBF — FR acrescenta sobre só preço?",
             "XGBoost — FR acrescenta sobre só preço?",
             "SVM-RBF — TODOS acrescentam sobre só preço?",
             "XGBoost — TODOS acrescentam sobre só preço?"]
_ps, _novo, _ant = [], 0, 0
for d in TOP["papeis"].values():
    for k in CHAVES_MC:
        v = d["mcnemar"][k]
        _ps.append(v["p"])
        _novo += v["acertos_so_do_novo"]
        _ant += v["acertos_so_do_antigo"]
N_MC = len(_ps)
P_MIN = min(_ps)
P_MED = st.median(_ps)
DISC = _novo + _ant
P_BIN = stats.binomtest(_novo, DISC, 0.5).pvalue


def efeito_dir(sem, com):
    v = [PGX["papeis"][t]["direcao"]["arms"][com]["acuracia"] * 100
         - PGX["papeis"][t]["direcao"]["arms"][sem]["acuracia"] * 100 for t in TICKERS]
    return v, st.mean(v), sum(1 for x in v if x > 0)


def efeito_vol(sem, com):
    v = [PGX["papeis"][t]["volatilidade"]["arms"][com]["r2os_vs_ancorada"]
         - PGX["papeis"][t]["volatilidade"]["arms"][sem]["r2os_vs_ancorada"] for t in TICKERS]
    return v, st.mean(v), sum(1 for x in v if x > 0)


_, M_SVM, POS_SVM = efeito_dir("SVM (preço)", "SVM (preço+CVM)")
_, M_XGB, POS_XGB = efeito_dir("XGBoost (preço)", "XGBoost (preço+CVM)")
_, M_HAR, POS_HAR = efeito_vol("HAR (GARCH, referência)", "HAR + CVM")

VOL_BR = REX["volatilidade"]["volatilidade BRUTA — todos os dias"]
VOL_AN = REX["volatilidade"]["volatilidade ANORMAL (idiossincrática) — todos os dias"]

A.capa(
    "O sentimento de divulgações obrigatórias acrescenta poder preditivo? "
    "Um teste pareado em três arranjos e dez ações",
    "Proposta de artigo — tema 3",
    "**Nota de escopo.** O tema foi proposto como afirmação — que o uso do FinBERT melhora o "
    "acerto. Os resultados da pesquisa **refutam** essa afirmação. O artigo é portanto formulado "
    "como pergunta, com a resposta que foi medida. Sustentar o enunciado afirmativo seria "
    "insustentável diante das próprias tabelas, e é o tipo de inconsistência que um parecerista "
    "identifica de imediato.")

# ============================================================================
A.h1("Resumo")
A.p(f"Modelos de linguagem adaptados ao domínio financeiro são hoje a representação textual "
    f"predominante em previsão de ativos, e a literatura relata ganhos em diversas configurações. "
    f"Este artigo submete essa expectativa a um teste deliberadamente desfavorável à hipótese "
    f"positiva: mede-se, **de forma pareada**, o que se ganha ao acrescentar o índice de "
    f"sentimento extraído por um codificador de domínio em português às divulgações obrigatórias "
    f"de companhias abertas, em três arranjos — GARCH isolado para volatilidade, GARCH com máquina "
    f"de vetores de suporte para direção, e GARCH com gradient boosting para direção — e em dez "
    f"das ações de maior peso do índice Ibovespa, sobre {N_TESTE} pregões de teste. Em "
    f"**{N_MC} testes pareados de McNemar**, o menor valor-p observado é {num(P_MIN, 4)}: "
    f"**nenhum** alcança significância a 5%, mesmo antes de qualquer correção para múltiplas "
    f"comparações. No agregado dos casos discordantes, o arranjo com sentimento acerta "
    f"{num(_novo, 0)} vezes em que o arranjo de preço erra, contra {num(_ant, 0)} no sentido "
    f"inverso — diferença de {num(_novo - _ant, 0)} em {num(DISC, 0)} discordâncias "
    f"({pval(P_BIN)}). Na volatilidade, o ganho de R²-OS do sentimento sobre a referência "
    f"heterogênea autorregressiva é de {pct(VOL_AN['r2os_pct'], 3, sinal=True)} "
    f"({pval(VOL_AN['p_bootstrap'])}), duas ordens de grandeza abaixo da meta de relevância "
    f"declarada no projeto. Conclui-se que, nesta forma de uso, o sentimento das divulgações "
    f"obrigatórias não acrescenta poder preditivo — resultado obtido por dois caminhos "
    f"metodológicos independentes e com controle de multiplicidade.")
A.p("**Palavras-chave:** análise de sentimento; modelos de linguagem; previsão de direção; "
    "volatilidade; resultado nulo; teste de McNemar.")

# ============================================================================
A.h1("1 · Introdução")
A.p("A adoção de codificadores neurais do tipo transformer para extração de sentimento financeiro "
    "tornou-se prática corrente, e há versões adaptadas ao domínio em inglês e em português.",
    depois=4)
A.cita("vaswani_attention_2017", "devlin_bert_2019", "araci_finbert_2019", "yang_finbert_2020",
       "huang_finbert_2023", "souza_bertimbau_2020", "santos_finbert_2023")
A.p("Os ganhos relatados, no entanto, são heterogêneos e frequentemente obtidos em desenhos que "
    "dificultam a atribuição causal do ganho à representação textual: comparam-se arquiteturas "
    "diferentes, alvos diferentes ou amostras diferentes, de modo que o efeito do texto se mistura "
    "ao efeito do modelo.", depois=4)
A.cita("loughran_textual_2016", "barak_fusion_2017", "nobre_combining_2019", "oliveira_impact_2017")

A.caixa("**O desenho deste artigo isola o que se quer medir.** Mantém-se **tudo** constante — o "
        "mesmo papel, o mesmo período de teste, a mesma arquitetura, os mesmos hiperparâmetros, a "
        "mesma divisão cronológica — e varia-se **apenas** a presença das colunas de sentimento. O "
        "ganho medido é, portanto, atribuível à representação textual e a nada mais. É a pergunta "
        "que a prática aplicada efetivamente faz: *compensa acrescentar o texto ao que eu já tenho?*")

A.p("A escolha da fonte textual reforça o teste. Em lugar de um corpus de imprensa, cuja "
    "relevância é definida por filtro do pesquisador, emprega-se a divulgação que a companhia é "
    "**obrigada por lei** a fazer quando o fato é capaz de influir na cotação. Se há um texto cujo "
    "sentimento deveria informar o preço, é esse.")

# ============================================================================
A.h1("2 · Pergunta de pesquisa e hipótese")
A.p("**Pergunta.** O acréscimo do índice de sentimento extraído das divulgações obrigatórias "
    "eleva o desempenho preditivo em relação ao mesmo arranjo sem esse índice, em (a) previsão de "
    "volatilidade pela referência heterogênea autorregressiva alimentada por GARCH, (b) "
    "classificação de direção por GARCH com máquina de vetores de suporte, e (c) classificação de "
    "direção por GARCH com gradient boosting?")
A.p("**Hipótese nula operacional.** O acréscimo não altera o desempenho. A hipótese alternativa, "
    "que é a expectativa da literatura aplicada, é de ganho positivo.")
A.caixa("**Nota de transparência que o artigo deve conter.** A expectativa inicial do projeto era "
        "de ganho. O resultado reportado contraria essa expectativa. Declarar isso é o que separa "
        "um resultado nulo de um resultado nulo **informativo**: o desenho não foi construído para "
        "produzir a conclusão que produziu.")

# ============================================================================
A.h1("3 · Dados")
A.p(f"**Divulgações.** Documentos eventuais obtidos do portal de dados abertos da CVM. A "
    f"classificação de sentimento é feita sobre o campo de assunto por codificador de domínio em "
    f"português, que devolve as probabilidades de o texto ser positivo, negativo ou neutro; o "
    f"índice diário agrega as divulgações do pregão em um escalar.", depois=4)
A.cita("santos_finbert_2023")
A.p(f"**Preços e janela.** Série diária por papel, com teste reservado em "
    f"{JANELA_TESTE} — {N_TESTE} pregões nunca vistos no ajuste, sob divisão cronológica 60/15/25 "
    f"sem embaralhamento de datas.")
A.p("**Papéis.** Os dez de maior peso na carteira teórica do Ibovespa entre os cobertos pela "
    "coleta: VALE3, ITUB4, PETR4, SBSP3, BBDC4, B3SA3, ITSA4, BPAC11, BBAS3 e ABEV3.")

A.alerta(f"**Limitação da fonte, declarada desde já porque condiciona a leitura.** O codificador "
         f"foi aferido contra um conjunto de referência rotulado por avaliação humana e apresenta "
         f"acurácia de 58% com coeficiente kappa de 0,371. O índice de sentimento é, portanto, "
         f"**ruidoso**. Isso não invalida o teste — mede-se o que se obtém com a ferramenta "
         f"disponível, que é a pergunta aplicada — mas impede concluir que o sentimento do texto "
         f"seja desinformativo em si. A conclusão correta é mais estreita: **esta extração, nesta "
         f"forma de agregação, não acrescenta.**")
A.cita("cohen_coefficient_1960")

# ============================================================================
A.h1("4 · Método")
A.h2("4.1 Os três arranjos e o papel do GARCH")
A.p("Convém desfazer uma confusão frequente: **o GARCH não compete com os classificadores — ele "
    "os alimenta.** A volatilidade condicional estimada por GARCH(1,1) com distribuição t de "
    "Student entra como atributo defasado do classificador de direção. O GARCH aparece isolado "
    "apenas na previsão de volatilidade, que é a tarefa que ele executa.", depois=4)
A.cita("engle_autoregressive_1982", "bollerslev_generalized_1986", "hansen_forecast_2005")

A.tab("Os três arranjos comparados, cada um com e sem o índice de sentimento",
      ["Arranjo", "Alvo", "Quem decide", "Atributos sem sentimento", "Acréscimo testado"],
      [["GARCH → HAR", "volatilidade", "HAR de Corsi",
        "médias de 1, 5 e 22 pregões da volatilidade", "índice de sentimento defasado"],
       ["GARCH + SVM", "direção", "SVM com núcleo RBF",
        "retorno e volatilidade da véspera", "índice e contagem de divulgações"],
       ["GARCH + XGBoost", "direção", "gradient boosting de árvores",
        "retorno e volatilidade da véspera", "índice e contagem de divulgações"]],
      esc="TOP10",
      larguras=[1.2, 0.9, 1.4, 1.7, 1.4], sz=8.5)
A.cita("corsi_simple_2009", "cortes_support_1995", "chen_xgboost_2016")

A.h2("4.2 Métricas e testes")
A.p("**Direção.** Acurácia contra a classe majoritária do próprio papel no período de teste, e — "
    "o teste que de fato responde à pergunta — **McNemar pareado** entre o arranjo com e sem "
    "sentimento, sobre as mesmas observações. O McNemar é apropriado aqui porque descarta os casos "
    "em que os dois arranjos concordam e examina apenas as discordâncias, que são a evidência "
    "pertinente.")
A.p("**Volatilidade.** R²-OS do arranjo com sentimento sobre o arranjo sem, e de ambos sobre uma "
    "régua de persistência ancorada. Valores negativos indicam desempenho pior que a régua.",
    depois=4)
A.cita("diebold_comparing_1995", "patton_volatility_2011")
A.p(f"**Multiplicidade e agrupamento.** São {N_MC} testes pareados de direção — dez papéis, dois "
    f"classificadores, dois recortes de divulgação. Reporta-se o conjunto, não o melhor caso. Nas "
    f"estatísticas agrupadas, intervalos por bootstrap em blocos de data, que reamostra datas "
    f"levando todos os papéis e preserva a correlação transversal entre eles.", depois=4)
A.cita("efron_bootstrap_1992")

# ============================================================================
A.h1("5 · Resultados")

A.h2("5.1 Volatilidade: GARCH com e sem sentimento")
_lv = []
for t in TICKERS:
    a = PGX["papeis"][t]["volatilidade"]["arms"]
    s0 = a["HAR (GARCH, referência)"]["r2os_vs_ancorada"]
    s1 = a["HAR + CVM"]["r2os_vs_ancorada"]
    # a PETR4 vai em negrito: e o ativo do titulo da dissertacao e precisa ser
    # encontrada de relance numa tabela de dez linhas.
    d = (lambda v: f"**{v}**") if t == "PETR4" else (lambda v: v)
    _lv.append([d(t), d(pct(s0, 2)), d(pct(s1, 2)), d(pp(s1 - s0)),
                d(pct(a["HAR + CVM"]["r2os_vs_HAR"], 2, sinal=True))])
A.tab("Volatilidade: R²-OS contra a régua ancorada, sem e com o índice de sentimento",
      ["Papel", "GARCH → HAR", "+ sentimento", "Efeito", "R²-OS sobre o HAR"],
      _lv,
      esc="TOP10",
      larguras=[0.9, 1.3, 1.3, 1.0, 1.6],
      nota=f"Efeito médio nos dez papéis: {pp(M_HAR, 3)}; melhora em {POS_HAR} de 10. A última "
           f"coluna mede o ganho do arranjo com sentimento tomando o arranjo sem sentimento como "
           f"referência, e não a régua.")

A.p(f"**O arranjo de volatilidade é muito bom — e o sentimento não é o que o torna bom.** Os dois "
    f"arranjos reduzem o erro quadrático a cerca de um oitavo do erro da régua, em todos os dez "
    f"papéis. O efeito do acréscimo do sentimento, porém, é de {pp(M_HAR, 3)} em média, com "
    f"melhora em {POS_HAR} de 10 papéis, e a coluna final mostra que o sinal do ganho sobre o "
    f"próprio HAR alterna entre papéis sem padrão.")

A.p(f"**No agregado, com inferência apropriada**, o ganho de R²-OS do sentimento sobre a "
    f"referência é de {pct(VOL_BR['r2os_pct'], 3, sinal=True)} "
    f"({pval(VOL_BR['p_bootstrap'])}) para a volatilidade bruta, e de "
    f"{pct(VOL_AN['r2os_pct'], 3, sinal=True)} ({pval(VOL_AN['p_bootstrap'])}, intervalo de 95% "
    f"[{num(VOL_AN['ic95_pct'][0], 3)}; {num(VOL_AN['ic95_pct'][1], 3)}]) para a volatilidade "
    f"idiossincrática — a parcela do risco que é da companhia e não do mercado, e portanto aquela "
    f"que uma divulgação da própria companhia poderia explicar.")

A.caixa(f"**Este é o resultado que mais perto chegou de significância em toda a pesquisa, e é "
        f"justamente por isso que exige disciplina ao relatar.** O limite inferior do intervalo "
        f"quase encosta no zero. Mas não cruza — e, sobretudo, **a magnitude é irrelevante**: a "
        f"meta de relevância declarada no projeto é R²-OS superior a +5%, e o valor obtido é "
        f"{pct(VOL_AN['r2os_pct'], 2, sinal=True)}, duas ordens de grandeza abaixo. Registra-se o "
        f"sinal; nunca o efeito.")

A.h2("5.2 Direção: o teste pareado")
_ld = []
for t in TICKERS:
    a = PGX["papeis"][t]["direcao"]["arms"]
    maj = PGX["papeis"][t]["direcao"]["majoritaria"] * 100
    s0, s1 = a["SVM (preço)"]["acuracia"] * 100, a["SVM (preço+CVM)"]["acuracia"] * 100
    x0, x1 = a["XGBoost (preço)"]["acuracia"] * 100, a["XGBoost (preço+CVM)"]["acuracia"] * 100
    d = (lambda v: f"**{v}**") if t == "PETR4" else (lambda v: v)
    _ld.append([d(t), d(num(maj, 2)), d(num(s0, 2)), d(num(s1, 2)), d(pp(s1 - s0)),
                d(num(x0, 2)), d(num(x1, 2)), d(pp(x1 - x0))])
A.tab("Direção: acurácia (%) sem e com o índice de sentimento, por papel",
      ["Papel", "Majorit.", "SVM sem", "SVM com", "Efeito", "XGB sem", "XGB com", "Efeito"],
      _ld,
      esc="TOP10",
      larguras=[0.75, 0.75, 0.75, 0.75, 0.8, 0.75, 0.75, 0.8], sz=8.5,
      nota=f"Efeito médio: {pp(M_SVM, 3)} no SVM, com melhora em {POS_SVM} de 10 papéis; "
           f"{pp(M_XGB, 3)} no XGBoost, com melhora em {POS_XGB} de 10. A coluna 'Majorit.' é a "
           f"taxa de acerto de quem sempre aposta no lado mais frequente, sem informação alguma.")

A.p(f"**Duas leituras devem ser feitas nesta tabela, e a segunda é a decisiva.** A primeira: "
    f"melhorar em {POS_SVM} e {POS_XGB} de 10 papéis é precisamente o que uma moeda produziria. A "
    f"segunda: **a maioria das células, com ou sem sentimento, está abaixo da coluna da classe "
    f"majoritária**. Discutir se o arranjo com sentimento supera o arranjo sem é, em boa parte dos "
    f"papéis, discutir qual dos dois perde menos para um procedimento que não usa informação nenhuma.")

_lm = []
for tk, dd in TOP["papeis"].items():
    m = dd["mcnemar"]
    b = (lambda v: f"**{v}**") if tk == "PETR4" else (lambda v: v)
    _lm.append([b(tk)] + [b(num(m[k]["p"], 3)) for k in CHAVES_MC])
A.tab("Testes pareados de McNemar: o sentimento acrescenta sobre o arranjo de preço?",
      ["Papel", "SVM · só FR", "XGB · só FR", "SVM · todas", "XGB · todas"],
      _lm,
      esc="TOP10",
      larguras=[1.0, 1.4, 1.4, 1.4, 1.4],
      nota="Cada célula é o valor-p de McNemar entre o arranjo com sentimento e o arranjo de preço "
           "sobre as mesmas observações. 'só FR' usa apenas Fatos Relevantes; 'todas' usa todas as "
           "divulgações.")

A.caixa(f"**O resultado central do artigo.** Em {N_MC} testes pareados, o menor valor-p é "
        f"{num(P_MIN, 4)} e a mediana é {num(P_MED, 3)}. **Nenhum teste alcança significância a "
        f"5% — nem antes de qualquer correção para múltiplas comparações.** Não se trata, "
        f"portanto, de um achado que desaparece sob correção: ele não existe sequer no critério "
        f"mais permissivo.")

A.p(f"**O agregado das discordâncias torna a conclusão ainda mais nítida.** Somando os "
    f"{N_MC} testes, o arranjo com sentimento acerta em **{num(_novo, 0)}** observações nas quais "
    f"o arranjo de preço erra, e o arranjo de preço acerta em **{num(_ant, 0)}** nas quais o "
    f"arranjo com sentimento erra. A diferença é de **{num(_novo - _ant, 0)} casos em "
    f"{num(DISC, 0)} discordâncias** — {pct((_novo - _ant) / DISC * 100, 2, sinal=True)} delas, "
    f"com {pval(P_BIN)} em teste binomial. É um empate medido em escala de milhares de "
    f"observações.")

A.h2("5.2.1 PETR4 em foco: o ativo que origina a pergunta")
A.p("As tabelas acima reportam os dez papéis e, ao final, a média. A pergunta deste artigo, "
    "porém, nasceu de uma dissertação cujo objeto é a PETR4. Esta subseção isola o ativo de "
    "origem — não por ele apresentar o melhor resultado, mas por ser o objeto declarado, fixado "
    "antes de qualquer apuração.")
_FB = FOCO["blocos"]
_FF = _FB["efeito_finbert"]["linhas"]
_DP = _FB["direcao"]["petr4"]
_MP, _MA = _FB["mcnemar"]["petr4"], _FB["mcnemar"]["agregado"]
_VP = _FB["volatilidade"]["petr4"]
A.tab("O efeito do índice de sentimento: a média dos dez e, ao lado, a PETR4",
      ["Arranjo", "Alvo", "Efeito médio nos dez", "Efeito na PETR4", "Melhorou em"],
      [[L["arranjo"], L["alvo"], pp(L["efeito_medio_10_pp"]),
        f"**{pp(L['efeito_petr4_pp'])}**", f"{L['melhorou_em']} de 10"] for L in _FF],
      esc="TOP10",
      larguras=[1.5, 1.2, 1.5, 1.4, 1.1],
      nota=f"Margem de erro de um único papel no conjunto de teste da PETR4: "
           f"±{num(_FB['efeito_finbert']['margem_pp'], 2)} pontos percentuais. Todos os efeitos "
           f"da tabela são, em módulo, uma ordem de grandeza menores que essa margem.")

A.caixa(f"**O caso da PETR4 é, por si, um argumento sobre ruído.** O índice de sentimento produz "
        f"{pp(_FF[0]['efeito_petr4_pp'])} no SVM e {pp(_FF[1]['efeito_petr4_pp'])} no XGBoost — "
        f"**sinais opostos no mesmo papel, sobre as mesmas observações, variando apenas o "
        f"classificador**. Quando o sentido do efeito depende do classificador e não do dado, a "
        f"interpretação parcimoniosa é a de ausência de efeito.")

A.p(f"**E a comparação com o adversário correto encerra a questão.** A classe majoritária da "
    f"PETR4 é {num(_DP['majoritaria_pct'], 2)}%, e o melhor de todos os arranjos testados — com "
    f"ou sem sentimento — alcança {num(_DP['melhor_arranjo_pct'], 2)}%, isto é, "
    f"{pp(_DP['ganho_pp'])} com margem de ±{num(_DP['margem_pp'], 2)} pontos. Discutir se o "
    f"arranjo com sentimento supera o arranjo de preço é, neste papel, discutir qual dos dois "
    f"fica mais próximo de um procedimento que não lê informação alguma.")

A.p(f"**No teste pareado a conclusão se mantém, e com a mesma folga.** Nos "
    f"{_MP['n_testes']} testes da PETR4 o menor valor-p é {num(_MP['menor_p'], 4)}, contra "
    f"{num(_MA['menor_p'], 4)} do conjunto dos {_MA['n_testes']}. Nas discordâncias do papel, "
    f"{num(_MP['acertos_novo'], 0)} acertos exclusivos do arranjo com sentimento contra "
    f"{num(_MP['acertos_antigo'], 0)} do arranjo de preço.")

A.caixa(f"**O contraponto que a subseção deve registrar, sob pena de parcialidade:** no alvo de "
        f"volatilidade a PETR4 apresenta o melhor resultado de todo o trabalho — R²-OS de "
        f"{pct(_VP['har'], 2, sinal=True)} contra a régua ancorada, com erro diário de "
        f"{num(_VP['mae_har'], 4)} contra {num(_VP['mae_regua'], 4)}. O que o artigo refuta é a "
        f"contribuição **do índice de sentimento**, não a capacidade preditiva do arranjo "
        f"econométrico.")

A.h2("5.3 Uma qualificação que o artigo não pode omitir")
_an = [v for k, v in PAN["arms"].items() if "ANORMAL" in k]
_best = max(_an, key=lambda x: x["ganho_pp"])
_best_nome = [k for k, v in PAN["arms"].items() if v is _best][0]
A.p(f"Quando o alvo da classificação é trocado do retorno bruto para o **retorno anormal** — "
    f"descontando o movimento do índice, que responde por cerca de metade da variação do papel — o "
    f"quadro se altera em sinal, embora não em significância. Entre os oito arranjos testados "
    f"nessa configuração, o de melhor desempenho passa a ser **preço com sentimento**, com ganho "
    f"de {pp(_best['ganho_pp'])} sobre a classe majoritária, intervalo de 95% de "
    f"[{num(_best['ic95_pp'][0], 2)}; {num(_best['ic95_pp'][1], 2)}] pontos e "
    f"{pval(_best['p_bootstrap'])}.")
A.p("**É a única configuração em que o braço com sentimento lidera, e o artigo deve reportá-la "
    "com destaque — e com a ressalva de que o intervalo contém o zero com folga.** Omiti-la "
    "tornaria o trabalho seletivo na direção da própria conclusão, que é o vício que o desenho "
    "pareado pretende evitar.")

# ============================================================================
A.h1("6 · Discussão")
A.h2("6.1 Por que não acrescenta: três explicações compatíveis com os dados")
A.marc("**A representação é escalar.** O texto é comprimido em um número por pregão, extraído da "
       "camada de classificação. Representações densas — os vetores internos do codificador, com "
       "centenas de dimensões por documento — não foram testadas e permanecem como a continuidade "
       "mais promissora.")
A.marc("**A extração é ruidosa.** Acurácia de 58% e kappa de 0,371 contra referência humana. Um "
       "atributo com esse nível de ruído tem o seu sinal atenuado antes de chegar ao classificador.")
A.marc("**O fenômeno é raro.** A divulgação após o fechamento ocorre em uma fração pequena dos "
       "pregões, variável por papel. Em um atributo que é zero de preenchimento na maioria das "
       "observações, o classificador tem pouca oportunidade de aprender a usá-lo.")

A.h2("6.2 O que o resultado não autoriza concluir")
A.p("**Não autoriza concluir que o texto seja desinformativo.** A mesma pesquisa demonstra, por "
    "estudo de evento e sem empregar modelo de sentimento algum, que a divulgação obrigatória "
    "eleva significativamente a magnitude da reação do preço. O texto informa — sobre o **tamanho** "
    "do movimento, não sobre a sua **direção**, e de forma concentrada numa minoria de episódios.")
A.p("**Não autoriza concluir que outras extrações falhariam.** A conclusão é delimitada à "
    "extração empregada e à forma de agregação adotada.")

A.h2("6.3 Valor de um resultado nulo bem construído")
A.p("Resultados negativos são sub-representados na literatura aplicada de previsão financeira, o "
    "que distorce a percepção do que funciona. Este trabalho oferece um nulo com as "
    "características que o tornam utilizável por terceiros: desenho pareado que isola a variável "
    "de interesse, duas famílias de modelo independentes, dez ativos, janela de teste consultada "
    "uma única vez, adversário correto declarado, e relato do conjunto completo de testes em lugar "
    "do melhor caso.", depois=4)
A.cita("de_bondt_does_1985", "fama_market_1998")
A.p("A convergência de duas famílias metodologicamente distintas para o mesmo nulo é, em si, o "
    "principal argumento de robustez: não se trata de um modelo mal especificado.")

# ============================================================================
A.h1("7 · Limitações")
A.marc("**Uma única extração de sentimento.** Não se comparam codificadores alternativos.")
A.marc("**Representação escalar.** Vetores densos não foram avaliados.")
A.marc("**Campo de assunto, não inteiro teor.** A classificação incide sobre texto curto.")
A.marc("**Alvo diário.** Reação intradiária não é observável no desenho.")
A.marc("**Dez papéis de um único mercado**, com concentração setorial que reflete a composição do "
       "índice.")
A.marc("**Ausência de notícias de imprensa neste braço.** O corpus de imprensa não integra os "
       "arranjos aqui comparados, de modo que o teste é sobre a divulgação obrigatória.")

# ============================================================================
A.h1("8 · Conclusão")
A.p(f"Submetido a teste pareado que mantém constantes o papel, o período, a arquitetura e os "
    f"hiperparâmetros, e varia apenas a presença do índice de sentimento, o acréscimo da "
    f"informação textual extraída de divulgações obrigatórias **não eleva o desempenho preditivo** "
    f"em nenhum dos três arranjos. Em {N_MC} testes de McNemar o menor valor-p é {num(P_MIN, 4)}, "
    f"e no agregado das discordâncias o saldo é de {num(_novo - _ant, 0)} casos em "
    f"{num(DISC, 0)} ({pval(P_BIN)}). Na volatilidade, o ganho de R²-OS é de "
    f"{pct(VOL_AN['r2os_pct'], 3, sinal=True)}, duas ordens de grandeza abaixo do limiar de "
    f"relevância fixado no projeto. O arranjo de volatilidade é, ainda assim, muito eficaz: reduz "
    f"o erro a cerca de um oitavo do erro de uma régua de persistência — mas esse mérito pertence "
    f"ao componente econométrico, não ao componente textual. A delimitação que decorre do trabalho "
    f"é precisa: **nesta forma de uso — um escalar por pregão, derivado da camada de classificação "
    f"de um codificador com 58% de acurácia — o sentimento não acrescenta.** A continuidade "
    f"indicada é a representação densa do texto, e não a substituição do modelo preditivo.")

# ============================================================================
A.referencias()

A.h1("Apêndice · Estado do material e decisões pendentes")
A.tab("Seções do artigo e situação do material",
      ["Seção", "Material"],
      [["1 Introdução", "a escrever (recorte da revisão sistemática já realizada)"],
       ["2 Pergunta e hipótese", "**pronto** — neste documento"],
       ["3 Dados", "**pronto**"],
       ["4 Método", "**pronto**"],
       ["5 Resultados", "**pronto** — tabelas 1 a 4, de resultado medido"],
       ["6 Discussão", "a escrever"],
       ["7 Limitações", "**pronto** — neste documento"],
       ["8 Conclusão", "a escrever"]],
      esc="META",
      larguras=[2.2, 4.4],
      nota="Nenhuma execução de modelo está pendente. Os testes de McNemar, que são o resultado "
           "central, já constam dos arquivos de resultado do projeto.")

A.p("**Decisões que dependem dos orientadores:**")
A.marc("**O enunciado do tema.** Foi proposto como afirmação de que o FinBERT melhora o acerto; "
       "os dados refutam. O artigo está formulado como pergunta. Se a intenção era outra, é "
       "preciso rediscutir — não há como sustentar o enunciado afirmativo com estes resultados.")
A.marc("**Veículo.** Resultados nulos encontram acolhida desigual. Convém escolher veículo que os "
       "avalie pelo desenho, e não pelo sinal do achado.")
A.marc("**Se incluir a seção 5.3** (a liderança do braço com sentimento no alvo anormal). "
       "Recomendamos incluir: omiti-la seria seletivo, e a ressalva do intervalo que contém o zero "
       "a torna defensável.")
A.marc("**Sobreposição com o artigo do tema 1**, que também reporta direção e volatilidade por "
       "papel. Convém definir o recorte de cada um antes de redigir.")
A.marc("A referência do critério de Bonferroni precisa ser acrescentada ao references.bib.")

A.salvar("C_O_SENTIMENTO_ACRESCENTA_PODER_PREDITIVO.docx")
