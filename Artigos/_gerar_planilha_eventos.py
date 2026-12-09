# -*- coding: utf-8 -*-
# ==============================================================================
#   EVENTOS QUALIS A1-A4 COM CHAMADA ABERTA — levantamento de 07/12/2026
#
#   Pedido dos orientadores: a partir do Qualis Eventos 2025 da área de
#   Computação (CAPES), encontrar eventos de estrato A4 a A1 que (a) ainda
#   aceitam submissão e (b) acontecem depois de dezembro de 2026.
#
#   MÉTODO, e o que ele NÃO é:
#
#   O Anexo B do relatório da CAPES tem 781 eventos, dos quais 501 entre A1 e
#   A4. Conferir os 501 um a um não é viável nem útil. O recorte foi pela
#   aderência ao tema da dissertação — processamento de linguagem natural,
#   análise de sentimento, aprendizado de máquina, mineração de dados,
#   sistemas de informação e os eventos brasileiros da SBC.
#
#   NENHUMA DATA FOI ESTIMADA. Cada prazo desta planilha foi lido na chamada
#   do evento, e a coluna "Fonte" traz o endereço de onde saiu. O que não pôde
#   ser confirmado está na aba "A confirmar", sem data inventada.
#
#   Saída: Artigos/Eventos_Qualis_A1-A4_chamadas_abertas.xlsx
# ==============================================================================
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

AQUI = Path(__file__).resolve().parent
SAIDA = AQUI / "Eventos_Qualis_A1-A4_chamadas_abertas.xlsx"
HOJE = date(2026, 12, 7)

AZUL, CAB = "1F3864", "D9E2F3"
VERDE, AMAR, VERM, CINZA = "C6EFCE", "FFEB9C", "FFC7CE", "F2F2F2"
B = Border(*[Side(style="thin", color="BFBFBF")] * 4)

APRES = {'ICEIS': ('Presencial', 'Apresentação obrigatória. O site oficial só descreve sessão oral e pôster presenciais; há indicação de terceiros de que o INSTICC admite remoto em caráter excepcional. CONFIRMAR com a organização.'), 'IJCAI': ('PRESENCIAL — sem remoto', 'Ao menos um autor deve apresentar presencialmente em Kyoto ou Hengqin. Artigo não apresentado é EXCLUÍDO dos anais, salvo circunstância excepcional aprovada antes pelo comitê.'), 'ACL': ('Híbrido — a confirmar', 'Conferência presencial em Kyoto, com indicação de opção virtual. A política de 2027 ainda não está publicada no site oficial.'), 'SBRC': ('PRESENCIAL', 'Formato presencial declarado. Exige inscrição de ao menos um autor E apresentação oral no evento.'), 'WASSA': ('Híbrido — remoto permitido', 'É workshop do COLING, e os workshops têm opção virtual para quem não puder viajar. Ao menos um autor precisa se inscrever, inclusive quem apresenta online.'), 'FLAIRS-40': ('PRESENCIAL — sem remoto', 'Apresentação física obrigatória; o site declara que apresentação remota NÃO é suportada. Uma inscrição cobre até dois artigos.'), 'SBSI': ('PRESENCIAL — sem remoto', 'O regulamento diz expressamente que o SBSI é presencial e NÃO haverá apresentação online. Exige inscrição paga e taxa de publicação por artigo.'), 'IJCNN': ('PRESENCIAL', 'O autor deve comparecer e apresentar. Sem inscrição e pagamento concluídos, o artigo não é publicado.'), 'ECML PKDD': ('PRESENCIAL — sem remoto', 'Pela política de 2026: apresentação remota, gravada ou por procuração NÃO é permitida. A de 2027 ainda não saiu, mas o padrão é este.'), 'DATA': ('Presencial', 'Mesma estrutura do ICEIS (INSTICC). Apresentação obrigatória; remoto em caráter excepcional, a confirmar.'), 'RANLP': ('PRESENCIAL', 'Ao menos um autor deve se inscrever e apresentar em Varna. Não há opção remota documentada.'), 'ICDM': ('PRESENCIAL', 'Política IEEE: artigo não apresentado é marcado como no-show e REMOVIDO do IEEE Xplore.'), 'ICTAI': ('PRESENCIAL — a confirmar', 'Evento IEEE; espera-se a mesma política de no-show. Sede ainda não anunciada.')}

# ──────────────────────────────────────────────────────────────────────────────
#   Chamadas abertas — ordenadas pelo prazo
#   [sigla, nome, estrato, prazo, data do evento, local, aderência, fonte]
# ──────────────────────────────────────────────────────────────────────────────
ABERTOS = [
    ["ICEIS", "International Conference on Enterprise Information Systems",
     "A3", "21/12/2026  (regular e position papers)", "20 a 22/04/2027",
     "Roma, Itália", "Média",
     "iceis.scitevents.org"],

    ["IJCAI", "International Joint Conference on Artificial Intelligence",
     "A1", "04/01/2027 resumo · 11/01/2027 artigo", "07 a 13/08/2027",
     "Kyoto, Japão", "Média-alta",
     "2027.ijcai.org/ijcai-2027-call-for-papers-main-track"],

    ["ACL", "Annual Meeting of the Association for Computational Linguistics",
     "A1", "04/01/2027  (ciclo ARR de janeiro)", "17 a 22/08/2027",
     "Kyoto, Japão", "Alta",
     "linguistlist.org/issues/37/3233"],

    ["SBRC", "Simpósio Brasileiro de Redes de Computadores e Sistemas Distribuídos",
     "A4", "11/01/2027 registro · 18/01/2027 artigo", "17 a 21/05/2027",
     "Foz do Iguaçu, PR", "Baixa",
     "sbrc.sbc.org.br/2027/index.php/trilha-principal"],

    ["WASSA", "Workshop on Computational Approaches to Subjectivity, "
     "Sentiment and Social Media Analysis", "A4",
     "19/01/2027 direta · 02/02/2027 via ARR", "09 a 14/05/2027",
     "Macau, China", "ALTÍSSIMA",
     "workshop-wassa.github.io/2027/dates"],

    ["FLAIRS-40", "International Florida Artificial Intelligence Research "
     "Society Conference", "A4", "22/01/2027 resumo · 01/02/2027 artigo",
     "24 a 27/05/2027", "St. Pete Beach, Flórida, EUA", "Média",
     "flairs-40.info/important-dates"],

    ["SBSI", "Simpósio Brasileiro de Sistemas de Informação — Concurso de "
     "Teses, Dissertações e TCCs", "A4", "29/01/2027", "17 a 20/05/2027",
     "Campo Grande, MS", "Média  (é concurso, não artigo)",
     "sbsi.sbc.org.br/2027"],

    ["IJCNN", "International Joint Conference on Neural Networks",
     "A1", "31/01/2027", "14 a 18/06/2027",
     "Cidade do Cabo, África do Sul", "Alta",
     "ijcnn.org/2027"],

    ["ECML PKDD", "European Conference on Machine Learning and Principles and "
     "Practice of Knowledge Discovery in Databases — trilha de periódico",
     "A1", "31/01/2027  (journal track)", "30/08 a 03/09/2027",
     "Eindhoven, Holanda", "Alta",
     "ecmlpkdd.org/2027/submissions-journal-track"],

    ["DATA", "International Conference on Data Science, Technology and Applications",
     "A1", "16/02/2027 regular · 25/03/2027 position", "19 a 21/07/2027",
     "Roma, Itália", "Alta",
     "data.scitevents.org"],

    ["SBSI", "Simpósio Brasileiro de Sistemas de Informação — trilha Novas "
     "Ideias e Resultados Emergentes", "A4", "18/02/2027", "17 a 20/05/2027",
     "Campo Grande, MS", "Média",
     "sbsi.sbc.org.br/2027"],

    ["RANLP", "International Conference on Recent Advances in Natural "
     "Language Processing", "A2",
     "25/03/2027 ciclo 1 · 25/05/2027 ciclo 2", "06 a 08/09/2027",
     "Varna, Bulgária", "Alta",
     "aclweb.org/portal/content/recent-advances-natural-language-processing-8"],

    ["ICDM", "IEEE International Conference on Data Mining",
     "A1", "06/06/2027", "15 a 18/11/2027",
     "Brisbane, Austrália", "Alta",
     "wikicfp.com/cfp/servlet/event.showcfp?eventid=203482"],

    ["ICTAI", "IEEE International Conference on Tools with Artificial Intelligence",
     "A2", "22/07/2027", "02 a 04/11/2027",
     "A definir pela organização", "Alta",
     "confjournal.fyi/venue/ictai.html"],
]

