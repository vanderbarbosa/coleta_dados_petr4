# -*- coding: utf-8 -*-
# ==============================================================================
#  ARTIGO B — a distincao legal entre Fato Relevante e Comunicado ao Mercado
#  tem conteudo informacional? Tema 2 da lista dos orientadores.
#
#  DECISAO DO ORIENTANDO (13/11/2026, confirmada): "vamos tratar sempre das
#  noticias e comunicados disponibilizados depois do fechamento do pregao como
#  estamos fazendo desde o inicio da pesquisa". O recorte apos o fechamento e,
#  portanto, o DESENHO da pesquisa — nao um complemento. Os resultados de
#  volatilidade e volume sobre esse recorte entram no CORPO do artigo.
#
#  O que permanece fora: o METODO de recuperacao da hora oficial de entrega
#  (o Protocolo de Entrega), retirado de escopo pelo orientando. O artigo
#  afirma o recorte, nao descreve como a hora foi obtida — e o apendice
#  registra que um parecerista vai cobrar essa descricao.
#
#  DUAS MEDIDAS DISTINTAS, nunca intercambiaveis:
#   M1 (recorte apos fechamento) razao do dia de reacao sobre a media da
#      semana anterior (dias -6 a -2). Da volatilidade E volume.
#   M2 (estudo de evento por data) |AR| / (sigma*sqrt(2/pi)), modelo de
#      mercado. Da a cauda e o recorte por papel.
#  M2 entra como confirmacao independente, com normalizacao diferente.
#
#  Uso: python gerar_artigo_B.py
# ==============================================================================
from _art import Artigo, EV, JAN, A1, MOV, num, pval, pct

A = Artigo()
MAG = EV["magnitude"]
DIR = EV["direcao"]
FRCM = EV["fr_vs_cm"]
CAUDA = EV["cauda"]
VC = A1["fr_vs_cm"]["volatilidade (sacolejo)"]
QC = A1["fr_vs_cm"]["volume negociado"]
DPC = A1["dist_por_categoria"]
CONC = A1["concreto"]

A.capa(
    "A distinção legal entre Fato Relevante e Comunicado ao Mercado tem conteúdo "
    "informacional? Evidência de divulgações obrigatórias após o fechamento",
    "Proposta de artigo — tema 2",
    "**Situação do material:** resultados medidos; redação a fazer. O desenho é o da pesquisa "
    "desde o início — apenas divulgações e notícias disponibilizadas **após o fechamento do "
    "pregão**, de modo que a reação ocorre inequivocamente no pregão seguinte.")

# ============================================================================
A.h1("Resumo")
A.p(f"A regulação brasileira impõe às companhias abertas uma classificação binária das suas "
    f"divulgações eventuais: o **Fato Relevante**, reservado ao que é capaz de influir na cotação, "
    f"e o **Comunicado ao Mercado**, de caráter informativo. A classificação é feita pela própria "
    f"companhia e não é auditada quanto ao acerto. Este artigo pergunta se essa distinção legal "
    f"tem conteúdo informacional verificável no comportamento do preço. Restringindo a análise às "
    f"divulgações disponibilizadas **após o fechamento do pregão** — de modo que a reação se dá "
    f"no pregão seguinte, sem ambiguidade de ordem temporal — examinam-se "
    f"{num(A1['n_eventos'], 0)} eventos de {A1['n_papeis']} companhias, contra um controle de "
    f"{num(A1['n_controle'], 0)} pregões sem divulgação alguma. A distinção se confirma e é "
    f"substancial: o Fato Relevante eleva a volatilidade em {pct(VC['exc_fr_pct'], 2, True)} e o "
    f"volume negociado em {pct(QC['exc_fr_pct'], 2, True)}, contra "
    f"{pct(VC['exc_cm_pct'], 2, True)} e {pct(QC['exc_cm_pct'], 2, True)} do Comunicado — razões "
    f"de {num(VC['razao'], 2)} e {num(QC['razao'], 2)} vezes, com {pval(VC['p'])} e "
    f"{pval(QC['p'])}. A direção, em contraste, é nula ({pval(A1['dir']['p'])}). E a distribuição "
    f"qualifica a média: {num(DPC['Fato Relevante']['nao_moveu_pct'], 1)}% dos Fatos Relevantes "
    f"não deslocam o preço acima do normal. Um estudo de evento independente, com normalização "
    f"distinta e sem o recorte horário, confirma o ordenamento "
    f"({num(FRCM['fr'], 4)} contra {num(FRCM['cm'], 4)}, {pval(FRCM['p'])}) e revela cauda "
    f"pronunciada: mediana {num(CAUDA['p50'], 4)} contra percentil 99 de "
    f"{num(CAUDA['p99'], 4)}. Conclui-se que a presunção legal de relevância é válida em média, "
    f"informativa sobre magnitude e volume, silenciosa sobre direção, e falsa para cerca de "
    f"metade dos casos individuais.")
A.p("**Palavras-chave:** divulgação obrigatória; Fato Relevante; estudo de evento; volatilidade; "
    "volume negociado; efeito de cauda; CVM.")

