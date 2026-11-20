# -*- coding: utf-8 -*-
# ==============================================================================
#  _gerar_guia.py — gera 01_GUIA_PARA_APRESENTAR.docx
#
#  O documento que o Vanderlei le ANTES do seminario: explica em linguagem
#  comum cada numero que esta na apresentacao, o que dizer em cada bloco, e
#  como responder as perguntas que a banca costuma fazer.
#
#  Le os mesmos JSON que a apresentacao, para que nenhum numero divirja.
#
#  Uso: python _gerar_guia.py
# ==============================================================================
import json
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor, Inches

from _escopo import escopo_de

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"
SAIDA = AQUI / "01_GUIA_PARA_APRESENTAR.docx"

AZUL = RGBColor(0x1F, 0x38, 0x64)
CINZA = RGBColor(0x59, 0x59, 0x59)
VINHO = RGBColor(0x81, 0x05, 0x39)


def jload(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


A1 = jload("numeros_artigo1.json")
EV = jload("estudo_evento_resultado.json")
MOV = jload("quanto_a_noticia_move.json")
PGX = jload("prophet_vs_garch_svm_xgboost.json")
SIM = jload("simulacao_reais_por_investidor.json")
PAN = jload("retorno_anormal_e_painel.json")
REX = jload("reexecucao_alvo_anormal.json")
PER = jload("periodo_teste.json")
FUN = jload("funil_de_dados.json")
EPP = jload("estudo_evento_por_papel.json")
JAN = jload("janelas_do_evento.json")      # as 4 janelas, decompostas dia a dia
FOCO = jload("petr4_em_foco.json")         # o ativo central ao lado de cada agregado
TICKERS = list(PGX["papeis"].keys())


def num(x, c=1):
    return f"{x:,.{c}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def dbr(iso):
    return "/".join(reversed(iso.split("-")))


JANELA = f"{dbr(PER['teste']['inicio'])} a {dbr(PER['teste']['fim'])}"
N_TESTE = PER["teste"]["pregoes"]
ANOS = str(PER["teste"]["anos"]).replace(".", ",")

doc = Document()
st = doc.styles["Normal"]
st.font.name = "Arial"
st.font.size = Pt(11)
for sec in doc.sections:
    sec.left_margin = sec.right_margin = Inches(0.9)
    sec.top_margin = sec.bottom_margin = Inches(0.8)


def h1(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(18)
    p.paragraph_format.space_after = Pt(8)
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


def h2(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(13)
    p.paragraph_format.space_after = Pt(5)
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(12.5)
    r.font.color.rgb = AZUL
    return p


def par(t, size=11, it=False, cor=None, antes=0, depois=7):
    """Texto com **negrito** interpretado."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(antes)
    p.paragraph_format.space_after = Pt(depois)
    for i, parte in enumerate(t.split("**")):
        if not parte:
            continue
        r = p.add_run(parte)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(size)
        r.italic = it
        if cor is not None:
            r.font.color.rgb = cor
    return p


def nota(t):
    return par(t, size=9.5, it=True, cor=CINZA, depois=10)


def marc(t):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(4)
    for i, parte in enumerate(t.split("**")):
        if not parte:
            continue
        r = p.add_run(parte)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(11)
    return p


def caixa(t):
    """Paragrafo destacado, para a ideia que nao pode passar batido."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.left_indent = Inches(0.12)
    for i, parte in enumerate(t.split("**")):
        if not parte:
            continue
        r = p.add_run(parte)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(11)
    pPr = p._p.get_or_add_pPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), "FFF2CC")
    pPr.append(sh)
    bd = OxmlElement("w:pBdr")
    for lado, sz in (("left", "18"), ("top", "4"), ("bottom", "4"), ("right", "4")):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), sz)
        e.set(qn("w:color"), "BF8F00")
        bd.append(e)
    pPr.append(bd)
    return p


def linha_escopo(esc):
    """Diz A QUE PAPEL OU PAPEIS a tabela se refere. Obrigatoria.

    `esc="META"` e a unica forma de omitir, e declara de proposito que a tabela
    nao traz dado de papel nenhum (cronograma, roteiro, glossario).
    """
    texto = escopo_de(esc)
    if not texto:
        return None
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(4)
    for i, pedaco in enumerate(texto.split("**")):
        if not pedaco:
            continue
        r = p.add_run(pedaco)
        r.bold = (i % 2 == 1)
        r.italic = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = VINHO if (i % 2 == 1) else CINZA
    return p


def tabela(cab, linhas, esc, larguras=None):
    linha_escopo(esc)
    t = doc.add_table(rows=1, cols=len(cab))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, c in enumerate(cab):
        cel = t.rows[0].cells[j]
        cel.text = ""
        p = cel.paragraphs[0]
        r = p.add_run(str(c))
        r.bold = True
        r.font.size = Pt(9.5)
        r.font.color.rgb = AZUL
        sh = OxmlElement("w:shd")
        sh.set(qn("w:val"), "clear")
        sh.set(qn("w:fill"), "D9E2F3")
        cel._tc.get_or_add_tcPr().append(sh)
    for linha in linhas:
        cells = t.add_row().cells
        for j, v in enumerate(linha):
            cells[j].text = ""
            p = cells[j].paragraphs[0]
            for i, parte in enumerate(str(v).split("**")):
                if not parte:
                    continue
                r = p.add_run(parte)
                r.bold = (i % 2 == 1)
                r.font.size = Pt(9.5)
    if larguras:
        for j, w in enumerate(larguras):
            for row in t.rows:
                row.cells[j].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


# ============================================================================
#  CAPA
# ============================================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Guia para apresentar")
r.bold = True
r.font.size = Pt(24)
r.font.color.rgb = AZUL
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Seminário de Acompanhamento · PPGIa/PUCPR · novembro de 2026")
r.font.size = Pt(13)
r.font.color.rgb = CINZA
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("O Impacto do Sentimento de Notícias Financeiras na Previsão de Direção e "
              "Volatilidade do Ativo PETR4")
r.italic = True
r.font.size = Pt(11)
doc.add_paragraph()

caixa("**Para que serve este documento.** Ele explica, em linguagem comum, cada número que está "
      "na apresentação: o que o número é, de onde veio, e o que dizer sobre ele. Leia do começo ao "
      "fim uma vez. Depois use o índice para revisar o trecho de que precisar.")

par("**Regra de ouro para a sessão inteira:** sempre que você disser um número de acurácia, diga "
    "na mesma frase contra quem ele está sendo comparado. “Acertou 52%” não quer dizer nada "
    "sozinho. “Acertou 52% contra um palpite fixo que acerta 53%” quer dizer tudo — e quer dizer "
    "que perdeu.")

# ============================================================================
h1("1 · O que este seminário precisa entregar")

par("Os orientadores encerraram a fase de experimentos. Este seminário não é mais para propor "
    "trabalho: é para mostrar o que a pesquisa achou e quando ela termina. São quatro entregas:")

marc("**O que foi apresentado em julho** — a estrutura está preservada, slide por slide.")
marc("**A evolução da pesquisa** — o que entrou de novo depois de julho e por quê.")
marc("**Os resultados dos experimentos** — todos, inclusive os negativos.")
marc("**Conclusões, cronograma e a data da defesa** — março de 2027.")

par("A apresentação tem **78 slides**. Isso é mais do que cabe em 20 minutos. No fim deste guia "
    "há a **seção 8**, que indica exatamente quais slides mostrar numa versão curta e quais "
    "deixar como apoio para as perguntas.")

# ============================================================================
h1("2 · A história em uma página")

par("Se você só conseguir guardar uma coisa, guarde esta sequência de cinco frases. Ela é a "
    "apresentação inteira:")

par("**1.** A pesquisa perguntou se o texto das notícias ajuda a prever duas coisas sobre uma "
    "ação: **para onde** o preço vai (direção) e **quanto** ele vai sacudir (volatilidade).")
par("**2.** Para a **direção**, a resposta é **não**. E isso foi testado de todas as maneiras que "
    "conseguimos imaginar — 132 configurações diferentes. Nenhuma resistiu.")
par("**3.** Para a **volatilidade**, a resposta é **sim, o texto informa** — e isso está provado "
    "com uma força estatística enorme. Mas o ganho em *prever* a volatilidade de amanhã é "
    "pequeno demais para ter uso prático.")
par("**4.** Depois de julho, a pesquisa ficou **muito mais forte como evidência**: saiu de 1 ação "
    "para 56, passou a usar os comunicados **oficiais** da CVM, e submeteu tudo a testes "
    "estatísticos mais exigentes. O resultado não mudou — ficou mais confiável.")
par("**5.** A conclusão não é “o modelo falhou”. É **“descobrimos onde está o limite, e por quê”**: "
    "o limite é a raridade do evento, não a falta de engenho no modelo.")

caixa("**A frase para a banca, se perguntarem “e então, o que você achou?”:** para a PETR4 e para "
      "os dez maiores papéis do Ibovespa, a notícia financeira — inclusive a que a lei obriga a "
      "divulgar — informa o **tamanho** do movimento, e não a sua **direção**.")

# ============================================================================
h1("3 · Antes de qualquer número: contra quem o modelo joga")

par("Este é o ponto que mais confunde, e sem ele nada do resto faz sentido. Se você entender só "
    "isto, já consegue defender a apresentação.")

h2("O adversário não é o acaso. É o palpite fixo.")

par("Imagine uma ação que sobe em 53 de cada 100 pregões. Alguém que simplesmente diga **“sobe”** "
    "todo santo dia acerta 53% — sem ler notícia, sem calcular nada, sem trabalho nenhum. Esse é "
    "o **palpite fixo** (o nome técnico é *classe majoritária*).")

caixa("**Por isso “o modelo acertou 52%” pode ser um fracasso.** Se o palpite fixo acerta 53%, o "
      "modelo de 52% **perdeu** — mesmo parecendo que acertou mais da metade. Metade (50%) é a "
      "régua errada. A régua certa é o palpite fixo de cada ação.")

h2("E por que 132 testes mudam a conversa — o Bonferroni")

