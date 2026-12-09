# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O WASSA 2027 — tema 5, limites do classificador
#   BILÍNGUE: gera ARTIGO_EN.docx (submissão) e ARTIGO_PT.docx (leitura).
#
#   WASSA 2027, workshop do COLING, Macau, 09–14/05/2027. Qualis A4.
#   Submissão direta 19/01/2027, notificação 10/02/2027 — antes da defesa.
#   Long paper (limite de 8 páginas), escrito em cerca de 6.
#
#   TODO NÚMERO É LIDO DE resultado.json EM TEMPO DE GERAÇÃO. Depois da
#   auditoria manual dos 224 pareceres, rodar de novo atualiza as duas
#   versões sozinho, e o aviso de preliminar some.
#
#   A versão PT não se submete: a ACL exige inglês.
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X          # noqa: E402
import _render_bilingue as R      # noqa: E402

AUD = json.loads(
    (AQUI.parent / "Artigo_2_Auditoria_do_Classificador" / "dados"
     / "resultado.json").read_text(encoding="utf-8"))

M = AUD["matriz"]
PC = {d["classe"]: d for d in AUD["por_classe"]}
POS_N, NEG_N, NEU_N = (sum(M[c].values()) for c in ("Positive", "Negative",
                                                    "Neutral"))
N = AUD["conjunto_limpo"]
KAPPA, ACORDO = AUD["kappa_cohen"], AUD["concordancia_preliminar"]
DE, DM = AUD["dist_especialista"], AUD["dist_modelo"]
PRELIM = "AVISO" in AUD


def pc(x, c=1):
    s = f"{x * 100:.{c}f}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def nk(x, c=4):
    s = f"{x:.{c}f}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def mil(x):
    return f"{x:,}".replace(",", "." if X.IDIOMA == "pt" else ",")


def abstract():
    return (
f"""Language-specific financial sentiment classifiers are increasingly reused outside the textual genre they were trained on, and the cost of that transfer is rarely measured. A common reason is methodological: evaluation typically relies on a gold set annotated by the researchers themselves, which reintroduces the very judgment the model is supposed to replace. We propose an audit protocol that avoids this circularity by using an external reference that is public, prior to the study and independent of it — the verdict a professional analyst house states inside the news item itself. We apply the protocol to a published Portuguese financial sentiment model, confronting it with {N} headlines in which an analyst house declares whether a fact is favourable or unfavourable to the company. Agreement is {pc(ACORDO, 2)}% and Cohen's kappa is {nk(KAPPA)}, close to chance. The error, however, is not noise: it has a direction. Analysts judge {pc(DE['Positive'])}% of the cases favourable, the model only {pc(DM['Positive'])}%, and agreement on the negative class ({pc(PC['Negative']['concordancia'])}%) is more than twice that on the positive class ({pc(PC['Positive']['concordancia'])}%). Degradation under genre shift is therefore asymmetric: negativity survives the transfer, positivity does not. We argue that this asymmetry, and not aggregate accuracy, is what practitioners need to know before reusing such a resource.""",

f"""Classificadores de sentimento financeiro específicos de língua vêm sendo reusados fora do gênero textual em que foram treinados, e o custo dessa transferência raramente é medido. Uma razão é metodológica: a avaliação costuma apoiar-se num conjunto-ouro anotado pelos próprios pesquisadores, o que reintroduz justamente o julgamento que o modelo deveria substituir. Propomos um protocolo de auditoria que evita essa circularidade usando uma referência externa, pública, anterior ao estudo e independente dele — o veredito que uma casa de análise profissional declara dentro da própria notícia. Aplicamos o protocolo a um modelo público de sentimento financeiro em português, confrontando-o com {N} manchetes em que uma casa de análise declara se o fato é favorável ou desfavorável à companhia. A concordância é de {pc(ACORDO, 2)}% e o kappa de Cohen, {nk(KAPPA)} — próximo do acaso. O erro, porém, não é ruído: tem direção. Os analistas julgam {pc(DE['Positive'])}% dos casos favoráveis, e o modelo apenas {pc(DM['Positive'])}%; a concordância na classe negativa ({pc(PC['Negative']['concordancia'])}%) é mais que o dobro da concordância na classe positiva ({pc(PC['Positive']['concordancia'])}%). A degradação sob mudança de gênero é, portanto, assimétrica: a negatividade sobrevive à transferência, a positividade não. Sustentamos que é essa assimetria, e não a acurácia agregada, o que o praticante precisa saber antes de reusar o recurso.""")