# ============================================================================
A.h1("1 · Introdução")
A.p("Estudos de reação do preço a informação pública enfrentam, invariavelmente, o problema de "
    "definir o que conta como informação relevante. A solução usual é um filtro construído pelo "
    "pesquisador — palavras-chave, menção direta à companhia, taxonomia temática — o que expõe o "
    "desenho à crítica de que a relevância foi definida por quem mede.", depois=4)
A.cita("loughran_when_2011", "loughran_textual_2016", "tetlock_giving_2007")
A.p("A regulação brasileira oferece uma alternativa incomum e, até onde a revisão realizada "
    "alcançou, pouco explorada: a própria companhia é **obrigada por lei** a declarar se o fato "
    "que divulga é capaz de influir na cotação. A relevância passa a ser **exógena ao "
    "pesquisador** — e, mais do que isso, torna-se ela mesma objeto de teste.")

A.caixa("**A pergunta deste artigo.** Não é se a notícia move o preço. É se a **classificação "
        "legal** da notícia, feita pela companhia e não auditada, distingue de fato os eventos que "
        "movem o preço daqueles que não movem. É uma pergunta sobre a qualidade de um instrumento "
        "regulatório, respondida com dado de mercado.")

A.h1("2 · Perguntas de pesquisa")
A.marc("**Q1.** A magnitude da reação do preço e o volume negociado são maiores após um Fato "
       "Relevante do que após um Comunicado ao Mercado?", num_lista=True)
A.marc("**Q2.** A direção da reação é previsível a partir da categoria legal?", num_lista=True)
A.marc("**Q3.** O efeito médio representa o caso típico, ou decorre de uma minoria de episódios?",
       num_lista=True)
A.marc("**Q4.** O efeito é da divulgação obrigatória, da repercussão de imprensa, ou da conjunção "
       "das duas?", num_lista=True)

# ============================================================================
A.h1("3 · Dados e desenho")
A.p(f"**Divulgações.** Documentos eventuais obtidos do portal de dados abertos da CVM, sem "
    f"raspagem de tela, com atribuição exata à companhia pela inscrição no cadastro nacional de "
    f"pessoa jurídica. A amostra compreende **{num(A1['n_eventos'], 0)} eventos** de "
    f"**{A1['n_papeis']} companhias** com ação negociada na B3, no período de {A1['periodo']}, dos "
    f"quais **{num(A1['n_fr'], 0)} Fatos Relevantes** e **{num(A1['n_cm'], 0)} Comunicados ao "
    f"Mercado**.")

A.caixa("**O desenho: apenas divulgações disponibilizadas após o fechamento do pregão.** Esta é a "
        "restrição adotada em toda a pesquisa que origina o artigo, e não um recorte de "
        "conveniência. A sua razão é de identificação: um documento divulgado com o mercado aberto "
        "produz reação que se confunde com o movimento já em curso, e a ordem temporal entre "
        "informação e preço torna-se ambígua. Um documento divulgado com o mercado fechado não "
        "admite essa ambiguidade — **a informação antecede necessariamente o pregão em que se "
        "observa a reação.** É a condição que permite falar de antecedência sem petição de "
        "princípio.")

A.p(f"**Controle.** O piso de comparação são **{num(A1['n_controle'], 0)} pregões** sem qualquer "
    f"divulgação na véspera, nos mesmos papéis e no mesmo período. A amplitude do controle é o que "
    f"confere precisão às estimativas.")
A.p("**Preços.** Série diária por papel, com abertura, máxima, mínima, fechamento e volume "
    "financeiro negociado.")

# ============================================================================
A.h1("4 · Método: duas medidas, deliberadamente distintas")
A.p("O artigo emprega duas medidas de magnitude, de normalizações diferentes, e **não as trata "
    "como intercambiáveis**. A convergência entre elas é o principal argumento de robustez do "
    "trabalho; apresentá-las separadas é o que permite esse argumento.")

A.h2("4.1 Medida principal — razão sobre a semana anterior")
A.p("Para cada evento, a volatilidade e o volume do pregão de reação são divididos pela média dos "
    "mesmos indicadores na semana anterior ao evento, computada na janela de −6 a −2 pregões. A "
    "razão igual a 1,000 significa comportamento idêntico ao da semana precedente do próprio "
    "papel. A normalização pela própria história recente do papel dispensa modelo de "
    "apreçamento e torna comparáveis companhias de volatilidades distintas.", depois=4)
A.cita("parkinson_extreme_1980", "andersen_answering_1998")
A.p("**É esta a medida que fornece volume negociado**, grandeza que o estudo de evento com modelo "
    "de mercado não produz, e que é parte do objeto deste artigo.")

A.h2("4.2 Medida de confirmação — retorno anormal padronizado")
A.p("Independentemente, estima-se o modelo de mercado **R_it = α_i + β_i·R_mt + e_it**, com o "
    "Ibovespa como carteira de mercado e α e β estimados em janela anterior ao evento. A magnitude "
    "é a razão entre o retorno anormal absoluto e o valor absoluto **esperado** de uma normal com "
    "o desvio estimado do papel, isto é |AR| ÷ (σ·√(2/π)). O fator √(2/π) converte desvio-padrão "
    "em valor absoluto esperado; sem ele a razão não é interpretável como múltiplo de um dia "
    "comum.", depois=4)
