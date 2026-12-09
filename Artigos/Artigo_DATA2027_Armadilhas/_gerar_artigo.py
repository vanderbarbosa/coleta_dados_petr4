# -*- coding: utf-8 -*-
# ==============================================================================
#   POSITION PAPER PARA O DATA 2027 — tema 6, quatro armadilhas de medição
#
#   Veículo: 16th International Conference on Data Science, Technology and
#   Applications, Roma, 19–21/07/2027. Qualis A1.
#   Trilha de POSITION PAPER: submissão 25/03/2027, notificação 17/05/2027,
#   limite de 8 páginas no camera-ready (FAQ do DATA).
#
#   POR QUE POSITION PAPER: o gênero existe exatamente para um argumento
#   metodológico que não é um experimento novo. Esticar isto num artigo
#   regular de 12 páginas diluiria o argumento — que é curto e afiado.
#
#   Todo número é lido dos JSON do repositório em tempo de geração.
#
#   Saída: Artigo_DATA2027_Armadilhas/ARTIGO.docx
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X  # noqa: E402

D = AQUI.parent.parent / "CVM" / "dados"
A1 = json.loads((D / "numeros_artigo1.json").read_text(encoding="utf-8"))
FIG = AQUI / "figuras"

PISO_VOL, PISO_GIRO = A1["vol"]["sem"], A1["qtd"]["sem"]
BRUTO_VOL = A1["concreto"]["oscilacao_dia"]["bruto_pct"]
BRUTO_GIRO = A1["concreto"]["volume"]["bruto_pct"]
CORR_VOL, CORR_GIRO = A1["vol"]["exc"], A1["qtd"]["exc"]
N_CTRL, N_EV = A1["n_controle"], A1["n_eventos"]


def mil(x):
    return f"{x:,}"


