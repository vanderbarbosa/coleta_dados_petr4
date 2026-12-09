# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O DATA 2027 — tema 2, magnitude sem direção
#
#   Veículo: 16th International Conference on Data Science, Technology and
#   Applications, Roma, 19–21/07/2027. Qualis A1. Submissão regular em
#   16/02/2027, notificação em 09/04/2027 — DEPOIS da defesa de março.
#
#   É o tema que os orientadores pediram, e vai para o veículo de estrato
#   mais alto disponível. O preço é o calendário: não serve para o requisito
#   do título.
#
#   REGRAS DO PROJETO APLICADAS AQUI:
#   · Escopo declarado em toda tabela (CLAUDE.md).
#   · Destaque da PETR4 em toda tabela agregada, com as três condições — e,
#     neste artigo, o destaque NÃO melhora o resultado: a PETR4 não lidera o
#     p99. Isso é dito no texto.
#   · Nada reestimado: é recorte por papel do mesmo estudo de evento.
#
#   Saída: Artigo_DATA2027/ARTIGO.docx
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X  # noqa: E402

EPP = json.loads((AQUI.parent.parent / "CVM" / "dados"
                  / "estudo_evento_por_papel.json").read_text(encoding="utf-8"))
FIG = AQUI / "figuras"

P = EPP["papeis"]
LIM = EPP["bonferroni"]["limiar"]
NT = EPP["bonferroni"]["n_testes"]
CONF = EPP["conferencia_agregado"]
NAV = EPP["nao_avaliaveis"]
ORDEM = sorted(P, key=lambda t: -P[t]["magnitude"]["razao_media"])
SIG = [t for t in P if P[t]["magnitude"]["p"] < LIM]
SIG_DIR = [t for t in P if P[t]["direcao"]["p"] < LIM]
CONC = {t: P[t]["magnitude"]["p99"] / P[t]["magnitude"]["mediana"] for t in P}
TOP_P99 = max(P, key=lambda t: P[t]["magnitude"]["p99"])
TOP_CONC = max(CONC, key=CONC.get)
N_TOT = sum(P[t]["n_eventos"] for t in P)


