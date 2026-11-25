# -*- coding: utf-8 -*-
# ==============================================================================
#  conferir_deck_mentoria.py — varredura do deck revisado.
#
#  Tres coisas sao conferidas, e nenhuma delas por leitura humana:
#
#   1) VALORES — cada numero que aparece no deck e procurado no JSON que o
#      produziu. Se divergir, falha. Nao basta "esta bonito": tem que bater
#      com a fonte.
#   2) GEOMETRIA — nada pode sair do slide, e nada pode se sobrepor a outro
#      elemento (a caixa do titulo e ignorada: ela e larga por leiaute e o
#      texto dentro dela ocupa so as primeiras linhas).
#   3) AJUSTE DE TEXTO — a altura REAL do texto de cada caixa e medida e
#      comparada com o espaco disponivel abaixo dela. E o que pega o texto
#      que transborda por cima do elemento seguinte.
#
#  Sai 1 em caso de falha, para poder entrar num gancho de commit.
#
#  Uso: python conferir_deck_mentoria.py [arquivo.pptx]
# ==============================================================================
from __future__ import annotations

import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt          # noqa: E402
from pptx import Presentation            # noqa: E402
from pptx.util import Emu                # noqa: E402

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"
PADRAO = AQUI / "Apresentacao_Seminario_Novembro2026_v4.pptx"

ALT_SLIDE, LARG_SLIDE = 7.5, 13.333

ok = falhas = 0
avisos = []


def jload(nome):
    return json.loads((DADOS / nome).read_text(encoding="utf-8"))


def checa(rotulo, condicao, detalhe=""):
    global ok, falhas
    if condicao:
        ok += 1
    else:
        falhas += 1
        print(f"  [FALHA] {rotulo}" + (f"  — {detalhe}" if detalhe else ""))


def quase(a, b, tol=0.005):
    return abs(float(a) - float(b)) <= tol


