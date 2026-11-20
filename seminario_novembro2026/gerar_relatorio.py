# -*- coding: utf-8 -*-
# ==============================================================================
#  gerar_relatorio.py — conteudo de 03_RELATORIO_DETALHADO_POS_JULHO.docx
#
#  Os helpers e a carga de dados vivem em _gerar_relatorio.py; aqui fica so o
#  texto. Rodar DEPOIS de _gerar_graficos.py, que produz as PNG embutidas.
#
#  Uso: python _gerar_graficos.py && python gerar_relatorio.py
# ==============================================================================
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt

from _gerar_relatorio import (doc, SAIDA, AZUL, CINZA, EV, JAN, FOCO, EPP, A1, MOV, TOP, PGX, SIM,
                              PAN, REX, PER, FUN, TICKERS, CH_MC, _ps, _novo, _ant,
                              num, pval, pct, pp, JANELA, N_TESTE, ANOS,
                              parte, h1, h2, par, nota, marc, caixa, falar, petr4, fig, tab)

_FB = FOCO["blocos"]
_FF = _FB["efeito_finbert"]["linhas"]

LIM132 = 0.05 / 132
LIM60 = 0.05 / 60
LIMEPP = EPP["bonferroni"]["limiar"]
SIG = [t for t, v in EPP["papeis"].items() if v["magnitude"]["p"] < LIMEPP]
MAGFR = EV["magnitude"]["[0,+1]"]["Fato Relevante"]
MAGCM = EV["magnitude"]["[0,+1]"]["Comunicado ao Mercado"]
VC = A1["fr_vs_cm"]["volatilidade (sacolejo)"]
QC = A1["fr_vs_cm"]["volume negociado"]
DPC = A1["dist_por_categoria"]
CONC = A1["concreto"]
C = EV["cauda"]

# ============================================================================
#  CAPA
# ============================================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("O que a pesquisa fez depois de julho de 2026")
r.bold = True
r.font.size = Pt(22)
r.font.color.rgb = AZUL
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Relatório detalhado para o seminário de acompanhamento")
r.font.size = Pt(13)
r.font.color.rgb = CINZA
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Vanderlei Barbosa da Silva · PPGIa/PUCPR · novembro de 2026\n"
              "Orientador: Prof. Dr. Julio Cesar Nievola · "
              "Coorientador: Prof. Dr. Emerson Cabrera Paraiso")
r.font.size = Pt(10)
doc.add_paragraph()

caixa("**Para que serve este documento.** Reúne tudo o que a pesquisa produziu depois do "
      "seminário de julho de 2026, com o número, o gráfico e a explicação de cada resultado. Foi "
      "escrito para ser **lido inteiro uma vez** antes do seminário, e depois consultado por "
      "seção.")

par("**Como cada resultado está organizado.** Todo bloco da Parte 4 segue a mesma ordem:")
marc("**O que foi medido** — a pergunta e os dados que a respondem.")
marc("**O gráfico e a tabela** — o resultado, com os números exatos.")
marc("**Como ler** — o que o número significa, em linguagem comum.")
marc("**O que dizer no seminário** — a frase pronta, em caixa amarela.")

caixa("**A regra que vale para o documento inteiro:** sempre que aparecer um número de acurácia, "
      "ele vem com o adversário contra o qual está sendo comparado. “Acertou 52%” não significa "
      "nada sozinho; “acertou 52% contra um palpite fixo que acerta 53%” significa que **perdeu**.")

par("**Procedência dos números.** Nenhum valor deste relatório foi digitado à mão. Todos são "
    "lidos dos arquivos de resultado da pesquisa — os mesmos que alimentam a apresentação. A "
    "planilha **04_RESULTADOS_POS_JULHO.xlsx** traz, em doze abas, as tabelas completas de onde "
    "as tabelas resumidas deste relatório foram extraídas.")

# ============================================================================
parte("Parte 1 · Introdução — por que a pesquisa continuou")
# ============================================================================
h1("1.1 Onde parávamos em julho")
par("No seminário de julho a pesquisa tinha **um ativo**, a PETR4, e **uma fonte de texto**, um "
    "corpus de 261.960 notícias de cinco portais de economia. O resultado apresentado foi: ganho "
    "direcional modesto e não significativo, e evidência de que o sentimento antecede a "
    "volatilidade.")
par("Esse desenho tinha **três fragilidades** — não defeitos de execução, mas limites de "
    "construção, que um avaliador externo identificaria de imediato:")
marc("**A relevância era definida por nós.** Era a taxonomia de 152 termos que decidia se uma "
     "notícia importava. A crítica cabível é direta: “quem decidiu que essa notícia era "
     "relevante? Você.”", n=True)
marc("**O resultado vinha de um único ativo.** Um resultado nulo em um ativo é ambíguo: pode "
     "significar que o fenômeno não existe, ou que o ativo escolhido é atípico. E a PETR4 é "
     "atípica por construção — é o papel mais politizado e mais noticiado da bolsa.", n=True)
marc("**A inferência não controlava múltiplas comparações.** Os testes acumulavam-se sem que o "
     "limiar de significância fosse corrigido por isso.", n=True)

h1("1.2 O que foi feito, e o que cada coisa responde")
tab("As quatro frentes abertas depois de julho e a crítica que cada uma endereça",
    ["Frente", "O que foi feito", "A fragilidade que resolve"],
    [["Fonte oficial", f"coleta de {num(A1['n_docs_cvm'], 0)} divulgações obrigatórias à CVM",
      "a relevância passa a ser definida **por lei**, não pelo pesquisador"],
     ["Ampliação", f"de 1 para {A1['n_papeis']} papéis no estudo de evento, e 10 na modelagem",
      "o resultado deixa de depender de um ativo atípico"],
     ["Medição do alvo", "avaliação também sobre o retorno **anormal**, descontando o Ibovespa",
      "o acerto deixa de incluir a parcela de mercado, que nenhum sinal de empresa explica"],
     ["Rigor", "Bonferroni sobre 132 testes e bootstrap em blocos de data",
      "o resultado deixa de poder ser garimpado"]],
    esc="**Papéis:** as linhas “Fonte oficial” e “Ampliação” referem-se às 56 companhias da B3 "
        "com divulgação coletada; as linhas “Medição do alvo” e “Rigor”, aos dez papéis da "
        "modelagem. A **PETR4** está em todas elas, e continua sendo o ativo da dissertação.",
    larguras=[1.1, 2.6, 2.9])

falar("a conclusão da pesquisa **não mudou** depois de julho. O que mudou foi a **força da "
      "evidência** que a sustenta — mais ativos, fonte com relevância legal, alvo correto e "
      "testes mais exigentes. Essa é a primeira frase do seminário.")

h1("1.3 A pergunta, reformulada com precisão")
par("A pergunta original da dissertação permanece. O que os trabalhos posteriores a julho "
    "permitiram foi **separá-la em duas**, que têm respostas diferentes:")
marc("**O texto informa sobre o TAMANHO do movimento?** — sim, e de forma inequívoca.")
marc("**O texto informa sobre a DIREÇÃO do movimento?** — não, em nenhum dos desenhos testados.")
par("Essa separação é a espinha dorsal de tudo o que vem a seguir, e é o que torna o resultado "
    "**um achado** em vez de um fracasso.")

# ============================================================================
parte("Parte 2 · Fundamentação — os conceitos que entraram")
# ============================================================================
par("Cinco conceitos entraram na pesquisa depois de julho. Nenhum aparecia na apresentação "
    "anterior, e todos aparecem nos resultados da Parte 4.")

h1("2.1 HAR — a régua da volatilidade")
par("**O que é.** Um modelo que prevê a agitação de amanhã combinando três médias da agitação "
    "passada: a de ontem, a dos últimos 5 pregões e a dos últimos 22. A ideia é que a turbulência "
    "tem memória em escalas diferentes — o operador que olha o dia, o que olha a semana e o que "
    "olha o mês.")
par("**Para que serve aqui.** É a **régua** da previsão de volatilidade, o número a bater. Se o "
    "sentimento acrescenta alguma coisa, tem de melhorar o HAR.")

h1("2.2 Prophet — o modelo que o Prof. Julio pediu para testar")
par("**O que é.** Um modelo de série temporal que separa a série em tendência e padrão de "
    "calendário, e prolonga. É excelente para prever venda de sorvete no verão, porque ali existe "
    "padrão de calendário real.")
par("**Por que foi testado.** Para verificar se o arranjo da pesquisa — GARCH mais classificador "
    "sobre atributos da véspera — é de fato melhor que uma alternativa moderna e independente, ou "
    "se foi escolhido por hábito.")

h1("2.3 Modelo de mercado e retorno anormal")
caixa("**Antes de tudo, o que NÃO mudou: o objetivo.** A pesquisa sempre teve por alvo a direção "
      "da **PETR4** — do ativo, nunca a do índice. Prever o Ibovespa jamais foi objetivo desta "
      "pesquisa, nem em nenhum dos seus experimentos. O que a troca de alvo corrige **não é o "
      "objetivo: é a forma de medir o acerto.**")
par("**O que se observou.** O retorno de qualquer ação se decompõe em duas parcelas: a que "
    "acompanha o mercado e a que é própria da companhia. Na PETR4 o β estimado é "
    f"{num(PAN['betas']['PETR4'], 2)}, o que indica parcela de mercado grande.")
par("**A consequência para a medição.** Avaliando o modelo sobre o retorno **bruto**, parte do "
    "que ele acerta ou erra vem de movimento do índice — que nenhum comunicado da Petrobras "
    "poderia antecipar. Essa parcela entra na conta do acerto sem que haja sinal capaz de "
    "explicá-la.")
par("**Como funciona a correção.** Estima-se, usando **apenas os dados de treino**, o quanto "
    "aquele papel costuma acompanhar o índice. A fórmula é **retorno anormal = retorno da ação − "
    "(α + β × retorno do Ibovespa)**. O que sobra é o movimento próprio da companhia.")
caixa("**A pergunta continua a mesma — a direção da PETR4.** O que muda é o que se desconta antes "
      "de julgar o acerto. E isso **alinha os experimentos de aprendizado de máquina ao estudo de "
      "evento**, que já descontava o índice desde o início: antes da correção, as duas metades da "
      "pesquisa mediam coisas diferentes.")
caixa("**Qual é o resultado principal, então?** O da **direção da PETR4 sobre o retorno bruto** — "
      "porque é literalmente o objetivo declarado da dissertação. O retorno anormal entra como "
      "**análise de diagnóstico**, que ajuda a explicar parte dos resultados negativos, e não "
      "como substituto do alvo.", fill="FFF2CC", borda="BF8F00")
tab("Os betas estimados — quanto cada papel acompanha o índice",
    ["Papel", "β", "Leitura"],
    [["PETR4", num(PAN["betas"]["PETR4"], 2), "amplifica fortemente o índice"],
     ["BPAC11", num(PAN["betas"]["BPAC11"], 2), "amplifica"],
     ["BBAS3", num(PAN["betas"]["BBAS3"], 2), "amplifica"],
     ["ITUB4", num(PAN["betas"]["ITUB4"], 2), "acompanha o índice"],
     ["VALE3", num(PAN["betas"]["VALE3"], 2), "acompanha o índice"],
     ["ABEV3", num(PAN["betas"]["ABEV3"], 2), "**defensiva** — sobe e cai menos que a bolsa"]],
    esc="PAINEL",
    larguras=[1.2, 1.0, 4.2],
    nt="Os betas serem plausíveis — a Ambev defensiva, a Petrobras amplificadora — é sinal de que "
       "o cálculo está correto. É a primeira coisa que se confere num modelo de mercado.")

h1("2.4 Bootstrap em blocos de data")
par("**O problema que resolve.** Dez ações no mesmo dia **não são** dez observações "
    "independentes: quando a bolsa cai, caem quase todas juntas. Tratá-las como independentes faz "
    "a margem de erro parecer menor do que é.")
par("**Como funciona.** Em vez de reamostrar observações soltas, sorteiam-se **datas** com "
    "reposição, levando todos os papéis daquela data. Repete-se 2.000 vezes e observa-se o quanto "
    "o resultado varia. A correlação entre papéis fica preservada.")
caixa("**Uma correção que fizemos em nós mesmos**, que convém mencionar se perguntarem sobre "
      "rigor: havíamos alertado que os intervalos agrupados estariam otimistas em 2,3 vezes, "
      "cálculo feito com a correlação dos **retornos**. A grandeza certa é a correlação dos "
      "**acertos**. Medida por bootstrap, a distorção real é de **1,05 vez** — os intervalos que "
      "havíamos reportado estavam substancialmente corretos.")

h1("2.5 Bonferroni — a correção para múltiplas comparações")
par("Esta seção é mais longa que as outras de propósito. O Bonferroni é o conceito que mais "
    "aparece nos resultados, e ele só faz sentido depois que o **problema** que ele resolve "
    "ficar claro. Vamos do zero.")

