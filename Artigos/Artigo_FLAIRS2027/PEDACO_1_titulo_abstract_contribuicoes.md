# Pedaço 1 — título, *abstract* e as três contribuições

> **AVISO — 11/12/2026.** O *abstract* e as contribuições citados neste
> documento **foram substituídos**. O texto atual está em `ARTIGO_PT.docx` e
> `ARTIGO_EN.docx`, e o que mudou está explicado em
> `PEDACO_2_introducao.md` — em resumo: abertura contextual em vez de
> afirmação sobre a literatura, cada número alto atribuído a um autor
> nomeado, e o rótulo declarado pela própria companhia emissora (CVM)
> incorporado como terceiro degrau do teste de teto. Este documento fica
> como registro da primeira entrega.

**Para:** Prof. Dr. Julio Cesar Nievola e Prof. Dr. Emerson Cabrera Paraiso
**Artigo:** *full paper* para o FLAIRS-40 (24–27/05/2027, St. Pete Beach, FL)
**Prazos:** resumo no EasyChair até **22/01/2027** (obrigatório); artigo até 01/02/2027

Este é o primeiro pedaço submetido à aprovação. Nada mais é escrito antes de
ele estar fechado, porque título, *abstract* e contribuições determinam o
resto das seis páginas.

---

## 1  Título

**Proposta principal:**

> **Where Machine Learning Helps in News-Driven Asset Forecasting:
> A Label-Ceiling Test for Direction and a Weighted Quantile Ensemble
> for Volatility**

Em português, para leitura: *Onde o aprendizado de máquina ajuda na previsão
de ativos a partir de notícias: um teste de teto de rótulo para a direção e um
comitê quantílico ponderado para a volatilidade.*

Nomeia as duas contribuições de método no próprio título, que é o que o
revisor da FLAIRS procura ao triar. Cobre os dois alvos pedidos.

**Alternativas, se preferirem:**

- *Direction Has a Ceiling, Volatility Has a Gain: Machine Learning on
  Financial News for a Brazilian Equity* — mais memorável, menos técnico.
- *Model Capacity Is Not the Constraint: A Label-Ceiling Test for News-Driven
  Direction Forecasting* — mais forte, mas deixa a volatilidade fora do
  título, o que foge do pedido de cobrir os dois alvos.

---

## 2  *Abstract* (184 palavras)

> News sentiment is widely reported to improve equity return prediction, yet
> such gains rarely survive out-of-sample replication. We ask whether the
> limitation lies in the sentiment model or in the target itself. From a corpus
> of 205,697 Brazilian financial news items we extract sentiment with a
> Portuguese financial transformer, fuse it with lagged price features, and
> predict next-day direction of PETR4 using an RBF support vector machine and
> gradient boosting. Direction does not beat the majority class over 653 test
> sessions (51.45% against 53.14%, binomial *p* = 0.24). We then apply a
> **label-ceiling test**: the transformer's labels are replaced by human
> annotations from a 300-item gold set. Direction stays at the base rate
> (50.91% against 52.8%, *p* = 0.88), while the same substitution does shift
> next-day volatility (ratio 1.20, *p* = 0.10). Model capacity is therefore not
> the binding constraint on direction. For volatility, a quantile-regression
> ensemble with inverse-error weights raises out-of-sample *R*² by 10.9% over a
> HAR baseline, against 3.8% with uniform weights. The gain comes from the
> ensemble architecture and the choice of target, not from the text.

**Em português, para leitura:**

> Relata-se amplamente que o sentimento de notícias melhora a previsão de
> retorno de ações, mas esses ganhos raramente sobrevivem à replicação fora da
> amostra. Perguntamos se a limitação está no modelo de sentimento ou no
> próprio alvo. De um corpus de 205.697 notícias financeiras brasileiras
> extraímos o sentimento com um *transformer* financeiro em português,
> fundimo-lo com atributos de preço defasados e prevemos a direção do dia
> seguinte do PETR4 com uma máquina de vetores de suporte RBF e com
> *gradient boosting*. A direção não supera a classe majoritária em 653
> pregões de teste (51,45% contra 53,14%, binomial *p* = 0,24). Aplicamos
> então um **teste de teto de rótulo**: os rótulos do *transformer* são
> substituídos por anotações humanas de um conjunto-ouro de 300 itens. A
> direção permanece na taxa de base (50,91% contra 52,8%, *p* = 0,88),
> enquanto a mesma substituição **move** a volatilidade do dia seguinte
> (razão 1,20, *p* = 0,10). A capacidade do modelo não é, portanto, a
> restrição que limita a direção. Para a volatilidade, um comitê de regressões
> quantílicas com pesos inversamente proporcionais ao erro eleva o *R*² fora
> da amostra em 10,9% sobre uma linha de base HAR, contra 3,8% com pesos
> iguais. O ganho vem da arquitetura do comitê e da escolha do alvo, não do
> texto.

