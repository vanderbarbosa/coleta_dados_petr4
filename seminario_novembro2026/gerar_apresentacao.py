# -*- coding: utf-8 -*-
# ==============================================================================
#  gerar_apresentacao.py — monta o deck do Seminario de novembro/2026.
#
#  Carrega o toolkit e os dados reais de _ppt_nov.py, atualiza os slides que ja
#  existiam no deck de julho e acrescenta as secoes novas: a evolucao da
#  pesquisa, os resultados dos experimentos, as conclusoes e o cronograma com a
#  defesa prevista para marco/2027.
#
#  Uso: python gerar_apresentacao.py
# ==============================================================================
from pptx.util import Pt, Inches

from _ppt_nov import (prs, OUT, A1, EV, MOV, TOP, PGX, SIM, PAN, REX, PER,
                      TICKERS, JANELA, N_TESTE, ANOS, num, pc, pp, pval, dbr,
                      CINZA, troca_corpo, novo_conteudo, add_tabela, add_divisor,
                      nota_rodape, marca_escopo_por_titulo, faixa_destaque,
                      idx_titulo)
from _escopo import N_CIAS_EV
FOCO = __import__("_ppt_nov").FOCO

# ============================================================================
#  1) CAPA E AGENDA
# ============================================================================
for sh in prs.slides[0].shapes:
    if sh.has_text_frame and sh.text_frame.text.strip().startswith("Vanderlei"):
        p = sh.text_frame.add_paragraph()
        r = p.add_run()
        r.text = "Seminário de Acompanhamento · PPGIa/PUCPR · novembro de 2026"
        r.font.size = Pt(14)
        r.font.italic = True
        r.font.color.rgb = CINZA
        break

troca_corpo(
    "Estrutura da Apresentação",
    [("1 · Introdução e Motivação", "o problema, a PETR4 e a lacuna da literatura."),
     ("2 · Perguntas, Objetivos e Hipóteses", "o que a pesquisa se propôs a responder."),
     ("3 · Fundamentação e Trabalhos Relacionados", "conceitos e a revisão sistemática."),
     ("4 · Método", "dados, arquitetura, algoritmos e métricas."),
     ("5 · A evolução desde julho de 2026",
      "a fonte oficial da CVM, dez ativos e o novo alvo.   [NOVO]"),
     ("6 · Resultados dos Experimentos",
      "o que foi medido e o que resistiu ao teste.   [NOVO]"),
     ("7 · Conclusões",
      "resposta a cada pergunta e veredito das hipóteses.   [NOVO]"),
     ("8 · Cronograma e Defesa",
      "próximas etapas e a data prevista: março de 2027.   [NOVO]")],
    sz_label=17, sz_desc=15, space=11)

# ============================================================================
#  2) CONCEITOS FUNDAMENTAIS — acrescenta o que entrou depois de julho
# ============================================================================
troca_corpo(
    "Conceitos Fundamentais",
    [("FinBERT-PT-BR", "Transformer (BERTimbau ajustado a finanças) que lê o texto e devolve a "
                       "probabilidade de ser positivo, negativo ou neutro."),
     ("GARCH(1,1)", "Estima a volatilidade condicional (o risco) e capta o agrupamento de "
                    "turbulência. Entra como ATRIBUTO do classificador — não compete com ele."),
     ("HAR (Corsi, 2009)", "Referência de volatilidade: combina as médias de 1, 5 e 22 pregões. "
                           "É a régua a bater na previsão de risco.   [NOVO]"),
     ("Prophet (Taylor e Letham, 2018)", "Modelo de série temporal que separa tendência de "
                                         "sazonalidade de calendário. Método alternativo e "
                                         "independente.   [NOVO]"),
     ("SVM e XGBoost", "Os dois classificadores da direção (alta/baixa) — caminhos distintos "
                       "para a mesma pergunta."),
     ("Modelo de mercado", "R = α + β·R_Ibovespa + e. O resíduo é o retorno ANORMAL: a parte do "
                           "movimento que é do papel, não da bolsa.   [NOVO]"),
     ("Bootstrap em blocos de data", "Reamostra DATAS levando todos os papéis, preservando a "
                                     "correlação entre eles.   [NOVO]")],
    sz_label=16, sz_desc=13, space=8)

# ============================================================================
#  3) SECAO NOVA — A EVOLUCAO DESDE JULHO DE 2026
# ============================================================================
add_divisor("A Evolução desde Julho de 2026", depois_de="Métricas de Avaliação")

add_tabela(
    "O que mudou desde julho",
    "à esquerda, o que foi apresentado em julho; à direita, o estado atual da pesquisa.",
    ["Dimensão", "Seminário de julho/2026", "Agora (novembro/2026)"],
    [["Ativos estudados", "1 (PETR4)", "56 no estudo de evento · 10 na modelagem"],
     ["Fonte do texto", "261.960 notícias de 5 portais",
      f"+ {num(A1['n_docs_cvm'], 0)} comunicados OFICIAIS da CVM"],
     ["Relevância do texto", "taxonomia de 152 termos (nossa)", "presunção legal (Res. CVM 44)"],
     ["Marcação de hora", "hora de publicação do portal",
      f"hora OFICIAL de entrega ({num(A1['n_com_hora'], 0)} recibos)"],
     ["Modelos comparados", "SVM e XGBoost", "+ HAR, Prophet e modelo de painel"],
     ["Alvo da direção", "retorno bruto", "retorno ANORMAL (desconta o Ibovespa)"],
     ["Inferência", "binomial e McNemar", "+ bootstrap em blocos de data e Bonferroni"],
     ["Testes acumulados", "cerca de 12", "132 — limiar corrigido para 0,000379"]],
    depois_de="A Evolução desde Julho de 2026",
    esc="**Papéis:** à esquerda, só a PETR4; à direita, 56 companhias no estudo de evento e dez na modelagem",
    larguras=[2.5, 4.2, 4.8], sz=12, alt_tab=4.0,
    nota="Fonte: elaborado pelo autor. Nenhum resultado de julho foi descartado: a pesquisa foi "
         "estendida e submetida a testes mais exigentes.")

novo_conteudo(
    "A nova fonte: dados abertos da CVM",
    [("O que é", "toda companhia aberta é obrigada por lei (Resolução CVM 44) a divulgar qualquer "
                 "fato capaz de influir na cotação. Esses documentos são públicos e estruturados."),
     ("O que coletamos",
      f"{num(A1['n_docs_cvm'], 0)} documentos COLETADOS de {A1['periodo']}, de {A1['n_papeis']} "
      f"companhias com papel na B3 — 5.628 Fatos Relevantes e 14.793 Comunicados ao Mercado. "
      f"Dos coletados, {num(A1['n_eventos'], 0)} entram na análise após o recorte de desenho."),
     ("Por que é superior ao corpus de jornal",
      "a relevância vem da LEI, não de um filtro nosso; a atribuição à empresa é exata, por CNPJ; "
      "e o poder estatístico sobe de 1 para 56 papéis — que era a nossa fraqueza frente à literatura."),
     ("Sem raspagem de tela",
      "arquivos oficiais em dados.cvm.gov.br/dados/CIA_ABERTA/DOC/IPE, o portal de dados abertos "
      "do próprio regulador."),
     ("A crítica que isso responde",
      "não é mais o pesquisador que decide se a notícia era relevante. É o regulador.")],
    depois_de="O que mudou desde julho", sz_label=16, sz_desc=14, space=11)

novo_conteudo(
    "O relógio da CVM — como obtivemos a hora oficial",
    [("O problema", "a planilha de dados abertos traz a DATA, não a hora. Sem hora não se sabe se o "
                    "comunicado saiu antes ou depois do pregão — e o estudo depende disso."),
     ("A solução, em três passos",
      "a planilha traz um link com um número de sequência; esse número consulta o método público de "
      "Protocolo de Entrega da CVM; e o recibo traz a hora exata (ex.: 03/01/2018 07:20:19)."),
     ("A hora nunca esteve escondida",
      "não está na planilha, está no recibo — e a planilha aponta para ele. Nada foi contornado: "
      "o captcha da tela está desligado pela própria CVM."),
     ("Três validações",
      f"a data do recibo coincide com a da planilha em 100% dos casos; cobertura de "
      f"{num(A1['n_com_hora'], 0)} de {num(A1['n_docs_cvm'], 0)} documentos; e a hora PREVÊ em qual "
      f"pregão o mercado reage ({pval(3e-23)}) — o que não ocorreria se o dado fosse espúrio."),
     ("Produto", "Artigo 1 — “O relógio da CVM: divulgação obrigatória e reação do preço”, "
                 "cerca de 3.600 palavras e 6 tabelas, escrito e em revisão.")],
    depois_de="A nova fonte: dados abertos da CVM", sz_label=16, sz_desc=14, space=10,
    nota="Método documentado em Artigos/Artigo_1_O_Relogio_da_CVM/03_COMO_OBTIVEMOS_A_HORA.md")

