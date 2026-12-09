# -*- coding: utf-8 -*-
# ==============================================================================
#   Figuras do artigo do WASSA 2027. Todos os valores vêm de resultado.json —
#   depois da auditoria manual, basta rodar de novo e as figuras se atualizam.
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
AUD = json.loads(
    (AQUI.parent / "Artigo_2_Auditoria_do_Classificador" / "dados"
     / "resultado.json").read_text(encoding="utf-8"))

ESCURO, OCRE, CINZA = "#1F3864", "#C8853A", "#8A8F98"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": "#BBBBBB", "figure.facecolor": "white"})


def fig1_funil():
    """O funil do corpus: mostra que o conjunto é pequeno por rigor."""
    etapas = [
        ("Headlines in corpus", AUD["corpus"]),
        ("Company in headline", AUD["petrobras_no_titulo"]),
        ("Analyst house mentioned", AUD["com_casa_de_analise"]),
        ("Clean professional verdict", AUD["conjunto_limpo"]),
    ]
    fig, ax = plt.subplots(figsize=(6.4, 2.5))
    y = np.arange(len(etapas))[::-1]
    larg = [np.log10(v) for _, v in etapas]
    cores = [CINZA, CINZA, CINZA, OCRE]
    ax.barh(y, larg, color=cores, height=0.6)
    for yi, (rot, v) in zip(y, etapas):
        ax.text(np.log10(v) + 0.08, yi, f"{v:,}".replace(",", ","),
                va="center", fontsize=9, weight="bold", color=ESCURO)
    ax.set_yticks(y)
    ax.set_yticklabels([r for r, _ in etapas], fontsize=9)
    ax.set_xlabel("count (log scale)", fontsize=8.5)
    ax.set_xlim(0, max(larg) * 1.22)
    ax.set_xticks([])
    for s in ("top", "right", "bottom"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig1_funnel.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig1_funnel.png")


def fig2_distribuicoes():
    """As duas distribuições de classe, lado a lado: o viés de polaridade."""
    de, dm = AUD["dist_especialista"], AUD["dist_modelo"]
    classes = ["Positive", "Neutral", "Negative"]
    cores = {"Positive": OCRE, "Neutral": CINZA, "Negative": ESCURO}

    fig, ax = plt.subplots(figsize=(6.4, 1.9))
    for i, (rot, dist) in enumerate([("Analyst verdict", de),
                                     ("Model label", dm)]):
        esq = 0.0
        for c in classes:
            v = dist[c] * 100
            ax.barh(i, v, left=esq, color=cores[c], height=0.55,
                    edgecolor="white", linewidth=0.8)
            if v > 6:
                ax.text(esq + v / 2, i, f"{v:.1f}%", ha="center", va="center",
                        fontsize=8.5, weight="bold",
                        color="white" if c != "Neutral" else "#2B2B2B")
            esq += v
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["Analyst verdict", "Model label"], fontsize=9)
    ax.set_xlim(0, 100)
    ax.set_xlabel("share of the 224 audited headlines (%)", fontsize=8.5)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    mãos = [plt.Rectangle((0, 0), 1, 1, color=cores[c]) for c in classes]
    ax.legend(mãos, classes, ncol=3, frameon=False, fontsize=8.5,
              loc="upper center", bbox_to_anchor=(0.5, -0.45))
    fig.tight_layout()
    fig.savefig(FIG / "fig2_distributions.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig2_distributions.png")


def fig3_por_classe():
    """Concordância por classe: a assimetria entre negativo e positivo."""
    pc = {d["classe"]: d for d in AUD["por_classe"]}
    ordem = ["Negative", "Neutral", "Positive"]
    vals = [pc[c]["concordancia"] * 100 for c in ordem]
    ns = [pc[c]["n"] for c in ordem]

    fig, ax = plt.subplots(figsize=(4.2, 2.3))
    cores = [ESCURO, CINZA, OCRE]
    barras = ax.bar(range(3), vals, color=cores, width=0.6)
    for b, v, n in zip(barras, vals, ns):
        ax.text(b.get_x() + b.get_width() / 2, v + 1.5,
                f"{v:.1f}%", ha="center", fontsize=9, weight="bold",
                color=ESCURO)
        ax.text(b.get_x() + b.get_width() / 2, 2,
                f"n={n}", ha="center", fontsize=8, color="white",
                weight="bold")
    base = AUD["concordancia_preliminar"] * 100
    ax.axhline(base, color="#B03A3A", ls="--", lw=1.2)
    ax.text(2.45, base + 1.5, f"overall {base:.1f}%", ha="right", fontsize=8,
            color="#B03A3A", weight="bold")
    ax.set_xticks(range(3))
    ax.set_xticklabels(ordem, fontsize=9)
    ax.set_ylabel("agreement with analyst (%)", fontsize=8.5)
    ax.set_ylim(0, 75)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig3_per_class.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig3_per_class.png")


if __name__ == "__main__":
    fig1_funil()
    fig2_distribuicoes()
    fig3_por_classe()
