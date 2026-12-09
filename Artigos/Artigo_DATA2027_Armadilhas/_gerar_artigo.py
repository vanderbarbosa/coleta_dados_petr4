# -*- coding: utf-8 -*-
# ==============================================================================
#   POSITION PAPER PARA O DATA 2027 — tema 6, quatro armadilhas de medição
#   BILÍNGUE: ARTIGO_EN.docx (submissão) e ARTIGO_PT.docx (leitura).
#
#   DATA 2027, trilha de position paper: submissão 25/03/2027, notificação
#   17/05/2027, 8 páginas no camera-ready. Qualis A1.
#
#   É o SEGUNDO trabalho enviado ao DATA — o outro, sobre heterogeneidade,
#   vai pela trilha regular, com prazo e gênero diferentes.
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X          # noqa: E402
import _render_bilingue as R      # noqa: E402

A1 = json.loads((AQUI.parent.parent / "CVM" / "dados" / "numeros_artigo1.json")
                .read_text(encoding="utf-8"))
A24 = json.loads((AQUI / "dados" / "armadilhas_2_e_4.json")
                 .read_text(encoding="utf-8"))
CMP = json.loads((AQUI.parent / "Artigo_3_Armadilhas_de_Medicao" / "dados"
                  / "composicao_vs_efeito.json").read_text(encoding="utf-8"))
R2, R4 = A24["armadilha_2_regra_degenerada"], A24["armadilha_4_agrupamento"]

# ──────────────────────────────────────────────────────────────────────────
#   ARMADILHA 1 — o piso da razão. A medida é uma razão sobre a média
#   recente do próprio papel; lê-la contra 1,00 em vez de contra o piso
#   medido no controle infla o excesso. Fonte: numeros_artigo1.json.
# ──────────────────────────────────────────────────────────────────────────
PISO_V, PISO_G = A1["vol"]["sem"], A1["qtd"]["sem"]      # 1,031 e 1,060
RAZAO_V, RAZAO_G = A1["vol"]["com"], A1["qtd"]["com"]    # razão no evento
ING_V = 100 * (RAZAO_V - 1.0)        # excesso lido contra 1,00
ING_G = 100 * (RAZAO_G - 1.0)
CORR_V, CORR_G = A1["vol"]["exc"], A1["qtd"]["exc"]      # contra o piso
FAT_V, FAT_G = ING_V / CORR_V, ING_G / CORR_G

# ──────────────────────────────────────────────────────────────────────────
#   ARMADILHA 3 — composição. Comparar o NÍVEL do grupo de evento com o
#   do grupo sem evento mistura o tratamento com a liquidez do emissor.
#   Fonte: Artigo_3_Armadilhas_de_Medicao/dados/composicao_vs_efeito.json.
# ──────────────────────────────────────────────────────────────────────────
NIVEL_G = CMP["medidas"]["volume"]["bruto_pct"]          # +71,8%
NIVEL_V = CMP["medidas"]["oscilacao_dia"]["bruto_pct"]   # +10,9%
CTRL_G = CMP["controlado"]["volume_pct"]                 # +16,5%
CTRL_V = CMP["controlado"]["oscilacao_pct"]              # +9,6%
FAT_CMP_G, FAT_CMP_V = NIVEL_G / CTRL_G, NIVEL_V / CTRL_V
N_SEM, N_COM = CMP["n_sem"], CMP["n_com"]

N_CTRL, N_EV = A1["n_controle"], A1["n_eventos"]

# ──────────────────────────────────────────────────────────────────────────
#   ARMADILHA 2 — medida em codigo/armadilhas_2_e_4.py
# ──────────────────────────────────────────────────────────────────────────
CONST = 100 * R2["ingenua"]["constancia"]
GANHO_ING = 100 * (R2["ingenua"]["acuracia"] - R2["ingenua"]["majoritaria"])
CONST_TOM = 100 * R2["so_com_tom"]["constancia"]
GANHO_TOM = 100 * (R2["so_com_tom"]["acuracia"]
                   - R2["so_com_tom"]["majoritaria"])
CONST_MED = 100 * R2["corrigida"]["constancia"]
PCT_ZERO = R2["pct_contraste_zero"]
PCT_TOM = R2["so_com_tom"]["pct_das_sessoes"]


def n(x, c=3):
    s = f"{x:.{c}f}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def mil(x):
    return f"{x:,}".replace(",", "." if X.IDIOMA == "pt" else ",")


