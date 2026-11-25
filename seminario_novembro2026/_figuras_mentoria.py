# -*- coding: utf-8 -*-
# ==============================================================================
#  _figuras_mentoria.py — as figuras pedidas na mentoria de novembro/2026.
#
#  Por que estas figuras existem, e nao um texto a mais:
#    - slide 11 e 20: as figuras herdadas descreviam SO a fase de julho (um
#      ativo, so a imprensa, so o XGBoost). Nao mencionavam a CVM, o SVM, o
#      HAR/Prophet nem o estudo de evento, que e metade do trabalho de hoje.
#    - slide 21 e 23: nao havia figura nenhuma; o slide era um bloco de texto.
#    - slide 50/51: dois slides de texto que dizem a mesma coisa; viram um.
#
#  Nenhum numero e digitado aqui: tudo vem dos JSON de CVM/dados/ ou de
#  constantes ja conferidas pelo script de conferencia. Cada figura declara a
#  sua fonte no proprio desenho.
#
#  Nota de cor: estas sao FIGURAS DE DIAGRAMA, nao graficos de dados. A cor e
#  estrutural e cada caixa carrega o seu proprio rotulo, de modo que a
#  identidade nunca depende da cor sozinha. A unica figura que codifica dado
#  por cor e a linha do tempo da separacao dos dados, e ali a escala e
#  SEQUENCIAL (um matiz, claro -> escuro), que e a forma correta para fases
#  ordenadas.
#
#  Uso: python _figuras_mentoria.py
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.patches as mp          # noqa: E402
import matplotlib.pyplot as plt          # noqa: E402

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"
SAIDA = AQUI / "graficos_mentoria"
SAIDA.mkdir(exist_ok=True)

# ── identidade visual do deck (mesma de _gerar_graficos.py) ────────────────
VINHO = "#810539"
AZUL = "#1F3864"
AZUL_MED = "#2E75B6"
VERDE = "#1A7F37"
AREIA = "#BF8F00"
VERM = "#B42318"
CINZA = "#595959"
CINZA_CL = "#8C8C8C"
TINTA = "#262626"
PAPEL = "#FFFFFF"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "savefig.dpi": 200,
    "savefig.facecolor": PAPEL,
        "savefig.pad_inches": 0.0,
})


def jload(nome):
    return json.loads((DADOS / nome).read_text(encoding="utf-8"))


FUNIL = jload("funil_de_dados.json")
EV = jload("estudo_evento_resultado.json")
A1 = jload("numeros_artigo1.json")
PER = jload("periodo_teste.json")
FOCO = jload("petr4_em_foco.json")


def br(n: int) -> str:
    return f"{n:,}".replace(",", ".")


# ── primitivas de desenho ──────────────────────────────────────────────────
def _larg_pol(fig, txt, sz, bold=False):
    """Largura do texto EM POLEGADAS, medida no renderizador — nao estimada.

    A estimativa por 'largura media de caractere' erra feio na DejaVu Sans
    (acentos, maiusculas, digitos de largura fixa), e o erro so aparece quando
    a figura ja esta no slide. Medir custa um render e resolve de uma vez.
    """
    t = fig.text(0, 0, txt, fontsize=sz,
                 fontweight="bold" if bold else "normal")
    fig.canvas.draw()
    bb = t.get_window_extent(renderer=fig.canvas.get_renderer())
    t.remove()
    return bb.width / fig.dpi


def quebra(fig, txt, sz, largura, bold=False):
    """Quebra `txt` em linhas que cabem em `largura` polegadas, de verdade."""
    linhas, atual = [], ""
    for palavra in str(txt).split():
        cand = (atual + " " + palavra).strip()
        if atual and _larg_pol(fig, cand, sz, bold) > largura:
            linhas.append(atual)
            atual = palavra
        else:
            atual = cand
    if atual:
        linhas.append(atual)
    return linhas or [""]


def tela(larg, alt):
    # O eixo ocupa a figura INTEIRA de proposito: so assim uma unidade de dado
    # vale uma polegada, e a medida devolvida por _larg_pol pode ser comparada
    # direto com a largura de uma caixa. Com as margens padrao do subplots, o
    # texto media certo em polegadas e era desenhado maior em dados.
    fig = plt.figure(figsize=(larg, alt))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, larg)
    ax.set_ylim(0, alt)
    ax.axis("off")
    ax.invert_yaxis()
    return fig, ax


