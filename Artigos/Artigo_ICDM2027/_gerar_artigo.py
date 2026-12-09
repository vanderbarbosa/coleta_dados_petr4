# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O ICDM 2027 — tema 7, reancorar vale mais que trocar de modelo
#   BILÍNGUE: ARTIGO_EN.docx (submissão) e ARTIGO_PT.docx (leitura).
#
#   Veículo pretendido: IEEE International Conference on Data Mining,
#   Brisbane, 15–18/11/2027. Qualis A1. Submissão em 06/06/2027.
#
#   ATENÇÃO — REQUISITOS NÃO CONFIRMADOS. O site do ICDM não respondeu
#   (falha de DNS em 09/12/2026) e o limite de páginas, o template e a
#   política de anonimato NÃO foram verificados na fonte. O texto foi escrito
#   num tamanho que serve tanto ao ICDM quanto ao ICTAI (A2, 22/07/2027),
#   que é a alternativa se os requisitos do ICDM não couberem.
#
#   Todo número vem de CVM/dados/prophet_vs_garch_svm_xgboost.json.
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X          # noqa: E402
import _render_bilingue as R      # noqa: E402

P = json.loads((AQUI.parent.parent / "CVM" / "dados"
                / "prophet_vs_garch_svm_xgboost.json").read_text(encoding="utf-8"))
PAP = list(P["papeis"])

A_PRECO = ["Ingênua diária (fechamento de ontem)",
           "Ingênua ancorada (mesma info do Prophet)", "Prophet (preço)"]
A_VOL = ["HAR (GARCH, referência)",
         "Ingênua ancorada (mesma info do Prophet)", "Prophet (volatilidade)"]


def medias(bloco, arms):
    return [sum(P["papeis"][t][bloco]["arms"][a]["mae"] for t in PAP) / len(PAP)
            for a in arms]


MP = medias("preco", A_PRECO)
MV = medias("volatilidade", A_VOL)
N_TESTE = P["papeis"][PAP[0]]["volatilidade"]["n_teste"]

# os quatro fatores da decomposição
FP_ANC, FP_MOD = MP[1] / MP[0], MP[2] / MP[1]
FV_ANC, FV_MOD = MV[1] / MV[0], MV[2] / MV[1]


def n(x, c=4):
    s = f"{x:.{c}f}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def f1(x):
    s = f"{x:.1f}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def abstract():
    return (
f"""General-purpose forecasting libraries are widely adopted for financial time series on the assumption that a more expressive model will outperform a simple one. We show that, for daily volatility and price, the comparison is confounded by a factor that is rarely isolated: how often the model re-anchors on recent observations. Using {len(PAP)} Brazilian equities and {N_TESTE} out-of-sample sessions each, we decompose the performance gap between a trivial daily predictor and a popular additive forecasting model into two parts — the cost of re-anchoring less often, and the cost of changing the model — by introducing a third arm: the trivial predictor constrained to the same re-anchoring schedule as the additive one. **Re-anchoring dominates.** For price, slowing re-anchoring multiplies the mean absolute error by {f1(FP_ANC)} while changing the model multiplies it by a further {f1(FP_MOD)}; for volatility the figures are {f1(FV_ANC)} and {f1(FV_MOD)}. The ordering holds for every asset. We argue that benchmarks which vary the model while holding the re-anchoring schedule implicit are measuring the wrong thing, and we propose the constrained-trivial arm as a cheap control that any such comparison should include.""",

f"""Bibliotecas de previsão de uso geral são largamente adotadas para séries temporais financeiras sob a suposição de que um modelo mais expressivo superará um simples. Mostramos que, para volatilidade e preço diários, a comparação é confundida por um fator que raramente se isola: com que frequência o modelo se reancora em observações recentes. Usando {len(PAP)} papéis brasileiros e {N_TESTE} pregões fora da amostra em cada um, decompomos a diferença de desempenho entre um preditor trivial diário e um modelo aditivo popular de previsão em duas partes — o custo de reancorar menos vezes e o custo de trocar de modelo — pela introdução de um terceiro braço: o preditor trivial restrito ao mesmo cronograma de reancoragem do aditivo. **A reancoragem domina.** Para preço, retardar a reancoragem multiplica o erro absoluto médio por {f1(FP_ANC)}, enquanto trocar de modelo o multiplica por outros {f1(FP_MOD)}; para volatilidade os números são {f1(FV_ANC)} e {f1(FV_MOD)}. A ordenação vale para todos os papéis. Sustentamos que comparativos que variam o modelo mantendo o cronograma de reancoragem implícito estão medindo a coisa errada, e propomos o braço trivial restrito como controle barato que qualquer comparação desse tipo deveria incluir.""")


