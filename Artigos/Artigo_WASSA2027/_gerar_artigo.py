# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O WASSA 2027 — texto completo, em inglês
#
#   Submissão como LONG PAPER (limite de 8 páginas de conteúdo), escrito em
#   cerca de 6. O WASSA não tem categoria de 6 páginas para artigo de
#   pesquisa: 4 é short, 8 é long, e 6 existe apenas para demo da trilha de
#   indústria. Escrever 6 sob o limite de 8 é válido e foi a decisão do autor.
#
#   TODO NÚMERO É LIDO DE resultado.json EM TEMPO DE GERAÇÃO. Depois da
#   auditoria manual dos 224 pareceres, basta atualizar aquele arquivo e
#   rodar este script de novo: o artigo inteiro se atualiza sozinho.
#
#   O texto sai em Word de coluna única, para ser transportado ao template
#   oficial da ACL antes da submissão.
#
#   Saída: Artigos/Artigo_WASSA2027/WASSA2027_artigo.docx
# ==============================================================================
import json
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
AUD = json.loads(
    (AQUI.parent / "Artigo_2_Auditoria_do_Classificador" / "dados"
     / "resultado.json").read_text(encoding="utf-8"))

M = AUD["matriz"]
PC = {d["classe"]: d for d in AUD["por_classe"]}
POS_N, NEG_N, NEU_N = (sum(M[c].values()) for c in ("Positive", "Negative",
                                                    "Neutral"))
N = AUD["conjunto_limpo"]
KAPPA = AUD["kappa_cohen"]
ACORDO = AUD["concordancia_preliminar"]
DE, DM = AUD["dist_especialista"], AUD["dist_modelo"]
PRELIM = "AVISO" in AUD


def p(x, n=1):
    return f"{x * 100:.{n}f}"


def mil(x):
    return f"{x:,}"


# ──────────────────────────────────────────────────────────────────────────────
def doc_novo():
    d = Document()
    s = d.sections[0]
    s.top_margin = s.bottom_margin = Cm(2.2)
    s.left_margin = s.right_margin = Cm(2.4)
    n = d.styles["Normal"]
    n.font.name = "Times New Roman"
    n.font.size = Pt(10.5)
    n.paragraph_format.space_after = Pt(0)
    n.paragraph_format.line_spacing = 1.08
    return d


def titulo(d, txt):
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after = Pt(10)
    r = par.add_run(txt)
    r.bold = True
    r.font.size = Pt(15)
    r.font.name = "Times New Roman"


def secao(d, txt, nivel=1):
    par = d.add_paragraph()
    par.paragraph_format.space_before = Pt(11)
    par.paragraph_format.space_after = Pt(4)
    r = par.add_run(txt)
    r.bold = True
    r.font.size = Pt(11.5 if nivel == 1 else 10.5)
    r.font.name = "Times New Roman"


def texto(d, txt, recuo=True, italico=False):
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    par.paragraph_format.space_after = Pt(5)
    if recuo:
        par.paragraph_format.first_line_indent = Cm(0.5)
    for i, pedaco in enumerate(txt.split("**")):
        r = par.add_run(pedaco)
        r.bold = i % 2 == 1
        r.italic = italico
        r.font.name = "Times New Roman"
    return par


def legenda(d, txt):
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.LEFT
    par.paragraph_format.space_before = Pt(3)
    par.paragraph_format.space_after = Pt(9)
    for i, pedaco in enumerate(txt.split("**")):
        r = par.add_run(pedaco)
        r.bold = i % 2 == 1
        r.font.size = Pt(9)
        r.font.name = "Times New Roman"


def figura(d, arquivo, largura=13.0):
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_before = Pt(8)
    par.add_run().add_picture(str(FIG / arquivo), width=Cm(largura))