A.cita("fama_market_1998")
A.p(f"Esta medida é computada sobre o conjunto completo de {num(EV['n_eventos'], 0)} eventos, **sem "
    f"o recorte horário**, e descontando o movimento do índice. Difere da principal em três "
    f"aspectos — normalização, amostra e remoção do fator de mercado — de modo que a concordância "
    f"das duas não é tautológica.")

A.h2("4.3 Direção")
A.p("Retorno médio e retorno anormal acumulado médio, com teste t contra zero, nas janelas do dia "
    "de reação e seguintes.")

# ============================================================================
A.h1("5 · Resultados")

A.h2("5.1 A divulgação obrigatória move o preço — em magnitude e volume, não em direção")
A.tab("Excesso sobre pregões sem divulgação na véspera",
      ["Medida", "Sem divulgação", "Com divulgação", "Excesso", "p"],
      [["Volatilidade", num(A1["vol"]["sem"], 4), num(A1["vol"]["com"], 4),
        pct(A1["vol"]["exc"], 1, True), pval(A1["vol"]["p"], rotulo=False)],
       ["Volume negociado", num(A1["qtd"]["sem"], 4), num(A1["qtd"]["com"], 4),
        pct(A1["qtd"]["exc"], 1, True), pval(A1["qtd"]["p"], rotulo=False)],
       ["Salto na abertura", num(A1["gap"]["sem"], 5), num(A1["gap"]["com"], 5),
        "—", pval(A1["gap"]["p"], rotulo=False)],
       ["**Direção (retorno médio)**", num(A1["dir"]["sem"], 5), num(A1["dir"]["com"], 5),
        "**nula**", pval(A1["dir"]["p"], rotulo=False)]],
      esc="A1",
      larguras=[1.7, 1.3, 1.3, 1.1, 1.2],
      nota=f"Controle de {num(A1['n_controle'], 0)} pregões sem divulgação. As três primeiras "
           f"medidas são razões sobre a média da semana anterior; a direção é o retorno médio.")

A.p("**O contraste desta tabela é a tese do artigo em uma linha.** As grandezas que medem "
    "*quanto* o preço se movimenta — volatilidade, volume, salto na abertura — reagem de forma "
    "inequívoca, com valores-p que não deixam margem. A grandeza que mede *para onde* o preço vai "
    "não reage. O mercado reconhece que algo relevante ocorreu, sem que a divulgação permita "
    "antecipar o sinal do ajuste.")

A.h2("5.2 A distinção legal se confirma, e com margem ampla")
A.tab("Fato Relevante contra Comunicado ao Mercado",
      ["Medida", "Fato Relevante", "Comunicado", "Razão FR/CM", "p"],
      [["Excesso de volatilidade", f"**{pct(VC['exc_fr_pct'], 2, True)}**",
        pct(VC["exc_cm_pct"], 2, True), f"**{num(VC['razao'], 2)}×**",
        pval(VC["p"], rotulo=False)],
       ["Excesso de volume negociado", f"**{pct(QC['exc_fr_pct'], 2, True)}**",
        pct(QC["exc_cm_pct"], 2, True), f"**{num(QC['razao'], 2)}×**",
        pval(QC["p"], rotulo=False)]],
      esc="A1",
      larguras=[2.0, 1.4, 1.2, 1.1, 1.2],
      nota=f"n = {num(VC['n_fr'], 0)} Fatos Relevantes e {num(VC['n_cm'], 0)} Comunicados na "
           f"medida de volatilidade. O valor-p testa a diferença entre as duas categorias.")

A.p(f"**Resposta a Q1: sim, e de forma substancial.** Quando a companhia classifica o documento "
    f"como Fato Relevante, a ação oscila {num(VC['razao'], 2)} vezes mais e é negociada "
    f"{num(QC['razao'], 2)} vezes mais do que quando o classifica como simples Comunicado. **A "
    f"categoria legal tem conteúdo informacional real** — não é formalidade burocrática. É, até "
    f"onde a revisão alcançou, a primeira aferição empírica dessa classificação no mercado "
    f"brasileiro.")

A.h2("5.3 O efeito em unidades do mercado")
A.p("As razões da seção anterior são adimensionais. Traduzidas em grandezas que um participante do "
    "mercado observa:")