def abstract():
    return (
f"""Event studies that combine market data with textual signals rest on a handful of normalisation and baseline decisions that look technical and are treated as such. We argue that four of them are not technical at all, and we report for each the figure a naive decision produces, the figure a defensible one produces, and the distance between them. Measuring a ratio against one instead of against its measured control floor inflates the volatility excess by a factor of {n(FAT_V, 2)} and the volume excess by {n(FAT_G, 2)}. Comparing levels between event and non-event securities instead of normalising each against its own history inflates the volume excess by {n(FAT_CMP_G, 2)}. A directional rule built from sentiment counts predicts the same class on {CONST:.1f}% of sessions, and {R4['pct_sessoes_agrupadas']:.1f}% of event sessions carry more than one filing, which makes single-document attribution impossible for {R4['pct_documentos_em_sessao_agrupada']:.1f}% of the documents. We made all four errors ourselves in the course of a larger study and corrected them before concluding; the paper is written from that position rather than from a reviewer's.""",

f"""Estudos de evento que combinam dados de mercado com sinais textuais repousam sobre um punhado de decisões de normalização e de linha de base que parecem técnicas e são tratadas como tais. Sustentamos que quatro delas não são nada técnicas, e reportamos, para cada uma, o número que a decisão ingênua produz, o número que a decisão defensável produz, e a distância entre eles. Medir uma razão contra um, em vez de contra seu piso de controle medido, infla o excesso de volatilidade por um fator de {n(FAT_V, 2)} e o de volume por {n(FAT_G, 2)}. Comparar níveis entre papéis com e sem evento, em vez de normalizar cada um contra o próprio histórico, infla o excesso de volume por {n(FAT_CMP_G, 2)}. Uma regra direcional construída a partir de contagens de sentimento prevê a mesma classe em {n(CONST, 1)}% dos pregões, e {n(R4['pct_sessoes_agrupadas'], 1)}% dos pregões de evento carregam mais de um documento, o que torna impossível a atribuição a um documento único para {n(R4['pct_documentos_em_sessao_agrupada'], 1)}% dos documentos. Cometemos as quatro no curso de um estudo maior e as corrigimos antes de concluir; o artigo é escrito dessa posição, e não da de um revisor.""")


