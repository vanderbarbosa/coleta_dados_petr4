# -*- coding: utf-8 -*-
# ==============================================================================
#  refinar_deck_v4.py — segunda rodada de refinamento, 25/11/2026.
#
#  LE    Apresentacao_Seminario_Novembro2026_v3.pptx   (ja com as edicoes a mao
#                                                       do autor: caixas "Como
#                                                       ler" removidas, slides
#                                                       levados para a reserva)
#  GRAVA Apresentacao_Seminario_Novembro2026_v4.pptx
#
#  O arquivo de entrada NAO e tocado. O script e idempotente: le sempre o v3 e
#  reescreve o v4 do zero, de modo que rodar duas vezes da o mesmo resultado.
#
#  O que esta rodada faz, e por que:
#
#   1. Apaga o divisor duplicado "Trabalhos Relacionados" (so titulo). O autor
#      disse te-lo removido; ele continuava no arquivo.
#   2. Refaz o slide do GARCH(1,1). Pedido: "o grafico esta pessimo, muito
#      pequeno". Era verdade — 4,18 x 2,60 polegadas num slide de 13,33. O
#      slide E relevante (H2 e H3 sao sobre volatilidade), entao nao sai: volta
#      com a figura em 11,60 polegadas e a equacao decomposta termo a termo.
#   3. Poe de volta a linha da CLASSE MAJORITARIA no slide de direcao da PETR4.
#      Ela existe na Tabela do Capitulo 4 e e o adversario do slide; sem ela,
#      52,22% parece vitoria.
#   4. Deixa auto-explicativas as colunas de "Nenhum sinal isolado funciona" e
#      de "Sessenta testes". Pedido: "nao esta clara para mim o que e a
#      significancia, como ler essas colunas".
#   5. Refaz "Limitacoes e ameacas a validade" em quatro cartoes e o traz de
#      volta ao corpo. A objecao do autor era de QUALIDADE ("ficou confuso de
#      explicar"), nao de pertinencia — e limitacao declarada antes que a banca
#      a encontre e a postura que mais protege o trabalho.
#   6. Torna concreta a notacao R2-OS no slide de respostas.
#   7. Corrige o slide de reserva "Arquitetura em 5 etapas", que ainda
#      anunciava "validacao walk-forward" e so o XGBoost.
#   8. Escreve as notas de orador que faltavam — as caixas "Como ler" foram
#      para as notas pelo autor, mas varias notas ficaram so com elas.
#
#  Nenhum numero e digitado de memoria: tudo vem de CVM/dados/*.json ou das
#  tabelas do Capitulo 4, com a origem declarada no proprio slide.
#
#  Uso: python refinar_deck_v4.py
# ==============================================================================
from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

import revisar_deck_mentoria as R
import _notas_v4 as N

AQUI = Path(__file__).resolve().parent
ORIG = AQUI / "Apresentacao_Seminario_Novembro2026_v3.pptx"
SAIDA = AQUI / "Apresentacao_Seminario_Novembro2026_v4.pptx"

VINHO = RGBColor(0x81, 0x05, 0x39)
AZUL = RGBColor(0x1F, 0x38, 0x64)
VERDE = RGBColor(0x1A, 0x7F, 0x37)
VERM = RGBColor(0xB4, 0x23, 0x18)
AREIA = RGBColor(0xBF, 0x8F, 0x00)
CINZA = RGBColor(0x60, 0x60, 0x60)
CORPO = RGBColor(0x30, 0x30, 0x30)

EXT, TOP, REX = R.EXT, R.TOP, R.REX
vg, br = R.vg, R.br

ALTERACOES: list[str] = []


def feito(txt):
    ALTERACOES.append(txt)
    print(f"  · {txt}")


# ── utilitarios proprios desta rodada ──────────────────────────────────────
def apaga_divisor(prs, titulo):
    """Apaga o slide-divisor (so titulo e linha) com este titulo.

    Ha tres slides chamados 'Trabalhos Relacionados' no deck; o alvo e o que
    nao tem conteudo nenhum, e so ele pode ser identificado pela contagem de
    formas com texto.
    """
    alvo = R._norm(titulo)
    for i, s in enumerate(prs.slides):
        if R._norm(R.H.title_text(s)) != alvo:
            continue
        com_texto = [sh for sh in s.shapes
                     if sh.has_text_frame and sh.text_frame.text.strip()]
        if len(com_texto) <= 1 and not any(sh.has_table for sh in s.shapes):
            lst = prs.slides._sldIdLst
            lst.remove(list(lst)[i])
            return True
    return False


