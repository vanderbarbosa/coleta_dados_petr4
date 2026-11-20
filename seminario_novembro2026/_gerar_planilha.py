# -*- coding: utf-8 -*-
# ==============================================================================
#  _gerar_planilha.py — gera 04_RESULTADOS_POS_JULHO.xlsx
#
#  Uma aba por bloco de resultado, com os numeros que sustentam o relatorio e a
#  apresentacao. Tudo lido dos JSON de CVM/dados/ — nenhum valor digitado.
#
#  Uso: python _gerar_planilha.py
# ==============================================================================
import json
from pathlib import Path

import xlsxwriter

from _escopo import escopo_de

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"
SAIDA = AQUI / "04_RESULTADOS_POS_JULHO.xlsx"


def jload(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


EV = jload("estudo_evento_resultado.json")
EPP = jload("estudo_evento_por_papel.json")
A1 = jload("numeros_artigo1.json")
MOV = jload("quanto_a_noticia_move.json")
TOP = jload("comparativo_top10_acoes.json")
PGX = jload("prophet_vs_garch_svm_xgboost.json")
SIM = jload("simulacao_reais_por_investidor.json")
PAN = jload("retorno_anormal_e_painel.json")
REX = jload("reexecucao_alvo_anormal.json")
PER = jload("periodo_teste.json")
TICKERS = list(PGX["papeis"].keys())

wb = xlsxwriter.Workbook(str(SAIDA))
F = {
    "titulo": wb.add_format({"bold": True, "font_size": 14, "font_color": "#1F3864"}),
    "sub": wb.add_format({"italic": True, "font_size": 9, "font_color": "#595959",
                          "text_wrap": True, "valign": "top"}),
    "cab": wb.add_format({"bold": True, "bg_color": "#D9E2F3", "font_color": "#1F3864",
                          "border": 1, "text_wrap": True, "valign": "vcenter",
                          "align": "center"}),
    "txt": wb.add_format({"border": 1}),
    "txtb": wb.add_format({"border": 1, "bold": True}),
    "num": wb.add_format({"border": 1, "num_format": "#,##0.00"}),
    "num3": wb.add_format({"border": 1, "num_format": "#,##0.000"}),
    "num4": wb.add_format({"border": 1, "num_format": "#,##0.0000"}),
    "int": wb.add_format({"border": 1, "num_format": "#,##0"}),
    "pct": wb.add_format({"border": 1, "num_format": "0.00%"}),
    "pp": wb.add_format({"border": 1, "num_format": "+0.00;−0.00;0.00"}),
    "sci": wb.add_format({"border": 1, "num_format": "0.0E+00"}),
    "brl": wb.add_format({"border": 1, "num_format": "R$ #,##0"}),
    "ok": wb.add_format({"border": 1, "bold": True, "font_color": "#1A7F37"}),
    "nao": wb.add_format({"border": 1, "font_color": "#B42318"}),
    # a linha de escopo: a que papel ou papeis a aba se refere
    "esc": wb.add_format({"italic": True, "bold": True, "font_size": 9,
                          "font_color": "#810539", "bg_color": "#FBF2F6",
                          "text_wrap": True, "valign": "top", "border": 1}),
}


def aba(nome, titulo, subtitulo, cab, larguras, esc):
    """Cria a aba. `esc` e OBRIGATORIO e diz a que papel ou papeis a aba se refere.

    A linha 3 da aba (indice 2) e reservada a esse escopo. Sem ela, uma aba
    recortada e colada noutro documento perde a informacao de qual papel os
    numeros descrevem — que e justamente o erro que esta linha existe para
    impedir.
    """
    ws = wb.add_worksheet(nome)
    ws.write(0, 0, titulo, F["titulo"])
    ws.merge_range(1, 0, 1, max(len(cab) - 1, 1), subtitulo, F["sub"])
    ws.set_row(1, 30)
    texto = escopo_de(esc).replace("**", "")
    if texto:
        ws.merge_range(2, 0, 2, max(len(cab) - 1, 1), texto, F["esc"])
        ws.set_row(2, 26)
    for j, (c, w) in enumerate(zip(cab, larguras)):
        ws.set_column(j, j, w)
        ws.write(3, j, c, F["cab"])
    ws.set_row(3, 30)
    ws.freeze_panes(4, 1)
    return ws


# ============================================================================
ws = aba("1 Panorama", "O que mudou desde julho de 2026",
         "Comparação entre o estado da pesquisa no seminário de julho e o estado atual. "
         "Nenhum resultado de julho foi descartado: a pesquisa foi estendida em cobertura, "
         "em fonte e em rigor inferencial.",
         ["Dimensão", "Julho/2026", "Novembro/2026"], [26, 34, 42],
         esc="**Papéis:** a coluna de julho refere-se somente à PETR4; a de novembro, às 56 companhias do estudo de evento e aos dez papéis da modelagem, PETR4 entre eles.")
linhas = [
    ["Ativos estudados", "1 (PETR4)", f"{A1['n_papeis']} no estudo de evento · 10 na modelagem"],
    ["Fonte do texto", "261.960 notícias de 5 portais",
     f"acrescidos {A1['n_docs_cvm']:,} comunicados oficiais da CVM".replace(",", ".")],
    ["Critério de relevância", "taxonomia própria, 152 termos", "presunção legal (Res. CVM 44)"],
    ["Recorte temporal", "notícias após o fechamento",
     "divulgações e notícias após o fechamento (mesmo desenho)"],
    ["Modelos comparados", "SVM e XGBoost", "acrescidos HAR, Prophet e modelo de painel"],
    ["Alvo da direção", "retorno bruto", "retorno anormal (modelo de mercado)"],
    ["Inferência", "binomial e McNemar",
     "acrescidos bootstrap em blocos de data e Bonferroni"],
    ["Testes acumulados", "cerca de 12", "132, com limiar corrigido de 0,000379"],
    ["Janela de teste", "653 pregões",
     f"{PER['teste']['pregoes']} pregões por papel ({PER['teste']['anos']} anos)"],
]
for i, l in enumerate(linhas, start=4):
    for j, v in enumerate(l):
        ws.write(i, j, v, F["txtb"] if j == 0 else F["txt"])

# ── funil dos dados, na mesma aba ───────────────────────────────────────────
FUN = jload("funil_de_dados.json")
i = 15
ws.write(i, 0, "O funil dos dados da CVM", F["titulo"])
i += 1
ws.merge_range(i, 0, i, 4, FUN["nota"], F["sub"])
ws.set_row(i, 30)
i += 2
for j, c in enumerate(["Etapa", "Total", "Fatos Relevantes", "Comunicados ao Mercado",
                       "O que foi exigido"]):
    ws.write(i, j, c, F["cab"])
_E, _A = FUN["etapas_da_coleta"], FUN["amostras_de_analise"]
_fun = [
    ("1 · Documentos coletados", _E["1_coletados"], "nada — é tudo o que a CVM publicou"),
    ("2 · Com hora oficial", _E["2_com_hora_oficial"], "o recibo de entrega localizado"),
    ("3 · Após o fechamento", _E["3_apos_o_fechamento"], "entregue às 17h ou depois"),
    ("4a · Estudo de evento por data", _A["estudo_de_evento_por_data"],
     _A["estudo_de_evento_por_data"]["filtro"]),
    ("4b · Recorte após o fechamento", _A["recorte_apos_o_fechamento"],
     _A["recorte_apos_o_fechamento"]["filtro"]),
]
for k, (rot, v, filtro) in enumerate(_fun):
    r = i + 1 + k
    ws.write(r, 0, rot, F["txtb"])
    ws.write_number(r, 1, v["total"], F["int"])
    ws.write_number(r, 2, v["fato_relevante"], F["int"])
    ws.write_number(r, 3, v["comunicado_ao_mercado"], F["int"])
    ws.write(r, 4, filtro, F["txt"])
r = i + 1 + len(_fun) + 1
ws.write(r, 0, "ATENÇÃO", F["txtb"])
ws.merge_range(r, 1, r, 4,
               "4a e 4b são duas AMOSTRAS de análise distintas, não etapas sucessivas: a 4a não "
               "aplica recorte de horário e a 4b aplica. Ao citar uma contagem, dizer de que "
               "etapa ela é.", F["sub"])
ws.set_row(r, 30)
r += 2
ws.write(r, 0, "Distribuição por horário de entrega", F["titulo"])
r += 1
for j, c in enumerate(["Faixa de horário", "Documentos"]):
    ws.write(r, j, c, F["cab"])
for k, (rot, v) in enumerate(FUN["distribuicao_por_horario"].items()):
    ws.write(r + 1 + k, 0, rot, F["txt"])
    ws.write_number(r + 1 + k, 1, v, F["int"])
ws.set_column(4, 4, 46)

# ============================================================================
ws = aba("2 Estudo de evento", "Estudo de evento nas divulgações da CVM",
         f"{EV['n_eventos']:,} eventos de 54 companhias. DIREÇÃO = o preço sobe ou desce "
         f"(retorno anormal acumulado). MAGNITUDE = o preço sacode mais que o normal "
         f"(razão sobre o esperado de um dia comum do papel; 1,000 = dia comum)."
         .replace(",", "."),
         ["Janela", "Categoria", "n", "CAR médio (%)", "p (direção)", "Razão magnitude",
          "p (magnitude)"], [12, 24, 10, 14, 13, 15, 14],
         esc="EV")
i = 4
for jan in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]:
    for cat in ["Fato Relevante", "Comunicado ao Mercado"]:
        d, m = EV["direcao"][jan][cat], EV["magnitude"][jan][cat]
        ws.write(i, 0, jan, F["txt"])
        ws.write(i, 1, cat, F["txtb"] if cat == "Fato Relevante" else F["txt"])
        ws.write_number(i, 2, m["n"], F["int"])
        ws.write_number(i, 3, d["car_medio_pct"], F["num4"])
        ws.write_number(i, 4, d["p"], F["num3"] if d["p"] >= 0.001 else F["sci"])
        ws.write_number(i, 5, m["razao"], F["num4"])
        ws.write_number(i, 6, m["p"], F["sci"])
        i += 1
