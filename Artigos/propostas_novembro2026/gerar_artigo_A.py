# -*- coding: utf-8 -*-
# ==============================================================================
#  ARTIGO A — a PETR4 em perspectiva comparada com cinco papeis de maior peso.
#  Tema 1 da lista dos orientadores.
#  Uso: python gerar_artigo_A.py
# ==============================================================================
from _art import (Artigo, EV, EPP, TOP, PGX, PER,
                  num, pval, pp, pct, JANELA_TESTE, N_TESTE)

A = Artigo()
LIM = EPP["bonferroni"]["limiar"]
SIG = [t for t, v in EPP["papeis"].items() if v["magnitude"]["p"] < LIM]
P4 = EPP["papeis"]["PETR4"]

A.capa(
    "Previsibilidade direcional e magnitude da reação a divulgações obrigatórias: "
    "a PETR4 em perspectiva comparada",
    "Proposta de artigo — tema 1",
    "**Situação do material:** resultados medidos; redação a fazer. Nenhum experimento novo é "
    "necessário. Todas as tabelas deste documento foram geradas a partir dos arquivos de "
    "resultado do projeto.")

# ============================================================================
A.h1("Resumo")
A.p(f"A literatura de previsão com dados textuais concentra-se em índices ou em amostras amplas "
    f"de ações, e a pesquisa de dissertação que origina este trabalho concentra-se em um único "
    f"ativo, a PETR4. Falta a camada intermediária: saber se o comportamento observado em um "
    f"ativo politizado e intensamente noticiado se reproduz nos demais papéis de maior peso do "
    f"mercado. Este artigo compara a PETR4 com cinco das ações de maior participação no índice "
    f"Ibovespa em duas dimensões — a previsibilidade da direção diária e a magnitude da reação às "
    f"divulgações obrigatórias à Comissão de Valores Mobiliários (CVM). Em "
    f"{num(EV['n_eventos'], 0)} eventos de 54 companhias, e em {N_TESTE} pregões de teste por "
    f"papel, encontramos que a dissociação entre direção e magnitude se reproduz: após correção "
    f"para múltiplas comparações, a magnitude é significativa em {len(SIG)} de "
    f"{len(EPP['papeis'])} papéis avaliáveis e a direção em nenhum. O achado próprio, porém, está "
    f"na distribuição: a concentração do efeito na cauda é heterogênea entre papéis, e a PETR4 é "
    f"o caso extremo — reúne a menor mediana "
    f"({num(P4['magnitude']['mediana'], 3)}) e o maior percentil 99 "
    f"({num(P4['magnitude']['p99'], 2)}) do conjunto. O resultado qualifica a validade externa de "
    f"estudos construídos sobre um único ativo e oferece um critério para a escolha do ativo em "
    f"desenhos futuros.")
A.p("**Palavras-chave:** estudo de evento; divulgação obrigatória; previsão de direção; "
    "volatilidade; múltiplas comparações; mercado brasileiro.")

# ============================================================================
A.h1("1 · Introdução e lacuna")
A.p("A hipótese de eficiência de mercado prevê que informação pública não permita retorno anormal "
    "explorável. Trabalhos de análise textual em finanças, desde Tetlock, relatam, no entanto, "
    "associação entre o tom de notícias e o comportamento do preço, com resultados que variam "
    "fortemente conforme o mercado, o ativo e o alvo escolhido.", depois=4)
A.cita("fama_efficient_1970", "malkiel_efficient_2003", "tetlock_giving_2007",
       "tetlock_more_2008", "loughran_textual_2016")
A.p("No mercado brasileiro, a produção disponível é escassa e, em geral, trabalha com um ativo ou "
    "com o índice, raramente com um painel de papéis sob protocolo comum.", depois=4)