novo_conteudo(
    "De um ativo para dez — e por quê",
    [("A crítica que isso responde",
      "um resultado nulo em UM ativo pode ser peculiaridade daquele ativo. Em dez dos mais "
      "líquidos do índice, é padrão."),
     ("Critério objetivo, não escolha do autor",
      "peso teórico OFICIAL do Ibovespa, consultado no endpoint da B3, restrito aos papéis que já "
      "tinham comunicado da CVM e preço coletados."),
     ("Os dez", "VALE3, ITUB4, PETR4, SBSP3, BBDC4, B3SA3, ITSA4, BPAC11, BBAS3 e ABEV3."),
     ("O que ficou de fora, e é honesto dizer",
      "WEGE3, AXIA3 (ex-Eletrobras), EMBJ3, CPLE3 e ENEV3 — papéis grandes do índice sem dado "
      "coletado. Incluí-los exige coleta nova, não está feito."),
     ("Cada papel tem o seu próprio modelo",
      "GARCH(1,1) estimado por papel, split cronológico por papel, e a classe majoritária de CADA "
      "papel como adversário. Agregar sem isso seria comparar com a régua errada."),
     ("A janela de teste",
      f"{JANELA} — {N_TESTE} pregões por papel, {ANOS} anos, nunca vistos no treino.")],
    depois_de="O relógio da CVM — como obtivemos a hora oficial",
    sz_label=16, sz_desc=13, space=9)

novo_conteudo(
    "A medição do alvo: também sobre o retorno anormal",
    [("O que NÃO mudou — e convém dizer primeiro",
      "o objetivo sempre foi a direção da PETR4, do ATIVO. Prever o índice nunca foi objetivo "
      "desta pesquisa, em nenhum experimento."),
     ("O problema encontrado",
      "o estudo de evento descontava o Ibovespa pelo modelo de mercado, mas os experimentos de "
      "Machine Learning avaliavam o acerto sobre o retorno BRUTO: as duas metades da pesquisa "
      "mediam coisas diferentes."),
     ("A correção",
      "avaliar o mesmo alvo também sobre o retorno ANORMAL: R − α − β·R_Ibovespa, com α e β "
      "estimados SÓ no treino."),
     ("Por que importa para a MEDIÇÃO",
      "o retorno de qualquer ação tem uma parcela que acompanha o mercado. Avaliado sobre o bruto, "
      "parte do acerto vem de movimento do índice — que nenhum comunicado da empresa explicaria."),
     ("Os betas estimados, todos plausíveis",
      f"PETR4 {num(PAN['betas']['PETR4'], 2)} · BPAC11 {num(PAN['betas']['BPAC11'], 2)} · "
      f"BBAS3 {num(PAN['betas']['BBAS3'], 2)} · ITUB4 {num(PAN['betas']['ITUB4'], 2)} · "
      f"VALE3 {num(PAN['betas']['VALE3'], 2)} · ABEV3 {num(PAN['betas']['ABEV3'], 2)} "
      f"(defensiva, como se espera)."),
     ("O efeito, adiantado aqui",
      "inverteu o sinal dos resultados — de 0 braços positivos para 5 de 8. Nenhum significativo. "
      "O resultado principal continua sendo o do retorno bruto, que é o objetivo declarado.")],
    depois_de="De um ativo para dez — e por quê", sz_label=15, sz_desc=12.5, space=7)

novo_conteudo(
    "Rigor estatístico: o que foi endurecido",
    [("O adversário correto",
      "não é 50%, é a CLASSE MAJORITÁRIA de cada papel no seu período. Se a ação sobe em 53% dos "
      "pregões, quem disser “sobe” todo dia acerta 53% sem ler nada e sem calcular nada."),
     ("Múltiplas comparações (Bonferroni)",
      "132 testes acumulados ao longo da pesquisa. O limiar de 5% passa a ser 0,05/132 = 0,000379. "
      "Um p de 0,01 isolado NÃO é descoberta quando se fizeram 132 testes."),
     ("Bootstrap em blocos de data",
      "2.000 reamostras, sorteando DATAS e levando todos os papéis — para não supor que papéis "
      "diferentes no mesmo dia sejam observações independentes."),
     ("Uma correção que fiz em mim mesmo",
      "havíamos alertado que os intervalos agrupados estariam otimistas em 2,3×, calculando pela "
      "correlação dos RETORNOS. O que importa é a correlação do ACERTO: medida, a inflação real "
      "é de 1,05× — os intervalos anteriores estavam substancialmente corretos."),
     ("A régua justa para cada modelo",
      "comparar o Prophet (que vê 21 pregões atrás) com uma régua que vê ontem é desleal. Criamos "
      "a “ingênua ancorada”: mesma informação, comparação leal.")],
    depois_de="A medição do alvo: também sobre o retorno anormal", sz_label=16, sz_desc=13, space=9)

# ============================================================================
#  4) RESULTADOS DOS EXPERIMENTOS
# ============================================================================
# o divisor de julho dizia "Preliminares"; agora os resultados estao fechados
_div = prs.slides[__import__("_ppt").slide_index_by_text(prs, "Resultados Preliminares")]
__import__("_ppt").set_title_text(__import__("_ppt").find_title(_div),
                                  "Resultados dos Experimentos")

# ── 4.1 Estudo de evento na CVM ─────────────────────────────────────────────
_mag = EV["magnitude"]["[0,+1]"]
add_tabela(
    "Estudo de evento na CVM — o que o comunicado faz com o preço",
    # dizia "{A1['n_papeis']} papéis" — e A1['n_papeis'] e 56, que e a contagem da COLETA.
    # O estudo de evento roda em 54 companhias: as que tem preco e janela de estimacao
    # utilizaveis. Conferido em 20/11/2026 contra _ar_por_evento.csv.
    f"{num(EV['n_eventos'], 0)} eventos, {N_CIAS_EV} companhias, modelo de mercado (desconta o "
    f"Ibovespa). DIREÇÃO = o preço sobe ou desce? MAGNITUDE = o preço sacode mais que o normal?",
    ["Pergunta", "Fato Relevante", "Comunicado ao Mercado", "Veredito"],
    [["Direção — o preço sobe?",
      f"{pc(EV['direcao']['[0,+1]']['Fato Relevante']['car_medio_pct'], 4, True)} · "
      f"{pval(EV['direcao']['[0,+1]']['Fato Relevante']['p'])}",
      f"{pc(EV['direcao']['[0,+1]']['Comunicado ao Mercado']['car_medio_pct'], 4, True)} · "
      f"{pval(EV['direcao']['[0,+1]']['Comunicado ao Mercado']['p'])}",
      "NADA de útil"],
     ["Magnitude — o preço sacode?",
      f"{num(_mag['Fato Relevante']['razao'], 3)}× · {pval(_mag['Fato Relevante']['p'])}",
      f"{num(_mag['Comunicado ao Mercado']['razao'], 3)}× · {pval(_mag['Comunicado ao Mercado']['p'])}",
      "FORTE"]],
    depois_de="Sentimento × Volatilidade",
    esc="EV",
    larguras=[3.0, 3.3, 3.3, 1.5], sz=13, alt_tab=1.5, top_tab=2.9,
    nota="Fonte: CVM/03_estudo_de_evento.py. Janela [0,+1]: o dia do comunicado e o seguinte. "
         "ATENÇÃO ao p=0,016 do Comunicado ao Mercado: é estatisticamente detectável, mas o efeito "
         "é de −0,09% — economicamente nulo, e não sobrevive à correção por múltiplas comparações "
         "(limiar 0,000379). Significância sem magnitude não é achado.")

novo_conteudo(
    "A leitura do estudo de evento",
    [("Direção: nada, e é um achado",
      "nem o documento que o REGULADOR obriga a divulgar porque é “capaz de influir na cotação” "
      "prevê se o preço vai subir ou descer. Os valores-p vão de 0,64 a 0,99."),
     ("Magnitude: forte e inequívoca",
      f"o preço sacode {pc((_mag['Fato Relevante']['razao'] - 1) * 100, 1)} mais que o normal depois de "
      f"um Fato Relevante, com {pval(_mag['Fato Relevante']['p'])}. Não é marginal: é uma das "
      "evidências mais sólidas da pesquisa."),
     ("A tese sai generalizada",
      "não é o sentimento que só importa nos extremos — é a NOTÍCIA, mesmo a legalmente relevante. "
      "E isso foi demonstrado sem usar modelo de sentimento nenhum."),
     ("Por que isso reforça a dissertação",
      "a tese central (o texto informa o RISCO, não a DIREÇÃO) passou a ter uma segunda "
      "demonstração, por um método inteiramente independente do pipeline de ML.")],
    depois_de="Estudo de evento na CVM — o que o comunicado faz com o preço",
    sz_label=16, sz_desc=14, space=13)