par("**Primeiro, o que é o valor-p.** Imagine que você quer saber se uma moeda é viciada. Joga 5 "
    "vezes e dá **cara nas cinco**. O valor-p responde a uma pergunta só: *se a moeda fosse "
    "honesta, qual a chance de eu ver um resultado tão bom quanto esse, por pura sorte?* Cara "
    "cinco vezes seguidas acontece em 1 de cada 32 tentativas — **p ≈ 0,03**.")

caixa("**O limiar de 5% é uma aposta declarada:** aceito correr **1 chance em 20** de estar sendo "
      "enganado pelo acaso. Para **um** teste, é risco aceitável.")

par("**Agora o problema, com dois exemplos.**")

par("**Exemplo 1 — a mesma moeda, com vinte pessoas.** Peça a **20 pessoas** que joguem uma moeda "
    "cinco vezes cada. Todas as moedas são honestas. Como a chance de cinco caras é 1 em 32, com "
    "vinte pessoas **é quase certo que alguém consiga**. Se você olhar só para essa pessoa e "
    "anunciar *“achei alguém com poder sobrenatural, p = 0,03!”*, está errado: ela é apenas **a "
    "que teve sorte entre vinte**.")

par("**Exemplo 2 — o remédio que não funciona.** Um laboratório testa uma pílula de açúcar. Cura "
    "dor de cabeça? Não. Dor nas costas? Não. Insônia? Não… Testa **vinte doenças**. Com limiar de "
    "5%, é esperado que **uma** dê p < 0,05 por acaso. Manchete: *“Pílula cura insônia!”* A pílula "
    "é açúcar — testaram vinte coisas e publicaram a única que deu sorte.")

caixa("**O que o Bonferroni faz:** sobe a barra na proporção das tentativas. "
      "**limiar novo = 0,05 ÷ número de testes.** O limiar de 5% protege **um** teste; quem faz "
      "vinte precisa de régua vinte vezes mais exigente para manter a mesma proteção sobre a "
      "pesquisa inteira.")

tabela(["Onde usamos", "Nº de testes", "Limiar corrigido"],
       [["Direção nos dez papéis", "10 × 3 arranjos × 2 modelos = **60**", f"**{num(0.05 / 60, 6)}**"],
        ["Estudo de evento por papel", "2 perguntas × 9 papéis = **18**",
         f"**{num(EPP['bonferroni']['limiar'], 6)}**"],
        ["Família acumulada da pesquisa", "**132**", f"**{num(0.05 / 132, 6)}**"]],
       esc="**Papéis:** a primeira linha são os dez papéis da modelagem; a segunda, os nove do estudo de "
       "evento desagregado; a terceira, a família acumulada da pesquisa. A **PETR4** entra nas três.",
       larguras=[2.3, 2.6, 1.7])

par("**O que ele respondeu nos seus dados.** Nos 60 testes de direção apareceram **9** com "
    "p < 0,05 — mas **cerca de 3 eram esperados do nada**, pelo mesmo motivo da moeda com vinte "
    "pessoas. Depois da correção, **ZERO sobrevive**. O melhor deles, ABEV3 com p = 0,0100, "
    f"precisaria de {num(0.05 / 60, 6)}: está **{num(0.01 / (0.05 / 60), 0)} vezes fraco demais**.")

caixa("**E agora o ponto mais importante — ele não mata tudo.** O **mesmo** limiar, aplicado ao "
      "outro alvo da pesquisa: a magnitude do Fato Relevante passa com folga de **49 ordens de "
      "grandeza**. A chance de aquilo ser sorte é **menor que ganhar a Mega-Sena seis vezes "
      "seguidas**. O critério é o mesmo para os dois — **quem decide o destino de cada um é o "
      "dado, não o critério.** Se derrubasse tudo, a crítica cabível seria que ele é severo demais.")

nota("Aplicar Bonferroni é opcional: boa parte da literatura da área não aplica. Aplicar protege "
     "você da pergunta mais perigosa — “quantas combinações vocês testaram até achar essa?” — e "
     "transforma o resultado negativo em achado: não é “não conseguimos”, é “medimos com rigor e "
     "demonstramos que não há”.")

# ============================================================================
h1("4 · A evolução desde julho, explicada")

par("Em julho você apresentou uma pesquisa sobre **uma** ação, usando **notícias de jornal**. "
    "Desde então entraram quatro coisas. Cada uma responde a uma crítica específica.")

h2("4.1 · Os comunicados oficiais da CVM")

par("**O que é.** Toda empresa de capital aberto é obrigada **por lei** (Resolução CVM 44) a "
    "divulgar qualquer fato capaz de influir na cotação da sua ação. Esses documentos são "
    "públicos, e a CVM os distribui num portal de dados abertos.")

caixa("**A CVM usa apenas DUAS categorias** — Fato Relevante e Comunicado ao Mercado. Não existe "
      "uma terceira. Tudo o que foi coletado cai numa dessas duas.")

par(f"**O que coletamos, e por que os números mudam de uma tabela para outra.** Foram "
    f"**{num(FUN['etapas_da_coleta']['1_coletados']['total'], 0)} documentos** de "
    f"{A1['periodo']}, de {A1['n_papeis']} empresas com ação na B3. Desses, nem todos entram em "
    f"todas as análises — cada filtro do desenho derruba uma parte:")

tabela(["Etapa", "Total", "Fatos Relev.", "Comunicados", "O que foi exigido"],
       [["1 · Coletados",
         f"**{num(FUN['etapas_da_coleta']['1_coletados']['total'], 0)}**",
         num(FUN["etapas_da_coleta"]["1_coletados"]["fato_relevante"], 0),
         num(FUN["etapas_da_coleta"]["1_coletados"]["comunicado_ao_mercado"], 0),
         "nada — é tudo o que a CVM publicou"],
        ["2 · Com hora oficial",
         num(FUN["etapas_da_coleta"]["2_com_hora_oficial"]["total"], 0),
         num(FUN["etapas_da_coleta"]["2_com_hora_oficial"]["fato_relevante"], 0),
         num(FUN["etapas_da_coleta"]["2_com_hora_oficial"]["comunicado_ao_mercado"], 0),
         "o recibo de entrega localizado"],
        ["3 · Após o fechamento",
         num(FUN["etapas_da_coleta"]["3_apos_o_fechamento"]["total"], 0),
         num(FUN["etapas_da_coleta"]["3_apos_o_fechamento"]["fato_relevante"], 0),
         num(FUN["etapas_da_coleta"]["3_apos_o_fechamento"]["comunicado_ao_mercado"], 0),
         "entregue às 17h ou depois"],
        ["4a · Estudo por data",
         num(FUN["amostras_de_analise"]["estudo_de_evento_por_data"]["total"], 0),
         num(FUN["amostras_de_analise"]["estudo_de_evento_por_data"]["fato_relevante"], 0),
         num(FUN["amostras_de_analise"]["estudo_de_evento_por_data"]["comunicado_ao_mercado"], 0),
         "preço utilizável, sem recorte de horário"],
        ["**4b · Após o fechamento**",
         f"**{num(FUN['amostras_de_analise']['recorte_apos_o_fechamento']['total'], 0)}**",
         f"**{num(FUN['amostras_de_analise']['recorte_apos_o_fechamento']['fato_relevante'], 0)}**",
         f"**{num(FUN['amostras_de_analise']['recorte_apos_o_fechamento']['comunicado_ao_mercado'], 0)}**",
         "as duas exigências juntas"]],
       esc="CVM",
       larguras=[1.5, 0.8, 1.0, 1.0, 2.3])

caixa("**Atenção a isto, porque é uma armadilha de leitura.** As etapas **4a e 4b são duas "
      "amostras de análise diferentes**, não etapas sucessivas: a 4a não aplica recorte de "
      "horário e a 4b aplica. Por isso 4a tem mais eventos que 4b. **Ao citar um número, diga "
      "sempre de que etapa ele é** — foi exatamente aí que uma versão anterior deste guia "
      "errou, somando os Fatos Relevantes da 4b como se fossem os da etapa 1.")

par("**Por que isso é melhor que notícia de jornal — e é aqui que está o ganho:**")
marc("**A relevância vem da lei, não de nós.** A crítica mais dura que a pesquisa recebia era: "
     "“quem decidiu que essa notícia era relevante? Você.” Agora quem decide é o regulador.")
marc("**A empresa é identificada com exatidão**, por CNPJ. Notícia de jornal fala de “Petrobras” "
     "de um jeito, de “PETR4” de outro, e às vezes de nenhum.")
marc("**O poder estatístico sobe de 1 para 56 ações.** Era a nossa maior fraqueza contra a "
     "literatura internacional, que trabalha com centenas de papéis.")

h2("4.2 · O relógio da CVM — e por que isso virou um artigo")

par("**O problema.** A planilha de dados abertos da CVM traz a **data** do comunicado, mas não a "
    "**hora**. Sem a hora não se sabe se o comunicado saiu antes ou depois do pregão — e o estudo "
    "inteiro depende disso, porque a pesquisa só pode usar informação que já existia antes do "
    "pregão que ela tenta prever.")

par("**Como resolvemos, em três passos:**")
marc("a planilha traz um link para cada documento, e esse link carrega um **número de sequência**;")
marc("com esse número, um método público da própria CVM devolve o **Protocolo de Entrega** — o "
     "recibo que o regulador emite para cada documento recebido;")
marc("e o recibo traz a hora exata, por exemplo **03/01/2018 07:20:19**.")

caixa("**A frase para dizer na apresentação:** a hora nunca esteve escondida. Ela não está na "
      "planilha, está no recibo — e a planilha aponta para o recibo. Nada foi contornado: o "
      "captcha daquela tela está desligado pela própria CVM.")

par("**As três validações**, que é o que a banca vai querer saber:")
marc("a data do recibo coincide com a data da planilha em **100%** dos casos;")
marc(f"a cobertura é de **{num(A1['n_com_hora'], 0)} de {num(A1['n_docs_cvm'], 0)}** documentos — "
     "praticamente todos;")
marc("e a hora **prevê** em qual pregão o mercado reage, com uma significância altíssima. Isso é "
     "a validação mais forte: se a hora fosse um dado espúrio, ela não preveria nada.")

par("Isso rendeu o **Artigo 1 — “O relógio da CVM”**, escrito, com cerca de 3.600 palavras e 6 "
    "tabelas, em revisão.")