def caixa(ax, x, y, w, h, *, titulo="", linhas=(), fundo=AZUL, borda=None,
          cor_tit=PAPEL, cor_txt=PAPEL, sz_tit=11.5, sz_txt=9.2, raio=0.07,
          alinha="center"):
    """Caixa arredondada com titulo e linhas. O texto e quebrado na largura."""
    ax.add_patch(mp.FancyBboxPatch(
        (x, y), w, h, boxstyle=f"round,pad=0,rounding_size={raio}",
        facecolor=fundo, edgecolor=borda or fundo, linewidth=1.4, zorder=2))
    fig = ax.figure
    util = w - 0.22
    bloco = []
    if titulo:
        for ln in quebra(fig, titulo, sz_tit, util, True):
            bloco.append((ln, sz_tit, True, cor_tit))
    for l in linhas:
        for ln in quebra(fig, l, sz_txt, util):
            bloco.append((ln, sz_txt, False, cor_txt))
    alt_tot = sum(s / 72 * 1.42 for _, s, _, _ in bloco)
    yy = y + (h - alt_tot) / 2
    xa = x + w / 2 if alinha == "center" else x + 0.10
    ha = "center" if alinha == "center" else "left"
    for ln, s, bold, cor in bloco:
        yy += s / 72 * 1.42
        ax.text(xa, yy - s / 72 * 0.38, ln, ha=ha, va="baseline", fontsize=s,
                color=cor, fontweight="bold" if bold else "normal", zorder=3)


def seta(ax, x1, y1, x2, y2, cor=CINZA, lw=2.0, estilo="-|>"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), zorder=1,
                arrowprops=dict(arrowstyle=estilo, color=cor, linewidth=lw,
                                shrinkA=2, shrinkB=2))


def rotulo(ax, x, y, txt, *, sz=10, cor=TINTA, bold=False, ha="left",
           italico=False):
    ax.text(x, y, txt, fontsize=sz, color=cor, ha=ha, va="center",
            fontweight="bold" if bold else "normal",
            style="italic" if italico else "normal", zorder=4)


def fonte(ax, larg, alt, txt):
    ax.text(larg / 2, alt - 0.04, txt, fontsize=7.6, color=CINZA_CL,
            ha="center", va="bottom", style="italic", zorder=4)


def cartao(ax, x, y, w, h, titulo, linhas, cor, sz_tit=11.5, sz_txt=9.4):
    """Cartao claro com barra de cor a esquerda — para texto longo."""
    ax.add_patch(mp.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.06",
        facecolor="#FAFAFA", edgecolor="#D6D6D6", linewidth=1.1, zorder=2))
    ax.add_patch(mp.Rectangle((x, y + 0.05), 0.075, h - 0.10, facecolor=cor,
                              edgecolor="none", zorder=3))
    fig = ax.figure
    xx = x + 0.22
    util = w - 0.42
    yy = y + 0.32
    for ln in quebra(fig, titulo, sz_tit, util, True):
        ax.text(xx, yy, ln, fontsize=sz_tit, color=cor, fontweight="bold",
                ha="left", va="baseline", zorder=4)
        yy += sz_tit / 72 * 1.45
    yy += 0.07
    for l in linhas:
        for ln in quebra(fig, l, sz_txt, util):
            ax.text(xx, yy, ln, fontsize=sz_txt, color=TINTA, ha="left",
                    va="baseline", zorder=4)
            yy += sz_txt / 72 * 1.42
        yy += 0.05