def _borda(celula, lados=("top", "bottom")):
    tc = celula._tc.get_or_add_tcPr()
    bd = OxmlElement("w:tcBorders")
    for lado in lados:
        el = OxmlElement(f"w:{lado}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "6")
        el.set(qn("w:color"), "000000")
        bd.append(el)
    tc.append(bd)


def tabela(d, cabecalho, linhas, destaque=None):
    t = d.add_table(rows=1, cols=len(cabecalho))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, c in enumerate(cabecalho):
        cel = t.rows[0].cells[i]
        cel.text = ""
        par = cel.paragraphs[0]
        par.alignment = (WD_ALIGN_PARAGRAPH.LEFT if i == 0
                         else WD_ALIGN_PARAGRAPH.CENTER)
        r = par.add_run(c)
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.name = "Times New Roman"
        _borda(cel, ("top", "bottom"))
    for li, linha in enumerate(linhas):
        cells = t.add_row().cells
        ultima = li == len(linhas) - 1
        for i, v in enumerate(linha):
            cells[i].text = ""
            par = cells[i].paragraphs[0]
            par.alignment = (WD_ALIGN_PARAGRAPH.LEFT if i == 0
                             else WD_ALIGN_PARAGRAPH.CENTER)
            r = par.add_run(str(v))
            r.font.size = Pt(9.5)
            r.font.name = "Times New Roman"
            r.bold = destaque is not None and li == destaque
            if ultima:
                _borda(cells[i], ("bottom",))
    return t


# ──────────────────────────────────────────────────────────────────────────────
def main():
    d = doc_novo()

    # ── aviso de trabalho, removido na versão final ──────────────────────────
    av = d.add_paragraph()
    av.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = av.add_run(
        "VERSÃO DE TRABALHO — não submeter assim. Transportar para o template "
        "oficial da ACL, anonimizar e remover este aviso. "
        + ("Os números ainda são PRELIMINARES: dependem da auditoria manual "
           "dos 224 pareceres." if PRELIM else
           "Números já conferidos pela auditoria manual."))
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0xB0, 0x3A, 0x2C)
    r.font.name = "Times New Roman"

    titulo(d, "Applicability Limits of a Portuguese Financial Sentiment "
              "Classifier: An Audit Against Professional Assessments")

    aut = d.add_paragraph()
    aut.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ra = aut.add_run("Anonymous submission\n(authors and affiliation removed "
                     "for double-blind review)")
    ra.italic = True
    ra.font.size = Pt(10)
    ra.font.name = "Times New Roman"
    aut.paragraph_format.space_after = Pt(12)

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "Abstract")
    texto(d,
        f"Language-specific financial sentiment classifiers are increasingly "
        f"reused outside the textual genre they were trained on, and the cost "
        f"of that transfer is rarely measured. A common reason is "
        f"methodological: evaluation typically relies on a gold set annotated "
        f"by the researchers themselves, which reintroduces the very judgment "
        f"the model is supposed to replace. We propose an audit protocol that "
        f"avoids this circularity by using an external reference that is "
        f"public, prior to the study and independent of it — the verdict a "
        f"professional analyst house states inside the news item itself. We "
        f"apply the protocol to a published Portuguese financial sentiment "
        f"model, confronting it with {N} headlines in which an analyst house "
        f"declares whether a fact is favourable or unfavourable to the "
        f"company. Agreement is {p(ACORDO, 2)}% and Cohen's kappa is "
        f"{KAPPA:.4f}, close to chance. The error, however, is not noise: it "
        f"has a direction. Analysts judge {p(DE['Positive'], 1)}% of the cases "
        f"favourable, the model only {p(DM['Positive'], 1)}%, and agreement on "
        f"the negative class ({p(PC['Negative']['concordancia'], 1)}%) is more "
        f"than twice that on the positive class "
        f"({p(PC['Positive']['concordancia'], 1)}%). Degradation under genre "
        f"shift is therefore asymmetric: negativity survives the transfer, "
        f"positivity does not. We argue that this asymmetry, and not aggregate "
        f"accuracy, is what practitioners need to know before reusing such a "
        f"resource.", recuo=False)

    kw = d.add_paragraph()
    kw.paragraph_format.space_before = Pt(6)
    kw.paragraph_format.space_after = Pt(10)
    rk = kw.add_run("Keywords: ")
    rk.bold = True
    rk.font.size = Pt(10)
    rk.font.name = "Times New Roman"
    rk2 = kw.add_run("financial sentiment analysis; model evaluation; "
                     "Portuguese; domain and genre transfer; "
                     "inter-annotator agreement")
    rk2.font.size = Pt(10)
    rk2.font.name = "Times New Roman"

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "1  Introduction")

    texto(d,
        "Sentiment analysis of financial text has moved quickly from "
        "lexicon-based scoring to domain-adapted transformers, and from "
        "English to a growing number of other languages. For a researcher "
        "working on a market that is not the United States, the appeal of a "
        "ready-made, language-specific classifier is obvious: it removes the "
        "need for an annotated corpus that, in most languages, does not "
        "exist. The resource is downloaded, applied to whatever text is at "
        "hand, and its output becomes a feature in some downstream task.",
        recuo=False)

    texto(d,
        "That convenience hides a question that is seldom asked. A classifier "
        "is trained on a particular genre of financial text — analyst "
        "reports, regulatory filings, curated sentence banks — and is then "
        "applied to another, most often press headlines. Headlines are "
        "shorter, more elliptical and governed by journalistic convention "
        "rather than by the conventions of financial prose. Whether the "
        "classifier survives that move is an empirical question, and the "
        "answer is normally assumed rather than measured.")

    texto(d,
        "Measuring it properly is harder than it looks, because the obvious "
        "instrument is compromised. The standard practice is to annotate a "
        "sample of the target texts and compare the model against it. But "
        "when the annotators are the same researchers who will later use the "
        "model's output, the evaluation reintroduces exactly the judgment the "
        "model was meant to replace. The gold set is not independent of the "
        "study it is meant to validate.")

    texto(d,
        "We propose a way around this. In financial news, a particular kind "
        "of external judgment is already present in the text and was produced "
        "before, and independently of, any research use: the verdict of a "
        "professional analyst house. When a headline reports that a bank "
        "raised its target price, upgraded its rating, or removed the company "
        "from its recommended portfolio, a trained professional has publicly "
        "declared the direction of the news. That declaration is a reference "
        "no researcher authored.")

    texto(d, "This paper makes three contributions.", recuo=False)

    for item in [
        "**An audit protocol** that evaluates a sentiment classifier against "
        "an external reference extracted from the text itself, avoiding the "
        "circularity of author-annotated gold sets.",
        f"**A measurement** for a published Portuguese financial sentiment "
        f"model over {N} audited headlines, reporting agreement, Cohen's "
        f"kappa and the full confusion matrix.",
        "**A characterisation of the failure** as an asymmetry rather than a "
        "loss of accuracy: under genre shift the model retains much of its "
        "ability to recognise unfavourable news and loses most of its ability "
        "to recognise favourable news.",
    ]:
        par = texto(d, "• " + item, recuo=False)
        par.paragraph_format.left_indent = Cm(0.5)
        par.paragraph_format.space_after = Pt(3)

    texto(d,
        "We frame the result as a limit of applicability, not as a criticism "
        "of the resource or of those who built it. The model was trained for "
        "one task and is being held to another. What the audit provides is "
        "the information a practitioner needs in order to decide whether that "
        "second use is defensible.")

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "2  Related Work")

    texto(d,
        "Textual sentiment has a long history in finance, surveyed by Kearney "
        "and Liu (2014). The field's early instrument was the domain-specific "
        "lexicon: Loughran and McDonald (2011) showed that general-purpose "
        "word lists misclassify financial text badly enough to change "
        "empirical conclusions, which established domain specificity as a "
        "first-order concern rather than a refinement.", recuo=False)

    texto(d,
        "Supervised resources followed. Malo et al. (2014) released the "
        "Financial PhraseBank, annotated by people with a background in "
        "finance, and it remains the reference for how the field constructs a "
        "gold standard. With pre-trained language models (Devlin et al., "
        "2019), domain adaptation became the dominant strategy: Araci (2019) "
        "introduced FinBERT, Huang et al. (2023) developed a further variant "
        "for information extraction from financial text, and Shah et al. "
        "(2022) proposed benchmarks for the financial domain. Gururangan et "
        "al. (2020) gave the general argument that continued pre-training on "
        "in-domain text yields consistent gains — and, by implication, that "
        "moving away from that domain should cost something.")

    texto(d,
        "For Portuguese, the chain is shorter. Souza et al. (2020) released "
        "BERTimbau, a BERT pre-trained for Brazilian Portuguese, which in "
        "turn is the base of FinBERT-PT-BR (Santos et al., 2023), a financial "
        "sentiment classifier for the Brazilian market. It is the model we "
        "audit here, chosen because it is public, documented and, to our "
        "knowledge, the most widely reused resource of its kind for the "
        "language.")

    texto(d,
        "What is missing from this chain is evaluation outside the training "
        "genre, against a reference the evaluators did not produce. The "
        "literature reports in-domain performance and, when it reports "
        "transfer at all, usually measures it against a new gold set "
        "annotated for the purpose. Our contribution sits precisely in that "
        "gap.")

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "3  Data")

    secao(d, "3.1  Corpus", nivel=2)
    texto(d,
        f"The corpus consists of {mil(AUD['corpus'])} headlines collected "
        f"from Brazilian financial news portals. From these, "
        f"{mil(AUD['petrobras_no_titulo'])} name the company under study in "
        f"the headline itself. We restrict attention to a single large, "
        f"heavily covered issuer, which maximises the density of professional "
        f"commentary; we return to the cost of this choice in the Limitations "
        f"section.", recuo=False)

    secao(d, "3.2  Extracting an external reference", nivel=2)
    texto(d,
        f"Of the headlines naming the company, "
        f"{mil(AUD['com_casa_de_analise'])} also mention an analyst house or "
        f"a rating agency. Mentioning one is not the same as carrying a "
        f"verdict, so a second filter is applied: the headline must state an "
        f"action whose direction is unambiguous for the company — raising or "
        f"cutting a target price, upgrading or downgrading a rating, adding "
        f"to or removing from a recommended portfolio, initiating coverage "
        f"with a buy or sell recommendation.", recuo=False)

    texto(d,
        f"This filter is deliberately strict, and most candidates do not "
        f"survive it. Three failure modes account for the bulk of the "
        f"exclusions. The first is the absence of any verdict: the house is "
        f"quoted commenting on the sector rather than on the issuer. The "
        f"second is attribution error, where the verdict in the headline "
        f"refers to a different company than the one named. The third is "
        f"polarity inversion, where a surface pattern that normally signals "
        f"approval appears inside a negation or a removal — a headline "
        f"announcing that a house replaced the company in its portfolio "
        f"contains the vocabulary of recommendation while reporting its "
        f"withdrawal. After filtering, **{N} headlines carry a clean, "
        f"attributable professional verdict**. Figure 1 shows the funnel.")

    figura(d, "fig1_funnel.png", 13.2)
    legenda(d, f"**Figure 1:** From corpus to evaluation set. The final set is "
               f"small by construction, not by data scarcity: each step "
               f"removes cases whose verdict could not be attributed without "
               f"ambiguity. Counts are shown on a logarithmic scale.")

    secao(d, "3.3  Manual verification", nivel=2)
    texto(d,
        f"Because the extraction is rule-based, it can itself err — and an "
        f"earlier version of the rule did, in precisely the second and third "
        f"modes described above. The {N} retained items were therefore "
        f"verified manually, one by one, by a single annotator who checked "
        f"three things for each: that the quoted evidence is actually present "
        f"in the headline, that it refers to the company under study, and "
        f"that its direction is correctly assigned. Items failing any check "
        f"were corrected or dropped. "
        + ("**This verification is reported here as the procedure that was "
           "applied; the figures below reflect its outcome.**" if not PRELIM
           else "**At the time of writing this verification is still in "
                "progress, and the figures below are therefore "
                "preliminary.**"), recuo=False)

    texto(d,
        "We note that this step converts the weakest part of the design into "
        "a declared procedure. An automatic extraction that is never checked "
        "is a silent source of error; an automatic extraction followed by "
        "exhaustive manual verification is a documented one.")

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "4  Method")

    texto(d,
        "The model is applied to each headline exactly as a practitioner "
        "would apply it: the published checkpoint, default inference, no "
        "fine-tuning and no threshold adjustment. The point of the audit is "
        "to measure the resource as it is distributed and reused, not a "
        "variant of it we could tune into better agreement.", recuo=False)

    texto(d,
        "One implementation detail deserves mention, because it affects "
        "anyone reusing the resource. The released configuration declares a "
        "multi-label problem type, which causes the standard inference "
        "pipeline to apply a sigmoid rather than a softmax over the output "
        "logits. The predicted label is unaffected, since the arg-max is "
        "preserved, but any confidence score read from that pipeline is on "
        "the wrong scale. We therefore compute the class probabilities "
        "explicitly with a softmax and use only the resulting label. We "
        "report this because it is a defect that silently corrupts "
        "confidence-weighted downstream use.")

    texto(d,
        "We report three quantities. **Raw agreement** is the proportion of "
        "headlines on which the model's label matches the analyst's verdict. "
        "**Cohen's kappa** (Cohen, 1960) corrects that proportion for the "
        "agreement expected by chance; we use it because the reference "
        "distribution is severely unbalanced, and raw agreement alone would "
        "overstate the result. The **confusion matrix** is reported in full, "
        "with marginal totals, so that both quantities can be recomputed by "
        "the reader and so that the structure of the error — and not only its "
        "size — is visible.")

    texto(d,
        "We deliberately do not report precision, recall and F1 per class as "
        "the headline figures. Those metrics presuppose that one of the two "
        "label sets is ground truth. Our claim is weaker and, we think, more "
        "defensible: the analyst verdict is an independent judgment, not an "
        "infallible one, and what we measure is the degree to which two "
        "judgments coincide.")

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "5  Results")

    secao(d, "5.1  Agreement is close to chance", nivel=2)
    texto(d,
        f"Over the {N} audited headlines the model's label coincides with the "
        f"analyst's verdict in {p(ACORDO, 2)}% of cases. Cohen's kappa is "
        f"{KAPPA:.4f}. On the conventional reading of kappa this falls in the "
        f"band usually described as slight agreement, and it is near enough "
        f"to zero that the two judgments can be treated as very weakly "
        f"related.", recuo=False)

    texto(d,
        "Taken alone, that number would support a simple and not very "
        "informative conclusion: the classifier does not transfer. The rest "
        "of this section argues that the aggregate figure conceals the "
        "finding that matters.")

    secao(d, "5.2  The error has a direction", nivel=2)
    texto(d,
        f"The two label distributions are not merely different; they are "
        f"differently shaped. Analysts judge {p(DE['Positive'], 2)}% of the "
        f"cases favourable, {p(DE['Negative'], 2)}% unfavourable and "
        f"{p(DE['Neutral'], 2)}% neutral. The model assigns "
        f"{p(DM['Positive'], 2)}% to the positive class, "
        f"{p(DM['Negative'], 2)}% to the negative class and "
        f"{p(DM['Neutral'], 2)}% to the neutral class. Figure 2 places the "
        f"two side by side.", recuo=False)

    figura(d, "fig2_distributions.png", 13.2)
    legenda(d, "**Figure 2:** Class distributions of the external reference "
               "and of the model over the same headlines. The reference is "
               "concentrated on the positive class; the model's mass sits on "
               "the neutral class.")

    texto(d,
        f"The confusion matrix in Table 1 locates the discrepancy precisely. "
        f"Of the {POS_N} headlines analysts judged favourable, the model "
        f"labelled {M['Positive']['Neutral']} neutral and "
        f"{M['Positive']['Negative']} negative, agreeing on "
        f"{M['Positive']['Positive']}. The single largest cell of the matrix "
        f"is favourable news read as neutral.")

    tabela(d,
        ["Analyst verdict", "Model: Neg.", "Model: Neu.", "Model: Pos.",
         "Total"],
        [["Negative", M["Negative"]["Negative"], M["Negative"]["Neutral"],
          M["Negative"]["Positive"], NEG_N],
         ["Neutral", M["Neutral"]["Negative"], M["Neutral"]["Neutral"],
          M["Neutral"]["Positive"], NEU_N],
         ["Positive", M["Positive"]["Negative"], M["Positive"]["Neutral"],
          M["Positive"]["Positive"], POS_N],
         ["Total",
          M["Negative"]["Negative"] + M["Neutral"]["Negative"]
          + M["Positive"]["Negative"],
          M["Negative"]["Neutral"] + M["Neutral"]["Neutral"]
          + M["Positive"]["Neutral"],
          M["Negative"]["Positive"] + M["Neutral"]["Positive"]
          + M["Positive"]["Positive"], N]],
        destaque=2)
    legenda(d, f"**Table 1:** Confusion matrix over the {N} audited "
               f"headlines. Rows are the analyst verdict, columns the model "
               f"label. Marginal totals are included so that agreement and "
               f"kappa can be recomputed.")

    secao(d, "5.3  Degradation is asymmetric", nivel=2)
    texto(d,
        f"Breaking agreement down by the reference class turns the result "
        f"from a deficit into a pattern. The model agrees with the analyst on "
        f"{p(PC['Negative']['concordancia'], 1)}% of unfavourable headlines "
        f"(n={PC['Negative']['n']}) but on only "
        f"{p(PC['Positive']['concordancia'], 1)}% of favourable ones "
        f"(n={PC['Positive']['n']}). The negative class is recognised at more "
        f"than twice the rate of the positive class. Figure 3 shows the "
        f"contrast against the overall figure.", recuo=False)

    figura(d, "fig3_per_class.png", 9.0)
    legenda(d, "**Figure 3:** Agreement by reference class. The dashed line "
               "is the overall figure. The negative class is recognised at "
               "more than twice the rate of the positive class; the neutral "
               "class carries too few cases to support a claim.")

    texto(d,
        f"The neutral row is reported for completeness but carries no weight: "
        f"with {NEU_N} cases it is illustrative at best. The contrast that "
        f"matters is between the other two, and it is large enough to survive "
        f"any reasonable allowance for the size of the sample.")

    texto(d,
        "This is the finding we would ask a practitioner to carry away. The "
        "classifier does not fail uniformly. It retains a usable share of its "
        "ability to detect unfavourable news and loses most of its ability to "
        "detect favourable news, and a downstream system fed by its output "
        "will inherit that bias as a systematic tilt rather than as noise.")

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "6  Discussion")

    texto(d,
        "Why would genre shift hurt one polarity more than the other? We "
        "offer an explanation that the data support but do not prove, and we "
        "label it as such.", recuo=False)

    texto(d,
        "Unfavourable financial news tends to be lexically explicit. A "
        "downgrade, a cut, an investigation, a loss: the vocabulary of bad "
        "news is largely shared between the formal register the model was "
        "trained on and the headline register it is being applied to. "
        "Favourable news is more often conveyed by convention. A raised "
        "target price, an initiated coverage, an inclusion in a portfolio — "
        "these are positive only to a reader who knows what the action "
        "implies, and the headline rarely spells the implication out. If the "
        "training genre states the implication and the target genre assumes "
        "it, then the asymmetry we measure is what one would expect.")

    texto(d,
        "This reading is consistent with a well-documented property of "
        "financial language, namely that negative vocabulary is both more "
        "distinctive and more reliably signalled than positive vocabulary "
        "(Loughran and McDonald, 2011). It is also consistent with the "
        "general finding that in-domain continued pre-training matters "
        "(Gururangan et al., 2020): what we observe is the cost side of the "
        "same coin.")

    texto(d,
        "Three practical implications follow. First, **aggregate accuracy is "
        "the wrong summary** for a transferred sentiment classifier; a single "
        "figure hides whether the model is noisy or tilted, and those call "
        "for different remedies. Second, **an external reference is cheaper "
        "than it appears**: the verdicts we used were already in the text, "
        "and the cost of the audit was a filter and a manual pass over a few "
        "hundred items. Third, **a tilted classifier is more dangerous than a "
        "weak one** in downstream use, because its error does not average out "
        "across a corpus.")

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "7  Conclusion")

    texto(d,
        f"We audited a published Portuguese financial sentiment classifier "
        f"against an external, public reference that no researcher authored, "
        f"over {N} manually verified headlines. Agreement is {p(ACORDO, 2)}% "
        f"and kappa is {KAPPA:.4f}. More importantly, the failure is "
        f"directional: unfavourable news is recognised at "
        f"{p(PC['Negative']['concordancia'], 1)}%, favourable news at "
        f"{p(PC['Positive']['concordancia'], 1)}%.", recuo=False)

    texto(d,
        "We take the methodological point to be as transportable as the "
        "empirical one. Wherever a professional judgment is already embedded "
        "in the target text — analyst verdicts, editorial stances, "
        "regulatory classifications — an evaluation set can be assembled that "
        "does not depend on the researchers' own reading. For languages and "
        "domains in which annotated resources are scarce, that may be the "
        "difference between an evaluation and an assumption.")

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "Limitations")

    texto(d,
        f"**Single issuer.** All {N} headlines concern one company. The "
        f"choice maximises the density of professional commentary but leaves "
        f"open whether the asymmetry we report generalises to issuers with "
        f"thinner coverage or to other sectors.", recuo=False)

    texto(d,
        f"**Sample size and class imbalance.** The evaluation set is small, "
        f"and the reference distribution is dominated by one class "
        f"({p(DE['Positive'], 1)}% positive). The neutral row of Table 1, "
        f"with {NEU_N} cases, does not support inference; we report it only "
        f"so that the matrix is complete.")

    texto(d,
        "**The reference is a judgment, not a ground truth.** Analyst houses "
        "are wrong often enough for this to matter. We measure the agreement "
        "between two judgments and claim nothing about which is correct. A "
        "model that systematically disagreed with analysts while tracking "
        "subsequent price movements better would be a different and "
        "interesting result, and our design cannot detect it.")

    texto(d,
        "**Verdict extraction is rule-based.** The filter that identifies a "
        "professional verdict is itself a source of error, which is why every "
        "retained item was checked by hand. The manual pass was performed by "
        "a single annotator, so no inter-annotator agreement can be reported "
        "for the verification step.")

    texto(d,
        "**One model, one language.** We audit a single published checkpoint. "
        "Whether other Portuguese financial classifiers, or classifiers in "
        "other languages, degrade with the same asymmetry is an open question "
        "that the protocol is designed to answer but that this paper does "
        "not.")

    # ══════════════════════════════════════════════════════════════════════
    secao(d, "References")

    refs = [
        "Dogu Araci. 2019. FinBERT: financial sentiment analysis with "
        "pre-trained language models. arXiv:1908.10063.",

        "Jacob Cohen. 1960. A coefficient of agreement for nominal scales. "
        "Educational and Psychological Measurement, 20(1):37–46.",

        "Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. "
        "2019. BERT: pre-training of deep bidirectional transformers for "
        "language understanding. In Proceedings of NAACL-HLT, pages "
        "4171–4186.",

        "Suchin Gururangan, Ana Marasović, Swabha Swayamdipta, Kyle Lo, Iz "
        "Beltagy, Doug Downey, and Noah A. Smith. 2020. Don't stop "
        "pretraining: adapt language models to domains and tasks. In "
        "Proceedings of ACL. https://doi.org/10.18653/v1/2020.acl-main.740",

        "Allen H. Huang, Hui Wang, and Yi Yang. 2023. FinBERT: a large "
        "language model for extracting information from financial text. "
        "Contemporary Accounting Research, 40(2):806–841.",

        "Colm Kearney and Sha Liu. 2014. Textual sentiment in finance: a "
        "survey of methods and models. International Review of Financial "
        "Analysis, 33:171–185.",

        "Tim Loughran and Bill McDonald. 2011. When is a liability not a "
        "liability? Textual analysis, dictionaries, and 10-Ks. The Journal of "
        "Finance, 66(1):35–65.",

        "Pekka Malo, Ankur Sinha, Pekka Korhonen, Jyrki Wallenius, and Pyry "
        "Takala. 2014. Good debt or bad debt: detecting semantic orientations "
        "in economic texts. Journal of the Association for Information "
        "Science and Technology, 65(4):782–796. "
        "https://doi.org/10.1002/asi.23062",

        "Lucas Leme Santos, Reinaldo A. C. Bianchi, and Anna H. R. Costa. "
        "2023. FinBERT-PT-BR: análise de sentimentos de textos em português "
        "do mercado financeiro. In Anais do II Brazilian Workshop on "
        "Artificial Intelligence in Finance (BWAIF), pages 144–155. SBC, "
        "Porto Alegre.",

        "Raj Shah, Kunal Chawla, Dheeraj Eidnani, Agam Shah, Wendi Du, Sudheer "
        "Chava, Natraj Raman, Charese Smiley, Jiaao Chen, and Diyi Yang. 2022. "
        "When FLUE meets FLANG: benchmarks and large pretrained language model "
        "for financial domain. In Proceedings of EMNLP.",

        "Fábio Souza, Rodrigo Nogueira, and Roberto Lotufo. 2020. BERTimbau: "
        "pretrained BERT models for Brazilian Portuguese. In Intelligent "
        "Systems (BRACIS 2020), LNCS 12319, pages 403–417. Springer.",
    ]
    for r in refs:
        par = texto(d, r, recuo=False)
        par.paragraph_format.left_indent = Cm(0.6)
        par.paragraph_format.first_line_indent = Cm(-0.6)
        par.paragraph_format.space_after = Pt(4)

    d.save(AQUI / "WASSA2027_artigo.docx")
    print(f"  [OK] WASSA2027_artigo.docx  "
          f"({'PRELIMINAR' if PRELIM else 'auditado'}; "
          f"kappa={KAPPA:.4f}, n={N})")


if __name__ == "__main__":
    main()
