# -*- coding: utf-8 -*-
# ==============================================================================
#   JANELAS DO ESTUDO DE EVENTO — o que cada uma mede, e a decomposicao dia a dia
#
#   O orientando leu a tabela de direcao e magnitude e perguntou, com razao:
#   "entendi que [0,+1] e o dia do evento e o seguinte, mas e o restante das
#   janelas? Por que elas estao la? Qual a relevancia delas?"
#
#   A resposta tem duas partes, e a segunda nao estava escrita em lugar nenhum:
#
#   (a) cada janela responde a uma pergunta diferente — reacao imediata,
#       reacao com a hora de entrega absorvida, vazamento e persistencia;
#
#   (b) como a razao de magnitude e uma MEDIA POR DIA (03_estudo_de_evento.py
#       grava ABS = np.abs(ar).mean()), e nao uma soma como o CAR, as quatro
#       janelas podem ser resolvidas num sistema linear que devolve o valor de
#       CADA DIA separadamente:
#
#           razao[0]      = r0
#           razao[0,+1]   = (r0 + r1) / 2
#           razao[-1,+1]  = (rm1 + r0 + r1) / 3
#           razao[0,+5]   = (r0 + r1 + r2 + r3 + r4 + r5) / 6
#
#       logo:  r1  = 2*razao[0,+1] - razao[0]
#              rm1 = 3*razao[-1,+1] - 2*razao[0,+1]
#              media de r2..r5 = (6*razao[0,+5] - 2*razao[0,+1]) / 4
#
#   A decomposicao e calculada na SUBAMOSTRA COMUM — so eventos com as quatro
#   janelas completas — porque a identidade linear acima so vale se as quatro
#   medias vierem dos mesmos eventos. Usar as amostras cheias de cada janela
#   (4.470, 4.470, 4.468 e 4.467 Fatos Relevantes) introduziria um erro
#   pequeno mas gratuito.
#
#   CONFERENCIA: o script recalcula as quatro razoes medias da subamostra e as
#   compara com os valores publicados em estudo_evento_resultado.json. Se a
#   diferenca passar de TOLERANCIA, para e avisa, em vez de gravar numero que
#   nao reconcilia com o que ja esta nos documentos.
#
#   Saida: CVM/dados/janelas_do_evento.json
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent
DADOS = AQUI / "dados"

# o mesmo fator de 03_estudo_de_evento.py: converte o desvio-padrao no valor
# absoluto esperado de uma normal, E|X| = sigma*sqrt(2/pi). Sem ele a razao sai
# 1,2533 vez menor e nao reconcilia com o 1,3253 publicado.
K = float(np.sqrt(2.0 / np.pi))

JANELAS = ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]
CATEGORIAS = ["Fato Relevante", "Comunicado ao Mercado"]

# a razao media da subamostra comum nao e identica a da amostra cheia de cada
# janela, porque alguns eventos perdem uma janela e nao as outras. A diferenca
# observada em 20/11/2026 e de 0,0008 no pior caso.
TOLERANCIA = 0.005

# o que cada janela responde. Texto, nao numero — fica aqui para que o
# documento, o slide e a planilha leiam a MESMA frase.
PAPEL_DA_JANELA = {
    "[0]": {
        "dias": "só o dia da divulgação",
        "pergunta": "o mercado reage no mesmo pregão?",
        "porque": "É a janela mais estreita possível, e serve de piso: qualquer reação "
                  "que apareça aqui não pode ser atribuída a nada que tenha acontecido depois. "
                  "O limite dela é o horário de entrega — num documento entregue depois das 17h, "
                  "o pregão do dia já fechou antes de a informação existir.",
    },
    "[0,+1]": {
        "dias": "o dia da divulgação e o pregão seguinte",
        "pergunta": "qual é a reação, sem depender da hora em que o documento foi entregue?",
        "porque": "É a janela PRINCIPAL do trabalho. A CVM não controla a hora da entrega: um "
                  "documento das 8h é precificado no próprio dia, e um das 17h50 só na manhã "
                  "seguinte. Esta janela contém a reação nos dois casos, e é por isso que foi "
                  "adotada como principal — não por dar o número mais alto.",
    },
    "[-1,+1]": {
        "dias": "a véspera, o dia da divulgação e o pregão seguinte",
        "pergunta": "o preço já havia se mexido ANTES de o documento sair?",
        "porque": "É o teste de vazamento e de antecipação. Se a informação escapasse antes da "
                  "divulgação oficial, o movimento começaria no dia −1 e esta janela mediria "
                  "MAIS que a principal. Mede menos.",
    },
    "[0,+5]": {
        "dias": "o dia da divulgação e a semana seguinte de pregões",
        "pergunta": "o efeito persiste, ou acaba logo?",
        "porque": "É o teste de persistência, o análogo do drift pós-anúncio da literatura de "
                  "resultados contábeis. Se houvesse arrastamento, a razão por dia se "
                  "manteria ao longo da semana. Ela cai.",
    },
}