# ============================================================================
#  FIG 1 — slide 11: contribuicoes
#  Pedido: "atualizar o corpus de noticias/comunicados; incluir SVM".
#  A figura anterior mostrava so a imprensa e so o XGBoost.
# ============================================================================
def fig_contribuicoes():
    L, A = 12.10, 5.15
    fig, ax = tela(L, A)

    ax.add_patch(mp.FancyBboxPatch(
        (0.12, 0.26), L - 0.24, 2.02, boxstyle="round,pad=0,rounding_size=0.08",
        facecolor="#FBF2F6", edgecolor=VINHO, linewidth=1.8, zorder=1))
    ax.text(L / 2, 0.60, "CONTRIBUIÇÃO PRINCIPAL — framework preditivo de Data Fusion",
            fontsize=13.5, color=VINHO, fontweight="bold", ha="center",
            va="baseline", zorder=4)

    etapas = [
        ("Duas fontes\nde texto", [f"{br(261960)} manchetes",
                                   f"+ {br(FUNIL['etapas_da_coleta']['1_coletados']['total'])} docs. da CVM"], AZUL),
        ("FinBERT-PT-BR", ["sentimento do texto", "polaridade × confiança"], VERDE),
        ("GARCH(1,1)", ["volatilidade", "condicional (risco)"], AREIA),
        ("Data Fusion", ["um vetor por pregão", "tudo defasado em t−1"], CINZA),
        ("SVM  ·  XGBoost", ["direção do fechamento", "e volatilidade"], VINHO),
    ]
    x0, dx = 0.37, 0.32
    w = (L - 0.74 - dx * 4) / 5
    for i, (tit, lin, cor) in enumerate(etapas):
        x = x0 + i * (w + dx)
        caixa(ax, x, 0.80, w, 1.30, titulo=tit.replace("\n", " "), linhas=lin,
              fundo=cor, sz_tit=11.0, sz_txt=8.8)
        if i < 4:
            seta(ax, x + w + 0.03, 1.45, x + w + dx - 0.03, 1.45, cor=CINZA_CL, lw=2.2)

    ax.text(0.12, 2.62, "CONTRIBUIÇÕES COMPLEMENTARES", fontsize=11,
            color=CINZA, fontweight="bold", ha="left", va="baseline", zorder=4)

    ev = FUNIL["amostras_de_analise"]["estudo_de_evento_por_data"]
    # numeros_artigo1.json -> horario.grupos: o grupo das entregas pos-fechamento
    POS_FECHA = next(v for k, v in A1["horario"]["grupos"].items()
                     if "fechamento" in k)
    cartoes = [
        ("Corpus datado, em duas fontes",
         [f"{br(261960)} manchetes de 5 portais, 2016–2026, com hora exata.",
          f"{br(FUNIL['etapas_da_coleta']['1_coletados']['total'])} documentos da CVM de "
          f"{A1['n_papeis']} companhias, {A1['periodo']}.",
          "A relevância do texto deixa de ser definida por nós e passa a ser "
          "definida pela Resolução CVM 44."], AZUL),
        ("Método para a hora oficial da CVM",
         [f"{br(FUNIL['etapas_da_coleta']['2_com_hora_oficial']['total'])} documentos com a hora "
          "OFICIAL de entrega, obtida do recibo do Protocolo de Entrega.",
          "É a hora de entrega que decide se a divulgação conta para o pregão "
          "do dia ou para o seguinte.",
          f"Nos {br(POS_FECHA['n'])} Fatos Relevantes entregues após o "
          "fechamento, quem reage é o pregão SEGUINTE — sem a hora, o evento "
          "seria atribuído ao dia errado."], VERDE),
        ("Resultado medido, e declarado",
         ["Magnitude: o Fato Relevante sacode "
          + f"{EV['fr_vs_cm']['fr']:.3f}".replace(".", ",")
          + f"× um dia comum ({br(ev['total'])} eventos).",
          "Direção: nula — nenhuma das 132 configurações sobrevive à correção "
          "de Bonferroni.",
          "O texto é radar de risco, não bússola de direção."], VINHO),
    ]
    wc = (L - 0.24 - 0.56) / 3
    for i, (t, l, c) in enumerate(cartoes):
        cartao(ax, 0.12 + i * (wc + 0.28), 2.74, wc, 2.18, t, l, c)

    fonte(ax, L, A, "Fonte: elaborado pelo autor, a partir de CVM/dados/*.json "
                    "e do corpus de imprensa da pesquisa.")
    fig.savefig(SAIDA / "fig11_contribuicoes.png")
    plt.close(fig)
    print("  fig11_contribuicoes.png")


def faixa_titulo(ax, x, y, w, txt, cor=CINZA, sz=10.5):
    ax.text(x + w / 2, y, txt, fontsize=sz, color=cor, fontweight="bold",
            ha="center", va="baseline", zorder=4)


