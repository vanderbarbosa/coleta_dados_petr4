# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O FLAIRS-40 -- fonte unica, quatro saidas
#
#   FLAIRS-40, 24-27/05/2027, St. Pete Beach, Florida. Full paper, 6 paginas
#   sem contar as referencias. Resumo no EasyChair ate 22/01/2027 (portao),
#   artigo ate 31/01/2027.
#
#   SAIDAS (todas regeneradas por este arquivo, nenhuma editada a mao)
#     ARTIGO_EN.docx       leitura e revisao, ingles
#     ARTIGO_PT.docx       leitura e revisao, portugues
#     overleaf_en/main.tex vai para o projeto Overleaf em ingles (submissao)
#     overleaf_pt/main.tex vai para o projeto Overleaf em portugues (leitura)
#
#   TODO NUMERO E LIDO DO JSON EM TEMPO DE GERACAO. Nenhum numero digitado
#   aqui -- se um experimento for refeito, rodar de novo atualiza as quatro
#   saidas de uma vez, nos dois idiomas.
#
#     Mestrado_PETR4/acertividade_noticia.json          tamanho do corpus
#     Mestrado_PETR4/resultados_significancia_petr4.json  direcao e testes
#     Mestrado_PETR4/teto_do_classificador.json         teto do rotulo
#     Mestrado_PETR4/resultados_vol_quantilica_petr4.json  comite quantilico
#
#   A versao PT nao se submete: o FLAIRS exige ingles. Ela serve a leitura
#   dos orientadores e, depois, a dissertacao.
# ==============================================================================
import json
import math
import re
import shutil
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X          # noqa: E402
import _bib as B                  # noqa: E402
import _render_bilingue as R      # noqa: E402
import _render_latex as L         # noqa: E402

# ------------------------------------------------------------------- os dados
DADOS = RAIZ / "Mestrado_PETR4"


def _j(nome):
    return json.loads((DADOS / nome).read_text(encoding="utf-8"))


NOT = _j("acertividade_noticia.json")
SIG = _j("resultados_significancia_petr4.json")
TET = _j("teto_do_classificador.json")
VOL = _j("resultados_vol_quantilica_petr4.json")

# o corpus oficial: o rotulo nao e nosso nem do modelo, e da propria companhia
CVM = RAIZ / "CVM" / "dados"


def _c(nome):
    return json.loads((CVM / nome).read_text(encoding="utf-8"))


FUNIL = _c("funil_de_dados.json")
EVT = _c("estudo_evento_resultado.json")
FOCO = _c("petr4_em_foco.json")
EXT = _c("extremo_combinado.json")

AMO = FUNIL["amostras_de_analise"]["estudo_de_evento_por_data"]
FR_DIR = EVT["direcao"]["[0]"]["Fato Relevante"]
FR_MAG = EVT["magnitude"]["[0,+1]"]["Fato Relevante"]
FRCM = EVT["fr_vs_cm"]
FOCO_AGR = FOCO["blocos"]["estudo_de_evento"]["agregado"]
FOCO_P4 = FOCO["blocos"]["estudo_de_evento"]["petr4"]
EXT_FR = EXT["grupos"]["FATO RELEVANTE + noite de muito texto"]

# o numero de companhias so existe dentro do rotulo do agregado; extrair com
# verificacao, para nao virar numero digitado a mao
_m = re.search(r"(\d+)\s+companhias", FOCO_AGR["rotulo"])
if not _m:
    raise SystemExit("nao achei o numero de companhias em petr4_em_foco.json")
N_COMPANHIAS = int(_m.group(1))

BIB = B.Bib(AQUI / "comum" / "references.bib")

TD_MOD, TD_HUM = TET["direcao"]["Label_Sentimento"], TET["direcao"]["humano"]
TV_MOD, TV_HUM = TET["volatilidade"]["Label_Sentimento"], TET["volatilidade"]["humano"]
R2 = VOL["R2_OS_vs_B0_pct"]
MAE = VOL["MAE"]


# ------------------------------------------------- numeros no idioma corrente
def _sep(s):
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def nu(x, c=2):
    """Numero com c casas."""
    return _sep("%.*f" % (c, x))


def pc(x, c=2):
    """Valor que ja esta em porcentagem."""
    return _sep("%.*f" % (c, x)) + "%"


def fr(x, c=2):
    """Fracao -> porcentagem."""
    return _sep("%.*f" % (c, x * 100)) + "%"


def mil(x):
    return "%s" % ("{:,}".format(x).replace(",", "." if X.IDIOMA == "pt" else ","))


def pp(x, c=2):
    """Um p-valor pronto para o texto.

    Acima de 0,001 sai com casas decimais. Abaixo, sai como potencia de dez
    ARREDONDADA PARA CIMA -- "p < 10^{-52}" para 1,22e-53 -- porque o numero
    exato em notacao cientifica nao se le, e o limite declarado tem de ser
    verdadeiro, nunca mais forte do que o dado permite.
    """
    if x >= 0.001:
        return "p = " + nu(x, c)
    return "p < 10^{%d}" % math.ceil(math.log10(x))


# ---------------------------------------------------------------------- texto
# Titulo escolhido pelo autor em 11/12/2026, entre as tres propostas do
# PEDACO_1, e reescrito por ele em 22/12/2026 ("encontra um teto",
# "revela um ganho"); a versao EN acompanha a PT.
# Nomeia o RESULTADO em vez do metodo, e cobre os dois alvos.
# "||" marca onde quebrar a linha na capa.
TITULO = (
    "Direction Meets a Ceiling, Volatility Reveals a Gain:||"
    "Machine Learning on Financial News for a Brazilian Equity",
    "A direção encontra um teto, a volatilidade revela um ganho:||"
    "aprendizado de máquina sobre notícias financeiras "
    "para um ativo brasileiro",
)

PALAVRAS = (
    ["financial sentiment analysis", "stock direction prediction",
     "volatility forecasting", "quantile regression ensemble",
     "model diagnosis", "emerging markets"],
    ["análise de sentimento financeiro",
     "previsão de direção de ações",
     "previsão de volatilidade",
     "comitê de regressão quantílica",
     "diagnóstico de modelo", "mercados emergentes"],
)


