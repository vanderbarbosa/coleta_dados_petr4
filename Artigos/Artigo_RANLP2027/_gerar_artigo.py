# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O RANLP 2027 — tema 4, o nulo do sentimento
#   BILÍNGUE: ARTIGO_EN.docx (submissão) e ARTIGO_PT.docx (leitura).
#
#   RANLP 2027, Varna, 06–08/09/2027. Qualis A2. Ciclo 1: resumo 15/03,
#   artigo 25/03, notificação 01/05/2027. Regular paper até 8 páginas;
#   referências NÃO contam no limite.
#
#   ESTRUTURA APRENDIDA DE UM ARTIGO DOS ANAIS DO RANLP 2025 (Laureano De
#   Leon et al., pp. 644–653): introdução com subseção "Contributions",
#   Datasets separado de Experimental Setup, Results and Discussion fundidos
#   com subseção de análise de erro, Limitations sem numeração ao fim, e
#   primeira pessoa do plural com parcimônia.
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X          # noqa: E402
import _render_bilingue as R      # noqa: E402

P = json.loads((AQUI.parent.parent / "CVM" / "dados"
                / "prophet_vs_garch_svm_xgboost.json").read_text(encoding="utf-8"))
PAP = list(P["papeis"])
ARMS = list(P["papeis"][PAP[0]]["direcao"]["arms"])
N_TESTES = len(PAP) * len(ARMS)
LIM = 0.05 / N_TESTES
N_TESTE = P["papeis"][PAP[0]]["direcao"]["n_teste"]
TODOS_P = [P["papeis"][t]["direcao"]["arms"][a]["p_vs_majoritaria"]
           for t in PAP for a in ARMS]
BRUTOS = sum(1 for p in TODOS_P if p < 0.05)
PASSAM = sum(1 for p in TODOS_P if p < LIM)
DELTAS = []
for t in PAP:
    a = P["papeis"][t]["direcao"]["arms"]
    for mo in ["SVM", "XGBoost"]:
        DELTAS.append((a[f"{mo} (preço+CVM)"]["acuracia"]
                       - a[f"{mo} (preço)"]["acuracia"]) * 100)
N_POS = sum(1 for d in DELTAS if d > 0)
MEDIA_D = sum(DELTAS) / len(DELTAS)
MCN = [P["papeis"][t]["direcao"]["mcnemar"]["CVM ajuda o Prophet na direção?"]
       for t in PAP]
MCN_SIG = sum(1 for m in MCN if m["p"] < 0.05)
ESP = N_TESTES * 0.05


def n(x, c=3):
    s = f"{x:.{c}f}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def sg(x, c=3):
    s = f"{x:+.{c}f}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def abstract():
    return (
f"""A recurring claim in financial NLP is that sentiment extracted from text improves the prediction of price direction. The claim is usually supported by a gain over a price-only baseline on a single asset, without correction for the number of comparisons performed. We test it under conditions designed to make a positive result hard to manufacture: {len(PAP)} Brazilian stocks, a chronological split, {N_TESTE} out-of-sample sessions per asset, two classical learners and one additive forecasting model, each with and without a sentiment feature derived from mandatory corporate disclosures. Of the {N_TESTES} resulting tests against each asset's own majority class, {BRUTOS} are significant at the nominal five per cent level — about {ESP:.0f} would be expected by chance — and {PASSAM} survive Bonferroni correction. Sentiment improves accuracy in {N_POS} of {len(DELTAS)} paired comparisons, a mean effect of {sg(MEDIA_D)} percentage points, which is the signature of a coin toss. Paired McNemar tests agree. We report four attempts to concentrate the signal where theory says it should be, all of which failed, and we argue that a negative result of this kind is informative precisely because the search for the effect was honest.""",

f"""Uma afirmação recorrente no processamento de linguagem natural aplicado a finanças é a de que o sentimento extraído de texto melhora a previsão da direção do preço. A afirmação costuma ser sustentada por um ganho sobre uma linha de base só de preço, num único ativo, e sem correção para o número de comparações realizadas. Testamo-la sob condições desenhadas para dificultar a fabricação de um resultado positivo: {len(PAP)} papéis brasileiros, corte cronológico, {N_TESTE} pregões fora da amostra por ativo, dois aprendizes clássicos e um modelo aditivo de previsão, cada um com e sem um atributo de sentimento derivado de divulgações obrigatórias. Dos {N_TESTES} testes resultantes contra a classe majoritária de cada papel, {BRUTOS} são significativos ao nível nominal de cinco por cento — cerca de {ESP:.0f} seriam esperados por acaso — e {PASSAM} sobrevivem à correção de Bonferroni. O sentimento melhora a acurácia em {N_POS} de {len(DELTAS)} comparações pareadas, efeito médio de {sg(MEDIA_D)} pontos percentuais, que é a assinatura de uma moeda. Os testes pareados de McNemar concordam. Reportamos quatro tentativas de concentrar o sinal onde a teoria diz que ele deveria estar, todas fracassadas, e argumentamos que um resultado negativo desse tipo é informativo precisamente porque a busca pelo efeito foi honesta.""")


