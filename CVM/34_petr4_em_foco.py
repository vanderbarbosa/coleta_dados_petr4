# -*- coding: utf-8 -*-
# ==============================================================================
#   PETR4 EM FOCO — o valor do ativo central ao lado de cada agregado
#
#   PEDIDO (mestrando, 20/11/2026): "nas tabelas com resultados, colocar tambem
#   em destaque o resultado da PETR4, que e o papel central da pesquisa. Por
#   exemplo, na tabela do efeito do FinBERT o resultado apresenta a media dos
#   papeis; acho interessante destacar o valor apenas da PETR4 tambem."
#
#   O pedido procede: a dissertacao se chama "...do Ativo PETR4". Uma tabela
#   cujo unico numero e a media de dez papeis deixa o ativo do titulo invisivel.
#
#   TRES CONDICOES DE RIGOR, implementadas aqui e nao opcionais:
#
#   (1) NAO E ESCOLHA A POSTERIORI. A PETR4 e o objeto declarado no titulo da
#       dissertacao, fixado antes de qualquer resultado. Destacar o papel que
#       desse o melhor numero seria garimpo; destacar o papel do titulo, nao.
#       O JSON grava essa declaracao no campo `declaracao_de_nao_selecao` para
#       que ela apareca nos documentos, e nao fique so no entendimento tacito.
#
#   (2) CADA DESTAQUE VEM COM O SEU PROPRIO ADVERSARIO E A SUA PROPRIA MARGEM.
#       A classe majoritaria da PETR4 e 53,20%, diferente da dos outros papeis.
#       E a margem de erro de um unico papel e larga: +-4,07 pontos em todos os
#       pregoes e +-7,63 nos dias com evento. Um destaque sem esses dois
#       numeros convida a ler como achado o que e ruido.
#
#   (3) O DESTAQUE NAO PODE MELHORAR O RESULTADO. Na maior parte dos blocos o
#       numero da PETR4 e NULO ou PIOR que o agregado. E para aparecer assim.
#       O campo `leitura` de cada bloco diz isso em palavras, para que o
#       documento nao possa exibir o numero sem a sua interpretacao.
#
#   NAO DESAGREGAVEL: o painel de retorno anormal treina um modelo unico sobre
#   os dez papeis empilhados; nao existe "o numero da PETR4" ali, e o arquivo
#   registra isso em vez de inventar um.
#
#   Saida: CVM/dados/petr4_em_foco.json
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DADOS = AQUI / "dados"
ALVO = "PETR4"


