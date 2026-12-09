# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O DATA 2027 — tema 2, magnitude sem direção
#   BILÍNGUE: ARTIGO_EN.docx (submissão) e ARTIGO_PT.docx (leitura).
#
#   DATA 2027, Roma, 19–21/07/2027. Qualis A1. Regular paper, 1ª fase:
#   submissão 16/02/2027, notificação 09/04/2027 — DEPOIS da defesa.
#
#   REGRAS DO PROJETO APLICADAS: escopo declarado em toda tabela; destaque
#   da PETR4 com as três condições — e aqui o destaque NÃO melhora o
#   resultado, o que o texto diz em voz alta na seção 4.3.
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X          # noqa: E402
import _render_bilingue as R      # noqa: E402

EPP = json.loads((AQUI.parent.parent / "CVM" / "dados"
                  / "estudo_evento_por_papel.json").read_text(encoding="utf-8"))
P = EPP["papeis"]
LIM, NT = EPP["bonferroni"]["limiar"], EPP["bonferroni"]["n_testes"]
CONF, NAV = EPP["conferencia_agregado"], EPP["nao_avaliaveis"]
ORDEM = sorted(P, key=lambda t: -P[t]["magnitude"]["razao_media"])
SIG = [t for t in P if P[t]["magnitude"]["p"] < LIM]
CONC = {t: P[t]["magnitude"]["p99"] / P[t]["magnitude"]["mediana"] for t in P}
TOP_P99 = max(P, key=lambda t: P[t]["magnitude"]["p99"])
N_TOT = sum(P[t]["n_eventos"] for t in P)
MENOR = min(P, key=lambda t: P[t]["direcao"]["p"])
MIN_R = min(P[t]["magnitude"]["razao_media"] for t in P)
MAX_R = max(P[t]["magnitude"]["razao_media"] for t in P)


def n(x, c=3):
    s = f"{x:.{c}f}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def e(x):
    s = f"{x:.2e}"
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def mil(x):
    return f"{x:,}".replace(",", "." if X.IDIOMA == "pt" else ",")


def abstract():
    return (
f"""Event studies of corporate disclosure usually report a pooled average across issuers, which answers whether disclosure moves markets but not whether it moves them alike. We decompose a single event study by security, over {mil(N_TOT)} material-fact events affecting the {len(P)} most heavily traded Brazilian stocks with at least {EPP['min_eventos']} such events each, and we correct for multiple comparisons across the {NT} tests performed (Bonferroni threshold {n(LIM, 6)}). Two results follow. First, the reaction is real but uneven: magnitude is significant for {len(SIG)} of {len(P)} securities, with mean volatility ratios ranging from {n(MIN_R)} to {n(MAX_R)}. Second, direction is significant for none of them, at any conventional threshold and before correction. The asymmetry is the finding: markets respond to mandatory disclosure by trading more violently, not by moving in a predictable direction. We further show that within each security the reaction is concentrated rather than diffuse, with the ratio between the 99th percentile and the median reaching {n(max(CONC.values()), 2)}, which implies that pooled means describe no individual event well.""",

f"""Estudos de evento sobre divulgação corporativa costumam reportar uma média agregada entre emissores, o que responde se a divulgação move o mercado, mas não se o move de maneira igual. Decompomos um único estudo de evento por papel, sobre {mil(N_TOT)} eventos de fato relevante que afetam os {len(P)} papéis brasileiros mais negociados com pelo menos {EPP['min_eventos']} eventos cada, e corrigimos para comparações múltiplas ao longo dos {NT} testes realizados (limiar de Bonferroni {n(LIM, 6)}). Dois resultados decorrem. Primeiro, a reação é real, mas desigual: a magnitude é significativa para {len(SIG)} de {len(P)} papéis, com razões médias de volatilidade de {n(MIN_R)} a {n(MAX_R)}. Segundo, a direção não é significativa para nenhum deles, em qualquer limiar convencional e mesmo antes da correção. A assimetria é o achado: o mercado responde à divulgação obrigatória negociando com mais violência, não se movendo em direção previsível. Mostramos ainda que, dentro de cada papel, a reação é concentrada e não difusa, com a razão entre o percentil 99 e a mediana chegando a {n(max(CONC.values()), 2)} — o que implica que médias agregadas não descrevem bem nenhum evento individual.""")