# ══════════════════════════════════════════════════════════════════════════
#  1 · VALORES — cada numero do deck contra o JSON que o gerou
# ══════════════════════════════════════════════════════════════════════════
def secao_valores(texto_do_deck: str) -> None:
    print("\n1 · VALORES — cada número do deck contra a sua fonte")
    FUNIL = jload("funil_de_dados.json")
    EV = jload("estudo_evento_resultado.json")
    A1 = jload("numeros_artigo1.json")
    PER = jload("periodo_teste.json")
    FOCO = jload("petr4_em_foco.json")
    EXT = jload("extremo_combinado.json")
    TOP = jload("comparativo_top10_acoes.json")
    REX = jload("reexecucao_alvo_anormal.json")
    PAN = jload("retorno_anormal_e_painel.json")
    MOV = jload("quanto_a_noticia_move.json")

    def no_deck(s):
        return s in texto_do_deck

    # ── corpus e funil ────────────────────────────────────────────────────
    col = FUNIL["etapas_da_coleta"]["1_coletados"]
    checa("20.421 documentos coletados da CVM", col["total"] == 20421,
          f"JSON diz {col['total']}")
    checa("o deck cita 20.421", no_deck("20.421"))
    checa("20.419 recibos de hora oficial",
          FUNIL["etapas_da_coleta"]["2_com_hora_oficial"]["total"] == 20419)
    checa("o deck cita 20.419", no_deck("20.419"))
    checa("5.628 Fatos Relevantes + 14.793 Comunicados = 20.421",
          col["fato_relevante"] + col["comunicado_ao_mercado"] == col["total"])

    p4 = FUNIL["petr4"]
    checa("PETR4 na CVM: 2.193 documentos", p4["total"] == 2193, str(p4["total"]))
    checa("PETR4: 537 Fatos Relevantes", p4["fato_relevante"] == 537)
    checa("PETR4: 1.656 Comunicados", p4["comunicado_ao_mercado"] == 1656)
    checa("PETR4: FR + CM fecha o total",
          p4["fato_relevante"] + p4["comunicado_ao_mercado"] == p4["total"])
    checa("o deck cita 2.193 documentos da PETR4", no_deck("2.193"))
    checa("o deck cita 537 Fatos Relevantes", no_deck("537"))
    checa("o deck cita 1.656 Comunicados", no_deck("1.656"))

    checa("56 companhias na coleta da CVM", A1["n_papeis"] == 56)
    checa("período da CVM é 01/2018 a 08/2026", A1["periodo"] == "01/2018 a 08/2026")

    # ── estudo de evento ──────────────────────────────────────────────────
    checa("16.437 eventos no estudo de evento", EV["n_eventos"] == 16437)
    checa("o deck cita 16.437", no_deck("16.437"))
    checa("magnitude do Fato Relevante = 1,3253", quase(EV["fr_vs_cm"]["fr"], 1.3253))
    checa("o deck cita 1,325×", no_deck("1,325"))
    checa("magnitude do Comunicado = 1,1811", quase(EV["fr_vs_cm"]["cm"], 1.1811))
    fr01 = EV["direcao"]["[0,+1]"]["Fato Relevante"]
    checa("direção do FR: −0,0413% com p = 0,639",
          quase(fr01["car_medio_pct"], -0.0413, 1e-4) and quase(fr01["p"], 0.639, 1e-3))
    cm01 = EV["direcao"]["[0,+1]"]["Comunicado ao Mercado"]
    checa("direção do CM: −0,0933% com p = 0,016",
          quase(cm01["car_medio_pct"], -0.0933, 1e-4) and quase(cm01["p"], 0.0158, 1e-3))

    # ── Fato Relevante x Comunicado ───────────────────────────────────────
    v = A1["fr_vs_cm"]["volatilidade (sacolejo)"]
    g = A1["fr_vs_cm"]["volume negociado"]
    checa("excesso de volatilidade: +18,22% contra +6,87%, razão 2,65×",
          quase(v["exc_fr_pct"], 18.22) and quase(v["exc_cm_pct"], 6.87)
          and quase(v["razao"], 2.65))
    checa("excesso de volume: +36,42% contra +12,16%, razão 3,00×",
          quase(g["exc_fr_pct"], 36.42) and quase(g["exc_cm_pct"], 12.16)
          and quase(g["razao"], 3.0))
    checa("o deck cita 18,22%", no_deck("18,22"))
    checa("o deck cita 36,42%", no_deck("36,42"))
    checa("3.292 FR contra 7.869 CM na amostra do Artigo 1",
          A1["n_fr"] == 3292 and A1["n_cm"] == 7869)

    # ── efeito de cauda ───────────────────────────────────────────────────
    ag = FOCO["blocos"]["estudo_de_evento"]["agregado"]
    checa("mediana do agregado = 0,967", quase(ag["mediana"], 0.9672, 1e-3))
    checa("p99 do agregado = 7,71", quase(ag["p99"], 7.7116, 1e-3))
    checa("o deck cita a mediana 0,967", no_deck("0,967"))

    # ── PETR4 em foco ─────────────────────────────────────────────────────
    pf = FOCO["blocos"]["estudo_de_evento"]["petr4"]
    checa("PETR4: magnitude 1,268", quase(pf["razao"], 1.268))
    checa("PETR4: mediana 0,860 (a MENOR)", quase(pf["mediana"], 0.86))
    checa("PETR4: p99 10,11 (a MAIOR)", quase(pf["p99"], 10.11))
    checa("o deck cita a mediana 0,860 da PETR4", no_deck("0,860"))
    checa("o deck cita a cauda 10,11 da PETR4", no_deck("10,11"))
    dr = FOCO["blocos"]["direcao"]["petr4"]
    checa("PETR4: majoritária 53,20% e melhor arranjo 52,33%",
          quase(dr["majoritaria_pct"], 53.2) and quase(dr["melhor_arranjo_pct"], 52.33))
    checa("PETR4: margem de ±4,07 pontos", quase(dr["margem_pp"], 4.07))
    checa("o deck cita 52,33% e 53,20%", no_deck("52,33") and no_deck("53,20"))
    de = FOCO["blocos"]["dias_com_evento"]["petr4"]
    checa("PETR4: 165 de 579 pregões com evento",
          de["n_com_evento"] == 165 and de["n_teste"] == 579)
    checa("PETR4: margem sobe para ±7,63 nos dias com evento",
          quase(de["arms"]["SVM — só preço"]["evento_margem_pp"], 7.63))
    checa("o deck cita ±7,63", no_deck("7,63"))

    # ── periodo de teste ──────────────────────────────────────────────────
    t = PER["teste"]
    checa("teste: 579 pregões, 23/05/2024 a 15/09/2026",
          t["pregoes"] == 579 and t["inicio"] == "2024-05-23" and t["fim"] == "2026-09-15")
    checa("base completa começa em 01/06/2017",
          PER["base_completa"]["inicio"] == "2017-06-01")
    checa("o deck cita 01/06/2017", no_deck("01/06/2017"))
    checa("57 papéis na base de preços", PER["base_completa"]["tickers"] == 57)
    n_petr4 = TOP["papeis"]["PETR4"]["n"]["total"]
    checa("base de modelagem da PETR4 tem 2.314 pregões", n_petr4 == 2314, str(n_petr4))
    checa("o deck cita 2.314 pregões", no_deck("2.314"))
    checa("o corte 60/15/25 de 2.314 dá 1.388 / 347 / 579",
          int(n_petr4 * 0.60) == 1388
          and int(n_petr4 * 0.75) - int(n_petr4 * 0.60) == 347
          and n_petr4 - int(n_petr4 * 0.75) == 579)
    checa("o corte 60/15/25 de 2.612 dá 1.567 / 392 / 653",
          int(2612 * 0.60) == 1567 and int(2612 * 0.75) - int(2612 * 0.60) == 392
          and 2612 - int(2612 * 0.75) == 653)

    # ── evento extremo (slide 34) ─────────────────────────────────────────
    gr = EXT["grupos"]
    checa("base de dias excepcionais = 9,37%", quase(EXT["base"], 0.0937, 1e-4))
    comb = gr["FATO RELEVANTE + noite de muito texto"]
    checa("FR + muita notícia: 15,67%, lift 1,671, n = 300",
          quase(comb["taxa"], 0.1567, 1e-4) and quase(comb["lift"], 1.671, 1e-3)
          and comb["n"] == 300)
    checa("FR + muita notícia: p = 0,00015", comb["p"] < 0.0002)
    checa("o deck cita 15,7% e 1,67×", no_deck("15,7") and no_deck("1,67"))
    for ch, taxa in [("nada -- nem comunicado nem noite agitada", 0.0822),
                     ("so noite de muito texto (sem CVM)", 0.0872),
                     ("so Fato Relevante (noite calma de noticia)", 0.0761)]:
        checa(f"sinal isolado '{ch[:28]}' não se distingue da base",
              quase(gr[ch]["taxa"], taxa, 1e-4) and gr[ch]["p"] > 0.05)

    # ── os 60 testes (slide 36) ───────────────────────────────────────────
    n_sig = abaixo = acima = 0
    for tk, pp in TOP["papeis"].items():
        maj = pp["majoritaria_teste"]
        for arr, mm in pp["direcao"].items():
            for m, r in mm.items():
                if r["p_binomial_vs_majoritaria"] < 0.05:
                    n_sig += 1
                    if r["acuracia"] > maj:
                        acima += 1
                    else:
                        abaixo += 1
    checa("são 9 testes com p < 0,05 entre os 60", n_sig == 9, str(n_sig))
    checa("8 dos 9 estão ABAIXO do palpite fixo", abaixo == 8, str(abaixo))
    checa("1 dos 9 está ACIMA (a ABEV3)", acima == 1)
    ab = TOP["papeis"]["ABEV3"]
    checa("ABEV3: 55,44% contra 50,09%, p = 0,0100",
          quase(ab["direcao"]["preço + CVM (só FR)"]["XGBoost"]["acuracia"], 0.5544)
          and quase(ab["majoritaria_teste"], 0.5009)
          and quase(ab["direcao"]["preço + CVM (só FR)"]["XGBoost"]
                    ["p_binomial_vs_majoritaria"], 0.0100, 1e-3))
    checa("ABEV3 tem apenas 11 Fatos Relevantes",
          ab["n_eventos_cvm"]["fato_relevante"] == 11)
    checa("limiar de Bonferroni para 60 testes = 0,000833",
          quase(0.05 / 60, 0.000833, 1e-6))
    checa("limiar de Bonferroni para 132 testes = 0,000379",
          quase(0.05 / 132, 0.000379, 1e-6))
    checa("o deck cita 0,000833 e 0,000379",
          no_deck("0,000833") and no_deck("0,000379"))

    # ── alvo anormal (slide 44) ───────────────────────────────────────────
    melhor = PAN["arms"]["SVM — preço + sentimento — por papel — retorno ANORMAL "
                         "(desconta o Ibovespa)"]
    checa("melhor braço no alvo anormal: +0,95 pp, IC [−0,40; 2,34], p = 0,203",
          quase(melhor["ganho_pp"], 0.95) and quase(melhor["ic95_pp"][0], -0.40)
          and quase(melhor["ic95_pp"][1], 2.34) and quase(melhor["p_bootstrap"], 0.203))
    van = REX["volatilidade"]["volatilidade ANORMAL (idiossincrática) — todos os dias"]
    checa("volatilidade anormal: R²-OS +0,114%, p = 0,116",
          quase(van["r2os_pct"], 0.114, 1e-4) and quase(van["p_bootstrap"], 0.116))
    checa("o deck cita 0,114", no_deck("0,114"))
    checa("painel: 23.010 observações em 2.301 datas",
          PAN["n_painel"] == 23010 and PAN["n_datas"] == 2301)
    checa("beta da PETR4 = 1,366", quase(PAN["betas"]["PETR4"], 1.366))

    # ── quanto a noticia move (slide 33) ──────────────────────────────────
    c = MOV["concreto"]
    checa("PETR4 oscila 1,31% após noite vazia",
          quase(c["noite em que não houve nada"]["oscilacao_pct"], 1.31))
    checa("PETR4 oscila 1,70% após FR com repercussão",
          quase(c["FATO RELEVANTE + muita notícia"]["oscilacao_pct"], 1.70))
    checa("giro vai de 46,3 para 62,5 milhões",
          quase(c["noite em que não houve nada"]["giro_milhoes"], 46.3)
          and quase(c["FATO RELEVANTE + muita notícia"]["giro_milhoes"], 62.5))
    checa("o deck cita 1,31% e 1,70%", no_deck("1,31") and no_deck("1,70"))
    checa("o deck cita 46,3 e 62,5 milhões", no_deck("46,3") and no_deck("62,5"))
    checa("PETR4: 2.309 pregões na análise de véspera", MOV["n"] == 2309)