h2("4.3 · De uma ação para dez")

par("**A crítica que isso responde.** Um resultado nulo em **uma** ação pode ser peculiaridade "
    "daquela ação. A PETR4 é politizada, atípica. Em **dez** das ações mais negociadas da bolsa, "
    "um resultado nulo é **padrão**.")

par("**Como os dez foram escolhidos — e isso importa, porque não foi palpite.** Usamos o peso "
    "oficial de cada papel no Ibovespa, consultado direto no sistema da B3, restrito aos papéis "
    "que já tinham comunicado da CVM e preço coletados. Ficaram: VALE3, ITUB4, PETR4, SBSP3, "
    "BBDC4, B3SA3, ITSA4, BPAC11, BBAS3 e ABEV3.")

par("**O que ficou de fora, e convém você mesmo dizer antes que perguntem:** WEGE3, AXIA3 "
    "(ex-Eletrobras), EMBJ3, CPLE3 e ENEV3 são papéis grandes do índice que não têm dado coletado. "
    "Incluí-los exigiria coleta nova, e isso não está feito.")

caixa("**Um detalhe técnico que vale saber responder.** Cada ação tem o **seu próprio** modelo: "
      "GARCH estimado para ela, divisão dos dados feita nela, e o palpite fixo **dela** como "
      "adversário. Não se pode juntar as dez e comparar com uma régua só — cada ação sobe numa "
      "proporção diferente dos dias, então cada uma tem um adversário diferente.")

h2("4.4 · A medição do alvo: também sobre o retorno anormal")

caixa("**Comece por aqui, porque é o que evita um mal-entendido:** o objetivo da pesquisa sempre "
      "foi a direção da **PETR4** — do ativo. **Prever o Ibovespa nunca foi objetivo desta "
      "pesquisa, em nenhum experimento.** O que muda nesta seção não é o objetivo: é a **forma de "
      "medir o acerto**.")

par("**A inconsistência que encontramos na nossa própria pesquisa.** O estudo de evento sempre "
    "descontou o Ibovespa — mediu quanto a ação se moveu **além** do que se esperaria dela dado o "
    "movimento do mercado. Já os experimentos de Machine Learning avaliavam o acerto sobre o "
    "movimento **bruto** da ação. As duas metades da pesquisa mediam, portanto, coisas "
    "ligeiramente diferentes.")

par("**Por que isso importa para a medição.** O retorno de qualquer ação tem duas parcelas: a que "
    "acompanha o mercado e a que é própria da companhia. Quando o acerto é medido sobre o retorno "
    "bruto, parte dele vem de movimento do índice — e um comunicado da Petrobras não tem como "
    "antecipar que o Fed vai falar alguma coisa. Essa parcela entra na conta sem que haja sinal "
    "capaz de explicá-la.")

par("**A correção.** Passamos a avaliar o mesmo alvo **também** sobre o **retorno anormal**: o "
    "movimento da ação menos o que se esperaria dela dado o movimento da bolsa. A fórmula é "
    "**retorno anormal = retorno da ação − (α + β × retorno do Ibovespa)**, com α e β estimados "
    "**só** nos dados de treino, nunca nos de teste.")

caixa("**A pergunta continua a mesma: a direção da PETR4.** Muda apenas o que se desconta antes "
      "de julgar o acerto — e isso alinha os experimentos de Machine Learning ao estudo de "
      "evento, que já descontava o índice desde o início.")

caixa("**Qual é o resultado principal, então?** O da **direção sobre o retorno bruto** — porque é "
      "literalmente o objetivo declarado da dissertação. O retorno anormal entra como **análise "
      "de diagnóstico**, que ajuda a explicar parte dos resultados negativos, e não como "
      "substituto do alvo.")

par(f"**O β é o quanto a ação amplifica a bolsa**, e os valores estimados fazem sentido: "
    f"PETR4 {num(PAN['betas']['PETR4'], 2)} (amplifica), "
    f"VALE3 {num(PAN['betas']['VALE3'], 2)} (acompanha), "
    f"ABEV3 {num(PAN['betas']['ABEV3'], 2)} (defensiva — sobe e cai menos que a bolsa). "
    "Isso é importante dizer: betas plausíveis são sinal de que o cálculo está certo.")

h2("4.5 · O rigor estatístico que foi endurecido")

tabela(["O que foi acrescentado", "Para que serve"],
       [["**Bonferroni** sobre 132 testes",
         "impedir que um resultado bom por sorte seja apresentado como descoberta"],
        ["**Bootstrap em blocos de data**",
         "medir a incerteza sem supor que dez ações no mesmo dia sejam dez observações "
         "independentes — elas sobem e caem juntas"],
        ["**Régua “ingênua ancorada”**",
         "comparar o Prophet com uma régua que tem exatamente a mesma informação que ele; "
         "sem isso a comparação era desleal com o Prophet"],  # noqa: E501
        ["**Palpite fixo por ação**",
         "cada ação julgada contra o seu próprio adversário, não contra 50%"]],
       esc="**Papéis:** o rigor vale para os dez papéis da modelagem, **PETR4** incluída, e para as 54 "
       "companhias do estudo de evento.",
       larguras=[2.3, 4.6])

par("**E uma correção que fizemos em nós mesmos**, que convém mencionar porque mostra cuidado: "
    "havíamos alertado que os intervalos de confiança agrupados estariam otimistas em 2,3 vezes. "
    "Estava errado — esse cálculo usava a correlação dos **retornos**, e o que importa é a "
    "correlação dos **acertos**. Medida corretamente, a distorção real é de apenas **1,05 vez**. "
    "Os intervalos que havíamos reportado estavam substancialmente corretos.")

# ============================================================================
h1("5 · Os resultados, um por um, em linguagem comum")

h2("5.1 · O estudo de evento: o que o comunicado faz com o preço")

_mag = EV["magnitude"]["[0,+1]"]
par(f"Pegamos **{num(EV['n_eventos'], 0)} comunicados** em {A1['n_papeis']} ações e fizemos duas "
    "perguntas separadas, que é o ponto central de toda a pesquisa:")

tabela(["Pergunta", "O que medimos", "Resposta"],
       [["**Direção** — o preço sobe ou desce?",
         "o retorno médio depois do comunicado, descontada a bolsa",
         "**NADA de útil.** No Fato Relevante os valores-p vão de 0,64 a 0,99 — indistinguível de "
         "sorte"],
        ["**Magnitude** — o preço sacode mais?",
         "quanto a ação oscila comparada a um dia normal",
         f"**{num(_mag['Fato Relevante']['razao'], 3)}×**, com p na casa de 10⁻⁵³ — sacode "
         f"{num((_mag['Fato Relevante']['razao'] - 1) * 100, 1)}% mais que o normal"]],
       esc="EV",
       larguras=[1.9, 2.6, 2.4])

h2("5.1.1 · As quatro janelas, e por que todas estão na tabela")

par("Na tabela completa de resultados do estudo de evento cada linha traz uma **janela**: "
    "**[0]**, **[0,+1]**, **[−1,+1]** e **[0,+5]**. A janela diz **quantos pregões ao redor do "
    "comunicado entram na conta**. Elas não são variações decorativas: **cada uma responde a uma "
    "pergunta diferente.**")

_PJ = JAN["papel_da_janela"]
tabela(["Janela", "Dias que entram", "A pergunta que responde"],
       [[f"**{j}**" + (" ⟵ principal" if j == "[0,+1]" else ""), _PJ[j]["dias"],
         _PJ[j]["pergunta"]] for j in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]],
       esc="EV", larguras=[1.3, 2.0, 3.4])

par("**Por que [0,+1] é a principal, e não por dar o número maior:** a CVM não controla a hora "
    "da entrega. Um documento das 8h é precificado no mesmo dia; um das 17h50 só na manhã "
    "seguinte. Esta janela contém a reação **nos dois casos**.")

caixa("**A pegadinha de leitura, que vale decorar: o CAR é uma SOMA e a razão de magnitude é uma "
      "MÉDIA POR DIA.** Janela maior acumula mais dias no CAR e o número cresce por construção. "
      "Na razão, janela maior não acumula — **dilui**, porque entram dias comuns no meio. É por "
      f"isso que a razão cai de "
      f"{num(EV['magnitude']['[0,+1]']['Fato Relevante']['razao'], 4)} em [0,+1] "
      f"para {num(EV['magnitude']['[0,+5]']['Fato Relevante']['razao'], 4)} em "
      f"[0,+5]. **Não é o efeito enfraquecendo:** é a média sendo puxada por quatro dias normais.")

_FRD = JAN["por_categoria"]["Fato Relevante"]["razao_por_dia"]
_CMD = JAN["por_categoria"]["Comunicado ao Mercado"]["razao_por_dia"]
par("E justamente porque é média por dia, as quatro janelas podem ser resolvidas **dia a dia**. "
    "Nada foi reestimado — é aritmética sobre os mesmos números:")
tabela(["Dia", "Fato Relevante", "Comunicado ao Mercado", "Leitura"],
       [["**−1** (a véspera)", num(_FRD["dia -1"], 4), num(_CMD["dia -1"], 4),
         "praticamente **um dia comum** — nada de vazamento"],
        ["**0** (o dia do comunicado)", num(_FRD["dia 0"], 4), num(_CMD["dia 0"], 4),
         "já sacode mais que o normal"],
        ["**+1** (o pregão seguinte)", f"**{num(_FRD['dia +1'], 4)}**", num(_CMD["dia +1"], 4),
         "**é aqui o pico do Fato Relevante**"],
        ["**+2 a +5** (média)", num(_FRD["dias +2 a +5 (media)"], 4),
         num(_CMD["dias +2 a +5 (media)"], 4), "voltou ao normal — **acabou**"]],
       esc=f"**Papéis:** as mesmas {JAN['n_companhias']} companhias, a **PETR4** entre elas. "
           f"**Amostra:** os eventos com as quatro janelas completas — "
           f"{num(JAN['por_categoria']['Fato Relevante']['n'], 0)} Fatos Relevantes e "
           f"{num(JAN['por_categoria']['Comunicado ao Mercado']['n'], 0)} Comunicados.",
       larguras=[1.7, 1.3, 1.7, 2.3])