A.cita("nizer_metodo_2011", "silva_o_2018", "cardoso_whats_nodate", "narde_classificacao_nodate")
A.p("Essa limitação tem consequência direta: **um resultado nulo em um único ativo é ambíguo**. "
    "Pode indicar que o fenômeno não existe, ou que o ativo escolhido é atípico. A PETR4 é o caso "
    "extremo dessa ambiguidade — é o papel mais noticiado da bolsa brasileira, sujeito "
    "simultaneamente a risco corporativo, a preço de commodity e a intervenção política.")

A.caixa("**A lacuna que este artigo preenche.** Entre o estudo de um ativo e o estudo agregado de "
        "dezenas de papéis falta a comparação **papel a papel, sob protocolo idêntico**, que "
        "permita dizer se o ativo estudado é representativo. É a pergunta que um avaliador formula "
        "ao ler qualquer trabalho de ativo único, e ela não tem resposta publicada para o mercado "
        "brasileiro com divulgações obrigatórias.")

# ============================================================================
A.h1("2 · Perguntas de pesquisa")
A.marc("**Q1.** A ausência de previsibilidade da direção diária observada na PETR4 se reproduz "
       "nos demais papéis de maior peso do Ibovespa?", num_lista=True)
A.marc("**Q2.** A elevação significativa da magnitude da reação às divulgações obrigatórias se "
       "reproduz nesses papéis?", num_lista=True)
A.marc("**Q3.** A forma da distribuição do efeito — concentrada na cauda ou difusa — é a mesma "
       "entre papéis, ou a PETR4 é um caso particular?", num_lista=True)
A.p("As três são falsificáveis e respondidas com dado já coletado. Q3 é a que carrega o conteúdo "
    "próprio do artigo: Q1 e Q2 replicam, Q3 descobre.")

# ============================================================================
A.h1("3 · Dados")
A.p("**Divulgações obrigatórias.** Documentos do sistema de Informações Periódicas e Eventuais da "
    "CVM, obtidos do portal de dados abertos do próprio regulador, sem raspagem de tela. Toda "
    "companhia aberta é obrigada a divulgar fato capaz de influir na cotação, o que faz da "
    "relevância um critério **legal** e não uma escolha do pesquisador — vantagem metodológica "
    f"sobre corpora de notícias. O estudo de evento emprega {num(EV['n_eventos'], 0)} eventos de "
    f"54 companhias com papel negociado, dos quais {num(EV['n_fato_relevante'], 0)} classificados "
    f"pela companhia como Fato Relevante e {num(EV['n_comunicado'], 0)} como Comunicado ao Mercado.")
A.p(f"**Preços.** Série diária de abertura, máxima, mínima, fechamento e volume, de 01/06/2017 a "
    f"15/09/2026, totalizando {num(PER['base_completa']['pregoes_petr4'], 0)} pregões por papel. A "
    f"janela de modelagem reserva os últimos 25% para teste: {JANELA_TESTE}, {N_TESTE} pregões, "
    f"nunca vistos no ajuste.")
A.p("**Seleção dos papéis.** Peso na carteira teórica do Ibovespa, consultada no sistema da B3, "
    "restrita aos papéis já cobertos pela coleta de divulgações e de preços. O critério é "
    "objetivo e replicável, e foi fixado antes da apuração dos resultados.")

_rows = []
for tk in ["PETR4", "VALE3", "ITUB4", "SBSP3", "BBDC4", "B3SA3"]:
    d = TOP["papeis"][tk]
    _rows.append([f"**{tk}**" if tk == "PETR4" else tk,
                  num(d["peso_ibovespa_pct"], 2),
                  num(d["n_eventos_cvm"]["fato_relevante"], 0),
                  num(d["n_eventos_cvm"]["todos"], 0),
                  num(d["majoritaria_teste"] * 100, 2) + "%"])
A.tab("Papéis do estudo: peso no índice, contagem de divulgações e classe majoritária no teste",
      ["Papel", "Peso Ibov. (%)", "Fatos Relevantes", "Divulgações totais", "Classe majoritária"],
      _rows,
      esc="TOP10",
      larguras=[0.9, 1.3, 1.4, 1.4, 1.5],
      nota="A classe majoritária é o adversário correto de qualquer classificador de direção: "
           "é a taxa de acerto de quem sempre aposta no lado mais frequente, sem informação.")

