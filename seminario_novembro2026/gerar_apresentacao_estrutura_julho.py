# -*- coding: utf-8 -*-
# ==============================================================================
#  gerar_apresentacao_estrutura_julho.py
#
#  Gera Apresentacao_PosJulho_Estrutura_Julho.pptx: o conteudo produzido DEPOIS
#  de julho de 2026, organizado nas MESMAS secoes da apresentacao de julho —
#  Introducao, Fundamentacao Teorica, Trabalhos Relacionados, Metodo da
#  Pesquisa, Resultados e Cronograma — mais um bloco de Conclusoes.
#
#  Parte do deck de julho para herdar o modelo e os divisores de secao, insere
#  os slides novos e so DEPOIS apaga os de julho (os helpers usam slides de
#  referencia que seriam removidos).
#
#  Fica FORA, por decisao do orientando: o metodo de recuperacao da hora de
#  entrega dos comunicados. O recorte apos o fechamento permanece, porque e o
#  desenho da pesquisa desde o inicio.
#
#  Depende de _gerar_graficos.py (as PNG).
#  Uso: python _gerar_graficos.py && python gerar_apresentacao_estrutura_julho.py
# ==============================================================================
from pathlib import Path

from pptx import Presentation
from pptx.util import Pt, Inches
from pptx.enum.text import PP_ALIGN

import _ppt as H
import _ppt_nov as N

AQUI = Path(__file__).resolve().parent
GRAF = AQUI / "graficos"
JULHO = AQUI.parent / "seminario_julho2026" / "Apresentacao_Seminario_Julho2026_v2.pptx"
OUT = AQUI / "Apresentacao_PosJulho_Estrutura_Julho.pptx"

N.prs = Presentation(str(JULHO))
prs = N.prs

A1, EV, PGX, PAN, REX, PER = N.A1, N.EV, N.PGX, N.PAN, N.REX, N.PER
TOP, SIM, TICKERS = N.TOP, N.SIM, N.TICKERS
num, pc, pp, pval = N.num, N.pc, N.pp, N.pval
JANELA, N_TESTE, ANOS = N.JANELA, N.N_TESTE, N.ANOS
MOV = N.jload("quanto_a_noticia_move.json")
EPP = N.jload("estudo_evento_por_papel.json")
FUN = N.jload("funil_de_dados.json")
FOCO = N.FOCO

LIM132 = 0.05 / 132
LIM60 = 0.05 / 60
LIMEPP = EPP["bonferroni"]["limiar"]
SIG = [t for t, v in EPP["papeis"].items() if v["magnitude"]["p"] < LIMEPP]
MAGFR = EV["magnitude"]["[0,+1]"]["Fato Relevante"]
MAGCM = EV["magnitude"]["[0,+1]"]["Comunicado ao Mercado"]
VC = A1["fr_vs_cm"]["volatilidade (sacolejo)"]
QC = A1["fr_vs_cm"]["volume negociado"]
CONC = A1["concreto"]
C = EV["cauda"]
CH_MC = ["SVM-RBF — FR acrescenta sobre só preço?",
         "XGBoost — FR acrescenta sobre só preço?",
         "SVM-RBF — TODOS acrescentam sobre só preço?",
         "XGBoost — TODOS acrescentam sobre só preço?"]
_ps, _novo, _ant = [], 0, 0
for _d in TOP["papeis"].values():
    for _k in CH_MC:
        _v = _d["mcnemar"][_k]
        _ps.append(_v["p"])
        _novo += _v["acertos_so_do_novo"]
        _ant += _v["acertos_so_do_antigo"]


def slide_grafico(titulo, png, depois_de, legenda=None, largura=10.6, topo=1.75):
    """Slide com um grafico centralizado e legenda opcional.

    A largura pedida e reduzida quando a altura resultante estouraria o slide:
    graficos com rotulos girados ou rodape ficam mais altos do que a proporcao
    nominal sugere, e sem esta trava a imagem sai do quadro.
    """
    from PIL import Image
    ref = N.idx_titulo("Perguntas de Pesquisa")
    slide = H.duplicate_slide(prs, ref)
    title = H.clear_body(slide)
    H.set_title_text(title, titulo)
    N.fmt_titulo(slide, 28)
    with Image.open(GRAF / png) as im:
        razao = im.height / im.width
    disp = (6.78 if legenda else 7.15) - topo      # altura util ate a legenda
    if largura * razao > disp:
        largura = disp / razao
    esq = (13.333 - largura) / 2
    slide.shapes.add_picture(str(GRAF / png), Inches(esq), Inches(topo), width=Inches(largura))
    if legenda:
        tb = slide.shapes.add_textbox(Inches(0.9), Inches(6.85), Inches(11.5), Inches(0.5))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run()
        r.text = legenda
        r.font.size = Pt(11)
        r.font.italic = True
        r.font.color.rgb = N.CINZA
    N.move_after(list(prs.slides).index(slide), depois_de)
    return slide


# ============================================================================
#  1) CAPA E AGENDA
# ============================================================================
H.set_title_text(H.find_title(prs.slides[0]),
                 "O que a pesquisa fez depois do seminário de julho de 2026")
for sh in prs.slides[0].shapes:
    if sh.has_text_frame and sh.text_frame.text.strip().startswith("Vanderlei"):
        p = sh.text_frame.add_paragraph()
        r = p.add_run()
        r.text = "Seminário de acompanhamento · PPGIa/PUCPR · novembro de 2026"
        r.font.size = Pt(14)
        r.font.italic = True
        r.font.color.rgb = N.CINZA
        break

N.troca_corpo(
    "Estrutura da Apresentação",
    [("1 · Introdução", "onde parávamos em julho, e as três fragilidades do desenho."),
     ("2 · Fundamentação Teórica", "os cinco conceitos que entraram depois de julho."),
     ("3 · Trabalhos Relacionados", "onde a nossa evidência se situa na literatura recente."),
     ("4 · Método da Pesquisa", "a fonte oficial da CVM, dez ativos, o novo alvo e a inferência."),
     ("5 · Resultados", "dez blocos de resultado, todos obtidos depois de julho."),
     ("6 · Conclusões", "resposta a cada pergunta e veredito das hipóteses."),
     ("7 · Cronograma", "as etapas restantes e a data prevista: março de 2027.")],
    sz_label=17, sz_desc=15, space=12)

# ============================================================================
#  2) INTRODUÇÃO
# ============================================================================
N.novo_conteudo(
    "Onde parávamos em julho",
    [("O desenho de julho", "um ativo, a PETR4, e uma fonte de texto: 261.960 notícias de cinco "
                            "portais de economia."),
     ("O resultado apresentado", "ganho direcional modesto e não significativo; evidência de que "
                                 "o sentimento antecede a volatilidade."),
     ("Três fragilidades — não de execução, mas de construção",
      "e qualquer avaliador externo as identifica de imediato."),
     ("1 · A relevância era definida por nós",
      "era a nossa taxonomia de 152 termos que decidia se uma notícia importava."),
     ("2 · O resultado vinha de um único ativo",
      "um nulo em um ativo é ambíguo: o fenômeno não existe, ou o ativo é atípico? E a PETR4 é "
      "atípica por construção."),
     ("3 · A inferência não controlava múltiplas comparações",
      "os testes acumulavam-se sem que o limiar fosse corrigido por isso.")],
    depois_de="Introdução", sz_label=16, sz_desc=14, space=10)

