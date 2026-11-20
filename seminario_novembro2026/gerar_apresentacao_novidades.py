# -*- coding: utf-8 -*-
# ==============================================================================
#  gerar_apresentacao_novidades.py
#
#  Gera Apresentacao_Novidades_Novembro2026.pptx: um deck AUTONOMO contendo SO
#  o que e novo em relacao ao seminario de julho/2026. Serve para submeter as
#  novidades aos orientadores; depois de validadas, elas entram na apresentacao
#  final (que e Apresentacao_Seminario_Novembro2026.pptx, com as 78 telas).
#
#  DECISAO DO ORIENTANDO (13/11/2026): fica FORA desta apresentacao e da
#  dissertacao a parte de COMO a hora dos comunicados foi obtida (o Protocolo
#  de Entrega e o Artigo 1). Sai o slide dedicado, sai a linha "Marcacao de
#  hora" do quadro comparativo e sai a contribuicao correspondente. Mantem-se
#  apenas a afirmacao de que os comunicados sao atribuidos ao pregao certo,
#  porque o lead-lag (usar so informacao anterior ao pregao) e estrutural ao
#  metodo e nao se sustenta sem ela.
#
#  Reaproveita os helpers de _ppt_nov.py trocando a apresentacao que eles
#  manipulam (o modulo guarda `prs` como global).
#
#  Uso: python gerar_apresentacao_novidades.py
# ==============================================================================
from pathlib import Path

from pptx import Presentation
from pptx.util import Pt

import _ppt as H
import _ppt_nov as N

AQUI = Path(__file__).resolve().parent
BASE = AQUI / "Apresentacao_Seminario_Novembro2026.pptx"
OUT = AQUI / "Apresentacao_Novidades_Novembro2026.pptx"

# redireciona os helpers de _ppt_nov para ESTA apresentacao
N.prs = Presentation(str(BASE))
prs = N.prs

A1, EV, PGX, PAN, REX, PER = N.A1, N.EV, N.PGX, N.PAN, N.REX, N.PER
TOP, SIM, TICKERS = N.TOP, N.SIM, N.TICKERS
num, pc, pp, pval = N.num, N.pc, N.pp, N.pval
JANELA, N_TESTE, ANOS = N.JANELA, N.N_TESTE, N.ANOS
EPP = N.jload("estudo_evento_por_papel.json")

# ============================================================================
#  1) SLIDES NOVOS (antes de qualquer remocao: os helpers usam slides de
#     referencia que serao apagados depois)
# ============================================================================

# ── 1.1 A correcao de multiplas comparacoes, explicada ──────────────────────
# O orientando leu o guia e nao entendeu este ponto. A falha era nao mostrar
# que o limiar corrigido NAO derruba tudo: a volatilidade passa com folga.
_LIM = 0.05 / 132
N.add_tabela(
    "Por que 132 testes mudam a régua",
    "o valor-p é a chance de o resultado ser sorte. O limiar usual de 5% aceita 1 chance em 20 de "
    "ser enganado — e isso vale para UM teste.",
    ["A aritmética do problema", "Número"],
    [["Testes acumulados na pesquisa", "**132**"],
     ["Falsos alarmes esperados a 5%, mesmo que NADA funcione", "**132 × 5% = 6,6**"],
     ["No conjunto dos 10 papéis: falsos esperados em 60 testes", "cerca de 3"],
     ["No conjunto dos 10 papéis: resultados com p < 0,05 que apareceram", "9"],
     ["**Limiar corrigido (Bonferroni): 0,05 ÷ 132**", f"**{num(_LIM, 6)}**"],
     ["Em palavras: a chance de ser sorte tem de ser menor que", f"**1 em {round(1 / _LIM):,}**"
      .replace(",", ".")]],
    depois_de="Rigor estatístico: o que foi endurecido",
    esc="**Papéis:** dez papéis na modelagem, nove no estudo de evento por papel — PETR4 em ambos",
    larguras=[6.4, 2.9], sz=13, alt_tab=3.1, top_tab=2.8, destaque={5, 6},
    nota="Comprar um bilhete de loteria e ganhar é um milagre; comprar 2.640 e ganhar uma vez é o "
         "esperado. O valor-p mede o espanto de UM bilhete.")