add_tabela(
    "A lei acerta: Fato Relevante × Comunicado ao Mercado",
    "a CVM distingue o “Fato Relevante” (capaz de mover o preço) do “Comunicado ao Mercado” "
    "(informativo). A pergunta: essa distinção legal se confirma nos dados?",
    ["Medida", "Fato Relevante", "Comunicado ao Mercado", "Razão", "Significância"],
    [["Excesso de volatilidade",
      pc(A1["fr_vs_cm"]["volatilidade (sacolejo)"]["exc_fr_pct"], 2, True),
      pc(A1["fr_vs_cm"]["volatilidade (sacolejo)"]["exc_cm_pct"], 2, True),
      f"{num(A1['fr_vs_cm']['volatilidade (sacolejo)']['razao'], 2)}×",
      pval(A1["fr_vs_cm"]["volatilidade (sacolejo)"]["p"])],
     ["Excesso de volume negociado",
      pc(A1["fr_vs_cm"]["volume negociado"]["exc_fr_pct"], 2, True),
      pc(A1["fr_vs_cm"]["volume negociado"]["exc_cm_pct"], 2, True),
      f"{num(A1['fr_vs_cm']['volume negociado']['razao'], 2)}×",
      pval(A1["fr_vs_cm"]["volume negociado"]["p"])]],
    depois_de="A leitura do estudo de evento",
    esc="A1",
    larguras=[3.0, 2.1, 2.5, 1.1, 2.2], sz=13, alt_tab=1.5, top_tab=2.9,
    nota=f"Fonte: Artigo 1, {num(A1['n_fr'], 0)} Fatos Relevantes contra {num(A1['n_cm'], 0)} "
         f"Comunicados ao Mercado, com hora oficial de entrega. Controle: "
         f"{num(A1['n_controle'], 0)} pregões sem evento.")

add_tabela(
    "O efeito de cauda — a mediana desmente a média",
    "a média do Fato Relevante é 1,33× (sacode 33% mais). Mas a distribuição conta outra história: "
    "cada linha é um percentil da razão de volatilidade. 1,00× = dia comum.",
    ["Percentil", "Razão de volatilidade", "O que significa"],
    [["Mediana (p50)", f"{num(EV['cauda']['p50'], 3)}×",
      "o Fato Relevante TÍPICO sacode MENOS que um dia comum"],
     ["p75", f"{num(EV['cauda']['p75'], 3)}×", "a partir daqui, sacode mais"],
     ["p90", f"{num(EV['cauda']['p90'], 3)}×", "sacode mais que o dobro"],
     ["p95", f"{num(EV['cauda']['p95'], 3)}×", "três vezes e meia"],
     ["p99", f"{num(EV['cauda']['p99'], 3)}×", "quase oito vezes — é aqui que o efeito vive"]],
    depois_de="A lei acerta: Fato Relevante × Comunicado ao Mercado",
    esc="**Papéis:** 54 companhias da B3 (PETR4 incluída) · só os Fatos Relevantes · janela [0,+1]",
    larguras=[2.2, 2.6, 5.6], sz=13, alt_tab=2.9, destaque={1, 5},
    nota="Fonte: CVM/03_estudo_de_evento.py. A média de 1,33× é puxada por uma minoria de eventos: "
         "a presunção legal de relevância é válida EM MÉDIA e falsa na MAIORIA dos casos individuais.")

add_tabela(
    "Em quanto por cento a notícia move a PETR4",
    f"PETR4, {num(MOV['n'], 0)} pregões. Cada linha compara um tipo de noite contra o piso de "
    f"{num(MOV['n_piso'], 0)} noites em que não houve nada — nem comunicado, nem muita notícia.",
    ["Tipo de noite", "Volatilidade", "Tamanho da variação", "Volume"],
    [[g.replace("noite de ", "").replace("houve ", ""),
      f"{pc(v['vol']['excesso_media_pct'], 1, True)}"
      + ("  *" if v["vol"]["p"] < 0.05 else ""),
      f"{pc(v['mov']['excesso_media_pct'], 1, True)}"
      + ("  *" if v["mov"]["p"] < 0.05 else ""),
      f"{pc(v['giro']['excesso_media_pct'], 1, True)}"
      + ("  *" if v["giro"]["p"] < 0.05 else "")]
     for g, v in MOV["grupos"].items()],
    depois_de="O efeito de cauda — a mediana desmente a média",
    esc="PETR4",
    larguras=[4.3, 2.1, 2.7, 1.8], sz=13, alt_tab=2.5, destaque={4},
    nota="* = significativo a 5% (antes da correção de Bonferroni). Em números concretos: a PETR4 "
         f"oscila {num(MOV['concreto']['noite em que não houve nada']['oscilacao_pct'], 2)}% após "
         f"noite vazia e {num(MOV['concreto']['FATO RELEVANTE + muita notícia']['oscilacao_pct'], 2)}% "
         f"após Fato Relevante com repercussão; o giro vai de "
         f"{num(MOV['concreto']['noite em que não houve nada']['giro_milhoes'], 1)} para "
         f"{num(MOV['concreto']['FATO RELEVANTE + muita notícia']['giro_milhoes'], 1)} milhões.")

novo_conteudo(
    "Nenhum sinal isolado funciona — só a combinação",
    [("O arranjo que funciona",
      "prevendo “dia excepcional” (o topo 10% de volatilidade), a noite de Fato Relevante COM muita "
      "notícia eleva a chance de 9,4% (base) para 15,7% — um lift de 1,67×, com p = 0,00015."),
     ("E os sinais isolados, não",
      "nada acontecendo 8,2% (0,88×) · só muito texto sem CVM 8,7% (0,93×) · só Fato Relevante com "
      "notícia calma 7,6% (0,81×). Nenhum deles se distingue da base."),
     ("A leitura",
      "fato sem repercussão não move preço; repercussão sem fato também não. É a CONJUNÇÃO que "
      "carrega a informação — e isso é um resultado com conteúdo, não um nulo."),
     ("A lição metodológica, e é importante",
      "prever “acima ou abaixo da média da semana” NUNCA funcionou — todos os sinais perdem da "
      "classe majoritária. Num fenômeno de cauda, a escolha do ALVO importa mais que a escolha do "
      "modelo."),
     ("Como relatar",
      "sempre como previsão de EVENTO EXTREMO, nunca como “acima ou abaixo da média”.")],
    depois_de="Em quanto por cento a notícia move a PETR4", sz_label=16, sz_desc=14, space=11,
    nota="Fonte: CVM/14_prever_volatilidade.py. PETR4, base de 9,4% de dias excepcionais, n=300 "
         "noites de Fato Relevante com muita notícia.")

# ── 4.2 Direcao nos dez papeis ──────────────────────────────────────────────
_lin_dir = []
for tk, d in TOP["papeis"].items():
    maj = d["majoritaria_teste"] * 100
    melhor, nome = -99, ""
    for arm, mods in d["direcao"].items():
        for mod, m in mods.items():
            if m["acuracia"] * 100 > melhor:
                melhor, nome = m["acuracia"] * 100, f"{arm} / {mod}"
    _lin_dir.append([tk, f"{num(maj, 2)}%", f"{num(melhor, 2)}%",
                     pp(melhor - maj),
                     "não" if melhor <= maj else "sim, mas não significativo"])

add_tabela(
    "Direção nos dez papéis — o melhor braço de cada um",
    "“palpite fixo” = acertar sempre a classe majoritária, sem ler nada. Para o modelo valer algo, "
    "precisa SUPERAR essa coluna. A última coluna mostra se superou.",
    ["Ação", "Palpite fixo", "Melhor modelo", "Ganho", "Superou?"],
    _lin_dir,
    depois_de="Nenhum sinal isolado funciona — só a combinação",
    esc="TOP10",
    larguras=[1.5, 2.0, 2.2, 1.8, 3.4], sz=12, alt_tab=4.0, top_tab=2.7,
    nota="Fonte: CVM/22_comparativo_top10_acoes.py. Protocolo do Cap. 3: GARCH(1,1) por papel, "
         "SVM-RBF e XGBoost, split cronológico 60/15/25, McNemar.")

novo_conteudo(
    "Sessenta testes, e o que sobra depois da correção",
    [("O desenho",
      "10 papéis × 3 braços (só preço · preço+CVM completo · preço+só Fato Relevante) × 2 modelos "
      "= 60 testes binomiais contra a classe majoritária de cada papel."),
     ("O resultado bruto",
      "9 testes com p < 0,05. Ao acaso, a 5%, esperam-se cerca de 3 falsos positivos — então 9 "
      "parece promissor à primeira vista."),
     ("O resultado corrigido",
      "com Bonferroni (limiar 0,05/60 = 0,000833), ZERO sobrevive. Nenhum dos 60."),
     ("E a leitura dos 9, que é o detalhe decisivo",
      "a maioria é PIOR que o palpite fixo, não melhor — ITUB4 e SBSP3 só com preço, no XGBoost, "
      "caem ABAIXO da majoritária com p < 0,05. O modelo erra mais que o acaso permitiria, não acerta mais."),
     ("A única exceção acima da majoritária",
      "ABEV3, preço + só Fato Relevante, XGBoost: 55,44% contra 50,09%, p = 0,0100. Não passa em "
      "0,000833 — e o papel tem apenas 11 Fatos Relevantes em nove anos."),
     ("Por que isso é um achado, e não um fracasso",
      "o nulo da PETR4 não é peculiaridade da PETR4: é padrão em dez dos papéis mais líquidos e "
      "mais pesados do Ibovespa. É a validação externa mais forte da pesquisa.")],
    depois_de="Direção nos dez papéis — o melhor braço de cada um",
    sz_label=16, sz_desc=13, space=8)