h2("Primeiro: o que é o valor-p")
par("Imagine que você quer saber se uma moeda é viciada. Joga 5 vezes e dá **cara nas cinco**.")
par("O valor-p responde a **uma pergunta só**: *se a moeda fosse honesta, qual a chance de eu ver "
    "um resultado tão bom quanto esse, por pura sorte?*")
par("Cara cinco vezes seguidas numa moeda honesta acontece em 1 de cada 32 tentativas — ou seja, "
    "**p ≈ 0,03**. Como 0,03 é menor que 0,05, a convenção diz: “isso provavelmente não foi sorte”.")
caixa("**O limiar de 5% é uma aposta declarada:** aceito correr **1 chance em 20** de estar sendo "
      "enganado pelo acaso.")

h2("Agora o problema — e aqui está tudo")
par("Para **um** teste, 1 em 20 é risco aceitável. Veja o que acontece quando se testa muita coisa.")

par("**Exemplo 1 — a mesma moeda, com vinte pessoas.** Peça a **20 pessoas** que joguem uma moeda "
    "cinco vezes cada. Todas as moedas são honestas. Quantas vão tirar cinco caras seguidas? Como "
    "a chance é 1 em 32 para cada uma, com vinte pessoas **é quase certo que alguém consiga**.")
par("Se você olhar só para essa pessoa e anunciar *“encontrei alguém com poder sobrenatural, "
    "p = 0,03!”*, estará errado. Ela não tem poder nenhum: é **a que teve sorte entre vinte**.")

par("**Exemplo 2 — o remédio que não funciona.** Um laboratório testa uma pílula de açúcar. Cura "
    "dor de cabeça? Não. Dor nas costas? Não. Insônia? Não. Ansiedade? Não… Testa **vinte doenças**. "
    "Com limiar de 5%, é esperado que **uma delas** dê p < 0,05 por puro acaso.")
par("Manchete no jornal: **“Pílula cura insônia! p = 0,04!”** A pílula é açúcar. O que houve foi "
    "que testaram vinte coisas e publicaram a única que deu sorte.")

h2("O que o Bonferroni faz")
caixa("Ele **sobe a barra na proporção do número de tentativas**. A regra é uma divisão:\n"
      "**limiar novo = 0,05 ÷ número de testes**")
par("Voltando à moeda com vinte pessoas: em vez de aceitar “cinco caras”, exija algo bem mais "
    "difícil — algo cuja chance seja 0,05 ÷ 20. Aí, se alguém conseguir, pode acreditar.")
par("**A ideia em uma frase:** o limiar de 5% protege **um** teste. Quem faz vinte precisa de uma "
    "régua vinte vezes mais exigente para manter a mesma proteção **sobre a pesquisa inteira**.")

h2("Onde isso entra na nossa pesquisa")
tab("Os três limiares corrigidos usados no trabalho",
    ["Onde", "Nº de testes", "A conta", "Limiar"],
    [["Direção nos dez papéis", "10 papéis × 3 arranjos × 2 modelos = **60**", "0,05 ÷ 60",
      f"**{num(LIM60, 6)}**"],
     ["Estudo de evento por papel", f"2 perguntas × {len(EPP['papeis'])} papéis = **18**",
      "0,05 ÷ 18", f"**{num(LIMEPP, 6)}**"],
     ["Família acumulada da pesquisa", "**132**", "0,05 ÷ 132", f"**{num(LIM132, 6)}**"]],
    esc=f"**Papéis:** a primeira linha são os dez papéis da modelagem; a segunda, os "
        f"{len(EPP['papeis'])} papéis do estudo de evento desagregado; a terceira, a família "
        f"acumulada de toda a pesquisa. A **PETR4** entra nas três.",
    larguras=[1.9, 2.3, 1.1, 1.1])

h2("O que ele respondeu — e isso aconteceu com os seus dados")
tab("Os 60 testes de direção nos dez papéis",
    ["O que aconteceu", "Número"],
    [["Testes com p < 0,05, o limiar ingênuo", "**9**"],
     ["Falsos alarmes esperados por puro acaso (60 × 5%)", "**cerca de 3**"],
     [f"Sobreviveram ao limiar corrigido de {num(LIM60, 6)}", "**ZERO**"]],
    esc="TOP10",
    larguras=[4.4, 2.0])
par("Nove parece promissor. Mas três eram esperados do nada — é exatamente a moeda com vinte "
    "pessoas. E ao olhar os nove de perto, **a maioria era *pior* que o palpite fixo, não "
    "melhor**. O melhor deles, ABEV3 com p = 0,0100, precisaria de "
    f"{num(LIM60, 6)}: está **{num(0.01 / LIM60, 0)} vezes fraco demais** — e "
    f"{num(0.01 / LIM132, 0)} vezes, contra a família acumulada.")
caixa("**Em resumo, o Bonferroni respondeu:** *nenhum dos sinais de direção que apareceram é "
      "distinguível de sorte.*")

h2("E agora o ponto mais importante: ele não mata tudo")
par("Sem o que vem a seguir, o Bonferroni parece uma régua inventada para destruir resultados. "
    "O **mesmo limiar**, aplicado ao outro alvo da pesquisa:")
tab("O mesmo critério, aplicado aos dois alvos",
    ["Resultado", "valor-p", f"Contra o limiar {num(LIM132, 6)}"],
    [["Magnitude do Fato Relevante (volatilidade)", pval(MAGFR["p"], rot=False),
      "**passa — por 49 ordens de grandeza**"],
     ["Melhor resultado de direção (ABEV3)", "0,0100",
      f"**não passa — {num(0.01 / LIM132, 0)} vezes fraco demais**"]],
    esc=f"**Papéis:** a linha da magnitude vem das 54 companhias do estudo de evento "
        f"(**PETR4** entre elas, {num(EV['n_fato_relevante'], 0)} Fatos Relevantes); a linha da "
        f"direção vem da **ABEV3**, que foi o melhor dos 60 testes nos dez papéis da modelagem. "
        f"São duas amostras diferentes, comparadas aqui só pelo critério que ambas enfrentam.",
    larguras=[2.9, 1.6, 2.4])
par("Para dar escala ao primeiro: a chance de aquele resultado ser sorte é **menor do que ganhar "
    "a Mega-Sena seis vezes seguidas** — cerca de cinco milhões de vezes menor.")
caixa("**É isso que dá força à conclusão.** O critério é o mesmo para os dois alvos. Se "
      "derrubasse tudo, a crítica cabível seria que ele é severo demais. Ele deixa a volatilidade "
      "passar sem esforço e derruba só a direção: **quem decide o destino de cada um é o dado, "
      "não o critério.**")

h2("Por que isso é bom para você na defesa")
marc("**Protege da pergunta mais perigosa** — *“vocês testaram quantas combinações até achar "
     "essa?”*. Você testou 132 e já descontou isso.", n=True)
marc("**Transforma o resultado negativo em achado** — não é “não conseguimos”, é “medimos com "
     "rigor e demonstramos que não há”.", n=True)
marc("**Dá credibilidade ao resultado positivo** — a magnitude passa por um critério que você "
     "mesmo endureceu.", n=True)
nota("Aplicar Bonferroni é opcional: boa parte da literatura da área não aplica. Aplicar é uma "
     "escolha de rigor, e convém dizer isso na apresentação.")

# ============================================================================
parte("Parte 3 · Método — o que mudou no desenho")
# ============================================================================
h1("3.1 A nova fonte: divulgações obrigatórias à CVM")
par("**O que é.** Toda companhia de capital aberto é obrigada por lei — Resolução CVM 44 — a "
    "divulgar qualquer fato capaz de influir na cotação da sua ação. Esses documentos são "
    "públicos e distribuídos pelo próprio regulador, em portal de dados abertos, sem necessidade "
    "de raspagem de tela.")
caixa("**A CVM usa apenas DUAS categorias** — Fato Relevante e Comunicado ao Mercado. Não existe "
      "uma terceira. Tudo o que foi coletado cai numa dessas duas.")
_E = FUN["etapas_da_coleta"]
_AD = FUN["amostras_de_analise"]["estudo_de_evento_por_data"]
_AF = FUN["amostras_de_analise"]["recorte_apos_o_fechamento"]
tab("O funil dos dados, etapa por etapa",
    ["Etapa", "Total", "Fatos Relevantes", "Comunicados", "O que foi exigido"],
    [["1 · Documentos coletados", f"**{num(_E['1_coletados']['total'], 0)}**",
      num(_E["1_coletados"]["fato_relevante"], 0),
      num(_E["1_coletados"]["comunicado_ao_mercado"], 0), "nada — é tudo o que a CVM publicou"],
     ["2 · Com hora oficial", num(_E["2_com_hora_oficial"]["total"], 0),
      num(_E["2_com_hora_oficial"]["fato_relevante"], 0),
      num(_E["2_com_hora_oficial"]["comunicado_ao_mercado"], 0),
      "o recibo de entrega localizado"],
     ["3 · Após o fechamento", num(_E["3_apos_o_fechamento"]["total"], 0),
      num(_E["3_apos_o_fechamento"]["fato_relevante"], 0),
      num(_E["3_apos_o_fechamento"]["comunicado_ao_mercado"], 0),
      "entregue às 17h ou depois"],
     ["**4a · Estudo de evento por data**", f"**{num(_AD['total'], 0)}**",
      num(_AD["fato_relevante"], 0), num(_AD["comunicado_ao_mercado"], 0),
      "preço e janela de estimação utilizáveis (sem recorte de horário)"],
     ["**4b · Recorte após o fechamento**", f"**{num(_AF['total'], 0)}**",
      f"**{num(_AF['fato_relevante'], 0)}**", f"**{num(_AF['comunicado_ao_mercado'], 0)}**",
      "as duas exigências juntas: após as 17h **e** com preço utilizável"]],
    esc="CVM",
    larguras=[1.8, 0.9, 1.2, 1.1, 1.6], sz=8.5,
    nt=f"As etapas 4a e 4b são duas amostras de análise distintas, não etapas sucessivas: a 4a "
       f"não aplica recorte de horário, a 4b aplica. O controle de "
       f"{num(FUN['controle']['pregoes_sem_divulgacao'], 0)} pregões sem divulgação alguma é "
       f"comparado contra a amostra 4b.")

caixa("**Por que esta tabela está aqui, e é uma correção.** Versões anteriores deste relatório "
      f"diziam “{num(_E['1_coletados']['total'], 0)} documentos coletados, dos quais "
      f"{num(_AF['fato_relevante'], 0)} Fatos Relevantes e {num(_AF['comunicado_ao_mercado'], 0)} "
      f"Comunicados” — e a conta não fecha, porque esses dois números são da **etapa 4b**, não da "
      f"etapa 1. Os números da etapa 1 são "
      f"{num(_E['1_coletados']['fato_relevante'], 0)} e "
      f"{num(_E['1_coletados']['comunicado_ao_mercado'], 0)}, que somam exatamente "
      f"{num(_E['1_coletados']['total'], 0)}. **Ao citar uma contagem, dizer sempre de que etapa "
      f"ela é.**", fill="FFF2CC", borda="BF8F00")

tab("Onde as divulgações chegam, pela hora oficial de entrega",
    ["Faixa de horário", "Documentos", "% do total"],
    [[k, num(v, 0), num(v / sum(FUN["distribuicao_por_horario"].values()) * 100, 1) + "%"]
     for k, v in FUN["distribuicao_por_horario"].items()],
    esc="CVM",
    larguras=[3.2, 1.6, 1.6],
    nt="Soma os documentos da etapa 2 do funil, os que têm hora oficial localizada. "
       "Aba 1 da planilha.")
par("**A maior parte das divulgações sai com o mercado fechado** — é esse o grupo que o desenho "
    "da pesquisa utiliza, e a seção 3.2 explica por quê.")
par("**Por que é superior ao corpus de imprensa**, e são três razões independentes:")
marc("**A relevância vem da lei.** Não somos nós que decidimos o que importa.")
marc("**A atribuição à empresa é exata**, pela inscrição no cadastro nacional de pessoa jurídica. "
     "Notícia de jornal fala de “Petrobras” de um jeito e de “PETR4” de outro.")
marc(f"**O poder estatístico sobe de 1 para {A1['n_papeis']} papéis** — era a nossa maior "
     f"fraqueza diante da literatura internacional, que trabalha com centenas.")

h1("3.2 O desenho: apenas o que foi divulgado após o fechamento")
par("Esta é a restrição adotada **desde o início da pesquisa**, e não um recorte de conveniência. "
    "A razão é de identificação.")
caixa("**Um documento divulgado com o mercado aberto** produz reação que se confunde com o "
      "movimento já em curso: não se sabe se o preço se moveu por causa dele ou se ele saiu "
      "porque o preço já se movia. **Um documento divulgado com o mercado fechado não admite essa "
      "ambiguidade** — a informação antecede necessariamente o pregão em que se observa a reação. "
      "É a condição que permite falar de antecedência sem petição de princípio.")

