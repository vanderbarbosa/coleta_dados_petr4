# -*- coding: utf-8 -*-
# ==============================================================================
#  revisar_deck_mentoria.py — aplica, no deck que o mestrando editou a mao
#  apos a mentoria, as correcoes e melhorias pedidas slide a slide.
#
#  LE   Apresentacao_Seminario_Novembro2026_atualizado.pptx   (nao e alterado)
#  GRAVA Apresentacao_Seminario_Novembro2026_v3.pptx
#
#  O script le o original a cada execucao e grava um arquivo novo, de modo que
#  rodar duas vezes da o mesmo resultado. O arquivo do mestrando fica intacto.
#
#  Nenhum numero e inventado: todos vem dos JSON em CVM/dados/ ou de valores
#  que o script de conferencia (conferir_deck_mentoria.py) recalcula da fonte.
#
#  Uso: python revisar_deck_mentoria.py
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.util import Emu, Inches, Pt

import _ppt as H
from _escopo import curto_de

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"
FIGS = AQUI / "graficos_mentoria"
ORIG = AQUI / "Apresentacao_Seminario_Novembro2026_atualizado.pptx"
SAIDA = AQUI / "Apresentacao_Seminario_Novembro2026_v3.pptx"

VINHO = RGBColor(0x81, 0x05, 0x39)
CINZA = RGBColor(0x60, 0x60, 0x60)
CORPO = RGBColor(0x30, 0x30, 0x30)
VERDE = RGBColor(0x1A, 0x7F, 0x37)
VERM = RGBColor(0xB4, 0x23, 0x18)

LARG_SLIDE = 13.333


def jload(nome):
    return json.loads((DADOS / nome).read_text(encoding="utf-8"))


FUNIL = jload("funil_de_dados.json")
EV = jload("estudo_evento_resultado.json")
A1 = jload("numeros_artigo1.json")
PER = jload("periodo_teste.json")
FOCO = jload("petr4_em_foco.json")
EXT = jload("extremo_combinado.json")
TOP = jload("comparativo_top10_acoes.json")
REX = jload("reexecucao_alvo_anormal.json")
PAN = jload("retorno_anormal_e_painel.json")


def br(n):
    return f"{n:,}".replace(",", ".")


def vg(x, c=2):
    return f"{x:.{c}f}".replace(".", ",")


# ── localizacao e limpeza ──────────────────────────────────────────────────
def _norm(t: str) -> str:
    """Normaliza um titulo para comparacao.

    Titulos quebrados a mao no PowerPoint carregam uma quebra leve (VT,
    0x0B) no meio do texto, e a comparacao literal falha sem que nada
    apareca errado na tela. Normalizar todo o espaco em branco resolve.
    """
    return " ".join(str(t).split())


def achar(prs, titulo):
    """Indice do slide cujo titulo e `titulo`, ignorando quebras. -1 se nao houver."""
    alvo = _norm(titulo)
    for i, s in enumerate(prs.slides):
        if _norm(H.title_text(s)) == alvo:
            return i
    return -1


def slide_de(prs, titulo):
    i = achar(prs, titulo)
    if i < 0:
        raise SystemExit(f"slide nao encontrado: {titulo!r}")
    return prs.slides[i]


def limpa(slide, *, imagens=True):
    """Apaga o corpo e devolve o placeholder de titulo.

    A linha decorativa sob o titulo e preservada: ela e parte do leiaute do
    deck de julho e refaze-la a mao daria uma linha com outra espessura.
    """
    titulo = H.find_title(slide)
    tel = titulo._element
    for sh in list(slide.shapes):
        if sh._element is tel:
            continue
        ehimg = sh.shape_type == 13 or sh.__class__.__name__ == "Picture"
        if ehimg and not imagens:
            continue
        alt = Emu(sh.height or 0).inches
        if not ehimg and not sh.has_table and alt < 0.10:
            continue                       # conector / barra decorativa
        if sh.has_text_frame and not sh.text_frame.text.strip() and not ehimg:
            if not sh.has_table:
                sh._element.getparent().remove(sh._element)
                continue
        sh._element.getparent().remove(sh._element)
    return titulo


def poe_titulo(slide, novo, size=32):
    t = H.find_title(slide)
    H.set_title_text(t, novo)
    tf = t.text_frame
    try:
        tf.auto_size = MSO_AUTO_SIZE.NONE
    except Exception:
        pass
    tf.word_wrap = True
    for p in tf.paragraphs:
        for r in p.runs:
            r.font.name = "Arial Black"
            r.font.bold = True
            r.font.size = Pt(size)
            r.font.color.rgb = VINHO


# ── pecas de conteudo ──────────────────────────────────────────────────────
def corpo(slide, blocos, *, top=1.70, alt=4.90, esq=0.90, larg=11.50,
          sz_label=17, sz_desc=14.5, space=12):
    tb = slide.shapes.add_textbox(Inches(esq), Inches(top), Inches(larg), Inches(alt))
    tf = tb.text_frame
    H.fill_definitions(tf, blocos, sz_label=sz_label, sz_desc=sz_desc, space=space)
    try:
        tf.auto_size = MSO_AUTO_SIZE.NONE
    except Exception:
        pass
    tf.word_wrap = True
    for p in tf.paragraphs:
        for r in p.runs:
            if r.font.name is None:
                r.font.name = "Arial"
            if r.font.color and r.font.color.type is None:
                r.font.color.rgb = CORPO
    return tb


def mono(slide, linhas, *, top=1.45, alt=5.80, esq=0.70, larg=11.95, sz=13.5):
    """Bloco de pseudocodigo, com a primeira palavra de cada linha em negrito."""
    tb = slide.shapes.add_textbox(Inches(esq), Inches(top), Inches(larg), Inches(alt))
    tf = tb.text_frame
    tf.clear()
    tf.word_wrap = True
    for i, (txt, negrito, comentario) in enumerate(linhas):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(3)
        r = p.add_run()
        r.text = txt
        r.font.name = "Consolas"
        r.font.size = Pt(sz)
        r.font.bold = negrito
        r.font.color.rgb = VINHO if negrito else CORPO
        if comentario:
            c = p.add_run()
            c.text = "   ▷ " + comentario
            c.font.name = "Consolas"
            c.font.size = Pt(sz - 1.5)
            c.font.italic = True
            c.font.color.rgb = CINZA
    return tb


def tabela(slide, cabecalho, linhas, *, top, alt, larguras, sz=13,
           destaque=(), esq=None):
    larg = sum(larguras)
    x = (LARG_SLIDE - larg) / 2 if esq is None else esq
    gt = slide.shapes.add_table(len(linhas) + 1, len(cabecalho), Inches(x),
                                Inches(top), Inches(larg), Inches(alt)).table
    for j, wv in enumerate(larguras):
        gt.columns[j].width = Inches(wv)
    for j, h in enumerate(cabecalho):
        c = gt.cell(0, j)
        c.text = str(h)
        for p in c.text_frame.paragraphs:
            for r in p.runs:
                r.font.bold = True
                r.font.size = Pt(sz + 1)
    marca = set(destaque)
    for i, linha in enumerate(linhas, start=1):
        for j, v in enumerate(linha):
            c = gt.cell(i, j)
            c.text = str(v)
            for p in c.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(sz)
                    r.font.bold = (i in marca)
    return gt


def banda(slide, rotulo, texto, *, top=5.60, alt=0.95, esq=0.90, larg=11.50,
          sz_rotulo=14, sz_texto=15, borda=VINHO, fundo="FBF2F6"):
    """Faixa de fecho. Aceita **negrito** no texto."""
    cx = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(esq),
                                Inches(top), Inches(larg), Inches(alt))
    cx.fill.solid()
    cx.fill.fore_color.rgb = RGBColor.from_string(fundo)
    cx.line.color.rgb = borda
    cx.line.width = Pt(1.5)
    cx.shadow.inherit = False
    tf = cx.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.22)
    tf.margin_top = tf.margin_bottom = Inches(0.08)
    try:
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    except Exception:
        pass
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.LEFT
    if rotulo:
        r = p.add_run()
        r.text = rotulo + "  "
        r.font.bold = True
        r.font.size = Pt(sz_rotulo)
        r.font.color.rgb = borda
    for i, pedaco in enumerate(texto.split("**")):
        if not pedaco:
            continue
        r = p.add_run()
        r.text = pedaco
        r.font.size = Pt(sz_texto)
        r.font.bold = (i % 2 == 1)
        r.font.color.rgb = CORPO
    return cx


def rodape(slide, texto, *, top=6.80, esq=0.90, larg=11.50, sz=11):
    tb = slide.shapes.add_textbox(Inches(esq), Inches(top), Inches(larg), Inches(0.44))
    tf = tb.text_frame
    tf.word_wrap = True
    r = tf.paragraphs[0].add_run()
    r.text = texto
    r.font.size = Pt(sz)
    r.font.italic = True
    r.font.color.rgb = CINZA
    return tb


def escopo(slide, chave, *, top=1.26, esq=0.90, larg=11.50, sz=11.5):
    texto = curto_de(chave)
    if not texto:
        return None
    tb = slide.shapes.add_textbox(Inches(esq), Inches(top), Inches(larg), Inches(0.30))
    tf = tb.text_frame
    tf.word_wrap = True
    r = tf.paragraphs[0].add_run()
    r.text = texto
    r.font.size = Pt(sz)
    r.font.bold = True
    r.font.italic = True
    r.font.color.rgb = VINHO
    return tb


def imagem(slide, nome, *, top, larg, esq=None):
    """Insere a figura mantendo a proporcao e centralizada."""
    cam = FIGS / nome
    if not cam.exists():
        raise SystemExit(f"figura ausente: {cam} — rode _figuras_mentoria.py antes")
    from PIL import Image
    with Image.open(cam) as im:
        asp = im.size[1] / im.size[0]
    alt = larg * asp
    x = (LARG_SLIDE - larg) / 2 if esq is None else esq
    slide.shapes.add_picture(str(cam), Inches(x), Inches(top), Inches(larg),
                             Inches(alt))
    return alt


def notas(slide, texto):
    slide.notes_slide.notes_text_frame.text = texto.strip()


def apaga_slide(prs, titulo):
    i = achar(prs, titulo)
    if i < 0:
        return False
    lst = prs.slides._sldIdLst
    lst.remove(list(lst)[i])
    return True