par("**Três frases prontas, e todas as três se defendem:**")
marc(f"**A véspera é um dia comum** ({num(_FRD['dia -1'], 4)}): não há vazamento. O preço se mexe "
     f"quando o documento sai, não antes — e é isso que a janela [−1,+1] foi posta ali para "
     f"testar.")
marc(f"**O pico é no dia seguinte** ({num(_FRD['dia +1'], 4)}), não no dia do comunicado "
     f"({num(_FRD['dia 0'], 4)}): é o que a hora de entrega prevê, e é a razão de [0,+1] ser a "
     f"janela principal.")
marc(f"**Em dois pregões acabou** ({num(_FRD['dias +2 a +5 (media)'], 4)} de +2 a +5): não há "
     f"arrastamento — e é isso que a janela [0,+5] foi posta ali para testar.")

caixa("**E a relevância das quatro juntas é uma só: robustez.** É a defesa contra *“você escolheu "
      "a janela que dava o resultado que queria”*. A direção não aparece em **nenhuma** das "
      "quatro; a magnitude aparece em **todas** as quatro. A conclusão não depende de escolha "
      "nenhuma.", )

par("**Um detalhe que você precisa saber responder, porque um examinador atento vai perguntar.** "
    "No *Comunicado ao Mercado* o valor-p da direção é **0,016** — abaixo de 5%. Isso não muda a "
    "conclusão, por dois motivos, e convém dizer os dois: **primeiro**, o efeito é de **−0,09%**, "
    "ou seja, menos de um décimo de por cento — é estatisticamente detectável e economicamente "
    "nulo; **segundo**, não sobrevive à correção por múltiplas comparações (limiar 0,000379). "
    "**Significância sem magnitude não é achado.**")

caixa("**Como explicar esse contraste, que é a tese da dissertação:** o comunicado avisa que "
      "**algo importante aconteceu**, e o mercado reage com agitação — mais oscilação, mais "
      "negócios. Mas ele não avisa **para que lado**. É como ouvir um estrondo: você sabe que "
      "algo grande aconteceu, não sabe se é bom ou ruim.")

par("**E o detalhe que torna isso forte:** nem o documento que o **regulador** obriga a divulgar "
    "justamente porque é “capaz de influir na cotação” prevê a direção. Se nem esse prevê, o nulo "
    "da pesquisa deixa de parecer limitação do nosso modelo e passa a parecer propriedade do "
    "mercado.")

h2("5.2 · A lei acerta: Fato Relevante × Comunicado ao Mercado")

par("A CVM separa os documentos em duas categorias: o **Fato Relevante** (capaz de mover o preço) "
    "e o **Comunicado ao Mercado** (informativo). Testamos se essa distinção legal aparece nos "
    "dados. Aparece, e com clareza:")

tabela(["Medida", "Fato Relevante", "Comunicado ao Mercado", "Quantas vezes mais"],
       [["Excesso de volatilidade",
         f"**+{num(A1['fr_vs_cm']['volatilidade (sacolejo)']['exc_fr_pct'], 2)}%**",
         f"+{num(A1['fr_vs_cm']['volatilidade (sacolejo)']['exc_cm_pct'], 2)}%",
         f"**{num(A1['fr_vs_cm']['volatilidade (sacolejo)']['razao'], 2)}×**"],
        ["Excesso de volume negociado",
         f"**+{num(A1['fr_vs_cm']['volume negociado']['exc_fr_pct'], 2)}%**",
         f"+{num(A1['fr_vs_cm']['volume negociado']['exc_cm_pct'], 2)}%",
         f"**{num(A1['fr_vs_cm']['volume negociado']['razao'], 2)}×**"]],
       esc="A1",
       larguras=[2.2, 1.6, 2.0, 1.5])

par("**O que dizer:** quando a empresa classifica o documento como Fato Relevante, a ação sacode "
    f"{num(A1['fr_vs_cm']['volatilidade (sacolejo)']['razao'], 2)} vezes mais e é negociada "
    f"{num(A1['fr_vs_cm']['volume negociado']['razao'], 2)} vezes mais do que quando classifica "
    "como simples Comunicado. **A categoria legal tem conteúdo informativo real** — não é "
    "burocracia.")

h2("5.3 · O efeito de cauda — e este é o achado mais sofisticado da pesquisa")

par(f"A média do Fato Relevante é {num(EV['cauda']['media'], 3)}× (sacode 33% mais). Mas a média "
    "esconde o essencial. Olhe a distribuição:")

tabela(["Percentil", "Razão", "O que significa na prática"],
       [["**Mediana (metade dos casos)**", f"**{num(EV['cauda']['p50'], 3)}×**",
         "**o Fato Relevante TÍPICO sacode MENOS que um dia comum**"],
        ["75% dos casos abaixo de", f"{num(EV['cauda']['p75'], 3)}×", "daqui para cima, sacode mais"],
        ["90% dos casos abaixo de", f"{num(EV['cauda']['p90'], 3)}×", "mais que o dobro"],
        ["99% dos casos abaixo de", f"**{num(EV['cauda']['p99'], 3)}×**",
         "**quase oito vezes — é aqui que o efeito vive**"]],
       esc="**Papéis:** as 54 companhias do estudo de evento, a **PETR4** entre elas — não é um resultado "
       "só da PETR4. **Amostra:** só os Fatos Relevantes, janela [0,+1].",
       larguras=[2.1, 1.1, 3.7])

caixa("**A frase que resume, e é a tese do Artigo 1:** a presunção legal de relevância é "
      "**verdadeira em média e falsa na maioria dos casos individuais**. O efeito inteiro vem de "
      "uma minoria de comunicados que mexem muito; a maioria não mexe nada.")

par("**Por que isso explica o fracasso da previsão.** Se metade dos eventos relevantes sacode "
    "menos que um dia comum, um modelo que tenta aprender “comunicado → movimento” está aprendendo "
    "uma regra que vale para poucos casos. O sinal existe, mas é raro — e é disso que a seção 6 trata.")

h2("5.4 · Em quanto por cento a notícia move a PETR4")

par(f"Esta é a tabela que responde literalmente à pergunta da dissertação. PETR4, "
    f"{num(MOV['n'], 0)} pregões, comparando cada tipo de noite contra {num(MOV['n_piso'], 0)} "
    "noites em que não houve nada — nem comunicado, nem muita notícia:")

tabela(["Tipo de noite", "Volatilidade", "Tamanho da variação", "Volume"],
       [[g.replace("noite de ", "").replace("houve ", ""),
         f"{'+' if v['vol']['excesso_media_pct'] > 0 else '−'}"
         f"{num(abs(v['vol']['excesso_media_pct']), 1)}%"
         + ("  *" if v["vol"]["p"] < 0.05 else ""),
         f"{'+' if v['mov']['excesso_media_pct'] > 0 else '−'}"
         f"{num(abs(v['mov']['excesso_media_pct']), 1)}%"
         + ("  *" if v["mov"]["p"] < 0.05 else ""),
         f"{'+' if v['giro']['excesso_media_pct'] > 0 else '−'}"
         f"{num(abs(v['giro']['excesso_media_pct']), 1)}%"
         + ("  *" if v["giro"]["p"] < 0.05 else "")]
        for g, v in MOV["grupos"].items()],
       esc="PETR4",
       larguras=[2.6, 1.4, 1.8, 1.2])
nota("* indica significância a 5% (antes da correção de Bonferroni).")

par("**Como ler, linha por linha:**")
marc("**Muita notícia de jornal, sem comunicado da CVM:** não move nada. Os três valores são "
     "negativos ou nulos. Barulho de jornal, por si só, não mexe no preço.")
marc("**Comunicado ao Mercado:** também não move. É a categoria informativa.")
marc("**Fato Relevante:** aí move — o tamanho da variação sobe **+18,9%**.")
marc("**Fato Relevante COM muita notícia:** move mais ainda — **+38,2%** no tamanho da variação, "
     "**+13,2%** na volatilidade.")

par("**Em números que qualquer pessoa entende:** a PETR4 oscila "
    f"**{num(MOV['concreto']['noite em que não houve nada']['oscilacao_pct'], 2)}%** depois de uma "
    f"noite vazia e **{num(MOV['concreto']['FATO RELEVANTE + muita notícia']['oscilacao_pct'], 2)}%** "
    f"depois de um Fato Relevante com repercussão. O volume negociado vai de "
    f"**{num(MOV['concreto']['noite em que não houve nada']['giro_milhoes'], 1)} milhões** para "
    f"**{num(MOV['concreto']['FATO RELEVANTE + muita notícia']['giro_milhoes'], 1)} milhões**.")

caixa("**O achado que vale destacar: nenhum sinal isolado funciona — só a combinação.** Fato "
      "sem repercussão não move preço; repercussão sem fato também não. Prevendo “dia excepcional” "
      "(o topo 10% de volatilidade), a noite de Fato Relevante **com** muita notícia eleva a "
      "chance de 9,4% para **15,7%** — um aumento de **1,67 vez**, com p = 0,00015. É a "
      "**conjunção** que carrega a informação.")

h2("5.5 · A direção nos dez papéis")

par("Aqui está o resultado central, e é negativo. Fizemos **60 testes**: 10 ações × 3 arranjos "
    "(só preço · preço + todos os comunicados · preço + só Fatos Relevantes) × 2 modelos "
    "(SVM e XGBoost).")

tabela(["O que aconteceu", "Número"],
       [["Testes realizados", "**60**"],
        ["Testes com p < 0,05 (o limiar ingênuo)", "9"],
        ["Falsos positivos esperados por puro acaso, a 5%", "cerca de 3"],
        ["**Testes que sobrevivem a Bonferroni** (limiar 0,000833)", "**ZERO**"]],
       esc="TOP10",
       larguras=[4.6, 1.6])

par("**E agora o detalhe que desarma qualquer otimismo sobre os 9:** a maioria deles é **pior** "
    "que o palpite fixo, não melhor. ITUB4 e SBSP3, usando só preço no XGBoost, caem **abaixo** da "
    "majoritária com p < 0,05 — isto é, o modelo erra **mais** do que o acaso permitiria, não acerta mais.")