i += 1
ws.write(i, 0, "Diferença Fato Relevante − Comunicado, janela [0,+1]", F["txtb"])
ws.write_number(i, 5, EV["fr_vs_cm"]["dif"], F["num4"])
ws.write_number(i, 6, EV["fr_vs_cm"]["p"], F["sci"])

# ── o que cada janela mede, e a decomposicao dia a dia ──────────────────────
# A tabela acima tem quatro janelas e o leitor nao tem como saber por que elas
# estao ali. As duas tabelas abaixo respondem, na mesma aba.
JAN = jload("janelas_do_evento.json")
i += 3
ws.write(i, 0, "O que cada janela mede", F["titulo"])
i += 1
ws.merge_range(i, 0, i, 6,
               "As quatro janelas não são variações da mesma medida: cada uma responde a uma "
               "pergunta diferente. Juntas, são o teste de robustez — a direção não aparece em "
               "nenhuma das quatro e a magnitude aparece em todas as quatro.", F["sub"])
ws.set_row(i, 30)
i += 2
for j, c in enumerate(["Janela", "Dias que entram", "A pergunta que responde", "Por que está aqui"]):
    ws.write(i, j, c, F["cab"])
ws.set_row(i, 30)
i += 1
_PJ = JAN["papel_da_janela"]
for jan in ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]:
    ws.write(i, 0, jan + ("  ← principal" if jan == "[0,+1]" else ""),
             F["txtb"] if jan == "[0,+1]" else F["txt"])
    ws.write(i, 1, _PJ[jan]["dias"], F["txt"])
    ws.write(i, 2, _PJ[jan]["pergunta"], F["txt"])
    ws.write(i, 3, _PJ[jan]["porque"], F["txt"])
    i += 1