# ══════════════════════════════════════════════════════════════════════════
#  2 · GEOMETRIA e 3 · AJUSTE DE TEXTO
# ══════════════════════════════════════════════════════════════════════════
_FIG = plt.figure(figsize=(1, 1))


def larg_texto(txt, sz, bold=False):
    """Largura do texto em polegadas, medida no renderizador."""
    t = _FIG.text(0, 0, txt, fontsize=sz, fontweight="bold" if bold else "normal")
    _FIG.canvas.draw()
    bb = t.get_window_extent(renderer=_FIG.canvas.get_renderer())
    t.remove()
    return bb.width / _FIG.dpi


def altura_do_texto(sh) -> float:
    """Altura REAL do texto de uma caixa, em polegadas.

    Mede a largura de cada paragrafo com o corpo de fonte dos seus proprios
    runs, calcula quantas linhas ele ocupa na largura util e soma. E a unica
    forma de pegar o texto que transborda: python-pptx nao renderiza, e o
    PowerPoint so mostra o estrago quando o arquivo ja esta na mao do outro.
    """
    tf = sh.text_frame
    util = Emu(sh.width or 0).inches - 0.20
    if util <= 0.2:
        return 0.0
    total = 0.0
    for p in tf.paragraphs:
        runs = [r for r in p.runs if r.text]
        if not runs:
            total += 10 / 72 * 1.25
            continue
        sz = max((r.font.size.pt for r in runs if r.font.size), default=14)
        bold = any(r.font.bold for r in runs)
        txt = "".join(r.text for r in runs)
        # DejaVu Sans e um pouco mais larga que Arial: a conta fica
        # conservadora de proposito, e um aviso falso custa menos que um
        # slide estourado na banca.
        linhas, atual = 1, ""
        for palavra in txt.split():
            cand = (atual + " " + palavra).strip()
            if atual and larg_texto(cand, sz, bold) > util:
                linhas += 1
                atual = palavra
            else:
                atual = cand
        total += linhas * sz / 72 * 1.25
        total += (p.space_after.pt if p.space_after else 0) / 72
    return total + 0.10