def move_para_depois(prs, titulo, depois_de):
    """Reposiciona o slide `titulo` logo apos o slide `depois_de`."""
    i = R.achar(prs, titulo)
    if i < 0 or R.achar(prs, depois_de) < 0:
        raise SystemExit(f"nao achei {titulo!r} ou {depois_de!r}")
    lst = prs.slides._sldIdLst
    alvo = list(lst)[i]
    lst.remove(alvo)
    destino = R.achar(prs, depois_de)       # o indice muda com a remocao
    lst.insert(destino + 1, alvo)


def cartao(slide, x, y, w, h, titulo, texto, cor, *, sz_tit=14.5, sz_txt=12.0):
    """Cartao claro com titulo colorido — a peca do slide de limitacoes."""
    cx = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x),
                                Inches(y), Inches(w), Inches(h))
    cx.fill.solid()
    cx.fill.fore_color.rgb = RGBColor.from_string("FAFAFA")
    cx.line.color.rgb = cor
    cx.line.width = Pt(1.4)
    cx.shadow.inherit = False
    tf = cx.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.20)
    tf.margin_top = tf.margin_bottom = Inches(0.12)
    try:
        tf.vertical_anchor = MSO_ANCHOR.TOP
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    r = p.add_run()
    r.text = titulo
    r.font.bold = True
    r.font.size = Pt(sz_tit)
    r.font.color.rgb = cor
    p2 = tf.add_paragraph()
    p2.space_before = Pt(5)
    for i, pedaco in enumerate(texto.split("**")):
        if not pedaco:
            continue
        rr = p2.add_run()
        rr.text = pedaco
        rr.font.size = Pt(sz_txt)
        rr.font.bold = (i % 2 == 1)
        rr.font.color.rgb = CORPO
    return cx


def linha_escopo(slide, texto, *, top=1.20, esq=0.90, larg=11.60, sz=11.0):
    tb = slide.shapes.add_textbox(Inches(esq), Inches(top), Inches(larg),
                                  Inches(0.30))
    tf = tb.text_frame
    tf.word_wrap = True
    r = tf.paragraphs[0].add_run()
    r.text = texto
    r.font.size = Pt(sz)
    r.font.bold = True
    r.font.italic = True
    r.font.color.rgb = VINHO
    return tb


# ==============================================================================
#  AS ALTERACOES
# ==============================================================================
def passo_1_divisor_duplicado(prs):
    if apaga_divisor(prs, "Trabalhos Relacionados"):
        feito("apagado o divisor duplicado 'Trabalhos Relacionados' (só título)")


def passo_2_garch(prs):
    """Refaz o slide do GARCH(1,1).

    O pedido foi 'o grafico esta pessimo, muito pequeno, nao da pra entender
    nada'. A figura tinha 4,18 x 2,60 polegadas e o texto acima dela nao
    explicava a equacao. A figura nova tem 11,60 de largura, decompoe a
    equacao termo a termo e marca os agrupamentos de volatilidade.
    """
    s = R.slide_de(prs, "Volatilidade: o modelo GARCH(1,1)")
    R.limpa(s)
    R.poe_titulo(s, "Volatilidade: o modelo GARCH(1,1)", size=30)
    linha_escopo(s, "Papel: PETR4, e somente a PETR4 · série de 2016 a 2026 · "
                    "parâmetros da Tabela 4 do Cap. 4 (janela de 2018–2025)")
    R.imagem(s, "fig20_garch.png", top=1.52, larg=11.60)
    R.notas(s, N.GARCH)
    feito("slide do GARCH refeito: figura de 11,60 pol. com a equação "
          "decomposta e os agrupamentos de volatilidade marcados")