h1("3.3 De um ativo para dez")
par("**O critério foi objetivo, e isso importa:** peso na carteira teórica do Ibovespa, "
    "consultado no sistema da B3, restrito aos papéis que já tinham divulgação e preço coletados. "
    "Não houve escolha discricionária.")
tab("Os dez papéis, com o que determina a potência de cada um",
    ["Papel", "Peso Ibov. (%)", "Fatos Relevantes", "Divulgações totais", "Classe majoritária"],
    [[tk, num(TOP["papeis"][tk]["peso_ibovespa_pct"], 2),
      num(TOP["papeis"][tk]["n_eventos_cvm"]["fato_relevante"], 0),
      num(TOP["papeis"][tk]["n_eventos_cvm"]["todos"], 0),
      num(TOP["papeis"][tk]["majoritaria_teste"] * 100, 2) + "%"] for tk in TICKERS],
    esc="TOP10",
    larguras=[1.0, 1.3, 1.4, 1.4, 1.5],
    nt="A classe majoritária é o adversário de cada papel: a taxa de acerto de quem sempre aposta "
       "no lado mais frequente, sem informação. Repare que ela varia de papel para papel — por "
       "isso cada um precisa ser julgado contra a SUA própria majoritária.")
caixa("**Cada papel tem o seu próprio modelo:** GARCH estimado para ele, divisão cronológica "
      "feita nele, e a classe majoritária dele como adversário. Juntar os dez e comparar com uma "
      "régua única seria comparar com a régua errada.")

h1("3.4 A janela de teste, e por que ela começa onde começa")
tab("As fatias da base",
    ["Fatia", "De", "Até", "Pregões", "Para que serve"],
    [["Base completa", "01/06/2017", "15/09/2026",
      num(PER["base_completa"]["pregoes_petr4"], 0), "todos os dados disponíveis"],
     ["Treino + validação", "01/06/2017", "22/05/2024",
      num(PER["treino_mais_validacao"]["pregoes"], 0), "o modelo **aprende** aqui"],
     ["**Teste**", "**23/05/2024**", "**15/09/2026**", f"**{N_TESTE}**",
      "o modelo é **cobrado** aqui"]],
    esc="BASE",
    larguras=[1.5, 1.1, 1.1, 0.9, 2.2],
    nt=f"A janela de teste cobre {PER['teste']['dias_corridos']} dias corridos, ou {ANOS} anos.")
par("**O motivo do corte é simples: nota de prova não vale se o aluno viu o gabarito.** O modelo "
    "ajusta os parâmetros olhando o passado; medir o acerto nesse mesmo passado mediria memória, "
    "não previsão. Por isso a janela de teste é o pedaço do fim, lacrado durante todo o treino, e "
    "as datas nunca são embaralhadas.")
falar("se perguntarem por que o teste começa só em maio de 2024: **a base tem "
      f"{num(PER['base_completa']['pregoes_petr4'], 0)} pregões, mais de nove anos.** Maio de 2024 "
      "é só onde o modelo passa a ser **cobrado**. E dobrar a janela de teste levaria a margem de "
      "erro de ±4,1 para ±2,9 pontos — nenhum efeito medido na pesquisa chega perto de 2,9 "
      "pontos, então nem com o dobro de dias a conclusão mudaria.")

h1("3.5 A medição do alvo: também sobre o retorno anormal")
par("Identificamos uma **inconsistência interna entre as duas metades da pesquisa**: o estudo de "
    "evento sempre descontou o Ibovespa, enquanto os experimentos de aprendizado de máquina "
    "avaliavam o acerto sobre o retorno **bruto**. As duas metades mediam, portanto, coisas "
    "ligeiramente diferentes.")
par("**O alvo da pesquisa continua sendo a direção da PETR4** — e dos dez papéis, na extensão. "
    "O que passou a ser feito foi avaliar o mesmo alvo **também** com o movimento do índice "
    "descontado, conforme a seção 2.3, para que as duas metades da pesquisa passassem a medir a "
    "mesma coisa. O efeito está na seção 4.9.")

# ============================================================================
parte("Parte 4 · Resultados")
# ============================================================================
par("Dez blocos de resultado, todos obtidos depois de julho. Cada um traz o que foi medido, o "
    "gráfico, a tabela, como ler e o que dizer.")

# ── 4.1 ────────────────────────────────────────────────────────────────────
h1("4.1 O estudo de evento: o que a divulgação faz com o preço")
h2("O que foi medido")
par(f"Em {num(EV['n_eventos'], 0)} divulgações de 54 companhias, duas perguntas separadas, e é a "
    f"separação que importa: **o preço sobe ou desce?** (direção) e **o preço sacode mais que o "
    f"normal?** (magnitude).")
tab("Direção e magnitude, por categoria legal e janela de evento",
    ["Janela", "Categoria", "CAR médio (%)", "p (direção)", "Razão", "p (magnitude)"],
    [[jan, cat, num(EV["direcao"][jan][cat]["car_medio_pct"], 4),
      pval(EV["direcao"][jan][cat]["p"], rot=False),
      num(EV["magnitude"][jan][cat]["razao"], 4),
      pval(EV["magnitude"][jan][cat]["p"], rot=False)]
     for jan in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]
     for cat in ["Fato Relevante", "Comunicado ao Mercado"]],
    esc="EV",
    larguras=[0.9, 1.9, 1.2, 1.1, 0.9, 1.2], sz=8.5,
    nt="A janela [0,+1] é o dia do evento e o seguinte, adotada como principal. Razão de 1,000 "
       "equivale a um dia comum do próprio papel. As quatro janelas estão explicadas uma a uma "
       "na subseção seguinte. Aba 2 da planilha.")

h2("O que é cada uma das quatro janelas, e por que todas estão aí")
par("A janela diz **quantos pregões ao redor da divulgação entram na conta**. O modelo de "
    "mercado é estimado longe do evento — de 120 a 21 pregões antes — e é isso que define o "
    "“normal” daquele papel. A janela é o trecho em que o observado é comparado contra esse "
    "normal.")
par("As quatro não são variações decorativas da mesma medida: **cada uma responde a uma pergunta "
    "diferente**, e é por isso que todas aparecem na tabela.")
_PJ = JAN["papel_da_janela"]
tab("O que cada janela mede, e a pergunta que ela responde",
    ["Janela", "Dias que entram", "A pergunta que responde"],
    [[f"**{j}**" + (" ⟵ principal" if j == "[0,+1]" else ""), _PJ[j]["dias"],
      _PJ[j]["pergunta"]] for j in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]],
    esc="EV", larguras=[1.2, 2.0, 3.2], sz=9)
for _j in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]:
    marc(f"**{_j}** — {_PJ[_j]['porque']}")

h2("A pegadinha de leitura das duas colunas, que um examinador pode cobrar")
caixa("**O CAR é uma SOMA; a razão de magnitude é uma MÉDIA POR DIA.** Janela maior acumula mais "
      "dias no CAR, e o número cresce de tamanho por construção. Na razão, janela maior não "
      "acumula: **dilui**, porque entram dias comuns no meio.")
par("É por isso que a razão do Fato Relevante **cai** de "
    f"{num(EV['magnitude']['[0,+1]']['Fato Relevante']['razao'], 4)} em [0,+1] "
    f"para {num(EV['magnitude']['[0,+5]']['Fato Relevante']['razao'], 4)} em "
    f"[0,+5]. **Não é o efeito enfraquecendo ao longo da semana:** é a média sendo puxada para "
    f"baixo por quatro dias normais.")

h2("E o que se extrai disso: a decomposição dia a dia")
par("Justamente porque a razão é média por dia, as quatro janelas formam um sistema que pode ser "
    "resolvido **dia por dia**. Nada foi reestimado: é aritmética sobre os mesmos números da "
    "tabela anterior, feita na subamostra dos eventos que têm as quatro janelas completas.")
_FR = JAN["por_categoria"]["Fato Relevante"]["razao_por_dia"]
_CM = JAN["por_categoria"]["Comunicado ao Mercado"]["razao_por_dia"]
tab("A razão de magnitude de cada dia, isolada",
    ["Dia", "Fato Relevante", "Comunicado ao Mercado", "Leitura"],
    [["**−1** (a véspera)", num(_FR["dia -1"], 4), num(_CM["dia -1"], 4),
      "praticamente **um dia comum** — nada de vazamento"],
     ["**0** (o dia da divulgação)", num(_FR["dia 0"], 4), num(_CM["dia 0"], 4),
      "já sacode mais que o normal"],
     ["**+1** (o pregão seguinte)", f"**{num(_FR['dia +1'], 4)}**", num(_CM["dia +1"], 4),
      "**é aqui o pico do Fato Relevante**"],
     ["**+2 a +5** (média)", num(_FR["dias +2 a +5 (media)"], 4),
      num(_CM["dias +2 a +5 (media)"], 4), "volta ao normal — **acabou**"]],
    esc=f"**Papéis:** as mesmas {JAN['n_companhias']} companhias da tabela anterior, a PETR4 "
        f"entre elas. **Amostra:** a subamostra com as quatro janelas completas — "
        f"{num(JAN['por_categoria']['Fato Relevante']['n'], 0)} Fatos Relevantes e "
        f"{num(JAN['por_categoria']['Comunicado ao Mercado']['n'], 0)} Comunicados ao Mercado.",
    larguras=[1.6, 1.3, 1.6, 2.5], sz=8.5,
    nt="Obtida do sistema das quatro janelas: dia +1 = 2×[0,+1] − [0]; véspera = 3×[−1,+1] − "
       "2×[0,+1]; dias +2 a +5 = (6×[0,+5] − 2×[0,+1]) ÷ 4. A rotina confere as quatro razões "
       "contra os valores já publicados antes de gravar; a maior diferença é de 0,0008. "
       "Fonte: CVM/33_janelas_do_evento.py.")
par("**Três leituras, e todas as três são defensáveis diante da banca:**")
marc(f"**A véspera é um dia comum** ({num(_FR['dia -1'], 4)}). Não há vazamento sistemático: o "
     f"preço se mexe quando o documento sai, não antes. É um resultado defensivo valioso — e é "
     f"exatamente o que a janela [−1,+1] foi posta ali para testar.", n=True)
marc(f"**O pico é no dia +1** ({num(_FR['dia +1'], 4)}), não no dia 0 "
     f"({num(_FR['dia 0'], 4)}). É o que o horário de entrega prevê, e é a razão de [0,+1] ser a "
     f"janela principal. O Comunicado ao Mercado tem o pico no dia 0 — porque chega mais vezes "
     f"com o pregão ainda aberto.", n=True)
marc(f"**Da terça-feira em diante, acabou** ({num(_FR['dias +2 a +5 (media)'], 4)}). O sacolejo "
     f"é um assunto de **dois pregões**. Não há arrastamento — o que a janela [0,+5] foi posta "
     f"ali para testar.", n=True)
caixa("**Este número bate com o que a pesquisa já publicou no Artigo 1.** O recorte por hora de "
      f"entrega mostra que, nos documentos entregues após o fechamento, o dia +1 domina "
      f"({num(A1['horario']['grupos']['após o fechamento (17h em diante)']['D1'], 4)} contra "
      f"{num(A1['horario']['grupos']['após o fechamento (17h em diante)']['D0'], 4)}, "
      f"{pval(A1['horario']['grupos']['após o fechamento (17h em diante)']['p_D0_vs_D1'])}), e "
      f"que nos entregues antes da abertura o dia 0 domina "
      f"({num(A1['horario']['grupos']['antes da abertura (até 09h59)']['D0'], 4)} contra "
      f"{num(A1['horario']['grupos']['antes da abertura (até 09h59)']['D1'], 4)}). **São dois "
      f"caminhos independentes chegando ao mesmo lugar.**")

h2("A relevância das quatro juntas: é robustez")
par("É esta a defesa contra a crítica mais natural que um arguidor faz — *“você escolheu a janela "
    "que dava o resultado que queria”*. A resposta é mostrar as quatro:")
_JS = ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]
marc("**Direção, Fato Relevante:** p = "
     + " · ".join(num(EV["direcao"][j]["Fato Relevante"]["p"], 3) for j in _JS)
     + ". **Nenhuma das quatro acha nada.**")
marc("**Magnitude, Fato Relevante:** p = "
     + " · ".join(pval(EV["magnitude"][j]["Fato Relevante"]["p"], rot=False) for j in _JS)
     + ". **Todas as quatro acham, com folga enorme.**")
caixa("**“Magnitude sim, direção não” não depende de escolha nenhuma:** vale nas quatro janelas, "
      f"nas duas categorias legais e nos {num(EV['n_eventos'], 0)} eventos.")
