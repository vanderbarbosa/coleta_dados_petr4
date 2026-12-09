# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O ICEIS 2027 — tema 1, a hora oficial de entrega
#   BILÍNGUE: gera ARTIGO_EN.docx (submissão) e ARTIGO_PT.docx (leitura).
#
#   ICEIS 2027, Roma, 20–22/04/2027. Qualis A3. 2ª fase: submissão em
#   21/12/2026, notificação em 15/02/2027 — antes da defesa de março.
#
#   O orientador pediu, em 25/11/2026, que a contribuição de método fique e
#   a promessa de produto saia. O texto segue isso.
#
#   A versão PT não se submete: o veículo exige inglês.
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
G = A1["horario"]["grupos"]
ANTES = next(v for k, v in G.items() if "abertura" in k)
PREGAO = next(v for k, v in G.items() if "aberto" in k)
DEPOIS = next(v for k, v in G.items() if "fechamento" in k)
DEC = A1["horario"]["teste_decisivo"]
VOL, QTD, QD = A1["vol"], A1["qtd"], A1["quando"]
VFR = A1["fr_vs_cm"]["volatilidade (sacolejo)"]
VCM = A1["fr_vs_cm"]["volume negociado"]
VER, DIST = A1["veredicto"], A1["distribuicao"]
COB = 100 * A1["n_com_hora"] / A1["n_docs_cvm"]
SEM_EF = 100 * (VER["dentro do normal"]
                + VER["dia mais parado que o normal"]) / A1["n_eventos"]


def m(x):
    return f"{x:,}".replace(",", "." if X.IDIOMA == "pt" else ",")


def n(x, c=3):
    s = f"{x:.{c}f}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def e(x):
    s = f"{x:.1e}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def abstract():
    return (
f"""Event studies of mandatory corporate disclosure rest on an assumption that is rarely examined: that the trading session which reacts to a filing can be identified from the filing date alone. It cannot, because a filing released while the market is open and one released after the close share a date but not a reacting session. Brazilian regulatory open data publishes the date and omits the time, so the ambiguity is structural. We describe a procedure that recovers the official timestamp from the regulator's own delivery receipt, obtaining it for {m(A1['n_com_hora'])} of {m(A1['n_docs_cvm'])} filings. We then register a prediction before testing it: if the recovered times are genuine, filings released before the opening bell must move the same session and filings released after the close must move the next one. The prediction holds, with a difference of {n(DEC['dif'])} between the two groups (t = {n(DEC['t'], 2)}, p = {e(DEC['p'])}). Applying the corrected attribution to {m(A1['n_eventos'])} events across {A1['n_papeis']} securities, we find that disclosure raises volatility by {n(VOL['exc'], 1)}% and traded volume by {n(QTD['exc'], 1)}% over a control of {m(A1['n_controle'])} non-event sessions, with no measurable effect on direction. The procedure is an information-systems contribution: it reconstructs, from a public system's own records, a field that the published dataset does not expose.""",

f"""Estudos de evento sobre divulgação obrigatória repousam sobre uma suposição que raramente se examina: a de que o pregão que reage a um comunicado pode ser identificado apenas pela data de entrega. Não pode, porque um comunicado divulgado com o mercado aberto e outro divulgado após o fechamento compartilham a data, mas não o pregão de reação. Os dados abertos do regulador brasileiro publicam a data e omitem a hora, de modo que a ambiguidade é estrutural. Descrevemos um procedimento que recupera a hora oficial do próprio comprovante de entrega do regulador, obtendo-a para {m(A1['n_com_hora'])} de {m(A1['n_docs_cvm'])} documentos. Em seguida registramos uma previsão antes de testá-la: se as horas recuperadas forem verdadeiras, os comunicados divulgados antes da abertura devem mover o próprio pregão, e os divulgados após o fechamento devem mover o seguinte. A previsão se confirma, com diferença de {n(DEC['dif'])} entre os dois grupos (t = {n(DEC['t'], 2)}, p = {e(DEC['p'])}). Aplicando a atribuição corrigida a {m(A1['n_eventos'])} eventos de {A1['n_papeis']} papéis, encontramos que a divulgação eleva a volatilidade em {n(VOL['exc'], 1)}% e o volume negociado em {n(QTD['exc'], 1)}% sobre um controle de {m(A1['n_controle'])} pregões sem evento, sem efeito mensurável sobre a direção. O procedimento é uma contribuição de sistemas de informação: reconstrói, a partir dos registros do próprio sistema público, um campo que o conjunto distribuído não expõe.""")


