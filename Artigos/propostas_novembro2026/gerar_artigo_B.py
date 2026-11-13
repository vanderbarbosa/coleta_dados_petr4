# -*- coding: utf-8 -*-
# ==============================================================================
#  ARTIGO B — a distincao legal entre Fato Relevante e Comunicado ao Mercado
#  tem conteudo informacional? Tema 2 da lista dos orientadores.
#
#  ATENCAO (13/11/2026): o orientando decidiu deixar fora da dissertacao e da
#  apresentacao a obtencao da HORA dos comunicados. Os numeros de volatilidade
#  e volume do Artigo 1 (+9,6%, +16,5%, +18,22%, +36,42%) foram calculados
#  SOMENTE sobre os documentos entregues apos as 17h, portanto DEPENDEM da
#  hora. O corpo deste artigo e construido sobre o estudo de evento por DATA,
#  que nao usa hora; os numeros que dependem dela ficam numa secao apartada e
#  sinalizada, como decisao pendente.
#
#  Uso: python gerar_artigo_B.py
# ==============================================================================
from _art import Artigo, EV, A1, MOV, EPP, num, pval, pct

A = Artigo()
MAG = EV["magnitude"]
DIR = EV["direcao"]
FRCM = EV["fr_vs_cm"]
CAUDA = EV["cauda"]

A.capa(
    "A distinção legal entre Fato Relevante e Comunicado ao Mercado tem conteúdo "
    "informacional? Evidência de 16.437 divulgações obrigatórias",
    "Proposta de artigo — tema 2",
    "**Situação do material:** o corpo do artigo está medido e **não depende da hora de entrega "
    "dos documentos**. A seção 6 reúne, em separado e assinalada, a evidência de volume e de "
    "oscilação que depende da hora — matéria de decisão dos orientadores.")

# ============================================================================
A.h1("Resumo")
A.p(f"A regulação brasileira impõe às companhias abertas uma classificação binária das suas "
    f"divulgações eventuais: o **Fato Relevante**, reservado ao que é capaz de influir na cotação, "
    f"e o **Comunicado ao Mercado**, de caráter informativo. A classificação é feita pela própria "
    f"companhia e não é auditada quanto ao acerto. Este artigo pergunta se essa distinção legal "
    f"tem conteúdo informacional verificável no comportamento do preço. Em "
    f"{num(EV['n_eventos'], 0)} divulgações de 54 companhias com ação negociada, medimos a "
    f"magnitude da reação por retorno anormal padronizado em quatro janelas de evento. A distinção "
    f"se confirma na média: o Fato Relevante produz razão de magnitude de "
    f"{num(MAG['[0,+1]']['Fato Relevante']['razao'], 4)} contra "
    f"{num(MAG['[0,+1]']['Comunicado ao Mercado']['razao'], 4)} do Comunicado, diferença de "
    f"{num(FRCM['dif'], 4)} com {pval(FRCM['p'])}. A distribuição, porém, desmente a média: a "
    f"mediana do Fato Relevante é {num(CAUDA['p50'], 4)} — **o evento legalmente relevante típico "
    f"desloca o preço menos que um dia comum** — contra percentil 99 de "
    f"{num(CAUDA['p99'], 4)}. A direção, em todas as janelas e nas duas categorias, é "
    f"economicamente nula. Concluímos que a presunção legal de relevância é válida em média e "
    f"falsa na maioria dos casos individuais, resultado obtido sem recurso a qualquer modelo de "
    f"sentimento.")
A.p("**Palavras-chave:** divulgação obrigatória; Fato Relevante; estudo de evento; volatilidade; "
    "efeito de cauda; CVM.")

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
A.marc("**Q1.** A magnitude da reação do preço é maior após um Fato Relevante do que após um "
       "Comunicado ao Mercado?", num_lista=True)
A.marc("**Q2.** A direção da reação é previsível a partir da categoria legal?", num_lista=True)
A.marc("**Q3.** O efeito médio representa o caso típico, ou decorre de uma minoria de episódios?",
       num_lista=True)

# ============================================================================
A.h1("3 · Dados")
A.p(f"Divulgações eventuais obtidas do portal de dados abertos da CVM, sem raspagem de tela. A "
    f"amostra do estudo de evento compreende **{num(EV['n_eventos'], 0)} divulgações** de 54 "
    f"companhias com ação negociada na B3, das quais "
    f"**{num(EV['n_fato_relevante'], 0)} Fatos Relevantes** e "
    f"**{num(EV['n_comunicado'], 0)} Comunicados ao Mercado**. A atribuição do documento à "
    f"companhia é exata, por inscrição no cadastro nacional de pessoa jurídica.")