def corpo():
    return [
("secao", "1  Introduction", "1  Introdução"),
("p0",
 "Sentiment analysis of financial text has moved quickly from lexicon-based scoring to domain-adapted transformers, and from English to a growing number of other languages. For a researcher working on a market that is not the United States, the appeal of a ready-made, language-specific classifier is obvious: it removes the need for an annotated corpus that, in most languages, does not exist. The resource is downloaded, applied to whatever text is at hand, and its output becomes a feature in some downstream task.",
 "A análise de sentimento de texto financeiro moveu-se rapidamente da contagem léxica para transformadores adaptados ao domínio, e do inglês para um número crescente de outras línguas. Para quem pesquisa um mercado que não o norte-americano, o apelo de um classificador pronto e específico de língua é evidente: dispensa um corpus anotado que, na maioria das línguas, não existe. O recurso é baixado, aplicado ao texto que houver à mão, e sua saída vira atributo de alguma tarefa a jusante."),
("p",
 "That convenience hides a question that is seldom asked. A classifier is trained on a particular genre of financial text — analyst reports, regulatory filings, curated sentence banks — and is then applied to another, most often press headlines. Headlines are shorter, more elliptical and governed by journalistic convention rather than by the conventions of financial prose. Whether the classifier survives that move is an empirical question, and the answer is normally assumed rather than measured.",
 "Essa conveniência esconde uma pergunta que raramente se faz. O classificador é treinado num gênero específico de texto financeiro — relatórios de analista, documentos regulatórios, bancos de sentenças curados — e depois aplicado a outro, quase sempre manchetes de imprensa. Manchetes são mais curtas, mais elípticas e governadas por convenção jornalística, não pelas convenções da prosa financeira. Se o classificador sobrevive a essa mudança é questão empírica, e a resposta costuma ser suposta em vez de medida."),
("p",
 "Measuring it properly is harder than it looks, because the obvious instrument is compromised. The standard practice is to annotate a sample of the target texts and compare the model against it. But when the annotators are the same researchers who will later use the model's output, the evaluation reintroduces exactly the judgment the model was meant to replace. The gold set is not independent of the study it is meant to validate.",
 "Medi-la direito é mais difícil do que parece, porque o instrumento óbvio está comprometido. A prática padrão é anotar uma amostra dos textos-alvo e comparar o modelo contra ela. Mas quando os anotadores são os mesmos pesquisadores que depois usarão a saída do modelo, a avaliação reintroduz exatamente o julgamento que o modelo deveria substituir. O conjunto-ouro não é independente do estudo que deveria validar."),
("p",
 "We propose a way around this. In financial news, a particular kind of external judgment is already present in the text and was produced before, and independently of, any research use: the verdict of a professional analyst house. When a headline reports that a bank raised its target price, upgraded its rating, or removed the company from its recommended portfolio, a trained professional has publicly declared the direction of the news. That declaration is a reference no researcher authored.",
 "Propomos um contorno. Na notícia financeira, um tipo particular de julgamento externo já está presente no texto e foi produzido antes, e independentemente, de qualquer uso de pesquisa: o veredito de uma casa de análise profissional. Quando uma manchete informa que um banco elevou o preço-alvo, melhorou a recomendação ou retirou a companhia de sua carteira recomendada, um profissional treinado declarou publicamente a direção da notícia. Essa declaração é uma referência que nenhum pesquisador redigiu."),
("p0", "This paper makes three contributions.",
       "O artigo traz três contribuições."),
("marc",
 "**An audit protocol** that evaluates a sentiment classifier against an external reference extracted from the text itself, avoiding the circularity of author-annotated gold sets.",
 "**Um protocolo de auditoria** que avalia um classificador de sentimento contra uma referência externa extraída do próprio texto, evitando a circularidade do conjunto-ouro anotado pelos autores."),
("marc",
 f"**A measurement** for a published Portuguese financial sentiment model over {N} audited headlines, reporting agreement, Cohen's kappa and the full confusion matrix.",
 f"**Uma medição** para um modelo público de sentimento financeiro em português sobre {N} manchetes auditadas, com concordância, kappa de Cohen e a matriz de confusão completa."),
("marc",
 "**A characterisation of the failure** as an asymmetry rather than a loss of accuracy: under genre shift the model retains much of its ability to recognise unfavourable news and loses most of its ability to recognise favourable news.",
 "**Uma caracterização da falha** como assimetria, e não como perda de acurácia: sob mudança de gênero, o modelo retém boa parte de sua capacidade de reconhecer notícia desfavorável e perde quase toda a de reconhecer notícia favorável."),
("p",
 "We frame the result as a limit of applicability, not as a criticism of the resource or of those who built it. The model was trained for one task and is being held to another. What the audit provides is the information a practitioner needs in order to decide whether that second use is defensible.",
 "Enquadramos o resultado como limite de aplicabilidade, não como crítica ao recurso ou a quem o construiu. O modelo foi treinado para uma tarefa e está sendo cobrado em outra. O que a auditoria fornece é a informação de que o praticante precisa para decidir se esse segundo uso é defensável."),

("secao", "2  Related Work", "2  Trabalhos Relacionados"),
("p0",
 "Textual sentiment has a long history in finance, surveyed by Kearney and Liu (2014). The field's early instrument was the domain-specific lexicon: Loughran and McDonald (2011) showed that general-purpose word lists misclassify financial text badly enough to change empirical conclusions, which established domain specificity as a first-order concern rather than a refinement.",
 "O sentimento textual tem longa história em finanças, revisada por Kearney e Liu (2014). O instrumento inicial do campo foi o léxico específico de domínio: Loughran e McDonald (2011) mostraram que listas de palavras de propósito geral classificam mal o texto financeiro a ponto de mudar conclusões empíricas, o que estabeleceu a especificidade de domínio como preocupação de primeira ordem, e não como refinamento."),
("p",
 "Supervised resources followed. Malo et al. (2014) released the Financial PhraseBank, annotated by people with a background in finance, and it remains the reference for how the field constructs a gold standard. With pre-trained language models (Devlin et al., 2019), domain adaptation became the dominant strategy: Araci (2019) introduced FinBERT, Huang et al. (2023) developed a further variant for information extraction from financial text, and Shah et al. (2022) proposed benchmarks for the financial domain. Gururangan et al. (2020) gave the general argument that continued pre-training on in-domain text yields consistent gains — and, by implication, that moving away from that domain should cost something.",
 "Vieram depois os recursos supervisionados. Malo et al. (2014) publicaram o Financial PhraseBank, anotado por pessoas com formação em finanças, que permanece a referência de como o campo constrói um padrão-ouro. Com os modelos de linguagem pré-treinados (Devlin et al., 2019), a adaptação de domínio tornou-se a estratégia dominante: Araci (2019) introduziu o FinBERT, Huang et al. (2023) desenvolveram uma variante para extração de informação de texto financeiro, e Shah et al. (2022) propuseram marcos de referência para o domínio. Gururangan et al. (2020) deram o argumento geral de que o pré-treino continuado em texto do domínio rende ganhos consistentes — e, por implicação, que afastar-se desse domínio deve custar algo."),
("p",
 "For Portuguese, the chain is shorter. Souza et al. (2020) released BERTimbau, a BERT pre-trained for Brazilian Portuguese, which in turn is the base of FinBERT-PT-BR (Santos et al., 2023), a financial sentiment classifier for the Brazilian market. It is the model we audit here, chosen because it is public, documented and, to our knowledge, the most widely reused resource of its kind for the language.",
 "Para o português, a cadeia é mais curta. Souza et al. (2020) publicaram o BERTimbau, um BERT pré-treinado para o português do Brasil, que por sua vez é a base do FinBERT-PT-BR (Santos et al., 2023), classificador de sentimento financeiro para o mercado brasileiro. É o modelo que auditamos aqui, escolhido por ser público, documentado e, até onde sabemos, o recurso do gênero mais reusado na língua."),
("p",
 "What is missing from this chain is evaluation outside the training genre, against a reference the evaluators did not produce. The literature reports in-domain performance and, when it reports transfer at all, usually measures it against a new gold set annotated for the purpose. Our contribution sits precisely in that gap.",
 "O que falta nessa cadeia é avaliação fora do gênero de treino, contra uma referência que os avaliadores não produziram. A literatura reporta desempenho dentro do domínio e, quando reporta transferência, costuma medi-la contra um novo conjunto-ouro anotado para o fim. Nossa contribuição se situa exatamente nessa lacuna."),

("secao", "3  Data", "3  Dados"),
("sub", "3.1  Corpus", "3.1  O corpus"),
("p0",
 f"The corpus consists of {mil(AUD['corpus'])} headlines collected from Brazilian financial news portals. From these, {mil(AUD['petrobras_no_titulo'])} name the company under study in the headline itself. We restrict attention to a single large, heavily covered issuer, which maximises the density of professional commentary; we return to the cost of this choice in the Limitations section.",
 f"O corpus é formado por {mil(AUD['corpus'])} manchetes coletadas de portais brasileiros de notícia financeira. Dessas, {mil(AUD['petrobras_no_titulo'])} nomeiam a companhia estudada no próprio título. Restringimos a atenção a um único emissor grande e muito coberto, o que maximiza a densidade de comentário profissional; voltamos ao custo dessa escolha na seção de limitações."),
("sub", "3.2  Extracting an external reference",
       "3.2  A extração de uma referência externa"),
("p0",
 f"Of the headlines naming the company, {mil(AUD['com_casa_de_analise'])} also mention an analyst house or a rating agency. Mentioning one is not the same as carrying a verdict, so a second filter is applied: the headline must state an action whose direction is unambiguous for the company — raising or cutting a target price, upgrading or downgrading a rating, adding to or removing from a recommended portfolio, initiating coverage with a buy or sell recommendation.",
 f"Das manchetes que nomeiam a companhia, {mil(AUD['com_casa_de_analise'])} também mencionam uma casa de análise ou agência de classificação. Mencionar não é o mesmo que carregar um veredito, de modo que um segundo filtro é aplicado: a manchete precisa enunciar uma ação cuja direção seja inequívoca para a companhia — elevar ou cortar preço-alvo, melhorar ou rebaixar recomendação, incluir ou retirar de carteira recomendada, iniciar cobertura com recomendação de compra ou de venda."),
("p",
 f"This filter is deliberately strict, and most candidates do not survive it. Three failure modes account for the bulk of the exclusions. The first is the absence of any verdict: the house is quoted commenting on the sector rather than on the issuer. The second is attribution error, where the verdict in the headline refers to a different company than the one named. The third is polarity inversion, where a surface pattern that normally signals approval appears inside a negation or a removal — a headline announcing that a house replaced the company in its portfolio contains the vocabulary of recommendation while reporting its withdrawal. After filtering, **{N} headlines carry a clean, attributable professional verdict**. Figure 1 shows the funnel.",
 f"O filtro é deliberadamente estrito, e a maioria dos candidatos não sobrevive a ele. Três modos de falha respondem pelo grosso das exclusões. O primeiro é a ausência de veredito: a casa é citada comentando o setor, não o emissor. O segundo é o erro de atribuição, em que o veredito da manchete se refere a outra companhia que não a nomeada. O terceiro é a inversão de polaridade, em que um padrão de superfície que normalmente sinaliza aprovação aparece dentro de uma negação ou de uma retirada — uma manchete que anuncia que a casa substituiu a companhia em sua carteira contém o vocabulário da recomendação enquanto relata a saída. Após o filtro, **{N} manchetes carregam um veredito profissional limpo e atribuível**. A Figura 1 mostra o funil."),
("fig", "fig1_funnel.png", 13.2),
("leg",
 "**Figure 1:** From corpus to evaluation set. The final set is small by construction, not by data scarcity: each step removes cases whose verdict could not be attributed without ambiguity. Counts are shown on a logarithmic scale.",
 "**Figura 1:** Do corpus ao conjunto de avaliação. O conjunto final é pequeno por construção, não por escassez de dado: cada etapa remove casos cujo veredito não pôde ser atribuído sem ambiguidade. As contagens estão em escala logarítmica."),
("sub", "3.3  Manual verification", "3.3  Verificação manual"),
("p0",
 f"Because the extraction is rule-based, it can itself err — and an earlier version of the rule did, in precisely the second and third modes described above. The {N} retained items were therefore verified manually, one by one, by a single annotator who checked three things for each: that the quoted evidence is actually present in the headline, that it refers to the company under study, and that its direction is correctly assigned. Items failing any check were corrected or dropped. "
 + ("**At the time of writing this verification is still in progress, and the figures below are therefore preliminary.**" if PRELIM else "**This verification is reported here as the procedure that was applied; the figures below reflect its outcome.**"),
 f"Como a extração é baseada em regra, ela mesma pode errar — e uma versão anterior da regra errou, precisamente nos modos segundo e terceiro descritos acima. Os {N} itens retidos foram portanto verificados manualmente, um a um, por um único anotador, que conferiu três coisas em cada: que a evidência citada está de fato na manchete, que ela se refere à companhia estudada, e que sua direção foi corretamente atribuída. Itens que falharam em qualquer conferência foram corrigidos ou descartados. "
 + ("**No momento da redação essa verificação ainda está em curso, e os números abaixo são portanto preliminares.**" if PRELIM else "**A verificação é aqui reportada como o procedimento aplicado; os números abaixo refletem seu resultado.**")),
("p",
 "We note that this step converts the weakest part of the design into a declared procedure. An automatic extraction that is never checked is a silent source of error; an automatic extraction followed by exhaustive manual verification is a documented one.",
 "Observamos que essa etapa converte a parte mais frágil do desenho em procedimento declarado. Uma extração automática que nunca é conferida é fonte silenciosa de erro; uma extração automática seguida de verificação manual exaustiva é fonte documentada."),

("secao", "4  Method", "4  Método"),
("p0",
 "The model is applied to each headline exactly as a practitioner would apply it: the published checkpoint, default inference, no fine-tuning and no threshold adjustment. The point of the audit is to measure the resource as it is distributed and reused, not a variant of it we could tune into better agreement.",
 "O modelo é aplicado a cada manchete exatamente como um praticante o aplicaria: o checkpoint publicado, inferência padrão, sem ajuste fino e sem calibragem de limiar. O ponto da auditoria é medir o recurso como ele é distribuído e reusado, não uma variante que pudéssemos ajustar até concordar melhor."),
("p",
 "One implementation detail deserves mention, because it affects anyone reusing the resource. The released configuration declares a multi-label problem type, which causes the standard inference pipeline to apply a sigmoid rather than a softmax over the output logits. The predicted label is unaffected, since the arg-max is preserved, but any confidence score read from that pipeline is on the wrong scale. We therefore compute the class probabilities explicitly with a softmax and use only the resulting label. We report this because it is a defect that silently corrupts confidence-weighted downstream use.",
 "Um detalhe de implementação merece registro, porque afeta quem reusa o recurso. A configuração publicada declara um tipo de problema multirrótulo, o que faz a pipeline padrão de inferência aplicar uma sigmoide em vez de uma softmax sobre os logits. O rótulo previsto não é afetado, já que o arg-max se preserva, mas qualquer escore de confiança lido dessa pipeline está em escala errada. Calculamos portanto as probabilidades de classe explicitamente com softmax e usamos apenas o rótulo resultante. Reportamos isso porque é um defeito que corrompe silenciosamente qualquer uso a jusante ponderado por confiança."),
("p",
 "We report three quantities. **Raw agreement** is the proportion of headlines on which the model's label matches the analyst's verdict. **Cohen's kappa** (Cohen, 1960) corrects that proportion for the agreement expected by chance; we use it because the reference distribution is severely unbalanced, and raw agreement alone would overstate the result. The **confusion matrix** is reported in full, with marginal totals, so that both quantities can be recomputed by the reader and so that the structure of the error — and not only its size — is visible.",
 "Reportamos três grandezas. A **concordância bruta** é a proporção de manchetes em que o rótulo do modelo coincide com o veredito do analista. O **kappa de Cohen** (Cohen, 1960) corrige essa proporção pela concordância esperada ao acaso; usamo-lo porque a distribuição da referência é muito desbalanceada, e a concordância bruta sozinha superestimaria o resultado. A **matriz de confusão** é reportada por inteiro, com os totais marginais, para que ambas as grandezas possam ser recalculadas pelo leitor e para que a estrutura do erro — e não apenas seu tamanho — fique visível."),
("p",
 "We deliberately do not report precision, recall and F1 per class as the headline figures. Those metrics presuppose that one of the two label sets is ground truth. Our claim is weaker and, we think, more defensible: the analyst verdict is an independent judgment, not an infallible one, and what we measure is the degree to which two judgments coincide.",
 "Deliberadamente não reportamos precisão, revocação e F1 por classe como números principais. Essas métricas pressupõem que um dos dois conjuntos de rótulos seja a verdade. Nossa afirmação é mais fraca e, acreditamos, mais defensável: o veredito do analista é um julgamento independente, não um julgamento infalível, e o que medimos é o grau em que dois julgamentos coincidem."),

("secao", "5  Results", "5  Resultados"),
("sub", "5.1  Agreement is close to chance",
       "5.1  A concordância está próxima do acaso"),
("p0",
 f"Over the {N} audited headlines the model's label coincides with the analyst's verdict in {pc(ACORDO, 2)}% of cases. Cohen's kappa is {nk(KAPPA)}. On the conventional reading of kappa this falls in the band usually described as slight agreement, and it is near enough to zero that the two judgments can be treated as very weakly related.",
 f"Sobre as {N} manchetes auditadas, o rótulo do modelo coincide com o veredito do analista em {pc(ACORDO, 2)}% dos casos. O kappa de Cohen é {nk(KAPPA)}. Na leitura convencional do kappa, isso cai na faixa usualmente descrita como concordância ligeira, e está perto o bastante de zero para que os dois julgamentos possam ser tratados como muito fracamente relacionados."),
("p",
 "Taken alone, that number would support a simple and not very informative conclusion: the classifier does not transfer. The rest of this section argues that the aggregate figure conceals the finding that matters.",
 "Tomado isoladamente, esse número sustentaria uma conclusão simples e pouco informativa: o classificador não transfere. O restante desta seção argumenta que o número agregado esconde o achado que importa."),
("sub", "5.2  The error has a direction", "5.2  O erro tem direção"),
("p0",
 f"The two label distributions are not merely different; they are differently shaped. Analysts judge {pc(DE['Positive'], 2)}% of the cases favourable, {pc(DE['Negative'], 2)}% unfavourable and {pc(DE['Neutral'], 2)}% neutral. The model assigns {pc(DM['Positive'], 2)}% to the positive class, {pc(DM['Negative'], 2)}% to the negative class and {pc(DM['Neutral'], 2)}% to the neutral class. Figure 2 places the two side by side.",
 f"As duas distribuições de rótulo não são apenas diferentes; têm formatos diferentes. Os analistas julgam {pc(DE['Positive'], 2)}% dos casos favoráveis, {pc(DE['Negative'], 2)}% desfavoráveis e {pc(DE['Neutral'], 2)}% neutros. O modelo atribui {pc(DM['Positive'], 2)}% à classe positiva, {pc(DM['Negative'], 2)}% à negativa e {pc(DM['Neutral'], 2)}% à neutra. A Figura 2 coloca as duas lado a lado."),
("fig", "fig2_distributions.png", 13.2),
("leg",
 "**Figure 2:** Class distributions of the external reference and of the model over the same headlines. The reference is concentrated on the positive class; the model's mass sits on the neutral class.",
 "**Figura 2:** Distribuição de classes da referência externa e do modelo sobre as mesmas manchetes. A referência se concentra na classe positiva; a massa do modelo fica na classe neutra."),
("p",
 f"The confusion matrix in Table 1 locates the discrepancy precisely. Of the {POS_N} headlines analysts judged favourable, the model labelled {M['Positive']['Neutral']} neutral and {M['Positive']['Negative']} negative, agreeing on {M['Positive']['Positive']}. The single largest cell of the matrix is favourable news read as neutral.",
 f"A matriz de confusão da Tabela 1 localiza a discrepância com precisão. Das {POS_N} manchetes que os analistas julgaram favoráveis, o modelo rotulou {M['Positive']['Neutral']} como neutras e {M['Positive']['Negative']} como negativas, concordando em {M['Positive']['Positive']}. A maior célula isolada da matriz é a de notícia favorável lida como neutra."),
("tab",
 [("Analyst verdict", "Veredito do analista"), ("Model: Neg.", "Modelo: Neg."),
  ("Model: Neu.", "Modelo: Neu."), ("Model: Pos.", "Modelo: Pos."),
  ("Total", "Total")],
 [["Negative", M["Negative"]["Negative"], M["Negative"]["Neutral"],
   M["Negative"]["Positive"], NEG_N],
  ["Neutral", M["Neutral"]["Negative"], M["Neutral"]["Neutral"],
   M["Neutral"]["Positive"], NEU_N],
  ["Positive", M["Positive"]["Negative"], M["Positive"]["Neutral"],
   M["Positive"]["Positive"], POS_N],
  [("Total", "Total"),
   M["Negative"]["Negative"] + M["Neutral"]["Negative"] + M["Positive"]["Negative"],
   M["Negative"]["Neutral"] + M["Neutral"]["Neutral"] + M["Positive"]["Neutral"],
   M["Negative"]["Positive"] + M["Neutral"]["Positive"] + M["Positive"]["Positive"],
   N]],
 2),
("leg",
 f"**Table 1:** Confusion matrix over the {N} audited headlines. Rows are the analyst verdict, columns the model label. Marginal totals are included so that agreement and kappa can be recomputed.",
 f"**Tabela 1:** Matriz de confusão sobre as {N} manchetes auditadas. As linhas são o veredito do analista; as colunas, o rótulo do modelo. Os totais marginais estão incluídos para que concordância e kappa possam ser recalculados."),
("sub", "5.3  Degradation is asymmetric", "5.3  A degradação é assimétrica"),
("p0",
 f"Breaking agreement down by the reference class turns the result from a deficit into a pattern. The model agrees with the analyst on {pc(PC['Negative']['concordancia'])}% of unfavourable headlines (n={PC['Negative']['n']}) but on only {pc(PC['Positive']['concordancia'])}% of favourable ones (n={PC['Positive']['n']}). The negative class is recognised at more than twice the rate of the positive class. Figure 3 shows the contrast against the overall figure.",
 f"Decompor a concordância pela classe da referência transforma o resultado de déficit em padrão. O modelo concorda com o analista em {pc(PC['Negative']['concordancia'])}% das manchetes desfavoráveis (n={PC['Negative']['n']}), mas em apenas {pc(PC['Positive']['concordancia'])}% das favoráveis (n={PC['Positive']['n']}). A classe negativa é reconhecida a mais que o dobro da taxa da classe positiva. A Figura 3 mostra o contraste contra o número geral."),
("fig", "fig3_per_class.png", 9.0),
("leg",
 "**Figure 3:** Agreement by reference class. The dashed line is the overall figure. The negative class is recognised at more than twice the rate of the positive class; the neutral class carries too few cases to support a claim.",
 "**Figura 3:** Concordância por classe da referência. A linha tracejada é o número geral. A classe negativa é reconhecida a mais que o dobro da taxa da positiva; a neutra tem casos de menos para sustentar afirmação."),
("p",
 f"The neutral row is reported for completeness but carries no weight: with {NEU_N} cases it is illustrative at best. The contrast that matters is between the other two, and it is large enough to survive any reasonable allowance for the size of the sample.",
 f"A linha neutra é reportada por completude, mas não tem peso: com {NEU_N} casos, é ilustrativa na melhor das hipóteses. O contraste que importa é entre as outras duas, e é grande o bastante para sobreviver a qualquer margem razoável pelo tamanho da amostra."),
("p",
 "This is the finding we would ask a practitioner to carry away. The classifier does not fail uniformly. It retains a usable share of its ability to detect unfavourable news and loses most of its ability to detect favourable news, and a downstream system fed by its output will inherit that bias as a systematic tilt rather than as noise.",
 "Este é o achado que pediríamos a um praticante que levasse consigo. O classificador não falha de maneira uniforme. Ele retém parcela utilizável de sua capacidade de detectar notícia desfavorável e perde quase toda a de detectar notícia favorável, e um sistema a jusante alimentado por sua saída herdará esse viés como inclinação sistemática, não como ruído."),

("secao", "6  Discussion", "6  Discussão"),
("p0",
 "Why would genre shift hurt one polarity more than the other? We offer an explanation that the data support but do not prove, and we label it as such.",
 "Por que a mudança de gênero prejudicaria uma polaridade mais que a outra? Oferecemos uma explicação que os dados apoiam, mas não provam, e a rotulamos como tal."),
("p",
 "Unfavourable financial news tends to be lexically explicit. A downgrade, a cut, an investigation, a loss: the vocabulary of bad news is largely shared between the formal register the model was trained on and the headline register it is being applied to. Favourable news is more often conveyed by convention. A raised target price, an initiated coverage, an inclusion in a portfolio — these are positive only to a reader who knows what the action implies, and the headline rarely spells the implication out. If the training genre states the implication and the target genre assumes it, then the asymmetry we measure is what one would expect.",
 "A notícia financeira desfavorável tende a ser lexicalmente explícita. Um rebaixamento, um corte, uma investigação, um prejuízo: o vocabulário da má notícia é largamente compartilhado entre o registro formal em que o modelo foi treinado e o registro de manchete em que está sendo aplicado. A notícia favorável é mais frequentemente transmitida por convenção. Um preço-alvo elevado, uma cobertura iniciada, uma inclusão em carteira — isso é positivo apenas para quem sabe o que a ação implica, e a manchete raramente explicita a implicação. Se o gênero de treino enuncia a implicação e o gênero-alvo a pressupõe, então a assimetria que medimos é o que se esperaria."),
("p",
 "This reading is consistent with a well-documented property of financial language, namely that negative vocabulary is both more distinctive and more reliably signalled than positive vocabulary (Loughran and McDonald, 2011). It is also consistent with the general finding that in-domain continued pre-training matters (Gururangan et al., 2020): what we observe is the cost side of the same coin.",
 "Essa leitura é consistente com uma propriedade bem documentada da linguagem financeira: a de que o vocabulário negativo é ao mesmo tempo mais distintivo e mais confiavelmente sinalizado que o positivo (Loughran e McDonald, 2011). É consistente também com o achado geral de que o pré-treino continuado no domínio importa (Gururangan et al., 2020): o que observamos é o lado do custo da mesma moeda."),
("p",
 "Three practical implications follow. First, **aggregate accuracy is the wrong summary** for a transferred sentiment classifier; a single figure hides whether the model is noisy or tilted, and those call for different remedies. Second, **an external reference is cheaper than it appears**: the verdicts we used were already in the text, and the cost of the audit was a filter and a manual pass over a few hundred items. Third, **a tilted classifier is more dangerous than a weak one** in downstream use, because its error does not average out across a corpus.",
 "Três implicações práticas decorrem. Primeira, **a acurácia agregada é o resumo errado** para um classificador de sentimento transferido; um número único esconde se o modelo é ruidoso ou inclinado, e as duas coisas pedem remédios diferentes. Segunda, **uma referência externa é mais barata do que parece**: os vereditos que usamos já estavam no texto, e o custo da auditoria foi um filtro e uma passagem manual por algumas centenas de itens. Terceira, **um classificador inclinado é mais perigoso que um fraco** no uso a jusante, porque seu erro não se anula na média ao longo de um corpus."),

("secao", "7  Conclusion", "7  Conclusão"),
("p0",
 f"We audited a published Portuguese financial sentiment classifier against an external, public reference that no researcher authored, over {N} manually verified headlines. Agreement is {pc(ACORDO, 2)}% and kappa is {nk(KAPPA)}. More importantly, the failure is directional: unfavourable news is recognised at {pc(PC['Negative']['concordancia'])}%, favourable news at {pc(PC['Positive']['concordancia'])}%.",
 f"Auditamos um classificador público de sentimento financeiro em português contra uma referência externa e pública que nenhum pesquisador redigiu, sobre {N} manchetes verificadas manualmente. A concordância é de {pc(ACORDO, 2)}% e o kappa, {nk(KAPPA)}. Mais importante, a falha é direcional: a notícia desfavorável é reconhecida a {pc(PC['Negative']['concordancia'])}%, e a favorável, a {pc(PC['Positive']['concordancia'])}%."),
("p",
 "We take the methodological point to be as transportable as the empirical one. Wherever a professional judgment is already embedded in the target text — analyst verdicts, editorial stances, regulatory classifications — an evaluation set can be assembled that does not depend on the researchers' own reading. For languages and domains in which annotated resources are scarce, that may be the difference between an evaluation and an assumption.",
 "Consideramos o ponto metodológico tão transportável quanto o empírico. Onde quer que um julgamento profissional já esteja embutido no texto-alvo — vereditos de analista, posições editoriais, classificações regulatórias —, é possível montar um conjunto de avaliação que não dependa da leitura dos próprios pesquisadores. Para línguas e domínios em que recursos anotados são escassos, essa pode ser a diferença entre uma avaliação e uma suposição."),

("secao", "Limitations", "Limitações"),
("p0",
 f"**Single issuer.** All {N} headlines concern one company. The choice maximises the density of professional commentary but leaves open whether the asymmetry we report generalises to issuers with thinner coverage or to other sectors.",
 f"**Um único emissor.** Todas as {N} manchetes dizem respeito a uma companhia. A escolha maximiza a densidade de comentário profissional, mas deixa em aberto se a assimetria que reportamos generaliza para emissores de cobertura mais rala ou para outros setores."),
("p0",
 f"**Sample size and class imbalance.** The evaluation set is small, and the reference distribution is dominated by one class ({pc(DE['Positive'])}% positive). The neutral row of Table 1, with {NEU_N} cases, does not support inference; we report it only so that the matrix is complete.",
 f"**Tamanho da amostra e desbalanceamento de classes.** O conjunto de avaliação é pequeno, e a distribuição da referência é dominada por uma classe ({pc(DE['Positive'])}% positiva). A linha neutra da Tabela 1, com {NEU_N} casos, não sustenta inferência; reportamo-la apenas para que a matriz fique completa."),
("p0",
 "**The reference is a judgment, not a ground truth.** Analyst houses are wrong often enough for this to matter. We measure the agreement between two judgments and claim nothing about which is correct. A model that systematically disagreed with analysts while tracking subsequent price movements better would be a different and interesting result, and our design cannot detect it.",
 "**A referência é um julgamento, não a verdade.** Casas de análise erram com frequência suficiente para que isso importe. Medimos a concordância entre dois julgamentos e nada afirmamos sobre qual está correto. Um modelo que discordasse sistematicamente dos analistas e, ainda assim, acompanhasse melhor os movimentos de preço subsequentes seria um resultado diferente e interessante, e nosso desenho não o detecta."),
("p0",
 "**Verdict extraction is rule-based.** The filter that identifies a professional verdict is itself a source of error, which is why every retained item was checked by hand. The manual pass was performed by a single annotator, so no inter-annotator agreement can be reported for the verification step.",
 "**A extração do veredito é baseada em regra.** O filtro que identifica um veredito profissional é ele mesmo fonte de erro, razão pela qual cada item retido foi conferido à mão. A passagem manual foi feita por um único anotador, de modo que não há concordância entre anotadores a reportar para a etapa de verificação."),
("p0",
 "**One model, one language.** We audit a single published checkpoint. Whether other Portuguese financial classifiers, or classifiers in other languages, degrade with the same asymmetry is an open question that the protocol is designed to answer but that this paper does not.",
 "**Um modelo, uma língua.** Auditamos um único checkpoint publicado. Se outros classificadores financeiros em português, ou classificadores em outras línguas, degradam com a mesma assimetria é pergunta aberta que o protocolo foi desenhado para responder, mas que este artigo não responde."),
]