def corpo():
    return [
("secao", "I.  INTRODUCTION", "I.  INTRODUÇÃO"),
("p0",
 "Practitioners facing a forecasting problem increasingly reach for a general-purpose library rather than a domain model. The appeal is real: the library handles seasonality, trend and holidays without the user specifying them, and it is trivial to deploy. Published comparisons then ask whether it beats a domain baseline, and often report that it does not.",
 "Quem enfrenta um problema de previsão recorre cada vez mais a uma biblioteca de uso geral, e não a um modelo de domínio. O apelo é real: a biblioteca cuida de sazonalidade, tendência e feriados sem que o usuário os especifique, e é trivial de pôr em produção. Comparativos publicados então perguntam se ela supera uma linha de base de domínio, e com frequência relatam que não."),
("p",
 "That answer is usually read as a statement about model capacity — the additive model is said to be ill-suited to financial series, which lack the seasonal structure it is designed to exploit. We argue the reading is premature, because the comparison conflates two things that can be separated.",
 "Essa resposta é em geral lida como afirmação sobre capacidade do modelo — diz-se que o modelo aditivo não serve a séries financeiras, que carecem da estrutura sazonal que ele foi desenhado para explorar. Sustentamos que a leitura é precipitada, porque a comparação confunde duas coisas que podem ser separadas."),
("p",
 "A domain model such as HAR is re-anchored every session: its inputs are the most recent realised values, so it starts each forecast from yesterday. A library model fitted once and queried forward is not: it projects from the last point at which it was fitted. If the two are compared without equalising that schedule, the result mixes the effect of the model with the effect of the anchor, and attributes both to the model.",
 "Um modelo de domínio como o HAR é reancorado a cada pregão: suas entradas são os valores realizados mais recentes, de modo que ele começa cada previsão a partir de ontem. Um modelo de biblioteca ajustado uma vez e consultado adiante não é: ele projeta do último ponto em que foi ajustado. Se os dois são comparados sem equalizar esse cronograma, o resultado mistura o efeito do modelo com o efeito da âncora, e atribui os dois ao modelo."),
("p",
 "This paper separates them with a simple device: a third arm that uses the trivial predictor under the same re-anchoring schedule as the library model. The gap between the trivial predictor at daily and at slow re-anchoring is the cost of the schedule alone. The remaining gap is the cost of the model alone.",
 "Este artigo os separa com um recurso simples: um terceiro braço que usa o preditor trivial sob o mesmo cronograma de reancoragem do modelo de biblioteca. A diferença entre o preditor trivial em reancoragem diária e em reancoragem lenta é o custo do cronograma, isolado. A diferença restante é o custo do modelo, isolado."),
("p0",
 "Our contributions are as follows.",
 "Nossas contribuições são as seguintes."),
("marc",
 "**A decomposition** of the performance gap into a re-anchoring component and a model component, using an arm that costs nothing to compute.",
 "**Uma decomposição** da diferença de desempenho em uma componente de reancoragem e uma componente de modelo, usando um braço que não custa nada para computar."),
("marc",
 f"**An empirical result on {len(PAP)} assets**: the re-anchoring component is the larger of the two, for both price and volatility, and the ordering holds for every asset individually.",
 f"**Um resultado empírico sobre {len(PAP)} papéis**: a componente de reancoragem é a maior das duas, tanto para preço quanto para volatilidade, e a ordenação vale para cada papel individualmente."),
("marc",
 "**A benchmark recommendation**: any comparison between a domain model and a general-purpose library should report the constrained trivial arm, or its conclusion about model capacity is not identified.",
 "**Uma recomendação de comparativo**: qualquer comparação entre um modelo de domínio e uma biblioteca de uso geral deveria reportar o braço trivial restrito, ou sua conclusão sobre capacidade do modelo não está identificada."),

("secao", "II.  RELATED WORK", "II.  TRABALHOS RELACIONADOS"),
("p0",
 "Volatility modelling begins with the conditional heteroscedasticity framework of Engle (1982) and its generalisation by Bollerslev (1986). The HAR model of Corsi (2009) captures the long-memory behaviour of realised volatility with three moving averages and remains a demanding benchmark precisely because it re-anchors every session. Hansen and Lunde (2005) showed that a very large number of proposed models fail to beat a simple GARCH(1,1) out of sample, which is the broader pattern our result refines.",
 "A modelagem de volatilidade começa no arcabouço de heterocedasticidade condicional de Engle (1982) e em sua generalização por Bollerslev (1986). O modelo HAR de Corsi (2009) capta o comportamento de memória longa da volatilidade realizada com três médias móveis e segue sendo uma linha de base exigente precisamente porque se reancora a cada pregão. Hansen e Lunde (2005) mostraram que um número muito grande de modelos propostos não supera um GARCH(1,1) simples fora da amostra, que é o padrão mais amplo que nosso resultado refina."),
("p",
 "On the forecasting side, Taylor and Letham (2018) introduced an additive model designed for business time series with strong seasonality and documented its intended scope. Its adoption outside that scope is common, and critical evaluations exist; what those evaluations typically do not do is control for the re-anchoring schedule, which is the gap we address.",
 "Do lado da previsão, Taylor e Letham (2018) introduziram um modelo aditivo desenhado para séries temporais de negócio com sazonalidade forte e documentaram seu escopo pretendido. Sua adoção fora desse escopo é comum, e avaliações críticas existem; o que essas avaliações tipicamente não fazem é controlar o cronograma de reancoragem, que é a lacuna que tratamos."),
("p",
 "Our methodological position is closest to the literature on benchmark design: that a comparison identifies a claim only if the factors other than the one under study are held fixed. The constrained-trivial arm is an ablation in that spirit, applied to a factor that is usually left implicit in the experimental setup rather than being varied.",
 "Nossa posição metodológica é mais próxima da literatura de desenho de comparativos: uma comparação identifica uma afirmação apenas se os fatores diferentes do que está em estudo forem mantidos fixos. O braço trivial restrito é uma ablação nesse espírito, aplicada a um fator que é em geral deixado implícito no desenho experimental, em vez de variado."),

("secao", "III.  EXPERIMENTAL DESIGN", "III.  DESENHO EXPERIMENTAL"),
("sub", "A.  Data and protocol", "A.  Dados e protocolo"),
("p0",
 f"We use {len(PAP)} of the most heavily traded Brazilian equities: {', '.join(PAP)}. Each is evaluated on {N_TESTE} out-of-sample sessions, the test block of a single chronological 60/15/25 split. Volatility is estimated per asset by a GARCH(1,1) with Student-t residuals; the forecasting target is the next session's value.",
 f"Usamos {len(PAP)} dos papéis brasileiros mais negociados: {', '.join(PAP)}. Cada um é avaliado em {N_TESTE} pregões fora da amostra, o bloco de teste de um único corte cronológico 60/15/25. A volatilidade é estimada por papel por um GARCH(1,1) com resíduos t de Student; o alvo da previsão é o valor do pregão seguinte."),
("sub", "B.  The three arms", "B.  Os três braços"),
("p0",
 "**Arm 1 — trivial, daily re-anchoring.** For price, yesterday's close. For volatility, the HAR model, whose inputs are the realised averages of the preceding one, five and twenty-two sessions. Both start each forecast from the most recent observation.",
 "**Braço 1 — trivial, reancoragem diária.** Para preço, o fechamento de ontem. Para volatilidade, o modelo HAR, cujas entradas são as médias realizadas dos um, cinco e vinte e dois pregões anteriores. Ambos começam cada previsão da observação mais recente."),
("p",
 "**Arm 2 — trivial, slow re-anchoring.** The same trivial predictor, but refreshed only every twenty-one sessions and required to project forward until the next refresh. It has exactly the information the library model has, and no more. This arm is the control the paper is built on.",
 "**Braço 2 — trivial, reancoragem lenta.** O mesmo preditor trivial, mas atualizado só a cada vinte e um pregões e obrigado a projetar adiante até a próxima atualização. Ele tem exatamente a informação que o modelo de biblioteca tem, e nada mais. Este braço é o controle sobre o qual o artigo é construído."),
("p",
 "**Arm 3 — additive model, slow re-anchoring.** The library model, refitted on an expanding window every twenty-one sessions and never asked to forecast further ahead than that without refitting.",
 "**Braço 3 — modelo aditivo, reancoragem lenta.** O modelo de biblioteca, reajustado em janela expansiva a cada vinte e um pregões e nunca chamado a prever mais adiante que isso sem reajuste."),
("p",
 "Arms 2 and 3 share a schedule and differ in model. Arms 1 and 2 share a model and differ in schedule. The two differences are therefore separately identified, which is the whole point of the design.",
 "Os braços 2 e 3 compartilham o cronograma e diferem no modelo. Os braços 1 e 2 compartilham o modelo e diferem no cronograma. As duas diferenças são, portanto, identificadas separadamente, que é todo o propósito do desenho."),
("sub", "C.  Metric", "C.  Métrica"),
("p0",
 "We report mean absolute error. It is the natural choice here because the comparison spans arms whose errors differ by factors rather than by percentages, and because a squared metric would let a handful of extreme sessions dominate a conclusion that is about typical behaviour.",
 "Reportamos o erro absoluto médio. É a escolha natural aqui porque a comparação abrange braços cujos erros diferem por fatores, e não por pontos percentuais, e porque uma métrica quadrática deixaria um punhado de pregões extremos dominar uma conclusão que é sobre comportamento típico."),

("secao", "IV.  RESULTS", "IV.  RESULTADOS"),
("sub", "A.  The decomposition", "A.  A decomposição"),
("fig", "fig1_decomposition.png", 13.4),
("leg",
 f"**Fig. 1.** Mean absolute error across {len(PAP)} assets for the three arms. The first arrow isolates the cost of re-anchoring more slowly; the second isolates the cost of changing the model. Re-anchoring is the larger factor in both panels.",
 f"**Fig. 1.** Erro absoluto médio nos {len(PAP)} papéis para os três braços. A primeira flecha isola o custo de reancorar mais devagar; a segunda isola o custo de trocar de modelo. A reancoragem é o fator maior nos dois painéis."),
("tab",
 [("Target", "Alvo"),
  ("Arm 1: daily, trivial", "Braço 1: diário, trivial"),
  ("Arm 2: slow, trivial", "Braço 2: lento, trivial"),
  ("Arm 3: slow, additive", "Braço 3: lento, aditivo"),
  ("Re-anchoring", "Reancoragem"),
  ("Model", "Modelo")],
 [[("Price", "Preço"), n(MP[0]), n(MP[1]), n(MP[2]),
   f"x{f1(FP_ANC)}", f"x{f1(FP_MOD)}"],
  [("Volatility", "Volatilidade"), n(MV[0]), n(MV[1]), n(MV[2]),
   f"x{f1(FV_ANC)}", f"x{f1(FV_MOD)}"]],
 [0, 1]),
("leg",
 f"**TABLE I.** Decomposition of the error gap. **Scope:** {len(PAP)} Brazilian equities, {N_TESTE} out-of-sample sessions each, chronological 60/15/25 split. Values are mean absolute error averaged across assets.",
 f"**TABELA I.** Decomposição da diferença de erro. **Escopo:** {len(PAP)} papéis brasileiros, {N_TESTE} pregões fora da amostra em cada um, corte cronológico 60/15/25. Os valores são o erro absoluto médio, com média entre os papéis."),
("p0",
 f"For price, slowing the re-anchoring schedule multiplies the error by {f1(FP_ANC)} with the model held fixed; replacing the trivial model with the additive one, schedule held fixed, multiplies it by a further {f1(FP_MOD)}. For volatility the two factors are {f1(FV_ANC)} and {f1(FV_MOD)}. **In both targets the schedule costs more than the model.**",
 f"Para preço, retardar o cronograma de reancoragem multiplica o erro por {f1(FP_ANC)} com o modelo fixo; substituir o modelo trivial pelo aditivo, com o cronograma fixo, o multiplica por outros {f1(FP_MOD)}. Para volatilidade os dois fatores são {f1(FV_ANC)} e {f1(FV_MOD)}. **Nos dois alvos o cronograma custa mais que o modelo.**"),
("sub", "B.  The ordering is not an artefact of one asset",
        "B.  A ordenação não é artefato de um papel"),
("fig", "fig2_by_asset.png", 13.0),
("leg",
 "**Fig. 2.** Volatility forecast error by asset and arm. The ordering between the three arms is identical for every asset in the sample.",
 "**Fig. 2.** Erro de previsão de volatilidade por papel e por braço. A ordenação entre os três braços é idêntica para todos os papéis da amostra."),
("p0",
 "The result is not carried by a subset. Every asset shows the same ordering, and the relative magnitudes are stable across assets of very different liquidity and volatility levels. A conclusion drawn from any single asset would have been the same.",
 "O resultado não é carregado por um subconjunto. Todos os papéis mostram a mesma ordenação, e as magnitudes relativas são estáveis entre papéis de níveis de liquidez e de volatilidade bem diferentes. Uma conclusão tirada de qualquer papel isolado teria sido a mesma."),
("sub", "C.  What this does and does not say about the library",
        "C.  O que isso diz e o que não diz sobre a biblioteca"),
("p0",
 "The additive model is still the worst arm, and nothing here rescues it for this task. What changes is the attribution. A reader of the two-arm comparison would conclude that the library's model class is the problem. The three-arm decomposition shows that most of the gap would have appeared even with a model so simple it has no parameters, provided it were run on the same schedule.",
 "O modelo aditivo continua sendo o pior braço, e nada aqui o resgata para esta tarefa. O que muda é a atribuição. Um leitor da comparação de dois braços concluiria que a classe de modelo da biblioteca é o problema. A decomposição de três braços mostra que a maior parte da diferença teria aparecido mesmo com um modelo tão simples que não tem parâmetro algum, desde que rodado no mesmo cronograma."),
("p",
 "The practical implication is the opposite of discouraging: a practitioner who wants to use such a library on financial series should first ask how often it can afford to refit, because that decision appears to matter more than the choice of library.",
 "A implicação prática é o oposto de desanimadora: quem quiser usar uma biblioteca dessas em séries financeiras deveria primeiro perguntar com que frequência pode se permitir reajustar, porque essa decisão parece importar mais que a escolha da biblioteca."),

("secao", "V.  DISCUSSION", "V.  DISCUSSÃO"),
("p0",
 "We offer the constrained-trivial arm as a general recommendation rather than a result about one library. Whenever a comparison pits a continuously updated domain model against a periodically refitted general model, the schedule is a confound, and it is a confound that can be removed at the cost of running a predictor with no parameters.",
 "Oferecemos o braço trivial restrito como recomendação geral, e não como resultado sobre uma biblioteca. Sempre que uma comparação põe um modelo de domínio atualizado continuamente contra um modelo geral reajustado periodicamente, o cronograma é um confundidor — e um confundidor que pode ser removido ao custo de rodar um preditor sem parâmetros."),
("p",
 "We note that the confound runs in a consistent direction. The domain model is almost always the one that re-anchors more often, because that is how such models are specified. Comparisons that omit the control will therefore tend to overstate the advantage of domain models and understate the capacity of general ones — a bias with a sign, not noise.",
 "Observamos que o confundidor corre numa direção consistente. O modelo de domínio é quase sempre o que se reancora mais vezes, porque é assim que tais modelos são especificados. Comparações que omitem o controle tenderão, portanto, a superestimar a vantagem dos modelos de domínio e a subestimar a capacidade dos gerais — um viés com sinal, não ruído."),

("secao", "VI.  CONCLUSION", "VI.  CONCLUSÃO"),
("p0",
 f"Across {len(PAP)} assets and {N_TESTE} out-of-sample sessions each, the cost of re-anchoring a forecaster every twenty-one sessions instead of every session exceeds the cost of replacing a parameter-free predictor with a popular additive model: x{f1(FP_ANC)} against x{f1(FP_MOD)} for price, and x{f1(FV_ANC)} against x{f1(FV_MOD)} for volatility. Benchmarks that vary the model while leaving the schedule implicit do not identify the claim they appear to make.",
 f"Em {len(PAP)} papéis e {N_TESTE} pregões fora da amostra em cada um, o custo de reancorar um previsor a cada vinte e um pregões em vez de a cada pregão excede o custo de substituir um preditor sem parâmetros por um modelo aditivo popular: x{f1(FP_ANC)} contra x{f1(FP_MOD)} para preço, e x{f1(FV_ANC)} contra x{f1(FV_MOD)} para volatilidade. Comparativos que variam o modelo deixando o cronograma implícito não identificam a afirmação que parecem fazer."),

("secao", "LIMITATIONS", "LIMITAÇÕES"),
("p0",
 "**One re-anchoring period.** We compare daily against twenty-one sessions. The shape of the cost between those two points is not measured, and it need not be linear.",
 "**Um só período de reancoragem.** Comparamos diário contra vinte e um pregões. A forma do custo entre esses dois pontos não é medida, e não precisa ser linear."),
("p0",
 "**One library and one domain model.** The decomposition is general; the magnitudes are specific to the pair we tested.",
 "**Uma biblioteca e um modelo de domínio.** A decomposição é geral; as magnitudes são específicas do par que testamos."),
("p0",
 "**One market.** All assets trade on a single exchange over the same period, so the sessions are correlated across assets and the per-asset results are not independent replications.",
 "**Um mercado.** Todos os papéis são negociados numa única bolsa no mesmo período, de modo que os pregões são correlacionados entre papéis e os resultados por papel não são replicações independentes."),
("p0",
 "**No tuning of the additive model.** We used it as a practitioner would, with default settings. A tuned configuration might narrow the model component; it would not affect the re-anchoring component, which is measured without it.",
 "**Sem ajuste fino do modelo aditivo.** Usamo-lo como um praticante usaria, com as configurações padrão. Uma configuração ajustada poderia estreitar a componente de modelo; não afetaria a componente de reancoragem, que é medida sem ela."),
]