A.tab("Grandezas em unidades do mercado, com e sem divulgação na véspera",
      ["Grandeza", "Sem divulgação", "Com divulgação", "Variação", "p"],
      [["Oscilação intradiária", f"{num(CONC['oscilacao_dia']['sem'], 2)}%",
        f"{num(CONC['oscilacao_dia']['com'], 2)}%",
        pct(CONC["oscilacao_dia"]["bruto_pct"], 1, True),
        pval(CONC["oscilacao_dia"]["p"], rotulo=False)],
       ["Variação do fechamento", f"{num(CONC['variacao_fech']['sem'], 2)}%",
        f"{num(CONC['variacao_fech']['com'], 2)}%",
        pct(CONC["variacao_fech"]["bruto_pct"], 1, True),
        pval(CONC["variacao_fech"]["p"], rotulo=False)],
       ["**Salto na abertura**", f"{num(CONC['salto_abertura']['sem'], 2)}%",
        f"{num(CONC['salto_abertura']['com'], 2)}%",
        f"**{pct(CONC['salto_abertura']['bruto_pct'], 1, True)}**",
        pval(CONC["salto_abertura"]["p"], rotulo=False)],
       ["**Volume negociado**", f"{num(CONC['volume']['sem'], 2)} mi",
        f"{num(CONC['volume']['com'], 2)} mi",
        f"**{pct(CONC['volume']['bruto_pct'], 1, True)}**",
        pval(CONC["volume"]["p"], rotulo=False)]],
      esc="A1",
      larguras=[1.8, 1.4, 1.4, 1.1, 1.3])

A.p(f"**Duas linhas merecem destaque.** O **salto na abertura** cresce "
    f"{pct(CONC['salto_abertura']['bruto_pct'], 1, True)} — e é a evidência mais direta de que a "
    f"informação chegou com o mercado fechado e foi precificada na abertura seguinte, o que valida "
    f"o desenho adotado. O **volume negociado** cresce "
    f"{pct(CONC['volume']['bruto_pct'], 1, True)}, de "
    f"{num(CONC['volume']['sem'], 2)} para {num(CONC['volume']['com'], 2)} milhões, com o menor "
    f"valor-p de toda a tabela: o volume é a grandeza que responde com mais nitidez à divulgação "
    f"obrigatória.")

A.h2("5.4 A distribuição qualifica a média — e esta é a contribuição central")
A.tab("Distribuição da razão de magnitude, por categoria legal",
      ["Estatística", "Fato Relevante", "Comunicado ao Mercado"],
      [["n", num(DPC["Fato Relevante"]["n"], 0), num(DPC["Comunicado ao Mercado"]["n"], 0)],
       ["Média", num(DPC["Fato Relevante"]["media"], 3),
        num(DPC["Comunicado ao Mercado"]["media"], 3)],
       ["**Mediana**", f"**{num(DPC['Fato Relevante']['mediana'], 3)}**",
        f"**{num(DPC['Comunicado ao Mercado']['mediana'], 3)}**"],
       ["p75", num(DPC["Fato Relevante"]["p75"], 3),
        num(DPC["Comunicado ao Mercado"]["p75"], 3)],
       ["p90", num(DPC["Fato Relevante"]["p90"], 3),
        num(DPC["Comunicado ao Mercado"]["p90"], 3)],
       ["p99", num(DPC["Fato Relevante"]["p99"], 3),
        num(DPC["Comunicado ao Mercado"]["p99"], 3)],
       ["**Não moveu acima do normal**",
        f"**{num(DPC['Fato Relevante']['nao_moveu_pct'], 1)}%**",
        f"**{num(DPC['Comunicado ao Mercado']['nao_moveu_pct'], 1)}%**"]],
      esc="A1",
      larguras=[2.2, 1.6, 1.9],
      nota="Razão de 1,000 equivale ao comportamento da semana anterior do próprio papel. "
           "A última linha conta os eventos com razão igual ou inferior a 1,000.")

A.p(f"**Resposta a Q3, e é o resultado que dá título ao artigo.** A média do Fato Relevante é "
    f"{num(DPC['Fato Relevante']['media'], 3)}, mas a mediana é "
    f"{num(DPC['Fato Relevante']['mediana'], 3)} e — o número decisivo — "
    f"**{num(DPC['Fato Relevante']['nao_moveu_pct'], 1)}% dos Fatos Relevantes não deslocam o "
    f"preço acima do comportamento normal do papel.** Praticamente metade dos documentos que a lei "
    f"reserva ao que é capaz de influir na cotação não influi de forma detectável.")

A.p(f"Note-se que o ordenamento entre categorias **persiste na distribuição**, e não apenas na "
    f"média: a mediana do Fato Relevante ({num(DPC['Fato Relevante']['mediana'], 3)}) está acima "
    f"de 1,000 e a do Comunicado ({num(DPC['Comunicado ao Mercado']['mediana'], 3)}) está abaixo; "
    f"e a proporção de eventos sem movimento é menor no Fato Relevante "
    f"({num(DPC['Fato Relevante']['nao_moveu_pct'], 1)}% contra "
    f"{num(DPC['Comunicado ao Mercado']['nao_moveu_pct'], 1)}%). **A classificação legal acerta, "
    f"mas acerta por margem estreita no caso individual.**")

A.caixa("**A tese que decorre disso:** a presunção legal de relevância é **verdadeira em média e "
        "falsa em cerca de metade dos casos individuais**. Funciona como instrumento estatístico "
        "agregado e falha como previsor do caso particular. E convém sublinhar que o resultado foi "
        "obtido **sem empregar modelo de sentimento algum** — depende apenas da categoria "
        "declarada pela companhia e do comportamento do preço.")