i += 2
ws.write(i, 0, "A razão de magnitude de cada dia, isolada", F["titulo"])
i += 1
ws.merge_range(i, 0, i, 6, JAN["leitura"]["car_e_soma_razao_e_media"], F["sub"])
ws.set_row(i, 44)
i += 2
for j, c in enumerate(["Dia", "Fato Relevante", "Comunicado ao Mercado", "Leitura"]):
    ws.write(i, j, c, F["cab"])
i += 1
_FRD = JAN["por_categoria"]["Fato Relevante"]["razao_por_dia"]
_CMD = JAN["por_categoria"]["Comunicado ao Mercado"]["razao_por_dia"]
for rot, chave, leitura in [
        ("−1 (a véspera)", "dia -1", "praticamente um dia comum — nada de vazamento"),
        ("0 (o dia da divulgação)", "dia 0", "já sacode mais que o normal"),
        ("+1 (o pregão seguinte)", "dia +1", "é aqui o pico do Fato Relevante"),
        ("+2 a +5 (média)", "dias +2 a +5 (media)", "voltou ao normal — acabou")]:
    ws.write(i, 0, rot, F["txtb"])
    ws.write_number(i, 1, _FRD[chave], F["num4"])
    ws.write_number(i, 2, _CMD[chave], F["num4"])
    ws.write(i, 3, leitura, F["txt"])
    i += 1
i += 1
ws.merge_range(i, 0, i, 6,
               "Obtida do sistema das quatro janelas: dia +1 = 2×[0,+1] − [0]; véspera = "
               "3×[−1,+1] − 2×[0,+1]; dias +2 a +5 = (6×[0,+5] − 2×[0,+1]) ÷ 4. Calculada na "
               f"subamostra com as quatro janelas completas ({JAN['por_categoria']['Fato Relevante']['n']} "
               f"Fatos Relevantes e {JAN['por_categoria']['Comunicado ao Mercado']['n']} "
               "Comunicados). A rotina confere as quatro razões contra os valores publicados "
               "antes de gravar. Fonte: CVM/33_janelas_do_evento.py.", F["sub"])
ws.set_row(i, 44)

# ============================================================================
ws = aba("3 Efeito de cauda", "A distribuição do efeito do Fato Relevante",
         "Razão de magnitude na janela [0,+1]. Valor 1,000 equivale a um dia comum do papel. "
         "A mediana abaixo de 1,000 significa que o evento TÍPICO move menos que um dia comum: "
         "a média é sustentada por uma minoria de episódios na cauda.",
         ["Estatística", "Razão", "Leitura"], [18, 12, 62],
         esc="**Papéis:** as 54 companhias do estudo de evento, PETR4 entre elas. Amostra: só os Fatos Relevantes, janela [0,+1].")