def corpo():
    return [
("secao", "1  INTRODUCTION", "1  INTRODUÇÃO"),
("p0",
 "Pointing out that measurement decisions matter is not a contribution. Every methodological commentary does it, and the advice is usually too general to change anyone's practice. What is missing is the quantity: how much does a particular careless decision actually shift the number that gets published?",
 "Apontar que decisões de medição importam não é contribuição. Todo comentário metodológico o faz, e o conselho é em geral geral demais para mudar a prática de alguém. O que falta é a quantidade: quanto, de fato, uma decisão descuidada específica desloca o número que acaba publicado?"),
("p",
 "This paper supplies that quantity for four decisions, measured on the same corpus so that the magnitudes are comparable. Each of the four is a decision we made wrongly first and corrected afterwards, which is why we can report both figures. We think the position is worth stating plainly: the paper is not a warning addressed to others, it is a report of our own corrections with the cost of each attached.",
 "Este artigo fornece essa quantidade para quatro decisões, medidas sobre o mesmo corpus para que as magnitudes sejam comparáveis. Cada uma das quatro é uma decisão que tomamos errada primeiro e corrigimos depois, e é por isso que podemos reportar os dois números. Achamos que a posição merece ser dita sem rodeios: o artigo não é uma advertência endereçada a terceiros, é o relato das nossas próprias correções com o custo de cada uma anexado."),
("p",
 "The four are: a ratio whose neutral point is assumed to be one and is not; a decision rule that appears predictive and is in fact constant; an excess computed over a control group that differs from the treatment group in composition; and event clustering that prevents attribution to any single document.",
 "As quatro são: uma razão cujo ponto neutro se supõe ser um e não é; uma regra de decisão que parece preditiva e é de fato constante; um excesso computado sobre um grupo de controle que difere do grupo de tratamento em composição; e o agrupamento de eventos, que impede a atribuição a qualquer documento isolado."),

("secao", "2  SETTING", "2  CENÁRIO"),
("p0",
 f"All four pitfalls are demonstrated on one body of data: mandatory disclosure filings by listed Brazilian companies, matched to the trading sessions on which they arrived. The outcome measures are the session's volatility and its traded volume. Using one corpus throughout is deliberate: it makes the magnitudes comparable, which a survey of examples drawn from different studies could not do.",
 f"As quatro armadilhas são demonstradas sobre um mesmo conjunto de dados: documentos de divulgação obrigatória de companhias abertas brasileiras, casados aos pregões em que chegaram. As medidas de desfecho são a volatilidade do pregão e seu volume negociado. Usar um só corpus do começo ao fim é deliberado: torna as magnitudes comparáveis, o que um apanhado de exemplos tirados de estudos diferentes não conseguiria."),
("p",
 f"The four pitfalls are measured on different slices of that body, because they are different questions, and we name the slice in every table and figure. Pitfalls 1 and 3 use {mil(N_EV)} events against {mil(N_CTRL)} control sessions, under the two normalisations the respective pitfall contrasts. Pitfall 2 uses {mil(R2['n_papel_pregao'])} asset-sessions across {R2['n_papeis']} securities, which is where a sentiment label and a next-session return both exist. Pitfall 4 uses the full filing table, {mil(R4['n_documentos'])} documents over {mil(R4['n_papel_pregao_com_evento'])} asset-sessions, because the question is about the documents themselves.",
 f"As quatro armadilhas são medidas em recortes diferentes desse conjunto, porque são perguntas diferentes, e nomeamos o recorte em toda tabela e figura. As armadilhas 1 e 3 usam {mil(N_EV)} eventos contra {mil(N_CTRL)} pregões de controle, sob as duas normalizações que a respectiva armadilha contrasta. A armadilha 2 usa {mil(R2['n_papel_pregao'])} papel-pregões de {R2['n_papeis']} papéis, que é onde existem ao mesmo tempo um rótulo de sentimento e um retorno do pregão seguinte. A armadilha 4 usa a tabela inteira de documentos, {mil(R4['n_documentos'])} documentos em {mil(R4['n_papel_pregao_com_evento'])} papel-pregões, porque a pergunta é sobre os próprios documentos."),

("secao", "3  PITFALL 1: THE RATIO FLOOR IS NOT ONE",
         "3  ARMADILHA 1: O PISO DA RAZÃO NÃO É UM"),
("p0",
 "The measure is a ratio: the session of interest divided by a recent average. It is natural to read 1.00 as the point of no effect, and to report any excess over it as the effect of the event. That reading is wrong, and the error is in the direction that flatters the hypothesis.",
 "A medida é uma razão: o pregão de interesse dividido por uma média recente. É natural ler 1,00 como o ponto de efeito nulo, e reportar qualquer excesso sobre ele como o efeito do evento. Essa leitura está errada, e o erro vai na direção que favorece a hipótese."),
("p",
 f"Measured on the {mil(N_CTRL)} sessions where nothing happened, the same ratio already averages {n(PISO_V)} for volatility and {n(PISO_G)} for volume. The cause is distributional: a session can be five times more agitated than its recent average but cannot be five times less, because the measure is bounded below by zero. The right tail lifts the mean and the left tail cannot pull it back.",
 f"Medida sobre os {mil(N_CTRL)} pregões em que nada aconteceu, a mesma razão já tem média {n(PISO_V)} para a volatilidade e {n(PISO_G)} para o volume. A causa é distribucional: um pregão pode ser cinco vezes mais agitado que sua média recente, mas não pode ser cinco vezes menos, porque a medida é limitada por baixo em zero. A cauda direita levanta a média e a esquerda não a traz de volta."),
("fig", "fig2_floor.png", 12.0),
("leg",
 f"**Figure 1:** Why the floor is above one. The ratio is bounded below by zero and unbounded above, so its mean over sessions with no event sits at {n(PISO_V)}, not at 1.00. The histogram shape is illustrative; the two marked values are measured.",
 f"**Figura 1:** Por que o piso está acima de um. A razão é limitada por baixo em zero e ilimitada por cima, de modo que sua média sobre pregões sem evento fica em {n(PISO_V)}, e não em 1,00. A forma do histograma é ilustrativa; os dois valores marcados são medidos."),
("p",
 f"**The cost.** On event sessions the volatility ratio averages {n(RAZAO_V)}. Read against 1.00, that is an excess of {n(ING_V, 1)}%; read against the measured floor of {n(PISO_V)}, it is {n(CORR_V, 1)}%. The naive figure is {n(FAT_V, 2)} times the defensible one. For volume the ratio is {n(RAZAO_G)}, giving {n(ING_G, 1)}% against one and {n(CORR_G, 1)}% against the floor of {n(PISO_G)} — a factor of {n(FAT_G, 2)}. Neither factor reverses the sign of the finding, and we do not claim it does; what it changes is the size, and the size is what such papers report in their abstracts.",
 f"**O custo.** Nos pregões de evento a razão de volatilidade tem média {n(RAZAO_V)}. Lida contra 1,00, isso é um excesso de {n(ING_V, 1)}%; lida contra o piso medido de {n(PISO_V)}, é de {n(CORR_V, 1)}%. O número ingênuo é {n(FAT_V, 2)} vezes o defensável. Para o volume a razão é {n(RAZAO_G)}, dando {n(ING_G, 1)}% contra um e {n(CORR_G, 1)}% contra o piso de {n(PISO_G)} — fator de {n(FAT_G, 2)}. Nenhum dos dois fatores inverte o sinal do achado, e não afirmamos que inverta; o que ele muda é o tamanho, e o tamanho é o que artigos desse tipo reportam no resumo."),

("secao", "4  PITFALL 2: A RULE THAT LOOKS PREDICTIVE AND IS CONSTANT",
         "4  ARMADILHA 2: UMA REGRA QUE PARECE PREDITIVA E É CONSTANTE"),
("p0",
 "A common way to turn a sentiment classifier into a directional prediction is to count the positive and negative items of a period, take the difference, and predict the sign. The rule is interpretable, it is cheap, and it appears to carry information.",
 "Um caminho comum para transformar um classificador de sentimento em previsão direcional é contar os itens positivos e negativos de um período, tomar a diferença e prever o sinal. A regra é interpretável, é barata e parece carregar informação."),
("p",
 f"It does not, and the reason is not the one usually suspected. The suspicion falls on class imbalance between positive and negative, which in our corpus is mild: {mil(R2['rotulos']['NEGATIVE'])} negative labels against {mil(R2['rotulos']['POSITIVE'])} positive, a ratio of {n(R2['rotulos']['razao_neg_pos'], 2)}. The real cause is the third class. {mil(R2['rotulos']['NEUTRAL'])} of the documents are labelled neutral, so on {n(PCT_ZERO, 1)}% of asset-sessions the difference between the counts is exactly zero.",
 f"Não carrega, e a razão não é a que normalmente se suspeita. A suspeita recai sobre o desbalanceamento entre positivo e negativo, que em nosso corpus é brando: {mil(R2['rotulos']['NEGATIVE'])} rótulos negativos contra {mil(R2['rotulos']['POSITIVE'])} positivos, razão de {n(R2['rotulos']['razao_neg_pos'], 2)}. A causa real é a terceira classe. {mil(R2['rotulos']['NEUTRAL'])} dos documentos são rotulados como neutros, de modo que em {n(PCT_ZERO, 1)}% dos papel-pregões a diferença entre as contagens é exatamente zero."),
("p",
 f"A sign rule applied to a quantity that is zero three quarters of the time is not a prediction. It emits the same class on {n(CONST, 1)}% of the {mil(R2['n_papel_pregao'])} asset-sessions, and its accuracy sits {n(GANHO_ING, 2)} percentage points above the majority class — which is to say, at the majority class.",
 f"Uma regra de sinal aplicada a uma quantidade que é zero em três quartos das vezes não é previsão. Ela emite a mesma classe em {n(CONST, 1)}% dos {mil(R2['n_papel_pregao'])} papel-pregões, e sua acurácia fica {n(GANHO_ING, 2)} ponto percentual acima da classe majoritária — ou seja, na classe majoritária."),
("sub", "4.1  The obvious correction does not work",
        "4.1  A correção óbvia não funciona"),
("p0",
 f"The natural repair is to stop comparing against zero and compare instead against the recent behaviour of the same series: predict an increase when the contrast exceeds the median of the asset's own {R2['janela_mediana']} previous occurrences. We tried it, and it changes almost nothing — the rule still emits the same class on {n(CONST_MED, 1)}% of sessions. The reason is immediate in hindsight: when the quantity is zero most of the time, its recent median is also zero, and the new threshold reproduces the old one.",
 f"O reparo natural é parar de comparar com zero e comparar com o comportamento recente da própria série: prever alta quando o contraste supera a mediana das {R2['janela_mediana']} ocorrências anteriores do próprio papel. Tentamos, e quase nada muda — a regra ainda emite a mesma classe em {n(CONST_MED, 1)}% dos pregões. A razão é imediata em retrospecto: quando a quantidade é zero na maior parte do tempo, sua mediana recente também é zero, e o novo limiar reproduz o antigo."),
("p",
 f"What does work is to restrict the rule to the sessions where it is defined at all. On the {n(PCT_TOM, 1)}% of sessions with a non-zero contrast ({mil(R2['so_com_tom']['n'])} sessions), the rule stops being degenerate: it emits the majority class on {n(CONST_TOM, 1)}% of them, and accuracy moves to {n(GANHO_TOM, 2)} points above the majority class. That is still a small effect, and we do not present it as a working predictor. The point is that the first number was not small, it was empty, and the two look alike when only accuracy is reported.",
 f"O que funciona é restringir a regra aos pregões em que ela é definida. Nos {n(PCT_TOM, 1)}% de pregões com contraste diferente de zero ({mil(R2['so_com_tom']['n'])} pregões), a regra deixa de ser degenerada: emite a classe majoritária em {n(CONST_TOM, 1)}% deles, e a acurácia passa a {n(GANHO_TOM, 2)} pontos acima da classe majoritária. Ainda é efeito pequeno, e não o apresentamos como preditor que funcione. O ponto é que o primeiro número não era pequeno, era vazio — e os dois se parecem quando só a acurácia é reportada."),
("p",
 f"**The cost.** Not a factor, in this case, but a category error: a published accuracy of {n(100 * R2['ingenua']['acuracia'], 2)}% reads as a weak result and is in fact a constant. **Why the error survives review.** Because the diagnostic that exposes it — the proportion of sessions on which the rule emits each class — is almost never reported, and it is one line of code.",
 f"**O custo.** Não é um fator, neste caso, e sim um erro de categoria: uma acurácia publicada de {n(100 * R2['ingenua']['acuracia'], 2)}% é lida como resultado fraco e é, de fato, uma constante. **Por que o erro sobrevive à revisão.** Porque o diagnóstico que a expõe — a proporção de pregões em que a regra emite cada classe — quase nunca é reportado, e é uma linha de código."),

("secao", "5  PITFALL 3: COMPOSITION, NOT TREATMENT",
         "5  ARMADILHA 3: COMPOSIÇÃO, NÃO TRATAMENTO"),
("p0",
 "Comparing event sessions with non-event sessions assumes the two groups differ only in the event. They rarely do. Companies that file often are larger and more heavily traded than companies that file rarely, so the event group is systematically composed of more liquid securities. Part of the measured excess is then a property of the sample, not of the treatment.",
 "Comparar pregões de evento com pregões sem evento supõe que os dois grupos difiram apenas no evento. Raramente diferem. Companhias que divulgam com frequência são maiores e mais negociadas que as que divulgam raramente, de modo que o grupo de evento é sistematicamente composto de papéis mais líquidos. Parte do excesso medido é então propriedade da amostra, e não do tratamento."),
("fig", "fig1_pitfalls.png", 13.2),
("leg",
 f"**Figure 2:** The four measured pairs: pitfall 1 on the left, pitfall 3 on the right, each for volatility and for traded volume. Note that the vertical scales differ between panels — the comparison each panel makes is the one inside it, and the factor is printed below. **Scope:** pitfall 1 on {mil(N_EV)} events against {mil(N_CTRL)} control sessions (numeros_artigo1.json); pitfall 3 on {mil(N_COM)} sessions with a filing against {mil(N_SEM)} without (composicao_vs_efeito.json).",
 f"**Figura 2:** Os quatro pares medidos: a armadilha 1 à esquerda, a armadilha 3 à direita, cada uma para volatilidade e para volume negociado. Note que as escalas verticais diferem entre os painéis — a comparação que cada painel faz é a de dentro dele, e o fator está impresso abaixo. **Escopo:** armadilha 1 sobre {mil(N_EV)} eventos contra {mil(N_CTRL)} pregões de controle (numeros_artigo1.json); armadilha 3 sobre {mil(N_COM)} pregões com documento contra {mil(N_SEM)} sem (composicao_vs_efeito.json)."),
("p",
 f"**The cost.** Comparing levels, the traded volume of a session with a filing exceeds that of a session without by {n(NIVEL_G, 1)}% ({n(CMP['medidas']['volume']['com'], 2)} million shares against {n(CMP['medidas']['volume']['sem'], 2)}). Normalising each session against the same security's own recent history, which removes the level difference between issuers, brings the excess to {n(CTRL_G, 1)}% — a factor of {n(FAT_CMP_G, 2)}. **This is the largest of the four.**",
 f"**O custo.** Comparando níveis, o volume negociado de um pregão com documento excede o de um pregão sem em {n(NIVEL_G, 1)}% ({n(CMP['medidas']['volume']['com'], 2)} milhões de ações contra {n(CMP['medidas']['volume']['sem'], 2)}). Normalizar cada pregão contra o histórico recente do próprio papel, o que remove a diferença de nível entre emissores, traz o excesso a {n(CTRL_G, 1)}% — fator de {n(FAT_CMP_G, 2)}. **Esta é a maior das quatro.**"),
("p",
 f"Volume is far more exposed than volatility, and the contrast is instructive. The same comparison on intraday oscillation goes from {n(NIVEL_V, 1)}% to {n(CTRL_V, 1)}%, a factor of only {n(FAT_CMP_V, 2)}. Liquidity differences between issuers are large; volatility differences are not. A reader cannot infer from one measure how exposed another is, which is why the control has to be run rather than reasoned about.",
 f"O volume está muito mais exposto que a volatilidade, e o contraste é instrutivo. A mesma comparação sobre a oscilação intradiária vai de {n(NIVEL_V, 1)}% a {n(CTRL_V, 1)}%, fator de apenas {n(FAT_CMP_V, 2)}. As diferenças de liquidez entre emissores são grandes; as de volatilidade, não. O leitor não consegue inferir de uma medida quão exposta está outra, e é por isso que o controle tem de ser rodado, e não deduzido."),

("secao", "6  PITFALL 4: CLUSTERED EVENTS",
         "6  ARMADILHA 4: EVENTOS AGRUPADOS"),
("p0",
 "The fourth pitfall is not a normalisation error but an attribution one. A share of event sessions carry more than one filing from the same company. On those sessions the movement cannot be attributed to any particular document, and treating each filing as an independent observation overstates the sample size while understating the standard errors.",
 "A quarta armadilha não é erro de normalização, e sim de atribuição. Uma parcela dos pregões de evento carrega mais de um documento da mesma companhia. Nesses pregões o movimento não é atribuível a nenhum documento em particular, e tratar cada documento como observação independente superestima o tamanho da amostra ao mesmo tempo que subestima os erros padrão."),
("p",
 f"The share is easy to underestimate, because the natural way to report it understates it. Counting sessions, {n(R4['pct_sessoes_agrupadas'], 1)}% of the {mil(R4['n_papel_pregao_com_evento'])} asset-sessions with a filing are clustered — a minority. Counting documents, which is the unit an attribution claim is about, {n(R4['pct_documentos_em_sessao_agrupada'], 1)}% of the {mil(R4['n_documentos'])} filings sit in a clustered session. One session in our data carries {R4['max_documentos_numa_sessao']} filings from a single company.",
 f"A parcela é fácil de subestimar, porque a forma natural de reportá-la a subestima. Contando pregões, {n(R4['pct_sessoes_agrupadas'], 1)}% dos {mil(R4['n_papel_pregao_com_evento'])} papel-pregões com documento estão agrupados — minoria. Contando documentos, que é a unidade de que trata uma afirmação de atribuição, {n(R4['pct_documentos_em_sessao_agrupada'], 1)}% dos {mil(R4['n_documentos'])} documentos ficam num pregão agrupado. Um pregão em nossos dados carrega {R4['max_documentos_numa_sessao']} documentos de uma única companhia."),
("p",
 f"**The cost.** A factor of {n(R4['pct_documentos_em_sessao_agrupada'] / R4['pct_sessoes_agrupadas'], 1)} between the two ways of reporting the same fact. The correct response is not to discard the clustered sessions — that would bias the sample toward quiet periods, since filings cluster precisely when something is happening — but to report the analysis twice, once on the full sample and once restricted to isolated filings, and to state whether the conclusions differ.",
 f"**O custo.** Um fator de {n(R4['pct_documentos_em_sessao_agrupada'] / R4['pct_sessoes_agrupadas'], 1)} entre as duas formas de reportar o mesmo fato. A resposta correta não é descartar os pregões agrupados — isso enviesaria a amostra em favor dos períodos calmos, já que os documentos se agrupam precisamente quando algo está acontecendo —, e sim reportar a análise duas vezes, uma sobre a amostra inteira e outra restrita aos documentos isolados, declarando se as conclusões diferem."),

("secao", "7  THE FOUR, SIDE BY SIDE", "7  AS QUATRO, LADO A LADO"),
("p0",
 "Table 1 collects the four. The units differ, deliberately: two of the pitfalls change a magnitude by a factor, one empties a prediction, and one changes which number is the honest one to report. What they share is that none of the four is a rounding question.",
 "A Tabela 1 reúne as quatro. As unidades diferem, de propósito: duas das armadilhas mudam uma magnitude por um fator, uma esvazia uma previsão, e uma muda qual é o número honesto a reportar. O que elas têm em comum é que nenhuma das quatro é questão de arredondamento."),
("tab",
 [("Pitfall", "Armadilha"),
  ("What the naive decision reports", "O que a decisão ingênua reporta"),
  ("What the correct one reports", "O que a decisão correta reporta"),
  ("Source file", "Arquivo de origem")],
 [[("1  Ratio floor", "1  Piso da razão"),
   (f"+{n(ING_V, 1)}% volatility, +{n(ING_G, 1)}% volume",
    f"+{n(ING_V, 1)}% de volatilidade, +{n(ING_G, 1)}% de volume"),
   (f"+{n(CORR_V, 1)}% and +{n(CORR_G, 1)}% (x{n(FAT_V, 2)} and x{n(FAT_G, 2)} smaller)",
    f"+{n(CORR_V, 1)}% e +{n(CORR_G, 1)}% (x{n(FAT_V, 2)} e x{n(FAT_G, 2)} menores)"),
   "numeros_artigo1.json"],
  [("2  Degenerate rule", "2  Regra degenerada"),
   (f"accuracy {n(100 * R2['ingenua']['acuracia'], 2)}%, same class on {n(CONST, 1)}% of sessions",
    f"acurácia {n(100 * R2['ingenua']['acuracia'], 2)}%, mesma classe em {n(CONST, 1)}% dos pregões"),
   (f"same class on {n(CONST_TOM, 1)}% once restricted to the {n(PCT_TOM, 1)}% of defined sessions",
    f"mesma classe em {n(CONST_TOM, 1)}% depois de restrita aos {n(PCT_TOM, 1)}% de pregões definidos"),
   "armadilhas_2_e_4.json"],
  [("3  Composition", "3  Composição"),
   (f"+{n(NIVEL_G, 1)}% volume, +{n(NIVEL_V, 1)}% volatility",
    f"+{n(NIVEL_G, 1)}% de volume, +{n(NIVEL_V, 1)}% de volatilidade"),
   (f"+{n(CTRL_G, 1)}% and +{n(CTRL_V, 1)}% (x{n(FAT_CMP_G, 2)} and x{n(FAT_CMP_V, 2)} smaller)",
    f"+{n(CTRL_G, 1)}% e +{n(CTRL_V, 1)}% (x{n(FAT_CMP_G, 2)} e x{n(FAT_CMP_V, 2)} menores)"),
   "composicao_vs_efeito.json"],
  [("4  Clustering", "4  Agrupamento"),
   (f"{n(R4['pct_sessoes_agrupadas'], 1)}% of sessions affected",
    f"{n(R4['pct_sessoes_agrupadas'], 1)}% dos pregões afetados"),
   (f"{n(R4['pct_documentos_em_sessao_agrupada'], 1)}% of documents affected",
    f"{n(R4['pct_documentos_em_sessao_agrupada'], 1)}% dos documentos afetados"),
   "armadilhas_2_e_4.json"]],
 [0]),
("leg",
 f"**Table 1:** The four pitfalls with the figure each decision produces. **Scope:** pitfall 1 is measured on {mil(N_EV)} disclosure events against {mil(N_CTRL)} control sessions; pitfall 3 on {mil(N_COM)} sessions with a filing against {mil(N_SEM)} without; pitfall 2 on {mil(R2['n_papel_pregao'])} asset-sessions across {R2['n_papeis']} securities; pitfall 4 on the {mil(R4['n_documentos'])} filings with an identified ticker, over {mil(R4['n_papel_pregao_com_evento'])} asset-sessions. The scopes differ because the pitfalls do; each row names the file it comes from.",
 f"**Tabela 1:** As quatro armadilhas com o número que cada decisão produz. **Escopo:** a armadilha 1 é medida sobre {mil(N_EV)} eventos de divulgação contra {mil(N_CTRL)} pregões de controle; a armadilha 3 sobre {mil(N_COM)} pregões com documento contra {mil(N_SEM)} sem; a armadilha 2 sobre {mil(R2['n_papel_pregao'])} papel-pregões de {R2['n_papeis']} papéis; a armadilha 4 sobre os {mil(R4['n_documentos'])} documentos com ticker identificado, em {mil(R4['n_papel_pregao_com_evento'])} papel-pregões. Os escopos diferem porque as armadilhas diferem; cada linha nomeia o arquivo de onde vem."),

("secao", "8  POSITION", "8  POSIÇÃO"),
("p0",
 "We draw three conclusions, offered as positions rather than as findings.",
 "Tiramos três conclusões, oferecidas como posições, e não como achados."),
("p",
 f"**A ratio deserves a measured neutral point, not an assumed one.** Computing the baseline on a control group costs one query and moved our headline figure by {n(FAT_V, 2)} and {n(FAT_G, 2)}. Those are not the largest factors in the paper, and that is part of the point: the cost of the control is one query either way, so there is no threshold of expected damage below which skipping it becomes defensible.",
 f"**Uma razão merece um ponto neutro medido, não suposto.** Computar a linha de base sobre um grupo de controle custa uma consulta e moveu nosso número de destaque em {n(FAT_V, 2)} e {n(FAT_G, 2)}. Não são os maiores fatores do artigo, e isso é parte do ponto: o custo do controle é uma consulta de todo modo, de modo que não existe limiar de dano esperado abaixo do qual deixar de rodá-lo passe a ser defensável."),
("p",
 "**A decision rule should be reported with its output distribution.** The proportion of each predicted class is a one-line diagnostic that would have caught our second pitfall immediately, and it would catch the same error in any paper that reports it.",
 "**Uma regra de decisão deveria ser reportada com a distribuição de sua saída.** A proporção de cada classe prevista é um diagnóstico de uma linha que teria pegado nossa segunda armadilha de imediato, e pegaria o mesmo erro em qualquer trabalho que o reportasse."),
("p",
 f"**Methodological papers should quantify, and should name their own errors.** Abstract warnings do not change practice; a factor of {n(FAT_CMP_G, 2)} might. And an author who reports the wrong number alongside the right one is more credible than one who reports only the right one, because the reader can see what was at stake.",
 f"**Artigos metodológicos deveriam quantificar, e deveriam nomear os próprios erros.** Advertências abstratas não mudam a prática; um fator de {n(FAT_CMP_G, 2)} talvez mude. E um autor que reporta o número errado ao lado do certo é mais crível que um que reporta só o certo, porque o leitor consegue ver o que estava em jogo."),

("secao", "LIMITATIONS", "LIMITAÇÕES"),
("p0",
 "**One corpus.** The four magnitudes are measured on a single dataset. The direction of each bias should generalise, since each follows from a structural property — boundedness, class imbalance, sample composition, clustering — but the sizes are specific to this data.",
 "**Um corpus.** As quatro magnitudes são medidas sobre um único conjunto de dados. A direção de cada viés deve generalizar, já que cada um decorre de uma propriedade estrutural — limitação inferior, desbalanceamento de classes, composição da amostra, agrupamento —, mas os tamanhos são específicos destes dados."),
("p0",
 "**Not an exhaustive list.** We report four pitfalls because we committed four and corrected four. The paper does not claim that these are the only ones, or even the most important ones in general. Nor are the four independent: pitfalls 1 and 3 are both failures of the same habit, which is to assume a baseline instead of measuring one.",
 "**Não é lista exaustiva.** Reportamos quatro armadilhas porque cometemos quatro e corrigimos quatro. O artigo não afirma que sejam as únicas, nem sequer as mais importantes em geral. Nem as quatro são independentes: as armadilhas 1 e 3 são falhas do mesmo hábito, que é supor uma linha de base em vez de medi-la."),
("p0",
 "**Illustrative figure.** The histogram shape in Figure 1 is generated to illustrate the asymmetry; only the two marked values are measured. We flag this rather than let the figure imply more than it shows.",
 "**Figura ilustrativa.** A forma do histograma da Figura 1 é gerada para ilustrar a assimetria; apenas os dois valores marcados são medidos. Sinalizamos isso em vez de deixar a figura sugerir mais do que mostra."),
]