A.h2("5.5 Divulgação, imprensa, ou a conjunção? O caso da PETR4")
A.p(f"Para o ativo central da pesquisa, é possível separar os quatro tipos de véspera e identificar "
    f"qual combinação efetivamente move o preço. O piso de comparação são "
    f"{num(MOV['n_piso'], 0)} vésperas sem divulgação e sem volume relevante de imprensa, em "
    f"{num(MOV['n'], 0)} pregões.")
_lin6 = []
for g, v in MOV["grupos"].items():
    rot = g.replace("noite de ", "").replace("houve ", "")
    neg = g.startswith("FATO")
    _lin6.append([f"**{rot}**" if neg else rot, num(v["vol"]["n"], 0),
                  pct(v["vol"]["excesso_media_pct"], 1, True)
                  + ("*" if v["vol"]["p"] < 0.05 else ""),
                  pct(v["mov"]["excesso_media_pct"], 1, True)
                  + ("*" if v["mov"]["p"] < 0.05 else ""),
                  pct(v["giro"]["excesso_media_pct"], 1, True)
                  + ("*" if v["giro"]["p"] < 0.05 else "")])
A.tab("PETR4: excesso por tipo de véspera, sobre o piso de vésperas sem nada",
      ["Tipo de véspera", "n", "Volatilidade", "Amplitude", "Volume"],
      _lin6,
      esc="PETR4",
      larguras=[2.5, 0.7, 1.3, 1.2, 1.1],
      nota="* indica significância a 5%. 'Amplitude' é o valor absoluto da variação do fechamento.")

A.p("**Resposta a Q4, e é um achado com conteúdo próprio: nenhum sinal isolado funciona.** Volume "
    "elevado de imprensa, sem divulgação obrigatória, produz excesso **negativo** nas três "
    "medidas. O Comunicado ao Mercado, isoladamente, também. Apenas o Fato Relevante produz "
    "excesso positivo — e produz **mais** quando acompanhado de repercussão de imprensa.")

A.caixa("**É a conjunção que carrega informação.** Fato sem repercussão não desloca o preço; "
        "repercussão sem fato também não. A leitura econômica é direta: a imprensa amplifica a "
        "divulgação obrigatória, mas não a substitui — e o seu volume, por si, é ruído.")

A.h2("5.6 Confirmação independente, com outra normalização")
A.p(f"As seções anteriores empregam a razão sobre a semana anterior. Um estudo de evento "
    f"independente, sobre {num(EV['n_eventos'], 0)} eventos, com retorno anormal padronizado pelo "
    f"modelo de mercado e **sem** o recorte horário, replica o ordenamento das categorias:")
_lin = []
for jan in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]:
    f = MAG[jan]["Fato Relevante"]
    c = MAG[jan]["Comunicado ao Mercado"]
    _lin.append([jan, f"**{num(f['razao'], 4)}**", pval(f["p"], rotulo=False),
                 num(c["razao"], 4), pval(c["p"], rotulo=False),
                 num(f["razao"] - c["razao"], 4)])
A.tab("Razão de magnitude por retorno anormal padronizado, por janela de evento",
      ["Janela", "Fato Relevante", "p", "Comunicado", "p", "Diferença"],
      _lin,
      esc="EV",
      larguras=[0.9, 1.2, 1.0, 1.0, 1.0, 1.0],
      nota=f"Na janela principal, a diferença entre categorias é de {num(FRCM['dif'], 4)}, com "
           f"t = {num(FRCM['t'], 3)} e {pval(FRCM['p'])}. A razão decai de [0,+1] para [0,+5], "
           f"compatível com absorção em poucos pregões e não com deriva prolongada.")

A.p(f"**A concordância é significativa porque as duas medidas diferem em três aspectos** — "
    f"normalização, amostra e remoção do fator de mercado. Que ambas ordenem Fato Relevante acima "
    f"de Comunicado, com {pval(FRCM['p'])} na segunda, afasta a hipótese de o resultado ser "
    f"artefato de uma escolha de medida.")

A.h2("5.6.1 O que cada janela mede, e a decomposição dia a dia")
A.p("As quatro janelas da tabela anterior não são variações de uma mesma medida: **cada uma "
    "responde a uma pergunta distinta**, e é a convergência entre elas que sustenta o resultado "
    "contra a crítica de janela escolhida a posteriori.")
_PJ = JAN["papel_da_janela"]
A.tab("O que cada janela de evento mede",
      ["Janela", "Dias que entram", "Pergunta que responde"],
      [[f"**{j}**" + (" (principal)" if j == "[0,+1]" else ""), _PJ[j]["dias"],
        _PJ[j]["pergunta"]] for j in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]],
      esc="EV", larguras=[1.2, 2.0, 3.2],
      nota="A janela [0,+1] é adotada como principal porque a hora de entrega do documento não é "
           "controlada pelo emissor do dado: um protocolo matinal é precificado no próprio "
           "pregão e um vespertino apenas no seguinte. A janela que contém os dois casos é a "
           "única que não condiciona o resultado à hora da divulgação.")