def corpo():
    linhas = []
    for t in ORDEM:
        m, dr = P[t]["magnitude"], P[t]["direcao"]
        linhas.append([t, f"{P[t]['n_eventos']}", n(m["razao_media"]),
                       e(m["p"]) + ("*" if m["p"] < LIM else ""),
                       f"{dr['car_medio_pct']:+.3f}%".replace(
                           ".", "," if X.IDIOMA == "pt" else "."),
                       n(dr["p"])])
    return [
("secao", "1  INTRODUCTION", "1  INTRODUÇÃO"),
("p0",
 "That mandatory disclosure moves markets is one of the better established findings in empirical finance. What is less often asked is whether it moves them in the same way for every issuer, and whether the aggregate figure that supports the claim describes any particular company at all.",
 "Que a divulgação obrigatória move o mercado é um dos achados mais bem estabelecidos da finança empírica. O que menos se pergunta é se ela o move da mesma maneira para todo emissor, e se o número agregado que sustenta a afirmação descreve alguma companhia em particular."),
("p",
 "The question is not pedantic. A pooled average over tens of thousands of events is a statement about a population, and populations can be heterogeneous enough that the average is a poor summary of every member. When the distribution is also heavy-tailed — as volatility reliably is — the mean can be driven by a small number of extreme cases while the typical case shows nothing. Both possibilities are testable, and both are usually left untested.",
 "A pergunta não é preciosismo. Uma média agregada sobre dezenas de milhares de eventos é uma afirmação sobre uma população, e populações podem ser heterogêneas o bastante para que a média seja mau resumo de cada membro. Quando a distribuição é ainda de cauda pesada — como a volatilidade confiavelmente é —, a média pode ser puxada por um punhado de casos extremos enquanto o caso típico nada mostra. As duas possibilidades são testáveis, e as duas costumam ficar sem teste."),
("p",
 f"This paper tests them. We take a single event study of material facts filed with the Brazilian securities regulator and decompose it by security, restricting attention to the issuers with at least {EPP['min_eventos']} events so that each per-security estimate is itself defensible. Decomposition multiplies the number of hypotheses, so we correct for it: {NT} tests, Bonferroni threshold {n(LIM, 6)}.",
 f"Este artigo as testa. Tomamos um único estudo de evento de fatos relevantes entregues ao regulador brasileiro e o decompomos por papel, restringindo a atenção aos emissores com pelo menos {EPP['min_eventos']} eventos, de modo que cada estimativa por papel seja ela mesma defensável. A decomposição multiplica o número de hipóteses, e por isso corrigimos: {NT} testes, limiar de Bonferroni {n(LIM, 6)}."),
("p0", "Three contributions follow.", "Três contribuições decorrem."),
("marc",
 f"**A heterogeneity map.** Magnitude is significant for {len(SIG)} of {len(P)} securities under correction, and the spread between the largest and smallest effect is wide enough that the pooled figure represents neither extreme.",
 f"**Um mapa de heterogeneidade.** A magnitude é significativa para {len(SIG)} de {len(P)} papéis sob correção, e a dispersão entre o maior e o menor efeito é larga o bastante para que o número agregado não represente nenhum dos extremos."),
("marc",
 "**A clean asymmetry.** Direction is significant for no security, while magnitude is significant for most. The two channels do not merely differ in strength; one is present and the other is absent.",
 "**Uma assimetria limpa.** A direção não é significativa para papel algum, enquanto a magnitude o é para a maioria. Os dois canais não diferem apenas em força; um está presente e o outro, ausente."),
("marc",
 "**A concentration measure.** Within each security the effect is carried by a minority of events, which we quantify as the ratio of the 99th percentile to the median.",
 "**Uma medida de concentração.** Dentro de cada papel, o efeito é carregado por uma minoria de eventos, o que quantificamos como a razão entre o percentil 99 e a mediana."),

("secao", "2  RELATED WORK", "2  TRABALHOS RELACIONADOS"),
("p0",
 "The event study in its modern form dates to Fama et al. (1969), with the methodological conventions set out by Brown and Warner (1985) and MacKinlay (1997). The standard output of that literature is a pooled estimate: an average abnormal return, or an average measure of activity, computed across all events in a sample. Heterogeneity across issuers is acknowledged in principle and reported rarely, usually as a robustness check on a subsample rather than as a result in its own right.",
 "O estudo de evento em sua forma moderna remonta a Fama et al. (1969), com as convenções metodológicas fixadas por Brown e Warner (1985) e MacKinlay (1997). A saída padrão dessa literatura é uma estimativa agregada: um retorno anormal médio, ou uma medida média de atividade, computada sobre todos os eventos de uma amostra. A heterogeneidade entre emissores é reconhecida em princípio e reportada raramente, em geral como teste de robustez sobre uma subamostra, e não como resultado próprio."),
("p",
 "Fama (1998) argued that long-horizon anomalies are fragile to methodology and to the treatment of the cross-section, which is a related warning: a result that holds on average need not hold where it is applied. Our decomposition is a short-horizon analogue of that concern. The multiple-comparison problem it creates is standard, and so is the remedy; what is less standard is applying the remedy to per-security event-study reporting, where uncorrected subgroup tables remain common.",
 "Fama (1998) argumentou que anomalias de horizonte longo são frágeis à metodologia e ao tratamento do corte transversal, o que é advertência aparentada: um resultado que vale na média não precisa valer onde é aplicado. Nossa decomposição é o análogo de horizonte curto dessa preocupação. O problema de comparações múltiplas que ela cria é padrão, e o remédio também; menos padrão é aplicar o remédio ao relato por papel em estudos de evento, onde tabelas de subgrupo sem correção continuam comuns."),
("p",
 "On the measurement side we use the range-based volatility estimator of Parkinson (1980), which is better suited to a one- or two-session window than a close-to-close measure. The heavy-tailed, clustered behaviour of volatility that motivates our concentration measure is the phenomenon described by Engle (1982) and exploited by Corsi (2009); our contribution is not to model it but to show that it survives at the level of the individual event and therefore undermines the pooled mean as a description.",
 "Do lado da medição, usamos o estimador de volatilidade por amplitude de Parkinson (1980), mais adequado a uma janela de um ou dois pregões que uma medida de fechamento a fechamento. O comportamento de cauda pesada e agrupado da volatilidade que motiva nossa medida de concentração é o fenômeno descrito por Engle (1982) e explorado por Corsi (2009); nossa contribuição não é modelá-lo, e sim mostrar que ele sobrevive no nível do evento individual e, portanto, mina a média agregada como descrição."),
("p",
 "The expectation that disclosure moves activity without moving direction follows from Milgrom and Stokey (1982): public, symmetric information revises beliefs and reallocates positions without offering a predictable gain. Our directional null is consistent with that, and we treat it as the expected result rather than as a disappointing one.",
 "A expectativa de que a divulgação mova a atividade sem mover a direção decorre de Milgrom e Stokey (1982): informação pública e simétrica revisa crenças e realoca posições sem oferecer ganho previsível. Nosso nulo direcional é consistente com isso, e o tratamos como o resultado esperado, não como um resultado decepcionante."),

("secao", "3  DATA AND METHOD", "3  DADOS E MÉTODO"),
("sub", "3.1  Scope", "3.1  Escopo"),
("p0",
 f"**Securities:** the {len(P)} most heavily traded stocks of the Brazilian index with at least {EPP['min_eventos']} material-fact events in the period. **Events:** {mil(N_TOT)} in total. **Window:** {EPP['janela']}. One further security was examined and excluded: {list(NAV)[0]} has only {list(NAV.values())[0]['n_eventos']} events, below the threshold we set in advance. We report the exclusion rather than silently dropping it.",
 f"**Papéis:** os {len(P)} mais negociados do índice brasileiro com pelo menos {EPP['min_eventos']} eventos de fato relevante no período. **Eventos:** {mil(N_TOT)} ao todo. **Janela:** {EPP['janela']}. Um papel adicional foi examinado e excluído: {list(NAV)[0]} tem apenas {list(NAV.values())[0]['n_eventos']} eventos, abaixo do limiar que fixamos de antemão. Reportamos a exclusão em vez de descartá-la em silêncio."),
("sub", "3.2  Nothing was re-estimated", "3.2  Nada foi reestimado"),
("p0",
 f"The per-security figures are a partition of a single prior estimation, not a new one. As a check, aggregating our per-security results back to the pooled level reproduces the published aggregate exactly: mean ratio {n(CONF['razao_media_fr'], 4)} against the published {n(CONF['valor_publicado'], 4)}, and mean cumulative abnormal return {n(CONF['car_medio_fr_pct'], 4)}% against {n(CONF['car_publicado_pct'], 4)}%. We state this because decomposition invites the suspicion that the subsets were re-fitted until they said something.",
 f"Os números por papel são uma partição de uma única estimação anterior, não uma nova. Como conferência, reagregar nossos resultados por papel ao nível agregado reproduz exatamente o valor publicado: razão média {n(CONF['razao_media_fr'], 4)} contra os {n(CONF['valor_publicado'], 4)} publicados, e retorno anormal acumulado médio {n(CONF['car_medio_fr_pct'], 4)}% contra {n(CONF['car_publicado_pct'], 4)}%. Dizemos isso porque a decomposição convida à suspeita de que os subconjuntos tenham sido reajustados até dizerem alguma coisa."),
("sub", "3.3  Two channels, two measures", "3.3  Dois canais, duas medidas"),
("p0",
 "**Magnitude** is the ratio between the volatility of the reacting session and the average volatility of the same security over its own preceding week. Using the security as its own benchmark controls for the fact that issuers differ enormously in baseline volatility, and it is a demanding benchmark because volatility is persistent.",
 "A **magnitude** é a razão entre a volatilidade do pregão de reação e a volatilidade média do mesmo papel em sua própria semana anterior. Usar o papel como sua própria referência controla o fato de que emissores diferem enormemente em volatilidade de base, e é referência exigente porque a volatilidade é persistente."),
("p",
 "**Direction** is the mean cumulative abnormal return over the same window, estimated against the market model. The two measures are deliberately independent: a session can be violent and end flat, and that combination is exactly what we expect to find.",
 "A **direção** é o retorno anormal acumulado médio na mesma janela, estimado contra o modelo de mercado. As duas medidas são deliberadamente independentes: um pregão pode ser violento e terminar no zero a zero, e é exatamente essa combinação que esperamos encontrar."),
("sub", "3.4  Correction for multiple comparisons",
       "3.4  Correção para comparações múltiplas"),
("p0",
 f"Decomposing one study into {len(P)} securities and two channels produces {NT} tests. At a nominal five per cent threshold, roughly one spurious result would be expected by chance alone. We therefore apply the Bonferroni correction, requiring p < {n(LIM, 6)}. The correction is conservative, and we prefer that: the claim we want to defend is that direction is absent, and a conservative threshold makes that claim harder, not easier, to assert.",
 f"Decompor um estudo em {len(P)} papéis e dois canais produz {NT} testes. A um limiar nominal de cinco por cento, cerca de um resultado espúrio seria esperado só pelo acaso. Aplicamos portanto a correção de Bonferroni, exigindo p < {n(LIM, 6)}. A correção é conservadora, e preferimos assim: a afirmação que queremos defender é a de que a direção está ausente, e um limiar conservador torna essa afirmação mais difícil, não mais fácil, de sustentar."),

("secao", "4  RESULTS", "4  RESULTADOS"),
("sub", "4.1  Magnitude is present and uneven",
       "4.1  A magnitude está presente e é desigual"),
("fig", "fig1_magnitude.png", 13.0),
("leg",
 f"**Figure 1:** Mean volatility ratio by security, window {EPP['janela']}, ordered by effect size. Asterisks mark significance under the Bonferroni threshold ({n(LIM, 6)}). The dotted line is the no-effect level.",
 f"**Figura 1:** Razão média de volatilidade por papel, janela {EPP['janela']}, ordenada pelo tamanho do efeito. Os asteriscos marcam significância sob o limiar de Bonferroni ({n(LIM, 6)}). A linha pontilhada é o nível de efeito nulo."),
("p0",
 f"Every security shows a mean ratio above unity, and {len(SIG)} of {len(P)} clear the corrected threshold. The spread is substantial: from {n(MIN_R)} to {n(MAX_R)}. A pooled average describes the middle of that range and misrepresents both ends.",
 f"Todo papel mostra razão média acima da unidade, e {len(SIG)} de {len(P)} passam do limiar corrigido. A dispersão é substancial: de {n(MIN_R)} a {n(MAX_R)}. Uma média agregada descreve o meio dessa faixa e representa mal os dois extremos."),
("tab",
 [("Security", "Papel"), ("Events", "Eventos"), ("Mean ratio", "Razão média"),
  ("p (magnitude)", "p (magnitude)"), ("Mean CAR", "CAR médio"),
  ("p (direction)", "p (direção)")],
 linhas, [ORDEM.index("PETR4")]),
("leg",
 f"**Table 1:** Magnitude and direction by security. **Scope:** {len(P)} Brazilian securities with at least {EPP['min_eventos']} material-fact events; {mil(N_TOT)} events; window {EPP['janela']}. Asterisk marks significance under Bonferroni ({n(LIM, 6)}). PETR4, the security of our wider research programme, is shown in bold so that it can be judged alongside the others rather than reported separately.",
 f"**Tabela 1:** Magnitude e direção por papel. **Escopo:** {len(P)} papéis brasileiros com pelo menos {EPP['min_eventos']} eventos de fato relevante; {mil(N_TOT)} eventos; janela {EPP['janela']}. O asterisco marca significância sob Bonferroni ({n(LIM, 6)}). A PETR4, papel do nosso programa de pesquisa mais amplo, aparece em negrito para que possa ser julgada ao lado das demais, e não reportada à parte."),
("sub", "4.2  Direction is absent everywhere",
       "4.2  A direção está ausente em toda parte"),
("p0",
 f"No security shows a significant directional effect. The smallest p-value across the {len(P)} securities is {n(P[MENOR]['direcao']['p'])} ({MENOR}), which fails even the uncorrected five per cent threshold once the correction is applied, and would not have survived it in any case. The mean cumulative abnormal returns are small and change sign across securities.",
 f"Nenhum papel mostra efeito direcional significativo. O menor valor-p entre os {len(P)} papéis é {n(P[MENOR]['direcao']['p'])} ({MENOR}), que não passa nem no limiar de cinco por cento sem correção depois de aplicada a correção, e não teria sobrevivido a ela de todo modo. Os retornos anormais acumulados médios são pequenos e trocam de sinal entre os papéis."),
("fig", "fig2_magnitude_vs_direction.png", 11.5),
("leg",
 "**Figure 2:** The two channels plotted against each other. Every security sits above the no-effect line on magnitude while scattering around zero on direction. Filled markers are the securities significant on magnitude.",
 "**Figura 2:** Os dois canais, um contra o outro. Todo papel fica acima da linha de efeito nulo na magnitude, enquanto se espalha em torno de zero na direção. Os marcadores preenchidos são os papéis significativos em magnitude."),
("p",
 "We read this as structural rather than as a power problem. A material fact is, by its regulatory definition, information capable of influencing price — but the definition says nothing about the sign. A population containing both favourable and unfavourable facts should show dispersion without drift, which is precisely the pattern in Figure 2.",
 "Lemos isso como estrutural, e não como problema de poder estatístico. Um fato relevante é, por definição regulatória, informação capaz de influir na cotação — mas a definição nada diz sobre o sinal. Uma população que contenha fatos favoráveis e desfavoráveis deve mostrar dispersão sem tendência, que é precisamente o padrão da Figura 2."),
("p",
 "The practical implication is worth stating plainly. A trading strategy conditioned on the occurrence of a filing has no directional edge in this sample. A risk model conditioned on the same event has a measurable one.",
 "A implicação prática merece ser dita sem rodeios. Uma estratégia de negociação condicionada à ocorrência de um documento não tem vantagem direcional nesta amostra. Um modelo de risco condicionado ao mesmo evento tem vantagem mensurável."),
("sub", "4.3  The effect is concentrated, not diffuse",
       "4.3  O efeito é concentrado, não difuso"),
("p0",
 f"Within each security the mean conceals its own composition. Dividing the 99th percentile of the ratio by its median gives a simple measure of how far the tail sits from the typical case. The measure ranges from {n(min(CONC.values()), 2)} to {n(max(CONC.values()), 2)}.",
 f"Dentro de cada papel, a média esconde sua própria composição. Dividir o percentil 99 da razão por sua mediana dá uma medida simples de quão longe a cauda está do caso típico. A medida vai de {n(min(CONC.values()), 2)} a {n(max(CONC.values()), 2)}."),
("fig", "fig3_concentration.png", 13.0),
("leg",
 f"**Figure 3:** Concentration of the reaction, measured as the 99th percentile divided by the median. **Scope:** same {len(P)} securities and {mil(N_TOT)} events as Table 1.",
 f"**Figura 3:** Concentração da reação, medida como o percentil 99 dividido pela mediana. **Escopo:** os mesmos {len(P)} papéis e {mil(N_TOT)} eventos da Tabela 1."),
("p",
 f"**A correction we owe the reader.** It would be convenient to report that PETR4, the security of our wider research programme, has the most extreme tail. It does not: the highest 99th percentile belongs to {TOP_P99}, at {n(P[TOP_P99]['magnitude']['p99'], 2)} against {n(P['PETR4']['magnitude']['p99'], 2)}. What PETR4 leads is the concentration ratio, at {n(CONC['PETR4'], 2)}, because its median is the lowest of the group. The two statements are different, and only the second is ours to make.",
 f"**Uma correção que devemos ao leitor.** Seria conveniente reportar que a PETR4, papel do nosso programa de pesquisa mais amplo, tem a cauda mais extrema. Não tem: o maior percentil 99 é de {TOP_P99}, com {n(P[TOP_P99]['magnitude']['p99'], 2)} contra {n(P['PETR4']['magnitude']['p99'], 2)}. O que a PETR4 lidera é a razão de concentração, com {n(CONC['PETR4'], 2)}, porque sua mediana é a mais baixa do grupo. As duas afirmações são diferentes, e só a segunda é nossa para fazer."),
("p",
 "We prefer the concentration ratio on its merits, not because it flatters a particular security: it measures how far the exceptional event sits from the ordinary one, which is the phenomenon we are trying to name. A high 99th percentile in absolute terms can simply reflect a volatile security.",
 "Preferimos a razão de concentração por seus méritos, e não por favorecer um papel: ela mede quão longe o evento excepcional está do ordinário, que é o fenômeno que tentamos nomear. Um percentil 99 alto em termos absolutos pode refletir simplesmente um papel volátil."),

("secao", "5  DISCUSSION", "5  DISCUSSÃO"),
("p0",
 "Three consequences follow for how event studies of disclosure are reported.",
 "Três consequências decorrem para a forma como estudos de evento sobre divulgação são reportados."),
("p",
 "**Pooled averages should be accompanied by their dispersion.** Our aggregate reproduces the published figure exactly, and the per-security results show that the figure describes a range rather than a case. Reporting the range costs a table.",
 "**Médias agregadas deveriam vir acompanhadas de sua dispersão.** Nosso agregado reproduz exatamente o valor publicado, e os resultados por papel mostram que o valor descreve uma faixa, e não um caso. Reportar a faixa custa uma tabela."),
("p",
 "**Decomposition requires correction.** Splitting one study into parts multiplies hypotheses, and uncorrected per-subgroup reporting is a known route to spurious findings. The correction is cheap and its absence is hard to justify.",
 "**Decompor exige corrigir.** Dividir um estudo em partes multiplica hipóteses, e relatar subgrupos sem correção é caminho conhecido para achados espúrios. A correção é barata e sua ausência é difícil de justificar."),
("p",
 "**Magnitude and direction answer different questions and should not be conflated.** A result that is null on direction is not a failed event study; it may be the correct description of a population defined by materiality rather than by sign. Our data suggest that is the case here.",
 "**Magnitude e direção respondem a perguntas diferentes e não devem ser confundidas.** Um resultado nulo na direção não é um estudo de evento fracassado; pode ser a descrição correta de uma população definida por relevância, e não por sinal. Nossos dados sugerem que é esse o caso aqui."),

("secao", "6  CONCLUSION", "6  CONCLUSÃO"),
("p0",
 f"Decomposing an event study of mandatory disclosure across {len(P)} Brazilian securities and {mil(N_TOT)} events, and correcting for {NT} comparisons, we find magnitude significant for {len(SIG)} securities and direction significant for none. The reaction is uneven across issuers and concentrated within each one, with tails reaching {n(max(CONC.values()), 1)} times the median. Markets respond to disclosure by trading more violently, not by moving predictably.",
 f"Decompondo um estudo de evento sobre divulgação obrigatória em {len(P)} papéis brasileiros e {mil(N_TOT)} eventos, e corrigindo para {NT} comparações, encontramos magnitude significativa para {len(SIG)} papéis e direção significativa para nenhum. A reação é desigual entre emissores e concentrada dentro de cada um, com caudas chegando a {n(max(CONC.values()), 1)} vezes a mediana. O mercado responde à divulgação negociando com mais violência, não se movendo de forma previsível."),

("secao", "LIMITATIONS", "LIMITAÇÕES"),
("p0",
 f"**Nine securities.** The decomposition is limited by the requirement of at least {EPP['min_eventos']} events per issuer. Smaller issuers, where the effect might differ most, are precisely those the design cannot evaluate.",
 f"**Nove papéis.** A decomposição é limitada pela exigência de ao menos {EPP['min_eventos']} eventos por emissor. Emissores menores, onde o efeito poderia diferir mais, são precisamente os que o desenho não consegue avaliar."),
("p0",
 "**Bonferroni is conservative.** It controls the family-wise error rate at the cost of power. A less conservative procedure would admit more securities on magnitude; it would not change the directional result, which fails by a wide margin everywhere.",
 "**Bonferroni é conservador.** Controla a taxa de erro familiar ao custo de poder. Um procedimento menos conservador admitiria mais papéis na magnitude; não mudaria o resultado direcional, que falha por ampla margem em toda parte."),
("p0",
 "**Association, not causation.** No one randomises which companies file and when. The temporal ordering is unambiguous and the control is large, but the inference remains observational.",
 "**Associação, não causalidade.** Ninguém sorteia que companhias divulgam e quando. A ordenação temporal é inequívoca e o controle é amplo, mas a inferência permanece observacional."),
("p0",
 "**One market.** Whether the same asymmetry holds in jurisdictions with different disclosure rules is untested here.",
 "**Um mercado.** Se a mesma assimetria vale em jurisdições com regras de divulgação diferentes não é testado aqui."),
]


