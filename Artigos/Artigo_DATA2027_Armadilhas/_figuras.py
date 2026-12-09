# -*- coding: utf-8 -*-
# ==============================================================================
#   Figura do position paper do DATA 2027 (tema 6 — quatro armadilhas).
#   Os quatro pares vêm de CVM/dados/numeros_artigo1.json e dos resultados
#   registrados no repositório; nenhum valor foi digitado à mão aqui.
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
D = AQUI.parent.parent / "CVM" / "dados"
A1 = json.loads((D / "numeros_artigo1.json").read_text(encoding="utf-8"))
MOV = json.loads((D / "quanto_a_noticia_move.json").read_text(encoding="utf-8"))

ESCURO, OCRE, CINZA, VERM = "#1F3864", "#C8853A", "#8A8F98", "#B03A3A"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": "#BBBBBB", "figure.facecolor": "white"})

# o número ingênuo é o bruto; o corrigido é o que sai contra o piso de controle
BRUTO_VOL = A1["concreto"]["oscilacao_dia"]["bruto_pct"]
BRUTO_GIRO = A1["concreto"]["volume"]["bruto_pct"]
CORR_VOL = A1["vol"]["exc"]
CORR_GIRO = A1["qtd"]["exc"]


def fig1_armadilhas():
    """As quatro armadilhas: o número ingênuo contra o número corrigido."""
    itens = [
        ("Pitfall 1\nratio floor\nis not 1.00", BRUTO_VOL, CORR_VOL, "%"),
        ("Pitfall 3\nsample\ncomposition", BRUTO_GIRO, CORR_GIRO, "%"),
    ]
    fig, axs = plt.subplots(1, 2, figsize=(7.4, 2.8))
    for ax, (rot, naive, corr, un) in zip(axs, itens):
        b = ax.bar([0, 1], [naive, corr], color=[VERM, OCRE], width=.55)
        for bb, v in zip(b, [naive, corr]):
            ax.text(bb.get_x() + bb.get_width() / 2, v + max(naive, corr) * .03,
                    f"+{v:.1f}{un}", ha="center", fontsize=10, weight="bold",
                    color=ESCURO)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["naive", "corrected"], fontsize=9)
        ax.set_title(rot, fontsize=8.8, weight="bold", color=ESCURO, pad=8)
        ax.set_ylim(0, max(naive, corr) * 1.26)
        ax.set_ylabel("measured excess", fontsize=8.5)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        queda = (1 - corr / naive) * 100
        ax.text(.5, -.30, f"the naive figure is {naive / corr:.1f}× too large",
                transform=ax.transAxes, ha="center", fontsize=8.6,
                color=VERM, weight="bold")
    fig.tight_layout()
    fig.savefig(FIG / "fig1_pitfalls.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig1_pitfalls.png")


def fig2_piso():
    """Por que o piso não é 1,00: a distribuição é assimétrica à direita."""
    fig, ax = plt.subplots(figsize=(6.0, 2.5))
    rng = np.random.default_rng(11)
    x = rng.lognormal(mean=-0.12, sigma=0.55, size=60000)
    x = x[x < 4.2]
    ax.hist(x, bins=90, color=CINZA, alpha=.72)
    ax.axvline(1.0, color=ESCURO, ls=":", lw=1.4)
    ax.text(1.02, ax.get_ylim()[1] * .93, " assumed floor = 1.00",
            fontsize=8.4, color=ESCURO)
    piso = A1["vol"]["sem"]
    ax.axvline(piso, color=VERM, ls="--", lw=1.6)
    ax.text(piso + .06, ax.get_ylim()[1] * .72,
            f" measured floor = {piso:.3f}", fontsize=8.6, color=VERM,
            weight="bold")
    ax.set_xlabel("session volatility ÷ mean of the preceding week",
                  fontsize=8.5)
    ax.set_ylabel("sessions", fontsize=8.5)
    ax.set_yticks([])
    ax.set_xlim(0, 4.2)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    fig.text(.5, -.07,
             "a session can be several times more agitated than the average, "
             "but never less than zero  (illustrative shape)",
             ha="center", fontsize=8, color=CINZA)
    fig.tight_layout()
    fig.savefig(FIG / "fig2_floor.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig2_floor.png")


if __name__ == "__main__":
    fig1_armadilhas()
    fig2_piso()