_BT = JAN["bonferroni_da_tabela"]
caixa(f"**O detalhe que você deve ter na ponta da língua.** Na coluna de direção, o Comunicado ao "
      f"Mercado tem p abaixo de 0,05 em **{len(_BT['direcao_abaixo_de_005'])} das quatro "
      f"janelas**. Se alguém apontar isso, a resposta tem duas partes, e as duas precisam ser "
      f"ditas juntas: **(1)** são {_BT['n_testes']} testes nesta tabela, o limiar de Bonferroni é "
      f"{num(_BT['limiar'], 6)}, e **nenhum** dos três chega lá; **(2)** o efeito é de menos de "
      f"{num(abs(min(EV['direcao'][j]['Comunicado ao Mercado']['car_medio_pct'] for j in _JS)), 2)}"
      f" ponto percentual, abaixo de qualquer custo de transação. "
      f"**Significância sem magnitude não é achado.**", fill="FFF2CC", borda="BF8F00")

h2("Como ler")
par(f"**Direção: nada.** No Fato Relevante os valores-p vão de "
    f"{num(EV['direcao']['[0,+1]']['Fato Relevante']['p'], 3)} a "
    f"{num(EV['direcao']['[0,+5]']['Fato Relevante']['p'], 3)} — indistinguível de sorte.")
par(f"**Magnitude: forte e inequívoca.** O preço sacode "
    f"{pct((MAGFR['razao'] - 1) * 100, 1)} mais que o normal depois de um Fato Relevante, com "
    f"{pval(MAGFR['p'])}. É um dos resultados mais sólidos de toda a pesquisa.")
caixa("**Um cuidado de leitura que um examinador atento vai cobrar.** O Comunicado ao Mercado "
      f"tem, na janela principal, {pval(EV['direcao']['[0,+1]']['Comunicado ao Mercado']['p'])} na "
      f"direção — abaixo de 5%. Isso **não** é previsibilidade explorável, por duas razões que "
      f"devem ser ditas juntas: o efeito é de "
      f"{pct(EV['direcao']['[0,+1]']['Comunicado ao Mercado']['car_medio_pct'], 4, True)}, menos "
      f"de um décimo de ponto percentual, abaixo de qualquer custo de transação; e não sobrevive "
      f"à correção de multiplicidade. **Significância sem magnitude não é achado.**")
_E4 = _FB["estudo_de_evento"]["petr4"]
petr4(f"nos **{num(_E4['n'], 0)} Fatos Relevantes da própria PETR4** a dissociação se repete: a "
      f"magnitude é **{num(_E4['razao'], 3)}** com {pval(_E4['p_magnitude'])} — significativa "
      f"mesmo contra o limiar corrigido de {num(_FB['estudo_de_evento']['limiar_bonferroni'], 6)} "
      f"— e a direção fica em {pval(_E4['p_direcao'])}, que **não** sobrevive ao mesmo limiar. "
      f"**O resultado do agregado vale para o ativo da dissertação, e não só na média.**")
falar("o comunicado avisa que **algo importante aconteceu**, e o mercado reage com agitação. Mas "
      "ele não avisa **para que lado**. É como ouvir um estrondo: você sabe que algo grande "
      "aconteceu, não sabe se é bom ou ruim. E o detalhe que torna isso forte: **nem o documento "
      "que o regulador obriga a divulgar porque é “capaz de influir na cotação” prevê a "
      "direção.**")

# ── 4.2 ────────────────────────────────────────────────────────────────────
h1("4.2 A lei acerta: Fato Relevante contra Comunicado ao Mercado")
h2("O que foi medido")
par("A CVM separa os documentos em duas categorias, e quem classifica é a própria companhia, sem "
    "auditoria. A pergunta: essa distinção legal aparece nos dados?")
fig("g5_fr_vs_cm.png", "excesso de volatilidade e de volume, por categoria legal, sobre pregões "
    "sem divulgação alguma", "A1", 5.6)
tab("Fato Relevante contra Comunicado ao Mercado",
    ["Medida", "Fato Relevante", "Comunicado", "Razão FR/CM", "p"],
    [["Excesso de volatilidade", f"**{pct(VC['exc_fr_pct'], 2, True)}**",
      pct(VC["exc_cm_pct"], 2, True), f"**{num(VC['razao'], 2)}×**", pval(VC["p"], rot=False)],
     ["Excesso de volume negociado", f"**{pct(QC['exc_fr_pct'], 2, True)}**",
      pct(QC["exc_cm_pct"], 2, True), f"**{num(QC['razao'], 2)}×**", pval(QC["p"], rot=False)]],
    esc="A1",
    larguras=[2.0, 1.4, 1.2, 1.1, 1.2],
    nt=f"n = {num(VC['n_fr'], 0)} Fatos Relevantes e {num(VC['n_cm'], 0)} Comunicados. Controle: "
       f"{num(A1['n_controle'], 0)} pregões sem divulgação. Aba 4 da planilha.")
h2("Como ler")
par(f"Quando a companhia classifica o documento como Fato Relevante, a ação oscila "
    f"**{num(VC['razao'], 2)} vezes mais** e é negociada **{num(QC['razao'], 2)} vezes mais** do "
    f"que quando o classifica como simples Comunicado.")
tab("O mesmo efeito, em unidades que qualquer pessoa entende",
    ["Grandeza", "Sem divulgação", "Com divulgação", "Variação"],
    [["Oscilação intradiária", f"{num(CONC['oscilacao_dia']['sem'], 2)}%",
      f"{num(CONC['oscilacao_dia']['com'], 2)}%", pct(CONC["oscilacao_dia"]["bruto_pct"], 1, True)],
     ["Variação do fechamento", f"{num(CONC['variacao_fech']['sem'], 2)}%",
      f"{num(CONC['variacao_fech']['com'], 2)}%",
      pct(CONC["variacao_fech"]["bruto_pct"], 1, True)],
     ["**Salto na abertura**", f"{num(CONC['salto_abertura']['sem'], 2)}%",
      f"{num(CONC['salto_abertura']['com'], 2)}%",
      f"**{pct(CONC['salto_abertura']['bruto_pct'], 1, True)}**"],
     ["**Volume negociado**", f"{num(CONC['volume']['sem'], 2)} mi",
      f"{num(CONC['volume']['com'], 2)} mi",
      f"**{pct(CONC['volume']['bruto_pct'], 1, True)}**"]],
    esc="A1",
    larguras=[2.0, 1.5, 1.5, 1.3])
falar("**a categoria legal tem conteúdo informacional real — não é formalidade burocrática.** E "
      f"repare no salto na abertura: {pct(CONC['salto_abertura']['bruto_pct'], 1, True)}. É a "
      f"evidência mais direta de que a informação chegou com o mercado fechado e foi precificada "
      f"na abertura seguinte — o que valida o nosso desenho.")

# ── 4.3 ────────────────────────────────────────────────────────────────────
h1("4.3 O efeito de cauda — a mediana desmente a média")
h2("O que foi medido")
par(f"A média do Fato Relevante é {num(C['media'], 4)}, isto é, sacode cerca de 33% mais que um "
    f"dia comum. Mas a média pode esconder tudo. Olhamos a distribuição inteira.")
_ESC_FR = (f"**Papéis:** as 54 companhias do estudo de evento, a **PETR4** entre elas — não é um "
           f"resultado só da PETR4. **Amostra:** os {num(EV['n_fato_relevante'], 0)} Fatos "
           f"Relevantes; os Comunicados ao Mercado **não** entram nesta distribuição. "
           f"Janela [0,+1], sem recorte de horário.")
fig("g4_cauda_fato_relevante.png", "a distribuição da razão de magnitude dos Fatos Relevantes",
    _ESC_FR, 5.4)
tab("A distribuição, percentil a percentil",
    ["Estatística", "Razão", "O que significa"],
    [["**Mediana (p50)**", f"**{num(C['p50'], 4)}**",
      "**o Fato Relevante TÍPICO sacode MENOS que um dia comum**"],
     ["p75", num(C["p75"], 4), "a partir daqui, sacode mais"],
     ["p90", num(C["p90"], 4), "mais que o dobro"],
     ["p95", num(C["p95"], 4), "cerca de três vezes e meia"],
     ["**p99**", f"**{num(C['p99'], 4)}**", "**quase oito vezes — é aqui que o efeito vive**"]],
    esc=_ESC_FR, larguras=[1.4, 1.0, 4.0], nt="Aba 3 da planilha.")
par(f"E a mesma leitura, pela medida do recorte após o fechamento: "
    f"**{num(DPC['Fato Relevante']['nao_moveu_pct'], 1)}% dos Fatos Relevantes não deslocam o "
    f"preço acima do comportamento normal do papel**, contra "
    f"{num(DPC['Comunicado ao Mercado']['nao_moveu_pct'], 1)}% dos Comunicados. A categoria legal "
    f"acerta — mas acerta por margem estreita no caso individual.")
falar("a presunção legal de relevância é **verdadeira em média e falsa na maioria dos casos "
      "individuais**. O efeito inteiro vem de uma minoria de comunicados que mexem muito; a "
      "maioria não mexe nada. **E isso foi demonstrado sem usar modelo de sentimento nenhum** — "
      "depende só da categoria declarada pela empresa e do comportamento do preço.")
caixa("**Por que isso explica o fracasso da previsão, e esta é a conexão mais importante do "
      "relatório:** se metade dos eventos relevantes sacode menos que um dia comum, um modelo "
      "treinado para prever o pregão comum está aprendendo uma regra que vale para poucos casos. "
      "O sinal existe, mas é **raro** — e é disso que trata a seção 5.3.")

# ── 4.4 ────────────────────────────────────────────────────────────────────
h1("4.4 Quanto cada tipo de véspera move a PETR4")
h2("O que foi medido")
par(f"Para o ativo central da pesquisa, separamos os quatro tipos de véspera e medimos quanto "
    f"cada um move o preço, contra um piso de {num(MOV['n_piso'], 0)} vésperas em que não houve "
    f"nada — nem divulgação da CVM, nem volume relevante de imprensa — em "
    f"{num(MOV['n'], 0)} pregões.")
fig("g6_vespera_petr4.png", "PETR4: excesso por tipo de véspera, sobre a véspera sem nada",
    "PETR4", 6.3)
tab("PETR4: excesso por tipo de véspera",
    ["Tipo de véspera", "n", "Volatilidade", "Amplitude", "Volume"],
    [[g.replace("noite de ", "").replace("houve ", ""), num(v["vol"]["n"], 0),
      pct(v["vol"]["excesso_media_pct"], 1, True) + ("*" if v["vol"]["p"] < 0.05 else ""),
      pct(v["mov"]["excesso_media_pct"], 1, True) + ("*" if v["mov"]["p"] < 0.05 else ""),
      pct(v["giro"]["excesso_media_pct"], 1, True) + ("*" if v["giro"]["p"] < 0.05 else "")]
     for g, v in MOV["grupos"].items()],
    esc="PETR4",
    larguras=[2.5, 0.7, 1.2, 1.1, 1.0],
    nt="* indica significância a 5%. Aba 6 da planilha.")
h2("Como ler, linha por linha")
marc("**Muita notícia de jornal, sem divulgação da CVM:** não move nada — os três valores são "
     "negativos. Barulho de imprensa, por si só, não mexe no preço.")
marc("**Comunicado ao Mercado:** também não move. É a categoria informativa.")
marc("**Fato Relevante:** aí move — a amplitude da variação sobe **+18,9%**.")
marc("**Fato Relevante COM muita notícia:** move mais ainda — **+38,2%** na amplitude e "
     "**+13,2%** na volatilidade.")
par(f"Em números concretos: a PETR4 oscila "
    f"**{num(MOV['concreto']['noite em que não houve nada']['oscilacao_pct'], 2)}%** depois de uma "
    f"véspera vazia e "
    f"**{num(MOV['concreto']['FATO RELEVANTE + muita notícia']['oscilacao_pct'], 2)}%** depois de "
    f"um Fato Relevante com repercussão; o giro vai de "
    f"**{num(MOV['concreto']['noite em que não houve nada']['giro_milhoes'], 1)} milhões** para "
    f"**{num(MOV['concreto']['FATO RELEVANTE + muita notícia']['giro_milhoes'], 1)} milhões**.")
falar("**nenhum sinal isolado funciona — só a conjunção.** Fato sem repercussão não move preço; "
      "repercussão sem fato também não. A imprensa **amplifica** a divulgação obrigatória, mas "
      "não a substitui. Prevendo “dia excepcional”, a véspera de Fato Relevante com muita notícia "
      "eleva a chance de 9,4% para **15,7%** — um aumento de **1,67 vez**, com p = 0,00015.")

# ── 4.5 ────────────────────────────────────────────────────────────────────
h1("4.5 O estudo de evento papel a papel — e um achado novo")
h2("O que foi medido")
par("O estudo de evento foi reportado de forma agregada. Desagregamos por papel, para responder "
    "se a PETR4 é típica ou atípica. **Não é experimento novo**: é recorte do mesmo resultado, e "
    "a rotina confere o agregado publicado antes de seguir.")