def abstract():
    """Resumo revisado pelo autor em 11/12/2026, com tres correcoes de dado.

    1. A acuracia da fusao e a de `resultados_significancia_petr4.json`
       (51,45%), eleita fonte unica pelo achado G3 do parecer da dissertacao.
       A revisao do autor trazia 52,22%, que e o numero da safra A ainda
       impresso na `tab:resultados_direcao` do Capitulo 4 -- justamente a
       tabela que o G3 manda corrigir.
    2. O p do binomial e contra 50%, nao contra a classe majoritaria. A
       frase separa as duas comparacoes, para o p nao ser lido como teste
       contra 53,14%.
    3. O comite ponderado e o comparador de pesos iguais passam a ser a
       MESMA especificacao (Q1, com sentimento), diferindo so no peso. Antes
       o texto punha 10,92% (Q0, sem sentimento) contra 3,76% (Q1, com), o
       que atribuia ao peso um ganho que em parte era do atributo.

    E duas exigencias do veiculo, de template/formatting-instructions-
    latex.v2.2026.tex, linha 315: "The abstract should be no more than two
    hundred fifty words in length" e, em negrito, "Do not include references
    in your abstract!". Dai o resumo nao citar nada -- a Resolucao CVM 44 e o
    FinBERT-PT-BR entram citados na introducao, onde a regra nao se aplica.

    REESCRITO EM 12/12/2026 pelo parecer do coorientador, Prof. Emerson:
    "precisa deixar mais clara qual e a contribuicao cientifica; tambem pode
    ser um pouco menor; reduza um pouco a quantidade de dados que aparece."
    As tres mudancas, uma por pedido:

    a) CONTRIBUICAO. Ela era implicita, dissolvida entre os resultados. Agora
       ha uma frase que comeca por "Our contribution is", na terceira
       posicao, e que nomeia o protocolo (o teste de teto de rotulo) e o que
       ele permite fazer: separar o limite do modelo do limite da tarefa.
       A conclusao de que a direção nao se distingue do acaso virou
       consequencia dessa contribuicao, e nao o anuncio principal.
    b) TAMANHO. Em ingles, de 238 para 203 palavras na contagem
       estrita, e de 256 para 205 na contagem bruta, que e a do Word.
       A segunda importa: pela contagem bruta o resumo anterior
       ESTOURAVA o limite de 250 do evento, por causa dos p-valores,
       que agora sairam. Medido nos main.tex, o antigo recuperado do
       commit d5a988a.
    c) DADOS. De dezesseis valores para sete. Sairam: a linha de base da
       classe majoritaria, o tamanho do conjunto-ouro, a taxa de acerto do
       anotador humano, os quatro p-valores dos testes de teto e o
       comparador de pesos iguais da quantilica. Nenhum deles sustentava a
       tese do resumo sozinho, e todos reaparecem na secao de resultados.
       Ficaram os dois tamanhos de corpus, os pregoes de teste, a acuracia,
       as duas razoes de magnitude e o ganho de R2.
       Consequencia: a correcao 2 acima deixa de valer para este texto, pois
       nenhum dos dois p-valores da direcao e mais impresso aqui; e a 3
       continua valendo na escolha da chave (Q1_quantil_pesos_sent), ainda
       que o comparador de pesos iguais nao apareca mais.

    CORRIGIDO EM 22/12/2026: a frase "the same labels do shift the
    magnitude" era falsa para o primeiro degrau. Sob o rotulo do proprio
    transformer a razao de volatilidade e 0,965 (p = 0,502), sem efeito;
    sob o humano e 1,20 (p = 0,098), marginal; so a CVM e forte (1,33,
    p < 1e-52). Fonte: teto_do_classificador.json e
    estudo_evento_resultado.json. O resumo agora diz a gradacao, como a
    introducao.

    REVISADO PELO AUTOR EM 22/12/2026, na versao PT; a EN foi traduzida
    dela. Volta o comparador de pesos iguais (3,8%) e volta a classe
    majoritaria (53,14%), contra o pedido c) acima -- decisao do autor.
    Correcao aplicada: os 51,45% sao so do primeiro degrau, e a frase
    agora diz "com os rotulos do Transformer".
    """
    return (
f"""Whoever holds a stock faces two questions: which way the price will move,
and by how much. News is one of the few public inputs plausibly tied to both,
which makes reading it automatically, together with price history,
a natural machine-learning application. Our main contribution is a protocol
for measuring how far this approach gets, a //label-ceiling test//,
in which the sentiment score of a Portuguese financial transformer gives way to
two progressively more independent references: human annotation over a gold
set of headlines, and the materiality declaration filed by the issuing company
itself. This separates a limitation of the model from a limitation intrinsic
to the task. We fuse {mil(NOT['n_noticias'])} press items with
lagged price and risk features to train SVM (RBF kernel) and XGBoost
classifiers on the daily direction of PETR4 (B3), complemented by an event
study over {mil(AMO['total'])} official regulatory filings. Direction remains
indistinguishable from chance under all three sources of label (with the
transformer's labels, {pc(SIG['acc_data_fusion'])} against a majority class of
{pc(SIG['acc_classe_majoritaria'])} over {SIG['n_teste']} out-of-sample
sessions), which places the barrier in the near-efficiency of daily prices,
not in the capacity of the algorithm. Magnitude, in contrast, responds more
clearly as the independence of the label grows: marginally under human
annotation (volatility ratio {nu(TV_HUM['razao'])}) and strongly under the
issuer's declaration (absolute return ratio {nu(FR_MAG['razao'])}). Risk is
therefore the sounder target: a quantile-regression
ensemble with inverse-error weights raises out-of-sample <<R^2>> by
{pc(R2['Q1_quantil_pesos_sent'], 1)} over the linear HAR benchmark, against
only {pc(R2['Q1_pesos_iguais_sent'], 1)} under equal weights.""",

f"""Quem detém uma ação enfrenta duas perguntas: para que lado o preço irá se
mover e em que magnitude. O fluxo noticioso é um dos poucos insumos públicos
plausivelmente ligados a ambas as dimensões, o que torna sua leitura
automática, em conjunto com o histórico de preços, uma aplicação natural de
aprendizado de máquina. Nossa principal contribuição é um protocolo para medir
o alcance real dessa abordagem -- um //teste de teto de rótulo// -- no qual o
escore de sentimento de um Transformer ajustado ao domínio financeiro em
português cede lugar a duas referências progressivamente mais independentes: a
anotação humana de um conjunto-ouro de manchetes e a declaração de
materialidade feita pela própria companhia emissora. Essa estratégia permite
separar o limite do modelo do limite intrínseco da tarefa. Para isso,
avaliamos {mil(NOT['n_noticias'])} notícias da imprensa financeira fundidas a
atributos defasados de preço e risco no treinamento de classificadores SVM
(kernel RBF) e XGBoost para a direção diária do ativo PETR4 (B3),
complementados por um estudo de evento sobre {mil(AMO['total'])} divulgações
regulatórias oficiais. A previsão de direção permanece indistinguível do acaso
sob as três fontes de rótulo (com os rótulos do Transformer,
{pc(SIG['acc_data_fusion'])} contra {pc(SIG['acc_classe_majoritaria'])} da
classe majoritária em {SIG['n_teste']} pregões fora da amostra), situando a
barreira na quase-eficiência do preço diário, e não na capacidade do
algoritmo. A magnitude dos movimentos, em contraste, responde com nitidez
crescente conforme aumenta a independência do rótulo: de forma marginal sob a
anotação humana (razão de volatilidade de {nu(TV_HUM['razao'])}) e com forte
expressividade sob a declaração do emissor (razão de retorno absoluto de
{nu(FR_MAG['razao'])}). O risco mostra-se, portanto, o alvo mais sólido: na
previsão de volatilidade, um comitê de regressão quantílica com pesos
inversamente proporcionais ao erro eleva o <<R^2>> fora da amostra em
{pc(R2['Q1_quantil_pesos_sent'], 1)} sobre a referência linear HAR, frente a
apenas {pc(R2['Q1_pesos_iguais_sent'], 1)} quando adotados pesos iguais.""")