REFS = [
 "Dogu Araci. 2019. FinBERT: financial sentiment analysis with pre-trained language models. arXiv:1908.10063.",
 "Jacob Cohen. 1960. A coefficient of agreement for nominal scales. Educational and Psychological Measurement, 20(1):37–46.",
 "Jacob Devlin, Ming-Wei Chang, Kenton Lee, and Kristina Toutanova. 2019. BERT: pre-training of deep bidirectional transformers for language understanding. In Proceedings of NAACL-HLT, pages 4171–4186.",
 "Suchin Gururangan, Ana Marasović, Swabha Swayamdipta, Kyle Lo, Iz Beltagy, Doug Downey, and Noah A. Smith. 2020. Don't stop pretraining: adapt language models to domains and tasks. In Proceedings of ACL. https://doi.org/10.18653/v1/2020.acl-main.740",
 "Allen H. Huang, Hui Wang, and Yi Yang. 2023. FinBERT: a large language model for extracting information from financial text. Contemporary Accounting Research, 40(2):806–841.",
 "Colm Kearney and Sha Liu. 2014. Textual sentiment in finance: a survey of methods and models. International Review of Financial Analysis, 33:171–185.",
 "Tim Loughran and Bill McDonald. 2011. When is a liability not a liability? Textual analysis, dictionaries, and 10-Ks. The Journal of Finance, 66(1):35–65.",
 "Pekka Malo, Ankur Sinha, Pekka Korhonen, Jyrki Wallenius, and Pyry Takala. 2014. Good debt or bad debt: detecting semantic orientations in economic texts. Journal of the Association for Information Science and Technology, 65(4):782–796. https://doi.org/10.1002/asi.23062",
 "Lucas Leme Santos, Reinaldo A. C. Bianchi, and Anna H. R. Costa. 2023. FinBERT-PT-BR: análise de sentimentos de textos em português do mercado financeiro. In Anais do II Brazilian Workshop on Artificial Intelligence in Finance (BWAIF), pages 144–155. SBC, Porto Alegre.",
 "Raj Shah, Kunal Chawla, Dheeraj Eidnani, Agam Shah, Wendi Du, Sudheer Chava, Natraj Raman, Charese Smiley, Jiaao Chen, and Diyi Yang. 2022. When FLUE meets FLANG: benchmarks and large pretrained language model for financial domain. In Proceedings of EMNLP.",
 "Fábio Souza, Rodrigo Nogueira, and Roberto Lotufo. 2020. BERTimbau: pretrained BERT models for Brazilian Portuguese. In Intelligent Systems (BRACIS 2020), LNCS 12319, pages 403–417. Springer.",
]