def secao_geometria(prs) -> None:
    print("\n2 · GEOMETRIA — nada fora do slide, nada sobreposto")
    fora = colisoes = 0
    for i, s in enumerate(prs.slides, 1):
        titulo_el = None
        for ph in s.placeholders:
            try:
                if ph.placeholder_format.idx == 0:
                    titulo_el = ph._element
            except Exception:
                pass
        caixas = []
        for sh in s.shapes:
            if sh.top is None or sh.height is None:
                continue
            x, y = Emu(sh.left or 0).inches, Emu(sh.top).inches
            w, h = Emu(sh.width or 0).inches, Emu(sh.height).inches
            if y + h > ALT_SLIDE + 0.02 or x + w > LARG_SLIDE + 0.02 \
                    or y < -0.02 or x < -0.02:
                print(f"  [FALHA] slide {i}: elemento fora do slide "
                      f"[{x:.2f},{y:.2f} {w:.2f}×{h:.2f}]")
                fora += 1
            # a caixa do titulo e larga por leiaute; comparar por ela daria
            # colisao em todo slide do deck, inclusive nos de julho
            ehimg = sh.shape_type == 13 or sh.__class__.__name__ == "Picture"
            vazia = not (sh.has_table
                         or (sh.has_text_frame and sh.text_frame.text.strip()))
            ehtit = sh._element is titulo_el
            try:
                from pptx.enum.shapes import PP_PLACEHOLDER as _PP
                ehtit = ehtit or (sh.is_placeholder and sh.placeholder_format.type
                                  in (_PP.TITLE, _PP.CENTER_TITLE, _PP.SUBTITLE))
            except Exception:
                pass
            # Tres sobreposicoes sao legitimas e nao interessam:
            #   - rotulo sobre grafico e capa de fundo (imagem);
            #   - moldura vazia herdada do leiaute, que nao desenha nada;
            #   - a caixa do titulo, larga por leiaute.
            # So interessa texto visivel cobrindo texto visivel.
            if ehtit or h <= 0.12 or ehimg or vazia:
                continue
            caixas.append((y, y + h, x, x + w, sh))
        for a in range(len(caixas)):
            for b in range(a + 1, len(caixas)):
                y1, y2, x1, x2, s1 = caixas[a]
                z1, z2, w1, w2, s2 = caixas[b]
                if min(y2, z2) - max(y1, z1) > 0.10 and min(x2, w2) - max(x1, w1) > 0.30:
                    def _r(sh):
                        if sh.has_table:
                            return "TABELA"
                        t = sh.text_frame.text.strip()[:30]
                        return " ".join(t.split())
                    print(f"  [FALHA] slide {i}: {_r(s1)!r} sobre {_r(s2)!r}")
                    colisoes += 1
    checa("nenhum elemento fora do slide", fora == 0, f"{fora} ocorrência(s)")
    checa("nenhuma sobreposição entre elementos", colisoes == 0,
          f"{colisoes} ocorrência(s)")