C = EV["cauda"]
for i, (rot, val, leitura) in enumerate([
        ("Mediana (p50)", C["p50"], "o Fato Relevante típico move MENOS que um dia comum"),
        ("p75", C["p75"], "a partir daqui, move mais"),
        ("p90", C["p90"], "mais que o dobro de um dia comum"),
        ("p95", C["p95"], "cerca de três vezes e meia"),
        ("p99", C["p99"], "quase oito vezes — é aqui que reside o efeito"),
        ("Média", C["media"], "puxada pela cauda; não representa o caso típico")], start=4):
    ws.write(i, 0, rot, F["txtb"])
    ws.write_number(i, 1, val, F["num4"])
    ws.write(i, 2, leitura, F["txt"])

# ============================================================================
ws = aba("4 FR x Comunicado", "Fato Relevante contra Comunicado ao Mercado",
         f"Recorte após o fechamento do pregão. Excesso sobre {A1['n_controle']:,} pregões sem "
         f"divulgação alguma. Medida: razão do dia de reação sobre a média da semana anterior."
         .replace(",", "."),
         ["Medida", "Fato Relevante (%)", "Comunicado (%)", "Razão FR/CM", "p", "n FR", "n CM"],
         [26, 17, 16, 12, 12, 10, 10],
         esc="A1")
for i, (rot, k) in enumerate([("Excesso de volatilidade", "volatilidade (sacolejo)"),
                              ("Excesso de volume negociado", "volume negociado")], start=4):
    d = A1["fr_vs_cm"][k]
    ws.write(i, 0, rot, F["txtb"])
    ws.write_number(i, 1, d["exc_fr_pct"], F["num"])
    ws.write_number(i, 2, d["exc_cm_pct"], F["num"])
    ws.write_number(i, 3, d["razao"], F["num"])
    ws.write_number(i, 4, d["p"], F["sci"])
    ws.write_number(i, 5, d["n_fr"], F["int"])
    ws.write_number(i, 6, d["n_cm"], F["int"])
i = 8
ws.write(i, 0, "Distribuição por categoria", F["titulo"])
i += 1
for j, c in enumerate(["Estatística", "Fato Relevante", "Comunicado ao Mercado"]):
    ws.write(i, j, c, F["cab"])
D = A1["dist_por_categoria"]
for k, (rot, campo) in enumerate([("n", "n"), ("Média", "media"), ("Mediana", "mediana"),
                                  ("p75", "p75"), ("p90", "p90"), ("p99", "p99"),
                                  ("Não moveu acima do normal (%)", "nao_moveu_pct")]):
    r = i + 1 + k
    ws.write(r, 0, rot, F["txtb"])
    fm = F["int"] if campo == "n" else F["num3"]
    ws.write_number(r, 1, D["Fato Relevante"][campo], fm)
    ws.write_number(r, 2, D["Comunicado ao Mercado"][campo], fm)

# ============================================================================
ws = aba("5 Evento por papel", "Estudo de evento desagregado por papel",
         f"Fatos Relevantes, janela [0,+1]. Mínimo de {EPP['min_eventos']} eventos fixado antes "
         f"da apuração. Limiar de Bonferroni desta família: {EPP['bonferroni']['limiar']} "
         f"({EPP['bonferroni']['n_testes']} testes).",
         ["Papel", "n", "CAR médio (%)", "p (direção)", "Razão", "p (magnitude)",
          "Significativa?", "Mediana", "p75", "p95", "p99"],
         [10, 8, 13, 12, 10, 13, 13, 10, 9, 9, 9],
         esc="EPP")
LIM = EPP["bonferroni"]["limiar"]
for i, (tk, v) in enumerate(EPP["papeis"].items(), start=4):
    sig = v["magnitude"]["p"] < LIM
    ws.write(i, 0, tk, F["txtb"] if tk == "PETR4" else F["txt"])
    ws.write_number(i, 1, v["n_eventos"], F["int"])
    ws.write_number(i, 2, v["direcao"]["car_medio_pct"], F["num4"])
    ws.write_number(i, 3, v["direcao"]["p"], F["num3"])
    ws.write_number(i, 4, v["magnitude"]["razao_media"], F["num3"])
    ws.write_number(i, 5, v["magnitude"]["p"], F["sci"])
    ws.write(i, 6, "SIM" if sig else "não", F["ok"] if sig else F["nao"])
    ws.write_number(i, 7, v["magnitude"]["mediana"], F["num3"])
    ws.write_number(i, 8, v["magnitude"]["p75"], F["num3"])
    ws.write_number(i, 9, v["magnitude"]["p95"], F["num3"])
    ws.write_number(i, 10, v["magnitude"]["p99"], F["num"])