def corpo():
    # Introducao revista em 22/12/2026, depois da pergunta do autor sobre os
    # numeros altos da literatura: (1) o paragrafo de Bollen, Schumaker e
    # Masterson diz POR QUE os numeros sao altos (13/15 pregoes e refutacao;
    # 20 minutos; operacoes e atributos nao divulgados), com fonte no Cap. 4
    # da qualificacao e no PDF em referencia/; (2) "a pipeline e mantida
    # fixa" virou "a pergunta e mantida fixa" -- o rotulo humano roda numa
    # regra de decisao, nao no SVM/XGBoost, e a CVM num estudo de evento;
    # (3) a magnitude passou a ser dita em gradacao; (4) "fato relevante",
    # porque o Comunicado ao Mercado tem p = 0,027 na direcao.
    return [
("secao", "Introduction", "Introdução"),

("p0",
f"""An investor holding a stock faces two questions, and they are not the same
question asked twice. The first is directional: will the price close the
session above or below today's close? The second is about magnitude: how far
will it swing, whatever the direction? The first guides the decision to hold
or to sell; the second sets the position size, the pricing of options and the
capital a trading desk must set aside as margin. Neither is simple to
anticipate from the price history alone, and the news flow is among the few
public inputs that plausibly carry information about both.""",

f"""Quem detém uma ação enfrenta duas perguntas, e elas não são a mesma
pergunta formulada duas vezes. A primeira é direcional: o preço vai encerrar o
pregão acima ou abaixo do fechamento de hoje? A segunda é de magnitude: quanto
ele vai oscilar, independentemente do sentido? A primeira orienta a decisão de
manter ou vender o ativo; a segunda define o tamanho da posição, a precificação
de opções e o capital que uma mesa de operações precisa reservar como margem.
Nenhuma das duas é simples de antecipar apenas pela série histórica de preços,
e o noticiário figura entre os poucos insumos públicos que plausivelmente
carregam informação sobre ambas."""),

("p",
f"""Brazilian securities regulation treats that link as a settled premise
rather than a mere hypothesis: a listed company must disclose any act or fact
it judges capable of materially influencing the quoted price of its
securities, or investors' decision to buy, sell or hold them [[cvm2021]].
Processing such text automatically and integrating it with price history is
therefore a natural application of machine learning. What this paper offers is
not merely one more predictive pipeline of this kind, but a protocol for
establishing how far any similar approach can get: a //label-ceiling test//
that tells a limitation of the algorithm apart from a limitation of the task
itself.""",

f"""A regulação brasileira trata esse vínculo como premissa consolidada, e
não como mera hipótese: a companhia aberta deve divulgar todo ato ou fato que
julgue capaz de influir de modo ponderável na cotação de seus valores
mobiliários ou na decisão dos investidores de comprá-los, vendê-los ou
mantê-los [[cvm2021]]. Processar esses textos automaticamente e integrá-los ao
histórico de preços constitui, portanto, uma aplicação natural de aprendizado
de máquina. O que este artigo oferece não é apenas mais um fluxo preditivo
desse tipo, mas um protocolo para estabelecer até onde qualquer abordagem
semelhante consegue chegar: um //teste de teto de rótulo// que distingue a
limitação do algoritmo da limitação própria da tarefa."""),

("p",
f"""Several individual studies report high figures for the directional task,
but under experimental designs that differ from ours in decisive respects.
[[&bollen2011]] obtained 86.7% accuracy on the daily direction of the Dow Jones
Industrial Average from collective mood on social media -- thirteen correct
calls in a test window of only fifteen sessions, on an aggregate index, and a
result that did not hold out of sample when [[&lachanski2017]] extended the
series. [[&schumaker2009]] reached 71.18% directional accuracy from financial
news, with a simulated return above that of the S&P 500, but targeting the
price twenty minutes after publication -- the market's immediate reaction, not
the close of the next session -- and reporting the best of several
partitioning schemes. At this conference, [[&masterson2025]] raised precision
and F1-score across four classifiers by adding lexicon-based sentiment scores
and political-climate indices to historical price features, on trades carried
out between September and December 2024; their best-performing model, at 70%
accuracy, also relies on proprietary features not disclosed in the paper. None
of the three employed a transformer-based encoder: what separates their
figures from ours is the target, the time horizon and the evaluation window,
not the reader of the text. The efficient-market hypothesis -- under which
public information is quickly impounded in prices [[fama1970,malkiel2003]] --
reinforces the question of whether such results transfer to the next session
of a highly liquid individual stock. Moreover, our benchmark is stricter than
mere chance: a naive predictor that always names the more frequent class
reaches {pc(SIG['acc_classe_majoritaria'])} in the test window, which is why
every directional figure in this study is set against that majority baseline,
and not against 50%.""",

f"""Diversos estudos individuais relatam métricas elevadas na tarefa
direcional, porém sob desenhos experimentais que diferem do nosso em aspectos
determinantes. [[&bollen2011]] obtiveram 86,7% de acurácia na direção diária
do índice Dow Jones Industrial Average a partir do humor coletivo em mídias
sociais -- treze acertos em uma janela de teste de apenas quinze pregões,
avaliados sobre um índice agregado, e um resultado que não se sustentou fora
da amostra quando [[&lachanski2017]] estenderam a série. [[&schumaker2009]]
alcançaram 71,18% de acurácia direcional com notícias financeiras e retorno
simulado superior ao do S&P 500, mas mirando o preço vinte minutos após a
publicação -- isto é, a reação imediata do mercado, e não o fechamento do
pregão seguinte -- e reportando o melhor recorte entre múltiplos esquemas de
particionamento. Neste próprio evento, [[&masterson2025]] elevaram precisão e
F1-score em quatro classificadores ao incorporar escores léxicos de sentimento
e índices de clima político a atributos históricos de preço, em operações
realizadas entre setembro e dezembro de 2024; o modelo de maior desempenho,
com 70% de acurácia, apoia-se também em atributos proprietários não divulgados
no artigo. Nenhum desses três estudos empregou um codificador baseado em
Transformers: o que separa os números relatados por eles dos nossos é o alvo,
o horizonte temporal e a janela de avaliação, e não o leitor textual. A
hipótese de eficiência informacional -- segundo a qual informações públicas
são rapidamente incorporadas aos preços [[fama1970,malkiel2003]] -- reforça o
questionamento sobre a transferência desses resultados para o pregão seguinte
de uma ação individual de alta liquidez. Ademais, nosso critério de comparação
é mais rigoroso do que o mero acaso: um preditor ingênuo que sempre aponte a
classe mais frequente atinge {pc(SIG['acc_classe_majoritaria'])} na janela de
teste, razão pela qual todo desempenho direcional neste estudo é confrontado
com essa linha de base majoritária, e não com 50%."""),

("p",
f"""When a sentiment variable adds no predictive power, one response is to try
to improve the text encoder; for Portuguese, this line has produced
general-purpose models [[souza2020]] and versions adapted to the financial
domain [[santos2023]]. That strategy, however, presumes that the bottleneck
lies in the language model rather than in the target itself. The two
hypotheses lead to opposite decisions: a weak model is worth replacing,
whereas a target that cannot be learned from the public information available
will not yield to any encoder.""",

f"""Quando uma variável de sentimento não agrega poder preditivo, uma resposta
é tentar aprimorar o codificador textual; em português, essa trajetória
produziu modelos de propósito geral [[souza2020]] e versões adaptadas ao
domínio financeiro [[santos2023]]. Tal estratégia, contudo, parte do
pressuposto de que o gargalo reside no modelo de linguagem, e não no próprio
alvo. As duas hipóteses levam a decisões opostas: justifica-se substituir um
modelo fraco, ao passo que um alvo não aprendível a partir da informação
pública disponível não cederá a nenhum codificador."""),

("p",
f"""We separate these two explanations by changing the source of the label,
not the predictive architecture. The asset under evaluation is the preferred
share of Petrobras on the B3 exchange (PETR4), whose double informational
exposure -- to international oil prices and to domestic political risk --
makes it a demanding test case rather than a convenient one. Holding the
predictive question fixed, we draw the labels in turn from three sources of
increasing independence. The first is the financial transformer under
scrutiny itself, whose scores feed the classifiers in fusion with market data.
The second is human annotation over a gold set of {TET['n']} headlines,
evaluated under the same decision rule applied to the automatic model:
independent of the algorithm, though still tied to the researchers'
interpretation. The third source, which we take to be decisive, is the
regulatory category under which the company filed the document with the CVM,
assigned by its Investor Relations Director -- a finance executive acting under
a legal duty to disclose, before this study and without knowledge of it. It is
not a proxy for materiality but a formal declaration of materiality, issued by
the party holding the primary information about the fact. While the second
rung remains open to the objection that the academic annotator is not a
finance specialist, the third is immune to it: both technical expertise and
informational access lie on the issuer's side. Because this classification
exists only for the official filings, it is evaluated through an event study
over {mil(AMO['total'])} disclosures by {N_COMPANHIAS} listed companies, rather
than as one more column in the PETR4 classifier; the same dissociation
reappears in the {FOCO_P4['n']} material facts of PETR4 itself.""",

f"""Separamos essas duas explicações alterando a fonte do rótulo, e não a
arquitetura preditiva. O ativo avaliado é a ação preferencial da Petrobras na
B3 (PETR4), cuja dupla exposição informacional -- às cotações internacionais
do petróleo e ao risco político doméstico -- faz dela um caso de teste
exigente, e não conveniente. Mantendo a pergunta preditiva fixa, extraímos os
rótulos sequencialmente de três fontes com independência crescente. A
primeira é o próprio Transformer financeiro sob escrutínio, cujos escores
alimentam os classificadores em fusão com os dados de mercado. A segunda é a
anotação humana sobre um conjunto-ouro de {TET['n']} manchetes, avaliada sob a
mesma regra de decisão aplicada ao modelo automático -- independente do
algoritmo, embora ainda vinculada à interpretação dos pesquisadores. A
terceira fonte, que assumimos como decisiva, é a categoria regulatória sob a
qual a companhia protocolou o documento na CVM, atribuída por seu Diretor de
Relações com Investidores -- um executivo de finanças agindo sob dever legal de
divulgação, previamente a este estudo e sem conhecimento dele. Não se trata de
uma proxy de materialidade, mas de uma declaração formal de materialidade
emitida por quem detém a informação primária sobre o fato. Enquanto o segundo
degrau permanece sujeito à objeção de que o anotador acadêmico não é
especialista em finanças, o terceiro está imune a essa crítica: tanto a
perícia técnica quanto o acesso informacional encontram-se do lado do emissor.
Como essa classificação existe apenas nos comunicados oficiais, ela é avaliada
por meio de um estudo de evento sobre {mil(AMO['total'])} divulgações de
{N_COMPANHIAS} companhias listadas, e não como uma coluna adicional do
classificador de PETR4; a mesma dissociação reaparece nos {FOCO_P4['n']}
fatos relevantes da própria PETR4."""),

("p",
f"""Direction prediction fails under all three sources of label: fused with
price features, the transformer reaches {pc(SIG['acc_data_fusion'])} against
the majority class over {SIG['n_teste']} sessions; on the gold set, human
annotation stays at the level of chance; and on the regulatory corpus the
average abnormal return on the day a material fact is disclosed is
statistically indistinguishable from zero. Magnitude, by contrast, responds
the more clearly the more independent the label: it stays inert under the
automatic scores, shows up marginally under human annotation and emerges
clearly under the issuer's declaration. The information that news carries
about this asset seems to concern the amplitude of the swing, not its sign;
that is the path we pursue in the second stage of the work, where a
quantile-regression ensemble [[koenker1978]] with inverse-error weights
improves volatility forecasts over the heterogeneous autoregressive HAR model
[[corsi2009]] by a margin that uniform weighting does not reproduce.""",

f"""A previsão de direção falha sob as três fontes de rótulo: em fusão com os
atributos de preço, o Transformer atinge {pc(SIG['acc_data_fusion'])} diante
da classe majoritária em {SIG['n_teste']} pregões; no conjunto-ouro, a
anotação humana permanece no patamar do acaso; e, no corpus regulatório, o
retorno anormal médio no dia de divulgação de um fato relevante não se
distingue estatisticamente de zero. A magnitude, em contrapartida, responde de
forma tanto mais nítida quanto mais independente é o rótulo: permanece inerte
sob os escores automáticos, manifesta-se marginalmente sob a anotação humana e
emerge com clareza sob a declaração do emissor. O conteúdo informacional das
notícias sobre esse ativo parece dizer respeito à amplitude da oscilação, e
não ao seu sentido; é justamente essa via que exploramos na segunda etapa do
trabalho, na qual um comitê de regressão quantílica [[koenker1978]] com pesos
inversamente proporcionais ao erro aprimora a previsão de volatilidade frente
ao modelo autorregressivo heterogêneo HAR [[corsi2009]] por uma margem que a
ponderação uniforme não reproduz."""),

("p",
 "In short, this paper makes three main contributions:",
 "Em síntese, este artigo apresenta três contribuições principais:"),

("marc",
f"""A **label-ceiling test** that dissociates two explanations often
conflated: a weak model and an unlearnable target. The question is held fixed,
the source of the label is replaced and the experiment is repeated; if
performance does not move, the constraint is not in the algorithm. The
protocol answers the recurring objection to negative results -- that a more
sophisticated classifier would have succeeded -- and its third rung, based on
the issuer's declaration of materiality, overcomes the limitation inherent to
manual labelling.""",

f"""Um **teste de teto de rótulo** que dissocia duas explicações
frequentemente confundidas: um modelo fraco e um alvo não aprendível.
Mantém-se a pergunta fixa, substitui-se a fonte do rótulo e repete-se o
experimento; se o desempenho não avança, a restrição não está no algoritmo. O
protocolo responde à objeção recorrente a resultados negativos -- de que um
classificador mais sofisticado teria êxito -- e seu terceiro degrau, baseado na
declaração de materialidade do emissor, supera a limitação inerente à
rotulagem manual."""),

("marc",
f"""A **weighted quantile-regression ensemble** that raises out-of-sample
<<R^2>> in volatility forecasting by {pc(R2['Q1_quantil_pesos_sent'], 1)} over
the HAR benchmark, showing empirically that the weighting scheme is the
mechanism behind the gain: under equal weights, the improvement falls to
{pc(R2['Q1_pesos_iguais_sent'], 1)}.""",

f"""Um **comitê de regressão quantílica ponderado** que eleva o <<R^2>> fora
da amostra na previsão de volatilidade em {pc(R2['Q1_quantil_pesos_sent'], 1)}
sobre a referência HAR, demonstrando empiricamente que o esquema de ponderação
é o mecanismo determinante do ganho: sob pesos iguais, a melhora cai para
{pc(R2['Q1_pesos_iguais_sent'], 1)}."""),

("marc",
f"""**Empirical evidence in Portuguese and for an emerging market**, bringing
together {mil(NOT['n_noticias'])} press items and {mil(AMO['total'])} official
filings, with the negative and the positive results reported together, each
main comparison accompanied by its significance test, and a table reconciling
the samples evaluated for each target.""",

f"""**Evidência empírica em língua portuguesa e em mercado emergente**,
reunindo {mil(NOT['n_noticias'])} notícias jornalísticas e {mil(AMO['total'])}
divulgações oficiais, com os resultados negativos e positivos relatados em
conjunto, cada comparação principal acompanhada de seu respectivo teste de
significância, e uma tabela de reconciliação entre as amostras avaliadas
conforme cada alvo."""),

("p",
f"""The rest of the paper is organized as follows: we review related work on
sentiment-based direction prediction and volatility modelling; describe the
two corpora and the evaluation samples; detail the method, from feature fusion
to the ceiling test and the weighted quantile ensemble; present the results
for direction and for volatility; and discuss the limitations inherent to an
analysis centred on a single asset, before concluding.""",

f"""O restante do artigo organiza-se da seguinte forma: revisamos os
trabalhos relacionados sobre previsão direcional baseada em sentimento e
modelagem de volatilidade; descrevemos os dois corpora e as amostras de
avaliação; detalhamos a metodologia, da fusão de atributos ao teste de teto e
ao comitê quantílico ponderado; apresentamos os resultados para direção e
volatilidade; e discutimos as limitações inerentes à análise centrada em um
único ativo, antes das conclusões."""),

# ------------------------------------------------- pedacos 3 a 6: pendentes
("secao", "Related Work", "Trabalhos relacionados"),
("p0", "//Piece 3.//", "//Pedaço 3.//"),

("secao", "Data", "Dados"),
("p0",
 "//Piece 3. Two corpora -- the press items and the regulatory filings -- "
 "and the sample-reconciliation table: the evaluation samples differ, and "
 "the paper says so up front.//",
 "//Pedaço 3. Os dois corpora -- as notícias de imprensa e as "
 "divulgações oficiais -- e a tabela que reconcilia as "
 "amostras: elas diferem, e o artigo diz isso de saída.//"),

("secao", "Method", "Método"),
("p0", "//Piece 4.//", "//Pedaço 4.//"),
("sub", "Transformer-Based Sentiment Features",
 "Atributos de sentimento com transformer"),
("sub", "Feature Fusion and Classifiers",
 "Fusão de atributos e classificadores"),
("sub", "The Label-Ceiling Test: Three Label Sources",
 "O teste de teto do rótulo: três fontes de rótulo"),
("sub", "Weighted Quantile Regression Ensemble",
 "Comitê de regressão quantílica ponderado"),

("secao", "Results", "Resultados"),
("p0", "//Piece 5.//", "//Pedaço 5.//"),
("sub", "Direction", "Direção"),
("sub", "Volatility", "Volatilidade"),

("secao", "Discussion and Limitations",
 "Discussão e limitações"),
("p0", "//Piece 6.//", "//Pedaço 6.//"),

("secao", "Conclusion", "Conclusão"),
("p0", "//Piece 6.//", "//Pedaço 6.//"),
    ]