A.caixa("**Distinção de leitura entre as duas colunas, exigida pela construção das medidas:** o "
        "retorno anormal acumulado é uma **soma** sobre a janela e cresce em módulo com a sua "
        "extensão; a razão de magnitude é uma **média por pregão** e, portanto, **dilui** quando "
        "a janela se estende sobre pregões comuns. A queda de "
        f"{num(JAN['por_categoria']['Fato Relevante']['razao_por_janela']['[0,+1]'], 4)} em "
        f"[0,+1] para "
        f"{num(JAN['por_categoria']['Fato Relevante']['razao_por_janela']['[0,+5]'], 4)} em "
        "[0,+5] é efeito de diluição, não de atenuação do impacto ao longo da semana.")

A.p("Por ser média por pregão, o conjunto das quatro janelas constitui um sistema linear que "
    "admite solução para cada pregão isoladamente, sem reestimação de modelo:")
_FRD = JAN["por_categoria"]["Fato Relevante"]["razao_por_dia"]
_CMD = JAN["por_categoria"]["Comunicado ao Mercado"]["razao_por_dia"]
A.tab("Razão de magnitude por pregão, isolada do sistema das quatro janelas",
      ["Pregão", "Fato Relevante", "Comunicado ao Mercado", "Leitura"],
      [["−1 (véspera)", num(_FRD["dia -1"], 4), num(_CMD["dia -1"], 4),
        "estatisticamente indistinguível de pregão comum"],
       ["0 (dia da divulgação)", num(_FRD["dia 0"], 4), num(_CMD["dia 0"], 4),
        "excesso já presente"],
       ["+1 (pregão seguinte)", f"**{num(_FRD['dia +1'], 4)}**", num(_CMD["dia +1"], 4),
        "**máximo do Fato Relevante**"],
       ["+2 a +5 (média)", num(_FRD["dias +2 a +5 (media)"], 4),
        num(_CMD["dias +2 a +5 (media)"], 4), "retorno ao patamar comum"]],
      esc=f"**Papéis:** as mesmas {JAN['n_companhias']} companhias da tabela anterior, a "
          f"**PETR4** entre elas. **Amostra:** subconjunto com as quatro janelas completas — "
          f"{num(JAN['por_categoria']['Fato Relevante']['n'], 0)} Fatos Relevantes e "
          f"{num(JAN['por_categoria']['Comunicado ao Mercado']['n'], 0)} Comunicados ao Mercado.",
      larguras=[1.6, 1.3, 1.6, 2.4],
      nota="Identidades: dia +1 = 2×[0,+1] − [0]; véspera = 3×[−1,+1] − 2×[0,+1]; média de +2 a "
           "+5 = (6×[0,+5] − 2×[0,+1]) ÷ 4. Calculadas no subconjunto comum, condição para a "
           "validade das identidades. A rotina confere as quatro razões médias contra os valores "
           "reportados na tabela anterior antes de gravar; a maior divergência é de 0,0008. "
           "Fonte: CVM/33_janelas_do_evento.py.")

A.p(f"**Três leituras decorrem da decomposição.** Primeira: a véspera do Fato Relevante marca "
    f"{num(_FRD['dia -1'], 4)}, sem excesso apreciável — não há evidência de vazamento "
    f"sistemático anterior à divulgação, que é exatamente o que a janela [−1,+1] testa. Segunda: "
    f"o máximo não ocorre no dia da divulgação ({num(_FRD['dia 0'], 4)}) e sim no pregão seguinte "
    f"({num(_FRD['dia +1'], 4)}), ordenamento previsto pelo horário de entrega e que justifica a "
    f"escolha de [0,+1]. Terceira: de +2 a +5 a razão retorna a "
    f"{num(_FRD['dias +2 a +5 (media)'], 4)} — o excesso se esgota em dois pregões, sem deriva "
    f"prolongada, que é o que a janela [0,+5] testa.")

A.caixa("**O ordenamento inverso no Comunicado ao Mercado corrobora o mecanismo.** Nele o máximo "
        f"está no dia 0 ({num(_CMD['dia 0'], 4)}) e não em +1 ({num(_CMD['dia +1'], 4)}), "
        "compatível com a sua distribuição horária menos concentrada após o fechamento. A "
        "inversão entre as duas categorias é prevista pelo desenho e não foi imposta a ele.")

A.p("E a medida padronizada expõe a cauda com mais nitidez, por descontar o movimento do mercado:")
_lin3 = [["Mediana (p50)", f"**{num(CAUDA['p50'], 4)}**",
          "**o evento legalmente relevante típico move MENOS que um dia comum**"],
         ["p75", num(CAUDA["p75"], 4), "a partir daqui, move mais"],
         ["p90", num(CAUDA["p90"], 4), "mais que o dobro de um dia comum"],
         ["p95", num(CAUDA["p95"], 4), "cerca de três vezes e meia"],
         ["p99", f"**{num(CAUDA['p99'], 4)}**",
          "**quase oito vezes — é aqui que reside o efeito**"],
         ["Média", num(CAUDA["media"], 4), "puxada pela cauda, não representativa do caso típico"]]