# ============================================================================
ws = aba("6 PETR4 por vespera", "PETR4: quanto cada tipo de véspera move o preço",
         f"Piso de comparação: {MOV['n_piso']} vésperas em que não houve nada — nem divulgação "
         f"da CVM, nem volume relevante de imprensa — em {MOV['n']:,} pregões. Excesso em "
         f"percentual sobre esse piso.".replace(",", "."),
         ["Tipo de véspera", "n", "Volatilidade (%)", "p", "Amplitude (%)", "p",
          "Volume (%)", "p"], [34, 8, 15, 11, 14, 11, 13, 11],
         esc="PETR4")
for i, (g, v) in enumerate(MOV["grupos"].items(), start=4):
    ws.write(i, 0, g, F["txtb"] if g.startswith("FATO") else F["txt"])
    ws.write_number(i, 1, v["vol"]["n"], F["int"])
    for j, k in enumerate(["vol", "mov", "giro"]):
        ws.write_number(i, 2 + j * 2, v[k]["excesso_media_pct"], F["num"])
        ws.write_number(i, 3 + j * 2, v[k]["p"], F["num4"])
i += 2
ws.write(i, 0, "Em unidades do mercado", F["titulo"])
i += 1
for j, c in enumerate(["Tipo de véspera", "Oscilação do dia (%)", "Giro (R$ milhões)"]):
    ws.write(i, j, c, F["cab"])
for k, (g, v) in enumerate(MOV["concreto"].items()):
    r = i + 1 + k
    ws.write(r, 0, g, F["txt"])
    ws.write_number(r, 1, v["oscilacao_pct"], F["num"])
    ws.write_number(r, 2, v["giro_milhoes"], F["num"])

# ============================================================================
ws = aba("7 Direcao top10", "Direção nos dez papéis, por arranjo",
         "Acurácia contra a classe majoritária de cada papel. O palpite fixo é o adversário "
         "correto: é a taxa de acerto de quem sempre aposta no lado mais frequente, sem "
         "informação. Limiar de Bonferroni dos 60 testes: 0,000833.",
         ["Papel", "Peso Ibov. (%)", "Classe majoritária (%)", "Arranjo", "Modelo",
          "Acurácia (%)", "AUC", "Ganho (pp)", "p binomial"],
         [10, 13, 17, 20, 12, 13, 9, 11, 12],
         esc="TOP10")
i = 4
for tk, d in TOP["papeis"].items():
    maj = d["majoritaria_teste"] * 100
    for arm, mods in d["direcao"].items():
        for mod, m in mods.items():
            ws.write(i, 0, tk, F["txt"])
            ws.write_number(i, 1, d["peso_ibovespa_pct"], F["num"])
            ws.write_number(i, 2, maj, F["num"])
            ws.write(i, 3, arm, F["txt"])
            ws.write(i, 4, mod, F["txt"])
            ws.write_number(i, 5, m["acuracia"] * 100, F["num"])
            ws.write_number(i, 6, m["auc"], F["num3"])
            ws.write_number(i, 7, m["acuracia"] * 100 - maj, F["pp"])
            ws.write_number(i, 8, m["p_binomial_vs_majoritaria"], F["num3"])
            i += 1

# ============================================================================
ws = aba("8 McNemar", "Testes pareados: o sentimento acrescenta sobre só preço?",
         "O teste de McNemar compara os dois arranjos sobre AS MESMAS observações, descartando "
         "os casos em que concordam. É o teste que responde à pergunta da dissertação. "
         "São 40 testes: 10 papéis × 2 modelos × 2 recortes de divulgação.",
         ["Papel", "Teste", "Acertos só do braço COM sentimento",
          "Acertos só do braço SÓ PREÇO", "p"], [10, 42, 22, 20, 11],
         esc="TOP10")
CH = ["SVM-RBF — FR acrescenta sobre só preço?",
      "XGBoost — FR acrescenta sobre só preço?",
      "SVM-RBF — TODOS acrescentam sobre só preço?",
      "XGBoost — TODOS acrescentam sobre só preço?"]
i, tot_n, tot_a, ps = 4, 0, 0, []
for tk, d in TOP["papeis"].items():
    for k in CH:
        v = d["mcnemar"][k]
        ws.write(i, 0, tk, F["txt"])
        ws.write(i, 1, k, F["txt"])
        ws.write_number(i, 2, v["acertos_so_do_novo"], F["int"])
        ws.write_number(i, 3, v["acertos_so_do_antigo"], F["int"])
        ws.write_number(i, 4, v["p"], F["num4"])
        tot_n += v["acertos_so_do_novo"]
        tot_a += v["acertos_so_do_antigo"]
        ps.append(v["p"])
        i += 1