# ──────────────────────────────────────────────────────────────────────────────
#   Anunciados, mas sem prazo publicado — NÃO preencher no chute
# ──────────────────────────────────────────────────────────────────────────────
A_CONFIRMAR = [
    ["KDD", "ACM SIGKDD Conference on Knowledge Discovery and Data Mining",
     "A1", "2º ciclo previsto para fevereiro de 2027", "01 a 05/08/2027",
     "San Jose, Califórnia, EUA",
     "O 1º ciclo fechou em julho de 2026. O site oficial ainda não publicou "
     "as datas do 2º ciclo.", "kdd2027.kdd.org/research-track-call-for-papers"],

    ["ECML PKDD", "European Conference on ML and PKDD — trilha principal",
     "A1", "não publicado", "30/08 a 03/09/2027", "Eindhoven, Holanda",
     "Só a trilha de periódico tem data. A trilha principal costuma fechar "
     "em abril.", "ecmlpkdd.org/2027"],

    ["CIKM", "ACM International Conference on Information and Knowledge Management",
     "A1", "não publicado", "25 a 29/10/2027", "Sydney, Austrália",
     "Nos últimos três anos o prazo caiu na segunda quinzena de maio.",
     "beri.net/events/cikm-2027"],

    ["DSAA", "IEEE International Conference on Data Science and Advanced Analytics",
     "A2", "não publicado", "outubro de 2027  (data não fechada)",
     "não anunciado",
     "A edição de 2026 fechou em 30/05. A sede de 2027 costuma sair depois "
     "do evento do ano corrente.", "dsaa.co"],

    ["DEXA", "International Conference on Database and Expert Systems Applications",
     "A3", "não publicado", "11 a 13/08/2027", "não anunciado",
     "Datas do evento já circulam; sede e prazo ainda não.", "dexa.org"],

    ["BRACIS / ENIAC", "Brazilian Conference on Intelligent Systems / Encontro "
     "Nacional de Inteligência Artificial e Computacional", "A3 / A4",
     "não publicado", "outubro de 2027  (junto com o SBBD)",
     "Porto Alegre, RS",
     "Confirmado que será em Porto Alegre e conjunto com o SBBD. A chamada "
     "costuma abrir entre março e abril.",
     "sbc.org.br/bracis-brazilian-conference-on-intelligent-systems"],

    ["SBBD", "Simpósio Brasileiro de Banco de Dados", "A4", "não publicado",
     "20 a 23/10/2027", "Porto Alegre, RS",
     "42ª edição, conjunta com o BRACIS. Chamada ainda não aberta.",
     "sbbd.org.br"],

    ["SEMISH", "Seminário Integrado de Software e Hardware  (dentro do CSBC)",
     "A4", "não publicado", "01 a 05/08/2027", "Manaus, AM",
     "O CSBC 2027 está confirmado no Centro de Convenções Vasco Vasques. "
     "As chamadas dos eventos-base saem depois.", "csbc.sbc.org.br/2027"],

    ["WebMedia", "Simpósio Brasileiro de Sistemas Multimídia e Web", "A3",
     "não publicado", "não anunciado", "não anunciado",
     "A edição de 2026 foi em Lavras, com prazo em junho. A de 2027 não "
     "tem página.", "sbc.org.br/webmedia-simposio-brasileiro-de-sistemas-multimidia-e-web"],

    ["HICSS-61", "Hawaii International Conference on System Sciences", "A1",
     "não publicado", "janeiro de 2028", "Oahu, Havaí, EUA",
     "A edição 60 é em janeiro de 2027 e já fechou. A 61 tem sede definida "
     "e prazo não.", "hicss.hawaii.edu"],
]

# ──────────────────────────────────────────────────────────────────────────────
#   Checados e fechados — para não repetir o trabalho
# ──────────────────────────────────────────────────────────────────────────────
FECHADOS = [
    ["AAAI", "AAAI Conference on Artificial Intelligence", "A1",
     "fechou em 28/07/2026", "16 a 23/02/2027", "Montreal, Canadá",
     "Prazo encerrado há mais de quatro meses."],

    ["NAACL", "Annual Conference of the Nations of the Americas Chapter of "
     "the ACL", "A1", "ARR fechou em 12/10/2026", "01 a 05/06/2027",
     "San Francisco, EUA",
     "ATENÇÃO: resta o prazo de commitment em 23/12/2026, mas ele só vale "
     "para artigo que JÁ passou pela revisão do ARR. Não serve para "
     "trabalho novo."],

    ["COLING", "International Conference on Computational Linguistics", "A1",
     "ARR fechou em 12/10/2026", "09 a 14/05/2027", "Macau, China",
     "Mesma situação do NAACL: só commitment, em 23/12/2026. O caminho "
     "para este evento é o workshop WASSA, que aceita submissão direta."],

    ["PAKDD", "Pacific-Asia Conference on Knowledge Discovery and Data Mining",
     "A2", "fechou em novembro de 2026", "29/06 a 02/07/2027",
     "Wellington, Nova Zelândia", "Prazo encerrado."],

    ["ICAART", "International Conference on Agents and Artificial Intelligence",
     "A3", "fechou em 13/11/2026", "23 a 25/02/2027", "Valletta, Malta",
     "Tanto regular quanto position paper já fecharam."],

    ["PROPOR", "International Conference on Computational Processing of the "
     "Portuguese Language", "A4", "edição de 2026 já ocorreu",
     "13 a 16/04/2026  (já aconteceu)", "Salvador, BA",
     "É BIENAL. A próxima edição é em 2028 — vale acompanhar, porque é o "
     "evento de língua portuguesa mais aderente ao trabalho."],

    ["SBSI", "Simpósio Brasileiro de Sistemas de Informação — trilha principal",
     "A4", "fechou em 30/09/2026", "17 a 20/05/2027", "Campo Grande, MS",
     "A trilha principal fechou, mas outras duas seguem abertas — ver a "
     "primeira aba."],
]