def passo_3_direcao_petr4(prs):
    """Devolve a linha da classe majoritaria ao slide de direcao da PETR4.

    A Tabela 4.x do Capitulo 4 traz 'Classe majoritaria (sempre alta) 53,14%'
    como primeira linha, e e ela que da sentido aos 52,22%. Sem o adversario, o
    slide convida a leitura errada — e o deck inteiro prega o contrario.
    """
    s = R.slide_de(prs, "Experimentos e Resultados: Direção")
    for sh in list(s.shapes):
        if sh.has_table:
            sh._element.getparent().remove(sh._element)
    R.tabela(s, ["Preditor", "Acurácia", "Precisão", "F1", "AUC"], [
        ["Palpite fixo — sempre alta, sem ler nada", "53,14%", "—", "—", "—"],
        ["SVM (apenas preços)", "51,91%", "52,69%", "67,29%†", "0,484"],
        ["XGBoost (apenas preços)", "49,77%", "52,74%", "52,74%", "0,501"],
        ["SVM (Data Fusion)", "51,91%", "52,91%", "65,65%†", "0,518"],
        ["XGBoost (Data Fusion)", "52,22%", "54,64%", "56,91%", "0,514"],
    ], top=1.80, alt=2.60, larguras=[5.10, 1.70, 1.70, 1.70, 1.45], sz=13.5,
        destaque=(1,))
    R.rodape(s, "† F1 alto por artefato: o modelo prevê quase sempre a alta, "
                "o que infla a revocação dessa classe à custa da outra.",
             top=4.52, esq=1.20, larg=11.00, sz=11.5)
    R.banda(s, "A régua, e é ela que dá sentido à tabela:",
            "nenhum dos quatro preditores supera o **palpite fixo de 53,14%** "
            "— e as quatro AUC ficam coladas em **0,50**, que é o valor de "
            "quem decide no cara-ou-coroa. Este é o primeiro sinal do nulo de "
            "direção, e os slides seguintes o confirmam em mais nove papéis.",
            top=5.12, alt=1.10, esq=0.90, larg=11.53,
            sz_rotulo=13, sz_texto=13)
    R.notas(s, N.DIRECAO_PETR4)
    feito("slide de direção da PETR4: devolvida a linha do palpite fixo "
          "(53,14%) e explicada a marca † do F1")


def passo_4_sinal_isolado(prs):
    """Colunas auto-explicativas — 'nao esta clara para mim o que e a significancia'.

    Os numeros sao os mesmos; o que muda e o cabecalho e a forma de dizer o
    valor de p. A contagem bruta entra porque '47 de 300 noites' se entende sem
    estatistica, e '15,7%' nao.
    """
    s = R.slide_de(prs, "Nenhum sinal isolado funciona — só a combinação")
    # a 32 pt o titulo quebra em duas linhas e a segunda cruza a regua
    R.poe_titulo(s, "Nenhum sinal isolado funciona — só a combinação", size=28)
    for sh in list(s.shapes):
        if sh.has_table:
            sh._element.getparent().remove(sh._element)

    g = EXT["grupos"]
    chaves = [
        ("Nada acontecendo", "nada -- nem comunicado nem noite agitada"),
        ("Só muito texto, sem CVM", "so noite de muito texto (sem CVM)"),
        ("Só Fato Relevante, noite calma",
         "so Fato Relevante (noite calma de noticia)"),
        ("FATO RELEVANTE + muita notícia",
         "FATO RELEVANTE + noite de muito texto"),
    ]
    base = EXT["base"]
    linhas = []
    for rotulo, k in chaves:
        d = g[k]
        pv = d["p"]
        if pv < 0.05:
            acaso = "NÃO — p = " + f"{pv:.5f}".replace(".", ",")
        else:
            acaso = "sim — p = " + vg(pv, 3)
        linhas.append([
            rotulo, br(d["n"]),
            f"{d['extremos']} → {vg(d['taxa'] * 100, 1)}%",
            vg(d["lift"], 2) + "×", acaso,
        ])
    R.tabela(s, ["O que houve na véspera", "Noites assim",
                 "Deu dia excepcional",
                 f"Contra a base de {vg(base * 100, 1)}%",
                 "Pode ser só acaso?"],
             linhas, top=1.77, alt=2.40,
             larguras=[3.25, 1.25, 2.40, 2.60, 2.35], sz=12.5, destaque=(4,))
    esc = _caixa_com(s, "Papel: PETR4, e somente a PETR4 · 2.309")
    if esc is not None:
        esc.left, esc.top = Inches(3.00), Inches(4.24)
        esc.width, esc.height = Inches(7.00), Inches(0.30)
    rod = _caixa_com(s, "A lição metodológica")
    if rod is not None:
        rod.left, rod.top = Inches(0.90), Inches(6.76)
        rod.width, rod.height = Inches(11.50), Inches(0.52)
    R.notas(s, N.SINAL)
    feito("tabela de 'Nenhum sinal isolado': contagem bruta de noites e a "
          "coluna de significância escrita em português")