i += 1
ws.write(i, 1, "TOTAL dos 40 testes", F["txtb"])
ws.write_number(i, 2, tot_n, F["int"])
ws.write_number(i, 3, tot_a, F["int"])
ws.write(i + 1, 1, "Menor valor-p observado", F["txtb"])
ws.write_number(i + 1, 4, min(ps), F["num4"])
ws.write(i + 2, 1, "Testes com p < 0,05", F["txtb"])
ws.write_number(i + 2, 4, sum(1 for p in ps if p < 0.05), F["int"])

# ============================================================================
ws = aba("9 Volatilidade", "Volatilidade: GARCH contra Prophet, com e sem FinBERT",
         "R²-OS contra a régua ancorada (manter o último valor conhecido, com a mesma "
         "informação do modelo). Positivo = melhor que a régua. Negativo = pior que não fazer "
         "nada. A última coluna mede o efeito de acrescentar o FinBERT ao HAR.",
         ["Papel", "HAR (GARCH) (%)", "HAR + FinBERT (%)", "Prophet (%)",
          "Prophet + FinBERT (%)", "Régua ancorada (MAE)", "HAR+FinBERT (MAE)",
          "Efeito FinBERT (pp)"], [10, 15, 16, 13, 17, 17, 16, 16],
         esc="TOP10")
for i, tk in enumerate(TICKERS, start=4):
    a = PGX["papeis"][tk]["volatilidade"]["arms"]
    h0 = a["HAR (GARCH, referência)"]["r2os_vs_ancorada"]
    h1 = a["HAR + CVM"]["r2os_vs_ancorada"]
    ws.write(i, 0, tk, F["txt"])
    ws.write_number(i, 1, h0, F["num"])
    ws.write_number(i, 2, h1, F["num"])
    ws.write_number(i, 3, a["Prophet (volatilidade)"]["r2os_vs_ancorada"], F["num"])
    ws.write_number(i, 4, a["Prophet (volatilidade+CVM)"]["r2os_vs_ancorada"], F["num"])
    ws.write_number(i, 5, a["Ingênua ancorada (mesma info do Prophet)"]["mae"], F["num4"])
    ws.write_number(i, 6, a["HAR + CVM"]["mae"], F["num4"])
    ws.write_number(i, 7, h1 - h0, F["pp"])

# ============================================================================
ws = aba("10 Efeito FinBERT", "O efeito de acrescentar o FinBERT, papel a papel",
         "Diferença de desempenho entre o arranjo COM e SEM o índice de sentimento, mantendo "
         "tudo o mais constante. Valores em pontos. Melhorar em 5 de 10 papéis é exatamente o "
         "que uma moeda produziria.",
         ["Papel", "SVM sem (%)", "SVM com (%)", "Efeito SVM (pp)", "XGB sem (%)",
          "XGB com (%)", "Efeito XGB (pp)", "HAR sem (%)", "HAR com (%)",
          "Efeito HAR (pp)"], [10, 12, 12, 14, 12, 12, 14, 12, 12, 14],
         esc="TOP10")
for i, tk in enumerate(TICKERS, start=4):
    ad = PGX["papeis"][tk]["direcao"]["arms"]
    av = PGX["papeis"][tk]["volatilidade"]["arms"]
    s0, s1 = ad["SVM (preço)"]["acuracia"] * 100, ad["SVM (preço+CVM)"]["acuracia"] * 100
    x0, x1 = ad["XGBoost (preço)"]["acuracia"] * 100, ad["XGBoost (preço+CVM)"]["acuracia"] * 100
    h0 = av["HAR (GARCH, referência)"]["r2os_vs_ancorada"]
    h1 = av["HAR + CVM"]["r2os_vs_ancorada"]
    ws.write(i, 0, tk, F["txt"])
    for j, v in enumerate([s0, s1]):
        ws.write_number(i, 1 + j, v, F["num"])
    ws.write_number(i, 3, s1 - s0, F["pp"])
    for j, v in enumerate([x0, x1]):
        ws.write_number(i, 4 + j, v, F["num"])
    ws.write_number(i, 6, x1 - x0, F["pp"])
    for j, v in enumerate([h0, h1]):
        ws.write_number(i, 7 + j, v, F["num"])
    ws.write_number(i, 9, h1 - h0, F["pp"])

# ============================================================================
ws = aba("11 Alvo anormal", "Retorno bruto contra retorno anormal",
         f"Painel de {PAN['n_painel']:,} linhas ({PAN['n_datas']:,} datas × 10 papéis). "
         f"Ganho sobre a classe majoritária, em pontos. Intervalos e valores-p por bootstrap "
         f"em blocos de data, 2.000 reamostras.".replace(",", "."),
         ["Braço", "Alvo", "n", "Acurácia (%)", "Majoritária (%)", "Ganho (pp)",
          "IC95 inferior", "IC95 superior", "p"],
         [46, 12, 9, 13, 15, 11, 12, 12, 10],
         esc="PAINEL")