A.p("A série de preços é diária, com abertura, máxima, mínima, fechamento e volume por papel. A "
    "janela de estimação de cada evento precede o evento, de modo que nenhum parâmetro é estimado "
    "com informação posterior a ele.")

A.alerta("**Delimitação explícita de escopo.** O corpo deste artigo emprega a **data** de "
         "divulgação, não a hora. Isso impõe uma limitação que deve ser declarada: não se "
         "distingue o documento divulgado com o mercado aberto daquele divulgado após o "
         "fechamento. A consequência é conservadora — eventuais efeitos ficam diluídos entre o "
         "dia do evento e o seguinte, razão pela qual a janela principal adotada é [0,+1].")

# ============================================================================
A.h1("4 · Método")
A.p("**Retorno anormal.** Para cada papel, o retorno anormal é o resíduo do modelo de mercado "
    "**R_it = α_i + β_i·R_mt + e_it**, com o Ibovespa como carteira de mercado e α e β estimados "
    "em janela anterior ao evento. Descontar o índice é o que separa o movimento próprio da "
    "companhia do movimento geral do mercado.", depois=4)
A.cita("fama_market_1998")
A.p("**Magnitude padronizada.** A medida de magnitude é a razão entre o retorno anormal absoluto "
    "observado e o valor absoluto **esperado** de uma distribuição normal com o desvio estimado do "
    "próprio papel, isto é |AR| ÷ (σ·√(2/π)). O fator √(2/π) converte desvio-padrão em valor "
    "absoluto esperado; sem ele a razão não é interpretável como múltiplo de um dia comum. "
    "**Razão igual a 1,000 significa movimento compatível com um dia comum daquele papel.** A "
    "padronização pelo σ do papel é o que permite comparar companhias de volatilidades distintas.",
    depois=4)
A.cita("parkinson_extreme_1980", "andersen_answering_1998")
A.p("**Direção.** Mede-se o retorno anormal acumulado (CAR) médio, com teste t contra zero, nas "
    "mesmas janelas.")
A.p("**Janelas.** Quatro: o dia do evento [0]; o dia e o seguinte [0,+1], adotada como principal "
    "pela limitação de escopo declarada na seção 3; a janela simétrica [−1,+1], que detecta "
    "antecipação; e [0,+5], que detecta persistência.")

# ============================================================================
A.h1("5 · Resultados")

A.h2("5.1 Magnitude: a distinção legal se confirma")
_lin = []
for jan in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]:
    f = MAG[jan]["Fato Relevante"]
    c = MAG[jan]["Comunicado ao Mercado"]
    _lin.append([jan,
                 f"**{num(f['razao'], 4)}**", pval(f["p"], rotulo=False),
                 num(c["razao"], 4), pval(c["p"], rotulo=False),
                 num(f["razao"] - c["razao"], 4)])
A.tab("Razão de magnitude por categoria legal e janela de evento",
      ["Janela", "Fato Relevante", "p", "Comunicado", "p", "Diferença"],
      _lin, larguras=[0.9, 1.2, 1.0, 1.0, 1.0, 1.0],
      nota=f"n = {num(MAG['[0,+1]']['Fato Relevante']['n'], 0)} Fatos Relevantes e "
           f"{num(MAG['[0,+1]']['Comunicado ao Mercado']['n'], 0)} Comunicados na janela "
           f"principal. Razão de 1,000 equivale a um dia comum do papel.")

A.p(f"**Resposta a Q1: sim.** Em todas as quatro janelas a razão do Fato Relevante supera a do "
    f"Comunicado. Na janela principal, a diferença é de {num(FRCM['dif'], 4)}, com t = "
    f"{num(FRCM['t'], 3)} e {pval(FRCM['p'])}. As duas categorias estão, cada uma, "
    f"significativamente acima de 1,000 — ambas movem o preço — mas **a categoria que a lei "
    f"reserva ao que é capaz de influir na cotação move sistematicamente mais**.")
A.p("Note-se também o decaimento temporal: a razão é maior em [0,+1] e cai em [0,+5], o que é "
    "compatível com absorção da informação em poucos pregões e não com deriva prolongada.")

A.h2("5.2 Direção: nula em todas as janelas")
_lin2 = []
for jan in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]:
    f = DIR[jan]["Fato Relevante"]
    c = DIR[jan]["Comunicado ao Mercado"]
    _lin2.append([jan,
                  num(f["car_medio_pct"], 4), pval(f["p"], rotulo=False),
                  num(c["car_medio_pct"], 4), pval(c["p"], rotulo=False)])