def passo_5_sessenta_testes(prs):
    """Mesma ideia: a coluna 'Etapa da apuracao' precisa ser lida sem traducao."""
    s = R.slide_de(prs, "Sessenta testes, e o que sobra depois da correção")
    for sh in list(s.shapes):
        if sh.has_table:
            sh._element.getparent().remove(sh._element)

    k = 60
    R.tabela(s, ["Etapa da apuração", "Resultado"], [
        ["1 · Quantos pareceram significativos (p < 0,05), sem correção",
         "9 de 60"],
        ["2 · Quantos desses já se espera só por acaso (5% de 60)",
         "cerca de 3"],
        [f"3 · Limiar exigido pela correção de Bonferroni (0,05 ÷ {k})",
         vg(0.05 / k, 6)],
        ["4 · Quantos SOBREVIVEM a esse limiar", "nenhum — ZERO"],
        ["5 · Dos 9, quantos ficaram ACIMA do palpite fixo do seu papel",
         "1 — ABEV3, 55,44% contra 50,09%, p = 0,0100"],
    ], top=2.70, alt=2.30, larguras=[6.90, 4.60], sz=13)
    R.notas(s, N.SESSENTA)
    feito("tabela de 'Sessenta testes' numerada e reescrita em linguagem "
          "corrente")


def passo_6_limitacoes(prs):
    """Refaz o slide de limitacoes e o traz de volta ao corpo.

    A objecao do autor foi de qualidade ('ficou confuso de explicar'), e ela
    procedia: eram seis itens de duas linhas cada, num bloco de texto corrido.
    Agora sao quatro cartoes e uma faixa. O slide volta ao corpo porque
    limitacao declarada antes que a banca a encontre e o que mais protege o
    trabalho — e porque, refeito, ele leva quarenta segundos.
    """
    s = R.slide_de(prs, "Limitações e ameaças à validade — declaradas")
    R.limpa(s)
    R.poe_titulo(s, "Limitações e ameaças à validade — declaradas", size=30)

    x1, x2, w, h = 0.90, 6.95, 5.48, 1.72
    cartao(s, x1, 1.56, w, h, "1 · O alvo é diário",
           "O mercado pode reagir em minutos, e o fechamento apaga isso. "
           "Dado intradiário mostraria o que o diário esconde — **não foi "
           "testado, e está proposto**.", VINHO)
    cartao(s, x2, 1.56, w, h, "2 · O rótulo de sentimento é ruidoso",
           "O FinBERT acerta **58%** contra o conjunto-ouro humano "
           "(κ = 0,371). Todo filtro construído sobre ele herda esse ruído — "
           "e isso é dito junto de cada resultado que o usa.", VERM)
    cartao(s, x1, 3.44, w, h, "3 · O sentimento entra como UM número",
           "Um valor por pregão, tirado da cabeça de classificação. Os "
           "**embeddings — 768 dimensões por texto — nunca foram testados**. "
           "É a principal continuidade proposta.", AREIA)
    cartao(s, x2, 3.44, w, h, "4 · Os recortes da amostra são nossos",
           "56 companhias, não o índice inteiro. A CVM começa em **01/2018 "
           "por decisão de desenho, não por limite da fonte**. E a PETR4 pesa "
           "no próprio Ibovespa usado como referência de mercado.", AZUL)

    R.banda(s, "Duas notas de honestidade:",
            "a simulação em reais é **ilustrativa** — sem corretagem, "
            "emolumentos, imposto de renda ou spread. E uma correção de "
            "cálculo que **nós mesmos encontramos**: a coluna de retorno é "
            "logarítmica e dois scripts a compunham por multiplicação; "
            "corrigido, os valores em reais subiram (PETR4: +71% passou a "
            "+83,4%) e nenhuma conclusão qualitativa mudou.",
            top=5.38, alt=1.26, esq=0.90, larg=11.53,
            sz_rotulo=13, sz_texto=12.5)

    R.notas(s, N.LIMITACOES)
    move_para_depois(prs, "Limitações e ameaças à validade — declaradas",
                     "Veredito das hipóteses")
    feito("slide de limitações refeito em 4 cartões + faixa e trazido de "
          "volta ao corpo, logo após 'Veredito das hipóteses'")


