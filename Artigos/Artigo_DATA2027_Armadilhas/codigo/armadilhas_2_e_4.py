# -*- coding: utf-8 -*-
# ==============================================================================
#   ARMADILHAS 2 E 4 — os dois números que o artigo do DATA (position paper)
#   citava sem fonte. Este script os MEDE e grava o JSON que o gerador lê.
#
#   Armadilha 2 — a regra que parece preditiva e é constante.
#     Fonte: CVM/dados/cvm_classificado.csv (rótulo do FinBERT-PT-BR por
#            documento) e CVM/dados/ohlcv_b3.csv (direção do pregão seguinte).
#     Regra ingênua:   sinal de (n_positivos − n_negativos) do pregão.
#     Regra corrigida: o mesmo contraste comparado à MEDIANA das 60 ocorrências
#                      anteriores do próprio papel — isto é, reancorada no
#                      comportamento recente da série, e não no zero.
#
#   Armadilha 4 — eventos agrupados.
#     Fonte: CVM/dados/cvm_comunicados_2018_2026.csv.
#     Mede a fração de pregões de evento que carregam mais de um documento da
#     MESMA companhia, e a fração de documentos que vivem nesses pregões.
#
#   Saída: Artigo_DATA2027_Armadilhas/dados/armadilhas_2_e_4.json
# ==============================================================================
import json
from pathlib import Path

import numpy as np
import pandas as pd

AQUI = Path(__file__).resolve().parent.parent
RAIZ = AQUI.parent.parent
DADOS = RAIZ / "CVM" / "dados"
SAIDA = AQUI / "dados" / "armadilhas_2_e_4.json"

JANELA = 60   # ocorrências anteriores do próprio papel, para a mediana


