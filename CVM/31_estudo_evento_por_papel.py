# -*- coding: utf-8 -*-
# ==============================================================================
#   ESTUDO DE EVENTO POR PAPEL — recorte para o Artigo 2
#
#   Os orientadores pediram um artigo comparando a PETR4 com outras cinco ações
#   influentes da B3. O estudo de evento do Artigo 1 foi reportado AGREGADO
#   (54 papéis, 16.437 eventos). Este script apenas RECORTA o mesmo resultado
#   por papel: não reestima nada, não é experimento novo — lê o arquivo de
#   retornos anormais por evento que o `03_estudo_de_evento.py` já gravou.
#
#   A razão de magnitude reproduz a definição original:
#       razao = |AR| / (sigma_est * sqrt(2/pi))
#   O fator sqrt(2/pi) converte o desvio-padrão de uma normal no valor absoluto
#   ESPERADO dessa normal, de modo que razao = 1 significa "move o quanto se
#   esperaria de um dia comum deste papel". Sem esse fator o número sai 1,2533
#   vezes menor e não fecha com o agregado publicado (1,3253).
#
#   Mínimo de 30 eventos por papel, fixado ANTES de olhar os resultados, pelo
#   mesmo critério já usado em `25_dias_com_evento.py`.
#
#   Saída: dados/estudo_evento_por_papel.json
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

AQUI = Path(__file__).resolve().parent
MIN_EVENTOS = 30
K = np.sqrt(2.0 / np.pi)
JANELA = "[0,+1]"

# PETR4 mais as cinco de maior peso no Ibovespa entre as já cobertas pela
# pesquisa (carteira teórica da B3, consultada em 02/10/2026), mais BBAS3 e
# ITSA4 como alternativas discutidas na proposta do artigo.
FOCO = ["PETR4", "VALE3", "ITUB4", "SBSP3", "BBDC4", "B3SA3", "BBAS3", "ITSA4",
        "BPAC11", "ABEV3"]


def avalia(sub: pd.DataFrame) -> dict | None:
    car = (sub[f"CAR{JANELA}"].dropna() * 100.0)
    raz = (sub[f"ABS{JANELA}"] / (sub["sigma_est"] * K)).dropna()
    if len(raz) < MIN_EVENTOS:
        return None
    _, p_dir = stats.ttest_1samp(car, 0.0)
    _, p_mag = stats.ttest_1samp(raz, 1.0)
    return {
        "n_eventos": int(len(sub)),
        "direcao": {"car_medio_pct": round(float(car.mean()), 4),
                    "p": float(p_dir)},
        "magnitude": {"razao_media": round(float(raz.mean()), 3),
                      "p": float(p_mag),
                      "mediana": round(float(raz.median()), 3),
                      "p75": round(float(raz.quantile(0.75)), 3),
                      "p95": round(float(raz.quantile(0.95)), 3),
                      "p99": round(float(raz.quantile(0.99)), 2)},
    }


def main() -> None:
    d = pd.read_csv(AQUI / "dados" / "_ar_por_evento.csv", low_memory=False)
    fr = d[d["Categoria"] == "Fato Relevante"]

    # confere que o recorte reproduz o agregado publicado antes de seguir
    agg = (fr[f"ABS{JANELA}"] / (fr["sigma_est"] * K)).dropna()
    res = {
        "fonte": "dados/_ar_por_evento.csv, gravado por 03_estudo_de_evento.py",
        "nota": ("recorte por papel do MESMO estudo de evento do Artigo 1; "
                 "nada foi reestimado"),
        "janela": JANELA,
        "min_eventos": MIN_EVENTOS,
        "conferencia_agregado": {
            "razao_media_fr": round(float(agg.mean()), 4),
            "valor_publicado": 1.3253,
            "car_medio_fr_pct": round(float(fr[f"CAR{JANELA}"].mean() * 100), 4),
            "car_publicado_pct": -0.0413,
        },
        "papeis": {},
        "nao_avaliaveis": {},
    }

    for tk in FOCO:
        sub = fr[fr["Ticker"] == tk]
        r = avalia(sub)
        if r is None:
            res["nao_avaliaveis"][tk] = {"n_eventos": int(len(sub)),
                                         "motivo": f"menos de {MIN_EVENTOS} Fatos Relevantes"}
        else:
            res["papeis"][tk] = r

    # limiar de Bonferroni para esta família: 2 perguntas × papéis avaliáveis
    n_testes = 2 * len(res["papeis"])
    res["bonferroni"] = {"n_testes": n_testes,
                         "limiar": round(0.05 / n_testes, 6)}

    (AQUI / "dados" / "estudo_evento_por_papel.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")

    c = res["conferencia_agregado"]
    print(f"conferência: razão {c['razao_media_fr']} (publicado {c['valor_publicado']}) · "
          f"CAR {c['car_medio_fr_pct']}% (publicado {c['car_publicado_pct']}%)")
    print(f"\nlimiar de Bonferroni desta família ({n_testes} testes): {res['bonferroni']['limiar']}\n")
    print(f"{'papel':8}{'n_FR':>6}{'CAR%':>9}{'p_dir':>9}{'razão':>8}{'p_mag':>11}"
          f"{'mediana':>9}{'p99':>7}")
    for tk, v in res["papeis"].items():
        print(f"{tk:8}{v['n_eventos']:6}{v['direcao']['car_medio_pct']:9.4f}"
              f"{v['direcao']['p']:9.3f}{v['magnitude']['razao_media']:8.3f}"
              f"{v['magnitude']['p']:11.2e}{v['magnitude']['mediana']:9.3f}"
              f"{v['magnitude']['p99']:7.2f}")
    for tk, v in res["nao_avaliaveis"].items():
        print(f"{tk:8}{v['n_eventos']:6}   — {v['motivo']}")
    print("\ngravado: dados/estudo_evento_por_papel.json")


if __name__ == "__main__":
    main()