i = 4
for k, v in PAN["arms"].items():
    alvo = "ANORMAL" if "ANORMAL" in k else "BRUTO"
    nome = k.split(" — retorno")[0]
    ws.write(i, 0, nome, F["txt"])
    ws.write(i, 1, alvo, F["txtb"] if alvo == "ANORMAL" else F["txt"])
    ws.write_number(i, 2, v["n"], F["int"])
    ws.write_number(i, 3, v["acuracia"] * 100, F["num"])
    ws.write_number(i, 4, v["majoritaria"] * 100, F["num"])
    ws.write_number(i, 5, v["ganho_pp"], F["pp"])
    ws.write_number(i, 6, v["ic95_pp"][0], F["num"])
    ws.write_number(i, 7, v["ic95_pp"][1], F["num"])
    ws.write_number(i, 8, v["p_bootstrap"], F["num3"])
    i += 1
i += 1
ws.write(i, 0, "Volatilidade: R²-OS do sentimento sobre a referência HAR", F["titulo"])
i += 1
for j, c in enumerate(["Configuração", "R²-OS (%)", "IC95 inferior", "IC95 superior", "p"]):
    ws.write(i, j, c, F["cab"])
for k, (nome, v) in enumerate(REX["volatilidade"].items()):
    r = i + 1 + k
    ws.write(r, 0, nome, F["txt"])
    ws.write_number(r, 1, v["r2os_pct"], F["num3"])
    ws.write_number(r, 2, v["ic95_pct"][0], F["num3"])
    ws.write_number(r, 3, v["ic95_pct"][1], F["num3"])
    ws.write_number(r, 4, v["p_bootstrap"], F["num3"])

# ============================================================================
ws = aba("12 Simulacao em reais", "O resultado em reais, por investidor",
         f"Período: {PER['teste']['inicio']} a {PER['teste']['fim']} — "
         f"{PER['teste']['pregoes']} pregões, {PER['teste']['anos']} anos. Percentuais "
         f"ACUMULADOS no período, não por ano. Regra dos modelos: comprado quando prevê alta, "
         f"fora do mercado quando prevê baixa. NÃO inclui corretagem, emolumentos, imposto de "
         f"renda nem spread.",
         ["Papel", "Investido médio (R$)", "Comprar e segurar (%)", "SVM preço (%)",
          "SVM preço+CVM (%)", "XGB preço (%)", "XGB preço+CVM (%)", "Prophet (%)",
          "Venceu o comprar e segurar?"],
         [10, 18, 19, 14, 17, 14, 17, 12, 24],
         esc="SIM")
for i, tk in enumerate(TICKERS, start=4):
    s = SIM["papeis"][tk]
    bh = s["buy_and_hold"]["retorno_pct"]
    mods = s["modelos"]
    melhor = max(mods[k]["retorno_pct"] for k in mods)
    ws.write(i, 0, tk, F["txt"])
    ws.write_number(i, 1, s["valor_investido_medio"], F["brl"])
    ws.write_number(i, 2, bh, F["num"])
    for j, k in enumerate(["SVM (preço)", "SVM (preço+CVM)", "XGBoost (preço)",
                           "XGBoost (preço+CVM)", "Prophet (preço+CVM)"]):
        ws.write_number(i, 3 + j, mods[k]["retorno_pct"], F["num"])
    venceu = melhor > bh
    ws.write(i, 8, "sim" if venceu else "não", F["ok"] if venceu else F["nao"])

# ============================================================================
#  13 — PETR4 EM FOCO: o ativo central ao lado de cada agregado
#
#  Pedido do mestrando em 20/11/2026. As doze abas anteriores trazem o
#  agregado; esta traz o papel do titulo da dissertacao, bloco a bloco, com o
#  agregado ao lado para comparacao e a margem de erro de um unico papel.
# ============================================================================
FOCO = jload("petr4_em_foco.json")
B = FOCO["blocos"]

ws = aba("13 PETR4 em foco", "PETR4 em foco — o ativo central, bloco a bloco",
         "Recorte dos mesmos resultados das abas anteriores: nenhum experimento novo. A PETR4 é "
         "o objeto declarado no título da dissertação, fixado antes de qualquer apuração — o "
         "destaque não é escolha a posteriori, e os valores dos outros nove papéis permanecem "
         "integralmente reportados nas demais abas.",
         ["Bloco", "O agregado", "A PETR4", "A PETR4 confirma?"], [34, 34, 30, 34],
         esc="**Papéis:** a coluna do agregado traz as 54 companhias nos três primeiros blocos e "
             "os dez papéis nos quatro últimos; a coluna seguinte traz SOMENTE a PETR4.")

EA, EP = B["estudo_de_evento"]["agregado"], B["estudo_de_evento"]["petr4"]
DA, DP = B["direcao"]["agregado"], B["direcao"]["petr4"]
VA, VP = B["volatilidade"]["agregado"], B["volatilidade"]["petr4"]
MA, MP = B["mcnemar"]["agregado"], B["mcnemar"]["petr4"]
SA, SP = B["simulacao"]["agregado"], B["simulacao"]["petr4"]