# ------------------------------------------------------- versao para o Word
# O Word nao tem BibTeX: [[chave]] vira "(Autor Ano)" e <<R^2>> vira R².
_TEXTUAL = ("secao", "sub", "p", "p0", "marc", "leg")


def para_word_itens(itens):
    """Converte a marcacao de uma lista de itens para o Word.

    Separado de corpo_word() porque as partes avulsas (uma secao so) passam
    pela mesma conversao -- e o Word nao tem BibTeX, de modo que [[chave]]
    tem de virar "(Autor Ano)" aqui.
    """
    saida = []
    for it in itens:
        if it[0] in _TEXTUAL:
            saida.append((it[0], B.para_word(it[1], BIB),
                          B.para_word(it[2], BIB)))
        else:
            saida.append(it)
    return saida


def corpo_word():
    return para_word_itens(corpo())


def abstract_word():
    return tuple(B.para_word(s, BIB) for s in abstract())


# ----------------------------------------------------------------- as pastas
CHAVES_CITADAS = ["bollen2011", "lachanski2017", "schumaker2009",
                  "masterson2025", "fama1970",
                  "malkiel2003", "souza2020", "santos2023", "koenker1978",
                  "corsi2009", "cvm2021"]

CABECA = ("FLAIRS-40 (24-27 May 2027, St. Pete Beach, Florida). Full paper, "
          "6 pages excluding references. DOUBLE-BLIND: no names, no "
          "affiliation, no repository URL until camera-ready. Status: "
          "abstract and introduction written (pieces 1 and 2).",
          "FLAIRS-40 (24-27/05/2027, St. Pete Beach, Florida). Full paper, "
          "6 paginas sem as referencias. REVISAO AS CEGAS: sem nomes, sem "
          "afiliacao, sem URL de repositorio ate a camera-ready. Situacao: "
          "resumo e introducao escritos (pedacos 1 e 2).")

