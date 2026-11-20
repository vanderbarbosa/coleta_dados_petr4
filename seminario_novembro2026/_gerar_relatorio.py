# -*- coding: utf-8 -*-
# ==============================================================================
#  _gerar_relatorio.py — gera 03_RELATORIO_DETALHADO_POS_JULHO.docx
#
#  O relatorio completo do que foi feito depois de julho de 2026, com tabelas,
#  graficos e, em cada bloco de resultado, tres leituras: o que foi medido,
#  como ler o numero, e o que dizer no seminario.
#
#  Depende de _gerar_graficos.py (as PNG) e dos JSON de CVM/dados/.
#  Uso: python _gerar_graficos.py && python _gerar_relatorio.py
# ==============================================================================
import json
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

from _escopo import escopo_de

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"
GRAF = AQUI / "graficos"
SAIDA = AQUI / "03_RELATORIO_DETALHADO_POS_JULHO.docx"

AZUL = RGBColor(0x1F, 0x38, 0x64)
CINZA = RGBColor(0x59, 0x59, 0x59)
VINHO = RGBColor(0x81, 0x05, 0x39)


def jload(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


EV = jload("estudo_evento_resultado.json")
JAN = jload("janelas_do_evento.json")      # as 4 janelas, decompostas dia a dia
FOCO = jload("petr4_em_foco.json")         # o ativo central ao lado de cada agregado
EPP = jload("estudo_evento_por_papel.json")
A1 = jload("numeros_artigo1.json")
MOV = jload("quanto_a_noticia_move.json")
TOP = jload("comparativo_top10_acoes.json")
PGX = jload("prophet_vs_garch_svm_xgboost.json")
SIM = jload("simulacao_reais_por_investidor.json")
PAN = jload("retorno_anormal_e_painel.json")
REX = jload("reexecucao_alvo_anormal.json")
PER = jload("periodo_teste.json")
FUN = jload("funil_de_dados.json")
TICKERS = list(PGX["papeis"].keys())

CH_MC = ["SVM-RBF — FR acrescenta sobre só preço?",
         "XGBoost — FR acrescenta sobre só preço?",
         "SVM-RBF — TODOS acrescentam sobre só preço?",
         "XGBoost — TODOS acrescentam sobre só preço?"]
_ps, _novo, _ant = [], 0, 0
for _d in TOP["papeis"].values():
    for _k in CH_MC:
        _v = _d["mcnemar"][_k]
        _ps.append(_v["p"])
        _novo += _v["acertos_so_do_novo"]
        _ant += _v["acertos_so_do_antigo"]


def num(x, c=1):
    return f"{x:,.{c}f}".replace(",", "@").replace(".", ",").replace("@", ".")


_SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def pval(p, rot=True):
    pre = "p = " if rot else ""
    if p >= 0.01:
        return pre + num(p, 3)
    if p >= 0.001:
        return pre + num(p, 5)
    e, v = 0, p
    while v < 1:
        v *= 10
        e += 1
    return pre + f"{num(v, 1)}×10⁻{str(e).translate(_SUP)}"


def pct(x, c=1, s=False):
    sg = "+" if (s and x > 0) else ("−" if x < 0 else "")
    return f"{sg}{num(abs(x), c)}%"


def pp(x, c=2):
    sg = "+" if x > 0 else ("−" if x < 0 else "")
    return f"{sg}{num(abs(x), c)} pp"


def dbr(iso):
    return "/".join(reversed(iso.split("-")))


JANELA = f"{dbr(PER['teste']['inicio'])} a {dbr(PER['teste']['fim'])}"
N_TESTE = PER["teste"]["pregoes"]
ANOS = str(PER["teste"]["anos"]).replace(".", ",")

doc = Document()
doc.styles["Normal"].font.name = "Arial"
doc.styles["Normal"].font.size = Pt(10.5)
for s in doc.sections:
    s.left_margin = s.right_margin = Inches(0.9)
    s.top_margin = s.bottom_margin = Inches(0.8)

_fig = [0]
_tab = [0]


def _shade(par, fill, borda):
    pPr = par._p.get_or_add_pPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), fill)
    pPr.append(sh)
    bd = OxmlElement("w:pBdr")
    for lado, sz in (("left", "18"), ("top", "4"), ("bottom", "4"), ("right", "4")):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), sz)
        e.set(qn("w:color"), borda)
        bd.append(e)
    pPr.append(bd)


def parte(t):
    doc.add_page_break()
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(19)
    r.font.color.rgb = AZUL