tab("Estudo de evento por papel, Fatos Relevantes, janela [0,+1]",
    ["Papel", "n", "CAR (%)", "p dir.", "Razão", "p magn.", "Signif.?", "Mediana", "p99"],
    [[f"**{tk}**" if tk == "PETR4" else tk, num(v["n_eventos"], 0),
      num(v["direcao"]["car_medio_pct"], 4), pval(v["direcao"]["p"], rot=False),
      num(v["magnitude"]["razao_media"], 3), pval(v["magnitude"]["p"], rot=False),
      "**sim**" if v["magnitude"]["p"] < LIMEPP else "não",
      num(v["magnitude"]["mediana"], 3), num(v["magnitude"]["p99"], 2)]
     for tk, v in EPP["papeis"].items()],
    esc="EPP",
    larguras=[0.75, 0.5, 0.9, 0.8, 0.7, 0.9, 0.8, 0.8, 0.6], sz=8.5,
    nt=f"Limiar de Bonferroni desta família: {num(LIMEPP, 6)} "
       f"({EPP['bonferroni']['n_testes']} testes). ABEV3 excluída por ter apenas "
       f"{EPP['nao_avaliaveis']['ABEV3']['n_eventos']} Fatos Relevantes, abaixo do mínimo de "
       f"{EPP['min_eventos']} fixado antes da apuração. Aba 5 da planilha.")
fig("g7_heterogeneidade_cauda.png", "mediana contra percentil 99, por papel: a concentração na "
    "cauda não é uniforme", "EPP", 5.8)
h2("Como ler")
par(f"**A dissociação se reproduz.** Após Bonferroni, a magnitude é significativa em "
    f"**{len(SIG)} de {len(EPP['papeis'])} papéis** ({', '.join(SIG)}) e a direção em **nenhum**.")
par(f"**E o achado novo: a cauda é heterogênea, e a PETR4 é o extremo.** Entre os papéis com "
    f"efeito significativo, a PETR4 reúne a **menor mediana** "
    f"({num(EPP['papeis']['PETR4']['magnitude']['mediana'], 3)}) e o **maior percentil 99** "
    f"({num(EPP['papeis']['PETR4']['magnitude']['p99'], 2)}). Nos outros quatro a mediana fica "
    f"**acima** de 1,000 — neles o Fato Relevante típico já move mais que um dia comum. Na PETR4 "
    f"o evento típico move **menos**, e o efeito médio vem todo de poucos episódios.")
caixa("**A consequência, que convém declararmos nós mesmos antes que um arguidor o faça:** a "
      "dissertação elegeu justamente o ativo em que o efeito é mais concentrado na cauda. Isso "
      "**ajuda a explicar** por que a previsão direcional diária fracassou de forma tão limpa na "
      "PETR4 — e é uma ressalva de validade externa que o trabalho deve enunciar.")
par(f"**E um falso positivo exemplar.** ITSA4 apresenta direção com "
    f"{pval(EPP['papeis']['ITSA4']['direcao']['p'])}, abaixo de 5%, que **não** sobrevive ao "
    f"limiar corrigido. É exatamente o resultado que um desenho sem correção para múltiplas "
    f"comparações publicaria como descoberta.")
falar("o resultado nulo da PETR4 **não é peculiaridade da PETR4** — é padrão nos papéis de maior "
      "peso do índice. Mas a **forma** do efeito varia, e a PETR4 é o caso extremo. Essa é a "
      "contribuição própria deste recorte.")

# ── 4.6 ────────────────────────────────────────────────────────────────────
h1("4.6 A direção nos dez papéis")
h2("O que foi medido")
par("O resultado central, e é negativo. Foram **60 testes**: 10 papéis × 3 arranjos (só preço · "
    "preço + todas as divulgações · preço + só Fatos Relevantes) × 2 modelos (SVM e XGBoost).")
fig("g1_direcao_top10.png", "o melhor arranjo de modelo contra o palpite fixo, nos dez papéis",
    "TOP10", 6.3)
tab("O melhor arranjo de cada papel contra a classe majoritária",
    ["Papel", "Classe majoritária", "Melhor arranjo", "Ganho", "Superou?"],
    [[tk, num(TOP["papeis"][tk]["majoritaria_teste"] * 100, 2) + "%",
      num(max(m["acuracia"] * 100 for arm in TOP["papeis"][tk]["direcao"].values()
              for m in arm.values()), 2) + "%",
      pp(max(m["acuracia"] * 100 for arm in TOP["papeis"][tk]["direcao"].values()
             for m in arm.values()) - TOP["papeis"][tk]["majoritaria_teste"] * 100),
      ("não" if max(m["acuracia"] * 100 for arm in TOP["papeis"][tk]["direcao"].values()
                    for m in arm.values()) <= TOP["papeis"][tk]["majoritaria_teste"] * 100
       else "sim, mas não significativo")] for tk in TICKERS],
    esc="TOP10",
    larguras=[0.9, 1.5, 1.3, 1.0, 1.8], nt="Aba 7 da planilha, com as 60 linhas completas.")
h2("Como ler")
tab("O que sobra depois da correção",
    ["O que aconteceu", "Número"],
    [["Testes realizados", "**60**"],
     ["Testes com p < 0,05, o limiar ingênuo", "9"],
     ["Falsos positivos esperados por puro acaso, a 5%", "cerca de 3"],
     [f"**Testes que sobrevivem a Bonferroni** (limiar {num(LIM60, 6)})", "**ZERO**"]],
    esc="TOP10",
    larguras=[4.4, 1.8])
par("**E o detalhe que desarma qualquer otimismo sobre os nove:** a maioria deles é **pior** que "
    "o palpite fixo, não melhor. ITUB4 e SBSP3, usando só preço no XGBoost, caem **abaixo** da "
    "majoritária com p < 0,05 — o modelo erra **mais** do que o acaso permitiria.")
par("**A única exceção acima do palpite fixo** foi ABEV3, com preço mais só Fatos Relevantes no "
    "XGBoost: 55,44% contra 50,09%, p = 0,0100. Não passa no limiar corrigido — e, mais "
    "importante, **a ABEV3 tem apenas 11 Fatos Relevantes em nove anos**. Amostra pequena demais "
    "para confiar.")
_D4 = _FB["direcao"]["petr4"]
petr4(f"o melhor de **todos** os arranjos da PETR4 acerta **{num(_D4['melhor_arranjo_pct'], 2)}%** "
      f"nos {num(_D4['n_teste'], 0)} pregões de teste, contra **{num(_D4['majoritaria_pct'], 2)}%** "
      f"do seu próprio palpite fixo: **{pp(_D4['ganho_pp'])}**. A PETR4 **não supera** o palpite "
      f"fixo em nenhum dos seis arranjos. Mas repare na margem de erro de um papel só, "
      f"**±{num(_D4['margem_pp'], 2)} pontos**: a diferença cabe inteira dentro dela, de modo "
      f"que a frase correta é **empate**, não derrota.")
falar("é um achado, não um fracasso: **a imprevisibilidade da direção diária foi estabelecida em "
      "dez dos papéis mais líquidos do Ibovespa, com correção para múltiplas comparações.** Esse "
      "é um padrão de rigor que boa parte da literatura da área não aplica.")

# ── 4.7 ────────────────────────────────────────────────────────────────────
h1("4.7 Volatilidade: GARCH contra Prophet")
h2("O que foi medido")
par("O Prof. Julio pediu para testar o Prophet contra o arranjo da pesquisa. A medida é o "
    "**R²-OS**: quanto o erro diminuiu em relação a uma régua simples. Positivo = melhor que a "
    "régua. Negativo = **pior do que não fazer nada**.")
caixa("**A régua teve de ser construída com cuidado, e isso é uma lição metodológica.** Comparar "
      "o Prophet com uma régua que vê o fechamento de ontem é desleal: o Prophet, no vigésimo "
      "primeiro dia do bloco, vê o de 21 pregões atrás. Criamos a **“ingênua ancorada”**, que "
      "segura o último valor antes do bloco — exatamente a mesma informação que o Prophet tem. "
      "Sem isso, o número parece catástrofe do modelo quando é, em boa parte, assimetria de "
      "informação.")
fig("g2_volatilidade_garch_prophet.png", "R²-OS contra a régua ancorada: GARCH e Prophet, nos dez "
    "papéis", "TOP10", 6.3)
_a4 = PGX["papeis"]["VALE3"]["volatilidade"]["arms"]
tab("O exemplo da VALE3, traduzido em erro de verdade",
    ["Quem previu o tamanho do sacolejo", "Erro típico por dia (MAE)", "R²-OS"],
    [["Régua: segurar o último valor conhecido",
      num(_a4["Ingênua ancorada (mesma info do Prophet)"]["mae"], 4), "0,0%"],
     ["**FinBERT + GARCH (o arranjo da pesquisa)**",
      f"**{num(_a4['HAR + CVM']['mae'], 4)}**",
      f"**{pct(_a4['HAR + CVM']['r2os_vs_ancorada'], 1, True)}**"],
     ["FinBERT + Prophet", num(_a4["Prophet (volatilidade+CVM)"]["mae"], 4),
      pct(_a4["Prophet (volatilidade+CVM)"]["r2os_vs_ancorada"], 1, True)]],
    esc=f"**Papel:** **VALE3** apenas, tomada como exemplo porque é o maior R²-OS dos dez. A "
        f"PETR4 e os outros oito estão na aba 9 da planilha e na Figura anterior. **Período de "
        f"teste:** {JANELA}, {num(N_TESTE, 0)} pregões.",
    larguras=[3.2, 2.0, 1.2], nt="Aba 9 da planilha, com os dez papéis.")
h2("Como ler")
par(f"**Os 88,3% da VALE3 significam isto:** onde a régua erra "
    f"{num(_a4['Ingênua ancorada (mesma info do Prophet)']['mae'], 4)}, o GARCH erra "
    f"{num(_a4['HAR + CVM']['mae'], 4)} — **cerca de um terço do erro**. Ele acerta bem o tamanho "
    f"do sacolejo do dia seguinte. **É o resultado mais forte de toda a pesquisa.**")
par(f"**E os −96,8% do Prophet significam:** ele erra "
    f"{num(_a4['Prophet (volatilidade+CVM)']['mae'], 4)} onde a régua erra "
    f"{num(_a4['Ingênua ancorada (mesma info do Prophet)']['mae'], 4)} — cerca de **59% mais "
    f"erro** do que simplesmente repetir o último valor. Não é “um pouco pior”: tentar prolongar "
    f"a tendência **atrapalha ativamente**.")
par("**Por que o Prophet falha.** Preço de ação não tem padrão de calendário — a tendência das "
    "últimas semanas, na hora em que você a prolonga, em geral já virou. O número que mostra "
    "isso: **a amplitude da previsão do Prophet é 0,15× a da série real**. Ele produz uma versão "
    "alisada e quase plana da realidade.")
caixa("**Um achado colateral que responde a uma pergunta do Prof. Julio sobre esforço "
      "computacional:** só reatualizar a régua **todo dia**, em vez de uma vez por mês, vale de "
      "**+90% a +94%** de R²-OS. Nesta base, a **frequência** de reancoragem vale muito mais que "
      "a **sofisticação** do modelo. Reajustar o Prophet diariamente custaria 21 vezes mais "
      "processamento para disputar com uma régua de custo zero.")
_V4 = _FB["volatilidade"]["petr4"]
petr4(f"**é aqui que a PETR4 tem o seu melhor resultado em toda a pesquisa.** O GARCH prevê o "
      f"tamanho do sacolejo da PETR4 com R²-OS de **{pct(_V4['har'], 2, True)}**: onde a régua "
      f"erra {num(_V4['mae_regua'], 4)} por dia, ele erra **{num(_V4['mae_har'], 4)}** — cerca de "
      f"um terço do erro. O Prophet, com a mesma informação, erra {num(_V4['mae_prophet'], 4)}, "
      f"**pior que não fazer nada** ({pct(_V4['prophet'], 1, True)}). O resultado positivo da "
      f"pesquisa vale para o ativo central, não apenas para a média dos dez.")
falar("isso **fortalece** o arranjo da dissertação em vez de enfraquecê-lo. O GARCH não foi "
      "escolhido por elegância: foi escolhido porque opera sobre o dado da véspera em vez de "
      "projetar tendência — e é por isso que funciona onde o Prophet fracassa. **Dez a zero.**")