A.alerta("**Ressalva de potência, a declarar no artigo e não em nota de rodapé.** BBDC4 (61 Fatos "
         "Relevantes) e B3SA3 (65) possuem cerca de um oitavo dos eventos da PETR4 (537). O "
         "intervalo de confiança desses papéis é correspondentemente mais largo, e a ausência de "
         "significância neles não deve ser lida como ausência de efeito. Alternativa possível, "
         "registrada e não adotada: substituí-los por BBAS3 (155) e ITSA4 (107), ganhando potência "
         "e perdendo aderência estrita ao critério de peso.")

# ============================================================================
A.h1("4 · Método")
A.h2("4.1 Retorno anormal e magnitude")
A.p("O retorno anormal de cada papel é o resíduo do modelo de mercado, "
    "**R_it = α_i + β_i·R_mt + e_it**, com o Ibovespa como carteira de mercado e com α e β "
    "estimados exclusivamente em janela anterior ao evento. A magnitude é medida pela razão entre "
    "o retorno anormal absoluto observado e o valor absoluto **esperado** de uma normal com o "
    "desvio estimado do próprio papel — isto é, |AR| dividido por σ·√(2/π). A razão igual a 1,000 "
    "significa movimento compatível com um dia comum daquele papel; a padronização pelo σ do papel "
    "é o que torna papéis de volatilidades distintas comparáveis entre si.", depois=4)
A.cita("fama_market_1998", "parkinson_extreme_1980")

A.h2("4.2 Previsão de direção e de volatilidade")
A.p("A direção do pregão seguinte é classificada por máquina de vetores de suporte com núcleo RBF "
    "e por gradient boosting de árvores, sobre atributos defasados: retorno do dia anterior, "
    "volatilidade condicional do dia anterior estimada por GARCH(1,1) com distribuição t de "
    "Student, e o índice de sentimento das divulgações. A volatilidade é prevista pelo modelo "
    "heterogêneo autorregressivo, que combina médias de 1, 5 e 22 pregões. O GARCH não compete com "
    "os classificadores: entra como atributo deles.", depois=4)
A.cita("cortes_support_1995", "chen_xgboost_2016", "bollerslev_generalized_1986",
       "engle_autoregressive_1982", "corsi_simple_2009")
A.p("Todo papel recebe GARCH próprio, divisão cronológica própria e é julgado contra a **sua** "
    "classe majoritária. A divisão é cronológica em 60/15/25, sem embaralhamento de datas.")

A.h2("4.3 Inferência")
A.p(f"Dois cuidados, ambos decisivos para a leitura dos resultados. **Primeiro**, correção para "
    f"múltiplas comparações: o estudo de evento por papel realiza "
    f"{EPP['bonferroni']['n_testes']} testes — duas perguntas em {len(EPP['papeis'])} papéis — de "
    f"modo que o limiar de 5% passa a {num(LIM, 6)} pelo critério de Bonferroni. **Segundo**, nas "
    f"comparações agrupadas, intervalos por bootstrap em blocos de data: reamostram-se datas "
    f"levando todos os papéis, preservando a correlação transversal, que é de 0,486 nos retornos.",
    depois=4)
A.cita("efron_bootstrap_1992")
A.caixa("Sem a primeira correção, o artigo reportaria como descoberta o que a seção 5.3 mostra ser "
        "ruído. Sem a segunda, trataria dez papéis no mesmo dia como dez observações "
        "independentes, o que eles não são.")

# ============================================================================
A.h1("5 · Resultados")