N.add_tabela(
    "As quatro frentes abertas depois de julho",
    "cada frente responde a uma crítica identificável do desenho anterior.",
    ["Frente", "O que foi feito", "A fragilidade que resolve"],
    [["Fonte oficial", f"{num(A1['n_docs_cvm'], 0)} divulgações obrigatórias à CVM",
      "a relevância passa a vir da LEI"],
     ["Ampliação", f"de 1 para {A1['n_papeis']} papéis no evento, 10 na modelagem",
      "o resultado deixa de depender de um ativo atípico"],
     ["Novo alvo", "previsão do retorno ANORMAL, descontando o Ibovespa",
      "o modelo deixa de ser cobrado por prever o mercado"],
     ["Rigor", "Bonferroni sobre 132 testes e bootstrap por data",
      "o resultado deixa de poder ser garimpado"]],
    depois_de="Onde parávamos em julho",
    esc="**Papéis:** 56 companhias da B3 no estudo de evento e dez na modelagem — PETR4 em todas",
    larguras=[1.9, 4.3, 4.2], sz=13, alt_tab=2.9,
    nota="A conclusão da pesquisa NÃO mudou depois de julho. O que mudou foi a força da "
         "evidência que a sustenta.")

N.novo_conteudo(
    "A pergunta, separada em duas",
    [("A pergunta original permanece",
      "o sentimento de notícias financeiras impacta a previsão de direção e volatilidade?"),
     ("O que os trabalhos posteriores permitiram", "separá-la em duas, com respostas diferentes."),
     ("O texto informa sobre o TAMANHO do movimento?", "SIM — e de forma inequívoca."),
     ("O texto informa sobre a DIREÇÃO do movimento?",
      "NÃO — em nenhum dos desenhos testados."),
     ("Por que essa separação importa",
      "é a espinha dorsal de tudo o que vem a seguir, e é o que torna o resultado um ACHADO em "
      "vez de um fracasso.")],
    depois_de="As quatro frentes abertas depois de julho",
    sz_label=16, sz_desc=14, space=13)

# ============================================================================
#  3) FUNDAMENTAÇÃO TEÓRICA
# ============================================================================
N.novo_conteudo(
    "Os cinco conceitos que entraram",
    [("HAR (Corsi, 2009)", "prevê a agitação de amanhã combinando as médias de 1, 5 e 22 pregões. "
                           "É a RÉGUA da previsão de volatilidade — o número a bater."),
     ("Prophet (Taylor e Letham, 2018)",
      "separa a série em tendência e padrão de calendário, e prolonga. Entrou como alternativa "
      "moderna e independente, a pedido do orientador."),
     ("Modelo de mercado",
      "R = α + β·R_Ibovespa + e. O resíduo é o retorno ANORMAL: a parte do movimento que é do "
      "papel, e não da bolsa."),
     ("Bootstrap em blocos de data",
      "reamostra DATAS levando todos os papéis. Dez ações no mesmo dia não são dez observações "
      "independentes — quando a bolsa cai, caem quase todas juntas."),
     ("Correção de Bonferroni",
      "divide o limiar de 5% pelo número de testes. Com 132 testes, o limiar vira 0,000379.")],
    depois_de="Fundamentação Teórica", sz_label=16, sz_desc=14, space=11)

N.add_tabela(
    "Retorno anormal: os betas estimados",
    "o β mede quanto o papel amplifica a bolsa. Estimado SÓ no treino, nunca no teste.",
    ["Papel", "β", "Leitura"],
    [["PETR4", num(PAN["betas"]["PETR4"], 2), "amplifica fortemente o índice"],
     ["BPAC11", num(PAN["betas"]["BPAC11"], 2), "amplifica"],
     ["BBAS3", num(PAN["betas"]["BBAS3"], 2), "amplifica"],
     ["ITUB4", num(PAN["betas"]["ITUB4"], 2), "acompanha o índice"],
     ["VALE3", num(PAN["betas"]["VALE3"], 2), "acompanha o índice"],
     ["ABEV3", num(PAN["betas"]["ABEV3"], 2), "defensiva — sobe e cai menos que a bolsa"]],
    depois_de="Os cinco conceitos que entraram",
    esc="PAINEL",
    larguras=[1.6, 1.3, 6.0], sz=13, alt_tab=3.2,
    nota="Os betas serem plausíveis — a Ambev defensiva, a Petrobras amplificadora — é a primeira "
         "conferência de um modelo de mercado.")

N.novo_conteudo(
    "Bonferroni: por que 132 testes mudam a régua",
    [("O valor-p", "a chance de o resultado ser sorte. O limiar de 5% aceita 1 erro em 20 — "
                   "e isso vale para UM teste."),
     ("O problema, numa imagem",
      "peça a 20 pessoas que joguem uma moeda 5 vezes. Alguém vai tirar 5 caras — e não tem poder "
      "nenhum. É só a que teve sorte entre vinte."),
     ("A correção", "sobe a barra na proporção das tentativas:  limiar = 0,05 ÷ nº de testes."),
     ("Na nossa pesquisa",
      f"60 testes de direção → limiar {num(LIM60, 6)}. Família acumulada de 132 → "
      f"{num(LIM132, 6)}."),
     ("O que respondeu",
      "dos 60 testes, 9 deram p < 0,05 — mas 3 eram esperados do nada. Depois da correção: ZERO "
      "sobrevive."),
     ("E — o essencial — ele NÃO derruba tudo",
      f"a magnitude do Fato Relevante passa com {pval(MAGFR['p'])}, 49 ordens de grandeza de "
      f"folga. O melhor de direção, p = 0,0100, é {num(0.01 / LIM132, 0)}× fraco demais. "
      f"Mesmo critério, dois destinos: quem decide é o dado.")],
    depois_de="Retorno anormal: os betas estimados",
    sz_label=15, sz_desc=13, space=9,
    nota="Aplicar Bonferroni é opcional — boa parte da literatura da área não aplica. É escolha "
         "de rigor, e protege da pergunta “quantas combinações vocês testaram até achar essa?”.")

# ============================================================================
#  4) TRABALHOS RELACIONADOS
# ============================================================================
N.novo_conteudo(
    "Onde a nossa evidência se situa",
    [("O padrão da literatura internacional recente",
      "os trabalhos que relatam ganho com dados textuais o fazem predominantemente no alvo de "
      "VOLATILIDADE, e em amostras de centenas de ações — não no alvo direcional e não em ativo "
      "único (Halousková e Lyócsa, 2025; Bodilsen e Lunde, 2025)."),
     ("Os nossos resultados convergem com esse padrão",
      "volatilidade informativa, direção nula. A diferença é que aqui a relevância do texto vem "
      "da lei, e não de um filtro do pesquisador."),
     ("A lacuna que a ampliação preenche",
      "a literatura brasileira trabalha com um ativo ou com o índice, raramente com um painel de "
      "papéis sob protocolo comum (Nizer e Nievola, 2011; Silva, 2018)."),
     ("E a lacuna que permanece aberta",
      "a comparação papel a papel da FORMA da reação — se a concentração na cauda é a mesma entre "
      "ativos. É o que a seção de Resultados responde, e é contribuição própria.")],
    depois_de="Trabalhos Relacionados", sz_label=16, sz_desc=14, space=13)

