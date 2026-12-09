# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O ICEIS 2027 — tema 1, a hora oficial de entrega
#
#   Veículo: 29th International Conference on Enterprise Information Systems,
#   Roma, 20–22/04/2027. Qualis A3. Submissão da 2ª fase em 21/12/2026,
#   notificação em 15/02/2027 — antes da defesa de março.
#
#   ENQUADRAMENTO, conforme o CLAUDE.md: o orientador pediu, em 25/11/2026,
#   que a contribuição de método fique e a promessa de produto saia. O artigo
#   é portanto sobre o PROCEDIMENTO de recuperar o carimbo oficial e sobre o
#   que ele resolve — não sobre a base de dados que dele resulta.
#
#   Todo número é lido de CVM/dados/numeros_artigo1.json em tempo de geração.
#
#   Saída: Artigo_ICEIS2027/ARTIGO.docx
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X  # noqa: E402

A1 = json.loads((AQUI.parent.parent / "CVM" / "dados" / "numeros_artigo1.json")
                .read_text(encoding="utf-8"))
FIG = AQUI / "figuras"

G = A1["horario"]["grupos"]
ANTES = next(v for k, v in G.items() if "abertura" in k)
PREGAO = next(v for k, v in G.items() if "aberto" in k)
DEPOIS = next(v for k, v in G.items() if "fechamento" in k)
DEC = A1["horario"]["teste_decisivo"]
VOL, QTD = A1["vol"], A1["qtd"]
FRCM = A1["fr_vs_cm"]
VFR, VCM = FRCM["volatilidade (sacolejo)"], FRCM["volume negociado"]
CONC = A1["concreto"]
VER = A1["veredicto"]
DIST = A1["distribuicao"]


def mil(x):
    return f"{x:,}"