A.h2("5.1 Magnitude e direção, papel a papel")
_lin = []
for tk, v in EPP["papeis"].items():
    sig = v["magnitude"]["p"] < LIM
    _lin.append([f"**{tk}**" if tk == "PETR4" else tk,
                 num(v["n_eventos"], 0),
                 num(v["direcao"]["car_medio_pct"], 4),
                 pval(v["direcao"]["p"], rotulo=False),
                 num(v["magnitude"]["razao_media"], 3),
                 pval(v["magnitude"]["p"], rotulo=False),
                 "**sim**" if sig else "não"])
A.tab("Estudo de evento por papel, Fatos Relevantes, janela do dia do evento e do seguinte",
      ["Papel", "n", "CAR médio (%)", "p (direção)", "Razão", "p (magnitude)",
       "Magnitude significativa?"],
      _lin,
      esc="EPP",
      larguras=[0.75, 0.5, 1.0, 0.85, 0.65, 0.95, 1.4],
      nota=f"Limiar de Bonferroni: {num(LIM, 6)}. ABEV3 foi excluída por dispor de apenas "
           f"{EPP['nao_avaliaveis']['ABEV3']['n_eventos']} Fatos Relevantes, abaixo do mínimo de "
           f"{EPP['min_eventos']} fixado antes da apuração. O recorte reproduz o agregado do "
           f"estudo original com exatidão: razão "
           f"{num(EPP['conferencia_agregado']['razao_media_fr'], 4)} e CAR "
           f"{num(EPP['conferencia_agregado']['car_medio_fr_pct'], 4)}%.")

A.p(f"**Resposta a Q1 e Q2.** A dissociação se reproduz, e de forma assimétrica: a magnitude é "
    f"significativa em **{len(SIG)} dos {len(EPP['papeis'])} papéis avaliáveis** "
    f"({', '.join(SIG)}), enquanto a direção não é significativa em **nenhum**. O nulo direcional "
    f"observado na PETR4 não é peculiaridade dela.")

A.h2("5.2 A forma da distribuição — e o achado do artigo")
_lin2 = []
for tk in SIG:
    v = EPP["papeis"][tk]["magnitude"]
    _lin2.append([f"**{tk}**" if tk == "PETR4" else tk,
                  num(v["razao_media"], 3), num(v["mediana"], 3),
                  num(v["p75"], 3), num(v["p95"], 3), num(v["p99"], 2)])
A.tab("Distribuição da razão de magnitude, nos papéis com efeito significativo",
      ["Papel", "Média", "Mediana", "p75", "p95", "p99"], _lin2,
      esc="**Papéis:** os papéis do estudo de evento desagregado com magnitude significativa após Bonferroni, **PETR4** entre eles. Janela [0,+1], só Fatos Relevantes.",
      larguras=[1.0, 0.9, 0.9, 0.9, 0.9, 0.9],
      nota="Razão de 1,000 equivale a um dia comum do próprio papel. Mediana abaixo de 1,000 "
           "significa que o evento típico move MENOS que um dia comum, e que a média é sustentada "
           "por uma minoria de episódios.")

A.p(f"**Resposta a Q3, e é o resultado próprio deste trabalho.** A concentração na cauda **não** é "
    f"uniforme. Entre os papéis com efeito significativo, a PETR4 reúne simultaneamente a **menor "
    f"mediana** ({num(P4['magnitude']['mediana'], 3)}) e o **maior percentil 99** "
    f"({num(P4['magnitude']['p99'], 2)}). Nos demais quatro papéis a mediana situa-se **acima** de "
    f"1,000: neles o Fato Relevante típico já desloca o preço mais que um dia comum. Na PETR4 o "
    f"evento típico desloca **menos**, e o efeito médio provém integralmente de um subconjunto "
    f"pequeno de episódios.")

A.caixa("**A consequência interpretativa.** Em um ativo cujo efeito se concentra na cauda, um "
        "classificador treinado para prever o pregão comum está aprendendo uma regra que vale para "
        "uma minoria das observações. Isso **ajuda a explicar** por que a previsão direcional "
        "diária fracassa de forma particularmente limpa na PETR4 — e implica que a escolha do "
        "ativo, em desenhos desse tipo, não é neutra.")