# ============================================================================
#  5) MÉTODO DA PESQUISA
# ============================================================================
_E = FUN["etapas_da_coleta"]
_AD = FUN["amostras_de_analise"]["estudo_de_evento_por_data"]
_AF = FUN["amostras_de_analise"]["recorte_apos_o_fechamento"]
N.add_tabela(
    "A nova fonte: divulgações obrigatórias à CVM",
    f"a CVM usa apenas DUAS categorias — Fato Relevante e Comunicado ao Mercado. "
    f"{A1['n_papeis']} companhias, {A1['periodo']}, dados abertos do regulador.",
    ["Etapa", "Total", "Fatos Relev.", "Comunicados", "O que foi exigido"],
    [["1 · Coletados", num(_E["1_coletados"]["total"], 0),
      num(_E["1_coletados"]["fato_relevante"], 0),
      num(_E["1_coletados"]["comunicado_ao_mercado"], 0), "tudo o que a CVM publicou"],
     ["2 · Com hora oficial", num(_E["2_com_hora_oficial"]["total"], 0),
      num(_E["2_com_hora_oficial"]["fato_relevante"], 0),
      num(_E["2_com_hora_oficial"]["comunicado_ao_mercado"], 0), "recibo localizado"],
     ["3 · Após o fechamento", num(_E["3_apos_o_fechamento"]["total"], 0),
      num(_E["3_apos_o_fechamento"]["fato_relevante"], 0),
      num(_E["3_apos_o_fechamento"]["comunicado_ao_mercado"], 0), "entregue às 17h ou depois"],
     ["4a · Estudo por data", num(_AD["total"], 0), num(_AD["fato_relevante"], 0),
      num(_AD["comunicado_ao_mercado"], 0), "preço utilizável, sem recorte de horário"],
     ["4b · Após o fechamento", num(_AF["total"], 0), num(_AF["fato_relevante"], 0),
      num(_AF["comunicado_ao_mercado"], 0), "as duas exigências juntas"]],
    depois_de="Método da Pesquisa",
    esc="CVM",
    larguras=[2.2, 1.2, 1.3, 1.5, 3.1], sz=11.5, alt_tab=3.4, top_tab=2.7, destaque={5},
    nota=f"4a e 4b são duas AMOSTRAS de análise, não etapas sucessivas. Controle: "
         f"{num(FUN['controle']['pregoes_sem_divulgacao'], 0)} pregões sem divulgação alguma. "
         f"Vantagens sobre o corpus de imprensa: relevância vem da lei, atribuição exata por "
         f"CNPJ, e o poder sobe de 1 para {A1['n_papeis']} papéis.")

N.novo_conteudo(
    "O desenho: apenas o que foi divulgado após o fechamento",
    [("É a restrição adotada desde o início da pesquisa",
      "e não um recorte de conveniência. A razão é de identificação."),
     ("Documento divulgado com o mercado ABERTO",
      "produz reação que se confunde com o movimento já em curso: não se sabe se o preço se moveu "
      "por causa dele, ou se ele saiu porque o preço já se movia."),
     ("Documento divulgado com o mercado FECHADO",
      "não admite essa ambiguidade — a informação antecede necessariamente o pregão em que se "
      "observa a reação."),
     ("É a condição que permite falar de antecedência",
      "sem petição de princípio. Sem ela, qualquer afirmação sobre o texto anteceder o preço seria "
      "circular."),
     ("A evidência de que o desenho funciona",
      f"o salto na abertura cresce {pc(CONC['salto_abertura']['bruto_pct'], 1, True)} nos dias "
      f"seguintes a uma divulgação — a informação chegou com o mercado fechado e foi precificada "
      f"na abertura.")],
    depois_de="A nova fonte: divulgações obrigatórias à CVM",
    sz_label=16, sz_desc=14, space=11)

N.add_tabela(
    "De um ativo para dez",
    "critério objetivo e fixado antes da apuração: peso na carteira teórica do Ibovespa, restrito "
    "aos papéis já cobertos pela coleta.",
    ["Papel", "Peso Ibov. (%)", "Fatos Relevantes", "Divulgações", "Classe majoritária"],
    [[tk, num(TOP["papeis"][tk]["peso_ibovespa_pct"], 2),
      num(TOP["papeis"][tk]["n_eventos_cvm"]["fato_relevante"], 0),
      num(TOP["papeis"][tk]["n_eventos_cvm"]["todos"], 0),
      num(TOP["papeis"][tk]["majoritaria_teste"] * 100, 2) + "%"] for tk in TICKERS],
    depois_de="O desenho: apenas o que foi divulgado após o fechamento",
    esc="TOP10",
    larguras=[1.3, 2.0, 2.1, 1.8, 2.3], sz=12, alt_tab=4.1, top_tab=2.6,
    nota="A classe majoritária varia de papel para papel — por isso cada um é julgado contra a "
         "SUA própria majoritária, com GARCH próprio e divisão cronológica própria.")

N.add_tabela(
    "A janela de teste, e por que começa onde começa",
    "nota de prova não vale se o aluno viu o gabarito: a janela de teste fica lacrada durante "
    "todo o treino, e as datas nunca são embaralhadas.",
    ["Fatia da base", "De", "Até", "Pregões", "Para que serve"],
    [["Base completa", "01/06/2017", "15/09/2026",
      num(PER["base_completa"]["pregoes_petr4"], 0), "todos os dados disponíveis"],
     ["Treino + validação", "01/06/2017", "22/05/2024",
      num(PER["treino_mais_validacao"]["pregoes"], 0), "o modelo APRENDE aqui"],
     ["Teste", "23/05/2024", "15/09/2026", f"{N_TESTE}", "o modelo é COBRADO aqui"]],
    depois_de="De um ativo para dez",
    esc="BASE",
    larguras=[2.1, 1.4, 1.4, 1.2, 3.2], sz=13, alt_tab=2.0, top_tab=2.9, destaque={3},
    nota=f"A janela de teste cobre {ANOS} anos. Dobrá-la levaria a margem de erro de ±4,1 para "
         f"±2,9 pontos — e nenhum efeito medido na pesquisa chega perto de 2,9 pontos.")

N.novo_conteudo(
    "A medição do alvo: também sobre o retorno anormal",
    [("O que NÃO mudou — e convém dizer primeiro",
      "o objetivo sempre foi a direção da PETR4, do ATIVO. Prever o índice nunca foi objetivo "
      "desta pesquisa, em nenhum experimento."),
     ("A inconsistência que encontramos em nós mesmos",
      "o estudo de evento descontava o Ibovespa; os experimentos de aprendizado de máquina "
      "avaliavam o acerto sobre o retorno BRUTO. As duas metades mediam coisas diferentes."),
     ("Por que isso importa para a MEDIÇÃO",
      "o retorno de qualquer ação tem uma parcela que acompanha o mercado. Avaliado sobre o "
      "retorno bruto, parte do acerto vem de movimento do índice — que nenhum comunicado da "
      "empresa poderia antecipar."),
     ("A correção",
      "avaliar o mesmo alvo também sobre o retorno ANORMAL: R − (α + β·R_Ibovespa), com α e β "
      "estimados SÓ no treino. A pergunta continua a mesma; muda o que se desconta antes de "
      "julgar o acerto."),
     ("O efeito, adiantado aqui",
      "inverteu o sinal dos resultados — de 0 braços positivos para 5 de 8. Nenhum significativo. "
      "O resultado principal continua sendo o do retorno bruto, que é o objetivo declarado.")],
    depois_de="A janela de teste, e por que começa onde começa",
    sz_label=15, sz_desc=13, space=9)