# ============================================================================
#  FIG 2 — slide 20: arquitetura da solucao
#  Pedido: "verificar se e necessario alguma atualizacao para ajustar aos
#  novos testes". Era necessario: a figura antiga tinha um ativo, uma fonte de
#  texto e um modelo. Hoje sao duas fontes, dois alvos, quatro familias de
#  modelo e uma camada de inferencia que nao existia.
# ============================================================================
def fig_arquitetura():
    # A proporcao nao e estetica: a area util de um slide 16:9 deste deck tem
    # cerca de 11,8 x 5,3 pol. Uma figura mais alta que 2,2:1 so entra
    # encolhida, com letra ilegivel.
    L, A = 13.20, 5.85
    fig, ax = tela(L, A)

    g_col = 0.24
    w = (L - 0.20 - g_col * 3) / 4
    x = [0.10 + i * (w + g_col) for i in range(4)]
    for xi, t in zip(x, ["1 · ENTRADAS", "2 · REPRESENTAÇÃO",
                         "3 · FUSÃO E MODELOS", "4 · AVALIAÇÃO"]):
        faixa_titulo(ax, xi, 0.34, w, t)

    base = PER["base_completa"]
    ent = [
        ("Preços (B3)", [f"{base['tickers']} papéis, OHLCV",
                         "01/06/2017 a 15/09/2026"], AZUL),
        ("Imprensa", [f"{br(261960)} manchetes", "5 portais, hora de publicação"], AZUL_MED),
        ("CVM — dados abertos", [f"{br(FUNIL['etapas_da_coleta']['1_coletados']['total'])} documentos",
                                 f"{A1['n_papeis']} companhias, hora oficial"], VINHO),
    ]
    rep = [
        ("GARCH(1,1) t-Student", ["volatilidade condicional", "σ do pregão"], AREIA),
        ("FinBERT-PT-BR", ["sentimento do texto", "índice diário (ISM)"], VERDE),
        ("Resolução CVM 44", ["rótulo LEGAL de relevância", "Fato Relevante × Comunicado"], VINHO),
    ]
    h, g = 1.22, 0.20
    y0 = 0.50
    for i in range(3):
        y = y0 + i * (h + g)
        caixa(ax, x[0], y, w, h, titulo=ent[i][0], linhas=ent[i][1],
              fundo=ent[i][2], sz_tit=11, sz_txt=8.8)
        caixa(ax, x[1], y, w, h, titulo=rep[i][0], linhas=rep[i][1],
              fundo=rep[i][2], sz_tit=11, sz_txt=8.8)
        seta(ax, x[0] + w + 0.02, y + h / 2, x[1] - 0.02, y + h / 2, cor=CINZA_CL)

    # coluna 3
    caixa(ax, x[2], y0, w, 0.96, titulo="Data Fusion",
          linhas=["um vetor por pregão — tudo defasado em t−1"],
          fundo=CINZA, sz_tit=11.5, sz_txt=8.8)
    caixa(ax, x[2], y0 + 1.10, w, 1.20, titulo="Direção do fechamento",
          linhas=["SVM-RBF  ·  XGBoost", "alvo bruto e alvo anormal"],
          fundo=AZUL, sz_tit=11, sz_txt=8.8)
    caixa(ax, x[2], y0 + 2.44, w, 1.20, titulo="Volatilidade e evento",
          linhas=["HAR  ·  Prophet", "modelo de mercado (estudo de evento)"],
          fundo=AREIA, sz_tit=11, sz_txt=8.8)
    # As tres representacoes entram JUNTAS na fusao: desenhar tres diagonais
    # atravessando a figura sugeriria tres caminhos separados. A espinha
    # vertical diz o que o desenho precisa dizer — elas se juntam antes.
    esp = x[2] - 0.13
    for i in range(3):
        yi = y0 + i * (h + g) + h / 2
        ax.plot([x[1] + w + 0.02, esp], [yi, yi], color=CINZA_CL, lw=1.6, zorder=1)
    ax.plot([esp, esp], [y0 + h / 2, y0 + 2 * (h + g) + h / 2],
            color=CINZA_CL, lw=1.6, zorder=1)
    seta(ax, esp, y0 + 0.48, x[2] - 0.02, y0 + 0.48, cor=CINZA_CL)
    seta(ax, x[2] + w / 2, y0 + 0.98, x[2] + w / 2, y0 + 1.08, cor=CINZA_CL)
    seta(ax, x[2] + w / 2, y0 + 2.32, x[2] + w / 2, y0 + 2.42, cor=CINZA_CL)

    # coluna 4
    aval = [
        ("Adversário declarado", ["classe majoritária do papel",
                                  "e régua ingênua ancorada"], AZUL),
        ("Inferência", ["binomial · McNemar pareado",
                        "bootstrap em blocos de data"], VERDE),
        ("Múltiplas comparações", ["Bonferroni: 132 testes",
                                   "limiar corrigido 0,000379"], VINHO),
    ]
    for i in range(3):
        y = y0 + i * (h + g)
        caixa(ax, x[3], y, w, h, titulo=aval[i][0], linhas=aval[i][1],
              fundo=aval[i][2], sz_tit=11, sz_txt=8.8)
    seta(ax, x[2] + w + 0.02, y0 + 1.82, x[3] - 0.02, y0 + 1.82, cor=CINZA_CL)

    ax.text(L / 2, 5.08, "Causalidade temporal: nenhum atributo usa informação do próprio "
                         "pregão. Divulgação após as 17h conta para o pregão seguinte.",
            fontsize=9.6, color=TINTA, ha="center", va="baseline", style="italic", zorder=4)
    fonte(ax, L, A, "Fonte: elaborado pelo autor, conforme os scripts CVM/01–34 e "
                    "src/ da pesquisa.")
    fig.savefig(SAIDA / "fig20_arquitetura.png")
    plt.close(fig)
    print("  fig20_arquitetura.png")