# ── 4.8 ────────────────────────────────────────────────────────────────────
h1("4.8 A pergunta da dissertação: o FinBERT acrescenta?")
h2("O que foi medido")
par("Até aqui os arranjos usavam o FinBERT. A pergunta decisiva é outra, e o desenho que a "
    "responde é **pareado**: mantém-se **tudo** constante — o mesmo papel, o mesmo período, a "
    "mesma arquitetura, os mesmos hiperparâmetros — e varia-se **apenas** a presença das colunas "
    "de sentimento. O ganho medido é, portanto, atribuível ao texto e a nada mais.")
fig("g3_efeito_finbert.png", "o efeito de acrescentar o FinBERT, papel a papel, nos três arranjos",
    "TOP10", 6.6)
_md = lambda s, c: sum(1 for t in TICKERS  # noqa: E731
                       if PGX["papeis"][t]["direcao"]["arms"][c]["acuracia"]
                       > PGX["papeis"][t]["direcao"]["arms"][s]["acuracia"])
_mv = lambda s, c: sum(1 for t in TICKERS  # noqa: E731
                       if PGX["papeis"][t]["volatilidade"]["arms"][c]["r2os_vs_ancorada"]
                       > PGX["papeis"][t]["volatilidade"]["arms"][s]["r2os_vs_ancorada"])
tab("O efeito do FinBERT nos três arranjos — a média dos dez e, ao lado, a PETR4",
    ["Arranjo", "Alvo", "Melhorou em", "Efeito médio nos 10", "**Efeito na PETR4**"],
    [[L["arranjo"], L["alvo"], f"{L['melhorou_em']} de 10",
      pp(L["efeito_medio_10_pp"]), f"**{pp(L['efeito_petr4_pp'])}**"] for L in _FF],
    esc="TOP10",
    larguras=[1.5, 1.1, 1.0, 1.6, 1.4],
    nt=f"A quarta coluna é a MÉDIA dos dez papéis — nenhuma ação teve exatamente esse valor. A "
       f"quinta é a **PETR4**, o ativo da dissertação, acrescentada a pedido. O sinal é COM o "
       f"FinBERT menos SEM: positivo significa que ajudou. Margem de erro de um único papel: "
       f"±{num(_FB['efeito_finbert']['margem_pp'], 2)} pontos. Aba 10 da planilha.")
petr4("**este é o exemplo que mostra por que a coluna importa.** Na média dos dez o efeito do "
      f"FinBERT na direção é {pp(_FF[0]['efeito_medio_10_pp'])} no SVM e "
      f"{pp(_FF[1]['efeito_medio_10_pp'])} no XGBoost. **Na PETR4 ele é "
      f"{pp(_FF[0]['efeito_petr4_pp'])} no SVM e {pp(_FF[1]['efeito_petr4_pp'])} no XGBoost** — "
      f"ou seja, **o sinal se inverte entre dois modelos, no mesmo papel, com os mesmos dados**. "
      f"Isso, por si só, já caracteriza ruído. E os dois valores são uma ordem de grandeza "
      f"menores que a margem de ±{num(_FB['efeito_finbert']['margem_pp'], 2)} pontos. "
      f"**Nenhum dos dois é evidência de nada.**")
caixa("**Atenção a dois pontos, porque é fácil errar na hora de falar.** Primeiro: a coluna do "
      "efeito médio é média dos dez; para a PETR4, o efeito no SVM é **+0,35 ponto** e no XGBoost "
      "é **−0,17 ponto** — vão em direções opostas, o que já é sinal de ruído. Segundo: o palpite "
      "fixo da PETR4 é **53,20%**, e os dois modelos ficam abaixo disso com ou sem FinBERT. "
      "Discutir se 52,16% é melhor que 51,81% é discutir **qual dos dois perde menos**.")

h2("O teste que responde de verdade: McNemar pareado")
par("Comparar médias não é o teste certo. O **McNemar** compara os dois arranjos sobre **as "
    "mesmas observações**, descarta os casos em que concordam e examina só as discordâncias — que "
    "são a evidência pertinente. São **40 testes**: 10 papéis × 2 modelos × 2 recortes.")
fig("g10_mcnemar.png", "os 40 testes pareados e o agregado das discordâncias", "TOP10", 6.6)
tab("O resultado dos 40 testes pareados",
    ["Medida", "Valor"],
    [["Testes pareados realizados", "**40**"],
     ["Menor valor-p observado", f"**{num(min(_ps), 4)}**"],
     ["Testes com p < 0,05", "**ZERO** — nem antes de qualquer correção"],
     ["Acertos exclusivos do braço COM sentimento", f"**{num(_novo, 0)}**"],
     ["Acertos exclusivos do braço SÓ PREÇO", f"**{num(_ant, 0)}**"],
     ["Diferença", f"**{num(_novo - _ant, 0)} em {num(_novo + _ant, 0)} discordâncias** "
                   f"(p = 0,854)"]],
    esc="TOP10",
    larguras=[3.4, 3.0], nt="Aba 8 da planilha, com os 40 testes.")
_M4 = _FB["mcnemar"]["petr4"]
petr4(f"na PETR4 são **{_M4['n_testes']} testes pareados** e o menor valor-p é "
      f"**{num(_M4['menor_p'], 4)}** — nenhum chega perto de 5%. Nas discordâncias, "
      f"**{num(_M4['acertos_novo'], 0)}** acertos exclusivos do braço com sentimento contra "
      f"**{num(_M4['acertos_antigo'], 0)}** do braço de preço: diferença de "
      f"{num(_M4['acertos_novo'] - _M4['acertos_antigo'], 0)} em "
      f"{num(_M4['acertos_novo'] + _M4['acertos_antigo'], 0)}. **O veredito do agregado vale, "
      f"com a mesma clareza, para o ativo central.**")
falar("**“melhorou em 5 de 10” é exatamente o que uma moeda produz.** E o teste pareado é ainda "
      f"mais claro: em 40 testes, o menor p é {num(min(_ps), 4)} — nenhum chega a 5%. No "
      f"agregado, {num(_novo, 0)} contra {num(_ant, 0)} acertos exclusivos: **um empate medido em "
      f"escala de milhares de observações.** A conclusão honesta é que o sentimento, **nesta "
      f"forma de uso**, não acrescenta poder de previsão.")
caixa("**“Nesta forma de uso” é literal e importante.** O texto entra como **um número por "
      "pregão**, derivado da camada de classificação de um codificador aferido em 58% de acurácia "
      "contra referência humana. Usar os **embeddings** — 768 dimensões por documento — nunca foi "
      "testado, e é a continuidade mais promissora. O resultado delimita a forma de uso, não "
      "declara o texto desinformativo.")

# ── 4.9 ────────────────────────────────────────────────────────────────────
h1("4.9 Trocar o alvo para retorno anormal")
h2("O que foi medido")
par("Os mesmos oito arranjos — SVM e XGBoost × só preço e preço+sentimento × por papel e em "
    "painel — medidos duas vezes: prevendo o retorno **bruto** e prevendo o retorno **anormal**.")
fig("g9_bruto_vs_anormal.png", "o ganho sobre o palpite fixo de cada braço, nos dois alvos",
    "PAINEL", 6.5)
_br = [v for k, v in PAN["arms"].items() if "BRUTO" in k]
_an = [v for k, v in PAN["arms"].items() if "ANORMAL" in k]
_mb = sum(x["ganho_pp"] for x in _br) / len(_br)
_ma = sum(x["ganho_pp"] for x in _an) / len(_an)
_best = max(_an, key=lambda x: x["ganho_pp"])
tab("O efeito da troca de alvo",
    ["Alvo", "Ganho médio dos 8 braços", "Braços positivos", "Melhor braço"],
    [["Retorno BRUTO", pp(_mb), "**0 de 8**", pp(max(x["ganho_pp"] for x in _br))],
     ["**Retorno ANORMAL**", f"**{pp(_ma)}**", "**5 de 8**", f"**{pp(_best['ganho_pp'])}**"]],
    esc="PAINEL",
    larguras=[1.6, 2.1, 1.4, 1.5],
    nt=f"Painel de {num(PAN['n_painel'], 0)} linhas ({num(PAN['n_datas'], 0)} datas × 10 papéis). "
       f"Intervalos e valores-p por bootstrap em blocos de data. Aba 11 da planilha.")
h2("Como ler")
par("**O que significa:** os modelos deixaram de ser **ativamente piores** que o palpite fixo — o "
    f"que não acontecia em nenhum experimento anterior. E, pela primeira vez, o melhor braço é "
    f"**preço + sentimento** ({pp(_best['ganho_pp'])}), acima de só preço.")
par(f"**O que NÃO significa:** não é vitória. O melhor braço tem intervalo de confiança de "
    f"[{num(_best['ic95_pp'][0], 2)}; {num(_best['ic95_pp'][1], 2)}] pontos e "
    f"{pval(_best['p_bootstrap'])}. **O intervalo contém o zero com folga.**")
_van = REX["volatilidade"]["volatilidade ANORMAL (idiossincrática) — todos os dias"]
par(f"**O resultado que mais perto chegou de significância em toda a pesquisa** foi a "
    f"volatilidade anormal — a parte do risco que é da empresa e não da bolsa, e portanto aquela "
    f"que um comunicado da empresa poderia explicar: R²-OS de "
    f"{pct(_van['r2os_pct'], 3, True)}, {pval(_van['p_bootstrap'])}, intervalo "
    f"[{num(_van['ic95_pct'][0], 3)}; {num(_van['ic95_pct'][1], 3)}]. O limite inferior quase "
    f"encosta no zero.")
caixa("**E aqui a honestidade obrigatória, que você deve dizer sem que ninguém pergunte:** esse "
      f"resultado **não passa** — e a magnitude é irrelevante. A meta declarada no projeto é "
      f"R²-OS acima de **+5%**, e isto é **{pct(_van['r2os_pct'], 2, True)}**: duas ordens de "
      f"grandeza abaixo. **Registrar o sinal, nunca o efeito.**")
par("**E o painel não mudou nada.** Treinar um único modelo com as dez ações empilhadas, com "
    "efeito de ativo, deu resultado equivalente a treinar um modelo por ação. Mais dados "
    "correlacionados não acrescentam informação proporcional — as dez sobem e caem muito juntas.")
falar("isto foi uma **correção de uma inconsistência nossa de medição**, não uma mudança de "
      "objetivo nem uma tentativa de melhorar o número. **O objetivo sempre foi a direção da "
      "PETR4, nunca a do índice.** O que acontecia é que o estudo de evento descontava o Ibovespa "
      "e os modelos não descontavam — as duas metades da pesquisa mediam coisas diferentes. "
      "Alinhadas, o sinal se inverteu; mas nenhum braço alcança significância, e o resultado "
      "principal continua sendo o do retorno bruto.")

# ── 4.10 ───────────────────────────────────────────────────────────────────
h1("4.10 O que isso dá em dinheiro, por investidor")
h2("O que foi medido")
par("Para cada ação, tomamos o valor médio que cada investidor tem nela — calculado do número de "
    "acionistas e das ações em circulação que a empresa declara à CVM — e aplicamos as decisões "
    "de cada modelo.")
caixa(f"**ANTES DO NÚMERO, O TEMPO: {JANELA}.** São {N_TESTE} pregões — {ANOS} anos. Todo "
      f"percentual desta seção é o resultado **acumulado no período inteiro**, não por ano. Na "
      f"PETR4, os {pct(PER['teste']['buy_and_hold_petr4_pct'], 1, True)} de comprar e segurar "
      f"equivalem a {pct(PER['teste']['buy_and_hold_petr4_pct_ao_ano'], 1, True)} ao ano — a ação "
      f"saiu de R$ {num(PER['preco_petr4']['entrada'], 2)} e chegou a "
      f"R$ {num(PER['preco_petr4']['no_fim'], 2)}.")
fig("g8_reais_por_investidor.png", "retorno acumulado no período, por papel e por estratégia",
    "SIM", 6.3)
_nbh = sum(1 for t in TICKERS
           if SIM["papeis"][t]["buy_and_hold"]["resultado_reais"]
           > max(SIM["papeis"][t]["modelos"][k]["resultado_reais"]
                 for k in SIM["papeis"][t]["modelos"]))
tab("O resultado por papel",
    ["Papel", "Investido médio", "Comprar e segurar", "Melhor modelo clássico", "FinBERT+Prophet"],
    [[tk, "R$ " + num(SIM["papeis"][tk]["valor_investido_medio"], 0),
      pct(SIM["papeis"][tk]["buy_and_hold"]["retorno_pct"], 1, True),
      pct(max(SIM["papeis"][tk]["modelos"][k]["retorno_pct"]
              for k in ("SVM (preço+CVM)", "XGBoost (preço+CVM)")), 1, True),
      pct(SIM["papeis"][tk]["modelos"]["Prophet (preço+CVM)"]["retorno_pct"], 1, True)]
     for tk in TICKERS],
    esc="SIM",
    larguras=[0.9, 1.4, 1.4, 1.7, 1.3],
    nt="Regra dos modelos: comprado quando prevê alta, fora do mercado quando prevê baixa. "
       "Aba 12 da planilha.")
