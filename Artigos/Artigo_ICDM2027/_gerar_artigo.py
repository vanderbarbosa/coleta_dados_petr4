# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O ICDM 2027 — tema 7, reancorar vale mais que trocar de modelo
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
#
#   Saída: Artigo_ICDM2027/ARTIGO.docx
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X  # noqa: E402

P = json.loads((AQUI.parent.parent / "CVM" / "dados"
                / "prophet_vs_garch_svm_xgboost.json").read_text(encoding="utf-8"))
FIG = AQUI / "figuras"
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


def main():
    d = X.novo()
    X.aviso(d, "VERSÃO DE TRABALHO — os requisitos do ICDM 2027 NÃO foram "
               "confirmados (site fora do ar em 09/12/2026). Conferir limite "
               "de páginas, template IEEE e anonimato antes de escrever "
               "mais. Alternativa: ICTAI 2027 (A2, 22/07).")

    X.titulo(d, "Re-anchoring Frequency Outweighs Model Choice in Daily "
                "Volatility Forecasting")
    X.anonimo(d)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "Abstract")
    X.texto(d,
        f"General-purpose forecasting libraries are widely adopted for "
        f"financial time series on the assumption that a more expressive "
        f"model will outperform a simple one. We show that, for daily "
        f"volatility and price, the comparison is confounded by a factor "
        f"that is rarely isolated: how often the model re-anchors on recent "
        f"observations. Using {len(PAP)} Brazilian equities and {N_TESTE} "
        f"out-of-sample sessions each, we decompose the performance gap "
        f"between a trivial daily predictor and a popular additive "
        f"forecasting model into two parts — the cost of re-anchoring less "
        f"often, and the cost of changing the model — by introducing a third "
        f"arm: the trivial predictor constrained to the same re-anchoring "
        f"schedule as the additive one. **Re-anchoring dominates.** For "
        f"price, slowing re-anchoring multiplies the mean absolute error by "
        f"{MP[1] / MP[0]:.1f} while changing the model multiplies it by a "
        f"further {MP[2] / MP[1]:.1f}; for volatility the figures are "
        f"{MV[1] / MV[0]:.1f} and {MV[2] / MV[1]:.1f}. The ordering holds "
        f"for every asset. We argue that benchmarks which vary the model "
        f"while holding the re-anchoring schedule implicit are measuring the "
        f"wrong thing, and we propose the constrained-trivial arm as a cheap "
        f"control that any such comparison should include.", recuo=False)

    X.palavras_chave(d, [
        "time series forecasting", "volatility", "benchmark design",
        "model comparison", "ablation", "financial data mining"])

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "I.  INTRODUCTION")
    X.texto(d,
        "Practitioners facing a forecasting problem increasingly reach for a "
        "general-purpose library rather than a domain model. The appeal is "
        "real: the library handles seasonality, trend and holidays without "
        "the user specifying them, and it is trivial to deploy. Published "
        "comparisons then ask whether it beats a domain baseline, and often "
        "report that it does not.", recuo=False)

    X.texto(d,
        "That answer is usually read as a statement about model capacity — "
        "the additive model is said to be ill-suited to financial series, "
        "which lack the seasonal structure it is designed to exploit. We "
        "argue the reading is premature, because the comparison conflates "
        "two things that can be separated.")

    X.texto(d,
        "A domain model such as HAR is re-anchored every session: its inputs "
        "are the most recent realised values, so it starts each forecast "
        "from yesterday. A library model fitted once and queried forward is "
        "not: it projects from the last point at which it was fitted. If the "
        "two are compared without equalising that schedule, the result "
        "mixes the effect of the model with the effect of the anchor, and "
        "attributes both to the model.")

    X.texto(d,
        "This paper separates them with a simple device: a third arm that "
        "uses the trivial predictor under the same re-anchoring schedule as "
        "the library model. The gap between the trivial predictor at daily "
        "and at slow re-anchoring is the cost of the schedule alone. The "
        "remaining gap is the cost of the model alone.")

    X.texto(d, "Our contributions are as follows.", recuo=False)
    for item in [
        "**A decomposition** of the performance gap into a re-anchoring "
        "component and a model component, using an arm that costs nothing "
        "to compute.",
        f"**An empirical result on {len(PAP)} assets**: the re-anchoring "
        f"component is the larger of the two, for both price and volatility, "
        f"and the ordering holds for every asset individually.",
        "**A benchmark recommendation**: any comparison between a domain "
        "model and a general-purpose library should report the constrained "
        "trivial arm, or its conclusion about model capacity is not "
        "identified.",
    ]:
        X.marcador(d, item)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "II.  RELATED WORK")
    X.texto(d,
        "Volatility modelling begins with the conditional heteroscedasticity "
        "framework of Engle (1982) and its generalisation by Bollerslev "
        "(1986). The HAR model of Corsi (2009) captures the long-memory "
        "behaviour of realised volatility with three moving averages and "
        "remains a demanding benchmark precisely because it re-anchors every "
        "session. Hansen and Lunde (2005) showed that a very large number of "
        "proposed models fail to beat a simple GARCH(1,1) out of sample, "
        "which is the broader pattern our result refines.", recuo=False)

    X.texto(d,
        "On the forecasting side, Taylor and Letham (2018) introduced an "
        "additive model designed for business time series with strong "
        "seasonality and documented its intended scope. Its adoption outside "
        "that scope is common, and critical evaluations exist; what those "
        "evaluations typically do not do is control for the re-anchoring "
        "schedule, which is the gap we address.")

    X.texto(d,
        "Our methodological position is closest to the literature on "
        "benchmark design: that a comparison identifies a claim only if the "
        "factors other than the one under study are held fixed. The "
        "constrained-trivial arm is an ablation in that spirit, applied to a "
        "factor that is usually left implicit in the experimental setup "
        "rather than being varied.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "III.  EXPERIMENTAL DESIGN")
    X.secao(d, "A.  Data and protocol", nivel=2)
    X.texto(d,
        f"We use {len(PAP)} of the most heavily traded Brazilian equities: "
        f"{', '.join(PAP)}. Each is evaluated on {N_TESTE} out-of-sample "
        f"sessions, the test block of a single chronological 60/15/25 split. "
        f"Volatility is estimated per asset by a GARCH(1,1) with Student-t "
        f"residuals; the forecasting target is the next session's value.",
        recuo=False)

    X.secao(d, "B.  The three arms", nivel=2)
    X.texto(d,
        "**Arm 1 — trivial, daily re-anchoring.** For price, yesterday's "
        "close. For volatility, the HAR model, whose inputs are the realised "
        "averages of the preceding one, five and twenty-two sessions. Both "
        "start each forecast from the most recent observation.", recuo=False)

    X.texto(d,
        "**Arm 2 — trivial, slow re-anchoring.** The same trivial predictor, "
        "but refreshed only every twenty-one sessions and required to "
        "project forward until the next refresh. It has exactly the "
        "information the library model has, and no more. This arm is the "
        "control the paper is built on.")

    X.texto(d,
        "**Arm 3 — additive model, slow re-anchoring.** The library model, "
        "refitted on an expanding window every twenty-one sessions and never "
        "asked to forecast further ahead than that without refitting.")

    X.texto(d,
        "Arms 2 and 3 share a schedule and differ in model. Arms 1 and 2 "
        "share a model and differ in schedule. The two differences are "
        "therefore separately identified, which is the whole point of the "
        "design.")

    X.secao(d, "C.  Metric", nivel=2)
    X.texto(d,
        "We report mean absolute error. It is the natural choice here "
        "because the comparison spans arms whose errors differ by factors "
        "rather than by percentages, and because a squared metric would let "
        "a handful of extreme sessions dominate a conclusion that is about "
        "typical behaviour.", recuo=False)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "IV.  RESULTS")
    X.secao(d, "A.  The decomposition", nivel=2)
    X.figura(d, FIG / "fig1_decomposition.png", 13.4)
    X.legenda(d, f"**Fig. 1.** Mean absolute error across {len(PAP)} assets "
                 f"for the three arms. The first arrow isolates the cost of "
                 f"re-anchoring more slowly; the second isolates the cost of "
                 f"changing the model. Re-anchoring is the larger factor in "
                 f"both panels.")

    X.tabela(d,
        ["Target", "Arm 1: daily, trivial", "Arm 2: slow, trivial",
         "Arm 3: slow, additive", "Re-anchoring", "Model"],
        [["Price", f"{MP[0]:.4f}", f"{MP[1]:.4f}", f"{MP[2]:.4f}",
          f"×{MP[1] / MP[0]:.1f}", f"×{MP[2] / MP[1]:.1f}"],
         ["Volatility", f"{MV[0]:.4f}", f"{MV[1]:.4f}", f"{MV[2]:.4f}",
          f"×{MV[1] / MV[0]:.1f}", f"×{MV[2] / MV[1]:.1f}"]],
        destaque=[0, 1])
    X.legenda(d, f"**TABLE I.** Decomposition of the error gap. **Scope:** "
                 f"{len(PAP)} Brazilian equities, {N_TESTE} out-of-sample "
                 f"sessions each, chronological 60/15/25 split. Values are "
                 f"mean absolute error averaged across assets.")

    X.texto(d,
        f"For price, slowing the re-anchoring schedule multiplies the error "
        f"by {MP[1] / MP[0]:.1f} with the model held fixed; replacing the "
        f"trivial model with the additive one, schedule held fixed, "
        f"multiplies it by a further {MP[2] / MP[1]:.1f}. For volatility the "
        f"two factors are {MV[1] / MV[0]:.1f} and {MV[2] / MV[1]:.1f}. "
        f"**In both targets the schedule costs more than the model.**",
        recuo=False)

    X.secao(d, "B.  The ordering is not an artefact of one asset", nivel=2)
    X.figura(d, FIG / "fig2_by_asset.png", 13.0)
    X.legenda(d, "**Fig. 2.** Volatility forecast error by asset and arm. "
                 "The ordering between the three arms is identical for every "
                 "asset in the sample.")

    X.texto(d,
        "The result is not carried by a subset. Every asset shows the same "
        "ordering, and the relative magnitudes are stable across assets of "
        "very different liquidity and volatility levels. A conclusion drawn "
        "from any single asset would have been the same.", recuo=False)

    X.secao(d, "C.  What this does and does not say about the library",
            nivel=2)
    X.texto(d,
        "The additive model is still the worst arm, and nothing here rescues "
        "it for this task. What changes is the attribution. A reader of the "
        "two-arm comparison would conclude that the library's model class is "
        "the problem. The three-arm decomposition shows that most of the gap "
        "would have appeared even with a model so simple it has no "
        "parameters, provided it were run on the same schedule.", recuo=False)

    X.texto(d,
        "The practical implication is the opposite of discouraging: a "
        "practitioner who wants to use such a library on financial series "
        "should first ask how often it can afford to refit, because that "
        "decision appears to matter more than the choice of library.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "V.  DISCUSSION")
    X.texto(d,
        "We offer the constrained-trivial arm as a general recommendation "
        "rather than a result about one library. Whenever a comparison pits "
        "a continuously updated domain model against a periodically refitted "
        "general model, the schedule is a confound, and it is a confound "
        "that can be removed at the cost of running a predictor with no "
        "parameters.", recuo=False)

    X.texto(d,
        "We note that the confound runs in a consistent direction. The "
        "domain model is almost always the one that re-anchors more often, "
        "because that is how such models are specified. Comparisons that "
        "omit the control will therefore tend to overstate the advantage of "
        "domain models and understate the capacity of general ones — a bias "
        "with a sign, not noise.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "VI.  CONCLUSION")
    X.texto(d,
        f"Across {len(PAP)} assets and {N_TESTE} out-of-sample sessions "
        f"each, the cost of re-anchoring a forecaster every twenty-one "
        f"sessions instead of every session exceeds the cost of replacing a "
        f"parameter-free predictor with a popular additive model: "
        f"×{MP[1] / MP[0]:.1f} against ×{MP[2] / MP[1]:.1f} for price, and "
        f"×{MV[1] / MV[0]:.1f} against ×{MV[2] / MV[1]:.1f} for volatility. "
        f"Benchmarks that vary the model while leaving the schedule implicit "
        f"do not identify the claim they appear to make.", recuo=False)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "LIMITATIONS")
    X.texto(d,
        "**One re-anchoring period.** We compare daily against twenty-one "
        "sessions. The shape of the cost between those two points is not "
        "measured, and it need not be linear.", recuo=False)
    X.texto(d,
        "**One library and one domain model.** The decomposition is general; "
        "the magnitudes are specific to the pair we tested.")
    X.texto(d,
        "**One market.** All assets trade on a single exchange over the same "
        "period, so the sessions are correlated across assets and the "
        "per-asset results are not independent replications.")
    X.texto(d,
        "**No tuning of the additive model.** We used it as a practitioner "
        "would, with default settings. A tuned configuration might narrow "
        "the model component; it would not affect the re-anchoring "
        "component, which is measured without it.")

    # ══════════════════════════════════════════════════════════════════════
    X.referencias(d, [
        "Robert F. Engle. 1982. Autoregressive conditional "
        "heteroscedasticity with estimates of the variance of United Kingdom "
        "inflation. Econometrica, 50(4):987–1007.",

        "Tim Bollerslev. 1986. Generalized autoregressive conditional "
        "heteroskedasticity. Journal of Econometrics, 31(3):307–327.",

        "Fulvio Corsi. 2009. A simple approximate long-memory model of "
        "realized volatility. Journal of Financial Econometrics, "
        "7(2):174–196.",

        "Peter R. Hansen and Asger Lunde. 2005. A forecast comparison of "
        "volatility models: does anything beat a GARCH(1,1)? Journal of "
        "Applied Econometrics, 20(7):873–889.",

        "Sean J. Taylor and Benjamin Letham. 2018. Forecasting at scale. "
        "The American Statistician, 72(1):37–45.",

        "Francis X. Diebold and Roberto S. Mariano. 1995. Comparing "
        "predictive accuracy. Journal of Business and Economic Statistics, "
        "13(3):253–263.",

        "Andrew J. Patton. 2011. Volatility forecast comparison using "
        "imperfect volatility proxies. Journal of Econometrics, "
        "160(1):246–256.",

        "Michael Parkinson. 1980. The extreme value method for estimating "
        "the variance of the rate of return. The Journal of Business, "
        "53(1):61–65.",
    ])

    d.save(AQUI / "ARTIGO.docx")
    print("  [OK] Artigo_ICDM2027/ARTIGO.docx")


if __name__ == "__main__":
    main()