# ──────────────────────────────────────────────────────────────────────────────
#   As sete propostas — títulos lidos de Artigos/propostas de artigos/_temas.py
#   e situação conforme continuidade/00_RETOMAR_AQUI.md, seção 4
# ──────────────────────────────────────────────────────────────────────────────
PROPOSTAS = [
    ["1", "A hora de entrega determina o pregão de reação: evidência de "
     "divulgações obrigatórias brasileiras", "ESCRITO",
     "DATA (16/02)  ·  ICEIS (21/12)  ·  SBSI Novas Ideias (18/02)",
     "É o único já escrito, e o de contribuição de método mais nítida — a "
     "recuperação da hora oficial de 20.419 protocolos. Cabe em evento de "
     "sistemas de informação e de ciência de dados. LEMBRAR do pedido do "
     "orientador de 25/11/2026: a contribuição de método fica, a promessa de "
     "produto sai."],

    ["2", "Magnitude sem direção: heterogeneidade da reação a fatos relevantes "
     "entre os maiores papéis do Ibovespa", "MEDIDO — pedido pelos orientadores",
     "DATA (16/02)  ·  ICEIS (21/12)  ·  ICDM (06/06)",
     "Foi pedido pelos orientadores, o que o coloca à frente na fila. Carrega "
     "a correção do p99: o maior é o da BBDC4 (11,62 contra 10,11); a PETR4 "
     "lidera na razão p99÷mediana, com 11,76."],

    ["3", "A presunção legal de relevância tem conteúdo informacional? Fato "
     "Relevante e Comunicado ao Mercado sob teste", "MEDIDO — há rascunho",
     "ICEIS (21/12)  ·  DATA (16/02)  ·  SBSI Novas Ideias (18/02)",
     "Tema regulatório com teste empírico. Encaixa melhor em sistemas de "
     "informação que em PLN, porque a pergunta é sobre a norma e não sobre o "
     "texto."],

    ["4", "O sentimento de divulgações obrigatórias acrescenta poder preditivo "
     "à direção diária? Evidência de dez ativos brasileiros",
     "MEDIDO — há rascunho",
     "WASSA (19/01)  ·  RANLP (25/03)  ·  DATA (16/02)",
     "Resultado nulo estabelecido com rigor, e isso tem público próprio em "
     "PLN. O WASSA é o lugar natural: workshop de análise de sentimento, e é "
     "o único da lista com apresentação remota confirmada."],

    ["5", "Limites de aplicabilidade de um classificador de sentimento "
     "financeiro em português: auditoria contra pareceres profissionais",
     "PRELIMINAR — BLOQUEADO",
     "WASSA (19/01)  ·  RANLP ciclo 2 (25/05)",
     "Tematicamente é o que melhor casa com o WASSA. MAS o kappa de 0,0749 "
     "está marcado como preliminar no próprio resultado.json até a auditoria "
     "manual dos 224 pareceres — cerca de 2 h de trabalho. Sem isso, não "
     "atende ao critério de resultado finalizado."],

    ["6", "Quatro armadilhas de medição em estudos de evento com dados "
     "textuais, e quanto cada uma custa", "MEDIDO — menor custo de escrita",
     "DATA (16/02)  ·  SBSI Novas Ideias (18/02)  ·  ICEIS (21/12)",
     "É nota de pesquisa: formato curto, e cada armadilha foi de fato cometida "
     "e corrigida nesta pesquisa, o que dá autoridade ao texto. É o de menor "
     "custo para fechar dentro de um prazo apertado."],

    ["7", "Frequência de reancoragem supera escolha de modelo na previsão de "
     "volatilidade diária", "MEDIDO — ainda não proposto aos orientadores",
     "ECML PKDD journal (31/01)  ·  DATA (16/02)  ·  ICDM (06/06)  ·  "
     "ICTAI (22/07)",
     "O dossiê o chama de achado mais inesperado. É o mais técnico dos sete e "
     "o que melhor conversa com público de aprendizado de máquina. Vale levar "
     "à conversa antes de escolher o destino."],
]