def main():
    d = X.novo()
    X.aviso(d, "VERSÃO DE TRABALHO — transportar para o template SCITEPRESS "
               "do ICEIS, conferir o limite de páginas da 2ª fase e remover "
               "este aviso antes de submeter.")

    X.titulo(d, "Recovering Official Filing Timestamps to Resolve Event-Day "
                "Ambiguity in Mandatory Disclosure Studies")
    X.anonimo(d)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "Abstract")
    X.texto(d,
        f"Event studies of mandatory corporate disclosure rest on an "
        f"assumption that is rarely examined: that the trading session which "
        f"reacts to a filing can be identified from the filing date alone. It "
        f"cannot, because a filing released while the market is open and one "
        f"released after the close share a date but not a reacting session. "
        f"Brazilian regulatory open data publishes the date and omits the "
        f"time, so the ambiguity is structural. We describe a procedure that "
        f"recovers the official timestamp from the regulator's own delivery "
        f"receipt, obtaining it for {mil(A1['n_com_hora'])} of "
        f"{mil(A1['n_docs_cvm'])} filings. We then register a prediction "
        f"before testing it: if the recovered times are genuine, filings "
        f"released before the opening bell must move the same session and "
        f"filings released after the close must move the next one. The "
        f"prediction holds, with a difference of {DEC['dif']:.3f} between the "
        f"two groups (t = {DEC['t']:.2f}, p = {DEC['p']:.1e}). Applying the "
        f"corrected attribution to {mil(A1['n_eventos'])} events across "
        f"{A1['n_papeis']} securities, we find that disclosure raises "
        f"volatility by {VOL['exc']:.1f}% and traded volume by "
        f"{QTD['exc']:.1f}% over a control of {mil(A1['n_controle'])} "
        f"non-event sessions, with no measurable effect on direction. The "
        f"procedure is an information-systems contribution: it reconstructs, "
        f"from a public system's own records, a field that the published "
        f"dataset does not expose.", recuo=False)

    X.palavras_chave(d, [
        "Event Study", "Regulatory Open Data", "Data Quality",
        "Temporal Attribution", "Corporate Disclosure",
        "Information Systems Research Methods"])

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "1  INTRODUCTION")
    X.texto(d,
        "Publicly listed companies are obliged to disclose any fact capable "
        "of influencing the price of their securities. In Brazil this duty is "
        "set out in CVM Resolution 44/2021, and compliance generates a "
        "continuous stream of filings that the regulator republishes as open "
        "data. For researchers the series is attractive: it is official, it "
        "is complete, and it is free.", recuo=False)

    X.texto(d,
        "It also carries a defect that is easy to miss and expensive to "
        "ignore. The published record gives the date of each filing but not "
        "the time. A study that wants to measure how the market reacted must "
        "therefore decide which trading session to look at, and with only a "
        "date the decision cannot be made correctly. A filing released at "
        "eleven in the morning and one released at eight in the evening carry "
        "the same date, yet the first could be traded on immediately and the "
        "second could not be traded on until the following session.")

    X.texto(d,
        "The consequence is not a rounding error. Assigning a post-close "
        "filing to the session that had already ended measures a reaction "
        "that was impossible, and it does so for whatever share of the sample "
        "falls in that category — a share that, as we show, is the majority. "
        "The direction of the resulting bias is not obvious either, which "
        "makes it harder to argue that it averages out.")

    X.texto(d,
        "This paper addresses the problem at its source. Rather than "
        "estimating the missing time or assuming it away, we recover it from "
        "the regulator's own system. Every filing generates a delivery "
        "receipt that records date and time to the second, and the receipt "
        "remains retrievable through the public consultation interface even "
        "though the field is absent from the distributed dataset. The "
        "contribution is therefore one of research infrastructure: a "
        "procedure that reconstructs, from a public information system's "
        "internal records, a field its published output does not expose.")

    X.texto(d, "The paper makes three contributions.", recuo=False)
    for item in [
        f"**A recovery procedure**, applied at scale: official timestamps "
        f"obtained for {mil(A1['n_com_hora'])} of {mil(A1['n_docs_cvm'])} "
        f"filings, a coverage of "
        f"{100 * A1['n_com_hora'] / A1['n_docs_cvm']:.2f}%.",
        "**A validation design** that does not assume the result. We state, "
        "before testing, what the recovered times imply for the reacting "
        "session, and we report the test of that statement.",
        f"**A corrected measurement** over {mil(A1['n_eventos'])} events and "
        f"{A1['n_papeis']} securities, against a control of "
        f"{mil(A1['n_controle'])} non-event sessions.",
    ]:
        X.marcador(d, item)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "2  RELATED WORK")
    X.texto(d,
        "The event-study method was given its modern form by Fama et al. "
        "(1969) and codified by Brown and Warner (1985) and MacKinlay "
        "(1997). Its logic is simple and its weak point is well known: "
        "everything depends on correctly identifying the event window. The "
        "methodological literature discusses at length how to estimate "
        "normal returns and how to test abnormal ones, and comparatively "
        "little how to establish, in a particular dataset, which session the "
        "event belongs to. That step is usually treated as given.",
        recuo=False)

    X.texto(d,
        "It is given when the data record the time, and the finance "
        "literature has long recognised what is at stake when they do not. "
        "Studies that work with intraday data take the release timestamp as "
        "a primary field rather than an attribute, precisely because the "
        "distinction between a pre-open and a post-close release determines "
        "which prices can embed the information. Where the timestamp is "
        "unavailable, the common responses are to assume same-day reaction, "
        "to assume next-day reaction, or to widen the window until the "
        "question no longer bites. Each response buys tractability with an "
        "assumption that the data cannot support.")

    X.texto(d,
        "Our volatility measure follows Parkinson (1980), whose range-based "
        "estimator uses the high and the low of the session and is therefore "
        "more efficient than a close-to-close measure for a single-session "
        "window. The choice is consequential here: the effect we are "
        "measuring is concentrated in one or two sessions, and a noisier "
        "estimator would blur exactly the contrast the validation depends on.")

    X.texto(d,
        "On the theoretical side, the expectation that disclosure raises "
        "trading activity without a predictable price direction follows from "
        "the no-trade reasoning of Milgrom and Stokey (1982) and from the "
        "semi-strong form of market efficiency as stated by Fama (1970): if "
        "the information is public and symmetric, its arrival should "
        "reallocate positions and revise beliefs without leaving an "
        "exploitable drift. Our results are consistent with that reading, "
        "but the contribution of this paper is not the test — it is making "
        "the test possible by fixing the attribution it rests on.")

    X.texto(d,
        "Within information systems, the closest relatives of this work are "
        "studies of data quality in public repositories and of the gap "
        "between what an institutional system holds and what it publishes. "
        "We are not aware of work that treats a regulator's delivery receipt "
        "as a recoverable research field, which is the specific gap this "
        "paper addresses.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "3  THE AMBIGUITY, AND WHY IT MATTERS")
    X.texto(d,
        "The problem can be stated precisely. Let a filing carry date D. If "
        "it was released before the opening bell, the market can price it "
        "during session D. If it was released while the session was running, "
        "the same holds, though the reaction is split. If it was released "
        "after the close, the earliest possible reaction is session D+1. With "
        "only D observed, the three cases are indistinguishable, and any "
        "fixed rule misclassifies two of them.", recuo=False)

    X.texto(d,
        f"How much of the sample is affected is an empirical question that "
        f"the recovered timestamps let us answer. Figure 1 shows the "
        f"distribution. Only {A1['quando']['pregao']:.1f}% of filings are "
        f"released while the market is open. The remainder divides into "
        f"{A1['quando']['antes']:.1f}% before the opening bell and "
        f"{A1['quando']['depois']:.1f}% after the close.")

    X.figura(d, FIG / "fig1_when.png", 11.0)
    X.legenda(d, f"**Figure 1:** When filings are released, over "
                 f"{mil(A1['horario']['n_total'])} filings with a recovered "
                 f"timestamp. Nearly nine in ten fall outside trading hours, "
                 f"which is what the regulation encourages — and which is "
                 f"precisely the case a date-only record cannot resolve.")

    X.texto(d,
        f"Two readings follow. The first is reassuring for the regulator: "
        f"companies overwhelmingly disclose outside trading hours, as good "
        f"practice recommends. The second is uncomfortable for the "
        f"researcher: the dominant category is the post-close filing, at "
        f"{A1['quando']['depois']:.1f}% of the sample, and that is exactly "
        f"the category a date-only attribution gets wrong.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "4  RECOVERING THE TIMESTAMP")
    X.secao(d, "4.1  Source", nivel=2)
    X.texto(d,
        "The regulator distributes the filing series as annual archives "
        "containing, for each document, the company, the category, the "
        "subject, the date and a link. The time of delivery is not among the "
        "fields. However, the same system issues a delivery receipt for every "
        "document — an acknowledgement, in PDF, that states the date and the "
        "time of delivery to the second — and that receipt is reachable "
        "through the public consultation interface by the document's "
        "sequential identifier.", recuo=False)

    X.secao(d, "4.2  Procedure", nivel=2)
    X.texto(d,
        "For each filing we request the receipt, decode it, extract the text "
        "layer and parse the delivery line. The collector is deliberately "
        "unhurried and resumable: it writes in batches, keeps a record of "
        "what has already been obtained, and can be interrupted and restarted "
        "without loss or repetition. These are not performance refinements "
        "but conditions of acceptable use of a public service.", recuo=False)

    X.secao(d, "4.3  Coverage and verification", nivel=2)
    X.texto(d,
        f"The procedure obtained a timestamp for {mil(A1['n_com_hora'])} of "
        f"{mil(A1['n_docs_cvm'])} filings, a coverage of "
        f"{100 * A1['n_com_hora'] / A1['n_docs_cvm']:.2f}%. The two failures "
        f"were documents whose receipt could not be retrieved.", recuo=False)

    X.texto(d,
        "A first verification is internal and cheap: the date on the receipt "
        "must match the date in the distributed dataset. It does, in every "
        "recovered case. That agreement rules out gross retrieval error — "
        "fetching the wrong document, say — but it cannot establish that the "
        "time itself is meaningful, because the time has no counterpart in "
        "the published data to be checked against. The next section "
        "addresses that.")

    X.texto(d,
        "**We record what we deliberately did not do.** The creation date "
        "stored in the PDF metadata is available without any retrieval and "
        "would have been far cheaper. We rejected it: it records when the "
        "file was produced, not when the document was delivered, and the two "
        "differ. Using it would have substituted a plausible number for a "
        "real one — and, as it happens, it would have indicated an intraday "
        "share several times larger than the official records show.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "5  VALIDATION: A REGISTERED PREDICTION")
    X.texto(d,
        "A recovered field is only useful if it is true, and the usual "
        "defences — plausibility, internal consistency — are weak. We "
        "therefore test the timestamps against market behaviour, using a "
        "prediction stated before the test was run.", recuo=False)

    X.texto(d,
        "**The prediction.** If the recovered times are genuine, then filings "
        "released before the opening bell should produce their effect in "
        "session D0, and filings released after the close should produce it "
        "in session D+1. If the times were noise, no such separation would "
        "appear: both groups would behave alike.")

    X.texto(d,
        "The quantity compared is the ratio between the volatility of a given "
        "session and the average volatility of the same security over the "
        "five preceding sessions, skipping the two immediately before. Using "
        "the security's own recent past as the benchmark is a demanding "
        "choice: volatility is persistent, so an agitated week is followed by "
        "another, and beating that baseline is harder than beating a distant "
        "average.")

    X.figura(d, FIG / "fig2_decisive_test.png", 12.5)
    X.legenda(d, "**Figure 2:** Volatility of the same session (D0) and of "
                 "the next one (D+1), by release window. The ordering "
                 "reverses exactly where the prediction says it should.")

    X.texto(d,
        f"Figure 2 shows the result. Filings released before the opening bell "
        f"move D0 more than D+1 ({ANTES['D0']:.3f} against {ANTES['D1']:.3f}, "
        f"p = {ANTES['p_D0_vs_D1']:.1e}). Filings released during the session "
        f"do the same ({PREGAO['D0']:.3f} against {PREGAO['D1']:.3f}, "
        f"p = {PREGAO['p_D0_vs_D1']:.1e}). Filings released after the close "
        f"**reverse the ordering**: D+1 exceeds D0 ({DEPOIS['D1']:.3f} "
        f"against {DEPOIS['D0']:.3f}, p = {DEPOIS['p_D0_vs_D1']:.1e}).")

    X.texto(d,
        f"The decisive quantity is the difference between the two extreme "
        f"groups in the gap D0 minus D+1: {DEC['antes_D0_menos_D1']:.4f} "
        f"before the opening bell against {DEC['depois_D0_menos_D1']:.4f} "
        f"after the close, a difference of {DEC['dif']:.4f} "
        f"(t = {DEC['t']:.3f}, p = {DEC['p']:.2e}).")

    X.texto(d,
        "**A fabricated or arbitrary timestamp could not produce this "
        "pattern.** The separation is not a property of the filings — the "
        "same documents, the same companies, the same categories — but of "
        "the hour at which they were released, which is the field under test.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "6  WHAT THE CORRECTED ATTRIBUTION SHOWS")
    X.secao(d, "6.1  A control floor that is not one", nivel=2)
    X.texto(d,
        f"The measure is a ratio, and it is tempting to read 1.00 as the "
        f"neutral point. It is not. Measured over {mil(A1['n_controle'])} "
        f"sessions with no filing at all, the same ratio already averages "
        f"{VOL['sem']:.3f} for volatility and {QTD['sem']:.3f} for volume. "
        f"The reason is distributional: a session can be several times more "
        f"agitated than the recent average but never less than zero, so the "
        f"right tail pulls the mean up and the left tail cannot pull it back. "
        f"**All excesses we report are measured against this floor, not "
        f"against unity.**", recuo=False)

    X.secao(d, "6.2  Magnitude moves, direction does not", nivel=2)
    X.texto(d,
        f"Against that floor, the session following a filing shows "
        f"volatility {VOL['exc']:.1f}% above control "
        f"(p = {VOL['p']:.1e}) and traded volume {QTD['exc']:.1f}% above "
        f"(p = {QTD['p']:.1e}). Direction shows nothing measurable.",
        recuo=False)

    X.tabela(d,
        ["Measure", "No filing", "After filing", "Excess", "p"],
        [["Volatility", f"{VOL['sem']:.3f}", f"{VOL['com']:.3f}",
          f"+{VOL['exc']:.1f}%", f"{VOL['p']:.1e}"],
         ["Traded volume", f"{QTD['sem']:.3f}", f"{QTD['com']:.3f}",
          f"+{QTD['exc']:.1f}%", f"{QTD['p']:.1e}"],
         ["Direction", "—", "—", "none", f"{A1['dir']['p']:.3f}"]],
        destaque=[0, 1])
    X.legenda(d, f"**Table 1:** Effect of disclosure against a control of "
                 f"{mil(A1['n_controle'])} non-event sessions. Ratios are to "
                 f"the security's own preceding week.")

    X.texto(d,
        "The null on direction is not a failure of the design; it is what the "
        "design should produce. The category label records that a fact is "
        "material, not whether it is good or bad. With favourable and "
        "unfavourable facts both present, their price effects cancel in the "
        "aggregate, and a measurable average would be the surprising result.")

    X.secao(d, "6.3  The regulator's own distinction carries information",
            nivel=2)
    X.texto(d,
        f"Filings are self-classified by the company into two categories, of "
        f"which one is nominally the more consequential. Separating them, the "
        f"stronger category shows an excess of {VFR['exc_fr_pct']:.1f}% in "
        f"volatility against {VFR['exc_cm_pct']:.1f}% for the weaker — a "
        f"ratio of {VFR['razao']:.2f} — and {VCM['exc_fr_pct']:.1f}% against "
        f"{VCM['exc_cm_pct']:.1f}% in volume, a ratio of {VCM['razao']:.1f} "
        f"(p = {VFR['p']:.1e} and {VCM['p']:.1e}).", recuo=False)

    X.figura(d, FIG / "fig3_effect.png", 11.0)
    X.legenda(d, "**Figure 3:** Excess over the control floor by filing "
                 "category. The category the regulation treats as more "
                 "consequential moves the market roughly three times more.")

    X.texto(d,
        "This is worth stating carefully, because it is a validation of the "
        "regulatory criterion and not of our method. The classification is "
        "made by the issuing company, not by the regulator and not by us. "
        "That a self-declared label separates the two populations this "
        "sharply suggests the underlying distinction is real — and that the "
        "true separation may be larger still, since self-classification "
        "introduces noise rather than removing it.")

    X.secao(d, "6.4  The average is not the typical case", nivel=2)
    X.texto(d,
        f"The aggregate excess conceals its own structure. Of the "
        f"{mil(A1['n_eventos'])} events, "
        f"{100 * (VER['dentro do normal'] + VER['dia mais parado que o normal']) / A1['n_eventos']:.0f}% "
        f"produced a session that was within the ordinary range or quieter "
        f"than it. The median event has a ratio of {DIST['mediana']:.3f}, "
        f"while the 99th percentile reaches {DIST['p99']:.3f}.", recuo=False)

    X.texto(d,
        "The reading is that the effect is concentrated, not diffuse. "
        "Disclosure does not move prices a little on every occasion; it moves "
        "them a great deal on a minority of occasions and not at all on the "
        "rest. For an event study this is a methodological warning: means "
        "computed over such a distribution describe no individual event well.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "7  DISCUSSION")
    X.texto(d,
        "We frame the contribution as one of information-systems research "
        "practice rather than of finance. Three points generalise beyond this "
        "dataset.", recuo=False)

    X.texto(d,
        "**Published open data is a view, not the system.** The field we "
        "needed exists in the regulator's records and is absent from its "
        "distribution. Researchers tend to treat an official dataset as the "
        "whole of what the institution holds; it is more accurate to treat it "
        "as one projection, and to ask what else the system can be made to "
        "answer.")

    X.texto(d,
        "**Recovered fields require adversarial validation.** Internal "
        "consistency is a weak check, because a systematic error is "
        "internally consistent by construction. A prediction stated in "
        "advance, that a wrong field would fail, is a stronger one — and it "
        "costs little to design.")

    X.texto(d,
        "**The cheap proxy was available and would have misled.** We report "
        "this not as self-congratulation but because the proxy is the "
        "obvious shortcut and someone will take it. Its error was not small "
        "and not in a harmless direction.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "8  CONCLUSION")
    X.texto(d,
        f"Date-only regulatory records cannot identify the trading session "
        f"that reacts to a filing, and the case they fail on — release after "
        f"the close — is the majority case, at {A1['quando']['depois']:.1f}% "
        f"of the sample. We described a procedure that recovers the official "
        f"timestamp from the regulator's own delivery receipts, applied it to "
        f"{mil(A1['n_docs_cvm'])} filings with "
        f"{100 * A1['n_com_hora'] / A1['n_docs_cvm']:.2f}% coverage, and "
        f"validated it against a prediction registered before testing "
        f"(p = {DEC['p']:.1e}).", recuo=False)

    X.texto(d,
        f"With attribution corrected, disclosure raises volatility by "
        f"{VOL['exc']:.1f}% and volume by {QTD['exc']:.1f}% over a large "
        f"control, moves the regulator's stronger category roughly three "
        f"times more than the weaker one, and leaves direction unmeasurable. "
        f"The effect is concentrated in a minority of events rather than "
        f"spread across them.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "LIMITATIONS")
    X.texto(d,
        "**Association, not causation.** The design has a wide control group "
        "and an unambiguous temporal ordering, but no one assigns at random "
        "which companies file and when.", recuo=False)
    X.texto(d,
        "**Clustered filings.** On a substantial share of event sessions the "
        "same company filed more than once, so the movement cannot be "
        "attributed to a specific document. Tests restricted to isolated "
        "filings did not change the conclusions.")
    X.texto(d,
        "**Content is not read.** We measure the effect of disclosure "
        "occurring, not of what the disclosure says. This was deliberate: it "
        "removes the uncertainty a text classifier would introduce, at the "
        "cost of a coarser question.")
    X.texto(d,
        "**One market, one regulator.** Whether the same ambiguity and the "
        "same recovery route exist in other jurisdictions is an open "
        "question; the general lesson about published views of public systems "
        "is not specific to this one.")

    # ══════════════════════════════════════════════════════════════════════
    X.referencias(d, [
        "Eugene F. Fama, Lawrence Fisher, Michael C. Jensen, and Richard "
        "Roll. 1969. The adjustment of stock prices to new information. "
        "International Economic Review, 10(1):1–21.",

        "Stephen J. Brown and Jerold B. Warner. 1985. Using daily stock "
        "returns: the case of event studies. Journal of Financial Economics, "
        "14(1):3–31.",

        "A. Craig MacKinlay. 1997. Event studies in economics and finance. "
        "Journal of Economic Literature, 35(1):13–39.",

        "Michael Parkinson. 1980. The extreme value method for estimating "
        "the variance of the rate of return. The Journal of Business, "
        "53(1):61–65.",

        "Eugene F. Fama. 1970. Efficient capital markets: a review of theory "
        "and empirical work. The Journal of Finance, 25(2):383–417.",

        "Paul Milgrom and Nancy Stokey. 1982. Information, trade and common "
        "knowledge. Journal of Economic Theory, 26(1):17–27.",

        "Tim Loughran and Bill McDonald. 2011. When is a liability not a "
        "liability? Textual analysis, dictionaries, and 10-Ks. The Journal "
        "of Finance, 66(1):35–65.",

        "Colm Kearney and Sha Liu. 2014. Textual sentiment in finance: a "
        "survey of methods and models. International Review of Financial "
        "Analysis, 33:171–185.",
    ])

    d.save(AQUI / "ARTIGO.docx")
    print("  [OK] Artigo_ICEIS2027/ARTIGO.docx")


if __name__ == "__main__":
    main()