def corpo():
    return [
("secao", "1  INTRODUCTION", "1  INTRODUÇÃO"),
("p0",
 "Publicly listed companies are obliged to disclose any fact capable of influencing the price of their securities. In Brazil this duty is set out in CVM Resolution 44/2021, and compliance generates a continuous stream of filings that the regulator republishes as open data. For researchers the series is attractive: it is official, it is complete, and it is free.",
 "Companhias de capital aberto são obrigadas a divulgar todo fato capaz de influir na cotação de seus valores mobiliários. No Brasil esse dever está na Resolução CVM nº 44/2021, e o cumprimento gera um fluxo contínuo de documentos que o regulador republica como dados abertos. Para o pesquisador, a série é atraente: é oficial, é completa e é gratuita."),
("p",
 "It also carries a defect that is easy to miss and expensive to ignore. The published record gives the date of each filing but not the time. A study that wants to measure how the market reacted must therefore decide which trading session to look at, and with only a date the decision cannot be made correctly. A filing released at eleven in the morning and one released at eight in the evening carry the same date, yet the first could be traded on immediately and the second could not be traded on until the following session.",
 "Ela carrega também um defeito fácil de não notar e caro de ignorar. O registro publicado traz a data de cada entrega, mas não a hora. Um estudo que queira medir como o mercado reagiu precisa então decidir qual pregão observar, e só com a data a decisão não pode ser tomada corretamente. Um comunicado divulgado às onze da manhã e outro divulgado às oito da noite carregam a mesma data, mas sobre o primeiro já se podia negociar de imediato, e sobre o segundo só no pregão seguinte."),
("p",
 "The consequence is not a rounding error. Assigning a post-close filing to the session that had already ended measures a reaction that was impossible, and it does so for whatever share of the sample falls in that category — a share that, as we show, is the majority. The direction of the resulting bias is not obvious either, which makes it harder to argue that it averages out.",
 "A consequência não é erro de arredondamento. Atribuir um comunicado pós-fechamento ao pregão que já havia encerrado é medir uma reação que era impossível — e fazê-lo para a fração da amostra que cai nessa categoria, fração que, como mostramos, é a maioria. A direção do viés resultante tampouco é óbvia, o que torna difícil sustentar que ele se anule na média."),
("p",
 "This paper addresses the problem at its source. Rather than estimating the missing time or assuming it away, we recover it from the regulator's own system. Every filing generates a delivery receipt that records date and time to the second, and the receipt remains retrievable through the public consultation interface even though the field is absent from the distributed dataset. The contribution is therefore one of research infrastructure: a procedure that reconstructs, from a public information system's internal records, a field its published output does not expose.",
 "Este artigo ataca o problema na origem. Em vez de estimar a hora que falta ou de supô-la irrelevante, nós a recuperamos do próprio sistema do regulador. Cada entrega gera um comprovante que registra data e hora ao segundo, e esse comprovante permanece acessível pela consulta pública, ainda que o campo esteja ausente do conjunto distribuído. A contribuição é, portanto, de infraestrutura de pesquisa: um procedimento que reconstrói, a partir dos registros internos de um sistema de informação público, um campo que sua saída publicada não expõe."),
("p0", "The paper makes three contributions.", "O artigo traz três contribuições."),
("marc",
 f"**A recovery procedure**, applied at scale: official timestamps obtained for {m(A1['n_com_hora'])} of {m(A1['n_docs_cvm'])} filings, a coverage of {n(COB, 2)}%.",
 f"**Um procedimento de recuperação**, aplicado em escala: horas oficiais obtidas para {m(A1['n_com_hora'])} de {m(A1['n_docs_cvm'])} documentos, cobertura de {n(COB, 2)}%."),
("marc",
 "**A validation design** that does not assume the result. We state, before testing, what the recovered times imply for the reacting session, and we report the test of that statement.",
 "**Um desenho de validação** que não pressupõe o resultado. Enunciamos, antes do teste, o que as horas recuperadas implicam para o pregão de reação, e reportamos o teste desse enunciado."),
("marc",
 f"**A corrected measurement** over {m(A1['n_eventos'])} events and {A1['n_papeis']} securities, against a control of {m(A1['n_controle'])} non-event sessions.",
 f"**Uma medição corrigida** sobre {m(A1['n_eventos'])} eventos e {A1['n_papeis']} papéis, contra um controle de {m(A1['n_controle'])} pregões sem evento."),

("secao", "2  RELATED WORK", "2  TRABALHOS RELACIONADOS"),
("p0",
 "The event-study method was given its modern form by Fama et al. (1969) and codified by Brown and Warner (1985) and MacKinlay (1997). Its logic is simple and its weak point is well known: everything depends on correctly identifying the event window. The methodological literature discusses at length how to estimate normal returns and how to test abnormal ones, and comparatively little how to establish, in a particular dataset, which session the event belongs to. That step is usually treated as given.",
 "O método de estudo de evento ganhou sua forma moderna com Fama et al. (1969) e foi codificado por Brown e Warner (1985) e MacKinlay (1997). Sua lógica é simples e seu ponto fraco é conhecido: tudo depende de identificar corretamente a janela do evento. A literatura metodológica discute longamente como estimar o retorno normal e como testar o anormal, e comparativamente pouco como estabelecer, num conjunto de dados concreto, a que pregão o evento pertence. Esse passo costuma ser tratado como dado."),
("p",
 "It is given when the data record the time, and the finance literature has long recognised what is at stake when they do not. Studies that work with intraday data take the release timestamp as a primary field rather than an attribute, precisely because the distinction between a pre-open and a post-close release determines which prices can embed the information. Where the timestamp is unavailable, the common responses are to assume same-day reaction, to assume next-day reaction, or to widen the window until the question no longer bites. Each response buys tractability with an assumption that the data cannot support.",
 "É dado quando os dados registram a hora, e a literatura de finanças há muito reconhece o que está em jogo quando não registram. Trabalhos com dados intradiários tratam a hora de divulgação como campo primário, e não como atributo, justamente porque a distinção entre divulgação antes da abertura e após o fechamento determina quais preços podem incorporar a informação. Onde a hora não existe, as respostas usuais são supor reação no mesmo dia, supor reação no dia seguinte, ou alargar a janela até que a pergunta deixe de incomodar. Cada uma compra tratabilidade com uma suposição que os dados não sustentam."),
("p",
 "Our volatility measure follows Parkinson (1980), whose range-based estimator uses the high and the low of the session and is therefore more efficient than a close-to-close measure for a single-session window. The choice is consequential here: the effect we are measuring is concentrated in one or two sessions, and a noisier estimator would blur exactly the contrast the validation depends on.",
 "Nossa medida de volatilidade segue Parkinson (1980), cujo estimador baseado na amplitude usa a máxima e a mínima do pregão e é, por isso, mais eficiente que uma medida de fechamento a fechamento para uma janela de um único pregão. A escolha tem consequência aqui: o efeito que medimos se concentra em um ou dois pregões, e um estimador mais ruidoso borraria exatamente o contraste de que a validação depende."),
("p",
 "On the theoretical side, the expectation that disclosure raises trading activity without a predictable price direction follows from the no-trade reasoning of Milgrom and Stokey (1982) and from the semi-strong form of market efficiency as stated by Fama (1970): if the information is public and symmetric, its arrival should reallocate positions and revise beliefs without leaving an exploitable drift. Our results are consistent with that reading, but the contribution of this paper is not the test — it is making the test possible by fixing the attribution it rests on.",
 "Do lado teórico, a expectativa de que a divulgação eleve a atividade de negociação sem produzir direção previsível decorre do argumento de ausência de troca de Milgrom e Stokey (1982) e da forma semiforte da eficiência de mercado tal como enunciada por Fama (1970): se a informação é pública e simétrica, sua chegada deve realocar posições e revisar crenças sem deixar tendência explorável. Nossos resultados são consistentes com essa leitura, mas a contribuição deste artigo não é o teste — é tornar o teste possível, corrigindo a atribuição sobre a qual ele repousa."),
("p",
 "Within information systems, the closest relatives of this work are studies of data quality in public repositories and of the gap between what an institutional system holds and what it publishes. We are not aware of work that treats a regulator's delivery receipt as a recoverable research field, which is the specific gap this paper addresses.",
 "Dentro de sistemas de informação, os parentes mais próximos deste trabalho são os estudos de qualidade de dados em repositórios públicos e da distância entre o que um sistema institucional guarda e o que publica. Não temos notícia de trabalho que trate o comprovante de entrega de um regulador como campo de pesquisa recuperável, que é a lacuna específica que este artigo ataca."),

("secao", "3  THE AMBIGUITY, AND WHY IT MATTERS", "3  A AMBIGUIDADE, E POR QUE ELA IMPORTA"),
("p0",
 "The problem can be stated precisely. Let a filing carry date D. If it was released before the opening bell, the market can price it during session D. If it was released while the session was running, the same holds, though the reaction is split. If it was released after the close, the earliest possible reaction is session D+1. With only D observed, the three cases are indistinguishable, and any fixed rule misclassifies two of them.",
 "O problema pode ser enunciado com precisão. Seja um documento com data D. Se foi divulgado antes da abertura, o mercado pode precificá-lo no pregão D. Se foi divulgado com o pregão em andamento, o mesmo vale, embora a reação se divida. Se foi divulgado após o fechamento, a primeira reação possível é o pregão D+1. Observando apenas D, os três casos são indistinguíveis, e qualquer regra fixa classifica dois deles erradamente."),
("p",
 f"How much of the sample is affected is an empirical question that the recovered timestamps let us answer. Figure 1 shows the distribution. Only {n(QD['pregao'], 1)}% of filings are released while the market is open. The remainder divides into {n(QD['antes'], 1)}% before the opening bell and {n(QD['depois'], 1)}% after the close.",
 f"Quanto da amostra é afetado é pergunta empírica que as horas recuperadas permitem responder. A Figura 1 mostra a distribuição. Apenas {n(QD['pregao'], 1)}% dos documentos são entregues com o mercado aberto. O restante se divide em {n(QD['antes'], 1)}% antes da abertura e {n(QD['depois'], 1)}% após o fechamento."),
("fig", "fig1_when.png", 11.0),
("leg",
 f"**Figure 1:** When filings are released, over {m(A1['horario']['n_total'])} filings with a recovered timestamp. Nearly nine in ten fall outside trading hours, which is what the regulation encourages — and which is precisely the case a date-only record cannot resolve.",
 f"**Figura 1:** Quando os documentos são entregues, sobre {m(A1['horario']['n_total'])} com hora recuperada. Quase nove em cada dez caem fora do horário de negociação, que é o que a norma recomenda — e que é exatamente o caso que um registro só com data não resolve."),
("p",
 f"Two readings follow. The first is reassuring for the regulator: companies overwhelmingly disclose outside trading hours, as good practice recommends. The second is uncomfortable for the researcher: the dominant category is the post-close filing, at {n(QD['depois'], 1)}% of the sample, and that is exactly the category a date-only attribution gets wrong.",
 f"Duas leituras decorrem. A primeira é tranquilizadora para o regulador: as companhias divulgam esmagadoramente fora do horário de negociação, como a boa prática recomenda. A segunda é incômoda para o pesquisador: a categoria dominante é a da divulgação após o fechamento, com {n(QD['depois'], 1)}% da amostra, e é exatamente a categoria que uma atribuição só por data erra."),

("secao", "4  RECOVERING THE TIMESTAMP", "4  A RECUPERAÇÃO DA HORA"),
("sub", "4.1  Source", "4.1  A fonte"),
("p0",
 "The regulator distributes the filing series as annual archives containing, for each document, the company, the category, the subject, the date and a link. The time of delivery is not among the fields. However, the same system issues a delivery receipt for every document — an acknowledgement, in PDF, that states the date and the time of delivery to the second — and that receipt is reachable through the public consultation interface by the document's sequential identifier.",
 "O regulador distribui a série como arquivos anuais contendo, para cada documento, a companhia, a categoria, o assunto, a data e um link. A hora da entrega não está entre os campos. O mesmo sistema, porém, emite um comprovante de entrega para cada documento — um recibo, em PDF, que declara a data e a hora da entrega ao segundo — e esse comprovante é alcançável pela interface de consulta pública a partir do identificador sequencial do documento."),
("sub", "4.2  Procedure", "4.2  O procedimento"),
("p0",
 "For each filing we request the receipt, decode it, extract the text layer and parse the delivery line. The collector is deliberately unhurried and resumable: it writes in batches, keeps a record of what has already been obtained, and can be interrupted and restarted without loss or repetition. These are not performance refinements but conditions of acceptable use of a public service.",
 "Para cada documento, solicitamos o comprovante, decodificamo-lo, extraímos a camada de texto e lemos a linha de entrega. O coletor é deliberadamente sem pressa e retomável: grava em lotes, mantém registro do que já foi obtido e pode ser interrompido e reiniciado sem perda nem repetição. Isso não é refinamento de desempenho, e sim condição de uso aceitável de um serviço público."),
("sub", "4.3  Coverage and verification", "4.3  Cobertura e verificação"),
("p0",
 f"The procedure obtained a timestamp for {m(A1['n_com_hora'])} of {m(A1['n_docs_cvm'])} filings, a coverage of {n(COB, 2)}%. The two failures were documents whose receipt could not be retrieved.",
 f"O procedimento obteve a hora para {m(A1['n_com_hora'])} de {m(A1['n_docs_cvm'])} documentos, cobertura de {n(COB, 2)}%. As duas falhas foram documentos cujo comprovante não pôde ser recuperado."),
("p",
 "A first verification is internal and cheap: the date on the receipt must match the date in the distributed dataset. It does, in every recovered case. That agreement rules out gross retrieval error — fetching the wrong document, say — but it cannot establish that the time itself is meaningful, because the time has no counterpart in the published data to be checked against. The next section addresses that.",
 "Uma primeira verificação é interna e barata: a data do comprovante deve coincidir com a data do conjunto distribuído. Coincide, em todos os casos recuperados. Essa concordância afasta o erro grosso de recuperação — buscar o documento errado, por exemplo —, mas não estabelece que a hora em si seja significativa, porque a hora não tem contraparte nos dados publicados contra a qual ser conferida. É disso que trata a seção seguinte."),
("p",
 "**We record what we deliberately did not do.** The creation date stored in the PDF metadata is available without any retrieval and would have been far cheaper. We rejected it: it records when the file was produced, not when the document was delivered, and the two differ. Using it would have substituted a plausible number for a real one — and, as it happens, it would have indicated an intraday share several times larger than the official records show.",
 "**Registramos o que deliberadamente não fizemos.** A data de criação guardada nos metadados do PDF está disponível sem recuperação alguma e teria sido muito mais barata. Nós a rejeitamos: ela registra quando o arquivo foi produzido, não quando o documento foi entregue, e as duas coisas diferem. Usá-la seria substituir um número real por um número plausível — e, de fato, ela indicaria uma fração de divulgação intradiária várias vezes maior do que a que os registros oficiais mostram."),

("secao", "5  VALIDATION: A REGISTERED PREDICTION", "5  VALIDAÇÃO: UMA PREVISÃO REGISTRADA"),
("p0",
 "A recovered field is only useful if it is true, and the usual defences — plausibility, internal consistency — are weak. We therefore test the timestamps against market behaviour, using a prediction stated before the test was run.",
 "Um campo recuperado só serve se for verdadeiro, e as defesas usuais — plausibilidade, consistência interna — são fracas. Testamos portanto as horas contra o comportamento do mercado, usando uma previsão enunciada antes de o teste ser executado."),
("p",
 "**The prediction.** If the recovered times are genuine, then filings released before the opening bell should produce their effect in session D0, and filings released after the close should produce it in session D+1. If the times were noise, no such separation would appear: both groups would behave alike.",
 "**A previsão.** Se as horas recuperadas forem verdadeiras, os documentos divulgados antes da abertura devem produzir seu efeito no pregão D0, e os divulgados após o fechamento devem produzi-lo no pregão D+1. Se as horas fossem ruído, nenhuma separação desse tipo apareceria: os dois grupos se comportariam igual."),
("p",
 "The quantity compared is the ratio between the volatility of a given session and the average volatility of the same security over the five preceding sessions, skipping the two immediately before. Using the security's own recent past as the benchmark is a demanding choice: volatility is persistent, so an agitated week is followed by another, and beating that baseline is harder than beating a distant average.",
 "A grandeza comparada é a razão entre a volatilidade de um pregão e a volatilidade média do mesmo papel nos cinco pregões anteriores, pulando os dois imediatamente precedentes. Usar o passado recente do próprio papel como referência é escolha exigente: a volatilidade é persistente, de modo que uma semana agitada é seguida de outra, e bater essa linha de base é mais difícil que bater uma média distante."),
("fig", "fig2_decisive_test.png", 12.5),
("leg",
 "**Figure 2:** Volatility of the same session (D0) and of the next one (D+1), by release window. The ordering reverses exactly where the prediction says it should.",
 "**Figura 2:** Volatilidade do próprio pregão (D0) e do seguinte (D+1), por janela de divulgação. A ordem se inverte exatamente onde a previsão dizia que deveria."),
("p",
 f"Figure 2 shows the result. Filings released before the opening bell move D0 more than D+1 ({n(ANTES['D0'])} against {n(ANTES['D1'])}, p = {e(ANTES['p_D0_vs_D1'])}). Filings released during the session do the same ({n(PREGAO['D0'])} against {n(PREGAO['D1'])}, p = {e(PREGAO['p_D0_vs_D1'])}). Filings released after the close **reverse the ordering**: D+1 exceeds D0 ({n(DEPOIS['D1'])} against {n(DEPOIS['D0'])}, p = {e(DEPOIS['p_D0_vs_D1'])}).",
 f"A Figura 2 mostra o resultado. Documentos divulgados antes da abertura movem D0 mais que D+1 ({n(ANTES['D0'])} contra {n(ANTES['D1'])}, p = {e(ANTES['p_D0_vs_D1'])}). Os divulgados com o pregão aberto fazem o mesmo ({n(PREGAO['D0'])} contra {n(PREGAO['D1'])}, p = {e(PREGAO['p_D0_vs_D1'])}). Os divulgados após o fechamento **invertem a ordem**: D+1 supera D0 ({n(DEPOIS['D1'])} contra {n(DEPOIS['D0'])}, p = {e(DEPOIS['p_D0_vs_D1'])})."),
("p",
 f"The decisive quantity is the difference between the two extreme groups in the gap D0 minus D+1: {n(DEC['antes_D0_menos_D1'], 4)} before the opening bell against {n(DEC['depois_D0_menos_D1'], 4)} after the close, a difference of {n(DEC['dif'], 4)} (t = {n(DEC['t'])}, p = {e(DEC['p'])}).",
 f"A grandeza decisiva é a diferença, entre os dois grupos extremos, do vão D0 menos D+1: {n(DEC['antes_D0_menos_D1'], 4)} antes da abertura contra {n(DEC['depois_D0_menos_D1'], 4)} após o fechamento, uma diferença de {n(DEC['dif'], 4)} (t = {n(DEC['t'])}, p = {e(DEC['p'])})."),
("p",
 "**A fabricated or arbitrary timestamp could not produce this pattern.** The separation is not a property of the filings — the same documents, the same companies, the same categories — but of the hour at which they were released, which is the field under test.",
 "**Uma hora inventada ou arbitrária não produziria esse padrão.** A separação não é propriedade dos documentos — são os mesmos documentos, as mesmas companhias, as mesmas categorias —, e sim da hora em que foram divulgados, que é justamente o campo sob teste."),

("secao", "6  WHAT THE CORRECTED ATTRIBUTION SHOWS", "6  O QUE A ATRIBUIÇÃO CORRIGIDA MOSTRA"),
("sub", "6.1  A control floor that is not one", "6.1  Um piso de controle que não é um"),
("p0",
 f"The measure is a ratio, and it is tempting to read 1.00 as the neutral point. It is not. Measured over {m(A1['n_controle'])} sessions with no filing at all, the same ratio already averages {n(VOL['sem'])} for volatility and {n(QTD['sem'])} for volume. The reason is distributional: a session can be several times more agitated than the recent average but never less than zero, so the right tail pulls the mean up and the left tail cannot pull it back. **All excesses we report are measured against this floor, not against unity.**",
 f"A medida é uma razão, e é tentador ler 1,00 como ponto neutro. Não é. Medida sobre {m(A1['n_controle'])} pregões sem documento algum, a mesma razão já tem média {n(VOL['sem'])} para a volatilidade e {n(QTD['sem'])} para o volume. A razão é distribucional: um pregão pode ser várias vezes mais agitado que a média recente, mas nunca menos que zero, de modo que a cauda direita puxa a média para cima e a esquerda não a traz de volta. **Todos os excessos que reportamos são medidos contra esse piso, e não contra a unidade.**"),
("sub", "6.2  Magnitude moves, direction does not", "6.2  A magnitude se move, a direção não"),
("p0",
 f"Against that floor, the session following a filing shows volatility {n(VOL['exc'], 1)}% above control (p = {e(VOL['p'])}) and traded volume {n(QTD['exc'], 1)}% above (p = {e(QTD['p'])}). Direction shows nothing measurable.",
 f"Contra esse piso, o pregão seguinte a uma divulgação mostra volatilidade {n(VOL['exc'], 1)}% acima do controle (p = {e(VOL['p'])}) e volume negociado {n(QTD['exc'], 1)}% acima (p = {e(QTD['p'])}). A direção não mostra nada mensurável."),
("tab",
 [("Measure", "Medida"), ("No filing", "Sem documento"),
  ("After filing", "Após o documento"), ("Excess", "Excesso"), "p"],
 [[("Volatility", "Volatilidade"), n(VOL['sem']), n(VOL['com']),
   f"+{n(VOL['exc'], 1)}%", e(VOL['p'])],
  [("Traded volume", "Volume negociado"), n(QTD['sem']), n(QTD['com']),
   f"+{n(QTD['exc'], 1)}%", e(QTD['p'])],
  [("Direction", "Direção"), "—", "—", ("none", "nada"), n(A1['dir']['p'])]],
 [0, 1]),
("leg",
 f"**Table 1:** Effect of disclosure against a control of {m(A1['n_controle'])} non-event sessions. Ratios are to the security's own preceding week.",
 f"**Tabela 1:** Efeito da divulgação contra um controle de {m(A1['n_controle'])} pregões sem evento. As razões são sobre a semana anterior do próprio papel."),
("p",
 "The null on direction is not a failure of the design; it is what the design should produce. The category label records that a fact is material, not whether it is good or bad. With favourable and unfavourable facts both present, their price effects cancel in the aggregate, and a measurable average would be the surprising result.",
 "O nulo na direção não é falha do desenho; é o que o desenho deve produzir. O rótulo da categoria registra que um fato é relevante, não se ele é bom ou ruim. Havendo fatos favoráveis e desfavoráveis, seus efeitos de preço se cancelam no agregado, e uma média mensurável é que seria o resultado surpreendente."),
("sub", "6.3  The regulator's own distinction carries information",
       "6.3  A distinção do próprio regulador carrega informação"),
("p0",
 f"Filings are self-classified by the company into two categories, of which one is nominally the more consequential. Separating them, the stronger category shows an excess of {n(VFR['exc_fr_pct'], 1)}% in volatility against {n(VFR['exc_cm_pct'], 1)}% for the weaker — a ratio of {n(VFR['razao'], 2)} — and {n(VCM['exc_fr_pct'], 1)}% against {n(VCM['exc_cm_pct'], 1)}% in volume, a ratio of {n(VCM['razao'], 1)} (p = {e(VFR['p'])} and {e(VCM['p'])}).",
 f"Os documentos são autoclassificados pela companhia em duas categorias, das quais uma é nominalmente a mais consequente. Separando-as, a categoria mais forte mostra excesso de {n(VFR['exc_fr_pct'], 1)}% em volatilidade contra {n(VFR['exc_cm_pct'], 1)}% da mais fraca — razão de {n(VFR['razao'], 2)} — e {n(VCM['exc_fr_pct'], 1)}% contra {n(VCM['exc_cm_pct'], 1)}% em volume, razão de {n(VCM['razao'], 1)} (p = {e(VFR['p'])} e {e(VCM['p'])})."),
("fig", "fig3_effect.png", 11.0),
("leg",
 "**Figure 3:** Excess over the control floor by filing category. The category the regulation treats as more consequential moves the market roughly three times more.",
 "**Figura 3:** Excesso sobre o piso de controle por categoria de documento. A categoria que a norma trata como mais consequente move o mercado cerca de três vezes mais."),
("p",
 "This is worth stating carefully, because it is a validation of the regulatory criterion and not of our method. The classification is made by the issuing company, not by the regulator and not by us. That a self-declared label separates the two populations this sharply suggests the underlying distinction is real — and that the true separation may be larger still, since self-classification introduces noise rather than removing it.",
 "Vale enunciar isso com cuidado, porque é uma validação do critério regulatório, e não do nosso método. A classificação é feita pela companhia emissora, não pelo regulador e não por nós. Que um rótulo autodeclarado separe as duas populações de forma tão nítida sugere que a distinção subjacente é real — e que a separação verdadeira pode ser ainda maior, já que a autoclassificação introduz ruído em vez de removê-lo."),
("sub", "6.4  The average is not the typical case", "6.4  A média não é o caso típico"),
("p0",
 f"The aggregate excess conceals its own structure. Of the {m(A1['n_eventos'])} events, {SEM_EF:.0f}% produced a session that was within the ordinary range or quieter than it. The median event has a ratio of {n(DIST['mediana'])}, while the 99th percentile reaches {n(DIST['p99'])}.",
 f"O excesso agregado esconde sua própria estrutura. Dos {m(A1['n_eventos'])} eventos, {SEM_EF:.0f}% produziram um pregão dentro da faixa comum ou mais parado que ela. O evento mediano tem razão de {n(DIST['mediana'])}, enquanto o percentil 99 chega a {n(DIST['p99'])}."),
("p",
 "The reading is that the effect is concentrated, not diffuse. Disclosure does not move prices a little on every occasion; it moves them a great deal on a minority of occasions and not at all on the rest. For an event study this is a methodological warning: means computed over such a distribution describe no individual event well.",
 "A leitura é que o efeito é concentrado, não difuso. A divulgação não move os preços um pouco em toda ocasião; move-os muito numa minoria de ocasiões e nada nas demais. Para um estudo de evento, isso é advertência metodológica: médias computadas sobre uma distribuição dessas não descrevem bem nenhum evento individual."),

("secao", "7  DISCUSSION", "7  DISCUSSÃO"),
("p0",
 "We frame the contribution as one of information-systems research practice rather than of finance. Three points generalise beyond this dataset.",
 "Enquadramos a contribuição como de prática de pesquisa em sistemas de informação, e não de finanças. Três pontos generalizam além deste conjunto de dados."),
("p",
 "**Published open data is a view, not the system.** The field we needed exists in the regulator's records and is absent from its distribution. Researchers tend to treat an official dataset as the whole of what the institution holds; it is more accurate to treat it as one projection, and to ask what else the system can be made to answer.",
 "**Dado aberto publicado é uma visão, não o sistema.** O campo de que precisávamos existe nos registros do regulador e está ausente de sua distribuição. O pesquisador tende a tratar um conjunto oficial como a totalidade do que a instituição guarda; é mais exato tratá-lo como uma projeção, e perguntar o que mais o sistema pode ser levado a responder."),
("p",
 "**Recovered fields require adversarial validation.** Internal consistency is a weak check, because a systematic error is internally consistent by construction. A prediction stated in advance, that a wrong field would fail, is a stronger one — and it costs little to design.",
 "**Campos recuperados exigem validação adversarial.** Consistência interna é conferência fraca, porque um erro sistemático é internamente consistente por construção. Uma previsão enunciada de antemão, que um campo errado faria falhar, é conferência mais forte — e custa pouco desenhar."),
("p",
 "**The cheap proxy was available and would have misled.** We report this not as self-congratulation but because the proxy is the obvious shortcut and someone will take it. Its error was not small and not in a harmless direction.",
 "**O atalho barato estava disponível e teria enganado.** Registramos isso não por autoelogio, mas porque o atalho é óbvio e alguém o tomará. Seu erro não era pequeno nem numa direção inofensiva."),

("secao", "8  CONCLUSION", "8  CONCLUSÃO"),
("p0",
 f"Date-only regulatory records cannot identify the trading session that reacts to a filing, and the case they fail on — release after the close — is the majority case, at {n(QD['depois'], 1)}% of the sample. We described a procedure that recovers the official timestamp from the regulator's own delivery receipts, applied it to {m(A1['n_docs_cvm'])} filings with {n(COB, 2)}% coverage, and validated it against a prediction registered before testing (p = {e(DEC['p'])}).",
 f"Registros regulatórios só com data não identificam o pregão que reage ao documento, e o caso em que falham — divulgação após o fechamento — é o caso majoritário, com {n(QD['depois'], 1)}% da amostra. Descrevemos um procedimento que recupera a hora oficial dos próprios comprovantes de entrega do regulador, aplicamo-lo a {m(A1['n_docs_cvm'])} documentos com {n(COB, 2)}% de cobertura, e validamo-lo contra uma previsão registrada antes do teste (p = {e(DEC['p'])})."),
("p",
 f"With attribution corrected, disclosure raises volatility by {n(VOL['exc'], 1)}% and volume by {n(QTD['exc'], 1)}% over a large control, moves the regulator's stronger category roughly three times more than the weaker one, and leaves direction unmeasurable. The effect is concentrated in a minority of events rather than spread across them.",
 f"Com a atribuição corrigida, a divulgação eleva a volatilidade em {n(VOL['exc'], 1)}% e o volume em {n(QTD['exc'], 1)}% sobre um controle amplo, move a categoria mais forte do regulador cerca de três vezes mais que a mais fraca, e deixa a direção sem medida. O efeito é concentrado numa minoria de eventos, e não espalhado por eles."),

("secao", "LIMITATIONS", "LIMITAÇÕES"),
("p0",
 "**Association, not causation.** The design has a wide control group and an unambiguous temporal ordering, but no one assigns at random which companies file and when.",
 "**Associação, não causalidade.** O desenho tem grupo de controle amplo e ordenação temporal inequívoca, mas ninguém sorteia que companhias divulgam e quando."),
("p0",
 "**Clustered filings.** On a substantial share of event sessions the same company filed more than once, so the movement cannot be attributed to a specific document. Tests restricted to isolated filings did not change the conclusions.",
 "**Documentos agrupados.** Em parcela substancial dos pregões de evento a mesma companhia divulgou mais de uma vez, de modo que o movimento não é atribuível a um documento específico. Testes restritos aos documentos isolados não mudaram as conclusões."),
("p0",
 "**Content is not read.** We measure the effect of disclosure occurring, not of what the disclosure says. This was deliberate: it removes the uncertainty a text classifier would introduce, at the cost of a coarser question.",
 "**O conteúdo não é lido.** Medimos o efeito de haver divulgação, não o do que a divulgação diz. Foi deliberado: remove a incerteza que um classificador de texto introduziria, ao custo de uma pergunta mais grosseira."),
("p0",
 "**One market, one regulator.** Whether the same ambiguity and the same recovery route exist in other jurisdictions is an open question; the general lesson about published views of public systems is not specific to this one.",
 "**Um mercado, um regulador.** Se a mesma ambiguidade e a mesma via de recuperação existem em outras jurisdições é pergunta aberta; a lição geral sobre visões publicadas de sistemas públicos não é específica desta."),
]