A.h2("5.3 Um falso positivo exemplar")
_it = EPP["papeis"]["ITSA4"]
A.p(f"ITSA4 apresenta retorno anormal acumulado médio de "
    f"{pct(_it['direcao']['car_medio_pct'], 4, sinal=True)} com "
    f"{pval(_it['direcao']['p'])} — abaixo do limiar convencional de 5%. **Não sobrevive** ao "
    f"limiar corrigido de {num(LIM, 6)}. O caso merece figurar no artigo pelo seu valor "
    f"demonstrativo: é exatamente o resultado que um desenho sem controle de multiplicidade "
    f"reportaria como evidência de previsibilidade direcional.")

A.h2("5.4 Direção e volatilidade na janela de modelagem")
_lin3 = []
for tk in ["PETR4", "VALE3", "ITUB4", "SBSP3", "BBDC4", "B3SA3"]:
    d = TOP["papeis"][tk]
    maj = d["majoritaria_teste"] * 100
    melhor = max(m["acuracia"] * 100 for arm in d["direcao"].values() for m in arm.values())
    vol = PGX["papeis"][tk]["volatilidade"]["arms"]["HAR + CVM"]["r2os_vs_ancorada"]
    _lin3.append([f"**{tk}**" if tk == "PETR4" else tk,
                  num(maj, 2) + "%", num(melhor, 2) + "%", pp(melhor - maj),
                  pct(vol, 1, sinal=True)])
A.tab("Melhor arranjo de direção contra a classe majoritária, e R²-OS da volatilidade",
      ["Papel", "Classe majoritária", "Melhor arranjo", "Ganho", "R²-OS volatilidade"],
      _lin3,
      esc="TOP10",
      larguras=[1.0, 1.4, 1.3, 1.0, 1.6],
      nota="O R²-OS da volatilidade é medido contra a régua de manter o último valor conhecido com "
           "a mesma informação do modelo. Nenhum ganho direcional desta tabela é significativo; o "
           "conjunto completo de 60 testes nos dez papéis não produz nenhum resultado que "
           "sobreviva à correção de Bonferroni.")
A.p("O contraste entre as duas últimas colunas é a síntese numérica da tese: a mesma arquitetura "
    "que **não** supera o palpite fixo na direção reduz o erro de previsão da volatilidade a "
    "cerca de um oitavo do erro da régua, em todos os papéis.")

# ============================================================================
A.h1("6 · Discussão")
A.p("**Para a literatura de ativo único.** O trabalho fornece a medida que faltava para avaliar a "
    "generalidade de resultados obtidos em um papel. A dissociação direção/magnitude replica, o "
    "que reforça as conclusões desse tipo de estudo; mas a forma da distribuição varia, o que "
    "impõe cautela ao extrapolar magnitudes de um ativo para outro.")
A.p("**Para a escolha do ativo.** A prática corrente seleciona o ativo mais líquido ou mais "
    "noticiado. Os resultados sugerem um critério adicional: a razão entre a mediana e a cauda da "
    "reação. Ativos com mediana abaixo de 1,000 são, por construção, mais hostis a classificadores "
    "diários — o sinal está onde há menos observações.")
A.p("**Para a hipótese de eficiência.** A direção não é previsível nem a partir do documento que o "
    "regulador obriga a divulgar porque é capaz de influir na cotação. É a predição da forma "
    "semiforte de eficiência, verificada num mercado emergente e com uma fonte de relevância "
    "exógena ao pesquisador.", depois=4)
A.cita("fama_efficient_1970")
A.p("**Convergência com a literatura internacional recente.** Trabalhos que relatam ganho com "
    "dados textuais o fazem predominantemente no alvo de volatilidade, e em amostras de centenas "
    "de ações — não no alvo direcional e não em ativo único. Os resultados aqui são consistentes "
    "com esse padrão.", depois=4)