# ── 4.3 Volatilidade: GARCH x Prophet ───────────────────────────────────────
_har = [PGX["papeis"][t]["volatilidade"]["arms"]["HAR + CVM"]["r2os_vs_ancorada"] for t in TICKERS]
_pro = [PGX["papeis"][t]["volatilidade"]["arms"]["Prophet (volatilidade+CVM)"]["r2os_vs_ancorada"]
        for t in TICKERS]
add_tabela(
    "Volatilidade: GARCH × Prophet — dez a zero",
    "R²-OS contra a mesma régua (“ingênua ancorada”: segurar o último valor conhecido, com a mesma "
    "informação que o Prophet tem). Positivo = melhor que a régua. Negativo = PIOR que não fazer nada.",
    ["Ação", "FinBERT + GARCH (HAR)", "FinBERT + Prophet", "Vencedor"],
    [[t, pc(PGX["papeis"][t]["volatilidade"]["arms"]["HAR + CVM"]["r2os_vs_ancorada"], 1, True),
      pc(PGX["papeis"][t]["volatilidade"]["arms"]["Prophet (volatilidade+CVM)"]["r2os_vs_ancorada"],
         1, True), "GARCH"] for t in TICKERS],
    depois_de="Sessenta testes, e o que sobra depois da correção",
    esc="TOP10",
    larguras=[1.6, 3.5, 3.2, 1.8], sz=12, alt_tab=4.0, top_tab=2.8,
    nota=f"Fonte: CVM/23_prophet_vs_garch_svm_xgboost.py. {N_TESTE} pregões de teste por papel. "
         f"GARCH de {pc(min(_har), 1, True)} a {pc(max(_har), 1, True)}; "
         f"Prophet de {pc(min(_pro), 1, True)} a {pc(max(_pro), 1, True)}.")

novo_conteudo(
    "Por que o Prophet falha — e por que isso FORTALECE o método",
    [("O que o Prophet faz",
      "decompõe a série em tendência e sazonalidade de calendário, e prolonga. Funciona muito bem "
      "para venda de sorvete no verão."),
     ("Por que não funciona aqui",
      "preço de ação não tem padrão de calendário. A inclinação estimada já virou antes de o bloco "
      "de previsão acabar — extrapolar tendência é passivo numa série quase de passeio aleatório."),
     ("O número que diz isso com clareza",
      "a amplitude da previsão do Prophet é 0,15× a da série real. Ele produz uma versão alisada e "
      "quase nula — correto para um modelo de tendência, e inútil para prever direção."),
     ("Duas armadilhas de desenho que corrigimos antes de concluir",
      "ajustar o Prophet uma vez para dois anos dava R²-OS de −8.325% (resultado degenerado, não "
      "ruim): corrigido com reajuste a cada 21 pregões. E comparar com uma régua que vê ontem era "
      "desleal: criada a “ingênua ancorada”."),
     ("O achado colateral, que responde a uma pergunta do orientador",
      "só reatualizar a régua todo dia, em vez de uma vez por mês, vale de +90% a +94%. Nesta base "
      "a FREQUÊNCIA de reancoragem vale muito mais que a sofisticação do modelo — e reajustar o "
      "Prophet diariamente custaria 21× mais processamento para disputar com uma régua de custo zero."),
     ("A conclusão para a dissertação",
      "o GARCH e os classificadores sobre atributos defasados não são preferidos por elegância: "
      "são preferidos porque operam sobre o dado da véspera em vez de projetar tendência.")],
    depois_de="Volatilidade: GARCH × Prophet — dez a zero", sz_label=15, sz_desc=13, space=7)

# ── 4.4 O FinBERT acrescenta? ───────────────────────────────────────────────
def _melhorou_dir(sem, com):
    return sum(1 for t in TICKERS
               if PGX["papeis"][t]["direcao"]["arms"][com]["acuracia"]
               > PGX["papeis"][t]["direcao"]["arms"][sem]["acuracia"])


def _melhorou_vol(sem, com):
    return sum(1 for t in TICKERS
               if PGX["papeis"][t]["volatilidade"]["arms"][com]["r2os_vs_ancorada"]
               > PGX["papeis"][t]["volatilidade"]["arms"][sem]["r2os_vs_ancorada"])


add_tabela(
    "A pergunta da dissertação: o FinBERT acrescenta?",
    "até aqui os dois times usavam o FinBERT. Agora a pergunta é outra: o que muda se TIRARMOS o "
    "FinBERT? A última coluna é a média dos 10 papéis — nenhum papel teve exatamente esse valor.",
    ["Modelo", "Alvo", "O FinBERT melhorou em", "Efeito médio nos 10"],
    [["GARCH + SVM", "direção", f"{_melhorou_dir('SVM (preço)', 'SVM (preço+CVM)')} de 10", "−0,14 ponto"],
     ["GARCH + XGBoost", "direção",
      f"{_melhorou_dir('XGBoost (preço)', 'XGBoost (preço+CVM)')} de 10", "+0,07 ponto"],
     ["Prophet", "direção",
      f"{_melhorou_dir('Prophet (preço)', 'Prophet (preço+CVM)')} de 10", "0,00 ponto"],
     ["GARCH (HAR)", "volatilidade",
      f"{_melhorou_vol('HAR (GARCH, referência)', 'HAR + CVM')} de 10", "−0,07 ponto"],
     ["Prophet", "volatilidade",
      f"{_melhorou_vol('Prophet (volatilidade)', 'Prophet (volatilidade+CVM)')} de 10", "−0,70 ponto"]],
    depois_de="Por que o Prophet falha — e por que isso FORTALECE o método",
    esc="TOP10",
    larguras=[2.8, 2.2, 3.0, 2.9], sz=13, alt_tab=2.9,
    nota="Fonte: CVM/23_prophet_vs_garch_svm_xgboost.py. O sinal é COM o FinBERT menos SEM: "
         "positivo = ajudou. Sentimento = comunicados da CVM após as 17h, classificados pelo "
         "FinBERT-PT-BR.")

novo_conteudo(
    "“Melhorou em 5 de 10” é exatamente o que uma moeda produz",
    [("A analogia",
      "jogue uma moeda uma vez para cada ação, perguntando “ajudou?”. Vai dar cara umas 5 vezes. "
      "É esse o padrão que aparece — e o efeito médio fica entre −0,70 e +0,07 ponto, ou seja, "
      "praticamente zero."),
     ("A conclusão honesta",
      "o sentimento dos comunicados da CVM, NESTA forma de uso, não acrescenta poder de previsão a "
      "nenhuma das duas famílias de modelo."),
     ("Por que isso não invalida a pesquisa — ao contrário",
      "é um resultado, e dos mais importantes que temos, porque foi obtido por DOIS caminhos "
      "metodológicos independentes (GARCH+SVM/XGBoost e Prophet) e deu a mesma coisa."),
     ("E porque a tese central não depende disso",
      "a tese é que o texto informa o RISCO, não a DIREÇÃO. O estudo de evento com "
      f"{num(EV['n_eventos'], 0)} eventos confirma a primeira metade com {pval(_mag['Fato Relevante']['p'])}."),
     ("A delimitação que fica registrada",
      "“nesta forma de uso” é literal: um número por pregão, derivado da cabeça de sentimento. "
      "Usar os embeddings do FinBERT (768 dimensões por texto) em vez de um escalar é o "
      "experimento que fica proposto, não executado.")],
    depois_de="A pergunta da dissertação: o FinBERT acrescenta?", sz_label=16, sz_desc=13, space=9)

# ── 4.5 Em reais ────────────────────────────────────────────────────────────
_n_bh = sum(1 for t in TICKERS
            if SIM["papeis"][t]["buy_and_hold"]["resultado_reais"]
            > max(SIM["papeis"][t]["modelos"][k]["resultado_reais"]
                  for k in SIM["papeis"][t]["modelos"]))