REFS = [
 "Eugene F. Fama, Lawrence Fisher, Michael C. Jensen, and Richard Roll. 1969. The adjustment of stock prices to new information. International Economic Review, 10(1):1–21.",
 "Stephen J. Brown and Jerold B. Warner. 1985. Using daily stock returns: the case of event studies. Journal of Financial Economics, 14(1):3–31.",
 "A. Craig MacKinlay. 1997. Event studies in economics and finance. Journal of Economic Literature, 35(1):13–39.",
 "Michael Parkinson. 1980. The extreme value method for estimating the variance of the rate of return. The Journal of Business, 53(1):61–65.",
 "Eugene F. Fama. 1970. Efficient capital markets: a review of theory and empirical work. The Journal of Finance, 25(2):383–417.",
 "Paul Milgrom and Nancy Stokey. 1982. Information, trade and common knowledge. Journal of Economic Theory, 26(1):17–27.",
 "Tim Loughran and Bill McDonald. 2011. When is a liability not a liability? Textual analysis, dictionaries, and 10-Ks. The Journal of Finance, 66(1):35–65.",
 "Colm Kearney and Sha Liu. 2014. Textual sentiment in finance: a survey of methods and models. International Review of Financial Analysis, 33:171–185.",
]

if __name__ == "__main__":
    R.gerar(AQUI,
        corpo=corpo, abstract=abstract, refs=REFS, figdir=AQUI / "figuras",
        titulo=("Recovering Official Filing Timestamps to Resolve Event-Day "
                "Ambiguity in Mandatory Disclosure Studies",
                "Recuperação da hora oficial de entrega para resolver a "
                "ambiguidade do pregão de reação em estudos de divulgação "
                "obrigatória"),
        palavras=(["Event Study", "Regulatory Open Data", "Data Quality",
                   "Temporal Attribution", "Corporate Disclosure",
                   "Information Systems Research Methods"],
                  ["Estudo de evento", "Dados abertos regulatórios",
                   "Qualidade de dados", "Atribuição temporal",
                   "Divulgação obrigatória", "Métodos de pesquisa em SI"]),
        aviso=("WORKING DRAFT — move to the ICEIS SCITEPRESS template, check "
               "the second-stage page limit, and remove this notice before "
               "submitting.",
               "VERSÃO EM PORTUGUÊS, PARA LEITURA — a de submissão é "
               "ARTIGO_EN.docx, porque o ICEIS exige inglês."))