# ──────────────────────────────────────────────────────────────────────────
#   ARMADILHA 2
# ──────────────────────────────────────────────────────────────────────────
def armadilha_2():
    cl = pd.read_csv(DADOS / "cvm_classificado.csv", encoding="utf-8-sig")
    cl["Data"] = pd.to_datetime(cl["Data_Entrega"], errors="coerce")
    cl = cl.dropna(subset=["Data", "Ticker", "Rotulo"])

    # contagem de rótulos por papel-pregão
    pvt = (cl.assign(um=1)
             .pivot_table(index=["Ticker", "Data"], columns="Rotulo",
                          values="um", aggfunc="sum", fill_value=0)
             .reset_index())
    for c in ("POSITIVE", "NEGATIVE", "NEUTRAL"):
        if c not in pvt:
            pvt[c] = 0
    pvt["contraste"] = pvt["POSITIVE"] - pvt["NEGATIVE"]

    # direção do pregão SEGUINTE, por papel
    px = pd.read_csv(DADOS / "ohlcv_b3.csv", encoding="utf-8-sig")
    px["Data"] = pd.to_datetime(px["Data"], errors="coerce")
    px = px.dropna(subset=["Data", "Ticker", "Retorno"]).sort_values(
        ["Ticker", "Data"])
    prox = px.groupby("Ticker")["Retorno"].shift(-1)
    px["subiu_amanha"] = np.where(prox.isna(), np.nan, (prox > 0).astype(float))

    df = pvt.merge(px[["Ticker", "Data", "subiu_amanha"]],
                   on=["Ticker", "Data"], how="inner")
    df = df.dropna(subset=["subiu_amanha"]).sort_values(["Ticker", "Data"])
    df["subiu_amanha"] = df["subiu_amanha"].astype(bool)

    # regra ingênua: contraste > 0
    df["prev_ing"] = df["contraste"] > 0

    # regra corrigida: contraste acima da mediana das JANELA ocorrências
    # anteriores do PRÓPRIO papel (shift(1) impede olhar o presente)
    med = (df.groupby("Ticker")["contraste"]
             .transform(lambda s: s.shift(1)
                                   .rolling(JANELA, min_periods=20).median()))
    df["mediana_recente"] = med
    corr = df.dropna(subset=["mediana_recente"]).copy()
    corr["prev_corr"] = corr["contraste"] > corr["mediana_recente"]

    def maj(serie):
        return float(max(serie.mean(), 1 - serie.mean()))

    # fração de pregões em que a regra prevê a MESMA classe (a mais frequente)
    def constancia(prev):
        return float(max(prev.mean(), 1 - prev.mean()))

    # a fatia em que a regra TEM o que dizer: contraste diferente de zero
    tom = df[df["contraste"] != 0].copy()

    # quantos pregoes tem contraste zero, e por que
    pct_zero = round(100 * float((df["contraste"] == 0).mean()), 1)

    rot = cl["Rotulo"].value_counts()
    n_pos, n_neg = int(rot.get("POSITIVE", 0)), int(rot.get("NEGATIVE", 0))

    return {
        "fonte": ["CVM/dados/cvm_classificado.csv",
                  "CVM/dados/ohlcv_b3.csv"],
        "janela_mediana": JANELA,
        "n_papel_pregao": int(len(df)),
        "n_papeis": int(df["Ticker"].nunique()),
        "pct_contraste_zero": pct_zero,
        "rotulos": {"POSITIVE": n_pos, "NEGATIVE": n_neg,
                    "NEUTRAL": int(rot.get("NEUTRAL", 0)),
                    "razao_neg_pos": round(n_neg / n_pos, 2) if n_pos else None},
        "ingenua": {
            "constancia": round(constancia(df["prev_ing"]), 4),
            "classe_prevista": "alta" if df["prev_ing"].mean() > 0.5 else "baixa",
            "acuracia": round(float((df["prev_ing"] == df["subiu_amanha"]).mean()), 4),
            "majoritaria": round(maj(df["subiu_amanha"]), 4),
        },
        "so_com_tom": {
            "n": int(len(tom)),
            "pct_das_sessoes": round(100 * len(tom) / len(df), 1),
            "constancia": round(constancia(tom["prev_ing"]), 4),
            "acuracia": round(float((tom["prev_ing"] == tom["subiu_amanha"]).mean()), 4),
            "majoritaria": round(maj(tom["subiu_amanha"]), 4),
        },
        "corrigida": {
            "n": int(len(corr)),
            "constancia": round(constancia(corr["prev_corr"]), 4),
            "acuracia": round(float((corr["prev_corr"] == corr["subiu_amanha"]).mean()), 4),
            "majoritaria": round(maj(corr["subiu_amanha"]), 4),
        },
    }


# ──────────────────────────────────────────────────────────────────────────
#   ARMADILHA 4
# ──────────────────────────────────────────────────────────────────────────
def armadilha_4():
    cm = pd.read_csv(DADOS / "cvm_comunicados_2018_2026.csv",
                     encoding="utf-8-sig", low_memory=False)
    cm["Data"] = pd.to_datetime(cm["Data_Entrega"], errors="coerce")
    cm = cm.dropna(subset=["Data", "Ticker"])

    g = cm.groupby(["Ticker", "Data"]).size()
    n_sessoes = int(len(g))
    n_agrup = int((g > 1).sum())
    n_docs = int(g.sum())
    n_docs_agrup = int(g[g > 1].sum())

    return {
        "fonte": ["CVM/dados/cvm_comunicados_2018_2026.csv"],
        "n_papel_pregao_com_evento": n_sessoes,
        "n_agrupados": n_agrup,
        "pct_sessoes_agrupadas": round(100 * n_agrup / n_sessoes, 1),
        "n_documentos": n_docs,
        "pct_documentos_em_sessao_agrupada":
            round(100 * n_docs_agrup / n_docs, 1),
        "max_documentos_numa_sessao": int(g.max()),
    }


if __name__ == "__main__":
    out = {"armadilha_2_regra_degenerada": armadilha_2(),
           "armadilha_4_agrupamento": armadilha_4()}
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(json.dumps(out, ensure_ascii=False, indent=1),
                     encoding="utf-8")
    print(json.dumps(out, ensure_ascii=False, indent=1))
    print(f"\n  [OK] {SAIDA}")