par("**A única exceção acima do palpite fixo** foi ABEV3, com preço + só Fatos Relevantes no "
    "XGBoost: 55,44% contra 50,09%, p = 0,0100. Não passa no limiar de 0,000833 — e, mais "
    "importante, **a ABEV3 tem apenas 11 Fatos Relevantes em nove anos**. É amostra pequena demais "
    "para confiar em qualquer coisa.")

caixa("**Por que isso é um achado e não um fracasso — e é assim que você deve apresentar:** o "
      "resultado nulo da PETR4 **não é peculiaridade da PETR4**. É padrão em dez dos papéis mais "
      "líquidos e mais pesados do Ibovespa. Esta é a validação externa mais forte de toda a pesquisa.")

h2("5.6 · A volatilidade: GARCH ganha do Prophet por dez a zero")

par("O Prof. Julio pediu para testar o **Prophet** (modelo de série temporal do Facebook) contra o "
    "arranjo da pesquisa. O resultado foi categórico.")

par("**A medida é o R²-OS**, que diz **quanto o erro diminuiu** em relação a uma régua simples. "
    "Positivo = melhor que a régua. Negativo = **pior do que não fazer nada**.")

_a = PGX["papeis"]["VALE3"]["volatilidade"]["arms"]
par("**O exemplo da VALE3, traduzido em erro de verdade:**")
tabela(["Quem previu o tamanho do sacolejo", "Erro típico por dia", "R²-OS"],
       [["Régua: segurar o último valor conhecido",
         num(_a["Ingênua ancorada (mesma info do Prophet)"]["mae"], 4), "0,0%"],
        ["**FinBERT + GARCH (o arranjo da pesquisa)**", f"**{num(_a['HAR + CVM']['mae'], 4)}**",
         f"**+{num(_a['HAR + CVM']['r2os_vs_ancorada'], 1)}%**"],
        ["FinBERT + Prophet", num(_a["Prophet (volatilidade+CVM)"]["mae"], 4),
         f"−{num(abs(_a['Prophet (volatilidade+CVM)']['r2os_vs_ancorada']), 1)}%"]],
       esc="**Papel:** **VALE3** apenas, tomada como exemplo por ser o maior R²-OS dos dez. A PETR4 e os "
       "outros oito estão na planilha, aba 9.",
       larguras=[3.4, 1.9, 1.5])

par("**Como explicar os 88,3%:** onde a régua erra 0,1958, o GARCH erra 0,0681 — **cerca de um "
    "terço do erro**. Ele acerta bem o tamanho do sacolejo do dia seguinte. **É o resultado mais "
    "forte de toda a pesquisa.**")

par("**E como explicar os −96,8% do Prophet:** ele erra 0,3104 onde a régua erra 0,1958 — **cerca "
    "de 59% mais erro** do que simplesmente repetir o último valor conhecido. Não é “um pouco "
    "pior”: tentar prolongar a tendência **atrapalha ativamente**.")

par("**Por que o Prophet falha.** Ele funciona prolongando tendência e padrão de calendário. É "
    "ótimo para prever venda de sorvete no verão. Mas preço de ação não tem padrão de calendário — "
    "a tendência das últimas semanas, na hora em que você a prolonga, em geral já virou. O número "
    "que mostra isso: **a amplitude da previsão do Prophet é 0,15× a da série real** — ele produz "
    "uma versão alisada e quase plana da realidade.")

caixa("**O achado colateral, que responde a uma pergunta que o Prof. Julio fez:** só reatualizar a "
      "régua **todo dia**, em vez de uma vez por mês, vale de **+90% a +94%** de R²-OS. Nesta base, "
      "a **frequência** com que você reancora a previsão vale muito mais que a **sofisticação** do "
      "modelo. Reajustar o Prophet diariamente custaria 21 vezes mais processamento para disputar "
      "com uma régua de custo zero. É o exemplo concreto de quando o esforço computacional **não** "
      "se justifica.")

par("**E isso FORTALECE a dissertação**, não enfraquece: o GARCH não foi escolhido por elegância. "
    "Foi escolhido porque opera sobre o dado da véspera em vez de projetar tendência — e é por "
    "isso que funciona onde o Prophet fracassa.")

h2("5.7 · A pergunta da dissertação: o FinBERT acrescenta?")

par("Até aqui, os dois arranjos usavam o FinBERT. A pergunta decisiva é outra: **o que muda se "
    "tirarmos o FinBERT?**")

def _md(sem, com):
    return sum(1 for t in TICKERS
               if PGX["papeis"][t]["direcao"]["arms"][com]["acuracia"]
               > PGX["papeis"][t]["direcao"]["arms"][sem]["acuracia"])


def _mv(sem, com):
    return sum(1 for t in TICKERS
               if PGX["papeis"][t]["volatilidade"]["arms"][com]["r2os_vs_ancorada"]
               > PGX["papeis"][t]["volatilidade"]["arms"][sem]["r2os_vs_ancorada"])


tabela(["Modelo", "Alvo", "O FinBERT melhorou em", "Efeito médio nos 10"],
       [["GARCH + SVM", "direção", f"{_md('SVM (preço)', 'SVM (preço+CVM)')} de 10", "−0,14 ponto"],
        ["GARCH + XGBoost", "direção",
         f"{_md('XGBoost (preço)', 'XGBoost (preço+CVM)')} de 10", "+0,07 ponto"],
        ["Prophet", "direção", f"{_md('Prophet (preço)', 'Prophet (preço+CVM)')} de 10", "0,00 ponto"],
        ["GARCH (HAR)", "volatilidade",
         f"{_mv('HAR (GARCH, referência)', 'HAR + CVM')} de 10", "−0,07 ponto"],
        ["Prophet", "volatilidade",
         f"{_mv('Prophet (volatilidade)', 'Prophet (volatilidade+CVM)')} de 10", "−0,70 ponto"]],
       esc="TOP10",
       larguras=[1.8, 1.4, 2.0, 1.8])

caixa("**“Melhorou em 5 de 10” é exatamente o que uma moeda produz.** Jogue uma moeda uma vez para "
      "cada ação perguntando “ajudou?”: vai dar cara umas 5 vezes. É esse o padrão — e o efeito "
      "médio fica entre −0,70 e +0,07 ponto, ou seja, praticamente zero.")

par("**ATENÇÃO a dois pontos nessa tabela, porque é fácil errar na hora de falar:**")
marc("A última coluna é a **média dos 10 papéis**. Nenhuma ação teve exatamente esse valor. Para a "
     "PETR4, por exemplo, o efeito no GARCH+SVM é **+0,35 ponto** e no GARCH+XGBoost é "
     "**−0,17 ponto** — vão em direções opostas, o que por si só já é sinal de ruído.")
marc("O sinal é **com o FinBERT menos sem o FinBERT**. Positivo quer dizer que ajudou. Para saber "
     "o que aconteceria **tirando** o FinBERT, inverta o sinal.")

par("**E o detalhe que encerra a discussão:** o palpite fixo da PETR4 no período é **53,20%**. Os "
    "dois modelos ficam abaixo disso, com ou sem FinBERT. Discutir se 52,16% é melhor que 51,81% é "
    "discutir **qual dos dois perde menos**.")

par("**A conclusão honesta, e dita assim:** o sentimento dos comunicados da CVM, **nesta forma de "
    "uso**, não acrescenta poder de previsão a nenhuma das duas famílias de modelo. “Nesta forma de "
    "uso” é literal e importante: é **um número por pregão**, extraído da cabeça de classificação "
    "do FinBERT.")

h2("5.8 · O que isso dá em dinheiro")

_nbh = sum(1 for t in TICKERS
           if SIM["papeis"][t]["buy_and_hold"]["resultado_reais"]
           > max(SIM["papeis"][t]["modelos"][k]["resultado_reais"]
                 for k in SIM["papeis"][t]["modelos"]))
par(f"Para cada ação, tomamos o valor médio que cada investidor tem nela — calculado do número de "
    f"acionistas e das ações em circulação que a empresa declara à CVM — e aplicamos as decisões de "
    f"cada modelo.")

caixa(f"**ANTES DO NÚMERO, O TEMPO: {JANELA}.** São {N_TESTE} pregões — {ANOS} anos. Todo "
      f"percentual aqui é **acumulado no período inteiro**, não por ano. Na PETR4, os "
      f"**+{num(PER['teste']['buy_and_hold_petr4_pct'], 1)}%** de comprar e segurar equivalem a "
      f"**+{num(PER['teste']['buy_and_hold_petr4_pct_ao_ano'], 1)}% ao ano** — a ação saiu de "
      f"R$ {num(PER['preco_petr4']['entrada'], 2)} e chegou a "
      f"R$ {num(PER['preco_petr4']['no_fim'], 2)}.")

tabela(["Ação", "Investido (médio)", "Comprar e segurar", "Melhor modelo"],
       [[t, "R$ " + num(SIM["papeis"][t]["valor_investido_medio"], 0),
         f"+{num(SIM['papeis'][t]['buy_and_hold']['retorno_pct'], 1)}%"
         if SIM["papeis"][t]["buy_and_hold"]["retorno_pct"] > 0
         else f"−{num(abs(SIM['papeis'][t]['buy_and_hold']['retorno_pct']), 1)}%",
         f"+{num(max(SIM['papeis'][t]['modelos'][k]['retorno_pct'] for k in ('SVM (preço+CVM)', 'XGBoost (preço+CVM)')), 1)}%"]
        for t in TICKERS],
       esc="SIM",
       larguras=[1.0, 1.7, 1.8, 1.8])

par(f"**Comprar e segurar venceu os modelos em {_nbh} dos 10 papéis.** O motivo é simples e vale "
    "dizer: o período foi de **alta forte** em quase todos os papéis. Cada dia em que um modelo "
    "previu baixa e ficou fora do mercado foi um dia de alta que ele não pegou.")

par("**A ressalva obrigatória, que você deve dizer junto do número:** a simulação não inclui "
    "corretagem, emolumentos, imposto de renda nem spread. E com acerto direcional perto de "
    "cara-ou-coroa, **o resultado em reais é em boa parte sorte** — não é mérito nem demérito do modelo.")