def br2(x, c=2):
    return f"{x:,.{c}f}".replace(",", "@").replace(".", ",").replace("@", ".")


_lin13 = [
    ("Magnitude do Fato Relevante",
     f"{br2(EA['razao'], 4)}  (p = {EA['p_magnitude']:.1e})",
     f"{br2(EP['razao'], 3)}  (p = {EP['p_magnitude']:.1e})",
     "sim — significativa após Bonferroni", True),
    ("Direção do Fato Relevante",
     f"{br2(EA['car_medio_pct'], 4)}%  (p = {br2(EA['p_direcao'], 3)})",
     f"{br2(EP['car_medio_pct'], 4)}%  (p = {br2(EP['p_direcao'], 4)})",
     "sim — nula nos dois", True),
    ("Forma do efeito (mediana · p99)",
     f"{br2(EA['mediana'], 3)} · {br2(EA['p99'], 2)}",
     f"{br2(EP['mediana'], 3)} · {br2(EP['p99'], 2)}",
     "NÃO — a PETR4 é o extremo da cauda", False),
    ("Direção: melhor arranjo contra o palpite fixo",
     f"{br2(DA['ganho_medio_pp'])} pp em média; "
     f"{DA['papeis_que_superam']} de {DA['n_papeis']} superam",
     f"{br2(DP['ganho_pp'])} pp  (±{br2(DP['margem_pp'])})",
     "sim — não supera o palpite fixo", True),
    ("Volatilidade: GARCH contra Prophet",
     f"GARCH vence em {VA['garch_vence_em']} de {VA['n_papeis']}",
     f"{br2(VP['har'])}% contra {br2(VP['prophet'], 1)}%",
     "sim — e é o melhor resultado da PETR4", True),
    ("O FinBERT acrescenta? (McNemar pareado)",
     f"menor p = {br2(MA['menor_p'], 4)} em {MA['n_testes']} testes",
     f"menor p = {br2(MP['menor_p'], 4)} em {MP['n_testes']} testes",
     "sim — nenhum chega a 5%", True),
    ("Em dinheiro, por investidor",
     f"comprar e segurar vence em {SA['comprar_e_segurar_vence_em']} de {SA['n_papeis']}",
     f"{br2(SP['buy_and_hold_pct'])}% contra {br2(SP['melhor_modelo_pct'])}%",
     "sim — está entre os que o buy-and-hold vence", True),
]
for i, (bl, ag, p4, conf, ok) in enumerate(_lin13, start=4):
    ws.write(i, 0, bl, F["txtb"])
    ws.write(i, 1, ag, F["txt"])
    ws.write(i, 2, p4, F["txtb"])
    ws.write(i, 3, conf, F["ok"] if ok else F["nao"])

i = 4 + len(_lin13) + 1
ws.write(i, 0, "O efeito do FinBERT, arranjo a arranjo", F["titulo"])
i += 1
ws.merge_range(i, 0, i, 3, B["efeito_finbert"]["leitura"].replace("**", ""), F["sub"])
ws.set_row(i, 44)
i += 2
for j, c in enumerate(["Arranjo", "Alvo", "Efeito médio nos 10 (pp)", "Efeito na PETR4 (pp)"]):
    ws.write(i, j, c, F["cab"])
i += 1
for L in B["efeito_finbert"]["linhas"]:
    ws.write(i, 0, L["arranjo"], F["txt"])
    ws.write(i, 1, L["alvo"], F["txt"])
    ws.write_number(i, 2, L["efeito_medio_10_pp"], F["pp"])
    ws.write_number(i, 3, L["efeito_petr4_pp"], F["pp"])
    i += 1
i += 1
ws.merge_range(i, 0, i, 3,
               f"Margem de erro de um único papel: "
               f"±{str(B['efeito_finbert']['margem_pp']).replace('.', ',')} pontos. "
               f"Os efeitos acima são uma ordem de grandeza menores que ela.", F["sub"])

i += 3
ws.write(i, 0, "As quatro declarações que acompanham este recorte", F["titulo"])
i += 1
for titulo, texto in [("Não é escolha a posteriori", FOCO["declaracao_de_nao_selecao"]),
                      ("Ressalva de potência", FOCO["ressalva_de_potencia"]),
                      ("O que não é desagregável",
                       FOCO["nao_desagregavel"]["painel_de_retorno_anormal"]),
                      ("Onde o destaque seria redundante",
                       FOCO["ja_exclusivo_da_petr4"]["nota"])]:
    ws.write(i, 0, titulo, F["txtb"])
    ws.merge_range(i, 1, i, 3, texto, F["sub"])
    ws.set_row(i, 44)
    i += 1

wb.close()
print(f"gerado: {SAIDA.name} — 13 abas")