add_tabela(
    "O que isso dá em dinheiro, por investidor",
    f"para cada ação, o valor médio que cada investidor tem nela — calculado dos acionistas e das "
    f"ações em circulação que a empresa declara à CVM. Período: {JANELA} ({N_TESTE} pregões, {ANOS} anos). "
    f"Os percentuais são ACUMULADOS no período, não por ano.",
    ["Ação", "Investido (médio)", "Comprar e segurar", "Melhor modelo clássico", "FinBERT+Prophet"],
    [[t, "R$ " + num(SIM["papeis"][t]["valor_investido_medio"], 0),
      pc(SIM["papeis"][t]["buy_and_hold"]["retorno_pct"], 1, True),
      pc(max(SIM["papeis"][t]["modelos"][k]["retorno_pct"]
             for k in ("SVM (preço+CVM)", "XGBoost (preço+CVM)")), 1, True),
      pc(SIM["papeis"][t]["modelos"]["Prophet (preço+CVM)"]["retorno_pct"], 1, True)]
     for t in TICKERS],
    depois_de="“Melhorou em 5 de 10” é exatamente o que uma moeda produz",
    esc="SIM",
    larguras=[1.5, 2.3, 2.4, 3.0, 2.3], sz=12, alt_tab=4.0, top_tab=2.9,
    nota=f"Regra: comprado quando o modelo prevê alta, fora do mercado quando prevê baixa. "
         f"Comprar e segurar venceu em {_n_bh} dos 10 papéis. NÃO inclui corretagem, emolumentos, "
         f"imposto de renda nem spread — e, com acerto perto de cara-ou-coroa, o resultado em reais "
         f"é em boa parte sorte.")

# ── 4.6 As quatro tentativas de concentrar o sinal ──────────────────────────
add_tabela(
    "Quatro tentativas de concentrar o sinal — todas negativas",
    "a hipótese era razoável: se em 60,4% dos pregões não há comunicado, medir sobre todos os dias "
    "dilui o sinal. Restringindo aos dias que importam, os índices deveriam subir.",
    ["Tentativa", "O que foi feito", "Resultado"],
    [["1 · Filtro de relevância", "só notícias com menção direta ao ativo",
      "52,11% — igual ao sem filtro"],
     ["2 · Só dias com comunicado", "avaliar apenas os pregões com evento na véspera",
      "PIOROU em 8 dos 9 avaliáveis"],
     ["3 · Especialista em eventos", "treinar um modelo só com dias de evento",
      "PIOROU em 6 dos 7 com treino suficiente"],
     ["4 · Só dias com tom declarado", "descartar os pregões 100% neutros",
      "8 dos 10 papéis ficaram sem amostra"]],
    depois_de="O que isso dá em dinheiro, por investidor",
    esc="**Papéis:** a tentativa 1 só na PETR4; as outras três, nos dez papéis (PETR4 incluída)",
    larguras=[2.9, 4.4, 3.4], sz=12, alt_tab=2.8,
    nota="Fontes: datasets_refino/, CVM/25_dias_com_evento.py, CVM/26_so_dias_com_tom.py.")

novo_conteudo(
    "O padrão das quatro tentativas — e a lição que fica",
    [("O que cada filtro faz, sem exceção",
      "troca sinal por tamanho de amostra. E a amostra já era o gargalo."),
     ("O número que mostra isso",
      "nos dias com comunicado, a meia-largura do intervalo de 95% fica entre ±7,6 e ±17,1 pontos "
      "por papel — e o efeito procurado é de 2 a 3 pontos. É instrumento sem precisão para a pergunta."),
     ("No caso mais extremo",
      "filtrando só dias com tom declarado, a PETR4 cai de 165 para 56 pregões de teste; ITUB4 "
      "fica com 3 e ABEV3 com 1. Não há o que medir."),
     ("A armadilha que evitamos, e vale registrar",
      "ao trocar de subconjunto, o ADVERSÁRIO muda — a classe majoritária dos dias com evento não é "
      "a do total. Cada subconjunto foi julgado contra a SUA própria majoritária."),
     ("A LIÇÃO, e é a conclusão metodológica da pesquisa",
      "o limite não é o modelo, nem a representação do sentimento. É a RARIDADE DO FENÔMENO. "
      "Comunicado após o fechamento ocorre em 1% a 28% dos pregões, segundo o papel."),
     ("O caminho que isso aponta",
      "base maior — mais ativos e horizonte mais longo — e não modelo mais elaborado.")],
    depois_de="Quatro tentativas de concentrar o sinal — todas negativas",
    sz_label=16, sz_desc=13, space=8)

# ── 4.7 Troca do alvo para retorno anormal ──────────────────────────────────
_br = [v for k, v in PAN["arms"].items() if "BRUTO" in k]
_an = [v for k, v in PAN["arms"].items() if "ANORMAL" in k]
_mb = sum(x["ganho_pp"] for x in _br) / len(_br)
_ma = sum(x["ganho_pp"] for x in _an) / len(_an)
_melhor_an = max(_an, key=lambda x: x["ganho_pp"])
add_tabela(
    "Trocar o alvo inverte o sinal dos resultados",
    "oito braços (SVM e XGBoost × só preço e preço+sentimento × por papel e em painel), medidos "
    "duas vezes: prevendo o retorno BRUTO e prevendo o retorno ANORMAL.",
    ["Alvo", "Ganho médio dos 8 braços", "Braços positivos", "Melhor braço"],
    [["Retorno BRUTO", pp(_mb), "0 de 8", pp(max(x["ganho_pp"] for x in _br))],
     ["Retorno ANORMAL", pp(_ma), "5 de 8", pp(_melhor_an["ganho_pp"])]],
    depois_de="O padrão das quatro tentativas — e a lição que fica",
    esc="PAINEL",
    larguras=[2.8, 3.3, 2.3, 2.3], sz=14, alt_tab=1.5, top_tab=2.9, destaque={2},
    nota=f"Fonte: CVM/27_retorno_anormal_e_painel.py. Painel de {num(PAN['n_painel'], 0)} linhas "
         f"({num(PAN['n_datas'], 0)} datas × 10 papéis). Intervalos e valores-p por bootstrap em "
         f"blocos de data, 2.000 reamostras.")

novo_conteudo(
    "O que a troca de alvo significa — e o que NÃO significa",
    [("O que significa",
      "os modelos deixaram de ser ATIVAMENTE PIORES que o palpite fixo, o que não acontecia em "
      "nenhum experimento anterior. E, pela primeira vez, o melhor braço é preço+sentimento "
      f"({pp(_melhor_an['ganho_pp'])}) acima de só preço."),
     ("O que NÃO significa",
      f"não é vitória. O melhor braço tem IC95 de [{num(_melhor_an['ic95_pp'][0], 2)}; "
      f"{num(_melhor_an['ic95_pp'][1], 2)}] pontos e {pval(_melhor_an['p_bootstrap'])} — o intervalo "
      "contém o zero com folga."),
     ("O resultado que mais perto chegou, em toda a pesquisa",
      f"a volatilidade ANORMAL (idiossincrática): R²-OS de "
      f"{pc(REX['volatilidade']['volatilidade ANORMAL (idiossincrática) — todos os dias']['r2os_pct'], 3, True)}, "
      f"{pval(REX['volatilidade']['volatilidade ANORMAL (idiossincrática) — todos os dias']['p_bootstrap'])}, "
      f"IC [{num(REX['volatilidade']['volatilidade ANORMAL (idiossincrática) — todos os dias']['ic95_pct'][0], 3)}; "
      f"{num(REX['volatilidade']['volatilidade ANORMAL (idiossincrática) — todos os dias']['ic95_pct'][1], 3)}]. "
      "O limite inferior quase encosta no zero."),
     ("E a honestidade obrigatória sobre ele",
      "não passa, e a magnitude é irrelevante: a meta declarada da pesquisa é R²-OS acima de +5%, "
      "e isto é +0,11% — duas ordens de grandeza abaixo. Registrar o sinal, nunca o efeito."),
     ("O painel não mudou nada",
      "treinar um modelo com os 10 papéis empilhados, com efeito de ativo, deu resultado "
      "equivalente a treinar um por papel. Mais dados correlacionados não acrescentam informação "
      "proporcional.")],
    depois_de="Trocar o alvo inverte o sinal dos resultados", sz_label=16, sz_desc=13, space=8)

# ──────────────────────────────────────────────────────────────────────────
#  PETR4 EM FOCO — pedido do mestrando em 20/11/2026
#
#  Os slides anteriores reportam o agregado. A dissertacao se chama "...do
#  Ativo PETR4": um slide cujo unico numero e a media de dez papeis deixa o
#  ativo do titulo invisivel, e e a primeira pergunta que a banca faz.
# ──────────────────────────────────────────────────────────────────────────
_FB = FOCO["blocos"]
_EA, _EP = _FB["estudo_de_evento"]["agregado"], _FB["estudo_de_evento"]["petr4"]
_DA, _DP = _FB["direcao"]["agregado"], _FB["direcao"]["petr4"]
_VA, _VP = _FB["volatilidade"]["agregado"], _FB["volatilidade"]["petr4"]
_MA, _MP = _FB["mcnemar"]["agregado"], _FB["mcnemar"]["petr4"]
_SA, _SP = _FB["simulacao"]["agregado"], _FB["simulacao"]["petr4"]