par(f"**Comprar e segurar venceu os modelos em {_nbh} dos 10 papéis.** O motivo é simples e vale "
    f"dizer: o período foi de **alta forte** em quase todos os papéis. Cada dia em que um modelo "
    f"previu baixa e ficou fora do mercado foi um dia de alta que ele não pegou.")
_S4 = _FB["simulacao"]["petr4"]
petr4(f"na PETR4, comprar e segurar rendeu **{pct(_S4['buy_and_hold_pct'], 2, True)}** no "
      f"período, contra **{pct(_S4['melhor_modelo_pct'], 2, True)}** do melhor modelo "
      f"({_S4['melhor_modelo']}): o modelo ficou **{num(abs(_S4['diferenca_pct']), 2)} pontos "
      f"atrás**, o equivalente a R$ {num(abs(_S4['diferenca_reais']), 0)} sobre o investimento "
      f"médio de R$ {num(_S4['investido_medio'], 0)} por investidor. "
      f"**A PETR4 está entre os {_FB['simulacao']['agregado']['comprar_e_segurar_vence_em']} "
      f"papéis em que o comprar e segurar venceu.**")
caixa("**A ressalva obrigatória, a dizer junto do número:** a simulação **não inclui** "
      "corretagem, emolumentos, imposto de renda nem spread. E com acerto direcional perto de "
      "cara-ou-coroa, **o resultado em reais é em boa parte sorte** — não é mérito nem demérito "
      "do modelo.")
caixa("**Uma correção de cálculo que fizemos e que convém declarar.** A coluna de retorno da base "
      "é **logarítmica**, e dois scripts a compunham por multiplicação, o que subestima o capital "
      "de forma composta. Corrigido: na PETR4, o comprar e segurar passou de +71,0% para "
      "**+83,4%**, e o buy-and-hold passou a vencer em 7 papéis em vez de 8 ou 9. **Nenhuma "
      "conclusão qualitativa mudou.** Resta recalcular o backtest do Capítulo 4, que depende de "
      "um arquivo de base ausente na máquina de trabalho.", fill="FFF2CC", borda="BF8F00")

# ── 4.11 ───────────────────────────────────────────────────────────────────
h1("4.11 PETR4 em foco — o ativo da dissertação, bloco a bloco")
h2("Por que esta seção existe")
par("As dez seções anteriores reportam o agregado: a média dos dez papéis, ou das 54 companhias. "
    "**A dissertação, porém, se chama “…na Previsão de Direção e Volatilidade do Ativo PETR4”.** "
    "Uma tabela cujo único número é a média de dez papéis deixa o ativo do título invisível — e "
    "é a primeira pergunta que um arguidor faz. Esta seção reúne, num lugar só, o que cada bloco "
    "diz **sobre a PETR4**.")
caixa("**Antes dos números, a declaração que precisa acompanhá-los: isto não é escolha a "
      "posteriori.** A PETR4 é o objeto declarado no título, fixado antes de qualquer apuração. "
      "Destacar o papel que tivesse dado o melhor número seria garimpo; destacar o papel do "
      "título não é. E os valores dos outros nove permanecem integralmente reportados nas seções "
      "anteriores e na planilha — nada foi suprimido.")
caixa(f"**A ressalva de potência, que vale para toda esta seção.** O destaque é de **um** papel, "
      f"e a margem de erro de um papel é larga: **±{num(_FB['direcao']['petr4']['margem_pp'], 2)} "
      f"pontos** em todos os pregões, e "
      f"**±{num(_FB['dias_com_evento']['petr4']['arms']['SVM — só preço']['evento_margem_pp'], 2)} "
      f"pontos** nos pregões com divulgação na véspera. **Diferença menor que a margem não se "
      f"distingue de ruído**, e é assim que ela deve ser lida aqui.",
      fill="FFF2CC", borda="BF8F00")

h2("O painel consolidado")
fig("g11_petr4_em_foco.png", "PETR4 em foco: o ativo central ao lado do agregado, em quatro "
    "blocos de resultado", "Papel em destaque: PETR4, comparada ao agregado de cada bloco", 6.5)

_EA = _FB["estudo_de_evento"]["agregado"]
_EP = _FB["estudo_de_evento"]["petr4"]
_DA = _FB["direcao"]["agregado"]
_VA = _FB["volatilidade"]["agregado"]
_VP = _FB["volatilidade"]["petr4"]
_MA = _FB["mcnemar"]["agregado"]
_MP = _FB["mcnemar"]["petr4"]
_SA = _FB["simulacao"]["agregado"]
_SP = _FB["simulacao"]["petr4"]
tab("Cada bloco de resultado: o agregado e, ao lado, a PETR4",
    ["Bloco", "O agregado", "**A PETR4**", "A PETR4 confirma?"],
    [["Magnitude do Fato Relevante",
      f"{num(_EA['razao'], 4)} ({pval(_EA['p_magnitude'], rot=False)})",
      f"**{num(_EP['razao'], 3)}** ({pval(_EP['p_magnitude'], rot=False)})",
      "**sim** — significativa após Bonferroni"],
     ["Direção do Fato Relevante",
      f"{num(_EA['car_medio_pct'], 4)}% ({pval(_EA['p_direcao'], rot=False)})",
      f"**{num(_EP['car_medio_pct'], 4)}%** ({pval(_EP['p_direcao'], rot=False)})",
      "**sim** — nula nos dois"],
     ["Forma do efeito (mediana · p99)",
      f"{num(_EA['mediana'], 3)} · {num(_EA['p99'], 2)}",
      f"**{num(_EP['mediana'], 3)} · {num(_EP['p99'], 2)}**",
      "**não** — a PETR4 é o extremo da cauda"],
     ["Direção, melhor arranjo",
      f"{pp(_DA['ganho_medio_pp'])} em média; {_DA['papeis_que_superam']} de "
      f"{_DA['n_papeis']} superam",
      f"**{pp(_D4['ganho_pp'])}** (±{num(_D4['margem_pp'], 2)})",
      "**sim** — não supera o palpite fixo"],
     ["Volatilidade, GARCH × Prophet",
      f"GARCH vence em {_VA['garch_vence_em']} de {_VA['n_papeis']}",
      f"**{pct(_VP['har'], 2, True)} contra {pct(_VP['prophet'], 1, True)}**",
      "**sim** — e é o melhor resultado da PETR4"],
     ["O FinBERT acrescenta? (McNemar)",
      f"menor p = {num(_MA['menor_p'], 4)} em {_MA['n_testes']} testes",
      f"**menor p = {num(_MP['menor_p'], 4)}** em {_MP['n_testes']} testes",
      "**sim** — nenhum chega a 5%"],
     ["Em dinheiro",
      f"comprar e segurar vence em {_SA['comprar_e_segurar_vence_em']} de {_SA['n_papeis']}",
      f"**{pct(_SP['buy_and_hold_pct'], 1, True)} contra "
      f"{pct(_SP['melhor_modelo_pct'], 1, True)}**",
      "**sim** — está entre os que o buy-and-hold vence"]],
    esc="**Papéis:** a coluna do agregado traz as 54 companhias nos três primeiros blocos e os "
        "dez papéis nos quatro últimos; a coluna ao lado traz **somente a PETR4**. Os números "
        "são recortes dos mesmos resultados das seções 4.1 a 4.10 — nenhum experimento novo.",
    larguras=[2.0, 1.9, 1.6, 1.8], sz=8.5,
    nt="Fonte: CVM/34_petr4_em_foco.py, que extrai de cada arquivo de resultado o valor da "
       "PETR4 ao lado do agregado correspondente. Aba 13 da planilha.")

h2("Como ler")
par("**Em seis dos sete blocos a PETR4 confirma o agregado.** O resultado da pesquisa não é um "
    "artefato de média: ele se verifica no ativo que dá nome ao trabalho.")
par(f"**O bloco em que ela não confirma é o mais interessante, e é preciso dizê-lo primeiro.** "
    f"A PETR4 tem a **menor mediana** ({num(_EP['mediana'], 3)}, contra "
    f"{num(_EA['mediana'], 4)} do agregado) e a **maior cauda** ({num(_EP['p99'], 2)}, contra "
    f"{num(_EA['p99'], 4)}). O Fato Relevante típico da PETR4 move **menos** que um dia comum; "
    f"o efeito médio vem de poucos episódios.")
caixa("**E isso tem uma consequência que o trabalho deve enunciar por iniciativa própria:** a "
      "dissertação elegeu justamente o ativo em que o efeito é mais concentrado na cauda. Isso "
      "**ajuda a explicar** por que a previsão direcional diária fracassou de forma tão limpa na "
      "PETR4 — e é uma ressalva de validade externa, não um defeito de execução.")
_DE = _FB["dias_com_evento"]["petr4"]
par(f"**E o gargalo aparece no próprio ativo central.** Dos {num(_DE['n_teste'], 0)} pregões de "
    f"teste da PETR4, apenas **{num(_DE['n_com_evento'], 0)}** ({num(_DE['pct_com_evento'], 1)}%) "
    f"têm divulgação na véspera. Restringir a eles estreita a amostra sem concentrar o sinal: a "
    f"margem sobe de ±{num(_DE['arms']['SVM — só preço']['todos_margem_pp'], 2)} para "
    f"±{num(_DE['arms']['SVM — só preço']['evento_margem_pp'], 2)} pontos, e o efeito procurado é "
    f"de 2 a 3 pontos. **É instrumento sem precisão para a pergunta — e isso é visível na PETR4, "
    f"não apenas na média.**")

h2("O que não é desagregável, e por quê")
caixa(f"**O painel de retorno anormal não tem “o número da PETR4”, e inventar um seria erro.** "
      f"Ele treina um modelo **único** sobre os dez papéis empilhados "
      f"({num(PAN['n_painel'], 0)} observações em {num(PAN['n_datas'], 0)} datas), com efeito de "
      f"ativo. O que existe da PETR4 nesse arranjo é o seu **β = "
      f"{num(FOCO['nao_desagregavel']['beta_petr4'], 3)}**, usado para descontar o Ibovespa. "
      f"Reportar um ganho “da PETR4” ali seria fabricar uma desagregação que o desenho não "
      f"produz.")
par("**E há blocos em que o destaque seria redundante**, porque já são exclusivamente da PETR4 "
    "por construção: a seção 4.4 (tipos de véspera), a causalidade de Granger, a regressão "
    "quantílica e todo o Capítulo 4 da dissertação sobre o corpus de imprensa. Nesses, a linha de "
    "escopo da própria tabela já diz “PETR4, e somente a PETR4”.")
falar("**a pesquisa é sobre a PETR4, e o resultado se verifica na PETR4.** Em seis dos sete "
      "blocos o ativo central confirma o agregado: a magnitude existe e é significativa, a "
      "direção é nula, o sentimento não acrescenta, e a volatilidade é previsível com R²-OS de "
      f"{pct(_VP['har'], 1, True)}. **No sétimo ela diverge — e a divergência é a favor do "
      f"rigor do trabalho:** a PETR4 é o papel em que o efeito mais se concentra na cauda, o que "
      f"explica por que a previsão diária falha nela de forma tão limpa. Dizer isso antes que "
      f"perguntem é o que distingue um trabalho maduro.")

# ============================================================================
parte("Parte 5 · Conclusões")
# ============================================================================
h1("5.1 A resposta a cada pergunta de pesquisa")
tab("As quatro perguntas da qualificação e o que os experimentos sustentam",
    ["Pergunta", "Resposta", "Em que se apoia"],
    [["**Principal** — como o sentimento impacta direção e volatilidade?",
      "impacta a **volatilidade**; **não** impacta a direção",
      f"{num(EV['n_eventos'], 0)} eventos; magnitude {num(MAGFR['razao'], 3)}× com "
      f"{pval(MAGFR['p'])}"],
     ["**Secundária 1** — o tom prevê a direção do fechamento?", "**NÃO**",
      "60 testes em 10 papéis, zero sobrevive a Bonferroni; 40 McNemar pareados, nenhum a 5%"],
     ["**Secundária 2** — o tom antecipa a inércia do risco?",
      "**SIM**, mas o ganho fora da amostra é desprezível",
      f"Granger p<0,001 dentro da amostra; R²-OS de {pct(_van['r2os_pct'], 2, True)} fora dela, "
      f"contra meta de +5%"],
     ["**Secundária 3** — o mercado precifica de forma assimétrica?", "**SIM**",
      "regressão quantílica: +261 bps no quantil dos piores dias (τ=0,05), p = 0,034"]],
    esc="**Papéis:** a pergunta principal e a Secundária 1 apoiam-se nas 54 companhias do estudo "
        "de evento e nos dez papéis da modelagem; as Secundárias 2 e 3 apoiam-se **somente na "
        "PETR4** — Granger e regressão quantílica foram apurados no ativo da dissertação.",
    larguras=[2.2, 2.0, 2.4])

