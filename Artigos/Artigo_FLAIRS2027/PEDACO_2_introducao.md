# Pedaço 2 — *Abstract* e *Introduction*

**Estado:** escrito e gerado em `overleaf_en/main.tex` e `overleaf_pt/main.tex`. Aguarda a sua revisão e a
passagem de humanização antes de ir aos orientadores.

**Tamanho medido:** *Abstract* 179 palavras; *Introduction* 738 palavras, o
que dá **0,74 de página** em duas colunas — dentro do orçamento de 0,75
previsto no plano. Conferência: `confere_tex.py` no diretório temporário da
sessão; as nove citações do texto resolvem contra o `references.bib`, os
ambientes estão balanceados e nem `natbib` nem `hyperref` entram no preâmbulo.

---

## 1  O que os três PDFs ensinaram

Li os três. O TradeWise é o molde, e a leitura rendeu mais do que estrutura.

### A estrutura do TradeWise (6 páginas, o nosso alvo)

| Seção, verbatim | Palavras |
|---|---|
| *Abstract* | 139 |
| *Introduction* | 588 |
| *Our Approach—Context Modeling* | — |
| *Research Motivation* | 327 |
| *Research Gap* | 340 |
| *Our Research Approach* | 54 |
| *Importance of Our Study* | 2.086 |
| *Our Implementation* (+ 5 subseções) | — |
| *Results* | 538 |
| *Our Future Work* | — |
| *Conclusion* | 215 |
| *References* | ~20 entradas |

Cinco figuras, **zero tabelas**. Seções **sem numeração**, como o template
obriga. Citações em autor-ano: `(Carter 2021)`, `(Davis, Lee, Thompson 2022)`.
Autores **identificados** — é a versão dos anais, não a submetida; o
duplo-cego vale só na submissão.

### Cinco lições que incorporei

1. **Primeira pessoa do plural, assertiva.** "Our study", "We". Nada de "foi
   observado que". Isso combina com a nossa regra de texto humanizado.
2. **A lacuna de pesquisa é seção própria** no TradeWise (*Research Gap*).
   Não copiei a seção, mas pus a lacuna no **terceiro parágrafo** da
   *Introduction*, que é onde ela tem mais força.
3. **Parágrafo de roteiro no fim da introdução.** O TradeWise tem um
   ("Next, we define... Then... Finally..."). Incluí o nosso.
