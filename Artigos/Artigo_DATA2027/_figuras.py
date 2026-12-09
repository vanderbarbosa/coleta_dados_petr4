# -*- coding: utf-8 -*-
# ==============================================================================
#   Figuras do artigo do DATA 2027 (tema 2 — magnitude sem direção).
#   Valores de CVM/dados/estudo_evento_por_papel.json.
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
EPP = json.loads((AQUI.parent.parent / "CVM" / "dados"
                  / "estudo_evento_por_papel.json").read_text(encoding="utf-8"))

P = EPP["papeis"]
LIM = EPP["bonferroni"]["limiar"]
ESCURO, OCRE, CINZA, VERM = "#1F3864", "#C8853A", "#8A8F98", "#B03A3A"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9,
                     "axes.edgecolor": "#BBBBBB", "figure.facecolor": "white"})

# ordenados pela magnitude, do maior para o menor
ORDEM = sorted(P, key=lambda t: -P[t]["magnitude"]["razao_media"])


def fig1_magnitude():
    """Razão média por papel, com o limiar de Bonferroni marcado."""
    vals = [P[t]["magnitude"]["razao_media"] for t in ORDEM]
    sig = [P[t]["magnitude"]["p"] < LIM for t in ORDEM]
    ns = [P[t]["n_eventos"] for t in ORDEM]

    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    cor = [OCRE if s else CINZA for s in sig]
    b = ax.bar(range(len(ORDEM)), vals, color=cor, width=0.64)
    for bb, v, s in zip(b, vals, sig):
        ax.text(bb.get_x() + bb.get_width() / 2, v + 0.035,
                f"{v:.2f}" + ("*" if s else ""), ha="center", fontsize=8.5,
                weight="bold", color=ESCURO)
    ax.axhline(1.0, color=CINZA, ls=":", lw=1.1)
    ax.set_xticks(range(len(ORDEM)))
    ax.set_xticklabels([f"{t}\n(n={n})" for t, n in zip(ORDEM, ns)],
                       fontsize=8)
    ax.set_ylabel("mean volatility ratio, window [0,+1]", fontsize=8.5)
    ax.set_ylim(0, max(vals) * 1.2)
    mao = [plt.Rectangle((0, 0), 1, 1, color=c) for c in (OCRE, CINZA)]
    ax.legend(mao, [f"significant (p < {LIM:.4f})", "not significant"],
              frameon=False, fontsize=8, loc="upper right")
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig1_magnitude.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig1_magnitude.png")


def fig2_magnitude_vs_direcao():
    """O ponto do artigo: magnitude se move, direção não."""
    fig, ax = plt.subplots(figsize=(5.6, 3.1))
    for t in ORDEM:
        m, dr = P[t]["magnitude"], P[t]["direcao"]
        sig = m["p"] < LIM
        ax.scatter(dr["car_medio_pct"], m["razao_media"], s=68,
                   color=OCRE if sig else CINZA, zorder=3,
                   edgecolor="white", linewidth=1.1)
        ax.annotate(t, (dr["car_medio_pct"], m["razao_media"]),
                    textcoords="offset points", xytext=(7, 3), fontsize=7.6,
                    color=ESCURO)
    ax.axhline(1.0, color=CINZA, ls=":", lw=1.1)
    ax.axvline(0.0, color=VERM, ls="--", lw=1.2)
    ax.text(0.03, ax.get_ylim()[1] * 0.97, "no direction", fontsize=8,
            color=VERM, rotation=90, va="top")
    ax.set_xlabel("mean cumulative abnormal return (%)", fontsize=8.5)
    ax.set_ylabel("mean volatility ratio", fontsize=8.5)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig2_magnitude_vs_direction.png", dpi=300,
                bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig2_magnitude_vs_direction.png")


def fig3_concentracao():
    """Concentração: p99 dividido pela mediana. É aqui que a PETR4 lidera."""
    conc = {t: P[t]["magnitude"]["p99"] / P[t]["magnitude"]["mediana"]
            for t in P}
    ordem = sorted(conc, key=lambda t: -conc[t])
    vals = [conc[t] for t in ordem]

    fig, ax = plt.subplots(figsize=(6.6, 2.7))
    cor = [OCRE if t == "PETR4" else CINZA for t in ordem]
    b = ax.bar(range(len(ordem)), vals, color=cor, width=0.64)
    for bb, v in zip(b, vals):
        ax.text(bb.get_x() + bb.get_width() / 2, v + 0.18, f"{v:.2f}",
                ha="center", fontsize=8.5, weight="bold", color=ESCURO)
    ax.set_xticks(range(len(ordem)))
    ax.set_xticklabels(ordem, fontsize=8.5)
    ax.set_ylabel("concentration: p99 ÷ median", fontsize=8.5)
    ax.set_ylim(0, max(vals) * 1.17)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(FIG / "fig3_concentration.png", dpi=300, bbox_inches="tight")
    plt.close(fig)
    print("  [OK] figuras/fig3_concentration.png")


if __name__ == "__main__":
    fig1_magnitude()
    fig2_magnitude_vs_direcao()
    fig3_concentracao()