A.tab("Retorno anormal acumulado médio (%) por categoria legal e janela",
      ["Janela", "CAR Fato Relevante", "p", "CAR Comunicado", "p"],
      _lin2, larguras=[1.0, 1.6, 1.0, 1.5, 1.0],
      nota="Valores em pontos percentuais. Os CAR do Comunicado atingem significância convencional "
           "em três janelas, mas com magnitude inferior a um décimo de ponto percentual.")

A.p(f"**Resposta a Q2: não.** No Fato Relevante, os valores-p vão de "
    f"{num(DIR['[0,+1]']['Fato Relevante']['p'], 3)} a "
    f"{num(DIR['[0,+5]']['Fato Relevante']['p'], 3)} — indistinguível de aleatoriedade.")

A.caixa(f"**O Comunicado ao Mercado exige um cuidado de leitura, e o artigo deve enunciá-lo.** Em "
        f"três janelas o CAR do Comunicado atinge significância convencional — na janela principal, "
        f"{pct(DIR['[0,+1]']['Comunicado ao Mercado']['car_medio_pct'], 4, sinal=True)} com "
        f"{pval(DIR['[0,+1]']['Comunicado ao Mercado']['p'])}. **Isso não constitui "
        f"previsibilidade explorável**, por duas razões que devem ser apresentadas juntas: a "
        f"magnitude é inferior a um décimo de ponto percentual, abaixo de qualquer custo de "
        f"transação; e, em uma família de testes com múltiplas janelas e categorias, não sobrevive "
        f"à correção de multiplicidade. **Significância sem magnitude não é achado.**")

A.h2("5.3 A distribuição desmente a média — o achado central")
_lin3 = [["Mediana (p50)", f"**{num(CAUDA['p50'], 4)}**",
          "**o evento legalmente relevante típico move MENOS que um dia comum**"],
         ["p75", num(CAUDA["p75"], 4), "a partir daqui, move mais"],
         ["p90", num(CAUDA["p90"], 4), "mais que o dobro de um dia comum"],
         ["p95", num(CAUDA["p95"], 4), "cerca de três vezes e meia"],
         ["p99", f"**{num(CAUDA['p99'], 4)}**",
          "**quase oito vezes — é aqui que reside o efeito**"],
         ["Média", num(CAUDA["media"], 4), "puxada pela cauda, não representativa do caso típico"]]
A.tab("Distribuição da razão de magnitude dos Fatos Relevantes, janela [0,+1]",
      ["Estatística", "Razão", "Interpretação"], _lin3,
      larguras=[1.3, 1.0, 4.3])

A.p(f"**Resposta a Q3, e é o resultado que dá título ao artigo.** A média de "
    f"{num(CAUDA['media'], 4)} não descreve o caso típico. A mediana é "
    f"{num(CAUDA['p50'], 4)}: **metade dos Fatos Relevantes é seguida de movimento menor que o de "
    f"um dia comum daquele papel.** O efeito agregado provém de uma minoria de episódios "
    f"concentrada na cauda superior, onde a razão chega a {num(CAUDA['p99'], 4)}.")

A.caixa("**A tese que decorre disso:** a presunção legal de relevância é **verdadeira em média e "
        "falsa na maioria dos casos individuais**. A classificação funciona como instrumento "
        "estatístico agregado e falha como previsor do caso particular. E convém sublinhar que "
        "esse resultado foi obtido **sem empregar modelo de sentimento algum** — depende apenas da "
        "categoria legal declarada pela companhia e do comportamento do preço.")

# ============================================================================
A.h1("6 · Evidência complementar que depende da hora de entrega")
A.alerta("**Esta seção é matéria de decisão dos orientadores.** Por decisão do mestrando, a "
         "obtenção da hora oficial de entrega dos documentos foi retirada do escopo da dissertação "
         "e da apresentação. Os números abaixo **dependem dela**: foram calculados apenas sobre os "
         "documentos entregues às 17 horas ou depois, isto é, com o mercado fechado, de modo que a "
         "reação se dá inequivocamente no pregão seguinte. **Incluí-los no artigo reintroduz o "
         "método que foi posto de lado; excluí-los retira do artigo a evidência de volume "
         "negociado, que é parte do tema proposto.** Registramos o conteúdo para que a decisão "
         "seja informada.")

A.p("Sobre o subconjunto de documentos divulgados com o mercado fechado, comparado a "
    f"{num(A1['n_controle'], 0)} pregões sem qualquer divulgação, os efeitos são:")