---

## 3  As três contribuições

Vão no fim da *Introduction*, em lista, como manda o costume do evento.

**1. O teste de teto de rótulo.** Um diagnóstico que separa duas explicações
que a literatura costuma confundir: *o modelo é fraco* e *o alvo não é
aprendível*. Substitui-se o rótulo produzido pelo modelo pelo rótulo de um
anotador humano e repete-se a previsão. Se o desempenho não muda, o limite não
está no modelo. É barato — troca-se uma coluna — e responde à objeção que
atinge todo resultado negativo em previsão de ativos: *"e se o classificador
fosse melhor?"* Aplicado aqui, localiza o sinal: a direção não se move nem com
o rótulo humano, a volatilidade se move.

**2. O comitê quantílico ponderado.** Um comitê de regressões quantílicas com
pesos inversamente proporcionais ao erro de validação eleva o *R*² fora da
amostra em 10,9% sobre o HAR. Mostramos que a ponderação é o mecanismo, e não
um detalhe: com pesos iguais o ganho cai a 3,8%. É o resultado positivo do
artigo, e é de arquitetura de aprendizado, não de texto.

**3. Uma avaliação completa num ativo de mercado emergente, com o negativo e o
positivo juntos.** Reportamos a cadeia inteira — *transformer*, fusão de
atributos, SVM, *gradient boosting*, HAR e comitê quantílico — sobre o mesmo
ativo, com teste de significância em cada comparação (binomial, McNemar,
Diebold-Mariano) e com uma tabela que reconcilia as três amostras de avaliação
que o estudo usa. O achado agregado é que o atributo de texto não transfere
para a direção, mas a escolha de arquitetura paga na volatilidade.

---

## 4  A decisão que está embutida aqui, e que precisa do aval dos senhores

Os senhores pediram um artigo que **demonstre o uso de algoritmos de IA na
previsão de direção e de volatilidade**. Este pedaço atende ao pedido nos dois
alvos, mas de formas diferentes: na volatilidade, com um ganho medido; na
direção, com um **teto medido**.

A razão é que os dados não sustentam a outra opção. Na base atual, a direção
dá 51,45% contra uma classe majoritária de 53,14%, com binomial *p* = 0,24 e
McNemar *p* = 1,0 — isto é, o modelo não supera a regra trivial de apostar
sempre na alta. Reportar ganho direcional exigiria usar o número de 54,5% da
safra de 2018–2025, que não se reproduz na base estendida e que a própria
dissertação contradiz nas subseções finais do Capítulo 4. Um revisor que
olhasse o intervalo de confiança derrubaria o artigo.

O enquadramento proposto é mais forte do que a alternativa, e não mais fraco:
em vez de uma afirmação frágil sobre a direção, o artigo oferece **uma
medição** do limite da direção — que é justamente o tipo de contribuição
metodológica que uma conferência de IA valoriza, e que não existe na
literatura de sentimento financeiro que levantamos.

**Nenhum experimento novo é necessário.** Todos os números acima já estão
medidos e versionados.

---

## 5  Procedência de cada número

| No *abstract* | Valor | Arquivo |
|---|---|---|
| Tamanho do corpus | 205.697 | `Artigos/Artigo_2_Auditoria_do_Classificador/dados/resultado.json` e `Mestrado_PETR4/acertividade_noticia.json` |
| Pregões de teste da direção | 653 | `Mestrado_PETR4/resultados_significancia_petr4.json` |
| Acurácia com fusão | 51,45% | idem |
| Classe majoritária | 53,14% | idem |
| Binomial | p = 0,2406 | idem |
| McNemar | p = 1,0 | idem |
| Teto, rótulo humano | 50,91% | `Mestrado_PETR4/teto_do_classificador.json` |
| Taxa de base no recorte do teto | 52,8% | idem |
| p do teto | 0,8763 | idem |
| Conjunto-ouro | 300 itens | idem |
| Razão de volatilidade, rótulo humano | 1,2049 (p = 0,0984) | idem |
| Comitê quantílico, R²-OS | +10,92% | `Mestrado_PETR4/resultados_vol_quantilica_petr4.json` |
| Comitê com pesos iguais | +3,76% | idem |

---

*Preparado em 10/12/2026. Plano completo em `PLANEJAMENTO.md`.*