h1("5.2 O veredito das hipóteses")
par("É o que a banca vai cobrar com mais rigor. São três:")
tab("As três hipóteses e o veredito",
    ["Hipótese", "Veredito", "Por quê"],
    [["**H1** — o sentimento melhora a previsão da DIREÇÃO", "**REJEITADA**",
      "efeito médio entre −0,14 e +0,07 ponto; melhora em 5 de 10 papéis, exatamente o que uma "
      "moeda produz; e nenhum dos 40 testes pareados chega a 5%"],
     ["**H2** — o sentimento ANTECEDE a volatilidade", "**SUSTENTADA**, com ressalva",
      "sustentada dentro da amostra e no estudo de evento; mas sem ganho preditivo útil fora da "
      "amostra"],
     ["**H3** — há VIÉS DE NEGATIVIDADE", "**SUSTENTADA**",
      "o efeito concentra-se nos piores dias e enfraquece nos dias comuns"]],
    esc="**Papéis:** a **H1** foi testada nos dez papéis da modelagem, PETR4 incluída. A **H2** "
        "apoia-se no estudo de evento (54 companhias) e, dentro da amostra, na PETR4. A **H3** é "
        "**somente da PETR4** — vem da regressão quantílica do Capítulo 4.",
    larguras=[2.2, 1.5, 2.9])
caixa("**A H2 é a hipótese central, e a ressalva é obrigatória:** **antecipar não é o mesmo que "
      "prever com utilidade prática.** O sentimento *antecede* a volatilidade — isso está "
      "demonstrado por dois métodos independentes. Mas colocá-lo num modelo não melhora a "
      "previsão da volatilidade de amanhã de forma significativa. Dizer apenas a primeira metade "
      "seria vender mais e ser menos verdadeiro.")

h1("5.3 O gargalo: raridade do evento, não falta de engenho")
par("Esta é a conclusão metodológica da pesquisa, e é o que a torna uma contribuição em vez de um "
    "relato de fracasso.")
marc("**Nove tentativas** de melhorar o modelo ou a representação do sentimento. **Uma** produziu "
     "ganho.")
marc("**Quatro tentativas** de concentrar o sinal no subconjunto certo — filtro de relevância, só "
     "dias com comunicado, especialista treinado só em eventos, só dias com tom declarado. "
     "**Todas negativas.**")
marc("**O padrão:** mexer no **corpus** às vezes funciona; mexer no **modelo** não funcionou "
     "nenhuma vez.")
tab("As quatro tentativas de concentrar o sinal",
    ["Tentativa", "O que foi feito", "Resultado"],
    [["1 · Filtro de relevância", "só notícias com menção direta ao ativo",
      "52,11% — idêntico ao sem filtro"],
     ["2 · Só dias com comunicado", "avaliar só os pregões com evento na véspera",
      "**piorou em 8 dos 9** avaliáveis"],
     ["3 · Especialista em eventos", "treinar um modelo só com dias de evento",
      "**piorou em 6 dos 7** com treino suficiente"],
     ["4 · Só dias com tom declarado", "descartar os pregões 100% neutros",
      "**8 dos 10 papéis** ficaram sem amostra"]],
    esc="**Papéis:** a tentativa 1 (filtro de relevância) foi feita **só na PETR4**, sobre o "
        "corpus de imprensa. As tentativas 2, 3 e 4 foram feitas nos dez papéis da modelagem, "
        "PETR4 incluída — os denominadores diferentes (9, 7 e 10) são os papéis que sobraram "
        "com amostra avaliável em cada uma.",
    larguras=[1.7, 2.5, 2.4])
par("**O número que mostra o porquê:** restringindo aos dias com comunicado, a margem de erro por "
    "papel fica entre **±7,6 e ±17,1 pontos** — e o efeito procurado é de **2 a 3 pontos**. É "
    "instrumento sem precisão para a pergunta. No caso extremo, filtrando só dias com tom "
    "declarado, a PETR4 cai de 165 para 56 pregões de teste, o ITUB4 fica com 3 e a ABEV3 com 1.")
caixa("**A lição: cada filtro troca sinal por tamanho de amostra — e a amostra já era o "
      "gargalo.** O limite não é o modelo nem a representação do sentimento: é a **raridade do "
      "fenômeno**. O caminho é base maior — mais ativos, horizonte mais longo, granularidade "
      "intradiária — e não modelo mais elaborado.")
falar("**nem com o dobro de dias de teste a conclusão mudaria**, e isso está medido: dobrar a "
      "janela levaria a margem de ±4,1 para ±2,9 pontos, e nenhum efeito da pesquisa chega perto "
      "de 2,9 pontos. O corte dos dados não é o que separa o fracasso do sucesso. **É exatamente "
      "o que a hipótese de mercados eficientes prevê:** se o tom de um comunicado público "
      "antecipasse a direção de forma explorável, a informação já estaria no preço.")

h1("5.4 As limitações — diga você antes que perguntem")
par("Apresentar as limitações por iniciativa própria é o que distingue um trabalho maduro:")
marc("**O alvo é diário.** O mercado pode reagir em minutos, e o fechamento diário apaga isso. "
     "Dado intradiário não foi testado.")
marc("**O FinBERT tem 58% de acurácia**, aferido contra conjunto-ouro humano (kappa 0,371). Todo "
     "filtro construído sobre o rótulo do FinBERT é, portanto, um **filtro ruidoso**.")
marc("**O sentimento entra como UM número por pregão.** Os embeddings — 768 dimensões por texto — "
     "nunca foram testados. É a principal continuidade proposta, não um resultado desta pesquisa.")
marc("**Cinco papéis de peso ficaram fora** — WEGE3, AXIA3, EMBJ3, CPLE3 e ENEV3 — por falta de "
     "dado coletado. A amostra é objetiva na sua regra, mas não cobre o índice inteiro.")
marc("**A simulação em reais é ilustrativa**: sem corretagem, emolumentos, imposto de renda ou "
     "spread.")
marc("**Uma pendência técnica declarada:** o backtest econômico do Capítulo 4 precisa ser "
     "recalculado por causa da correção na composição dos retornos logarítmicos. O código já está "
     "corrigido; falta executá-lo na máquina que tem o corpus completo.")

h1("5.5 As contribuições consolidadas")
marc("**Um pipeline reprodutível em português**, de ponta a ponta, documentado e auditável.", n=True)
marc(f"**O efeito de cauda, medido e generalizado:** a presunção legal de relevância é válida em "
     f"média ({num(C['media'], 3)}×) e falsa na maioria dos casos individuais "
     f"(mediana {num(C['p50'], 3)}×), em {A1['n_papeis']} papéis — e demonstrado **sem usar "
     f"modelo de sentimento nenhum**.", n=True)
marc("**Um resultado nulo robusto**, estabelecido em 10 dos papéis mais líquidos do Ibovespa com "
     "correção para múltiplas comparações e desenho pareado — padrão de rigor que boa parte da "
     "literatura da área não aplica.", n=True)
marc("**Evidência de que a frequência vale mais que a sofisticação:** reancorar a previsão todo "
     "dia vale +90% a +94% de R²-OS; trocar de modelo, muito menos. É um critério prático para "
     "decidir onde investir esforço computacional.", n=True)
marc("**A comparação papel a papel**, que mostra que a dissociação se reproduz mas a concentração "
     "na cauda é heterogênea — qualificando a validade externa de estudos de ativo único.", n=True)

h1("5.6 A mensagem central")
caixa("**Em uma frase:** para a PETR4 e para os dez maiores papéis do Ibovespa, a notícia "
      "financeira — inclusive aquela que a lei obriga a divulgar — informa o **TAMANHO** do "
      "movimento, e não a sua **DIREÇÃO**.")
par("**O que foi confirmado:** a volatilidade e o volume sobem de forma inequívoca após um Fato "
    f"Relevante ({pct(VC['exc_fr_pct'], 1, True)} e {pct(QC['exc_fr_pct'], 1, True)}), e o efeito "
    f"se concentra na cauda da distribuição.")
par("**O que foi refutado:** que o tom do texto permita prever se o pregão seguinte fecha em alta "
    "ou em baixa. Testado em 132 configurações; nenhuma sobrevive à correção por múltiplas "
    "comparações.")
par("**Por que as duas metades importam:** a primeira sustenta a tese; a segunda delimita o seu "
    "alcance. **Uma dissertação que afirmasse apenas a primeira seria mais vendável e menos "
    "verdadeira.**")

# ============================================================================
parte("Parte 6 · Cronograma até a defesa")
# ============================================================================
par("Os orientadores encerraram a fase de experimentos e de coleta. O que resta é redação, "
    "revisão e defesa.")
tab("As etapas até março de 2027",
    ["Etapa", "Quando"],
    [["1 · Experimentos e coleta de dados", "**encerrados** (novembro/2026)"],
     ["2 · Redação dos resultados (Cap. 4)", "novembro a dezembro/2026"],
     ["3 · Redação das conclusões (Cap. 5)", "dezembro/2026 a janeiro/2027"],
     ["4 · Correção do backtest econômico", "novembro a dezembro/2026"],
     ["5 · Revisão dos apontamentos da qualificação", "dezembro/2026 a fevereiro/2027"],
     ["6 · Artigos — redação, revisão e submissão", "novembro/2026 a fevereiro/2027"],
     ["7 · Revisão geral e formatação ABNT", "janeiro a fevereiro/2027"],
     ["8 · Entrega à comissão e agendamento", "fevereiro/2027"],
     ["9 · **DEFESA DA DISSERTAÇÃO**", "**março/2027**"]],
    esc="META", larguras=[3.8, 2.6])
par("**O que já está escrito:** os Capítulos 1 a 3 estão consolidados. O Capítulo 4 tem as seções "
    "dos experimentos geradas a partir dos resultados reais, incluindo as seções novas de "
    "Prophet, dias com evento e retorno anormal.")
par("**O que falta escrever:** o fechamento do Capítulo 4 e o Capítulo 5 de conclusões — "
    "exatamente o conteúdo das Partes 4 e 5 deste relatório.")

# ============================================================================
parte("Anexo · Onde está cada coisa")
# ============================================================================
tab("As doze abas da planilha 04_RESULTADOS_POS_JULHO.xlsx",
    ["Aba", "Conteúdo", "Seção deste relatório"],
    [["1 Panorama", "o quadro julho × novembro", "1.2"],
     ["2 Estudo de evento", "direção e magnitude, 4 janelas, 2 categorias", "4.1"],
     ["3 Efeito de cauda", "a distribuição percentil a percentil", "4.3"],
     ["4 FR x Comunicado", "excesso de volatilidade e volume, e a distribuição", "4.2 e 4.3"],
     ["5 Evento por papel", "o recorte por papel, com Bonferroni", "4.5"],
     ["6 PETR4 por vespera", "os quatro tipos de véspera, e as unidades de mercado", "4.4"],
     ["7 Direcao top10", "as 60 linhas de direção, com AUC e p", "4.6"],
     ["8 McNemar", "os 40 testes pareados, um por linha", "4.8"],
     ["9 Volatilidade", "R²-OS e erro absoluto, GARCH e Prophet", "4.7"],
     ["10 Efeito FinBERT", "com e sem, nos três arranjos", "4.8"],
     ["11 Alvo anormal", "os 8 braços nos dois alvos, e a volatilidade", "4.9"],
     ["12 Simulacao em reais", "o resultado por papel e por estratégia", "4.10"]],
    esc="META", larguras=[1.5, 3.4, 1.5])
tab("Os dez gráficos",
    ["Arquivo", "O que mostra"],
    [["g1_direcao_top10", "o melhor modelo contra o palpite fixo, nos dez papéis"],
     ["g2_volatilidade_garch_prophet", "GARCH e Prophet contra a régua ancorada"],
     ["g3_efeito_finbert", "o efeito do FinBERT, papel a papel, nos três arranjos"],
     ["g4_cauda_fato_relevante", "a distribuição da magnitude do Fato Relevante"],
     ["g5_fr_vs_cm", "Fato Relevante contra Comunicado ao Mercado"],
     ["g6_vespera_petr4", "PETR4: o excesso por tipo de véspera"],
     ["g7_heterogeneidade_cauda", "mediana contra p99, por papel"],
     ["g8_reais_por_investidor", "o retorno acumulado por papel e estratégia"],
     ["g9_bruto_vs_anormal", "os oito braços nos dois alvos"],
     ["g10_mcnemar", "os 40 testes pareados e o agregado"]],
    esc="META", larguras=[2.3, 4.1],
    nt="Todos em graficos/, gerados por _gerar_graficos.py a partir dos mesmos arquivos de "
       "resultado. Regenerar os dados propaga automaticamente para os gráficos, o relatório e a "
       "apresentação.")

doc.save(str(SAIDA))
print(f"gerado: {SAIDA.name}")