add_tabela(
    "PETR4 em foco: o ativo da dissertação, bloco a bloco",
    "os blocos anteriores reportam o agregado. A dissertação é sobre a PETR4 — esta tabela diz, "
    "em cada bloco, quanto deu no ativo central.",
    ["Bloco", "O agregado", "A PETR4", "Confirma?"],
    [["Magnitude do Fato Relevante", f"{num(_EA['razao'], 3)}×", f"{num(_EP['razao'], 3)}×",
      "sim"],
     ["Direção do Fato Relevante", f"{pc(_EA['car_medio_pct'], 3, True)} · nula",
      f"{pc(_EP['car_medio_pct'], 3, True)} · nula", "sim"],
     ["Mediana · cauda (p99)", f"{num(_EA['mediana'], 3)} · {num(_EA['p99'], 2)}",
      f"{num(_EP['mediana'], 3)} · {num(_EP['p99'], 2)}", "NÃO"],
     ["Direção: melhor arranjo",
      f"{_DA['papeis_que_superam']} de {_DA['n_papeis']} superam",
      f"{pp(_DP['ganho_pp'])}  (±{num(_DP['margem_pp'], 2)})", "sim"],
     ["Volatilidade: GARCH × Prophet",
      f"GARCH vence {_VA['garch_vence_em']} de {_VA['n_papeis']}",
      f"{pc(_VP['har'], 1, True)} × {pc(_VP['prophet'], 1, True)}", "sim"],
     ["O FinBERT acrescenta?", f"menor p = {num(_MA['menor_p'], 4)}",
      f"menor p = {num(_MP['menor_p'], 4)}", "sim"],
     ["Em dinheiro", f"segurar vence em {_SA['comprar_e_segurar_vence_em']} de "
                     f"{_SA['n_papeis']}",
      f"{pc(_SP['buy_and_hold_pct'], 1, True)} × {pc(_SP['melhor_modelo_pct'], 1, True)}",
      "sim"]],
    depois_de="O que a troca de alvo significa — e o que NÃO significa",
    esc="**Papéis:** o agregado traz as 54 companhias nos três primeiros blocos e os dez papéis "
        "nos quatro últimos; a coluna seguinte, SOMENTE a PETR4",
    larguras=[3.3, 3.2, 2.8, 1.3], sz=12, alt_tab=3.7, top_tab=2.8, destaque={3},
    size_titulo=28,
    nota=f"Em 6 dos 7 blocos a PETR4 confirma o agregado. A PETR4 é o ativo do TÍTULO, fixado "
         f"antes de qualquer resultado: o destaque não é escolha a posteriori. Margem de um "
         f"único papel: ±{num(_DP['margem_pp'], 2)} pontos.")

novo_conteudo(
    "O que o foco na PETR4 revela — e o que ele não permite dizer",
    [("Confirma em 6 de 7",
      "a magnitude existe e é significativa, a direção é nula, o sentimento não acrescenta e a "
      "volatilidade é previsível. O resultado não é artefato de média."),
     ("Diverge em 1, e é o mais importante",
      f"a PETR4 tem a MENOR mediana ({num(_EP['mediana'], 3)}) e a MAIOR cauda "
      f"({num(_EP['p99'], 2)}): o Fato Relevante típico dela move MENOS que um dia comum."),
     ("A consequência, que declaramos nós mesmos",
      "a dissertação elegeu justamente o ativo em que o efeito é mais concentrado na cauda — e "
      "isso ajuda a explicar por que a previsão diária fracassou nela de forma tão limpa."),
     ("Não é escolha a posteriori",
      "a PETR4 é o ativo do título, fixado antes da apuração. Os outros nove permanecem "
      "integralmente reportados."),
     ("A ressalva de potência",
      f"é UM papel: margem de ±{num(_DP['margem_pp'], 2)} pontos em todos os pregões e de "
      f"±{num(_FB['dias_com_evento']['petr4']['arms']['SVM — só preço']['evento_margem_pp'], 2)} "
      f"nos dias com divulgação. Diferença menor que isso é ruído."),
     ("O que não é desagregável",
      f"o painel treina um modelo único sobre as dez ações empilhadas. O que a PETR4 tem ali é o "
      f"seu β = {num(FOCO['nao_desagregavel']['beta_petr4'], 3)}.")],
    depois_de="PETR4 em foco: o ativo da dissertação, bloco a bloco",
    sz_label=16, sz_desc=13, space=7)

# ============================================================================
#  5) CONCLUSOES — substitui o slide "Discussao dos Resultados" de julho
# ============================================================================
add_divisor("Conclusões",
            depois_de="O que o foco na PETR4 revela — e o que ele não permite dizer")

add_tabela(
    "Resposta a cada pergunta de pesquisa",
    "as quatro perguntas formuladas na qualificação, com a resposta que os experimentos sustentam.",
    ["Pergunta", "Resposta", "Evidência"],
    [["Principal — como o sentimento impacta direção e volatilidade?",
      "impacta a VOLATILIDADE; não impacta a direção",
      f"{num(EV['n_eventos'], 0)} eventos; magnitude {num(_mag['Fato Relevante']['razao'], 3)}×"],
     ["Secundária 1 — o tom prevê a direção do fechamento?",
      "NÃO",
      "60 testes em 10 papéis; zero sobrevive a Bonferroni"],
     ["Secundária 2 — o tom antecipa a inércia do risco?",
      "SIM, mas o ganho fora da amostra é desprezível",
      "Granger p<0,001; R²-OS +0,11% (meta: +5%)"],
     ["Secundária 3 — o mercado precifica de forma assimétrica?",
      "SIM",
      "quantílica τ=0,05: +261 bps, p=0,034"]],
    depois_de="Conclusões",
    esc="**Papéis:** principal e Secundária 1, nas 54 companhias e nos dez papéis; Secundárias 2 e 3, SÓ na PETR4",
    larguras=[4.2, 3.6, 3.1], sz=12, alt_tab=3.6, top_tab=2.6,
    nota="Fonte: elaborado pelo autor a partir dos resultados dos Capítulos 4 da dissertação.")

add_tabela(
    "Veredito das hipóteses",
    "as três hipóteses da qualificação, e o que os dados dizem sobre cada uma.",
    ["Hipótese", "Veredito", "Fundamento"],
    [["H1 — o sentimento melhora a previsão da DIREÇÃO",
      "REJEITADA",
      "efeito médio entre −0,14 e +0,07 ponto; melhora em 5 de 10 papéis, "
      "exatamente o que uma moeda produz"],
     ["H2 — o sentimento ANTECEDE a volatilidade",
      "SUSTENTADA, com ressalva",
      "sustentada dentro da amostra (Granger p<0,001) e no estudo de evento; "
      "mas sem ganho preditivo fora da amostra"],
     ["H3 — há VIÉS DE NEGATIVIDADE",
      "SUSTENTADA",
      "regressão quantílica: o efeito concentra-se nos piores dias e enfraquece nos quantis centrais"]],
    depois_de="Resposta a cada pergunta de pesquisa",
    esc="**Papéis:** H1 nos dez papéis · H2 no estudo de evento e na PETR4 · H3 SÓ na PETR4",
    larguras=[3.4, 2.4, 5.1], sz=12, alt_tab=3.4, top_tab=2.6,
    nota="H2 é a hipótese central da pesquisa. A ressalva é essencial e será declarada na defesa: "
         "antecipar não é o mesmo que prever com utilidade prática.")

novo_conteudo(
    "O gargalo: raridade do evento, não sofisticação do modelo",
    [("A conclusão metodológica da pesquisa",
      "nove tentativas de melhorar o modelo ou a representação do sentimento; uma única produziu "
      "ganho. Quatro tentativas de concentrar o sinal no subconjunto certo; todas negativas."),
     ("E o que explica o padrão",
      "mexer no CORPUS às vezes funciona; mexer no MODELO não funcionou nenhuma vez. O que falta "
      "não é capacidade de aprendizado — é informação na base."),
     ("A medida do limite",
      f"com {N_TESTE} pregões de teste por papel, a margem de erro de 95% é de ±4,1 pontos. "
      "Dobrar a janela de teste a levaria para ±2,9 pontos — e nenhum efeito medido na pesquisa "
      "chega perto de 2,9 pontos."),
     ("Ou seja, e isto responde à pergunta óbvia da banca",
      "nem com o dobro de dias de teste a conclusão mudaria. O corte dos dados não é o que separa "
      "o fracasso do sucesso."),
     ("A interpretação econômica",
      "é exatamente o que a hipótese de mercados eficientes prevê. Se o tom de um comunicado "
      "público antecipasse a direção do preço de forma explorável, a informação já estaria no preço."),
     ("O que resta de valor, e é o essencial",
      "para a PETR4 e para os dez papéis, o texto é um RADAR DE RISCO, não uma bússola de direção.")],
    depois_de="Veredito das hipóteses", sz_label=16, sz_desc=13, space=8)

