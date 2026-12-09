# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O RANLP 2027 — tema 4, o sentimento acrescenta poder preditivo?
#
#   Veículo: 16th International Conference on Recent Advances in Natural
#   Language Processing, Varna, 06–08/09/2027. Qualis A2.
#   Ciclo 1: resumo 15/03/2027, artigo 25/03/2027, notificação 01/05/2027.
#   Regular paper, até 8 páginas; referências NÃO contam no limite.
#
#   ESTRUTURA APRENDIDA DE UM ARTIGO PUBLICADO NO RANLP 2025 — "Evaluating
#   Large Language Models on Multiword Expressions in Multilingual and
#   Code-Switched Contexts" (Laureano De Leon et al., pp. 644–653):
#     · Introdução com subseção explícita "1.1 Contributions"
#     · Related work curto
#     · Datasets separado de Experimental Setup
#     · Results and Discussion com subseção de Error Analysis
#     · Conclusion curta e Limitations SEM numeração, depois dela
#     · Primeira pessoa do plural, usada com parcimônia
#   Adotamos esse esqueleto.
#
#   Todo número vem de CVM/dados/prophet_vs_garch_svm_xgboost.json.
#
#   Saída: Artigo_RANLP2027/ARTIGO.docx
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
ARMS = list(P["papeis"][PAP[0]]["direcao"]["arms"])
N_TESTES = len(PAP) * len(ARMS)
LIM = 0.05 / N_TESTES
N_TESTE = P["papeis"][PAP[0]]["direcao"]["n_teste"]

TODOS_P = [P["papeis"][t]["direcao"]["arms"][a]["p_vs_majoritaria"]
           for t in PAP for a in ARMS]
BRUTOS = sum(1 for p in TODOS_P if p < 0.05)
PASSAM = sum(1 for p in TODOS_P if p < LIM)

DELTAS = []
for t in PAP:
    a = P["papeis"][t]["direcao"]["arms"]
    for mod in ["SVM", "XGBoost"]:
        DELTAS.append((a[f"{mod} (preço+CVM)"]["acuracia"]
                       - a[f"{mod} (preço)"]["acuracia"]) * 100)
N_POS = sum(1 for d in DELTAS if d > 0)
MEDIA_D = sum(DELTAS) / len(DELTAS)

MCN = [P["papeis"][t]["direcao"]["mcnemar"]["CVM ajuda o Prophet na direção?"]
       for t in PAP]
MCN_SIG = sum(1 for m in MCN if m["p"] < 0.05)