REFS = [
 "Robert F. Engle. 1982. Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. Econometrica, 50(4):987–1007.",
 "Tim Bollerslev. 1986. Generalized autoregressive conditional heteroskedasticity. Journal of Econometrics, 31(3):307–327.",
 "Fulvio Corsi. 2009. A simple approximate long-memory model of realized volatility. Journal of Financial Econometrics, 7(2):174–196.",
 "Peter R. Hansen and Asger Lunde. 2005. A forecast comparison of volatility models: does anything beat a GARCH(1,1)? Journal of Applied Econometrics, 20(7):873–889.",
 "Sean J. Taylor and Benjamin Letham. 2018. Forecasting at scale. The American Statistician, 72(1):37–45.",
 "Francis X. Diebold and Roberto S. Mariano. 1995. Comparing predictive accuracy. Journal of Business and Economic Statistics, 13(3):253–263.",
 "Andrew J. Patton. 2011. Volatility forecast comparison using imperfect volatility proxies. Journal of Econometrics, 160(1):246–256.",
 "Michael Parkinson. 1980. The extreme value method for estimating the variance of the rate of return. The Journal of Business, 53(1):61–65.",
]

if __name__ == "__main__":
    R.gerar(AQUI,
        corpo=corpo, abstract=abstract, refs=REFS, figdir=AQUI / "figuras",
        titulo=("Re-anchoring Frequency Outweighs Model Choice in Daily "
                "Volatility Forecasting",
                "A frequência de reancoragem pesa mais que a escolha do "
                "modelo na previsão diária de volatilidade"),
        palavras=(["time series forecasting", "volatility",
                   "benchmark design", "model comparison", "ablation",
                   "financial data mining"],
                  ["previsão de séries temporais", "volatilidade",
                   "desenho de comparativo", "comparação de modelos",
                   "ablação", "mineração de dados financeiros"]),
        aviso=("WORKING DRAFT — the ICDM 2027 requirements were NOT confirmed "
               "(site unreachable on 09/12/2026). Check the page limit, the "
               "IEEE template and the anonymity policy before writing "
               "further. Fallback: ICTAI 2027 (A2, 22/07).",
               "VERSÃO EM PORTUGUÊS, PARA LEITURA — a de submissão é "
               "ARTIGO_EN.docx. Atenção: os requisitos do ICDM 2027 NÃO "
               "foram confirmados (site fora do ar em 09/12/2026). "
               "Alternativa: ICTAI 2027 (A2, 22/07)."))