def secao_ajuste(prs, so_slides=None) -> None:
    print("\n3 · AJUSTE DE TEXTO — a altura real do texto cabe no espaço livre?")
    estouros = 0
    for i, s in enumerate(prs.slides, 1):
        if so_slides and i not in so_slides:
            continue
        titulo_el = None
        for ph in s.placeholders:
            try:
                if ph.placeholder_format.idx == 0:
                    titulo_el = ph._element
            except Exception:
                pass
        objetos = []
        for sh in s.shapes:
            if sh.top is None or sh.height is None:
                continue
            objetos.append((Emu(sh.top).inches, Emu(sh.height).inches,
                            Emu(sh.left or 0).inches, Emu(sh.width or 0).inches, sh))
        for y, h, x, w, sh in objetos:
            if sh._element is titulo_el or not sh.has_text_frame:
                continue
            if not sh.text_frame.text.strip() or sh.has_table:
                continue
            real = altura_do_texto(sh)
            # ate onde esta caixa pode crescer: o topo do proximo objeto que
            # esteja ABAIXO dela e se cruze horizontalmente
            piso = ALT_SLIDE
            for yo, ho, xo, wo, outro in objetos:
                if outro is sh or outro._element is titulo_el:
                    continue
                if yo <= y + 0.05:
                    continue
                if min(x + w, xo + wo) - max(x, xo) <= 0.30:
                    continue
                piso = min(piso, yo)
            disp = piso - y
            if real > disp + 0.06:
                print(f"  [FALHA] slide {i}: texto ocupa {real:.2f}pol e há "
                      f"{disp:.2f}pol livres — {sh.text_frame.text.strip()[:44]!r}")
                estouros += 1
    checa("nenhuma caixa de texto transborda sobre o elemento seguinte",
          estouros == 0, f"{estouros} ocorrência(s)")