AUXILIARES = ["flairs.sty", "flairs.bst", "references.bib"]

# ------------------------------------------------------------------ autoria
# O FLAIRS-40 exige nome e filiacao ANONIMIZADOS na submissao. Por isso a
# autoria e por idioma: a versao EN, que se submete, fica anonima ate a
# camera-ready; a versao PT, que nao se submete e serve a leitura dos
# orientadores, traz os nomes.
# ATENCAO: os nomes vao TODOS numa linha so, sem "\\" entre eles. No
# flairs.sty a PRIMEIRA linha do bloco \author e a linha dos autores, em
# negrito, e tudo o que vier depois de um "\\" e tratado como filiacao. Um
# "\\" no meio dos nomes joga o ultimo autor para a faixa da filiacao, em
# corpo menor -- foi o que aconteceu na primeira compilacao.
AUTOR = {
    "en": "Anonymous Author(s)",
    "pt": "Vanderlei Barbosa da Silva, Julio Cesar Nievola, "
          "Emerson Cabrera Paraiso",
}
AFILIACAO = {
    "en": "Affiliation withheld for double-blind review",
    "pt": "Programa de P\\'os-Gradua\\c{c}\\~ao em Inform\\'atica (PPGIa)\\\\\n"
          "Pontif\\'icia Universidade Cat\\'olica do Paran\\'a, "
          "Curitiba, Brasil",
}