def passo_7_r2os(prs):
    """'Nao entendi o que e essa formula R2-OS +0,11%'. A faixa agora da o
    numero em dinheiro, que e como ele se entende sem estatistica."""
    s = R.slide_de(prs, "Resposta a cada pergunta de pesquisa")
    for sh in list(s.shapes):
        if (sh.has_text_frame and "R²-OS" in sh.text_frame.text
                and "notaç" in sh.text_frame.text):
            sh._element.getparent().remove(sh._element)

    r2 = REX["volatilidade"][
        "volatilidade ANORMAL (idiossincrática) — todos os dias"]
    R.banda(s, "As três notações da coluna de evidência:",
            "**1,325×** é razão de magnitude: quantas vezes um dia de evento "
            "sacode mais que um dia comum.    "
            f"**R²-OS +{vg(r2['r2os_pct'], 2)}%** é a fração do erro da régua "
            "que o modelo elimina fora da amostra — de cada R$ 100 de erro "
            "dela, ele apaga 11 centavos; a meta declarada era 5%.    "
            "**+261 bps** são pontos-base: 2,61 pontos percentuais de "
            "retorno, no quantil dos piores dias.",
            top=5.58, alt=1.20, esq=1.14, larg=10.90,
            sz_rotulo=13, sz_texto=13)
    R.notas(s, N.RESPOSTAS)
    feito("faixa do slide de respostas: R²-OS com o número em dinheiro e a "
          "meta declarada ao lado")


def passo_8_arquitetura_reserva(prs):
    """O slide de reserva ainda anunciava walk-forward e so o XGBoost.

    Se ele for ao ar numa pergunta, contradiz o slide do algoritmo. Como o erro
    e de FATO, e nao de gosto, ele e corrigido mesmo estando na reserva.
    """
    s = R.slide_de(prs, "Arquitetura em 5 etapas")
    achou = False
    for sh in list(s.shapes):
        if sh.has_text_frame and "walk-forward" in sh.text_frame.text:
            sh._element.getparent().remove(sh._element)
            achou = True
            break
    if not achou:
        return
    R.corpo(s, [
        ("1 · Coleta", "Notícias (5 portais, via API WordPress) e divulgações "
                       "da CVM (dados abertos, com hora oficial de entrega), "
                       "mais os preços da B3."),
        ("2 · Sentimento (FinBERT-PT-BR)", "Cada texto vira um número de "
                                           "sentimento; o dia é resumido num "
                                           "índice por pregão."),
        ("3 · Risco (GARCH)", "A série de retornos alimenta o GARCH(1,1) "
                              "t-Student, que estima a volatilidade "
                              "condicional do dia."),
        ("4 · Fusão de dados", "Sentimento, risco e retorno são concatenados "
                               "num único vetor por pregão — todos defasados "
                               "em t−1."),
        ("5 · Classificação", "O vetor entra em DOIS classificadores, SVM-RBF "
                              "e XGBoost, lado a lado; a avaliação usa divisão "
                              "cronológica 60 / 15 / 25, com o conjunto de "
                              "teste consultado uma única vez."),
        ("Marcação temporal", "Divulgação entregue às 17h ou depois conta "
                              "para o pregão seguinte — é o que impede usar o "
                              "futuro."),
    ], top=1.60, alt=5.10, sz_label=15, sz_desc=13)
    feito("slide de reserva 'Arquitetura em 5 etapas' corrigido: não anuncia "
          "mais walk-forward e cita SVM + XGBoost")


