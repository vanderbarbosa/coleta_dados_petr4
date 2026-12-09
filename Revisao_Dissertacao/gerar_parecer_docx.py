# -*- coding: utf-8 -*-
"""Converte PARECER.md em PARECER.docx para leitura fora do git.

Fonte: Revisao_Dissertacao/PARECER.md (unica fonte de verdade).
Este script nao cria conteudo; apenas formata o que esta no .md.
"""
import io, os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

AQUI = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(AQUI, "PARECER.md")
OUT = os.path.join(AQUI, "PARECER.docx")

INLINE = re.compile(r"\*\*(.+?)\*\*|`(.+?)`|\*(.+?)\*")


def escreve_inline(par, texto):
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


def limpa_latex(s):
    s = s.replace("\textit{", "").replace("$", "")
    s = re.sub(r"\{,\}", ",", s)
    s = s.replace("\beta", "beta").replace("\ref", "ref")
    s = re.sub(r"R\^2", "R2", s)
    return s


def main():
    linhas = io.open(MD, encoding="utf-8").read().split("\n")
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

        if ln.strip() == "---":
            doc.add_paragraph()
            i += 1
            continue

        # tabela markdown
        if ln.startswith("|") and i + 1 < len(linhas) and set(
                linhas[i + 1].replace("|", "").replace(" ", "")) <= set("-:"):
            cab = [c.strip() for c in ln.strip("|").split("|")]
            i += 2
            corpo = []
            while i < len(linhas) and linhas[i].startswith("|"):
                corpo.append([c.strip() for c in linhas[i].strip("|").split("|")])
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

        if ln.startswith("#"):
            niv = len(ln) - len(ln.lstrip("#"))
            txt = limpa_latex(ln.lstrip("# ").strip())
            p = doc.add_heading(level=min(niv, 4))
            p.text = ""
            escreve_inline(p, txt)
            for r in p.runs:
                r.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)
            i += 1
            continue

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

        # paragrafo: junta linhas ate a proxima em branco
        bloco = [ln]
        i += 1
        while i < len(linhas) and linhas[i].strip() and not linhas[i].startswith(
                ("#", "|", "-", "*")) and linhas[i].strip() != "---":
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

    doc.save(OUT)
    print("gravado:", OUT)


if __name__ == "__main__":
    main()
