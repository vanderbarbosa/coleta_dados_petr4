# -*- coding: utf-8 -*-
# ==============================================================================
#  _art.py — construtor de documentos e carga dos dados reais para as tres
#  propostas de artigo de novembro/2026.
#
#  REGRA DO PROJETO: nenhum numero e digitado aqui. Tudo vem dos JSON de
#  resultado em CVM/dados/. E nenhuma chave de citacao e escrita sem estar no
#  references.bib — a lista CHAVES_OK abaixo foi conferida contra o arquivo.
# ==============================================================================
import json
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
DADOS = RAIZ / "CVM" / "dados"

# o modulo de escopo vive no pacote do seminario, que e a fonte unica de
# verdade sobre a que papel cada resultado se refere. Importa de la em vez de
# duplicar os textos aqui: se a amostra mudar, muda nos dois lugares de uma vez.
sys.path.insert(0, str(RAIZ / "seminario_novembro2026"))
from _escopo import escopo_de  # noqa: E402

AZUL = RGBColor(0x1F, 0x38, 0x64)
CINZA = RGBColor(0x59, 0x59, 0x59)
VINHO = RGBColor(0x81, 0x05, 0x39)


def jload(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


EV = jload("estudo_evento_resultado.json")        # 16.437 eventos, por DATA
JAN = jload("janelas_do_evento.json")             # as 4 janelas, decompostas dia a dia
FOCO = jload("petr4_em_foco.json")                # o ativo central ao lado do agregado
EPP = jload("estudo_evento_por_papel.json")       # recorte por papel
A1 = jload("numeros_artigo1.json")                # subconjunto APOS 17h
MOV = jload("quanto_a_noticia_move.json")         # PETR4, por tipo de noite
TOP = jload("comparativo_top10_acoes.json")
PGX = jload("prophet_vs_garch_svm_xgboost.json")
PAN = jload("retorno_anormal_e_painel.json")
REX = jload("reexecucao_alvo_anormal.json")
PER = jload("periodo_teste.json")
TICKERS = list(PGX["papeis"].keys())

# chaves CONFERIDAS em Exame_qualificacao/PesquisaMestrado_Qualificacao/references.bib
CHAVES_OK = {
    "corsi_simple_2009", "bollerslev_generalized_1986", "engle_autoregressive_1982",
    "cortes_support_1995", "chen_xgboost_2016", "santos_finbert_2023",
    "souza_bertimbau_2020", "fama_efficient_1970", "fama_market_1998",
    "tetlock_giving_2007", "tetlock_more_2008", "halouskova_forecasting_2025",
    "bodilsen_exploiting_2025", "parkinson_extreme_1980", "efron_bootstrap_1992",
    "diebold_comparing_1995", "hansen_forecast_2005", "patton_volatility_2011",
    "loughran_when_2011", "loughran_textual_2016", "silva_o_2018",
    "nizer_metodo_2011", "cardoso_whats_nodate", "narde_classificacao_nodate",
    "koenker_regression_1978", "granger_investigating_1969", "taylor_forecasting_2018",
    "cohen_coefficient_1960", "araci_finbert_2019", "huang_finbert_2023",
    "yang_finbert_2020", "de_bondt_does_1985", "rozin_negativity_2001",
    "baumeister_bad_2001", "malkiel_efficient_2003", "antweiler_is_2004",
    "garcia_sentiment_2013", "gros-klusmann_when_2011", "glosten_relation_1993",
    "andersen_answering_1998", "barak_fusion_2017", "nobre_combining_2019",
    "oliveira_impact_2017", "schumaker_quantitative_2009", "vaswani_attention_2017",
    "devlin_bert_2019",
}

# Referencias por extenso, para o docx. So entram chaves de CHAVES_OK.
REF = {
    "andersen_answering_1998": "ANDERSEN, T. G.; BOLLERSLEV, T. Answering the skeptics: yes, "
        "standard volatility models do provide accurate forecasts. International Economic "
        "Review, v. 39, n. 4, p. 885–905, 1998.",
    "antweiler_is_2004": "ANTWEILER, W.; FRANK, M. Z. Is all that talk just noise? The "
        "information content of internet stock message boards. The Journal of Finance, v. 59, "
        "n. 3, p. 1259–1294, 2004.",
    "araci_finbert_2019": "ARACI, D. FinBERT: financial sentiment analysis with pre-trained "
        "language models. arXiv:1908.10063, 2019.",
    "barak_fusion_2017": "BARAK, S.; ARJMAND, A.; ORTOBELLI, S. Fusion of multiple diverse "
        "predictors in stock market. Information Fusion, v. 36, p. 90–102, 2017.",
    "baumeister_bad_2001": "BAUMEISTER, R. F. et al. Bad is stronger than good. Review of "
        "General Psychology, v. 5, n. 4, p. 323–370, 2001.",
    "bodilsen_exploiting_2025": "BODILSEN, S.; LUNDE, A. Exploiting news analytics for "
        "volatility forecasting. 2025.",
    "bollerslev_generalized_1986": "BOLLERSLEV, T. Generalized autoregressive conditional "
        "heteroskedasticity. Journal of Econometrics, v. 31, n. 3, p. 307–327, 1986.",
    "cardoso_whats_nodate": "CARDOSO, et al. What's in the news? Sentiment analysis applied to "
        "the Brazilian stock market.",
    "chen_xgboost_2016": "CHEN, T.; GUESTRIN, C. XGBoost: a scalable tree boosting system. In: "
        "Proceedings of the 22nd ACM SIGKDD, p. 785–794, 2016.",
    "cohen_coefficient_1960": "COHEN, J. A coefficient of agreement for nominal scales. "
        "Educational and Psychological Measurement, v. 20, n. 1, p. 37–46, 1960.",
    "corsi_simple_2009": "CORSI, F. A simple approximate long-memory model of realized "
        "volatility. Journal of Financial Econometrics, v. 7, n. 2, p. 174–196, 2009.",
    "cortes_support_1995": "CORTES, C.; VAPNIK, V. Support-vector networks. Machine Learning, "
        "v. 20, n. 3, p. 273–297, 1995.",
    "de_bondt_does_1985": "DE BONDT, W. F. M.; THALER, R. Does the stock market overreact? "
        "The Journal of Finance, v. 40, n. 3, p. 793–805, 1985.",
    "devlin_bert_2019": "DEVLIN, J. et al. BERT: pre-training of deep bidirectional "
        "transformers for language understanding. In: NAACL-HLT, 2019.",
    "diebold_comparing_1995": "DIEBOLD, F. X.; MARIANO, R. S. Comparing predictive accuracy. "
        "Journal of Business & Economic Statistics, v. 13, n. 3, p. 253–263, 1995.",
    "efron_bootstrap_1992": "EFRON, B.; TIBSHIRANI, R. Bootstrap methods for standard errors, "
        "confidence intervals, and other measures of statistical accuracy. Statistical "
        "Science, v. 1, n. 1, p. 54–75, 1992.",
    "engle_autoregressive_1982": "ENGLE, R. F. Autoregressive conditional heteroscedasticity "
        "with estimates of the variance of United Kingdom inflation. Econometrica, v. 50, "
        "n. 4, p. 987–1007, 1982.",
    "fama_efficient_1970": "FAMA, E. F. Efficient capital markets: a review of theory and "
        "empirical work. The Journal of Finance, v. 25, n. 2, p. 383–417, 1970.",
    "fama_market_1998": "FAMA, E. F. Market efficiency, long-term returns, and behavioral "
        "finance. Journal of Financial Economics, v. 49, n. 3, p. 283–306, 1998.",
    "garcia_sentiment_2013": "GARCIA, D. Sentiment during recessions. The Journal of Finance, "
        "v. 68, n. 3, p. 1267–1300, 2013.",
    "glosten_relation_1993": "GLOSTEN, L. R.; JAGANNATHAN, R.; RUNKLE, D. E. On the relation "
        "between the expected value and the volatility of the nominal excess return on "
        "stocks. The Journal of Finance, v. 48, n. 5, p. 1779–1801, 1993.",
    "granger_investigating_1969": "GRANGER, C. W. J. Investigating causal relations by "
        "econometric models and cross-spectral methods. Econometrica, v. 37, n. 3, "
        "p. 424–438, 1969.",
    "gros-klusmann_when_2011": "GROSS-KLUSSMANN, A.; HAUTSCH, N. When machines read the news: "
        "using automated text analytics to quantify high frequency news-implied market "
        "reactions. Journal of Empirical Finance, v. 18, n. 2, p. 321–340, 2011.",
    "halouskova_forecasting_2025": "HALOUSKOVÁ, M.; LYÓCSA, Š. Forecasting stock market "
        "volatility with news. 2025.",
    "hansen_forecast_2005": "HANSEN, P. R.; LUNDE, A. A forecast comparison of volatility "
        "models: does anything beat a GARCH(1,1)? Journal of Applied Econometrics, v. 20, "
        "n. 7, p. 873–889, 2005.",
    "huang_finbert_2023": "HUANG, A. H.; WANG, H.; YANG, Y. FinBERT: a large language model "
        "for extracting information from financial text. Contemporary Accounting Research, "
        "v. 40, n. 2, p. 806–841, 2023.",
    "koenker_regression_1978": "KOENKER, R.; BASSETT, G. Regression quantiles. Econometrica, "
        "v. 46, n. 1, p. 33–50, 1978.",
    "loughran_textual_2016": "LOUGHRAN, T.; MCDONALD, B. Textual analysis in accounting and "
        "finance: a survey. Journal of Accounting Research, v. 54, n. 4, p. 1187–1230, 2016.",
    "loughran_when_2011": "LOUGHRAN, T.; MCDONALD, B. When is a liability not a liability? "
        "Textual analysis, dictionaries, and 10-Ks. The Journal of Finance, v. 66, n. 1, "
        "p. 35–65, 2011.",
    "malkiel_efficient_2003": "MALKIEL, B. G. The efficient market hypothesis and its critics. "
        "Journal of Economic Perspectives, v. 17, n. 1, p. 59–82, 2003.",
    "narde_classificacao_nodate": "NARDE, et al. Classificação de notícias em português.",
    "nizer_metodo_2011": "NIZER, P. S. M.; NIEVOLA, J. C. Método para predição do mercado de "
        "ações baseado em mineração de textos de notícias. 2011.",
    "nobre_combining_2019": "NOBRE, J.; NEVES, R. F. Combining principal component analysis, "
        "discrete wavelet transform and XGBoost to trade in the financial markets. Expert "
        "Systems with Applications, v. 125, p. 181–194, 2019.",
    "oliveira_impact_2017": "OLIVEIRA, N.; CORTEZ, P.; AREAL, N. The impact of microblogging "
        "data for stock market prediction. Expert Systems with Applications, v. 73, "
        "p. 125–144, 2017.",
    "parkinson_extreme_1980": "PARKINSON, M. The extreme value method for estimating the "
        "variance of the rate of return. The Journal of Business, v. 53, n. 1, p. 61–65, 1980.",
    "patton_volatility_2011": "PATTON, A. J. Volatility forecast comparison using imperfect "
        "volatility proxies. Journal of Econometrics, v. 160, n. 1, p. 246–256, 2011.",
    "rozin_negativity_2001": "ROZIN, P.; ROYZMAN, E. B. Negativity bias, negativity dominance, "
        "and contagion. Personality and Social Psychology Review, v. 5, n. 4, p. 296–320, 2001.",
    "santos_finbert_2023": "SANTOS, L. L. et al. FinBERT-PT-BR: análise de sentimentos de "
        "textos em português do mercado financeiro. 2023.",
    "schumaker_quantitative_2009": "SCHUMAKER, R. P.; CHEN, H. Textual analysis of stock "
        "market prediction using breaking financial news. ACM Transactions on Information "
        "Systems, v. 27, n. 2, p. 1–19, 2009.",
    "silva_o_2018": "SILVA, et al. O impacto de notícias no mercado de ações brasileiro. 2018.",
    "souza_bertimbau_2020": "SOUZA, F.; NOGUEIRA, R.; LOTUFO, R. BERTimbau: pretrained BERT "
        "models for Brazilian Portuguese. In: BRACIS, 2020.",
    "taylor_forecasting_2018": "TAYLOR, S. J.; LETHAM, B. Forecasting at scale. The American "
        "Statistician, v. 72, n. 1, p. 37–45, 2018.",
    "tetlock_giving_2007": "TETLOCK, P. C. Giving content to investor sentiment: the role of "
        "media in the stock market. The Journal of Finance, v. 62, n. 3, p. 1139–1168, 2007.",
    "tetlock_more_2008": "TETLOCK, P. C.; SAAR-TSECHANSKY, M.; MACSKASSY, S. More than words: "
        "quantifying language to measure firms' fundamentals. The Journal of Finance, v. 63, "
        "n. 3, p. 1437–1467, 2008.",
    "vaswani_attention_2017": "VASWANI, A. et al. Attention is all you need. In: NIPS, 2017.",
    "yang_finbert_2020": "YANG, Y.; UY, M. C. S.; HUANG, A. FinBERT: a pretrained language "
        "model for financial communications. arXiv:2006.08097, 2020.",
}

assert set(REF) <= CHAVES_OK, f"referencia sem chave conferida: {set(REF) - CHAVES_OK}"


# ── formatacao de numeros ───────────────────────────────────────────────────
def num(x, c=1):
    return f"{x:,.{c}f}".replace(",", "@").replace(".", ",").replace("@", ".")


_SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def pval(p, rotulo=True):
    """Valor-p. Quatro a cinco casas na faixa 0,001–0,01 para nao arredondar
    um resultado para o lado errado do limiar de Bonferroni."""
    pre = "p = " if rotulo else ""
    if p >= 0.01:
        return pre + num(p, 3)
    if p >= 0.001:
        return pre + num(p, 5)
    e, v = 0, p
    while v < 1:
        v *= 10
        e += 1
    return pre + f"{num(v, 1)}×10⁻{str(e).translate(_SUP)}"


def pp(x, c=2):
    s = "+" if x > 0 else ("−" if x < 0 else "")
    return f"{s}{num(abs(x), c)} pp"


def pct(x, c=1, sinal=False):
    s = "+" if (sinal and x > 0) else ("−" if x < 0 else "")
    return f"{s}{num(abs(x), c)}%"


def dbr(iso):
    return "/".join(reversed(iso.split("-")))


JANELA_TESTE = f"{dbr(PER['teste']['inicio'])} a {dbr(PER['teste']['fim'])}"
N_TESTE = PER["teste"]["pregoes"]


# ── construtor de documento ─────────────────────────────────────────────────
class Artigo:
    def __init__(self):
        self.doc = Document()
        self.doc.styles["Normal"].font.name = "Arial"
        self.doc.styles["Normal"].font.size = Pt(10.5)
        for s in self.doc.sections:
            s.left_margin = s.right_margin = Inches(0.95)
            s.top_margin = s.bottom_margin = Inches(0.85)
        self._tab = 0
        self._refs = set()

    # -- blocos --
    def capa(self, titulo, subtitulo, situacao):
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(titulo)
        r.bold = True
        r.font.size = Pt(16)
        r.font.color.rgb = AZUL
        if subtitulo:
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(subtitulo)
            r.italic = True
            r.font.size = Pt(11)
            r.font.color.rgb = CINZA
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run("Vanderlei Barbosa da Silva · Julio Cesar Nievola · "
                      "Emerson Cabrera Paraiso\nPPGIa / PUCPR")
        r.font.size = Pt(10)
        self.caixa(situacao)
        return self

    def h1(self, t):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(8)
        r = p.add_run(t)
        r.bold = True
        r.font.size = Pt(13)
        r.font.color.rgb = AZUL
        pPr = p._p.get_or_add_pPr()
        bd = OxmlElement("w:pBdr")
        bt = OxmlElement("w:bottom")
        bt.set(qn("w:val"), "single")
        bt.set(qn("w:sz"), "6")
        bt.set(qn("w:color"), "1F3864")
        bd.append(bt)
        pPr.append(bd)
        return self

    def h2(self, t):
        p = self.doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run(t)
        r.bold = True
        r.font.size = Pt(11)
        r.font.color.rgb = AZUL
        return self

    def p(self, t, size=10.5, it=False, cor=None, depois=7):
        par = self.doc.add_paragraph()
        par.paragraph_format.space_after = Pt(depois)
        par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for i, parte in enumerate(t.split("**")):
            if not parte:
                continue
            r = par.add_run(parte)
            r.bold = (i % 2 == 1)
            r.font.size = Pt(size)
            r.italic = it
            if cor is not None:
                r.font.color.rgb = cor
        return self

    def nota(self, t):
        return self.p(t, size=9, it=True, cor=CINZA, depois=10)

    def marc(self, t, num_lista=False):
        par = self.doc.add_paragraph(style="List Number" if num_lista else "List Bullet")
        par.paragraph_format.space_after = Pt(3)
        par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for i, parte in enumerate(t.split("**")):
            if not parte:
                continue
            r = par.add_run(parte)
            r.bold = (i % 2 == 1)
            r.font.size = Pt(10.5)
        return self

    def caixa(self, t):
        par = self.doc.add_paragraph()
        par.paragraph_format.space_before = Pt(8)
        par.paragraph_format.space_after = Pt(10)
        par.paragraph_format.left_indent = Inches(0.1)
        par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for i, parte in enumerate(t.split("**")):
            if not parte:
                continue
            r = par.add_run(parte)
            r.bold = (i % 2 == 1)
            r.font.size = Pt(10.5)
        pPr = par._p.get_or_add_pPr()
        sh = OxmlElement("w:shd")
        sh.set(qn("w:val"), "clear")
        sh.set(qn("w:fill"), "F2F5FB")
        pPr.append(sh)
        bd = OxmlElement("w:pBdr")
        for lado, szb in (("left", "18"), ("top", "4"), ("bottom", "4"), ("right", "4")):
            e = OxmlElement(f"w:{lado}")
            e.set(qn("w:val"), "single")
            e.set(qn("w:sz"), szb)
            e.set(qn("w:color"), "1F3864")
            bd.append(e)
        pPr.append(bd)
        return self

    def alerta(self, t):
        """Caixa amarela: ponto que exige decisao dos orientadores."""
        par = self.doc.add_paragraph()
        par.paragraph_format.space_before = Pt(8)
        par.paragraph_format.space_after = Pt(10)
        par.paragraph_format.left_indent = Inches(0.1)
        par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        for i, parte in enumerate(t.split("**")):
            if not parte:
                continue
            r = par.add_run(parte)
            r.bold = (i % 2 == 1)
            r.font.size = Pt(10.5)
        pPr = par._p.get_or_add_pPr()
        sh = OxmlElement("w:shd")
        sh.set(qn("w:val"), "clear")
        sh.set(qn("w:fill"), "FFF2CC")
        pPr.append(sh)
        bd = OxmlElement("w:pBdr")
        for lado, szb in (("left", "18"), ("top", "4"), ("bottom", "4"), ("right", "4")):
            e = OxmlElement(f"w:{lado}")
            e.set(qn("w:val"), "single")
            e.set(qn("w:sz"), szb)
            e.set(qn("w:color"), "BF8F00")
            bd.append(e)
        pPr.append(bd)
        return self

    def linha_escopo(self, esc):
        """Diz A QUE PAPEL OU PAPEIS a tabela se refere. Obrigatoria.

        Um artigo circula fora do contexto da dissertacao: o leitor nao tem
        como saber se a tabela e da PETR4, dos dez papeis ou das 54 companhias
        da CVM. `esc="META"` e a unica forma de omitir, e declara de proposito
        que a tabela nao traz dado de papel nenhum.
        """
        texto = escopo_de(esc)
        if not texto:
            return None
        par = self.doc.add_paragraph()
        par.paragraph_format.space_before = Pt(2)
        par.paragraph_format.space_after = Pt(4)
        for i, pedaco in enumerate(texto.split("**")):
            if not pedaco:
                continue
            r = par.add_run(pedaco)
            r.bold = (i % 2 == 1)
            r.italic = True
            r.font.size = Pt(8.5)
            r.font.color.rgb = VINHO if (i % 2 == 1) else CINZA
        return par

    def tab(self, legenda, cab, linhas, esc, larguras=None, sz=9, nota=None):
        self._tab += 1
        if legenda:
            par = self.doc.add_paragraph()
            par.paragraph_format.space_before = Pt(8)
            par.paragraph_format.space_after = Pt(3)
            r = par.add_run(f"Tabela {self._tab} — {legenda}")
            r.bold = True
            r.font.size = Pt(9.5)
        self.linha_escopo(esc)
        t = self.doc.add_table(rows=1, cols=len(cab))
        t.style = "Table Grid"
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        for j, c in enumerate(cab):
            cel = t.rows[0].cells[j]
            cel.text = ""
            r = cel.paragraphs[0].add_run(str(c))
            r.bold = True
            r.font.size = Pt(sz)
            r.font.color.rgb = AZUL
            sh = OxmlElement("w:shd")
            sh.set(qn("w:val"), "clear")
            sh.set(qn("w:fill"), "D9E2F3")
            cel._tc.get_or_add_tcPr().append(sh)
        for linha in linhas:
            cells = t.add_row().cells
            for j, v in enumerate(linha):
                cells[j].text = ""
                par = cells[j].paragraphs[0]
                for i, parte in enumerate(str(v).split("**")):
                    if not parte:
                        continue
                    r = par.add_run(parte)
                    r.bold = (i % 2 == 1)
                    r.font.size = Pt(sz)
        if larguras:
            for j, w in enumerate(larguras):
                for row in t.rows:
                    row.cells[j].width = Inches(w)
        self.doc.add_paragraph().paragraph_format.space_after = Pt(2)
        if nota:
            self.nota(nota)
        return self

    def cita(self, *chaves):
        for c in chaves:
            if c not in CHAVES_OK:
                raise SystemExit(f"chave de citacao NAO conferida no bib: {c}")
            self._refs.add(c)
        return self

    def referencias(self):
        self.h1("Referências")
        self.nota("Somente obras já presentes no references.bib do projeto. Nenhuma chave foi "
                  "criada para este documento.")
        for c in sorted(self._refs, key=lambda k: REF[k]):
            par = self.doc.add_paragraph()
            par.paragraph_format.space_after = Pt(5)
            par.paragraph_format.left_indent = Inches(0.3)
            par.paragraph_format.first_line_indent = Inches(-0.3)
            r = par.add_run(REF[c])
            r.font.size = Pt(9.5)
        return self

    def salvar(self, nome):
        caminho = AQUI / nome
        self.doc.save(str(caminho))
        print(f"gerado: {nome}")
        return caminho
