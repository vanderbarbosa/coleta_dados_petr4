# -*- coding: utf-8 -*-
# ==============================================================================
#   Figuras do artigo do RANLP 2027 (tema 4 — o sentimento acrescenta poder
#   preditivo?). Valores de CVM/dados/prophet_vs_garch_svm_xgboost.json.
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
ARMS = list(P["papeis"][PAP[0]]["direcao"]["arms"])
LIM = 0.05 / (len(PAP) * len(ARMS))
ESCURO, OCRE, CINZA, VERM = "#1F3864", "#C8853A", "#8A8F98", "#B03A3A"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": "#BBBBBB", "figure.facecolor": "white"})


def fig1_acuracia():
    """Acurácia de cada braço contra a classe majoritária do próprio papel."""
    fig, ax = plt.subplots(figsize=(6.8, 3.0))
    x = np.arange(len(PAP))
    for a, cor, mk in [("SVM (preço)", CINZA, "o"),
                       ("SVM (preço+CVM)", OCRE, "o"),
                       ("XGBoost (preço)", CINZA, "s"),
                       ("XGBoost (preço+CVM)", OCRE, "s")]:
        v = [P["papeis"][t]["direcao"]["arms"][a]["acuracia"] * 100 for t in PAP]
        ax.scatter(x, v, s=34, color=cor, marker=mk, zorder=3,
                   label=a.replace("preço", "price").replace("+CVM", "+sentiment"),
                   alpha=.9, edgecolor="white", linewidth=.6)
    maj = [P["papeis"][t]["direcao"]["majoritaria"] * 100 for t in PAP]
    ax.plot(x, maj, color=VERM, lw=1.6, ls="--", zorder=2,
            label="majority class")
    ax.axhline(50, color=CINZA, ls=":", lw=1)
    ax.set_xticks(x)
    ax.set_xticklabels(PAP, fontsize=8, rotation=35, ha="right")
    ax.set_ylabel("out-of-sample accuracy (%)", fontsize=8.5)
    ax.legend(frameon=False, fontsize=7.4, ncol=3, loc="upper center",
              bbox_to_anchor=(.5, 1.26))
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig1_accuracy.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig1_accuracy.png")


def fig2_pvalores():
    """Os 60 testes, com o limiar corrigido. Nenhum sobrevive."""
    ps = sorted(P["papeis"][t]["direcao"]["arms"][a]["p_vs_majoritaria"]
                for t in PAP for a in ARMS)
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    cor = [VERM if p < LIM else (OCRE if p < 0.05 else CINZA) for p in ps]
    ax.bar(range(len(ps)), ps, color=cor, width=.82)
    ax.axhline(0.05, color=OCRE, ls="--", lw=1.3)
    ax.text(len(ps) - .5, 0.057, "nominal 0.05", ha="right", fontsize=8,
            color=OCRE, weight="bold")
    ax.axhline(LIM, color=VERM, ls="-", lw=1.5)
    ax.text(len(ps) - .5, LIM + .012, f"Bonferroni {LIM:.5f}", ha="right",
            fontsize=8, color=VERM, weight="bold")
    ax.set_xlabel(f"the {len(ps)} tests, sorted by p-value", fontsize=8.5)
    ax.set_ylabel("p vs. majority class", fontsize=8.5)
    ax.set_xticks([])
    ax.set_ylim(0, 1.0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig2_pvalues.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig2_pvalues.png")


def fig3_efeito():
    """O efeito do sentimento: metade melhora, metade piora."""
    dados = []
    for t in PAP:
        for mod in ["SVM", "XGBoost"]:
            a = P["papeis"][t]["direcao"]["arms"]
            dados.append((f"{t}\n{mod}",
                          (a[f"{mod} (preço+CVM)"]["acuracia"]
                           - a[f"{mod} (preço)"]["acuracia"]) * 100))
    dados.sort(key=lambda x: x[1])
    rot, val = zip(*dados)

    fig, ax = plt.subplots(figsize=(7.0, 2.7))
    cor = [OCRE if v > 0 else ESCURO for v in val]
    ax.bar(range(len(val)), val, color=cor, width=.74)
    ax.axhline(0, color="#444444", lw=1.1)
    med = sum(val) / len(val)
    ax.axhline(med, color=VERM, ls="--", lw=1.3)
    ax.text(len(val) - .5, med - .35, f"mean {med:+.3f} pp", ha="right",
            fontsize=8, color=VERM, weight="bold")
    ax.set_xticks(range(len(val)))
    ax.set_xticklabels([r.split("\n")[0] for r in rot], fontsize=6.4,
                       rotation=90)
    ax.set_ylabel("accuracy gain from sentiment (pp)", fontsize=8.5)
    n_pos = sum(1 for v in val if v > 0)
    ax.set_title(f"sentiment improves {n_pos} of {len(val)} comparisons",
                 fontsize=9, weight="bold", color=ESCURO, pad=8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig3_sentiment_effect.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig3_sentiment_effect.png")


if __name__ == "__main__":
    fig1_acuracia()
    fig2_pvalores()
    fig3_efeito()