def main() -> None:
    print("=" * 78)
    print("JANELAS DO ESTUDO DE EVENTO — decomposicao dia a dia da razao de magnitude")
    print("=" * 78)

    pub = json.loads((DADOS / "estudo_evento_resultado.json").read_text(encoding="utf-8"))
    ev = pd.read_csv(DADOS / "_ar_por_evento.csv")

    cols_abs = [f"ABS{j}" for j in JANELAS]
    cols_car = [f"CAR{j}" for j in JANELAS]
    faltando = [c for c in cols_abs + cols_car + ["sigma_est"] if c not in ev.columns]
    if faltando:
        raise SystemExit(f"colunas ausentes em _ar_por_evento.csv: {faltando}")

    comum = ev.dropna(subset=cols_abs + ["sigma_est"])
    print(f"\n  eventos no arquivo .................. {len(ev):,}")
    print(f"  com as quatro janelas completas ..... {len(comum):,}")
    print(f"  companhias ......................... {ev['Ticker'].nunique()}")

    res = {
        "fonte": "dados/_ar_por_evento.csv, gravado por 03_estudo_de_evento.py",
        "nota": ("decomposicao dia a dia da razao de magnitude, obtida do sistema linear das "
                 "quatro janelas. Nenhum modelo foi reestimado: a razao de magnitude e uma "
                 "media POR DIA, e isso basta para resolver cada dia separadamente."),
        "n_companhias": int(ev["Ticker"].nunique()),
        "n_eventos_arquivo": int(len(ev)),
        "n_subamostra_comum": int(len(comum)),
        "k_sqrt_2_sobre_pi": round(K, 6),
        "papel_da_janela": PAPEL_DA_JANELA,
        "por_categoria": {},
        "conferencia": {},
    }

    for cat in CATEGORIAS:
        s = comum[comum["Categoria"] == cat]
        if len(s) < 30:
            print(f"\n  {cat}: {len(s)} eventos — abaixo de 30, nao decomposto")
            continue

        r = {j: float((s[f"ABS{j}"] / (s["sigma_est"] * K)).mean()) for j in JANELAS}

        # conferencia contra o que ja esta publicado nos documentos
        conf = {}
        for j in JANELAS:
            pb = pub["magnitude"][j][cat]["razao"]
            dif = abs(r[j] - pb)
            conf[j] = {"subamostra_comum": round(r[j], 4), "publicado": pb,
                       "diferenca": round(dif, 5)}
            if dif > TOLERANCIA:
                raise SystemExit(
                    f"\n  PARANDO: {cat} janela {j} — subamostra {r[j]:.4f} contra publicado "
                    f"{pb:.4f}, diferenca {dif:.5f} acima da tolerancia {TOLERANCIA}. "
                    f"Conferir 03_estudo_de_evento.py antes de gravar.")
        res["conferencia"][cat] = conf

        d0 = r["[0]"]
        d1 = 2 * r["[0,+1]"] - r["[0]"]
        dm1 = 3 * r["[-1,+1]"] - 2 * r["[0,+1]"]
        d2a5 = (6 * r["[0,+5]"] - 2 * r["[0,+1]"]) / 4

        # CAR e SOMA, nao media: por isso nao se decompoe do mesmo jeito, e a
        # comparacao entre janelas precisa dizer isso em voz alta.
        car = {j: float(s[f"CAR{j}"].dropna().mean() * 100) for j in JANELAS}

        res["por_categoria"][cat] = {
            "n": int(len(s)),
            "razao_por_janela": {j: round(r[j], 4) for j in JANELAS},
            "car_medio_pct_por_janela": {j: round(car[j], 4) for j in JANELAS},
            "razao_por_dia": {
                "dia -1": round(dm1, 4),
                "dia 0": round(d0, 4),
                "dia +1": round(d1, 4),
                "dias +2 a +5 (media)": round(d2a5, 4),
            },
            "dia_de_pico": "dia +1" if d1 > d0 else "dia 0",
        }

        print(f"\n  {cat}  (n = {len(s):,})")
        print(f"    {'janela':>9} | {'razao':>7} | {'publicado':>9} | {'dif':>7}")
        print("    " + "-" * 42)
        for j in JANELAS:
            c = conf[j]
            print(f"    {j:>9} | {c['subamostra_comum']:>7.4f} | {c['publicado']:>9.4f} | "
                  f"{c['diferenca']:>7.5f}")
        print(f"    decomposicao por dia:")
        for k, v in res["por_categoria"][cat]["razao_por_dia"].items():
            print(f"      {k:<24} {v:>7.4f}")
        print(f"    pico: {res['por_categoria'][cat]['dia_de_pico']}")

    # ── a leitura que nao pode faltar nos documentos ─────────────────────────
    #  ACENTUADO de proposito: estes textos sao copiados tal e qual para o
    #  relatorio, a planilha e o artigo, que vao para os orientadores. O resto
    #  do arquivo e comentario de codigo e pode ficar sem acento.
    fr = res["por_categoria"]["Fato Relevante"]["razao_por_dia"]
    # cita a razao PUBLICADA, nao a da subamostra: esta frase acompanha sempre a
    # tabela das quatro janelas, e as duas tem de exibir o mesmo numero. A
    # decomposicao por dia continua na subamostra, como tem de ser.
    pub_j = {x: pub["magnitude"][x]["Fato Relevante"]["razao"] for x in JANELAS}
    res["leitura"] = {
        "car_e_soma_razao_e_media": (
            "O CAR é uma SOMA: janela maior acumula mais dias e o número cresce de tamanho por "
            "construção. A razão de magnitude é uma MÉDIA POR DIA: janela maior não acumula, "
            "DILUI, porque entram dias comuns no meio. É por isso que a razão cai de "
            f"{pub_j['[0,+1]']:.4f} em [0,+1] para {pub_j['[0,+5]']:.4f} em [0,+5]. "
            "Não é o efeito enfraquecendo ao longo da semana: é a média sendo puxada para baixo "
            "por quatro dias normais."),
        "vespera_e_dia_comum": (
            f"No Fato Relevante a véspera marca {fr['dia -1']:.4f} — praticamente um dia comum. "
            "Não há evidência de vazamento sistemático: o preço se mexe quando o documento sai, "
            "não antes."),
        "pico_no_dia_seguinte": (
            f"O pico do Fato Relevante não está no dia da divulgação ({fr['dia 0']:.4f}) e sim "
            f"no pregão seguinte ({fr['dia +1']:.4f}), exatamente o que o horário de entrega "
            "prevê — e é essa a razão de [0,+1] ser a janela principal."),
        "efeito_de_dois_dias": (
            f"De +2 a +5 a razão volta para {fr['dias +2 a +5 (media)']:.4f}. O sacolejo é um "
            "assunto de dois pregões: não há arrastamento."),
        "robustez": (
            "As quatro janelas juntas servem de teste de robustez, e é essa a defesa contra a "
            "crítica de janela escolhida a dedo: a direção não aparece em nenhuma das quatro e "
            "a magnitude aparece em todas as quatro."),
    }

    # ── e o Bonferroni DESTA tabela, que tem 8 testes de direcao ────────────
    n_testes = len(JANELAS) * len(CATEGORIAS)
    ps_dir = {f"{j} · {c}": pub["direcao"][j][c]["p"] for j in JANELAS for c in CATEGORIAS}
    limiar = 0.05 / n_testes
    res["bonferroni_da_tabela"] = {
        "n_testes": n_testes,
        "limiar": round(limiar, 6),
        "direcao_abaixo_de_005": {k: v for k, v in ps_dir.items() if v < 0.05},
        "direcao_abaixo_do_limiar": {k: v for k, v in ps_dir.items() if v < limiar},
        "magnitude_pior_p": max(pub["magnitude"][j][c]["p"]
                                for j in JANELAS for c in CATEGORIAS),
    }
    b = res["bonferroni_da_tabela"]
    print(f"\n  Bonferroni desta tabela: {n_testes} testes, limiar {limiar:.6f}")
    print(f"    direcao com p < 0,05 .............. {len(b['direcao_abaixo_de_005'])}")
    for k, v in b["direcao_abaixo_de_005"].items():
        print(f"       {k:<34} p = {v:.5f}")
    print(f"    direcao que passa o limiar ........ {len(b['direcao_abaixo_do_limiar'])}")
    print(f"    pior p da magnitude ............... {b['magnitude_pior_p']:.3e}")

    saida = DADOS / "janelas_do_evento.json"
    saida.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n  gravado: dados/{saida.name}")


if __name__ == "__main__":
    main()