LEIAME = u"""PROJETO OVERLEAF -- FLAIRS-40 -- VERSAO EM %(IDIOMA)s
=====================================================

%(papel)s

ESTA PASTA E GERADA. Nao editar main.tex aqui: toda correcao vai em
_gerar_artigo.py, uma pasta acima, que reescreve as versoes em ingles e em
portugues de uma vez. E o que impede os dois idiomas de divergirem quando um
numero muda.

Como subir ao Overleaf:

  1. Comprima esta pasta num .zip.
  2. No Overleaf: New Project > Upload Project > escolha o .zip.
     Se o projeto ja existe, basta subir main.tex e references.bib por
     Upload (ele sobrescreve) -- nao recrie o projeto.
  3. Em Menu > Compiler, deixe pdfLaTeX.
  4. Compile e rode o bibtex uma vez, para as citacoes aparecerem.
  5. Share > convide os orientadores como "Can edit".

Arquivos:

  main.tex        o artigo (GERADO -- nao editar aqui)
  references.bib  as referencias, todas conferidas contra o .bib do projeto
  flairs.sty      estilo oficial -- NAO MODIFICAR (modificar causa rejeicao)
  flairs.bst      estilo de bibliografia oficial

POR QUE UM ARQUIVO SO, E NAO UM POR SECAO COMO NA DISSERTACAO

  Porque o evento proibe. O comando \input e o PRIMEIRO da lista "Illegal
  Commands" das instrucoes oficiais (template/formatting-instructions-
  latex.v2.2026.tex, linhas 179-186), e e ele que faz a separacao por
  capitulo funcionar. O artigo tem de ser um arquivo so.

  E mesmo que fosse permitido seria pior aqui: na dissertacao voce edita um
  capitulo e sobe um arquivo; aqui o gerador reescreve o texto inteiro a
  cada rodada, de modo que sete arquivos significariam subir sete em vez de
  um. Quem faz o papel da separacao e o proprio gerador, onde a fonte esta
  dividida em secoes com os dois idiomas lado a lado.

  Para atualizar o Overleaf nao e preciso reimportar o projeto: arraste o
  main.tex para dentro dele, que sobrescreve e preserva historico,
  comentarios e os convites dos orientadores. So dois arquivos mudam alguma
  vez -- main.tex e references.bib.

Cinco regras do evento que o arquivo ja respeita:

  - Papel letter, nao A4.
  - Sem natbib e sem hyperref no preambulo (flairs.sty e incompativel com
    natbib e ja carrega hyperref por conta propria).
  - Secoes sem numeracao.
  - Sem \input, \vspace junto de secao, \addtolength, \columnsep nem
    \topmargin -- a lista de comandos proibidos.
  - Autores anonimos: a revisao e duplo-cega. Nome, filiacao, agradecimentos
    e qualquer link de repositorio entram somente no camera-ready.

Limite: 6 paginas sem contar as referencias (7 se aceito).
"""

_PAPEL = {
    "en": "E ESTA a versao de submissao. O FLAIRS exige ingles.",
    "pt": ("E a versao de LEITURA, para os orientadores e para a\n"
           "dissertacao. NAO se submete: o FLAIRS exige ingles. A submissao\n"
           "sai de overleaf_en."),
}


def prepara_pastas():
    """Cada projeto Overleaf precisa do estilo, do .bst e do .bib ao lado."""
    pastas = {}
    for lang in ("en", "pt"):
        p = AQUI / ("overleaf_%s" % lang)
        p.mkdir(exist_ok=True)
        for nome in AUXILIARES:
            shutil.copy2(AQUI / "comum" / nome, p / nome)
        (p / "LEIA-ME.txt").write_text(
            LEIAME % {"IDIOMA": "INGLES" if lang == "en" else "PORTUGUES",
                      "papel": _PAPEL[lang]}, encoding="utf-8")
        pastas[lang] = p
    return pastas


# ------------------------------------------------- so o resumo e as referencias
# Pedido do autor em 11/12/2026: um projeto Overleaf que contenha APENAS o
# resumo e as referencias, para circular entre os orientadores a parte que
# esta pronta, sem o resto do rascunho ao redor. Sai do MESMO abstract() do
# artigo -- se ele mudar, muda nos dois lugares, e nao ha como divergirem.
CABECA_SO = (
    "FLAIRS-40 -- EXTRACT: abstract and references only, for the advisors to "
    "read and comment. The full paper lives in overleaf_en/main.tex.",
    "FLAIRS-40 -- EXTRATO: somente o resumo e as referencias, para os "
    "orientadores lerem e comentarem. O artigo completo esta em "
    "overleaf_en/main.tex.")

LEIAME_SO = u"""EXTRATO PARA REVISAO -- SO O RESUMO E AS REFERENCIAS (%(IDIOMA)s)
================================================================

Para que serve: circular entre os orientadores a parte que esta pronta --
o resumo --, sem o rascunho do resto do artigo ao redor. O texto e
exatamente o mesmo que esta no artigo completo, gerado da mesma fonte.

Como subir ao Overleaf:

  1. New Project > Upload Project > escolha este .zip.
  2. Menu > Compiler: pdfLaTeX.
  3. Compile, rode o bibtex uma vez e compile de novo, para a citacao
     aparecer como (CVM 2021) e nao como [?].
  4. Share > convide os orientadores como "Can edit" ou "Can comment".

Se preferir colar num projeto que ja existe, use abstract.tex: e so o
bloco \\begin{abstract} ... \\end{abstract}, sem preambulo.

Sai uma pagina: titulo, resumo e a lista de referencias.

Duas exigencias do evento que o resumo respeita, e que explicam por que
ele nao cita nada (template/formatting-instructions-latex.v2.2026.tex,
linha 315): no maximo 250 palavras, e "Do not include references in your
abstract!", em negrito no original. A Resolucao CVM 44 e o FinBERT-PT-BR
entram citados na introducao. A lista de referencias deste extrato sai de
um \\nocite, para os orientadores poderem conferir a bibliografia junto
com o resumo -- no projeto de submissao nao existe esse \\nocite.

ESTA PASTA E GERADA por _gerar_artigo.py. Nao editar main.tex aqui.
"""


def prepara_pastas_so_abstract():
    pastas = {}
    for lang in ("en", "pt"):
        p = AQUI / ("overleaf_abstract_%s" % lang)
        p.mkdir(exist_ok=True)
        for nome in AUXILIARES:
            shutil.copy2(AQUI / "comum" / nome, p / nome)
        (p / "LEIA-ME.txt").write_text(
            LEIAME_SO % {"IDIOMA": "INGLES" if lang == "en" else "PORTUGUES"},
            encoding="utf-8")
        pastas[lang] = p
    return pastas


