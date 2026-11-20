# -*- coding: utf-8 -*-
# ==============================================================================
#  acrescentar_petr4_no_deck_editado.py — insere os dois slides "PETR4 em foco"
#  num .pptx editado a mao, que por isso NAO pode ser regerado.
#
#  Os tres decks gerados por script ja recebem os slides no proprio gerador. O
#  deck que o mestrando editou a mao perderia as edicoes se fosse regerado,
#  entao recebe os mesmos dois slides por aqui, construidos com o mesmo
#  toolkit e a partir do mesmo JSON — nao ha numero digitado.
#
#  E idempotente: se os slides ja existem, nao duplica. Faz copia de seguranca
#  antes de gravar e confere que a contagem subiu exatamente de dois.
#
#  Uso:  python acrescentar_petr4_no_deck_editado.py [arquivo.pptx]
# ==============================================================================
from __future__ import annotations

import shutil
import sys
from datetime import date
from pathlib import Path

from pptx import Presentation

import _ppt as H
import _ppt_nov as N

AQUI = Path(__file__).resolve().parent
PADRAO = AQUI / "Apresentacao_Novidades_Novembro2026_v2.pptx"

T_TAB = "PETR4 em foco: o ativo da dissertação, bloco a bloco"
T_TXT = "O que o foco na PETR4 revela — e o que ele não permite dizer"
# ancora: o ultimo slide de resultados, antes do divisor de Conclusoes
ANCORA = "O que a troca de alvo significa — e o que NÃO significa"