_lin4 = [["Volatilidade", pct(A1["vol"]["exc"], 1, sinal=True), pval(A1["vol"]["p"], rotulo=False)],
         ["Volume negociado", pct(A1["qtd"]["exc"], 1, sinal=True),
          pval(A1["qtd"]["p"], rotulo=False)],
         ["Direção", "nula", pval(A1["dir"]["p"], rotulo=False)]]
A.tab("Excesso sobre pregões sem divulgação (subconjunto com mercado fechado)",
      ["Medida", "Excesso", "p"], _lin4, larguras=[2.0, 1.4, 1.6])

_c = A1["concreto"]
_lin5 = [["Oscilação intradiária", f"{num(_c['oscilacao_dia']['sem'], 2)}%",
          f"{num(_c['oscilacao_dia']['com'], 2)}%", pct(_c["oscilacao_dia"]["bruto_pct"], 1, True)],
         ["Variação do fechamento", f"{num(_c['variacao_fech']['sem'], 2)}%",
          f"{num(_c['variacao_fech']['com'], 2)}%", pct(_c["variacao_fech"]["bruto_pct"], 1, True)],
         ["Salto na abertura", f"{num(_c['salto_abertura']['sem'], 2)}%",
          f"{num(_c['salto_abertura']['com'], 2)}%",
          pct(_c["salto_abertura"]["bruto_pct"], 1, True)],
         ["Volume negociado", f"{num(_c['volume']['sem'], 2)} mi",
          f"{num(_c['volume']['com'], 2)} mi", pct(_c["volume"]["bruto_pct"], 1, True)]]
A.tab("Grandezas em unidades do mercado, com e sem divulgação na véspera",
      ["Grandeza", "Sem divulgação", "Com divulgação", "Variação"],
      _lin5, larguras=[1.9, 1.5, 1.5, 1.2],
      nota="O salto na abertura é a evidência mais direta de que a informação chega com o mercado "
           "fechado e é precificada na abertura seguinte.")

A.p("**E para a PETR4 isoladamente**, separando os quatro tipos de véspera — nada, apenas notícia "
    "de imprensa, Comunicado ao Mercado, e Fato Relevante com repercussão de imprensa — mede-se "
    "qual combinação efetivamente move o preço:")
_lin6 = []
for g, v in MOV["grupos"].items():
    rot = g.replace("noite de ", "").replace("houve ", "")
    _lin6.append([rot, num(v["vol"]["n"], 0),
                  pct(v["vol"]["excesso_media_pct"], 1, True)
                  + ("*" if v["vol"]["p"] < 0.05 else ""),
                  pct(v["mov"]["excesso_media_pct"], 1, True)
                  + ("*" if v["mov"]["p"] < 0.05 else ""),
                  pct(v["giro"]["excesso_media_pct"], 1, True)
                  + ("*" if v["giro"]["p"] < 0.05 else "")])
A.tab("PETR4: excesso por tipo de véspera, sobre o piso de vésperas sem nada",
      ["Tipo de véspera", "n", "Volatilidade", "Amplitude", "Volume"],
      _lin6, larguras=[2.4, 0.7, 1.3, 1.2, 1.1],
      nota=f"Piso de controle: {num(MOV['n_piso'], 0)} vésperas sem divulgação e sem volume "
           f"relevante de imprensa, em {num(MOV['n'], 0)} pregões. * indica significância a 5% "
           f"antes de correção de multiplicidade.")

A.p("**O padrão é informativo e merece destaque:** nem imprensa isolada nem Comunicado ao Mercado "
    "produzem excesso positivo. Apenas o Fato Relevante move, e move mais quando acompanhado de "
    "repercussão de imprensa. **É a conjunção que carrega informação** — fato sem repercussão e "
    "repercussão sem fato não deslocam o preço.")

# ============================================================================
A.h1("7 · Discussão")
A.p("**Para a regulação.** O resultado oferece uma avaliação empírica de um instrumento "
    "regulatório que, até onde apuramos, não havia sido testado dessa forma no mercado "
    "brasileiro. A classificação binária funciona: separa, em média e com margem ampla, eventos "
    "de maior e de menor impacto. Mas a sua taxa de acerto individual é modesta, o que é "
    "relevante para quem a usa como gatilho de decisão.")
A.p("**Para o desenho de estudos textuais.** A conclusão tem consequência prática direta. "
    "Construir um classificador sobre o conjunto de Fatos Relevantes significa treiná-lo num "
    "conjunto em que metade dos exemplos não exibe o fenômeno que se quer aprender. Isso ajuda a "
    "explicar por que filtros de relevância, repetidamente, não elevam a acurácia direcional: "
    "concentram a amostra sem concentrar o sinal.")