N.add_tabela(
    "E a régua corrigida não derruba tudo — é isso que dá força à conclusão",
    "o mesmo limiar aplicado aos dois alvos da pesquisa. Quem decide o destino de cada um é o "
    "dado, não o critério.",
    ["Resultado", "valor-p", f"Contra o limiar {num(_LIM, 6)}"],
    [["Magnitude do Fato Relevante (volatilidade)",
      pval(EV["magnitude"]["[0,+1]"]["Fato Relevante"]["p"]),
      "**passa — por 49 ordens de grandeza**"],
     ["Melhor resultado de direção (ABEV3, entre os 60 testes)", "0,0100",
      "**não passa — é 26 vezes fraco demais**"]],
    depois_de="Por que 132 testes mudam a régua",
    esc="**Papéis:** magnitude, nas 54 companhias do estudo de evento; direção, na ABEV3, melhor dos 60 testes",
    larguras=[4.6, 1.9, 3.8], sz=13, alt_tab=1.5, top_tab=2.9,
    nota="Se a correção derrubasse todos os resultados, a crítica cabível seria que o critério é "
         "severo demais. Ela deixa passar a volatilidade sem esforço e derruba só a direção.")

# ── 1.2 Proposta do Artigo 2 ────────────────────────────────────────────────
N.add_divisor("Proposta do Artigo 2", depois_de="Mensagem central")

N.novo_conteudo(
    "O artigo pedido: a PETR4 contra cinco papéis influentes",
    [("O pedido", "comparar os resultados obtidos para a PETR4 com os de outras cinco ações entre "
                  "as mais importantes e influentes da B3."),
     ("A lacuna que ele preenche",
      "a dissertação estuda um ativo; o estudo de evento reporta 56 papéis de forma agregada. "
      "Falta a camada intermediária — a comparação papel a papel, que diz se a PETR4 é típica ou "
      "atípica. É a pergunta que um avaliador externo formula, e hoje não tem resposta publicada."),
     ("Seleção indicada",
      "VALE3, ITUB4, SBSP3, BBDC4 e B3SA3 — peso na carteira teórica do Ibovespa, o mesmo "
      "critério objetivo já adotado na dissertação."),
     ("Duas ressalvas declaradas",
      "três dos seis papéis são financeiros (reflete o índice real, mas limita a leitura "
      "setorial); e BBDC4 (61 Fatos Relevantes) e B3SA3 (65) têm cerca de um oitavo dos eventos "
      "da PETR4 (537), logo intervalos mais largos."),
     ("Não exige experimento novo",
      "direção, volatilidade, efeito do FinBERT, betas e simulação econômica já estão medidos por "
      "papel. O estudo de evento desagregado saiu de recorte do arquivo que o estudo original já "
      "havia gravado — nada foi reestimado.")],
    depois_de="Proposta do Artigo 2", sz_label=16, sz_desc=13, space=10)

_lin = []
for tk, v in EPP["papeis"].items():
    sig = v["magnitude"]["p"] < EPP["bonferroni"]["limiar"]
    _lin.append([f"**{tk}**" if tk == "PETR4" else tk,
                 str(v["n_eventos"]),
                 num(v["direcao"]["p"], 3),
                 num(v["magnitude"]["razao_media"], 3),
                 "**sim**" if sig else "não",
                 num(v["magnitude"]["mediana"], 3),
                 num(v["magnitude"]["p99"], 2)])
N.add_tabela(
    "O resultado preliminar, por papel",
    "Fatos Relevantes, janela do dia e do seguinte. RAZÃO = quanto o papel se move em relação a "
    "um dia comum seu (1,000 = normal). MEDIANA = o evento típico. p99 = a cauda.",
    ["Papel", "n", "p direção", "Razão", "Magnitude significativa?", "Mediana", "p99"],
    _lin,
    depois_de="O artigo pedido: a PETR4 contra cinco papéis influentes",
    esc="EPP",
    larguras=[1.1, 0.8, 1.3, 1.1, 2.6, 1.3, 1.0], sz=12, alt_tab=3.9, top_tab=2.8,
    nota=f"Limiar de Bonferroni desta família: {num(EPP['bonferroni']['limiar'], 6)} "
         f"({EPP['bonferroni']['n_testes']} testes). ABEV3 excluída: só "
         f"{EPP['nao_avaliaveis']['ABEV3']['n_eventos']} Fatos Relevantes, abaixo do mínimo de 30 "
         f"fixado antes da apuração. Rotina: CVM/31_estudo_evento_por_papel.py.")