# ============================================================================
#  6) RESULTADOS
# ============================================================================
_div = prs.slides[N.idx_titulo("Resultados Preliminares")]
H.set_title_text(H.find_title(_div), "Resultados")
N.fmt_titulo(_div, 40)

N.add_tabela(
    "O estudo de evento: direção e magnitude",
    f"{num(EV['n_eventos'], 0)} divulgações, 54 companhias. Duas perguntas SEPARADAS — e é a "
    f"separação que importa. Razão de 1,000 = move como um dia comum do papel.",
    ["Pergunta", "Fato Relevante", "Comunicado ao Mercado", "Veredito"],
    [["Direção — o preço sobe?",
      f"{pc(EV['direcao']['[0,+1]']['Fato Relevante']['car_medio_pct'], 4, True)} · "
      f"{pval(EV['direcao']['[0,+1]']['Fato Relevante']['p'])}",
      f"{pc(EV['direcao']['[0,+1]']['Comunicado ao Mercado']['car_medio_pct'], 4, True)} · "
      f"{pval(EV['direcao']['[0,+1]']['Comunicado ao Mercado']['p'])}",
      "NADA de útil"],
     ["Magnitude — o preço sacode?",
      f"{num(MAGFR['razao'], 3)}× · {pval(MAGFR['p'])}",
      f"{num(MAGCM['razao'], 3)}× · {pval(MAGCM['p'])}",
      "FORTE"]],
    depois_de="Resultados",
    esc="EV",
    larguras=[3.0, 3.3, 3.3, 1.5], sz=13, alt_tab=1.5, top_tab=2.9,
    nota="ATENÇÃO ao p=0,016 do Comunicado: é detectável, mas o efeito é de −0,09% — "
         "economicamente nulo, e não sobrevive à correção de multiplicidade. Significância sem "
         "magnitude não é achado.")

N.novo_conteudo(
    "A leitura do estudo de evento",
    [("Direção: nada, e é um achado",
      "nem o documento que o REGULADOR obriga a divulgar porque é “capaz de influir na cotação” "
      "prevê se o preço vai subir ou descer."),
     ("Magnitude: forte e inequívoca",
      f"o preço sacode {pc((MAGFR['razao'] - 1) * 100, 1)} mais que o normal depois de um Fato "
      f"Relevante, com {pval(MAGFR['p'])}."),
     ("A analogia para explicar o contraste",
      "é como ouvir um estrondo: você sabe que algo grande aconteceu, não sabe se é bom ou ruim."),
     ("A tese sai generalizada",
      "não é o sentimento que só importa nos extremos — é a NOTÍCIA, mesmo a legalmente "
      "relevante. E isso foi demonstrado sem usar modelo de sentimento nenhum.")],
    depois_de="O estudo de evento: direção e magnitude",
    sz_label=16, sz_desc=14, space=13)

slide_grafico("A lei acerta: Fato Relevante × Comunicado ao Mercado", "g5_fr_vs_cm.png",
              depois_de="A leitura do estudo de evento", largura=8.2, topo=1.8,
              legenda=f"A ação oscila {num(VC['razao'], 2)}× mais e é negociada "
                      f"{num(QC['razao'], 2)}× mais após um Fato Relevante. A categoria legal tem "
                      f"conteúdo real — não é formalidade burocrática.")

N.add_tabela(
    "O mesmo efeito, em unidades do mercado",
    "as razões anteriores são adimensionais. Traduzidas em grandezas que um participante do "
    "mercado observa:",
    ["Grandeza", "Sem divulgação", "Com divulgação", "Variação"],
    [["Oscilação intradiária", f"{num(CONC['oscilacao_dia']['sem'], 2)}%",
      f"{num(CONC['oscilacao_dia']['com'], 2)}%",
      pc(CONC["oscilacao_dia"]["bruto_pct"], 1, True)],
     ["Variação do fechamento", f"{num(CONC['variacao_fech']['sem'], 2)}%",
      f"{num(CONC['variacao_fech']['com'], 2)}%",
      pc(CONC["variacao_fech"]["bruto_pct"], 1, True)],
     ["Salto na abertura", f"{num(CONC['salto_abertura']['sem'], 2)}%",
      f"{num(CONC['salto_abertura']['com'], 2)}%",
      pc(CONC["salto_abertura"]["bruto_pct"], 1, True)],
     ["Volume negociado", f"{num(CONC['volume']['sem'], 2)} mi",
      f"{num(CONC['volume']['com'], 2)} mi", pc(CONC["volume"]["bruto_pct"], 1, True)]],
    depois_de="A lei acerta: Fato Relevante × Comunicado ao Mercado",
    esc="A1",
    larguras=[2.8, 2.2, 2.2, 1.8], sz=13, alt_tab=2.5, destaque={3, 4},
    nota="O salto na abertura é a evidência mais direta de que a informação chegou com o mercado "
         "fechado e foi precificada na abertura seguinte.")

slide_grafico("O efeito de cauda: a mediana desmente a média", "g4_cauda_fato_relevante.png",
              depois_de="O mesmo efeito, em unidades do mercado", largura=7.8, topo=1.8,
              legenda=f"Metade dos Fatos Relevantes é seguida de movimento MENOR que o de um dia "
                      f"comum. O efeito inteiro vem de uma minoria concentrada na cauda.")

N.novo_conteudo(
    "O que o efeito de cauda explica",
    [("A tese do achado",
      "a presunção legal de relevância é VERDADEIRA EM MÉDIA e FALSA NA MAIORIA dos casos "
      "individuais."),
     ("E por outra medida, a mesma conclusão",
      f"{num(A1['dist_por_categoria']['Fato Relevante']['nao_moveu_pct'], 1)}% dos Fatos "
      f"Relevantes não deslocam o preço acima do normal, contra "
      f"{num(A1['dist_por_categoria']['Comunicado ao Mercado']['nao_moveu_pct'], 1)}% dos "
      f"Comunicados. A categoria acerta, mas por margem estreita no caso individual."),
     ("A conexão com o fracasso da previsão — e é a mais importante da apresentação",
      "se metade dos eventos relevantes sacode menos que um dia comum, um modelo treinado para "
      "prever o pregão comum está aprendendo uma regra que vale para poucos casos."),
     ("O sinal existe, mas é RARO",
      "e é disso que trata a conclusão sobre o gargalo da pesquisa.")],
    depois_de="O efeito de cauda: a mediana desmente a média",
    sz_label=15, sz_desc=14, space=12)

slide_grafico("Quanto cada tipo de véspera move a PETR4", "g6_vespera_petr4.png",
              depois_de="O que o efeito de cauda explica", largura=9.6, topo=1.8,
              legenda=f"Piso: {num(MOV['n_piso'], 0)} vésperas sem nada, em "
                      f"{num(MOV['n'], 0)} pregões. Nem imprensa isolada nem Comunicado produzem "
                      f"excesso positivo.")

