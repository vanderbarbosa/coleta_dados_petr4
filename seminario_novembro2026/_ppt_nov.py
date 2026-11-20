# -*- coding: utf-8 -*-
# ==============================================================================
#  _ppt_nov.py — Gera a apresentacao do Seminario de novembro/2026 a partir da
#  apresentacao do seminario de julho/2026, preservando a estrutura e
#  acrescentando: a evolucao da pesquisa, os resultados dos experimentos, as
#  conclusoes e o cronograma com a defesa prevista para marco/2027.
#
#  SO usa numeros REAIS, lidos dos JSON de resultado em CVM/dados/. Nenhum
#  numero e digitado aqui a nao sao os que vem desses arquivos ou das
#  memorias do projeto com fonte declarada.
#
#  Uso: python _ppt_nov.py
#  Nao sobrescreve o original de julho.
# ==============================================================================
import json
from pathlib import Path

from pptx import Presentation
from pptx.util import Pt, Inches, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_AUTO_SIZE, MSO_ANCHOR, PP_ALIGN

import _ppt as H   # toolkit do deck de julho (duplicate_slide, fill_definitions, ...)
from _escopo import curto_de

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
DADOS = RAIZ / "CVM" / "dados"

VINHO = RGBColor(0x81, 0x05, 0x39)
CINZA = RGBColor(0x60, 0x60, 0x60)
CORPO = RGBColor(0x30, 0x30, 0x30)
VERDE = RGBColor(0x1A, 0x7F, 0x37)
VERM = RGBColor(0xB4, 0x23, 0x18)

SRC = RAIZ / "seminario_julho2026" / "Apresentacao_Seminario_Julho2026_v2.pptx"
OUT = AQUI / "Apresentacao_Seminario_Novembro2026.pptx"

prs = Presentation(str(SRC))


# ── dados reais ─────────────────────────────────────────────────────────────
def jload(nome):
    return json.loads((DADOS / nome).read_text(encoding="utf-8"))


A1 = jload("numeros_artigo1.json")            # Artigo 1 — 56 papeis, hora oficial
EV = jload("estudo_evento_resultado.json")    # estudo de evento, 16.437 eventos
MOV = jload("quanto_a_noticia_move.json")     # quanto a noticia move (PETR4)
TOP = jload("comparativo_top10_acoes.json")   # direcao nos 10 papeis
PGX = jload("prophet_vs_garch_svm_xgboost.json")
SIM = jload("simulacao_reais_por_investidor.json")
PAN = jload("retorno_anormal_e_painel.json")  # retorno anormal + painel
REX = jload("reexecucao_alvo_anormal.json")
PER = jload("periodo_teste.json")             # janela de teste derivada do split
FOCO = jload("petr4_em_foco.json")            # o ativo central ao lado de cada agregado

TICKERS = list(PGX["papeis"].keys())


def dbr(iso):
    return "/".join(reversed(iso.split("-")))


JANELA = f"{dbr(PER['teste']['inicio'])} a {dbr(PER['teste']['fim'])}"
N_TESTE = PER["teste"]["pregoes"]
ANOS = str(PER["teste"]["anos"]).replace(".", ",")


def num(x, c=1):
    """Numero no formato brasileiro."""
    return f"{x:,.{c}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def pc(x, c=1, sinal=False):
    s = "+" if (sinal and x > 0) else ("−" if x < 0 else "")
    return f"{s}{num(abs(x), c)}%"


_SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def pval(p):
    """Valor-p em notacao legivel para slide, com expoente sobrescrito."""
    if p >= 0.001:
        return f"p = {num(p, 3)}"
    e = 0
    v = p
    while v < 1:
        v *= 10
        e += 1
    return f"p = {num(v, 1)}×10⁻{str(e).translate(_SUP)}"


def pp(x, c=2):
    """Pontos percentuais — NAO e porcentagem: e a diferenca entre duas taxas."""
    s = "+" if x > 0 else ("−" if x < 0 else "")
    return f"{s}{num(abs(x), c)} pp"


# ── helpers de formatacao (mesmo padrao do deck de julho) ───────────────────
def fmt_titulo(slide, size=32):
    t = H.find_title(slide)
    if t is None:
        return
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


def normaliza_corpo(tb, cor=CORPO):
    tf = tb.text_frame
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
                r.font.color.rgb = cor


# Slide-molde: add_tabela e novo_conteudo duplicam um slide existente para
# herdar o leiaute. No deck completo e "Perguntas de Pesquisa"; num deck
# aparado a mao esse slide pode nao existir, e entao quem chama troca este
# valor por um titulo que exista ali.
MOLDE = "Perguntas de Pesquisa"


def idx_molde():
    i = H.slide_index_by_text(prs, MOLDE)
    if i < 0:
        raise SystemExit(f"slide-molde nao encontrado no deck: {MOLDE!r}")
    return i