_sig = [t for t, v in EPP["papeis"].items()
        if v["magnitude"]["p"] < EPP["bonferroni"]["limiar"]]
N.novo_conteudo(
    "Os três achados que o artigo tem a oferecer",
    [("1 · A dissociação se reproduz, e com robustez",
      f"após a correção, a magnitude é significativa em **{len(_sig)} dos {len(EPP['papeis'])} "
      f"papéis avaliáveis** e a direção em **nenhum**. O nulo direcional da PETR4 é regra entre "
      f"os papéis de maior peso, não peculiaridade dela."),
     ("2 · E este é o conteúdo próprio: a cauda é heterogênea, e a PETR4 é o extremo",
      f"entre os significativos, a PETR4 reúne a MENOR mediana "
      f"({num(EPP['papeis']['PETR4']['magnitude']['mediana'], 3)}) e o MAIOR percentil 99 "
      f"({num(EPP['papeis']['PETR4']['magnitude']['p99'], 2)}). Em VALE3, ITUB4, SBSP3 e BBDC4 a "
      f"mediana fica ACIMA de 1 — nesses papéis o Fato Relevante típico já move mais que um dia "
      f"comum; na PETR4 o evento típico move MENOS, e o efeito médio vem todo de uma minoria."),
     ("A consequência, que convém declararmos nós mesmos",
      "a dissertação elegeu justamente o ativo em que o efeito é mais concentrado na cauda. Isso "
      "ajuda a explicar por que a previsão direcional diária fracassou de forma tão limpa na "
      "PETR4 — e é uma ressalva de validade externa que deve ser enunciada por nós, não por um "
      "arguidor."),
     ("3 · Um falso positivo exemplar",
      f"ITSA4 apresenta direção com p = {num(EPP['papeis']['ITSA4']['direcao']['p'], 3)}, abaixo "
      f"de 0,05, que NÃO sobrevive ao limiar corrigido. É exatamente o resultado que um desenho "
      f"sem correção para múltiplas comparações publicaria como descoberta."),
     ("O que depende dos senhores",
      "a seleção dos cinco papéis; se desagregar um estudo já executado conta como experimento "
      "novo; veículo e idioma; autoria; e como os dois artigos se citam.")],
    depois_de="O resultado preliminar, por papel", sz_label=15, sz_desc=12.5, space=7)

# Os dois slides da PETR4 NAO sao criados aqui: este deck deriva de
# Apresentacao_Seminario_Novembro2026.pptx, onde eles ja existem. Cria-los de
# novo os duplicaria. O que este arquivo precisa fazer e inclui-los na lista
# branca MANTER, mais abaixo, para que nao sejam apagados.

# ============================================================================
#  2) EDICOES — capa, agenda e remocao das referencias ao metodo da hora
# ============================================================================
cap = prs.slides[0]
H.set_title_text(H.find_title(cap),
                 "Atualização da pesquisa desde o seminário de julho de 2026")
for sh in cap.shapes:
    if sh.has_text_frame and sh.text_frame.text.strip().startswith("Seminário de Acompanhamento"):
        p0 = sh.text_frame.paragraphs[0]
        if p0.runs:
            p0.runs[0].text = ("Apenas as novidades, para validação dos orientadores · "
                               "novembro de 2026")
        break