h2("5.9 · As quatro tentativas de concentrar o sinal")

par("A hipótese era boa e foi sua: se em 60,4% dos pregões não há comunicado nenhum, medir sobre "
    "**todos** os dias dilui o sinal. Restringindo aos dias que importam, os índices deveriam subir. "
    "**Não subiram. Desceram.**")

tabela(["Tentativa", "O que foi feito", "Resultado"],
       [["1 · Filtro de relevância", "só notícias com menção direta ao ativo",
         "52,11% — idêntico ao sem filtro"],
        ["2 · Só dias com comunicado", "avaliar só os pregões com evento na véspera",
         "**piorou em 8 dos 9** avaliáveis"],
        ["3 · Especialista em eventos", "treinar um modelo só com dias de evento",
         "**piorou em 6 dos 7** com treino suficiente"],
        ["4 · Só dias com tom declarado", "descartar os pregões 100% neutros",
         "**8 dos 10 papéis** ficaram sem amostra"]],
       esc="**Papéis:** a tentativa 1 foi feita **só na PETR4**, sobre o corpus de imprensa. As tentativas "
       "2, 3 e 4, nos dez papéis da modelagem, PETR4 incluída.",
       larguras=[1.8, 2.6, 2.3])

par("**O padrão das quatro, e é a conclusão metodológica da pesquisa:** cada filtro **troca sinal "
    "por tamanho de amostra**. E a amostra já era o gargalo.")

par("**O número que mostra isso com clareza:** restringindo aos dias com comunicado, a margem de "
    "erro por papel fica entre **±7,6 e ±17,1 pontos** — e o efeito que procuramos é de **2 a 3 "
    "pontos**. É instrumento sem precisão para a pergunta. No caso extremo, filtrando só dias com "
    "tom declarado, a PETR4 cai de 165 para 56 pregões de teste, o ITUB4 fica com 3 e a ABEV3 com "
    "1. **Não há o que medir.**")

par("**Uma armadilha que evitamos, e vale mencionar se perguntarem:** ao trocar de subconjunto, o "
    "**adversário muda** — a classe majoritária dos dias com evento não é a mesma do total. Cada "
    "subconjunto foi julgado contra a **sua própria** majoritária. Comparar com a majoritária geral "
    "daria um resultado falsamente bom.")

h2("5.10 · A troca de alvo inverteu o sinal")

_br = [v for k, v in PAN["arms"].items() if "BRUTO" in k]
_an = [v for k, v in PAN["arms"].items() if "ANORMAL" in k]
_ma = sum(x["ganho_pp"] for x in _an) / len(_an)
_mb = sum(x["ganho_pp"] for x in _br) / len(_br)
_best = max(_an, key=lambda x: x["ganho_pp"])

tabela(["Alvo", "Ganho médio dos 8 arranjos", "Arranjos positivos", "Melhor arranjo"],
       [["Retorno BRUTO", f"−{num(abs(_mb), 2)} pp", "**0 de 8**", f"−{num(abs(max(x['ganho_pp'] for x in _br)), 2)} pp"],
        ["**Retorno ANORMAL**", f"**+{num(_ma, 2)} pp**", "**5 de 8**", f"**+{num(_best['ganho_pp'], 2)} pp**"]],
       esc="PAINEL",
       larguras=[1.7, 2.2, 1.5, 1.7])

par("**O que isso significa:** os modelos deixaram de ser **ativamente piores** que o palpite fixo "
    "— o que não acontecia em nenhum experimento anterior. E, pela primeira vez, o melhor arranjo "
    f"é **preço + sentimento** (+{num(_best['ganho_pp'], 2)} pp), acima de só preço.")

par(f"**O que isso NÃO significa:** não é vitória. O melhor arranjo tem intervalo de confiança de "
    f"[{num(_best['ic95_pp'][0], 2)}; {num(_best['ic95_pp'][1], 2)}] pontos e "
    f"p = {num(_best['p_bootstrap'], 3)}. **O intervalo contém o zero com folga.**")

_volan = REX["volatilidade"]["volatilidade ANORMAL (idiossincrática) — todos os dias"]
par(f"**O resultado que mais perto chegou de significância em toda a pesquisa** foi a volatilidade "
    f"anormal (a parte do risco que é da empresa, não da bolsa): R²-OS de "
    f"**+{num(_volan['r2os_pct'], 3)}%**, p = {num(_volan['p_bootstrap'], 3)}, intervalo "
    f"[{num(_volan['ic95_pct'][0], 3)}; {num(_volan['ic95_pct'][1], 3)}]. O limite inferior quase "
    f"encosta no zero.")

caixa("**E aqui a honestidade obrigatória, que você deve dizer sem que ninguém pergunte:** esse "
      f"resultado **não passa** — e a magnitude é irrelevante. A meta declarada da pesquisa é "
      f"R²-OS acima de **+5%**, e isto é **+{num(_volan['r2os_pct'], 2)}%**: duas ordens de "
      f"grandeza abaixo. **Registrar o sinal, nunca o efeito.**")

par("**O painel não mudou nada.** Treinar um único modelo com as dez ações empilhadas, com efeito "
    "de ativo, deu resultado equivalente a treinar um modelo por ação. **Mais dados correlacionados "
    "não acrescentam informação proporcional** — as dez ações sobem e caem muito juntas.")

h2("5.11 · PETR4 em foco — o seu ativo, bloco a bloco")

par("As seções anteriores dão o **agregado**: a média dos dez papéis, ou das 54 companhias. Mas "
    "a sua dissertação se chama **“…do Ativo PETR4”**. Se um professor perguntar *“e na PETR4, "
    "quanto deu?”* — e vão perguntar — esta é a tabela que responde.")

_FB = FOCO["blocos"]
_EA, _EP = _FB["estudo_de_evento"]["agregado"], _FB["estudo_de_evento"]["petr4"]
_DA, _DP = _FB["direcao"]["agregado"], _FB["direcao"]["petr4"]
_VA, _VP = _FB["volatilidade"]["agregado"], _FB["volatilidade"]["petr4"]
_MA, _MP = _FB["mcnemar"]["agregado"], _FB["mcnemar"]["petr4"]
_SA, _SP = _FB["simulacao"]["agregado"], _FB["simulacao"]["petr4"]

tabela(["Bloco", "O agregado", "**A PETR4**", "Confirma?"],
       [["Magnitude do Fato Relevante", f"{num(_EA['razao'], 3)}×",
         f"**{num(_EP['razao'], 3)}×**", "**sim**"],
        ["Direção do Fato Relevante", f"{num(_EA['car_medio_pct'], 3)}% (nula)",
         f"**{num(_EP['car_medio_pct'], 3)}%** (nula)", "**sim**"],
        ["Mediana · cauda (p99)", f"{num(_EA['mediana'], 3)} · {num(_EA['p99'], 2)}",
         f"**{num(_EP['mediana'], 3)} · {num(_EP['p99'], 2)}**", "**NÃO**"],
        ["Direção: melhor arranjo", f"{_DA['papeis_que_superam']} de {_DA['n_papeis']} superam",
         f"**{num(_DP['ganho_pp'], 2)} pp** (±{num(_DP['margem_pp'], 2)})", "**sim**"],
        ["Volatilidade: GARCH × Prophet", f"GARCH vence {_VA['garch_vence_em']} de "
                                          f"{_VA['n_papeis']}",
         f"**+{num(_VP['har'], 1)}% × {num(_VP['prophet'], 1)}%**", "**sim**"],
        ["O FinBERT acrescenta?", f"menor p = {num(_MA['menor_p'], 4)}",
         f"**menor p = {num(_MP['menor_p'], 4)}**", "**sim**"],
        ["Em dinheiro", f"segurar vence em {_SA['comprar_e_segurar_vence_em']} de "
                        f"{_SA['n_papeis']}",
         f"**+{num(_SP['buy_and_hold_pct'], 1)}% × +{num(_SP['melhor_modelo_pct'], 1)}%**",
         "**sim**"]],
       esc="**Papéis:** a coluna do agregado traz as 54 companhias nos três primeiros blocos e "
           "os dez papéis nos quatro últimos; a coluna seguinte traz **somente a PETR4**.",
       larguras=[2.0, 1.9, 1.7, 1.0])

caixa("**Se perguntarem se você escolheu a PETR4 por dar o melhor número, a resposta é curta:** "
      "a PETR4 é o ativo do **título** da dissertação, fixado antes de qualquer resultado. "
      "Destacar o papel que desse o melhor número seria garimpo; destacar o papel do título, "
      "não. E os outros nove continuam todos reportados.")

par("**Em seis dos sete blocos a PETR4 confirma o agregado.** Essa é a frase a dizer: o "
    "resultado da pesquisa não é um artefato de média — ele se verifica no ativo que dá nome ao "
    "trabalho.")

par(f"**E o bloco em que ela NÃO confirma é o mais interessante.** A PETR4 tem a **menor "
    f"mediana** ({num(_EP['mediana'], 3)}, contra {num(_EA['mediana'], 3)} do agregado) e a "
    f"**maior cauda** ({num(_EP['p99'], 2)}, contra {num(_EA['p99'], 2)}). Em português: o Fato "
    f"Relevante **típico** da PETR4 mexe **menos** que um dia comum, e o efeito médio vem todo "
    f"de poucos episódios grandes.")

caixa("**Diga isso antes que perguntem, porque é o que distingue um trabalho maduro:** a "
      "dissertação elegeu justamente o ativo em que o efeito é mais concentrado na cauda. Isso "
      "**ajuda a explicar** por que a previsão da direção diária fracassou de forma tão limpa na "
      "PETR4. Não é defeito de execução — é uma ressalva de validade externa.")

caixa(f"**A ressalva que vale para a tabela inteira:** é **um** papel só, e a margem de erro de "
      f"um papel é larga — **±{num(_DP['margem_pp'], 2)} pontos**. O "
      f"{num(_DP['ganho_pp'], 2)} pp da PETR4 na direção cabe inteiro dentro dessa margem: a "
      f"palavra certa é **empate**, não derrota. Se alguém tentar ler o {num(_DP['ganho_pp'], 2)} "
      f"como “o modelo é pior”, essa é a sua correção.", )