def main():
    d = X.novo()
    X.aviso(d, "VERSÃO DE TRABALHO — o template do RANLP 2027 será divulgado "
               "no 2º call, esperado para dezembro de 2026. Transportar, "
               "conferir anonimato e remover este aviso antes de submeter.")

    X.titulo(d, "Does Disclosure Sentiment Add Predictive Power to Daily "
                "Direction? A Negative Result on Ten Brazilian Stocks")
    X.anonimo(d)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "Abstract")
    X.texto(d,
        f"A recurring claim in financial NLP is that sentiment extracted from "
        f"text improves the prediction of price direction. The claim is "
        f"usually supported by a gain over a price-only baseline on a single "
        f"asset, without correction for the number of comparisons performed. "
        f"We test it under conditions designed to make a positive result "
        f"hard to manufacture: {len(PAP)} Brazilian stocks, a chronological "
        f"split, {N_TESTE} out-of-sample sessions per asset, two classical "
        f"learners and one additive forecasting model, each with and without "
        f"a sentiment feature derived from mandatory corporate disclosures. "
        f"Of the {N_TESTES} resulting tests against each asset's own majority "
        f"class, {BRUTOS} are significant at the nominal five per cent level "
        f"— about three would be expected by chance — and **{PASSAM} survive "
        f"Bonferroni correction**. Sentiment improves accuracy in {N_POS} of "
        f"{len(DELTAS)} paired comparisons, a mean effect of "
        f"{MEDIA_D:+.3f} percentage points, which is the signature of a coin "
        f"toss. Paired McNemar tests agree. We report four attempts to "
        f"concentrate the signal where theory says it should be, all of which "
        f"failed, and we argue that a negative result of this kind is "
        f"informative precisely because the search for the effect was "
        f"honest.", recuo=False)

    X.palavras_chave(d, [
        "financial NLP", "sentiment analysis", "negative results",
        "multiple comparisons", "stock direction prediction", "Portuguese"])

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "1  Introduction")
    X.texto(d,
        "The idea that text carries information about future prices is old "
        "and intuitively appealing, and the NLP literature has supplied a "
        "steady stream of apparent confirmations. The typical study extracts "
        "a sentiment signal from news or filings, adds it to a model that "
        "already uses price history, and reports an improvement in the "
        "accuracy of next-day direction.", recuo=False)

    X.texto(d,
        "Three features of that design should give pause. The comparison is "
        "often made against a weak baseline rather than against the asset's "
        "own majority class, which in daily equity data is rarely fifty per "
        "cent. The evaluation is often performed on one asset, so the "
        "finding cannot be distinguished from asset-specific luck. And when "
        "several model variants are tried, the resulting multiplicity is "
        "seldom corrected, even though the number of comparisons is often "
        "large enough that a nominally significant result is expected by "
        "chance.")

    X.texto(d,
        "We do not claim these are universal flaws. We claim that a test "
        "designed to avoid all three is worth running, and that its outcome "
        "is worth reporting whichever way it falls. In our case it falls "
        "against the hypothesis.")

    X.secao(d, "1.1  Contributions", nivel=2)
    for item in [
        f"**A negative result established under correction.** Across "
        f"{N_TESTES} tests we find {PASSAM} significant effects after "
        f"Bonferroni, against {BRUTOS} before it.",
        f"**A paired analysis** that isolates the sentiment feature: the same "
        f"model, the same sessions, with and without. The effect is "
        f"{MEDIA_D:+.3f} percentage points on average and improves "
        f"{N_POS} of {len(DELTAS)} comparisons.",
        "**Four documented attempts to rescue the effect**, reported "
        "including the ones that failed, on the view that a null is credible "
        "only in proportion to the effort made against it.",
    ]:
        X.marcador(d, item)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "2  Related Work")
    X.texto(d,
        "Textual sentiment in finance is surveyed by Kearney and Liu (2014). "
        "The domain-specificity of financial language was established by "
        "Loughran and McDonald (2011), whose lexicon remains a standard "
        "reference, and the supervised line of work begins with resources "
        "such as the Financial PhraseBank of Malo et al. (2014). Pre-trained "
        "domain models followed: Araci (2019) introduced FinBERT, and Huang "
        "et al. (2023) extended the approach to information extraction from "
        "financial text.", recuo=False)

    X.texto(d,
        "Positive results are plentiful. Bollen et al. (2011) is the "
        "best-known early example, reporting high directional accuracy from "
        "social-media mood; it was later shown that the headline figure "
        "rested on a very small number of evaluation days, and subsequent "
        "replication attempts were unable to reproduce it. We mention the "
        "case not to dismiss the literature but because it illustrates the "
        "two failure modes we are trying to avoid: a small evaluation window "
        "and an uncorrected comparison.")

    X.texto(d,
        "Negative and replication results remain scarce in this subfield, "
        "which creates an obvious selection problem: if only improvements "
        "are published, the published record overstates the effect. Our "
        "contribution is of that under-supplied kind.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "3  Data")
    X.secao(d, "3.1  Assets and period", nivel=2)
    X.texto(d,
        f"We use {len(PAP)} of the most heavily traded stocks on the "
        f"Brazilian exchange: {', '.join(PAP)}. Each asset is evaluated on "
        f"{N_TESTE} out-of-sample sessions, which is the test portion of a "
        f"chronological 60/15/25 split. The split is a single cut in time, "
        f"not a rolling window: the test period is the most recent block and "
        f"is consulted once.", recuo=False)

    X.secao(d, "3.2  The sentiment feature", nivel=2)
    X.texto(d,
        "The textual source is the stream of mandatory disclosures filed by "
        "listed companies with the Brazilian securities regulator. We chose "
        "it over press coverage deliberately: filings are official, they are "
        "timestamped by the regulator, and their authorship is unambiguous, "
        "which removes several sources of noise that complicate news-based "
        "studies.", recuo=False)

    X.texto(d,
        "Sentiment is extracted with a published Portuguese financial "
        "classifier and aggregated to the session that could first react to "
        "the filing. Filings released after the close are therefore assigned "
        "to the following session, not to the one that had already ended. "
        "This attribution is itself non-trivial and we treat it as part of "
        "the data construction rather than as a detail.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "4  Experimental Setup")
    X.secao(d, "4.1  Models and arms", nivel=2)
    X.texto(d,
        f"Each asset is modelled by {len(ARMS)} arms: a support vector "
        f"machine and a gradient-boosted tree ensemble, each with price "
        f"features alone and with price plus sentiment; and an additive "
        f"forecasting model in the same two configurations. All "
        f"hyperparameters are fixed once on the training and validation "
        f"portions and never revisited on the test block.", recuo=False)

    X.secao(d, "4.2  Baseline", nivel=2)
    X.texto(d,
        "The baseline is each asset's own majority class on the test block, "
        "not fifty per cent. This matters: in daily equity data the majority "
        "class typically sits a little above one half, and a model that "
        "beats fifty per cent while losing to the majority class has learned "
        "nothing useful. Using the weaker baseline is one of the ways a null "
        "becomes a positive.", recuo=False)

    X.secao(d, "4.3  Correction for multiplicity", nivel=2)
    X.texto(d,
        f"{len(PAP)} assets times {len(ARMS)} arms gives {N_TESTES} tests "
        f"against the majority class. At the nominal five per cent level, "
        f"roughly {N_TESTES * 0.05:.0f} would be expected to pass by chance. "
        f"We therefore require p < {LIM:.6f}. We also report paired McNemar "
        f"tests, which compare the two configurations of the same model on "
        f"the same sessions and use only the sessions on which they disagree.",
        recuo=False)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "5  Results and Discussion")
    X.secao(d, "5.1  Accuracy tracks the majority class", nivel=2)
    X.figura(d, FIG / "fig1_accuracy.png", 13.0)
    X.legenda(d, "**Figure 1:** Out-of-sample accuracy of each arm against "
                 "each asset's own majority class (dashed). The arms cluster "
                 "around the baseline without a visible separation between "
                 "the configurations with and without sentiment.")

    X.texto(d,
        "No arm departs from the baseline in a way the eye can detect, and "
        "the arms with sentiment are not systematically above those without. "
        "The pattern is the same across assets.", recuo=False)

    X.secao(d, "5.2  No test survives correction", nivel=2)
    X.figura(d, FIG / "fig2_pvalues.png", 12.5)
    X.legenda(d, f"**Figure 2:** The {N_TESTES} tests against the majority "
                 f"class, sorted. {BRUTOS} fall below the nominal 0.05 "
                 f"threshold; {PASSAM} fall below the corrected threshold of "
                 f"{LIM:.6f}.")

    X.texto(d,
        f"{BRUTOS} of {N_TESTES} tests are significant at the nominal level. "
        f"That count is close to what multiplicity alone would produce, and "
        f"**none of them survives the corrected threshold**. We note that a "
        f"paper reporting only the best of these {N_TESTES} arms could have "
        f"presented a nominally significant improvement without saying "
        f"anything false, which is exactly why the correction matters.",
        recuo=False)

    X.secao(d, "5.3  The paired comparison is a coin toss", nivel=2)
    X.figura(d, FIG / "fig3_sentiment_effect.png", 13.2)
    X.legenda(d, f"**Figure 3:** Accuracy gain from adding sentiment, by "
                 f"asset and learner. Sentiment improves {N_POS} of "
                 f"{len(DELTAS)} comparisons; the mean effect is "
                 f"{MEDIA_D:+.3f} percentage points.")

    X.tabela(d, ["Quantity", "Value"],
        [["Tests performed", f"{N_TESTES}"],
         ["Significant at nominal 0.05", f"{BRUTOS}"],
         ["Expected by chance at 0.05", f"≈ {N_TESTES * 0.05:.0f}"],
         ["Bonferroni threshold", f"{LIM:.6f}"],
         ["Significant after correction", f"{PASSAM}"],
         ["Paired comparisons improved by sentiment",
          f"{N_POS} of {len(DELTAS)}"],
         ["Mean accuracy gain", f"{MEDIA_D:+.3f} pp"],
         ["Range of accuracy gain",
          f"{min(DELTAS):+.2f} to {max(DELTAS):+.2f} pp"],
         ["McNemar tests significant at 0.05",
          f"{MCN_SIG} of {len(MCN)}"]],
        destaque=[4, 5])
    X.legenda(d, f"**Table 1:** Summary of the evidence. **Scope:** "
                 f"{len(PAP)} Brazilian stocks, {N_TESTE} out-of-sample "
                 f"sessions each, chronological 60/15/25 split.")

    X.texto(d,
        f"Improving {N_POS} of {len(DELTAS)} comparisons is what one expects "
        f"from a feature with no information: the distribution of outcomes is "
        f"indistinguishable from random assignment. The mean effect, "
        f"{MEDIA_D:+.3f} percentage points, is negative and negligible, and "
        f"the paired McNemar tests agree, with {MCN_SIG} of {len(MCN)} "
        f"significant at the nominal level.")

    X.secao(d, "5.4  Four attempts to rescue the effect", nivel=2)
    X.texto(d,
        "A null is only as credible as the effort made to overturn it. We "
        "report four attempts, in the order we made them, all of which "
        "failed.", recuo=False)

    for a in [
        "**Restricting to days with a filing.** If sentiment matters only "
        "when there is something to be sentimental about, the signal should "
        "concentrate on event days. It does not.",
        "**Restricting to the stronger filing category.** The regulator "
        "distinguishes a more consequential class of disclosure, and that "
        "class does move volatility measurably. It does not move direction.",
        "**Weighting by classifier confidence.** If low-confidence labels "
        "are noise, down-weighting them should sharpen the signal. It made "
        "the result marginally worse.",
        "**De-meaning the sentiment series.** The classifier carries a known "
        "polarity bias, so the raw signal is nearly constant. Removing a "
        "rolling mean fixes the degeneracy and produces a usable series — "
        "but not a predictive one.",
    ]:
        X.marcador(d, a)

    X.texto(d,
        "We consider the fourth attempt the most informative. It shows that "
        "the null is not an artefact of a degenerate feature: after the "
        "feature is repaired, it still carries nothing about direction.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "6  Conclusion")
    X.texto(d,
        f"Under a chronological protocol, with each asset's own majority "
        f"class as the baseline and correction for {N_TESTES} comparisons, "
        f"sentiment extracted from mandatory disclosures does not improve "
        f"the prediction of daily price direction for any of {len(PAP)} "
        f"Brazilian stocks. The effect is {MEDIA_D:+.3f} percentage points "
        f"on average and improves {N_POS} of {len(DELTAS)} paired "
        f"comparisons.", recuo=False)

    X.texto(d,
        "We do not conclude that financial text is uninformative. We "
        "conclude that, for this channel and this horizon, the improvement "
        "that the literature leads one to expect is not there — and that a "
        "design without a proper baseline or without correction for "
        "multiplicity would have been capable of reporting one.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "Limitations")
    X.texto(d,
        "**One market and one language.** All assets trade on a single "
        "exchange and all filings are in Portuguese. The classifier is "
        "specific to that language, and its quality bounds what the feature "
        "can carry.", recuo=False)
    X.texto(d,
        "**Daily horizon only.** We test next-session direction. A reaction "
        "that resolves within minutes of the opening auction would be "
        "invisible to this design, and part of the literature reports "
        "effects at exactly that resolution.")
    X.texto(d,
        "**Direction only.** We make no claim about magnitude. In the same "
        "data, disclosure does move volatility measurably; the null reported "
        "here is specific to the directional channel.")
    X.texto(d,
        "**One sentiment model.** A different classifier, or a large "
        "language model prompted for the task, might extract a signal this "
        "one misses. Our design cannot exclude that, and we regard it as the "
        "most promising objection to the result.")
    X.texto(d,
        "**Bonferroni is conservative.** A procedure controlling the false "
        "discovery rate would be more permissive. It would not change the "
        "conclusion, since the paired analysis is null independently of any "
        "threshold.")

    # ══════════════════════════════════════════════════════════════════════
    X.referencias(d, [
        "Dogu Araci. 2019. FinBERT: financial sentiment analysis with "
        "pre-trained language models. arXiv:1908.10063.",

        "Johan Bollen, Huina Mao, and Xiaojun Zeng. 2011. Twitter mood "
        "predicts the stock market. Journal of Computational Science, "
        "2(1):1–8.",

        "Tianqi Chen and Carlos Guestrin. 2016. XGBoost: a scalable tree "
        "boosting system. In Proceedings of KDD, pages 785–794.",

        "Corinna Cortes and Vladimir Vapnik. 1995. Support-vector networks. "
        "Machine Learning, 20(3):273–297.",

        "Eugene F. Fama. 1970. Efficient capital markets: a review of theory "
        "and empirical work. The Journal of Finance, 25(2):383–417.",

        "Allen H. Huang, Hui Wang, and Yi Yang. 2023. FinBERT: a large "
        "language model for extracting information from financial text. "
        "Contemporary Accounting Research, 40(2):806–841.",

        "Colm Kearney and Sha Liu. 2014. Textual sentiment in finance: a "
        "survey of methods and models. International Review of Financial "
        "Analysis, 33:171–185.",

        "Tim Loughran and Bill McDonald. 2011. When is a liability not a "
        "liability? Textual analysis, dictionaries, and 10-Ks. The Journal "
        "of Finance, 66(1):35–65.",

        "Pekka Malo, Ankur Sinha, Pekka Korhonen, Jyrki Wallenius, and Pyry "
        "Takala. 2014. Good debt or bad debt: detecting semantic "
        "orientations in economic texts. Journal of the Association for "
        "Information Science and Technology, 65(4):782–796.",

        "Lucas Leme Santos, Reinaldo A. C. Bianchi, and Anna H. R. Costa. "
        "2023. FinBERT-PT-BR: análise de sentimentos de textos em português "
        "do mercado financeiro. In Anais do II BWAIF, pages 144–155. SBC.",
    ])

    d.save(AQUI / "ARTIGO.docx")
    print("  [OK] Artigo_RANLP2027/ARTIGO.docx")


if __name__ == "__main__":
    main()