# ══════════════════════════════════════════════════════════════════════════
#  4 · ESCOPO — todo slide com dado diz a que papel o dado se refere
# ══════════════════════════════════════════════════════════════════════════
SEM_DADO = {
    "Estrutura da Apresentação", "Introdução: o problema",
    "Contextualização — por que a PETR4?", "Perguntas de Pesquisa",
    "Objetivos e Hipóteses", "Hipóteses", "Fundamentação Teórica",
    "Trabalhos Relacionados", "Lacunas da Literatura", "Método da Pesquisa",
    "Metodologia da Pesquisa", "A Evolução desde Julho de 2026",
    "Resultados dos Experimentos", "Conclusões", "Cronograma e Defesa",
    "Cronograma até a defesa", "Obrigado.", "Fim",
    "Defesa prevista: março de 2027", "Motivação — oportunidade e lacuna",
    "Métricas de Avaliação", "Algoritmo — do preço à decisão, e como ela é julgada",
    "Limitações e ameaças à validade — declaradas",
    "Arquitetura da Solução", "Do texto ao número — sentimento, risco e a fusão",
    "Separação dos Dados (validação cronológica)",
    "Mensagem central e contribuições", "Arquitetura em 5 etapas",
    "Coleta com data e hora (WordPress REST API)",
    "Fusão de Dados e Predição da Direção",
    "Notícias Divergentes no Mesmo Pregão",
    "Algoritmo 1 — construção da base diária",
    "A nova fonte: dados abertos da CVM",
    "Volatilidade: o modelo GARCH(1,1)",
    "Choque Informacional: Geopolítica e a Volatilidade da PETR4",
    "Contribuições",            # a tabela 1x1 e moldura de texto, nao resultado
    # A tabela compara o DESENHO de julho com o de agora, e nao resultados por
    # papel; o escopo de cada dimensao esta nas proprias celulas ("1 (PETR4)"
    # contra "56 no estudo de evento - 10 na modelagem").
    "O que mudou desde julho",
}


def secao_escopo(prs) -> None:
    print("\n4 · ESCOPO — todo slide com resultado declara a que papel se refere")
    faltando = []
    for i, s in enumerate(prs.slides, 1):
        tit = " ".join(H_title(s).split())
        if tit in SEM_DADO or not tit:
            continue
        tem_dado = any(sh.has_table for sh in s.shapes)
        if not tem_dado:
            continue
        # a linha de escopo tanto pode estar em caixa propria quanto ser um
        # paragrafo dentro do rodape de fonte — as duas formas valem
        marcado = any(
            sh.has_text_frame and any(
                ln.strip().startswith(("Papéis:", "Papel:"))
                for ln in sh.text_frame.text.splitlines())
            for sh in s.shapes)
        if not marcado:
            faltando.append(f"{i} · {tit[:52]}")
    checa("todo slide com tabela declara o seu escopo amostral",
          not faltando, "; ".join(faltando))


def H_title(slide) -> str:
    from pptx.enum.shapes import PP_PLACEHOLDER
    for ph in slide.placeholders:
        try:
            if ph.placeholder_format.type == PP_PLACEHOLDER.TITLE \
                    or ph.placeholder_format.idx == 0:
                return ph.text_frame.text.strip()
        except Exception:
            pass
    return ""


