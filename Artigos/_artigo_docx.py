# -*- coding: utf-8 -*-
# ==============================================================================
#   Formatação comum dos artigos em Word.
#
#   Coluna única, para ser transportado ao template do veículo (ACL no WASSA,
#   SCITEPRESS no ICEIS e no DATA) antes da submissão. O objetivo aqui é um
#   texto limpo e revisável, não a diagramação final.
#
#   Usado por Artigo_WASSA2027, Artigo_ICEIS2027 e Artigo_DATA2027.
# ==============================================================================
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

FONTE = "Times New Roman"


def novo():
    d = Document()
    s = d.sections[0]
    s.top_margin = s.bottom_margin = Cm(2.2)
    s.left_margin = s.right_margin = Cm(2.4)
    n = d.styles["Normal"]
    n.font.name = FONTE
    n.font.size = Pt(10.5)
    n.paragraph_format.space_after = Pt(0)
    n.paragraph_format.line_spacing = 1.08
    return d


def aviso(d, txt):
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = par.add_run(txt)
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = RGBColor(0xB0, 0x3A, 0x2C)
    r.font.name = FONTE


def titulo(d, txt):
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after = Pt(10)
    r = par.add_run(txt)
    r.bold = True
    r.font.size = Pt(15)
    r.font.name = FONTE


def anonimo(d, txt="Anonymous submission\n(authors and affiliation removed "
                   "for double-blind review)"):
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after = Pt(12)
    r = par.add_run(txt)
    r.italic = True
    r.font.size = Pt(10)
    r.font.name = FONTE


def secao(d, txt, nivel=1):
    par = d.add_paragraph()
    par.paragraph_format.space_before = Pt(11)
    par.paragraph_format.space_after = Pt(4)
    r = par.add_run(txt)
    r.bold = True
    r.font.size = Pt(11.5 if nivel == 1 else 10.5)
    r.font.name = FONTE


def texto(d, txt, recuo=True):
    """Marca **assim** vira negrito."""
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    par.paragraph_format.space_after = Pt(5)
    if recuo:
        par.paragraph_format.first_line_indent = Cm(0.5)
    for i, pedaco in enumerate(txt.split("**")):
        r = par.add_run(pedaco)
        r.bold = i % 2 == 1
        r.font.name = FONTE
    return par


def marcador(d, txt):
    par = texto(d, "• " + txt, recuo=False)
    par.paragraph_format.left_indent = Cm(0.5)
    par.paragraph_format.space_after = Pt(3)
    return par


def palavras_chave(d, lista):
    par = d.add_paragraph()
    par.paragraph_format.space_before = Pt(6)
    par.paragraph_format.space_after = Pt(10)
    r = par.add_run(T("Keywords: ", "Palavras-chave: "))
    r.bold = True
    r.font.size = Pt(10)
    r.font.name = FONTE
    r2 = par.add_run("; ".join(lista))
    r2.font.size = Pt(10)
    r2.font.name = FONTE


def legenda(d, txt):
    par = d.add_paragraph()
    par.paragraph_format.space_before = Pt(3)
    par.paragraph_format.space_after = Pt(9)
    for i, pedaco in enumerate(txt.split("**")):
        r = par.add_run(pedaco)
        r.bold = i % 2 == 1
        r.font.size = Pt(9)
        r.font.name = FONTE


def figura(d, caminho, largura=13.0):
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_before = Pt(8)
    par.add_run().add_picture(str(caminho), width=Cm(largura))


def _borda(celula, lados):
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
    """Tabela de três linhas, no estilo das conferências."""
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
        r.font.name = FONTE
        _borda(cel, ("top", "bottom"))
    for li, linha in enumerate(linhas):
        cells = t.add_row().cells
        for i, v in enumerate(linha):
            cells[i].text = ""
            par = cells[i].paragraphs[0]
            par.alignment = (WD_ALIGN_PARAGRAPH.LEFT if i == 0
                             else WD_ALIGN_PARAGRAPH.CENTER)
            r = par.add_run(str(v))
            r.font.size = Pt(9.5)
            r.font.name = FONTE
            r.bold = destaque is not None and li in (
                destaque if isinstance(destaque, (list, tuple)) else [destaque])
            if li == len(linhas) - 1:
                _borda(cells[i], ("bottom",))
    return t


def referencias(d, lista):
    secao(d, "References")
    for r in lista:
        par = texto(d, r, recuo=False)
        par.paragraph_format.left_indent = Cm(0.6)
        par.paragraph_format.first_line_indent = Cm(-0.6)
        par.paragraph_format.space_after = Pt(4)

# ──────────────────────────────────────────────────────────────────────────────
#   Suporte bilíngue
#
#   Cada artigo é escrito uma vez, com os dois idiomas lado a lado, e gerado
#   duas vezes. Manter o par adjacente no código é o que impede que as versões
#   divirjam quando um número muda.
#
#   A versão em português NÃO é para submeter: os seis veículos exigem inglês.
#   Ela serve à leitura dos orientadores e à dissertação.
# ──────────────────────────────────────────────────────────────────────────────
IDIOMA = "en"


def set_idioma(lang):
    global IDIOMA
    assert lang in ("en", "pt"), lang
    IDIOMA = lang


def T(en, pt):
    """Escolhe o texto conforme o idioma corrente."""
    return en if IDIOMA == "en" else pt


def selo_idioma(d):
    """Carimbo no alto da versão em português, para não ser submetida."""
    if IDIOMA != "pt":
        return
    par = d.add_paragraph()
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.space_after = Pt(8)
    r = par.add_run("VERSÃO EM PORTUGUÊS — PARA LEITURA E REVISÃO. "
                    "NÃO É A VERSÃO DE SUBMISSÃO: o veículo exige inglês.")
    r.bold = True
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x1F, 0x38, 0x64)
    r.font.name = FONTE


def anonimo_bi(d):
    quebra = chr(10)
    anonimo(d, T("Anonymous submission" + quebra
                 + "(authors and affiliation removed for double-blind review)",
                 "Submissão anônima" + quebra
                 + "(autores e afiliação removidos para revisão às cegas)"))
