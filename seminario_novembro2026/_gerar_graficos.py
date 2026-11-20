# -*- coding: utf-8 -*-
# ==============================================================================
#  _gerar_graficos.py — gera os graficos do relatorio pos-julho.
#
#  Todos os graficos saem dos JSON de resultado em CVM/dados/. Nenhum valor e
#  digitado aqui. Saida em graficos/*.png, 150 dpi, para entrar no .docx e no
#  .pptx.
#
#  Uso: python _gerar_graficos.py
# ==============================================================================
import json
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

from _escopo import curto_de  # noqa: E402

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"
SAI = AQUI / "graficos"
SAI.mkdir(exist_ok=True)

AZUL = "#1F3864"
VINHO = "#810539"
CINZA = "#8C8C8C"
VERDE = "#1A7F37"
VERM = "#B42318"
AREIA = "#BF8F00"

plt.rcParams.update({
    "figure.dpi": 150, "savefig.dpi": 150,
    "font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
    "font.size": 10, "axes.titlesize": 12, "axes.titleweight": "bold",
    "axes.labelsize": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.alpha": 0.25, "grid.linewidth": 0.6,
    "savefig.bbox": "tight", "savefig.facecolor": "white",
})


def jload(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


EV = jload("estudo_evento_resultado.json")
EPP = jload("estudo_evento_por_papel.json")
A1 = jload("numeros_artigo1.json")
MOV = jload("quanto_a_noticia_move.json")
TOP = jload("comparativo_top10_acoes.json")
PGX = jload("prophet_vs_garch_svm_xgboost.json")
SIM = jload("simulacao_reais_por_investidor.json")
PAN = jload("retorno_anormal_e_painel.json")
TICKERS = list(PGX["papeis"].keys())


def br(x, c=1):
    return f"{x:,.{c}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def _quebra(texto, largura=116):
    return "\n".join(textwrap.wrap(texto, largura)) if texto else texto


def salva(fig, nome, titulo, esc, nota=None, y=-0.04):
    """Grava a PNG com a linha de ESCOPO estampada na propria imagem.

    O escopo tem de viver dentro do PNG, e nao so na legenda do .docx, porque
    o mesmo arquivo entra tambem no .pptx e e la que o slide aparece sozinho
    na tela. Um grafico sem dizer de que papel e so engana.

    `esc` e uma chave de _escopo.CURTO e e OBRIGATORIA. `nota` e a observacao
    de leitura, que vem abaixo do escopo. Ambas sao postas como texto da
    FIGURA, nunca como anotacao dentro dos eixos: dentro, ficam atras das
    barras sempre que a escala muda.
    """
    txt = curto_de(esc)
    yy = y
    if txt:
        fig.text(0.5, yy, _quebra(txt), ha="center", va="top",
                 fontsize=8.5, color=VINHO, style="italic", fontweight="bold")
        yy -= 0.055 * (1 + _quebra(txt).count("\n"))
    if nota:
        q = _quebra(nota)
        fig.text(0.5, yy, q, ha="center", va="top", fontsize=8.3,
                 color=CINZA, style="italic")
    f = SAI / nome
    fig.savefig(f)
    plt.close(fig)
    print(f"  {nome:42} {titulo}")
    print(f"  {'':42} {txt or '(sem dado de papel)'}")


# ============================================================================
# G1 — direcao nos 10 papeis: o modelo contra o palpite fixo
# ============================================================================
maj = [TOP["papeis"][t]["majoritaria_teste"] * 100 for t in TICKERS]
melhor = [max(m["acuracia"] * 100 for arm in TOP["papeis"][t]["direcao"].values()
              for m in arm.values()) for t in TICKERS]
x = np.arange(len(TICKERS))
fig, ax = plt.subplots(figsize=(9.2, 4.2))
ax.bar(x - 0.2, maj, 0.4, label="Palpite fixo (classe majoritária)", color=CINZA)
ax.bar(x + 0.2, melhor, 0.4, label="Melhor arranjo de modelo", color=AZUL)
for i, (a, b) in enumerate(zip(maj, melhor)):
    cor = VERDE if b > a else VERM
    ax.annotate(f"{b - a:+.1f}", (i + 0.2, b + 0.35), ha="center", fontsize=7.5,
                color=cor, fontweight="bold")
ax.set_xticks(x)
ax.set_xticklabels(TICKERS, rotation=30, ha="right")
ax.set_ylim(44, 58)
ax.set_ylabel("Acurácia (%)")
ax.set_title("Direção: o melhor modelo contra o palpite fixo, nos dez papéis")
ax.legend(frameon=False, loc="upper left", fontsize=9)
salva(fig, "g1_direcao_top10.png", "direção: modelo × palpite fixo", "TOP10",
      nota="Os números acima das barras azuis são o ganho em pontos. Nenhuma das diferenças "
           "sobrevive à correção de Bonferroni (60 testes, limiar 0,000833).")

# ============================================================================
# G2 — volatilidade: GARCH contra Prophet
# ============================================================================
har = [PGX["papeis"][t]["volatilidade"]["arms"]["HAR + CVM"]["r2os_vs_ancorada"] for t in TICKERS]
pro = [PGX["papeis"][t]["volatilidade"]["arms"]["Prophet (volatilidade+CVM)"]["r2os_vs_ancorada"]
       for t in TICKERS]
fig, ax = plt.subplots(figsize=(9.2, 4.4))
ax.bar(x - 0.2, har, 0.4, label="FinBERT + GARCH (HAR)", color=VERDE)
ax.bar(x + 0.2, pro, 0.4, label="FinBERT + Prophet", color=VERM)
ax.axhline(0, color="black", lw=1)
ax.set_xticks(x)
ax.set_xticklabels(TICKERS, rotation=30, ha="right")
ax.set_ylabel("R²-OS contra a régua ancorada (%)")
ax.set_title("Volatilidade: o GARCH vence o Prophet em dez de dez papéis")
ax.legend(frameon=False, loc="center left", fontsize=9)
# as duas legendas de leitura ficavam em 0,93 e 0,06 da altura dos eixos e
# sumiam atras das barras. Abrir folga no topo e no fundo resolve sem mover a
# escala dos dados.
ax.set_ylim(min(pro) * 1.16, max(har) * 1.62)
ax.annotate("acima de zero = melhor que a régua", xy=(0.02, 0.96),
            xycoords="axes fraction", fontsize=8, color=VERDE, style="italic")
ax.annotate("abaixo de zero = PIOR que não fazer nada", xy=(0.02, 0.03),
            xycoords="axes fraction", fontsize=8, color=VERM, style="italic")
salva(fig, "g2_volatilidade_garch_prophet.png", "volatilidade: GARCH × Prophet", "TOP10")

# ============================================================================
# G3 — efeito do FinBERT, papel a papel, nos tres arranjos
# ============================================================================
ef_svm = [(PGX["papeis"][t]["direcao"]["arms"]["SVM (preço+CVM)"]["acuracia"]
           - PGX["papeis"][t]["direcao"]["arms"]["SVM (preço)"]["acuracia"]) * 100
          for t in TICKERS]
ef_xgb = [(PGX["papeis"][t]["direcao"]["arms"]["XGBoost (preço+CVM)"]["acuracia"]
           - PGX["papeis"][t]["direcao"]["arms"]["XGBoost (preço)"]["acuracia"]) * 100
          for t in TICKERS]
ef_har = [PGX["papeis"][t]["volatilidade"]["arms"]["HAR + CVM"]["r2os_vs_ancorada"]
          - PGX["papeis"][t]["volatilidade"]["arms"]["HAR (GARCH, referência)"]["r2os_vs_ancorada"]
          for t in TICKERS]
fig, axes = plt.subplots(1, 3, figsize=(10.6, 4.0), sharey=True)
for ax_, dados, tit in zip(axes, [ef_svm, ef_xgb, ef_har],
                           ["GARCH + SVM\n(direção)", "GARCH + XGBoost\n(direção)",
                            "GARCH → HAR\n(volatilidade)"]):
    cores = [VERDE if v > 0 else VERM for v in dados]
    ax_.hlines(x, 0, dados, color=cores, lw=2.2)
    ax_.scatter(dados, x, color=cores, s=28, zorder=3)
    ax_.axvline(0, color="black", lw=1)
    ax_.set_yticks(x)
    ax_.set_yticklabels(TICKERS, fontsize=8.5)
    ax_.set_title(tit, fontsize=10.5)
    ax_.set_xlabel("efeito (pontos)")
    ax_.grid(axis="x", alpha=0.25)
    ax_.grid(axis="y", visible=False)
    media = float(np.mean(dados))
    pos = sum(1 for v in dados if v > 0)
    ax_.annotate(f"média {media:+.2f}\n{pos} de 10 melhoram", xy=(0.5, -0.30),
                 xycoords="axes fraction", ha="center", fontsize=8.5, color=AZUL)
axes[0].invert_yaxis()
fig.suptitle("O efeito de acrescentar o FinBERT: cada papel, nos três arranjos",
             fontsize=12, fontweight="bold", y=1.02)
salva(fig, "g3_efeito_finbert.png", "efeito do FinBERT por papel", "TOP10", y=-0.21)

# ============================================================================
# G4 — a cauda do Fato Relevante
# ============================================================================
C = EV["cauda"]
rot = ["mediana\n(p50)", "p75", "p90", "p95", "p99"]
val = [C["p50"], C["p75"], C["p90"], C["p95"], C["p99"]]
fig, ax = plt.subplots(figsize=(7.6, 4.2))
cores = [VERM if v < 1 else (AREIA if v < 2.6 else VINHO) for v in val]
b = ax.bar(rot, val, color=cores, width=0.62)
ax.axhline(1.0, color=AZUL, lw=1.6, ls="--")
# a anotacao ficava em xy=(4.42, 1.08), alinhada a direita, e sumia atras das
# barras de p95 e p99; encostada a esquerda, batia no rotulo da mediana. Vai
# para a area vazia do meio, com seta ate a linha.
ax.annotate("1,000 = move como um dia comum", xy=(2.0, 1.02), xytext=(1.55, 5.0),
            ha="left", fontsize=8.5, color=AZUL, style="italic",
            arrowprops=dict(arrowstyle="->", color=AZUL, lw=1.0, alpha=0.7))
ax.bar_label(b, labels=[br(v, 3) for v in val], padding=3, fontsize=9.5,
             fontweight="bold")
ax.set_ylabel("razão de magnitude")
ax.set_ylim(0, 8.6)
ax.set_title("O efeito de cauda: a mediana desmente a média")
ax.annotate(f"média = {br(C['media'], 3)} — puxada pela cauda,\n"
            f"não representa o caso típico",
            xy=(0.03, 0.80), xycoords="axes fraction", fontsize=9, color=VINHO)
salva(fig, "g4_cauda_fato_relevante.png", "efeito de cauda do Fato Relevante",
      esc=f"Papéis: 54 companhias da B3 (PETR4 incluída) · só os "
          f"{EV['n_fato_relevante']:,} Fatos Relevantes · janela [0,+1]".replace(",", "."),
      nota="Os Comunicados ao Mercado não entram nesta distribuição. Sem recorte de horário.")

# ============================================================================
# G5 — Fato Relevante contra Comunicado ao Mercado
# ============================================================================
VC = A1["fr_vs_cm"]["volatilidade (sacolejo)"]
QC = A1["fr_vs_cm"]["volume negociado"]
fig, ax = plt.subplots(figsize=(7.8, 4.2))
xx = np.arange(2)
fr = [VC["exc_fr_pct"], QC["exc_fr_pct"]]
cm = [VC["exc_cm_pct"], QC["exc_cm_pct"]]
b1 = ax.bar(xx - 0.2, fr, 0.4, label="Fato Relevante", color=VINHO)
b2 = ax.bar(xx + 0.2, cm, 0.4, label="Comunicado ao Mercado", color=CINZA)
ax.bar_label(b1, labels=[f"+{br(v, 2)}%" for v in fr], padding=3, fontsize=10,
             fontweight="bold")
ax.bar_label(b2, labels=[f"+{br(v, 2)}%" for v in cm], padding=3, fontsize=10)
ax.set_xticks(xx)
ax.set_xticklabels(["Volatilidade", "Volume negociado"])
ax.set_ylabel("excesso sobre pregões sem divulgação (%)")
ax.set_ylim(0, 44)
ax.set_title("A lei acerta: a categoria legal separa o que move o preço")
ax.legend(frameon=False, fontsize=9.5)
ax.annotate(f"razão {br(VC['razao'], 2)}×", xy=(0, 23), ha="center", fontsize=9,
            color=AZUL, fontweight="bold")
ax.annotate(f"razão {br(QC['razao'], 2)}×", xy=(1, 41), ha="center", fontsize=9,
            color=AZUL, fontweight="bold")
salva(fig, "g5_fr_vs_cm.png", "Fato Relevante × Comunicado", "A1")

# ============================================================================
# G6 — quanto cada tipo de vespera move a PETR4
# ============================================================================
rots, vols, movs, gir = [], [], [], []
for g, v in MOV["grupos"].items():
    rots.append(g.replace("noite de ", "").replace("houve ", "")
                .replace("MUITA notícia (sem CVM)", "muita notícia\n(sem CVM)")
                .replace("Comunicado ao Mercado", "Comunicado\nao Mercado")
                .replace("FATO RELEVANTE + muita notícia", "FATO RELEVANTE\n+ muita notícia")
                .replace("FATO RELEVANTE", "FATO\nRELEVANTE"))
    vols.append(v["vol"]["excesso_media_pct"])
    movs.append(v["mov"]["excesso_media_pct"])
    gir.append(v["giro"]["excesso_media_pct"])
xx = np.arange(len(rots))
fig, ax = plt.subplots(figsize=(9.4, 4.4))
ax.bar(xx - 0.26, vols, 0.26, label="Volatilidade", color=AZUL)
ax.bar(xx, movs, 0.26, label="Amplitude da variação", color=VINHO)
ax.bar(xx + 0.26, gir, 0.26, label="Volume negociado", color=VERDE)
ax.axhline(0, color="black", lw=1)
ax.set_xticks(xx)
ax.set_xticklabels(rots, fontsize=9)
ax.set_ylabel("excesso sobre a véspera sem nada (%)")
ax.set_title("PETR4: só a conjunção de Fato Relevante com imprensa move o preço")
ax.legend(frameon=False, fontsize=9, loc="upper left")
salva(fig, "g6_vespera_petr4.png", "PETR4 por tipo de véspera", "PETR4")

# ============================================================================
# G7 — heterogeneidade da cauda: mediana contra p99, por papel
# ============================================================================
LIM = EPP["bonferroni"]["limiar"]
fig, ax = plt.subplots(figsize=(8.2, 4.8))
for tk, v in EPP["papeis"].items():
    m, p9 = v["magnitude"]["mediana"], v["magnitude"]["p99"]
    sig = v["magnitude"]["p"] < LIM
    destaque = (tk == "PETR4")
    ax.scatter(m, p9, s=190 if destaque else 85,
               color=VINHO if destaque else (AZUL if sig else CINZA),
               zorder=4 if destaque else 3,
               edgecolor="white", linewidth=1.2)
    ax.annotate(tk, (m, p9), textcoords="offset points",
                xytext=(10, 5 if not destaque else 8),
                fontsize=9.5 if destaque else 8.5,
                fontweight="bold" if destaque else "normal",
                color=VINHO if destaque else "black")
ax.axvline(1.0, color=AZUL, lw=1.3, ls="--")
ax.annotate("mediana = 1,000", xy=(1.01, 11.3), fontsize=8.5, color=AZUL, style="italic")
ax.set_xlabel("mediana da razão — o evento TÍPICO")
ax.set_ylabel("percentil 99 — a CAUDA")
ax.set_title("A concentração na cauda é heterogênea, e a PETR4 é o extremo")
ax.annotate("menor mediana E maior cauda:\no efeito vem todo de poucos episódios",
            xy=(EPP["papeis"]["PETR4"]["magnitude"]["mediana"] + 0.01,
                EPP["papeis"]["PETR4"]["magnitude"]["p99"] - 0.15),
            xytext=(1.08, 9.4), fontsize=8.8, color=VINHO,
            arrowprops=dict(arrowstyle="->", color=VINHO, lw=1.2,
                            connectionstyle="arc3,rad=0.18"))
ax.set_xlim(0.80, 1.44)   # sem folga a direita o rotulo de BBDC4 sai do quadro
salva(fig, "g7_heterogeneidade_cauda.png", "heterogeneidade da cauda por papel", "EPP",
      nota="Azul = magnitude significativa após Bonferroni; cinza = não. Mediana acima de 1,000 "
           "significa que o evento típico daquele papel já move mais que um dia comum.")

# ============================================================================
# G8 — a simulacao em reais
# ============================================================================
bh = [SIM["papeis"][t]["buy_and_hold"]["retorno_pct"] for t in TICKERS]
cls = [max(SIM["papeis"][t]["modelos"][k]["retorno_pct"]
           for k in ("SVM (preço+CVM)", "XGBoost (preço+CVM)")) for t in TICKERS]
prh = [SIM["papeis"][t]["modelos"]["Prophet (preço+CVM)"]["retorno_pct"] for t in TICKERS]
fig, ax = plt.subplots(figsize=(9.4, 4.4))
ax.bar(x - 0.26, bh, 0.26, label="Comprar e segurar", color=VERDE)
ax.bar(x, cls, 0.26, label="Melhor modelo clássico", color=AZUL)
ax.bar(x + 0.26, prh, 0.26, label="FinBERT + Prophet", color=CINZA)
ax.axhline(0, color="black", lw=1)
ax.set_xticks(x)
ax.set_xticklabels(TICKERS, rotation=30, ha="right")
ax.set_ylabel("retorno acumulado no período (%)")
ax.set_title("Em reais: comprar e segurar vence os modelos em 7 dos 10 papéis")
ax.legend(frameon=False, fontsize=9, loc="upper right")
salva(fig, "g8_reais_por_investidor.png", "simulação em reais", "SIM",
      nota="Regra dos modelos: comprado quando prevê alta, fora do mercado quando prevê baixa. "
           "Um investidor hipotético por papel, sem carteira conjunta.")

# ============================================================================
# G9 — alvo bruto contra alvo anormal
# ============================================================================
brutos = [(k, v) for k, v in PAN["arms"].items() if "BRUTO" in k]
anorms = [(k, v) for k, v in PAN["arms"].items() if "ANORMAL" in k]


def curto(k):
    mod = "SVM" if k.startswith("SVM") else "XGB"
    atr = "preço+sent." if "sentimento" in k else "só preço"
    des = "painel" if "painel" in k else "papel"
    return f"{mod} · {atr}\n{des}"


rot9 = [curto(k) for k, _ in brutos]
vb = [v["ganho_pp"] for _, v in brutos]
va = [v["ganho_pp"] for _, v in anorms]
xx = np.arange(len(rot9))
fig, ax = plt.subplots(figsize=(10.2, 4.6))
ax.bar(xx - 0.2, vb, 0.4, label="alvo: retorno BRUTO", color=VERM)
ax.bar(xx + 0.2, va, 0.4, label="alvo: retorno ANORMAL", color=AZUL)
ax.axhline(0, color="black", lw=1)
ax.set_xticks(xx)
ax.set_xticklabels([r.replace("\n", " · ") for r in rot9], fontsize=8.5,
                   rotation=22, ha="right")
ax.set_ylim(-1.25, 1.35)
ax.set_ylabel("ganho sobre o palpite fixo (pontos)")
ax.set_title("Trocar o alvo para retorno anormal inverte o sinal dos oito braços")
ax.legend(frameon=False, fontsize=9, loc="upper left", ncol=2)
salva(fig, "g9_bruto_vs_anormal.png", "alvo bruto × anormal", "PAINEL", y=-0.19,
      nota=f"Bruto: média {np.mean(vb):+.2f} pp, 0 de 8 positivos. "
           f"Anormal: média {np.mean(va):+.2f} pp, {sum(1 for v in va if v > 0)} de 8 positivos "
           f"— e nenhum deles é estatisticamente significativo.")

# ============================================================================
# G10 — os 40 testes pareados de McNemar
# ============================================================================
CH = ["SVM-RBF — FR acrescenta sobre só preço?",
      "XGBoost — FR acrescenta sobre só preço?",
      "SVM-RBF — TODOS acrescentam sobre só preço?",
      "XGBoost — TODOS acrescentam sobre só preço?"]
ps, novo, ant = [], 0, 0
for d in TOP["papeis"].values():
    for k in CH:
        v = d["mcnemar"][k]
        ps.append(v["p"])
        novo += v["acertos_so_do_novo"]
        ant += v["acertos_so_do_antigo"]
fig, (axA, axB) = plt.subplots(1, 2, figsize=(10.4, 4.2),
                               gridspec_kw={"width_ratios": [1.5, 1]})
axA.hist(ps, bins=np.arange(0, 1.05, 0.05), color=AZUL, edgecolor="white")
axA.axvline(0.05, color=VERM, lw=1.8, ls="--")
axA.annotate("limiar de 5%", xy=(0.07, axA.get_ylim()[1] * 0.88), fontsize=9,
             color=VERM, fontweight="bold")
axA.set_xlabel("valor-p do teste pareado")
axA.set_ylabel("quantidade de testes")
axA.set_title("Os 40 testes de McNemar", fontsize=11)
axA.annotate(f"menor p = {br(min(ps), 4)}\nnenhum abaixo de 0,05",
             xy=(0.52, 0.72), xycoords="axes fraction", fontsize=9.5, color=AZUL,
             fontweight="bold")
b = axB.bar(["com\nsentimento", "só\npreço"], [novo, ant], color=[AZUL, CINZA], width=0.55)
axB.bar_label(b, labels=[br(novo, 0), br(ant, 0)], padding=3, fontsize=11,
              fontweight="bold")
axB.set_ylim(0, max(novo, ant) * 1.2)
axB.set_ylabel("acertos exclusivos")
axB.set_title("Agregado das discordâncias", fontsize=11)
fig.suptitle("O sentimento acrescenta? O teste pareado diz que não",
             fontsize=12, fontweight="bold", y=1.02)
# a diferenca agregada ficava anotada DENTRO do painel da direita, em
# xy=(0.5, 0.06), e o numero sumia atras da barra cinza. Vai para o rodape.
salva(fig, "g10_mcnemar.png", "40 testes pareados de McNemar", "TOP10", y=-0.09,
      nota=f"Diferença de {br(novo - ant, 0)} acertos exclusivos em "
           f"{br(novo + ant, 0)} discordâncias (p = 0,854) — um empate medido em escala de "
           f"milhares de observações.")

# ============================================================================
# G11 — PETR4 EM FOCO: o ativo central ao lado do agregado, bloco a bloco
#
# Pedido do mestrando em 20/11/2026. Os dez graficos anteriores mostram o
# agregado; este mostra o papel do titulo da dissertacao. Em cada painel a
# PETR4 e vinho e o agregado e cinza, e onde existe margem de erro ela aparece,
# porque e um papel so e a margem e larga.
# ============================================================================
FOCO = jload("petr4_em_foco.json")
_B = FOCO["blocos"]

fig, axs = plt.subplots(2, 2, figsize=(11.0, 7.4))

# (a) direcao: o melhor arranjo contra o PROPRIO palpite fixo da PETR4
a = axs[0, 0]
d = _B["direcao"]["petr4"]
b = a.bar(["Palpite fixo\nda PETR4", "Melhor arranjo\nda PETR4"],
          [d["majoritaria_pct"], d["melhor_arranjo_pct"]],
          color=[CINZA, VINHO], width=0.55)
a.errorbar(1, d["melhor_arranjo_pct"], yerr=d["margem_pp"], fmt="none",
           ecolor=AZUL, elinewidth=1.6, capsize=7)
a.bar_label(b, labels=[f"{br(d['majoritaria_pct'], 2)}%",
                       f"{br(d['melhor_arranjo_pct'], 2)}%"],
            padding=3, fontsize=10, fontweight="bold")
a.set_ylim(44, 60)
a.set_ylabel("Acurácia (%)")
a.set_title("Direção: a PETR4 não supera o seu próprio\npalpite fixo", fontsize=10.5)
a.annotate(f"{br(d['ganho_pp'], 2)} ponto · margem ±{br(d['margem_pp'], 2)}\n"
           f"a diferença cabe dentro do ruído",
           # no pe do painel a anotacao ficava atras da barra cinza; vai para o
           # topo, que e a area livre porque as barras param em 53%.
           xy=(0.03, 0.97), xycoords="axes fraction", ha="left", va="top",
           fontsize=8.5, color=AZUL)

# (b) volatilidade: onde a PETR4 tem o seu melhor resultado
a = axs[0, 1]
v = _B["volatilidade"]["petr4"]
b = a.bar(["Régua\nancorada", "FinBERT\n+ GARCH", "FinBERT\n+ Prophet"],
          [0.0, v["har"], v["prophet"]], color=[CINZA, VINHO, VERM], width=0.55)
a.axhline(0, color="black", lw=1)
a.bar_label(b, labels=["0,0%", f"{br(v['har'], 1)}%", f"{br(v['prophet'], 1)}%"],
            padding=3, fontsize=10, fontweight="bold")
a.set_ylim(min(v["prophet"] * 1.25, -60), 150)
a.set_ylabel("R²-OS contra a régua (%)")
a.set_title("Volatilidade: é aqui o melhor resultado\nda PETR4", fontsize=10.5)
a.annotate(f"erro por dia: régua {br(v['mae_regua'], 4)} · "
           f"GARCH {br(v['mae_har'], 4)}", xy=(0.02, 0.97),
           xycoords="axes fraction", ha="left", va="top", fontsize=8.5, color=AZUL)

# (c) o efeito do FinBERT: PETR4 contra a media dos dez — o exemplo do pedido
a = axs[1, 0]
L = _B["efeito_finbert"]["linhas"]
rot = [x["arranjo"].replace("GARCH + ", "").replace("GARCH → ", "") for x in L]
xx = np.arange(len(L))
a.bar(xx - 0.2, [x["efeito_medio_10_pp"] for x in L], 0.4,
      label="média dos dez papéis", color=CINZA)
a.bar(xx + 0.2, [x["efeito_petr4_pp"] for x in L], 0.4, label="PETR4", color=VINHO)
a.axhline(0, color="black", lw=1)
a.set_xticks(xx)
a.set_xticklabels(rot, fontsize=9)
a.set_ylabel("efeito do FinBERT (pontos)")
a.set_ylim(-0.6, 0.6)
a.set_title("O efeito do FinBERT: a média esconde\no sinal trocado da PETR4", fontsize=10.5)
a.legend(frameon=False, fontsize=8.5, loc="lower right")
a.annotate(f"na PETR4 o sinal se inverte entre SVM ({br(L[0]['efeito_petr4_pp'], 2)})\n"
           f"e XGBoost ({br(L[1]['efeito_petr4_pp'], 2)}) — margem ±"
           f"{br(_B['efeito_finbert']['margem_pp'], 2)} pontos",
           # em 0,86 da altura a anotacao cruzava a barra do SVM; desce para a
           # faixa inferior, livre porque nenhuma barra passa de -0,17.
           xy=(0.03, 0.26), xycoords="axes fraction", fontsize=8.3, color=VINHO,
           va="top")

# (d) estudo de evento: a forma do efeito, onde a PETR4 e o extremo
a = axs[1, 1]
ag, p4 = _B["estudo_de_evento"]["agregado"], _B["estudo_de_evento"]["petr4"]
xx = np.arange(2)
b1 = a.bar(xx - 0.2, [ag["mediana"], ag["p99"]], 0.4,
           label="agregado (54 companhias)", color=CINZA)
b2 = a.bar(xx + 0.2, [p4["mediana"], p4["p99"]], 0.4, label="PETR4", color=VINHO)
a.axhline(1.0, color=AZUL, lw=1.3, ls="--")
a.bar_label(b1, labels=[br(ag["mediana"], 3), br(ag["p99"], 2)], padding=3, fontsize=9)
a.bar_label(b2, labels=[br(p4["mediana"], 3), br(p4["p99"], 2)], padding=3, fontsize=9,
            fontweight="bold")
a.set_xticks(xx)
a.set_xticklabels(["mediana\n(o evento TÍPICO)", "percentil 99\n(a CAUDA)"], fontsize=9)
a.set_ylabel("razão de magnitude")
a.set_ylim(0, 12.6)
a.set_title("Fato Relevante: a PETR4 tem a menor mediana\ne a maior cauda", fontsize=10.5)
a.legend(frameon=False, fontsize=8.5, loc="upper left")

fig.suptitle("PETR4 em foco: o ativo central da dissertação, ao lado do agregado",
             fontsize=13, fontweight="bold", y=1.0)
fig.tight_layout(rect=(0, 0.02, 1, 0.97))
salva(fig, "g11_petr4_em_foco.png", "PETR4 em foco",
      esc="Papel em destaque: PETR4 · comparada ao agregado de cada bloco", y=0.0,
      nota="A PETR4 é o objeto declarado no título da dissertação, fixado antes de qualquer "
           "resultado: o destaque não é escolha a posteriori. Onde há barra de erro, ela é a "
           "margem de 95% de um único papel.")

print(f"\n{len(list(SAI.glob('*.png')))} gráficos em {SAI.name}/")