# ============================================================================
#  FIG 3 — slide 21: do texto ao numero, e do numero a previsao
#  Pedido: "atualizar o slide pois temos tambem comunicados da CVM, se
#  possivel uma ilustracao de como e feita a analise de sentimento, da
#  volatilidade e do data fusion". As tres coisas numa figura so, porque e
#  justamente a CONVERGENCIA delas que se chama Data Fusion.
# ============================================================================
def fig_sentimento_fusao():
    L, A = 11.90, 5.32
    fig, ax = tela(L, A)

    xs = [0.08, 2.92, 5.56, 8.46]
    ws = [2.72, 2.50, 2.38, 3.36]
    for xi, wi, t in zip(xs, ws, ["O QUE ENTRA", "COMO VIRA NÚMERO",
                                  "O NÚMERO DO DIA", "A FUSÃO, E A DECISÃO"]):
        faixa_titulo(ax, xi, 0.32, wi, t)

    am = FUNIL["petr4"]["amostra"][0]
    pistas = [
        # (entrada, transformacao, numero, cor)
        (("Imprensa", ["manchete datada, com hora", "“Petrobras anuncia dividendos "
                       "recordes”"]),
         ("FinBERT-PT-BR", ["classifica o texto em", "positivo / neutro / negativo",
                            "com um grau de confiança"]),
         ("ISM do dia", ["média da polaridade,", "ponderada pela confiança"]), VERDE),
        (("CVM — divulgação oficial", [f"Fato Relevante, {am['data'][8:10]}/{am['data'][5:7]}/{am['data'][:4]}",
                                       f"“{am['assunto'][:46]}”"]),
         ("FinBERT + Resolução 44", ["o mesmo modelo lê o texto;", "a LEI diz se é "
                                     "Fato Relevante", "ou Comunicado ao Mercado"]),
         ("Bloco CVM do dia", ["sentimento médio, máximo e", "mínimo, confiança, "
                               "quantidade,", "e houve Fato Relevante?"]), VINHO),
        (("Preços (B3)", ["fechamentos ajustados", "log-retorno do pregão"]),
         ("GARCH(1,1) t-Student", ["estima a volatilidade", "condicional — o risco",
                                   "de hoje dado o passado"]),
         ("σ do dia", ["volatilidade condicional", "estimada pelo GARCH"]), AREIA),
    ]
    h, g = 1.22, 0.18
    y0 = 0.46
    for i, ((e_t, e_l), (m_t, m_l), (n_t, n_l), cor) in enumerate(pistas):
        y = y0 + i * (h + g)
        caixa(ax, xs[0], y, ws[0], h, titulo=e_t, linhas=e_l, fundo=cor,
              sz_tit=10.5, sz_txt=8.4)
        caixa(ax, xs[1], y, ws[1], h, titulo=m_t, linhas=m_l, fundo="#F2F2F2",
              borda=cor, cor_tit=cor, cor_txt=TINTA, sz_tit=10.5, sz_txt=8.4)
        caixa(ax, xs[2], y, ws[2], h, titulo=n_t, linhas=n_l, fundo="#FFFFFF",
              borda=cor, cor_tit=cor, cor_txt=TINTA, sz_tit=10.5, sz_txt=8.4)
        seta(ax, xs[0] + ws[0] + 0.02, y + h / 2, xs[1] - 0.02, y + h / 2, cor=CINZA_CL)
        seta(ax, xs[1] + ws[1] + 0.02, y + h / 2, xs[2] - 0.02, y + h / 2, cor=CINZA_CL)

    esp = xs[3] - 0.26
    for i in range(3):
        yi = y0 + i * (h + g) + h / 2
        ax.plot([xs[2] + ws[2] + 0.02, esp], [yi, yi], color=CINZA_CL, lw=1.6, zorder=1)
    ax.plot([esp, esp], [y0 + h / 2, y0 + 2 * (h + g) + h / 2], color=CINZA_CL,
            lw=1.6, zorder=1)
    seta(ax, esp, y0 + 0.62, xs[3] - 0.02, y0 + 0.62, cor=CINZA_CL)

    caixa(ax, xs[3], y0, ws[3], 1.12, titulo="DATA FUSION — o vetor do pregão",
          linhas=["x = [ retorno, σ, ISM, ISM por categoria,",
                  "bloco CVM ] — tudo da VÉSPERA (t−1)"],
          fundo=CINZA, sz_tit=11, sz_txt=8.8)
    seta(ax, xs[3] + ws[3] / 2, y0 + 1.14, xs[3] + ws[3] / 2, y0 + 1.42, cor=CINZA_CL)
    caixa(ax, xs[3], y0 + 1.44, ws[3], 1.12, titulo="CLASSIFICADOR",
          linhas=["SVM-RBF  ·  XGBoost", "devolve a probabilidade de alta"],
          fundo=AZUL, sz_tit=11, sz_txt=8.8)
    seta(ax, xs[3] + ws[3] / 2, y0 + 2.58, xs[3] + ws[3] / 2, y0 + 2.86, cor=CINZA_CL)
    caixa(ax, xs[3], y0 + 2.88, ws[3], 1.12, titulo="DIREÇÃO DO PREGÃO t",
          linhas=["alta ou baixa — uma previsão por pregão"],
          fundo=VINHO, sz_tit=11, sz_txt=8.8)

    ax.text(L / 2, 4.70, "Nada que entra no vetor é do próprio pregão t. "
                         "Divulgação após as 17h conta para o pregão seguinte — é o corte "
                         "que impede usar o futuro.",
            fontsize=9.4, color=TINTA, ha="center", va="baseline", style="italic", zorder=4)
    fonte(ax, L, A, "Fonte: elaborado pelo autor. Exemplo de divulgação real da PETR4, "
                    "de CVM/dados/cvm_para_classificar.csv.")
    fig.savefig(SAIDA / "fig21_sentimento_fusao.png")
    plt.close(fig)
    print("  fig21_sentimento_fusao.png")