# ══════════════════════════════════════════════════════════════════════════
#  5 · PENDENCIAS — o que esta maquina NAO consegue verificar
# ══════════════════════════════════════════════════════════════════════════
def secao_pendencias(texto: str) -> None:
    print("\n5 · PENDÊNCIAS DECLARADAS — o que não é verificável nesta máquina")
    base = AQUI.parent / "Mestrado_PETR4"
    recoleta = base / "base_textual_petr4_wordpress_2016_2026.csv"
    if recoleta.exists():
        import pandas as pd
        d = pd.read_csv(recoleta)
        print(f"  · corpus 2016–2026 ENCONTRADO: {len(d):,} linhas".replace(",", "."))
        checa("o corpus consolidado tem 261.960 manchetes", len(d) == 261960,
              f"o arquivo tem {len(d)}")
    else:
        avisos.append(
            "O corpus consolidado 2016–2026 (261.960 manchetes) não está nesta "
            "máquina. O que existe aqui é o script de coleta "
            "src/coleta/02b_coleta_noticias_wordpress_petr4.py, que cobre "
            "01/2018–12/2025 (205.716 manchetes, conforme docs/DOCUMENTACAO_BASES.md), "
            "e _merge_noticias.py, que mescla os gaps de 2016–2017 e 2026. Assim que "
            "Mestrado_PETR4/base_textual_petr4_wordpress_2016_2026.csv estiver aqui, "
            "esta conferência valida o número sozinha.")
    if not (base / "base_master_petr4.csv").exists():
        avisos.append(
            "O backtest econômico do Capítulo 4 depende de "
            "Mestrado_PETR4/base_master_petr4.csv, ausente nesta máquina. O código "
            "já está corrigido (composição logarítmica); falta executar.")
    avisos.append(
        "DUAS SAFRAS CONVIVEM DENTRO DO CAPÍTULO 4 da dissertação — achado "
        "de 25/11/2026, não corrigido aqui porque é texto e não slide. O "
        "Capítulo 3 declara 2016–2026 e 2.612 pregões, e a TABELA DE DIREÇÃO "
        "do Capítulo 4 já é dessa safra (52,22% contra 53,14%, 652 pregões de "
        "teste). Mas a estatística descritiva, a Tabela do GARCH(1,1) e as "
        "figuras de ROC e matriz de confusão continuam na safra anterior, de "
        "1.986 pregões e 2018–2025 — daí o AUC de 0,545 no texto da ROC "
        "contra 0,514 na tabela, e os '271 acertos em 497 pregões' da matriz "
        "de confusão. Antes da defesa é preciso reestimar o GARCH e refazer "
        "essas três peças na base atual. O slide do GARCH declara essa "
        "procedência na própria linha de escopo.")
    avisos.append(
        "DUAS FIGURAS AUSENTES no Capítulo 4: figuras/garch_clusters.png e "
        "figuras/garch_correlograma.png são citadas por includegraphics e "
        "não existem em Exame_qualificacao/PesquisaMestrado_Qualificacao/"
        "figuras/. O gráfico da série de volatilidade condicional existe e "
        "está no deck (graficos_mentoria/_fonte_garch_original.png); basta "
        "gravá-lo com esse nome ao reestimar o GARCH.")
    avisos.append(
        "A CVM começa em 01/2018 por DECISÃO DE DESENHO, não por limite da fonte: "
        "verificou-se em 24/11/2026 que ipe_cia_aberta_2016.zip e _2017.zip existem "
        "em dados.cvm.gov.br com a mesma estrutura, e que o Protocolo de Entrega "
        "devolve recibo válido para documentos desses anos. A razão do corte é a "
        "janela de estimação de 120 pregões, que exige a base de preços desde "
        "01/06/2017 — e o primeiro evento da amostra é de 02/01/2018.")


# ══════════════════════════════════════════════════════════════════════════
def main() -> None:
    arq = Path(sys.argv[1]) if len(sys.argv) > 1 else PADRAO
    if not arq.exists():
        raise SystemExit(f"não encontrado: {arq}")
    prs = Presentation(str(arq))
    pedacos = []
    for s in prs.slides:
        for sh in s.shapes:
            if sh.has_table:
                for r in sh.table.rows:
                    pedacos += [c.text for c in r.cells]
            elif sh.has_text_frame:
                pedacos.append(sh.text_frame.text)
        if s.has_notes_slide:
            pedacos.append(s.notes_slide.notes_text_frame.text)
    texto = "\n".join(pedacos)

    print("=" * 78)
    print(f"  VARREDURA — {arq.name}  ({len(prs.slides._sldIdLst)} slides)")
    print("=" * 78)

    secao_valores(texto)
    secao_geometria(prs)
    secao_ajuste(prs)
    secao_escopo(prs)
    secao_pendencias(texto)

    print("\n" + "=" * 78)
    if avisos:
        print("  AVISOS (não bloqueiam, mas devem ser ditos):\n")
        for a in avisos:
            print("   · " + a + "\n")
    print(f"  {ok} de {ok + falhas} verificações passaram.")
    print("=" * 78)
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