4. **As contribuições vêm declaradas.** Eles fazem inline ("two-fold: 1...;
   2..."); usei lista, que é mais claro e o template suporta.
5. **Citar o próprio evento.** Cito o TradeWise na abertura, como trabalho
   anterior da FLAIRS que reporta ganho. É honesto e é politicamente hábil.

### E uma lição que decidi *não* copiar

O *abstract* do TradeWise tem **139 palavras e nenhum número** — só
afirmações qualitativas ("contributes positively", "significant
enhancements"). O nosso tem os quatro números de destaque. Mantive os números
de propósito: o nosso diferencial é o rigor, e abrir mão dele para imitar o
molde seria trocar força por semelhança.

Vale registrar o que a leitura revelou sobre o patamar: no TradeWise, "p-value"
aparece **uma vez** em seis páginas, não há tabela e não há teste de
significância no sentido estrito. **O nosso artigo será consideravelmente mais
rigoroso que o artigo mais próximo já publicado no evento.** Isso é uma boa
notícia para as nossas chances.

### Sobre a trilha

Você viu "Main Track" no portal, e isso é a melhor evidência que temos —
**o PDF não nomeia a trilha** (confirmei: a folha de abertura só traz título,
autores, filiação e o aviso de *copyright* de 2025). A informação fica na
página do artigo no portal, que recusa cliente automatizado. Então: registro
a trilha como **Main Track, pela sua leitura do site**, e não consigo
confirmar por fonte independente.

Isso **não muda** a recomendação de levar a HYDRA aos orientadores como
primeira opção, pela razão já registrada no plano: a trilha de 2025 que
hospedaria um artigo assim (*Neural Networks and Data Mining*) foi extinta, e
a *Uncertain Reasoning* de 2025 é a que virou HYDRA. Mas a trilha geral é uma
segunda opção legítima, e agora com precedente conhecido.

---

## 2  *Abstract* (179 palavras)

> News sentiment is widely reported to improve equity return prediction, yet
> such gains rarely survive out-of-sample replication. We ask whether the
> limitation lies in the sentiment model or in the target itself. From a
> corpus of 205,697 Brazilian financial news items we extract sentiment with
> a Portuguese financial transformer, fuse it with lagged price features, and
> predict next-day direction of PETR4 using an RBF support vector machine and
> gradient boosting. Direction does not beat the majority class over 653 test
> sessions (51.45% against 53.14%, binomial *p* = 0.24). We then apply a
> *label-ceiling test*: the transformer's labels are replaced by human
> annotations from a 300-item gold set. Direction stays at the base rate
> (50.91% against 52.8%, *p* = 0.88), while the same substitution does shift
> next-day volatility (ratio 1.20, *p* = 0.10). Model capacity is therefore
> not the binding constraint on direction. For volatility, a
> quantile-regression ensemble with inverse-error weights raises out-of-sample
> *R*² by 10.9% over a HAR baseline, against 3.8% with uniform weights. The
> gain comes from the ensemble architecture and the choice of target, not from
> the text.

---

## 3  *Introduction* — inglês e português, parágrafo a parágrafo

Deixei lado a lado para você revisar o sentido, não só a forma.

### Parágrafo 1 — a promessa, e por que ela atrai

> Financial news is an appealing input for asset forecasting. Text arrives
> continuously, it is inexpensive to collect, and it plausibly carries
> information that prices have not yet absorbed. The literature reflects that
> appeal with striking figures. Mood extracted from large-scale social media
> has been reported to predict the daily direction of the Dow Jones
> Industrial Average with 86.7% accuracy (Bollen, Mao, and Zeng 2011), and a
> system built on financial news articles reported 71.18% directional accuracy
> together with a simulated trading return above that of the S&P 500
> (Schumaker and Chen 2009). Work in this venue continues along the same line:
> enriching historical price features with sentiment scores and
> political-climate indices improved precision and F1 across four classifiers
> (Masterson and Marpaung 2025).

*A notícia financeira é um insumo atraente para a previsão de ativos. O texto
chega continuamente, é barato de coletar e plausivelmente carrega informação
que os preços ainda não absorveram. A literatura reflete essa atração com
números impressionantes. Relatou-se que o humor extraído de mídias sociais em
larga escala prevê a direção diária do Dow Jones com 86,7% de acurácia
(Bollen, Mao e Zeng 2011), e um sistema construído sobre notícias financeiras
reportou 71,18% de acurácia direcional, com retorno simulado de negociação
acima do S&P 500 (Schumaker e Chen 2009). Trabalho neste mesmo evento segue a
mesma linha: enriquecer atributos históricos de preço com escores de
sentimento e índices de clima político melhorou a precisão e o F1 em quatro
classificadores (Masterson e Marpaung 2025).*

### Parágrafo 2 — a tensão

> Such figures sit uncomfortably beside the efficient-market argument that
> publicly available information should already be impounded in prices (Fama
> 1970; Malkiel 2003). They also tend not to survive a change of setting.
> Reported gains often rest on short evaluation windows, on a single asset or
> index, and on a reference point of 50% rather than the majority-class rate
> that a constant predictor already achieves — a distinction that matters
> whenever the target is even mildly unbalanced, because a model can beat
> chance and still lose to the trivial rule of always predicting the more
> frequent class.

*Tais números convivem desconfortavelmente com o argumento da eficiência de
mercado, de que a informação publicamente disponível já deveria estar
incorporada aos preços (Fama 1970; Malkiel 2003). E tendem a não sobreviver a
uma troca de cenário. Os ganhos relatados apoiam-se com frequência em janelas
curtas de avaliação, num único ativo ou índice, e num ponto de referência de
50% em lugar da taxa da classe majoritária que um preditor constante já
alcança — distinção que importa sempre que o alvo é minimamente
desbalanceado, porque um modelo pode superar o acaso e ainda assim perder para
a regra trivial de apostar sempre na classe mais frequente.*

> **Nota para a revisão:** este parágrafo é o que sustenta o artigo inteiro, e
> é também o mais delicado, porque critica o padrão de medição do campo —
> inclusive, implicitamente, o do artigo que citamos no parágrafo anterior.
> Escrevi a crítica no plural impessoal ("reported gains often rest on") e não
> atribuí a falha a nenhum trabalho em particular. Isso é deliberado: é a
> forma de fazer o ponto sem acusar um autor que pode estar na banca de
> revisores.

### Parágrafo 3 — a lacuna

> When a sentiment feature fails to help, the field's reflex is to improve the
> feature. Domain-specific encoders are pre-trained, fine-tuned and distilled,
> and for Portuguese this has produced both a general-purpose encoder (Souza,
> Nogueira, and Lotufo 2020) and a financial one (Santos, Bianchi, and Costa
> 2023). That reflex presumes a diagnosis that is almost never tested: that
> the limitation lies in the sentiment model rather than in the target. The
> two explanations have opposite consequences. If the model is weak, a better
> encoder is worth building. If the target is not learnable from the available
> information, no encoder will help, and the effort is misdirected. We are not
> aware of work in news-driven asset forecasting that separates them
> empirically.

*Quando um atributo de sentimento não ajuda, o reflexo do campo é melhorar o
atributo. Codificadores de domínio são pré-treinados, ajustados e destilados,
e para o português isso produziu tanto um codificador de propósito geral
(Souza, Nogueira e Lotufo 2020) quanto um financeiro (Santos, Bianchi e Costa
2023). Esse reflexo pressupõe um diagnóstico que quase nunca é testado: que a
limitação está no modelo de sentimento, e não no alvo. As duas explicações têm
consequências opostas. Se o modelo é fraco, vale construir um codificador
melhor. Se o alvo não é aprendível a partir da informação disponível, nenhum
codificador ajudará, e o esforço está mal dirigido. Não temos conhecimento de
trabalho em previsão de ativos a partir de notícias que as separe
empiricamente.*

### Parágrafo 4 — o que fazemos

> This paper separates them with a deliberately simple device. We build a
> conventional pipeline — a Portuguese financial transformer that labels each
> news item, a daily sentiment index, early fusion with lagged price features,
> and two supervised learners — and evaluate it on the preferred shares of
> Petrobras, a Brazilian state-controlled oil company. The asset is highly
> liquid on the B3 exchange and doubly exposed to news: to the international
> oil market and to domestic politics, which makes it a demanding rather than
> a convenient case. Then we replace the transformer's labels with human
> annotations over a gold set and repeat the prediction. If the prediction does
> not change, the transformer was not the constraint. Applied to two targets,
> the device does more than diagnose a failure: it locates the signal.
> Direction remains at its base rate under human labels, whereas next-day
> volatility moves. We follow that result to where the information appears to
> be, and show that a quantile-regression ensemble (Koenker and Bassett 1978)
> with inverse-error weights improves volatility forecasts over the
> heterogeneous autoregressive baseline (Corsi 2009) by a margin that uniform
> weighting does not reproduce.

*Este artigo as separa com um dispositivo deliberadamente simples. Construímos
uma pipeline convencional — um transformer financeiro em português que rotula
cada notícia, um índice diário de sentimento, fusão precoce com atributos de
preço defasados e dois aprendizes supervisionados — e a avaliamos nas ações
preferenciais da Petrobras, empresa petrolífera brasileira sob controle
estatal. O ativo é de elevada liquidez na B3 e duplamente exposto a notícias:
ao mercado internacional de petróleo e à política doméstica, o que o torna um
caso exigente, e não conveniente. Em seguida substituímos os rótulos do
transformer por anotações humanas sobre um conjunto-ouro e repetimos a
previsão. Se a previsão não muda, o transformer não era a restrição. Aplicado
a dois alvos, o dispositivo faz mais do que diagnosticar uma falha: ele
localiza o sinal. A direção permanece na sua taxa de base sob rótulos humanos,
enquanto a volatilidade do dia seguinte se move. Seguimos esse resultado até
onde a informação parece estar, e mostramos que um comitê de regressões
quantílicas (Koenker e Bassett 1978) com pesos inversamente proporcionais ao
erro melhora a previsão de volatilidade sobre a linha de base autorregressiva
heterogênea (Corsi 2009) por uma margem que a ponderação uniforme não
reproduz.*

### As três contribuições e o roteiro

Estão no `main.tex` em `itemize`, com o texto aprovado no pedaço 1, seguidas
do parágrafo de roteiro que anuncia a ordem das seções.

---

## 4  Três escolhas que quero que você confirme

1. **Nomeamos a Petrobras.** O *abstract* e a introdução dizem "PETR4" e
   "Petrobras". Isso não fere o duplo-cego — identifica o dado, não o autor.
   Mas convém você confirmar que está confortável.

2. **Os números ficam no *abstract*.** Contra o costume do molde. Minha
   recomendação é manter, pela razão da seção 1.

3. **Corrigi uma afirmação minha.** Eu havia escrito que a PETR4 é "the most
   actively traded stock on the B3". A dissertação sustenta "elevada
   liquidez", não primeiro lugar, e eu não tinha arquivo que provasse o
   superlativo — então troquei por "highly liquid", e aproveitei para pôr a
   dupla exposição, que é justificativa melhor. Se existir fonte para o
   superlativo, podemos voltar atrás.

---

## 5  O que entra no pedaço 3

*Related Work* e *Data*, conforme o plano — incluindo a tabela que reconcilia
as três amostras de avaliação (653, 491 e 795 pregões de teste), que é a
lição aprendida da revisão da dissertação.

Três entradas já estão no `references.bib` e ainda não são citadas, à espera
dessas seções: `bodilsen2025`, `hansen2005` e `parkinson1980`.

---

*Preparado em 10/12/2026.*