def dbr(iso):
    return f"{iso[8:10]}/{iso[5:7]}/{iso[:4]}"


def vrg(x, c=3):
    """Numero no formato brasileiro, sem estragar o separador de milhar."""
    return f"{x:.{c}f}".replace(".", ",")


# ============================================================================
#  FIG 4 — slide 23: separacao dos dados
#  Pedido: "gerar uma ilustracao profissional, bem feita e de facil
#  interpretacao" e "deixar apenas os numeros; tirar o texto".
#
#  A figura mostra UM protocolo aplicado a DUAS bases, porque e isso que a
#  pesquisa tem. O slide anterior trazia so os numeros de uma delas, e um
#  arguidor que confrontasse a tabela de resultados com aquele slide acharia
#  uma incoerencia que, na verdade, so nao estava declarada.
#
#  A escala de cor e SEQUENCIAL (um matiz, claro -> escuro) porque treino,
#  validacao e teste sao fases ORDENADAS no tempo, e nao categorias soltas.
# ============================================================================
def fig_separacao_dados():
    L, A = 11.60, 5.15
    fig, ax = tela(L, A)

    RAMPA = ["#BDD7EE", "#6FA8DC", "#1F3864"]      # claro -> escuro
    TINTAS = [TINTA, TINTA, PAPEL]
    NOMES = ["TREINO", "VALIDACAO", "TESTE"]
    NOMES = ["TREINO", "VALIDAÇÃO", "TESTE"]

    def barra(y, h, total, rot, periodo, detalhe):
        # o mesmo corte do codigo: int(n*0.60) e int(n*0.75)
        a, b = int(total * 0.60), int(total * 0.75)
        ns = [a, b - a, total - b]
        fr = [0.60, 0.15, 0.25]
        ax.text(0.08, y - 0.16, rot, fontsize=11.5, color=TINTA,
                fontweight="bold", ha="left", va="baseline", zorder=4)
        ax.text(L - 0.08, y - 0.16, periodo, fontsize=10, color=CINZA,
                ha="right", va="baseline", zorder=4)
        x, larg = 0.08, L - 0.16
        for i in range(3):
            w = larg * fr[i]
            # respiro de 0,03 pol entre blocos: o olho precisa ver a divisao
            ax.add_patch(mp.Rectangle((x + 0.015, y), w - 0.03, h,
                                      facecolor=RAMPA[i], edgecolor="none", zorder=2))
            cx = x + w / 2
            ax.text(cx, y + h * 0.42, NOMES[i], fontsize=12, color=TINTAS[i],
                    fontweight="bold", ha="center", va="baseline", zorder=4)
            ax.text(cx, y + h * 0.80, f"{int(fr[i] * 100)}%  ·  {br(ns[i])} pregões",
                    fontsize=9.8, color=TINTAS[i], ha="center", va="baseline", zorder=4)
            x += w
        ax.text(0.08, y + h + 0.27, detalhe, fontsize=9.3, color=CINZA,
                ha="left", va="baseline", style="italic", zorder=4)

    per = PER["teste"]
    barra(0.64, 0.94, 2612,
          "Base da dissertação — PETR4 com o corpus de imprensa",
          "2016 a 2026  ·  2.612 pregões",
          "Divisão cronológica, sem embaralhar datas. O conjunto de teste é "
          "consultado UMA única vez, ao final.")

    barra(2.56, 0.94, 2314,
          "Base dos experimentos com a CVM — PETR4 e mais nove papéis",
          "01/06/2017 a 15/09/2026  ·  2.314 pregões",
          "Mesmo protocolo 60/15/25. O teste vai de "
          + dbr(per["inicio"]) + " a " + dbr(per["fim"]) + " — "
          + str(per["pregoes"]) + " pregões, "
          + str(per["anos"]).replace(".", ",") + " anos.")

    ax.add_patch(mp.FancyBboxPatch((0.08, 3.94), L - 0.16, 0.78,
                                   boxstyle="round,pad=0,rounding_size=0.06",
                                   facecolor="#FBF2F6", edgecolor=VINHO,
                                   linewidth=1.3, zorder=2))
    ax.text(0.30, 4.28, "Por que cronológico, e nunca aleatório:", fontsize=10.5,
            color=VINHO, fontweight="bold", ha="left", va="baseline", zorder=4)
    ax.text(0.30, 4.56, "embaralhar as datas treinaria o modelo com pregões "
                        "posteriores aos que ele deve prever. É vazamento de futuro, "
                        "e inflaria a acurácia sem significar nada.",
            fontsize=9.6, color=TINTA, ha="left", va="baseline", zorder=4)

    fonte(ax, L, A, "Fonte: elaborado pelo autor. Base da CVM: CVM/dados/periodo_teste.json "
                    "e comparativo_top10_acoes.json. Base da dissertação: Capítulo 3.")
    fig.savefig(SAIDA / "fig23_separacao_dados.png")
    plt.close(fig)
    print("  fig23_separacao_dados.png")