A.tab("Distribuição da razão padronizada dos Fatos Relevantes, janela [0,+1]",
      ["Estatística", "Razão", "Interpretação"], _lin3,
      esc="**Papéis:** as 54 companhias do estudo de evento, a **PETR4** entre elas. "
          "**Amostra:** só os Fatos Relevantes, janela [0,+1], sem recorte de horário.",
      larguras=[1.3, 1.0, 4.3])

A.h2("5.7 Direção: nula também na medida padronizada")
_lin2 = []
for jan in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]:
    f = DIR[jan]["Fato Relevante"]
    c = DIR[jan]["Comunicado ao Mercado"]
    _lin2.append([jan, num(f["car_medio_pct"], 4), pval(f["p"], rotulo=False),
                  num(c["car_medio_pct"], 4), pval(c["p"], rotulo=False)])
A.tab("Retorno anormal acumulado médio (%) por categoria legal e janela",
      ["Janela", "CAR Fato Relevante", "p", "CAR Comunicado", "p"],
      _lin2,
      esc="EV",
      larguras=[1.0, 1.6, 1.0, 1.5, 1.0])

A.p(f"**Resposta a Q2: não.** No Fato Relevante os valores-p vão de "
    f"{num(DIR['[0,+1]']['Fato Relevante']['p'], 3)} a "
    f"{num(DIR['[0,+5]']['Fato Relevante']['p'], 3)} — indistinguível de aleatoriedade, em "
    f"concordância com o retorno médio nulo da seção 5.1.")

A.caixa(f"**O Comunicado ao Mercado exige um cuidado de leitura que o artigo deve enunciar.** Em "
        f"três janelas o seu CAR atinge significância convencional — na janela principal, "
        f"{pct(DIR['[0,+1]']['Comunicado ao Mercado']['car_medio_pct'], 4, sinal=True)} com "
        f"{pval(DIR['[0,+1]']['Comunicado ao Mercado']['p'])}. **Isso não constitui "
        f"previsibilidade explorável**, por duas razões que devem ser apresentadas juntas: a "
        f"magnitude é inferior a um décimo de ponto percentual, abaixo de qualquer custo de "
        f"transação; e, numa família de testes com múltiplas janelas e categorias, não sobrevive à "
        f"correção de multiplicidade. **Significância sem magnitude não é achado.**")

# ============================================================================
A.h1("6 · Discussão")
A.p("**Para a regulação.** O trabalho oferece uma avaliação empírica de um instrumento "
    "regulatório que, até onde apuramos, não havia sido testado dessa forma no mercado "
    "brasileiro. A classificação binária funciona: separa, em média e com margem ampla, eventos de "
    "maior e de menor impacto, tanto em volatilidade quanto em volume. Mas a sua taxa de acerto "
    "individual é modesta — cerca de metade dos Fatos Relevantes não move o preço acima do normal "
    "— o que importa a quem a utiliza como gatilho de decisão ou de supervisão.")
A.p("**Para o desenho de estudos textuais.** A conclusão tem consequência prática direta. "
    "Construir um classificador sobre o conjunto de Fatos Relevantes significa treiná-lo num "
    "conjunto em que metade dos exemplos não exibe o fenômeno que se quer aprender. Isso ajuda a "
    "explicar por que filtros de relevância, repetidamente, não elevam a acurácia direcional: "
    "concentram a amostra sem concentrar o sinal.")
A.p("**Para a hipótese de eficiência.** A ausência de previsibilidade direcional a partir de "
    "documento público e legalmente relevante, divulgado com o mercado fechado e portanto "
    "disponível a todos antes do pregão de reação, é a predição da forma semiforte de eficiência — "
    "aqui verificada com uma definição de relevância que não é do pesquisador.", depois=4)
A.cita("fama_efficient_1970", "malkiel_efficient_2003")
A.p("**Para a leitura do volume.** O volume negociado é, nas nossas medidas, a grandeza que "
    "responde com mais nitidez à divulgação obrigatória — mais que a volatilidade. Isso é "
    "consistente com a interpretação de que o documento resolve desacordo entre participantes: "
    "gera negociação sem gerar direção.", depois=4)
A.cita("antweiler_is_2004", "garcia_sentiment_2013")
A.p("**Convergência com a literatura.** A assimetria entre o alvo de volatilidade, em que o texto "
    "informa, e o alvo direcional, em que não informa, replica o padrão de trabalhos recentes em "
    "mercados desenvolvidos.", depois=4)
A.cita("halouskova_forecasting_2025", "bodilsen_exploiting_2025", "gros-klusmann_when_2011")

# ============================================================================
A.h1("7 · Limitações")
A.marc("**A classificação é autodeclarada.** Mede-se o acerto da declaração da companhia, não a "
       "relevância verdadeira do fato, que é inobservável.")
A.marc("**O recorte após o fechamento delimita o escopo.** As conclusões valem para divulgações "
       "noturnas. Documentos divulgados com o mercado aberto não integram a amostra, e nada aqui "
       "autoriza extrapolar para eles.")