def idx_titulo(txt):
    """Indice do slide cujo TITULO e exatamente `txt`.

    Necessario porque varios titulos novos aparecem tambem na agenda (slide 2):
    uma busca por substring acharia a agenda e os slides iriam para o inicio do
    deck. -1 se nao houver.
    """
    for i, s in enumerate(prs.slides):
        if H.title_text(s).strip() == txt.strip():
            return i
    return -1


def resolve_idx(ref):
    """Resolve uma ancora: primeiro por titulo exato, depois por substring."""
    i = idx_titulo(ref)
    return i if i >= 0 else H.slide_index_by_text(prs, ref)


def move_after(moving_idx, anchor_sub):
    lst = prs.slides._sldIdLst
    ids = list(lst)
    el = ids[moving_idx]
    lst.remove(el)
    a = resolve_idx(anchor_sub)
    if a < 0:
        raise SystemExit(f"ancora nao encontrada: {anchor_sub!r}")
    anchor_el = list(lst)[a]
    pos = list(lst).index(anchor_el) + 1
    lst.insert(pos, el)


def nota_rodape(slide, texto, top=6.75):
    tb = slide.shapes.add_textbox(Inches(0.9), Inches(top), Inches(11.5), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = texto
    r.font.size = Pt(11)
    r.font.italic = True
    r.font.color.rgb = CINZA
    return tb


def novo_conteudo(titulo, blocos, depois_de, nota=None, **kw):
    """Slide de topicos no padrao 'rotulo em negrito + descricao'."""
    slide = H.duplicate_slide(prs, idx_molde())
    title = H.clear_body(slide)
    H.set_title_text(title, titulo)
    fmt_titulo(slide, kw.pop("size_titulo", 32))
    tb = slide.shapes.add_textbox(Inches(0.9), Inches(1.7), Inches(11.5), Inches(4.9))
    H.fill_definitions(tb.text_frame, blocos, **kw)
    normaliza_corpo(tb)
    if nota:
        nota_rodape(slide, nota)
    move_after(list(prs.slides).index(slide), depois_de)
    return slide


def faixa_escopo(slide, esc, top=1.32):
    """Diz, no proprio slide, A QUE PAPEL OU PAPEIS os numeros se referem.

    Um slide e visto sozinho na tela: sem esta faixa, a plateia nao tem como
    saber se a tabela e da PETR4, dos dez papeis ou das 54 companhias da CVM.
    `esc="META"` e a unica forma de omitir, e declara de proposito que o slide
    nao traz dado de papel nenhum (cronograma, agenda, roteiro).
    """
    texto = curto_de(esc)
    if not texto:
        return None
    # 1,32 e o piso seguro: um titulo de 32pt que quebra em DUAS linhas termina
    # por volta de 1,29, e o bloco "Como ler" comeca em 1,62.
    tb = slide.shapes.add_textbox(Inches(0.9), Inches(top), Inches(11.5), Inches(0.24))
    tf = tb.text_frame
    tf.word_wrap = True
    r = tf.paragraphs[0].add_run()
    r.text = texto
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.italic = True
    r.font.color.rgb = VINHO
    return tb


def marca_escopo(slide, esc):
    """Estampa o escopo num slide QUE JA EXISTE, sem saber o seu leiaute.

    Serve para os slides herdados do deck de julho, cujo conteudo nao foi
    montado aqui: calcula o espaco livre no pe do slide e, se nao houver,
    acrescenta o escopo como paragrafo da caixa de texto mais baixa — que e
    justamente a da fonte, onde o escopo deve mesmo ficar.
    """
    texto = curto_de(esc)
    if not texto:
        return None
    ALTURA_SLIDE = 7.5
    fundo = 0.0
    mais_baixa = None
    for sh in slide.shapes:
        if sh.top is None or sh.height is None:
            continue
        # Inches(x) CONSTROI um comprimento de x polegadas; sh.top ja vem em
        # EMU. Inches(sh.top) dava 914.400 polegadas e o calculo de espaco
        # livre nunca encontrava folga — a linha caia sempre colada na caixa
        # mais baixa. Emu(x).inches e a conversao correta.
        base = Emu(sh.top).inches + Emu(sh.height).inches
        if base > fundo:
            fundo = base
        if sh.has_text_frame and (mais_baixa is None
                                  or Emu(sh.top).inches > Emu(mais_baixa.top).inches):
            mais_baixa = sh
    if ALTURA_SLIDE - fundo >= 0.34:
        tb = slide.shapes.add_textbox(Inches(0.9), Inches(fundo + 0.04),
                                      Inches(11.5), Inches(0.30))
        par = tb.text_frame.paragraphs[0]
        tb.text_frame.word_wrap = True
    elif mais_baixa is not None:
        par = mais_baixa.text_frame.add_paragraph()
    else:
        return None
    r = par.add_run()
    r.text = texto
    r.font.size = Pt(11)
    r.font.bold = True
    r.font.italic = True
    r.font.color.rgb = VINHO
    return par


def marca_escopo_por_titulo(titulo, esc):
    i = idx_titulo(titulo)
    if i < 0:
        i = H.slide_index_by_text(prs, titulo)
    if i < 0:
        raise SystemExit(f"marca_escopo_por_titulo: slide nao encontrado: {titulo!r}")
    return marca_escopo(prs.slides[i], esc)


def add_tabela(titulo, como_ler, cabecalho, linhas, depois_de, esc, larguras=None,
               nota=None, destaque=None, top_tab=2.75, alt_tab=3.7, sz=13,
               size_titulo=32):
    """Slide com tabela nativa. `destaque` = indices (1-based) de linhas em negrito."""
    slide = H.duplicate_slide(prs, idx_molde())
    title = H.clear_body(slide)
    H.set_title_text(title, titulo)
    fmt_titulo(slide, size_titulo)
    faixa_escopo(slide, esc)
    if como_ler:
        tb = slide.shapes.add_textbox(Inches(0.9), Inches(1.62), Inches(11.5), Inches(1.0))
        H.fill_definitions(tb.text_frame, [("Como ler", como_ler)],
                           sz_label=15, sz_desc=14, space=4)
        normaliza_corpo(tb)
    nr, nc = len(linhas) + 1, len(cabecalho)
    larg_total = sum(larguras) if larguras else 10.9
    left = (13.33 - larg_total) / 2
    gt = slide.shapes.add_table(nr, nc, Inches(left), Inches(top_tab),
                                Inches(larg_total), Inches(alt_tab)).table
    if larguras:
        for j, wv in enumerate(larguras):
            gt.columns[j].width = Inches(wv)
    for j, h in enumerate(cabecalho):
        c = gt.cell(0, j)
        c.text = str(h)
        for p in c.text_frame.paragraphs:
            for r in p.runs:
                r.font.bold = True
                r.font.size = Pt(sz + 1)
    marca = set(destaque or [])
    for i, linha in enumerate(linhas, start=1):
        for j, v in enumerate(linha):
            c = gt.cell(i, j)
            c.text = str(v)
            for p in c.text_frame.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(sz)
                    r.font.bold = (i in marca)
    if nota:
        nota_rodape(slide, nota)
    move_after(list(prs.slides).index(slide), depois_de)
    return slide


def add_divisor(titulo, depois_de):
    """Slide de secao (so o titulo), igual aos divisores do deck de julho.

    A referencia e buscada por TITULO exato: usar substring pegaria a agenda, e
    um titulo ja renomeado devolveria -1, duplicando o ultimo slide do deck.
    """
    ref = idx_titulo("Fundamentação Teórica")
    if ref < 0:
        raise SystemExit("slide de referencia para divisor nao encontrado")
    slide = H.duplicate_slide(prs, ref)
    title = H.clear_body(slide)
    H.set_title_text(title, titulo)
    fmt_titulo(slide, 40)
    move_after(list(prs.slides).index(slide), depois_de)
    return slide


def faixa_destaque(slide, rotulo, texto, top=5.42, altura=1.08,
                   fundo="FBF2F6", borda=VINHO, sz_rotulo=15, sz_texto=17):
    """Faixa com borda, no pe do slide, para a frase que a plateia deve levar.

    Quatro paragrafos de mesmo peso nao tem hierarquia: o olho nao sabe onde
    pousar. A faixa cria o ponto de pouso — e e o que faltava nos slides de
    contextualizacao, que eram quatro blocos iguais ocupando cinco polegadas.
    """
    cx = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.9), Inches(top),
                                Inches(11.5), Inches(altura))
    cx.fill.solid()
    cx.fill.fore_color.rgb = RGBColor.from_string(fundo)
    cx.line.color.rgb = borda
    cx.line.width = Pt(1.5)
    cx.shadow.inherit = False
    tf = cx.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.22)
    tf.margin_top = tf.margin_bottom = Inches(0.1)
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
    # o texto aceita **negrito**, como o resto do projeto
    for i, pedaco in enumerate(texto.split("**")):
        if not pedaco:
            continue
        r = p.add_run()
        r.text = pedaco
        r.font.size = Pt(sz_texto)
        r.font.bold = (i % 2 == 1)
        r.font.color.rgb = CORPO
    return cx


def troca_corpo(sub_titulo, blocos, novo_titulo=None, nota=None,
                top_corpo=1.7, alt_corpo=4.9, **kw):
    """Reescreve o corpo de um slide que JA existe no deck de julho."""
    i = H.slide_index_by_text(prs, sub_titulo)
    if i < 0:
        raise SystemExit(f"slide nao encontrado: {sub_titulo!r}")
    slide = prs.slides[i]
    title = H.clear_body(slide)
    if novo_titulo:
        H.set_title_text(title, novo_titulo)
    fmt_titulo(slide, kw.pop("size_titulo", 32))
    tb = slide.shapes.add_textbox(Inches(0.9), Inches(top_corpo), Inches(11.5),
                                  Inches(alt_corpo))
    H.fill_definitions(tb.text_frame, blocos, **kw)
    normaliza_corpo(tb)
    if nota:
        nota_rodape(slide, nota)
    return slide