# ==============================================================================
#  AS ALTERACOES, SLIDE A SLIDE
# ==============================================================================
def main() -> None:
    if not ORIG.exists():
        raise SystemExit(f"nao encontrado: {ORIG}")
    prs = Presentation(str(ORIG))
    antes = len(prs.slides._sldIdLst)
    feito = []

    # ── 11 · Contribuicoes ────────────────────────────────────────────────
    #  Pedido: "atualizar o corpus de noticias/comunicados; incluir SVM".
    #  A figura antiga nao citava a CVM e o unico classificador no desenho era
    #  o XGBoost. A nova traz as duas fontes e os dois classificadores.
    # Ha DOIS slides com o titulo "Contribuicoes": o de texto e o da figura.
    # achar() devolveria o primeiro; o que recebe a figura nova e o segundo.
    alvos = [k for k, sl in enumerate(prs.slides)
             if _norm(H.title_text(sl)) == "Contribuições"]
    if not alvos:
        raise SystemExit("slide 'Contribuições' nao encontrado")
    s = prs.slides[alvos[-1]]
    limpa(s)
    poe_titulo(s, "Contribuições")
    escopo(s, "Papéis: contribuições formuladas sobre a PETR4 e estendidas às 56 "
              "companhias da CVM e aos dez papéis da modelagem", top=1.30)
    imagem(s, "fig11_contribuicoes.png", top=1.62, larg=11.90)
    rodape(s, "Fonte: elaborado pelo autor. Corpus de imprensa da pesquisa e "
              "CVM/dados/*.json.", top=6.78)
    notas(s, """
A contribuição principal é o framework, e a sequência do desenho é a ordem em que
eu a defendo: duas fontes de texto entram, o FinBERT transforma texto em número, o
GARCH transforma preço em risco, a fusão junta tudo num vetor por pregão, e dois
classificadores decidem.

Mudou desde julho: antes havia uma fonte de texto (a imprensa) e um classificador
no desenho. Hoje são duas fontes — e a segunda tem a relevância definida por lei,
não por nós — e dois classificadores, SVM e XGBoost.

As três contribuições complementares são de naturezas diferentes, e vale dizer
isso: a primeira é de DADO (o corpus), a segunda é de MÉTODO (a hora oficial, que
virou o Artigo 1), e a terceira é de RESULTADO — e inclui o resultado nulo, que é
contribuição e não ausência dela.
""")
    feito.append("11 · Contribuições — figura nova (CVM + SVM)")

    # ── 18 · Metodologia da Pesquisa ──────────────────────────────────────
    #  Pedido: "atualizar o Metodo". O bloco dizia so "experimental: compara
    #  com e sem sentimento" — descricao de julho. Faltavam o estudo de
    #  evento, o alvo anormal e o controle de erro.
    s = slide_de(prs, "Metodologia da Pesquisa")
    limpa(s)
    poe_titulo(s, "Metodologia da Pesquisa")
    corpo(s, [
        ("Método", "Experimental, em duas frentes. (a) Comparação controlada entre "
                   "modelos COM e SEM a informação de sentimento. (b) Estudo de evento, "
                   "que mede a reação do preço a uma divulgação datada."),
        ("Finalidade", "Aplicada — constrói um artefato computacional que produz "
                       "previsões verificáveis e as submete a um adversário declarado."),
        ("Unidade de análise", "O pregão, por papel. O texto do dia vira um número; "
                               "sai uma previsão por pregão."),
        ("Pressuposto central", "Causalidade temporal — só a informação disponível "
                                "ANTES do pregão pode prevê-lo. Tudo defasado em t−1, e "
                                "o que sai após as 17h conta para o dia seguinte."),
        ("Alvo duplo", "Direção do fechamento (alta/baixa), medida no retorno bruto E "
                       "no retorno ANORMAL; e a volatilidade — o risco."),
        ("Controle de erro", "Nenhum resultado é comparado com o acaso: cada um "
                             "enfrenta a classe majoritária ou a régua ingênua, e o "
                             "conjunto é corrigido por Bonferroni."),
    ], top=1.52, alt=5.30, sz_label=16.5, sz_desc=14, space=11)
    notas(s, """
Esta é a página que define as regras do jogo, e eu a leio como regras.

Duas frentes, porque são duas perguntas. O experimento controlado pergunta se o
sentimento MELHORA uma previsão; o estudo de evento pergunta se a divulgação MOVE
o preço. São perguntas independentes, e a dissertação responde sim para a segunda
e não para a primeira.

O pressuposto central é o que mais protege o trabalho: tudo é defasado em t−1. Se
a banca perguntar por vazamento de dados, a resposta está aqui e no corte das 17h.

Alvo duplo e, dentro da direção, dois alvos: o retorno bruto e o retorno anormal.
O anormal desconta o movimento do Ibovespa — explico no slide da evolução.

Controle de erro é o item que mais nos distingue da literatura da área: 132 testes
acumulados e correção para múltiplas comparações.
""")
    feito.append("18 · Metodologia — método reescrito (evento, alvo anormal, erro)")

    # ── 19 · Dados: as duas fontes de texto ───────────────────────────────
    #  Pedido: "porque os comunicados sao de 01/2018 e nao de 2016 como as
    #  outras noticias; e possivel mostrar quantas noticias e quantos
    #  comunicados da CVM sao da PETR4?"  As duas respostas entram no slide.
    s = slide_de(prs, "Dados: as duas fontes de texto")
    limpa(s)
    poe_titulo(s, "Dados: as duas fontes de texto")
    # uma linha so: a versao longa quebrava em duas e invadia as colunas
    escopo(s, "Papéis: imprensa, só a PETR4 · CVM, 56 companhias da B3 (PETR4 "
              "incluída)", top=1.18)

    col = FUNIL["etapas_da_coleta"]["1_coletados"]
    p4 = FUNIL["petr4"]
    corpo(s, [
        ("IMPRENSA — desde o início", ""),
        ("O que é:", f"{br(261960)} manchetes datadas, de 5 portais (InfoMoney, Exame, "
                     "MoneyTimes, Petronotícias, Poder360), 2016–2026."),
        ("Todas são da PETR4:", "o corpus foi capturado pelos termos da taxonomia do "
                                "ativo — 152 termos em 7 categorias."),
        ("Relevância definida por:", "NÓS — a taxonomia é nossa."),
    ], top=1.50, alt=2.66, esq=0.60, larg=6.05, sz_label=13, sz_desc=12, space=5)

    corpo(s, [
        ("CVM — nova desde julho", ""),
        ("O que é:", f"{br(col['total'])} documentos de {A1['n_papeis']} companhias da "
                     f"B3, {A1['periodo']}, do portal de dados abertos do regulador."),
        ("Na PETR4:", f"{br(p4['total'])} documentos — {br(p4['fato_relevante'])} Fatos "
                      f"Relevantes e {br(p4['comunicado_ao_mercado'])} Comunicados ao Mercado."),
        ("Relevância definida por:", "LEI — Resolução CVM 44; hora pelo recibo oficial."),
    ], top=1.50, alt=2.66, esq=6.95, larg=5.85, sz_label=13, sz_desc=12, space=5)

    am = FUNIL["petr4"]["amostra"]

    def _dt(iso):
        return f"{iso[8:10]}/{iso[5:7]}/{iso[:4]}"

    def _corta(t, n=74):
        return t if len(t) <= n else t[:t.rfind(" ", 0, n)] + "…"

    tabela(s, ["Data de entrega", "Categoria", "Assunto"],
           [[_dt(a["data"]), a["categoria"], _corta(a["assunto"])] for a in am],
           top=4.22, alt=1.26, larguras=[1.9, 2.6, 7.7], sz=11.5, esq=0.60,
           destaque=[k for k, a in enumerate(am, 1) if a["categoria"] == "Fato Relevante"])

    banda(s, "Por que a CVM começa em 01/2018:",
          "o corte é de **desenho, não da fonte**. O estudo de evento exige 120 "
          "pregões de janela de estimação antes de cada divulgação, e a base de "
          "preços começa em **01/06/2017**: janeiro de 2018 é o primeiro mês em que "
          "nenhum evento é descartado por falta de janela.",
          top=5.64, alt=1.00, sz_rotulo=12.5, sz_texto=12.5)
    rodape(s, "Amostra real de divulgações da PETR4 (CVM/dados/cvm_para_classificar.csv). "
              "Fonte: elaborado pelo autor.", top=6.72)
    notas(s, """
Duas fontes, e o contraste entre elas é o argumento metodológico do trabalho.
Repare que as duas colunas terminam na mesma linha: "relevância definida por".
Na imprensa, quem decide o que é relevante somos NÓS, por uma taxonomia de 152
termos. Na CVM, quem decide é a LEI — a Resolução CVM 44 obriga a companhia a
divulgar todo fato capaz de influir na cotação. Essa é a crítica da banca de julho
que a nova fonte responde.

Quantas são da PETR4: na imprensa, TODAS, por construção — o corpus foi capturado
pelos termos da taxonomia do ativo. Na CVM, 2.193 documentos, dos quais 537 Fatos
Relevantes e 1.656 Comunicados ao Mercado.

POR QUE 01/2018 — e esta é a pergunta que eu mesmo levantei:

O conjunto aberto da CVM TEM os anos de 2016 e 2017, com a mesma estrutura, e os
recibos de hora oficial funcionam para eles. Logo, 2018 não é limite da fonte: é
uma decisão de desenho nossa, e eu a declaro como tal.

A razão é encadeada: o estudo de evento usa o modelo de mercado, que exige uma
janela de estimação de 120 pregões antes de cada divulgação. A base de preços dos
57 papéis foi coletada a partir de 01/06/2017 justamente para dar essa folga. O
primeiro evento da amostra é de 02/01/2018, e NENHUM evento é descartado por falta
de janela.

Estender para 2016 exigiria recuar a coleta de preços dos 57 papéis até meados de
2015 e colher mais alguns milhares de recibos. É viável, e fica registrado como
delimitação declarada — não como limitação da fonte.
""")
    feito.append("19 · Dados — por que 01/2018 e os números da PETR4 nas duas fontes")

    # ── 20 · Arquitetura da Solucao ───────────────────────────────────────
    s = slide_de(prs, "Arquitetura da Solução")
    limpa(s)
    poe_titulo(s, "Arquitetura da Solução")
    imagem(s, "fig20_arquitetura.png", top=1.42, larg=11.90)
    rodape(s, "Fonte: elaborado pelo autor, conforme os scripts da pesquisa "
              "(CVM/01–34 e src/).", top=6.92)
    notas(s, """
A arquitetura antiga descrevia a pesquisa de julho: um ativo, uma fonte de texto,
um classificador. Esta descreve o que o trabalho é hoje, e eu percorro as quatro
colunas da esquerda para a direita.

ENTRADAS: três, e a terceira é nova — os dados abertos da CVM, com hora oficial.

REPRESENTAÇÃO: cada entrada vira um número. Preço vira risco pelo GARCH. Texto
vira sentimento pelo FinBERT. E a divulgação da CVM vira, além do sentimento, um
rótulo LEGAL: é Fato Relevante ou é Comunicado ao Mercado.

FUSÃO E MODELOS: as três representações entram juntas num vetor por pregão. Daí
saem dois alvos — direção, com SVM e XGBoost; e volatilidade, com HAR e Prophet,
mais o modelo de mercado do estudo de evento.

AVALIAÇÃO: é a coluna que não existia. Todo resultado enfrenta um adversário
declarado, passa por um teste de inferência e é corrigido para múltiplas
comparações. É o que impede chamar de descoberta o que é ruído.

A linha de baixo é o compromisso que protege tudo: nada que entra no vetor é do
próprio pregão.
""")
    feito.append("20 · Arquitetura — figura nova (duas fontes, dois alvos, inferência)")

    # ── 21 · Analise de sentimento ────────────────────────────────────────
    s = slide_de(prs, "Análise de sentimento — do texto ao número")
    limpa(s)
    poe_titulo(s, "Do texto ao número — sentimento, risco e a fusão")
    imagem(s, "fig21_sentimento_fusao.png", top=1.48, larg=11.80)
    rodape(s, "Fonte: elaborado pelo autor. O exemplo da CVM é uma divulgação real da "
              "PETR4.", top=6.90)
    notas(s, """
Esta figura responde a três perguntas numa só imagem, e eu a leio em linhas.

A linha de cima é o sentimento da imprensa: uma manchete datada entra, o
FinBERT-PT-BR a classifica em positivo, neutro ou negativo com um grau de
confiança, e o dia inteiro é resumido num número — o ISM, média da polaridade
ponderada pela confiança.

A linha do meio é a novidade: a divulgação oficial da CVM passa pelo MESMO modelo
de sentimento, mas ganha também um rótulo que o modelo não dá — a lei diz se
aquilo é Fato Relevante ou Comunicado ao Mercado. Do dia sai um bloco com o
sentimento médio, máximo e mínimo, a confiança, a quantidade e a resposta a
"houve Fato Relevante?".

A linha de baixo é o risco: os log-retornos alimentam o GARCH(1,1) com t-Student,
que estima a volatilidade condicional do pregão.

E a coluna da direita é o Data Fusion propriamente dito: as três coisas, de
naturezas completamente diferentes, viram um único vetor por pregão. É isso que a
palavra fusão quer dizer aqui.

O rodapé é a salvaguarda: nada no vetor é do próprio pregão t.
""")
    feito.append("21 · Sentimento — ilustração nova (sentimento + volatilidade + fusão)")

    # ── 23 · Separacao dos Dados ──────────────────────────────────────────
    s = slide_de(prs, "Separação dos Dados (validação cronológica)")
    limpa(s)
    poe_titulo(s, "Separação dos Dados (validação cronológica)")
    imagem(s, "fig23_separacao_dados.png", top=1.50, larg=11.80)
    notas(s, """
Um protocolo, duas bases — e eu digo isso de frente, porque a banca pode cruzar
este slide com as tabelas de resultado.

A base de cima é a da dissertação: a PETR4 com o corpus de imprensa, 2.612
pregões, e é dela que vêm os resultados de direção do capítulo de experimentos.

A base de baixo é a dos experimentos com a CVM: a PETR4 e mais nove papéis, 2.314
pregões, começando em 01/06/2017 por causa da janela de estimação. É dela que vêm
os resultados dos dez papéis, e o teste são os 579 pregões de 23/05/2024 a
15/09/2026.

O protocolo é o MESMO nas duas: divisão cronológica 60 / 15 / 25, sem embaralhar
datas, com o conjunto de teste consultado uma única vez.

Por que cronológico: embaralhar as datas treinaria o modelo com pregões
posteriores aos que ele deve prever. Isso infla a acurácia e não significa nada.

Se perguntarem por walk-forward: ele existe na pesquisa, como verificação de
robustez (oito janelas, 52,40%), e não como protocolo principal. O protocolo
principal é esta divisão cronológica única.
""")
    feito.append("23 · Separação — ilustração nova, com as duas bases declaradas")

    # ── 24 · Algoritmo ────────────────────────────────────────────────────
    #  Pedido: "um algoritmo enxuto, de facil entendimento, mas que represente
    #  FIELMENTE o que fizemos, sem nada inventado".
    #
    #  O algoritmo anterior nao era fiel em tres pontos, e qualquer um deles
    #  seria uma pergunta dificil na banca:
    #    - anunciava walk-forward com W janelas; o protocolo principal e uma
    #      divisao cronologica UNICA (o walk-forward e a verificacao E8);
    #    - dizia selecionar hiperparametros e limiar na validacao; no estudo
    #      dos dez papeis os hiperparametros sao fixos e o limiar e 0,5;
    #    - citava so o XGBoost, e o SVM-RBF roda lado a lado.
    s = slide_de(prs, "Algoritmo  — treino e avaliação walk-forward")
    limpa(s)
    poe_titulo(s, "Algoritmo — do preço à decisão, e como ela é julgada", size=30)
    mono(s, [
        ("Entrada:  preços diários do papel; divulgações da CVM com hora oficial", True, ""),
        ("Saída:    métricas no teste e o veredito contra o palpite fixo", True, ""),
        ("", False, ""),
        (" 1:  r(t) ← ln( C(t) / C(t−1) )", False, "log-retorno do pregão"),
        (" 2:  σ(t) ← GARCH(1,1) t-Student sobre {r}", False, "volatilidade condicional"),
        (" 3:  y(t) ← 1 se r(t) > 0, senão 0", False, "alvo: direção do fechamento"),
        (" 4:  para cada divulgação entregue às 17h ou depois da véspera faça", False, ""),
        (" 5:       ism ← p_pos − p_neg", False, "FinBERT-PT-BR"),
        (" 6:  fim para", False, ""),
        (" 7:  CVM(t−1) ← agrega o dia: média, máx, mín, confiança, quantidade", False, ""),
        (" 8:  x(t) ← [ r(t−1), σ(t−1) ]  ⊕  CVM(t−1) nos braços com texto", False,
         "tudo em t−1"),
        (" 9:  (treino, validação, teste) ← corte CRONOLÓGICO 60 / 15 / 25", False,
         "datas nunca embaralhadas"),
        ("10:  para cada m ∈ { SVM-RBF , XGBoost } faça", False, ""),
        ("11:       M ← treinar m sobre treino + validação", False, "75% iniciais"),
        ("12:       ŷ ← M( x ) no teste", False, "consultado UMA única vez"),
        ("13:       medir Acurácia, Precisão, F1 e AUC", False, ""),
        ("14:       p ← binomial( acertos , n , taxa da classe majoritária )", False,
         "o adversário"),
        ("15:  fim para", False, ""),
        ("16:  McNemar pareado entre os braços, no mesmo modelo", False,
         "o texto acrescenta?"),
        ("17:  Bonferroni sobre a família de testes: limiar 0,05 / k", False,
         "múltiplas comparações"),
    ], top=1.34, alt=5.40, sz=12.5)
    rodape(s, "Protocolo dos dez papéis (CVM/22_comparativo_top10_acoes.py). O "
              "walk-forward de oito janelas existe como verificação de robustez (E8), "
              "não como protocolo principal.", top=6.86, sz=10)
    notas(s, """
Eu explico este algoritmo em quatro blocos, e não linha a linha.

Linhas 1 a 3 — o que eu quero prever. O retorno logarítmico do pregão, a
volatilidade condicional estimada pelo GARCH, e o rótulo: subiu ou não subiu.

Linhas 4 a 8 — o que eu uso para prever. O texto da véspera entregue às 17h ou
depois vira sentimento pelo FinBERT, e o dia é agregado num bloco. Tudo o que
entra no vetor está em t−1. Esta é a linha que responde à pergunta sobre vazamento
de dados.

Linhas 9 a 13 — como eu treino e avalio. Corte cronológico 60/15/25, treino sobre
os 75% iniciais, e o teste consultado UMA vez. Dois classificadores, SVM-RBF e
XGBoost, lado a lado.

Linhas 14 a 17 — e esta é a parte que distingue o trabalho. Eu não comparo com
50%: comparo com a classe majoritária do próprio papel, que é o palpite fixo de
quem não lê nada. O McNemar compara os braços COM e SEM texto nos mesmos dias. E
Bonferroni corrige o conjunto.

Se perguntarem por que não há busca de hiperparâmetros aqui: no estudo dos dez
papéis os hiperparâmetros são fixos e iguais para todos, justamente para que a
comparação entre papéis seja limpa. A busca em grade e a calibração de limiar
foram feitas na fase da PETR4, e estão no capítulo de experimentos como E6 e E7 —
e nem elas melhoraram o teste.
""")
    feito.append("24 · Algoritmo — reescrito e agora FIEL ao protocolo executado")

    # ── 25 · Metricas de Avaliacao ────────────────────────────────────────
    s = slide_de(prs, "Métricas de Avaliação")
    limpa(s)
    poe_titulo(s, "Métricas de Avaliação")
    corpo(s, [
        ("Direção — acurácia", "percentual de acertos. Sozinha engana: num papel em "
                               "que 53% dos pregões sobem, acertar 53% é não ter "
                               "aprendido nada."),
        ("Direção — F1 e precisão", "equilibram acerto e cobertura da classe prevista; "
                                    "desmascaram o modelo que chuta sempre o mesmo lado."),
        ("Direção — AUC-ROC", "qualidade do ORDENAMENTO (0 a 1): a chance de o modelo "
                              "dar nota maior a uma alta real do que a uma baixa. "
                              "0,50 é o acaso."),
        ("Volatilidade — R²-OS", "quanto do erro da régua o modelo elimina FORA da "
                                 "amostra. Positivo = melhor que a régua; negativo = "
                                 "pior que não fazer nada. A meta declarada era +5%."),
        ("O adversário, sempre declarado", "direção: a classe majoritária do próprio "
                                           "papel. Volatilidade: a régua ingênua "
                                           "ancorada. Nunca o acaso de 50%."),
        ("Inferência", "binomial contra a majoritária · McNemar pareado entre braços · "
                       "bootstrap em blocos de data · Bonferroni para o conjunto."),
    ], top=1.46, alt=5.40, sz_label=16, sz_desc=13.5, space=10)
    rodape(s, "Teste: 653 pregões na base da dissertação e 579 pregões por papel na "
              "base da CVM — em ambos, consultado uma única vez.", top=6.94, sz=11)
    notas(s, """
A métrica sozinha não diz nada; o que diz é a métrica CONTRA um adversário. Essa é
a ideia central deste slide.

Acurácia engana. Se num papel 53% dos pregões sobem, um modelo que diz "sobe"
todos os dias acerta 53% sem ter aprendido coisa alguma. Por isso a linha do
adversário declarado: eu nunca comparo com 50%, comparo com a classe majoritária
do próprio papel.

A AUC mede outra coisa: não o acerto, mas o ORDENAMENTO. Mesmo que o modelo erre a
decisão, ele pode estar ordenando bem — e, no nosso caso, não está: as AUCs ficam
perto de 0,50.

Para a volatilidade, o R²-OS. Eu declarei a meta antes de medir: +5%. O melhor
resultado da pesquisa na volatilidade anormal foi +0,11% — duas ordens de grandeza
abaixo. Registrar o sinal, nunca o efeito.

A última linha é a camada de inferência. Se perguntarem por que tanto teste: porque
com 132 configurações acumuladas, "um resultado com p menor que 5%" deixa de ser
evidência. É aritmética, não pessimismo.
""")
    feito.append("25 · Métricas — acrescentados R²-OS, adversário declarado e inferência")

    # ── 27 · O que mudou desde julho ──────────────────────────────────────
    #  Pedido: as tres linhas confusas (alvo, inferencia, testes acumulados).
    s = slide_de(prs, "O que mudou desde julho")
    limpa(s)
    poe_titulo(s, "O que mudou desde julho")
    tabela(s, ["Dimensão", "Seminário de julho/2026", "Agora (novembro/2026)"], [
        ["Ativos estudados", "1 (PETR4)", "56 no estudo de evento · 10 na modelagem"],
        ["Fonte do texto", f"{br(261960)} notícias de 5 portais",
         f"+ {br(FUNIL['etapas_da_coleta']['1_coletados']['total'])} comunicados OFICIAIS da CVM"],
        ["Relevância do texto", "taxonomia de 152 termos (nossa)",
         "presunção legal (Resolução CVM 44)"],
        ["Marcação de hora", "hora de publicação do portal",
         f"hora OFICIAL de entrega ({br(FUNIL['etapas_da_coleta']['2_com_hora_oficial']['total'])} recibos)"],
        ["Modelos comparados", "SVM e XGBoost", "+ HAR, Prophet e modelo de painel"],
        ["Alvo da direção", "retorno bruto — “o preço subiu?”",
         "retorno ANORMAL — “subiu MAIS do que o Ibovespa mandava?”"],
        ["Inferência", "binomial e McNemar",
         "+ bootstrap em blocos de data (reamostra DATAS inteiras)"],
        ["Testes acumulados", "cerca de 12",
         "132 — cada um precisa de p < 0,000379 para valer"],
    ], top=1.52, alt=3.92, larguras=[2.5, 3.9, 5.1], sz=12.5, destaque=(6, 7, 8))
    banda(s, "As três últimas linhas, em uma frase cada:",
          "**ALVO ANORMAL** — se o Ibovespa sobe 2% e a PETR4 sobe 1%, o retorno "
          "bruto diz “subiu” e o anormal diz “decepcionou”.    "
          "**BOOTSTRAP EM BLOCOS** — reamostra datas inteiras, porque os dez papéis "
          "sobem juntos; tratá-los como independentes estreitaria o intervalo de "
          "forma falsa.    "
          "**0,000379** — com 132 testes, exigir p < 0,05 em cada um produziria "
          "cerca de 7 “descobertas” só por acaso. Bonferroni divide: 0,05 ÷ 132.",
          top=5.60, alt=1.42, sz_rotulo=13, sz_texto=12.5)
    notas(s, """
Esta tabela é o resumo da evolução, e as três últimas linhas são as que eu preciso
dominar — são as que geram pergunta.

ALVO DA DIREÇÃO: retorno bruto é só "o preço subiu ou desceu". Retorno ANORMAL é
"o preço subiu mais do que se esperava DELE, dado o que o Ibovespa fez". Eu estimo
um beta para o papel no período de TREINO (o da PETR4 é 1,366, isto é, ela
amplifica o índice em 36%) e desconto o movimento do mercado. Por que isso importa:
no alvo bruto, um dia de alta geral vira "acerto" sem que o modelo tenha lido nada
da empresa. O alvo anormal tira essa muleta. E o efeito foi visível: só com o alvo
anormal os modelos deixaram de ser ativamente piores que o palpite fixo.

INFERÊNCIA: inferência é o procedimento que responde "isso que eu medi pode ser
sorte?". O bootstrap em blocos de data funciona assim: eu sorteio DATAS com
reposição — e cada data sorteada leva junto os dez papéis daquele dia. Repito duas
mil vezes e vejo como o resultado varia. Por que datas inteiras, e não observações
soltas: porque os dez papéis sobem e descem juntos, com correlação de 0,486. Se eu
tratasse cada papel como independente, eu fingiria ter dez vezes mais informação do
que tenho, e o intervalo de confiança sairia estreito demais.

TESTES ACUMULADOS E O LIMIAR CORRIGIDO: "p < 0,05" significa aceitar 5% de chance
de chamar de achado o que é acaso. Faça isso 132 vezes e você espera uns 7 falsos
achados — é aritmética. Bonferroni corrige dividindo o limiar pelo número de
testes: 0,05 dividido por 132 dá 0,000379. Só passa quem for mais forte do que
isso. E no nosso caso, na direção, ninguém passa — e é por isso que a conclusão
sobre direção é um nulo honesto, e não um fracasso de modelagem.
""")
    feito.append("27 · O que mudou — três linhas reescritas + faixa explicativa")

    # ── 30 · Estudo de evento: escopo e leitura visiveis ──────────────────
    s = slide_de(prs, "Estudo de evento na CVM — o que o comunicado faz com o preço")
    escopo(s, "EV", top=1.50)
    corpo(s, [("Como ler", "DIREÇÃO pergunta se o preço SOBE; MAGNITUDE pergunta se "
                           "ele SACODE mais que num dia comum. 1,325× significa 32,5% "
                           "mais agitação que o normal daquele papel.")],
          top=1.82, alt=0.90, sz_label=14.5, sz_desc=13.5, space=4)
    banda(s, "O achado central da dissertação:",
          "a divulgação **não diz para onde** o preço vai — mas diz, com enorme "
          "segurança, que ele **vai se mexer mais**. É a dissociação entre direção e "
          "magnitude.", top=4.80, alt=0.84, sz_rotulo=13.5, sz_texto=14)
    feito.append("30 · Estudo de evento — escopo, 'como ler' e faixa de fecho")

    # ── 31 · Fato Relevante x Comunicado: o valor de p ────────────────────
    s = slide_de(prs, "Fato Relevante × Comunicado ao Mercado")
    escopo(s, "A1", top=1.46)
    corpo(s, [("Como ler", "“Excesso” é quanto o dia de divulgação supera um dia comum "
                           "do mesmo papel. “Razão” compara os dois excessos entre si.")],
          top=1.80, alt=0.80, sz_label=14.5, sz_desc=13.5, space=4)
    banda(s, "O que o valor de p responde aqui:",
          "“Se o Fato Relevante e o Comunicado tivessem o MESMO efeito, qual seria a "
          "chance de eu observar uma diferença tão grande quanto esta, só por sorte "
          "do sorteio?”  Na volatilidade essa chance é de **7 em 10¹⁸** — logo, a "
          "distinção legal não é retórica: ela aparece no preço.",
          top=4.62, alt=1.10, sz_rotulo=13.5, sz_texto=13.5)
    feito.append("31 · FR × CM — escopo, 'como ler' e o valor de p explicado")

    # ── 32 · Efeito de cauda ──────────────────────────────────────────────
    s = slide_de(prs, "O efeito de cauda")
    escopo(s, "Papéis: 54 companhias da B3 (PETR4 incluída) · só os Fatos Relevantes · "
              "janela [0,+1]", top=1.45)
    corpo(s, [("Como ler", "Percentil é posição na fila, não média. O p90 é o evento que "
                           "sacode mais do que 90% dos outros. A MÉDIA de 1,325× é "
                           "puxada por poucos eventos no fim da fila.")],
          top=1.78, alt=0.86, sz_label=14.5, sz_desc=13.5, space=4)
    banda(s, "A consequência, e é delicada:",
          "a presunção legal de relevância é **verdadeira em média e falsa na maioria "
          "dos casos individuais**. Metade dos Fatos Relevantes sacode MENOS que um dia "
          "comum. O efeito existe — e mora na cauda.",
          top=5.82, alt=0.86, sz_rotulo=13.5, sz_texto=14)
    feito.append("32 · Efeito de cauda — escopo, 'como ler' e faixa de fecho")

    # ── 33 · Quanto a noticia move a PETR4 ────────────────────────────────
    s = slide_de(prs, "Em quanto por cento a notícia move a PETR4")
    escopo(s, "PETR4", top=1.46)
    corpo(s, [("Como ler", "Cada linha é um TIPO DE NOITE anterior ao pregão. Os valores "
                           "são o excesso sobre uma noite vazia. * = significativo a 5% "
                           "antes da correção de Bonferroni.")],
          top=1.80, alt=0.86, sz_label=14.5, sz_desc=13.5, space=4)
    banda(s, "Em números concretos:",
          "a PETR4 oscila **1,31%** depois de uma noite vazia e **1,70%** depois de "
          "Fato Relevante com repercussão; o giro vai de **46,3** para **62,5 milhões** "
          "de reais.", top=5.42, alt=0.84, sz_rotulo=13.5, sz_texto=14)
    feito.append("33 · Quanto move — escopo, 'como ler' e números concretos")

    # ── 34 · Nenhum sinal isolado funciona ────────────────────────────────
    #  Pedido: "achei confuso, muito texto e pouco intuitivo". Eram cinco
    #  paragrafos longos com os numeros embutidos na prosa. Viram tabela: a
    #  comparacao e o conteudo do slide, e tabela e a forma de comparar.
    s = slide_de(prs, "Nenhum sinal isolado funciona — só a combinação")
    limpa(s)
    poe_titulo(s, "Nenhum sinal isolado funciona — só a combinação")
    escopo(s, "PETR4", top=1.44)
    corpo(s, [("Como ler", "“Dia excepcional” = o pregão entrar no topo 10% de "
                           "volatilidade. A base é "
                           + vg(EXT["base"] * 100, 1) + "%: é o que acontece sem olhar "
                           "nada. Lift é quantas vezes a chance sobe em relação a essa "
                           "base.")],
          top=1.76, alt=0.86, sz_label=14.5, sz_desc=13.5, space=4)
    g = EXT["grupos"]
    base = EXT["base"]

    def _lin(chave, rot):
        v = g[chave]
        return [rot, f"{v['n']}", vg(v["taxa"] * 100, 1) + "%",
                vg(v["lift"], 2) + "×",
                ("p = " + ("0,00015" if v["p"] < 0.001 else vg(v["p"], 3)))]

    tabela(s, ["O que houve na véspera", "Noites", "Chance de dia excepcional",
               f"Contra a base de {vg(base * 100, 1)}%", "Significância"], [
        _lin("nada -- nem comunicado nem noite agitada", "Nada acontecendo"),
        _lin("so noite de muito texto (sem CVM)", "Só muito texto, sem CVM"),
        _lin("so Fato Relevante (noite calma de noticia)", "Só Fato Relevante, noite calma"),
        _lin("FATO RELEVANTE + noite de muito texto", "FATO RELEVANTE + muita notícia"),
    ], top=2.82, alt=2.40, larguras=[3.9, 1.3, 2.6, 2.3, 1.8], sz=13, destaque=(4,))
    banda(s, "A leitura:",
          "fato sem repercussão não move preço; repercussão sem fato também não. É a "
          "**CONJUNÇÃO** que carrega a informação — e isso é um resultado com conteúdo, "
          "não um nulo.", top=5.46, alt=0.84, sz_rotulo=13.5, sz_texto=14)
    rodape(s, "A lição metodológica: prever “acima ou abaixo da média da semana” nunca "
              "funcionou. Num fenômeno de cauda, a escolha do ALVO importa mais que a "
              "do modelo. Fonte: CVM/14_prever_volatilidade.py.", top=6.44, sz=10.5)
    notas(s, """
Eu leio esta tabela de baixo para cima, porque a última linha é a única que
interessa.

As três primeiras linhas são os sinais ISOLADOS, e nenhuma delas se distingue da
base de 9,4%. Repare nos lifts: 0,88, 0,93 e 0,81 — todos ABAIXO de 1, e nenhum
com significância. Ou seja: uma noite de muito noticiário, sozinha, não anuncia
nada; e um Fato Relevante que ninguém repercutiu, sozinho, também não.

A quarta linha é outra história: Fato Relevante COM muita notícia eleva a chance
de 9,4% para 15,7% — lift de 1,67 com p de 0,00015, e são 300 noites, amostra
respeitável.

A leitura econômica é bonita e eu a defendo assim: o fato precisa de repercussão
para virar preço, e a repercussão precisa de fato para ter conteúdo. É a
conjunção que informa.

E há uma lição metodológica no rodapé que vale mais que o resultado: quando eu
tentei prever "acima ou abaixo da média da semana", NADA funcionou. Quando eu
troquei o alvo para "dia excepcional", apareceu sinal. Num fenômeno de cauda, a
escolha do alvo importa mais que a escolha do modelo. Por isso eu sempre relato
este resultado como previsão de EVENTO EXTREMO — nunca como "acima da média".
""")
    feito.append("34 · Sinal isolado — virou tabela comparativa + faixa")

    # ── 35 · Direcao nos dez papeis ───────────────────────────────────────
    s = slide_de(prs, "Direção nos dez papéis")
    escopo(s, "TOP10", top=1.52)
    banda(s, "Como ler:",
          "“palpite fixo” é acertar sempre a classe majoritária, **sem ler nada**. "
          "Para o modelo valer alguma coisa, ele precisa SUPERAR essa coluna. Nenhum "
          "dos ganhos positivos é estatisticamente significativo — e o slide seguinte "
          "mostra o que sobra depois da correção.",
          top=6.12, alt=0.92, sz_rotulo=13.5, sz_texto=13)
    feito.append("35 · Direção nos dez — escopo e faixa de leitura")

    # ── 36 · Sessenta testes ──────────────────────────────────────────────
    #  Mantido no corpo por decisao do mestrando (a ponderacao da mentoria
    #  sugeria remover). Reescrito: era seis paragrafos; vira tabela.
    s = slide_de(prs, "Sessenta testes, e o que sobra depois da correção")
    limpa(s)
    poe_titulo(s, "Sessenta testes, e o que sobra depois da correção")
    escopo(s, "TOP10", top=1.42)
    corpo(s, [("O desenho", "10 papéis × 3 braços (só preço · preço + CVM completo · "
                            "preço + só Fato Relevante) × 2 modelos = 60 testes "
                            "binomiais, cada um contra a classe majoritária do seu "
                            "próprio papel.")],
          top=1.74, alt=0.90, sz_label=15, sz_desc=13.5, space=4)
    tabela(s, ["Etapa da apuração", "Resultado"], [
        ["Testes com p < 0,05, sem correção", "9 de 60"],
        ["Falsos positivos esperados só por acaso (5% de 60)", "cerca de 3"],
        ["Limiar corrigido por Bonferroni (0,05 ÷ 60)", "0,000833"],
        ["Testes que SOBREVIVEM à correção", "ZERO"],
        ["Dos 9, quantos ficaram ACIMA do palpite fixo",
         "1 — ABEV3, 55,44% contra 50,09%, p = 0,0100"],
    ], top=2.86, alt=2.30, larguras=[6.3, 5.2], sz=13.5, destaque=(4,))
    banda(s, "O detalhe decisivo, e é contraintuitivo:",
          "**8 dos 9 estão ABAIXO do palpite fixo, não acima.** O modelo erra mais do "
          "que o acaso permitiria — não acerta mais. E a única exceção, a ABEV3, tem "
          "apenas **11 Fatos Relevantes em nove anos**.",
          top=5.42, alt=0.96, sz_rotulo=13.5, sz_texto=13.5)
    rodape(s, "Por que isso é um achado, e não um fracasso: o nulo da PETR4 não é "
              "peculiaridade dela — é padrão em dez dos papéis mais líquidos do "
              "Ibovespa. É a validação externa mais forte da pesquisa.", top=6.50, sz=10.5)
    notas(s, """
Este slide é o rigor estatístico da dissertação em uma página, e eu o apresento com
orgulho — é o que boa parte da literatura da área não faz.

Sessenta testes: dez papéis, três braços, dois modelos. Nove deram p abaixo de
0,05. À primeira vista parece promissor — mas ao acaso, a 5%, esperam-se uns três.
Nove contra três não é uma diferença que sustente conclusão.

Aí entra Bonferroni: 0,05 dividido por 60 dá 0,000833. Nenhum dos nove chega perto.
Zero sobrevive.

E agora o detalhe que eu faço questão de dizer, porque é o oposto do que se
imagina: oito dos nove estão ABAIXO da classe majoritária, não acima. Isto é, o
que foi detectado como "significativo" foi o modelo errando mais do que o acaso
permitiria. ITUB4 e SBSP3 com o XGBoost são os casos mais claros.

A única exceção acima é a ABEV3, com 55,44% contra 50,09% e p de 0,0100. Não passa
em 0,000833 — e o papel tem onze Fatos Relevantes em nove anos. Eu não construiria
conclusão sobre onze eventos.

Se a banca perguntar "então a pesquisa falhou?", a resposta está no rodapé: o nulo
não é peculiaridade da PETR4. Ele se repete em dez dos papéis mais líquidos do
Ibovespa, com correção para múltiplas comparações. Isso é validação externa, e é
mais forte do que teria sido um resultado positivo num papel só.
""")
    feito.append("36 · Sessenta testes — virou tabela + faixa (mantido no corpo)")

    # ── 37 · GARCH x Prophet ──────────────────────────────────────────────
    s = slide_de(prs, "Volatilidade: GARCH × Prophet")
    escopo(s, "TOP10", top=1.46)
    banda(s, "Como ler:",
          "é o **R²-OS** contra a mesma régua (a “ingênua ancorada”: segurar o último "
          "valor conhecido, com a mesma informação que o Prophet tem). Positivo = "
          "melhor que a régua. Negativo = **pior do que não fazer nada**.",
          top=6.00, alt=0.90, sz_rotulo=13.5, sz_texto=13.5)
    feito.append("37 · GARCH × Prophet — escopo e faixa de leitura")

    # ── 38 · Por que o Prophet falha ──────────────────────────────────────
    s = slide_de(prs, "Por que o Prophet falha — e por que isso FORTALECE o método")
    limpa(s)
    poe_titulo(s, "Por que o Prophet falha — e por que isso FORTALECE o método")
    escopo(s, "TOP10", top=1.46)
    corpo(s, [
        ("O que o Prophet faz", "decompõe a série em tendência e sazonalidade de "
                                "calendário, e prolonga. Excelente para venda de "
                                "sorvete no verão."),
        ("Por que não funciona aqui", "preço de ação não tem padrão de calendário, e a "
                                      "inclinação estimada já virou antes de o bloco de "
                                      "previsão acabar. A amplitude da previsão é "
                                      "0,15× a da série real: uma versão alisada e "
                                      "quase nula."),
        ("Duas armadilhas que corrigimos ANTES de concluir", "ajustar o Prophet uma só "
                                                             "vez para dois anos dava "
                                                             "R²-OS de −8.325% — "
                                                             "resultado degenerado, não "
                                                             "ruim; corrigido com "
                                                             "reajuste a cada 21 "
                                                             "pregões. E a régua antiga "
                                                             "via o dia anterior: foi "
                                                             "trocada pela “ingênua "
                                                             "ancorada”."),
        ("O achado colateral, que vale a pena", "só reatualizar a régua todo dia, em vez "
                                                "de uma vez por mês, vale de +90% a "
                                                "+94% de R²-OS. Nesta base a FREQUÊNCIA "
                                                "de reancoragem vale muito mais que a "
                                                "sofisticação do modelo."),
    ], top=1.82, alt=4.00, sz_label=16, sz_desc=14, space=12)
    banda(s, "E por isso o método se sustenta:",
          "o GARCH e os classificadores sobre atributos defasados não são preferidos "
          "por elegância — são preferidos porque **operam sobre o dado da véspera, em "
          "vez de projetar tendência**.", top=5.92, alt=0.88, sz_rotulo=13.5, sz_texto=13.5)
    notas(s, """
Este slide parece uma autocrítica e é o contrário: é a prova de que a escolha do
GARCH não foi preguiça.

O Prophet é um modelo de tendência e sazonalidade de calendário. Para série de
varejo, de energia, de tráfego, ele é ótimo. Para preço de ação ele não tem o que
decompor — não há "efeito dezembro" num retorno quase de passeio aleatório.

O número que mostra isso com clareza: a amplitude da previsão do Prophet é 0,15
vez a da série real. Ele devolve uma linha alisada e quase plana. Para um modelo de
tendência isso é CORRETO; para prever direção é inútil.

E eu quero registrar as duas armadilhas que corrigimos antes de concluir, porque
elas mostram como o resultado foi obtido. Primeira: ajustar o Prophet uma única vez
para dois anos inteiros dava menos oito mil por cento de R²-OS. Isso não é um
modelo ruim, é um resultado degenerado — corrigimos reajustando a cada 21 pregões.
Segunda: a régua de comparação original enxergava o dia anterior, o que era desleal
com o Prophet. Criamos a régua "ingênua ancorada", com a mesma informação.

O achado colateral responde a uma pergunta que o orientador fez: reancorar a
previsão todo dia, em vez de uma vez por mês, vale de noventa a noventa e quatro
por cento de R²-OS. Trocar de modelo vale muito menos. É um critério prático: onde
investir esforço computacional.
""")
    feito.append("38 · Prophet — de seis blocos para quatro + faixa")

    # ── 39 · O FinBERT acrescenta? ────────────────────────────────────────
    s = slide_de(prs, "A pergunta da dissertação: o FinBERT acrescenta?")
    escopo(s, "TOP10", top=1.50)
    # a tabela deste slide ja comeca em 2,30: nao cabe caixa de "Como ler"
    # acima dela, entao a leitura vai junto do veredito, na faixa de baixo.
    banda(s, "Como ler, e o veredito:",
          "até aqui os dois times usavam o FinBERT; aqui a pergunta é o que muda se "
          "ele for **RETIRADO**. Melhorou em 3, 4 ou 5 papéis de 10, com efeito médio "
          "entre **−0,70 e +0,07 ponto** — o padrão de uma moeda. A última coluna é a "
          "média dos dez: nenhum papel teve exatamente esse valor.",
          top=5.40, alt=1.10, sz_rotulo=13, sz_texto=13)
    feito.append("39 · FinBERT acrescenta — escopo, 'como ler' e veredito")

    # ── 40 · “Melhorou em 5 de 10” ────────────────────────────────────────
    s = slide_de(prs, "“Melhorou em 5 de 10” é exatamente o que uma moeda produz")
    limpa(s)
    poe_titulo(s, "“Melhorou em 5 de 10” é exatamente o que uma moeda produz")
    escopo(s, "TOP10", top=1.46)
    corpo(s, [
        ("A analogia", "jogue uma moeda uma vez para cada ação, perguntando “ajudou?”. "
                       "Vai dar cara umas cinco vezes. É esse o padrão que aparece."),
        ("A conclusão honesta", "o sentimento dos comunicados da CVM, NESTA forma de "
                                "uso, não acrescenta poder de previsão a nenhuma das "
                                "duas famílias de modelo."),
        ("Por que isso não invalida a pesquisa", "o mesmo resultado veio por DOIS "
                                                 "caminhos metodológicos independentes "
                                                 "— GARCH+SVM/XGBoost e Prophet. "
                                                 "Convergência de métodos independentes "
                                                 "é evidência, não ausência dela."),
        ("E a tese central não depende disso", "a tese é que o texto informa o RISCO, "
                                               "não a DIREÇÃO. O estudo de evento "
                                               "confirma a primeira metade com "
                                               "16.437 eventos e p = 1,2 × 10⁻⁵³."),
    ], top=1.82, alt=3.70, sz_label=16.5, sz_desc=14.5, space=14)
    banda(s, "A delimitação, e ela é literal:",
          "“nesta forma de uso” significa **um número por pregão**, derivado da cabeça "
          "de sentimento. Usar os embeddings do FinBERT — 768 dimensões por texto — em "
          "vez de um escalar é o experimento que fica **proposto, não executado**.",
          top=5.70, alt=0.96, sz_rotulo=13.5, sz_texto=13.5)
    notas(s, """
Este slide existe para desarmar a leitura errada de "melhorou em 5 de 10".

Cinco de dez soa como metade do caminho. Não é: é exatamente o que uma moeda
produz. Se eu jogasse uma moeda uma vez para cada ação, perguntando "ajudou?", eu
esperaria cerca de cinco caras. E o efeito médio reforça: entre menos zero vírgula
setenta e mais zero vírgula zero sete ponto — praticamente zero, e com sinal
trocado dependendo do modelo.

A conclusão honesta é que o sentimento dos comunicados, nesta forma de uso, não
acrescenta poder de previsão.

Agora, por que isso é um RESULTADO e não um fracasso: porque veio por dois caminhos
metodológicos independentes, o GARCH com SVM/XGBoost e o Prophet, e os dois deram a
mesma coisa. Convergência de métodos independentes é evidência.

E a tese central não depende disso. A tese é que o texto informa o risco, não a
direção. Essa metade está confirmada com dezesseis mil eventos.

A última faixa é a delimitação que eu declaro por iniciativa própria: "nesta forma
de uso" é literal. O sentimento entrou como UM número por pregão, tirado da cabeça
de classificação do FinBERT. Os embeddings — 768 dimensões por texto — nunca foram
testados. Essa é a principal continuidade proposta, e eu a declaro como proposta,
não como resultado.
""")
    feito.append("40 · Moeda — texto enxugado + delimitação em faixa")

    # ── 41 · O que isso da em dinheiro ────────────────────────────────────
    s = slide_de(prs, "O que isso dá em dinheiro, por investidor")
    escopo(s, "SIM", top=1.46)
    rodape(s, "Valor médio investido por acionista, calculado dos acionistas e das "
              "ações em circulação declarados à CVM. Período: 23/05/2024 a 15/09/2026 "
              "(579 pregões). Percentuais ACUMULADOS no período. Sem corretagem, "
              "emolumentos, imposto de renda ou spread.", top=6.00, sz=10.5)
    feito.append("41 · Em dinheiro — escopo e ressalva de custos visível")

    # ── 42 · Quatro tentativas ────────────────────────────────────────────
    s = slide_de(prs, "Quatro tentativas de concentrar o sinal — todas negativas")
    escopo(s, "Papéis: a tentativa 1 só na PETR4; as outras três, nos dez papéis "
              "(PETR4 incluída)", top=1.50)
    corpo(s, [("A hipótese era razoável", "em 60,4% dos pregões não há comunicado "
                                          "nenhum. Medir sobre TODOS os dias diluiria o "
                                          "sinal; restringindo aos dias que importam, "
                                          "os índices deveriam subir.")],
          top=1.82, alt=0.86, sz_label=15, sz_desc=13.5, space=4)
    banda(s, "O que as quatro têm em comum:",
          "nenhuma falhou por culpa do modelo. Todas trocaram **sinal por tamanho de "
          "amostra** — e a amostra já era o gargalo. Na PETR4, restringir aos dias com "
          "divulgação derruba o teste de **579 para 165 pregões**, e a margem de erro "
          "sobe de **±4,07 para ±7,63 pontos**.",
          top=5.72, alt=1.04, sz_rotulo=13.5, sz_texto=13)
    notas(s, """
Eu apresento este slide como uma hipótese bem formulada que foi honestamente
testada e rejeitada — e isso é ciência normal, não acidente.

A hipótese era boa: em sessenta por cento dos pregões não há comunicado nenhum. Se
eu meço sobre todos os dias, estou diluindo o sinal em dias vazios. Restringindo
aos dias que importam, os índices deveriam subir. Qualquer um faria esse
raciocínio.

Tentativa 1, filtro de relevância: só notícias que mencionam o ativo diretamente.
Deu 52,11% — idêntico ao sem filtro.

Tentativa 2, só dias com comunicado na véspera: PIOROU em oito dos nove papéis
avaliáveis.

Tentativa 3, especialista em eventos — treinar um modelo só com dias de evento:
PIOROU em seis dos sete que tinham treino suficiente.

Tentativa 4, só dias com tom declarado, descartando os pregões cem por cento
neutros: oito dos dez papéis ficaram sem amostra utilizável.

E a faixa de baixo é a explicação única das quatro: todas trocaram sinal por
tamanho de amostra. Na PETR4, restringir aos dias com divulgação derruba o teste de
579 para 165 pregões, e a margem de erro sobe de mais ou menos quatro pontos para
mais ou menos sete e meio. O efeito que eu procuro é de dois a três pontos. É
instrumento sem precisão para a pergunta.

Isso não é um modelo que falhou. É um instrumento que não tem resolução suficiente
— e saber disso é o resultado.
""")
    feito.append("42 · Quatro tentativas — escopo, hipótese explícita e faixa")

    # ── 43 · O padrao das quatro tentativas ───────────────────────────────
    s = slide_de(prs, "O padrão das quatro tentativas — e a lição que fica")
    limpa(s)
    poe_titulo(s, "O padrão das quatro tentativas — e a lição que fica")
    escopo(s, "TOP10", top=1.46)
    tabela(s, ["O que o filtro promete", "O que o filtro entrega"], [
        ["Concentrar o sinal nos dias que importam",
         "Troca sinal por tamanho de amostra — e a amostra já era o gargalo"],
        ["Mais precisão na medida",
         "MENOS precisão: a meia-largura do IC95 vai a ±7,6 até ±17,1 pontos por papel"],
        ["Um subconjunto mais informativo",
         "Um subconjunto pequeno demais: na PETR4, de 165 para 56 pregões; ITUB4 fica "
         "com 3 e ABEV3 com 1"],
        ["Uma comparação mais justa",
         "O ADVERSÁRIO muda junto: a classe majoritária dos dias com evento não é a do "
         "total (cada subconjunto foi julgado contra a SUA)"],
    ], top=1.86, alt=3.10, larguras=[4.1, 7.4], sz=13)
    banda(s, "A LIÇÃO — e é a conclusão metodológica da pesquisa:",
          "o limite não é o modelo, nem a representação do sentimento. É a **RARIDADE "
          "DO FENÔMENO**: comunicado após o fechamento ocorre em 1% a 28% dos pregões, "
          "segundo o papel. O caminho é **base maior** — mais ativos e horizonte mais "
          "longo — e não modelo mais elaborado.",
          top=5.30, alt=1.10, sz_rotulo=13, sz_texto=13.5)
    feito.append("43 · Padrão das tentativas — virou tabela promessa × entrega")

    # ── 44 · O que a troca de alvo significa ──────────────────────────────
    s = slide_de(prs, "O que a troca de alvo significa — e o que NÃO significa")
    limpa(s)
    poe_titulo(s, "O que a troca de alvo significa — e o que NÃO significa")
    escopo(s, "PAINEL", top=1.46)
    melhor = PAN["arms"]["SVM — preço + sentimento — por papel — retorno ANORMAL "
                         "(desconta o Ibovespa)"]
    vol_an = REX["volatilidade"]["volatilidade ANORMAL (idiossincrática) — todos os dias"]
    tabela(s, ["O que mudou", "O número", "Veredito"], [
        ["Os modelos deixaram de ser ATIVAMENTE PIORES que o palpite fixo",
         "melhor braço: " + vg(melhor["ganho_pp"], 2) + " ponto",
         "não acontecia em nenhum experimento anterior"],
        ["E, pela primeira vez, o melhor braço é preço + sentimento",
         "acima de só preço",
         "é um sinal — não é uma vitória"],
        ["Mas o intervalo de confiança contém o zero, com folga",
         f"IC95 [{vg(melhor['ic95_pp'][0],2)}; {vg(melhor['ic95_pp'][1],2)}] · "
         f"p = {vg(melhor['p_bootstrap'],3)}",
         "NÃO é significativo"],
        ["O resultado que mais perto chegou em toda a pesquisa: volatilidade ANORMAL",
         f"R²-OS +{vg(vol_an['r2os_pct'],3)}% · p = {vg(vol_an['p_bootstrap'],3)}",
         "a meta declarada era +5% — isto é 45× menor"],
        ["O painel com os dez papéis empilhados",
         f"{br(PAN['n_painel'])} observações",
         "equivalente a treinar um modelo por papel"],
    ], top=1.84, alt=3.30, larguras=[5.0, 3.0, 3.5], sz=12.5, destaque=(3,))
    banda(s, "A regra que eu sigo ao relatar isto:",
          "registrar o **sinal**, nunca o **efeito**. O alvo anormal melhorou o "
          "comportamento dos modelos, e isso é informativo sobre o DESENHO. Mas "
          "nenhuma das medidas passa no seu próprio teste — e eu não as apresento "
          "como se passassem.", top=5.46, alt=1.00, sz_rotulo=13, sz_texto=13.5)
    notas(s, """
Este slide tem muitos números e eu só preciso dominar quatro ideias.

PRIMEIRA: o que mudou de bom. Com o alvo anormal, os modelos deixaram de ser
ativamente PIORES que o palpite fixo. Isso não tinha acontecido em nenhum
experimento anterior — antes eles ficavam sistematicamente abaixo. E, pela primeira
vez, o melhor braço passou a ser preço MAIS sentimento, acima de só preço.

SEGUNDA: por que isso não é vitória. O melhor braço ganha zero vírgula noventa e
cinco ponto, mas o intervalo de confiança vai de menos zero vírgula quarenta a mais
dois vírgula trinta e quatro, e o p é 0,203. O intervalo contém o zero com folga.
Se eu apresentasse os 0,95 sem o intervalo, eu estaria enganando a banca.

TERCEIRA: o melhor resultado de toda a pesquisa. A volatilidade ANORMAL, a
idiossincrática, deu R²-OS de mais zero vírgula cento e catorze por cento, com p de
0,116 e limite inferior quase encostando no zero. É o que mais perto chegou. E eu
declaro na mesma frase que não passa, e que a magnitude é irrelevante: a meta que
eu mesmo declarei antes de medir era mais cinco por cento, e isto é mais zero
vírgula onze. Quarenta e cinco vezes menor.

QUARTA: o painel. Treinar um modelo único com os dez papéis empilhados, com efeito
de ativo, deu resultado equivalente a treinar um por papel. Mais dados
CORRELACIONADOS não acrescentam informação proporcional — os dez papéis sobem e
descem juntos.

E a regra de ouro da faixa: registrar o sinal, nunca o efeito.
""")
    feito.append("44 · Troca de alvo — virou tabela com veredito por linha")

    # ── 45 · Resultados PETR4 ─────────────────────────────────────────────
    s = slide_de(prs, "Resultados PETR4")
    escopo(s, "Papéis: o agregado traz as 54 companhias nos três primeiros blocos e os "
              "dez papéis nos quatro últimos; a coluna seguinte, SOMENTE a PETR4",
           top=1.38)
    banda(s, "Confirma em 6 de 7 — e a divergência é a mais importante:",
          "a PETR4 tem a **MENOR mediana (0,860)** e a **MAIOR cauda (10,11)** dos "
          "papéis medidos. O Fato Relevante TÍPICO dela move MENOS que um dia comum. A "
          "dissertação elegeu justamente o ativo em que o efeito é mais concentrado na "
          "cauda — e isso ajuda a explicar por que a previsão diária fracassou nela de "
          "forma tão limpa.", top=5.84, alt=1.16, sz_rotulo=12.5, sz_texto=13)
    notas(s, """
Esta é a tabela mais importante da apresentação, porque a dissertação é sobre a
PETR4 e os blocos anteriores reportaram o agregado. Aqui eu digo, bloco a bloco,
quanto deu no ativo central.

Confirma em seis de sete. A magnitude existe e é significativa — 1,268 vezes, com
p de 1,24 por dez elevado a menos quatro, abaixo do limiar corrigido de 0,002778. A
direção é nula, com p de 0,0927. O sentimento não acrescenta: o menor p dos quatro
testes de McNemar é 0,4684. A volatilidade é previsível: R²-OS de 87,73% com o
GARCH contra menos 159,4% do Prophet. E comprar e segurar venceu o melhor modelo,
83,44% contra 79,42%. O resultado não é artefato de média.

Diverge em um, e é o mais importante — está na faixa. A PETR4 tem a MENOR mediana,
0,860, e a MAIOR cauda, 10,11. Quer dizer: o Fato Relevante típico da PETR4 move
MENOS que um dia comum dela, e o efeito médio vem de poucos episódios violentos.
Entre os cinco papéis com magnitude significativa, a PETR4 é o extremo.

A consequência eu declaro por iniciativa própria, antes que a banca o faça: a
dissertação elegeu justamente o ativo em que o efeito é mais concentrado na cauda.
Isso é uma ressalva de validade externa, e ajuda a explicar por que a previsão
diária fracassou nela de forma tão limpa — num fenômeno de cauda, a média diária
quase não se mexe.

Três salvaguardas, se perguntarem:

NÃO é escolha a posteriori. A PETR4 é o ativo do TÍTULO, fixado antes de qualquer
apuração. Nenhum papel foi escolhido por ter o melhor número, e os outros nove
permanecem integralmente reportados.

A ressalva de potência: é UM papel. A margem de erro é de mais ou menos 4,07 pontos
em todos os pregões, e de 7,63 nos dias com divulgação. Diferença menor que isso é
ruído, e assim deve ser lida.

O que não é desagregável: o painel treina um modelo único sobre as dez ações
empilhadas. Não existe "o número da PETR4" ali. O que existe é o beta dela, 1,366,
usado para descontar o Ibovespa. Reportar um valor seria inventar desagregação onde
o desenho não a produz.
""")
    feito.append("45 · Resultados PETR4 — escopo e faixa com a divergência")

    # ── 47 · Resposta a cada pergunta ─────────────────────────────────────
    s = slide_de(prs, "Resposta a cada pergunta de pesquisa")
    escopo(s, "Papéis: principal e Secundária 1, nas 54 companhias e nos dez papéis; "
              "Secundárias 2 e 3, SÓ na PETR4", top=1.42)
    banda(s, "As três notações da coluna de evidência:",
          "**1,325×** é razão de magnitude: quantas vezes um dia de evento sacode mais "
          "que um dia comum.    **R²-OS +0,11%** é quanto do erro da régua o modelo "
          "elimina fora da amostra.    **+261 bps** são pontos-base: 2,61 pontos "
          "percentuais de retorno, no quantil dos piores dias.",
          top=5.62, alt=1.14, sz_rotulo=13, sz_texto=13)
    feito.append("47 · Perguntas de pesquisa — escopo e faixa com as três notações")

    # ── 48 · Veredito das hipoteses ───────────────────────────────────────
    s = slide_de(prs, "Veredito das hipóteses")
    escopo(s, "Papéis: H1 nos dez papéis · H2 no estudo de evento e na PETR4 · "
              "H3 SÓ na PETR4", top=1.42)
    banda(s, "A medida do limite, e isto responde à pergunta óbvia da banca:",
          "com 579 pregões de teste por papel, a margem de erro de 95% é de **±4,1 "
          "pontos**. Dobrar a janela a levaria para **±2,9** — e nenhum efeito medido "
          "na pesquisa chega perto de 2,9 pontos. **Nem com o dobro de dias a conclusão "
          "mudaria.**", top=5.62, alt=1.08, sz_rotulo=12.5, sz_texto=13)
    feito.append("48 · Veredito das hipóteses — escopo e faixa sobre potência")

    # ── 49 · Limitacoes ───────────────────────────────────────────────────
    #  Pedido: "precisa ser melhorado e simplificado, acredito que esta
    #  desatualizado pois carece de informacoes; reveja se e necessario".
    #  E necessario: declarar limitacao antes que a banca a encontre e a
    #  postura que mais protege o trabalho. Faltavam duas — a delimitacao
    #  temporal do corpus da CVM e a auto-inclusao da PETR4 no Ibovespa.
    s = slide_de(prs, "Limitações e ameaças à validade — declaradas")
    limpa(s)
    poe_titulo(s, "Limitações e ameaças à validade — declaradas")
    corpo(s, [
        ("O alvo é diário", "o mercado pode reagir em minutos. Dado intradiário "
                            "mostraria o que o fechamento apaga. Não foi testado."),
        ("O FinBERT acerta 58%", "aferido contra conjunto-ouro humano (kappa 0,371). "
                                 "Todo filtro construído sobre o rótulo dele é um filtro "
                                 "ruidoso — e isso foi dito junto de cada resultado que "
                                 "o usa."),
        ("O sentimento entra como UM número por pregão", "os embeddings — 768 dimensões "
                                                         "por texto — nunca foram "
                                                         "testados. É a principal "
                                                         "continuidade proposta, não um "
                                                         "resultado desta pesquisa."),
        ("A amostra não é o índice inteiro", "cinco papéis grandes ficaram fora — WEGE3, "
                                             "AXIA3, EMBJ3, CPLE3 e ENEV3 — por não "
                                             "terem comunicados coletados. E a PETR4 "
                                             "pesa no próprio Ibovespa usado como "
                                             "referência de mercado."),
        ("O corpus da CVM começa em 01/2018", "por decisão de desenho, não por limite da "
                                              "fonte: a janela de estimação de 120 "
                                              "pregões exige a base de preços desde "
                                              "06/2017. Os anos de 2016 e 2017 existem "
                                              "no portal e ficam como extensão possível."),
        ("A simulação em reais é ilustrativa", "sem corretagem, emolumentos, imposto de "
                                               "renda ou spread; e com acerto perto de "
                                               "cara-ou-coroa o resultado em reais é em "
                                               "boa parte sorte."),
    ], top=1.60, alt=5.06, sz_label=15, sz_desc=13, space=8)
    rodape(s, "Uma correção de cálculo encontrada e feita: a coluna de retorno da base é "
              "logarítmica e dois scripts a compunham por multiplicação. Corrigido — os "
              "valores em reais subiram (PETR4: +71% passou a +83,4%) e nenhuma "
              "conclusão qualitativa mudou.", top=6.78, sz=10.5)
    notas(s, """
Eu abro este slide dizendo que declarar limitação antes que a banca a encontre é a
postura que mais protege o trabalho. São seis, e nenhuma delas é cosmética.

Primeira, o alvo é diário. O mercado pode reagir em minutos, e o fechamento diário
apaga isso. Não foi testado — e está proposto.

Segunda, e esta é a mais dura: o FinBERT acerta 58% contra o conjunto-ouro humano,
com kappa de 0,371. Quer dizer que todo filtro que eu construí sobre o rótulo dele
é um filtro RUIDOSO. Eu digo isso junto de cada resultado que usa o rótulo, e não
só aqui.

Terceira, a representação do sentimento: um número por pregão. Os embeddings nunca
foram testados.

Quarta, a amostra. Cinco papéis grandes ficaram fora por não terem comunicados
coletados — e eu nomeio os cinco. E há um ponto que eu levanto sozinho: a PETR4
pesa no próprio Ibovespa que eu uso como referência de mercado para calcular o
retorno anormal. Há uma autoinclusão, e ela atenua o retorno anormal medido.

Quinta, e esta é nova: o corpus da CVM começa em janeiro de 2018 por DECISÃO DE
DESENHO, não por limite da fonte. Eu verifiquei: os arquivos de 2016 e 2017 existem
no portal, com a mesma estrutura, e os recibos de hora oficial funcionam para eles.
A razão do corte é a janela de estimação de 120 pregões, que exige a base de preços
desde junho de 2017. Fica registrado como extensão possível.

Sexta, a simulação em reais é ilustrativa: sem custo nenhum, e com acerto perto de
cara-ou-coroa o resultado em reais é em boa parte sorte.

E no rodapé, um erro que nós mesmos encontramos e corrigimos: a coluna de retorno é
logarítmica e dois scripts a compunham por multiplicação. Corrigido, os valores em
reais SUBIRAM, e nenhuma conclusão qualitativa mudou.
""")
    feito.append("49 · Limitações — simplificado e com as duas que faltavam")

    # ── 50 + 51 · fundidos ────────────────────────────────────────────────
    s = slide_de(prs, "Contribuições consolidadas")
    limpa(s)
    poe_titulo(s, "Mensagem central e contribuições")
    imagem(s, "fig50_mensagem_central.png", top=1.46, larg=11.90)
    notas(s, """
Este é o slide de fecho, e ele responde de uma vez às duas perguntas que a banca
vai fazer: o que a pesquisa achou, e o que fica dela.

À esquerda, o que foi CONFIRMADO. A magnitude: o Fato Relevante sacode 1,325 vez um
dia comum, com dezesseis mil eventos e p de 1,2 por dez elevado a menos cinquenta e
três. A volatilidade sobe 18,22% e o volume 36,42%. O efeito vive na cauda — a
mediana é 0,967, abaixo de um dia comum, e o percentil 99 é 7,71. E o sentimento
antecede a volatilidade, por Granger, pesando mais nos piores dias.

À direita, o que foi REFUTADO. A direção diária, testada em 132 configurações, sem
nenhuma sobrevivente à correção de Bonferroni. O FinBERT melhorando em cinco de dez
papéis, que é o padrão de uma moeda. As quatro tentativas de concentrar o sinal,
todas negativas. E a PETR4 perdendo do próprio palpite fixo.

Embaixo, as cinco contribuições, e eu as separo por natureza: a 1 é de artefato, a
2 é de método e virou artigo, a 3 é de medida, a 4 é de rigor, e a 5 é de critério
prático.

E a frase de fecho: para a PETR4 e para os dez maiores papéis do Ibovespa, o texto
é um RADAR DE RISCO, não uma bússola de direção. A primeira metade sustenta a tese;
a segunda delimita o seu alcance. Uma dissertação que afirmasse apenas a primeira
seria mais vendável e menos verdadeira.
""")
    feito.append("50 · Mensagem central — slides 50 e 51 fundidos numa figura")

    if apaga_slide(prs, "Mensagem central"):
        feito.append("51 · Mensagem central — removido (fundido no 50)")


    # ── correcoes pontuais em slides herdados de julho ────────────────────
    #  Encontradas pela varredura: o texto media mais alto que a caixa e
    #  invadia o elemento de baixo. Nao sao pedidos do mestrando, mas sao
    #  defeitos visiveis em tela.
    s = slide_de(prs, "Lacunas da Literatura")
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip() == "ARQUITETURA (DATA FUSION)":
            sh.width = Inches(3.95)          # cabia em duas linhas; agora em uma
            for pa in sh.text_frame.paragraphs:
                for r in pa.runs:
                    r.font.size = Pt(12.5)
    feito.append("16 · Lacunas — rótulo 'ARQUITETURA' deixou de invadir o texto")

    s = slide_de(prs, "Fusão de Dados e Predição da Direção")
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip().startswith("Data Fusion = juntar"):
            sh.top = Inches(6.16)
            sh.height = Inches(0.80)
            for pa in sh.text_frame.paragraphs:
                for r in pa.runs:
                    r.font.size = Pt(10.5)
    feito.append("59 · Fusão de Dados (reserva) — legenda deixou de invadir o rodapé")

    # ── escopo nos slides que ainda nao declaravam ────────────────────────
    s = slide_de(prs, "O que mudou desde julho")
    escopo(s, "Papéis: a coluna de julho é só da PETR4; a de novembro cobre 56 "
              "companhias no estudo de evento e dez na modelagem", top=1.22)
    feito.append("27 · O que mudou — escopo das duas colunas declarado")

    # o slide 29 ja traz "Papel: PETR4..." no rodape de fonte; uma caixa
    # extra em 1,46 nao caberia antes da tabela, que comeca em 1,65.
    s = slide_de(prs, "Experimentos e Resultados: Direção")
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip().startswith("Fonte:"):
            for pa in sh.text_frame.paragraphs:
                for r in pa.runs:
                    if r.text.strip().startswith("Papel:"):
                        r.font.bold = True
                        r.font.color.rgb = VINHO
    feito.append("29 · Resultados: Direção — escopo realçado no rodapé")


    #  slide 5 — o rotulo do choque geopolitico transbordava a sua propria
    #  caixa arredondada: o texto precisa de 1,05 pol e a caixa tinha 0,66.
    #  Nao foi pedido, mas e um defeito visivel em tela.
    s = slide_de(prs, "Choque Informacional: Geopolítica e a Volatilidade da PETR4")
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip().startswith("28/02 (sáb)"):
            sh.top = Inches(2.22)
            sh.height = Inches(1.10)
    feito.append("5 · Choque informacional — rótulo deixou de transbordar a caixa")

    # ── gravacao ──────────────────────────────────────────────────────────
    depois = len(prs.slides._sldIdLst)
    prs.save(str(SAIDA))
    print(f"  deck lido:   {ORIG.name}  ({antes} slides)")
    print(f"  deck gravado: {SAIDA.name}  ({depois} slides)\n")
    for f in feito:
        print("  · " + f)
    print(f"\n  {len(feito)} alterações aplicadas.")


if __name__ == "__main__":
    main()