A.marc("**A medida principal não desconta o fator de mercado.** A razão sobre a semana anterior "
       "normaliza pela história do papel, não pelo movimento do índice. A medida de confirmação "
       "corrige isso, e as duas concordam.")
A.marc("**Modelo de mercado de um fator**, na medida de confirmação. Não há controle por tamanho, "
       "valor ou setor.")
A.marc("**Agregação diária.** Reação dissipada dentro do pregão não é distinguível de ausência de "
       "reação.")
A.marc("**Assunto, não inteiro teor.** Quando a classificação textual é empregada em trabalhos "
       "correlatos desta pesquisa, incide sobre o campo de assunto, de extensão reduzida.")

# ============================================================================
A.h1("8 · Conclusão")
A.p(f"A distinção legal entre Fato Relevante e Comunicado ao Mercado tem conteúdo informacional "
    f"verificável. Em {num(A1['n_eventos'], 0)} divulgações noturnas de {A1['n_papeis']} "
    f"companhias, contra {num(A1['n_controle'], 0)} pregões sem evento, o Fato Relevante eleva a "
    f"volatilidade em {pct(VC['exc_fr_pct'], 2, True)} e o volume em "
    f"{pct(QC['exc_fr_pct'], 2, True)}, contra {pct(VC['exc_cm_pct'], 2, True)} e "
    f"{pct(QC['exc_cm_pct'], 2, True)} do Comunicado — razões de {num(VC['razao'], 2)} e "
    f"{num(QC['razao'], 2)} vezes. Um estudo de evento independente, com normalização distinta, "
    f"confirma o ordenamento. A direção, em contraste, é nula em todas as configurações testadas. "
    f"E a média não descreve o caso típico: "
    f"{num(DPC['Fato Relevante']['nao_moveu_pct'], 1)}% dos Fatos Relevantes não deslocam o preço "
    f"acima do normal, e na medida padronizada a mediana ({num(CAUDA['p50'], 4)}) contrasta com o "
    f"percentil 99 ({num(CAUDA['p99'], 4)}). **A presunção legal de relevância é válida em média, "
    f"informativa sobre magnitude e volume, silenciosa sobre direção, e falsa para cerca de metade "
    f"dos casos individuais.** Acrescente-se que nenhum sinal isolado move o preço: é a conjunção "
    f"entre divulgação obrigatória e repercussão de imprensa que carrega informação. Todo o "
    f"resultado foi obtido sem recurso a modelo de sentimento, e delimita o que se pode esperar de "
    f"filtros de relevância em estudos textuais.")

# ============================================================================
A.referencias()

A.h1("Apêndice · Estado do material e decisões pendentes")
A.tab("Seções do artigo e situação do material",
      ["Seção", "Material"],
      [["1 Introdução", "a escrever"],
       ["2 Perguntas de pesquisa", "**pronto** — neste documento"],
       ["3 Dados e desenho", "**pronto**"],
       ["4 Método (duas medidas)", "**pronto**"],
       ["5 Resultados", "**pronto** — tabelas 1 a 7, de resultado medido"],
       ["6 Discussão", "a escrever"],
       ["7 Limitações", "**pronto** — neste documento"],
       ["8 Conclusão", "a escrever"]],
      esc="META",
      larguras=[2.3, 4.3],
      nota="Nenhuma execução de modelo está pendente. Cinco das oito seções já se escrevem a "
           "partir de material existente.")

A.alerta("**Uma decisão que precisa ser tomada antes de submeter, e não antes de apresentar.** O "
         "artigo afirma que as divulgações analisadas foram disponibilizadas após o fechamento do "
         "pregão, o que é o desenho da pesquisa. Mas **não descreve como a hora de divulgação foi "
         "determinada** — por decisão de escopo dos orientadores. Em avaliação por pares essa "
         "descrição será cobrada: é a condição de replicabilidade do recorte, e um parecerista "
         "atento a formulará na primeira leitura. Para a apresentação ao programa a omissão é "
         "inconsequente; para submissão, não. Três saídas possíveis: descrever o procedimento numa "
         "subseção de dados; remeter a trabalho anterior que o descreva; ou reformular o artigo "
         "sobre a amostra por data, abandonando a evidência de volume, que é parte do tema.")

A.p("**Outras decisões que dependem dos orientadores:**")
A.marc("Se a medida principal deve ser a razão sobre a semana anterior, como adotado — ela é a "
       "única que fornece volume — ou o retorno anormal padronizado, que desconta o índice.")
A.marc("Se a seção 5.5, restrita à PETR4, deve permanecer num artigo cujas demais seções cobrem "
       "56 companhias. A favor: é a única evidência sobre a conjunção com imprensa. Contra: "
       "quebra a unidade da amostra.")
A.marc("Veículo e idioma — o tema interessa a público de finanças e de regulação, não apenas de "
       "computação.")
A.marc("A referência do critério de Bonferroni precisa ser acrescentada ao references.bib.")

A.salvar("B_FATO_RELEVANTE_VOLATILIDADE_E_VOLUME.docx")