N.novo_conteudo(
    "Nenhum sinal isolado funciona — só a conjunção",
    [("Muita notícia de imprensa, sem divulgação da CVM",
      "não move nada: os três indicadores são negativos. Barulho de imprensa, por si, não mexe "
      "no preço."),
     ("Comunicado ao Mercado isolado", "também não move. É a categoria informativa."),
     ("Fato Relevante", "aí move — a amplitude da variação sobe +18,9%."),
     ("Fato Relevante COM repercussão de imprensa",
      "move mais ainda: +38,2% na amplitude e +13,2% na volatilidade."),
     ("Em números concretos",
      f"a PETR4 oscila "
      f"{num(MOV['concreto']['noite em que não houve nada']['oscilacao_pct'], 2)}% após véspera "
      f"vazia e "
      f"{num(MOV['concreto']['FATO RELEVANTE + muita notícia']['oscilacao_pct'], 2)}% após Fato "
      f"Relevante com repercussão; o giro vai de "
      f"{num(MOV['concreto']['noite em que não houve nada']['giro_milhoes'], 1)} para "
      f"{num(MOV['concreto']['FATO RELEVANTE + muita notícia']['giro_milhoes'], 1)} milhões."),
     ("A leitura econômica",
      "a imprensa AMPLIFICA a divulgação obrigatória, mas não a substitui. Fato sem repercussão "
      "não move; repercussão sem fato também não.")],
    depois_de="Quanto cada tipo de véspera move a PETR4",
    sz_label=15, sz_desc=13, space=9)

N.add_tabela(
    "O estudo de evento, papel a papel",
    "recorte do MESMO estudo, desagregado. Não é experimento novo: a rotina confere o agregado "
    "publicado antes de seguir.",
    ["Papel", "n", "p direção", "Razão", "Magnitude signif.?", "Mediana", "p99"],
    [[tk, num(v["n_eventos"], 0), num(v["direcao"]["p"], 3),
      num(v["magnitude"]["razao_media"], 3),
      "sim" if v["magnitude"]["p"] < LIMEPP else "não",
      num(v["magnitude"]["mediana"], 3), num(v["magnitude"]["p99"], 2)]
     for tk, v in EPP["papeis"].items()],
    depois_de="Nenhum sinal isolado funciona — só a conjunção",
    esc="EPP",
    larguras=[1.1, 0.8, 1.4, 1.1, 2.4, 1.3, 1.0], sz=12, alt_tab=3.9, top_tab=2.7,
    nota=f"Limiar de Bonferroni: {num(LIMEPP, 6)} ({EPP['bonferroni']['n_testes']} testes). "
         f"ABEV3 excluída: só {EPP['nao_avaliaveis']['ABEV3']['n_eventos']} Fatos Relevantes, "
         f"abaixo do mínimo de {EPP['min_eventos']} fixado antes da apuração.")

slide_grafico("A concentração na cauda é heterogênea — e a PETR4 é o extremo",
              "g7_heterogeneidade_cauda.png",
              depois_de="O estudo de evento, papel a papel", largura=8.0, topo=1.7,
              legenda=f"Magnitude significativa em {len(SIG)} de {len(EPP['papeis'])} papéis; "
                      f"direção em NENHUM. Mas a forma do efeito varia entre os papéis.")

N.novo_conteudo(
    "O que a comparação papel a papel revela",
    [("A dissociação se reproduz",
      f"após Bonferroni, a magnitude é significativa em {len(SIG)} de {len(EPP['papeis'])} papéis "
      f"e a direção em NENHUM. O nulo da PETR4 não é peculiaridade dela."),
     ("E o achado próprio: a cauda é heterogênea",
      f"a PETR4 reúne a MENOR mediana "
      f"({num(EPP['papeis']['PETR4']['magnitude']['mediana'], 3)}) e o MAIOR percentil 99 "
      f"({num(EPP['papeis']['PETR4']['magnitude']['p99'], 2)}). Nos outros quatro significativos "
      f"a mediana fica ACIMA de 1,000."),
     ("A consequência, que convém declararmos nós mesmos",
      "a dissertação elegeu justamente o ativo em que o efeito é mais concentrado na cauda. É "
      "uma ressalva de validade externa que deve ser enunciada por nós, não por um arguidor."),
     ("E um falso positivo exemplar",
      f"ITSA4 tem direção com {pval(EPP['papeis']['ITSA4']['direcao']['p'])}, abaixo de 5%, que "
      f"NÃO sobrevive ao limiar corrigido. É o resultado que um desenho sem correção publicaria "
      f"como descoberta.")],
    depois_de="A concentração na cauda é heterogênea — e a PETR4 é o extremo",
    sz_label=15, sz_desc=13, space=10)

slide_grafico("Direção: o melhor modelo contra o palpite fixo", "g1_direcao_top10.png",
              depois_de="O que a comparação papel a papel revela", largura=10.2, topo=1.8,
              legenda="O adversário não é 50% — é a classe majoritária de cada papel: a taxa de "
                      "acerto de quem sempre aposta no lado mais frequente, sem ler nada.")

N.add_tabela(
    "Sessenta testes, e o que sobra depois da correção",
    "10 papéis × 3 arranjos (só preço · preço+todas as divulgações · preço+só Fatos Relevantes) "
    "× 2 modelos.",
    ["O que aconteceu", "Número"],
    [["Testes realizados", "60"],
     ["Testes com p < 0,05, o limiar ingênuo", "9"],
     ["Falsos positivos esperados por puro acaso, a 5%", "cerca de 3"],
     ["Testes que sobrevivem a Bonferroni (limiar 0,000833)", "ZERO"]],
    depois_de="Direção: o melhor modelo contra o palpite fixo",
    esc="TOP10",
    larguras=[6.6, 2.7], sz=14, alt_tab=2.3, top_tab=2.9, destaque={4},
    nota="E a maioria dos 9 é PIOR que o palpite fixo, não melhor: ITUB4 e SBSP3 com só preço, no "
         "XGBoost, caem abaixo da majoritária com p<0,05. A única exceção acima foi ABEV3, que "
         "tem apenas 11 Fatos Relevantes em nove anos.")

slide_grafico("Volatilidade: GARCH × Prophet, dez a zero", "g2_volatilidade_garch_prophet.png",
              depois_de="Sessenta testes, e o que sobra depois da correção",
              largura=10.2, topo=1.8,
              legenda="R²-OS contra a régua ancorada — a que tem exatamente a mesma informação "
                      "que o Prophet. Acima de zero: melhor que a régua. Abaixo: pior que não "
                      "fazer nada.")

N.add_tabela(
    "O que 88,3% significam, em erro de verdade",
    "o exemplo da VALE3. O R²-OS não é taxa de acerto: é quanto o erro diminuiu em relação à "
    "régua.",
    ["Quem previu o tamanho do sacolejo", "Erro típico por dia", "R²-OS"],
    [["Régua: segurar o último valor conhecido",
      num(PGX["papeis"]["VALE3"]["volatilidade"]["arms"]
          ["Ingênua ancorada (mesma info do Prophet)"]["mae"], 4), "0,0%"],
     ["FinBERT + GARCH (o arranjo da pesquisa)",
      num(PGX["papeis"]["VALE3"]["volatilidade"]["arms"]["HAR + CVM"]["mae"], 4),
      pc(PGX["papeis"]["VALE3"]["volatilidade"]["arms"]["HAR + CVM"]["r2os_vs_ancorada"], 1, True)],
     ["FinBERT + Prophet",
      num(PGX["papeis"]["VALE3"]["volatilidade"]["arms"]["Prophet (volatilidade+CVM)"]["mae"], 4),
      pc(PGX["papeis"]["VALE3"]["volatilidade"]["arms"]
         ["Prophet (volatilidade+CVM)"]["r2os_vs_ancorada"], 1, True)]],
    depois_de="Volatilidade: GARCH × Prophet, dez a zero",
    esc="**Papel:** VALE3 apenas, como exemplo · os dez estão na planilha",
    larguras=[5.0, 2.6, 1.7], sz=13, alt_tab=2.0, top_tab=2.9, destaque={2},
    nota="Onde a régua erra 0,1958, o GARCH erra 0,0681 — cerca de um terço do erro. O Prophet "
         "erra 0,3104: cerca de 59% MAIS que simplesmente repetir o último valor.")