N.troca_corpo(
    "Estrutura da Apresentação",
    [("Para que serve esta apresentação",
      "submeter aos orientadores SOMENTE o que é novo em relação ao seminário de julho de 2026. "
      "Validadas as novidades, elas entram na apresentação final."),
     ("1 · A evolução desde julho", "a fonte oficial da CVM, dez ativos, o novo alvo e o rigor "
                                    "estatístico."),
     ("2 · Resultados dos experimentos", "o que foi medido e o que resistiu ao teste."),
     ("3 · Conclusões", "resposta a cada pergunta de pesquisa e veredito das hipóteses."),
     ("4 · Proposta do Artigo 2", "a comparação da PETR4 com cinco papéis influentes da B3, "
                                  "conforme solicitado."),
     ("5 · Cronograma e defesa", "as etapas restantes e a data prevista: março de 2027.")],
    novo_titulo="O que esta apresentação cobre", sz_label=16, sz_desc=14, space=11)

# ── remove a linha "Marcacao de hora" do quadro comparativo ─────────────────
_i = H.slide_index_by_text(prs, "O que mudou desde julho")
for sh in prs.slides[_i].shapes:
    if sh.has_table:
        for row in list(sh.table.rows):
            if row.cells[0].text.strip() == "Marcação de hora":
                row._tr.getparent().remove(row._tr)

# ── tira a procedencia pela hora oficial da nota do slide de FR x CM ────────
_i = H.slide_index_by_text(prs, "A lei acerta")
for sh in prs.slides[_i].shapes:
    if sh.has_text_frame and "hora oficial de entrega" in sh.text_frame.text:
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                r.text = r.text.replace(
                    ", com hora oficial de entrega.", ".").replace(
                    "com hora oficial de entrega. ", "")

# ── a nota de FR x CM citava o Artigo 1 como fonte; cita-se o estudo. E
#    declara-se o recorte apos o fechamento, que o orientando confirmou em
#    13/11/2026 ser o desenho da pesquisa desde o inicio — afirmar o recorte
#    e correto; o que fica fora e COMO a hora foi obtida.
for sh in prs.slides[H.slide_index_by_text(prs, "A lei acerta")].shapes:
    if sh.has_text_frame and "Fonte: Artigo 1" in sh.text_frame.text:
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                r.text = r.text.replace(
                    "Fonte: Artigo 1,",
                    "Fonte: estudo de evento nos comunicados da CVM divulgados APÓS O FECHAMENTO "
                    "do pregão, como em toda a pesquisa —")

# ── cronograma: a linha do Artigo 1 trata da divulgacao obrigatoria, cujo
#    nucleo e o metodo da hora. Passa a cobrir os dois artigos, sem nomear o
#    assunto que ficou de fora, e ganha a janela do Artigo 2.
for sh in prs.slides[H.slide_index_by_text(prs, "Cronograma até a defesa")].shapes:
    if sh.has_table:
        for row in sh.table.rows:
            if row.cells[0].text.strip().startswith("6 · Artigo 1"):
                def _escreve(cel, txt):
                    cel.text = ""
                    r = cel.text_frame.paragraphs[0].add_run()
                    r.text = txt
                    r.font.size = Pt(12)

                _escreve(row.cells[0], "6 · Artigos — redação, revisão e submissão")
                # acrescenta fev/27, para abranger o Artigo 2
                if not row.cells[4].text.strip():
                    _escreve(row.cells[4], "■")

# ── reescreve as contribuicoes sem o metodo da hora ────────────────────────
N.troca_corpo(
    "Contribuições consolidadas",
    [("1 · Pipeline reprodutível em português",
      "coleta com marcação temporal, FinBERT-PT-BR, GARCH(1,1), fusão de dados e classificação, "
      "documentado e auditável de ponta a ponta."),
     ("2 · O efeito de cauda, medido e generalizado",
      f"a presunção legal de relevância é válida em média ({num(EV['cauda']['media'], 3)}×) e "
      f"falsa na maioria dos casos individuais (mediana {num(EV['cauda']['p50'], 3)}×). "
      f"Demonstrado em {A1['n_papeis']} papéis, e sem usar modelo de sentimento nenhum."),
     ("3 · Um resultado nulo robusto, que é contribuição e não ausência dela",
      "a imprevisibilidade da direção diária foi estabelecida em 10 dos papéis mais líquidos do "
      "Ibovespa, com correção para múltiplas comparações — padrão de rigor que boa parte da "
      "literatura da área não aplica."),
     ("4 · Evidência de que a frequência vale mais que a sofisticação",
      "reancorar a previsão todo dia vale +90% a +94% de R²-OS; trocar de modelo, muito menos. "
      "É um critério prático para decidir onde investir esforço computacional."),
     ("5 · A comparação papel a papel",
      "objeto do Artigo 2 proposto adiante: a dissociação entre direção e magnitude se reproduz "
      "nos papéis de maior peso, mas a concentração na cauda é heterogênea.")],
    sz_label=16, sz_desc=13, space=8)