def gera_so_abstract():
    pastas = prepara_pastas_so_abstract()
    # O resumo nao cita nada, por exigencia do veiculo. Sem \cite no
    # documento o bibtex nao imprimiria lista nenhuma, e o autor pediu o
    # resumo E as referencias. Dai o \nocite: lista as entradas ja citadas
    # no artigo, para os orientadores conferirem a bibliografia junto. Isso
    # vale so no extrato -- o projeto de submissao nao leva \nocite.
    corpo_extrato = [
        ("raw", "\\nocite{%s}" % ",".join(CHAVES_CITADAS)),
        ("p",
         "The reference list below is the article's bibliography as it "
         "stands, not a list of works cited in the abstract: the venue's "
         "formatting instructions forbid references inside the abstract.",
         "A lista de referências abaixo é a bibliografia do artigo como "
         "está hoje, e não obras citadas no resumo: as instruções de "
         "formatação do evento proíbem referência dentro do resumo."),
    ]
    L.gerar(pastas, titulo=TITULO, abstract=abstract, corpo=corpo_extrato,
            cabeca=CABECA_SO, bib="references", autor=AUTOR, afiliacao=AFILIACAO)
    # e o bloco solto, para colar num projeto que ja existe
    for lang, p in pastas.items():
        X.set_idioma(lang)
        corpo_abs = L.tex(X.T(*abstract()))
        (p / "abstract.tex").write_text(
            "%% GERADO por _gerar_artigo.py -- nao editar a mao.\n"
            "\\begin{abstract}\n\\begin{quote}\n%s\n\\end{quote}\n"
            "\\end{abstract}\n" % corpo_abs, encoding="utf-8")
        print("  [OK] %s/abstract.tex" % p.name)
    for lang, p in pastas.items():
        z = shutil.make_archive(str(AQUI / ("overleaf_abstract_%s" % lang)),
                                "zip", root_dir=str(p))
        print("  [OK] %s" % Path(z).name)


# =============================================================================
#   UMA PASTA, UM .DOCX E DOIS .ZIP POR PARTE DO ARTIGO
#
#   Pedido do autor em 12/12/2026: o que foi feito para o resumo vale para
#   cada parte -- pasta propria, .docx do capitulo e .zip por idioma, todos
#   reescritos a cada geracao, ao lado do arquivo unificado.
#
#   A quebra NAO e manual: sai do proprio corpo(), cortando em cada
#   ("secao", ...). E o que garante que a parte e o artigo nunca divirjam --
#   nao existe o texto "da parte", existe o texto, recortado.
#
#   Cada parte leva o resumo na frente, de proposito: quem recebe o
#   capitulo isolado precisa saber do que o artigo trata antes de ler a
#   secao, e e uma linha de contexto que nao custa pagina no artigo final.
# =============================================================================
PARTES = AQUI / "partes"


def _slug(texto):
    """Nome de pasta a partir do titulo da secao: sem acento, minusculo."""
    s = unicodedata.normalize("NFKD", texto)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Za-z0-9]+", "_", s)
    return s.strip("_").lower()


def _chaves_citadas(itens):
    """As chaves que ESTA parte cita, na ordem em que aparecem.

    O Word nao tem BibTeX: a lista de referencias do .docx da parte e
    montada a mao a partir daqui. Pega [[chave]], [[&chave]] e
    [[chave1,chave2]].
    """
    textos = [x for it in itens for x in it[1:] if isinstance(x, str)]
    vistas = []
    for m in re.finditer(r"\[\[&?([^\]]+)\]\]", " ".join(textos)):
        for k in m.group(1).split(","):
            k = k.strip()
            if k and k not in vistas:
                vistas.append(k)
    return vistas


def corpo_extrato_resumo():
    """O corpo da parte 00: o resumo nao cita nada, por regra do evento.

    Sem \\cite no documento o bibtex nao imprimiria lista nenhuma, e o autor
    pediu o resumo E as referencias. Dai o \\nocite -- que vale so no
    extrato: o projeto de submissao nao leva \\nocite.
    """
    return [
        ("raw", "\\nocite{%s}" % ",".join(CHAVES_CITADAS)),
        ("p",
         "The reference list below is the article's bibliography as it "
         "stands, not a list of works cited in the abstract: the venue's "
         "formatting instructions forbid references inside the abstract.",
         "A lista de referências abaixo é a bibliografia do artigo como "
         "está hoje, e não obras citadas no resumo: as instruções de "
         "formatação do evento proíbem referência dentro do resumo."),
    ]


def blocos_do_corpo():
    """O resumo como parte 00, e depois um bloco por secao do artigo.

    O resumo entra aqui, e nao como caso separado, para que ele receba o
    mesmo tratamento das outras partes: pasta, .docx e .zip por idioma. A
    pasta overleaf_abstract_* continua existindo porque o projeto do
    Overleaf ja foi compartilhado com os orientadores sob aquele nome -- e
    o mesmo conteudo que partes/00_resumo.
    """
    blocos = [{"en": "Abstract", "pt": "Resumo",
               "itens": corpo_extrato_resumo(),
               "chaves": CHAVES_CITADAS}]
    atual = None
    for item in corpo():
        if item[0] == "secao":
            atual = {"en": item[1], "pt": item[2], "itens": [item]}
            blocos.append(atual)
        elif atual is not None:
            atual["itens"].append(item)
        else:
            raise SystemExit("item antes da primeira secao: %r" % (item,))
    return blocos


LEIAME_PARTE = u"""PARTE DO ARTIGO -- %(PARTE)s -- VERSAO EM %(IDIOMA)s
================================================================

O que e: so esta parte do artigo do FLAIRS-40, com o resumo na frente para
dar contexto a quem le o capitulo isolado. O texto e exatamente o do
artigo completo -- os dois saem da mesma fonte, recortada.

ESTA PASTA E GERADA. Nao editar main.tex aqui: a correcao vai em
_gerar_artigo.py, e dali saem de uma vez o artigo inteiro, as partes e os
dois idiomas. Editar o main.tex (aqui ou no Overleaf) perde a mudanca na
proxima geracao, e perde so de um dos idiomas.

Como subir ao Overleaf:

  1. New Project > Upload Project > escolha o .zip desta pasta.
  2. Menu > Compiler: pdfLaTeX.
%(passo_bibtex)s  4. Share > convide os orientadores como "Can comment".

Onde esta o resto, a partir desta pasta:

  ..\\..\\..\\overleaf_%(lang)s.zip   o artigo completo, todas as partes
  ..\\..\\..\\ARTIGO_%(LANG)s.docx    o artigo completo em Word
  ..\\%(parte_arq)s_%(LANG)s.docx   esta parte em Word
  ..\\..\\LEIA-ME.txt            o indice de todas as partes

Referencias desta parte: %(refs)s
"""


