# -*- coding: utf-8 -*-
# ==============================================================================
#  _previa_slide.py — desenha uma previa de um slide a partir das posicoes e
#  tamanhos REAIS lidos do .pptx.
#
#  A exportacao via PowerPoint COM falha nesta maquina e nao ha LibreOffice,
#  de modo que nao havia como CONFERIR o leiaute de um slide antes de entregar
#  — so a geometria em numeros. Esta previa desenha as caixas com o mesmo
#  tamanho de fonte e a mesma largura, e portanto quebra as linhas no mesmo
#  lugar. Nao e um render fiel do PowerPoint; e o suficiente para ver se o
#  texto cabe, se as caixas se sobrepoem e se a hierarquia visual funciona.
#
#  Uso: python _previa_slide.py <arquivo.pptx> <numero-do-slide> [saida.png]
# ==============================================================================
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mpatches          # noqa: E402
import matplotlib.pyplot as plt                # noqa: E402
from pptx import Presentation                  # noqa: E402
from pptx.util import Emu                      # noqa: E402

AQUI = Path(__file__).resolve().parent
L, A = 13.333, 7.5          # polegadas do slide 16:9

# A versao anterior estimava a largura por "0,0069 pol por ponto de corpo".
# A estimativa erra feio na pratica — acentos, maiusculas e digitos tem
# larguras bem diferentes — e o erro so aparece como falso "TEXTO ESTOUROU",
# que faz a previa perder a confianca de quem a usa. Agora a largura e
# MEDIDA no renderizador.
_MED = None


def _larg(txt, sz, bold=False):
    global _MED
    if _MED is None:
        _MED = plt.figure(figsize=(1, 1))
    t = _MED.text(0, 0, txt, fontsize=sz, fontweight="bold" if bold else "normal")
    _MED.canvas.draw()
    bb = t.get_window_extent(renderer=_MED.canvas.get_renderer())
    t.remove()
    return bb.width / _MED.dpi


def envolve(txt, sz, largura, bold=False):
    """Quebra o texto nas linhas que realmente cabem em `largura` polegadas."""
    linhas, atual = [], ""
    for palavra in str(txt).split():
        cand = (atual + " " + palavra).strip()
        if atual and _larg(cand, sz, bold) > largura:
            linhas.append(atual)
            atual = palavra
        else:
            atual = cand
    if atual:
        linhas.append(atual)
    return linhas or [""]


def pol(v):
    return Emu(v).inches if v is not None else 0.0


def cor_de(run, padrao="#303030"):
    try:
        if run.font.color is not None and run.font.color.rgb is not None:
            return "#" + str(run.font.color.rgb)
    except Exception:
        pass
    return padrao


def main() -> None:
    arq = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    num = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    if arq is None or not arq.exists():
        raise SystemExit("uso: python _previa_slide.py <arquivo.pptx> <slide> [saida.png]")
    saida = Path(sys.argv[3]) if len(sys.argv) > 3 else AQUI / f"_previa_s{num}.png"

    prs = Presentation(str(arq))
    slide = prs.slides[num - 1]

    fig, ax = plt.subplots(figsize=(L, A), dpi=96)
    ax.set_xlim(0, L)
    ax.set_ylim(A, 0)
    ax.axis("off")
    ax.add_patch(mpatches.Rectangle((0, 0), L, A, facecolor="white", edgecolor="#cccccc"))

    for sh in slide.shapes:
        x, y = pol(sh.left), pol(sh.top)
        w, h = pol(sh.width), pol(sh.height)

        # a forma com preenchimento (a faixa de destaque) e desenhada antes
        try:
            if sh.fill.type is not None and sh.fill.type == 1:
                fc = "#" + str(sh.fill.fore_color.rgb)
                ec = "#" + str(sh.line.color.rgb) if sh.line.color and \
                    sh.line.color.rgb else "none"
                ax.add_patch(mpatches.FancyBboxPatch(
                    (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.08",
                    facecolor=fc, edgecolor=ec, linewidth=1.6))
        except Exception:
            pass

        if sh.has_table:
            t = sh.table
            larg = [pol(c.width) for c in t.columns]
            alt = h / max(len(t.rows), 1)
            yy = y
            for ri, row in enumerate(t.rows):
                xx = x
                for ci, cel in enumerate(row.cells):
                    cw = larg[ci] if ci < len(larg) else w / len(row.cells)
                    ax.add_patch(mpatches.Rectangle(
                        (xx, yy), cw, alt, facecolor="#D9E2F3" if ri == 0 else "white",
                        edgecolor="#9aa4b8", lw=0.7))
                    sz = max((r.font.size.pt for p_ in cel.text_frame.paragraphs
                              for r in p_.runs if r.font.size), default=11)
                    for k, linha in enumerate(envolve(cel.text.strip(), sz,
                                                      cw - 0.16)[:2]):
                        ax.text(xx + 0.08, yy + 0.17 + k * (sz / 72 * 1.25), linha,
                                fontsize=sz * 0.96, va="baseline", ha="left",
                                color="#1F3864" if ri == 0 else "#303030",
                                fontweight="bold" if ri == 0 else "normal",
                                family="DejaVu Sans")
                    xx += cw
                yy += alt
            continue

        if not sh.has_text_frame or not sh.text_frame.text.strip():
            if not sh.has_text_frame:
                ax.plot([x, x + w], [y, y + h], color="#1F3864", lw=1.2)
            continue

        yy = y + 0.10
        for pa in sh.text_frame.paragraphs:
            if not pa.runs:
                continue
            sz = max((r.font.size.pt for r in pa.runs if r.font.size), default=14)
            texto = "".join(r.text for r in pa.runs)
            bold0 = bool(pa.runs[0].font.bold)
            linhas = envolve(texto, sz, w - 0.40, bold0)
            cor = cor_de(pa.runs[0])
            alt = sz / 72 * 1.28
            for k, linha in enumerate(linhas):
                ax.text(x + 0.22, yy + alt * 0.78, linha,
                        fontsize=sz * 0.96, color=cor,
                        fontweight="bold" if (bold0 and k == 0) else "normal",
                        va="baseline", ha="left", family="DejaVu Sans")
                yy += alt
            yy += (pa.space_after.pt if pa.space_after else 6) / 72

        # contorno tracejado da caixa, para ver se o texto estourou
        ax.add_patch(mpatches.Rectangle((x, y), w, h, fill=False,
                                        edgecolor="#bbbbbb", linestyle=":", lw=0.8))
        # Caixas-ancora (a linha de escopo, por exemplo) sao declaradas mais
        # baixas que a sua unica linha de texto de proposito: a caixa so marca
        # a posicao. Avisar nesses casos so gera ruido — a tolerancia de um
        # quarto de polegada deixa passar a ancora e ainda pega o estouro real.
        if yy > y + h + 0.25:
            ax.text(x + w - 0.1, y + h + 0.16, "TEXTO ESTOUROU A CAIXA",
                    fontsize=9, color="#B42318", ha="right", fontweight="bold")

    fig.savefig(saida, bbox_inches="tight")
    plt.close(fig)
    print(f"previa: {saida.name}  ({arq.name}, slide {num})")


if __name__ == "__main__":
    main()
