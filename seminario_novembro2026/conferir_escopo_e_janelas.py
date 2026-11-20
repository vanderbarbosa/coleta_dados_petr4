# -*- coding: utf-8 -*-
# ==============================================================================
#  conferir_escopo_e_janelas.py — confere, nos arquivos JA GERADOS, os numeros
#  do escopo e da decomposicao das janelas.
#
#  Nao basta o gerador estar certo: o que vai para o orientador e o .docx, o
#  .xlsx e o .pptx. Esta rotina abre os arquivos de saida, extrai os numeros e
#  compara com os dados brutos — _ar_por_evento.csv e os JSON de resultado.
#
#  Sai com codigo 1 se qualquer conferencia falhar.
#
#  Uso: python conferir_escopo_e_janelas.py
# ==============================================================================
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from docx import Document
from pptx import Presentation

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"

falhas: list[str] = []
ok = 0


def checa(cond: bool, titulo: str, detalhe: str = "") -> None:
    global ok
    if cond:
        ok += 1
        print(f"  OK   {titulo}")
    else:
        falhas.append(f"{titulo} — {detalhe}")
        print(f"  FALHA{'':1} {titulo}  {detalhe}")


def j(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


print("=" * 78)
print("1. A DECOMPOSICAO DIA A DIA, RECALCULADA DO CSV BRUTO")
print("=" * 78)

JAN = j("janelas_do_evento.json")
EV = j("estudo_evento_resultado.json")
ev = pd.read_csv(DADOS / "_ar_por_evento.csv")
K = float(np.sqrt(2.0 / np.pi))
JANELAS = ["[0]", "[0,+1]", "[-1,+1]", "[0,+5]"]
comum = ev.dropna(subset=[f"ABS{x}" for x in JANELAS] + ["sigma_est"])

checa(ev["Ticker"].nunique() == JAN["n_companhias"],
      f"companhias do estudo de evento = {JAN['n_companhias']}",
      f"csv diz {ev['Ticker'].nunique()}")
checa(len(ev) == EV["n_eventos"], f"eventos = {EV['n_eventos']}", f"csv diz {len(ev)}")

for cat in ["Fato Relevante", "Comunicado ao Mercado"]:
    s = comum[comum["Categoria"] == cat]
    r = {x: float((s[f"ABS{x}"] / (s["sigma_est"] * K)).mean()) for x in JANELAS}
    d = {
        "dia -1": 3 * r["[-1,+1]"] - 2 * r["[0,+1]"],
        "dia 0": r["[0]"],
        "dia +1": 2 * r["[0,+1]"] - r["[0]"],
        "dias +2 a +5 (media)": (6 * r["[0,+5]"] - 2 * r["[0,+1]"]) / 4,
    }
    pub = JAN["por_categoria"][cat]["razao_por_dia"]
    for k, v in d.items():
        checa(abs(round(v, 4) - pub[k]) < 1e-4, f"{cat} · {k} = {pub[k]}",
              f"recalculado {v:.4f}")
    # e cada janela contra o que ja estava publicado nos documentos
    for x in JANELAS:
        checa(abs(r[x] - EV["magnitude"][x][cat]["razao"]) < 0.005,
              f"{cat} · janela {x} reconcilia com o publicado "
              f"({EV['magnitude'][x][cat]['razao']})",
              f"subamostra {r[x]:.4f}")

print("\n" + "=" * 78)
print("2. O BONFERRONI DA PROPRIA TABELA DE JANELAS")
print("=" * 78)
B = JAN["bonferroni_da_tabela"]
checa(B["n_testes"] == 8, "8 testes de direcao na tabela", f"json diz {B['n_testes']}")
checa(abs(B["limiar"] - 0.05 / 8) < 1e-9, f"limiar = {B['limiar']}")
abaixo = {f"{x} · {c}": EV["direcao"][x][c]["p"] for x in JANELAS
          for c in ["Fato Relevante", "Comunicado ao Mercado"]
          if EV["direcao"][x][c]["p"] < 0.05}
checa(len(abaixo) == len(B["direcao_abaixo_de_005"]) == 3,
      "3 valores-p de direcao abaixo de 0,05", f"recontado {len(abaixo)}")
checa(all(p >= B["limiar"] for p in abaixo.values()),
      "nenhum deles passa o limiar corrigido")
pior_mag = max(EV["magnitude"][x][c]["p"] for x in JANELAS
               for c in ["Fato Relevante", "Comunicado ao Mercado"])
checa(pior_mag < B["limiar"], f"o PIOR p de magnitude ({pior_mag:.3e}) passa o limiar")

print("\n" + "=" * 78)
print("3. OS NUMEROS DO ESCOPO, CONTRA AS FONTES")
print("=" * 78)
A1 = j("numeros_artigo1.json")
FUN = j("funil_de_dados.json")
PGX = j("prophet_vs_garch_svm_xgboost.json")
EPP = j("estudo_evento_por_papel.json")
PAN = j("retorno_anormal_e_painel.json")
PER = j("periodo_teste.json")
MOV = j("quanto_a_noticia_move.json")
E1 = FUN["etapas_da_coleta"]["1_coletados"]

checa(E1["fato_relevante"] + E1["comunicado_ao_mercado"] == E1["total"],
      f"{E1['total']} = {E1['fato_relevante']} FR + {E1['comunicado_ao_mercado']} CM")
AF = FUN["amostras_de_analise"]["recorte_apos_o_fechamento"]
checa(AF["fato_relevante"] + AF["comunicado_ao_mercado"] == AF["total"],
      f"{AF['total']} = {AF['fato_relevante']} FR + {AF['comunicado_ao_mercado']} CM")
AD = FUN["amostras_de_analise"]["estudo_de_evento_por_data"]
checa(AD["fato_relevante"] + AD["comunicado_ao_mercado"] == AD["total"],
      f"{AD['total']} = {AD['fato_relevante']} FR + {AD['comunicado_ao_mercado']} CM")
checa(AD["total"] == EV["n_eventos"], "a amostra 4a do funil e a do estudo de evento")
checa(AF["total"] == A1["n_eventos"], "a amostra 4b do funil e a do recorte apos 17h")
checa(len(PGX["papeis"]) == 10, "dez papeis na modelagem")
checa(len(EPP["papeis"]) == 9, "nove papeis no estudo de evento desagregado")
checa(EPP["nao_avaliaveis"]["ABEV3"]["n_eventos"] < EPP["min_eventos"],
      f"ABEV3 fora por ter {EPP['nao_avaliaveis']['ABEV3']['n_eventos']} < "
      f"{EPP['min_eventos']} Fatos Relevantes")
checa(PAN["n_painel"] == PAN["n_datas"] * 10, "painel = 10 papeis × datas",
      f"{PAN['n_painel']} contra {PAN['n_datas']}×10")
checa(PER["base_completa"]["tickers"] == A1["n_papeis"] + 1,
      f"{PER['base_completa']['tickers']} series = {A1['n_papeis']} papeis + Ibovespa")

print("\n" + "=" * 78)
print("4. OS ARQUIVOS GERADOS CARREGAM O ESCOPO")
print("=" * 78)


def tabelas_com_escopo(caminho):
    from docx.table import Table
    from docx.text.paragraph import Paragraph
    d = Document(caminho)
    itens = []
    for ch in list(d.element.body):
        if ch.tag.endswith("}p"):
            itens.append(Paragraph(ch, d))
        elif ch.tag.endswith("}tbl"):
            itens.append(Table(ch, d))
    n = com = 0
    for i, it in enumerate(itens):
        if not isinstance(it, Table):
            continue
        n += 1
        ant = [x for x in itens[:i] if isinstance(x, Paragraph)]
        t = ant[-1].text.strip() if ant else ""
        if t.startswith(("Papéis:", "Papel:")):
            com += 1
    return com, n


# META declarado de proposito em cada documento (cronograma, abas, glossario...)
META = {
    "03_RELATORIO_DETALHADO_POS_JULHO.docx": 3,
    "01_GUIA_PARA_APRESENTAR.docx": 3,
    "02_NOTA_AOS_ORIENTADORES.docx": 3,
}
for nome, meta in META.items():
    com, n = tabelas_com_escopo(AQUI / nome)
    checa(com == n - meta, f"{nome}: {com}/{n} tabelas com escopo ({meta} META)",
          f"esperado {n - meta}")

ARTIGOS = {"A_COMPARACAO_PETR4_E_CINCO_PAPEIS.docx": 1,
           "B_FATO_RELEVANTE_VOLATILIDADE_E_VOLUME.docx": 1,
           "C_O_SENTIMENTO_ACRESCENTA_PODER_PREDITIVO.docx": 1}
for nome, meta in ARTIGOS.items():
    p = AQUI.parent / "Artigos" / "propostas_novembro2026" / nome
    com, n = tabelas_com_escopo(p)
    checa(com == n - meta, f"{nome[:34]}: {com}/{n} tabelas com escopo ({meta} META)",
          f"esperado {n - meta}")

for nome in ["Apresentacao_PosJulho_Estrutura_Julho.pptx",
             "Apresentacao_Seminario_Novembro2026.pptx",
             "Apresentacao_Novidades_Novembro2026.pptx",
             "Apresentacao_Novidades_Novembro2026_v2.pptx"]:
    prs = Presentation(str(AQUI / nome))
    n = com = 0
    for s in prs.slides:
        if not any(sh.has_table for sh in s.shapes):
            continue
        n += 1
        txt = " ".join(sh.text_frame.text for sh in s.shapes if sh.has_text_frame)
        if "Papéis:" in txt or "Papel:" in txt:
            com += 1
    checa(com == n - 1, f"{nome[:42]}: {com}/{n} slides de tabela com escopo "
                        f"(1 META, o cronograma)", f"esperado {n - 1}")

# os dez graficos tem de ter o escopo DENTRO do PNG: conferido pelo gerador,
# aqui so confirmamos que todos existem e foram regravados
pngs = sorted((AQUI / "graficos").glob("*.png"))
checa(len(pngs) == 11, f"{len(pngs)} graficos em graficos/ (10 + o painel da PETR4)")
checa((AQUI / "graficos" / "g11_petr4_em_foco.png").exists(),
      "o painel da PETR4 existe (g11_petr4_em_foco.png)")

print("\n" + "=" * 78)
print("5. A DISSERTACAO: TODA LEGENDA COM DADO DE ATIVO DECLARA O ATIVO")
print("=" * 78)
BASE = AQUI.parent / "Exame_qualificacao" / "PesquisaMestrado_Qualificacao"
amb = re.compile(r"\\begin\{(table|figure|quadro)\}(.*?)\\end\{\1\}", re.S)
capre = re.compile(r"\\caption\{(.*?)\}\s*(?:\n|\\label)", re.S)
chave = re.compile(r"PETR4|conjunto-ouro|dez ativos|dez de maior peso|companhias|"
                   r"língua inglesa")
# os que NAO trazem dado de ativo, por desenho
ISENTOS = {"2-referencial.tex", "3-metodologia.tex", "B-reprodutibilidade.tex"}
tot = sem = 0
for a in sorted(BASE.glob("capitulos/*.tex")) + sorted(BASE.glob("apendices/*.tex")):
    s = a.read_text(encoding="utf-8")
    for m in amb.finditer(s):
        if a.name in ISENTOS:
            continue
        cap = capre.search(m.group(2))
        texto = (cap.group(1) if cap else "").replace("\n", " ")
        tot += 1
        if not chave.search(texto):
            sem += 1
            print(f"       {a.name}: {texto[:70]}")
checa(sem == 0, f"{tot} legendas com dado de ativo, todas declaram o ativo",
      f"{sem} sem declaracao")

print("\n" + "=" * 78)
print("6. O RECORTE DA PETR4, CONTRA AS FONTES")
print("=" * 78)
FOCO = j("petr4_em_foco.json")
TOPJ = j("comparativo_top10_acoes.json")
PGXJ = j("prophet_vs_garch_svm_xgboost.json")
SIMJ = j("simulacao_reais_por_investidor.json")
DCEJ = j("dias_com_evento.json")
BF = FOCO["blocos"]

_e = EPP["papeis"]["PETR4"]
checa(BF["estudo_de_evento"]["petr4"]["razao"] == _e["magnitude"]["razao_media"],
      f"PETR4 · magnitude {_e['magnitude']['razao_media']} bate com estudo_evento_por_papel")
checa(BF["estudo_de_evento"]["petr4"]["p99"] == _e["magnitude"]["p99"],
      f"PETR4 · percentil 99 = {_e['magnitude']['p99']}")
checa(BF["estudo_de_evento"]["petr4"]["magnitude_significativa"] is True
      and _e["magnitude"]["p"] < EPP["bonferroni"]["limiar"],
      "PETR4 · magnitude significativa apos Bonferroni")
checa(BF["estudo_de_evento"]["petr4"]["direcao_significativa"] is False,
      "PETR4 · direcao NAO significativa apos Bonferroni")
checa(BF["estudo_de_evento"]["petr4"]["mediana"] < EV["cauda"]["p50"]
      and BF["estudo_de_evento"]["petr4"]["p99"] > EV["cauda"]["p99"],
      "PETR4 · menor mediana E maior cauda que o agregado — e o extremo")

_mel = max(m["acuracia"] for arm in TOPJ["papeis"]["PETR4"]["direcao"].values()
           for m in arm.values()) * 100
_maj = TOPJ["papeis"]["PETR4"]["majoritaria_teste"] * 100
checa(abs(BF["direcao"]["petr4"]["melhor_arranjo_pct"] - _mel) < 1e-6,
      f"PETR4 · melhor arranjo {_mel:.2f}%, recalculado dos seis")
checa(abs(BF["direcao"]["petr4"]["majoritaria_pct"] - _maj) < 1e-6,
      f"PETR4 · classe majoritaria {_maj:.2f}%")
checa(BF["direcao"]["petr4"]["supera"] is False,
      "PETR4 · nenhum arranjo supera a propria majoritaria")
checa(abs(BF["direcao"]["petr4"]["ganho_pp"]) < BF["direcao"]["petr4"]["margem_pp"],
      f"PETR4 · o ganho ({BF['direcao']['petr4']['ganho_pp']}) cabe na margem "
      f"(±{BF['direcao']['petr4']['margem_pp']}): e empate, nao derrota")

_a = PGXJ["papeis"]["PETR4"]
_svm = (_a["direcao"]["arms"]["SVM (preço+CVM)"]["acuracia"]
        - _a["direcao"]["arms"]["SVM (preço)"]["acuracia"]) * 100
_xgb = (_a["direcao"]["arms"]["XGBoost (preço+CVM)"]["acuracia"]
        - _a["direcao"]["arms"]["XGBoost (preço)"]["acuracia"]) * 100
_L = BF["efeito_finbert"]["linhas"]
checa(abs(_L[0]["efeito_petr4_pp"] - _svm) < 1e-6, f"PETR4 · FinBERT no SVM {_svm:+.3f} pp")
checa(abs(_L[1]["efeito_petr4_pp"] - _xgb) < 1e-6, f"PETR4 · FinBERT no XGBoost {_xgb:+.3f} pp")
checa(_svm * _xgb < 0, "PETR4 · o sinal do FinBERT se INVERTE entre SVM e XGBoost")
checa(max(abs(_svm), abs(_xgb)) < BF["efeito_finbert"]["margem_pp"],
      "PETR4 · os dois efeitos sao menores que a margem de erro do papel")

_v = _a["volatilidade"]["arms"]
checa(BF["volatilidade"]["petr4"]["har"] == _v["HAR + CVM"]["r2os_vs_ancorada"],
      f"PETR4 · R2-OS do GARCH = {_v['HAR + CVM']['r2os_vs_ancorada']}%")
checa(BF["volatilidade"]["petr4"]["prophet"] < 0,
      "PETR4 · o Prophet fica abaixo de zero, pior que a regua")

_s = SIMJ["papeis"]["PETR4"]
checa(BF["simulacao"]["petr4"]["buy_and_hold_pct"] == _s["buy_and_hold"]["retorno_pct"],
      f"PETR4 · comprar e segurar {_s['buy_and_hold']['retorno_pct']}%")
checa(BF["simulacao"]["petr4"]["melhor_modelo_pct"]
      == max(v["retorno_pct"] for v in _s["modelos"].values()),
      "PETR4 · melhor modelo recalculado dos seis")
checa(BF["simulacao"]["petr4"]["diferenca_pct"] < 0,
      "PETR4 · o comprar e segurar vence o melhor modelo")

_d4 = DCEJ["papeis"]["PETR4"]
checa(BF["dias_com_evento"]["petr4"]["n_com_evento"] == _d4["n_com_evento"],
      f"PETR4 · {_d4['n_com_evento']} de {_d4['n_teste']} pregoes com divulgacao na vespera")
_arm = BF["dias_com_evento"]["petr4"]["arms"]["SVM — só preço"]
checa(_arm["evento_margem_pp"] > _arm["todos_margem_pp"],
      "PETR4 · restringir aos dias com evento AUMENTA a margem de erro")

checa(FOCO["nao_desagregavel"]["beta_petr4"] == PAN["betas"]["PETR4"],
      f"PETR4 · painel declarado nao desagregavel; beta = {PAN['betas']['PETR4']}")

_rel = Document(str(AQUI / "03_RELATORIO_DETALHADO_POS_JULHO.docx"))
_cx = sum(1 for p in _rel.paragraphs
          if p.text.strip().startswith("PETR4, O ATIVO DA DISSERTAÇÃO:"))
checa(_cx >= 6, f"o relatorio traz {_cx} caixas de destaque da PETR4")

import openpyxl as _ox  # noqa: E402
_wb = _ox.load_workbook(AQUI / "04_RESULTADOS_POS_JULHO.xlsx")
checa("13 PETR4 em foco" in _wb.sheetnames, "a planilha tem a aba '13 PETR4 em foco'")

for _nome in ["Apresentacao_PosJulho_Estrutura_Julho.pptx",
              "Apresentacao_Seminario_Novembro2026.pptx",
              "Apresentacao_Novidades_Novembro2026.pptx",
              "Apresentacao_Novidades_Novembro2026_v2.pptx"]:
    _p = Presentation(str(AQUI / _nome))
    _t = [sh.text_frame.text for s in _p.slides for sh in s.shapes if sh.has_text_frame]
    checa(any("PETR4 em foco" in x for x in _t), f"{_nome[:44]}: tem o slide PETR4 em foco")

_CAPS = AQUI.parent / "Exame_qualificacao" / "PesquisaMestrado_Qualificacao" / "capitulos"
checa((_CAPS / "4s-petr4-em-foco.tex").exists(),
      "a dissertacao tem a secao 4s-petr4-em-foco.tex")
checa("input{capitulos/4s-petr4-em-foco}" in
      (_CAPS / "4-resultados.tex").read_text(encoding="utf-8"),
      "a secao da PETR4 esta incluida em 4-resultados.tex")

print("\n" + "=" * 78)
print(f"  {ok} conferencias OK, {len(falhas)} falha(s)")
print("=" * 78)
if falhas:
    for f in falhas:
        print(f"  · {f}")
    sys.exit(1)