def cria():
    wb = Workbook()

    def tit(ws, txt, n, sub=None):
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=n)
        c = ws.cell(row=1, column=1, value=txt)
        c.font = Font(bold=True, size=13, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=AZUL)
        c.alignment = Alignment(horizontal="center", vertical="center")
        ws.row_dimensions[1].height = 26
        if sub:
            ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=n)
            c = ws.cell(row=2, column=1, value=sub)
            c.font = Font(italic=True, size=9, color="404040")
            c.alignment = Alignment(horizontal="center", vertical="center",
                                    wrap_text=True)
            ws.row_dimensions[2].height = 30

    def cab(ws, cols, r):
        for j, (nome, larg) in enumerate(cols, start=1):
            c = ws.cell(row=r, column=j, value=nome)
            c.font = Font(bold=True, size=10, color=AZUL)
            c.fill = PatternFill("solid", fgColor=CAB)
            c.alignment = Alignment(horizontal="center", vertical="center",
                                    wrap_text=True)
            c.border = B
            ws.column_dimensions[get_column_letter(j)].width = larg
        ws.row_dimensions[r].height = 34

    def lin(ws, r, vals, cor=None, neg=False, alt=34):
        for j, v in enumerate(vals, start=1):
            c = ws.cell(row=r, column=j, value=v)
            c.alignment = Alignment(vertical="center", wrap_text=True)
            c.border = B
            c.font = Font(size=10, bold=neg)
            if cor:
                c.fill = PatternFill("solid", fgColor=cor)
        ws.row_dimensions[r].height = alt



    # ── aba: o filtro da defesa de março ─────────────────────────────────────
    ws = wb.create_sheet("Aceite ate a defesa", 0)
    tit(ws, "O QUE ENTREGA ACEITE ANTES DA DEFESA DE MARÇO DE 2027", 7,
        sub="Restrição informada pelo autor em 07/12/2026: o título depende de "
            "artigo ACEITO até a defesa. Submeter não basta — o que decide é a "
            "data de NOTIFICAÇÃO, e ela elimina a maior parte da lista.")
    r = 4

    def faixa(txt, cor, desc):
        nonlocal r
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
        c = ws.cell(row=r, column=1, value=txt)
        c.font = Font(bold=True, size=11, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=cor)
        c.alignment = Alignment(vertical="center", indent=1)
        ws.row_dimensions[r].height = 24
        r += 1
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=7)
        c = ws.cell(row=r, column=1, value=desc)
        c.font = Font(italic=True, size=9.5, color="404040")
        c.alignment = Alignment(wrap_text=True, vertical="center", indent=1)
        ws.row_dimensions[r].height = 30
        r += 1

    def cabd():
        nonlocal r
        cab(ws, [("Evento", 26), ("Estrato", 8), ("Submeter até", 16),
                 ("ACEITE SAI EM", 16), ("Dias p/ escrever", 14),
                 ("Apresentação", 22), ("Observação", 58)], r)
        r += 1

    faixa("ENTREGA O ACEITE A TEMPO  —  notificação confirmada antes de março",
          "1B7A5A",
          "Estes três são os únicos cuja data de aceite está publicada e cai "
          "antes de março de 2027.")
    cabd()
    SIM = [
        ["SBSI — Indústria e Inovação", "A4", "11/12/2026", "22/02/2027",
         "4 dias", "Presencial, Campo Grande",
         "PRAZO EM 4 DIAS. É trilha de indústria e inovação, não de pesquisa "
         "acadêmica — verificar se alguma das sete propostas se enquadra no "
         "formato antes de correr.", AMAR],
        ["ICEIS — 2ª fase", "A3", "21/12/2026", "15/02/2027",
         "14 dias", "Remoto a confirmar",
         "A 1ª fase já expirou em 01/12. Esta 2ª fase aceita regular e "
         "position paper. ATENÇÃO: câmera-ready E inscrição paga até "
         "01/03/2027 — o aceite sozinho não fecha a publicação.", VERDE],
        ["WASSA", "A4", "19/01/2027", "10/02/2027",
         "43 dias", "REMOTO CONFIRMADO",
         "É o único que reúne tudo: aceite em 10/02, remoto confirmado, tema "
         "de análise de sentimento, e 43 dias para escrever. Duas das sete "
         "propostas (4 e 5) já cabem nele.", VERDE],
    ]
    for e in SIM:
        lin(ws, r, e[:7], e[7], e[7] == VERDE, alt=58)
        r += 1
    r += 1

    faixa("DEPENDE DA DATA EXATA DA SUA DEFESA", "C8853A",
          "A notificação cai dentro de março. Se a defesa for no fim do mês, "
          "entram; se for no começo, não.")
    cabd()
    TALVEZ = [
        ["ICEIS — workshops", "A3", "16/02/2027", "02/03/2027", "71 dias",
         "Remoto a confirmar",
         "Workshops e sessões especiais do ICEIS. Aceite em 02/03 — só serve "
         "se a defesa for depois disso."],
        ["FLAIRS-40", "A4", "01/02/2027", "09/03/2027", "56 dias",
         "Presencial, sem remoto",
         "Resumo obrigatório antes, em 22/01. Apresentação remota NÃO é "
         "suportada — mesmo aceito, exigiria viagem à Flórida."],
        ["SBRC", "A4", "18/01/2027", "15/03/2027", "42 dias",
         "Presencial, Foz do Iguaçu",
         "Registro em 11/01 e artigo em 18/01. Tema de redes — aderência "
         "baixa à dissertação."],
        ["IJCNN", "A1", "31/01/2027", "15/03/2027", "55 dias",
         "Presencial, Cidade do Cabo",
         "É A1 e o tema casa bem. Mas sem remoto e com viagem à África do "
         "Sul."],
        ["SBSI — Novas Ideias", "A4", "18/02/2027", "22/02/2027  (?)",
         "73 dias", "Presencial, sem remoto",
         "A data de aceite divulgada é 22/02, quatro dias depois da "
         "submissão — o que é implausível para revisão por pares. PRECISA "
         "SER CONFIRMADA com a organização antes de contar com ela."],
    ]
    for e in TALVEZ:
        lin(ws, r, e, AMAR, alt=56)
        r += 1
    r += 1

    faixa("NÃO ENTREGA A TEMPO  —  aceite sai depois de março", "6B7784",
          "Continuam valendo como destino para DEPOIS da defesa, mas não "
          "servem para o título.")
    cabd()
    NAO = [
        ["DATA — 1ª fase", "A1", "16/02/2027", "09/04/2027", "—",
         "Remoto a confirmar", "Aceite um mês depois da defesa."],
        ["DATA — 2ª fase", "A1", "25/03/2027", "17/05/2027", "—",
         "Remoto a confirmar", "Mais distante ainda."],
        ["IJCAI", "A1", "11/01/2027", "21/04/2027", "—",
         "Presencial, sem remoto", "Aceite só em abril."],
        ["ACL", "A1", "04/01/2027  (ARR)", "depois de março", "—",
         "Híbrido a confirmar",
         "O ciclo ARR de janeiro devolve revisões, e o aceite do ACL vem "
         "depois do commitment. Não fecha antes da defesa."],
        ["RANLP — ciclo 1", "A2", "25/03/2027", "01/05/2027", "—",
         "Presencial, Varna", "Nem o ciclo 1 alcança."],
        ["ICDM · ICTAI · ECML PKDD", "A1/A2", "junho a julho/2027",
         "muito depois", "—", "Presencial",
         "Calendário inteiro no segundo semestre."],
        ["SBBD + BRACIS + ENIAC + STIL", "A4/A3/A4/B1",
         "chamada não aberta", "—", "—", "a definir",
         "Abre entre março e abril. É o melhor encaixe temático e geográfico "
         "— mas para o ciclo seguinte, não para o título."],
    ]
    for e in NAO:
        lin(ws, r, e, CINZA, alt=46)
        r += 1
    r += 2

    for t in ["A LEITURA, EM TRÊS FRASES",
              "",
              "DE 14 EVENTOS COM CHAMADA ABERTA, APENAS 3 PUBLICAM O ACEITE "
              "ANTES DE MARÇO. O filtro não foi o estrato nem o tema —",
              "foi o calendário de revisão.",
              "",
              "O WASSA É O MELHOR DOS TRÊS, E COM FOLGA: aceite em 10/02, "
              "apresentação remota confirmada, tema de análise de",
              "sentimento, e 43 dias para escrever. Nenhum outro reúne as "
              "quatro coisas.",
              "",
              "O ICEIS É O SEGUNDO, E O MAIS URGENTE: 14 dias para submeter. "
              "Vale como segunda aposta — mas só depois de",
              "confirmar com a organização se aceita apresentação remota, e "
              "lembrando que exige inscrição paga até 01/03.",
              "",
              "",
              "DUAS COISAS QUE EU PRECISO SABER DE VOCÊ",
              "",
              "1. A DATA EXATA DA DEFESA. Ela decide se os cinco eventos da "
              "faixa do meio entram ou saem — em especial o IJCNN,",
              "   que é A1 e tem o tema certo.",
              "",
              "2. SE 'ACEITO' INCLUI WORKSHOP. O WASSA é workshop de uma "
              "conferência A1, e sai nos anais do COLING. Se o programa",
              "   exigir artigo em trilha principal, a conta muda inteira — e "
              "aí vale perguntar ao orientador antes de escrever."]:
        c = ws.cell(row=r, column=1, value=t)
        c.font = Font(size=10, bold=t.isupper() and len(t) > 12)
        r += 1

    # ── aba: ranking pela preferência declarada do autor ─────────────────────
    ws = wb.create_sheet("Pela sua preferencia", 0)
    tit(ws, "OS EVENTOS REORDENADOS PELA SUA PREFERÊNCIA", 6,
        sub="Preferência declarada em 07/12/2026: (1) sem apresentação; "
            "(2) apresentação remota; (3) presencial no Brasil; "
            "(4) viajar, só em último caso.")
    r = 4

    def nivel(txt, cor, desc):
        nonlocal r
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        c = ws.cell(row=r, column=1, value=txt)
        c.font = Font(bold=True, size=11, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor=cor)
        c.alignment = Alignment(horizontal="left", vertical="center",
                                indent=1)
        ws.row_dimensions[r].height = 24
        r += 1
        ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=6)
        c = ws.cell(row=r, column=1, value=desc)
        c.font = Font(italic=True, size=9.5, color="404040")
        c.alignment = Alignment(wrap_text=True, vertical="center", indent=1)
        ws.row_dimensions[r].height = 30
        r += 1

    def cabn():
        nonlocal r
        cab(ws, [("Sigla", 14), ("Estrato", 9), ("Prazo", 26),
                 ("Evento", 17), ("Local", 22),
                 ("Situação da apresentação", 56)], r)
        r += 1

    # ── nível 1 ──────────────────────────────────────────────────────────────
    nivel("NÍVEL 1 — SEM NECESSIDADE DE APRESENTAR", "7F1D1D",
          "Esta categoria está VAZIA. Nenhum dos 24 eventos publica sem "
          "apresentação, e o caminho de periódico foi descartado pelo "
          "orientador em 07/12/2026.")
    for t in ["NENHUM EVENTO SE ENQUADRA, E A RAZÃO É ESTRUTURAL.",
              "",
              "Em computação, a apresentação é a contrapartida da publicação "
              "nos anais — é assim que o modelo de conferência funciona.",
              "Nos 14 eventos com chamada aberta, os 14 exigem que ao menos um "
              "autor se inscreva e apresente.",
              "Em vários a sanção é explícita: o IJCAI exclui dos anais o "
              "artigo não apresentado; o ICDM segue a política IEEE de",
              "marcar como no-show e remover o trabalho do IEEE Xplore.",
              "",
              "A ÚNICA ALTERNATIVA SEM APRESENTAÇÃO SERIA PERIÓDICO — E ELA "
              "FOI DESCARTADA.",
              "",
              "Artigo de revista não exige apresentação. Mas o orientador "
              "descartou esse caminho em 07/12/2026, pelo tempo que leva",
              "até sair o resultado — o ciclo de revisão de periódico é de "
              "meses, com frequência mais de um ano, e não cabe no",
              "calendário de quem defende em março de 2027.",
              "",
              "Fica o registro para que a decisão não precise ser rediscutida: "
              "Machine Learning e Data Mining and Knowledge Discovery,",
              "citadas numa versão anterior desta planilha, são REVISTAS da "
              "Springer — não eventos. Estão fora.",
              "",
              "PORTANTO: A ESCOLHA ESTÁ ENTRE O NÍVEL 2 E O NÍVEL 3.",
              "",
              "Não há caminho que dispense a apresentação. O que resta decidir "
              "é se ela será remota ou presencial no Brasil."]:
        c = ws.cell(row=r, column=1, value=t)
        c.font = Font(size=10, bold=t.isupper() and len(t) > 12,
                      color="9C0006" if t.isupper() and len(t) > 12 else "000000")
        r += 1
    r += 1

    # ── nível 2 ──────────────────────────────────────────────────────────────
    nivel("NÍVEL 2 — APRESENTAÇÃO REMOTA", "1B7A5A",
          "O melhor que existe entre conferências. Um está confirmado; três "
          "dependem de uma pergunta à organização.")
    cabn()
    N2 = [
        ["WASSA", "A4", "19/01/2027 direta · 02/02 via ARR", "09–14/05/2027",
         "Macau, China",
         "REMOTO CONFIRMADO. É workshop do COLING, e os workshops têm opção "
         "virtual declarada para quem não puder viajar. Exige inscrição paga "
         "de ao menos um autor. É o ÚNICO confirmado da lista.", VERDE],
        ["ACL", "A1", "04/01/2027  (ciclo ARR de janeiro)", "17–22/08/2027",
         "Kyoto, Japão",
         "A confirmar. Há indicação de opção virtual, mas a política de 2027 "
         "não foi publicada. Vale perguntar — é A1.", AMAR],
        ["ICEIS", "A3", "21/12/2026", "20–22/04/2027", "Roma, Itália",
         "A confirmar. O site oficial só descreve sessão presencial; há "
         "indicação de terceiros de que o INSTICC admite remoto em caráter "
         "excepcional. É o prazo mais próximo de todos.", AMAR],
        ["DATA", "A1", "16/02/2027 regular · 25/03 position", "19–21/07/2027",
         "Roma, Itália",
         "A confirmar, mesma situação do ICEIS (mesma organizadora). "
         "É A1 e tem duas janelas de submissão.", AMAR],
    ]
    for e in N2:
        lin(ws, r, e[:6], e[6], e[6] == VERDE, alt=58)
        r += 1
    r += 1

    # ── nível 3 ──────────────────────────────────────────────────────────────
    nivel("NÍVEL 3 — PRESENCIAL, MAS NO BRASIL", "1F3864",
          "Você disse que aceita. Viagem doméstica, custo muito menor, e em "
          "português.")
    cabn()
    N3 = [
        ["SBRC", "A4", "11/01 registro · 18/01/2027 artigo", "17–21/05/2027",
         "Foz do Iguaçu, PR",
         "Presencial, com apresentação oral obrigatória. ATENÇÃO: o tema do "
         "evento é redes e sistemas distribuídos — aderência baixa à "
         "dissertação.", CINZA],
        ["SBSI", "A4", "29/01/2027  (concurso de dissertações)",
         "17–20/05/2027", "Campo Grande, MS",
         "Presencial, e o regulamento diz EXPRESSAMENTE que não haverá "
         "apresentação online. É concurso de dissertação, não artigo — "
         "formato diferente, e bem alinhado ao seu momento.", None],
        ["SBSI", "A4", "18/02/2027  (novas ideias)", "17–20/05/2027",
         "Campo Grande, MS",
         "Mesma regra: presencial, sem apresentação online. A trilha de novas "
         "ideias aceita resultado em andamento, o que encaixa com várias das "
         "sete propostas.", None],
        ["SBBD + BRACIS + ENIAC + STIL", "A4 / A3 / A4 / B1",
         "CHAMADA AINDA NÃO ABERTA", "20–23/10/2027", "Porto Alegre, RS",
         "QUATRO EVENTOS NO MESMO LUGAR, e um deles é o STIL, de tecnologia "
         "da linguagem humana em português — o mais aderente ao seu tema em "
         "todo o levantamento. Formato ainda não anunciado. É o que eu "
         "acompanharia de perto.", VERDE],
        ["SEMISH / CSBC", "A4", "CHAMADA AINDA NÃO ABERTA", "01–05/08/2027",
         "Manaus, AM",
         "O CSBC 2027 já está confirmado no Centro de Convenções Vasco "
         "Vasques. As chamadas dos eventos-base saem depois.", AMAR],
        ["WebMedia", "A3", "CHAMADA AINDA NÃO ABERTA", "não anunciado",
         "não anunciado",
         "Em 2026 foi em Lavras, com prazo em junho. Sem página para 2027.",
         AMAR],
        ["SBCAS", "A4", "CHAMADA AINDA NÃO ABERTA", "não anunciado",
         "não anunciado",
         "Em 2026 foi em Porto Alegre, em junho. Tema de saúde — aderência "
         "baixa.", AMAR],
    ]
    for e in N3:
        lin(ws, r, e[:6], e[6], e[6] == VERDE, alt=58)
        r += 1
    r += 1

    # ── nível 4 ──────────────────────────────────────────────────────────────
    nivel("NÍVEL 4 — PRESENCIAL NO EXTERIOR  (sua última opção)", "6B7784",
          "Todos exigem viagem internacional e apresentação presencial. "
          "Ficam listados para completude, não como recomendação.")
    cabn()
    N4 = [
        ["IJCAI", "A1", "04/01 resumo · 11/01/2027 artigo", "07–13/08/2027",
         "Kyoto, Japão",
         "Sem remoto. Artigo não apresentado é EXCLUÍDO dos anais."],
        ["FLAIRS-40", "A4", "22/01 resumo · 01/02/2027 artigo",
         "24–27/05/2027", "St. Pete Beach, EUA",
         "O site declara que apresentação remota NÃO é suportada."],
        ["IJCNN", "A1", "31/01/2027", "14–18/06/2027",
         "Cidade do Cabo, África do Sul",
         "Sem inscrição e pagamento concluídos, o artigo não é publicado."],
        ["ECML PKDD", "A1", "31/01/2027  (trilha de periódico)",
         "30/08–03/09/2027", "Eindhoven, Holanda",
         "ATENÇÃO: quem submete à trilha de periódico 'se compromete a "
         "apresentar na conferência'. Remoto, gravado ou por procuração não "
         "é permitido."],
        ["RANLP", "A2", "25/03 ciclo 1 · 25/05/2027 ciclo 2",
         "06–08/09/2027", "Varna, Bulgária",
         "Ao menos um autor deve se inscrever e apresentar em Varna. Sem "
         "opção remota documentada."],
        ["ICDM", "A1", "06/06/2027", "15–18/11/2027", "Brisbane, Austrália",
         "Política IEEE: no-show é REMOVIDO do IEEE Xplore."],
        ["ICTAI", "A2", "22/07/2027", "02–04/11/2027", "a definir",
         "Evento IEEE; espera-se a mesma política. Sede não anunciada."],
    ]
    for e in N4:
        lin(ws, r, e, CINZA, alt=48)
        r += 1
    r += 2

    for t in ["O QUE EU FARIA, NO SEU LUGAR",
              "",
              "DUAS COISAS ESTA SEMANA, PORQUE SÃO BARATAS E DESTRAVAM O RESTO:",
              "",
              "1. Mandar um e-mail ao INSTICC (ICEIS e DATA) e à organização do "
              "ACL perguntando se aceitam apresentação remota.",
              "   São três eventos, um e-mail cada, e a resposta decide se "
              "você tem quatro opções no nível 2 ou só uma.",
              "   O ICEIS fecha em 21/12 — essa pergunta é urgente.",
              "",
              "2. Submeter ao WASSA até 19/01. É o único com remoto "
              "confirmado, é o mais aderente ao tema entre os internacionais,",
              "   e duas das sete propostas (a 4 e a 5) já cabem nele.",
              "",
              "E UMA DECISÃO PARA A MENTORIA:",
              "",
              "O cluster de Porto Alegre (SBBD + BRACIS + ENIAC + STIL, "
              "outubro) é, de longe, o melhor encaixe para as suas condições:",
              "é no Brasil, reúne quatro eventos, e o STIL é de tecnologia da "
              "linguagem em português. A chamada não abriu — mas abre",
              "entre março e abril, o que dá tempo de sobra depois da defesa.",
              "",
              "PERIÓDICO ESTÁ FORA, por decisão do orientador em "
              "07/12/2026: o tempo até o resultado não cabe no calendário.",
              "Com isso, apresentar deixou de ser evitável — resta "
              "escolher entre remoto e presencial no Brasil."]:
        c = ws.cell(row=r, column=1, value=t)
        c.font = Font(size=10, bold=t.isupper() and len(t) > 12)
        r += 1

    # ── aba 1 ────────────────────────────────────────────────────────────────
    ws = wb["Sheet"] if "Sheet" in wb.sheetnames else wb.active
    ws.title = "Chamadas abertas"
    tit(ws, "EVENTOS QUALIS A1–A4 COM CHAMADA ABERTA", 9,
        sub=f"Levantamento de {HOJE.strftime('%d/%m/%Y')} · Qualis Eventos "
            "2025 (CAPES, quadriênio 2021–2024) · ordenado pelo prazo · "
            "nenhuma data estimada: cada prazo foi lido na chamada do evento")
    r = 4
    cab(ws, [("Sigla", 13), ("Nome do evento", 44), ("Estrato", 9),
             ("Data limite de submissão", 26), ("Data do evento", 17),
             ("Local", 22), ("Aderência ao tema", 15),
             ("Apresentação", 24), ("Fonte", 40)], r)
    r += 1
    for e in ABERTOS:
        top = e[6] == "ALTÍSSIMA"
        a1 = e[2] == "A1"
        ap = APRES.get(e[0], ("a confirmar", ""))
        lin(ws, r, e[:7] + [ap[0], e[7]],
            VERDE if top else (CINZA if not a1 else None), top)
        r += 1
    r += 1
    for t in ["ONDE EU APOSTARIA, E POR QUÊ",
              "",
              "WASSA (A4) — é um workshop sobre análise de sentimento em redes "
              "sociais e texto, que é literalmente o objeto da dissertação.",
              "   Aceita submissão DIRETA em 19/01, sem passar pelo ARR, e sai "
              "nos anais do COLING. É o encaixe mais natural do nosso trabalho.",
              "",
              "DATA (A1) — estrato máximo, tema de ciência de dados aplicada, "
              "prazo em 16/02 e duas rodadas de submissão.",
              "   De todos os A1 desta lista, é o de barreira mais baixa para um "
              "primeiro artigo internacional.",
              "",
              "RANLP (A2) — PLN, dois ciclos (março e maio) e a possibilidade de "
              "reenviar no ciclo 2 um artigo recusado no ciclo 1.",
              "   O ciclo 2 dá uma segunda chance sem perder o ano.",
              "",
              "SBSI, trilha de Novas Ideias (A4) — em português, prazo em 18/02, "
              "e é a trilha desenhada para resultado em andamento.",
              "   Para a defesa de março de 2027 é o calendário mais confortável."]:
        c = ws.cell(row=r, column=1, value=t)
        c.font = Font(size=10, bold=t.isupper() and len(t) > 10,
                      color="006100" if t.isupper() and len(t) > 10 else "000000")
        r += 1


    # ── aba: cruzamento ──────────────────────────────────────────────────────
    ws = wb.create_sheet("Propostas x eventos", 1)
    tit(ws, "AS SETE PROPOSTAS CRUZADAS COM OS EVENTOS DE CHAMADA ABERTA", 5,
        sub="Os eventos saem da aba anterior e vêm na ordem em que eu "
            "recomendaria tentar. O prazo entre parênteses é o da aba "
            "Chamadas abertas.")
    r = 4
    cab(ws, [("Nº", 6), ("Título do artigo", 52), ("Situação", 28),
             ("Eventos recomendados, em ordem", 42),
             ("Por que esses, e o que observar", 68)], r)
    r += 1
    for pr in PROPOSTAS:
        bloq = "BLOQUEADO" in pr[2]
        feito = pr[2] == "ESCRITO"
        ped = "pedido" in pr[2]
        lin(ws, r, pr, VERM if bloq else (VERDE if feito or ped else None),
            feito or ped or bloq, alt=92)
        r += 1
    r += 1
    for t in ["A LEITURA QUE EU LEVARIA À MENTORIA",
              "",
              "Tres propostas convergem para os mesmos dois eventos, DATA e "
              "ICEIS, porque sao as de recorte de sistemas de informacao e",
              "mercado de capitais. Isso e bom: da para preparar um texto e ter "
              "um segundo destino pronto se o primeiro recusar.",
              "",
              "Duas propostas, a 4 e a 5, convergem para o WASSA, que e o unico "
              "evento desta lista com apresentacao remota confirmada.",
              "Se viajar for problema, e por ali que a pesquisa entra num evento "
              "internacional neste ciclo.",
              "",
              "A proposta 5 esta bloqueada por 2 h de auditoria manual. E o "
              "menor esforco de toda a lista para destravar um artigo inteiro.",
              "",
              "A proposta 2 foi PEDIDA pelos orientadores. Seja qual for a "
              "decisao, convem que ela seja explicita na reuniao."]:
        c = ws.cell(row=r, column=1, value=t)
        c.font = Font(size=10, bold=t.isupper() and len(t) > 10)
        r += 1

    # ── aba: apresentação ────────────────────────────────────────────────────
    ws = wb.create_sheet("Apresentacao e viagem", 2)
    tit(ws, "É PRECISO APRESENTAR? E DÁ PARA APRESENTAR DE CASA?", 5,
        sub="Em todos eles a apresentação é obrigatória para o artigo sair nos "
            "anais. O que muda é se ela pode ser remota — e, nesta lista, "
            "quase nunca pode.")
    r = 4
    cab(ws, [("Sigla", 13), ("Estrato", 9), ("Local", 24),
             ("Apresentação", 24), ("O que a regra diz", 82)], r)
    r += 1
    for e in ABERTOS:
        ap = APRES.get(e[0], ("a confirmar", "Política não localizada."))
        remoto = "remoto permitido" in ap[0] or "Híbrido" in ap[0]
        semr = "sem remoto" in ap[0]
        lin(ws, r, [e[0], e[2], e[5], ap[0], ap[1]],
            VERDE if remoto else (VERM if semr else AMAR), remoto, alt=56)
        r += 1
    r += 1
    for t in ["O QUE ISSO SIGNIFICA NA PRATICA",
              "",
              "APRESENTACAO E OBRIGATORIA EM TODOS ELES. Nao existe, nesta "
              "lista, evento que publique sem apresentacao.",
              "Em varios a regra e dura: o IJCAI EXCLUI dos anais o artigo nao "
              "apresentado, e o ICDM segue a politica IEEE de marcar",
              "como no-show e REMOVER o artigo do IEEE Xplore.",
              "",
              "UM UNICO EVENTO TEM REMOTO CONFIRMADO: o WASSA. Por ser workshop "
              "do COLING, tem opcao virtual declarada para quem",
              "nao puder viajar. Ainda assim exige inscricao paga de ao menos "
              "um autor.",
              "",
              "DOIS SAO A CONFIRMAR, E VALE PERGUNTAR: o ACL, que tem indicacao "
              "de opcao virtual mas sem politica de 2027 publicada,",
              "e os dois do INSTICC, ICEIS e DATA, com indicacao de hibrido "
              "excepcional que o site oficial nao documenta.",
              "   Um e-mail a organizacao resolve, e e a pergunta certa a fazer "
              "ANTES de escolher o destino.",
              "",
              "OS DOIS BRASILEIROS SAO OS MAIS RIGIDOS NESSE PONTO: o SBSI diz "
              "expressamente que e presencial e que NAO havera",
              "apresentacao online; o SBRC declara formato presencial com "
              "apresentacao oral obrigatoria. Em compensacao, sao os",
              "unicos em que a viagem e domestica: Campo Grande e Foz do Iguacu.",
              "",
              "E HA O CUSTO, QUE NAO E DETALHE: Kyoto, Macau, Cidade do Cabo, "
              "Brisbane e Eindhoven sao passagens caras, e a inscricao",
              "de autor costuma ficar na casa das centenas de euros. Vale "
              "levantar com o programa se ha auxilio a viagem antes de",
              "decidir, porque isso muda a ordem de preferencia."]:
        c = ws.cell(row=r, column=1, value=t)
        c.font = Font(size=10, bold=t.isupper() and len(t) > 12)
        r += 1

    # ── aba 2 ────────────────────────────────────────────────────────────────
    ws = wb.create_sheet("A confirmar")
    tit(ws, "ANUNCIADOS, MAS SEM PRAZO PUBLICADO", 8,
        sub="Estes eventos acontecem depois de dezembro de 2026 e o prazo "
            "ainda não saiu. A coluna de observação diz quando costuma sair — "
            "mas isso é padrão histórico, NÃO é data confirmada.")
    r = 4
    cab(ws, [("Sigla", 15), ("Nome do evento", 46), ("Estrato", 9),
             ("Situação do prazo", 26), ("Data do evento", 20),
             ("Local", 22), ("Observação", 46), ("Onde acompanhar", 40)], r)
    r += 1
    for e in A_CONFIRMAR:
        lin(ws, r, e, AMAR, alt=44)
        r += 1
    r += 1
    for t in ["POR QUE ESTES NÃO ESTÃO NA PRIMEIRA ABA",
              "",
              "Porque preencher a coluna de prazo aqui exigiria estimar, e "
              "estimativa de prazo de submissão é o tipo de informação",
              "que estraga um planejamento sem avisar. O padrão histórico está "
              "na observação, para orientar quando voltar a olhar.",
              "",
              "DOIS MERECEM ACOMPANHAMENTO DE PERTO:",
              "",
              "BRACIS + SBBD 2027, em Porto Alegre — dois eventos da SBC no "
              "mesmo lugar, com foco declarado em dados e IA.",
              "   É o calendário brasileiro mais aderente do ano. A chamada "
              "costuma abrir entre março e abril.",
              "",
              "KDD 2027, 2º ciclo — A1, e o 2º ciclo costuma cair no começo de "
              "fevereiro. Vale checar o site em janeiro."]:
        c = ws.cell(row=r, column=1, value=t)
        c.font = Font(size=10, bold=t.isupper() and len(t) > 10)
        r += 1

    # ── aba 3 ────────────────────────────────────────────────────────────────
    ws = wb.create_sheet("Checados e fechados")
    tit(ws, "JÁ CONFERIDOS — PRAZO ENCERRADO", 7,
        sub="Ficam registrados para não se repetir o trabalho de conferir, e "
            "porque dois deles têm uma armadilha que convém conhecer")
    r = 4
    cab(ws, [("Sigla", 13), ("Nome do evento", 46), ("Estrato", 9),
             ("Prazo", 24), ("Data do evento", 24), ("Local", 24),
             ("Observação", 60)], r)
    r += 1
    for e in FECHADOS:
        armad = "ATENÇÃO" in e[6] or "BIENAL" in e[6] or "Mesma situação" in e[6]
        lin(ws, r, e, AMAR if armad else VERM, alt=48)
        r += 1
    r += 1
    for t in ["A ARMADILHA DO ARR, QUE VALE ENTENDER",
              "",
              "ACL, NAACL e COLING não recebem artigo direto: tudo passa pelo "
              "ACL Rolling Review (ARR), que tem ciclos próprios.",
              "O artigo é revisado no ARR e depois 'comprometido' com um evento.",
              "",
              "Por isso NAACL e COLING aparecem com prazo em 23/12/2026 em "
              "vários sites de agregação — e esse prazo ilude:",
              "ele é de commitment, e só serve para artigo que JÁ tem revisão "
              "do ARR. Para trabalho novo, os dois estão fechados.",
              "",
              "O ACL 2027 está aberto porque o ciclo de janeiro do ARR (04/01) "
              "ainda alcança a conferência de agosto."]:
        c = ws.cell(row=r, column=1, value=t)
        c.font = Font(size=10, bold=t.isupper() and len(t) > 10,
                      color="9C0006" if t.isupper() and len(t) > 10 else "000000")
        r += 1

    # ── aba 4 ────────────────────────────────────────────────────────────────
    ws = wb.create_sheet("Fora do critério")
    tit(ws, "O EVENTO MAIS ADERENTE AO TEMA ESTÁ FORA DO FILTRO A4–A1", 5)
    r = 4
    cab(ws, [("Sigla", 13), ("Nome do evento", 50), ("Estrato", 9),
             ("Por que está aqui", 50), ("Fonte", 30)], r)
    r += 1
    lin(ws, r, ["BWAIF", "Brazilian Workshop on Artificial Intelligence in Finance",
                "B4",
                "É inteligência artificial aplicada a finanças — exatamente o "
                "objeto da dissertação. Fica fora porque o filtro pedido foi "
                "A4 a A1. Levar à decisão dos orientadores.",
                "Anexo B do Qualis Eventos 2025"], AMAR, True, 60)
    r += 2
    for t in ["POR QUE VALE LEVANTAR ESTE PONTO COM OS ORIENTADORES",
              "",
              "O filtro A4–A1 é um critério de pontuação, não de aderência. "
              "Um B4 cujo público é exatamente o da pesquisa pode",
              "render mais discussão qualificada que um A1 genérico onde o "
              "trabalho entra como mais um artigo de aplicação.",
              "",
              "Não é argumento para descartar o filtro — é informação para a "
              "decisão ser consciente.",
              "",
              "",
              "OUTROS EVENTOS DO ANEXO B COM TEMA PRÓXIMO, TAMBÉM FORA DO FILTRO:",
              "",
              "BESC (B3)  — International Conference on Behavior, Economic and "
              "Social Computing",
              "STIL (B1)  — Brazilian Symposium in Information and Human "
              "Language Technology  (PLN em português)",
              "KDMILE (B2) — Symposium on Knowledge Discovery, Mining and Learning"]:
        c = ws.cell(row=r, column=1, value=t)
        c.font = Font(size=10, bold=t.isupper() and len(t) > 10)
        r += 1

    # ── aba 5 ────────────────────────────────────────────────────────────────
    ws = wb.create_sheet("Método e fontes")
    tit(ws, "COMO ESTA PLANILHA FOI FEITA", 2)
    r = 4
    for t in [
        ("O PEDIDO", True),
        ("Encontrar, no Qualis Eventos 2025 da área de Computação, eventos de "
         "estrato A4 a A1 que ainda aceitem submissão e que ocorram depois de "
         "dezembro de 2026.", False),
        ("", False),
        ("O RECORTE, E POR QUE ELE EXISTE", True),
        ("O Anexo B do relatório da CAPES lista 781 eventos, dos quais 501 "
         "entre A1 e A4 (110 em A1, 86 em A2, 171 em A3 e 134 em A4, pela "
         "Tabela A do Anexo A).", False),
        ("Conferir 501 chamadas uma a uma não é viável e tampouco seria útil: "
         "a maioria é de subáreas sem relação com a dissertação — compiladores, "
         "robótica, redes ópticas, criptografia.", False),
        ("O recorte foi pela aderência ao tema: processamento de linguagem "
         "natural, análise de sentimento, aprendizado de máquina, mineração de "
         "dados, sistemas de informação, e os eventos brasileiros da SBC.", False),
        ("", False),
        ("A REGRA QUE GOVERNOU O PREENCHIMENTO", True),
        ("Nenhuma data foi estimada, deduzida ou inferida de padrão histórico.", False),
        ("Cada prazo da aba 'Chamadas abertas' foi lido na chamada do próprio "
         "evento ou no anúncio oficial, e a coluna Fonte traz o endereço.", False),
        ("Onde a data não existia publicada, o evento foi para a aba 'A "
         "confirmar' com o campo em branco — e não com um palpite.", False),
        ("", False),
        ("O QUE FOI DESCARTADO DE PROPÓSITO", True),
        ("Resultados de agregadores que publicam conferências predatórias "
         "(waset.org e similares) foram ignorados, mesmo quando apareciam com "
         "a sigla certa.", False),
        ("Vários deles anunciam 'ICMLA', 'ICAART' e 'ICDM' em cidades e datas "
         "que não têm relação com os eventos reais do Anexo B.", False),
        ("", False),
        ("VALIDADE", True),
        (f"Levantamento fechado em {HOJE.strftime('%d/%m/%Y')}. Prazos de "
         "submissão mudam, e prorrogação é comum — reconfira a fonte antes de "
         "decidir.", False),
        ("", False),
        ("DOCUMENTO DE ORIGEM", True),
        ("CAPES/DAV. Relatório da Comissão de Qualis Eventos — Área de "
         "Computação. Quadriênio 2021–2024. Coordenador: Avelino Francisco "
         "Zorzo. 2025.", False),
    ]:
        c = ws.cell(row=r, column=1, value=t[0])
        c.font = Font(size=11 if t[1] else 10, bold=t[1],
                      color=AZUL if t[1] else "000000")
        c.alignment = Alignment(wrap_text=True, vertical="top")
        r += 1
    ws.column_dimensions["A"].width = 110

    ORDEM = ["Aceite ate a defesa", "Pela sua preferencia", "Propostas x eventos",
             "Apresentacao e viagem", "Chamadas abertas", "A confirmar",
             "Checados e fechados", "Fora do criterio", "Metodo e fontes"]
    atual = {w.title: w for w in wb.worksheets}
    wb._sheets = [atual[n] for n in ORDEM if n in atual] +                  [w for t, w in atual.items() if t not in ORDEM]
    wb.active = 0
    wb.save(SAIDA)
    print(f"  [OK] {SAIDA.name}")
    print(f"       abas: {', '.join(wb.sheetnames)}")
    print(f"       {len(ABERTOS)} com chamada aberta, "
          f"{len(A_CONFIRMAR)} a confirmar, {len(FECHADOS)} fechados")


if __name__ == "__main__":
    cria()
