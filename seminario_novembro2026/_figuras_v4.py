# -*- coding: utf-8 -*-
# ==============================================================================
#  _figuras_v4.py — figuras acrescentadas no refinamento de 25/11/2026.
#
#  Contexto do pedido:
#    "Nao gostei do slide 'Volatilidade: o modelo GARCH(1,1)', o texto e a
#     formacao esta ruim, o grafico esta pessimo, muito pequeno, e nao da pra
#     entender nada sobre ele. Esse slide e relevante?"
#
#  Resposta de orientacao, registrada aqui porque explica a figura: o slide E
#  relevante — H2 e H3 sao sobre volatilidade, e o slide de resultado
#  "Volatilidade: GARCH x Prophet" so faz sentido para quem ja sabe o que o
#  GARCH produz. O problema nao era o conteudo: era o grafico ocupando
#  4,18 x 2,60 polegadas num slide de 13,33. Aqui ele volta em 11,60 polegadas
#  de largura, com a equacao decomposta termo a termo acima dele.
#
#  Procedencia do grafico: e a figura REAL da pesquisa, produzida por
#  src/modelagem/04_modelagem_garch_svm_xgboost_petr4.py (painel inferior,
#  volatilidade condicional). Ela nao e redesenhada nem redigitada: o painel e
#  recortado do arquivo original, preservado em
#  graficos_mentoria/_fonte_garch_original.png. As anotacoes sobrepostas tem a
#  posicao MEDIDA nos pixels do proprio grafico (calibracao de eixo abaixo),
#  nao estimada no olho.
#
#  Parametros estimados: Exame_qualificacao/.../capitulos/4-resultados.tex,
#  Tabela "Estimativas do modelo GARCH(1,1) com distribuicao t-Student".
#
#  Uso: python _figuras_v4.py
# ==============================================================================
from __future__ import annotations

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mp          # noqa: E402
import matplotlib.pyplot as plt          # noqa: E402
import numpy as np                       # noqa: E402
from PIL import Image                    # noqa: E402

from _figuras_mentoria import (           # noqa: E402
    AREIA, AZUL, CINZA, TINTA, VERDE, VERM, VINHO,
    SAIDA, _larg_pol, fonte, tela,
)

FONTE_GARCH = SAIDA / "_fonte_garch_original.png"

# ── parametros do GARCH(1,1) t-Student para a PETR4 ────────────────────────
#    Fonte: Tabela 'tab:garch' do Capitulo 4 (pacote arch, maxima
#    verossimilhanca). Nenhum destes numeros e digitado de memoria.
MU, OMEGA, ALPHA, BETA, NU = 0.132, 0.128, 0.085, 0.899, 4.27
PERSIST = ALPHA + BETA                      # 0,984
MEIA_VIDA = np.log(0.5) / np.log(PERSIST)   # ≈ 43 pregoes

# ── calibracao do eixo do grafico original (medida em pixels) ──────────────
#    x: um tique por ano; 2016 no pixel 213, um ano a cada 192,0 pixels.
#    y: zero no pixel 1360; 2 unidades de sigma a cada 42,56 pixels.
PX_ANO0, PX_POR_ANO = 213.0, 192.0
PX_ZERO, PX_POR_SIGMA = 1360.0, 42.56
RECORTE = (0, 800, 2373, 1422)              # (esq, topo, dir, base) do painel


def _px_x(ano_decimal: float) -> float:
    return PX_ANO0 + (ano_decimal - 2016.0) * PX_POR_ANO


def _px_y(sigma: float) -> float:
    return PX_ZERO - sigma * PX_POR_SIGMA


def vrg(x, c=3):
    return f"{x:.{c}f}".replace(".", ",")