def main():
    d = X.novo()
    X.aviso(d, "VERSÃO DE TRABALHO — transportar para o template SCITEPRESS "
               "do DATA, anonimizar e remover este aviso antes de submeter.")

    X.titulo(d, "Magnitude Without Direction: Heterogeneous Market Reaction "
                "to Mandatory Disclosures Across Major Brazilian Stocks")
    X.anonimo(d)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "Abstract")
    X.texto(d,
        f"Event studies of corporate disclosure usually report a pooled "
        f"average across issuers, which answers whether disclosure moves "
        f"markets but not whether it moves them alike. We decompose a single "
        f"event study by security, over {N_TOT:,} material-fact events "
        f"affecting the {len(P)} most heavily traded Brazilian stocks with at "
        f"least {EPP['min_eventos']} such events each, and we correct for "
        f"multiple comparisons across the {NT} tests performed "
        f"(Bonferroni threshold {LIM:.6f}). Two results follow. First, the "
        f"reaction is real but uneven: magnitude is significant for "
        f"{len(SIG)} of {len(P)} securities, with mean volatility ratios "
        f"ranging from {min(P[t]['magnitude']['razao_media'] for t in P):.3f} "
        f"to {max(P[t]['magnitude']['razao_media'] for t in P):.3f}. Second, "
        f"direction is significant for **none** of them, at any conventional "
        f"threshold and before correction. The asymmetry is the finding: "
        f"markets respond to mandatory disclosure by trading more violently, "
        f"not by moving in a predictable direction. We further show that "
        f"within each security the reaction is concentrated rather than "
        f"diffuse, with the ratio between the 99th percentile and the median "
        f"reaching {max(CONC.values()):.2f}, which implies that pooled means "
        f"describe no individual event well.", recuo=False)

    X.palavras_chave(d, [
        "Event Study", "Market Microstructure", "Multiple Comparisons",
        "Heterogeneity", "Corporate Disclosure", "Heavy-Tailed Distributions"])

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "1  INTRODUCTION")
    X.texto(d,
        "That mandatory disclosure moves markets is one of the better "
        "established findings in empirical finance. What is less often asked "
        "is whether it moves them in the same way for every issuer, and "
        "whether the aggregate figure that supports the claim describes any "
        "particular company at all.", recuo=False)

    X.texto(d,
        "The question is not pedantic. A pooled average over tens of "
        "thousands of events is a statement about a population, and "
        "populations can be heterogeneous enough that the average is a poor "
        "summary of every member. When the distribution is also heavy-tailed "
        "— as volatility reliably is — the mean can be driven by a small "
        "number of extreme cases while the typical case shows nothing. Both "
        "possibilities are testable, and both are usually left untested.")

    X.texto(d,
        f"This paper tests them. We take a single event study of material "
        f"facts filed with the Brazilian securities regulator and decompose "
        f"it by security, restricting attention to the issuers with at least "
        f"{EPP['min_eventos']} events so that each per-security estimate is "
        f"itself defensible. Decomposition multiplies the number of "
        f"hypotheses, so we correct for it: {NT} tests, Bonferroni threshold "
        f"{LIM:.6f}.")

    X.texto(d, "Three contributions follow.", recuo=False)
    for item in [
        f"**A heterogeneity map.** Magnitude is significant for {len(SIG)} of "
        f"{len(P)} securities under correction, and the spread between the "
        f"largest and smallest effect is wide enough that the pooled figure "
        f"represents neither extreme.",
        "**A clean asymmetry.** Direction is significant for no security, "
        "while magnitude is significant for most. The two channels do not "
        "merely differ in strength; one is present and the other is absent.",
        "**A concentration measure.** Within each security the effect is "
        "carried by a minority of events, which we quantify as the ratio of "
        "the 99th percentile to the median.",
    ]:
        X.marcador(d, item)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "2  RELATED WORK")
    X.texto(d,
        "The event study in its modern form dates to Fama et al. (1969), "
        "with the methodological conventions set out by Brown and Warner "
        "(1985) and MacKinlay (1997). The standard output of that literature "
        "is a pooled estimate: an average abnormal return, or an average "
        "measure of activity, computed across all events in a sample. "
        "Heterogeneity across issuers is acknowledged in principle and "
        "reported rarely, usually as a robustness check on a subsample "
        "rather than as a result in its own right.", recuo=False)

    X.texto(d,
        "Fama (1998) argued that long-horizon anomalies are fragile to "
        "methodology and to the treatment of the cross-section, which is a "
        "related warning: a result that holds on average need not hold where "
        "it is applied. Our decomposition is a short-horizon analogue of "
        "that concern. The multiple-comparison problem it creates is "
        "standard, and so is the remedy; what is less standard is applying "
        "the remedy to per-security event-study reporting, where "
        "uncorrected subgroup tables remain common.")

    X.texto(d,
        "On the measurement side we use the range-based volatility estimator "
        "of Parkinson (1980), which is better suited to a one- or two-session "
        "window than a close-to-close measure. The heavy-tailed, clustered "
        "behaviour of volatility that motivates our concentration measure is "
        "the phenomenon described by Engle (1982) and exploited by Corsi "
        "(2009); our contribution is not to model it but to show that it "
        "survives at the level of the individual event and therefore "
        "undermines the pooled mean as a description.")

    X.texto(d,
        "The expectation that disclosure moves activity without moving "
        "direction follows from Milgrom and Stokey (1982): public, symmetric "
        "information revises beliefs and reallocates positions without "
        "offering a predictable gain. Our directional null is consistent "
        "with that, and we treat it as the expected result rather than as a "
        "disappointing one.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "3  DATA AND METHOD")
    X.secao(d, "3.1  Scope", nivel=2)
    X.texto(d,
        f"**Securities:** the {len(P)} most heavily traded stocks of the "
        f"Brazilian index with at least {EPP['min_eventos']} material-fact "
        f"events in the period. **Events:** {N_TOT:,} in total. **Window:** "
        f"{EPP['janela']}. One further security was examined and excluded: "
        f"{list(NAV)[0]} has only {list(NAV.values())[0]['n_eventos']} "
        f"events, below the threshold we set in advance. We report the "
        f"exclusion rather than silently dropping it.", recuo=False)

    X.secao(d, "3.2  Nothing was re-estimated", nivel=2)
    X.texto(d,
        f"The per-security figures are a partition of a single prior "
        f"estimation, not a new one. As a check, aggregating our "
        f"per-security results back to the pooled level reproduces the "
        f"published aggregate exactly: mean ratio "
        f"{CONF['razao_media_fr']:.4f} against the published "
        f"{CONF['valor_publicado']:.4f}, and mean cumulative abnormal return "
        f"{CONF['car_medio_fr_pct']:.4f}% against {CONF['car_publicado_pct']:.4f}%. "
        f"We state this because decomposition invites the suspicion that the "
        f"subsets were re-fitted until they said something.", recuo=False)

    X.secao(d, "3.3  Two channels, two measures", nivel=2)
    X.texto(d,
        "**Magnitude** is the ratio between the volatility of the reacting "
        "session and the average volatility of the same security over its own "
        "preceding week. Using the security as its own benchmark controls for "
        "the fact that issuers differ enormously in baseline volatility, and "
        "it is a demanding benchmark because volatility is persistent.",
        recuo=False)

    X.texto(d,
        "**Direction** is the mean cumulative abnormal return over the same "
        "window, estimated against the market model. The two measures are "
        "deliberately independent: a session can be violent and end flat, and "
        "that combination is exactly what we expect to find.")

    X.secao(d, "3.4  Correction for multiple comparisons", nivel=2)
    X.texto(d,
        f"Decomposing one study into {len(P)} securities and two channels "
        f"produces {NT} tests. At a nominal five per cent threshold, roughly "
        f"one spurious result would be expected by chance alone. We therefore "
        f"apply the Bonferroni correction, requiring p < {LIM:.6f}. The "
        f"correction is conservative, and we prefer that: the claim we want "
        f"to defend is that direction is absent, and a conservative threshold "
        f"makes that claim harder, not easier, to assert.", recuo=False)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "4  RESULTS")
    X.secao(d, "4.1  Magnitude is present and uneven", nivel=2)

    X.figura(d, FIG / "fig1_magnitude.png", 13.0)
    X.legenda(d, f"**Figure 1:** Mean volatility ratio by security, window "
                 f"{EPP['janela']}, ordered by effect size. Asterisks mark "
                 f"significance under the Bonferroni threshold "
                 f"({LIM:.6f}). The dotted line is the no-effect level.")

    X.texto(d,
        f"Every security shows a mean ratio above unity, and {len(SIG)} of "
        f"{len(P)} clear the corrected threshold. The spread is substantial: "
        f"from {min(P[t]['magnitude']['razao_media'] for t in P):.3f} to "
        f"{max(P[t]['magnitude']['razao_media'] for t in P):.3f}. A pooled "
        f"average describes the middle of that range and misrepresents both "
        f"ends.", recuo=False)

    linhas = []
    for t in ORDEM:
        m, dr = P[t]["magnitude"], P[t]["direcao"]
        linhas.append([
            t, f"{P[t]['n_eventos']}", f"{m['razao_media']:.3f}",
            f"{m['p']:.2e}" + ("*" if m["p"] < LIM else ""),
            f"{dr['car_medio_pct']:+.3f}%", f"{dr['p']:.3f}"])
    X.tabela(d, ["Security", "Events", "Mean ratio", "p (magnitude)",
                 "Mean CAR", "p (direction)"], linhas,
             destaque=[ORDEM.index("PETR4")])
    X.legenda(d, f"**Table 1:** Magnitude and direction by security. "
                 f"**Scope:** {len(P)} Brazilian securities with at least "
                 f"{EPP['min_eventos']} material-fact events; {N_TOT:,} "
                 f"events; window {EPP['janela']}. Asterisk marks "
                 f"significance under Bonferroni ({LIM:.6f}). PETR4, the "
                 f"security of our wider research programme, is shown in bold "
                 f"so that it can be judged alongside the others rather than "
                 f"reported separately.")

    X.secao(d, "4.2  Direction is absent everywhere", nivel=2)
    menor = min(P, key=lambda t: P[t]["direcao"]["p"])
    X.texto(d,
        f"No security shows a significant directional effect. The smallest "
        f"p-value across the {len(P)} securities is "
        f"{P[menor]['direcao']['p']:.3f} ({menor}), which fails even the "
        f"uncorrected five per cent threshold once the correction is "
        f"applied, and would not have survived it in any case. The mean "
        f"cumulative abnormal returns are small and change sign across "
        f"securities.", recuo=False)

    X.figura(d, FIG / "fig2_magnitude_vs_direction.png", 11.5)
    X.legenda(d, "**Figure 2:** The two channels plotted against each other. "
                 "Every security sits above the no-effect line on magnitude "
                 "while scattering around zero on direction. Filled markers "
                 "are the securities significant on magnitude.")

    X.texto(d,
        "We read this as structural rather than as a power problem. A "
        "material fact is, by its regulatory definition, information capable "
        "of influencing price — but the definition says nothing about the "
        "sign. A population containing both favourable and unfavourable "
        "facts should show dispersion without drift, which is precisely the "
        "pattern in Figure 2.")

    X.texto(d,
        "The practical implication is worth stating plainly. A trading "
        "strategy conditioned on the occurrence of a filing has no "
        "directional edge in this sample. A risk model conditioned on the "
        "same event has a measurable one.")

    X.secao(d, "4.3  The effect is concentrated, not diffuse", nivel=2)
    X.texto(d,
        f"Within each security the mean conceals its own composition. "
        f"Dividing the 99th percentile of the ratio by its median gives a "
        f"simple measure of how far the tail sits from the typical case. The "
        f"measure ranges from {min(CONC.values()):.2f} to "
        f"{max(CONC.values()):.2f}.", recuo=False)

    X.figura(d, FIG / "fig3_concentration.png", 13.0)
    X.legenda(d, f"**Figure 3:** Concentration of the reaction, measured as "
                 f"the 99th percentile divided by the median. **Scope:** same "
                 f"{len(P)} securities and {N_TOT:,} events as Table 1.")

    X.texto(d,
        f"**A correction we owe the reader.** It would be convenient to "
        f"report that {TOP_CONC}, the security of our wider research "
        f"programme, has the most extreme tail. It does not: the highest 99th "
        f"percentile belongs to {TOP_P99}, at "
        f"{P[TOP_P99]['magnitude']['p99']:.2f} against "
        f"{P[TOP_CONC]['magnitude']['p99']:.2f}. What {TOP_CONC} leads is the "
        f"concentration ratio, at {CONC[TOP_CONC]:.2f}, because its median is "
        f"the lowest of the group. The two statements are different, and only "
        f"the second is ours to make.")

    X.texto(d,
        "We prefer the concentration ratio on its merits, not because it "
        "flatters a particular security: it measures how far the exceptional "
        "event sits from the ordinary one, which is the phenomenon we are "
        "trying to name. A high 99th percentile in absolute terms can simply "
        "reflect a volatile security.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "5  DISCUSSION")
    X.texto(d,
        "Three consequences follow for how event studies of disclosure are "
        "reported.", recuo=False)

    X.texto(d,
        "**Pooled averages should be accompanied by their dispersion.** Our "
        "aggregate reproduces the published figure exactly, and the "
        "per-security results show that the figure describes a range rather "
        "than a case. Reporting the range costs a table.")

    X.texto(d,
        "**Decomposition requires correction.** Splitting one study into "
        "parts multiplies hypotheses, and uncorrected per-subgroup reporting "
        "is a known route to spurious findings. The correction is cheap and "
        "its absence is hard to justify.")

    X.texto(d,
        "**Magnitude and direction answer different questions and should not "
        "be conflated.** A result that is null on direction is not a failed "
        "event study; it may be the correct description of a population "
        "defined by materiality rather than by sign. Our data suggest that "
        "is the case here.")

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "6  CONCLUSION")
    X.texto(d,
        f"Decomposing an event study of mandatory disclosure across "
        f"{len(P)} Brazilian securities and {N_TOT:,} events, and correcting "
        f"for {NT} comparisons, we find magnitude significant for "
        f"{len(SIG)} securities and direction significant for none. The "
        f"reaction is uneven across issuers and concentrated within each "
        f"one, with tails reaching {max(CONC.values()):.1f} times the median. "
        f"Markets respond to disclosure by trading more violently, not by "
        f"moving predictably.", recuo=False)

    # ══════════════════════════════════════════════════════════════════════
    X.secao(d, "LIMITATIONS")
    X.texto(d,
        f"**Nine securities.** The decomposition is limited by the "
        f"requirement of at least {EPP['min_eventos']} events per issuer. "
        f"Smaller issuers, where the effect might differ most, are precisely "
        f"those the design cannot evaluate.", recuo=False)
    X.texto(d,
        "**Bonferroni is conservative.** It controls the family-wise error "
        "rate at the cost of power. A less conservative procedure would admit "
        "more securities on magnitude; it would not change the directional "
        "result, which fails by a wide margin everywhere.")
    X.texto(d,
        "**Association, not causation.** No one randomises which companies "
        "file and when. The temporal ordering is unambiguous and the control "
        "is large, but the inference remains observational.")
    X.texto(d,
        "**One market.** Whether the same asymmetry holds in jurisdictions "
        "with different disclosure rules is untested here.")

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

        "Robert F. Engle. 1982. Autoregressive conditional heteroscedasticity "
        "with estimates of the variance of United Kingdom inflation. "
        "Econometrica, 50(4):987–1007.",

        "Fulvio Corsi. 2009. A simple approximate long-memory model of "
        "realized volatility. Journal of Financial Econometrics, 7(2):174–196.",

        "Eugene F. Fama. 1998. Market efficiency, long-term returns, and "
        "behavioral finance. Journal of Financial Economics, 49(3):283–306.",

        "Paul Milgrom and Nancy Stokey. 1982. Information, trade and common "
        "knowledge. Journal of Economic Theory, 26(1):17–27.",
    ])

    d.save(AQUI / "ARTIGO.docx")
    print("  [OK] Artigo_DATA2027/ARTIGO.docx")


if __name__ == "__main__":
    main()