novo_conteudo(
    "Limitações e ameaças à validade — declaradas",
    [("O alvo é diário",
      "o mercado pode reagir em minutos. Um dado intradiário poderia mostrar o que o fechamento "
      "diário apaga. Não foi testado."),
     ("O FinBERT tem 58% de acurácia",
      "aferido contra um conjunto-ouro humano (kappa 0,371). Todo filtro construído sobre o rótulo "
      "do FinBERT é, portanto, um filtro ruidoso — e isso foi dito junto de cada resultado que o usa."),
     ("O sentimento entra como UM número por pregão",
      "derivado da cabeça de classificação. Os embeddings (768 dimensões por texto) nunca foram "
      "testados — é a principal continuidade proposta, não um resultado desta pesquisa."),
     ("Cinco papéis grandes ficaram fora",
      "WEGE3, AXIA3, EMBJ3, CPLE3 e ENEV3 não têm dado coletado. A amostra dos dez é objetiva, "
      "mas não é o índice inteiro."),
     ("A simulação em reais é ilustrativa",
      "não inclui corretagem, emolumentos, imposto de renda nem spread; e com acerto perto de "
      "cara-ou-coroa o resultado em reais é em boa parte sorte."),
     ("Uma correção de cálculo encontrada e feita",
      "a coluna de retorno da base é logarítmica e dois scripts a compunham por multiplicação. "
      "Corrigido; os valores em reais subiram (PETR4: +71% passou a +83,4%) e nenhuma conclusão "
      "qualitativa mudou.")],
    depois_de="O gargalo: raridade do evento, não sofisticação do modelo",
    sz_label=16, sz_desc=13, space=8)

novo_conteudo(
    "Contribuições consolidadas",
    [("1 · Pipeline reprodutível em português",
      "coleta com hora exata, FinBERT-PT-BR, GARCH(1,1), fusão de dados e classificação, "
      "documentado e auditável de ponta a ponta."),
     ("2 · Um método novo para obter a hora oficial da CVM",
      f"{num(A1['n_com_hora'], 0)} documentos com hora de entrega, validada em três frentes. "
      "A literatura brasileira trabalhava com data. Produto: Artigo 1."),
     ("3 · O efeito de cauda, medido e generalizado",
      f"a presunção legal de relevância é válida em média ({num(EV['cauda']['media'], 3)}×) e falsa "
      f"na maioria dos casos individuais (mediana {num(EV['cauda']['p50'], 3)}×). "
      f"Demonstrado em {A1['n_papeis']} papéis, sem usar modelo de sentimento."),
     ("4 · Um resultado nulo robusto, que é contribuição e não ausência dela",
      "a imprevisibilidade da direção diária foi estabelecida em 10 dos papéis mais líquidos do "
      "Ibovespa, com correção para múltiplas comparações — padrão de rigor que boa parte da "
      "literatura da área não aplica."),
     ("5 · Evidência de que a frequência vale mais que a sofisticação",
      "reancorar a previsão todo dia vale +90% a +94% de R²-OS; trocar de modelo, muito menos. "
      "É um critério prático para decidir onde investir esforço computacional.")],
    depois_de="Limitações e ameaças à validade — declaradas", sz_label=16, sz_desc=13, space=8)

novo_conteudo(
    "Mensagem central",
    [("Em uma frase",
      "para a PETR4 e para os dez maiores papéis do Ibovespa, a notícia financeira — inclusive "
      "aquela que a lei obriga a divulgar — informa o TAMANHO do movimento, e não a sua DIREÇÃO."),
     ("O que foi confirmado",
      "a volatilidade e o volume sobem de forma inequívoca após um Fato Relevante "
      f"({pc(A1['fr_vs_cm']['volatilidade (sacolejo)']['exc_fr_pct'], 1, True)} e "
      f"{pc(A1['fr_vs_cm']['volume negociado']['exc_fr_pct'], 1, True)}), e o efeito se concentra "
      "na cauda da distribuição."),
     ("O que foi refutado",
      "que o tom do texto permita prever se o pregão seguinte fecha em alta ou em baixa. Testado "
      "em 132 configurações; nenhuma sobrevive à correção por múltiplas comparações."),
     ("Por que as duas metades importam",
      "a primeira sustenta a tese; a segunda delimita o seu alcance. Uma dissertação que afirmasse "
      "apenas a primeira seria mais vendável e menos verdadeira."),
     ("E o que isso deixa para quem vier depois",
      "o caminho não é um modelo mais elaborado sobre a mesma base. É base maior, granularidade "
      "intradiária, e representação do texto por embeddings em vez de um escalar.")],
    depois_de="Contribuições consolidadas", sz_label=16, sz_desc=14, space=11)

# ============================================================================
#  6) CRONOGRAMA E DEFESA
# ============================================================================
_H = __import__("_ppt")
N = __import__("_ppt_nov")
_i = _H.slide_index_by_text(prs, "Cronograma de Execução")
_H.set_title_text(_H.find_title(prs.slides[_i]), "Cronograma e Defesa")

_M = ["nov/26", "dez/26", "jan/27", "fev/27", "mar/27"]
_C = "■"
_etapas = [
    ("1 · Experimentos e coleta de dados", [1, 0, 0, 0, 0]),
    ("2 · Redação dos resultados (Cap. 4)", [1, 1, 0, 0, 0]),
    ("3 · Redação das conclusões (Cap. 5)", [0, 1, 1, 0, 0]),
    ("4 · Correção do backtest econômico", [1, 1, 0, 0, 0]),
    ("5 · Revisão dos apontamentos da qualificação", [0, 1, 1, 1, 0]),
    ("6 · Artigo 1 — revisão e submissão", [1, 1, 1, 0, 0]),
    ("7 · Revisão geral e formatação ABNT", [0, 0, 1, 1, 0]),
    ("8 · Entrega à comissão e agendamento", [0, 0, 0, 1, 0]),
    ("9 · DEFESA DA DISSERTAÇÃO", [0, 0, 0, 0, 1]),
]
add_tabela(
    "Cronograma até a defesa",
    "cada marca indica o mês em que a etapa está prevista. Os experimentos foram ENCERRADOS por "
    "decisão dos orientadores: o esforço restante é de redação, revisão e defesa.",
    ["Etapa"] + _M,
    [[nome] + [(_C if m else "") for m in meses] for nome, meses in _etapas],
    depois_de="Cronograma e Defesa",
    esc="META",
    larguras=[5.3, 1.2, 1.2, 1.2, 1.2, 1.2], sz=12, alt_tab=4.0, top_tab=2.7,
    destaque={9},
    nota="Fonte: elaborado pelo autor, com os orientadores Prof. Dr. Julio Cesar Nievola e "
         "Prof. Dr. Emerson Cabrera Paraiso.")

novo_conteudo(
    "Defesa prevista: março de 2027",
    [("A decisão desta semana",
      "os orientadores encerraram a fase de experimentos e de coleta. O que a pesquisa tinha a "
      "medir está medido; o que falta é escrever e defender."),
     ("O que já está escrito",
      "os Capítulos 1 a 3 estão consolidados; o Capítulo 4 tem as seções dos experimentos "
      "geradas a partir dos resultados reais, incluindo as seções novas de Prophet, dias com "
      "evento e retorno anormal."),
     ("O que falta escrever",
      "o fechamento do Capítulo 4 e o Capítulo 5 de conclusões — exatamente o conteúdo apresentado "
      "nesta sessão."),
     ("Pendência técnica declarada",
      "o backtest econômico do Capítulo 4 precisa ser recalculado por causa da correção na "
      "composição dos retornos logarítmicos. O código já está corrigido; falta executar na máquina "
      "que tem o corpus completo."),
     ("Os 24 apontamentos da qualificação",
      "serão endereçados um a um na revisão de dezembro a fevereiro, com registro de resposta "
      "para cada ponto."),
     ("A data",
      "DEFESA EM MARÇO DE 2027, com entrega à comissão em fevereiro.")],
    depois_de="Cronograma até a defesa", sz_label=16, sz_desc=14, space=10)

# ============================================================================
#  7) LIMPEZA — remove os slides de julho que as novas secoes substituiram
# ============================================================================
for _sub in ("Discussão dos Resultados", "Próximas etapas"):
    _k = _H.slide_index_by_text(prs, _sub)
    if _k >= 0:
        _H.delete_slide(prs, _k)

# "Modelagem Preditiva Direcional" repetia, em texto corrido, a mesma tabela de
# "Experimentos e Resultados: Direção" mais o conteudo de "Comparacao com o
# baseline" — e agora tambem o das Conclusoes. Sai.
_k = _H.slide_index_by_text(prs, "Modelagem Preditiva Direcional")
if _k >= 0:
    _H.delete_slide(prs, _k)

# As tres "Lacunas da Literatura" eram um mesmo slide em construcao progressiva
# (1 lacuna, 2 lacunas, 3 lacunas). Mantem-se so o completo, que e o ultimo.
while [__import__("_ppt").title_text(s) for s in prs.slides].count("Lacunas da Literatura") > 1:
    _k = _H.slide_index_by_text(prs, "Lacunas da Literatura")
    _H.delete_slide(prs, _k)

