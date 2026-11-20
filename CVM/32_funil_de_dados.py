# -*- coding: utf-8 -*-
# ==============================================================================
#   FUNIL DE DADOS DA CVM — quantos documentos sobram em cada etapa
#
#   O orientando notou, com razão, que a conta não fechava: os documentos diziam
#   "20.421 documentos coletados, dos quais 3.292 Fatos Relevantes e 7.869
#   Comunicados ao Mercado" — e 3.292 + 7.869 = 11.161, não 20.421.
#
#   A causa era minha: eu apresentava como se fosse UMA contagem o que são
#   TRÊS etapas distintas de um funil. As categorias são apenas duas (Fato
#   Relevante e Comunicado ao Mercado); não há terceira. O que muda de uma
#   etapa para outra é quantos documentos sobrevivem aos filtros de desenho.
#
#   Este script apura o funil inteiro, etapa por etapa, para que os documentos
#   leiam daqui em vez de carregar números soltos.
#
#   Saída: dados/funil_de_dados.json
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

AQUI = Path(__file__).resolve().parent
DADOS = AQUI / "dados"
FECHAMENTO = 17  # hora a partir da qual o pregão já fechou


def conta(d: pd.DataFrame) -> dict:
    v = d["Categoria"].value_counts()
    return {"total": int(len(d)),
            "fato_relevante": int(v.get("Fato Relevante", 0)),
            "comunicado_ao_mercado": int(v.get("Comunicado ao Mercado", 0))}


def main() -> None:
    doc = pd.read_csv(DADOS / "cvm_para_classificar.csv", low_memory=False)
    hora = (pd.read_csv(DADOS / "cvm_hora_entrega.csv", dtype=str)
            .drop_duplicates("numSequencia"))
    doc["numSequencia"] = doc["Link_Download"].str.extract(r"numSequencia=(\d+)")

    etapas = {"1_coletados": conta(doc)}

    m = doc.merge(hora, on="numSequencia", how="inner")
    etapas["2_com_hora_oficial"] = conta(m)

    h = pd.to_numeric(m["Hora_Entrega_oficial"].str.slice(0, 2), errors="coerce")
    etapas["3_apos_o_fechamento"] = conta(m[h >= FECHAMENTO])

    # distribuição por faixa de horário, sobre o conjunto com hora
    faixas = {
        "antes da abertura (até 09h59)": int((h < 10).sum()),
        "com o pregão aberto (10h–16h59)": int(((h >= 10) & (h < FECHAMENTO)).sum()),
        "após o fechamento (17h em diante)": int((h >= FECHAMENTO).sum()),
    }

    # as duas amostras de análise, lidas dos resultados já publicados — não
    # recalculadas aqui, para não divergir dos números que os documentos citam
    a1 = json.loads((DADOS / "numeros_artigo1.json").read_text(encoding="utf-8"))
    ev = json.loads((DADOS / "estudo_evento_resultado.json").read_text(encoding="utf-8"))

    res = {
        "nota": ("as categorias da CVM são apenas DUAS — Fato Relevante e Comunicado ao "
                 "Mercado. Não há terceira categoria. O que varia entre as etapas é quantos "
                 "documentos sobrevivem aos filtros de desenho, não a sua classificação."),
        "etapas_da_coleta": etapas,
        "distribuicao_por_horario": faixas,
        "amostras_de_analise": {
            "estudo_de_evento_por_data": {
                "total": ev["n_eventos"],
                "fato_relevante": ev["n_fato_relevante"],
                "comunicado_ao_mercado": ev["n_comunicado"],
                "filtro": ("sem recorte de horário; exige preço e janela de estimação "
                           "utilizáveis para o papel na data"),
            },
            "recorte_apos_o_fechamento": {
                "total": a1["n_eventos"],
                "fato_relevante": a1["n_fr"],
                "comunicado_ao_mercado": a1["n_cm"],
                "filtro": ("apenas documentos entregues às 17h ou depois, e com preço e "
                           "janela de estimação utilizáveis"),
            },
        },
        "controle": {"pregoes_sem_divulgacao": a1["n_controle"]},
    }

    # ── o corpus da CVM na PETR4, e uma amostra real de documentos ──────────
    #  O slide "Dados" da apresentacao descrevia so os precos e o corpus de
    #  imprensa; faltava dizer o que e o corpus da CVM e com que cara ele vem.
    #  Uma amostra digitada a mao seria invencao: sai daqui, do proprio
    #  arquivo coletado.
    p4 = doc[doc["Ticker"] == "PETR4"]
    v4 = p4["Categoria"].value_counts()
    #  a amostra traz as DUAS categorias de proposito: e a estrutura da fonte
    #  que o slide precisa mostrar, e um recorte so de Comunicados esconderia
    #  o Fato Relevante, que e a categoria que carrega o efeito.
    _ord = p4.sort_values("Data_Entrega").drop_duplicates(subset=["Assunto"])
    amostra = (pd.concat([_ord[_ord["Categoria"] == "Fato Relevante"].tail(1),
                          _ord[_ord["Categoria"] == "Comunicado ao Mercado"].tail(2)])
               .sort_values("Data_Entrega")[["Data_Entrega", "Categoria", "Assunto"]])
    res["petr4"] = {
        "total": int(len(p4)),
        "fato_relevante": int(v4.get("Fato Relevante", 0)),
        "comunicado_ao_mercado": int(v4.get("Comunicado ao Mercado", 0)),
        "amostra": [{"data": str(r["Data_Entrega"])[:10],
                     "categoria": r["Categoria"],
                     "assunto": str(r["Assunto"])}
                    for _, r in amostra.iterrows()],
    }

    (DADOS / "funil_de_dados.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")

    print("ETAPAS DA COLETA")
    for k, v in etapas.items():
        print(f"  {k:24} {v['total']:>7,}  (FR {v['fato_relevante']:>6,} · "
              f"CM {v['comunicado_ao_mercado']:>6,})".replace(",", "."))
    print("\nDISTRIBUIÇÃO POR HORÁRIO DE ENTREGA")
    for k, v in faixas.items():
        print(f"  {k:36} {v:>7,}".replace(",", "."))
    print("\nAMOSTRAS DE ANÁLISE")
    for k, v in res["amostras_de_analise"].items():
        print(f"  {k:30} {v['total']:>7,}  (FR {v['fato_relevante']:>6,} · "
              f"CM {v['comunicado_ao_mercado']:>6,})".replace(",", "."))
    print("\ngravado: dados/funil_de_dados.json")


if __name__ == "__main__":
    main()