def main() -> None:
    alvo = Path(sys.argv[1]) if len(sys.argv) > 1 else PADRAO
    if not alvo.exists():
        raise SystemExit(f"nao encontrado: {alvo}")

    prs = Presentation(str(alvo))
    titulos = [H.title_text(s).strip() for s in prs.slides]
    if T_TAB in titulos:
        print(f"  {alvo.name} ja tem os slides da PETR4 — nada a fazer")
        return
    if ANCORA not in titulos:
        raise SystemExit(f"ancora ausente neste deck: {ANCORA!r}")
    # o deck aparado a mao pode nao ter o molde padrao ("Perguntas de
    # Pesquisa"); nesse caso usa-se um slide de conteudo que exista nele.
    molde = next((t for t in (N.MOLDE, ANCORA, "Resposta a cada pergunta de pesquisa")
                  if t in titulos), None)
    if molde is None:
        raise SystemExit("nenhum slide-molde disponivel neste deck")
    N.MOLDE = molde
    print(f"  slide-molde: {molde!r}")

    bkp = alvo.with_name(f"{alvo.stem}_BACKUP_{date.today():%Y%m%d}{alvo.suffix}")
    if not bkp.exists():
        shutil.copy2(alvo, bkp)
        print(f"  copia de seguranca: {bkp.name}")
    else:
        print(f"  copia de seguranca ja existia: {bkp.name}")

    antes = len(prs.slides._sldIdLst)
    N.prs = prs   # redireciona o toolkit para ESTE deck

    num, pc, pp = N.num, N.pc, N.pp
    FOCO = N.FOCO
    B = FOCO["blocos"]
    EA, EP = B["estudo_de_evento"]["agregado"], B["estudo_de_evento"]["petr4"]
    DA, DP = B["direcao"]["agregado"], B["direcao"]["petr4"]
    VA, VP = B["volatilidade"]["agregado"], B["volatilidade"]["petr4"]
    MA, MP = B["mcnemar"]["agregado"], B["mcnemar"]["petr4"]
    SA, SP = B["simulacao"]["agregado"], B["simulacao"]["petr4"]

    N.add_tabela(
        T_TAB,
        "os blocos anteriores reportam o agregado. A dissertação é sobre a PETR4 — esta tabela "
        "diz, em cada bloco, quanto deu no ativo central.",
        ["Bloco", "O agregado", "A PETR4", "Confirma?"],
        [["Magnitude do Fato Relevante", f"{num(EA['razao'], 3)}×", f"{num(EP['razao'], 3)}×",
          "sim"],
         ["Direção do Fato Relevante", f"{pc(EA['car_medio_pct'], 3, True)} · nula",
          f"{pc(EP['car_medio_pct'], 3, True)} · nula", "sim"],
         ["Mediana · cauda (p99)", f"{num(EA['mediana'], 3)} · {num(EA['p99'], 2)}",
          f"{num(EP['mediana'], 3)} · {num(EP['p99'], 2)}", "NÃO"],
         ["Direção: melhor arranjo",
          f"{DA['papeis_que_superam']} de {DA['n_papeis']} superam",
          f"{pp(DP['ganho_pp'])}  (±{num(DP['margem_pp'], 2)})", "sim"],
         ["Volatilidade: GARCH × Prophet",
          f"GARCH vence {VA['garch_vence_em']} de {VA['n_papeis']}",
          f"{pc(VP['har'], 1, True)} × {pc(VP['prophet'], 1, True)}", "sim"],
         ["O FinBERT acrescenta?", f"menor p = {num(MA['menor_p'], 4)}",
          f"menor p = {num(MP['menor_p'], 4)}", "sim"],
         ["Em dinheiro",
          f"segurar vence em {SA['comprar_e_segurar_vence_em']} de {SA['n_papeis']}",
          f"{pc(SP['buy_and_hold_pct'], 1, True)} × {pc(SP['melhor_modelo_pct'], 1, True)}",
          "sim"]],
        depois_de=ANCORA,
        esc="**Papéis:** o agregado traz as 54 companhias nos três primeiros blocos e os dez "
            "papéis nos quatro últimos; a coluna seguinte, SOMENTE a PETR4",
        larguras=[3.3, 3.2, 2.8, 1.3], sz=12, alt_tab=3.7, top_tab=2.8, destaque={3},
        size_titulo=28,
        nota=f"Em 6 dos 7 blocos a PETR4 confirma o agregado. A PETR4 é o ativo do TÍTULO, "
             f"fixado antes de qualquer resultado: o destaque não é escolha a posteriori. "
             f"Margem de um único papel: ±{num(DP['margem_pp'], 2)} pontos.")

    ev_margem = B["dias_com_evento"]["petr4"]["arms"]["SVM — só preço"]["evento_margem_pp"]
    N.novo_conteudo(
        T_TXT,
        [("Confirma em 6 de 7",
          "a magnitude existe e é significativa, a direção é nula, o sentimento não acrescenta "
          "e a volatilidade é previsível. O resultado não é artefato de média."),
         ("Diverge em 1, e é o mais importante",
          f"a PETR4 tem a MENOR mediana ({num(EP['mediana'], 3)}) e a MAIOR cauda "
          f"({num(EP['p99'], 2)}): o Fato Relevante típico dela move MENOS que um dia comum."),
         ("A consequência, que declaramos nós mesmos",
          "a dissertação elegeu justamente o ativo em que o efeito é mais concentrado na cauda "
          "— e isso ajuda a explicar por que a previsão diária fracassou nela de forma tão "
          "limpa."),
         ("Não é escolha a posteriori",
          "a PETR4 é o ativo do título, fixado antes da apuração. Os outros nove permanecem "
          "integralmente reportados."),
         ("A ressalva de potência",
          f"é UM papel: margem de ±{num(DP['margem_pp'], 2)} pontos em todos os pregões e de "
          f"±{num(ev_margem, 2)} nos dias com divulgação. Diferença menor que isso é ruído."),
         ("O que não é desagregável",
          f"o painel treina um modelo único sobre as dez ações empilhadas. O que a PETR4 tem "
          f"ali é o seu β = {num(FOCO['nao_desagregavel']['beta_petr4'], 3)}.")],
        depois_de=T_TAB, sz_label=16, sz_desc=13, space=7)

    depois = len(prs.slides._sldIdLst)
    if depois != antes + 2:
        raise SystemExit(f"PARANDO: esperava {antes + 2} slides, obtive {depois}")

    prs.save(str(alvo))
    novos = [i for i, s in enumerate(prs.slides, 1)
             if H.title_text(s).strip() in (T_TAB, T_TXT)]
    print(f"  {alvo.name}: {antes} -> {depois} slides; PETR4 nos slides {novos}")


if __name__ == "__main__":
    main()