# ============================================================================
#  CONTEXTUALIZACAO — dois slides viram um
#
#  Pedido do mestrando em 20/11/2026: o tempo de apresentacao caiu para 15
#  minutos, e os slides "Introdução" (divisor vazio) e "Contextualização — o
#  problema" nao estavam bons nem no texto nem na forma.
#
#  O QUE ESTAVA RUIM, e e util registrar para nao repetir:
#   - o divisor gastava um slide inteiro para dizer uma palavra;
#   - o corpo eram QUATRO blocos de mesmo peso ocupando cinco polegadas: sem
#     hierarquia, o olho nao sabe onde pousar e a plateia le tudo ou nada;
#   - as quatro frases diziam o obvio ("mercados sao dinamicos e volateis")
#     sem chegar a pergunta da pesquisa, que ficava para outro slide.
#
#  O QUE FICOU: um slide so, com tres blocos em vez de quatro — cada um com
#  uma funcao distinta (o que se preve, por que o texto entra, por que e
#  dificil) — e, no pe, a faixa com a pergunta da dissertacao, que e o fio que
#  a plateia precisa levar da introducao.
# ============================================================================
troca_corpo(
    "Contextualização — o problema",
    [("O que se quer prever.",
      "A direção e o risco de um ativo — as duas decisões que orientam investimento e gestão "
      "de risco."),
     ("Por que o texto entra.",
      "O preço reflete o passado, mas também a notícia. Parte da informação que move a cotação "
      "não está nos números: está no texto, antes de virar preço."),
     ("Por que é difícil.",
      "O sinal é fraco e os episódios que movem o preço são raros. Por isso, nesta pesquisa, "
      "nenhum resultado é comparado com o acaso: cada um enfrenta um adversário declarado.")],
    novo_titulo="Introdução: o problema",
    top_corpo=1.70, alt_corpo=3.45, sz_label=19, sz_desc=16.5, space=16)

# idx_titulo casa o TITULO exato. slide_index_by_text faria busca por
# substring e acharia primeiro a agenda do slide 2, que lista "Introdução".
faixa_destaque(
    prs.slides[idx_titulo("Introdução: o problema")],
    "A pergunta desta dissertação:",
    "o sentimento das notícias melhora a previsão de direção e de volatilidade da **PETR4**?",
    # 16 pt porque a frase e longa e a faixa tem margem interna: a 17 pt ela
    # passava de duas linhas em fontes mais largas que a Arial.
    top=5.42, altura=0.95, sz_rotulo=14.5, sz_texto=16)

# o divisor "Introdução" sai por ultimo, e por titulo EXATO: o seu conteudo
# agora vive no slide unico acima.
_k = idx_titulo("Introdução")
if _k >= 0:
    _H.delete_slide(prs, _k)

# ============================================================================
#  DADOS — o slide do corpus passa a cobrir as DUAS fontes de texto
#
#  Pedido do mestrando em 20/11/2026: os slides de dados nao diziam nada sobre
#  as divulgacoes da CVM, que sao a maior adicao desde julho. Ele tem 15
#  minutos, entao a correcao NAO pode ser um slide a mais: o slide do corpus
#  de imprensa vira um slide de duas colunas, imprensa e CVM lado a lado.
#
#  O contraste entre as colunas e, ele proprio, o argumento metodologico do
#  trabalho: na imprensa a relevancia e definida por NOS, por uma taxonomia de
#  152 termos; na CVM e definida por LEI. Por isso as duas colunas trazem a
#  mesma linha "Relevancia definida por".
# ============================================================================
_FUN = N.jload("funil_de_dados.json")
_E1 = _FUN["etapas_da_coleta"]["1_coletados"]
_P4 = _FUN["petr4"]

_sl = troca_corpo(
    "Dados: Corpus de Notícias",
    [("IMPRENSA — desde o início", ""),
     ("O que é:",
      "261.960 manchetes datadas, de 5 portais (InfoMoney, Exame, MoneyTimes, "
      "Petronotícias, Poder360), 2016–2026."),
     ("Cada registro traz:",
      "data e hora exatas, fonte, título, resumo, URL e categoria temática."),
     ("Relevância definida por:", "NÓS — taxonomia própria de 152 termos.")],
    novo_titulo="Dados: as duas fontes de texto",
    top_corpo=1.42, alt_corpo=2.45, sz_label=14, sz_desc=13, space=5,
    size_titulo=28)

# a coluna da esquerda e reposicionada e estreitada; a da direita e nova
for _sh in _sl.shapes:
    if _sh.has_text_frame and _sh.text_frame.text.strip().startswith("IMPRENSA"):
        _sh.left, _sh.width = Inches(0.60), Inches(6.05)

_tb = _sl.shapes.add_textbox(Inches(6.95), Inches(1.42), Inches(5.85), Inches(2.45))
_H.fill_definitions(_tb.text_frame, [
    ("CVM — nova desde julho", ""),
    ("O que é:",
     f"{num(_E1['total'], 0)} documentos de {A1['n_papeis']} companhias da B3, "
     f"{A1['periodo']}, do portal de dados abertos do regulador."),
    ("Duas categorias, e só duas:",
     f"{num(_E1['fato_relevante'], 0)} Fatos Relevantes e "
     f"{num(_E1['comunicado_ao_mercado'], 0)} Comunicados ao Mercado."),
    ("Relevância definida por:", "LEI — Resolução CVM 44; hora pelo recibo oficial."),
], sz_label=14, sz_desc=13, space=5)
N.normaliza_corpo(_tb)

_cab = ["Data de entrega", "Categoria", "Assunto"]
def _corta(t, n=76):
    """Corta no limite de palavra: cortar no meio de uma palavra parece erro."""
    return t if len(t) <= n else t[:t.rfind(" ", 0, n)].rstrip(" ,;") + "…"


_lin = [[N.dbr(a["data"]), a["categoria"], _corta(a["assunto"])] for a in _P4["amostra"]]
_gt = _sl.shapes.add_table(len(_lin) + 1, 3, Inches(0.60), Inches(4.12),
                           Inches(12.2), Inches(1.42)).table
for _j, _w in enumerate([1.9, 2.6, 7.7]):
    _gt.columns[_j].width = Inches(_w)
for _j, _c in enumerate(_cab):
    _cel = _gt.cell(0, _j)
    _cel.text = _c
    for _p in _cel.text_frame.paragraphs:
        for _r in _p.runs:
            _r.font.bold = True
            _r.font.size = Pt(12)
for _i, _l in enumerate(_lin, start=1):
    for _j, _v in enumerate(_l):
        _cel = _gt.cell(_i, _j)
        _cel.text = str(_v)
        for _p in _cel.text_frame.paragraphs:
            for _r in _p.runs:
                _r.font.size = Pt(11.5)
                _r.font.bold = (_j == 1 and _v == "Fato Relevante")

faixa_destaque(
    _sl,
    "O recorte, igual nas duas fontes:",
    f"só entra o que foi divulgado **após o fechamento (17h)**. Na PETR4: "
    f"{num(_P4['total'], 0)} documentos da CVM, dos quais "
    f"**{num(_P4['fato_relevante'], 0)} Fatos Relevantes**.",
    top=5.72, altura=0.80, sz_rotulo=14, sz_texto=14.5)

nota_rodape(_sl, "Amostra real de divulgações da PETR4 (cvm_para_classificar.csv). "
                 "Fonte: elaborado pelo autor.", top=6.62)

# ============================================================================
#  ESCOPO nos slides HERDADOS de julho
#
#  Os slides montados aqui recebem a faixa de escopo em add_tabela. Os que vem
#  do deck de julho nao passam por ali, e sao justamente os que mais confundem:
#  trazem tabela, sao TODOS da PETR4 e nada no slide diz isso. Pedido do
#  mestrando em 20/11/2026.
# ============================================================================
for _tit, _esc in [
    ("Objetivos e Hipóteses",
     "Papel: a dissertação tem por alvo a PETR4; as hipóteses foram depois testadas "
     "também nos dez papéis"),
    ("Contribuições",
     "Papéis: contribuições formuladas sobre a PETR4 em julho, e estendidas depois aos "
     "dez papéis e às 56 companhias da CVM"),
    ("Dados: Preços da PETR4 (B3)",
     "Papel: PETR4, e somente a PETR4 — base de preços do ativo da dissertação"),
    ("Dados: as duas fontes de texto",
     "Papéis: o corpus de imprensa é do ativo da dissertação, a PETR4; o corpus da CVM cobre "
     "56 companhias da B3, a PETR4 entre elas"),
    ("Taxonomia Temática das Notícias (7 categorias)",
     "Papel: PETR4 — taxonomia aplicada ao corpus de imprensa do ativo da dissertação"),
    ("Experimentos e Resultados: Direção",
     "Papel: PETR4, e somente a PETR4 — o resultado nos outros nove papéis vem adiante"),
    ("Ablação por categoria temática",
     "Papel: PETR4, e somente a PETR4 — ablação sobre o corpus de imprensa"),
]:
    marca_escopo_por_titulo(_tit, _esc)

prs.save(str(OUT))
print(f"gerado: {OUT.name} — {len(prs.slides._sldIdLst)} slides")
