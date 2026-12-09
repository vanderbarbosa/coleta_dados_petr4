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
CMP = json.loads((AQUI.parent / "Artigo_3_Armadilhas_de_Medicao" / "dados"
                  / "composicao_vs_efeito.json").read_text(encoding="utf-8"))

ESCURO, OCRE, CINZA, VERM = "#1F3864", "#C8853A", "#8A8F98", "#B03A3A"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": "#BBBBBB", "figure.facecolor": "white"})

# ──────────────────────────────────────────────────────────────────────────
#   ARMADILHA 1 — o piso da razão. O número ingênuo lê a razão contra 1,00;
#   o corrigido, contra o piso medido no controle. Fonte: numeros_artigo1.
# ──────────────────────────────────────────────────────────────────────────
P1_VOL = (100 * (A1["vol"]["com"] - 1.0), A1["vol"]["exc"])
P1_GIRO = (100 * (A1["qtd"]["com"] - 1.0), A1["qtd"]["exc"])

# ──────────────────────────────────────────────────────────────────────────
#   ARMADILHA 3 — composição. O ingênuo compara NÍVEIS entre papéis; o
#   corrigido normaliza cada pregão pelo próprio histórico.
#   Fonte: Artigo_3_Armadilhas_de_Medicao/dados/composicao_vs_efeito.json.
# ──────────────────────────────────────────────────────────────────────────
P3_GIRO = (CMP["medidas"]["volume"]["bruto_pct"], CMP["controlado"]["volume_pct"])
P3_VOL = (CMP["medidas"]["oscilacao_dia"]["bruto_pct"],
          CMP["controlado"]["oscilacao_pct"])


def fig1_armadilhas():
    """Os quatro pares medidos: o número ingênuo contra o corrigido.

    Duas armadilhas, duas medidas cada. A assimetria entre os painéis é o
    ponto: o volume está muito mais exposto à composição que a volatilidade.
    """
    itens = [
        ("Pitfall 1 · volatility\nratio read against 1.00", *P1_VOL),
        ("Pitfall 1 · volume\nratio read against 1.00", *P1_GIRO),
        ("Pitfall 3 · volume\nlevels compared across issuers", *P3_GIRO),
        ("Pitfall 3 · volatility\nlevels compared across issuers", *P3_VOL),
    ]
    fig, axs = plt.subplots(1, 4, figsize=(9.6, 2.9))
    for ax, (rot, naive, corr) in zip(axs, itens):
        b = ax.bar([0, 1], [naive, corr], color=[VERM, OCRE], width=.55)
        for bb, v in zip(b, [naive, corr]):
            ax.text(bb.get_x() + bb.get_width() / 2, v + max(naive, corr) * .03,
                    f"+{v:.1f}%", ha="center", fontsize=9.5, weight="bold",
                    color=ESCURO)
        ax.set_xticks([0, 1])
        ax.set_xticklabels(["naive", "corrected"], fontsize=8.4)
        ax.set_title(rot, fontsize=8.2, weight="bold", color=ESCURO, pad=8)
        ax.set_ylim(0, max(naive, corr) * 1.28)
        ax.set_ylabel("measured excess", fontsize=8.2)
        for lado in ("top", "right"):
            ax.spines[lado].set_visible(False)
        ax.text(.5, -.32, f"naive is {naive / corr:.2f}x too large",
                transform=ax.transAxes, ha="center", fontsize=8.4,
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