def corpo():
    return [
("secao", "1  Introduction", "1  Introdução"),
("p0",
 "The idea that text carries information about future prices is old and intuitively appealing, and the NLP literature has supplied a steady stream of apparent confirmations. The typical study extracts a sentiment signal from news or filings, adds it to a model that already uses price history, and reports an improvement in the accuracy of next-day direction.",
 "A ideia de que o texto carrega informação sobre preços futuros é antiga e intuitivamente atraente, e a literatura de PLN forneceu um fluxo constante de confirmações aparentes. O estudo típico extrai um sinal de sentimento de notícias ou documentos, acrescenta-o a um modelo que já usa histórico de preço, e reporta melhora na acurácia da direção do dia seguinte."),
("p",
 "Three features of that design should give pause. The comparison is often made against a weak baseline rather than against the asset's own majority class, which in daily equity data is rarely fifty per cent. The evaluation is often performed on one asset, so the finding cannot be distinguished from asset-specific luck. And when several model variants are tried, the resulting multiplicity is seldom corrected, even though the number of comparisons is often large enough that a nominally significant result is expected by chance.",
 "Três traços desse desenho deveriam dar pausa. A comparação é feita com frequência contra uma linha de base fraca, e não contra a classe majoritária do próprio ativo, que em dados diários de ações raramente é cinquenta por cento. A avaliação é feita com frequência num único ativo, de modo que o achado não se distingue de sorte específica daquele papel. E quando várias variantes de modelo são testadas, a multiplicidade resultante raramente é corrigida, embora o número de comparações seja com frequência grande o bastante para que um resultado nominalmente significativo seja esperado por acaso."),
("p",
 "We do not claim these are universal flaws. We claim that a test designed to avoid all three is worth running, and that its outcome is worth reporting whichever way it falls. In our case it falls against the hypothesis.",
 "Não afirmamos que esses sejam defeitos universais. Afirmamos que vale a pena executar um teste desenhado para evitar os três, e que vale a pena reportar seu desfecho, qualquer que seja. No nosso caso, ele cai contra a hipótese."),
("sub", "1.1  Contributions", "1.1  Contribuições"),
("marc",
 f"**A negative result established under correction.** Across {N_TESTES} tests we find {PASSAM} significant effects after Bonferroni, against {BRUTOS} before it.",
 f"**Um resultado negativo estabelecido sob correção.** Em {N_TESTES} testes encontramos {PASSAM} efeitos significativos após Bonferroni, contra {BRUTOS} antes dela."),
("marc",
 f"**A paired analysis** that isolates the sentiment feature: the same model, the same sessions, with and without. The effect is {sg(MEDIA_D)} percentage points on average and improves {N_POS} of {len(DELTAS)} comparisons.",
 f"**Uma análise pareada** que isola o atributo de sentimento: o mesmo modelo, os mesmos pregões, com e sem. O efeito é de {sg(MEDIA_D)} ponto percentual em média e melhora {N_POS} de {len(DELTAS)} comparações."),
("marc",
 "**Four documented attempts to rescue the effect**, reported including the ones that failed, on the view that a null is credible only in proportion to the effort made against it.",
 "**Quatro tentativas documentadas de salvar o efeito**, reportadas inclusive as que fracassaram, pela convicção de que um nulo só é crível na proporção do esforço feito contra ele."),

("secao", "2  Related Work", "2  Trabalhos Relacionados"),
("p0",
 "Textual sentiment in finance is surveyed by Kearney and Liu (2014). The domain-specificity of financial language was established by Loughran and McDonald (2011), whose lexicon remains a standard reference, and the supervised line of work begins with resources such as the Financial PhraseBank of Malo et al. (2014). Pre-trained domain models followed: Araci (2019) introduced FinBERT, and Huang et al. (2023) extended the approach to information extraction from financial text.",
 "O sentimento textual em finanças é revisado por Kearney e Liu (2014). A especificidade de domínio da linguagem financeira foi estabelecida por Loughran e McDonald (2011), cujo léxico permanece referência padrão, e a linha supervisionada começa com recursos como o Financial PhraseBank de Malo et al. (2014). Vieram depois os modelos de domínio pré-treinados: Araci (2019) introduziu o FinBERT, e Huang et al. (2023) estenderam a abordagem à extração de informação de texto financeiro."),
("p",
 "Positive results are plentiful. Bollen et al. (2011) is the best-known early example, reporting high directional accuracy from social-media mood; it was later shown that the headline figure rested on a very small number of evaluation days, and subsequent replication attempts were unable to reproduce it. We mention the case not to dismiss the literature but because it illustrates the two failure modes we are trying to avoid: a small evaluation window and an uncorrected comparison.",
 "Resultados positivos são abundantes. Bollen et al. (2011) é o exemplo inicial mais conhecido, reportando alta acurácia direcional a partir do humor em redes sociais; mostrou-se depois que o número de destaque repousava sobre um punhado muito pequeno de dias de avaliação, e tentativas posteriores de replicação não conseguiram reproduzi-lo. Mencionamos o caso não para descartar a literatura, mas porque ele ilustra os dois modos de falha que tentamos evitar: uma janela de avaliação pequena e uma comparação sem correção."),
("p",
 "Negative and replication results remain scarce in this subfield, which creates an obvious selection problem: if only improvements are published, the published record overstates the effect. Our contribution is of that under-supplied kind.",
 "Resultados negativos e de replicação continuam escassos neste subcampo, o que cria um problema de seleção evidente: se apenas melhoras são publicadas, o registro publicado superestima o efeito. Nossa contribuição é desse tipo sub-ofertado."),

("secao", "3  Data", "3  Dados"),
("sub", "3.1  Assets and period", "3.1  Ativos e período"),
("p0",
 f"We use {len(PAP)} of the most heavily traded stocks on the Brazilian exchange: {', '.join(PAP)}. Each asset is evaluated on {N_TESTE} out-of-sample sessions, which is the test portion of a chronological 60/15/25 split. The split is a single cut in time, not a rolling window: the test period is the most recent block and is consulted once.",
 f"Usamos {len(PAP)} dos papéis mais negociados da bolsa brasileira: {', '.join(PAP)}. Cada ativo é avaliado em {N_TESTE} pregões fora da amostra, que são a porção de teste de um corte cronológico 60/15/25. O corte é único no tempo, não uma janela deslizante: o período de teste é o bloco mais recente e é consultado uma só vez."),
("sub", "3.2  The sentiment feature", "3.2  O atributo de sentimento"),
("p0",
 "The textual source is the stream of mandatory disclosures filed by listed companies with the Brazilian securities regulator. We chose it over press coverage deliberately: filings are official, they are timestamped by the regulator, and their authorship is unambiguous, which removes several sources of noise that complicate news-based studies.",
 "A fonte textual é o fluxo de divulgações obrigatórias entregues por companhias abertas ao regulador brasileiro. Escolhemo-la em vez da cobertura de imprensa deliberadamente: os documentos são oficiais, têm hora registrada pelo regulador, e sua autoria é inequívoca, o que remove várias fontes de ruído que complicam estudos baseados em notícia."),
("p",
 "Sentiment is extracted with a published Portuguese financial classifier and aggregated to the session that could first react to the filing. Filings released after the close are therefore assigned to the following session, not to the one that had already ended. This attribution is itself non-trivial and we treat it as part of the data construction rather than as a detail.",
 "O sentimento é extraído com um classificador financeiro público em português e agregado ao pregão que poderia reagir primeiro ao documento. Documentos divulgados após o fechamento são, portanto, atribuídos ao pregão seguinte, e não àquele que já havia encerrado. Essa atribuição é ela mesma não trivial, e a tratamos como parte da construção dos dados, não como detalhe."),

("secao", "4  Experimental Setup", "4  Desenho Experimental"),
("sub", "4.1  Models and arms", "4.1  Modelos e braços"),
("p0",
 f"Each asset is modelled by {len(ARMS)} arms: a support vector machine and a gradient-boosted tree ensemble, each with price features alone and with price plus sentiment; and an additive forecasting model in the same two configurations. All hyperparameters are fixed once on the training and validation portions and never revisited on the test block.",
 f"Cada ativo é modelado por {len(ARMS)} braços: uma máquina de vetores de suporte e um conjunto de árvores com gradiente impulsionado, cada um com atributos de preço apenas e com preço mais sentimento; e um modelo aditivo de previsão nas mesmas duas configurações. Todos os hiperparâmetros são fixados uma vez sobre as porções de treino e validação e nunca revistos no bloco de teste."),
("sub", "4.2  Baseline", "4.2  Linha de base"),
("p0",
 "The baseline is each asset's own majority class on the test block, not fifty per cent. This matters: in daily equity data the majority class typically sits a little above one half, and a model that beats fifty per cent while losing to the majority class has learned nothing useful. Using the weaker baseline is one of the ways a null becomes a positive.",
 "A linha de base é a classe majoritária do próprio ativo no bloco de teste, e não cinquenta por cento. Isso importa: em dados diários de ações a classe majoritária fica tipicamente um pouco acima da metade, e um modelo que bate cinquenta por cento enquanto perde para a classe majoritária não aprendeu nada útil. Usar a linha de base mais fraca é um dos caminhos pelos quais um nulo vira um positivo."),
("sub", "4.3  Correction for multiplicity",
       "4.3  Correção para multiplicidade"),
("p0",
 f"{len(PAP)} assets times {len(ARMS)} arms gives {N_TESTES} tests against the majority class. At the nominal five per cent level, roughly {ESP:.0f} would be expected to pass by chance. We therefore require p < {n(LIM, 6)}. We also report paired McNemar tests, which compare the two configurations of the same model on the same sessions and use only the sessions on which they disagree.",
 f"{len(PAP)} ativos vezes {len(ARMS)} braços dão {N_TESTES} testes contra a classe majoritária. Ao nível nominal de cinco por cento, cerca de {ESP:.0f} passariam por acaso. Exigimos portanto p < {n(LIM, 6)}. Reportamos também testes pareados de McNemar, que comparam as duas configurações do mesmo modelo nos mesmos pregões e usam apenas os pregões em que elas discordam."),

("secao", "5  Results and Discussion", "5  Resultados e Discussão"),
("sub", "5.1  Accuracy tracks the majority class",
       "5.1  A acurácia acompanha a classe majoritária"),
("fig", "fig1_accuracy.png", 13.0),
("leg",
 "**Figure 1:** Out-of-sample accuracy of each arm against each asset's own majority class (dashed). The arms cluster around the baseline without a visible separation between the configurations with and without sentiment.",
 "**Figura 1:** Acurácia fora da amostra de cada braço contra a classe majoritária do próprio ativo (tracejada). Os braços se agrupam em torno da linha de base, sem separação visível entre as configurações com e sem sentimento."),
("p0",
 "No arm departs from the baseline in a way the eye can detect, and the arms with sentiment are not systematically above those without. The pattern is the same across assets.",
 "Nenhum braço se afasta da linha de base de maneira que o olho detecte, e os braços com sentimento não estão sistematicamente acima dos sem. O padrão é o mesmo entre os ativos."),
("sub", "5.2  No test survives correction",
       "5.2  Nenhum teste sobrevive à correção"),
("fig", "fig2_pvalues.png", 12.5),
("leg",
 f"**Figure 2:** The {N_TESTES} tests against the majority class, sorted. {BRUTOS} fall below the nominal 0.05 threshold; {PASSAM} fall below the corrected threshold of {n(LIM, 6)}.",
 f"**Figura 2:** Os {N_TESTES} testes contra a classe majoritária, ordenados. {BRUTOS} ficam abaixo do limiar nominal de 0,05; {PASSAM} ficam abaixo do limiar corrigido de {n(LIM, 6)}."),
("p0",
 f"{BRUTOS} of {N_TESTES} tests are significant at the nominal level. That count is close to what multiplicity alone would produce, and **none of them survives the corrected threshold**. We note that a paper reporting only the best of these {N_TESTES} arms could have presented a nominally significant improvement without saying anything false, which is exactly why the correction matters.",
 f"{BRUTOS} dos {N_TESTES} testes são significativos ao nível nominal. Essa contagem é próxima do que a multiplicidade sozinha produziria, e **nenhum deles sobrevive ao limiar corrigido**. Observamos que um trabalho que reportasse apenas o melhor destes {N_TESTES} braços poderia ter apresentado uma melhora nominalmente significativa sem dizer nada falso — e é exatamente por isso que a correção importa."),
("sub", "5.3  The paired comparison is a coin toss",
       "5.3  A comparação pareada é uma moeda"),
("fig", "fig3_sentiment_effect.png", 13.2),
("leg",
 f"**Figure 3:** Accuracy gain from adding sentiment, by asset and learner. Sentiment improves {N_POS} of {len(DELTAS)} comparisons; the mean effect is {sg(MEDIA_D)} percentage points.",
 f"**Figura 3:** Ganho de acurácia ao acrescentar sentimento, por ativo e aprendiz. O sentimento melhora {N_POS} de {len(DELTAS)} comparações; o efeito médio é de {sg(MEDIA_D)} ponto percentual."),
("tab",
 [("Quantity", "Grandeza"), ("Value", "Valor")],
 [[("Tests performed", "Testes realizados"), f"{N_TESTES}"],
  [("Significant at nominal 0.05", "Significativos ao nominal 0,05"), f"{BRUTOS}"],
  [("Expected by chance at 0.05", "Esperados por acaso a 0,05"), f"≈ {ESP:.0f}"],
  [("Bonferroni threshold", "Limiar de Bonferroni"), n(LIM, 6)],
  [("Significant after correction", "Significativos após correção"), f"{PASSAM}"],
  [("Paired comparisons improved by sentiment",
    "Comparações pareadas melhoradas pelo sentimento"),
   f"{N_POS} / {len(DELTAS)}"],
  [("Mean accuracy gain", "Ganho médio de acurácia"), f"{sg(MEDIA_D)} pp"],
  [("Range of accuracy gain", "Faixa do ganho de acurácia"),
   f"{sg(min(DELTAS), 2)} … {sg(max(DELTAS), 2)} pp"],
  [("McNemar tests significant at 0.05",
    "Testes de McNemar significativos a 0,05"), f"{MCN_SIG} / {len(MCN)}"]],
 [4, 5]),
("leg",
 f"**Table 1:** Summary of the evidence. **Scope:** {len(PAP)} Brazilian stocks, {N_TESTE} out-of-sample sessions each, chronological 60/15/25 split.",
 f"**Tabela 1:** Resumo da evidência. **Escopo:** {len(PAP)} papéis brasileiros, {N_TESTE} pregões fora da amostra cada, corte cronológico 60/15/25."),
("p",
 f"Improving {N_POS} of {len(DELTAS)} comparisons is what one expects from a feature with no information: the distribution of outcomes is indistinguishable from random assignment. The mean effect, {sg(MEDIA_D)} percentage points, is negative and negligible, and the paired McNemar tests agree, with {MCN_SIG} of {len(MCN)} significant at the nominal level.",
 f"Melhorar {N_POS} de {len(DELTAS)} comparações é o que se espera de um atributo sem informação: a distribuição dos desfechos é indistinguível de uma atribuição aleatória. O efeito médio, {sg(MEDIA_D)} ponto percentual, é negativo e desprezível, e os testes pareados de McNemar concordam, com {MCN_SIG} de {len(MCN)} significativos ao nível nominal."),
("sub", "5.4  Four attempts to rescue the effect",
       "5.4  Quatro tentativas de salvar o efeito"),
("p0",
 "A null is only as credible as the effort made to overturn it. We report four attempts, in the order we made them, all of which failed.",
 "Um nulo só é tão crível quanto o esforço feito para derrubá-lo. Reportamos quatro tentativas, na ordem em que as fizemos, todas fracassadas."),
("marc",
 "**Restricting to days with a filing.** If sentiment matters only when there is something to be sentimental about, the signal should concentrate on event days. It does not.",
 "**Restringir aos dias com documento.** Se o sentimento importa só quando há algo sobre o que se ter sentimento, o sinal deveria concentrar-se nos dias de evento. Não concentra."),
("marc",
 "**Restricting to the stronger filing category.** The regulator distinguishes a more consequential class of disclosure, and that class does move volatility measurably. It does not move direction.",
 "**Restringir à categoria mais forte de documento.** O regulador distingue uma classe mais consequente de divulgação, e essa classe move a volatilidade de forma mensurável. Não move a direção."),
("marc",
 "**Weighting by classifier confidence.** If low-confidence labels are noise, down-weighting them should sharpen the signal. It made the result marginally worse.",
 "**Ponderar pela confiança do classificador.** Se rótulos de baixa confiança são ruído, reduzir seu peso deveria afinar o sinal. Piorou marginalmente o resultado."),
("marc",
 "**De-meaning the sentiment series.** The classifier carries a known polarity bias, so the raw signal is nearly constant. Removing a rolling mean fixes the degeneracy and produces a usable series — but not a predictive one.",
 "**Descontar a média da série de sentimento.** O classificador carrega viés de polaridade conhecido, de modo que o sinal bruto é quase constante. Remover uma média móvel corrige a degenerescência e produz uma série utilizável — mas não preditiva."),
("p",
 "We consider the fourth attempt the most informative. It shows that the null is not an artefact of a degenerate feature: after the feature is repaired, it still carries nothing about direction.",
 "Consideramos a quarta tentativa a mais informativa. Ela mostra que o nulo não é artefato de um atributo degenerado: depois de o atributo ser consertado, ele continua não carregando nada sobre a direção."),

("secao", "6  Conclusion", "6  Conclusão"),
("p0",
 f"Under a chronological protocol, with each asset's own majority class as the baseline and correction for {N_TESTES} comparisons, sentiment extracted from mandatory disclosures does not improve the prediction of daily price direction for any of {len(PAP)} Brazilian stocks. The effect is {sg(MEDIA_D)} percentage points on average and improves {N_POS} of {len(DELTAS)} paired comparisons.",
 f"Sob protocolo cronológico, com a classe majoritária do próprio ativo como linha de base e correção para {N_TESTES} comparações, o sentimento extraído de divulgações obrigatórias não melhora a previsão da direção diária do preço para nenhum dos {len(PAP)} papéis brasileiros. O efeito é de {sg(MEDIA_D)} ponto percentual em média e melhora {N_POS} de {len(DELTAS)} comparações pareadas."),
("p",
 "We do not conclude that financial text is uninformative. We conclude that, for this channel and this horizon, the improvement that the literature leads one to expect is not there — and that a design without a proper baseline or without correction for multiplicity would have been capable of reporting one.",
 "Não concluímos que o texto financeiro seja desprovido de informação. Concluímos que, para este canal e este horizonte, a melhora que a literatura leva a esperar não está lá — e que um desenho sem linha de base adequada ou sem correção para multiplicidade teria sido capaz de reportar uma."),

("secao", "Limitations", "Limitações"),
("p0",
 "**One market and one language.** All assets trade on a single exchange and all filings are in Portuguese. The classifier is specific to that language, and its quality bounds what the feature can carry.",
 "**Um mercado e uma língua.** Todos os ativos negociam numa única bolsa e todos os documentos estão em português. O classificador é específico dessa língua, e sua qualidade limita o que o atributo pode carregar."),
("p0",
 "**Daily horizon only.** We test next-session direction. A reaction that resolves within minutes of the opening auction would be invisible to this design, and part of the literature reports effects at exactly that resolution.",
 "**Apenas horizonte diário.** Testamos a direção do pregão seguinte. Uma reação que se resolva em minutos após o leilão de abertura seria invisível a este desenho, e parte da literatura reporta efeitos exatamente nessa resolução."),
("p0",
 "**Direction only.** We make no claim about magnitude. In the same data, disclosure does move volatility measurably; the null reported here is specific to the directional channel.",
 "**Apenas direção.** Nada afirmamos sobre magnitude. Nos mesmos dados, a divulgação move a volatilidade de forma mensurável; o nulo aqui reportado é específico do canal direcional."),
("p0",
 "**One sentiment model.** A different classifier, or a large language model prompted for the task, might extract a signal this one misses. Our design cannot exclude that, and we regard it as the most promising objection to the result.",
 "**Um modelo de sentimento.** Um classificador diferente, ou um modelo de linguagem grande instruído para a tarefa, poderia extrair um sinal que este perde. Nosso desenho não exclui isso, e o consideramos a objeção mais promissora ao resultado."),
("p0",
 "**Bonferroni is conservative.** A procedure controlling the false discovery rate would be more permissive. It would not change the conclusion, since the paired analysis is null independently of any threshold.",
 "**Bonferroni é conservador.** Um procedimento que controlasse a taxa de falsas descobertas seria mais permissivo. Não mudaria a conclusão, já que a análise pareada é nula independentemente de qualquer limiar."),
]