# ============================================================================
#  3) REMOCAO — fica so o que e novo
# ============================================================================
MANTER = [
    "Atualização da pesquisa desde o seminário de julho de 2026",
    "O que esta apresentação cobre",
    # bloco 1 — evolucao (sem "O relogio da CVM")
    "A Evolução desde Julho de 2026",
    "O que mudou desde julho",
    "A nova fonte: dados abertos da CVM",
    "De um ativo para dez — e por quê",
    "A medição do alvo: também sobre o retorno anormal",
    "Rigor estatístico: o que foi endurecido",
    "Por que 132 testes mudam a régua",
    "E a régua corrigida não derruba tudo — é isso que dá força à conclusão",
    # bloco 2 — resultados novos
    "Resultados dos Experimentos",
    "Estudo de evento na CVM — o que o comunicado faz com o preço",
    "A leitura do estudo de evento",
    "A lei acerta: Fato Relevante × Comunicado ao Mercado",
    "O efeito de cauda — a mediana desmente a média",
    "Em quanto por cento a notícia move a PETR4",
    "Nenhum sinal isolado funciona — só a combinação",
    "Direção nos dez papéis — o melhor braço de cada um",
    "Sessenta testes, e o que sobra depois da correção",
    "Volatilidade: GARCH × Prophet — dez a zero",
    "Por que o Prophet falha — e por que isso FORTALECE o método",
    "A pergunta da dissertação: o FinBERT acrescenta?",
    "“Melhorou em 5 de 10” é exatamente o que uma moeda produz",
    "O que isso dá em dinheiro, por investidor",
    "Quatro tentativas de concentrar o sinal — todas negativas",
    "O padrão das quatro tentativas — e a lição que fica",
    "Trocar o alvo inverte o sinal dos resultados",
    "O que a troca de alvo significa — e o que NÃO significa",
    # os dois slides da PETR4: MANTER e lista branca, o que nao esta nela some
    "PETR4 em foco: o ativo da dissertação, bloco a bloco",
    "O que o foco na PETR4 revela — e o que ele não permite dizer",
    # bloco 3 — conclusoes
    "Conclusões",
    "Resposta a cada pergunta de pesquisa",
    "Veredito das hipóteses",
    "O gargalo: raridade do evento, não sofisticação do modelo",
    "Limitações e ameaças à validade — declaradas",
    "Contribuições consolidadas",
    "Mensagem central",
    # bloco 4 — Artigo 2
    "Proposta do Artigo 2",
    "O artigo pedido: a PETR4 contra cinco papéis influentes",
    "O resultado preliminar, por papel",
    "Os três achados que o artigo tem a oferecer",
    # bloco 5 — cronograma e encerramento
    "Cronograma e Defesa",
    "Cronograma até a defesa",
    "Defesa prevista: março de 2027",
    "Obrigado.",
    "Fim",
]

titulos = [H.title_text(s).strip() for s in prs.slides]
faltando = [t for t in MANTER if t not in titulos]
if faltando:
    raise SystemExit("titulos da lista MANTER que nao existem no deck:\n  " + "\n  ".join(faltando))

for i in range(len(titulos) - 1, -1, -1):   # de tras para frente: indices nao deslocam
    if titulos[i] not in MANTER:
        H.delete_slide(prs, i)

prs.save(str(OUT))
print(f"gerado: {OUT.name} — {len(prs.slides._sldIdLst)} slides")
for i, s in enumerate(prs.slides, 1):
    print(f"  {i:3} {H.title_text(s)[:66]}")