par("**Onde o destaque não faz sentido, e convém saber dizer:** a seção 5.5 (tipos de véspera), "
    "a causalidade de Granger e a regressão quantílica **já são só da PETR4** — destacar seria "
    "repetir. E o **painel** de retorno anormal não tem “número da PETR4”: ele treina um modelo "
    "único sobre as dez ações empilhadas. O que a PETR4 tem ali é o seu **β = "
    f"{num(FOCO['nao_desagregavel']['beta_petr4'], 3)}**.")

# ============================================================================
h1("6 · As conclusões")

h2("6.1 · A resposta a cada pergunta de pesquisa")

tabela(["Pergunta", "Resposta", "Em que se apoia"],
       [["**Principal** — como o sentimento impacta direção e volatilidade?",
         "impacta a **volatilidade**; **não** impacta a direção",
         f"{num(EV['n_eventos'], 0)} eventos; magnitude {num(_mag['Fato Relevante']['razao'], 3)}× "
         f"com p na casa de 10⁻⁵³"],
        ["**Secundária 1** — o tom prevê a direção do fechamento?",
         "**NÃO**",
         "60 testes em 10 papéis; zero sobrevive a Bonferroni"],
        ["**Secundária 2** — o tom antecipa a inércia do risco?",
         "**SIM**, mas o ganho fora da amostra é desprezível",
         "Granger p < 0,001 dentro da amostra; R²-OS de +0,11% fora dela, contra meta de +5%"],
        ["**Secundária 3** — o mercado precifica de forma assimétrica?",
         "**SIM**",
         "regressão quantílica: +261 bps no quantil dos piores dias (τ=0,05), p = 0,034"]],
       esc="**Papéis:** a principal e a Secundária 1 apoiam-se nas 54 companhias do estudo de evento e nos "
       "dez papéis da modelagem; as Secundárias 2 e 3, **somente na PETR4**.",
       larguras=[2.3, 2.1, 2.5])

h2("6.2 · O veredito das hipóteses")

par("Isto é o que a banca vai cobrar com mais rigor. Decore os três vereditos:")

tabela(["Hipótese", "Veredito", "Por quê"],
       [["**H1** — o sentimento melhora a previsão da DIREÇÃO",
         "**REJEITADA**",
         "efeito médio entre −0,14 e +0,07 ponto; melhorou em 5 de 10 papéis — exatamente o que "
         "uma moeda produz"],
        ["**H2** — o sentimento ANTECEDE a volatilidade",
         "**SUSTENTADA**, com ressalva",
         "sustentada dentro da amostra e no estudo de evento; mas sem ganho preditivo útil fora "
         "da amostra"],
        ["**H3** — há VIÉS DE NEGATIVIDADE",
         "**SUSTENTADA**",
         "o efeito concentra-se nos piores dias e enfraquece nos dias comuns"]],
       esc="**Papéis:** a H1 foi testada nos dez papéis, PETR4 incluída; a H2, no estudo de evento (54 "
       "companhias) e na PETR4; a **H3 é somente da PETR4**.",
       larguras=[2.3, 1.6, 3.0])

caixa("**A H2 é a hipótese central da pesquisa, e a ressalva é obrigatória:** **antecipar não é o "
      "mesmo que prever com utilidade prática.** O sentimento *antecede* a volatilidade — isso está "
      "demonstrado. Mas colocá-lo num modelo não melhora a previsão da volatilidade de amanhã de "
      "forma significativa. Dizer apenas a primeira metade seria vender mais e ser menos verdadeiro.")

h2("6.3 · O gargalo: raridade do evento, não falta de engenho")

par("Esta é a conclusão metodológica da pesquisa, e é o que a torna uma contribuição em vez de um "
    "relato de fracasso:")

marc("**Nove tentativas** de melhorar o modelo ou a representação do sentimento. **Uma** produziu ganho.")
marc("**Quatro tentativas** de concentrar o sinal no subconjunto certo. **Todas** negativas.")
marc("**O padrão:** mexer no **corpus** às vezes funciona; mexer no **modelo** não funcionou "
     "nenhuma vez.")

par("**A medida do limite, e é o argumento que fecha a discussão:** com "
    f"{N_TESTE} pregões de teste por papel, a margem de erro de 95% é de **±4,1 pontos**. Dobrar a "
    "janela de teste a levaria para **±2,9 pontos** — e **nenhum efeito medido em toda a pesquisa "
    "chega perto de 2,9 pontos**.")

caixa("**Ou seja: nem com o dobro de dias de teste a conclusão mudaria.** O corte dos dados não é o "
      "que separa o fracasso do sucesso. O que falta não é capacidade de aprendizado do modelo — é "
      "**informação na base**. E isso é exatamente o que a hipótese de mercados eficientes prevê: "
      "se o tom de um comunicado **público** antecipasse a direção do preço de forma explorável, a "
      "informação já estaria no preço.")

h2("6.4 · As limitações — diga você antes que perguntem")

par("Apresentar as limitações por iniciativa própria é o que distingue um trabalho maduro. Estas "
    "são as seis:")

marc("**O alvo é diário.** O mercado pode reagir em minutos, e o fechamento diário apaga isso. "
     "Dado intradiário não foi testado.")
marc("**O FinBERT tem 58% de acurácia**, aferido contra um conjunto-ouro humano (kappa 0,371). "
     "Todo filtro construído sobre o rótulo do FinBERT é, portanto, um **filtro ruidoso**.")
marc("**O sentimento entra como UM número por pregão**, extraído da cabeça de classificação. Os "
     "**embeddings** — 768 dimensões por texto — nunca foram testados. É a principal continuidade "
     "proposta, não um resultado desta pesquisa.")
marc("**Cinco papéis grandes ficaram fora** (WEGE3, AXIA3, EMBJ3, CPLE3, ENEV3), por falta de dado "
     "coletado. A amostra dos dez é objetiva, mas não é o índice inteiro.")
marc("**A simulação em reais é ilustrativa**: sem corretagem, emolumentos, imposto de renda ou "
     "spread.")
marc("**Uma correção de cálculo que encontramos e fizemos:** a coluna de retorno da base é "
     "logarítmica e dois scripts a compunham por multiplicação. Corrigido — os valores em reais "
     "subiram (na PETR4, +71% passou a +83,4%) e **nenhuma conclusão qualitativa mudou**.")

h2("6.5 · As contribuições, formuladas para a banca")

marc("**Um pipeline reprodutível em português**, de ponta a ponta, documentado e auditável.")
marc(f"**Um método novo para obter a hora oficial de entrega na CVM** — "
     f"{num(A1['n_com_hora'], 0)} documentos, validado em três frentes. A literatura brasileira "
     f"trabalhava com data. Produto: Artigo 1.")
marc(f"**O efeito de cauda, medido e generalizado:** a presunção legal de relevância é válida em "
     f"média ({num(EV['cauda']['media'], 3)}×) e falsa na maioria dos casos individuais "
     f"(mediana {num(EV['cauda']['p50'], 3)}×), em {A1['n_papeis']} papéis — e demonstrado **sem "
     f"usar modelo de sentimento nenhum**.")
marc("**Um resultado nulo robusto**, estabelecido em 10 dos papéis mais líquidos do Ibovespa com "
     "correção para múltiplas comparações — padrão de rigor que boa parte da literatura da área "
     "não aplica.")
marc("**Evidência de que a frequência vale mais que a sofisticação:** reancorar a previsão todo dia "
     "vale +90% a +94% de R²-OS; trocar de modelo, muito menos. É um critério prático para decidir "
     "onde investir esforço computacional.")

# ============================================================================
h1("7 · Cronograma e a data da defesa")

par("Os orientadores encerraram os experimentos. O que resta é redação, revisão e defesa.")

tabela(["Etapa", "Quando"],
       [["1 · Experimentos e coleta de dados", "**encerrado** (novembro/2026)"],
        ["2 · Redação dos resultados (Cap. 4)", "novembro a dezembro/2026"],
        ["3 · Redação das conclusões (Cap. 5)", "dezembro/2026 a janeiro/2027"],
        ["4 · Correção do backtest econômico", "novembro a dezembro/2026"],
        ["5 · Revisão dos apontamentos da qualificação", "dezembro/2026 a fevereiro/2027"],
        ["6 · Artigo 1 — revisão e submissão", "novembro/2026 a janeiro/2027"],
        ["7 · Revisão geral e formatação ABNT", "janeiro a fevereiro/2027"],
        ["8 · Entrega à comissão e agendamento", "fevereiro/2027"],
        ["9 · **DEFESA DA DISSERTAÇÃO**", "**março/2027**"]],
       esc="META",
       larguras=[4.3, 2.3])

par("**O que já está escrito:** os Capítulos 1 a 3 estão consolidados. O Capítulo 4 tem as seções "
    "dos experimentos geradas a partir dos resultados reais, incluindo as seções novas de Prophet "
    "(4p), dias com evento (4q) e retorno anormal (4r).")

par("**O que falta escrever:** o fechamento do Capítulo 4 e o Capítulo 5 de conclusões — "
    "exatamente o conteúdo apresentado nesta sessão.")

caixa("**Uma pendência técnica que convém declarar na sessão, porque é honesto e porque alguém "
      "pode conferir:** o backtest econômico do Capítulo 4 (aquele que reporta +22,1% da estratégia "
      "contra +2,6% da passiva) precisa ser **recalculado**, por causa da correção na composição "
      "dos retornos logarítmicos. O código já está corrigido; falta executá-lo na máquina que tem o "
      "corpus completo. Os dois números devem subir; a razão entre eles é o que importa e pode mudar.")

# ============================================================================
h1("8 · O roteiro de 20 minutos")

from pptx import Presentation as _Pres  # noqa: E402

_DECK = AQUI / "Apresentacao_Seminario_Novembro2026.pptx"
_prs = _Pres(str(_DECK))
_N_SLIDES = len(_prs.slides._sldIdLst)


def _titulo(s):
    for sh in s.shapes:
        if sh.has_text_frame and sh.text_frame.text.strip():
            return sh.text_frame.text.strip().split("\n")[0]
    return ""


_MAPA = {_titulo(s): i for i, s in enumerate(_prs.slides, 1)}


