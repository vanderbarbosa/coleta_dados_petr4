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
import shutil
import sys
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


# ---------------------------------------------------------------------- texto
TITULO = (
    "Where Machine Learning Helps in News-Driven Asset Forecasting:||"
    "A Label-Ceiling Test for Direction and a Weighted Quantile Ensemble "
    "for Volatility",
    "Onde o aprendizado de máquina ajuda na previsão de ativos "
    "movida por notícias:||um teste de teto do rótulo para a "
    "direção e um comitê quantílico ponderado para a "
    "volatilidade",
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
    return (
f"""News sentiment is widely reported to improve equity return prediction, yet
such gains rarely survive out-of-sample replication. We ask whether the
limitation lies in the sentiment model or in the target itself. From a corpus
of {mil(NOT['n_noticias'])} Brazilian financial news items we extract sentiment with a
Portuguese financial transformer, fuse it with lagged price features, and
predict next-day direction of PETR4 using an RBF support vector machine and
gradient boosting. Direction does not beat the majority class over
{SIG['n_teste']} test sessions ({pc(SIG['acc_data_fusion'])} against
{pc(SIG['acc_classe_majoritaria'])}, binomial <<p = {nu(SIG['p_binomial_vs_50'])}>>).
We then apply a //label-ceiling test//: the transformer's labels are replaced by
human annotations from a {TET['n']}-item gold set. Direction stays at the base
rate ({fr(TD_HUM['taxa'])} against {fr(TET['baseline_alta'], 1)},
<<p = {nu(TD_HUM['p_valor'])}>>), while the same substitution does shift
next-day volatility (ratio {nu(TV_HUM['razao'])}, <<p = {nu(TV_HUM['p_valor'])}>>).
Model capacity is therefore not the binding constraint on direction. For
volatility, a quantile-regression ensemble with inverse-error weights raises
out-of-sample <<R^2>> by {pc(R2['Q0_quantil_pesos'], 1)} over a HAR baseline,
against {pc(R2['Q1_pesos_iguais_sent'], 1)} with uniform weights. The gain
comes from the ensemble architecture and the choice of target, not from the
text.""",

f"""Atribui-se com frequência ao sentimento de notícias um ganho na
previsão de retornos de ações, mas esse ganho raramente
sobrevive à replicação fora da amostra. Perguntamos se a
limitação está no modelo de sentimento ou no próprio alvo.
A partir de um corpus de {mil(NOT['n_noticias'])} notícias financeiras
brasileiras, extraímos o sentimento com um transformer financeiro em
português, fundimos essa medida a atributos de preço defasados e
prevemos a direção da PETR4 no pregão seguinte com uma máquina
de vetores de suporte RBF e com gradient boosting. A direção não
supera a classe majoritária em {SIG['n_teste']} pregões de teste
({pc(SIG['acc_data_fusion'])} contra {pc(SIG['acc_classe_majoritaria'])},
binomial <<p = {nu(SIG['p_binomial_vs_50'])}>>). Aplicamos então um
//teste de teto do rótulo//: os rótulos do transformer são
substituídos por anotações humanas de um conjunto-ouro de
{TET['n']} itens. A direção permanece na taxa-base
({fr(TD_HUM['taxa'])} contra {fr(TET['baseline_alta'], 1)},
<<p = {nu(TD_HUM['p_valor'])}>>), enquanto a mesma substituição
desloca a volatilidade do dia seguinte (razão {nu(TV_HUM['razao'])},
<<p = {nu(TV_HUM['p_valor'])}>>). A capacidade do modelo não é,
portanto, a restrição que limita a direção. Na
volatilidade, um comitê de regressão quantílica com pesos
inversos ao erro eleva o <<R^2>> fora da amostra em
{pc(R2['Q0_quantil_pesos'], 1)} sobre a referência HAR, contra
{pc(R2['Q1_pesos_iguais_sent'], 1)} com pesos iguais. O ganho vem da
arquitetura do comitê e da escolha do alvo, não do texto.""")


def corpo():
    return [
("secao", "Introduction", "Introdução"),

("p0",
f"""Financial news is an appealing input for asset forecasting. Text arrives
continuously, it is inexpensive to collect, and it plausibly carries
information that prices have not yet absorbed. The literature reflects that
appeal with striking figures. Mood extracted from large-scale social media has
been reported to predict the daily direction of the Dow Jones Industrial
Average with 86.7% accuracy [[bollen2011]], and a system built on financial
news articles reported 71.18% directional accuracy together with a simulated
trading return above that of the S&P 500 [[schumaker2009]]. Work in this venue
continues along the same line: enriching historical price features with
sentiment scores and political-climate indices improved precision and F1
across four classifiers [[masterson2025]].""",

f"""A notícia financeira é uma entrada atraente para a previsão
de ativos. O texto chega de forma contínua, custa pouco para coletar e
plausivelmente carrega informação que os preços ainda não
absorveram. A literatura corresponde a esse apelo com números
expressivos. O humor extraído de mídias sociais em larga escala foi
reportado como preditor da direção diária do Dow Jones
Industrial Average com 86,7% de acurácia [[bollen2011]], e um sistema
construído sobre artigos de notícias financeiras reportou 71,18% de
acurácia direcional, acompanhada de um retorno simulado superior ao do
S&P 500 [[schumaker2009]]. O trabalho publicado neste próprio evento
segue a mesma linha: enriquecer atributos históricos de preço com
escores de sentimento e índices de clima político melhorou a
precisão e o F1 em quatro classificadores [[masterson2025]]."""),

("p",
f"""Such figures sit uncomfortably beside the efficient-market argument that
publicly available information should already be impounded in prices
[[fama1970,malkiel2003]]. They also tend not to survive a change of setting.
Reported gains often rest on short evaluation windows, on a single asset or
index, and on a reference point of 50% rather than the majority-class rate
that a constant predictor already achieves -- a distinction that matters
whenever the target is even mildly unbalanced, because a model can beat chance
and still lose to the trivial rule of always predicting the more frequent
class.""",

f"""Tais números convivem com desconforto ao lado do argumento de
eficiência de mercado, segundo o qual a informação
publicamente disponível já deveria estar incorporada aos preços
[[fama1970,malkiel2003]]. Eles também costumam não sobreviver a uma
mudança de cenário. Os ganhos reportados frequentemente se apoiam em
janelas curtas de avaliação, em um único ativo ou índice e
em um ponto de referência de 50%, e não na taxa da classe
majoritária que um preditor constante já alcança --
distinção que importa sempre que o alvo é ainda que levemente
desbalanceado, porque um modelo pode vencer o acaso e, mesmo assim, perder
para a regra trivial de prever sempre a classe mais frequente."""),

("p",
f"""When a sentiment feature fails to help, the field's reflex is to improve
the feature. Domain-specific encoders are pre-trained, fine-tuned and
distilled, and for Portuguese this has produced both a general-purpose encoder
[[souza2020]] and a financial one [[santos2023]]. That reflex presumes a
diagnosis that is almost never tested: that the limitation lies in the
sentiment model rather than in the target. The two explanations have opposite
consequences. If the model is weak, a better encoder is worth building. If the
target is not learnable from the available information, no encoder will help,
and the effort is misdirected. We are not aware of work in news-driven asset
forecasting that separates them empirically.""",

f"""Quando um atributo de sentimento não ajuda, o reflexo da área
é melhorar o atributo. Codificadores específicos de domínio
são pré-treinados, ajustados e destilados, e em português isso
produziu tanto um codificador de propósito geral [[souza2020]] quanto um
financeiro [[santos2023]]. Esse reflexo presume um diagnóstico que quase
nunca é testado: o de que a limitação está no modelo de
sentimento, e não no alvo. As duas explicações têm
consequências opostas. Se o modelo é fraco, vale construir um
codificador melhor. Se o alvo não é aprendível a partir da
informação disponível, nenhum codificador ajudará, e o
esforço está mal dirigido. Não temos notícia de trabalho
em previsão de ativos movida por notícias que as separe
empiricamente."""),

("p",
f"""This paper separates them with a deliberately simple device. We build a
conventional pipeline -- a Portuguese financial transformer that labels each
news item, a daily sentiment index, early fusion with lagged price features,
and two supervised learners -- and evaluate it on the preferred shares of
Petrobras, a Brazilian state-controlled oil company. The asset is highly
liquid on the B3 exchange and doubly exposed to news: to the international oil
market and to domestic politics, which makes it a demanding rather than a
convenient case. Then we replace the transformer's labels with human
annotations over a gold set and repeat the prediction. If the prediction does
not change, the transformer was not the constraint. Applied to two targets,
the device does more than diagnose a failure: it locates the signal. Direction
remains at its base rate under human labels, whereas next-day volatility
moves. We follow that result to where the information appears to be, and show
that a quantile-regression ensemble [[koenker1978]] with inverse-error weights
improves volatility forecasts over the heterogeneous autoregressive baseline
[[corsi2009]] by a margin that uniform weighting does not reproduce.""",

f"""Este artigo as separa com um recurso deliberadamente simples.
Construímos uma pipeline convencional -- um transformer financeiro em
português que rotula cada notícia, um índice diário de
sentimento, fusão precoce com atributos de preço defasados e dois
aprendizes supervisionados -- e a avaliamos nas ações preferenciais
da Petrobras, companhia petrolífera brasileira de controle estatal. O
ativo tem elevada liquidez na B3 e dupla exposição à
notícia: ao mercado internacional de petróleo e à
política doméstica, o que faz dele um caso exigente, e não um
caso conveniente. Em seguida, substituímos os rótulos do transformer
por anotações humanas sobre um conjunto-ouro e repetimos a
previsão. Se a previsão não muda, o transformer não era a
restrição. Aplicado a dois alvos, o recurso faz mais do que
diagnosticar uma falha: localiza o sinal. A direção permanece em sua
taxa-base sob rótulos humanos, enquanto a volatilidade do dia seguinte se
desloca. Seguimos esse resultado até onde a informação parece
estar e mostramos que um comitê de regressão quantílica
[[koenker1978]] com pesos inversos ao erro melhora a previsão de
volatilidade sobre a referência autorregressiva heterogênea
[[corsi2009]] por uma margem que a ponderação uniforme não
reproduz."""),

("p",
 "This paper makes three contributions:",
 "Este artigo traz três contribuições:"),

("marc",
f"""A **label-ceiling test** that separates two explanations the literature
tends to conflate -- a weak model and an unlearnable target. The model's
labels are replaced by human annotations and the prediction is repeated; if
performance does not move, the limit is not in the model. The test costs one
column of data and answers the standard objection to any negative result in
this area, namely that a stronger classifier would have succeeded.""",

f"""Um **teste de teto do rótulo** que separa duas
explicações que a literatura tende a confundir -- um modelo fraco e
um alvo não aprendível. Os rótulos do modelo são
substituídos por anotações humanas e a previsão é
repetida; se o desempenho não se move, o limite não está no
modelo. O teste custa uma coluna de dados e responde à objeção
padrão a qualquer resultado negativo nesta área, a de que um
classificador mais forte teria obtido sucesso."""),

("marc",
f"""A **weighted quantile-regression ensemble** that raises out-of-sample
<<R^2>> for volatility by {pc(R2['Q0_quantil_pesos'], 1)} over a HAR baseline,
together with the demonstration that the weighting is the mechanism and not a
detail: with uniform weights the gain falls to
{pc(R2['Q1_pesos_iguais_sent'], 1)}.""",

f"""Um **comitê de regressão quantílica ponderado** que eleva o
<<R^2>> fora da amostra para a volatilidade em
{pc(R2['Q0_quantil_pesos'], 1)} sobre a referência HAR, com a
demonstração de que a ponderação é o mecanismo, e
não um detalhe: com pesos iguais o ganho cai para
{pc(R2['Q1_pesos_iguais_sent'], 1)}."""),

("marc",
f"""A **complete evaluation on an emerging-market asset**, reporting the
negative and the positive result together across the whole chain --
transformer, feature fusion, support vector machine, gradient boosting, HAR
and quantile ensemble -- with a significance test on every comparison and a
table reconciling the three evaluation samples the study uses.""",

f"""Uma **avaliação completa em um ativo de mercado emergente**, que
reporta o resultado negativo e o positivo em conjunto ao longo de toda a
cadeia -- transformer, fusão de atributos, máquina de vetores de
suporte, gradient boosting, HAR e comitê quantílico --, com teste de
significância em cada comparação e uma tabela que reconcilia as
três amostras de avaliação que o estudo usa."""),

("p",
f"""The paper proceeds as follows. We first review what is known about
sentiment-based direction prediction and about volatility forecasting, and
identify what neither line measures. We then describe the corpus, the price
series and the three evaluation samples, followed by the method: feature
extraction, fusion, the label-ceiling test and the weighted ensemble. Results
are reported for direction and for volatility in turn. We close with what the
ceiling implies for work that seeks directional predictability in news, and
with the limits of what a single asset can establish.""",

f"""O artigo prossegue da seguinte forma. Revisamos primeiro o que se sabe
sobre previsão de direção baseada em sentimento e sobre
previsão de volatilidade, e identificamos o que nenhuma das duas linhas
mede. Descrevemos em seguida o corpus, a série de preços e as
três amostras de avaliação, e depois o método:
extração de atributos, fusão, o teste de teto do rótulo e
o comitê ponderado. Os resultados são reportados para a
direção e para a volatilidade, nessa ordem. Encerramos com o que o
teto implica para o trabalho que busca previsibilidade direcional na
notícia e com os limites do que um único ativo pode estabelecer."""),

# ------------------------------------------------- pedacos 3 a 6: pendentes
("secao", "Related Work", "Trabalhos relacionados"),
("p0", "//Piece 3.//", "//Pedaço 3.//"),

("secao", "Data", "Dados"),
("p0",
 "//Piece 3. Includes the sample-reconciliation table: the three evaluation "
 "samples differ, and the paper says so up front.//",
 "//Pedaço 3. Inclui a tabela que reconcilia as amostras: as três "
 "amostras de avaliação diferem, e o artigo diz isso de "
 "saída.//"),

("secao", "Method", "Método"),
("p0", "//Piece 4.//", "//Pedaço 4.//"),
("sub", "Transformer-Based Sentiment Features",
 "Atributos de sentimento com transformer"),
("sub", "Feature Fusion and Classifiers",
 "Fusão de atributos e classificadores"),
("sub", "The Label-Ceiling Test", "O teste de teto do rótulo"),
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


def corpo_word():
    saida = []
    for it in corpo():
        if it[0] in _TEXTUAL:
            saida.append((it[0], B.para_word(it[1], BIB),
                          B.para_word(it[2], BIB)))
        else:
            saida.append(it)
    return saida


def abstract_word():
    return tuple(B.para_word(s, BIB) for s in abstract())


# ----------------------------------------------------------------- as pastas
CHAVES_CITADAS = ["bollen2011", "schumaker2009", "masterson2025", "fama1970",
                  "malkiel2003", "souza2020", "santos2023", "koenker1978",
                  "corsi2009"]

CABECA = ("FLAIRS-40 (24-27 May 2027, St. Pete Beach, Florida). Full paper, "
          "6 pages excluding references. DOUBLE-BLIND: no names, no "
          "affiliation, no repository URL until camera-ready. Status: "
          "abstract and introduction written (pieces 1 and 2).",
          "FLAIRS-40 (24-27/05/2027, St. Pete Beach, Florida). Full paper, "
          "6 paginas sem as referencias. REVISAO AS CEGAS: sem nomes, sem "
          "afiliacao, sem URL de repositorio ate a camera-ready. Situacao: "
          "resumo e introducao escritos (pedacos 1 e 2).")

AUXILIARES = ["flairs.sty", "flairs.bst", "references.bib"]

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

Quatro regras do evento que o arquivo ja respeita:

  - Papel letter, nao A4.
  - Sem natbib e sem hyperref no preambulo (flairs.sty e incompativel com
    natbib e ja carrega hyperref por conta propria).
  - Secoes sem numeracao.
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


if __name__ == "__main__":
    # 1. conferir que toda chave citada existe no .bib -- a mesma protecao
    #    que cita() faz nos outros artigos
    faltam = [c for c in CHAVES_CITADAS if c not in BIB.entradas]
    if faltam:
        raise SystemExit("chave citada que nao esta no .bib: %s" % faltam)

    pastas = prepara_pastas()

    print("LaTeX (para o Overleaf):")
    L.gerar(pastas, titulo=TITULO, abstract=abstract, corpo=corpo,
            cabeca=CABECA, bib="references", figdir=AQUI / "figuras")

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

    # 3. os documentos de revisao: o .md e a fonte, o .docx e a saida
    print("Documentos de revisao (markdown -> Word):")
    import _md_para_docx as MD  # noqa: E402
    for nome in sorted(AQUI.glob("*.md")):
        print("  [OK] %s" % MD.converte(nome).name)