A.p("**Para a hipótese de eficiência.** A ausência de previsibilidade direcional a partir de "
    "documento público e legalmente relevante é a predição da forma semiforte de eficiência, aqui "
    "verificada com uma definição de relevância que não é do pesquisador.", depois=4)
A.cita("fama_efficient_1970", "malkiel_efficient_2003")
A.p("**Convergência com a literatura.** A assimetria entre o alvo de volatilidade, em que o texto "
    "informa, e o alvo direcional, em que não informa, replica o padrão de trabalhos recentes em "
    "mercados desenvolvidos.", depois=4)
A.cita("halouskova_forecasting_2025", "bodilsen_exploiting_2025", "gros-klusmann_when_2011",
       "antweiler_is_2004")

# ============================================================================
A.h1("8 · Limitações")
A.marc("**Data e não hora, no corpo do artigo.** Não se distingue a divulgação intradiária da "
       "noturna, o que dilui efeitos e torna a estimativa conservadora.")
A.marc("**A classificação é autodeclarada.** Mede-se o acerto da declaração da companhia, não a "
       "relevância verdadeira do fato, que é inobservável.")
A.marc("**Modelo de mercado de um fator.** Não há controle por tamanho, valor ou setor; o β "
       "captura apenas exposição ao índice.")
A.marc("**Agregação diária.** Reação dissipada dentro do dia não é distinguível de ausência de "
       "reação.")
A.marc("**Assunto, não corpo do documento.** A classificação textual, quando empregada em "
       "trabalhos correlatos desta pesquisa, incide sobre o campo de assunto, de extensão "
       "reduzida, e não sobre o inteiro teor do documento.")

# ============================================================================
A.h1("9 · Conclusão")
A.p(f"A distinção legal entre Fato Relevante e Comunicado ao Mercado tem conteúdo informacional "
    f"verificável: em {num(EV['n_eventos'], 0)} divulgações de 54 companhias, o Fato Relevante "
    f"produz magnitude de reação significativamente superior, em todas as quatro janelas testadas, "
    f"com {pval(FRCM['p'])} na janela principal. A distinção não se traduz, porém, em "
    f"previsibilidade de direção, que é nula ou economicamente irrelevante em todas as "
    f"configurações. E a média não descreve o caso típico: com mediana de {num(CAUDA['p50'], 4)} "
    f"contra percentil 99 de {num(CAUDA['p99'], 4)}, o efeito concentra-se numa minoria de "
    f"episódios. **A presunção legal de relevância é válida em média e falsa na maioria dos casos "
    f"individuais** — conclusão obtida sem recurso a modelo de sentimento, e que delimita o que "
    f"se pode esperar de filtros de relevância em estudos textuais.")

# ============================================================================
A.referencias()

A.h1("Apêndice · Estado do material e decisões pendentes")
A.tab("Seções do artigo e situação do material",
      ["Seção", "Material"],
      [["1 Introdução", "a escrever"],
       ["2 Perguntas de pesquisa", "**pronto** — neste documento"],
       ["3 Dados", "**pronto**"],
       ["4 Método", "**pronto**"],
       ["5 Resultados (corpo, sem hora)", "**pronto** — tabelas 1 a 3"],
       ["6 Evidência que depende da hora", "**medido**, porém pendente de decisão de escopo"],
       ["7 Discussão", "a escrever"],
       ["8 Limitações", "**pronto** — neste documento"],
       ["9 Conclusão", "a escrever"]],
      larguras=[2.4, 4.2])

A.p("**Decisões que dependem dos orientadores:**")
A.marc("**A mais importante: o que fazer com a seção 6.** Sem ela o artigo perde a evidência de "
       "volume negociado, que é parte do tema proposto; com ela, reintroduz a obtenção da hora, "
       "retirada de escopo. Há uma terceira via: recalcular volume e oscilação por **data** de "
       "evento, sem usar a hora. Isso é estatística descritiva sobre dado já coletado, não "
       "modelagem nova, mas não está executado.")
A.marc("Se a janela principal deve ser [0,+1], como adotado pela limitação de data, ou [0].")
A.marc("Veículo e idioma — o tema tem interesse para público de finanças e de regulação, não "
       "apenas de computação.")
A.marc("Como este artigo se relaciona com o já redigido sobre divulgação obrigatória, para evitar "
       "sobreposição indevida.")
A.marc("A referência do critério de Bonferroni precisa ser acrescentada ao references.bib.")

A.salvar("B_FATO_RELEVANTE_VOLATILIDADE_E_VOLUME.docx")