N.novo_conteudo(
    "Por que o Prophet falha — e por que isso FORTALECE o método",
    [("O que o Prophet faz",
      "prolonga tendência e padrão de calendário. Ótimo para prever venda de sorvete no verão."),
     ("Por que não funciona aqui",
      "preço de ação não tem padrão de calendário — a tendência das últimas semanas, na hora em "
      "que você a prolonga, em geral já virou."),
     ("O número que mostra isso",
      "a amplitude da previsão do Prophet é 0,15× a da série real: ele produz uma versão alisada "
      "e quase plana da realidade."),
     ("Duas armadilhas de desenho corrigidas antes de concluir",
      "ajustar uma vez para dois anos dava R²-OS de −8.325% (degenerado, não ruim): corrigido com "
      "reajuste a cada 21 pregões. E a régua tinha de ser ancorada, com a mesma informação."),
     ("O achado colateral, que responde a uma pergunta do orientador",
      "só reancorar a previsão TODO DIA vale +90% a +94% de R²-OS. Nesta base a FREQUÊNCIA vale "
      "muito mais que a SOFISTICAÇÃO — e reajustar o Prophet diariamente custaria 21× mais "
      "processamento para disputar com uma régua de custo zero."),
     ("A conclusão para a dissertação",
      "o GARCH não foi escolhido por elegância: foi escolhido porque opera sobre o dado da "
      "véspera em vez de projetar tendência.")],
    depois_de="O que 88,3% significam, em erro de verdade",
    sz_label=15, sz_desc=13, space=8)

slide_grafico("A pergunta da dissertação: o FinBERT acrescenta?", "g3_efeito_finbert.png",
              depois_de="Por que o Prophet falha — e por que isso FORTALECE o método",
              largura=10.6, topo=1.9,
              legenda="Desenho PAREADO: mantém-se tudo constante — papel, período, arquitetura, "
                      "hiperparâmetros — e varia-se apenas a presença das colunas de sentimento.")

slide_grafico("O teste que responde de verdade: McNemar pareado", "g10_mcnemar.png",
              depois_de="A pergunta da dissertação: o FinBERT acrescenta?",
              largura=10.4, topo=1.9,
              legenda=f"40 testes pareados. Menor p = {num(min(_ps), 4)}; nenhum chega a 5%, nem "
                      f"antes de qualquer correção.")

N.novo_conteudo(
    "“Melhorou em 5 de 10” é o que uma moeda produz",
    [("A analogia",
      "jogue uma moeda uma vez para cada ação, perguntando “ajudou?”. Vai dar cara umas 5 vezes."),
     ("O teste pareado é ainda mais claro",
      f"no agregado dos 40 testes, o braço COM sentimento acerta {num(_novo, 0)} vezes em que o "
      f"braço de preço erra, contra {num(_ant, 0)} no sentido inverso. Diferença de "
      f"{num(_novo - _ant, 0)} em {num(_novo + _ant, 0)} discordâncias (p = 0,854)."),
     ("Um empate medido em escala de milhares de observações",
      "não é um achado que desaparece sob correção: ele não existe sequer no critério mais "
      "permissivo."),
     ("E o detalhe que encerra a discussão",
      "o palpite fixo da PETR4 é 53,20%, e os dois modelos ficam abaixo disso com ou sem FinBERT. "
      "Discutir se 52,16% é melhor que 51,81% é discutir qual dos dois perde menos."),
     ("“Nesta forma de uso” é literal e importante",
      "o texto entra como UM número por pregão, de um codificador aferido em 58% de acurácia. Os "
      "embeddings — 768 dimensões por documento — nunca foram testados.")],
    depois_de="O teste que responde de verdade: McNemar pareado",
    sz_label=15, sz_desc=13, space=9)

slide_grafico("Trocar o alvo para retorno anormal inverte o sinal", "g9_bruto_vs_anormal.png",
              depois_de="“Melhorou em 5 de 10” é o que uma moeda produz",
              largura=10.0, topo=1.8,
              legenda="De 0 para 5 braços positivos em 8 — mas NENHUM significativo. O melhor "
                      "braço tem intervalo que contém o zero com folga.")

slide_grafico("O que isso dá em dinheiro, por investidor", "g8_reais_por_investidor.png",
              depois_de="Trocar o alvo para retorno anormal inverte o sinal",
              largura=10.0, topo=1.8,
              legenda=f"Período: {JANELA} — {N_TESTE} pregões, {ANOS} anos. Percentuais "
                      f"ACUMULADOS no período, não por ano. Sem corretagem, IR ou spread.")

# ============================================================================
#  7) CONCLUSÕES
# ============================================================================
# ──────────────────────────────────────────────────────────────────────────
#  PETR4 EM FOCO — pedido do mestrando em 20/11/2026
#
#  Os slides anteriores reportam o agregado. A dissertacao, porem, se chama
#  "...do Ativo PETR4": um slide cujo unico numero e a media de dez papeis
#  deixa o ativo do titulo invisivel, e e a primeira pergunta que a banca faz.
# ──────────────────────────────────────────────────────────────────────────
_FB = FOCO["blocos"]
_EA, _EP = _FB["estudo_de_evento"]["agregado"], _FB["estudo_de_evento"]["petr4"]
_DA, _DP = _FB["direcao"]["agregado"], _FB["direcao"]["petr4"]
_VA, _VP = _FB["volatilidade"]["agregado"], _FB["volatilidade"]["petr4"]
_MA, _MP = _FB["mcnemar"]["agregado"], _FB["mcnemar"]["petr4"]
_SA, _SP = _FB["simulacao"]["agregado"], _FB["simulacao"]["petr4"]

N.add_tabela(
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
    depois_de="O que isso dá em dinheiro, por investidor",
    esc="**Papéis:** o agregado traz as 54 companhias nos três primeiros blocos e os dez papéis "
        "nos quatro últimos; a coluna seguinte, SOMENTE a PETR4",
    larguras=[3.3, 3.2, 2.8, 1.3], sz=12, alt_tab=3.7, top_tab=2.8, destaque={3},
    size_titulo=28,
    nota=f"Em 6 dos 7 blocos a PETR4 confirma o agregado. A PETR4 é o ativo do TÍTULO, fixado "
         f"antes de qualquer resultado: o destaque não é escolha a posteriori. Margem de um "
         f"único papel: ±{num(_DP['margem_pp'], 2)} pontos.")

slide_grafico("PETR4 em foco: o ativo central ao lado do agregado",
              "g11_petr4_em_foco.png",
              depois_de="PETR4 em foco: o ativo da dissertação, bloco a bloco",
              largura=9.6, topo=1.72,
              legenda=f"O bloco em que a PETR4 NÃO confirma é o mais importante: ela tem a menor "
                      f"mediana ({num(_EP['mediana'], 3)}) e a maior cauda "
                      f"({num(_EP['p99'], 2)}) — o Fato Relevante típico da PETR4 move MENOS que "
                      f"um dia comum, e é isso que explica o fracasso da previsão diária nela.")