# ============================================================================
#  FIG 5 — slides 50 e 51 fundidos: a mensagem central
#  Pedido: "muito texto, poderiamos fundir o 50 com o 51, acho que pode ser
#  ilustrativo". Os dois diziam a mesma coisa em prosa. Aqui a estrutura do
#  argumento VIRA o desenho: confirmado de um lado, refutado do outro.
# ============================================================================
def fig_mensagem_central():
    L, A = 13.20, 6.00
    fig, ax = tela(L, A)

    ax.add_patch(mp.FancyBboxPatch((0.08, 0.10), L - 0.16, 0.76,
                                   boxstyle="round,pad=0,rounding_size=0.07",
                                   facecolor=VINHO, edgecolor=VINHO, zorder=2))
    ax.text(L / 2, 0.58, "A notícia informa o TAMANHO do movimento — não a sua DIREÇÃO",
            fontsize=15, color=PAPEL, fontweight="bold", ha="center",
            va="baseline", zorder=4)

    w = (L - 0.16 - 0.26) / 2
    ev = FUNIL["amostras_de_analise"]["estudo_de_evento_por_data"]
    ag = FOCO["blocos"]["estudo_de_evento"]["agregado"]
    vol = A1["fr_vs_cm"]["volatilidade (sacolejo)"]
    gir = A1["fr_vs_cm"]["volume negociado"]

    cartao(ax, 0.08, 1.04, w, 2.40, "O QUE FOI CONFIRMADO", [
        "Magnitude: o Fato Relevante sacode " + vrg(EV["fr_vs_cm"]["fr"])
        + "× um dia comum — " + br(ev["total"]) + " eventos, p = 1,2 × 10⁻⁵³.",
        "Volatilidade +" + vrg(vol["exc_fr_pct"], 2) + "% e volume +"
        + vrg(gir["exc_fr_pct"], 2) + "% nos dias de Fato Relevante.",
        "O efeito vive na CAUDA: a mediana é " + vrg(ag["mediana"]) + "× e o "
        "percentil 99 é " + vrg(ag["p99"], 2) + "×.",
        "O sentimento antecede a volatilidade (Granger, p < 0,001) e pesa mais "
        "nos piores dias (quantílica τ = 0,05: +261 bps, p = 0,034).",
    ], VERDE, sz_tit=12.5, sz_txt=9.6)

    cartao(ax, 0.08 + w + 0.26, 1.04, w, 2.40, "O QUE FOI REFUTADO", [
        "Direção diária: testada em 132 configurações — NENHUMA sobrevive à "
        "correção de Bonferroni (limiar 0,000379).",
        "O FinBERT melhora em 5 de 10 papéis — exatamente o que uma moeda "
        "produz. Efeito médio entre −0,70 e +0,07 ponto.",
        "Quatro tentativas de concentrar o sinal nos dias que importam: todas "
        "negativas — o filtro troca sinal por tamanho de amostra.",
        "Na PETR4, o melhor arranjo faz 52,33% contra 53,20% do palpite fixo.",
    ], VERM, sz_tit=12.5, sz_txt=9.6)

    # ── o que fica: as cinco contribuicoes, em fichas curtas ───────────────
    ax.text(0.08, 3.84, "O QUE FICA", fontsize=11, color=CINZA,
            fontweight="bold", ha="left", va="baseline", zorder=4)
    fichas = [
        ("1", "Pipeline reprodutível em português, de ponta a ponta", AZUL),
        ("2", "Método para obter a hora oficial da CVM", VERDE),
        ("3", "O efeito de cauda, medido em 54 companhias", AREIA),
        ("4", "Nulo robusto, com correção para múltiplas comparações", VINHO),
        ("5", "Reancorar todo dia vale mais que trocar de modelo", AZUL_MED),
    ]
    gf = 0.16
    wf = (L - 0.16 - gf * 4) / 5
    for i, (n, txt, cor) in enumerate(fichas):
        x = 0.08 + i * (wf + gf)
        ax.add_patch(mp.FancyBboxPatch((x, 3.98), wf, 0.98,
                                       boxstyle="round,pad=0,rounding_size=0.05",
                                       facecolor="#FAFAFA", edgecolor=cor,
                                       linewidth=1.2, zorder=2))
        ax.text(x + 0.14, 4.30, n, fontsize=15, color=cor, fontweight="bold",
                ha="left", va="baseline", zorder=4)
        yy = 4.24
        for ln in quebra(fig, txt, 8.4, wf - 0.52):
            ax.text(x + 0.42, yy, ln, fontsize=8.4, color=TINTA, ha="left",
                    va="baseline", zorder=4)
            yy += 8.4 / 72 * 1.42

    ax.add_patch(mp.FancyBboxPatch((0.08, 5.14), L - 0.16, 0.86,
                                   boxstyle="round,pad=0,rounding_size=0.07",
                                   facecolor="#F2F2F2", edgecolor=CINZA_CL,
                                   linewidth=1.2, zorder=2))
    ax.text(L / 2, 5.48, "Para a PETR4 e para os dez maiores papéis do Ibovespa, o texto é "
                         "um RADAR DE RISCO — não uma bússola de direção.",
            fontsize=11.8, color=VINHO, fontweight="bold", ha="center",
            va="baseline", zorder=4)
    ax.text(L / 2, 5.80, "A primeira metade sustenta a tese; a segunda delimita o seu "
                         "alcance. O caminho adiante é base maior e granularidade "
                         "intradiária — não modelo mais elaborado.",
            fontsize=9.6, color=TINTA, ha="center", va="baseline", zorder=4)

    fonte(ax, L, A, "Fonte: elaborado pelo autor, a partir dos resultados em CVM/dados/.")
    fig.savefig(SAIDA / "fig50_mensagem_central.png")
    plt.close(fig)
    print("  fig50_mensagem_central.png")


def main():
    print("figuras da mentoria de novembro/2026:")
    fig_contribuicoes()
    fig_arquitetura()
    fig_sentimento_fusao()
    fig_separacao_dados()
    fig_mensagem_central()
    print(f"gravadas em {SAIDA}")


if __name__ == "__main__":
    main()