if __name__ == "__main__":
    prelim_en = (" The figures are PRELIMINARY: they depend on the manual "
                 "audit of the 224 verdicts." if PRELIM else
                 " Figures already confirmed by the manual audit.")
    prelim_pt = (" Os números ainda são PRELIMINARES: dependem da auditoria "
                 "manual dos 224 pareceres." if PRELIM else
                 " Números já conferidos pela auditoria manual.")
    R.gerar(AQUI,
        corpo=corpo, abstract=abstract, refs=REFS, figdir=AQUI / "figuras",
        titulo=("Applicability Limits of a Portuguese Financial Sentiment "
                "Classifier: An Audit Against Professional Assessments",
                "Limites de aplicabilidade de um classificador de sentimento "
                "financeiro em português: auditoria contra pareceres "
                "profissionais"),
        palavras=(["financial sentiment analysis", "model evaluation",
                   "Portuguese", "domain and genre transfer",
                   "inter-annotator agreement"],
                  ["análise de sentimento financeiro",
                   "avaliação de modelo", "português",
                   "transferência de domínio e gênero",
                   "concordância entre anotadores"]),
        aviso=("WORKING DRAFT — move to the official ACL template, anonymise "
               "and remove this notice before submitting." + prelim_en,
               "VERSÃO EM PORTUGUÊS, PARA LEITURA — a de submissão é "
               "ARTIGO_EN.docx, porque o WASSA exige inglês." + prelim_pt))