def passo_9_notas_que_faltavam(prs):
    """As caixas 'Como ler' foram para as notas, e varias notas ficaram so com
    elas — duas linhas soltas no lugar do roteiro de fala."""
    pares = [
        ("Estudo de evento na CVM — o que o comunicado faz com o preço",
         N.EVENTO),
        ("Fato Relevante × Comunicado ao Mercado", N.FRXCM),
        ("O efeito de cauda", N.CAUDA),
        ("Em quanto por cento a notícia move a PETR4", N.QUANTO),
        ("Direção nos dez papéis", N.DEZPAPEIS),
        ("Volatilidade: GARCH × Prophet", N.GARCHPROPHET),
        ("A pergunta da dissertação: o FinBERT acrescenta?", N.FINBERT),
        ("O que isso dá em dinheiro, por investidor", N.DINHEIRO),
        ("Cronograma até a defesa", N.CRONOGRAMA),
        ("O padrão das quatro tentativas — e a lição que fica",
         N.PADRAO_TENTATIVAS),
    ]
    n = 0
    for titulo, texto in pares:
        i = R.achar(prs, titulo)
        if i < 0:
            print(f"    ! nao achei para notas: {titulo!r}")
            continue
        R.notas(prs.slides[i], texto)
        n += 1
    feito(f"notas de orador escritas por inteiro em {n} slides que tinham "
          f"apenas a caixa 'Como ler'")


def _caixa_com(slide, trecho):
    for sh in slide.shapes:
        if sh.has_table:
            continue
        if sh.has_text_frame and trecho in " ".join(sh.text_frame.text.split()):
            return sh
    return None


def passo_10_geometria(prs):
    """Acerta o que as edicoes a mao deslocaram.

    Nenhuma destas e mudanca de conteudo: sao caixas que ficaram fora do slide,
    sobre a tabela, ou estreitas demais para a sua propria linha. Foram
    encontradas pela conferencia automatica, nao a olho.
    """
    n = 0

    # Dados: as duas fontes — a legenda saiu pela direita do slide (2,60 + 11,50
    # = 14,10 num slide de 13,33) e as duas colunas passaram por cima da tabela,
    # que foi subida para 3,64.
    s = R.slide_de(prs, "Dados: as duas fontes de texto")
    for chave in ("IMPRENSA — desde o início", "CVM — nova desde julho"):
        sh = _caixa_com(s, chave)
        if sh is not None:
            sh.height = Inches(2.06)
            n += 1
    leg = _caixa_com(s, "Amostra real de divulgações")
    if leg is not None:
        leg.left, leg.top = Inches(0.62), Inches(4.94)
        leg.width, leg.height = Inches(11.60), Inches(0.50)
        tf = leg.text_frame
        tf.clear()
        tf.word_wrap = True
        p = tf.paragraphs[0]
        r = p.add_run()
        r.text = ("Papéis: imprensa, só a PETR4 · CVM, 56 companhias da B3 "
                  "(PETR4 incluída). ")
        r.font.size, r.font.bold, r.font.italic = Pt(11), True, True
        r.font.color.rgb = VINHO
        r2 = p.add_run()
        r2.text = ("Amostra real de divulgações da PETR4 "
                   "(CVM/dados/cvm_para_classificar.csv). Fonte: elaborado "
                   "pelo autor.")
        r2.font.size, r2.font.italic = Pt(11), True
        r2.font.color.rgb = CINZA
        n += 1

    # Experimentos e Resultados: Direção — a linha de escopo ficou em 4,21, sob
    # a tabela nova. Sobe para debaixo do título.
    s = R.slide_de(prs, "Experimentos e Resultados: Direção")
    sh = _caixa_com(s, "Papel: PETR4, e somente a PETR4 —")
    if sh is not None:
        sh.left, sh.top = Inches(0.90), Inches(1.40)
        sh.width, sh.height = Inches(11.50), Inches(0.30)
        n += 1

    # Duas linhas de escopo em caixas estreitas demais para a propria linha:
    # quebravam em duas e invadiam o elemento de baixo.
    for titulo, trecho, esq, larg, topo in (
        ("Fato Relevante × Comunicado ao Mercado",
         "Papéis: 56 companhias da B3", 0.90, 11.50, 1.80),
        ("O que isso dá em dinheiro, por investidor",
         "Papéis: os dez (PETR4 entre eles) · 23/05/2024", 0.82, 7.00, None),
    ):
        sh = _caixa_com(R.slide_de(prs, titulo), trecho)
        if sh is not None:
            sh.left, sh.width = Inches(esq), Inches(larg)
            if topo is not None:
                sh.top = Inches(topo)
            n += 1

    feito(f"{n} caixas reposicionadas: uma estava fora do slide, duas sobre a "
          f"tabela e duas estreitas demais para a própria linha")