A.cita("halouskova_forecasting_2025", "bodilsen_exploiting_2025", "gros-klusmann_when_2011")

# ============================================================================
A.h1("7 · Limitações")
A.marc("**Potência desigual entre papéis.** Dois dos seis papéis têm menos de 70 Fatos "
       "Relevantes. A ausência de significância neles é inconclusiva, não negativa.")
A.marc("**Concentração setorial.** Três dos seis papéis são do setor financeiro, o que reflete a "
       "composição real do Ibovespa, mas limita qualquer leitura setorial do resultado.")
A.marc("**Alvo diário.** A reação do mercado pode ocorrer em escala intradiária, que o fechamento "
       "diário agrega. O desenho não permite distinguir ausência de efeito de efeito dissipado "
       "dentro do dia.")
A.marc("**Cinco papéis de peso ficaram fora** da coleta — WEGE3, AXIA3, EMBJ3, CPLE3 e ENEV3. A "
       "amostra é objetiva na sua regra, porém não cobre o índice inteiro.")
A.marc("**O índice de sentimento é escalar.** Um número por pregão, derivado da camada de "
       "classificação do codificador. Representações densas do texto não foram testadas.")

# ============================================================================
A.h1("8 · Conclusão")
A.p(f"Comparando a PETR4 com cinco das ações de maior peso do Ibovespa sob protocolo idêntico, "
    f"confirma-se que a dissociação entre direção e magnitude na reação a divulgações obrigatórias "
    f"não é peculiaridade do ativo estudado: a magnitude é significativa em {len(SIG)} de "
    f"{len(EPP['papeis'])} papéis avaliáveis e a direção em nenhum, sob controle de multiplicidade. "
    f"A contribuição própria está na terceira pergunta: a concentração do efeito na cauda é "
    f"heterogênea, e a PETR4 constitui o extremo do conjunto, com a menor mediana e a maior cauda. "
    f"O resultado qualifica a validade externa de estudos de ativo único e sugere que a "
    f"distribuição da reação, e não apenas a liquidez ou a cobertura jornalística, deve informar a "
    f"escolha do ativo.")

# ============================================================================
A.referencias()

A.h1("Apêndice · Estado do material e decisões pendentes")
A.tab("Seções do artigo e situação do material",
      ["Seção", "Material"],
      [["1 Introdução e lacuna", "a escrever (recorte da revisão sistemática já realizada)"],
       ["2 Perguntas de pesquisa", "**pronto** — neste documento"],
       ["3 Dados", "**pronto** — coleta e tabela 1 existentes"],
       ["4 Método", "**pronto** — protocolo do Cap. 3 da dissertação"],
       ["5 Resultados", "**pronto** — tabelas 2 a 5 geradas de resultado medido"],
       ["6 Discussão", "a escrever"],
       ["7 Limitações", "**pronto** — neste documento"],
       ["8 Conclusão", "a escrever"]],
      esc="META",
      larguras=[2.2, 4.4],
      nota="Cinco das oito seções já se escrevem a partir de material existente. Nenhuma execução "
           "de modelo está pendente.")
A.p("**Decisões que dependem dos orientadores:**")
A.marc("A seleção dos cinco papéis: critério de peso (indicado) ou critério de potência "
       "estatística (BBAS3 e ITSA4 em lugar de BBDC4 e B3SA3).")
A.marc("Se desagregar por papel um estudo de evento já executado configura experimento novo, dado "
       "o encerramento da fase experimental.")
A.marc("Veículo e idioma, que determinam extensão e formato das tabelas.")
A.marc("Autoria e ordem.")
A.marc("A referência do critério de Bonferroni precisa ser acrescentada ao references.bib: o "
       "projeto não a possui, e nenhuma chave foi inventada para este documento.")

A.salvar("A_COMPARACAO_PETR4_E_CINCO_PAPEIS.docx")
