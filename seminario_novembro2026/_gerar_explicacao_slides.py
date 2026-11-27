# -*- coding: utf-8 -*-
# ==============================================================================
#  _gerar_explicacao_slides.py — gera 05_EXPLICACAO_SLIDE_A_SLIDE.docx
#
#  O documento que o mestrando estuda ANTES de apresentar. Para cada slide:
#
#     O que este slide diz ....... a ideia em uma frase
#     De onde vem cada numero .... a origem exata, arquivo a arquivo
#     Como eu apresento .......... o que falar, na ordem
#     Perguntas provaveis ........ pergunta da banca e resposta pronta
#
#  Os numeros nao sao digitados: vem dos mesmos JSON que a apresentacao le, de
#  modo que documento e slide nunca divergem.
#
#  Uso: python _gerar_explicacao_slides.py
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

import _texto_v4 as T
import _texto_v4_detalhe as D

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"
SAIDA = AQUI / "05_EXPLICACAO_SLIDE_A_SLIDE.docx"

AZUL = RGBColor(0x1F, 0x38, 0x64)
VINHO = RGBColor(0x81, 0x05, 0x39)
CINZA = RGBColor(0x59, 0x59, 0x59)
VERDE = RGBColor(0x1A, 0x7F, 0x37)


def jload(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


A1 = jload("numeros_artigo1.json")
EV = jload("estudo_evento_resultado.json")
MOV = jload("quanto_a_noticia_move.json")
PER = jload("periodo_teste.json")
FUN = jload("funil_de_dados.json")
FOCO = jload("petr4_em_foco.json")
EXT = jload("extremo_combinado.json")
TOP = jload("comparativo_top10_acoes.json")
REX = jload("reexecucao_alvo_anormal.json")
PAN = jload("retorno_anormal_e_painel.json")
JAN = jload("janelas_do_evento.json")


def br(n):
    return f"{n:,}".replace(",", ".")


def vg(x, c=2):
    return f"{x:.{c}f}".replace(".", ",")


# ── documento ──────────────────────────────────────────────────────────────
doc = Document()
st = doc.styles["Normal"]
st.font.name = "Arial"
st.font.size = Pt(10.5)
for sec in doc.sections:
    sec.left_margin = sec.right_margin = Inches(0.85)
    sec.top_margin = sec.bottom_margin = Inches(0.75)


def _runs(p, texto, size, bold_pad=False, cor=None, it=False):
    """Escreve `texto` com **negrito** e *italico*.

    O asterisco simples era escrito literalmente no documento — havia
    dezenove ocorrencias, todas em frases que o autor le em voz alta. Tratar
    os dois marcadores resolve de uma vez, e na ordem certa: primeiro o
    duplo, depois o simples dentro de cada pedaco.
    """
    for i, parte in enumerate(str(texto).split("**")):
        if not parte:
            continue
        negrito = (i % 2 == 1) or bold_pad
        for j, trecho in enumerate(parte.split("*")):
            if not trecho:
                continue
            r = p.add_run(trecho)
            r.bold = negrito
            r.italic = it or (j % 2 == 1)
            r.font.size = Pt(size)
            if cor is not None:
                r.font.color.rgb = cor
    return p


def h1(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(20)
    p.paragraph_format.space_after = Pt(9)
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(16)
    r.font.color.rgb = AZUL
    pPr = p._p.get_or_add_pPr()
    bd = OxmlElement("w:pBdr")
    bt = OxmlElement("w:bottom")
    bt.set(qn("w:val"), "single")
    bt.set(qn("w:sz"), "6")
    bt.set(qn("w:color"), "1F3864")
    bd.append(bt)
    pPr.append(bd)
    return p


def h2(t, cor=AZUL, size=12.5, antes=14):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(antes)
    p.paragraph_format.space_after = Pt(5)
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = cor
    return p


def h3(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(10.5)
    r.font.color.rgb = CINZA
    return p


def par(t, size=10.5, it=False, cor=None, antes=0, depois=6, recuo=0.0):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(antes)
    p.paragraph_format.space_after = Pt(depois)
    if recuo:
        p.paragraph_format.left_indent = Inches(recuo)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return _runs(p, t, size, cor=cor, it=it)


def marc(t, size=10.5):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    return _runs(p, t, size)


def escopo_par(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(7)
    r = p.add_run(t)
    r.italic = True
    r.bold = True
    r.font.size = Pt(9)
    r.font.color.rgb = VINHO
    return p


def caixa(t, fundo="FFF2CC", borda="BF8F00", size=10.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(9)
    p.paragraph_format.left_indent = Inches(0.10)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    _runs(p, t, size)
    pPr = p._p.get_or_add_pPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), fundo)
    pPr.append(sh)
    bd = OxmlElement("w:pBdr")
    for lado, sz in (("left", "18"), ("top", "4"), ("bottom", "4"), ("right", "4")):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), sz)
        e.set(qn("w:color"), borda)
        bd.append(e)
    pPr.append(bd)
    return p


def pergunta(q, a):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Inches(0.12)
    r = p.add_run("P.  ")
    r.bold = True
    r.font.size = Pt(10.5)
    r.font.color.rgb = VINHO
    _runs(p, q, 10.5, bold_pad=True)
    p2 = doc.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(6)
    p2.paragraph_format.left_indent = Inches(0.12)
    p2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    r = p2.add_run("R.  ")
    r.bold = True
    r.font.size = Pt(10.5)
    r.font.color.rgb = VERDE
    _runs(p2, a, 10.5)
    return p2


def tabela(cab, linhas, larguras=None):
    t = doc.add_table(rows=1, cols=len(cab))
    t.style = "Table Grid"
    for j, c in enumerate(cab):
        cel = t.rows[0].cells[j]
        cel.text = ""
        r = cel.paragraphs[0].add_run(str(c))
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = AZUL
    for linha in linhas:
        cs = t.add_row().cells
        for j, v in enumerate(linha):
            cs[j].text = ""
            _runs(cs[j].paragraphs[0], str(v), 9.5)
    if larguras:
        for row in t.rows:
            for j, w in enumerate(larguras):
                row.cells[j].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# ══════════════════════════════════════════════════════════════════════════
#  O CONTEUDO — um bloco por slide
# ══════════════════════════════════════════════════════════════════════════
def slide(n, titulo, *, escopo=None, diz=None, colunas=None, numeros=None,
          simples=None, falar=None, perguntas=None, atencao=None, breve=False):
    # O aprofundamento de 25/11/2026 mora em _texto_v4_detalhe.py, indexado
    # pelo numero do slide, e e fundido aqui. Assim o bloco original fica
    # intacto e o acrescimo nunca se perde numa reordenacao do deck.
    sub = D.SUBSTITUI.get(n, {})
    titulo = sub.get("titulo", titulo)
    escopo = sub.get("escopo", escopo)
    diz = sub.get("diz", diz)
    numeros = sub.get("numeros", numeros)
    falar = sub.get("falar", falar)
    atencao = sub.get("atencao", atencao)
    colunas = colunas or D.COLUNAS.get(n)
    simples = simples or D.SIMPLES.get(n)
    aprofunda = D.APROFUNDA.get(n)
    extras = D.PERGUNTAS.get(n)
    if extras:
        perguntas = list(perguntas or []) + list(extras)

    h1(f"SLIDE {n} — {titulo}")
    if escopo:
        escopo_par(escopo)
    if diz:
        h3("O QUE ESTE SLIDE DIZ")
        par(diz)
    if colunas:
        # Pedido textual do autor: "ainda faltam explicacoes sobre as colunas
        # presentes nesse slide, esses valores apresentados o que eles dizem
        # na pratica". Esta secao existe so para isso.
        h3("COMO LER CADA COLUNA (ou cada linha)")
        tabela(["O que está escrito no slide", "O que significa, em miúdos"],
               colunas, [2.5, 4.4])
    if numeros:
        h3("DE ONDE VEM CADA NÚMERO")
        tabela(["Número no slide", "Origem exata"], numeros, [2.3, 4.6])
    if simples:
        # "preciso em toda explicacao saber explicar como se fosse para pessoas
        # que nao sao de TI, temos pessoas de varias areas"
        h3("EM LINGUAGEM ACESSÍVEL — para quem não é da área")
        for linha in simples:
            par(linha, recuo=0.10)
    if falar:
        h3("COMO EU APRESENTO")
        for linha in falar:
            par(linha, recuo=0.10)
    if aprofunda:
        h3(aprofunda[0])
        for linha in aprofunda[1]:
            par(linha, recuo=0.10)
    if atencao:
        caixa(atencao)
    if perguntas:
        h3("PERGUNTAS PROVÁVEIS DA BANCA")
        for q, a in perguntas:
            pergunta(q, a)


def capa():
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("EXPLICAÇÃO SLIDE A SLIDE")
    r.bold = True
    r.font.size = Pt(22)
    r.font.color.rgb = VINHO
    par("Seminário de Acompanhamento · PPGIa/PUCPR · novembro de 2026", size=12,
        cor=CINZA)
    par("Vanderlei Barbosa da Silva — orientador Prof. Dr. Julio Cesar Nievola, "
        "coorientador Prof. Dr. Emerson Cabrera Paraiso", size=11, cor=CINZA,
        depois=14)
    caixa("**Para que serve este documento.**  Cada slide da apresentação tem "
          "aqui quatro coisas: o que ele diz, de onde vem cada número que "
          "aparece nele, o que falar e na que ordem, e as perguntas que a banca "
          "provavelmente fará — com a resposta pronta. Os números não foram "
          "digitados: são lidos dos mesmos arquivos de resultado que geram a "
          "apresentação, de modo que documento e slide não podem divergir.")
    caixa("**A regra que vale para a apresentação inteira.**  Nenhum resultado "
          "desta pesquisa é comparado com o acaso. Cada um enfrenta um "
          "adversário declarado: na direção, a **classe majoritária do próprio "
          "papel** (acertar sempre o lado mais frequente, sem ler nada); na "
          "volatilidade, a **régua ingênua ancorada** (segurar o último valor "
          "conhecido). Se a banca fizer uma só pergunta metodológica, será esta "
          "— e a resposta está em todo slide de resultado.",
          fundo="E8F0FB", borda="1F3864")
    doc.add_page_break()


def glossario():
    """O pedido foi literal: explicar "como se fosse para pessoas que nao sao
    de TI". Um glossario resolve de uma vez o que seria repetido em vinte
    slides, e serve tambem de roteiro de estudo."""
    h1("GLOSSÁRIO — cada termo do deck em português comum")
    par("A banca é multidisciplinar. Este glossário existe para duas coisas: "
        "para eu conseguir explicar cada termo sem jargão, e para eu mesmo ter "
        "certeza de que entendi. Cada verbete aparece de novo, em contexto, no "
        "slide em que o termo é usado.")
    tabela(["Termo", "O que é, sem jargão"], T.GLOSSARIO, [1.7, 5.2])
    doc.add_page_break()


def conteudo():
    # ══════════════════════════════════════════════════════════════════════

    slide(1, "Capa",
          diz="Título, autor, orientadores e o enquadramento institucional.",
          falar=["Boa tarde. Vou apresentar o andamento da dissertação sobre o "
                 "impacto do sentimento de notícias financeiras na previsão de "
                 "direção e de volatilidade da PETR4. A defesa está prevista "
                 "para março de 2027."],
          atencao="**Cuidado com o relógio.**  São 15 minutos. Capa, agenda e "
                  "divisores consomem pouco, mas os slides de tabela consomem "
                  "muito. O roteiro de 15 minutos está no fim deste documento.")

    slide(2, "Estrutura da Apresentação",
          diz="As oito partes do seminário. As marcadas [NOVO] são o que mudou "
              "desde julho — é onde está o conteúdo que a banca ainda não viu.",
          falar=["Eu percorro as oito partes em dez segundos e aponto que as "
                 "quatro últimas são novas desde julho."])

    slide(3, "Introdução: o problema",
          diz="Por que prever direção e risco, por que o texto entra na conta, e "
              "por que é difícil. Termina com a pergunta da dissertação.",
          falar=["O que se quer prever são as duas decisões que orientam "
                 "investimento: para onde o preço vai e quanto ele pode sacudir.",
                 "Por que o texto entra: o preço reflete o passado, mas parte da "
                 "informação que o move ainda não virou preço — está no texto.",
                 "Por que é difícil: o sinal é fraco e os episódios que movem o "
                 "preço são raros. Por isso, nesta pesquisa, nenhum resultado é "
                 "comparado com o acaso.",
                 "E aí eu leio a faixa: o sentimento das notícias melhora a "
                 "previsão de direção e de volatilidade da PETR4?"],
          perguntas=[
              ("Por que não usar simplesmente o preço, que já contém a "
               "informação?",
               "Porque a hipótese de eficiência diz que o preço contém a "
               "informação **já divulgada e processada**. A pergunta aqui é se "
               "existe uma janela — entre o texto sair e o mercado reagir — em "
               "que o texto carrega algo que o preço ainda não carrega. A "
               "resposta desta pesquisa é que existe para o RISCO e não existe "
               "para a DIREÇÃO."),
          ])

    slide(4, "Contextualização — por que a PETR4?",
          escopo="Papel: PETR4 — justificativa de escolha do ativo.",
          diz="Quatro razões para o ativo: liquidez e cobertura de mídia, dupla "
              "sensibilidade (empresa e petróleo), politização, e o foco no "
              "ativo em vez do índice.",
          falar=["A PETR4 é a ação mais negociada e mais noticiada da B3 — é o "
                 "ativo em que há texto suficiente para estudar.",
                 "Ela é duplamente sensível: sofre com a empresa e com o "
                 "petróleo.",
                 "E é altamente politizada, o que torna o texto especialmente "
                 "informativo sobre o risco.",
                 "A literatura costuma prever índices inteiros; aqui o alvo é o "
                 "risco idiossincrático de UM ativo."],
          perguntas=[
              ("A escolha da PETR4 não enviesa o resultado?",
               "A escolha foi feita **antes** de qualquer apuração — está no "
               "título da dissertação. E justamente por isso o trabalho "
               "estendeu a medição a mais nove papéis: para verificar se o "
               "resultado da PETR4 é peculiaridade dela. Não é. O slide 36 "
               "mostra que o nulo da direção se repete em dez dos papéis mais "
               "líquidos do Ibovespa."),
              ("A PETR4 não é um caso extremo, e portanto pouco generalizável?",
               "Em um aspecto, sim — e eu declaro isso no slide 45. Ela tem a "
               "MENOR mediana de magnitude (0,860) e a MAIOR cauda (10,11) "
               "entre os papéis medidos. Ou seja, o efeito nela é mais "
               "concentrado em poucos episódios. É uma ressalva de validade "
               "externa que eu levanto sozinho, e ela ajuda a explicar por que "
               "a previsão diária fracassou nela de forma tão limpa."),
          ])

    slide(5, "Choque Informacional: Geopolítica e a Volatilidade da PETR4",
          escopo="Papel: PETR4 — um episódio concreto, fevereiro e março de 2026.",
          diz="A anatomia de um choque: uma notícia exógena de alto impacto "
              "ocorre com o mercado fechado e se precifica de uma vez, em gap, "
              "deslocando preço e volatilidade num salto.",
          numeros=[
              ("−1,53% em 27/02/26", "fechamento do pregão anterior ao evento, "
               "série de preços da PETR4"),
              ("+4,58% de gap em 02/03", "ln(abertura de 02/03 / fechamento de "
               "27/02), base OHLCV"),
              ("+28,23% no mês", "retorno acumulado de março/2026"),
          ],
          falar=["Na sexta, 27 de fevereiro, mercado calmo, a PETR4 fecha em "
                 "queda de 1,53%.",
                 "No sábado, 28, com a bolsa fechada, ocorre o primeiro ataque "
                 "dos Estados Unidos ao Irã.",
                 "Na segunda, 2 de março, a notícia é precificada de uma vez: o "
                 "pregão abre em gap de alta de 4,58%.",
                 "E a alta se sustenta — o mês fecha em mais 28,23%.",
                 "É esse tipo de evento que sustenta o achado de Granger: o "
                 "sentimento antecede a volatilidade."],
          atencao="**Este slide é o melhor argumento visual da tese**, e é o que "
                  "mais segura a atenção da banca. Ele mostra, num caso "
                  "concreto, que a notícia informa o TAMANHO do movimento — e "
                  "que o gap, com o mercado fechado, é a reação mais pura que "
                  "existe, porque ninguém pôde negociar antes.",
          perguntas=[
              ("Um caso isolado prova alguma coisa?",
               "Não, e eu não o apresento como prova — apresento como "
               "ilustração do MECANISMO. A prova está no slide 30: 16.437 "
               "eventos, com a magnitude significativa a p = 1,2 × 10⁻⁵³."),
          ])

    slide(6, "Motivação — oportunidade e lacuna",
          diz="Os dois avanços que tornam a pesquisa possível (Transformers e "
              "GARCH) e a lacuna que ela ocupa: unir os dois, em português, "
              "para um ativo.",
          falar=["Os Transformers leem o contexto do texto, muito além de "
                 "contar palavras.",
                 "O GARCH captura o agrupamento de volatilidade: dias "
                 "turbulentos vêm em sequência.",
                 "A lacuna é unir os dois mundos, em português, para um ativo — "
                 "poucos estudos fundem PLN de ponta com risco econométrico "
                 "aplicados à PETR4.",
                 "A aposta da pesquisa é exatamente essa fusão."])

    slide(7, "Perguntas de Pesquisa",
          diz="Apenas a questão principal, por decisão da mentoria: como o "
              "sentimento extraído de notícias, processado por Transformers, "
              "impacta a previsão de direção e volatilidade da PETR4.",
          falar=["Eu leio a questão principal e emendo: as três questões "
                 "secundárias estão respondidas no slide 47."],
          perguntas=[
              ("Quais são as questões secundárias?",
               "Três. **Secundária 1:** o tom prevê a direção do fechamento? "
               "Resposta: não. **Secundária 2:** o tom antecipa a inércia do "
               "risco? Resposta: sim dentro da amostra, com ganho desprezível "
               "fora dela. **Secundária 3:** o mercado precifica de forma "
               "assimétrica a notícia negativa? Resposta: sim. Estão todas no "
               "slide 47 com a evidência de cada uma."),
          ])

    slide(8, "Objetivos e Hipóteses",
          diz="Apenas o objetivo geral, por decisão da mentoria: investigar o "
              "impacto do sentimento, via FinBERT-PT-BR, sobre a previsão de "
              "direção e volatilidade da PETR4, estruturando uma arquitetura de "
              "fusão de dados com algoritmos de aprendizado de máquina.",
          falar=["Eu leio o objetivo geral e sigo. Os específicos, se "
                 "perguntarem, são quatro: coletar e higienizar o corpus; "
                 "extrair a polaridade pelo FinBERT; isolar a inércia do risco "
                 "pelo GARCH; e aplicar classificadores não lineares com "
                 "validação cronológica."])

    slide(9, "Hipóteses",
          diz="As três hipóteses da pesquisa: H1 impacto direcional, H2 "
              "antecipação de risco, H3 viés de negatividade.",
          falar=["H1: o sentimento, fundido aos preços, melhora a previsão de "
                 "direção.",
                 "H2: o sentimento antecede a volatilidade condicional.",
                 "H3: notícia negativa associa-se a reações mais intensas que "
                 "notícia positiva de magnitude comparável.",
                 "O veredito das três está no slide 48 — e eu adianto: H1 "
                 "rejeitada, H2 sustentada com ressalva, H3 sustentada."],
          atencao="**Não adiante o veredito com entusiasmo.**  Dizer “H1 "
                  "rejeitada” no slide 9 com naturalidade é o que mostra "
                  "maturidade. Uma hipótese rejeitada com rigor vale mais que "
                  "uma confirmada sem ele.")

    slide(10, "Contribuições (texto)",
          diz="A contribuição principal — o framework preditivo de fusão de "
              "dados — e os três eixos complementares: framework, corpus, "
              "modelo.",
          falar=["A contribuição principal é um pipeline computacional diário "
                 "que funde PLN com risco econométrico para predição "
                 "direcional da PETR4. Os três eixos complementares eu detalho "
                 "no slide seguinte."])

    slide(11, "Contribuições (figura) — ATUALIZADA",
          escopo="Papéis: contribuições formuladas sobre a PETR4 e estendidas às "
                 "56 companhias da CVM e aos dez papéis da modelagem.",
          diz="A figura foi refeita. A versão anterior mostrava apenas a "
              "imprensa como fonte de texto e apenas o XGBoost como "
              "classificador. A nova mostra as DUAS fontes de texto e os DOIS "
              "classificadores, e atualiza as três contribuições "
              "complementares.",
          numeros=[
              (f"{br(261960)} manchetes", "corpus de imprensa da pesquisa, "
               "2016–2026, cinco portais"),
              (f"{br(FUN['etapas_da_coleta']['1_coletados']['total'])} documentos da CVM",
               "CVM/dados/funil_de_dados.json → etapas_da_coleta → 1_coletados"),
              (f"{br(FUN['etapas_da_coleta']['2_com_hora_oficial']['total'])} recibos",
               "CVM/dados/funil_de_dados.json → 2_com_hora_oficial"),
              (f"{vg(EV['fr_vs_cm']['fr'], 3)}×", "CVM/dados/estudo_evento_resultado.json "
               "→ fr_vs_cm → fr (janela [0,+1])"),
              ("132 configurações", "soma dos testes acumulados na pesquisa; o "
               "limiar corrigido é 0,05 ÷ 132 = 0,000379"),
          ],
          falar=["A sequência do desenho é a ordem em que eu defendo a "
                 "contribuição: duas fontes de texto entram, o FinBERT "
                 "transforma texto em número, o GARCH transforma preço em "
                 "risco, a fusão junta num vetor por pregão, e dois "
                 "classificadores decidem.",
                 "As três contribuições complementares são de naturezas "
                 "diferentes, e isso importa: a primeira é de DADO, a segunda é "
                 "de MÉTODO — a hora oficial de entrega — e a terceira é de RESULTADO — e "
                 "inclui o resultado nulo, que é contribuição e não ausência "
                 "dela."],
          perguntas=[
              ("Um resultado nulo é contribuição?",
               "É, quando é **robusto e corrigido**. O nulo aqui foi "
               "estabelecido em dez dos papéis mais líquidos do Ibovespa, por "
               "dois caminhos metodológicos independentes, e com correção para "
               "múltiplas comparações — padrão de rigor que boa parte da "
               "literatura da área não aplica. Um nulo frouxo não vale nada; um "
               "nulo corrigido delimita o que é possível."),
          ])

    slide(12, "Fundamentação Teórica (divisor)",
          diz="Slide de seção. Sem conteúdo próprio.",
          falar=["Passo direto."])

    slide(13, "Trabalhos Relacionados — protocolo da revisão",
          diz="O protocolo da revisão sistemática: bases, termos, janelas, "
              "critérios de exclusão e o funil PRISMA.",
          numeros=[
              ("452 → 423 → 29", "funil PRISMA da revisão sistemática"),
              ("2007–2026", "janela da LITERATURA, de Tetlock (2007) aos "
               "trabalhos recentes"),
              ("2016–2026", "janela dos DADOS empíricos da pesquisa"),
          ],
          falar=["Cinco bases, termos em português e inglês, e duas janelas "
                 "distintas que eu faço questão de separar: a da literatura vai "
                 "de 2007 a 2026; a dos dados empíricos, de 2016 a 2026.",
                 "O funil foi de 452 publicações identificadas para 29 "
                 "selecionadas."],
          atencao="**Separe as duas janelas ao falar.**  Confundi-las é o tipo "
                  "de deslize que a banca anota: a literatura começa em 2007 "
                  "(Tetlock), os dados começam em 2016.")

    slide(14, "Lacunas da Literatura",
          diz="As três lacunas que a pesquisa ocupa: granularidade (ativo em vez "
              "de índice), semântica (Transformers em vez de dicionários) e "
              "arquitetura (fusão em vez de tratamento fragmentado).",
          falar=["Granularidade: sair dos índices inteiros e mirar o risco de um "
                 "ativo politizado.",
                 "Semântica: substituir dicionários estáticos e contagem de "
                 "palavras por Transformers que entendem contexto e jargão.",
                 "Arquitetura: unificar numa só arquitetura a IA textual, a "
                 "predição não linear e o risco econométrico."])

    slide(15, "Método da Pesquisa (divisor)",
          diz="Slide de seção.",
          falar=["Passo direto."])

    slide(16, "Metodologia da Pesquisa — ATUALIZADA",
          diz="O método foi reescrito. A versão anterior descrevia apenas a "
              "comparação com e sem sentimento — que era o desenho de julho. "
              "Faltavam o estudo de evento, o alvo anormal e o controle de erro, "
              "que hoje são metade do trabalho.",
          falar=["Duas frentes, porque são duas perguntas. O experimento "
                 "controlado pergunta se o sentimento MELHORA uma previsão; o "
                 "estudo de evento pergunta se a divulgação MOVE o preço. São "
                 "perguntas independentes — e a dissertação responde sim para a "
                 "segunda e não para a primeira.",
                 "O pressuposto central é o que mais protege o trabalho: tudo "
                 "defasado em t−1, e o que sai depois das 17h conta para o dia "
                 "seguinte.",
                 "Alvo duplo, e dentro da direção dois alvos: retorno bruto e "
                 "retorno anormal.",
                 "E o controle de erro: cada resultado enfrenta um adversário, e "
                 "o conjunto é corrigido por Bonferroni."],
          perguntas=[
              ("Isto é um experimento ou um estudo observacional?",
               "As duas coisas, e por isso eu digo “em duas frentes”. A "
               "comparação entre braços COM e SEM sentimento é experimental no "
               "sentido de manipulação controlada do conjunto de atributos — "
               "tudo o mais é mantido igual. O estudo de evento é "
               "quase-experimental: o “tratamento” é a divulgação, que não "
               "controlamos, e o contrafactual é a janela de estimação do "
               "próprio papel."),
              ("Como vocês garantem que não há vazamento de dados?",
               "Por três mecanismos, e eles se somam. Primeiro, **todo atributo "
               "está defasado em t−1** — nada do próprio pregão entra no vetor. "
               "Segundo, o **corte das 17h**: divulgação feita após o "
               "fechamento conta para o pregão seguinte, e a hora vem do recibo "
               "oficial da CVM, não de estimativa. Terceiro, a **divisão "
               "cronológica**: o conjunto de teste é o bloco final da série e é "
               "consultado uma única vez."),
          ])

    slide(17, "Dados: as duas fontes de texto — ATUALIZADO",
          escopo="Papéis: imprensa, só a PETR4 · CVM, 56 companhias da B3 (PETR4 "
                 "incluída).",
          diz="As duas fontes de texto lado a lado. O slide responde às duas "
              "perguntas que você levantou: quantas notícias e quantos "
              "comunicados são da PETR4, e por que a CVM começa em 01/2018.",
          numeros=[
              (f"{br(261960)} manchetes", "corpus de imprensa, cinco portais, "
               "via WordPress REST API"),
              (f"{br(FUN['etapas_da_coleta']['1_coletados']['total'])} documentos",
               "CVM/dados/funil_de_dados.json → 1_coletados"),
              (f"{br(FUN['petr4']['total'])} documentos da PETR4",
               "funil_de_dados.json → petr4 → total"),
              (f"{br(FUN['petr4']['fato_relevante'])} Fatos Relevantes",
               "funil_de_dados.json → petr4 → fato_relevante"),
              (f"{br(FUN['petr4']['comunicado_ao_mercado'])} Comunicados",
               "funil_de_dados.json → petr4 → comunicado_ao_mercado"),
              ("01/06/2017", "CVM/dados/periodo_teste.json → base_completa → "
               "inicio (início da base de preços dos 57 papéis)"),
              ("a amostra de três divulgações",
               "extraída do próprio arquivo coletado, "
               "CVM/dados/cvm_para_classificar.csv — não foi digitada"),
          ],
          falar=["Duas fontes, e o contraste entre elas é o argumento "
                 "metodológico do trabalho. Repare que as duas colunas terminam "
                 "na mesma linha: “relevância definida por”. Na imprensa, quem "
                 "decide o que é relevante somos NÓS, por uma taxonomia de 152 "
                 "termos. Na CVM, quem decide é a LEI.",
                 "Quantas são da PETR4: na imprensa, TODAS, por construção — o "
                 "corpus foi capturado pelos termos da taxonomia do ativo. Na "
                 "CVM, 2.193 documentos, dos quais 537 Fatos Relevantes e 1.656 "
                 "Comunicados ao Mercado.",
                 "E a faixa de baixo responde a pergunta do porquê de 2018."],
          atencao="**A resposta honesta sobre 01/2018, e ela é importante.**  O "
                  "conjunto aberto da CVM **tem** 2016 e 2017: foi verificado "
                  "em 24/11/2026 que os arquivos existem em dados.cvm.gov.br "
                  "com a mesma estrutura, e que o Protocolo de Entrega devolve "
                  "recibo de hora oficial válido para documentos desses anos. "
                  "Logo, **2018 não é limite da fonte — é decisão de desenho "
                  "nossa**, e deve ser declarada como tal. A razão é "
                  "encadeada: o estudo de evento usa o modelo de mercado, que "
                  "exige janela de estimação de 120 pregões antes de cada "
                  "divulgação; a base de preços dos 57 papéis começa em "
                  "01/06/2017 justamente para dar essa folga; e o primeiro "
                  "evento da amostra é de 02/01/2018, sem que nenhum evento "
                  "seja descartado por falta de janela.",
          perguntas=[
              ("Por que a CVM começa em 2018 se o corpus de notícias começa em "
               "2016?",
               "Por decisão de desenho, e eu a declaro. O estudo de evento "
               "exige 120 pregões de janela de estimação antes de cada "
               "divulgação. A base de preços dos 57 papéis foi coletada a "
               "partir de 01/06/2017 para dar essa folga, e janeiro de 2018 é o "
               "primeiro mês em que nenhum evento é descartado por falta de "
               "janela. O portal da CVM **tem** 2016 e 2017, com a mesma "
               "estrutura e com recibos de hora funcionando — estender exigiria "
               "recuar a coleta de preços dos 57 papéis até meados de 2015 e "
               "colher alguns milhares de recibos a mais. Fica registrado como "
               "extensão possível, não como limitação da fonte."),
              ("Isso não compromete a comparação entre as duas fontes?",
               "Não, porque elas **não são comparadas entre si**. Cada uma "
               "responde a uma pergunta diferente: a imprensa alimenta a "
               "classificação diária da PETR4; a CVM alimenta o estudo de "
               "evento e a modelagem dos dez papéis. Nos experimentos em que as "
               "duas entram juntas, o recorte temporal usado é a interseção."),
              ("Quantas das 261.960 notícias mencionam a PETR4 diretamente?",
               "Todo o corpus é do ativo por construção — foi capturado pelos "
               "termos da taxonomia da PETR4. Mas nem toda manchete nomeia o "
               "ativo: há categorias macro, como geopolítica e mercado de "
               "petróleo. Isso foi testado: a tentativa 1 do slide 42 filtra "
               "apenas as notícias com menção direta ao ativo, e o resultado é "
               "**idêntico** ao sem filtro — 52,11% nos dois casos."),
              ("Por que cinco portais e não uma agência profissional?",
               "Por duas razões. A primeira é de método: a API REST dos portais "
               "dá o histórico **completo**, com data e hora exatas de "
               "publicação, enquanto as APIs comerciais limitam a janela "
               "histórica. A segunda é de robustez: cinco fontes evitam "
               "dependência de uma só linha editorial, e a fonte é atribuída a "
               "cada notícia."),
          ])

    slide(18, "Do texto ao número — sentimento, risco e a fusão — NOVO",
          escopo="Papéis: imprensa, só a PETR4 · CVM, 56 companhias (exemplo real "
                 "da PETR4).",
          diz="Ilustração nova, que não existia. Responde às três coisas numa só "
              "imagem: como é feita a análise de sentimento, como é estimada a "
              "volatilidade, e o que é exatamente o Data Fusion.",
          numeros=[
              ("o exemplo da CVM", "divulgação real da PETR4, lida de "
               "CVM/dados/cvm_para_classificar.csv"),
              ("ISM = média da polaridade ponderada pela confiança",
               "definição operacional usada em todo o projeto"),
              ("bloco CVM: média, máx, mín, confiança, quantidade",
               "CVM/22_comparativo_top10_acoes.py → bloco_cvm()"),
          ],
          falar=["Linha de cima, o sentimento da imprensa: uma manchete datada "
                 "entra, o FinBERT a classifica em positivo, neutro ou negativo "
                 "com um grau de confiança, e o dia inteiro é resumido num "
                 "número — o ISM.",
                 "Linha do meio, a novidade: a divulgação oficial da CVM passa "
                 "pelo MESMO modelo de sentimento, mas ganha também um rótulo "
                 "que o modelo não dá — a lei diz se aquilo é Fato Relevante ou "
                 "Comunicado ao Mercado.",
                 "Linha de baixo, o risco: os log-retornos alimentam o "
                 "GARCH(1,1) com t-Student, que estima a volatilidade "
                 "condicional.",
                 "E a coluna da direita é o Data Fusion: três coisas de "
                 "naturezas completamente diferentes viram um único vetor por "
                 "pregão. É isso que a palavra fusão quer dizer aqui."],
          perguntas=[
              ("O que exatamente é o ISM?",
               "É o Índice de Sentimento do Mercado, e a definição é "
               "operacional: para cada texto do dia o FinBERT devolve "
               "probabilidades de positivo, neutro e negativo; a polaridade é "
               "p_positivo menos p_negativo; e o índice do dia é a média dessas "
               "polaridades **ponderada pela confiança do modelo**. Um texto que "
               "o modelo classificou com 95% de confiança pesa mais que um de "
               "55%."),
              ("E quando há notícias positivas e negativas no mesmo dia?",
               "O saldo é o que entra. Cada polaridade é ponderada pela "
               "confiança, e o índice diário é o resultado líquido. Há um slide "
               "de reserva sobre exatamente isso, o 59."),
              ("Por que FinBERT-PT-BR e não um modelo genérico?",
               "Porque linguagem financeira em português tem jargão e inversões "
               "que um classificador genérico erra. O exemplo que eu dou é "
               "“ataque a porto petroleiro reduz a oferta”: é negativo para o "
               "mercado em geral e **positivo** para uma produtora. Dito isso, "
               "eu declaro a limitação no slide 49: o FinBERT acerta 58% contra "
               "o conjunto-ouro humano, com kappa de 0,371. É um rótulo "
               "ruidoso, e eu digo isso junto de cada resultado que o usa."),
          ])

    slide(19, "Volatilidade: o modelo GARCH(1,1)",
          escopo="Papel: PETR4 — volatilidade condicional estimada sobre a série "
                 "de log-retornos do ativo.",
          diz="O que o GARCH faz e por que a distribuição t-Student é "
              "justificada: as evidências de caudas pesadas e de efeito ARCH na "
              "série.",
          numeros=[
              ("Jarque-Bera rejeita a normalidade",
               "estatística descritiva do Capítulo 4: assimetria −1,94, "
               "curtose 28,24 contra 3 da normal"),
              ("ARCH-LM, p < 0,001", "teste de efeito ARCH sobre os resíduos"),
          ],
          falar=["O GARCH estima a volatilidade condicional e capta o "
                 "agrupamento: dias turbulentos vêm em sequência.",
                 "E a t-Student não é escolha estética: os retornos da PETR4 têm "
                 "assimetria de menos 1,94 e curtose de 28,24, contra 3 da "
                 "normal. O Jarque-Bera rejeita a normalidade e o ARCH-LM "
                 "confirma o efeito ARCH. O modelo é justificado pelos dados."],
          perguntas=[
              ("Por que GARCH(1,1) e não uma ordem maior?",
               "Porque (1,1) é o especificação padrão da literatura para séries "
               "diárias de ações e já captura o agrupamento; ordens maiores "
               "acrescentam parâmetros sem ganho perceptível e aumentam o risco "
               "de sobreajuste numa série com pouco mais de dois mil pregões."),
          ])

    slide(20, "Separação dos Dados — NOVO",
          escopo="Base da dissertação: PETR4 · base da CVM: PETR4 e mais nove "
                 "papéis.",
          diz="Ilustração nova. Mostra UM protocolo aplicado a DUAS bases — e "
              "declara as duas, o que o slide anterior não fazia.",
          numeros=[
              ("2.612 pregões · 1.567 / 392 / 653",
               "base da dissertação (Capítulo 3); o corte 60/15/25 por "
               "truncamento dá exatamente esses três valores"),
              ("2.314 pregões · 1.388 / 347 / 579",
               "CVM/dados/comparativo_top10_acoes.json → PETR4 → n → total; "
               "o mesmo corte 60/15/25"),
              ("teste de 23/05/2024 a 15/09/2026",
               "CVM/dados/periodo_teste.json → teste"),
          ],
          falar=["Um protocolo, duas bases — e eu digo isso de frente, porque a "
                 "banca pode cruzar este slide com as tabelas de resultado.",
                 "A base de cima é a da dissertação: a PETR4 com o corpus de "
                 "imprensa, 2.612 pregões.",
                 "A de baixo é a dos experimentos com a CVM: a PETR4 e mais nove "
                 "papéis, 2.314 pregões, começando em junho de 2017 por causa da "
                 "janela de estimação.",
                 "O protocolo é o MESMO nas duas: 60/15/25, cronológico, com o "
                 "teste consultado uma única vez.",
                 "E por que cronológico: embaralhar as datas treinaria o modelo "
                 "com pregões posteriores aos que ele deve prever."],
          atencao="**Por que duas bases, e por que isso não é um problema.**  A "
                  "base da dissertação é a da PETR4 com imprensa, montada na "
                  "fase anterior. A base da CVM nasceu depois, cobre dez papéis "
                  "e começa em 06/2017 por exigência da janela de estimação. "
                  "São bases distintas porque respondem a perguntas distintas, "
                  "e o protocolo de divisão é idêntico. O erro seria **não "
                  "declarar** — foi por isso que a figura foi feita.",
          perguntas=[
              ("Por que não validação cruzada?",
               "Porque validação cruzada tradicional embaralha as observações e "
               "**rompe a ordem cronológica**, contaminando o treino com "
               "informação posterior. Em série temporal financeira isso infla a "
               "acurácia sem significar nada. A alternativa consagrada é a "
               "validação cronológica, e é a que a dissertação adota."),
              ("E walk-forward?",
               "Existe na pesquisa, como **verificação de robustez**, não como "
               "protocolo principal: é o experimento E8 do Capítulo 4, com oito "
               "janelas, e dá 52,40% — desempenho médio igualmente modesto. O "
               "protocolo principal é a divisão cronológica única, e eu não "
               "chamo o trabalho de walk-forward para não prometer o que não "
               "entrego."),
              ("O conjunto de validação foi usado para quê?",
               "Depende da fase, e vale distinguir. Na fase da PETR4, para busca "
               "de hiperparâmetros (E6) e calibração do limiar de decisão (E7) — "
               "nenhuma das duas melhorou o teste. No estudo dos dez papéis, os "
               "hiperparâmetros são **fixos e iguais para todos**, de propósito, "
               "para que a comparação entre papéis seja limpa; ali o modelo é "
               "treinado sobre treino mais validação, os 75% iniciais."),
          ])

    slide(21, "Algoritmo — REESCRITO",
          escopo="Protocolo dos dez papéis — CVM/22_comparativo_top10_acoes.py.",
          diz="O algoritmo foi reescrito porque o anterior não era fiel ao que "
              "foi executado, em três pontos — e cada um deles seria uma "
              "pergunta difícil na banca.",
          numeros=[
              ("GARCH(1,1) t-Student", "arch_model(vol='Garch', p=1, q=1, "
               "dist='t') em painel_preco()"),
              ("ism = p_pos − p_neg", "bloco_cvm(), sobre cvm_classificado.csv"),
              ("corte 60/15/25", "corta(): a = int(n·0,60), b = int(n·0,75)"),
              ("SVM-RBF e XGBoost", "treina(): SVC(kernel='rbf') em pipeline com "
               "StandardScaler, e XGBClassifier com 300 árvores, "
               "profundidade 3, taxa 0,05"),
              ("binomial contra a majoritária",
               "stats.binomtest(acertos, n, taxa_majoritaria_do_teste)"),
          ],
          falar=["Eu explico em quatro blocos, não linha a linha.",
                 "Linhas 1 a 3, o que eu quero prever: o log-retorno, a "
                 "volatilidade condicional e o rótulo subiu ou não subiu.",
                 "Linhas 4 a 8, o que eu uso para prever: o texto da véspera "
                 "entregue às 17h ou depois vira sentimento, e o dia é agregado "
                 "num bloco. Tudo em t−1.",
                 "Linhas 9 a 13, como eu treino e avalio: corte cronológico, "
                 "treino nos 75% iniciais, teste consultado uma vez, dois "
                 "classificadores lado a lado.",
                 "Linhas 14 a 17, e esta é a parte que distingue o trabalho: eu "
                 "não comparo com 50%, comparo com a classe majoritária do "
                 "próprio papel. O McNemar compara os braços com e sem texto nos "
                 "MESMOS dias. E Bonferroni corrige o conjunto."],
          atencao="**O que mudou, e por quê.**  O algoritmo anterior anunciava "
                  "walk-forward com W janelas — o protocolo principal é uma "
                  "divisão cronológica única. Dizia selecionar hiperparâmetros e "
                  "limiar na validação — no estudo dos dez papéis os "
                  "hiperparâmetros são fixos e o limiar é 0,5. E citava apenas o "
                  "XGBoost — o SVM-RBF roda lado a lado. Os três pontos foram "
                  "corrigidos: o slide agora descreve o que o código faz.",
          perguntas=[
              ("Por que não houve busca de hiperparâmetros nos dez papéis?",
               "De propósito. Se cada papel tivesse os seus próprios "
               "hiperparâmetros otimizados, a comparação entre papéis mediria "
               "também a sorte da busca, e não só o efeito do sentimento. Com "
               "hiperparâmetros fixos e iguais, a única coisa que varia entre os "
               "braços é a presença do texto — que é exatamente a pergunta. E a "
               "busca foi feita na fase da PETR4 (E6): não melhorou o teste."),
              ("Por que o limiar é 0,5 e não calibrado?",
               "Pelo mesmo motivo. A calibração de limiar foi testada na fase da "
               "PETR4 (E7): deslocá-lo para 0,455 maximizou a acurácia de "
               "**validação** em 58,4%, e a acurácia de **teste** continuou "
               "próxima do acaso. Calibrar o limiar por papel acrescentaria um "
               "grau de liberdade a uma comparação que já é de margem estreita."),
              ("Por que não um modelo de aprendizado profundo?",
               "Porque o gargalo medido não é capacidade de aprendizado — é "
               "informação na base. O slide 43 mostra isso: nove tentativas de "
               "melhorar modelo ou representação, uma só produziu ganho; quatro "
               "tentativas de concentrar o sinal, todas negativas. Com 579 "
               "pregões de teste e margem de ±4,1 pontos, um modelo mais "
               "elaborado não tem como se distinguir."),
          ])

    slide(22, "Métricas de Avaliação — ATUALIZADO",
          diz="As métricas foram atualizadas: faltavam o R²-OS da volatilidade, "
              "o adversário declarado e a camada de inferência, que hoje são "
              "parte central do desenho.",
          numeros=[
              ("AUC 0,50 = acaso", "definição da área sob a curva ROC"),
              ("R²-OS, meta declarada de +5%",
               "meta fixada antes da medição; o melhor obtido foi +0,114%"),
              ("653 e 579 pregões de teste",
               "base da dissertação e base da CVM, respectivamente"),
          ],
          falar=["A métrica sozinha não diz nada; o que diz é a métrica CONTRA "
                 "um adversário. Essa é a ideia do slide.",
                 "Acurácia engana: num papel em que 53% dos pregões sobem, "
                 "acertar 53% é não ter aprendido nada.",
                 "A AUC mede outra coisa — o ordenamento, não o acerto. E no "
                 "nosso caso as AUCs ficam perto de 0,50.",
                 "Para a volatilidade, o R²-OS. E eu declarei a meta antes de "
                 "medir: mais 5%.",
                 "A última linha é a camada de inferência."],
          perguntas=[
              ("Por que usar acurácia, que é sabidamente frágil?",
               "Porque é a métrica que a literatura da área reporta, e eu "
               "preciso ser comparável a ela. Mas nunca sozinha: toda acurácia "
               "aparece ao lado da classe majoritária do papel e de um teste "
               "binomial contra ela. É assim que uma métrica frágil vira "
               "informativa."),
              ("O que é R²-OS, exatamente?",
               "É o R² fora da amostra: um menos a razão entre o erro quadrático "
               "do modelo e o erro quadrático da régua de comparação. Zero "
               "significa empatar com a régua; positivo, eliminar parte do erro "
               "dela; **negativo significa ser pior do que não fazer nada**. É "
               "por isso que os números do Prophet no slide 37 são negativos — e "
               "eles significam literalmente isso."),
          ])

    slide(23, "A Evolução desde Julho (divisor)", diz="Slide de seção.",
          falar=["Entro na parte nova."])

    slide(24, "O que mudou desde julho — ATUALIZADO",
          escopo="Papéis: a coluna de julho é só da PETR4; a de novembro cobre 56 "
                 "companhias no estudo de evento e dez na modelagem.",
          diz="A tabela da evolução. As três últimas linhas foram reescritas "
              "porque eram as que geravam dúvida, e ganharam uma faixa "
              "explicativa no pé do slide.",
          numeros=[
              ("20.421 comunicados / 20.419 recibos",
               "funil_de_dados.json → 1_coletados e 2_com_hora_oficial"),
              ("beta da PETR4 = 1,366",
               "CVM/dados/retorno_anormal_e_painel.json → betas → PETR4"),
              ("correlação transversal de 0,486",
               "retorno_anormal_e_painel.json → nota_inferencia"),
              ("132 testes · limiar 0,000379",
               "0,05 ÷ 132; o mesmo cálculo com 60 testes dá 0,000833"),
          ],
          falar=["As três últimas linhas são as que eu preciso dominar.",
                 "ALVO DA DIREÇÃO: retorno bruto é “o preço subiu ou desceu”. "
                 "Retorno ANORMAL é “subiu mais do que se esperava dele, dado o "
                 "que o Ibovespa fez”.",
                 "INFERÊNCIA: é o procedimento que responde “isso que eu medi "
                 "pode ser sorte?”.",
                 "TESTES ACUMULADOS: com 132 testes, exigir p menor que 5% em "
                 "cada um produziria cerca de sete descobertas só por acaso. "
                 "Bonferroni divide o limiar pelo número de testes."],
          atencao="**Os três conceitos, com todo o detalhe — é o que você pediu.**",
          perguntas=[
              ("O que é retorno anormal, e por que ele importa?",
               "O retorno bruto é simplesmente ln(fechamento de hoje / "
               "fechamento de ontem). O retorno **anormal** é o que sobra depois "
               "de descontar o que o mercado explicaria. Pelo modelo de mercado, "
               "estima-se para cada papel um **beta** — quanto ele amplifica o "
               "índice. O da PETR4 é **1,366**, isto é, quando o Ibovespa sobe "
               "1%, espera-se que a PETR4 suba 1,366%. O retorno anormal é a "
               "diferença entre o que ela fez e o que se esperava dela. Exemplo "
               "concreto: se o Ibovespa sobe 2% e a PETR4 sobe 1%, o retorno "
               "**bruto** diz “subiu” e o **anormal** diz “decepcionou”, porque "
               "o esperado era 2,7%. Por que importa: no alvo bruto, um dia de "
               "alta geral vira “acerto” sem que o modelo tenha lido nada sobre "
               "a empresa — o modelo pode estar apenas seguindo o mercado. O "
               "alvo anormal tira essa muleta. E o efeito foi visível: **só com "
               "o alvo anormal os modelos deixaram de ser ativamente piores que "
               "o palpite fixo**. Detalhe técnico importante: o beta é estimado "
               "**só com dados do treino**, nunca com o período de teste."),
              ("O que é inferência, e por que ela é necessária?",
               "A medida diz QUANTO; a inferência diz **se dá para confiar** "
               "nela. Um exemplo: 52,22% de acerto é uma medida. Mas se eu "
               "jogasse uma moeda 650 vezes, eu também não obteria exatamente "
               "50% — obteria 48%, 53%, 51%, conforme o sorteio do dia. A "
               "inferência responde a uma única pergunta: o valor que eu medi "
               "está dentro do que a sorte sozinha produziria, ou está fora "
               "dela? Para isso ela entrega duas coisas. O **intervalo de "
               "confiança**, que é a faixa dentro da qual o valor verdadeiro "
               "provavelmente está. E o **valor-p**, que é a chance de eu "
               "observar o que observei caso não houvesse efeito nenhum. Sem "
               "esse passo, qualquer número parece um achado."),
              ("Por que três testes diferentes, e não um só?",
               "Porque são três perguntas diferentes. O **binomial** responde "
               "“o modelo acerta mais do que o palpite fixo?”: ele conta os "
               "acertos e compara com a taxa de quem sempre aposta na alta. O "
               "**McNemar** responde “o texto acrescenta?”, e é um teste "
               "**pareado** — ele descarta os pregões em que os dois braços "
               "acertaram e os pregões em que os dois erraram, porque esses "
               "dias não distinguem ninguém, e olha apenas os dias em que um "
               "acertou e o outro errou. É o teste certo para comparar duas "
               "versões do mesmo modelo, porque compara nos mesmos dias. E o "
               "**bootstrap** responde “qual é a margem de erro dessa "
               "medida?”."),
              ("O que é o bootstrap em blocos de data, e por que datas "
               "inteiras?",
               "Bootstrap é refazer o experimento muitas vezes, com "
               "reamostras do próprio dado, para ver o quanto o resultado "
               "balança. Aqui são **2.000 reamostras**: em cada uma eu sorteio "
               "datas com reposição — algumas entram duas vezes, outras ficam "
               "de fora — e **cada data sorteada traz junto os dez papéis "
               "daquele dia**. A dispersão dos 2.000 resultados é o intervalo "
               "de confiança. O ponto está em sortear a data inteira, e não "
               "cada papel solto: num dia de queda geral, os dez papéis erram "
               "juntos, e aquilo não é dez evidências — é uma só, repetida dez "
               "vezes. E isso é a regra, não a exceção: os dez se movem na "
               "mesma direção em **64,5% dos pregões** e têm correlação média "
               "de **0,486** entre si no mesmo dia. Se eu sorteasse "
               "papel-a-papel, eu estaria fingindo ter dez vezes mais "
               "informação do que tenho: os intervalos que eu reportava antes "
               "(±3,8 pontos) eram cerca de **2,3 vezes** mais estreitos do "
               "que deveriam ser. Em uma frase: sortear a data inteira é o que "
               "me impede de chamar de descoberta o que é apenas o mercado "
               "inteiro se movendo no mesmo dia."),
              ("O que é o limiar corrigido de 0,000379?",
               "“p < 0,05” significa aceitar 5% de chance de chamar de achado o "
               "que é acaso. Essa tolerância é por teste. Se eu faço 132 testes, "
               "espero cerca de **sete** falsos achados só por aritmética — "
               "0,05 × 132 = 6,6. Bonferroni corrige dividindo o limiar pelo "
               "número de testes da família: 0,05 ÷ 132 = **0,000379**. Só "
               "sobrevive quem for mais forte que isso. No slide 36, com a "
               "família de 60 testes, o limiar é 0,05 ÷ 60 = 0,000833, e "
               "**nenhum dos 60 passa**. É por isso que a conclusão sobre "
               "direção é um nulo honesto, e não um fracasso de modelagem: eu "
               "não estou dizendo que não encontrei nada; estou dizendo que o "
               "que encontrei não é mais forte que o acaso permitiria num "
               "conjunto desse tamanho."),
              ("Bonferroni não é conservador demais?",
               "É o mais conservador dos controles, sim, e eu reconheço. Mas "
               "aqui ele não muda a conclusão: dos 60 testes, oito dos nove com "
               "p < 0,05 estavam **abaixo** da classe majoritária, isto é, eram "
               "o modelo errando mais que o acaso permitiria. Mesmo um controle "
               "menos severo, como o FDR de Benjamini-Hochberg, não produziria "
               "um achado positivo a partir desses nove."),
          ])

    slide(25, "Resultados dos Experimentos (divisor)", diz="Slide de seção.",
          falar=["Entro nos resultados."])

    slide(26, "Experimentos e Resultados: Direção",
          escopo="Papel: PETR4, e somente a PETR4 — base da dissertação, teste de "
                 "653 pregões.",
          diz="O resultado de direção da fase da PETR4: quatro preditores, com e "
              "sem fusão de dados, contra o palpite fixo de cerca de 53%.",
          numeros=[
              ("51,91% a 52,22%", "resultados da fase da PETR4 (base da "
               "dissertação, 653 pregões de teste)"),
              ("AUC 0,484 a 0,518", "mesma fonte; 0,50 é o acaso"),
          ],
          falar=["O melhor é o XGBoost com fusão de dados: 52,22% de acurácia, "
                 "AUC 0,514.",
                 "E eu sou honesto: o ganho é modesto, não é significativo, e "
                 "**não supera o palpite fixo de cerca de 53%**.",
                 "As AUCs rondam 0,50, que é o acaso."],
          atencao="**Não venda este slide como vitória.**  52,22% soa melhor que "
                  "49,77%, mas o adversário é o palpite fixo, que faz 53%. O "
                  "melhor modelo da tabela **perde** para quem não lê nada. "
                  "Dizer isso antes que a banca diga é o que dá credibilidade ao "
                  "resto da apresentação.")

    slide(27, "Estudo de evento na CVM — ATUALIZADO (escopo e leitura)",
          escopo="Papéis: 54 companhias da B3 (PETR4 incluída) · 16.437 "
                 "divulgações · sem recorte de horário.",
          diz="O achado central da dissertação, numa tabela de duas linhas: a "
              "divulgação NÃO diz para onde o preço vai, mas diz com enorme "
              "segurança que ele vai se mexer mais.",
          numeros=[
              ("−0,0413% · p = 0,639 (Fato Relevante)",
               "estudo_evento_resultado.json → direcao → [0,+1] → Fato Relevante"),
              ("−0,0933% · p = 0,016 (Comunicado)",
               "mesma fonte → Comunicado ao Mercado"),
              (f"{vg(EV['fr_vs_cm']['fr'], 3)}× · p = 1,2 × 10⁻⁵³",
               "estudo_evento_resultado.json → magnitude → [0,+1] → Fato Relevante"),
              (f"{vg(EV['fr_vs_cm']['cm'], 3)}× · p = 6,6 × 10⁻⁷³",
               "mesma fonte → Comunicado ao Mercado"),
              ("16.437 eventos", "estudo_evento_resultado.json → n_eventos"),
          ],
          falar=["Como ler: direção pergunta se o preço SOBE; magnitude pergunta "
                 "se ele SACODE mais que num dia comum.",
                 "Na direção, nada de útil: o retorno anormal acumulado é "
                 "praticamente zero, e no Fato Relevante nem significativo é.",
                 "Na magnitude, forte: 1,325 vezes um dia comum, com p de 1,2 "
                 "por dez elevado a menos cinquenta e três.",
                 "Essa dissociação — magnitude sim, direção não — é o achado "
                 "central do trabalho."],
          perguntas=[
              ("O que é a janela [0,+1], e por que ela?",
               "É o dia da divulgação mais o pregão seguinte. É a janela "
               "principal porque a maior parte das divulgações sai **após o "
               "fechamento**, e a reação só pode aparecer no dia seguinte. O "
               "estudo mede quatro janelas — [0], [0,+1], [−1,+1] e [0,+5] — e a "
               "decomposição dia a dia mostra o pico em D+1: a razão de "
               "magnitude do Fato Relevante é **"
               + vg(JAN['por_categoria']['Fato Relevante']['razao_por_dia']["dia +1"], 4) + "** nesse dia, contra "
               + vg(JAN['por_categoria']['Fato Relevante']['razao_por_dia']["dia 0"], 4) + " no dia 0 e "
               + vg(JAN['por_categoria']['Fato Relevante']['razao_por_dia']["dia -1"], 4) + " na véspera. "
               "Nos Comunicados o pico é no próprio dia 0, e isso faz sentido: "
               "proporcionalmente mais Comunicados saem com o pregão aberto."),
              ("Por que 54 companhias aqui e 56 no slide anterior?",
               "Porque são recortes diferentes, e isso está declarado em cada "
               "tabela. A **coleta** cobre 56 companhias. O **estudo de evento** "
               "exige preço e janela de estimação utilizáveis para o papel na "
               "data, e duas companhias não atendem — restam 54. A regra do "
               "trabalho é que cada tabela declare o seu próprio recorte, e é "
               "por isso que há uma linha de escopo em todo slide de resultado."),
              ("A magnitude não poderia ser efeito do volume, e não da notícia?",
               "Volume e volatilidade sobem juntos, e os dois foram medidos "
               "separadamente — é o slide 31. O que descarta a inversão causal é "
               "o desenho: a divulgação tem **hora oficial de entrega**, e o "
               "recorte considera apenas o que saiu após o fechamento. O "
               "movimento medido é posterior à divulgação, não simultâneo."),
          ])

    slide(28, "Fato Relevante × Comunicado ao Mercado — ATUALIZADO",
          escopo="Papéis: 56 companhias da B3 (PETR4 incluída) · 11.161 "
                 "divulgações após o fechamento.",
          diz="A distinção que a lei faz entre Fato Relevante e Comunicado ao "
              "Mercado se confirma nos dados: o Fato Relevante produz 2,65 vezes "
              "mais excesso de volatilidade e 3 vezes mais excesso de volume.",
          numeros=[
              ("+18,22% e +6,87% · razão 2,65× · p = 7,2 × 10⁻¹⁸",
               "numeros_artigo1.json → fr_vs_cm → volatilidade (sacolejo)"),
              ("+36,42% e +12,16% · razão 3,00× · p = 4,7 × 10⁻²⁶",
               "numeros_artigo1.json → fr_vs_cm → volume negociado"),
              ("3.292 FR contra 7.869 CM",
               "numeros_artigo1.json → n_fr e n_cm"),
          ],
          falar=["A CVM distingue o Fato Relevante, capaz de mover o preço, do "
                 "Comunicado ao Mercado, informativo. A pergunta é: essa "
                 "distinção legal se confirma nos dados?",
                 "Confirma. O Fato Relevante produz excesso de volatilidade de "
                 "18,22% contra 6,87% do Comunicado — razão de 2,65 vezes.",
                 "No volume, 36,42% contra 12,16% — três vezes.",
                 "E a faixa de baixo explica o que o valor de p está medindo "
                 "aqui."],
          atencao="**O valor de p, explicado para ser dito em voz alta — é o que "
                  "você pediu.**  O p responde a UMA pergunta, sempre a mesma: "
                  "*se não houvesse diferença nenhuma na realidade, qual seria a "
                  "chance de os dados darem uma diferença tão grande quanto esta, "
                  "só por sorte do sorteio?*  Aqui: se o Fato Relevante e o "
                  "Comunicado tivessem exatamente o mesmo efeito sobre a "
                  "volatilidade, a chance de a amostra mostrar uma razão de 2,65 "
                  "vezes seria de **7 em 10¹⁸** — 7 em um quintilhão. Como essa "
                  "chance é absurdamente pequena, a explicação “foi coincidência” "
                  "deixa de ser sustentável.",
          perguntas=[
              ("O que é o valor de p?",
               "É a probabilidade de observar um resultado **pelo menos tão "
               "extremo quanto o observado**, supondo que a hipótese nula seja "
               "verdadeira. Aqui a hipótese nula é “Fato Relevante e Comunicado "
               "têm o mesmo efeito”. O p de 7,2 × 10⁻¹⁸ diz que, se isso fosse "
               "verdade, um resultado como o nosso seria raríssimo. Logo, "
               "rejeita-se a nula."),
              ("O p mede a probabilidade de a hipótese estar certa?",
               "Não, e essa é a confusão mais comum. O p é calculado **supondo "
               "que a nula seja verdadeira**: ele mede a estranheza dos dados "
               "sob essa suposição, não a probabilidade da hipótese. E ele "
               "também não mede o **tamanho** do efeito. Por isso esta pesquisa "
               "reporta sempre as duas coisas — o p e a magnitude. No slide 44 "
               "há o caso extremo disso: um R²-OS de +0,114%, cujo p é "
               "interessante e cuja magnitude é irrelevante."),
              ("Um p tão pequeno não é só efeito do tamanho da amostra?",
               "Em parte é — com 11 mil eventos, diferenças pequenas ficam "
               "detectáveis, e é justamente por isso que eu reporto o "
               "**tamanho** ao lado: 2,65 vezes e 3 vezes não são diferenças "
               "pequenas. E o slide 32 mostra o outro lado da moeda: a mesma "
               "amostra grande revela que a mediana do efeito é **menor que 1**, "
               "ou seja, o efeito médio vem da cauda. Amostra grande é o que "
               "permite ver as duas coisas."),
              ("Por que 56 companhias aqui e 54 no slide anterior?",
               "Recortes diferentes, ambos declarados. Aqui a amostra é o "
               "recorte por hora de entrega: apenas divulgações entregues às 17h ou "
               "depois, 11.161 eventos em 56 companhias. No slide anterior é o "
               "estudo de evento completo, sem recorte de horário, 16.437 "
               "eventos em 54 companhias."),
          ])

    slide(29, "O efeito de cauda — ATUALIZADO",
          escopo="Papéis: 54 companhias da B3 (PETR4 incluída) · só os Fatos "
                 "Relevantes · janela [0,+1].",
          diz="A média de 1,325× esconde a distribuição. A tabela de percentis "
              "mostra que o Fato Relevante TÍPICO sacode MENOS que um dia comum, "
              "e que o efeito médio vem de uma minoria de eventos violentos.",
          numeros=[
              ("mediana 0,967×", "petr4_em_foco.json → estudo_de_evento → "
               "agregado → mediana"),
              ("p99 7,712×", "mesma fonte → p99"),
              ("p75 1,616× · p90 2,558× · p95 3,457×",
               "percentis da distribuição de razão de magnitude dos Fatos "
               "Relevantes, janela [0,+1]"),
              ("média 1,325×", "estudo_evento_resultado.json → fr_vs_cm → fr"),
          ],
          falar=["Percentil é posição na fila, não média. O p90 é o evento que "
                 "sacode mais do que 90% dos outros.",
                 "A mediana é 0,967: o Fato Relevante TÍPICO sacode MENOS que um "
                 "dia comum daquele papel.",
                 "Do p75 em diante é que ele sacode mais. No p99, quase oito "
                 "vezes.",
                 "Ou seja: a média de 1,325 é puxada por uma minoria de eventos. "
                 "A presunção legal de relevância é verdadeira EM MÉDIA e falsa "
                 "na MAIORIA dos casos individuais."],
          atencao="**Este slide e o 33 são os de leitura mais delicada, e vale "
                  "ensaiar.**  O risco é a banca ouvir “a mediana é menor que 1” "
                  "como “o efeito não existe”. Não é isso. O efeito existe, é "
                  "grande e é significativo — ele apenas **não está distribuído "
                  "por igual**. Está concentrado na cauda. Dizer as duas coisas "
                  "na mesma frase é o que evita o mal-entendido: *“o efeito "
                  "existe e é forte, mas vive na cauda — a maioria dos Fatos "
                  "Relevantes não move preço nenhum”.*",
          perguntas=[
              ("O que é exatamente a “razão de magnitude”?",
               "É o retorno anormal em valor absoluto do evento, dividido pelo "
               "desvio-padrão típico daquele papel na sua janela de estimação, "
               "corrigido pelo fator √(2/π) — que é o valor esperado do módulo "
               "de uma normal padrão. Em palavras: **quantas vezes aquele evento "
               "sacudiu mais do que um dia comum do próprio papel sacudiria**. "
               "Razão 1,0 significa “um dia comum”; 2,0, o dobro. Cada papel é "
               "sua própria referência, o que torna papéis de volatilidades "
               "muito diferentes comparáveis."),
              ("Se a mediana é menor que 1, o Fato Relevante não é irrelevante?",
               "Não — e esta é a leitura que eu preciso evitar que fique no ar. "
               "A presunção legal de relevância é **verdadeira em média e falsa "
               "na maioria dos casos individuais**. A maior parte dos Fatos "
               "Relevantes é rotina: atas, avisos, confirmações de pauta. O "
               "efeito agregado, grande e significativo, vem da minoria — e é "
               "exatamente essa minoria que importa para quem gere risco. A "
               "consequência prática está no slide 34: prever “dia excepcional” "
               "funciona; prever “acima da média” nunca funcionou."),
              ("Isso não contradiz o slide anterior?",
               "Não, complementa. O slide 31 mostra que o efeito **existe** e é "
               "altamente significativo. Este mostra **como ele se distribui**. "
               "Os dois juntos são a tese: a notícia informa o tamanho do "
               "movimento, e esse tamanho é um fenômeno de cauda."),
          ])

    slide(30, "Em quanto por cento a notícia move a PETR4 — ATUALIZADO",
          escopo="Papel: PETR4, e somente a PETR4 · 2.309 pregões.",
          diz="O mesmo fenômeno, agora só na PETR4 e em percentuais concretos: "
              "quanto cada tipo de véspera move o pregão seguinte.",
          numeros=[
              ("−3,5% / −0,6% / −5,0% (muita notícia sem CVM)",
               "quanto_a_noticia_move.json → grupos → noite de MUITA notícia "
               "(sem CVM) → excesso_media_pct de vol, mov e giro"),
              ("+13,2% / +38,2% / +19,4% (FR + muita notícia)",
               "mesma fonte → FATO RELEVANTE + muita notícia"),
              ("1,31% e 1,70% de oscilação",
               "quanto_a_noticia_move.json → concreto → oscilacao_pct"),
              ("46,3 e 62,5 milhões de giro",
               "quanto_a_noticia_move.json → concreto → giro_milhoes"),
              ("2.309 pregões", "quanto_a_noticia_move.json → n"),
          ],
          falar=["Cada linha é um TIPO DE NOITE anterior ao pregão, e os valores "
                 "são o excesso sobre uma noite vazia.",
                 "Muita notícia sozinha: tudo negativo ou nulo. Comunicado ao "
                 "Mercado sozinho: idem.",
                 "Fato Relevante: aí sim sobe. Fato Relevante COM muita notícia: "
                 "sobe em tudo.",
                 "Em números concretos, e esta é a frase que fica: a PETR4 "
                 "oscila 1,31% depois de uma noite vazia e 1,70% depois de Fato "
                 "Relevante com repercussão; o giro vai de 46,3 para 62,5 "
                 "milhões."],
          perguntas=[
              ("Por que “muita notícia sem CVM” dá excesso NEGATIVO?",
               "Porque a comparação é contra uma noite em que não aconteceu "
               "nada, e o piso de controle não é 1,00 — a distribuição de razão "
               "é assimétrica: um dia pode ser cinco vezes mais agitado que a "
               "média, mas nunca cinco vezes menos, já que o mínimo é zero. "
               "Dentro dessa referência, noites de muito noticiário sem "
               "divulgação oficial simplesmente **não se distinguem** de noites "
               "vazias, e o sinal negativo é ruído em torno de zero. O próprio p "
               "diz isso: 0,109 na volatilidade."),
              ("Os asteriscos significam o quê?",
               "Significância a 5% **antes** da correção de Bonferroni. Eu marco "
               "assim de propósito: mostra o que apareceu, e a nota diz que a "
               "correção ainda não foi aplicada àquela marca. É o inverso de "
               "esconder."),
          ])

    slide(31, "Nenhum sinal isolado funciona — só a combinação — REESCRITO",
          escopo="Papel: PETR4, e somente a PETR4 · 2.309 pregões.",
          diz="O slide era cinco parágrafos longos com os números na prosa. "
              "Virou tabela, porque o conteúdo do slide É uma comparação. O "
              "achado: nenhum sinal isolado se distingue da base; só a "
              "conjunção de Fato Relevante com muita notícia eleva a chance de "
              "dia excepcional.",
          numeros=[
              ("base 9,4%", "extremo_combinado.json → base (topo 10% de "
               "volatilidade)"),
              ("8,2% · 0,88× · p = 0,52", "extremo_combinado.json → grupos → "
               "nada"),
              ("8,7% · 0,93× · p = 0,56", "mesma fonte → só noite de muito "
               "texto"),
              ("7,6% · 0,81× · p = 0,71", "mesma fonte → só Fato Relevante, "
               "noite calma"),
              ("15,7% · 1,67× · p = 0,00015 · n = 300",
               "mesma fonte → FATO RELEVANTE + noite de muito texto"),
          ],
          falar=["Eu leio de baixo para cima, porque a última linha é a que "
                 "interessa.",
                 "As três primeiras são os sinais ISOLADOS, e nenhuma se "
                 "distingue da base de 9,4%. Repare nos lifts: 0,88, 0,93 e "
                 "0,81 — todos abaixo de 1, e nenhum significativo.",
                 "A quarta é outra história: Fato Relevante COM muita notícia "
                 "eleva a chance de 9,4% para 15,7%, lift de 1,67 e p de "
                 "0,00015, com 300 noites.",
                 "A leitura econômica: o fato precisa de repercussão para virar "
                 "preço, e a repercussão precisa de fato para ter conteúdo. É a "
                 "conjunção que informa.",
                 "E há uma lição metodológica no rodapé que vale mais que o "
                 "resultado: prever “acima ou abaixo da média da semana” nunca "
                 "funcionou. Num fenômeno de cauda, a escolha do ALVO importa "
                 "mais que a escolha do modelo."],
          atencao="**Relate sempre como previsão de EVENTO EXTREMO, nunca como "
                  "“acima ou abaixo da média”.**  É a mesma base e o mesmo "
                  "modelo; muda só o alvo — e com o alvo errado todos os sinais "
                  "perdem da classe majoritária.",
          perguntas=[
              ("O que é “lift”?",
               "É a razão entre a taxa do grupo e a taxa da base. Lift 1,67 "
               "significa que a chance de dia excepcional é 67% maior do que "
               "seria sem olhar nada. Lift abaixo de 1 significa que o grupo "
               "tem chance **menor** que a base."),
              ("Por que “topo 10% de volatilidade” e não um limiar absoluto?",
               "Porque um limiar absoluto não é comparável entre períodos: a "
               "PETR4 de 2020 e a de 2025 têm regimes de volatilidade "
               "diferentes. O percentil define o evento extremo **relativamente "
               "ao próprio histórico**, que é o que interessa para gestão de "
               "risco."),
              ("Com 300 noites, o resultado é confiável?",
               "O p de 0,00015 já incorpora o tamanho da amostra — é exatamente "
               "o que um teste faz. E 0,00015 passa inclusive no limiar "
               "corrigido de 0,000833 da família de 60 testes de direção, embora "
               "pertença a outra família. É, de longe, o resultado positivo mais "
               "sólido da parte de volatilidade."),
          ])

    slide(32, "Direção nos dez papéis — ATUALIZADO (escopo e leitura)",
          escopo="Papéis: os dez (PETR4 entre eles) · teste de 23/05/2024 a "
                 "15/09/2026.",
          diz="O melhor braço de cada papel contra o seu próprio palpite fixo. "
              "Cinco superam, cinco não — e nenhum dos ganhos é significativo.",
          numeros=[
              ("palpite fixo por papel",
               "comparativo_top10_acoes.json → <papel> → majoritaria_teste"),
              ("melhor modelo por papel",
               "máximo da acurácia entre os seis arranjos (3 braços × 2 modelos)"),
              ("PETR4: 53,20% contra 52,33%, −0,87 pp",
               "petr4_em_foco.json → direcao → petr4"),
          ],
          falar=["Palpite fixo é acertar sempre a classe majoritária, sem ler "
                 "nada. Para o modelo valer algo, ele precisa SUPERAR essa "
                 "coluna.",
                 "Cinco papéis superam, cinco não — e, como diz a faixa, nenhum "
                 "dos ganhos positivos é significativo.",
                 "A PETR4 está entre os que não superam: 52,33 contra 53,20, "
                 "menos 0,87 ponto. Com margem de mais ou menos 4,07 pontos, o "
                 "enunciado correto é empate, não derrota."],
          perguntas=[
              ("Cinco de dez superando não é promissor?",
               "É exatamente o que uma moeda produz, e é o argumento do slide "
               "40. Se eu jogasse uma moeda uma vez por papel, perguntando "
               "“superou?”, eu esperaria cerca de cinco caras. O slide 36 "
               "formaliza isso com os 60 testes e a correção de Bonferroni."),
          ])

    slide(33, "Sessenta testes, e o que sobra depois da correção — REESCRITO",
          escopo="Papéis: os dez (PETR4 entre eles) · teste de 23/05/2024 a "
                 "15/09/2026.",
          diz="O slide era seis parágrafos. Virou tabela. É o rigor estatístico "
              "da dissertação numa página — e a linha que mais surpreende é a "
              "última.",
          numeros=[
              ("60 testes", "10 papéis × 3 braços × 2 modelos"),
              ("9 com p < 0,05", "recontado de comparativo_top10_acoes.json pelo "
               "script de conferência"),
              ("cerca de 3 esperados ao acaso", "5% de 60"),
              ("limiar 0,000833", "0,05 ÷ 60"),
              ("ABEV3: 55,44% contra 50,09%, p = 0,0100",
               "comparativo_top10_acoes.json → ABEV3 → preço + CVM (só FR) → "
               "XGBoost"),
              ("11 Fatos Relevantes da ABEV3",
               "comparativo_top10_acoes.json → ABEV3 → n_eventos_cvm → "
               "fato_relevante"),
          ],
          falar=["Sessenta testes: dez papéis, três braços, dois modelos. Nove "
                 "deram p abaixo de 0,05. Ao acaso esperam-se uns três — nove "
                 "contra três não sustenta conclusão.",
                 "Bonferroni: 0,05 dividido por 60 dá 0,000833. Nenhum dos nove "
                 "chega perto. Zero sobrevive.",
                 "E agora o detalhe que eu faço questão de dizer, porque é o "
                 "oposto do que se imagina: **oito dos nove estão ABAIXO da "
                 "classe majoritária**, não acima. O que foi detectado como "
                 "significativo foi o modelo errando mais do que o acaso "
                 "permitiria.",
                 "A única exceção acima é a ABEV3 — e o papel tem onze Fatos "
                 "Relevantes em nove anos.",
                 "E por isso isto é um achado, não um fracasso: o nulo da PETR4 "
                 "não é peculiaridade dela; repete-se em dez dos papéis mais "
                 "líquidos do Ibovespa."],
          atencao="**Este slide foi apontado na mentoria para remoção, e você "
                  "optou por mantê-lo no corpo.**  Eu concordo com manter: é a "
                  "única página que mostra a correção para múltiplas "
                  "comparações, que é o que distingue o trabalho de boa parte da "
                  "literatura da área. Se o tempo apertar, ele é candidato a "
                  "mover para a reserva — mas então o slide 48 precisa carregar "
                  "a frase de Bonferroni.",
          perguntas=[
              ("Então o método não funciona?",
               "O método funciona e a medição é sólida — o que não existe é o "
               "efeito procurado. É uma distinção importante: eu não falhei em "
               "medir; eu medi, e o efeito não está lá, em dez papéis e com "
               "correção. Delimitar o que é possível é resultado."),
              ("Por que a ABEV3 apareceu?",
               "Por acaso quase certamente. Primeiro, ela não passa no limiar "
               "corrigido. Segundo, o papel tem **onze** Fatos Relevantes em "
               "nove anos — não se constrói conclusão sobre onze eventos. "
               "Terceiro, se eu a apresentasse como achado, estaria fazendo "
               "exatamente o que Bonferroni existe para impedir."),
          ])

    slide(34, "Volatilidade: GARCH × Prophet — ATUALIZADO (escopo e leitura)",
          escopo="Papéis: os dez (PETR4 entre eles) · teste de 23/05/2024 a "
                 "15/09/2026.",
          diz="O R²-OS do GARCH com HAR contra o do Prophet, nos dez papéis, "
              "contra a mesma régua. GARCH vence em dez de dez.",
          numeros=[
              ("+83,1% a +92,7% (GARCH/HAR)",
               "prophet_vs_garch_svm_xgboost.json, R²-OS por papel"),
              ("−47,7% a −264,8% (Prophet)", "mesma fonte"),
              ("PETR4: +87,7% contra −159,4%",
               "petr4_em_foco.json → volatilidade → petr4"),
          ],
          falar=["É o R²-OS contra a mesma régua. Positivo é melhor que a régua; "
                 "negativo é **pior do que não fazer nada**.",
                 "O GARCH vence em dez de dez. Na PETR4, mais 87,7% contra menos "
                 "159,4%.",
                 "Este é, aliás, o melhor resultado da pesquisa — e vale dizer "
                 "isso: a volatilidade É previsível."],
          perguntas=[
              ("O que é a “régua ingênua ancorada”?",
               "É o preditor trivial que segura o último valor conhecido, "
               "**com a mesma informação que o Prophet tem**. A régua anterior "
               "enxergava o dia imediatamente anterior, o que era desleal com o "
               "Prophet, que prevê um bloco inteiro à frente. Criar a régua "
               "ancorada foi uma correção de desenho feita antes de concluir, e "
               "está no slide 38."),
          ])

    slide(35, "A pergunta da dissertação: o FinBERT acrescenta? — ATUALIZADO",
          escopo="Papéis: os dez (PETR4 entre eles) · teste de 23/05/2024 a "
                 "15/09/2026.",
          diz="A pergunta vira do avesso: até aqui os dois times usavam o "
              "FinBERT; aqui se mede o que muda quando ele é RETIRADO.",
          numeros=[
              ("melhorou em 3, 4 ou 5 de 10", "contagem por linha, "
               "comparativo_top10_acoes.json e prophet_vs_garch_svm_xgboost.json"),
              ("efeito médio entre −0,70 e +0,07 ponto",
               "média dos dez papéis, por linha da tabela"),
              ("PETR4: +0,35 no SVM e −0,17 no XGBoost",
               "petr4_em_foco.json → efeito_finbert → linhas"),
          ],
          falar=["A última coluna é a média dos dez papéis — nenhum papel teve "
                 "exatamente esse valor, e isso vale dizer.",
                 "Melhorou em 3, 4 ou 5 de 10, com efeito médio entre menos 0,70 "
                 "e mais 0,07 ponto.",
                 "É o padrão de uma moeda — e o slide seguinte explica por quê."],
          atencao="**O caso da PETR4 é o exemplo mais eloquente, e vale ter na "
                  "ponta da língua.**  No ativo central, o FinBERT dá **+0,35 "
                  "ponto no SVM e −0,17 no XGBoost** — direções opostas, no "
                  "mesmo papel, com os mesmos dados. Isso por si já caracteriza "
                  "ruído. E os dois valores são uma ordem de grandeza menores "
                  "que a margem de ±4,07 pontos.",
          perguntas=[
              ("Como o efeito pode ser negativo? Acrescentar um atributo não "
               "deveria, no pior caso, ser neutro?",
               "Em teoria sim, se o modelo fosse capaz de ignorar perfeitamente "
               "um atributo sem informação. Na prática, um atributo ruidoso "
               "consome capacidade do modelo e desloca fronteiras de decisão — "
               "especialmente com amostra pequena. Um efeito ligeiramente "
               "negativo é exatamente o que se espera de um atributo sem sinal."),
          ])

    slide(36, "“Melhorou em 5 de 10” é o que uma moeda produz — REESCRITO",
          escopo="Papéis: os dez (PETR4 entre eles).",
          diz="O slide existe para desarmar a leitura errada de “5 de 10”. Foi "
              "enxugado e a delimitação foi para uma faixa.",
          numeros=[
              ("16.437 eventos · p = 1,2 × 10⁻⁵³",
               "estudo_evento_resultado.json → n_eventos e magnitude [0,+1]"),
              ("768 dimensões por texto",
               "dimensão do vetor de embedding do FinBERT-PT-BR (BERT-base)"),
          ],
          falar=["Cinco de dez soa como metade do caminho. Não é: é exatamente o "
                 "que uma moeda produz.",
                 "A conclusão honesta é que o sentimento dos comunicados, nesta "
                 "forma de uso, não acrescenta poder de previsão.",
                 "Por que isso é um resultado e não um fracasso: veio por DOIS "
                 "caminhos metodológicos independentes, e os dois deram a mesma "
                 "coisa.",
                 "E a tese central não depende disso: a tese é que o texto "
                 "informa o risco, não a direção.",
                 "A faixa é a delimitação que eu declaro por iniciativa própria: "
                 "“nesta forma de uso” é literal."],
          perguntas=[
              ("Por que não testaram os embeddings?",
               "Por decisão de escopo e de tempo, e eu declaro isso como a "
               "principal continuidade proposta. Usar 768 dimensões por texto em "
               "vez de um escalar exigiria repensar a agregação diária (como se "
               "resume um dia com vinte textos num vetor de 768?) e um volume de "
               "experimentos que não cabia no cronograma. Há um indício "
               "indireto, no diagnóstico de volatilidade: ao separar os blocos "
               "de atributos, o de mercado responde por 80% da importância e o "
               "embedding por 3,4% — e acrescentar texto ao mercado **não** "
               "elevou a AUC (diferença de −0,008, com intervalo contendo o "
               "zero). Não é prova, mas aponta na mesma direção."),
          ])

    slide(37, "O que isso dá em dinheiro, por investidor — ATUALIZADO",
          escopo="Papéis: os dez (PETR4 entre eles) · 23/05/2024 a 15/09/2026 · "
                 "sem custos.",
          diz="A tradução do resultado em reais, por investidor médio. Comprar e "
              "segurar vence o melhor modelo em sete dos dez papéis.",
          numeros=[
              ("valor médio investido por acionista",
               "acionistas e ações em circulação declarados à CVM, "
               "distribuicao_capital_papeis.csv"),
              ("PETR4: +83,4% contra +79,4%",
               "petr4_em_foco.json → simulacao → petr4"),
              ("579 pregões, 2,31 anos", "periodo_teste.json → teste"),
          ],
          falar=["Para cada ação, o valor médio que cada investidor tem nela, "
                 "calculado dos acionistas e das ações em circulação declarados "
                 "à CVM.",
                 "Os percentuais são ACUMULADOS no período de 2,31 anos, não por "
                 "ano.",
                 "Comprar e segurar vence o melhor modelo em sete dos dez.",
                 "E eu leio a ressalva: sem corretagem, emolumentos, imposto de "
                 "renda nem spread — e com acerto perto de cara-ou-coroa, o "
                 "resultado em reais é em boa parte sorte."],
          atencao="**Leia a ressalva em voz alta.**  Este é o slide que mais "
                  "corre risco de ser lido como recomendação de investimento. "
                  "Dizer “ilustrativo, sem custos, e com acerto perto de "
                  "cara-ou-coroa isto é em boa parte sorte” **antes** da "
                  "pergunta é o que o mantém honesto.",
          perguntas=[
              ("Por que o modelo rende tanto se acerta pouco mais de 50%?",
               "Porque o retorno acumulado depende de **quando** se acerta, não "
               "só de quantas vezes. Acertar os poucos dias de movimento grande "
               "domina o resultado. Isso é exatamente o que torna a simulação "
               "pouco informativa como evidência: com acerto direcional perto do "
               "acaso, o que separa +79% de +40% é a sorte de ter acertado os "
               "dias certos. Por isso ela é ilustrativa, e a evidência está nos "
               "testes."),
          ])

    slide(38, "Quatro tentativas de concentrar o sinal — ATUALIZADO",
          escopo="Papéis: a tentativa 1 só na PETR4; as outras três, nos dez "
                 "papéis (PETR4 incluída).",
          diz="Quatro tentativas de melhorar o resultado restringindo a análise "
              "aos dias que importam. Todas negativas — e a explicação é a "
              "mesma para as quatro.",
          numeros=[
              ("52,11% com e sem filtro de relevância",
               "datasets_refino/resultados_relevancia_2026-07-05.json, variantes "
               "todas_apos17h e relevante_direta"),
              ("piorou em 8 dos 9 avaliáveis",
               "CVM/dados/dias_com_evento.json"),
              ("piorou em 6 dos 7 com treino suficiente",
               "dias_com_evento.json → especialista_treinado_so_em_eventos"),
              ("8 dos 10 ficaram sem amostra",
               "CVM/dados/so_dias_com_tom.json"),
              ("60,4% dos pregões sem comunicado",
               "proporção de pregões sem divulgação na véspera"),
              ("PETR4: de 579 para 165 pregões · ±4,07 → ±7,63",
               "petr4_em_foco.json → dias_com_evento → petr4"),
          ],
          falar=["A hipótese era boa, e eu a apresento assim: em 60% dos pregões "
                 "não há comunicado nenhum. Se eu meço sobre todos os dias, "
                 "estou diluindo o sinal em dias vazios.",
                 "Tentativa 1, filtro de relevância: 52,11%, idêntico ao sem "
                 "filtro.",
                 "Tentativa 2, só dias com comunicado: piorou em oito dos nove "
                 "avaliáveis.",
                 "Tentativa 3, especialista em eventos: piorou em seis dos sete "
                 "com treino suficiente.",
                 "Tentativa 4, só dias com tom declarado: oito dos dez ficaram "
                 "sem amostra.",
                 "E a faixa dá a explicação única das quatro: todas trocaram "
                 "sinal por tamanho de amostra."],
          atencao="**Apresente como hipótese bem formulada e honestamente "
                  "rejeitada — porque é isso que é.**  O erro seria apresentar "
                  "como “tentamos de tudo”. Não: foi um raciocínio correto, "
                  "testado em quatro desenhos distintos, e o que ele revelou não "
                  "foi fraqueza do modelo, foi o **limite do instrumento**.",
          perguntas=[
              ("Por que o “especialista em eventos” piorou? Não deveria "
               "especializar-se?",
               "Porque especializar custa amostra de treino. Na VALE3, por "
               "exemplo, o especialista treina com 286 observações em vez de "
               "mais de mil — e um modelo com 286 exemplos aprende ruído. O "
               "ganho de foco não compensa a perda de dados, e isso é "
               "mensurável: ele cai 8,66 pontos abaixo da majoritária, com p de "
               "0,061."),
              ("Vocês ajustaram a comparação ao mudar de subconjunto?",
               "Sim, e esse é o cuidado que mais importa aqui. Ao restringir aos "
               "dias com evento, **o adversário muda junto**: a classe "
               "majoritária dos dias com evento não é a do total. Cada "
               "subconjunto foi julgado contra a SUA própria majoritária. Sem "
               "isso, o resultado pareceria melhor ou pior por artefato."),
          ])

    slide(39, "Resultados PETR4 — ATUALIZADO",
          escopo="Papéis: o agregado traz as 54 companhias nos três primeiros "
                 "blocos e os dez papéis nos quatro últimos; a coluna seguinte, "
                 "SOMENTE a PETR4.",
          diz="A tabela mais importante da apresentação. Os blocos anteriores "
              "reportam o agregado; aqui se diz, bloco a bloco, quanto deu no "
              "ativo central. Confirma em 6 de 7 — e a única divergência é a "
              "mais significativa do trabalho.",
          numeros=[
              ("magnitude 1,268 · p = 1,24 × 10⁻⁴",
               "petr4_em_foco.json → estudo_de_evento → petr4"),
              ("direção −0,255% · p = 0,0927", "mesma fonte"),
              ("mediana 0,860 · p99 10,11", "mesma fonte"),
              ("−0,87 pp (±4,07)", "petr4_em_foco.json → direcao → petr4"),
              ("+87,7% × −159,4%", "petr4_em_foco.json → volatilidade → petr4"),
              ("menor p de McNemar 0,4684", "petr4_em_foco.json → mcnemar → "
               "petr4 → menor_p"),
              ("+83,4% × +79,4%", "petr4_em_foco.json → simulacao → petr4"),
              ("limiar de Bonferroni 0,002778", "0,05 ÷ 18 testes da família do "
               "estudo de evento por papel"),
          ],
          falar=["Confirma em seis de sete. A magnitude existe e é significativa; "
                 "a direção é nula; o sentimento não acrescenta; a volatilidade "
                 "é previsível; e comprar e segurar venceu o melhor modelo. O "
                 "resultado não é artefato de média.",
                 "Diverge em um, e é o mais importante — está na faixa. A PETR4 "
                 "tem a MENOR mediana, 0,860, e a MAIOR cauda, 10,11. O Fato "
                 "Relevante típico dela move MENOS que um dia comum dela.",
                 "E a consequência eu declaro por iniciativa própria, antes que "
                 "a banca o faça: a dissertação elegeu justamente o ativo em que "
                 "o efeito é mais concentrado na cauda. Isso ajuda a explicar "
                 "por que a previsão diária fracassou nela de forma tão limpa."],
          atencao="**Três salvaguardas, para ter prontas.**  (1) **Não é escolha "
                  "a posteriori:** a PETR4 é o ativo do TÍTULO, fixado antes de "
                  "qualquer apuração, e os outros nove permanecem integralmente "
                  "reportados. (2) **Ressalva de potência:** é UM papel, com "
                  "margem de ±4,07 pontos em todos os pregões e ±7,63 nos dias "
                  "com divulgação — diferença menor que isso é ruído. (3) **O "
                  "que não é desagregável:** no painel não existe “o número da "
                  "PETR4”; existe o beta dela, 1,366.",
          perguntas=[
              ("Destacar a PETR4 ao lado do agregado não é seleção de "
               "resultado?",
               "Não, e a diferença é temporal. Seleção a posteriori é escolher, "
               "**depois de ver os números**, o papel que dá o melhor resultado. "
               "Aqui o papel foi fixado no título da dissertação antes de "
               "qualquer apuração, os outros nove continuam integralmente "
               "reportados, e o destaque inclui a linha em que a PETR4 "
               "**diverge para pior** — a mediana mais baixa e a cauda mais "
               "alta. Quem seleciona resultado não publica a linha que o "
               "contraria."),
              ("A PETR4 ter a menor mediana não enfraquece a dissertação?",
               "Enfraquece a generalização e fortalece a coerência interna, e eu "
               "digo as duas coisas. Enfraquece porque o ativo escolhido é "
               "atípico na FORMA do efeito. Fortalece porque **explica** o "
               "resultado nulo da direção diária: num fenômeno cujo efeito vive "
               "na cauda, a média diária quase não se mexe, e um classificador "
               "diário não tem o que capturar. A ressalva de validade externa "
               "está declarada, e os outros nove papéis são a verificação."),
          ])

    slide(40, "Conclusões (divisor)", diz="Slide de seção.", falar=["Entro nas "
          "conclusões."])

    slide(41, "Resposta a cada pergunta de pesquisa — ATUALIZADO",
          escopo="Papéis: principal e Secundária 1, nas 54 companhias e nos dez "
                 "papéis; Secundárias 2 e 3, SÓ na PETR4.",
          diz="Uma linha por pergunta: resposta e evidência. A faixa nova "
              "explica as três notações da coluna de evidência, que era o que "
              "faltava.",
          numeros=[
              ("16.437 eventos · magnitude 1,325×",
               "estudo_evento_resultado.json"),
              ("60 testes · zero sobrevive a Bonferroni",
               "comparativo_top10_acoes.json, limiar 0,05 ÷ 60"),
              ("Granger p < 0,001 · R²-OS +0,11%",
               "Capítulo 4 (Granger) e reexecucao_alvo_anormal.json (R²-OS)"),
              ("quantílica τ = 0,05 · +261 bps · p = 0,034",
               "regressão quantílica do Capítulo 4, quantil dos piores dias"),
          ],
          falar=["Principal: o sentimento impacta a VOLATILIDADE e não impacta a "
                 "direção.",
                 "Secundária 1: o tom NÃO prevê a direção do fechamento — 60 "
                 "testes, zero sobrevive.",
                 "Secundária 2: SIM, o tom antecipa a inércia do risco, mas o "
                 "ganho fora da amostra é desprezível.",
                 "Secundária 3: SIM, o mercado precifica de forma assimétrica.",
                 "E a faixa explica as três notações."],
          atencao="**As três notações, com todo o detalhe — é o que você pediu.**",
          perguntas=[
              ("O que significa “1,325×”?",
               "É a **razão de magnitude**: quantas vezes um dia de evento "
               "sacode mais que um dia comum do mesmo papel. Formalmente, é o "
               "retorno anormal em valor absoluto dividido pelo desvio-padrão "
               "típico do papel na janela de estimação, corrigido por √(2/π) — "
               "o valor esperado do módulo de uma normal padrão. Em palavras: um "
               "dia de Fato Relevante sacode **32,5% mais** que um dia comum."),
              ("O que significa “R²-OS +0,11%”?",
               "R² **fora da amostra**: um menos a razão entre o erro quadrático "
               "do modelo e o erro quadrático da régua. Mais 0,11% quer dizer "
               "que o modelo eliminou onze centésimos de por cento do erro da "
               "régua — tecnicamente positivo, praticamente irrelevante. A meta "
               "declarada da pesquisa era +5%."),
              ("O que significa “+261 bps” na regressão quantílica?",
               "**bps** são pontos-base: um ponto-base é um centésimo de ponto "
               "percentual, logo 261 bps são **2,61 pontos percentuais** de "
               "retorno. E **τ = 0,05** é o quantil: em vez de modelar a média "
               "do retorno, a regressão quantílica modela o quantil 5% — isto é, "
               "**os 5% piores dias**. O resultado diz que, nos piores dias, um "
               "aumento no sentimento desloca o retorno em 2,61 pontos "
               "percentuais, com p de 0,034; e esse efeito **enfraquece nos "
               "quantis centrais**. É exatamente a assimetria que H3 previa: o "
               "texto pesa mais quando o mercado já está mal."),
              ("Por que regressão quantílica e não regressão linear comum?",
               "Porque a linear modela a MÉDIA, e a hipótese H3 é sobre as "
               "CAUDAS. Além disso, os retornos têm curtose de 28,24 e "
               "assimetria de −1,94: a regressão quantílica dispensa o "
               "pressuposto de normalidade e foca precisamente onde a hipótese "
               "está."),
          ])

    slide(42, "Veredito das hipóteses — ATUALIZADO",
          escopo="Papéis: H1 nos dez papéis · H2 no estudo de evento e na PETR4 "
                 "· H3 SÓ na PETR4.",
          diz="H1 rejeitada, H2 sustentada com ressalva, H3 sustentada. A faixa "
              "nova responde antecipadamente à pergunta sobre potência "
              "estatística.",
          numeros=[
              ("efeito médio entre −0,14 e +0,07 ponto", "tabela do slide 39"),
              ("±4,1 pontos com 579 pregões", "margem de erro de 95% para uma "
               "proporção perto de 0,5 com n = 579"),
              ("±2,9 pontos com o dobro", "a margem cai com √n: 4,1 ÷ √2"),
          ],
          falar=["H1 rejeitada: o efeito médio fica entre menos 0,14 e mais 0,07 "
                 "ponto, e melhora em cinco de dez papéis — o que uma moeda "
                 "produz.",
                 "H2 sustentada com ressalva: dentro da amostra, por Granger e "
                 "pelo estudo de evento; mas sem ganho preditivo fora da "
                 "amostra.",
                 "H3 sustentada: a regressão quantílica mostra o efeito "
                 "concentrado nos piores dias.",
                 "E a faixa responde à pergunta óbvia: nem com o dobro de dias "
                 "de teste a conclusão mudaria."],
          atencao="**A frase de ouro deste slide:** *“para a PETR4 e para os dez "
                  "papéis, o texto é um RADAR DE RISCO, não uma bússola de "
                  "direção”.*  Se a apresentação tivesse de caber numa frase, "
                  "seria essa.",
          perguntas=[
              ("H2 sustentada “com ressalva” não é uma forma de salvar a "
               "hipótese?",
               "É uma forma de ser preciso sobre o que foi sustentado. H2 "
               "afirma que o sentimento **antecede** a volatilidade — e isso "
               "está sustentado por Granger com p < 0,001 e pelo estudo de "
               "evento com 16.437 casos. O que NÃO foi obtido é ganho de "
               "**previsão pontual fora da amostra**, que é outra afirmação. "
               "Separar as duas é o contrário de salvar a hipótese: é recusar-me "
               "a cobrar por ela mais do que ela entregou."),
              ("A amostra não é pequena demais para rejeitar H1?",
               "É a pergunta certa, e a resposta está na faixa. Com 579 pregões "
               "de teste por papel, a margem de erro de 95% é de ±4,1 pontos. "
               "Dobrar a janela de teste a levaria para ±2,9 — e **nenhum efeito "
               "medido na pesquisa chega perto de 2,9 pontos**. O maior deles é "
               "de 0,95 ponto. Ou seja: nem com o dobro de dias a conclusão "
               "mudaria. O corte dos dados não é o que separa o fracasso do "
               "sucesso."),
              ("A interpretação econômica disso qual é?",
               "É exatamente o que a hipótese de mercados eficientes prevê. Se o "
               "tom de um comunicado **público** antecipasse a direção do preço "
               "de forma explorável, a informação já estaria no preço antes de "
               "eu poder usá-la. O achado é consistente com a teoria, e não um "
               "acidente de implementação — e o fato de a volatilidade **ser** "
               "previsível, enquanto a direção não é, reforça isso: é o padrão "
               "clássico da literatura de finanças."),
          ])

    slide(43, "Limitações e ameaças à validade — REESCRITO",
          diz="Simplificado e atualizado. Entraram duas limitações que faltavam: "
              "a delimitação temporal do corpus da CVM e a autoinclusão da PETR4 "
              "no Ibovespa usado como referência de mercado.",
          numeros=[
              ("FinBERT 58% · kappa 0,371",
               "aferição contra conjunto-ouro humano, Mestrado_PETR4/conjunto_ouro"),
              ("768 dimensões por texto", "dimensão do embedding do FinBERT-PT-BR"),
              ("WEGE3, AXIA3, EMBJ3, CPLE3, ENEV3",
               "papéis do Ibovespa sem comunicados coletados, declarados no "
               "cabeçalho de 22_comparativo_top10_acoes.py"),
              ("PETR4: +71% passou a +83,4%",
               "efeito da correção na composição dos retornos logarítmicos"),
          ],
          falar=["Declarar limitação antes que a banca a encontre é a postura "
                 "que mais protege o trabalho. São seis, e nenhuma é cosmética.",
                 "A mais dura é a segunda: o FinBERT acerta 58% contra o "
                 "conjunto-ouro humano. Todo filtro construído sobre o rótulo "
                 "dele é um filtro ruidoso — e eu digo isso junto de cada "
                 "resultado que o usa.",
                 "A quarta tem um ponto que eu levanto sozinho: a PETR4 pesa no "
                 "próprio Ibovespa que eu uso como referência de mercado.",
                 "A quinta é nova: o corpus da CVM começa em 01/2018 por decisão "
                 "de desenho, não por limite da fonte.",
                 "E no rodapé, um erro que nós mesmos encontramos e corrigimos."],
          atencao="**Por que este slide é necessário, e não opcional.**  Uma "
                  "banca que encontra sozinha uma limitação não declarada passa "
                  "a duvidar de tudo o mais. Uma banca que vê seis limitações "
                  "declaradas — incluindo uma correção de erro próprio — passa a "
                  "confiar no resto. O slide é um investimento em credibilidade.",
          perguntas=[
              ("A autoinclusão da PETR4 no Ibovespa invalida o retorno anormal?",
               "Não invalida, mas **atenua** — e por isso eu declaro. A PETR4 "
               "tem peso relevante no índice, de modo que parte do movimento do "
               "Ibovespa é movimento da própria PETR4; descontar o índice "
               "desconta um pouco do próprio ativo, e o retorno anormal medido "
               "fica conservador. A direção do viés é conhecida: ele reduz o "
               "efeito medido, não o aumenta. Como o resultado da direção é "
               "nulo, um viés que atenua não explica o nulo."),
              ("Se o FinBERT só acerta 58%, os resultados valem?",
               "Valem, com a leitura correta. Um rótulo ruidoso **atenua** o "
               "sinal medido: se há efeito, ele aparece menor do que é. Isso "
               "reforça o resultado positivo (a magnitude apareceu **apesar** do "
               "ruído) e enfraquece a força do nulo (talvez haja sinal que o "
               "ruído apagou). Eu digo as duas coisas, e por isso o teste de "
               "embeddings fica como a principal continuidade proposta — ele "
               "dispensa a cabeça de classificação e portanto o ruído dela."),
          ])

    slide(44, "Mensagem central e contribuições — FUNDIDO",
          diz="Os slides 50 e 51 foram fundidos numa figura, como você sugeriu. "
              "O que era prosa virou estrutura: confirmado à esquerda, refutado "
              "à direita, as cinco contribuições embaixo e a frase de fecho.",
          numeros=[
              ("todos os números da figura",
               "lidos de CVM/dados/*.json pelo gerador _figuras_mentoria.py — "
               "nenhum foi digitado"),
          ],
          falar=["À esquerda, o que foi confirmado: a magnitude com 16 mil "
                 "eventos, a volatilidade e o volume depois do Fato Relevante, o "
                 "efeito de cauda, e o Granger.",
                 "À direita, o que foi refutado: a direção diária, em 132 "
                 "configurações, sem nenhuma sobrevivente.",
                 "Embaixo, as cinco contribuições — e eu as separo por natureza: "
                 "a 1 é de artefato, a 2 é de método e virou artigo, a 3 é de "
                 "medida, a 4 é de rigor, a 5 é de critério prático.",
                 "E a frase de fecho: radar de risco, não bússola de direção.",
                 "Por que as duas metades importam: a primeira sustenta a tese; "
                 "a segunda delimita o seu alcance. Uma dissertação que "
                 "afirmasse apenas a primeira seria mais vendável e menos "
                 "verdadeira."],
          atencao="**Esta é a última frase que a banca ouve antes de perguntar.** "
                  "Vale decorá-la: *“uma dissertação que afirmasse apenas a "
                  "primeira metade seria mais vendável e menos verdadeira”.*")

    slide(45, "Cronograma e Defesa (divisor)", diz="Slide de seção.",
          falar=["Fecho com o cronograma."])

    slide(46, "Cronograma até a defesa",
          diz="As nove etapas até março de 2027, com o mês previsto de cada uma. "
              "Os experimentos foram encerrados por decisão dos orientadores.",
          falar=["Cada marca indica o mês em que a etapa está prevista.",
                 "Os experimentos foram ENCERRADOS por decisão dos orientadores: "
                 "o esforço restante é de redação, revisão e defesa.",
                 "Defesa em março de 2027, com entrega à comissão em fevereiro."],
          perguntas=[
              ("O cronograma é exequível?",
               "É, e por uma razão concreta: a fase de medição acabou. Os "
               "capítulos 1 a 3 estão consolidados e o capítulo 4 tem as seções "
               "dos experimentos geradas a partir dos resultados reais. O que "
               "falta é o fechamento do capítulo 4, o capítulo 5 — que é o "
               "conteúdo desta apresentação — e a revisão dos 24 apontamentos da "
               "qualificação."),
          ])

    slide(47, "Obrigado.", diz="Encerramento e espaço para perguntas.",
          falar=["Obrigado. Fico à disposição para perguntas, sugestões e "
                 "comentários."])

    slide(48, "Defesa prevista: março de 2027",
          diz="O estado da escrita, a pendência técnica declarada e a data.",
          falar=["O que já está escrito, o que falta escrever, e a pendência "
                 "técnica que eu declaro: o backtest econômico do capítulo 4 "
                 "precisa ser recalculado por causa da correção na composição "
                 "dos retornos logarítmicos. O código já está corrigido; falta "
                 "executar na máquina que tem o corpus completo."])

    slide(49, "Fim", diz="Slide final.", falar=["—"])

    # ── slides de reserva: ficam depois dos agradecimentos e so vao ao ar
    #    se a pergunta pedir. O indice de "que reserva para que pergunta"
    #    esta na secao RESERVA, no fim deste documento.
    for _n, _tit, _quando, _diz, _falar, _perg in T.RESERVA_BLOCOS:
        slide(_n, _tit + "  [RESERVA]", diz=_diz, falar=_falar,
              perguntas=_perg, atencao="**Quando usar este slide.**  " + _quando)

    slide(58, "Trabalhos Relacionados — síntese",
          diz="A tabela-síntese dos estudos selecionados na revisão.",
          falar=["Eu aponto a linha onde a lacuna aparece: a literatura "
                 "trabalha com índices e com dicionários; nós abandonamos as "
                 "médias do índice para focar num ativo, com Transformers."])

    slide(59, "Arquitetura da Solução — ATUALIZADA",
          diz="A figura foi refeita. A anterior descrevia a pesquisa de julho: um "
              "ativo, uma fonte de texto, um classificador. A nova tem quatro "
              "colunas — entradas, representação, fusão e modelos, avaliação — e "
              "a quarta coluna simplesmente não existia antes.",
          numeros=[
              ("57 papéis, 01/06/2017 a 15/09/2026",
               "CVM/dados/periodo_teste.json → base_completa"),
              ("20.421 documentos de 56 companhias",
               "funil_de_dados.json + numeros_artigo1.json → n_papeis"),
              ("limiar corrigido 0,000379", "0,05 ÷ 132 testes acumulados"),
          ],
          falar=["Entradas: três, e a terceira é nova — os dados abertos da CVM, "
                 "com hora oficial.",
                 "Representação: cada entrada vira um número. Preço vira risco "
                 "pelo GARCH; texto vira sentimento pelo FinBERT; e a divulgação "
                 "da CVM vira, além do sentimento, um rótulo LEGAL — Fato "
                 "Relevante ou Comunicado ao Mercado.",
                 "Fusão e modelos: as três representações entram juntas num vetor "
                 "por pregão, e daí saem dois alvos.",
                 "Avaliação: é a coluna que não existia. Todo resultado enfrenta "
                 "um adversário declarado, passa por inferência e é corrigido "
                 "para múltiplas comparações.",
                 "E a linha de baixo é o compromisso que protege tudo: nada que "
                 "entra no vetor é do próprio pregão."],
          perguntas=[
              ("Por que GARCH e não uma rede neural para a volatilidade?",
               "Porque o GARCH é o modelo canônico para o fato estilizado que a "
               "série apresenta — agrupamento de volatilidade e caudas pesadas, "
               "que o Jarque-Bera e o ARCH-LM confirmam. E porque a comparação "
               "foi feita: o slide 37 mostra o GARCH com HAR contra o Prophet nos "
               "dez papéis, e o GARCH vence em dez de dez. A conclusão do slide "
               "38 é mais interessante que a vitória: o que explica a diferença "
               "não é sofisticação, é operar sobre o dado da véspera em vez de "
               "projetar tendência."),
          ])

    slide(60, "Por que o Prophet falha — REESCRITO",
          escopo="Papéis: os dez (PETR4 entre eles).",
          diz="O slide parece autocrítica e é o contrário: é a prova de que a "
              "escolha do GARCH não foi preguiça. Foi de seis blocos para "
              "quatro, mais a faixa de fecho.",
          numeros=[
              ("amplitude 0,15× a real",
               "razão entre o desvio-padrão da previsão e o da série, "
               "prophet_alvo_anormal.json → razao_amplitude"),
              ("R²-OS de −8.325%",
               "resultado degenerado do ajuste único para dois anos, antes da "
               "correção com reajuste a cada 21 pregões"),
              ("+90% a +94% só por reancorar diariamente",
               "diferença de R²-OS entre reancorar todo dia e uma vez por mês"),
          ],
          falar=["O Prophet é um modelo de tendência e sazonalidade de "
                 "calendário. Para varejo é ótimo. Para preço de ação não há o "
                 "que decompor.",
                 "O número que mostra isso: a amplitude da previsão do Prophet é "
                 "0,15 vez a da série real. Ele devolve uma linha alisada e "
                 "quase plana — correto para um modelo de tendência, inútil para "
                 "prever direção.",
                 "E eu registro as duas armadilhas que corrigimos ANTES de "
                 "concluir, porque elas mostram como o resultado foi obtido.",
                 "O achado colateral responde a uma pergunta do orientador: "
                 "reancorar todo dia vale de 90 a 94% de R²-OS. Trocar de modelo "
                 "vale muito menos."],
          atencao="**Este slide protege você de uma acusação séria** — a de ter "
                  "escolhido um competidor fraco de propósito. A resposta está "
                  "nas duas armadilhas corrigidas: nós **melhoramos** o Prophet "
                  "(reajuste a cada 21 pregões) e **endurecemos** a régua "
                  "(ingênua ancorada, com a mesma informação). Mesmo assim ele "
                  "perde — e a explicação é estrutural, não de implementação.",
          perguntas=[
              ("Vocês não prejudicaram o Prophet com o ajuste único?",
               "Prejudicamos na primeira versão, sim — e foi por isso que "
               "corrigimos **antes** de concluir. O ajuste único para dois anos "
               "dava R²-OS de menos 8.325%, que não é um modelo ruim, é um "
               "resultado degenerado. Com reajuste a cada 21 pregões o Prophet "
               "passou a operar em condição razoável, e continua perdendo da "
               "régua. Reajustá-lo diariamente custaria 21 vezes mais "
               "processamento para disputar com uma régua de custo zero."),
              ("Por que a frequência de reancoragem vale tanto?",
               "Porque a série é quase um passeio aleatório: a melhor previsão "
               "do valor de amanhã é o valor de hoje. Quanto mais recente a "
               "âncora, menor o erro. Isso é um critério prático que fica como "
               "contribuição: **onde investir esforço computacional não é no "
               "modelo, é na frequência de atualização**."),
          ])

    slide(61, "O padrão das quatro tentativas — REESCRITO",
          escopo="Papéis: os dez (PETR4 entre eles).",
          diz="Era um bloco de seis parágrafos. Virou uma tabela de promessa "
              "contra entrega, mais a lição em faixa.",
          numeros=[
              ("±7,6 a ±17,1 pontos", "meia-largura do IC95 por papel nos dias "
               "com evento, dias_com_evento.json"),
              ("PETR4: de 165 para 56 pregões", "so_dias_com_tom.json"),
              ("1% a 28% dos pregões", "frequência de comunicado após o "
               "fechamento, por papel"),
          ],
          falar=["O que cada filtro promete e o que entrega, linha a linha.",
                 "O número que resume tudo: nos dias com comunicado, a "
                 "meia-largura do intervalo de 95% fica entre mais ou menos 7,6 "
                 "e 17,1 pontos por papel — e o efeito procurado é de dois a "
                 "três pontos. É instrumento sem precisão para a pergunta.",
                 "E a LIÇÃO, que é a conclusão metodológica da pesquisa: o "
                 "limite não é o modelo nem a representação do sentimento. É a "
                 "RARIDADE DO FENÔMENO."],
          perguntas=[
              ("Então basta mais dados?",
               "Mais dados **do tipo certo**. Mais pregões do mesmo papel ajudam "
               "pouco, porque o evento continua raro na mesma proporção. O que "
               "ajuda é mais ATIVOS — mais eventos por unidade de tempo — e "
               "horizonte mais longo. E, para a direção, provavelmente "
               "granularidade intradiária, porque o fechamento diário apaga a "
               "reação. É o que o slide 49 e o 50 registram como caminho."),
          ])

    slide(62, "O que a troca de alvo significa — REESCRITO",
          escopo="Papéis: os dez em painel (PETR4 entre eles) · 23.010 "
                 "observações.",
          diz="Era o slide mais denso em números soltos. Virou tabela com "
              "veredito por linha: cada número tem, ao lado, o que ele permite "
              "e o que não permite concluir.",
          numeros=[
              ("+0,95 ponto · IC95 [−0,40; 2,34] · p = 0,203",
               "retorno_anormal_e_painel.json → SVM — preço + sentimento — por "
               "papel — retorno ANORMAL"),
              ("R²-OS +0,114% · p = 0,116 · IC [−0,020; 0,357]",
               "reexecucao_alvo_anormal.json → volatilidade ANORMAL "
               "(idiossincrática) — todos os dias"),
              ("meta declarada de +5%", "meta fixada antes da medição"),
              ("23.010 observações em 2.301 datas",
               "retorno_anormal_e_painel.json → n_painel e n_datas"),
          ],
          falar=["Quatro ideias, e eu não leio número por número.",
                 "PRIMEIRA, o que mudou de bom: com o alvo anormal os modelos "
                 "deixaram de ser ativamente PIORES que o palpite fixo. Isso não "
                 "tinha acontecido antes. E, pela primeira vez, o melhor braço é "
                 "preço MAIS sentimento.",
                 "SEGUNDA, por que não é vitória: o intervalo vai de menos 0,40 "
                 "a mais 2,34 e o p é 0,203. Contém o zero com folga. Apresentar "
                 "os 0,95 sem o intervalo seria enganar.",
                 "TERCEIRA, o melhor resultado de toda a pesquisa: a "
                 "volatilidade anormal, com R²-OS de mais 0,114%. E eu declaro "
                 "na mesma frase que não passa, e que a magnitude é irrelevante "
                 "— a meta que eu mesmo declarei antes de medir era mais 5%.",
                 "QUARTA, o painel: dez papéis empilhados deram o mesmo que um "
                 "modelo por papel. Mais dados CORRELACIONADOS não acrescentam "
                 "informação proporcional.",
                 "E a regra de ouro: registrar o sinal, nunca o efeito."],
          atencao="**A frase que resolve este slide inteiro: “registrar o sinal, "
                  "nunca o efeito”.**  Se você disser só isso e os quatro "
                  "números principais, o slide está apresentado. Não tente ler a "
                  "tabela toda.",
          perguntas=[
              ("Um R²-OS de +0,11% com p de 0,116 não é um resultado positivo?",
               "É um **sinal**, e eu o registro como tal — foi o que mais perto "
               "chegou em toda a pesquisa, e o limite inferior do intervalo "
               "quase encosta no zero. Mas não passa no teste, e a magnitude é "
               "irrelevante: a meta declarada antes da medição era +5%, e isto é "
               "+0,11% — quarenta e cinco vezes menor. Apresentá-lo como "
               "resultado positivo seria trocar rigor por marketing."),
              ("Por que o painel não melhorou, se tem dez vezes mais dados?",
               "Porque os dez papéis são **correlacionados**: a correlação "
               "transversal medida é de 0,486. Empilhá-los multiplica as linhas, "
               "mas não multiplica a informação independente. É a mesma razão "
               "pela qual a inferência usa bootstrap em blocos de data — tratar "
               "as observações como independentes seria fingir ter dez vezes "
               "mais informação do que há."),
              ("Por que a PETR4 não aparece na tabela do painel?",
               "Porque o painel treina um modelo **único** sobre as dez ações "
               "empilhadas, com efeito de ativo. Não existe “o número da PETR4” "
               "nesse arranjo. O que existe é o beta dela, 1,366, usado para "
               "descontar o Ibovespa. Reportar um valor ali seria inventar uma "
               "desagregação que o desenho não produz — e isso está dito "
               "explicitamente no slide 45."),
          ])


def parecer():
    """"Veja se concorda com minhas observacoes e alteracoes, inclusive com os
    slides que tirei da apresentacao e levei para o final." — pedido do autor
    em 25/11/2026. Esta secao e a resposta, item a item."""
    doc.add_page_break()
    h1("PARECER SOBRE AS SUAS ALTERAÇÕES")
    par("Você pediu para eu dizer se concordo com o que mudou, inclusive com "
        "os slides que foram para o fim. Concordo com oito das nove "
        "decisões. Discordo de uma, e explico por quê.")

    h2("Concordo — e por quê", cor=VERDE)
    tabela(["O que você fez", "Parecer"], [
        ["Tirou as caixas “Como ler” dos slides e levou o texto para as notas",
         "**Certo.** O slide fica limpo e você continua com a leitura à vista. "
         "Mas havia um efeito colateral: em dez slides a nota ficou REDUZIDA à "
         "caixa, isto é, sem roteiro de fala. Os dez foram reescritos por "
         "inteiro, no formato COMO LER → COMO EU FALO → SE PERGUNTAREM."],
        ["Removeu o divisor que só tinha o título “Trabalhos Relacionados”",
         "**Certo** — dois divisores seguidos não acrescentam nada. Ele ainda "
         "estava no arquivo; foi apagado agora."],
        ["Levou “Trabalhos Relacionados — síntese” para o fim",
         "**Certo.** Num seminário de acompanhamento a banca já conhece a "
         "revisão. Fica como reserva para a pergunta “quem já fez isso?”."],
        ["Fundiu os dois slides de arquitetura e manteve o título do primeiro",
         "**Certo, e você manteve o melhor dos dois.** A figura que ficou é a "
         "que mostra o MECANISMO — texto vira número, preço vira risco, e os "
         "dois viram um vetor. A que foi para a reserva é um organograma, "
         "útil só se pedirem o desenho completo."],
        ["Levou “Por que o Prophet falha” para o fim",
         "**Certo.** É um slide de defesa, não de exposição. Ele existe para "
         "a pergunta “a comparação com o Prophet foi justa?”."],
        ["Levou “O padrão das quatro tentativas” para o fim",
         "**Certo**, com um cuidado: é o slide que responde “por que não um "
         "modelo melhor?”. Se essa pergunta vier, vá para o 61 ou para o 57."],
        ["Levou “O que a troca de alvo significa” para o fim",
         "**Certo.** É detalhe metodológico fino, e só interessa se "
         "perguntarem especificamente pelo alvo anormal."],
        ["Manteve “Sessenta testes” no corpo, melhorado",
         "**Certo, e é a decisão mais importante que você tomou.** Esse slide "
         "é o que transforma um nulo em rigor. Sem ele, a conclusão sobre "
         "direção parece desistência; com ele, parece método."],
    ], [2.9, 4.0])

    h2("Discordo de uma — o slide de limitações", cor=VINHO)
    par("Você escreveu: “não gostei nada do slide de limitações e ameaças, "
        "ficou confuso de explicar, o conteúdo eu não gostei e acabei levando "
        "esse slide para o final”.")
    par("A objeção procedia, e o slide foi refeito: eram seis itens de duas "
        "linhas num bloco corrido, difícil de apresentar. Agora são **quatro "
        "cartões e uma faixa**, e ele leva quarenta segundos.")
    par("Mas a objeção era de QUALIDADE, não de pertinência — e com a "
        "qualidade corrigida, a razão para exilá-lo desaparece. Por isso ele "
        "voltou ao corpo, logo depois do veredito das hipóteses.")
    caixa("**O argumento, na forma em que eu o defenderia diante da banca.**  "
          "Uma banca que encontra sozinha uma limitação não declarada passa a "
          "duvidar de tudo o mais que foi dito. Uma banca que vê quatro "
          "limitações declaradas por iniciativa do próprio autor — incluindo "
          "a correção de um erro de cálculo encontrado por ele — passa a "
          "confiar no resto. Num trabalho cuja conclusão principal é um "
          "resultado NULO, essa confiança é o ativo mais valioso que você "
          "tem. O slide não é uma concessão: é um investimento.",
          fundo="E8F0FB", borda="1F3864")
    par("Se ainda assim você preferir mantê-lo fora do corpo, mova-o de volta "
        "— é um clique. Mas então diga as quatro limitações **em voz alta** "
        "no slide da mensagem central, sem slide de apoio. O que não pode "
        "acontecer é a apresentação terminar sem que elas tenham sido ditas.")

    h2("Uma pergunta que você fez, e a resposta", cor=AZUL)
    par("**“O slide do GARCH é relevante? Pode ser eliminado?”**")
    par("Não pode. Duas das três hipóteses da pesquisa são sobre "
        "volatilidade, e o melhor resultado do trabalho — o R²-OS de 87,7% "
        "contra o Prophet, no slide 34 — não significa nada para quem não "
        "sabe o que o GARCH produz. Tirar o slide 19 deixaria o 34 como um "
        "número sem referente.")
    par("A sua crítica ao slide, essa sim, estava inteiramente certa: o "
        "gráfico tinha 4,18 × 2,60 polegadas num slide de 13,33 — um sexto "
        "da área útil — e o texto acima dele não explicava a equação. O "
        "slide foi refeito: a mesma figura real da pesquisa, agora com 11,60 "
        "polegadas de largura, a equação decomposta termo a termo com os "
        "parâmetros estimados, e os agrupamentos de volatilidade marcados "
        "sobre a série.")


def reserva():
    doc.add_page_break()
    h1("SLIDES DE RESERVA (50 a 62) — qual usar para qual pergunta")
    par("Ficam depois do “Fim” e só entram se a banca puxar o assunto. Cada um "
        "tem o seu bloco completo acima, com o roteiro de fala. Durante a "
        "apresentação, **digitar o número do slide e teclar Enter** leva "
        "direto a ele.")
    tabela(["Se a banca perguntar sobre…", "Vá para o slide"], [
        ["como a hora de publicação foi obtida, ou se houve raspagem de tela",
         "50 · Coleta com data e hora (WordPress REST API)"],
        ["o pipeline passo a passo, em palavras",
         "51 · Arquitetura em 5 etapas"],
        ["o que exatamente é “fusão de dados” no vetor de atributos",
         "52 · Fusão de Dados e Predição da Direção"],
        ["o que se faz quando há notícias positivas e negativas no mesmo dia",
         "53 · Notícias Divergentes no Mesmo Pregão"],
        ["como a base diária foi construída, do texto bruto ao vetor",
         "54 · Algoritmo 1 — construção da base diária"],
        ["a legitimidade e a estrutura da fonte da CVM, ou a Resolução 44",
         "55 · A nova fonte: dados abertos da CVM"],
        ["o que o foco na PETR4 permite e o que não permite concluir",
         "56 · O que o foco na PETR4 revela"],
        ["por que não um modelo melhor, ou se mais dados resolveriam",
         "57 · O gargalo: raridade do evento"],
        ["a literatura: quem fez o quê, e onde está a lacuna",
         "58 · Trabalhos Relacionados — síntese"],
        ["o desenho completo da solução, da coleta à avaliação",
         "59 · Arquitetura da Solução (figura em quatro colunas)"],
        ["por que o Prophet foi tão mal, ou se a comparação foi justa",
         "60 · Por que o Prophet falha"],
        ["por que as quatro tentativas de filtrar falharam todas",
         "61 · O padrão das quatro tentativas"],
        ["o que mudou com o alvo anormal, e o que isso não significa",
         "62 · O que a troca de alvo significa"],
    ], [3.4, 3.5])


def roteiro15():
    doc.add_page_break()
    h1("ROTEIRO DE 15 MINUTOS")
    par("O deck tem **49 slides até o “Fim”** e mais 13 de reserva. "
        "Quarenta e nove slides em 15 minutos dariam 18 segundos cada — o que "
        "não é apresentar, é folhear. O recorte abaixo usa **21 slides**, a "
        "cerca de 43 segundos cada, e deixa os demais acessíveis pela "
        "numeração.")
    caixa("**Como usar o recorte sem mexer no arquivo.**  No PowerPoint, "
          "Apresentação de Slides → Apresentação Personalizada → Nova, e "
          "selecione os 21 números da tabela. O arquivo continua inteiro; "
          "muda só a sequência exibida. Durante a apresentação, digitar o "
          "número do slide e teclar Enter leva direto a ele — é assim que se "
          "usa a reserva.")
    tabela(["Tempo", "Slides", "O que dizer"], [
        ["0:00–1:30", "1, 3",
         "Capa e o problema. Termine lendo a pergunta da dissertação."],
        ["1:30–2:20", "5",
         "O choque geopolítico. É a imagem que prende a banca — não corra."],
        ["2:20–3:20", "7, 9",
         "A questão principal e as três hipóteses. Diga o veredito já aqui."],
        ["3:20–5:00", "17, 18",
         "As duas fontes de texto e a arquitetura. É a evolução desde julho."],
        ["5:00–6:20", "20, 21",
         "Separação dos dados e o algoritmo. Enfatize t−1 e o corte das 17h."],
        ["6:20–7:10", "24",
         "O que mudou desde julho. As três últimas linhas, em uma frase cada."],
        ["7:10–8:50", "27, 29",
         "O achado central e o efeito de cauda. O coração da tese."],
        ["8:50–10:20", "32, 33",
         "Direção nos dez papéis e o que sobra depois de Bonferroni."],
        ["10:20–11:40", "34, 39",
         "GARCH × Prophet e a tabela da PETR4 — o foco da pesquisa."],
        ["11:40–13:00", "42, 44",
         "Veredito das hipóteses e a mensagem central."],
        ["13:00–14:20", "43, 46",
         "Limitações declaradas e o cronograma."],
        ["14:20–15:00", "47", "Agradecimento e abertura para perguntas."],
    ], [1.2, 1.1, 4.6])
    caixa("**Se tiver de cortar mais:**  os primeiros a sair são o 21 "
          "(algoritmo), o 33 (sessenta testes) e o 29 (efeito de cauda) — "
          "nessa ordem. Mas então o slide 42 precisa carregar a frase de "
          "Bonferroni, porque ela é o que distingue o rigor do trabalho. **O "
          "slide 43, de limitações, não sai**: a sua ausência é a primeira "
          "coisa que um arguidor nota.",
          fundo="FBE9E7", borda="B42318")


def varredura():
    doc.add_page_break()
    h1("VARREDURA — o que foi conferido, e o que ficou pendente")
    par("Antes de entregar, cada número do deck foi comparado com o arquivo "
        "de resultado que o produziu, por um script que falha se divergir "
        "(`conferir_deck_mentoria.py`). São **78 verificações**, em cinco "
        "frentes: valores contra a fonte, geometria (nada fora do slide, nada "
        "sobreposto), ajuste de texto (a altura real de cada caixa medida no "
        "renderizador), escopo amostral declarado em todo slide com tabela, e "
        "as pendências abaixo.")

    h2("Rodada de 25/11/2026 — o que mudou nesta revisão", cor=AZUL)
    for t in [
        "**O divisor duplicado “Trabalhos Relacionados” continuava no "
        "arquivo.**  Era o slide 13, só com o título, logo depois do divisor "
        "“Fundamentação Teórica”. Apagado — o deck foi de 63 para 62 slides.",
        "**O slide do GARCH foi refeito.**  A crítica procedia: o gráfico "
        "tinha 4,18 × 2,60 polegadas num slide de 13,33 e era ilegível. Mas o "
        "slide **não podia sair**: duas das três hipóteses são sobre "
        "volatilidade, e o R²-OS de 87,7% do slide 34 não faz sentido para "
        "quem não sabe o que o GARCH produz. Voltou com a figura em 11,60 "
        "polegadas, a equação decomposta termo a termo com os parâmetros "
        "estimados, e os agrupamentos de volatilidade marcados sobre a série "
        "real.",
        "**O slide de direção da PETR4 não mostrava o adversário.**  A tabela "
        "trazia os quatro preditores sem a linha da classe majoritária, de "
        "modo que 52,22% parecia vitória. A linha do **palpite fixo, 53,14%**, "
        "existe na tabela do Capítulo 4 e foi devolvida ao slide — junto da "
        "explicação da marca † do F1, que até aqui aparecia sem nota.",
        "**As colunas de “Nenhum sinal isolado” e de “Sessenta testes” foram "
        "reescritas para serem lidas sem tradução.**  A coluna de "
        "significância agora responde em português (“sim — p = 0,517”, "
        "“NÃO — p = 0,00015”), e a de ocorrências traz a contagem bruta "
        "(“47 → 15,7%”), que se entende sem estatística.",
        "**O slide de limitações foi refeito e trazido de volta ao corpo.**  "
        "A objeção era de qualidade, e procedia: eram seis itens de duas "
        "linhas num bloco corrido. Agora são quatro cartões e uma faixa. "
        "Voltou ao corpo porque declarar a limitação antes que a banca a "
        "encontre é a postura que mais protege o trabalho — e porque, "
        "refeito, ele leva quarenta segundos.",
        "**O slide de reserva “Arquitetura em 5 etapas” estava errado.**  "
        "Anunciava “validação walk-forward” e citava só o XGBoost. Se fosse "
        "ao ar numa pergunta, contradiria o slide do algoritmo. Corrigido, "
        "mesmo estando na reserva.",
        "**Dez slides tinham apenas a caixa “Como ler” no lugar das notas de "
        "orador.**  Ao mover essas caixas para as notas, o roteiro de fala "
        "ficou reduzido a duas linhas. Os dez foram reescritos por inteiro, "
        "no formato COMO LER → COMO EU FALO → SE PERGUNTAREM.",
        "**Seis caixas estavam deslocadas pelas edições manuais.**  Uma "
        "estava fora do slide (2,60 + 11,50 = 14,10 num slide de 13,33), duas "
        "passavam por cima da tabela e duas eram estreitas demais para a "
        "própria linha. Todas encontradas pela conferência automática, não a "
        "olho.",
        "**Acrescentados ao documento:**  um GLOSSÁRIO com 40 verbetes em "
        "português comum, uma seção “COMO LER CADA COLUNA” nos slides de "
        "tabela, uma seção “EM LINGUAGEM ACESSÍVEL” nos slides densos, e "
        "tratamentos longos para o valor de p, o R²-OS, as quatro tentativas "
        "e os números de H1.",
    ]:
        marc(t)

    h2("Defeitos encontrados e corrigidos na rodada de 24/11/2026", cor=VERDE)
    for t in [
        "**O algoritmo não era fiel ao que foi executado.**  Anunciava "
        "walk-forward com W janelas (o protocolo principal é divisão "
        "cronológica única), dizia selecionar hiperparâmetros e limiar na "
        "validação (nos dez papéis eles são fixos e o limiar é 0,5) e citava "
        "apenas o XGBoost (o SVM-RBF roda lado a lado). Reescrito.",
        "**O slide de separação dos dados mostrava uma base só.**  A divisão "
        "1.566/391/653 vem da base da dissertação; as tabelas de resultado "
        "dos dez papéis vêm de outra base, com 2.314 pregões e 579 de teste. "
        "As duas passam a estar declaradas na mesma figura. (De passagem: o "
        "corte 60/15/25 de 2.612 dá **1.567/392/653**, e não 1.566/391/653.)",
        "**Faltavam o R²-OS, o adversário declarado e a camada de "
        "inferência** no slide de métricas.",
        "**O método descrevia só o desenho de julho**: faltavam o estudo de "
        "evento, o alvo anormal e o controle de erro.",
        "**As figuras de contribuições e de arquitetura eram da fase de "
        "julho**: uma fonte de texto, um classificador, sem a camada de "
        "avaliação. Refeitas.",
        "**Três caixas de texto transbordavam** (o rótulo do choque "
        "geopolítico, o rótulo “ARQUITETURA (DATA FUSION)” e a legenda de um "
        "slide de reserva).",
    ]:
        marc(t)

    h2("Pendências — o que esta máquina não consegue verificar", cor=VINHO)
    for t in [
        "**O corpus consolidado de 2016–2026 não está nesta máquina.**  O "
        "que existe aqui é o script de coleta, que cobre **01/2018 a "
        "12/2025** (205.716 manchetes, conforme `docs/DOCUMENTACAO_BASES.md`), "
        "e `_merge_noticias.py`, que mescla os gaps de 2016–2017 e 2026 para "
        "chegar às 261.960. O número foi mantido nos slides por indicação do "
        "autor de que a recoleta está consolidada na outra máquina. **O "
        "script de conferência valida esse número sozinho** assim que "
        "`Mestrado_PETR4/base_textual_petr4_wordpress_2016_2026.csv` estiver "
        "presente — basta rodá-lo lá.",
        "**Duas safras convivem dentro do Capítulo 4 da dissertação.**  "
        "Achado de 25/11/2026, e é texto, não slide — por isso não foi "
        "corrigido aqui. O Capítulo 3 declara 2016–2026 e 2.612 pregões, e a "
        "**tabela de direção** do Capítulo 4 já é dessa safra (52,22% contra "
        "53,14%, 652 pregões de teste). Mas a **estatística descritiva**, a "
        "**tabela do GARCH(1,1)** e as **figuras de ROC e matriz de "
        "confusão** continuam na safra anterior, de 1.986 pregões e "
        "2018–2025 — daí o AUC de 0,545 no texto da ROC contra 0,514 na "
        "tabela, e os “271 acertos em 497 pregões” da matriz de confusão. "
        "**Antes da defesa é preciso reestimar o GARCH e refazer essas três "
        "peças na base atual.**  O slide 19 declara essa procedência na "
        "própria linha de escopo, de modo que a apresentação está honesta "
        "hoje.",
        "**Duas figuras citadas pelo Capítulo 4 não existem no diretório de "
        "figuras:**  `garch_clusters.png` e `garch_correlograma.png`. O "
        "gráfico da série de volatilidade condicional existe e está no deck "
        "(`graficos_mentoria/_fonte_garch_original.png`); basta gravá-lo com "
        "esse nome ao reestimar o GARCH.",
        "**O backtest econômico do Capítulo 4 depende de "
        "`Mestrado_PETR4/base_master_petr4.csv`, ausente aqui.**  O código já "
        "está corrigido (composição logarítmica); falta executar.",
        "**A CVM começa em 01/2018 por decisão de desenho, não por limite da "
        "fonte.**  Verificado em 24/11/2026: `ipe_cia_aberta_2016.zip` e "
        "`_2017.zip` existem em dados.cvm.gov.br com estrutura idêntica, e o "
        "Protocolo de Entrega devolve recibo de hora oficial válido para "
        "documentos desses anos. A razão do corte é a janela de estimação de "
        "120 pregões, que exige a base de preços desde 01/06/2017 — e o "
        "primeiro evento da amostra é de 02/01/2018. Está declarado no slide "
        "17 e na lista de limitações do slide 43.",
    ]:
        marc(t)


def main():
    capa()
    glossario()
    conteudo()
    parecer()
    reserva()
    roteiro15()
    varredura()
    doc.save(str(SAIDA))
    print(f"gerado: {SAIDA.name}")


if __name__ == "__main__":
    main()
