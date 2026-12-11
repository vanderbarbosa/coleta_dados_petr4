# -*- coding: utf-8 -*-
# ==============================================================================
#   MARKDOWN -> WORD, para os documentos de revisao
#
#   Por que existe: os documentos que vao para a revisao dos orientadores --
#   planejamento, pedacos do artigo, parecer -- sao escritos em Markdown,
#   porque o Markdown versiona bem no git e o .docx nao. Mas quem revisa le
#   em Word. Entao o .md e a fonte e o .docx e a saida, regerada a cada
#   mudanca.
#
#   NUNCA editar o .docx: a proxima geracao o sobrescreve. Toda correcao vai
#   no .md.
#
#   O QUE ENTENDE
#     # ## ### ####     titulos
#     - item / * item   marcadores, com recuo por nivel
#     1. item           lista numerada
#     | a | b |         tabela (com a linha de tracos abaixo do cabecalho)
#     > texto           citacao -- recuada, cinza, com barra a esquerda
#     ``` ... ```       bloco de codigo, em monoespacada
#     ---               separador
#     **negrito** `codigo` *italico*
#
#   USO
#     python _md_para_docx.py arquivo.md [outro.md ...]
#     ou  import _md_para_docx as M ; M.converte(caminho)
#
#   ARMADILHA: um .docx aberto no Word trava a escrita e sai
#   PermissionError: [Errno 13]. Fechar o arquivo antes de rodar.
# ==============================================================================
import io
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

INLINE = re.compile(r"\*\*(.+?)\*\*|`(.+?)`|\*(.+?)\*")
AZUL = RGBColor(0x1F, 0x3A, 0x5F)
CINZA = RGBColor(0x44, 0x44, 0x44)


def escreve_inline(par, texto):
    """Aplica negrito, codigo e italico dentro de um paragrafo."""
    pos = 0
    for m in INLINE.finditer(texto):
        if m.start() > pos:
            par.add_run(texto[pos:m.start()])
        neg, cod, ital = m.group(1), m.group(2), m.group(3)
        if neg is not None:
            par.add_run(neg).bold = True
        elif cod is not None:
            r = par.add_run(cod)
            r.font.name = "Consolas"
            r.font.size = Pt(9.5)
        else:
            par.add_run(ital).italic = True
        pos = m.end()
    if pos < len(texto):
        par.add_run(texto[pos:])
    return par


def limpa_latex(s):
    """Tira a marcacao de LaTeX que aparece citada dentro do texto."""
    s = s.replace("\\textit{", "").replace("\\emph{", "").replace("$", "")
    s = re.sub(r"\{,\}", ",", s)
    s = s.replace("\\beta", "beta").replace("\\ref", "ref")
    return re.sub(r"R\^2", "R²", s)


def _barra_esquerda(par):
    """Barra vertical a esquerda, para marcar a citacao."""
    pPr = par._p.get_or_add_pPr()
    bd = OxmlElement("w:pBdr")
    el = OxmlElement("w:left")
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), "12")
    el.set(qn("w:space"), "8")
    el.set(qn("w:color"), "9AA7B4")
    bd.append(el)
    pPr.append(bd)


