# -*- coding: utf-8 -*-
# ==============================================================================
#  _gerar_nota_orientadores.py — gera 02_NOTA_AOS_ORIENTADORES.docx
#
#  Documento para ENVIAR aos Profs. Julio Nievola e Emerson Paraiso. Duas
#  partes: (I) o que foi acrescentado a apresentacao do seminario de novembro,
#  para apreciacao; (II) a proposta do Artigo 2, comparando a PETR4 com cinco
#  outras acoes influentes da B3, conforme solicitado.
#
#  Le os mesmos JSON da apresentacao, mais estudo_evento_por_papel.json.
#
#  Uso: python _gerar_nota_orientadores.py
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
SAIDA = AQUI / "02_NOTA_AOS_ORIENTADORES.docx"

AZUL = RGBColor(0x1F, 0x38, 0x64)
CINZA = RGBColor(0x59, 0x59, 0x59)
VINHO = RGBColor(0x81, 0x05, 0x39)


def jload(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


A1 = jload("numeros_artigo1.json")
EV = jload("estudo_evento_resultado.json")
TOP = jload("comparativo_top10_acoes.json")
PGX = jload("prophet_vs_garch_svm_xgboost.json")
PAN = jload("retorno_anormal_e_painel.json")
REX = jload("reexecucao_alvo_anormal.json")
PER = jload("periodo_teste.json")
EPP = jload("estudo_evento_por_papel.json")
TICKERS = list(PGX["papeis"].keys())


def num(x, c=1):
    return f"{x:,.{c}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def dbr(iso):
    return "/".join(reversed(iso.split("-")))


_SUP = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")


def pcien(p):
    """Valor-p legivel.

    Entre 0,01 e 0,001 usa QUATRO casas: com tres, o p=0,00253 do ITUB4 sairia
    como "0,003" ao lado de um limiar de Bonferroni de 0,002778, parecendo
    contradizer a coluna que diz que ele e significativo.
    """
    if p >= 0.01:
        return num(p, 3)
    if p >= 0.001:
        return num(p, 5)
    e = 0
    v = p
    while v < 1:
        v *= 10
        e += 1
    return f"{num(v, 1)}×10⁻{str(e).translate(_SUP)}"


JANELA = f"{dbr(PER['teste']['inicio'])} a {dbr(PER['teste']['fim'])}"
N_TESTE = PER["teste"]["pregoes"]

doc = Document()
doc.styles["Normal"].font.name = "Arial"
doc.styles["Normal"].font.size = Pt(10.5)
for s in doc.sections:
    s.left_margin = s.right_margin = Inches(0.95)
    s.top_margin = s.bottom_margin = Inches(0.85)


def h1(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(20)
    p.paragraph_format.space_after = Pt(9)
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(15)
    r.font.color.rgb = AZUL
    pPr = p._p.get_or_add_pPr()
    bd = OxmlElement("w:pBdr")
    bt = OxmlElement("w:bottom")
    bt.set(qn("w:val"), "single")
    bt.set(qn("w:sz"), "6")
    bt.set(qn("w:color"), "1F3864")
    bd.append(bt)
    pPr.append(bd)


def h2(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(13)
    p.paragraph_format.space_after = Pt(5)
    r = p.add_run(t)
    r.bold = True
    r.font.size = Pt(11.5)
    r.font.color.rgb = AZUL


def par(t, size=10.5, it=False, cor=None, depois=7, just=True):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(depois)
    if just:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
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
    return par(t, size=9, it=True, cor=CINZA, depois=10)


def marc(t, size=10.5):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for i, parte in enumerate(t.split("**")):
        if not parte:
            continue
        r = p.add_run(parte)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(size)


def num_item(t, size=10.5):
    p = doc.add_paragraph(style="List Number")
    p.paragraph_format.space_after = Pt(3)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for i, parte in enumerate(t.split("**")):
        if not parte:
            continue
        r = p.add_run(parte)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(size)


def linha_escopo(esc):
    """Diz A QUE PAPEL OU PAPEIS a tabela se refere. Obrigatoria.

    `esc="META"` e a unica forma de omitir, e declara de proposito que a tabela
    nao traz dado de papel nenhum (identificacao, cronograma, desenho).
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


def tabela(cab, linhas, esc, larguras=None, sz=9):
    linha_escopo(esc)
    t = doc.add_table(rows=1, cols=len(cab))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for j, c in enumerate(cab):
        cel = t.rows[0].cells[j]
        cel.text = ""
        r = cel.paragraphs[0].add_run(str(c))
        r.bold = True
        r.font.size = Pt(sz)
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
                r.font.size = Pt(sz)
    if larguras:
        for j, w in enumerate(larguras):
            for row in t.rows:
                row.cells[j].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def caixa(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.left_indent = Inches(0.1)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for i, parte in enumerate(t.split("**")):
        if not parte:
            continue
        r = p.add_run(parte)
        r.bold = (i % 2 == 1)
        r.font.size = Pt(10.5)
    pPr = p._p.get_or_add_pPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), "F2F5FB")
    pPr.append(sh)
    bd = OxmlElement("w:pBdr")
    for lado, szb in (("left", "18"), ("top", "4"), ("bottom", "4"), ("right", "4")):
        e = OxmlElement(f"w:{lado}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), szb)
        e.set(qn("w:color"), "1F3864")
        bd.append(e)
    pPr.append(bd)
    return p


# ============================================================================
#  CABECALHO
# ============================================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Nota aos orientadores")
r.bold = True
r.font.size = Pt(19)
r.font.color.rgb = AZUL
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Seminário de acompanhamento de novembro de 2026 · proposta do Artigo 2")
r.font.size = Pt(11.5)
r.font.color.rgb = CINZA

tabela(["", ""],
       [["Mestrando", "Vanderlei Barbosa da Silva"],
        ["Orientador", "Prof. Dr. Julio Cesar Nievola"],
        ["Coorientador", "Prof. Dr. Emerson Cabrera Paraiso"],
        ["Programa", "PPGIa / PUCPR"],
        ["Dissertação", "O Impacto do Sentimento de Notícias Financeiras na Previsão de "
                        "Direção e Volatilidade do Ativo PETR4"],
        ["Defesa prevista", "**março de 2027**"]],
       esc="META",
       larguras=[1.3, 5.3], sz=9.5)

par("Esta nota tem duas partes. A **Parte I** relaciona o que foi acrescentado à apresentação do "
    "seminário em relação à de julho de 2026, para apreciação dos senhores antes da sessão. A "
    "**Parte II** apresenta a proposta do artigo solicitado, que compara os resultados obtidos "
    "para a PETR4 com os de outras cinco ações influentes da B3, já com o recorte preliminar dos "
    "dados e os pontos que dependem de decisão dos orientadores.")

# ============================================================================
h1("PARTE I · O que foi acrescentado à apresentação")

h2("1.1 Escopo e premissa")

par("A apresentação de novembro **preserva integralmente a estrutura** da de julho de 2026 — "
    "introdução e motivação, perguntas e hipóteses, contribuições, fundamentação teórica, "
    "trabalhos relacionados, método, resultados e cronograma. Sobre essa estrutura foram "
    "acrescentados quatro blocos e atualizados quatro slides. O arquivo passou de 50 para "
    "**78 slides**.")

par("A premissa adotada decorre da decisão comunicada pelos senhores: **a fase de experimentos e "
    "de coleta está encerrada**. A apresentação deixou, portanto, de propor trabalho futuro de "
    "modelagem e passou a reportar resultados fechados, conclusões e cronograma até a defesa.")

h2("1.2 Quadro-resumo da evolução")

tabela(["Dimensão", "Seminário de julho/2026", "Seminário de novembro/2026"],
       [["Ativos estudados", "1 (PETR4)",
         f"{A1['n_papeis']} no estudo de evento · 10 na modelagem"],
        ["Fonte do texto", "261.960 notícias de 5 portais",
         f"acrescidos {num(A1['n_docs_cvm'], 0)} comunicados oficiais da CVM"],
        ["Critério de relevância", "taxonomia própria, 152 termos",
         "presunção legal (Resolução CVM 44)"],
        ["Marcação temporal", "hora de publicação do portal",
         f"hora oficial de entrega ({num(A1['n_com_hora'], 0)} protocolos)"],
        ["Modelos comparados", "SVM e XGBoost",
         "acrescidos HAR, Prophet e modelo de painel"],
        ["Alvo da direção", "retorno bruto",
         "retorno anormal (modelo de mercado)"],
        ["Inferência", "binomial e McNemar",
         "acrescidos bootstrap em blocos de data e Bonferroni"],
        ["Testes acumulados", "cerca de 12", "132, com limiar corrigido de 0,000379"]],
       esc="**Papéis:** a coluna de julho refere-se **somente à PETR4**; a de novembro, às 56 companhias "
       "do estudo de evento e aos dez papéis da modelagem, PETR4 entre eles.",
       larguras=[1.5, 2.5, 2.6])

caixa("**Nenhum resultado de julho foi descartado.** A pesquisa foi estendida em cobertura, em "
      "fonte e em rigor inferencial, e as conclusões centrais **não se alteraram** — passaram a "
      "repousar sobre base mais ampla e sobre testes mais exigentes.")

h2("1.3 Bloco novo A — A Evolução desde Julho de 2026 (slides 37 a 43)")

par("Sete slides, destinados a tornar explícito o que mudou e por que cada mudança responde a uma "
    "crítica identificável:")

num_item("**O que mudou desde julho** — o quadro-resumo da seção 1.2 acima.")
num_item(f"**A nova fonte: dados abertos da CVM** — {num(A1['n_docs_cvm'], 0)} documentos de "
         f"{A1['periodo']}, {A1['n_papeis']} companhias — 5.628 Fatos Relevantes e 14.793 "
         f"Comunicados ao Mercado, que são as duas únicas categorias da CVM. Destes, "
         f"{num(A1['n_eventos'], 0)} entram na análise após o recorte de desenho. O argumento é que a "
         f"relevância passa a ser definida por lei e não pelo pesquisador, e a atribuição à "
         f"companhia passa a ser exata, por CNPJ.")
num_item("**O relógio da CVM** — o método de obtenção da hora oficial de entrega pelo Protocolo "
         "de Entrega, com as três validações: coincidência de data em 100% dos casos, cobertura "
         f"de {num(A1['n_com_hora'], 0)} de {num(A1['n_docs_cvm'], 0)}, e poder preditivo da hora "
         f"sobre o pregão de reação (p = {pcien(2.98e-23)}). Produto: Artigo 1.")
num_item("**De um ativo para dez** — o critério de seleção (peso na carteira teórica do Ibovespa, "
         "restrito aos papéis já cobertos), os dez escolhidos, e a declaração expressa dos cinco "
         "papéis de peso que ficaram fora por ausência de coleta.")
num_item("**A medição do alvo: também sobre o retorno anormal** — a identificação de uma "
         "inconsistência interna de medição, não de objetivo: o estudo de evento descontava o "
         "índice e os experimentos de aprendizado de máquina avaliavam o acerto sobre o retorno "
         "bruto, de sorte que as duas metades da pesquisa mediam grandezas distintas. O objetivo "
         "permanece a direção do ativo; passou-se a avaliá-lo também com o movimento do índice "
         "descontado, por modelo de mercado com α e β estimados somente em treino. Os betas "
         "estimados são reportados.")
num_item("**Rigor estatístico** — o adversário correto (classe majoritária por papel), Bonferroni "
         "sobre a família acumulada de 132 testes, bootstrap em blocos de data, e a régua "
         "ancorada construída para a comparação com o Prophet.")

par("O slide 43 inclui também a **retificação de um alerta anterior**: havíamos indicado que os "
    "intervalos de confiança agrupados estariam otimistas em 2,3 vezes, cálculo que empregava a "
    "correlação dos retornos. A grandeza pertinente é a correlação dos acertos; medida por "
    "bootstrap, a inflação efetiva é de **1,05 vez**. Os intervalos anteriormente reportados "
    "estavam, portanto, substancialmente corretos.")

h2("1.4 Bloco novo B — Resultados dos Experimentos (slides 44 a 66)")

par("Os slides 45 a 49 são os de julho, preservados, e dizem respeito ao ramo do corpus de "
    "notícias aplicado à PETR4. Os slides 50 a 66 são novos:")

tabela(["Slide", "Conteúdo", "Resultado reportado"],
       [["50–51", "Estudo de evento na CVM",
         f"direção nula (p de 0,64 a 0,99 no Fato Relevante); magnitude "
         f"{num(EV['magnitude']['[0,+1]']['Fato Relevante']['razao'], 3)}× com "
         f"p = {pcien(EV['magnitude']['[0,+1]']['Fato Relevante']['p'])}"],
        ["52", "Fato Relevante × Comunicado ao Mercado",
         f"excesso de volatilidade +{num(A1['fr_vs_cm']['volatilidade (sacolejo)']['exc_fr_pct'], 2)}% "
         f"contra +{num(A1['fr_vs_cm']['volatilidade (sacolejo)']['exc_cm_pct'], 2)}%; "
         f"volume +{num(A1['fr_vs_cm']['volume negociado']['exc_fr_pct'], 2)}% contra "
         f"+{num(A1['fr_vs_cm']['volume negociado']['exc_cm_pct'], 2)}%"],
        ["53", "Efeito de cauda",
         f"mediana {num(EV['cauda']['p50'], 3)}× contra percentil 99 de "
         f"{num(EV['cauda']['p99'], 3)}×"],
        ["54–55", "Quanto a notícia move a PETR4, em percentual",
         "Fato Relevante com repercussão: +13,2% de volatilidade e +38,2% na amplitude; "
         "nenhum sinal isolado é significativo"],
        ["56–57", "Direção nos dez papéis",
         "60 testes, 9 com p<0,05, **zero sobrevive a Bonferroni** (limiar 0,000833)"],
        ["58–59", "Volatilidade: GARCH × Prophet",
         "GARCH vence em 10 de 10; e reancorar diariamente vale +90% a +94% de R²-OS"],
        ["60–61", "O efeito do FinBERT",
         "melhora em 5 de 10 papéis; efeito médio entre −0,14 e +0,07 ponto"],
        ["62", "Simulação em reais por investidor",
         f"comprar e segurar supera os modelos em 7 dos 10 papéis, em {JANELA}"],
        ["63–64", "As quatro tentativas de concentrar o sinal",
         "todas negativas; o gargalo é a raridade do evento"],
        ["65–66", "Troca do alvo para retorno anormal",
         "braços positivos passam de 0 de 8 para 5 de 8, nenhum significativo"]],
       esc="**Papéis:** os slides 50 a 54 reportam as 54 a 56 companhias da CVM (PETR4 incluída); os "
       "slides 55 em diante, os dez papéis da modelagem; o slide da véspera, **só a PETR4**.",
       larguras=[0.7, 2.3, 3.6])

h2("1.5 Bloco novo C — Conclusões (slides 67 a 73)")

par("Sete slides, com a resposta a cada pergunta de pesquisa, o veredito de cada hipótese, a "
    "conclusão metodológica, as limitações e as contribuições. O veredito das hipóteses é o ponto "
    "que submetemos com mais atenção à apreciação dos senhores:")

tabela(["Hipótese", "Veredito proposto", "Fundamento"],
       [["**H1** — o sentimento melhora a previsão da direção", "**rejeitada**",
         "efeito médio entre −0,14 e +0,07 ponto; melhora em 5 de 10 papéis, compatível com "
         "processo aleatório"],
        ["**H2** — o sentimento antecede a volatilidade",
         "**sustentada, com ressalva**",
         "sustentada em amostra (Granger, p<0,001) e no estudo de evento; sem ganho preditivo "
         "útil fora de amostra (R²-OS de "
         f"+{num(REX['volatilidade']['volatilidade ANORMAL (idiossincrática) — todos os dias']['r2os_pct'], 2)}% "
         "contra meta de +5%)"],
        ["**H3** — há viés de negatividade", "**sustentada**",
         "regressão quantílica: +261 bps em τ=0,05, p=0,034, com enfraquecimento nos quantis "
         "centrais"]],
       esc="**Papéis:** a H1 foi testada nos dez papéis, PETR4 incluída; a H2, no estudo de evento (54 "
       "companhias) e na PETR4; a **H3 é somente da PETR4**.",
       larguras=[2.0, 1.5, 3.1])

caixa("A ressalva da **H2** é a formulação que consideramos mais defensável e pedimos que avaliem: "
      "**anteceder não equivale a prever com utilidade prática**. O sentimento antecede a "
      "volatilidade, o que está demonstrado por dois métodos independentes; porém sua inclusão "
      "não produz ganho preditivo fora de amostra que atinja a meta declarada na qualificação.")

h2("1.6 Bloco novo D — Cronograma e Defesa (slides 74 a 76)")

tabela(["Etapa", "Período"],
       [["Experimentos e coleta de dados", "**encerrados** em novembro/2026"],
        ["Redação dos resultados (Cap. 4)", "novembro a dezembro/2026"],
        ["Redação das conclusões (Cap. 5)", "dezembro/2026 a janeiro/2027"],
        ["Correção do backtest econômico", "novembro a dezembro/2026"],
        ["Revisão dos apontamentos da qualificação", "dezembro/2026 a fevereiro/2027"],
        ["Artigo 1 — revisão e submissão", "novembro/2026 a janeiro/2027"],
        ["**Artigo 2 — objeto da Parte II desta nota**", "**dezembro/2026 a fevereiro/2027**"],
        ["Revisão geral e formatação ABNT", "janeiro a fevereiro/2027"],
        ["Entrega à comissão e agendamento", "fevereiro/2027"],
        ["**Defesa da dissertação**", "**março/2027**"]],
       esc="META",
       larguras=[3.6, 2.6])

h2("1.7 Slides de julho que foram suprimidos")

par("Quatro slides saíram, por redundância com os blocos novos, e registramos a justificativa "
    "para que os senhores possam discordar:")

marc("**“Discussão dos Resultados”** — seu conteúdo foi absorvido e ampliado pelo bloco de "
     "Conclusões.")
marc("**“Próximas etapas”** — substituído pelo cronograma novo, que vai até a defesa.")
marc("**“Modelagem Preditiva Direcional”** — reproduzia em texto corrido a mesma tabela do slide "
     "“Experimentos e Resultados: Direção”, acrescida do conteúdo de “Comparação com o baseline”.")
marc("**Duas das três “Lacunas da Literatura”** — eram o mesmo slide em construção progressiva "
     "(uma, duas e três lacunas). Manteve-se o completo.")

h2("1.8 Procedência dos números")

par("Nenhum número da apresentação foi digitado manualmente. Os geradores leem os arquivos de "
    "resultado em `CVM/dados/`, de modo que qualquer reexecução propaga automaticamente para os "
    "slides. A relação de arquivos consta do `00_LEIA-ME.md` da pasta do seminário.")

h2("1.9 Dois pontos submetidos à apreciação")

par("**(a) Pendência no backtest econômico do Capítulo 4.** O parágrafo que reporta retorno "
    "acumulado de +22,1% para a estratégia contra +2,6% para a passiva, com índices de Sharpe de "
    "0,7 e 0,2, foi produzido por rotina que compunha retornos **logarítmicos** por multiplicação. "
    "O erro foi identificado e o código corrigido; a reexecução depende de arquivo de base que "
    "não está na máquina de trabalho atual. A direção do ajuste é de elevação em ambas as pontas; "
    "a razão entre elas é o que importa e pode se alterar. Propomos **declarar a pendência na "
    "sessão** e concluí-la em dezembro.")

par("**(b) Duração.** Os 78 slides não se ajustam a uma exposição de 20 minutos. Foi preparado um "
    "roteiro curto de 26 slides, mantendo-se os demais como apoio para a arguição. Solicitamos "
    "orientação quanto ao tempo efetivamente disponível.")

doc.add_page_break()

# ============================================================================
h1("PARTE II · Proposta do Artigo 2")

par("**O pedido.** Os senhores solicitaram um artigo que compare os resultados obtidos para a "
    "PETR4 com os de outras cinco ações entre as mais importantes e influentes da B3. Esta parte "
    "apresenta a pergunta de pesquisa proposta, o critério de seleção dos cinco papéis, o que já "
    "está medido, um **recorte preliminar com dados reais**, o desenho do artigo e os pontos que "
    "dependem de decisão dos orientadores.")

h2("2.1 Por que este artigo se sustenta como contribuição autônoma")

par("A dissertação estuda um ativo; o Artigo 1 estuda o ato de divulgação em "
    f"{A1['n_papeis']} papéis, de forma agregada. **Falta a camada intermediária**: a comparação "
    "papel a papel, que responde se o comportamento observado na PETR4 é típico ou atípico entre "
    "os ativos de maior peso do índice. Essa é precisamente a pergunta que um avaliador externo "
    "formula ao ler a dissertação, e hoje ela não tem resposta publicada.")

caixa("**Pergunta de pesquisa proposta:** o padrão observado na PETR4 — ausência de previsibilidade "
      "direcional acompanhada de elevação significativa de magnitude concentrada na cauda — se "
      "reproduz nas demais ações de maior peso do Ibovespa, ou a PETR4 constitui caso extremo?")

par("A pergunta é falsificável, tem resposta mensurável com dado já coletado, e **o resultado "
    "preliminar indica heterogeneidade relevante** — isto é, há achado, e não apenas replicação.")

h2("2.2 Seleção dos cinco papéis")

par("Propõe-se manter o **mesmo critério objetivo** já adotado e defendido na dissertação: peso na "
    "carteira teórica do Ibovespa (consultada no sistema da B3 em 02/10/2026), restrito aos papéis "
    "já cobertos pela coleta de comunicados da CVM e de preços. O quadro abaixo ordena os "
    "candidatos e traz, ao lado do peso, o número de Fatos Relevantes — que é o que determina a "
    "potência do estudo de evento:")

_sel = [("VALE3", "Mineração"), ("ITUB4", "Banco"), ("SBSP3", "Saneamento"),
        ("BBDC4", "Banco"), ("B3SA3", "Infraestrutura de mercado"),
        ("BBAS3", "Banco"), ("ITSA4", "Holding financeira"),
        ("BPAC11", "Banco de investimento"), ("ABEV3", "Consumo")]
_rows = [["**PETR4**", "**Petróleo e gás**",
          f"**{num(TOP['papeis']['PETR4']['peso_ibovespa_pct'], 2)}**",
          f"**{TOP['papeis']['PETR4']['n_eventos_cvm']['fato_relevante']}**",
          "**referência**"]]
for tk, setor in _sel:
    d = TOP["papeis"][tk]
    nfr = d["n_eventos_cvm"]["fato_relevante"]
    _rows.append([tk, setor, num(d["peso_ibovespa_pct"], 2), str(nfr),
                  "**indicado**" if tk in ("VALE3", "ITUB4", "SBSP3", "BBDC4", "B3SA3")
                  else "alternativa"])
tabela(["Papel", "Setor", "Peso Ibov. (%)", "Fatos Relev.", "Situação"],
       _rows,
       esc="**Papéis:** os dez da modelagem mais os candidatos do Artigo 2. A **PETR4** é o termo "
           "de comparação, e não entra na lista de candidatos por já ser o ativo da dissertação.",
       larguras=[0.8, 1.9, 1.1, 1.0, 1.2])

par("**Seleção indicada, por peso:** VALE3, ITUB4, SBSP3, BBDC4 e B3SA3. É a aplicação direta do "
    "critério já em uso, portanto a mais fácil de defender e a mais difícil de acusar de escolha "
    "conveniente.")

par("**Duas ressalvas que precisamos submeter aos senhores**, porque afetam o desenho:")

num_item("**Concentração setorial.** ITUB4 e BBDC4 são ambos bancos de grande porte, e B3SA3 é "
         "infraestrutura de mercado. A amostra fica financeira em três dos seis papéis. Isso "
         "reflete a composição real do Ibovespa, mas limita a leitura setorial do resultado.")
num_item("**Potência desigual.** BBDC4 (61 Fatos Relevantes) e B3SA3 (65) têm cerca de um oitavo "
         "dos eventos da PETR4 (537). O intervalo de confiança desses dois papéis é "
         "correspondentemente mais largo, e isso deve ser reportado em cada tabela, não apenas "
         "em nota.")

par("**Alternativa, se os senhores preferirem privilegiar potência estatística:** substituir BBDC4 "
    "e B3SA3 por **BBAS3** (155 Fatos Relevantes) e **ITSA4** (107). A amostra ganha precisão e "
    "perde a aderência estrita ao critério de peso — e continua financeira. Registramos a opção "
    "sem adotá-la, por entender que a consistência do critério vale mais que o ganho marginal de "
    "potência.")

h2("2.3 O que já está medido — e por que o artigo não exige experimento novo")

par("Considerando que a fase experimental está encerrada, importa demonstrar que o artigo se "
    "escreve com o que já foi executado. Está disponível, **por papel**:")

tabela(["Dimensão", "Fonte", "Situação"],
       [["Direção: acurácia, precisão, F1, AUC e binomial, em três arranjos",
         "`comparativo_top10_acoes.json`", "**medido**"],
        ["Volatilidade: R²-OS do HAR e do Prophet contra régua ancorada",
         "`prophet_vs_garch_svm_xgboost.json`", "**medido**"],
        ["Efeito do FinBERT, com e sem, nos dois alvos",
         "`prophet_vs_garch_svm_xgboost.json`", "**medido**"],
        ["Betas do modelo de mercado e braços com retorno anormal",
         "`retorno_anormal_e_painel.json`", "**medido**"],
        ["Simulação econômica por investidor",
         "`simulacao_reais_por_investidor.json`", "**medido**"],
        ["Peso no índice, preço, acionistas e contagem de eventos",
         "`comparativo_top10_acoes.json`", "**medido**"],
        ["Estudo de evento **por papel** (direção e magnitude)",
         "`estudo_evento_por_papel.json`", "**recortado agora** — ver 2.4"]],
       esc="TOP10",
       larguras=[2.8, 2.3, 1.1])

caixa("O único item que faltava era o estudo de evento **desagregado por papel**. Ele foi obtido "
      "por **recorte do resultado já existente** — o arquivo de retornos anormais por evento que o "
      f"estudo do Artigo 1 gravou, com os {num(EV['n_eventos'], 0)} eventos. **Nada foi "
      "reestimado**, nenhum modelo foi retreinado, e a rotina de recorte reproduz o agregado "
      f"publicado com exatidão (razão {num(EPP['conferencia_agregado']['razao_media_fr'], 4)} "
      f"contra {num(EPP['conferencia_agregado']['valor_publicado'], 4)} publicado; CAR "
      f"{num(EPP['conferencia_agregado']['car_medio_fr_pct'], 4)}% contra "
      f"{num(EPP['conferencia_agregado']['car_publicado_pct'], 4)}%). Entendemos que isso não "
      "configura experimento novo, mas submetemos o juízo aos senhores.")

h2("2.4 Resultado preliminar: o estudo de evento por papel")

par("Fatos Relevantes, janela [0,+1], mínimo de 30 eventos por papel fixado antes da apuração. A "
    "coluna **razão** mede quanto o papel se move em relação ao que se esperaria de um dia comum "
    "seu: 1,000 significa movimento normal. A coluna **mediana** mede o evento típico, e **p99** a "
    "cauda.")

_lin = []
for tk, v in EPP["papeis"].items():
    lim = EPP["bonferroni"]["limiar"]
    _lin.append([
        f"**{tk}**" if tk == "PETR4" else tk,
        str(v["n_eventos"]),
        f"{num(v['direcao']['car_medio_pct'], 4)}",
        num(v["direcao"]["p"], 3),
        num(v["magnitude"]["razao_media"], 3),
        pcien(v["magnitude"]["p"]),
        "**sim**" if v["magnitude"]["p"] < lim else "não",
        num(v["magnitude"]["mediana"], 3),
        num(v["magnitude"]["p99"], 2),
    ])
tabela(["Papel", "n", "CAR (%)", "p dir.", "Razão", "p magn.", "Magn. signif.?",
        "Mediana", "p99"],
       _lin, esc="EPP",
       larguras=[0.72, 0.42, 0.68, 0.55, 0.52, 0.78, 0.82, 0.66, 0.5], sz=8.5)
nota(f"Limiar de Bonferroni desta família: {num(EPP['bonferroni']['limiar'], 6)} "
     f"({EPP['bonferroni']['n_testes']} testes — duas perguntas × "
     f"{len(EPP['papeis'])} papéis avaliáveis). ABEV3 foi excluída por ter apenas "
     f"{EPP['nao_avaliaveis']['ABEV3']['n_eventos']} Fatos Relevantes. "
     f"Rotina: `CVM/31_estudo_evento_por_papel.py`.")

h2("2.5 Os três achados que se desenham")

_sig = [t for t, v in EPP["papeis"].items() if v["magnitude"]["p"] < EPP["bonferroni"]["limiar"]]
par(f"**Achado 1 — a dissociação entre direção e magnitude se reproduz, e com robustez.** Após "
    f"correção de Bonferroni, a magnitude é significativa em **{len(_sig)} dos "
    f"{len(EPP['papeis'])} papéis avaliáveis** ({', '.join(_sig)}), enquanto a direção é "
    f"significativa em **nenhum**. O padrão da PETR4 não é peculiaridade dela: é regra entre os "
    f"papéis de maior peso do índice.")

par("**Achado 2 — e este é o conteúdo próprio do artigo: a concentração na cauda é heterogênea, e "
    "a PETR4 é o caso extremo.** Entre os papéis com magnitude significativa, a PETR4 reúne "
    f"simultaneamente a **menor mediana** ({num(EPP['papeis']['PETR4']['magnitude']['mediana'], 3)}) "
    f"e o **maior percentil 99** ({num(EPP['papeis']['PETR4']['magnitude']['p99'], 2)}). "
    "Em VALE3, ITUB4, SBSP3 e BBDC4 a mediana fica **acima** de 1,000 — ou seja, nesses papéis o "
    "Fato Relevante típico já move mais que um dia comum, enquanto na PETR4 o evento típico move "
    "**menos**, e o efeito médio vem inteiramente de uma minoria de episódios.")

caixa("**A consequência metodológica, que convém a nós mesmos declarar:** a dissertação elegeu "
      "justamente o ativo em que o efeito é mais concentrado na cauda. Isso **ajuda a explicar** "
      "por que a previsão direcional diária fracassou na PETR4 de forma tão limpa — e constitui, "
      "ao mesmo tempo, uma ressalva de validade externa que o artigo deve enunciar, não omitir.")

par("**Achado 3 — um falso positivo exemplar.** ITSA4 apresenta direção com "
    f"p = {num(EPP['papeis']['ITSA4']['direcao']['p'], 3)}, abaixo de 0,05, e CAR de "
    f"+{num(EPP['papeis']['ITSA4']['direcao']['car_medio_pct'], 4)}%. Não sobrevive ao limiar "
    f"corrigido de {num(EPP['bonferroni']['limiar'], 6)}. O artigo pode usá-lo didaticamente: é "
    "exatamente o resultado que seria publicado como descoberta por um desenho sem correção para "
    "múltiplas comparações.")

h2("2.6 Desenho proposto do artigo")

tabela(["Seção", "Conteúdo", "Origem"],
       [["1 · Introdução",
         "a dissociação direção/magnitude; a lacuna da comparação papel a papel", "a escrever"],
        ["2 · Trabalhos relacionados",
         "recorte da RSL já feita, com ênfase em estudos multiativo", "**existe**"],
        ["3 · Dados",
         f"comunicados da CVM com hora oficial; {JANELA} para a modelagem; "
         f"{num(EV['n_eventos'], 0)} eventos para o estudo de evento", "**existe**"],
        ["4 · Método",
         "modelo de mercado; GARCH e HAR por papel; SVM e XGBoost; Bonferroni e "
         "bootstrap em blocos de data", "**existe**"],
        ["5 · Resultados — estudo de evento por papel",
         "a tabela da seção 2.4 acima, com decomposição por percentil", "**existe**"],
        ["6 · Resultados — previsão por papel",
         "direção e volatilidade por papel; efeito do FinBERT", "**existe**"],
        ["7 · Discussão",
         "a heterogeneidade da cauda e o que ela implica para a escolha do ativo", "a escrever"],
        ["8 · Limitações e conclusão",
         "potência desigual; concentração setorial; alvo diário", "a escrever"]],
       esc="META",
       larguras=[1.8, 3.1, 1.1])

par("**Estimativa de esforço:** quatro seções já se escrevem a partir de material existente; três "
    "são de redação nova. Não há execução de modelo pendente. É compatível com a janela de "
    "dezembro a fevereiro, em paralelo à redação da dissertação, sem concorrer com ela — porque "
    "as seções 3 a 6 do artigo são reformulação do Capítulo 4.")

h2("2.7 Pontos que dependem de decisão dos senhores")

num_item("**A seleção dos cinco papéis.** Indicamos VALE3, ITUB4, SBSP3, BBDC4 e B3SA3, por "
         "consistência de critério. A alternativa de maior potência substitui BBDC4 e B3SA3 por "
         "BBAS3 e ITSA4.")
num_item("**O enquadramento do recorte por papel.** Entendemos que desagregar um estudo de evento "
         "já executado não configura experimento novo, mas a decisão sobre o encerramento da fase "
         "experimental é dos senhores.")
num_item("**Veículo e idioma.** A escolha de periódico ou conferência determina extensão, idioma e "
         "formato das tabelas. O Artigo 1 tem a mesma pendência.")
num_item("**Autoria e ordem.** O Artigo 1 registra pendência quanto à coautoria do Prof. Emerson, "
         "autor da medida de volatilidade relativa à semana anterior empregada em ambos os "
         "trabalhos.")
num_item("**Relação com o Artigo 1.** Há sobreposição de dados e de método. Convém definir se os "
         "dois artigos vão a veículos distintos e como cada um cita o outro, para evitar "
         "autoplágio.")

h2("2.8 Síntese")

par("O artigo solicitado é viável com dado já coletado e modelo já executado; tem pergunta própria, "
    "falsificável; e o recorte preliminar indica que ele produz **achado, e não apenas replicação** "
    "— a dissociação entre direção e magnitude se confirma nos papéis de maior peso do índice, ao "
    "mesmo tempo que a concentração na cauda se revela heterogênea, com a PETR4 no extremo. Esse "
    "segundo ponto qualifica a validade externa da dissertação e, a nosso juízo, deve ser enunciado "
    "por nós antes que o seja por um arguidor.")

doc.save(str(SAIDA))
print(f"gerado: {SAIDA.name}")