REFS = [
 "Stephen J. Brown and Jerold B. Warner. 1985. Using daily stock returns: the case of event studies. Journal of Financial Economics, 14(1):3–31.",
 "A. Craig MacKinlay. 1997. Event studies in economics and finance. Journal of Economic Literature, 35(1):13–39.",
 "Eugene F. Fama, Lawrence Fisher, Michael C. Jensen, and Richard Roll. 1969. The adjustment of stock prices to new information. International Economic Review, 10(1):1–21.",
 "Michael Parkinson. 1980. The extreme value method for estimating the variance of the rate of return. The Journal of Business, 53(1):61–65.",
 "Eugene F. Fama. 1998. Market efficiency, long-term returns, and behavioral finance. Journal of Financial Economics, 49(3):283–306.",
 "Bradley Efron and Robert Tibshirani. 1992. Bootstrap methods for standard errors, confidence intervals, and other measures of statistical accuracy. Statistical Science, 1(1):54–75.",
 "Tim Loughran and Bill McDonald. 2011. When is a liability not a liability? Textual analysis, dictionaries, and 10-Ks. The Journal of Finance, 66(1):35–65.",
]

if __name__ == "__main__":
    R.gerar(AQUI,
        corpo=corpo, abstract=abstract, refs=REFS, figdir=AQUI / "figuras",
        titulo=("Four Measurement Pitfalls in Text-Based Event Studies, and "
                "What Each One Costs",
                "Quatro armadilhas de medição em estudos de evento com dados "
                "textuais, e quanto cada uma custa"),
        palavras=(["event study", "measurement error",
                   "baseline construction", "research methodology",
                   "textual data", "reproducibility"],
                  ["estudo de evento", "erro de medição",
                   "construção de linha de base", "metodologia de pesquisa",
                   "dados textuais", "reprodutibilidade"]),
        aviso=("WORKING DRAFT — move to the DATA SCITEPRESS template "
               "(position paper, 8 pages) and remove this notice before "
               "submitting.",
               "VERSÃO EM PORTUGUÊS, PARA LEITURA — a de submissão é "
               "ARTIGO_EN.docx, porque o DATA exige inglês."))