def j(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


TOP = j("comparativo_top10_acoes.json")
PGX = j("prophet_vs_garch_svm_xgboost.json")
SIM = j("simulacao_reais_por_investidor.json")
EPP = j("estudo_evento_por_papel.json")
PAN = j("retorno_anormal_e_painel.json")
DCE = j("dias_com_evento.json")
MOV = j("quanto_a_noticia_move.json")
EV = j("estudo_evento_resultado.json")

TICKERS = list(PGX["papeis"].keys())


def media(xs):
    return sum(xs) / len(xs)


def nbr(x, c=0):
    """Numero no padrao brasileiro. Um replace global de ',' por '.' no texto
    inteiro trocava tambem as virgulas da frase — por isso a formatacao e
    feita aqui, so no numero."""
    return f"{x:,.{c}f}".replace(",", "@").replace(".", ",").replace("@", ".")


def main() -> None:
    print("=" * 78)
    print("PETR4 EM FOCO — o ativo central ao lado de cada agregado")
    print("=" * 78)

    res = {
        "alvo": ALVO,
        # ACENTUADO: estes dois textos sao copiados tal e qual para a planilha
        # e para o relatorio, que vao aos orientadores.
        "declaracao_de_nao_selecao": (
            "A PETR4 é o objeto declarado no título da dissertação, fixado antes da apuração "
            "de qualquer resultado. O destaque do seu valor ao lado do agregado não constitui "
            "seleção a posteriori: nenhum papel foi escolhido por apresentar o melhor número, "
            "e os valores dos demais papéis permanecem integralmente reportados."),
        "ressalva_de_potencia": (
            "O destaque é de UM papel, e a margem de erro de um papel é larga. No conjunto de "
            "teste da PETR4 ela é de ±{ic} pontos percentuais em todos os pregões e de "
            "±{ice} pontos nos pregões com divulgação na véspera. Diferenças menores que "
            "essa margem não se distinguem de ruído, e assim devem ser lidas."),
        "blocos": {},
    }

    _d = DCE["papeis"][ALVO]["direcao"]["SVM — só preço"]
    res["ressalva_de_potencia"] = res["ressalva_de_potencia"].format(
        ic=nbr(_d["todos_os_dias"]["ic95_meia_largura_pp"], 2),
        ice=nbr(_d["so_dias_com_evento"]["ic95_meia_largura_pp"], 2))

    # ── 1. estudo de evento por papel ────────────────────────────────────────
    e = EPP["papeis"][ALVO]
    lim = EPP["bonferroni"]["limiar"]
    sig = [t for t, v in EPP["papeis"].items() if v["magnitude"]["p"] < lim]
    res["blocos"]["estudo_de_evento"] = {
        "titulo": "Estudo de evento: a divulgação move o preço da PETR4?",
        "agregado": {
            "rotulo": f"média das {nbr(EV['n_fato_relevante'])} divulgações, 54 companhias",
            "razao": EV["magnitude"]["[0,+1]"]["Fato Relevante"]["razao"],
            "mediana": EV["cauda"]["p50"],
            "p99": EV["cauda"]["p99"],
            "car_medio_pct": EV["direcao"]["[0,+1]"]["Fato Relevante"]["car_medio_pct"],
            "p_direcao": EV["direcao"]["[0,+1]"]["Fato Relevante"]["p"],
            "p_magnitude": EV["magnitude"]["[0,+1]"]["Fato Relevante"]["p"],
        },
        "petr4": {
            "rotulo": f"{e['n_eventos']} Fatos Relevantes da PETR4",
            "n": e["n_eventos"],
            "razao": e["magnitude"]["razao_media"],
            "mediana": e["magnitude"]["mediana"],
            "p99": e["magnitude"]["p99"],
            "car_medio_pct": e["direcao"]["car_medio_pct"],
            "p_direcao": e["direcao"]["p"],
            "p_magnitude": e["magnitude"]["p"],
            "magnitude_significativa": bool(e["magnitude"]["p"] < lim),
            "direcao_significativa": bool(e["direcao"]["p"] < lim),
        },
        "limiar_bonferroni": lim,
        "leitura": (
            f"A dissociação do agregado se reproduz na PETR4: a magnitude é significativa "
            f"({e['magnitude']['razao_media']:.3f}, p = {e['magnitude']['p']:.2e}, abaixo do "
            f"limiar de {lim}) e a direção não é "
            f"(p = {e['direcao']['p']:.4f}). Mas a FORMA do efeito é diferente, e esta é a "
            f"ressalva de validade externa do trabalho: a PETR4 tem a MENOR mediana "
            f"({e['magnitude']['mediana']:.3f}, contra {EV['cauda']['p50']:.4f} do agregado) e "
            f"a MAIOR cauda ({e['magnitude']['p99']:.2f}, contra {EV['cauda']['p99']:.4f}). "
            f"O Fato Relevante típico da PETR4 move MENOS que um dia comum; o efeito médio vem "
            f"de poucos episódios. Entre os {len(sig)} papéis com magnitude significativa, a "
            f"PETR4 é o extremo."),
    }

    # ── 2. direcao: melhor arranjo contra a propria majoritaria ─────────────
    def melhor(tk):
        return max(m["acuracia"] for arm in TOP["papeis"][tk]["direcao"].values()
                   for m in arm.values())

    maj4 = TOP["papeis"][ALVO]["majoritaria_teste"]
    mel4 = melhor(ALVO)
    ganhos = [(melhor(t) - TOP["papeis"][t]["majoritaria_teste"]) * 100 for t in TICKERS]
    sup = sum(1 for g in ganhos if g > 0)
    res["blocos"]["direcao"] = {
        "titulo": "Direção: o melhor arranjo contra o palpite fixo",
        "agregado": {
            "rotulo": "os dez papéis",
            "ganho_medio_pp": round(media(ganhos), 2),
            "papeis_que_superam": sup,
            "n_papeis": len(TICKERS),
            "sobrevivem_a_bonferroni": 0,
        },
        "petr4": {
            "rotulo": "PETR4",
            "n_teste": TOP["papeis"][ALVO]["direcao"]["apenas preço"]["SVM-RBF"]["n_teste"],
            "majoritaria_pct": round(maj4 * 100, 2),
            "melhor_arranjo_pct": round(mel4 * 100, 2),
            "ganho_pp": round((mel4 - maj4) * 100, 2),
            "margem_pp": _d["todos_os_dias"]["ic95_meia_largura_pp"],
            "supera": bool(mel4 > maj4),
        },
        "leitura": (
            f"O melhor de todos os arranjos da PETR4 acerta {mel4 * 100:.2f}%, contra "
            f"{maj4 * 100:.2f}% de quem aposta sempre no lado mais frequente sem ler nada: "
            f"{(mel4 - maj4) * 100:+.2f} ponto. A PETR4 NÃO supera o seu próprio palpite fixo "
            f"em nenhum dos seis arranjos testados. E a margem de erro de um papel é de "
            f"±{_d['todos_os_dias']['ic95_meia_largura_pp']:.2f} pontos — a diferença está "
            f"dentro do ruído, de modo que o enunciado correto é de empate, não de derrota."),
    }

    # ── 3. o efeito do FinBERT, que foi o exemplo do pedido ─────────────────
    A = PGX["papeis"]
    pares = [("GARCH + SVM", "direcao", "SVM (preço)", "SVM (preço+CVM)", "acuracia", 100),
             ("GARCH + XGBoost", "direcao", "XGBoost (preço)", "XGBoost (preço+CVM)",
              "acuracia", 100),
             ("GARCH → HAR", "volatilidade", "HAR (GARCH, referência)", "HAR + CVM",
              "r2os_vs_ancorada", 1)]
    linhas = []
    for rot, alvo, sem, com, campo, esc in pares:
        ef = [(A[t][alvo]["arms"][com][campo] - A[t][alvo]["arms"][sem][campo]) * esc
              for t in TICKERS]
        ef4 = (A[ALVO][alvo]["arms"][com][campo] - A[ALVO][alvo]["arms"][sem][campo]) * esc
        linhas.append({
            "arranjo": rot,
            "alvo": "direção" if alvo == "direcao" else "volatilidade",
            "efeito_medio_10_pp": round(media(ef), 3),
            "melhorou_em": sum(1 for v in ef if v > 0),
            "efeito_petr4_pp": round(ef4, 3),
            "petr4_melhorou": bool(ef4 > 0),
        })
    res["blocos"]["efeito_finbert"] = {
        "titulo": "O efeito do FinBERT nos três arranjos",
        "linhas": linhas,
        "margem_pp": _d["todos_os_dias"]["ic95_meia_largura_pp"],
        "leitura": (
            "É o exemplo citado no pedido, e mostra por que o destaque importa: na PETR4 o "
            f"FinBERT dá {linhas[0]['efeito_petr4_pp']:+.2f} ponto no SVM e "
            f"{linhas[1]['efeito_petr4_pp']:+.2f} no XGBoost — **direções opostas no mesmo "
            f"papel, com os mesmos dados**, o que por si já caracteriza ruído. Os dois valores "
            f"são uma ordem de grandeza menores que a margem de ±"
            f"{_d['todos_os_dias']['ic95_meia_largura_pp']:.2f} pontos. E ambos partem de uma "
            f"base abaixo do palpite fixo da PETR4: discutir qual é maior é discutir qual dos "
            f"dois perde menos."),
    }

    # ── 4. volatilidade: GARCH contra Prophet ──────────────────────────────
    har = [A[t]["volatilidade"]["arms"]["HAR + CVM"]["r2os_vs_ancorada"] for t in TICKERS]
    pro = [A[t]["volatilidade"]["arms"]["Prophet (volatilidade+CVM)"]["r2os_vs_ancorada"]
           for t in TICKERS]
    v4 = A[ALVO]["volatilidade"]["arms"]
    res["blocos"]["volatilidade"] = {
        "titulo": "Volatilidade: GARCH contra Prophet",
        "agregado": {"rotulo": "os dez papéis",
                     "har_medio": round(media(har), 2),
                     "prophet_medio": round(media(pro), 2),
                     "garch_vence_em": sum(1 for a, b in zip(har, pro) if a > b),
                     "n_papeis": len(TICKERS)},
        "petr4": {"rotulo": "PETR4",
                  "har": v4["HAR + CVM"]["r2os_vs_ancorada"],
                  "prophet": v4["Prophet (volatilidade+CVM)"]["r2os_vs_ancorada"],
                  "mae_regua": v4["Ingênua ancorada (mesma info do Prophet)"]["mae"],
                  "mae_har": v4["HAR + CVM"]["mae"],
                  "mae_prophet": v4["Prophet (volatilidade+CVM)"]["mae"]},
        "leitura": (
            f"**É aqui que a PETR4 tem o seu melhor resultado, e o destaque mostra isso.** O "
            f"GARCH prevê o tamanho do sacolejo da PETR4 com R²-OS de "
            f"{v4['HAR + CVM']['r2os_vs_ancorada']:.2f}%: onde a régua erra "
            f"{v4['Ingênua ancorada (mesma info do Prophet)']['mae']:.4f} por dia, ele erra "
            f"{v4['HAR + CVM']['mae']:.4f} — cerca de um terço do erro. O Prophet, com a mesma "
            f"informação, erra {v4['Prophet (volatilidade+CVM)']['mae']:.4f}, pior que não "
            f"fazer nada. O resultado positivo da pesquisa também vale para o ativo central, e "
            f"não só na média dos dez."),
    }

    # ── 5. McNemar pareado ─────────────────────────────────────────────────
    CH = ["SVM-RBF — FR acrescenta sobre só preço?",
          "XGBoost — FR acrescenta sobre só preço?",
          "SVM-RBF — TODOS acrescentam sobre só preço?",
          "XGBoost — TODOS acrescentam sobre só preço?"]
    ps, novo, ant = [], 0, 0
    for d in TOP["papeis"].values():
        for k in CH:
            ps.append(d["mcnemar"][k]["p"])
            novo += d["mcnemar"][k]["acertos_so_do_novo"]
            ant += d["mcnemar"][k]["acertos_so_do_antigo"]
    m4 = TOP["papeis"][ALVO]["mcnemar"]
    p4 = [m4[k]["p"] for k in CH]
    n4 = sum(m4[k]["acertos_so_do_novo"] for k in CH)
    a4 = sum(m4[k]["acertos_so_do_antigo"] for k in CH)
    res["blocos"]["mcnemar"] = {
        "titulo": "O teste pareado: o sentimento acrescenta?",
        "agregado": {"rotulo": "os dez papéis", "n_testes": len(ps),
                     "menor_p": round(min(ps), 4), "abaixo_de_005": sum(1 for p in ps if p < 0.05),
                     "acertos_novo": novo, "acertos_antigo": ant},
        "petr4": {"rotulo": "PETR4", "n_testes": len(p4), "menor_p": round(min(p4), 4),
                  "abaixo_de_005": sum(1 for p in p4 if p < 0.05),
                  "acertos_novo": n4, "acertos_antigo": a4},
        "leitura": (
            f"Na PETR4 são {len(p4)} testes pareados e o menor valor-p é {min(p4):.4f} — "
            f"nenhum chega perto de 5%. Nas discordâncias, {n4} acertos exclusivos do braço "
            f"com sentimento contra {a4} do braço de preço: diferença de {n4 - a4} em "
            f"{n4 + a4}. O veredito do agregado vale, com a mesma clareza, para o ativo "
            f"central."),
    }

    # ── 6. simulacao em reais ──────────────────────────────────────────────
    s4 = SIM["papeis"][ALVO]
    melhor_mod = max(s4["modelos"].items(), key=lambda kv: kv[1]["retorno_pct"])
    nbh = sum(1 for t in TICKERS
              if SIM["papeis"][t]["buy_and_hold"]["resultado_reais"]
              > max(SIM["papeis"][t]["modelos"][k]["resultado_reais"]
                    for k in SIM["papeis"][t]["modelos"]))
    res["blocos"]["simulacao"] = {
        "titulo": "O resultado em dinheiro",
        "agregado": {"rotulo": "os dez papéis",
                     "comprar_e_segurar_vence_em": nbh, "n_papeis": len(TICKERS)},
        "petr4": {"rotulo": "PETR4",
                  "investido_medio": s4["valor_investido_medio"],
                  "buy_and_hold_pct": s4["buy_and_hold"]["retorno_pct"],
                  "melhor_modelo": melhor_mod[0],
                  "melhor_modelo_pct": melhor_mod[1]["retorno_pct"],
                  "diferenca_pct": round(melhor_mod[1]["retorno_pct"]
                                         - s4["buy_and_hold"]["retorno_pct"], 2),
                  "diferenca_reais": melhor_mod[1]["resultado_reais"]
                  - s4["buy_and_hold"]["resultado_reais"]},
        "leitura": (
            f"Na PETR4, comprar e segurar rendeu {s4['buy_and_hold']['retorno_pct']:.2f}% no "
            f"período de teste, contra {melhor_mod[1]['retorno_pct']:.2f}% do melhor modelo "
            f"({melhor_mod[0]}): o modelo ficou "
            f"{abs(melhor_mod[1]['retorno_pct'] - s4['buy_and_hold']['retorno_pct']):.2f} "
            f"pontos atrás. A ressalva obrigatória vale aqui como no agregado: sem custos, e "
            f"com acerto direcional perto de cara-ou-coroa o resultado em reais é em boa parte "
            f"sorte."),
    }

    # ── 7. dias com evento: o filtro que deveria ajudar ────────────────────
    d4 = DCE["papeis"][ALVO]
    res["blocos"]["dias_com_evento"] = {
        "titulo": "Restringir aos dias com divulgação na véspera",
        "petr4": {"rotulo": "PETR4", "n_teste": d4["n_teste"],
                  "n_com_evento": d4["n_com_evento"], "pct_com_evento": d4["pct_com_evento"],
                  "arms": {k: {"todos_pp": v["todos_os_dias"]["ganho_pp"],
                               "todos_margem_pp": v["todos_os_dias"]["ic95_meia_largura_pp"],
                               "evento_pp": v["so_dias_com_evento"]["ganho_pp"],
                               "evento_margem_pp": v["so_dias_com_evento"]
                               ["ic95_meia_largura_pp"]}
                           for k, v in d4["direcao"].items()}},
        "leitura": (
            f"Dos {d4['n_teste']} pregões de teste da PETR4, apenas {d4['n_com_evento']} "
            f"({d4['pct_com_evento']}%) têm divulgação na véspera. Restringir a eles **estreita "
            f"a amostra sem concentrar o sinal**: a margem de erro sobe de ±"
            f"{_d['todos_os_dias']['ic95_meia_largura_pp']:.2f} para ±"
            f"{_d['so_dias_com_evento']['ic95_meia_largura_pp']:.2f} pontos, e o efeito "
            f"procurado é de 2 a 3 pontos. É instrumento sem precisão para a pergunta — e é "
            f"esta a conclusão metodológica do trabalho, visível no próprio ativo central."),
    }

    # ── 8. o que NAO e desagregavel, declarado ─────────────────────────────
    res["nao_desagregavel"] = {
        "painel_de_retorno_anormal": (
            f"O painel treina um modelo único sobre os dez papéis empilhados "
            f"({nbr(PAN['n_painel'])} observações em {nbr(PAN['n_datas'])} datas), com efeito "
            f"de ativo. Não existe 'o número da PETR4' nesse arranjo: o que existe é o beta do "
            f"papel, {nbr(PAN['betas'][ALVO], 3)}, usado para descontar o Ibovespa. Reportar um "
            f"valor da PETR4 ali seria inventar desagregação onde o desenho não a produz."),
        "beta_petr4": PAN["betas"][ALVO],
    }

    # ── 9. o que ja e so da PETR4, para nao duplicar ───────────────────────
    res["ja_exclusivo_da_petr4"] = {
        "vespera": f"Quanto cada tipo de véspera move a PETR4 ({nbr(MOV['n'])} pregões)",
        "granger": "Causalidade de Granger do sentimento sobre retorno e volatilidade",
        "quantilica": "Regressão quantílica do retorno sobre o sentimento defasado",
        "corpus": "Todo o Capítulo 4 sobre o corpus de 261.960 notícias",
        "nota": ("Nestes blocos o destaque seria redundante: já são, por construção, "
                 "exclusivamente da PETR4, e a linha de escopo da tabela diz isso."),
    }

    # ── impressao ──────────────────────────────────────────────────────────
    for nome, b in res["blocos"].items():
        print(f"\n── {b['titulo']}")
        if "petr4" in b:
            for k, v in b["petr4"].items():
                if not isinstance(v, dict):
                    print(f"     {k:28} {v}")
        if "linhas" in b:
            for L in b["linhas"]:
                print(f"     {L['arranjo']:18} {L['alvo']:12} "
                      f"media10={L['efeito_medio_10_pp']:+.3f}  "
                      f"PETR4={L['efeito_petr4_pp']:+.3f}")
    print(f"\n  beta PETR4: {res['nao_desagregavel']['beta_petr4']}")

    saida = DADOS / "petr4_em_foco.json"
    saida.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n  gravado: dados/{saida.name}")


if __name__ == "__main__":
    main()