def sl(*prefixos):
    """Numeros dos slides cujos titulos comecam por esses prefixos.

    Lido do PPTX na hora de gerar o guia, para que o roteiro nunca fique
    desalinhado com o arquivo — foi um erro cometido na primeira versao.
    """
    out = []
    for pref in prefixos:
        achou = [n for t, n in _MAPA.items() if t.startswith(pref)]
        if not achou:
            raise SystemExit(f"slide nao encontrado no deck: {pref!r}")
        out.append(min(achou))
    return ", ".join(str(n) for n in out)


par(f"A apresentação tem **{_N_SLIDES} slides**. Se o tempo for de 20 minutos, **não tente mostrar "
    f"todos**. Mostre estes e deixe o resto como apoio para as perguntas:")

tabela(["Bloco", "Slides", "Min."],
       [["Capa e agenda", "1, 2", "1"],
        ["Por que a PETR4, e qual a lacuna",
         sl("Contextualização — por que a PETR4", "Motivação"), "2"],
        ["Perguntas e hipóteses", sl("Perguntas de Pesquisa", "Hipóteses"), "2"],
        ["Método numa visão", sl("Arquitetura em 5 etapas", "Separação dos Dados"), "2"],
        ["**Contra quem o modelo joga**", sl("Rigor estatístico"), "1,5"],
        ["**A evolução desde julho**",
         sl("A Evolução desde Julho", "O que mudou desde julho", "A nova fonte",
            "O relógio da CVM"), "3"],
        ["**A volatilidade funciona**",
         sl("Estudo de evento na CVM", "A lei acerta", "O efeito de cauda",
            "Em quanto por cento"), "3"],
        ["**A direção não funciona**",
         sl("Direção nos dez papéis", "Sessenta testes", "Volatilidade: GARCH"), "2,5"],
        ["**O FinBERT acrescenta?**",
         sl("A pergunta da dissertação", "“Melhorou em 5"), "1,5"],
        ["**Conclusões**",
         sl("Conclusões", "Resposta a cada pergunta", "Veredito das hipóteses",
            "Mensagem central"), "3"],
        ["**Cronograma e defesa**", sl("Cronograma até a defesa", "Defesa prevista"), "1"],
        ["Encerramento", sl("Obrigado"), "0,5"]],
       esc="META",
       larguras=[2.6, 3.1, 0.8])

nota("Os números acima foram lidos do próprio arquivo da apresentação no momento em que este guia "
     "foi gerado. Se você reordenar slides no PowerPoint, regenere o guia ou confira pelos títulos.")

par("**Os slides que você deve deixar para as perguntas** (não mostre, mas saiba onde estão): o "
    "efeito de cauda detalhado, as quatro tentativas de filtrar, a troca de alvo para retorno "
    "anormal, a simulação em reais, e a ablação por categoria temática. São exatamente os assuntos "
    "sobre os quais a banca costuma perguntar.")

# ============================================================================
h1("9 · As perguntas que vão fazer — com resposta pronta")

qa = [
    ("“Então o seu modelo não funciona?”",
     "Para prever a direção, não — e isso está demonstrado com um rigor que a literatura da área "
     "raramente aplica: 132 configurações, correção para múltiplas comparações, dez papéis. Para "
     "medir o risco, funciona muito bem: o GARCH reduz o erro a um terço do de uma régua simples. "
     "A pesquisa delimitou onde o texto informa e onde não informa — e essa delimitação é a "
     "contribuição."),
    ("“Por que não usou um modelo mais moderno? Um LLM, um transformer maior?”",
     "Porque medimos onde está o limite, e não é no modelo. Nove tentativas de melhorar o modelo ou "
     "a representação; uma produziu ganho. Quatro tentativas de concentrar o sinal; todas "
     "negativas. O que falta é informação na base, não capacidade de aprendizado. O caso do Prophet "
     "é a demonstração mais clara: reancorar a previsão todo dia vale +90%, enquanto trocar de "
     "modelo vale quase nada."),
    ("“Por que o teste começa só em maio de 2024?”",
     "A base tem 2.316 pregões, de junho de 2017 a setembro de 2026 — mais de nove anos. Maio de "
     "2024 é só onde o **teste** começa, porque o modelo não pode ser avaliado nos dados em que "
     "aprendeu. É o corte cronológico 60/15/25, nunca embaralhado. E não vamos mais para trás de "
     "2018 porque os comunicados da CVM e as notícias coletadas começam em janeiro de 2018 — não há "
     "texto antes disso."),
    ("“E se você aumentasse a janela de teste?”",
     "Medi isso. Dobrar a janela levaria a margem de erro de ±4,1 para ±2,9 pontos. Nenhum efeito "
     "medido na pesquisa chega perto de 2,9 pontos — então nem com o dobro de dias a conclusão "
     "mudaria. Alargar a janela é ganho de rigor, não caminho para resultado positivo."),
    ("“Esse resultado não é só da PETR4?”",
     "Era a crítica certa, e foi por isso que estendemos para dez papéis, escolhidos pelo peso "
     "oficial no Ibovespa. O nulo se repete nos dez: 60 testes, zero sobrevive a Bonferroni. Não é "
     "peculiaridade da PETR4."),
    ("“O FinBERT tem só 58% de acurácia. Isso não invalida tudo?”",
     "É uma limitação real e está declarada. Dois pontos: primeiro, 58% é o normal nessa tarefa — o "
     "FinBERT em inglês dá 0,555 na mesma situação. Segundo, e mais importante, o achado mais forte "
     "da pesquisa — o efeito de cauda nos comunicados da CVM — foi demonstrado **sem usar modelo de "
     "sentimento nenhum**. Ele não depende da qualidade do FinBERT."),
    ("“Qual é a contribuição, se o resultado é negativo?”",
     "Quatro. O método para obter a hora oficial de entrega na CVM, que a literatura brasileira não "
     "tinha. O efeito de cauda medido em 56 papéis. Um resultado nulo robusto, com correção para "
     "múltiplas comparações. E a evidência de que, nesta base, a frequência de reancoragem vale "
     "mais que a sofisticação do modelo — que é um critério prático para quem vier depois."),
    ("“Por que o Prophet foi tão mal? Você usou errado?”",
     "Essa foi a primeira coisa que verifiquei, e sim, no começo estava errado: ajustar uma vez "
     "para dois anos dava resultado degenerado, não ruim. Corrigido com reajuste a cada 21 pregões. "
     "Depois descobri um segundo problema, que era meu: comparar o Prophet com uma régua que vê "
     "ontem é desleal, porque ele vê 21 pregões atrás. Criei a régua “ancorada”, com a mesma "
     "informação. Mesmo assim ele perde em 10 de 10 — porque preço de ação não tem tendência a "
     "extrapolar."),
    ("“Você vai conseguir defender em março?”",
     "Sim. Os experimentos estão encerrados por decisão dos orientadores. Os Capítulos 1 a 3 estão "
     "consolidados e o Capítulo 4 tem as seções dos experimentos geradas. Falta o fechamento do "
     "Capítulo 4, o Capítulo 5, a revisão dos apontamentos da qualificação e a formatação. Há uma "
     "pendência técnica declarada: o recálculo do backtest econômico."),
    ("“O que você faria se tivesse mais tempo?”",
     "Três coisas, em ordem de promessa: usar os **embeddings** do FinBERT, 768 dimensões por "
     "texto, em vez de um número por pregão; descer para dado **intradiário**, porque o fechamento "
     "diário apaga a reação de minutos; e ampliar o **horizonte** da base, que é o único caminho "
     "que realmente move a precisão da medida."),
]
for q, a in qa:
    h2(q)
    par(a)

# ============================================================================
h1("10 · Glossário — os termos que podem aparecer")

tabela(["Termo", "O que é, em uma frase"],
       [["**Acurácia**", "percentual de acertos. Só vale comparada ao palpite fixo."],
        ["**AUC**", "qualidade do ordenamento (0 a 1): a chance de o modelo dar nota maior a uma "
                    "alta real do que a uma baixa. 0,50 é acaso."],
        ["**Palpite fixo / classe majoritária**",
         "chutar sempre o lado mais frequente. É o adversário real do modelo."],
        ["**Valor-p**", "a chance de obter esse resultado por sorte. Pequeno é bom — mas o limiar "
                        "depende de quantos testes foram feitos."],
        ["**Bonferroni**", "divide o limiar de 5% pelo número de testes. Com 132 testes, o limiar "
                           "vira 0,000379."],
        ["**R²-OS**", "quanto o erro diminuiu em relação a uma régua simples. Negativo significa "
                      "pior do que não fazer nada."],
        ["**MAE**", "erro típico por dia, na escala do próprio dado."],
        ["**Pontos percentuais (pp)**", "a diferença entre duas taxas. De 51% para 53% é +2 pp — "
                                        "não +2%."],
        ["**GARCH(1,1)**", "modelo que estima a volatilidade de amanhã a partir da de hoje; capta "
                           "que dias turbulentos vêm em sequência."],
        ["**HAR**", "régua de volatilidade que combina as médias de 1, 5 e 22 pregões."],
        ["**Retorno anormal**", "o movimento da ação menos o que se esperaria dela dado o movimento "
                                "da bolsa."],
        ["**Beta (β)**", "o quanto a ação amplifica a bolsa. β=1 acompanha; β>1 amplifica; β<1 é "
                         "defensiva."],
        ["**Bootstrap**", "reamostrar os dados milhares de vezes para medir a incerteza sem supor "
                          "uma fórmula."],
        ["**Walk-forward**", "validação cronológica: treina no passado, testa no futuro, nunca "
                             "embaralha as datas."],
        ["**Fato Relevante**", "documento que a lei obriga a divulgar porque é capaz de influir na "
                               "cotação."],
        ["**Comunicado ao Mercado**", "documento informativo, sem a presunção legal de relevância."],
        ["**ISM**", "índice de sentimento do dia: as notícias do pregão resumidas em um número."],
        ["**Efeito de cauda**", "o efeito vem de uma minoria de casos extremos; o caso típico não "
                                "mostra nada."]],
       esc="META",
       larguras=[2.1, 4.5])

doc.save(str(SAIDA))
print(f"gerado: {SAIDA.name}")