def converte(md, docx=None):
    """Grava o .docx ao lado do .md e devolve o caminho."""
    md = Path(md)
    docx = Path(docx) if docx else md.with_suffix(".docx")
    linhas = io.open(md, encoding="utf-8").read().split("\n")

    doc = Document()
    est = doc.styles["Normal"]
    est.font.name = "Calibri"
    est.font.size = Pt(11)
    for s in doc.sections:
        s.left_margin = s.right_margin = Cm(2.5)

    i = 0
    while i < len(linhas):
        ln = linhas[i].rstrip()

        if not ln.strip():
            i += 1
            continue

        if ln.strip() in ("---", "***", "___"):
            doc.add_paragraph()
            i += 1
            continue

        # -------------------------------------------------- bloco de codigo
        if ln.lstrip().startswith("```"):
            i += 1
            bloco = []
            while i < len(linhas) and not linhas[i].lstrip().startswith("```"):
                bloco.append(linhas[i])
                i += 1
            i += 1
            for t in bloco:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.7)
                p.paragraph_format.space_after = Pt(0)
                r = p.add_run(t)
                r.font.name = "Consolas"
                r.font.size = Pt(9.5)
            doc.add_paragraph()
            continue

        # ---------------------------------------------------------- tabela
        if ln.startswith("|") and i + 1 < len(linhas) and set(
                linhas[i + 1].replace("|", "").replace(" ", "")) <= set("-:") \
                and linhas[i + 1].strip():
            cab = [c.strip() for c in ln.strip("|").split("|")]
            i += 2
            corpo = []
            while i < len(linhas) and linhas[i].startswith("|"):
                corpo.append([c.strip()
                              for c in linhas[i].strip("|").split("|")])
                i += 1
            tab = doc.add_table(rows=1, cols=len(cab))
            tab.style = "Light Grid Accent 1"
            for j, c in enumerate(cab):
                cel = tab.rows[0].cells[j]
                cel.text = ""
                escreve_inline(cel.paragraphs[0], limpa_latex(c))
                for r in cel.paragraphs[0].runs:
                    r.bold = True
            for lin in corpo:
                cels = tab.add_row().cells
                for j, c in enumerate(lin[:len(cab)]):
                    cels[j].text = ""
                    escreve_inline(cels[j].paragraphs[0], limpa_latex(c))
                    for r in cels[j].paragraphs[0].runs:
                        r.font.size = Pt(9.5)
            doc.add_paragraph()
            continue

        # --------------------------------------------------------- citacao
        if ln.lstrip().startswith(">"):
            bloco = []
            while i < len(linhas) and linhas[i].lstrip().startswith(">"):
                bloco.append(linhas[i].lstrip().lstrip(">").strip())
                i += 1
            # linhas em branco dentro da citacao separam paragrafos
            trechos, atual = [], []
            for t in bloco:
                if t:
                    atual.append(t)
                elif atual:
                    trechos.append(" ".join(atual))
                    atual = []
            if atual:
                trechos.append(" ".join(atual))
            for t in trechos:
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.left_indent = Cm(0.7)
                p.paragraph_format.space_after = Pt(6)
                _barra_esquerda(p)
                escreve_inline(p, limpa_latex(t))
                for r in p.runs:
                    r.font.size = Pt(10.5)
                    r.font.color.rgb = CINZA
            continue

        # ---------------------------------------------------------- titulo
        if ln.startswith("#"):
            niv = len(ln) - len(ln.lstrip("#"))
            p = doc.add_heading(level=min(niv, 4))
            p.text = ""
            escreve_inline(p, limpa_latex(ln.lstrip("# ").strip()))
            for r in p.runs:
                r.font.color.rgb = AZUL
            i += 1
            continue

        # ------------------------------------------------------- marcadores
        if ln.lstrip().startswith(("- ", "* ")):
            rec = (len(ln) - len(ln.lstrip())) // 2
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.left_indent = Cm(0.8 + 0.6 * rec)
            escreve_inline(p, limpa_latex(ln.lstrip(" -*")))
            i += 1
            continue

        m = re.match(r"^(\s*)(\d+)\.\s+(.*)$", ln)
        if m:
            p = doc.add_paragraph(style="List Number")
            escreve_inline(p, limpa_latex(m.group(3)))
            i += 1
            continue

        # ------------------------------------------------------- paragrafo
        bloco = [ln]
        i += 1
        while i < len(linhas) and linhas[i].strip() \
                and not linhas[i].startswith(("#", "|", "-", "*", ">")) \
                and linhas[i].strip() != "---":
            bloco.append(linhas[i].strip())
            i += 1
        txt = " ".join(bloco)
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(8)
        if txt.startswith("*") and txt.endswith("*") and not txt.startswith("**"):
            escreve_inline(p, limpa_latex(txt.strip("*")))
            for r in p.runs:
                r.italic = True
                r.font.size = Pt(9.5)
        else:
            escreve_inline(p, limpa_latex(txt))

    doc.save(docx)
    return docx


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("uso: python _md_para_docx.py arquivo.md [...]")
    for arg in sys.argv[1:]:
        for caminho in sorted(Path().glob(arg)) or [Path(arg)]:
            print("  [OK] %s" % converte(caminho).name)