REFS = [
 "Dogu Araci. 2019. FinBERT: financial sentiment analysis with pre-trained language models. arXiv:1908.10063.",
 "Johan Bollen, Huina Mao, and Xiaojun Zeng. 2011. Twitter mood predicts the stock market. Journal of Computational Science, 2(1):1–8.",
 "Tianqi Chen and Carlos Guestrin. 2016. XGBoost: a scalable tree boosting system. In Proceedings of KDD, pages 785–794.",
 "Corinna Cortes and Vladimir Vapnik. 1995. Support-vector networks. Machine Learning, 20(3):273–297.",
 "Eugene F. Fama. 1970. Efficient capital markets: a review of theory and empirical work. The Journal of Finance, 25(2):383–417.",
 "Allen H. Huang, Hui Wang, and Yi Yang. 2023. FinBERT: a large language model for extracting information from financial text. Contemporary Accounting Research, 40(2):806–841.",
 "Colm Kearney and Sha Liu. 2014. Textual sentiment in finance: a survey of methods and models. International Review of Financial Analysis, 33:171–185.",
 "Tim Loughran and Bill McDonald. 2011. When is a liability not a liability? Textual analysis, dictionaries, and 10-Ks. The Journal of Finance, 66(1):35–65.",
 "Pekka Malo, Ankur Sinha, Pekka Korhonen, Jyrki Wallenius, and Pyry Takala. 2014. Good debt or bad debt: detecting semantic orientations in economic texts. Journal of the Association for Information Science and Technology, 65(4):782–796.",
 "Lucas Leme Santos, Reinaldo A. C. Bianchi, and Anna H. R. Costa. 2023. FinBERT-PT-BR: análise de sentimentos de textos em português do mercado financeiro. In Anais do II BWAIF, pages 144–155. SBC.",
]

if __name__ == "__main__":
    R.gerar(AQUI,
        corpo=corpo, abstract=abstract, refs=REFS, figdir=AQUI / "figuras",
        titulo=("Does Disclosure Sentiment Add Predictive Power to Daily "
                "Direction? A Negative Result on Ten Brazilian Stocks",
                "O sentimento de divulgações obrigatórias acrescenta poder "
                "preditivo à direção diária? Um resultado negativo em dez "
                "ativos brasileiros"),
        palavras=(["financial NLP", "sentiment analysis", "negative results",
                   "multiple comparisons", "stock direction prediction",
                   "Portuguese"],
                  ["PLN financeiro", "análise de sentimento",
                   "resultados negativos", "comparações múltiplas",
                   "previsão de direção de ações", "português"]),
        aviso=("WORKING DRAFT — the RANLP 2027 template will be announced in "
               "the second call, expected December 2026. Move, check "
               "anonymity and remove this notice before submitting.",
               "VERSÃO EM PORTUGUÊS, PARA LEITURA — a de submissão é "
               "ARTIGO_EN.docx, porque o RANLP exige inglês."))