REFS = [
 "Eugene F. Fama, Lawrence Fisher, Michael C. Jensen, and Richard Roll. 1969. The adjustment of stock prices to new information. International Economic Review, 10(1):1–21.",
 "Stephen J. Brown and Jerold B. Warner. 1985. Using daily stock returns: the case of event studies. Journal of Financial Economics, 14(1):3–31.",
 "A. Craig MacKinlay. 1997. Event studies in economics and finance. Journal of Economic Literature, 35(1):13–39.",
 "Michael Parkinson. 1980. The extreme value method for estimating the variance of the rate of return. The Journal of Business, 53(1):61–65.",
 "Robert F. Engle. 1982. Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. Econometrica, 50(4):987–1007.",
 "Fulvio Corsi. 2009. A simple approximate long-memory model of realized volatility. Journal of Financial Econometrics, 7(2):174–196.",
 "Eugene F. Fama. 1998. Market efficiency, long-term returns, and behavioral finance. Journal of Financial Economics, 49(3):283–306.",
 "Paul Milgrom and Nancy Stokey. 1982. Information, trade and common knowledge. Journal of Economic Theory, 26(1):17–27.",
]

if __name__ == "__main__":
    R.gerar(AQUI,
        corpo=corpo, abstract=abstract, refs=REFS, figdir=AQUI / "figuras",
        titulo=("Magnitude Without Direction: Heterogeneous Market Reaction "
                "to Mandatory Disclosures Across Major Brazilian Stocks",
                "Magnitude sem direção: heterogeneidade da reação a fatos "
                "relevantes entre os maiores papéis do Ibovespa"),
        palavras=(["Event Study", "Market Microstructure",
                   "Multiple Comparisons", "Heterogeneity",
                   "Corporate Disclosure", "Heavy-Tailed Distributions"],
                  ["Estudo de evento", "Microestrutura de mercado",
                   "Comparações múltiplas", "Heterogeneidade",
                   "Divulgação obrigatória", "Distribuições de cauda pesada"]),
        aviso=("WORKING DRAFT — move to the DATA SCITEPRESS template, "
               "anonymise and remove this notice before submitting.",
               "VERSÃO EM PORTUGUÊS, PARA LEITURA — a de submissão é "
               "ARTIGO_EN.docx, porque o DATA exige inglês."))