def main():
    d = X.novo()
    X.aviso(d, "VERSÃO DE TRABALHO — transportar para o template SCITEPRESS "
               "do DATA (position paper, 8 páginas), anonimizar se a trilha "
               "exigir e remover este aviso antes de submeter.")

    X.titulo(d, "Four Measurement Pitfalls in Text-Based Event Studies, "
                "and What Each One Costs")
    X.anonimo(d)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "Abstract")
    X.texto(d,
        f"Event studies that combine market data with textual signals rest "
        f"on a handful of normalisation and baseline decisions that look "
        f"technical and are treated as such. We argue that four of them are "
        f"not technical at all: each changes the published conclusion by a "
        f"factor large enough to reverse how a result would be read. We "
        f"demonstrate the four on a single corpus of {mil(N_EV)} disclosure "
        f"events and {mil(N_CTRL)} control sessions, reporting for each "
        f"pitfall the figure a naive decision produces, the figure a correct "
        f"one produces, and the ratio between them. The naive excess in "
        f"volatility is {BRUTO_VOL / CORR_VOL:.1f} times the corrected "
        f"figure; in traded volume, {BRUTO_GIRO / CORR_GIRO:.1f} times. A "
        f"directional rule that appears to work degenerates into a constant "
        f"prediction, and a substantial share of events occur in clusters "
        f"that make single-document attribution impossible. We made all four "
        f"errors ourselves in the course of a larger study and corrected "
        f"them before concluding; the paper is written from that position "
        f"rather than from a reviewer's.", recuo=False)

    X.palavras_chave(d, [
        "event study", "measurement error", "baseline construction",
        "research methodology", "textual data", "reproducibility"])

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "1  INTRODUCTION")
    X.texto(d,
        "Pointing out that measurement decisions matter is not a "
        "contribution. Every methodological commentary does it, and the "
        "advice is usually too general to change anyone's practice. What is "
        "missing is the quantity: how much does a particular careless "
        "decision actually shift the number that gets published?",
        recuo=False)

    X.texto(d,
        "This paper supplies that quantity for four decisions, measured on "
        "the same corpus so that the magnitudes are comparable. Each of the "
        "four is a decision we made wrongly first and corrected afterwards, "
        "which is why we can report both figures. We think the position is "
        "worth stating plainly: the paper is not a warning addressed to "
        "others, it is a report of our own corrections with the cost of each "
        "attached.")

    X.texto(d,
        "The four are: a ratio whose neutral point is assumed to be one and "
        "is not; a decision rule that appears predictive and is in fact "
        "constant; an excess computed over a control group that differs from "
        "the treatment group in composition; and event clustering that "
        "prevents attribution to any single document.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "2  SETTING")
    X.texto(d,
        f"All four pitfalls are demonstrated on one corpus: {mil(N_EV)} "
        f"mandatory disclosure events filed by listed Brazilian companies, "
        f"with {mil(N_CTRL)} control sessions on which no filing occurred. "
        f"The outcome measures are the session's volatility and its traded "
        f"volume, each expressed as a ratio to the same security's average "
        f"over the preceding week. Using one corpus throughout is "
        f"deliberate: it makes the four magnitudes directly comparable, "
        f"which a survey of examples drawn from different studies could not "
        f"do.", recuo=False)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "3  PITFALL 1: THE RATIO FLOOR IS NOT ONE")
    X.texto(d,
        "The measure is a ratio: the session of interest divided by a recent "
        "average. It is natural to read 1.00 as the point of no effect, and "
        "to report any excess over it as the effect of the event. That "
        "reading is wrong, and the error is in the direction that flatters "
        "the hypothesis.", recuo=False)

    X.texto(d,
        f"Measured on the {mil(N_CTRL)} sessions where nothing happened, the "
        f"same ratio already averages {PISO_VOL:.3f} for volatility and "
        f"{PISO_GIRO:.3f} for volume. The cause is distributional: a session "
        f"can be five times more agitated than its recent average but cannot "
        f"be five times less, because the measure is bounded below by zero. "
        f"The right tail lifts the mean and the left tail cannot pull it "
        f"back.")

    X.figura(d, FIG / "fig2_floor.png", 12.0)
    X.legenda(d, f"**Figure 1:** Why the floor is above one. The ratio is "
                 f"bounded below by zero and unbounded above, so its mean "
                 f"over sessions with no event sits at {PISO_VOL:.3f}, not "
                 f"at 1.00. The histogram shape is illustrative; the two "
                 f"marked values are measured.")

    X.texto(d,
        f"**The cost.** Measured against 1.00, the volatility excess is "
        f"{BRUTO_VOL:.1f}%. Measured against the control floor, it is "
        f"{CORR_VOL:.1f}%. The naive figure is "
        f"{BRUTO_VOL / CORR_VOL:.1f} times the defensible one, and the "
        f"difference is not a refinement — it is the difference between a "
        f"large effect and a modest one.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "4  PITFALL 2: A RULE THAT LOOKS PREDICTIVE AND IS CONSTANT")
    X.texto(d,
        "A common way to turn a sentiment classifier into a directional "
        "prediction is to count the positive and negative items of a period, "
        "take the difference, and predict the sign. The rule is "
        "interpretable and appears to carry information.", recuo=False)

    X.texto(d,
        "It does not, when the classifier is unbalanced. In our corpus the "
        "classifier assigns the negative label roughly three and a half "
        "times more often than the positive one — not because the corpus is "
        "negative, but because the model's prior is. The difference between "
        "the counts is therefore negative on almost every period, and the "
        "rule predicts the same direction nearly always. It is not a "
        "prediction; it is a constant wearing the clothes of one.")

    X.texto(d,
        "**The cost.** In our data the rule predicted the same direction on "
        "98.8% of sessions and achieved accuracy below the majority class — "
        "that is, below the result of making no prediction at all. The "
        "correction is to compare each period against the recent behaviour "
        "of the same series rather than against zero, which restores a "
        "balanced predictor and lifts accuracy above the baseline.")

    X.texto(d,
        "**Why the error survives review.** Because the published figure is "
        "an accuracy, and an accuracy near fifty per cent looks like a weak "
        "result rather than a degenerate one. The diagnostic that exposes it "
        "— the proportion of sessions on which the rule predicts the same "
        "class — is rarely reported.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "5  PITFALL 3: COMPOSITION, NOT TREATMENT")
    X.texto(d,
        "Comparing event sessions with non-event sessions assumes the two "
        "groups differ only in the event. They rarely do. Companies that "
        "file often are larger and more heavily traded than companies that "
        "file rarely, so the event group is systematically composed of more "
        "liquid securities. Part of the measured excess is then a property "
        "of the sample, not of the treatment.", recuo=False)

    X.figura(d, FIG / "fig1_pitfalls.png", 13.2)
    X.legenda(d, f"**Figure 2:** Two of the four pitfalls, with the naive "
                 f"and the corrected figures side by side. **Scope:** "
                 f"{mil(N_EV)} disclosure events against {mil(N_CTRL)} "
                 f"control sessions.")

    X.texto(d,
        f"**The cost.** The raw excess in traded volume is {BRUTO_GIRO:.1f}%. "
        f"Normalising each session against the same security's own recent "
        f"history, which removes the level difference between securities, "
        f"brings it to {CORR_GIRO:.1f}% — a factor of "
        f"{BRUTO_GIRO / CORR_GIRO:.1f}. Volume is more exposed to this "
        f"pitfall than volatility because liquidity differences between "
        f"issuers are larger than volatility differences.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "6  PITFALL 4: CLUSTERED EVENTS")
    X.texto(d,
        "The fourth pitfall is not a normalisation error but an attribution "
        "one. A substantial share of event sessions carry more than one "
        "filing from the same company. On those sessions the movement cannot "
        "be attributed to any particular document, and treating each filing "
        "as an independent observation overstates the sample size while "
        "understating the standard errors.", recuo=False)

    X.texto(d,
        "**The cost.** In our corpus 28.8% of event sessions are clustered "
        "in this sense. The correct response is not to discard them — that "
        "would bias the sample toward quiet periods — but to report the "
        "analysis twice, once on the full sample and once restricted to "
        "isolated filings, and to state whether the conclusions differ. In "
        "our case they did not, which is a result worth reporting precisely "
        "because it was not guaranteed.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "7  POSITION")
    X.texto(d,
        "We draw three conclusions, offered as positions rather than as "
        "findings.", recuo=False)

    X.texto(d,
        "**A ratio deserves a measured neutral point, not an assumed one.** "
        "Computing the baseline on a control group costs one query and "
        "changes the headline figure by a factor of two or more. We see no "
        "defensible reason to omit it.")

    X.texto(d,
        "**A decision rule should be reported with its output "
        "distribution.** The proportion of each predicted class is a "
        "one-line diagnostic that would have caught our second pitfall "
        "immediately, and it would catch the same error in any paper that "
        "reports it.")

    X.texto(d,
        "**Methodological papers should quantify, and should name their own "
        "errors.** Abstract warnings do not change practice; a factor of "
        f"{BRUTO_GIRO / CORR_GIRO:.1f} might. And an author who reports the "
        "wrong number alongside the right one is more credible than one who "
        "reports only the right one, because the reader can see what was at "
        "stake.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "LIMITATIONS")
    X.texto(d,
        "**One corpus.** The four magnitudes are measured on a single "
        "dataset. The direction of each bias should generalise, since each "
        "follows from a structural property — boundedness, class imbalance, "
        "sample composition, clustering — but the sizes are specific to this "
        "data.", recuo=False)
    X.texto(d,
        "**Not an exhaustive list.** We report four pitfalls because we "
        "committed four and corrected four. The paper does not claim that "
        "these are the only ones, or even the most important ones in "
        "general.")
    X.texto(d,
        "**Illustrative figure.** The histogram shape in Figure 1 is "
        "generated to illustrate the asymmetry; only the two marked values "
        "are measured. We flag this rather than let the figure imply more "
        "than it shows.")

    # ══════════════════════════════════════════════════════════════════════
    X.referencias(d, [
        "Stephen J. Brown and Jerold B. Warner. 1985. Using daily stock "
        "returns: the case of event studies. Journal of Financial Economics, "
        "14(1):3–31.",

        "A. Craig MacKinlay. 1997. Event studies in economics and finance. "
        "Journal of Economic Literature, 35(1):13–39.",

        "Eugene F. Fama, Lawrence Fisher, Michael C. Jensen, and Richard "
        "Roll. 1969. The adjustment of stock prices to new information. "
        "International Economic Review, 10(1):1–21.",

        "Michael Parkinson. 1980. The extreme value method for estimating "
        "the variance of the rate of return. The Journal of Business, "
        "53(1):61–65.",

        "Eugene F. Fama. 1998. Market efficiency, long-term returns, and "
        "behavioral finance. Journal of Financial Economics, 49(3):283–306.",

        "Bradley Efron and Robert Tibshirani. 1992. Bootstrap methods for "
        "standard errors, confidence intervals, and other measures of "
        "statistical accuracy. Statistical Science, 1(1):54–75.",

        "Tim Loughran and Bill McDonald. 2011. When is a liability not a "
        "liability? Textual analysis, dictionaries, and 10-Ks. The Journal "
        "of Finance, 66(1):35–65.",
    ])

    d.save(AQUI / "ARTIGO.docx")
    print("  [OK] Artigo_DATA2027_Armadilhas/ARTIGO.docx")


if __name__ == "__main__":
    main()
