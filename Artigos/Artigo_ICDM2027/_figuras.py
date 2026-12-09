# -*- coding: utf-8 -*-
# ==============================================================================
#   Figuras do artigo do ICDM 2027 (tema 7 — reancorar vale mais que trocar
#   de modelo). Valores de CVM/dados/prophet_vs_garch_svm_xgboost.json.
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
P = json.loads((AQUI.parent.parent / "CVM" / "dados"
                / "prophet_vs_garch_svm_xgboost.json").read_text(encoding="utf-8"))

PAP = list(P["papeis"])
ESCURO, OCRE, CINZA, VERM, VERDE = ("#1F3864", "#C8853A", "#8A8F98",
                                    "#B03A3A", "#2E7D5B")
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": "#BBBBBB", "figure.facecolor": "white"})

A_PRECO = ["Ingênua diária (fechamento de ontem)",
           "Ingênua ancorada (mesma info do Prophet)",
           "Prophet (preço)"]
A_VOL = ["HAR (GARCH, referência)",
         "Ingênua ancorada (mesma info do Prophet)",
         "Prophet (volatilidade)"]
ROT = ["daily re-anchoring,\ntrivial model",
       "21-day re-anchoring,\ntrivial model",
       "21-day re-anchoring,\nadditive model"]


def _painel(ax, bloco, arms, titulo):
    med = [np.mean([P["papeis"][t][bloco]["arms"][a]["mae"] for t in PAP])
           for a in arms]
    cor = [VERDE, OCRE, VERM]
    b = ax.bar(range(3), med, color=cor, width=.58)
    for bb, v in zip(b, med):
        ax.text(bb.get_x() + bb.get_width() / 2, v + max(med) * .03,
                f"{v:.4f}", ha="center", fontsize=9, weight="bold",
                color=ESCURO)
    # as duas setas de decomposição
    ax.annotate("", xy=(1, med[1] * .55), xytext=(0, med[1] * .55),
                arrowprops=dict(arrowstyle="->", color=ESCURO, lw=1.3))
    ax.text(.5, med[1] * .60, f"×{med[1] / med[0]:.1f}\nre-anchoring",
            ha="center", fontsize=8.2, weight="bold", color=ESCURO)
    ax.annotate("", xy=(2, med[2] * .72), xytext=(1, med[2] * .72),
                arrowprops=dict(arrowstyle="->", color=ESCURO, lw=1.3))
    ax.text(1.5, med[2] * .77, f"×{med[2] / med[1]:.1f}\nmodel",
            ha="center", fontsize=8.2, weight="bold", color=ESCURO)
    ax.set_xticks(range(3))
    ax.set_xticklabels(ROT, fontsize=7.6)
    ax.set_ylabel("mean absolute error", fontsize=8.5)
    ax.set_title(titulo, fontsize=9.5, weight="bold", color=ESCURO, pad=9)
    ax.set_ylim(0, max(med) * 1.22)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    return med


def fig1_decomposicao():
    """A decomposição: quanto custa a reancoragem, quanto custa o modelo."""
    fig, axs = plt.subplots(1, 2, figsize=(8.4, 3.2))
    _painel(axs[0], "preco", A_PRECO, "Price")
    _painel(axs[1], "volatilidade", A_VOL, "Volatility")
    fig.tight_layout()
    fig.savefig(FIG / "fig1_decomposition.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig1_decomposition.png")


def fig2_por_papel():
    """A mesma ordenação em todos os dez papéis — não é efeito de um ativo."""
    fig, ax = plt.subplots(figsize=(7.0, 3.0))
    x = np.arange(len(PAP))
    w = .26
    for i, (a, cor, rot) in enumerate(zip(
            A_VOL, [VERDE, OCRE, VERM],
            ["HAR (daily)", "naive (21-day)", "additive (21-day)"])):
        v = [P["papeis"][t]["volatilidade"]["arms"][a]["mae"] for t in PAP]
        ax.bar(x + (i - 1) * w, v, w, color=cor, label=rot)
    ax.set_xticks(x)
    ax.set_xticklabels(PAP, fontsize=7.6, rotation=35, ha="right")
    ax.set_ylabel("MAE, volatility forecast", fontsize=8.5)
    ax.legend(frameon=False, fontsize=8.2, ncol=3, loc="upper center",
              bbox_to_anchor=(.5, 1.18))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig2_by_asset.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig2_by_asset.png")


if __name__ == "__main__":
    fig1_decomposicao()
    fig2_por_papel()