def h1(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(7)
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = AZUL
    pPr = p._p.get_or_add_pPr()
    bd = OxmlElement("w:pBdr")
    bt = OxmlElement("w:bottom")
    bt.set(qn("w:val"), "single")
    bt.set(qn("w:sz"), "6")
    bt.set(qn("w:color"), "1F3864")
    bd.append(bt)
    pPr.append(bd)


def h2(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = AZUL


def par(t, size=10.5, it=False, cor=None, depois=7, just=True):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(depois)
    if just:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for i, parte_ in enumerate(t.split("**")):
        if not parte_:
            continue
        r = p.add_run(parte_)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(size)
        r.italic = it
        if cor is not None:
            r.font.color.rgb = cor
    return p


def nota(t):
    return par(t, size=9, it=True, cor=CINZA, depois=10)


def marc(t, n=False, size=10.5):
    p = doc.add_paragraph(style="List Number" if n else "List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for i, parte_ in enumerate(t.split("**")):
        if not parte_:
            continue
        r = p.add_run(parte_)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(size)


def caixa(t, fill="F2F5FB", borda="1F3864"):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.left_indent = Inches(0.1)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for i, parte_ in enumerate(t.split("**")):
        if not parte_:
            continue
        r = p.add_run(parte_)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(10.5)
    _shade(p, fill, borda)
    return p


def falar(t):
    """O que dizer no seminario — caixa amarela."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.left_indent = Inches(0.1)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run("O QUE DIZER NO SEMINÁRIO:  ")
    r.bold = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = VINHO
    for i, parte_ in enumerate(t.split("**")):
        if not parte_:
            continue
        r = p.add_run(parte_)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(10.5)
    _shade(p, "FFF2CC", "BF8F00")
    return p


def _linha_escopo(esc, antes=2, depois=4):
    """A linha que diz A QUE PAPEL OU PAPEIS o numero se refere.

    Obrigatoria em toda tabela e todo grafico. `esc="META"` e a unica forma de
    omiti-la, e declara de proposito que a tabela nao traz dado de papel
    nenhum (cronograma, glossario, lista de abas).
    """
    texto = escopo_de(esc)
    if not texto:
        return None
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(antes)
    p.paragraph_format.space_after = Pt(depois)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    for i, pedaco in enumerate(texto.split("**")):
        if not pedaco:
            continue
        r = p.add_run(pedaco)
        r.bold = (i % 2 == 1)
        r.italic = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = VINHO if (i % 2 == 1) else CINZA
    return p


def petr4(t):
    """O valor do ATIVO CENTRAL, destacado ao lado do agregado.

    Pedido do mestrando em 20/11/2026: uma tabela cuja unica linha e a media de
    dez papeis deixa invisivel o ativo do titulo da dissertacao. A caixa e
    vinho para se distinguir da caixa azul (leitura) e da amarela (o que
    dizer), e o rotulo diz PETR4 para que o olho a encontre folheando.
    """
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.left_indent = Inches(0.1)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p.add_run("PETR4, O ATIVO DA DISSERTAÇÃO:  ")
    r.bold = True
    r.font.size = Pt(9.5)
    r.font.color.rgb = VINHO
    for i, parte_ in enumerate(t.split("**")):
        if not parte_:
            continue
        r = p.add_run(parte_)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(10.5)
    _shade(p, "FBF2F6", "810539")
    return p


def fig(nome, legenda, esc, largura=6.3):
    _fig[0] += 1
    doc.add_picture(str(GRAF / nome), width=Inches(largura))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(f"Figura {_fig[0]} — {legenda}")
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = CINZA
    e = _linha_escopo(esc, antes=0, depois=10)
    if e is not None:
        e.alignment = WD_ALIGN_PARAGRAPH.CENTER


def tab(legenda, cab, linhas, esc, larguras=None, sz=9, nt=None):
    _tab[0] += 1
    if legenda:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(f"Tabela {_tab[0]} — {legenda}")
        r.bold = True
        r.font.size = Pt(9.5)
    _linha_escopo(esc)
    t = doc.add_table(rows=1, cols=len(cab))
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
            p = cells[j].paragraphs[0]
            for i, parte_ in enumerate(str(v).split("**")):
                if not parte_:
                    continue
                r = p.add_run(parte_)
                r.bold = (i % 2 == 1)
                r.font.size = Pt(sz)
    if larguras:
        for j, w in enumerate(larguras):
            for row in t.rows:
                row.cells[j].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    if nt:
        nota(nt)
    return t