# ============================================================================
#  FIG — slide do GARCH(1,1)
# ============================================================================
def fig_garch():
    L, A = 11.90, 5.55
    fig, ax = tela(L, A)

    # ── faixa de cima: a equacao, decomposta ──────────────────────────────
    ax.add_patch(mp.FancyBboxPatch(
        (0.10, 0.06), L - 0.20, 1.62,
        boxstyle="round,pad=0,rounding_size=0.08",
        facecolor="#F7F9FC", edgecolor=AZUL, linewidth=1.6, zorder=1))

    ax.text(0.34, 0.60, "σ²", fontsize=20, color=AZUL, fontweight="bold",
            ha="left", va="baseline", zorder=4)
    ax.text(0.63, 0.66, "t", fontsize=11, color=AZUL, ha="left",
            va="baseline", zorder=4)
    ax.text(0.80, 0.60, "=", fontsize=18, color=TINTA, ha="left",
            va="baseline", zorder=4)
    ax.text(1.10, 0.60, "ω", fontsize=20, color=VERDE, fontweight="bold",
            ha="left", va="baseline", zorder=4)
    ax.text(1.42, 0.60, "+", fontsize=18, color=TINTA, ha="left",
            va="baseline", zorder=4)
    ax.text(1.72, 0.60, "α · ε²", fontsize=20, color=AREIA,
            fontweight="bold", ha="left", va="baseline", zorder=4)
    ax.text(2.62, 0.66, "t−1", fontsize=11, color=AREIA, ha="left",
            va="baseline", zorder=4)
    ax.text(3.06, 0.60, "+", fontsize=18, color=TINTA, ha="left",
            va="baseline", zorder=4)
    ax.text(3.36, 0.60, "β · σ²", fontsize=20, color=VINHO,
            fontweight="bold", ha="left", va="baseline", zorder=4)
    ax.text(4.26, 0.66, "t−1", fontsize=11, color=VINHO, ha="left",
            va="baseline", zorder=4)

    ax.text(0.34, 0.98, "a tensão prevista para hoje", fontsize=9.0,
            color=CINZA, style="italic", ha="left", va="baseline", zorder=4)

    termos = [
        (VERDE, "ω = " + vrg(OMEGA),
         "o nível de base — para onde\na volatilidade sempre volta"),
        (AREIA, "α = " + vrg(ALPHA),
         "quanto o SUSTO de ontem\nacrescenta de tensão hoje"),
        (VINHO, "β = " + vrg(BETA),
         "quanto da tensão de ontem\nPERMANECE hoje — a inércia"),
    ]
    x = 4.95
    for cor, chefe, desc in termos:
        ax.add_patch(mp.Rectangle((x, 0.22), 0.055, 1.30, facecolor=cor,
                                  edgecolor="none", zorder=3))
        ax.text(x + 0.17, 0.60, chefe, fontsize=13.0, color=cor,
                fontweight="bold", ha="left", va="baseline", zorder=4)
        for i, ln in enumerate(desc.split("\n")):
            ax.text(x + 0.17, 0.92 + i * 0.25, ln, fontsize=9.2, color=TINTA,
                    ha="left", va="baseline", zorder=4)
        x += 2.28

    # ── a leitura que vale a pergunta da banca ────────────────────────────
    ax.add_patch(mp.FancyBboxPatch(
        (0.10, 1.52), L - 0.20, 0.76,
        boxstyle="round,pad=0,rounding_size=0.07",
        facecolor="#FBF2F6", edgecolor=VINHO, linewidth=1.3, zorder=1))
    chefe = "α + β = " + vrg(PERSIST)
    ax.text(0.30, 1.80, chefe, fontsize=12.5, color=VINHO,
            fontweight="bold", ha="left", va="baseline", zorder=4)
    ax.text(0.30 + _larg_pol(fig, chefe, 12.5, True) + 0.16, 1.80,
            "é a PERSISTÊNCIA: perto de 1, o susto não passa no dia "
            f"seguinte — metade dele ainda está no preço {MEIA_VIDA:.0f} "
            "pregões depois.",
            fontsize=10.4, color=TINTA, ha="left", va="baseline", zorder=4)
    ax.text(0.30, 2.03,
            f"Distribuição t-Student com ν = {vrg(NU, 2)} graus de liberdade: "
            "caudas pesadas, porque os retornos da PETR4 não são normais "
            "(Jarque-Bera rejeita a normalidade; curtose 28,24).",
            fontsize=9.2, color=CINZA, ha="left", va="baseline", zorder=4)
    ax.text(0.30, 2.23,
            "E é a σ(t−1) estimada aqui que entra no vetor de atributos — "
            "a volatilidade de ONTEM, nunca a de hoje.",
            fontsize=9.2, color=CINZA, ha="left", va="baseline", zorder=4)

    # ── o grafico real, recortado do arquivo da pesquisa ──────────────────
    img = np.asarray(Image.open(FONTE_GARCH).convert("RGB").crop(RECORTE))
    alt_px, larg_px = img.shape[0], img.shape[1]

    gx, gy, gw = 0.40, 2.38, 11.10
    gh = gw * alt_px / larg_px
    axg = fig.add_axes([gx / L, 1 - (gy + gh) / A, gw / L, gh / A])
    axg.imshow(img, interpolation="lanczos")
    axg.axis("off")
    axg.set_xlim(0, larg_px)
    axg.set_ylim(alt_px, 0)

    def anota(ano, sigma, texto, dx=0, dy=-62, cor=VINHO, ha="center"):
        px = _px_x(ano) - RECORTE[0]
        py = _px_y(sigma) - RECORTE[1]
        axg.annotate(texto, xy=(px, py), xytext=(px + dx, py + dy),
                     fontsize=8.6, color=cor, fontweight="bold", ha=ha,
                     va="center", zorder=6,
                     arrowprops=dict(arrowstyle="-|>", color=cor, lw=1.3,
                                     shrinkA=1, shrinkB=3))

    anota(2020.21, 12.81, "mar/2020 — σ chega a 12,8", dx=150, dy=26,
          ha="left")
    anota(2018.43, 7.92, "jun/2018", dx=-10, dy=-40)
    anota(2021.15, 7.28, "fev/2021", dx=30, dy=-40)

    # chaves horizontais: o agrupamento e o que a figura tem a ensinar
    def chave(a0, a1, y_sigma, texto, cor, onde="acima"):
        x0, x1 = _px_x(a0) - RECORTE[0], _px_x(a1) - RECORTE[0]
        y = _px_y(y_sigma) - RECORTE[1]
        axg.plot([x0, x1], [y, y], color=cor, lw=1.6, zorder=6)
        for xx in (x0, x1):
            axg.plot([xx, xx], [y - 7, y + 7], color=cor, lw=1.6, zorder=6)
        if onde == "acima":
            axg.text((x0 + x1) / 2, y - 13, texto, fontsize=8.4, color=cor,
                     fontweight="bold", ha="center", va="bottom", zorder=6)
        else:
            axg.text(x0 - 14, y, texto, fontsize=8.4, color=cor,
                     fontweight="bold", ha="right", va="center", zorder=6)

    chave(2020.05, 2020.80, 10.1,
          "a turbulência NÃO é um dia: dura meses", VERM, onde="esquerda")
    chave(2024.6, 2026.35, 4.1, "e a calmaria também vem em bloco", AZUL)

    fonte(ax, L, A,
          "Fonte: elaborado pelo autor — volatilidade condicional da PETR4 "
          "estimada pelo GARCH(1,1) t-Student em 04_modelagem_garch_svm_"
          "xgboost_petr4.py; parâmetros na Tabela 4 do Capítulo de Resultados.")
    fig.savefig(SAIDA / "fig20_garch.png")
    plt.close(fig)
    print("  fig20_garch.png")


def main():
    print("figuras do refinamento de 25/11/2026:")
    fig_garch()
    print(f"gravadas em {SAIDA}")


if __name__ == "__main__":
    main()
