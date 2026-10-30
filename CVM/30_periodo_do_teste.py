# -*- coding: utf-8 -*-
# ==============================================================================
#   PERÍODO DO TESTE — deriva do próprio split, não escreve data à mão
#
#   Os documentos para a mentoria citavam "579 pregões" sem dizer QUE pregões.
#   O orientando leu a tabela em reais e perguntou, com razão, +71% em quanto
#   tempo. Este script extrai do split cronológico 60/15/25 as duas pontas da
#   janela de teste e o tempo decorrido, para que o gerador do .docx leia daqui
#   em vez de carregar uma constante digitada.
#
#   Saída: dados/periodo_teste.json
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

AQUI = Path(__file__).resolve().parent
FRAC_TESTE = 0.75  # mesmo corte de 23_prophet_vs_garch_svm_xgboost.py e 28_...


def main() -> None:
    d = pd.read_csv(AQUI / "dados" / "ohlcv_b3.csv", parse_dates=["Data"])
    p = d[d["Ticker"] == "PETR4"].sort_values("Data").reset_index(drop=True)
    i = int(len(p) * FRAC_TESTE)
    ini, fim = p["Data"].iloc[i], p["Data"].iloc[-1]
    dias_corridos = int((fim - ini).days)
    anos = dias_corridos / 365.25
    res = {
        "base_completa": {"inicio": str(d["Data"].min().date()), "fim": str(d["Data"].max().date()),
                          "pregoes_petr4": int(len(p)), "tickers": int(d["Ticker"].nunique())},
        "teste": {"inicio": str(ini.date()), "fim": str(fim.date()),
                  "pregoes": int(len(p) - i), "dias_corridos": dias_corridos,
                  "anos": round(anos, 2)},
        "treino_mais_validacao": {"inicio": str(p["Data"].iloc[0].date()),
                                  "fim": str(p["Data"].iloc[i - 1].date()),
                                  "pregoes": int(i)},
        # preço de ENTRADA = fechamento do pregão anterior ao primeiro dia de
        # teste, que é a convenção de 24_simulacao_reais_por_investidor.py: o
        # investidor já está posicionado quando o primeiro dia de teste abre.
        # Usar o fechamento do próprio dia daria um retorno diferente e os dois
        # documentos passariam a exibir números em conflito.
        "preco_petr4": {"entrada": round(float(p["Fech_ant"].iloc[i]), 2),
                        "no_fim": round(float(p["Fechamento"].iloc[-1]), 2)},
    }
    # taxa anual equivalente do comprar-e-segurar da PETR4, para o .docx
    fator = res["preco_petr4"]["no_fim"] / res["preco_petr4"]["entrada"]
    res["teste"]["buy_and_hold_petr4_pct"] = round((fator - 1) * 100, 1)
    res["teste"]["buy_and_hold_petr4_pct_ao_ano"] = round((fator ** (1 / anos) - 1) * 100, 1)
    (AQUI / "dados" / "periodo_teste.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    t = res["teste"]
    print(f"base    : {res['base_completa']['inicio']} a {res['base_completa']['fim']} "
          f"({res['base_completa']['pregoes_petr4']} pregões, {res['base_completa']['tickers']} tickers)")
    print(f"treino  : {res['treino_mais_validacao']['inicio']} a "
          f"{res['treino_mais_validacao']['fim']} ({res['treino_mais_validacao']['pregoes']} pregões)")
    print(f"teste   : {t['inicio']} a {t['fim']} ({t['pregoes']} pregões, "
          f"{t['dias_corridos']} dias, {t['anos']} anos)")
    print(f"PETR4   : R$ {res['preco_petr4']['entrada']} -> "
          f"R$ {res['preco_petr4']['no_fim']} = {t['buy_and_hold_petr4_pct']:+}% "
          f"= {t['buy_and_hold_petr4_pct_ao_ano']:+}% ao ano")
    print("gravado: dados/periodo_teste.json")


if __name__ == "__main__":
    main()