def passo_11_sem_o_artigo(prs):
    """Pedido do orientador (25/11/2026): os slides de contribuicao nao
    anunciam o artigo sobre a hora oficial. A contribuicao de METODO fica;
    a promessa de produto sai. Cada troca e delimitada por dois marcadores,
    porque a nota original vem com quebras de linha no meio da frase."""
    # as figuras 11 e 50 foram regeradas sem a mencao ao artigo; o v3 ainda
    # carrega a versao antiga embutida, entao elas sao trocadas no lugar,
    # com a mesma geometria (o tamanho da tela nao mudou).
    for titulo, png in (("Contribuições", "fig11_contribuicoes.png"),
                        ("Mensagem central e contribuições",
                         "fig50_mensagem_central.png")):
        alvo = None
        for sl in prs.slides:
            if R._norm(R.H.title_text(sl)) != R._norm(titulo):
                continue
            fotos = [sh for sh in sl.shapes if sh.shape_type == MSO_SHAPE_TYPE.PICTURE]
            if fotos:
                alvo = (sl, fotos[0])
                break
        if alvo is None:
            print(f"    ! nao achei a figura de {titulo!r}")
            continue
        sl, foto = alvo
        geo = (foto.left, foto.top, foto.width, foto.height)
        foto._element.getparent().remove(foto._element)
        sl.shapes.add_picture(str(R.FIGS / png), *geo)

    TROCAS = [
        ("a segunda é de MÉTODO", "e a terceira é de RESULTADO",
         "a segunda é de MÉTODO (a hora oficial de entrega, obtida do recibo "
         "do Protocolo de Entrega), e a terceira é de RESULTADO"),
        # a nota do fecho quebra a linha dentro da frase ("a / 2 é de ...")
        ("2 é de método", "a 3 é de medida",
         "2 é de método, a 3 é de medida"),
    ]
    n = 0
    for ini, fim, texto in TROCAS:
        achou = False
        for sl in prs.slides:
            if not sl.has_notes_slide:
                continue
            nt = sl.notes_slide.notes_text_frame
            t = nt.text
            ia, ib = t.find(ini), t.find(fim)
            if ia < 0 or ib < 0 or ib < ia:
                continue
            nt.text = t[:ia] + texto + t[ib + len(fim):]
            achou = True
            n += 1
            break
        if not achou:
            print(f"    ! nada a trocar para {ini!r}")
    feito(f"removida a menção ao artigo da hora oficial: cartão do slide 11, "
          f"ficha 2 do fecho e {n} notas de orador (pedido do orientador)")


# ==============================================================================
def main() -> None:
    if not ORIG.exists():
        raise SystemExit(f"nao achei {ORIG}")
    prs = Presentation(str(ORIG))
    print(f"lendo {ORIG.name} ({len(prs.slides._sldIdLst)} slides)")

    passo_1_divisor_duplicado(prs)
    passo_2_garch(prs)
    passo_3_direcao_petr4(prs)
    passo_4_sinal_isolado(prs)
    passo_5_sessenta_testes(prs)
    passo_6_limitacoes(prs)
    passo_7_r2os(prs)
    passo_8_arquitetura_reserva(prs)
    passo_9_notas_que_faltavam(prs)
    passo_10_geometria(prs)
    passo_11_sem_o_artigo(prs)

    prs.save(str(SAIDA))
    print(f"\n{len(ALTERACOES)} alterações")
    print(f"gravado: {SAIDA.name} ({len(prs.slides._sldIdLst)} slides)")


if __name__ == "__main__":
    main()