N.add_divisor("Conclusões", depois_de="PETR4 em foco: o ativo central ao lado do agregado")

_van = REX["volatilidade"]["volatilidade ANORMAL (idiossincrática) — todos os dias"]
N.add_tabela(
    "Resposta a cada pergunta de pesquisa",
    "as quatro perguntas da qualificação, com a resposta que os experimentos sustentam.",
    ["Pergunta", "Resposta", "Evidência"],
    [["Principal — como o sentimento impacta direção e volatilidade?",
      "impacta a VOLATILIDADE; não impacta a direção",
      f"{num(EV['n_eventos'], 0)} eventos; magnitude {num(MAGFR['razao'], 3)}×"],
     ["Secundária 1 — o tom prevê a direção do fechamento?", "NÃO",
      "60 testes e 40 McNemar; nenhum significativo"],
     ["Secundária 2 — o tom antecipa a inércia do risco?",
      "SIM, mas o ganho fora da amostra é desprezível",
      f"Granger p<0,001; R²-OS {pc(_van['r2os_pct'], 2, True)} (meta: +5%)"],
     ["Secundária 3 — o mercado precifica de forma assimétrica?", "SIM",
      "quantílica τ=0,05: +261 bps, p=0,034"]],
    depois_de="Conclusões",
    esc="**Papéis:** principal e Secundária 1, nas 54 companhias e nos dez papéis; Secundárias 2 e 3, SÓ na PETR4",
    larguras=[4.2, 3.6, 3.1], sz=12, alt_tab=3.6, top_tab=2.6)

N.add_tabela(
    "Veredito das hipóteses",
    "é o que a banca cobra com mais rigor.",
    ["Hipótese", "Veredito", "Fundamento"],
    [["H1 — o sentimento melhora a previsão da DIREÇÃO", "REJEITADA",
      "efeito médio entre −0,14 e +0,07 ponto; 40 testes pareados, nenhum a 5%"],
     ["H2 — o sentimento ANTECEDE a volatilidade", "SUSTENTADA, com ressalva",
      "sustentada em amostra e no estudo de evento; sem ganho preditivo útil fora dela"],
     ["H3 — há VIÉS DE NEGATIVIDADE", "SUSTENTADA",
      "o efeito concentra-se nos piores dias e enfraquece nos dias comuns"]],
    depois_de="Resposta a cada pergunta de pesquisa",
    esc="**Papéis:** H1 nos dez papéis · H2 no estudo de evento e na PETR4 · H3 SÓ na PETR4",
    larguras=[3.4, 2.4, 5.1], sz=12, alt_tab=3.2, top_tab=2.6,
    nota="A ressalva da H2 é obrigatória: ANTECIPAR não é o mesmo que PREVER COM UTILIDADE "
         "PRÁTICA. Dizer apenas a primeira metade seria vender mais e ser menos verdadeiro.")

N.novo_conteudo(
    "O gargalo: raridade do evento, não falta de engenho",
    [("A conclusão metodológica da pesquisa",
      "nove tentativas de melhorar o modelo ou a representação do sentimento; UMA produziu "
      "ganho. Quatro tentativas de concentrar o sinal no subconjunto certo; TODAS negativas."),
     ("O padrão", "mexer no CORPUS às vezes funciona; mexer no MODELO não funcionou nenhuma vez."),
     ("O número que mostra o porquê",
      "restringindo aos dias com comunicado, a margem de erro por papel fica entre ±7,6 e ±17,1 "
      "pontos — e o efeito procurado é de 2 a 3 pontos. Instrumento sem precisão para a pergunta."),
     ("A lição",
      "cada filtro troca SINAL por TAMANHO DE AMOSTRA, e a amostra já era o gargalo. O limite não "
      "é o modelo: é a RARIDADE DO FENÔMENO."),
     ("E isto responde à pergunta óbvia da banca",
      "dobrar a janela de teste levaria a margem de ±4,1 para ±2,9 pontos. Nenhum efeito medido "
      "chega perto de 2,9 — nem com o dobro de dias a conclusão mudaria."),
     ("A interpretação econômica",
      "é exatamente o que a hipótese de mercados eficientes prevê: se o tom de um comunicado "
      "público antecipasse a direção de forma explorável, já estaria no preço.")],
    depois_de="Veredito das hipóteses", sz_label=15, sz_desc=13, space=8)

N.novo_conteudo(
    "Limitações — declaradas por nós",
    [("O alvo é diário",
      "o mercado pode reagir em minutos, e o fechamento diário apaga isso. Dado intradiário não "
      "foi testado."),
     ("O FinBERT tem 58% de acurácia",
      "aferido contra conjunto-ouro humano (kappa 0,371). Todo filtro construído sobre o rótulo "
      "do FinBERT é um filtro ruidoso."),
     ("O sentimento entra como UM número por pregão",
      "os embeddings — 768 dimensões por texto — nunca foram testados. É a principal continuidade "
      "proposta, não um resultado desta pesquisa."),
     ("Cinco papéis de peso ficaram fora",
      "WEGE3, AXIA3, EMBJ3, CPLE3 e ENEV3, por falta de dado coletado."),
     ("A simulação em reais é ilustrativa",
      "sem corretagem, emolumentos, imposto de renda ou spread."),
     ("Uma pendência técnica declarada",
      "o backtest econômico do Cap. 4 precisa ser recalculado por causa da correção na composição "
      "dos retornos logarítmicos. O código já está corrigido.")],
    depois_de="O gargalo: raridade do evento, não falta de engenho",
    sz_label=15, sz_desc=13, space=8)

N.novo_conteudo(
    "Contribuições consolidadas",
    [("1 · Pipeline reprodutível em português",
      "coleta com marcação temporal, FinBERT-PT-BR, GARCH(1,1), fusão de dados e classificação, "
      "documentado e auditável de ponta a ponta."),
     ("2 · O efeito de cauda, medido e generalizado",
      f"válido em média ({num(C['media'], 3)}×) e falso na maioria dos casos individuais "
      f"(mediana {num(C['p50'], 3)}×), em {A1['n_papeis']} papéis — e sem usar modelo de "
      f"sentimento nenhum."),
     ("3 · Um resultado nulo robusto",
      "estabelecido em 10 dos papéis mais líquidos do Ibovespa, com correção para múltiplas "
      "comparações e desenho pareado — padrão de rigor que boa parte da literatura não aplica."),
     ("4 · A frequência vale mais que a sofisticação",
      "reancorar a previsão todo dia vale +90% a +94% de R²-OS; trocar de modelo, muito menos. É "
      "um critério prático para decidir onde investir esforço computacional."),
     ("5 · A comparação papel a papel",
      "a dissociação se reproduz, mas a concentração na cauda é heterogênea — o que qualifica a "
      "validade externa de estudos de ativo único.")],
    depois_de="Limitações — declaradas por nós", sz_label=15, sz_desc=13, space=8)