def gera_partes():
    """Uma pasta por parte, com .docx e .zip por idioma. Idempotente."""
    PARTES.mkdir(exist_ok=True)
    blocos = blocos_do_corpo()
    indice = []
    for i, b in enumerate(blocos):
        slug = "%02d_%s" % (i, _slug(b["pt"]))
        pasta = PARTES / slug
        chaves = b.get("chaves") or _chaves_citadas(b["itens"])
        cabeca = (
            "FLAIRS-40 -- EXTRACT: the %s section only, with the abstract "
            "for context. The full paper is in overleaf_en/main.tex. "
            "Generated from _gerar_artigo.py -- do not edit by hand."
            % b["en"],
            "FLAIRS-40 -- EXTRATO: somente a secao %s, com o resumo para "
            "contexto. O artigo completo esta em overleaf_pt/main.tex. "
            "Gerado por _gerar_artigo.py -- nao editar a mao." % b["pt"])

        pastas = {}
        for lang in ("en", "pt"):
            p = pasta / ("overleaf_%s" % lang)
            p.mkdir(parents=True, exist_ok=True)
            for nome in AUXILIARES:
                shutil.copy2(AQUI / "comum" / nome, p / nome)
            (p / "LEIA-ME.txt").write_text(
                LEIAME_PARTE % {
                    "PARTE": (b["en"] if lang == "en" else b["pt"]).upper(),
                    "IDIOMA": "INGLES" if lang == "en" else "PORTUGUES",
                    "lang": lang, "LANG": lang.upper(),
                    "parte_arq": slug,
                    "passo_bibtex": (
                        "  3. Compile, rode o bibtex uma vez e compile de "
                        "novo, para as\n     citacoes sairem como (Autor "
                        "Ano) e nao como [?].\n" if chaves else
                        "  3. Compile. Esta parte ainda nao cita nenhuma "
                        "obra, de modo que NAO\n     ha bibliografia e o "
                        "bibtex nao precisa rodar.\n"),
                    "refs": ", ".join(chaves) if chaves else "nenhuma ainda"},
                encoding="utf-8")
            pastas[lang] = p

        L.gerar(pastas, titulo=TITULO, abstract=abstract, corpo=b["itens"],
                cabeca=cabeca, bib="references", figdir=AQUI / "figuras",
                autor=AUTOR, afiliacao=AFILIACAO)
        for lang, p in pastas.items():
            z = shutil.make_archive(str(pasta / ("overleaf_%s" % lang)),
                                    "zip", root_dir=str(p))
            print("  [OK] partes/%s/%s" % (slug, Path(z).name))

        R.gerar(pasta,
                nomes={"en": "%s_EN.docx" % slug, "pt": "%s_PT.docx" % slug},
                corpo=para_word_itens(b["itens"]), abstract=abstract_word,
                refs=BIB.lista(chaves), figdir=AQUI / "figuras",
                titulo=tuple(t.replace("||", " ") for t in TITULO),
                palavras=PALAVRAS,
                aviso=("EXTRACT -- %s only. The abstract is included for "
                       "context; the full paper is in ARTIGO_EN.docx."
                       % b["en"],
                       "EXTRATO -- somente %s. O resumo vem junto para dar "
                       "contexto; o artigo completo esta em ARTIGO_PT.docx."
                       % b["pt"]))
        indice.append((slug, b["en"], b["pt"], chaves))
    return indice


def escreve_indice_das_partes(indice):
    """O mapa da pasta partes/: o que existe, com que nome, e o que falta."""
    linhas = [
        u"PARTES DO ARTIGO -- FLAIRS-40",
        u"=============================",
        u"",
        u"Gerado por _gerar_artigo.py. Uma pasta por secao do artigo; em cada",
        u"uma, o capitulo em Word nos dois idiomas e um .zip por idioma",
        u"pronto para o Overleaf. O arquivo unificado fica uma pasta acima:",
        u"ARTIGO_EN.docx, ARTIGO_PT.docx, overleaf_en.zip e overleaf_pt.zip.",
        u"",
        u"Toda vez que _gerar_artigo.py roda, TUDO isto e reescrito -- o",
        u"artigo inteiro e cada parte, nos dois idiomas, do mesmo texto.",
        u"",
    ]
    for slug, en, pt, chaves in indice:
        p = PARTES / slug
        docx = sorted(x.name for x in p.glob("*.docx"))
        linhas.append(u"%-28s %s / %s" % (slug, en, pt))
        linhas.append(u"%-28s   Word : %s" % ("", ", ".join(docx) or "-"))
        linhas.append(u"%-28s   zips : overleaf_en.zip, overleaf_pt.zip" % "")
        linhas.append(u"%-28s   refs : %s" % (
            "", ", ".join(chaves) if chaves else "nenhuma ainda"))
        linhas.append(u"")
    alvo = PARTES / "LEIA-ME.txt"
    alvo.write_text("\n".join(linhas), encoding="utf-8")
    print("  [OK] partes/LEIA-ME.txt")


if __name__ == "__main__":
    # 1. conferir que toda chave citada existe no .bib -- a mesma protecao
    #    que cita() faz nos outros artigos
    faltam = [c for c in CHAVES_CITADAS if c not in BIB.entradas]
    if faltam:
        raise SystemExit("chave citada que nao esta no .bib: %s" % faltam)

    pastas = prepara_pastas()

    print("LaTeX (para o Overleaf):")
    L.gerar(pastas, titulo=TITULO, abstract=abstract, corpo=corpo,
            cabeca=CABECA, bib="references", figdir=AQUI / "figuras",
            autor=AUTOR, afiliacao=AFILIACAO)

    print("Word (para ler e revisar):")
    R.gerar(AQUI, corpo=corpo_word, abstract=abstract_word,
            refs=BIB.lista(CHAVES_CITADAS), figdir=AQUI / "figuras",
            titulo=tuple(t.replace("||", " ") for t in TITULO),
            palavras=PALAVRAS,
            aviso=("WORKING DRAFT — pieces 1 and 2 only (abstract and "
                   "introduction). Generated from _gerar_artigo.py; every "
                   "figure comes from the project's JSON files.",
                   "RASCUNHO — apenas os pedaços 1 e 2 (resumo e "
                   "introdução). Gerado por _gerar_artigo.py; "
                   "todo número vem dos JSON do projeto."))

    # 2. um .zip por idioma, pronto para "New Project > Upload Project"
    print("Pacotes para o Overleaf:")
    for lang, p in pastas.items():
        z = shutil.make_archive(str(AQUI / ("overleaf_%s" % lang)), "zip",
                                root_dir=str(p))
        print("  [OK] %s" % Path(z).name)

    # 3. o extrato para os orientadores: so o resumo e as referencias
    print("Extrato para revisao (so o resumo e as referencias):")
    gera_so_abstract()

    # 4. uma pasta por parte, com .docx e .zip por idioma
    print("Partes avulsas (uma pasta por secao):")
    escreve_indice_das_partes(gera_partes())

    # 5. os documentos de revisao: o .md e a fonte, o .docx e a saida
    print("Documentos de revisao (markdown -> Word):")
    import _md_para_docx as MD  # noqa: E402
    for nome in sorted(AQUI.glob("*.md")):
        # Caractere de controle no .md faz o python-docx estourar com
        # "All strings must be XML compatible", mensagem que nao diz onde
        # esta o problema. Ele chega quando um "\b" escapa num heredoc (o
        # bash come uma barra, e "\b" em string nao-crua e BACKSPACE).
        # Conferir aqui dá o nome do arquivo e a posicao.
        bruto = nome.read_text(encoding="utf-8")
        ruins = [m.start() for m in
                 re.finditer(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", bruto)]
        if ruins:
            print("  [CARACTERE DE CONTROLE] %s, posicao %s -- o .docx nao "
                  "pode ser gerado" % (nome.name, ruins[:5]))
            continue
        try:
            print("  [OK] %s" % MD.converte(nome).name)
        except PermissionError:
            # Word trava a escrita do .docx que esta aberto. Avisar e seguir:
            # um arquivo aberto nao pode abortar a geracao dos outros trinta.
            print("  [TRAVADO NO WORD, nao gravado] %s" % nome.stem)
