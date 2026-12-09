# -*- coding: utf-8 -*-
# ==============================================================================
#   Figuras do artigo do ICEIS 2027 (tema 1 — a hora oficial de entrega).
#   Todos os valores saem de CVM/dados/numeros_artigo1.json.
# ==============================================================================
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt   # noqa: E402
import numpy as np                # noqa: E402

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)
A1 = json.loads((AQUI.parent.parent / "CVM" / "dados" / "numeros_artigo1.json")
                .read_text(encoding="utf-8"))

ESCURO, OCRE, CINZA, VERM = "#1F3864", "#C8853A", "#8A8F98", "#B03A3A"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": "#BBBBBB", "figure.facecolor": "white"})


def fig1_quando():
    """Quando as empresas divulgam: quase 90% fora do horário de negociação."""
    q = A1["quando"]
    rot = ["Before open\n(up to 09:59)", "During session\n(10:00–16:59)",
           "After close\n(17:00 onwards)"]
    val = [q["antes"], q["pregao"], q["depois"]]
    cor = [CINZA, VERM, OCRE]

    fig, ax = plt.subplots(figsize=(5.2, 2.4))
    b = ax.bar(range(3), val, color=cor, width=0.6)
    for bb, v in zip(b, val):
        ax.text(bb.get_x() + bb.get_width() / 2, v + 1.5, f"{v:.1f}%",
                ha="center", fontsize=9.5, weight="bold", color=ESCURO)
    ax.set_xticks(range(3))
    ax.set_xticklabels(rot, fontsize=8.5)
    ax.set_ylabel("share of filings (%)", fontsize=8.5)
    ax.set_ylim(0, max(val) * 1.25)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig1_when.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig1_when.png")


def fig2_teste_decisivo():
    """A validação: quem divulga de manhã move D0; quem divulga à noite, D+1."""
    g = A1["horario"]["grupos"]
    chaves = list(g.keys())
    rot = ["Before open", "During session", "After close"]
    d0 = [g[k]["D0"] for k in chaves]
    d1 = [g[k]["D1"] for k in chaves]
    ns = [g[k]["n"] for k in chaves]

    fig, ax = plt.subplots(figsize=(6.0, 2.7))
    x = np.arange(3)
    w = 0.36
    b0 = ax.bar(x - w / 2, d0, w, color=ESCURO, label="same session (D0)")
    b1 = ax.bar(x + w / 2, d1, w, color=OCRE, label="next session (D+1)")
    for barras, vals in ((b0, d0), (b1, d1)):
        for bb, v in zip(barras, vals):
            ax.text(bb.get_x() + bb.get_width() / 2, v + 0.03, f"{v:.2f}",
                    ha="center", fontsize=8.5, weight="bold", color=ESCURO)
    ax.axhline(1.0, color=CINZA, ls=":", lw=1)
    ax.set_xticks(x)
    ax.set_xticklabels([f"{r}\n(n={n:,})" for r, n in zip(rot, ns)],
                       fontsize=8.5)
    ax.set_ylabel("volatility ratio vs. prior week", fontsize=8.5)
    ax.set_ylim(0, max(d0 + d1) * 1.22)
    ax.legend(frameon=False, fontsize=8.5, ncol=2, loc="upper right")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig2_decisive_test.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig2_decisive_test.png")


def fig3_efeito():
    """O efeito medido contra o piso de controle, e a diferença FR x CM."""
    fr = A1["fr_vs_cm"]
    vol, giro = fr["volatilidade (sacolejo)"], fr["volume negociado"]

    fig, ax = plt.subplots(figsize=(5.4, 2.5))
    x = np.arange(2)
    w = 0.36
    cm = [vol["exc_cm_pct"], giro["exc_cm_pct"]]
    fv = [vol["exc_fr_pct"], giro["exc_fr_pct"]]
    b1 = ax.bar(x - w / 2, cm, w, color=CINZA, label="Market Announcement")
    b2 = ax.bar(x + w / 2, fv, w, color=OCRE, label="Material Fact")
    for barras, vals in ((b1, cm), (b2, fv)):
        for bb, v in zip(barras, vals):
            ax.text(bb.get_x() + bb.get_width() / 2, v + 0.8, f"+{v:.1f}%",
                    ha="center", fontsize=8.5, weight="bold", color=ESCURO)
    ax.set_xticks(x)
    ax.set_xticklabels(["Volatility", "Traded volume"], fontsize=9)
    ax.set_ylabel("excess over control floor (%)", fontsize=8.5)
    ax.set_ylim(0, max(fv) * 1.28)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig3_effect.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig3_effect.png")


if __name__ == "__main__":
    fig1_quando()
    fig2_teste_decisivo()
    fig3_efeito()