N.novo_conteudo(
    "Mensagem central",
    [("Em uma frase",
      "para a PETR4 e para os dez maiores papéis do Ibovespa, a notícia financeira — inclusive "
      "aquela que a lei obriga a divulgar — informa o TAMANHO do movimento, e não a sua DIREÇÃO."),
     ("O que foi confirmado",
      f"a volatilidade e o volume sobem de forma inequívoca após um Fato Relevante "
      f"({pc(VC['exc_fr_pct'], 1, True)} e {pc(QC['exc_fr_pct'], 1, True)}), e o efeito "
      f"concentra-se na cauda."),
     ("O que foi refutado",
      "que o tom do texto permita prever se o pregão seguinte fecha em alta ou em baixa. Testado "
      "em 132 configurações; nenhuma sobrevive à correção por múltiplas comparações."),
     ("Por que as duas metades importam",
      "a primeira sustenta a tese; a segunda delimita o seu alcance. Uma dissertação que "
      "afirmasse apenas a primeira seria mais vendável e menos verdadeira."),
     ("O que isso deixa para quem vier depois",
      "o caminho não é um modelo mais elaborado sobre a mesma base: é base maior, granularidade "
      "intradiária e representação do texto por embeddings em vez de um escalar.")],
    depois_de="Contribuições consolidadas", sz_label=15, sz_desc=14, space=10)

# ============================================================================
#  8) CRONOGRAMA
# ============================================================================
_M = ["nov/26", "dez/26", "jan/27", "fev/27", "mar/27"]
_etapas = [
    ("1 · Experimentos e coleta de dados", [1, 0, 0, 0, 0]),
    ("2 · Redação dos resultados (Cap. 4)", [1, 1, 0, 0, 0]),
    ("3 · Redação das conclusões (Cap. 5)", [0, 1, 1, 0, 0]),
    ("4 · Correção do backtest econômico", [1, 1, 0, 0, 0]),
    ("5 · Revisão dos apontamentos da qualificação", [0, 1, 1, 1, 0]),
    ("6 · Artigos — redação, revisão e submissão", [1, 1, 1, 1, 0]),
    ("7 · Revisão geral e formatação ABNT", [0, 0, 1, 1, 0]),
    ("8 · Entrega à comissão e agendamento", [0, 0, 0, 1, 0]),
    ("9 · DEFESA DA DISSERTAÇÃO", [0, 0, 0, 0, 1]),
]
N.add_tabela(
    "Cronograma até a defesa",
    "os experimentos foram ENCERRADOS por decisão dos orientadores: o esforço restante é de "
    "redação, revisão e defesa.",
    ["Etapa"] + _M,
    [[nome] + [("■" if m else "") for m in meses] for nome, meses in _etapas],
    depois_de="Cronograma de Execução",
    esc="META",
    larguras=[5.3, 1.2, 1.2, 1.2, 1.2, 1.2], sz=12, alt_tab=4.0, top_tab=2.7,
    destaque={9})

N.novo_conteudo(
    "Defesa prevista: março de 2027",
    [("A decisão dos orientadores",
      "a fase de experimentos e de coleta está encerrada. O que a pesquisa tinha a medir está "
      "medido."),
     ("O que já está escrito",
      "os Capítulos 1 a 3 estão consolidados; o Capítulo 4 tem as seções dos experimentos "
      "geradas a partir dos resultados reais, incluindo Prophet, dias com evento e retorno "
      "anormal."),
     ("O que falta escrever",
      "o fechamento do Capítulo 4 e o Capítulo 5 de conclusões — exatamente o conteúdo "
      "apresentado nesta sessão."),
     ("Pendência técnica declarada",
      "o backtest econômico do Capítulo 4 precisa ser recalculado; o código já está corrigido e "
      "falta executá-lo na máquina que tem o corpus completo."),
     ("A data", "DEFESA EM MARÇO DE 2027, com entrega à comissão em fevereiro.")],
    depois_de="Cronograma até a defesa", sz_label=16, sz_desc=14, space=11)

# ============================================================================
#  9) LIMPEZA — fica só o que é novo, mais os divisores de seção
# ============================================================================
MANTER = [
    "O que a pesquisa fez depois do seminário de julho de 2026",
    "Estrutura da Apresentação",
    "Introdução",
    "Onde parávamos em julho",
    "As quatro frentes abertas depois de julho",
    "A pergunta, separada em duas",
    "Fundamentação Teórica",
    "Os cinco conceitos que entraram",
    "Retorno anormal: os betas estimados",
    "Bonferroni: por que 132 testes mudam a régua",
    "Trabalhos Relacionados",
    "Onde a nossa evidência se situa",
    "Método da Pesquisa",
    "A nova fonte: divulgações obrigatórias à CVM",
    "O desenho: apenas o que foi divulgado após o fechamento",
    "De um ativo para dez",
    "A janela de teste, e por que começa onde começa",
    "A medição do alvo: também sobre o retorno anormal",
    "Resultados",
    "O estudo de evento: direção e magnitude",
    "A leitura do estudo de evento",
    "A lei acerta: Fato Relevante × Comunicado ao Mercado",
    "O mesmo efeito, em unidades do mercado",
    "O efeito de cauda: a mediana desmente a média",
    "O que o efeito de cauda explica",
    "Quanto cada tipo de véspera move a PETR4",
    "Nenhum sinal isolado funciona — só a conjunção",
    "O estudo de evento, papel a papel",
    "A concentração na cauda é heterogênea — e a PETR4 é o extremo",
    "O que a comparação papel a papel revela",
    "Direção: o melhor modelo contra o palpite fixo",
    "Sessenta testes, e o que sobra depois da correção",
    "Volatilidade: GARCH × Prophet, dez a zero",
    "O que 88,3% significam, em erro de verdade",
    "Por que o Prophet falha — e por que isso FORTALECE o método",
    "A pergunta da dissertação: o FinBERT acrescenta?",
    "O teste que responde de verdade: McNemar pareado",
    "“Melhorou em 5 de 10” é o que uma moeda produz",
    "Trocar o alvo para retorno anormal inverte o sinal",
    "O que isso dá em dinheiro, por investidor",
    # os dois slides da PETR4 precisam constar aqui: a lista MANTER e uma lista
    # branca, e tudo o que nao esta nela e apagado no fim do script.
    "PETR4 em foco: o ativo da dissertação, bloco a bloco",
    "PETR4 em foco: o ativo central ao lado do agregado",
    "Conclusões",
    "Resposta a cada pergunta de pesquisa",
    "Veredito das hipóteses",
    "O gargalo: raridade do evento, não falta de engenho",
    "Limitações — declaradas por nós",
    "Contribuições consolidadas",
    "Mensagem central",
    "Cronograma de Execução",
    "Cronograma até a defesa",
    "Defesa prevista: março de 2027",
    "Obrigado.",
    "Fim",
]
titulos = [H.title_text(s).strip() for s in prs.slides]
faltando = [t for t in MANTER if t not in titulos]
if faltando:
    raise SystemExit("titulos da lista MANTER ausentes do deck:\n  " + "\n  ".join(faltando))
for i in range(len(titulos) - 1, -1, -1):
    if titulos[i] not in MANTER:
        H.delete_slide(prs, i)

# O deck de julho tinha DOIS slides intitulados "Trabalhos Relacionados": o
# divisor de secao e um de conteudo com a tabela comparativa da RSL. A lista
# MANTER casa por titulo e preservou os dois. Fica so o primeiro, o divisor.
while [H.title_text(s).strip() for s in prs.slides].count("Trabalhos Relacionados") > 1:
    ts = [H.title_text(s).strip() for s in prs.slides]
    H.delete_slide(prs, len(ts) - 1 - ts[::-1].index("Trabalhos Relacionados"))

prs.save(str(OUT))
print(f"gerado: {OUT.name} — {len(prs.slides._sldIdLst)} slides")
for i, s in enumerate(prs.slides, 1):
    print(f"  {i:3} {H.title_text(s)[:66]}")
