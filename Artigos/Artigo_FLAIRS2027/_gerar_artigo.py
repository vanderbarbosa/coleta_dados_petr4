# -*- coding: utf-8 -*-
# ==============================================================================
#   ARTIGO PARA O FLAIRS-40 -- fonte unica, quatro saidas
#
#   FLAIRS-40, 24-27/05/2027, St. Pete Beach, Florida. Full paper, 6 paginas
#   sem contar as referencias. Resumo no EasyChair ate 22/01/2027 (portao),
#   artigo ate 31/01/2027.
#
#   SAIDAS (todas regeneradas por este arquivo, nenhuma editada a mao)
#     ARTIGO_EN.docx       leitura e revisao, ingles
#     ARTIGO_PT.docx       leitura e revisao, portugues
#     overleaf_en/main.tex vai para o projeto Overleaf em ingles (submissao)
#     overleaf_pt/main.tex vai para o projeto Overleaf em portugues (leitura)
#
#   TODO NUMERO E LIDO DO JSON EM TEMPO DE GERACAO. Nenhum numero digitado
#   aqui -- se um experimento for refeito, rodar de novo atualiza as quatro
#   saidas de uma vez, nos dois idiomas.
#
#     Mestrado_PETR4/acertividade_noticia.json          tamanho do corpus
#     Mestrado_PETR4/resultados_significancia_petr4.json  direcao e testes
#     Mestrado_PETR4/teto_do_classificador.json         teto do rotulo
#     Mestrado_PETR4/resultados_vol_quantilica_petr4.json  comite quantilico
#
#   A versao PT nao se submete: o FLAIRS exige ingles. Ela serve a leitura
#   dos orientadores e, depois, a dissertacao.
# ==============================================================================
import json
import math
import re
import shutil
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(AQUI.parent))
import _artigo_docx as X          # noqa: E402
import _bib as B                  # noqa: E402
import _render_bilingue as R      # noqa: E402
import _render_latex as L         # noqa: E402

# ------------------------------------------------------------------- os dados
DADOS = RAIZ / "Mestrado_PETR4"


def _j(nome):
    return json.loads((DADOS / nome).read_text(encoding="utf-8"))


NOT = _j("acertividade_noticia.json")
SIG = _j("resultados_significancia_petr4.json")
TET = _j("teto_do_classificador.json")
VOL = _j("resultados_vol_quantilica_petr4.json")

# o corpus oficial: o rotulo nao e nosso nem do modelo, e da propria companhia
CVM = RAIZ / "CVM" / "dados"


def _c(nome):
    return json.loads((CVM / nome).read_text(encoding="utf-8"))


FUNIL = _c("funil_de_dados.json")
EVT = _c("estudo_evento_resultado.json")
FOCO = _c("petr4_em_foco.json")
EXT = _c("extremo_combinado.json")

AMO = FUNIL["amostras_de_analise"]["estudo_de_evento_por_data"]
FR_DIR = EVT["direcao"]["[0]"]["Fato Relevante"]
FR_MAG = EVT["magnitude"]["[0,+1]"]["Fato Relevante"]
FRCM = EVT["fr_vs_cm"]
FOCO_AGR = FOCO["blocos"]["estudo_de_evento"]["agregado"]
FOCO_P4 = FOCO["blocos"]["estudo_de_evento"]["petr4"]
EXT_FR = EXT["grupos"]["FATO RELEVANTE + noite de muito texto"]

# o numero de companhias so existe dentro do rotulo do agregado; extrair com
# verificacao, para nao virar numero digitado a mao
_m = re.search(r"(\d+)\s+companhias", FOCO_AGR["rotulo"])
if not _m:
    raise SystemExit("nao achei o numero de companhias em petr4_em_foco.json")
N_COMPANHIAS = int(_m.group(1))

# a janela de estimacao do estudo de evento, lida do proprio script que a
# aplica -- nao digitada aqui
_est = re.search(r"EST_INI, EST_FIM = (-?\d+), (-?\d+)",
                 (RAIZ / "CVM" / "03_estudo_de_evento.py").read_text(encoding="utf-8"))
if not _est:
    raise SystemExit("nao achei EST_INI, EST_FIM em CVM/03_estudo_de_evento.py")
EST_INI, EST_FIM = int(_est.group(1)), int(_est.group(2))

# os parametros do Metodo, lidos dos scripts que os aplicam -- nao digitados.
# Se um script mudar, o texto muda junto; se o padrao sumir, a geracao para.
def _ler(rel, padrao, nome):
    m = re.search(padrao, (RAIZ / rel).read_text(encoding="utf-8"))
    if not m:
        raise SystemExit(f"nao achei {nome} em {rel}")
    return m


_S04 = "src/modelagem/04_modelagem_garch_svm_xgboost_petr4.py"
_S06 = "src/modelagem/06_analises_complementares_petr4.py"
_S10 = "src/modelagem/10_volatilidade_quantilica_petr4.py"
# o XGBoost de configuracao fixa, que produz os testes de significancia
_x = _ler(_S06, r"XGBClassifier\(n_estimators=(\d+), max_depth=(\d+), "
                r"learning_rate=([\d.]+), subsample=([\d.]+)", "o XGBoost fixo")
XGB_FIXO = {"arvores": _x.group(1), "prof": _x.group(2),
            "taxa": _x.group(3), "sub": _x.group(4)}
# as grades da selecao pela AUC de validacao (SVM e XGBoost)
_g = _ler(_S04, r"GRADE_SVM = \[\{'C': c\} for c in \(([^)]*)\)\]", "a grade do SVM")
GRADE_C = [c.strip() for c in _g.group(1).split(",")]
_g = _ler(_S04, r"for d in \(([^)]*)\) for lr in \(([^)]*)\)", "a grade do XGBoost")
GRADE_PROF = [c.strip() for c in _g.group(1).split(",")]
GRADE_TAXA = [c.strip() for c in _g.group(2).split(",")]
# a GARCH(1,1) com inovacoes t de Student
if not re.search(r"dist\s*=\s*'t'", (RAIZ / _S04).read_text(encoding="utf-8")):
    raise SystemExit("a GARCH do script 04 deixou de usar a t de Student")
# os quantis do comite
_q = _ler(_S10, r"QS = \[([^\]]*)\]", "os quantis do comite")
QUANTIS = [q.strip() for q in _q.group(1).split(",")]
# as janelas do HAR
_h = _ler(_S10, r'rolling\((\d+)\)\.mean\(\)\.shift\(1\)\s*\n.*?rolling\((\d+)\)',
          "as janelas do HAR")
HAR_JAN = (_h.group(1), _h.group(2))
# o minimo de pregoes na janela de estimacao do estudo de evento
MIN_EST = int(_ler("CVM/03_estudo_de_evento.py", r"MIN_EST = (\d+)", "MIN_EST").group(1))
# o limiar de Bonferroni da analise da PETR4
LIMIAR_BONF = FOCO["blocos"]["estudo_de_evento"]["limiar_bonferroni"]


def _lista(v, lang):
    """{0.5, 1, 10} em ingles; {0,5; 1; 10} em portugues -- em modo
    matematico, porque o renderizador LaTeX nao escapa chaves no texto."""
    if lang == "en":
        return "<<\\{" + ", ".join(v) + "\\}>>"
    return "<<\\{" + "; ".join(x.replace(".", ",") for x in v) + "\\}>>"


def _dec(x, lang):
    return str(x) if lang == "en" else str(x).replace(".", ",")

# o periodo da base da CVM, de numeros_artigo1.json ("01/2018 a 08/2026")
_MESES = {"en": ["January", "February", "March", "April", "May", "June", "July",
                 "August", "September", "October", "November", "December"],
          "pt": ["janeiro", "fevereiro", "março", "abril", "maio", "junho",
                 "julho", "agosto", "setembro", "outubro", "novembro",
                 "dezembro"]}
_per = re.fullmatch(r"(\d\d)/(\d{4}) a (\d\d)/(\d{4})",
                    _c("numeros_artigo1.json")["periodo"])
if not _per:
    raise SystemExit("periodo da CVM fora do formato MM/AAAA a MM/AAAA")
_m1, _a1, _m2, _a2 = _per.groups()
PERIODO_CVM = {
    "en": "%s %s to %s %s" % (_MESES["en"][int(_m1) - 1], _a1,
                              _MESES["en"][int(_m2) - 1], _a2),
    "pt": "%s de %s a %s de %s" % (_MESES["pt"][int(_m1) - 1], _a1,
                                   _MESES["pt"][int(_m2) - 1], _a2),
    "curto": "%s–%s" % (_a1, _a2[2:]),
}

# A base de precos da imprensa: 2.612 pregoes de 2016 a 2026. Nao ha JSON que
# guarde o total -- ele esta em Exame_qualificacao/.../3-metodologia.tex e no
# CLAUDE.md. Para o numero nao ficar solto, ele e CONFERIDO contra o JSON da
# direcao: o teste e o ultimo quarto do corte 60/15/25.
N_PREGOES_IMPRENSA = 2612
ANO_INI_IMPRENSA, ANO_FIM_IMPRENSA = 2016, 2026

# ------------------------------------------------ as DUAS safras do corpus
# Achado de 22/12/2026 (a pergunta do autor: "de onde vem a diferenca entre
# 261.960 e 205.697?"). Nao e um filtro: sao dois periodos de coleta.
#
#   2018-2025: 205.716 coletadas -> 205.697 apos limpeza leve (titulo vazio
#              ou com menos de 15 caracteres). Fonte: docs/DOCUMENTACAO_BASES.md
#              (secoes 1 e 2). O 205.697 e lido de acertividade_noticia.json.
#              E a safra da auditoria noticia a noticia (1.989 pregoes) e do
#              conjunto-ouro (datas de 2018 a 2025, lidas do .xlsx abaixo).
#   2016-2026: a mesma coleta acrescida de 2016-2017 e 2026, unida por
#              _merge_noticias.py (limpeza + dedup por hash do titulo):
#              262.042 -> 261.960. Fonte: Cap. 3 da dissertacao, citado em
#              Revisao_Dissertacao/PARECER.md (item M2). O CSV consolidado
#              NAO esta nesta maquina; seminario_novembro2026/
#              conferir_deck_mentoria.py valida o 261.960 quando estiver.
#              E a safra do modelo de direcao (2.612 pregoes; teste de
#              14/11/2023 a 29/06/2026, Mestrado_PETR4/modelo_meta.json e
#              memoria duas-bases-um-protocolo).
#
# O comite quantilico (491 de 1.964 pregoes) e PROVAVELMENTE da safra
# 2018-2025: a base_master daquela safra tinha ~1.986 pregoes, e 1.964 e o
# que sobra depois das defasagens de 22 dias. NAO CONFIRMADO: o
# resultados_vol_quantilica_petr4.json nao esta nesta maquina e nao guarda
# periodo. Ate conferir, o texto marca "a confirmar" -- ver PERIODO_VOL.
N_COLETA_2016_2026, N_CORPUS_2016_2026 = 262042, 261960
ANO_INI_2018, ANO_FIM_2025 = 2018, 2025

_ouro = __import__("pandas").read_excel(
    DADOS / "conjunto_ouro" / "conjunto_ouro_para_rotular.xlsx",
    sheet_name="Rotular")
_d_ouro = __import__("pandas").to_datetime(_ouro["Data"], errors="coerce")
OURO_INI, OURO_FIM = _d_ouro.min().year, _d_ouro.max().year
if (OURO_INI, OURO_FIM) != (ANO_INI_2018, ANO_FIM_2025):
    raise SystemExit("o conjunto-ouro saiu da safra 2018-2025: %s-%s"
                     % (OURO_INI, OURO_FIM))

# Periodo do comite quantilico: CONFIRMADO em 28/12/2026 pela aritmetica.
# A base_master da safra 2018-2025 tinha 1.986 pregoes (Cap. 4,
# tab:descritiva, "2018--2025", linha "Observacoes"; e docs/geradores/
# gerar_doc_etapa4_modelagem.py). O script 10 descarta exatamente as 22
# primeiras linhas (RV22 = rolling(22).mean().shift(1)), e 1.986 - 22 = 1.964,
# o n da rodada. Na base de 2016-2026 o n seria ~2.590. A conferencia abaixo
# para a geracao se o n do JSON deixar de bater.
N_BASE_2018_2025 = int(_ler("Exame_qualificacao/PesquisaMestrado_Qualificacao/"
                            "capitulos/4-resultados.tex",
                            r"Observações & ([\d.]+) &", "as observacoes de "
                            "2018-2025").group(1).replace(".", ""))
if VOL["n"] != N_BASE_2018_2025 - int(HAR_JAN[1]):
    raise SystemExit("o n do comite deixou de ser a base 2018-2025 menos 22")
PERIODO_VOL = {"en": "2018–2025", "pt": "2018–2025"}

BIB = B.Bib(AQUI / "comum" / "references.bib")

TD_MOD, TD_HUM = TET["direcao"]["Label_Sentimento"], TET["direcao"]["humano"]
TV_MOD, TV_HUM = TET["volatilidade"]["Label_Sentimento"], TET["volatilidade"]["humano"]
R2 = VOL["R2_OS_vs_B0_pct"]

# os dois testes sao o ultimo quarto de um corte 60/15/25 (int(n * 0.75)),
# como fazem 06_analises_complementares e 10_volatilidade_quantilica
if SIG["n_teste"] != N_PREGOES_IMPRENSA - int(N_PREGOES_IMPRENSA * 0.75):
    raise SystemExit("n_teste da direcao nao e o ultimo quarto de %d"
                     % N_PREGOES_IMPRENSA)
if VOL["n_teste"] != VOL["n"] - int(VOL["n"] * 0.75):
    raise SystemExit("n_teste da volatilidade nao e o ultimo quarto de n")
MAE = VOL["MAE"]


# ------------------------------------------------- numeros no idioma corrente
def _sep(s):
    return s.replace(".", ",") if X.IDIOMA == "pt" else s


def nu(x, c=2):
    """Numero com c casas."""
    return _sep("%.*f" % (c, x))


def pc(x, c=2):
    """Valor que ja esta em porcentagem."""
    return _sep("%.*f" % (c, x)) + "%"


def fr(x, c=2):
    """Fracao -> porcentagem."""
    return _sep("%.*f" % (c, x * 100)) + "%"


def mil(x):
    return "%s" % ("{:,}".format(x).replace(",", "." if X.IDIOMA == "pt" else ","))


def pp(x, c=2):
    """Um p-valor pronto para o texto.

    Acima de 0,001 sai com casas decimais. Abaixo, sai como potencia de dez
    ARREDONDADA PARA CIMA -- "p < 10^{-52}" para 1,22e-53 -- porque o numero
    exato em notacao cientifica nao se le, e o limite declarado tem de ser
    verdadeiro, nunca mais forte do que o dado permite.
    """
    if x >= 0.001:
        return "p = " + nu(x, c)
    return "p < 10^{%d}" % math.ceil(math.log10(x))


# a rodada com selecao pela AUC de validacao (script 04): esta no disco
META = _j("modelo_meta.json")

# O SVM da mesma rodada. O CSV que o script 04 grava
# (resultados_modelos_petr4.csv) nao esta nesta maquina; os numeros estao na
# tab:resultados_direcao do Cap. 4 da dissertacao, gerada daquele CSV. Sao
# lidos de la, e a linha do XGBoost e CONFERIDA contra o modelo_meta.json --
# se as duas fontes divergirem, a tabela nao e da mesma rodada e a geracao
# para.
_CAP4 = (RAIZ / "Exame_qualificacao" / "PesquisaMestrado_Qualificacao" /
         "capitulos" / "4-resultados.tex").read_text(encoding="utf-8")


def _linha_cap4(rotulo):
    m = re.search(re.escape(rotulo) + r"\}?\s*&\s*\\?(?:textbf\{)?([\d,]+)\\%"
                  r"(?:\})?\s*&.*?&.*?&\s*(?:\\textbf\{)?([\d,]+)", _CAP4)
    if not m:
        raise SystemExit(f"nao achei '{rotulo}' na tab:resultados_direcao")
    return (float(m.group(1).replace(",", ".")),
            float(m.group(2).replace(",", ".")))


SVM_FUS = _linha_cap4("SVM (Data Fusion)")
SVM_PRE = _linha_cap4("SVM (apenas preços)")
_XGB_CAP4 = _linha_cap4("XGBoost (Data Fusion)")
if (abs(_XGB_CAP4[0] - META["acuracia_teste_fusion"]) > 0.005
        or abs(_XGB_CAP4[1] - META["auc_teste_fusion"]) > 0.0006):
    raise SystemExit("tab:resultados_direcao nao e da rodada do modelo_meta.json")


# ------------------------------------------------ revisao do autor, 30/12/2026
# Sete ponderacoes do autor (PEDACO_7_revisao_do_autor.md). Tres pedem dado
# novo, que so a maquina de casa produz (src/modelagem/14_revisao_flairs.py):
# a GARCH estimada so no treino e o teste formal do comite. O resultado fica
# em dados/revisao_flairs.json, VERSIONADO. Enquanto ele nao existir, o texto
# fica no estado anterior (GARCH na serie inteira declarada como ressalva;
# comite como estimativa pontual). Quando existir, o texto passa a reportar a
# rodada corrigida -- e PARA se algo nao reproduzir ou mudar de natureza.
_REV_ARQ = AQUI / "dados" / "revisao_flairs.json"
REV = json.loads(_REV_ARQ.read_text(encoding="utf-8")) if _REV_ARQ.exists() else None
DIR, SEL, TST, VOLB = SIG, None, None, None
if REV:
    _g = REV["garch_treino"]
    if not _g["significancia"]["reproduz"]:
        raise SystemExit(
            "revisao_flairs.json: a rodada com a GARCH original NAO reproduziu "
            "o script 06 (51,45%, 336/653). Nao misturar rodadas: conferir a "
            "base_master antes de seguir.")
    if not _g["selecao_auc_validacao"]["reproduz"]:
        # esperado: a rodada publicada do 04 tem 652 pregoes, a base de hoje 653
        print("  [ATENCAO] a selecao do script 04 (652 pregoes) nao se reproduz "
              "da base_master atual; o artigo passa a reportar a selecao "
              "refeita pelo script 14 no mesmo teste de 653 pregoes do 06.")
    DIR = _g["significancia"]["garch_treino"]
    SEL = _g["selecao_auc_validacao"]["garch_treino"]
    # trava de natureza: o artigo diz que a direcao nao sai do acaso
    if (DIR["acc_data_fusion"] >= DIR["acc_classe_majoritaria"]
            or DIR["p_binomial_vs_50"] < 0.05
            or DIR["p_mcnemar_fusion_vs_precos"] < 0.05
            or any(v[0] >= DIR["acc_classe_majoritaria"]
                   for k, v in SEL.items() if not k.startswith("_"))):
        raise SystemExit(
            "GARCH no treino MUDOU A NATUREZA do resultado de direcao "
            "(supera a classe majoritaria ou ficou significativo). O texto nao "
            "pode ser regenerado sem ser reescrito: ver PEDACO_7.")
    if not REV["comite"]["reproduz_registrado"]:
        raise SystemExit(
            "revisao_flairs.json: o recorte 2018-2025 da base_master NAO "
            "reproduziu os 1.964 pregoes do comite. Decisao do autor: trocar o "
            "comite inteiro pela rodada da serie 2016-2026 (comite.serie_"
            "inteira_2016_2026) ou manter o comite sem teste. Ver PEDACO_7.")
    VOLB = REV["comite"]["recorte_2018_2025"]
    TST = VOLB["testes"]
    if VOLB["R2_OS_vs_B0_pct"]["Q1_quantil_pesos_sent"] <= VOLB["R2_OS_vs_B0_pct"]["Q1_pesos_iguais_sent"]:
        raise SystemExit("pesos iguais superaram o comite ponderado: reescrever")
    for _nome in ("Q1_quantil_pesos_sent_vs_HAR", "ponderado_vs_iguais_Q1"):
        if TST[_nome]["dm_quadratica"]["p_bicaudal"] >= 0.05:
            print("  [ATENCAO] DM de %s nao e significativo a 5%%: reler o "
                  "resumo, a contribuicao 2 e a conclusao." % _nome)
    if REV["comite"]["serie_inteira_2016_2026"]["R2_OS_vs_B0_pct"]["Q1_quantil_pesos_sent"] <= 0:
        print("  [ATENCAO] na serie 2016-2026 o comite NAO supera o HAR: o ganho "
              "depende da safra. Reler 'Risk is the sounder target' no resumo, "
              "a Discussao e a Conclusao antes de enviar.")

# a rodada de selecao pela AUC de validacao: corrigida, se houver
if SEL:
    XGB_SEL = SEL["XGBoost (Data Fusion — GARCH + NLP)"]
    SVM_FUS = SEL["SVM (Data Fusion — GARCH + NLP)"]
    SVM_PRE = SEL["SVM (Apenas Preços)"]
    PER_SEL = SEL["_periodo_teste"]
else:
    XGB_SEL = (META["acuracia_teste_fusion"], META["auc_teste_fusion"])
    PER_SEL = META["periodo_teste"]

# A anotacao humana, como metodo (ponderacao 3 do autor). Fontes:
# conjunto_ouro/relatorio_validacao_ouro.txt (concordancia com o modelo) e a
# propria planilha (confianca do rotulador). Anotador unico, o autor: o
# cabecalho da planilha e o guia de rotulagem (preparar_conjunto_ouro_petr4.py)
# preveem um rotulador; nao ha segundo anotador nem medida de concordancia
# entre anotadores (orientacoes/CITACOES_E_GAPS_2026-08-10.md).
_rel = (DADOS / "conjunto_ouro" / "relatorio_validacao_ouro.txt").read_text(encoding="utf-8")
_mk = re.search(r"Kappa de Cohen \.+\s+([\d.]+)", _rel)
_ma = re.search(r"Acurácia \(bruta, na amostra\) \.+\s+([\d.]+)%", _rel)
if not (_mk and _ma):
    raise SystemExit("nao achei kappa/acuracia em relatorio_validacao_ouro.txt")
KAPPA_OURO, CONC_OURO = float(_mk.group(1)), float(_ma.group(1))
CONF_ALTA = int((_ouro["Confianca_Rotulador"] == "Alta").sum())

# O alinhamento P0/P1 da auditoria noticia a noticia (ponderacao 4):
# acertividade_noticia.json, fracao de itens seguidos de alta, por classe.
def _p(h, s):
    for r in NOT["matriz"]:
        if r["horizonte"].startswith(h) and r["sentimento"] == s:
            return r["pct_subiu"]
    raise SystemExit("acertividade_noticia.json sem %s/%s" % (h, s))


P0_POS, P0_NEG, P1_POS, P1_NEG = _p("P0", "Positive"), _p("P0", "Negative"), \
    _p("P1", "Positive"), _p("P1", "Negative")

# A reconciliacao com a dissertacao (ponderacao 5): a suite de 15
# configuracoes do script 13, Cap. 4, tab:suite_experimentos. Mesmo teste de
# 653 pregoes, mesma classe majoritaria; os 54,52% sao a MELHOR das 15,
# ordenadas pela acuracia de teste, com limiar de decisao calibrado na
# validacao. O p contra a classe majoritaria e calculado aqui, de k e n.
_suite = (RAIZ / "Exame_qualificacao" / "PesquisaMestrado_Qualificacao" /
          "capitulos" / "4d-experimentos-suite.tex").read_text(encoding="utf-8")
_bl = _suite.split(r"\label{tab:suite_experimentos}")[1].split(r"\end{tabular}")[0]
_acc = [float(re.sub(r"[^\d.]", "", c.split("&")[3]))
        for c in _bl.splitlines() if c.count("&") == 6 and "Modelo" not in c]
_cap = re.search(r"teste, (\d+) pregões\)\. Baseline de classe majoritária: ([\d.]+)",
                 _suite)
if not _cap or int(_cap.group(1)) != SIG["n_teste"] \
        or abs(float(_cap.group(2)) - SIG["acc_classe_majoritaria"]) > 0.005:
    raise SystemExit("a suite do script 13 nao e do mesmo teste de 653 pregoes")
N_SUITE, SUITE_MAX = len(_acc), max(_acc)
_k = round(SUITE_MAX / 100 * SIG["n_teste"])
from scipy.stats import binomtest as _bt  # noqa: E402
P_SUITE_MAJ = _bt(_k, SIG["n_teste"], SIG["acc_classe_majoritaria"] / 100,
                  alternative="greater").pvalue
P_SUITE_50 = _bt(_k, SIG["n_teste"], 0.5, alternative="greater").pvalue


def pcel(x):
    """p-valor em celula de tabela: casas decimais, ou "<0.001"."""
    return nu(x, 3) if x >= 0.001 else "<" + nu(0.001, 3)


def sg(x, c=1):
    """Porcentagem com sinal explicito: +10.9%, -4.1%."""
    return ("+" if x > 0 else "") + pc(x, c)


def _mes(iso, lang):
    """2023-11-14 -> November 2023 / novembro de 2023."""
    nome = _MESES[lang][int(iso[5:7]) - 1]
    return f"{nome} {iso[:4]}" if lang == "en" else f"{nome.lower()} de {iso[:4]}"


# ---------------------------------------------------------------------- texto
# Titulo escolhido pelo autor em 11/12/2026, entre as tres propostas do
# PEDACO_1, e reescrito por ele em 22/12/2026 ("encontra um teto",
# "revela um ganho"); a versao EN acompanha a PT.
# Nomeia o RESULTADO em vez do metodo, e cobre os dois alvos.
# "||" marca onde quebrar a linha na capa.
TITULO = (
    "Direction Meets a Ceiling, Volatility Reveals a Gain:||"
    "Machine Learning on Financial News for a Brazilian Equity",
    "A direção encontra um teto, a volatilidade revela um ganho:||"
    "aprendizado de máquina sobre notícias financeiras "
    "para um ativo brasileiro",
)

PALAVRAS = (
    ["financial sentiment analysis", "stock direction prediction",
     "volatility forecasting", "quantile regression ensemble",
     "model diagnosis", "emerging markets"],
    ["análise de sentimento financeiro",
     "previsão de direção de ações",
     "previsão de volatilidade",
     "comitê de regressão quantílica",
     "diagnóstico de modelo", "mercados emergentes"],
)


def abstract():
    """Resumo revisado pelo autor em 11/12/2026, com tres correcoes de dado.

    1. A acuracia da fusao e a de `resultados_significancia_petr4.json`
       (51,45%), eleita fonte unica pelo achado G3 do parecer da dissertacao.
       A revisao do autor trazia 52,22%, que e o numero da safra A ainda
       impresso na `tab:resultados_direcao` do Capitulo 4 -- justamente a
       tabela que o G3 manda corrigir.
    2. O p do binomial e contra 50%, nao contra a classe majoritaria. A
       frase separa as duas comparacoes, para o p nao ser lido como teste
       contra 53,14%.
    3. O comite ponderado e o comparador de pesos iguais passam a ser a
       MESMA especificacao (Q1, com sentimento), diferindo so no peso. Antes
       o texto punha 10,92% (Q0, sem sentimento) contra 3,76% (Q1, com), o
       que atribuia ao peso um ganho que em parte era do atributo.

    E duas exigencias do veiculo, de template/formatting-instructions-
    latex.v2.2026.tex, linha 315: "The abstract should be no more than two
    hundred fifty words in length" e, em negrito, "Do not include references
    in your abstract!". Dai o resumo nao citar nada -- a Resolucao CVM 44 e o
    FinBERT-PT-BR entram citados na introducao, onde a regra nao se aplica.

    REESCRITO EM 12/12/2026 pelo parecer do coorientador, Prof. Emerson:
    "precisa deixar mais clara qual e a contribuicao cientifica; tambem pode
    ser um pouco menor; reduza um pouco a quantidade de dados que aparece."
    As tres mudancas, uma por pedido:

    a) CONTRIBUICAO. Ela era implicita, dissolvida entre os resultados. Agora
       ha uma frase que comeca por "Our contribution is", na terceira
       posicao, e que nomeia o protocolo (o teste de teto de rotulo) e o que
       ele permite fazer: separar o limite do modelo do limite da tarefa.
       A conclusao de que a direção nao se distingue do acaso virou
       consequencia dessa contribuicao, e nao o anuncio principal.
    b) TAMANHO. Em ingles, de 238 para 203 palavras na contagem
       estrita, e de 256 para 205 na contagem bruta, que e a do Word.
       A segunda importa: pela contagem bruta o resumo anterior
       ESTOURAVA o limite de 250 do evento, por causa dos p-valores,
       que agora sairam. Medido nos main.tex, o antigo recuperado do
       commit d5a988a.
    c) DADOS. De dezesseis valores para sete. Sairam: a linha de base da
       classe majoritaria, o tamanho do conjunto-ouro, a taxa de acerto do
       anotador humano, os quatro p-valores dos testes de teto e o
       comparador de pesos iguais da quantilica. Nenhum deles sustentava a
       tese do resumo sozinho, e todos reaparecem na secao de resultados.
       Ficaram os dois tamanhos de corpus, os pregoes de teste, a acuracia,
       as duas razoes de magnitude e o ganho de R2.
       Consequencia: a correcao 2 acima deixa de valer para este texto, pois
       nenhum dos dois p-valores da direcao e mais impresso aqui; e a 3
       continua valendo na escolha da chave (Q1_quantil_pesos_sent), ainda
       que o comparador de pesos iguais nao apareca mais.

    CORRIGIDO EM 22/12/2026: a frase "the same labels do shift the
    magnitude" era falsa para o primeiro degrau. Sob o rotulo do proprio
    transformer a razao de volatilidade e 0,965 (p = 0,502), sem efeito;
    sob o humano e 1,20 (p = 0,098), marginal; so a CVM e forte (1,33,
    p < 1e-52). Fonte: teto_do_classificador.json e
    estudo_evento_resultado.json. O resumo agora diz a gradacao, como a
    introducao.

    REVISADO PELO AUTOR EM 22/12/2026, na versao PT; a EN foi traduzida
    dela. Volta o comparador de pesos iguais (3,8%) e volta a classe
    majoritaria (53,14%), contra o pedido c) acima -- decisao do autor.
    Correcao aplicada: os 51,45% sao so do primeiro degrau, e a frase
    agora diz "com os rotulos do Transformer".

    CORRIGIDO EM 28/12/2026, na auditoria final contra os Resultados:
    (1) o resumo deixava o leitor entender que o ganho do comite vinha da
    noticia; os Resultados mostram que o sentimento nao ajuda dentro do
    comite (-0,05%, e o MAE sem ele e menor). Entrou "o ganho vem da
    ponderacao, e nao do texto". (2) "quase-eficiencia do preco diario"
    afirmava uma causa que o desenho nao testa; virou "a barreira esta no
    alvo, e nao no algoritmo", que e o que o teste de teto mede. Para caber
    nas 250 palavras: sairam "oficiais", "linear" e "intrinseca".

    REVISADO EM 30/12/2026 (ponderacoes do autor, PEDACO_7):
    (1) "a barreira esta no alvo, e nao no algoritmo" ficou delimitada ao
    desenho: "neste desenho, a barreira esta no alvo, e nao em quem le o
    texto" -- o teste troca o leitor do texto; nao testa todo algoritmo.
    (2) Quando o teste formal do comite existir (revisao_flairs.json), uma
    oracao diz se o Diebold-Mariano confirma o ganho, sem p-valor no resumo
    (pedido c do Prof. Emerson). (3) Para caber: sairam "together with price
    history", "(RBF kernel)" e "only".
    """
    return (
f"""Whoever holds a stock faces two questions: which way the price will move,
and by how much. News is one of the few public inputs plausibly tied to both,
which makes reading it automatically a natural machine-learning application.
Our main contribution is a protocol
for measuring how far this approach gets, a //label-ceiling test//,
in which a Portuguese financial transformer's sentiment score gives way to two
increasingly independent references: human annotation over a gold
set of headlines, and the materiality declaration filed by the issuing company
itself. This separates a limit of the model from a limit of the task. We fuse
sentiment from {mil(N_CORPUS_2016_2026)} press items
({ANO_INI_IMPRENSA}–{ANO_FIM_IMPRENSA}) with lagged price and risk features to
train SVM and XGBoost classifiers on the daily direction of PETR4 (B3),
complemented by an event study over {mil(AMO['total'])} regulatory filings.
Direction remains indistinguishable from chance under all three label sources
(with the transformer's labels, {pc(DIR['acc_data_fusion'])} against a majority
class of {pc(DIR['acc_classe_majoritaria'])} over {DIR['n_teste']}
out-of-sample sessions): within this design, the barrier lies in the target
rather than in the reader of the text. Magnitude, in contrast, responds more
clearly as the label grows more independent: marginally under human
annotation (volatility ratio {nu(TV_HUM['razao'])}) and strongly under the
issuer's declaration (absolute return ratio {nu(FR_MAG['razao'])}). Risk is
therefore the sounder target: a quantile-regression
ensemble with inverse-error weights raises out-of-sample <<R^2>> by
{pc(R2['Q1_quantil_pesos_sent'], 1)} over the HAR benchmark, against
{pc(R2['Q1_pesos_iguais_sent'], 1)} under equal weights{_dm_resumo('en')}; the
gain comes from the weighting, not from the text.""",

f"""Quem detém uma ação enfrenta duas perguntas: para que lado o preço irá se
mover e em que magnitude. O fluxo noticioso é um dos poucos insumos públicos
plausivelmente ligados a ambas as dimensões, o que torna sua leitura
automática, em conjunto com o histórico de preços, uma aplicação natural de
aprendizado de máquina. Nossa principal contribuição é um protocolo para medir
o alcance real dessa abordagem -- um //teste de teto de rótulo// -- no qual o
escore de sentimento de um Transformer ajustado ao domínio financeiro em
português cede lugar a duas referências progressivamente mais independentes: a
anotação humana de um conjunto-ouro de manchetes e a declaração de
materialidade feita pela própria companhia emissora. Essa estratégia permite
separar o limite do modelo do limite intrínseco da tarefa. Para isso,
avaliamos o sentimento de {mil(N_CORPUS_2016_2026)} notícias da imprensa
financeira ({ANO_INI_IMPRENSA}–{ANO_FIM_IMPRENSA}) fundido a
atributos defasados de preço e risco no treinamento de classificadores SVM
e XGBoost para a direção diária do ativo PETR4 (B3),
complementados por um estudo de evento sobre {mil(AMO['total'])} divulgações
regulatórias. A previsão de direção permanece indistinguível do acaso
sob as três fontes de rótulo (com os rótulos do Transformer,
{pc(DIR['acc_data_fusion'])} contra {pc(DIR['acc_classe_majoritaria'])} da
classe majoritária em {DIR['n_teste']} pregões fora da amostra): neste
desenho, a barreira está no alvo, e não em quem lê o texto. A magnitude dos movimentos, em contraste, responde com nitidez
crescente conforme aumenta a independência do rótulo: de forma marginal sob a
anotação humana (razão de volatilidade de {nu(TV_HUM['razao'])}) e com forte
expressividade sob a declaração do emissor (razão de retorno absoluto de
{nu(FR_MAG['razao'])}). O risco mostra-se, portanto, o alvo mais sólido: na
previsão de volatilidade, um comitê de regressão quantílica com pesos
inversamente proporcionais ao erro eleva o <<R^2>> fora da amostra em
{pc(R2['Q1_quantil_pesos_sent'], 1)} sobre a referência HAR, frente a
{pc(R2['Q1_pesos_iguais_sent'], 1)} com pesos iguais{_dm_resumo('pt')}; o
ganho vem da ponderação, e não do texto.""")


def _dm_resumo(lang):
    """A oracao do resumo sobre o teste formal do comite: vazia sem o
    revisao_flairs.json; com ele, diz se o Diebold-Mariano confirma."""
    if not TST:
        return ""
    ok = TST["Q1_quantil_pesos_sent_vs_HAR"]["dm_quadratica"]["p_bicaudal"] < 0.05
    if lang == "en":
        return (", confirmed by a Diebold–Mariano test" if ok else
                ", not confirmed by a Diebold–Mariano test at 5%")
    return (", ganho que o teste de Diebold–Mariano confirma" if ok else
            ", ganho que o teste de Diebold–Mariano não confirma a 5%")


# ---------------------------------------------------------------------------
# Textos que dependem da rodada de casa (dados/revisao_flairs.json). Sem ela,
# o texto fica no estado de 28/12 (GARCH como ressalva; comite sem teste).
# Com ela, cada funcao troca a frase pela que o dado sustenta. O veredicto
# "significativo / nao significativo" sai do p, nunca digitado.
# ---------------------------------------------------------------------------
def _T(lang, en, pt):
    return en if lang == "en" else pt


def _pdm(nome):
    return TST[nome]["dm_quadratica"]["p_bicaudal"]


def _cobre_comite(lang):
    if TST:
        return _T(lang, ", the volatility ensemble included",
                  ", inclusive a do comitê de volatilidade")
    return _T(lang, " except the volatility ensemble, whose gain is reported as "
                    "a point estimate",
              " exceto a do comitê de volatilidade, cujo ganho é relatado como "
              "estimativa pontual")


def _garch_metodo(lang):
    if REV:
        return _T(lang,
                  "The GARCH parameters are estimated on the training split only "
                  "and then held fixed to filter the whole series, so no parameter "
                  "has seen the validation or the test quarter.",
                  "Os parâmetros da GARCH são estimados só no treino e depois "
                  "mantidos fixos para filtrar a série inteira, de modo que nenhum "
                  "parâmetro viu a validação nem o quarto de teste.")
    return _T(lang,
              "One caveat applies to both models alike: the GARCH parameters are "
              "estimated once on the whole series, so the volatility predictor, "
              "although lagged, rests on parameters that have seen the test "
              "quarter.",
              "Uma ressalva vale para os dois modelos igualmente: os parâmetros "
              "da GARCH são estimados uma vez sobre a série inteira, de modo que "
              "o preditor de volatilidade, embora defasado, apoia-se em "
              "parâmetros que viram o quarto de teste.")


def _garch_res(lang):
    if not REV:
        return ""
    return _T(lang,
              f" These figures use the GARCH estimated on the training split; "
              f"with the whole-series GARCH used before, the fusion model reached "
              f"{pc(SIG['acc_data_fusion'])} and the price-only "
              f"{pc(SIG['acc_apenas_precos'])}, the same verdict.",
              f" Esses números usam a GARCH estimada no treino; com a GARCH da "
              f"série inteira, usada antes, a fusão chegava a "
              f"{pc(SIG['acc_data_fusion'])} e o modelo só de preço a "
              f"{pc(SIG['acc_apenas_precos'])}, o mesmo veredicto.")


def _teste_metodo(lang):
    if not TST:
        return _T(lang,
                  "No formal test of predictive accuracy is applied to this "
                  "comparison, and its gain is a point estimate.",
                  "Nenhum teste formal de acurácia preditiva é aplicado a essa "
                  "comparação, e seu ganho é uma estimativa pontual.")
    bs = VOLB["bootstrap"]
    return _T(lang,
              f"Each comparison is tested by the Diebold–Mariano test "
              f"[[diebold1995]] on squared error, a loss that ranks forecasts "
              f"consistently under a noisy volatility proxy [[patton2011]], with "
              f"Newey–West variance and two-sided; the 95% interval of the "
              f"<<R^2>>-OS comes from {mil(bs['replicas'])} stationary-bootstrap "
              f"replicates [[politis1994]] with a mean block of "
              f"{bs['bloco_medio']:.0f} sessions.",
              f"Cada comparação é testada pelo teste de Diebold–Mariano "
              f"[[diebold1995]] sobre o erro quadrático, perda que ordena as "
              f"previsões de modo consistente sob uma medida ruidosa da "
              f"volatilidade [[patton2011]], com variância de Newey–West e "
              f"bicaudal; o intervalo de 95% do <<R^2>>-OS vem de "
              f"{mil(bs['replicas'])} réplicas de bootstrap estacionário "
              f"[[politis1994]] com bloco médio de {bs['bloco_medio']:.0f} "
              f"pregões.")


def _vol_testes(lang):
    if not TST:
        return _T(lang, " The weighting thus carries most of the gain.",
                  " A ponderação responde, assim, pela maior parte do ganho.")
    ic = TST["Q1_quantil_pesos_sent_vs_HAR"]["bootstrap_R2_OS_pct"]["ic95"]
    a = _pdm("Q1_quantil_pesos_sent_vs_HAR")
    b = _pdm("Q1_pesos_iguais_sent_vs_HAR")
    c = _pdm("ponderado_vs_iguais_Q1")
    lo, hi = pc(ic[0], 1), pc(ic[1], 1)
    s = _T(lang,
           f" Against the HAR, the Diebold–Mariano test gives <<{pp(a, 3)}>> for "
           f"the weighted ensemble, whose 95% bootstrap interval for the gain is "
           f"[{lo}, {hi}], and <<{pp(b, 3)}>> for equal weights; weighted against "
           f"equal weights, <<{pp(c, 3)}>>.",
           f" Contra o HAR, o teste de Diebold–Mariano dá <<{pp(a, 3)}>> para o "
           f"comitê ponderado, cujo intervalo de 95% por bootstrap para o ganho é "
           f"[{lo}; {hi}], e <<{pp(b, 3)}>> para os pesos iguais; ponderado "
           f"contra pesos iguais, <<{pp(c, 3)}>>.")
    if c < 0.05:
        return s + _T(lang, " The weighting carries the gain.",
                      " É a ponderação que carrega o ganho.")
    return s + _T(lang,
                  " The weighting carries most of the point gain, but the two "
                  "weightings are not distinguishable at 5%.",
                  " A ponderação carrega a maior parte do ganho pontual, mas as "
                  "duas ponderações não se distinguem a 5%.")


def _vol_fecho(lang):
    if not TST:
        return _T(lang, " These gains are point estimates on one test window, "
                        "without a formal test of predictive accuracy.",
                  " Esses ganhos são estimativas pontuais numa única janela de "
                  "teste, sem teste formal de acurácia preditiva.")
    s = REV["comite"]["serie_inteira_2016_2026"]
    r2 = s["R2_OS_vs_B0_pct"]["Q1_quantil_pesos_sent"]
    p = s["testes"]["Q1_quantil_pesos_sent_vs_HAR"]["dm_quadratica"]["p_bicaudal"]
    return _T(lang,
              f" On the whole {s['inicio'][:4]}–{s['fim'][:4]} series, the vintage "
              f"of the direction model ({s['n_teste']} test sessions), the "
              f"weighted ensemble changes out-of-sample <<R^2>> over the HAR by "
              f"{sg(r2)} (<<{pp(p, 3)}>>).",
              f" Na série inteira de {s['inicio'][:4]}–{s['fim'][:4]}, a safra do "
              f"modelo de direção ({s['n_teste']} pregões de teste), o comitê "
              f"ponderado altera o <<R^2>> fora da amostra sobre o HAR em "
              f"{sg(r2)} (<<{pp(p, 3)}>>).")


def _tab3_cabeca():
    c = [("Model", "Modelo"), "MAE", "<<R^2>>-OS"]
    return c + [("DM p", "p DM")] if TST else c


def _tab3_linhas():
    def dm(nome):
        return [pcel(_pdm(nome))] if TST else []
    vazio = ["–"] if TST else []
    mae_eq = nu(VOLB["MAE"]["Q1_pesos_iguais_sent"], 3) if TST else "–"
    return [
        [("Historical mean", "Média histórica"), nu(MAE['media_historica'], 3), "–"] + vazio,
        [("HAR (benchmark)", "HAR (referência)"), nu(MAE['B0_HAR'], 3), "–"] + vazio,
        [("HAR + sentiment", "HAR + sentimento"), nu(MAE['B1_HAR_sent'], 3),
         sg(R2['B1_HAR_sent'])] + dm("HAR_sent_vs_HAR"),
        [("Quantile, equal w., + sent.", "Quantílico, pesos iguais, + sent."),
         mae_eq, sg(R2['Q1_pesos_iguais_sent'])] + dm("Q1_pesos_iguais_sent_vs_HAR"),
        [("Quantile, weighted", "Quantílico ponderado"),
         nu(MAE['Q0_quantil_pesos'], 3), sg(R2['Q0_quantil_pesos'])] + dm("Q0_quantil_pesos_vs_HAR"),
        [("Quantile, weighted, + sent.", "Quantílico ponderado, + sent."),
         nu(MAE['Q1_quantil_pesos_sent'], 3), sg(R2['Q1_quantil_pesos_sent'])]
        + dm("Q1_quantil_pesos_sent_vs_HAR")]


def _tab3_leg(lang):
    if TST:
        return _T(lang, " DM p: two-sided Diebold–Mariano test against the HAR, "
                        "squared error, Newey–West variance.",
                  " p DM: teste de Diebold–Mariano bicaudal contra o HAR, erro "
                  "quadrático, variância de Newey–West.")
    return _T(lang, " The run does not compute the MAE of the equal-weight "
                    "ensemble. Point estimates, without a test of predictive "
                    "accuracy.",
              " A rodada não calcula o MAE do comitê de pesos iguais. "
              "Estimativas pontuais, sem teste de acurácia preditiva.")


def _lim_comite(lang):
    if TST:
        return _T(lang, "; the ensemble uses the 2018–2025 vintage of the corpus "
                        "and the direction model the 2016–2026 one (Table 1), "
                        "which is why the ensemble is re-run on the latter",
                  "; o comitê usa a safra 2018–2025 do corpus e o modelo de "
                  "direção a de 2016–2026 (Tabela 1), razão de o comitê ser "
                  "refeito também nesta")
    return _T(lang, "; the ensemble gain is a point estimate without a test of "
                    "equal predictive accuracy, and the direction model and the "
                    "ensemble come from different corpus vintages (Table 1)",
              "; o ganho do comitê é uma estimativa pontual, sem teste de "
              "igualdade de acurácia preditiva, e o modelo de direção e o comitê "
              "vêm de safras diferentes do corpus (Tabela 1)")


def _lim_garch(lang):
    if REV:
        return ""
    return _T(lang,
              " The GARCH parameters are estimated on the whole series: the leak "
              "touches the price-only and the fusion models alike and cannot "
              "produce a negative result, but it must be removed by "
              "re-estimating on the training split.",
              " Os parâmetros da GARCH são estimados na série inteira: o "
              "vazamento atinge igualmente os modelos só de preço e de fusão e "
              "não pode produzir um resultado negativo, mas precisa ser eliminado "
              "pela reestimação apenas no treino.")


def _dm_conc(lang):
    if not TST:
        return ""
    return f" (Diebold–Mariano <<{pp(_pdm('Q1_quantil_pesos_sent_vs_HAR'), 3)}>>)"


def _proximos(lang):
    if REV:
        return _T(lang,
                  "The next steps are a second annotator for the gold set, "
                  "rolling re-estimation in place of the single split, and "
                  "replication across the companies of the event study.",
                  "Os próximos passos são um segundo anotador para o "
                  "conjunto-ouro, a reestimação deslizante no lugar do corte "
                  "único e a replicação nas companhias do estudo de evento.")
    return _T(lang,
              "The next steps are re-estimating the GARCH on the training split, "
              "a formal test of predictive accuracy for the ensemble and "
              "replication across the companies of the event study.",
              "Os próximos passos são reestimar a GARCH apenas no treino, aplicar "
              "ao comitê um teste formal de acurácia preditiva e replicar a "
              "análise nas companhias do estudo de evento.")


def corpo():
    # Introducao revista em 22/12/2026, depois da pergunta do autor sobre os
    # [24/12/2026: o paragrafo de Bollen, Schumaker e Masterson foi movido
    # para Related Work; aqui ficou uma ponte de uma frase e a linha de
    # base majoritaria.]
    # numeros altos da literatura: (1) o paragrafo de Bollen, Schumaker e
    # Masterson diz POR QUE os numeros sao altos (13/15 pregoes e refutacao;
    # 20 minutos; operacoes e atributos nao divulgados), com fonte no Cap. 4
    # da qualificacao e no PDF em referencia/; (2) "a pipeline e mantida
    # fixa" virou "a pergunta e mantida fixa" -- o rotulo humano roda numa
    # regra de decisao, nao no SVM/XGBoost, e a CVM num estudo de evento;
    # (3) a magnitude passou a ser dita em gradacao; (4) "fato relevante",
    # porque o Comunicado ao Mercado tem p = 0,027 na direcao.
    return [
("secao", "Introduction", "Introdução"),

("p0",
f"""An investor holding a stock faces two questions, and they are not the same
question asked twice. The first is directional: will the price close the
session above or below today's close? The second is about magnitude: how far
will it swing, whatever the direction? The first guides the decision to hold
or to sell; the second sets the position size, the pricing of options and the
capital a trading desk must set aside as margin. Neither is simple to
anticipate from the price history alone, and the news flow is among the few
public inputs that plausibly carry information about both.""",

f"""Quem detém uma ação enfrenta duas perguntas, e elas não são a mesma
pergunta formulada duas vezes. A primeira é direcional: o preço vai encerrar o
pregão acima ou abaixo do fechamento de hoje? A segunda é de magnitude: quanto
ele vai oscilar, independentemente do sentido? A primeira orienta a decisão de
manter ou vender o ativo; a segunda define o tamanho da posição, a precificação
de opções e o capital que uma mesa de operações precisa reservar como margem.
Nenhuma das duas é simples de antecipar apenas pela série histórica de preços,
e o noticiário figura entre os poucos insumos públicos que plausivelmente
carregam informação sobre ambas."""),

("p",
f"""Brazilian securities regulation treats that link as a settled premise
rather than a mere hypothesis: a listed company must disclose any act or fact
it judges capable of materially influencing the quoted price of its
securities, or investors' decision to buy, sell or hold them [[cvm2021]].
Processing such text automatically and integrating it with price history is
therefore a natural application of machine learning. What this paper offers is
not merely one more predictive pipeline of this kind, but a protocol for
establishing how far any similar approach can get: a //label-ceiling test//
that tells a limitation of the algorithm apart from a limitation of the task
itself.""",

f"""A regulação brasileira trata esse vínculo como premissa consolidada, e
não como mera hipótese: a companhia aberta deve divulgar todo ato ou fato que
julgue capaz de influir de modo ponderável na cotação de seus valores
mobiliários ou na decisão dos investidores de comprá-los, vendê-los ou
mantê-los [[cvm2021]]. Processar esses textos automaticamente e integrá-los ao
histórico de preços constitui, portanto, uma aplicação natural de aprendizado
de máquina. O que este artigo oferece não é apenas mais um fluxo preditivo
desse tipo, mas um protocolo para estabelecer até onde qualquer abordagem
semelhante consegue chegar: um //teste de teto de rótulo// que distingue a
limitação do algoritmo da limitação própria da tarefa."""),

("p",
f"""The high directional accuracies in the literature
[[bollen2011,schumaker2009,masterson2025]] come from targets, horizons and
evaluation windows unlike next-session prediction for a liquid stock, as the
next section details. Our benchmark is also stricter than chance: always
naming the more frequent class reaches {pc(DIR['acc_classe_majoritaria'])} in
the test window, and every directional figure here is set against that
majority baseline, not against 50%.""",

f"""As acurácias direcionais elevadas da literatura
[[bollen2011,schumaker2009,masterson2025]] vêm de alvos, horizontes e janelas
de avaliação distintos da previsão do pregão seguinte para uma ação líquida,
como detalha a seção seguinte. Nosso critério é, além disso, mais exigente que
o acaso: apontar sempre a classe mais frequente atinge
{pc(DIR['acc_classe_majoritaria'])} na janela de teste, e todo número
direcional aqui é confrontado com essa linha de base majoritária, e não com
50%."""),

("p",
f"""When a sentiment variable adds no predictive power, one response is to try
to improve the text encoder; for Portuguese, this line has produced
general-purpose models [[souza2020]] and versions adapted to the financial
domain [[santos2023]]. That strategy, however, presumes that the bottleneck
lies in the language model rather than in the target itself. The two
hypotheses lead to opposite decisions: a weak model is worth replacing,
whereas a target that cannot be learned from the public information available
will not yield to any encoder.""",

f"""Quando uma variável de sentimento não agrega poder preditivo, uma resposta
é tentar aprimorar o codificador textual; em português, essa trajetória
produziu modelos de propósito geral [[souza2020]] e versões adaptadas ao
domínio financeiro [[santos2023]]. Tal estratégia, contudo, parte do
pressuposto de que o gargalo reside no modelo de linguagem, e não no próprio
alvo. As duas hipóteses levam a decisões opostas: justifica-se substituir um
modelo fraco, ao passo que um alvo não aprendível a partir da informação
pública disponível não cederá a nenhum codificador."""),

("p",
f"""We separate these two explanations by changing the source of the label,
not the predictive architecture. The asset is the preferred share of
Petrobras on the B3 exchange (PETR4), exposed both to international oil prices
and to domestic political risk. Holding the predictive question fixed, we draw
the labels from three sources of increasing independence: (i) the financial
transformer under scrutiny, whose scores feed the classifiers; (ii) human
annotation of a gold set of {TET['n']} headlines under the same decision rule
-- independent of the algorithm, though still a researcher's reading; and
(iii) the regulatory category under which the company filed the document with
the CVM, assigned by its Investor Relations Director under a legal duty to
disclose, before and without knowledge of this study. The third is not a proxy
for materiality but a formal declaration of it by the party that holds the
primary information. Because it exists only for official filings, it is
evaluated through an event study over {mil(AMO['total'])} filings by
{N_COMPANHIAS} listed companies, {FOCO_P4['n']} of them PETR4 material
facts.""",

f"""Separamos essas duas explicações alterando a fonte do rótulo, e não a
arquitetura preditiva. O ativo é a ação preferencial da Petrobras na B3
(PETR4), exposta às cotações internacionais do petróleo e ao risco político
doméstico. Mantendo fixa a pergunta preditiva, extraímos os rótulos de três
fontes de independência crescente: (i) o próprio Transformer financeiro sob
escrutínio, cujos escores alimentam os classificadores; (ii) a anotação humana
de um conjunto-ouro de {TET['n']} manchetes, sob a mesma regra de decisão --
independente do algoritmo, mas ainda a leitura de um pesquisador; e (iii) a
categoria regulatória sob a qual a companhia protocolou o documento na CVM,
atribuída por seu Diretor de Relações com Investidores sob dever legal de
divulgação, antes deste estudo e sem conhecimento dele. A terceira não é uma
proxy de materialidade, mas uma declaração formal dela, feita por quem detém a
informação primária. Como só existe nos comunicados oficiais, é avaliada por
um estudo de evento sobre {mil(AMO['total'])} divulgações de {N_COMPANHIAS}
companhias, {FOCO_P4['n']} delas fatos relevantes da PETR4."""),

("p",
f"""Direction fails under all three label sources, while magnitude separates
the more clearly the more independent the label: inert under the automatic
scores, marginal under human annotation, clear under the issuer's
declaration. What news carries about this asset seems to concern the size of
the swing, not its sign. We pursue that path with a quantile-regression
ensemble [[koenker1978]] whose inverse-error weights improve volatility
forecasts over the heterogeneous autoregressive HAR model [[corsi2009]] -- a
gain that, as the results show, comes from the weighting rather than from the
text.""",

f"""A direção falha sob as três fontes de rótulo, enquanto a magnitude se
separa tanto mais quanto mais independente é o rótulo: inerte sob os escores
automáticos, marginal sob a anotação humana, nítida sob a declaração do
emissor. O que a notícia carrega sobre esse ativo parece dizer respeito ao
tamanho da oscilação, e não ao seu sentido. Seguimos essa via com um comitê de
regressão quantílica [[koenker1978]] cujos pesos inversos ao erro aprimoram a
previsão de volatilidade frente ao modelo autorregressivo heterogêneo HAR
[[corsi2009]] -- ganho que, como mostram os resultados, vem da ponderação, e
não do texto."""),

("p",
 "In short, this paper makes three main contributions:",
 "Em síntese, este artigo apresenta três contribuições principais:"),

("marc",
f"""A **label-ceiling test** that tells a weak model apart from an unlearnable
target by replacing the source of the label while the predictive task stays
fixed -- an answer to the recurring objection that a better classifier would
have succeeded. Its third rung, the issuer's own declaration of materiality,
overcomes the limitation inherent to manual labelling.""",

f"""Um **teste de teto de rótulo** que distingue um modelo fraco de um alvo
não aprendível ao substituir a fonte do rótulo mantendo fixa a tarefa
preditiva -- uma resposta à objeção recorrente de que um classificador melhor
teria êxito. Seu terceiro degrau, a declaração de materialidade do próprio
emissor, supera a limitação inerente à rotulagem manual."""),

("marc",
f"""A **weighted quantile-regression ensemble** that raises out-of-sample
<<R^2>> in volatility forecasting by {pc(R2['Q1_quantil_pesos_sent'], 1)} over
the HAR benchmark, showing empirically that the weighting scheme is the
mechanism behind the gain: under equal weights, the improvement falls to
{pc(R2['Q1_pesos_iguais_sent'], 1)}.""",

f"""Um **comitê de regressão quantílica ponderado** que eleva o <<R^2>> fora
da amostra na previsão de volatilidade em {pc(R2['Q1_quantil_pesos_sent'], 1)}
sobre a referência HAR, demonstrando empiricamente que o esquema de ponderação
é o mecanismo determinante do ganho: sob pesos iguais, a melhora cai para
{pc(R2['Q1_pesos_iguais_sent'], 1)}."""),

("marc",
f"""**Empirical evidence in Portuguese and for an emerging market**, bringing
together {mil(N_CORPUS_2016_2026)} press items and {mil(AMO['total'])} official
filings, with the negative and the positive results reported together, a
significance test for every comparison{_cobre_comite('en')}, and a table
reconciling the samples and periods behind each figure.""",

f"""**Evidência empírica em língua portuguesa e em mercado emergente**,
reunindo {mil(N_CORPUS_2016_2026)} notícias jornalísticas e
{mil(AMO['total'])} divulgações oficiais, com os resultados negativos e
positivos relatados em conjunto, teste de significância em toda
comparação{_cobre_comite('pt')}, e uma tabela de reconciliação entre as
amostras e os períodos por trás de cada número."""),

# ------------------------------------------------- pedaco 3: Related Work e Data
# Related Work encurtado em 24/12/2026 (de ~1.050 para ~560 palavras), a
# pedido do autor, para abrir espaco aos Resultados. Criterio: fica o que
# sustenta uma afirmacao que o artigo usa; sai o catalogo. Sairam Corredor,
# Gross-Klussmann, Nguyen, Fernandez-Gavilanes, Ballings, Nobre, Omuya,
# Vargas, Carta, Wang, Barak, Li (2014), Huang, Nizer e Oliveira; as entradas
# continuam no .bib, fora de CHAVES_CITADAS. Detalhe em PEDACO_5_resultados.md.
# Fontes de cada afirmacao: as mesmas da versao anterior (Cap. 2 da
# dissertacao; memorias numeros-altos-da-literatura, encoders-ingles-
# levantamento, onde-a-literatura-nos-supera, dissertacao-enriquecimento-
# silva2018; script 10 para o desenho do comite).
("secao", "Related Work", "Trabalhos relacionados"),

("sub", "Sentiment and Directional Prediction",
        "Sentimento e previsão direcional"),

("p0",
f"""Under the efficient-market hypothesis, public information is quickly
impounded in prices [[fama1970,malkiel2003]]; news nonetheless carries
information. Media pessimism predicts downward pressure followed by reversal
[[tetlock2007]], stock-forum messages carry information about volatility
[[antweiler2004]], and the effect of news on risk and returns is stronger in
emerging markets [[calomiris2019]]. High directional accuracies come from
other designs. [[&bollen2011]] reported 86.7% on the daily direction of the
Dow Jones -- thirteen of fifteen test sessions, on an index, a result that did
not survive the longer series of [[&lachanski2017]]; [[&schumaker2009]] reached
71.18% for the price twenty minutes after publication; and, at this
conference, [[&masterson2025]] reached 70% on four months of trades with
undisclosed proprietary features. None used a transformer: what separates
their figures from ours is the target, the horizon and the window, not the
reader of the text.""",

f"""Sob a hipótese de mercados eficientes, a informação pública é rapidamente
incorporada aos preços [[fama1970,malkiel2003]]; o noticiário, ainda assim,
carrega informação. O pessimismo da mídia antecede pressão de queda seguida de
reversão [[tetlock2007]], mensagens de fóruns trazem informação sobre a
volatilidade [[antweiler2004]], e o efeito do noticiário sobre risco e retorno
é mais forte em mercados emergentes [[calomiris2019]]. As acurácias
direcionais elevadas vêm de outros desenhos. [[&bollen2011]] relataram 86,7%
na direção diária do Dow Jones -- treze de quinze pregões de teste, sobre um
índice, resultado que não resistiu à série mais longa de [[&lachanski2017]];
[[&schumaker2009]] chegaram a 71,18% para o preço vinte minutos após a
publicação; e, neste próprio evento, [[&masterson2025]] atingiram 70% em quatro
meses de operações, com atributos proprietários não divulgados. Nenhum usou um
Transformer: o que separa os números deles dos nossos é o alvo, o horizonte e
a janela, e não o leitor do texto."""),

("sub", "Text Representation and the Brazilian Case",
        "Representação textual e o caso brasileiro"),

("p0",
f"""Text representation moved from dictionaries to contextual models
[[farimani2022]]: general-purpose dictionaries misread financial documents
[[loughran2011]], context-capturing features beat isolated counts
[[hagenau2013]], support vector machines suit financial prediction
[[henrique2019]], and fusing prices with news sentiment beats either source
alone [[li2020]]. Transformers [[vaswani2017]] brought pre-trained encoders:
FinBERT for English financial sentiment [[araci2019]], and FinBERT-PT-BR
[[santos2023]], derived from the Portuguese BERTimbau [[souza2020]] by further
pre-training on over a million financial texts. Work with these encoders
seldom asks whether the directional bottleneck survives a human or an official
label. The closest Brazilian precedent, [[&silva2018]], related over
forty-five thousand //Valor Econômico// items (2011–2017) to the IBOVESPA
through lexical counts, GARCH and quantile regression, finding asymmetric
effects and gains in volatility forecasting. We depart from it with a
Portuguese financial transformer, a single politically exposed stock and the
label-ceiling test.""",

f"""A representação textual migrou de dicionários para modelos contextuais
[[farimani2022]]: dicionários de uso geral leem mal documentos financeiros
[[loughran2011]], atributos que capturam o contexto superam a contagem isolada
[[hagenau2013]], as máquinas de vetores de suporte servem bem à previsão
financeira [[henrique2019]], e fundir preços e sentimento supera cada fonte
isolada [[li2020]]. Os Transformers [[vaswani2017]] trouxeram codificadores
pré-treinados: o FinBERT para o sentimento financeiro em inglês [[araci2019]]
e o FinBERT-PT-BR [[santos2023]], derivado do BERTimbau [[souza2020]] por
pré-treinamento adicional sobre mais de um milhão de textos financeiros.
Raramente se pergunta se o gargalo direcional resiste a um rótulo humano ou
oficial. O precedente brasileiro mais próximo, [[&silva2018]], relacionou mais
de quarenta e cinco mil notícias do //Valor Econômico// (2011–2017) ao
IBOVESPA por contagem léxica, GARCH e regressão quantílica, e encontrou efeitos
assimétricos e ganhos na previsão da volatilidade. Afastamo-nos dele com um
Transformer financeiro em português, uma única ação politicamente exposta e o
teste de teto de rótulo."""),

("sub", "Volatility Modelling", "Modelagem de volatilidade"),

("p0",
f"""Volatility clusters and persists, as the GARCH(1,1) captures
[[bollerslev1986]], hard to beat on exchange-rate data [[hansen2005]]; the HAR
[[corsi2009]], with daily, weekly and monthly averages of past realized
volatility, is the linear benchmark. At scale, news improves on it:
[[&bodilsen2025]] obtained significant gains over the HAR family from news
analytics, and [[&halouskova2025]], combining FinBERT sentiment with attention
over 404 S&P 500 stocks and five-minute realized variance, beat the HAR in
98.76% of cases, most on days of extreme variation. Both have intraday data
and hundreds of assets, which ours lacks, and set the standard for reading
daily, single-asset evidence. Tail-concentrated effects suit quantile
regression [[koenker1978]]; [[&silva2018]] obtained her volatility gains by
combining quantile regressions with variable weights, the design we adapt to
the HAR.""",

f"""A volatilidade se agrupa e persiste, como captura a GARCH(1,1)
[[bollerslev1986]], difícil de superar em dados de câmbio [[hansen2005]]; o
HAR [[corsi2009]], com médias diária, semanal e mensal da volatilidade
realizada passada, é a referência linear. Em escala, a notícia o supera:
[[&bodilsen2025]] obtiveram ganhos significativos sobre a família HAR com
indicadores de notícias, e [[&halouskova2025]], ao combinar o sentimento do
FinBERT a medidas de atenção sobre 404 ações do S&P 500 e a variância realizada
de cinco minutos, venceram o HAR em 98,76% dos casos, sobretudo nos dias de
variação extrema. Os dois têm dados intradiários e centenas de ativos, que o
nosso não tem, e são o padrão para ler uma evidência diária, de um único
ativo. Efeitos concentrados nas caudas convidam à regressão quantílica
[[koenker1978]]; [[&silva2018]] obteve seus ganhos em volatilidade combinando
regressões quantílicas com pesos variáveis, o desenho que adaptamos ao HAR."""),

("secao", "Data", "Dados"),

("p0",
f"""**Prices.** Daily prices of PETR4 cover {ANO_INI_IMPRENSA} to
{ANO_FIM_IMPRENSA}, {mil(N_PREGOES_IMPRENSA)} sessions, adjusted for dividends
and splits. The directional target is the sign of the session's log-return,
predicted from information available at the previous close. The volatility
proxy is the absolute daily log-return; the ceiling test likewise measures
magnitude on absolute returns, and the event study on absolute abnormal
returns. Every model uses a single chronological cut into training, validation
and test (60/15/25%), not walk-forward re-estimation, so each figure in the
results is computed once, on the final quarter of its own sample.""",

f"""**Preços.** Os preços diários da PETR4 cobrem de {ANO_INI_IMPRENSA} a
{ANO_FIM_IMPRENSA}, {mil(N_PREGOES_IMPRENSA)} pregões, ajustados por
proventos e desdobramentos. O alvo direcional é o sinal do log-retorno do
pregão, previsto com a informação disponível no fechamento anterior. A medida
de volatilidade é o valor absoluto do log-retorno diário; o teste de teto
também mede a magnitude sobre retornos absolutos, e o estudo de evento sobre
retornos anormais absolutos. Todo modelo usa um único corte cronológico em
treino, validação e teste (60/15/25%), e não reestimação deslizante
(//walk-forward//), de modo que cada número dos resultados é calculado uma só
vez, no último quarto da própria amostra."""),

("p",
f"""**Press corpus.** News items come from five Brazilian portals --
InfoMoney, Exame, MoneyTimes, Petronotícias and Poder360 --, collected through
their public interfaces together with the publication time of each item. The
corpus exists in two vintages, and the analyses below say which one they use.
The first collection covers {ANO_INI_2018} to {ANO_FIM_2025} and holds
{mil(NOT['n_noticias'])} items after a light quality filter (empty or very
short headlines), falling on {mil(NOT['n_pregoes'])} sessions; the gold set and
the item-level audit come from it. The collection was later extended to
{ANO_INI_IMPRENSA}–{ANO_FIM_IMPRENSA}: {mil(N_COLETA_2016_2026)} items, of which
{mil(N_CORPUS_2016_2026)} remain after the same filter and the removal of
duplicates across portals, and this is the corpus behind the direction model.
The timestamp drives the alignment: an item published after the 17:00 close
is moved to the following day, so that no text is matched with a price it
could not have influenced. Items that land on a weekend or holiday are not
carried forward to the next session -- a conservative choice that gives up
some overnight news.""",

f"""**Corpus de imprensa.** As notícias vêm de cinco portais brasileiros --
InfoMoney, Exame, MoneyTimes, Petronotícias e Poder360 --, coletadas por suas
interfaces públicas junto com o horário de publicação de cada uma. O corpus
existe em duas safras, e as análises adiante dizem qual usam. A primeira coleta
cobre de {ANO_INI_2018} a {ANO_FIM_2025} e reúne {mil(NOT['n_noticias'])}
notícias depois de uma limpeza leve (manchetes vazias ou muito curtas), que
caem em {mil(NOT['n_pregoes'])} pregões; dela vêm o conjunto-ouro e a
auditoria notícia a notícia. A coleta foi depois ampliada para
{ANO_INI_IMPRENSA}–{ANO_FIM_IMPRENSA}: {mil(N_COLETA_2016_2026)} notícias, das
quais restam {mil(N_CORPUS_2016_2026)} depois da mesma limpeza e da remoção de
duplicatas entre portais, e é esse o corpus por trás do modelo de direção. O
horário conduz o alinhamento: a notícia publicada depois do fechamento das 17h
passa para o dia seguinte, para que nenhum texto seja associado a um preço que
ele não poderia ter influenciado. A notícia que cai em fim de semana ou feriado
não é transportada para o pregão seguinte -- escolha conservadora, que abre mão
de parte do noticiário noturno."""),

("p",
f"""**Gold set.** {TET['n']} items were drawn from the
{ANO_INI_2018}–{ANO_FIM_2025} collection, stratified by the transformer's
predicted class and by year, with a floor for the rarest class. A single
annotator, one of the authors, labelled each as positive, negative or neutral
from its headline and summary, following a written guide that asks for the
tone of the item to the market. The sheet showed date, source, topic
category and link, but neither the model's label nor any price or return. With one annotator there is no inter-annotator agreement to report;
the annotator rated {CONF_ALTA} of the {TET['n']} labels as high-confidence,
and agreement with the transformer is {pc(CONC_OURO, 1)} (Cohen's
<<\\kappa>> = {nu(KAPPA_OURO, 2)}). The ceiling test bets on a session only when
its items yield a non-neutral label with a single majority, which leaves
{TD_MOD['n_pregoes']} sessions under the transformer's labels and
{TD_HUM['n_pregoes']} under the human ones.""",

f"""**Conjunto-ouro.** {TET['n']} notícias foram sorteadas da coleta de
{ANO_INI_2018}–{ANO_FIM_2025}, estratificadas pela classe prevista pelo
transformer e por ano, com um piso para a classe mais rara. Um único anotador,
um dos autores, rotulou cada uma como positiva, negativa ou neutra a partir da
manchete e do resumo, segundo um guia escrito que pede o tom da notícia para o
mercado. A planilha mostrava data, fonte, categoria temática e link, mas nem o
rótulo do modelo nem preço ou retorno algum. Com um anotador
não há concordância entre anotadores a relatar; o anotador marcou
{CONF_ALTA} dos {TET['n']} rótulos como de alta confiança, e a concordância
com o transformer é de {pc(CONC_OURO, 1)} (<<\\kappa>> de Cohen
= {nu(KAPPA_OURO, 2)}). O teste de teto aposta num pregão apenas quando
suas notícias produzem um rótulo não neutro com maioria única, o que deixa
{TD_MOD['n_pregoes']} pregões sob os rótulos do transformer e
{TD_HUM['n_pregoes']} sob os humanos."""),

("p",
f"""**Regulatory filings.** The CVM portal classifies every filing by a listed
company under one of two categories, //Fato Relevante// (material fact) and
//Comunicado ao Mercado// (market communication). We collected
{mil(FUNIL['etapas_da_coleta']['1_coletados']['total'])} documents; of these,
{mil(AMO['total'])} filings by {N_COMPANHIAS} companies, from
{PERIODO_CVM['en']}, have the prices and the estimation window that the event
study requires -- {mil(AMO['fato_relevante'])} material facts and
{mil(AMO['comunicado_ao_mercado'])} market communications, of which
{mil(FOCO_P4['n'])} material facts are PETR4's. The portal also holds earlier
years; starting in 2018 is a design decision, so that every event has a full
estimation window, from {-EST_INI} to {-EST_FIM} sessions before it, inside the
price base.""",

f"""**Divulgações regulatórias.** O portal da CVM classifica toda divulgação
de companhia aberta em uma de duas categorias, Fato Relevante e Comunicado ao
Mercado. Coletamos {mil(FUNIL['etapas_da_coleta']['1_coletados']['total'])}
documentos; deles, {mil(AMO['total'])} divulgações de {N_COMPANHIAS}
companhias, de {PERIODO_CVM['pt']}, têm os preços e a janela de estimação que o
estudo de evento exige -- {mil(AMO['fato_relevante'])} Fatos Relevantes e
{mil(AMO['comunicado_ao_mercado'])} Comunicados ao Mercado, dos quais
{mil(FOCO_P4['n'])} Fatos Relevantes são da PETR4. O portal também tem anos
anteriores; começar em 2018 é decisão de desenho, para que todo evento tenha a
janela de estimação completa, de {-EST_INI} a {-EST_FIM} pregões antes dele,
dentro da base de preços."""),

("p",
f"""**Why the samples differ.** The analyses share neither one sample nor one
period, and a reader comparing their figures should know why (Table 1).
Direction uses the whole {ANO_INI_IMPRENSA}–{ANO_FIM_IMPRENSA} price series.
The volatility ensemble needs three lagged averages of volatility and a
sentiment value for every session, which leaves {mil(VOL['n'])} sessions of
the {PERIODO_VOL['en']} window. The ceiling test is bounded by the gold set,
and the event study counts filings, not sessions.""",

f"""**Por que as amostras diferem.** As análises não compartilham nem uma
amostra nem um período, e quem compara seus números precisa saber por quê
(Tabela 1). A direção usa a série inteira de preços de
{ANO_INI_IMPRENSA}–{ANO_FIM_IMPRENSA}. O comitê de volatilidade exige três
médias defasadas da volatilidade e um valor de sentimento em cada pregão, o que
deixa {mil(VOL['n'])} pregões da janela de {PERIODO_VOL['pt']}. O teste de teto
é limitado pelo conjunto-ouro, e o estudo de evento conta divulgações, e não
pregões."""),

("tab",
 [("Analysis", "Análise"), ("Period", "Período"), "n"],
 # Celulas curtas de proposito: a tabela ocupa UMA coluna do FLAIRS
 # (3,3 in). Unidade de n e origem de cada amostra vao na legenda.
 # O "(?)" do comite sai quando PERIODO_VOL for confirmado.
 [[("Direction (fusion)", "Direção (fusão)"),
   f"{ANO_INI_IMPRENSA}–{str(ANO_FIM_IMPRENSA)[2:]}", f"{DIR['n_teste']}"],
  [("Ceiling, model label", "Teto, rótulo do modelo"),
   f"{OURO_INI}–{str(OURO_FIM)[2:]}", f"{TD_MOD['n_pregoes']}"],
  [("Ceiling, human label", "Teto, rótulo humano"),
   f"{OURO_INI}–{str(OURO_FIM)[2:]}", f"{TD_HUM['n_pregoes']}"],
  [("Volatility ensemble", "Comitê de volatilidade"),
   f"{ANO_INI_2018}–{str(ANO_FIM_2025)[2:]}", f"{VOL['n_teste']}"],
  [("Event study (FR)", "Estudo de evento (FR)"),
   f"{PERIODO_CVM['curto']}", f"{mil(AMO['fato_relevante'])}"],
  [("of which PETR4", "dos quais PETR4"),
   f"{PERIODO_CVM['curto']}", f"{FOCO_P4['n']}"]]),
("leg",
 f"""**Table 1:** Evaluation samples, by analysis. Scope: PETR4 only, except
the event study, which covers {N_COMPANHIAS} companies with PETR4 among them.
//n// counts PETR4 trading sessions in the first four rows and CVM material
facts (FR) in the last two. Rows one and four are the test quarter of a
60/15/25 chronological split of {mil(N_PREGOES_IMPRENSA)} and {mil(VOL['n'])}
sessions; the ceiling rows come from the {TET['n']}-headline gold set.""",
 f"""**Tabela 1:** Amostras de avaliação, por análise. Escopo: somente a
PETR4, exceto o estudo de evento, que cobre {N_COMPANHIAS} companhias, a PETR4
entre elas. //n// conta pregões da PETR4 nas quatro primeiras linhas e Fatos
Relevantes (FR) da CVM nas duas últimas. A primeira e a quarta linhas são o
último quarto de um corte cronológico 60/15/25 de {mil(N_PREGOES_IMPRENSA)} e
{mil(VOL['n'])} pregões; as linhas do teto vêm do conjunto-ouro de
{TET['n']} manchetes."""),

# ------------------------------------------------- pedaco 4: Method
# Escrito em 24/12/2026. Fonte de cada afirmacao, para conferencia:
#   - escore por manchete e indice diario: src/sentimento/03_analise_
#     sentimento_bertimbau_petr4.py (lucas-leme/FinBERT-PT-BR, sem ajuste;
#     polaridade x probabilidade da classe; media por dia; dia sem noticia = 0
#     em src/modelagem/06, fillna(0)).
#   - alvo, defasagens, GARCH(1,1)-t, SVM e XGBoost com selecao pela AUC de
#     validacao: src/modelagem/04_modelagem_garch_svm_xgboost_petr4.py.
#   - XGBoost fixo, classe majoritaria do treino, binomial e McNemar exatos:
#     src/modelagem/06_analises_complementares_petr4.py.
#     ATENCAO: o 04 e o 06 sao rodadas distintas (52,22% contra 51,45%); o
#     texto diz qual faz o que. Os numeros do SVM saem da
#     tab:resultados_direcao do Cap. 4 (o CSV do script 04 falta nesta
#     maquina), conferida contra o modelo_meta.json -- ver SVM_FUS.
#   - GARCH estimada na serie inteira (resultado_garch = modelo.fit sobre
#     todos os retornos, script 04): declarado como ressalva.
#   - teto: src/sentimento/testar_teto_do_classificador.py (merge_asof para
#     o primeiro pregao >= data; retorno do pregao seguinte; moda unica por
#     pregao; binomial; razao de medianas e Mann-Whitney unilateral).
#   - estudo de evento: CVM/03_estudo_de_evento.py (modelo de mercado no
#     Ibovespa; |AR| medio em [0,+1] sobre sigma*sqrt(2/pi), t contra 1;
#     Welch FR x CM). Limiar de Bonferroni: CVM/dados/petr4_em_foco.json.
#   - comite: src/modelagem/10_volatilidade_quantilica_petr4.py.
#   - Os contrastes de magnitude NAO sao iguais entre os degraus (negativa x
#     positiva no ouro; evento x dia comum na CVM): declarado no texto.
("secao", "Method", "Método"),

("p0",
f"""The method has two arms that share the price series and the
chronological split described above. The directional arm fuses transformer
sentiment with lagged market features and then submits the result to the
label-ceiling test; the magnitude arm forecasts volatility with a weighted
quantile ensemble.""",

f"""O método tem dois braços, que compartilham a série de preços e o corte
cronológico descritos acima. O braço direcional funde o sentimento do
transformer a atributos defasados de mercado e submete o resultado ao teste de
teto de rótulo; o braço da magnitude prevê a volatilidade com um comitê
quantílico ponderado."""),

("sub", "Transformer-Based Sentiment Features",
        "Atributos de sentimento com transformer"),

("p0",
f"""Each headline is scored by FinBERT-PT-BR [[santos2023]], used as released,
with no further fine-tuning on our data, so that the test probes the encoder
as a practitioner would use it. The score of an item is the polarity of the
predicted class (+1, -1 or 0) times the score the released pipeline assigns
to that class, a value between -1 and +1. Because the released configuration
declares a multi-label problem, that score is a sigmoid output, not a softmax
probability: the predicted class is the same, only the scale is compressed.
The daily index of a session is the mean score of its items, and a session
without news receives zero, the neutral value. The model scores the headline
only; the gold-set annotator also read the summary, so the human rung never
has less text than the model.""",

f"""Cada manchete recebe o escore do FinBERT-PT-BR [[santos2023]], usado como
foi publicado, sem ajuste adicional sobre os nossos dados, para que o teste
examine o codificador como um usuário o empregaria. O escore de uma notícia é
a polaridade da classe prevista (+1, -1 ou 0) vezes o escore que a pipeline
publicada atribui a essa classe, um valor entre -1 e +1. Como a configuração
publicada declara um problema multirrótulo, esse escore é uma saída sigmoide,
e não uma probabilidade softmax: a classe prevista é a mesma, só a escala fica
comprimida. O índice diário de um pregão é a média dos escores de suas
notícias, e o pregão sem notícia recebe zero, o valor neutro. O modelo avalia
só a manchete; o anotador do conjunto-ouro leu também o resumo, de modo que o
degrau humano nunca tem menos texto que o modelo."""),

("sub", "Feature Fusion and Classifiers",
        "Fusão de atributos e classificadores"),

("p0",
f"""The directional target is 1 when the session's log-return is positive and
0 otherwise. Every predictor is lagged by one session: the previous
log-return, the previous conditional volatility of a GARCH(1,1) with
Student-//t// innovations [[bollerslev1986]] and, in the fusion model only,
the previous session's sentiment index. The price-only and the fusion models
thus differ in a single input, which is what allows any difference between
them to be read as the contribution of text. Two classifiers are trained: an
SVM with RBF kernel on standardized inputs (<<C>> in {_lista(GRADE_C, 'en')})
and XGBoost (depth in {_lista(GRADE_PROF, 'en')}, learning rate in
{_lista(GRADE_TAXA, 'en')}); for each, the configuration with the best
validation AUC is read once on the test quarter. The significance tests rest
on a single fixed XGBoost configuration ({XGB_FIXO['arvores']} trees, depth
{XGB_FIXO['prof']}, learning rate {XGB_FIXO['taxa']}, row subsampling
{XGB_FIXO['sub']}), so that they do not depend on a selection step: an exact
binomial test of the fusion model's accuracy against 50%, an exact McNemar
test between the price-only and the fusion predictions on the same sessions
and, as the reference that matters, the accuracy of always predicting the
majority class of the training split. {_garch_metodo('en')}""",

f"""O alvo direcional vale 1 quando o log-retorno do pregão é positivo e 0 caso
contrário. Todo preditor é defasado em um pregão: o log-retorno anterior, a
volatilidade condicional anterior de uma GARCH(1,1) com inovações //t// de
Student [[bollerslev1986]] e, apenas no modelo de fusão, o índice de
sentimento do pregão anterior. Os modelos só de preço e de fusão diferem,
portanto, em um único insumo, e é isso que permite ler qualquer diferença
entre eles como a contribuição do texto. Dois classificadores são treinados:
uma SVM com kernel RBF sobre insumos padronizados (<<C>> em
{_lista(GRADE_C, 'pt')}) e o XGBoost (profundidade em
{_lista(GRADE_PROF, 'pt')}, taxa de aprendizado em
{_lista(GRADE_TAXA, 'pt')}); para cada um, a configuração com a melhor AUC de
validação é lida uma única vez no quarto de teste. Os testes de significância
se apoiam numa única configuração fixa do XGBoost ({XGB_FIXO['arvores']}
árvores, profundidade {XGB_FIXO['prof']}, taxa de aprendizado
{_dec(XGB_FIXO['taxa'], 'pt')}, subamostragem de linhas de
{_dec(XGB_FIXO['sub'], 'pt')}), para que não dependam de uma etapa de seleção:
um teste binomial exato da acurácia do modelo de fusão contra 50%, um teste
exato de McNemar entre as previsões só de preço e de fusão nos mesmos pregões
e, como a referência que importa, a acurácia de prever sempre a classe
majoritária do treino. {_garch_metodo('pt')}"""),

("sub", "The Label-Ceiling Test: Three Label Sources",
        "O teste de teto de rótulo: três fontes de rótulo"),

("p0",
f"""The test keeps the question and the decision rule and changes only who
supplies the label. On the gold set, each item is matched to the first
session on or after its publication date and bets on the return from that
session's close to the next one. This is the classifiers' alignment: news of
session //t// feeds the prediction of session //t+1//. The session in which
the item appears is skipped on purpose, because its return holds the
reaction: in the item-level audit of the {ANO_INI_2018}–{ANO_FIM_2025}
corpus, {fr(P0_POS, 1)} of positive items and {fr(P0_NEG, 1)} of negative ones
see a rise on that session, against {fr(P1_POS, 1)} and {fr(P1_NEG, 1)} one
session later -- the press narrating the move, not anticipating it. Because the gold set has dates without
times, an item published after the close also bets on a return that contains
its own overnight reaction, a bias in favour of the label. The directional rule bets on a rise after a positive
label and on a fall after a negative one, and abstains on a neutral one;
labels are collapsed per session by their mode, and sessions without a single
mode are dropped, so that every bet is a distinct session. The hit rate is
tested against 50% by an exact binomial test, once with the transformer's
labels and once with the human ones. For magnitude, the absolute
next-session return after negative headlines is compared with that after
positive ones, through the ratio of the two medians and a one-sided
Mann-Whitney test.""",

f"""O teste mantém a pergunta e a regra de decisão e muda apenas quem fornece o
rótulo. No conjunto-ouro, cada notícia é associada ao primeiro pregão na data
de publicação ou depois dela e aposta no retorno do fechamento desse pregão ao
do seguinte. É o alinhamento dos classificadores: a notícia do pregão //t//
alimenta a previsão do pregão //t+1//. O pregão em que a notícia sai é pulado
de propósito, porque seu retorno contém a reação: na auditoria notícia a
notícia do corpus de {ANO_INI_2018}–{ANO_FIM_2025}, {fr(P0_POS, 1)} das
positivas e {fr(P0_NEG, 1)} das negativas veem alta nesse pregão, contra
{fr(P1_POS, 1)} e {fr(P1_NEG, 1)} um pregão depois -- a imprensa narrando o
movimento, e não o antecipando. Como o conjunto-ouro tem datas sem hora, a
notícia publicada depois do fechamento aposta num retorno que contém a sua
própria reação noturna, viés a favor do rótulo. A regra direcional aposta em alta depois de um rótulo positivo e em
queda depois de um negativo, e se abstém diante do neutro; os rótulos são
colapsados por pregão pela moda, e os pregões sem moda única são descartados,
de modo que cada aposta é um pregão distinto. A taxa de acerto é testada contra
50% por um teste binomial exato, uma vez com os rótulos do transformer e outra
com os humanos. Na magnitude, o retorno absoluto do pregão seguinte a
manchetes negativas é comparado ao que se segue às positivas, pela razão entre
as duas medianas e por um teste de Mann-Whitney unilateral."""),

("p",
f"""The third rung cannot be run on headlines, because the regulatory category
belongs to filings. It is evaluated by an event study: a market model is
estimated by least squares against the Ibovespa over sessions {-EST_INI} to
{-EST_FIM} before each filing, with at least {MIN_EST} valid sessions, and the
event day is the first session on or after delivery. Direction is the mean
abnormal return on the event day, tested against zero; unlike the gold-set
rule, it includes the day of the reaction. Magnitude is the mean
absolute abnormal return over days 0 and +1 divided by
<<\\sigma\\sqrt{{2/\\pi}}>>, the absolute residual expected on an ordinary day
for a residual standard deviation <<\\sigma>> in the estimation window, and is
tested against 1; material facts and market communications are compared by
Welch's test, and PETR4's material facts are tested on their own against the
Bonferroni threshold of that analysis, {_dec(LIMIAR_BONF, 'en')}. The
magnitude contrast is therefore not the same across rungs: on the gold set it
opposes negative to positive headlines, in the event study the event to the
stock's ordinary day. Both ask whether the label separates larger moves, which
is what the results compare, but the ratios do not share a scale.""",

f"""O terceiro degrau não pode ser aplicado a manchetes, porque a categoria
regulatória pertence às divulgações. Ele é avaliado por um estudo de evento:
um modelo de mercado é estimado por mínimos quadrados contra o Ibovespa entre
{-EST_INI} e {-EST_FIM} pregões antes de cada divulgação, com ao menos
{MIN_EST} pregões válidos, e o dia do evento é o primeiro pregão na data de
entrega ou depois dela. A direção é o retorno anormal médio no dia do evento,
testado contra zero; ao contrário da regra do conjunto-ouro, ela inclui o dia
da reação. A magnitude é o retorno anormal absoluto médio nos dias 0
e +1 dividido por <<\\sigma\\sqrt{{2/\\pi}}>>, o resíduo absoluto esperado num
dia comum para um desvio-padrão residual <<\\sigma>> na janela de estimação, e
é testada contra 1; Fatos Relevantes e Comunicados ao Mercado são comparados
pelo teste de Welch, e os Fatos Relevantes da PETR4 são testados à parte,
contra o limiar de Bonferroni dessa análise, {_dec(LIMIAR_BONF, 'pt')}. O
contraste de magnitude, portanto, não é o mesmo entre os degraus: no
conjunto-ouro ele opõe manchetes negativas a positivas; no estudo de evento,
o evento ao dia comum do papel. Os dois perguntam se o rótulo separa os
movimentos maiores, e é isso que os resultados comparam, mas as razões não
estão na mesma escala."""),

("sub", "Weighted Quantile Regression Ensemble",
        "Comitê de regressão quantílica ponderado"),

("p0",
f"""Volatility is proxied by the absolute daily log-return. The HAR benchmark
[[corsi2009]] regresses it, by ordinary least squares, on its value in the
previous session and on its means over the previous {HAR_JAN[0]} and
{HAR_JAN[1]} sessions. The ensemble keeps those regressors but fits them by
quantile regression [[koenker1978]] at <<\\tau>> in {_lista(QUANTIS, 'en')},
and averages the five forecasts with weights proportional to the inverse of
each quantile's mean absolute error on the validation quarter, after the
variable-weight design of [[&silva2018]]. Sentiment enters as the absolute
value of the previous session's index -- its intensity, not its sign -- and
every model is run with and without it, so that the contribution of text and
that of the weighting can be told apart. The comparator for the weighting is
the same ensemble with equal weights. Forecasts are scored on the test quarter
by mean absolute error and by out-of-sample <<R^2>> relative to the HAR, one
minus the ratio of the two sums of squared errors. {_teste_metodo('en')}""",

f"""A volatilidade é medida pelo log-retorno diário absoluto. A referência HAR
[[corsi2009]] a regride, por mínimos quadrados ordinários, sobre seu valor no
pregão anterior e sobre suas médias nos {HAR_JAN[0]} e {HAR_JAN[1]} pregões
anteriores. O comitê mantém esses regressores, mas os ajusta por regressão
quantílica [[koenker1978]] nos quantis <<\\tau>> em {_lista(QUANTIS, 'pt')}, e combina as
cinco previsões com pesos proporcionais ao inverso do erro absoluto médio de
cada quantil no quarto de validação, segundo o desenho de pesos variáveis de
[[&silva2018]]. O sentimento entra como o valor absoluto do índice do pregão
anterior -- sua intensidade, e não seu sinal --, e todo modelo é rodado com e
sem ele, para que a contribuição do texto e a da ponderação possam ser
separadas. O comparador da ponderação é o mesmo comitê com pesos iguais. As
previsões são avaliadas no quarto de teste pelo erro absoluto médio e pelo
<<R^2>> fora da amostra relativo ao HAR, um menos a razão entre as duas somas
de erros quadráticos. {_teste_metodo('pt')}"""),

# ------------------------------------------------- pedaco 5: Results
# Escrito em 24/12/2026. Fontes:
#   - direcao: resultados_significancia_petr4.json (script 06) e
#     modelo_meta.json (script 04, selecao pela AUC de validacao);
#   - teto: teto_do_classificador.json; estudo de evento:
#     CVM/dados/estudo_evento_resultado.json e petr4_em_foco.json;
#   - comite: resultados_vol_quantilica_petr4.json (script 10).
# Os tres JSONs de Mestrado_PETR4 faltam nesta maquina: a geracao local usa
# um substituto com os mesmos nomes de chave (PEDACO_5_resultados.md, sec. 4).
("secao", "Results", "Resultados"),

("sub", "Direction", "Direção"),

("p0",
f"""Fused with price features, the transformer's sentiment reaches
{pc(DIR['acc_data_fusion'])} on the {DIR['n_teste']} test sessions
({DIR['acertos_fusion']} correct calls), below the
{pc(DIR['acc_classe_majoritaria'])} of always naming the majority class and
indistinguishable from chance (one-sided binomial
<<{pp(DIR['p_binomial_vs_50'])}>>). The price-only model reaches
{pc(DIR['acc_apenas_precos'])}, and the exact McNemar test finds no
difference between the two ({DIR['mcnemar_precos_acerta_fusion_erra']} against
{DIR['mcnemar_fusion_acerta_precos_erra']} discordant sessions,
<<{pp(DIR['p_mcnemar_fusion_vs_precos'])}>>). Selecting each classifier by
validation AUC does no better on {_T('en', 'the same quarter' if SEL else 'its own test quarter', '')}, from
{_mes(PER_SEL[0], 'en')} to {_mes(PER_SEL[1], 'en')}: the fusion XGBoost reaches
{pc(XGB_SEL[0])} (AUC {nu(XGB_SEL[1], 3)}), and the SVM {pc(SVM_FUS[0])}
with sentiment and {pc(SVM_PRE[0])} without it (AUC {nu(SVM_FUS[1], 3)} and
{nu(SVM_PRE[1], 3)}), all below the majority class. Nor does a wider search:
a sweep of {N_SUITE} classifier and feature configurations on this test
quarter peaked at {pc(SUITE_MAX)}, a maximum picked on the test itself, not
distinguishable from the majority class (binomial against its rate,
<<{pp(P_SUITE_MAJ)}>>), and whose <<{pp(P_SUITE_50, 3)}>> against 50% does
not survive a correction for {N_SUITE} comparisons.{_garch_res('en')}""",

f"""Em fusão com os atributos de preço, o sentimento do transformer atinge
{pc(DIR['acc_data_fusion'])} nos {DIR['n_teste']} pregões de teste
({DIR['acertos_fusion']} acertos), abaixo dos
{pc(DIR['acc_classe_majoritaria'])} de apontar sempre a classe majoritária e
indistinguível do acaso (binomial unilateral,
<<{pp(DIR['p_binomial_vs_50'])}>>). O modelo só de preço atinge
{pc(DIR['acc_apenas_precos'])}, e o teste exato de McNemar não encontra
diferença entre os dois ({DIR['mcnemar_precos_acerta_fusion_erra']} contra
{DIR['mcnemar_fusion_acerta_precos_erra']} pregões discordantes,
<<{pp(DIR['p_mcnemar_fusion_vs_precos'])}>>). Escolher cada classificador pela
AUC de validação não se sai melhor {_T('pt', '', 'no mesmo quarto' if SEL else 'no seu quarto de teste')}, de
{_mes(PER_SEL[0], 'pt')} a {_mes(PER_SEL[1], 'pt')}: o XGBoost de fusão atinge
{pc(XGB_SEL[0])} (AUC {nu(XGB_SEL[1], 3)}), e a SVM {pc(SVM_FUS[0])} com
sentimento e {pc(SVM_PRE[0])} sem ele (AUC {nu(SVM_FUS[1], 3)} e
{nu(SVM_PRE[1], 3)}), todos abaixo da classe majoritária. Uma busca mais ampla
também não: uma varredura de {N_SUITE} configurações de classificador e
atributos neste quarto de teste chegou no máximo a {pc(SUITE_MAX)}, máximo
escolhido no próprio teste, que não se distingue da classe majoritária
(binomial contra a sua taxa, <<{pp(P_SUITE_MAJ)}>>) e cujo
<<{pp(P_SUITE_50, 3)}>> contra 50% não resiste à correção para {N_SUITE}
comparações.{_garch_res('pt')}"""),

("p",
f"""Table 2 holds the label-ceiling test. On the gold set, replacing the
transformer's labels with the human ones lifts the hit rate from
{fr(TD_MOD['taxa'])} to {fr(TD_HUM['taxa'])}, a gain of
{nu(TET['ganho_direcao_pp'], 1)} points that leaves both below the
{fr(TET['baseline_alta'], 1)} of always betting on a rise in the same period.
The issuer's declaration tells the same story: the mean abnormal return on the
day a material fact is filed is {pc(FR_DIR['car_medio_pct'], 4)}
(<<{pp(FR_DIR['p'])}>>), and the {FOCO_P4['n']} material facts of PETR4 show
no direction either (<<{pp(FOCO_P4['p_direcao'])}>>). A better label does not
rescue direction: within this design, the bottleneck is not the encoder.""",

f"""A Tabela 2 traz o teste de teto de rótulo. No conjunto-ouro, trocar os
rótulos do transformer pelos humanos eleva a taxa de acerto de
{fr(TD_MOD['taxa'])} para {fr(TD_HUM['taxa'])}, ganho de
{nu(TET['ganho_direcao_pp'], 1)} ponto percentual que deixa os dois abaixo dos
{fr(TET['baseline_alta'], 1)} de apostar sempre em alta no mesmo período. A
declaração do emissor conta a mesma história: o retorno anormal médio no dia
em que um fato relevante é divulgado é de {pc(FR_DIR['car_medio_pct'], 4)}
(<<{pp(FR_DIR['p'])}>>), e os {FOCO_P4['n']} fatos relevantes da PETR4
também não mostram direção (<<{pp(FOCO_P4['p_direcao'])}>>). Um rótulo melhor
não resgata a direção: neste desenho, o gargalo não é o codificador."""),

("tab",
 [("Label", "Rótulo"), "n", ("Dir. p", "p dir."), ("Ratio", "Razão"),
  ("Mag. p", "p mag.")],
 [[("Transformer", "Transformer"), f"{TD_MOD['n_pregoes']}",
   pcel(TD_MOD['p_valor']), nu(TV_MOD['razao'], 3), pcel(TV_MOD['p_valor'])],
  [("Human", "Humano"), f"{TD_HUM['n_pregoes']}",
   pcel(TD_HUM['p_valor']), nu(TV_HUM['razao'], 3), pcel(TV_HUM['p_valor'])],
  [("CVM, all FR", "CVM, todos os FR"), mil(FR_DIR['n']),
   pcel(FR_DIR['p']), nu(FR_MAG['razao'], 3), pcel(FR_MAG['p'])],
  [("CVM, PETR4 FR", "CVM, FR da PETR4"), f"{FOCO_P4['n']}",
   pcel(FOCO_P4['p_direcao']), nu(FOCO_P4['razao'], 3),
   pcel(FOCO_P4['p_magnitude'])]]),
("leg",
 f"""**Table 2:** The label-ceiling test, three label sources. Scope: PETR4,
except the third row, which covers {N_COMPANHIAS} companies with PETR4 among
them. //n// counts sessions with a bet on the gold set (rows 1–2) and
material facts (FR) in the event study (rows 3–4). Direction: two-sided
binomial test of the hit rate against 50% (rows 1–2); //t// test of the
event-day abnormal return against zero (rows 3–4). Magnitude: median absolute
next-session return after negative over positive headlines, one-sided
Mann-Whitney (rows 1–2); mean absolute abnormal return over days 0 and +1
relative to an ordinary day, //t// test against 1 (rows 3–4). The two
magnitude ratios measure different contrasts.""",
 f"""**Tabela 2:** O teste de teto de rótulo, três fontes de rótulo. Escopo:
PETR4, exceto a terceira linha, que cobre {N_COMPANHIAS} companhias, a PETR4
entre elas. //n// conta pregões com aposta no conjunto-ouro (linhas 1–2) e
Fatos Relevantes (FR) no estudo de evento (linhas 3–4). Direção: teste
binomial bilateral da taxa de acerto contra 50% (linhas 1–2); teste //t// do
retorno anormal do dia do evento contra zero (linhas 3–4). Magnitude:
mediana do retorno absoluto do pregão seguinte após manchetes negativas
sobre a após positivas, Mann-Whitney unilateral (linhas 1–2); retorno
anormal absoluto médio nos dias 0 e +1 relativo a um dia comum, teste //t//
contra 1 (linhas 3–4). As duas razões de magnitude medem contrastes
diferentes."""),

("sub", "Magnitude", "Magnitude"),

("p0",
f"""Magnitude behaves differently. Under the transformer's labels, negative
headlines are followed by moves no larger than positive ones (median ratio
{nu(TV_MOD['razao'], 3)}, <<{pp(TV_MOD['p_valor'], 3)}>>); under the human
labels the ratio rises to {nu(TV_HUM['razao'], 2)}, a tendency that falls
short of the 5% level (<<{pp(TV_HUM['p_valor'], 3)}>>). Under the issuer's
declaration the effect is unmistakable: over days 0 and +1, the absolute
abnormal return of a material fact is {nu(FR_MAG['razao'], 2)} times that of
an ordinary day (<<{pp(FR_MAG['p'])}>>), above the {nu(FRCM['cm'], 2)} of market
communications (Welch, <<{pp(FRCM['p'])}>>), and PETR4's own material facts
reach {nu(FOCO_P4['razao'], 3)} (<<{pp(FOCO_P4['p_magnitude'])}>>), below the
Bonferroni threshold. The more independent the label, the clearer the
separation of large moves.""",

f"""A magnitude se comporta de outro modo. Sob os rótulos do transformer, as
manchetes negativas não são seguidas de movimentos maiores que as positivas
(razão de medianas de {nu(TV_MOD['razao'], 3)},
<<{pp(TV_MOD['p_valor'], 3)}>>); sob os rótulos humanos, a razão sobe para
{nu(TV_HUM['razao'], 2)}, uma tendência que não alcança o nível de 5%
(<<{pp(TV_HUM['p_valor'], 3)}>>). Sob a declaração do emissor, o efeito é
inequívoco: nos dias 0 e +1, o retorno anormal absoluto de um fato relevante
é {nu(FR_MAG['razao'], 2)} vezes o de um dia comum (<<{pp(FR_MAG['p'])}>>),
acima dos {nu(FRCM['cm'], 2)} dos comunicados ao mercado (Welch,
<<{pp(FRCM['p'])}>>), e os fatos relevantes da própria PETR4 chegam a
{nu(FOCO_P4['razao'], 3)} (<<{pp(FOCO_P4['p_magnitude'])}>>), abaixo do limiar
de Bonferroni. Quanto mais independente o rótulo, mais nítida a separação dos
movimentos grandes."""),

("p",
f"""Table 3 turns to forecasting. Over {VOL['n_teste']} test sessions, the HAR
already beats the historical mean by
{pc(VOL['R2_OS_vs_media_hist_pct']['B0_HAR'], 1)} of out-of-sample <<R^2>>,
a demanding benchmark, and adding sentiment to it linearly makes it worse
({sg(R2['B1_HAR_sent'])}). The weighted quantile ensemble cuts the mean
absolute error from {nu(MAE['B0_HAR'], 3)} to
{nu(MAE['Q1_quantil_pesos_sent'], 3)} and raises out-of-sample <<R^2>> by
{pc(R2['Q1_quantil_pesos_sent'], 1)}; with equal weights, the same five
quantiles gain only {pc(R2['Q1_pesos_iguais_sent'], 1)}.{_vol_testes('en')}
The text adds nothing: inside the ensemble, sentiment changes the
out-of-sample squared error by {pc(VOL['ganho_sentimento_no_quantil_pct'], 2)},
and the version without it has the lower MAE
({nu(MAE['Q0_quantil_pesos'], 3)}). The positive result of this paper is thus
a machine-learning result about how to combine quantile forecasts; on this
daily, single-asset sample, what news says about magnitude shows up under
independent labels, not as a forecasting feature.{_vol_fecho('en')}""",

f"""A Tabela 3 passa à previsão. Nos {VOL['n_teste']} pregões de teste, o HAR
já supera a média histórica em
{pc(VOL['R2_OS_vs_media_hist_pct']['B0_HAR'], 1)} de <<R^2>> fora da
amostra, uma referência exigente, e somar-lhe o sentimento de forma linear o
piora ({sg(R2['B1_HAR_sent'])}). O comitê quantílico ponderado reduz o erro
absoluto médio de {nu(MAE['B0_HAR'], 3)} para
{nu(MAE['Q1_quantil_pesos_sent'], 3)} e eleva o <<R^2>> fora da amostra em
{pc(R2['Q1_quantil_pesos_sent'], 1)}; com pesos iguais, os mesmos cinco
quantis ganham só {pc(R2['Q1_pesos_iguais_sent'], 1)}.{_vol_testes('pt')}
O texto nada acrescenta: dentro do comitê, o sentimento altera o erro
quadrático fora da amostra em {pc(VOL['ganho_sentimento_no_quantil_pct'], 2)},
e a versão sem ele tem o menor MAE ({nu(MAE['Q0_quantil_pesos'], 3)}). O
resultado positivo deste artigo é, portanto, um resultado de aprendizado de
máquina sobre como combinar previsões quantílicas; nesta amostra diária, de um
único ativo, o que a notícia diz sobre a magnitude aparece sob rótulos
independentes, e não como atributo de previsão.{_vol_fecho('pt')}"""),

("tab", _tab3_cabeca(), _tab3_linhas()),
("leg",
 f"""**Table 3:** Volatility forecasts on the test quarter ({VOL['n_teste']}
of {mil(VOL['n'])} sessions). Scope: PETR4 only. Target: absolute daily
log-return (%). <<R^2>>-OS is relative to the HAR.{_tab3_leg('en')}""",
 f"""**Tabela 3:** Previsões de volatilidade no quarto de teste
({VOL['n_teste']} de {mil(VOL['n'])} pregões). Escopo: somente a PETR4. Alvo:
log-retorno diário absoluto (%). O <<R^2>>-OS é relativo ao HAR.{_tab3_leg('pt')}"""),

# ------------------------------------------------- pedaco 6: Discussao e Conclusao
# Escrito em 28/12/2026. Nenhum numero novo: todos ja aparecem nos
# Resultados e saem dos mesmos JSONs. As limitacoes sao as que o Metodo e os
# Dados ja declaram (GARCH na serie inteira, corte unico, comite sem teste,
# contrastes de magnitude em escalas diferentes, fim de semana, duas safras)
# mais duas que so a Discussao pode dizer: o ativo unico e a
# discricionariedade do DRI no terceiro degrau. Detalhe em
# PEDACO_6_discussao_e_conclusao.md.
("secao", "Discussion and Limitations",
 "Discussão e limitações"),

("p0",
f"""**Why direction has a ceiling.** The three label sources fail on direction
for a reason that does not depend on who reads the text. Each prediction uses
news already public at the previous close, and under market efficiency
[[fama1970]] its sign should already be in that close; the audit shows the
press moving with the price on the day it reports, not on the next. The event
study, which does include the reaction day, points the same way: the issuer's
declaration flags that something material happened, and prices then move more
than on an ordinary day without moving, on average, in either direction. The
test does not prove that daily direction cannot be learned; it shows that, for
this stock, this horizon and these three label sources, replacing the reader
of the text does not move the hit rate, so a better encoder would not pay for
direction.""",

f"""**Por que a direção tem um teto.** As três fontes de rótulo falham na
direção por uma razão que não depende de quem lê o texto. Cada previsão usa um
noticiário já público no fechamento anterior, e, sob a eficiência de mercado
[[fama1970]], seu sinal já deveria estar nesse fechamento; a auditoria mostra
a imprensa andando com o preço no dia em que noticia, e não no seguinte. O
estudo de evento, que inclui o dia da reação, aponta no mesmo sentido: a
declaração do emissor avisa que algo material aconteceu, e o preço então se
move mais do que num dia comum sem se mover, em média, para lado nenhum. O
teste não prova que a direção diária não possa ser aprendida; mostra que, para
esta ação, este horizonte e estas três fontes de rótulo, trocar o leitor do
texto não move a taxa de acerto, e um codificador melhor não compensaria na
direção."""),

("p",
f"""**What the volatility gain is.** The positive result belongs to the way
the quantile forecasts are combined, not to the news. Sentiment worsens the
linear HAR and leaves the ensemble unchanged, although the independent labels
show that news does carry information about magnitude. Two readings fit, and
our design cannot separate them: averaging all headlines of a session into one
score may dilute the few items that matter, and the gains reported for
news-augmented HAR models [[bodilsen2025,halouskova2025]] rest on intraday data
and hundreds of stocks, which a daily, single-asset sample does not have.""",

f"""**O que é o ganho na volatilidade.** O resultado positivo pertence ao modo
de combinar as previsões quantílicas, e não à notícia. O sentimento piora o HAR
linear e deixa o comitê inalterado, embora os rótulos independentes mostrem que
a notícia carrega, sim, informação sobre a magnitude. Duas leituras cabem, e o
nosso desenho não as separa: reduzir todas as manchetes de um pregão a um
único escore pode diluir as poucas notícias que importam, e os ganhos
relatados para modelos HAR aumentados com notícias
[[bodilsen2025,halouskova2025]] apoiam-se em dados intradiários e em centenas
de ações, que uma amostra diária de um único ativo não tem."""),

("p",
f"""**Limitations.** The classifiers and the ensemble are fitted on one stock,
chosen in advance as a demanding case; the event study over {N_COMPANHIAS}
companies shows that the dissociation between direction and magnitude is not
peculiar to PETR4. Every figure comes from a single chronological split and
one test window{_lim_comite('en')}.{_lim_garch('en')} The human rung rests on
one annotator over {TET['n']} items, without a second reading or an agreement
measure, and its magnitude effect falls short of significance; the gradation
across rungs is ordinal, since their magnitude contrasts do not share a scale.
The regulatory rung is independent of us but not neutral: choosing between a
material fact and a market communication is a disclosure decision of the
Investor Relations Director, and that discretion is part of what the label
measures. Finally, only headlines are scored, and weekend and holiday items
are dropped from the classifiers.""",

f"""**Limitações.** Os classificadores e o comitê são ajustados a uma única
ação, escolhida de antemão como caso exigente; o estudo de evento, sobre
{N_COMPANHIAS} companhias, mostra que a dissociação entre direção e magnitude
não é peculiaridade da PETR4. Cada número vem de um único corte cronológico e
de uma única janela de teste{_lim_comite('pt')}.{_lim_garch('pt')} O degrau
humano apoia-se em um anotador sobre {TET['n']} notícias, sem segunda leitura
nem medida de concordância, e seu efeito na magnitude não alcança
significância; a gradação entre os degraus é ordinal, porque os contrastes de
magnitude não estão na mesma escala. O degrau regulatório é independente de
nós, mas não é neutro: escolher entre fato relevante e comunicado ao mercado é
uma decisão de divulgação do Diretor de Relações com Investidores, e essa
discricionariedade faz parte do que o rótulo mede. Por fim, só as manchetes
são avaliadas, e as notícias de fins de semana e feriados ficam fora dos
classificadores."""),

("secao", "Conclusion", "Conclusão"),

("p0",
f"""We asked whether the failure of news sentiment to predict the daily
direction of PETR4 belongs to the model or to the target. The label-ceiling
test, which replaces the source of the label while the question stays fixed,
points to the target: direction stays at chance under the transformer, under
human annotation and under the issuer's own declaration of materiality, while
magnitude separates more clearly as the label grows more independent, up to a
ratio of {nu(FR_MAG['razao'], 2)} under that declaration. Where machine
learning does pay is in how forecasts are combined: weighting quantile
regressions by their validation error lifts out-of-sample <<R^2>> over the HAR
by {pc(R2['Q1_quantil_pesos_sent'], 1)}{_dm_conc('en')}, a gain that equal
weights do not reproduce and that the text does not add to. For daily data on
a single stock, the practical lesson is to aim news at risk rather than at
direction, and to run the ceiling test before replacing the encoder; the test
itself applies to any task in which an inexpensive label can be swapped for a
more independent one. {_proximos('en')}""",

f"""Perguntamos se a falha do sentimento das notícias em prever a direção
diária da PETR4 pertence ao modelo ou ao alvo. O teste de teto de rótulo, que
troca a fonte do rótulo mantendo fixa a pergunta, aponta para o alvo: a
direção fica no acaso sob o transformer, sob a anotação humana e sob a própria
declaração de materialidade do emissor, enquanto a magnitude se separa com
nitidez crescente à medida que o rótulo fica mais independente, até uma razão
de {nu(FR_MAG['razao'], 2)} sob essa declaração. Onde o aprendizado de máquina
de fato compensa é no modo de combinar previsões: ponderar regressões
quantílicas pelo erro de validação eleva o <<R^2>> fora da amostra sobre o HAR
em {pc(R2['Q1_quantil_pesos_sent'], 1)}{_dm_conc('pt')}, ganho que os pesos
iguais não reproduzem e ao qual o texto nada acrescenta. Para dados diários de
uma única ação, a lição prática é apontar a notícia para o risco, e não para a
direção, e rodar o teste de teto antes de trocar o codificador; o próprio
teste se aplica a qualquer tarefa em que um rótulo barato possa ser trocado
por outro mais independente. {_proximos('pt')}"""),
    ]


# ------------------------------------------------------- versao para o Word
# O Word nao tem BibTeX: [[chave]] vira "(Autor Ano)" e <<R^2>> vira R².
_TEXTUAL = ("secao", "sub", "p", "p0", "marc", "leg")


def para_word_itens(itens):
    """Converte a marcacao de uma lista de itens para o Word.

    Separado de corpo_word() porque as partes avulsas (uma secao so) passam
    pela mesma conversao -- e o Word nao tem BibTeX, de modo que [[chave]]
    tem de virar "(Autor Ano)" aqui.
    """
    def cel(c):
        # celula de tabela: texto unico ou par (en, pt); a marcacao
        # (<<R^2>>, p-valores) tambem precisa virar texto no Word
        if isinstance(c, tuple):
            return tuple(B.para_word(x, BIB) for x in c)
        return B.para_word(c, BIB) if isinstance(c, str) else c

    saida = []
    for it in itens:
        if it[0] in _TEXTUAL:
            saida.append((it[0], B.para_word(it[1], BIB),
                          B.para_word(it[2], BIB)))
        elif it[0] == "tab":
            saida.append(("tab", [cel(c) for c in it[1]],
                          [[cel(c) for c in lin] for lin in it[2]]))
        else:
            saida.append(it)
    return saida


def corpo_word():
    return para_word_itens(corpo())


def abstract_word():
    return tuple(B.para_word(s, BIB) for s in abstract())


# ----------------------------------------------------------------- as pastas
CHAVES_CITADAS = ["bollen2011", "lachanski2017", "schumaker2009",
                  "masterson2025", "tetlock2007", "loughran2011",
                  "araci2019", "hansen2005", "bodilsen2025",
                  "halouskova2025", "fama1970", "malkiel2003", "souza2020",
                  "santos2023", "koenker1978", "corsi2009", "cvm2021",
                  "antweiler2004", "calomiris2019", "farimani2022",
                  "hagenau2013", "henrique2019", "li2020", "vaswani2017",
                  "silva2018", "bollerslev1986"]
# as tres referencias do teste formal do comite so entram quando ele existe
if TST:
    CHAVES_CITADAS += ["diebold1995", "patton2011", "politis1994"]

CABECA = ("FLAIRS-40 (24-27 May 2027, St. Pete Beach, Florida). Full paper, "
          "6 pages excluding references. DOUBLE-BLIND: no names, no "
          "affiliation, no repository URL until camera-ready. Status: "
          "complete draft revised after the author's review (30/12/2026); pending: home run of src/modelagem/14_revisao_flairs.py and the three result JSONs.",
          "FLAIRS-40 (24-27/05/2027, St. Pete Beach, Florida). Full paper, "
          "6 paginas sem as referencias. REVISAO AS CEGAS: sem nomes, sem "
          "afiliacao, sem URL de repositorio ate a camera-ready. Situacao: "
          "rascunho completo revisto apos a leitura do autor (30/12/2026); pendente: rodar em casa src/modelagem/14_revisao_flairs.py e os tres JSONs de resultado.")

AUXILIARES = ["flairs.sty", "flairs.bst", "references.bib"]

# ------------------------------------------------------------------ autoria
# O FLAIRS-40 exige nome e filiacao ANONIMIZADOS na submissao. Por isso a
# autoria e por idioma: a versao EN, que se submete, fica anonima ate a
# camera-ready; a versao PT, que nao se submete e serve a leitura dos
# orientadores, traz os nomes.
# ATENCAO: os nomes vao TODOS numa linha so, sem "\\" entre eles. No
# flairs.sty a PRIMEIRA linha do bloco \author e a linha dos autores, em
# negrito, e tudo o que vier depois de um "\\" e tratado como filiacao. Um
# "\\" no meio dos nomes joga o ultimo autor para a faixa da filiacao, em
# corpo menor -- foi o que aconteceu na primeira compilacao.
AUTOR = {
    "en": "Anonymous Author(s)",
    "pt": "Vanderlei Barbosa da Silva, Julio Cesar Nievola, "
          "Emerson Cabrera Paraiso",
}
AFILIACAO = {
    "en": "Affiliation withheld for double-blind review",
    "pt": "Programa de P\\'os-Gradua\\c{c}\\~ao em Inform\\'atica (PPGIa)\\\\\n"
          "Pontif\\'icia Universidade Cat\\'olica do Paran\\'a, "
          "Curitiba, Brasil",
}

LEIAME = u"""PROJETO OVERLEAF -- FLAIRS-40 -- VERSAO EM %(IDIOMA)s
=====================================================

%(papel)s

ESTA PASTA E GERADA. Nao editar main.tex aqui: toda correcao vai em
_gerar_artigo.py, uma pasta acima, que reescreve as versoes em ingles e em
portugues de uma vez. E o que impede os dois idiomas de divergirem quando um
numero muda.

Como subir ao Overleaf:

  1. Comprima esta pasta num .zip.
  2. No Overleaf: New Project > Upload Project > escolha o .zip.
     Se o projeto ja existe, basta subir main.tex e references.bib por
     Upload (ele sobrescreve) -- nao recrie o projeto.
  3. Em Menu > Compiler, deixe pdfLaTeX.
  4. Compile e rode o bibtex uma vez, para as citacoes aparecerem.
  5. Share > convide os orientadores como "Can edit".

Arquivos:

  main.tex        o artigo (GERADO -- nao editar aqui)
  references.bib  as referencias, todas conferidas contra o .bib do projeto
  flairs.sty      estilo oficial -- NAO MODIFICAR (modificar causa rejeicao)
  flairs.bst      estilo de bibliografia oficial

POR QUE UM ARQUIVO SO, E NAO UM POR SECAO COMO NA DISSERTACAO

  Porque o evento proibe. O comando \input e o PRIMEIRO da lista "Illegal
  Commands" das instrucoes oficiais (template/formatting-instructions-
  latex.v2.2026.tex, linhas 179-186), e e ele que faz a separacao por
  capitulo funcionar. O artigo tem de ser um arquivo so.

  E mesmo que fosse permitido seria pior aqui: na dissertacao voce edita um
  capitulo e sobe um arquivo; aqui o gerador reescreve o texto inteiro a
  cada rodada, de modo que sete arquivos significariam subir sete em vez de
  um. Quem faz o papel da separacao e o proprio gerador, onde a fonte esta
  dividida em secoes com os dois idiomas lado a lado.

  Para atualizar o Overleaf nao e preciso reimportar o projeto: arraste o
  main.tex para dentro dele, que sobrescreve e preserva historico,
  comentarios e os convites dos orientadores. So dois arquivos mudam alguma
  vez -- main.tex e references.bib.

Cinco regras do evento que o arquivo ja respeita:

  - Papel letter, nao A4.
  - Sem natbib e sem hyperref no preambulo (flairs.sty e incompativel com
    natbib e ja carrega hyperref por conta propria).
  - Secoes sem numeracao.
  - Sem \input, \vspace junto de secao, \addtolength, \columnsep nem
    \topmargin -- a lista de comandos proibidos.
  - Autores anonimos: a revisao e duplo-cega. Nome, filiacao, agradecimentos
    e qualquer link de repositorio entram somente no camera-ready.

Limite: 6 paginas sem contar as referencias (7 se aceito).
"""

_PAPEL = {
    "en": "E ESTA a versao de submissao. O FLAIRS exige ingles.",
    "pt": ("E a versao de LEITURA, para os orientadores e para a\n"
           "dissertacao. NAO se submete: o FLAIRS exige ingles. A submissao\n"
           "sai de overleaf_en."),
}


def prepara_pastas():
    """Cada projeto Overleaf precisa do estilo, do .bst e do .bib ao lado."""
    pastas = {}
    for lang in ("en", "pt"):
        p = AQUI / ("overleaf_%s" % lang)
        p.mkdir(exist_ok=True)
        for nome in AUXILIARES:
            shutil.copy2(AQUI / "comum" / nome, p / nome)
        (p / "LEIA-ME.txt").write_text(
            LEIAME % {"IDIOMA": "INGLES" if lang == "en" else "PORTUGUES",
                      "papel": _PAPEL[lang]}, encoding="utf-8")
        pastas[lang] = p
    return pastas


# ------------------------------------------------- so o resumo e as referencias
# Pedido do autor em 11/12/2026: um projeto Overleaf que contenha APENAS o
# resumo e as referencias, para circular entre os orientadores a parte que
# esta pronta, sem o resto do rascunho ao redor. Sai do MESMO abstract() do
# artigo -- se ele mudar, muda nos dois lugares, e nao ha como divergirem.
CABECA_SO = (
    "FLAIRS-40 -- EXTRACT: abstract and references only, for the advisors to "
    "read and comment. The full paper lives in overleaf_en/main.tex.",
    "FLAIRS-40 -- EXTRATO: somente o resumo e as referencias, para os "
    "orientadores lerem e comentarem. O artigo completo esta em "
    "overleaf_en/main.tex.")

LEIAME_SO = u"""EXTRATO PARA REVISAO -- SO O RESUMO E AS REFERENCIAS (%(IDIOMA)s)
================================================================

Para que serve: circular entre os orientadores a parte que esta pronta --
o resumo --, sem o rascunho do resto do artigo ao redor. O texto e
exatamente o mesmo que esta no artigo completo, gerado da mesma fonte.

Como subir ao Overleaf:

  1. New Project > Upload Project > escolha este .zip.
  2. Menu > Compiler: pdfLaTeX.
  3. Compile, rode o bibtex uma vez e compile de novo, para a citacao
     aparecer como (CVM 2021) e nao como [?].
  4. Share > convide os orientadores como "Can edit" ou "Can comment".

Se preferir colar num projeto que ja existe, use abstract.tex: e so o
bloco \\begin{abstract} ... \\end{abstract}, sem preambulo.

Sai uma pagina: titulo, resumo e a lista de referencias.

Duas exigencias do evento que o resumo respeita, e que explicam por que
ele nao cita nada (template/formatting-instructions-latex.v2.2026.tex,
linha 315): no maximo 250 palavras, e "Do not include references in your
abstract!", em negrito no original. A Resolucao CVM 44 e o FinBERT-PT-BR
entram citados na introducao. A lista de referencias deste extrato sai de
um \\nocite, para os orientadores poderem conferir a bibliografia junto
com o resumo -- no projeto de submissao nao existe esse \\nocite.

ESTA PASTA E GERADA por _gerar_artigo.py. Nao editar main.tex aqui.
"""


def prepara_pastas_so_abstract():
    pastas = {}
    for lang in ("en", "pt"):
        p = AQUI / ("overleaf_abstract_%s" % lang)
        p.mkdir(exist_ok=True)
        for nome in AUXILIARES:
            shutil.copy2(AQUI / "comum" / nome, p / nome)
        (p / "LEIA-ME.txt").write_text(
            LEIAME_SO % {"IDIOMA": "INGLES" if lang == "en" else "PORTUGUES"},
            encoding="utf-8")
        pastas[lang] = p
    return pastas


def gera_so_abstract():
    pastas = prepara_pastas_so_abstract()
    # O resumo nao cita nada, por exigencia do veiculo. Sem \cite no
    # documento o bibtex nao imprimiria lista nenhuma, e o autor pediu o
    # resumo E as referencias. Dai o \nocite: lista as entradas ja citadas
    # no artigo, para os orientadores conferirem a bibliografia junto. Isso
    # vale so no extrato -- o projeto de submissao nao leva \nocite.
    corpo_extrato = [
        ("raw", "\\nocite{%s}" % ",".join(CHAVES_CITADAS)),
        ("p",
         "The reference list below is the article's bibliography as it "
         "stands, not a list of works cited in the abstract: the venue's "
         "formatting instructions forbid references inside the abstract.",
         "A lista de referências abaixo é a bibliografia do artigo como "
         "está hoje, e não obras citadas no resumo: as instruções de "
         "formatação do evento proíbem referência dentro do resumo."),
    ]
    L.gerar(pastas, titulo=TITULO, abstract=abstract, corpo=corpo_extrato,
            cabeca=CABECA_SO, bib="references", autor=AUTOR, afiliacao=AFILIACAO)
    # e o bloco solto, para colar num projeto que ja existe
    for lang, p in pastas.items():
        X.set_idioma(lang)
        corpo_abs = L.tex(X.T(*abstract()))
        (p / "abstract.tex").write_text(
            "%% GERADO por _gerar_artigo.py -- nao editar a mao.\n"
            "\\begin{abstract}\n\\begin{quote}\n%s\n\\end{quote}\n"
            "\\end{abstract}\n" % corpo_abs, encoding="utf-8")
        print("  [OK] %s/abstract.tex" % p.name)
    for lang, p in pastas.items():
        z = shutil.make_archive(str(AQUI / ("overleaf_abstract_%s" % lang)),
                                "zip", root_dir=str(p))
        print("  [OK] %s" % Path(z).name)


# =============================================================================
#   UMA PASTA, UM .DOCX E DOIS .ZIP POR PARTE DO ARTIGO
#
#   Pedido do autor em 12/12/2026: o que foi feito para o resumo vale para
#   cada parte -- pasta propria, .docx do capitulo e .zip por idioma, todos
#   reescritos a cada geracao, ao lado do arquivo unificado.
#
#   A quebra NAO e manual: sai do proprio corpo(), cortando em cada
#   ("secao", ...). E o que garante que a parte e o artigo nunca divirjam --
#   nao existe o texto "da parte", existe o texto, recortado.
#
#   Cada parte leva o resumo na frente, de proposito: quem recebe o
#   capitulo isolado precisa saber do que o artigo trata antes de ler a
#   secao, e e uma linha de contexto que nao custa pagina no artigo final.
# =============================================================================
PARTES = AQUI / "partes"


def _slug(texto):
    """Nome de pasta a partir do titulo da secao: sem acento, minusculo."""
    s = unicodedata.normalize("NFKD", texto)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"[^A-Za-z0-9]+", "_", s)
    return s.strip("_").lower()


def _chaves_citadas(itens):
    """As chaves que ESTA parte cita, na ordem em que aparecem.

    O Word nao tem BibTeX: a lista de referencias do .docx da parte e
    montada a mao a partir daqui. Pega [[chave]], [[&chave]] e
    [[chave1,chave2]].
    """
    textos = [x for it in itens for x in it[1:] if isinstance(x, str)]
    vistas = []
    for m in re.finditer(r"\[\[&?([^\]]+)\]\]", " ".join(textos)):
        for k in m.group(1).split(","):
            k = k.strip()
            if k and k not in vistas:
                vistas.append(k)
    return vistas


def corpo_extrato_resumo():
    """O corpo da parte 00: o resumo nao cita nada, por regra do evento.

    Sem \\cite no documento o bibtex nao imprimiria lista nenhuma, e o autor
    pediu o resumo E as referencias. Dai o \\nocite -- que vale so no
    extrato: o projeto de submissao nao leva \\nocite.
    """
    return [
        ("raw", "\\nocite{%s}" % ",".join(CHAVES_CITADAS)),
        ("p",
         "The reference list below is the article's bibliography as it "
         "stands, not a list of works cited in the abstract: the venue's "
         "formatting instructions forbid references inside the abstract.",
         "A lista de referências abaixo é a bibliografia do artigo como "
         "está hoje, e não obras citadas no resumo: as instruções de "
         "formatação do evento proíbem referência dentro do resumo."),
    ]


def blocos_do_corpo():
    """O resumo como parte 00, e depois um bloco por secao do artigo.

    O resumo entra aqui, e nao como caso separado, para que ele receba o
    mesmo tratamento das outras partes: pasta, .docx e .zip por idioma. A
    pasta overleaf_abstract_* continua existindo porque o projeto do
    Overleaf ja foi compartilhado com os orientadores sob aquele nome -- e
    o mesmo conteudo que partes/00_resumo.
    """
    blocos = [{"en": "Abstract", "pt": "Resumo",
               "itens": corpo_extrato_resumo(),
               "chaves": CHAVES_CITADAS}]
    atual = None
    for item in corpo():
        if item[0] == "secao":
            atual = {"en": item[1], "pt": item[2], "itens": [item]}
            blocos.append(atual)
        elif atual is not None:
            atual["itens"].append(item)
        else:
            raise SystemExit("item antes da primeira secao: %r" % (item,))
    return blocos


LEIAME_PARTE = u"""PARTE DO ARTIGO -- %(PARTE)s -- VERSAO EM %(IDIOMA)s
================================================================

O que e: so esta parte do artigo do FLAIRS-40, com o resumo na frente para
dar contexto a quem le o capitulo isolado. O texto e exatamente o do
artigo completo -- os dois saem da mesma fonte, recortada.

ESTA PASTA E GERADA. Nao editar main.tex aqui: a correcao vai em
_gerar_artigo.py, e dali saem de uma vez o artigo inteiro, as partes e os
dois idiomas. Editar o main.tex (aqui ou no Overleaf) perde a mudanca na
proxima geracao, e perde so de um dos idiomas.

Como subir ao Overleaf:

  1. New Project > Upload Project > escolha o .zip desta pasta.
  2. Menu > Compiler: pdfLaTeX.
%(passo_bibtex)s  4. Share > convide os orientadores como "Can comment".

Onde esta o resto, a partir desta pasta:

  ..\\..\\..\\overleaf_%(lang)s.zip   o artigo completo, todas as partes
  ..\\..\\..\\ARTIGO_%(LANG)s.docx    o artigo completo em Word
  ..\\%(parte_arq)s_%(LANG)s.docx   esta parte em Word
  ..\\..\\LEIA-ME.txt            o indice de todas as partes

Referencias desta parte: %(refs)s
"""


def gera_partes():
    """Uma pasta por parte, com .docx e .zip por idioma. Idempotente."""
    PARTES.mkdir(exist_ok=True)
    blocos = blocos_do_corpo()
    indice = []
    for i, b in enumerate(blocos):
        slug = "%02d_%s" % (i, _slug(b["pt"]))
        pasta = PARTES / slug
        chaves = b.get("chaves") or _chaves_citadas(b["itens"])
        cabeca = (
            "FLAIRS-40 -- EXTRACT: the %s section only, with the abstract "
            "for context. The full paper is in overleaf_en/main.tex. "
            "Generated from _gerar_artigo.py -- do not edit by hand."
            % b["en"],
            "FLAIRS-40 -- EXTRATO: somente a secao %s, com o resumo para "
            "contexto. O artigo completo esta em overleaf_pt/main.tex. "
            "Gerado por _gerar_artigo.py -- nao editar a mao." % b["pt"])

        pastas = {}
        for lang in ("en", "pt"):
            p = pasta / ("overleaf_%s" % lang)
            p.mkdir(parents=True, exist_ok=True)
            for nome in AUXILIARES:
                shutil.copy2(AQUI / "comum" / nome, p / nome)
            (p / "LEIA-ME.txt").write_text(
                LEIAME_PARTE % {
                    "PARTE": (b["en"] if lang == "en" else b["pt"]).upper(),
                    "IDIOMA": "INGLES" if lang == "en" else "PORTUGUES",
                    "lang": lang, "LANG": lang.upper(),
                    "parte_arq": slug,
                    "passo_bibtex": (
                        "  3. Compile, rode o bibtex uma vez e compile de "
                        "novo, para as\n     citacoes sairem como (Autor "
                        "Ano) e nao como [?].\n" if chaves else
                        "  3. Compile. Esta parte ainda nao cita nenhuma "
                        "obra, de modo que NAO\n     ha bibliografia e o "
                        "bibtex nao precisa rodar.\n"),
                    "refs": ", ".join(chaves) if chaves else "nenhuma ainda"},
                encoding="utf-8")
            pastas[lang] = p

        L.gerar(pastas, titulo=TITULO, abstract=abstract, corpo=b["itens"],
                cabeca=cabeca, bib="references", figdir=AQUI / "figuras",
                autor=AUTOR, afiliacao=AFILIACAO)
        for lang, p in pastas.items():
            z = shutil.make_archive(str(pasta / ("overleaf_%s" % lang)),
                                    "zip", root_dir=str(p))
            print("  [OK] partes/%s/%s" % (slug, Path(z).name))

        R.gerar(pasta,
                nomes={"en": "%s_EN.docx" % slug, "pt": "%s_PT.docx" % slug},
                corpo=para_word_itens(b["itens"]), abstract=abstract_word,
                refs=BIB.lista(chaves), figdir=AQUI / "figuras",
                titulo=tuple(t.replace("||", " ") for t in TITULO),
                palavras=PALAVRAS,
                aviso=("EXTRACT -- %s only. The abstract is included for "
                       "context; the full paper is in ARTIGO_EN.docx."
                       % b["en"],
                       "EXTRATO -- somente %s. O resumo vem junto para dar "
                       "contexto; o artigo completo esta em ARTIGO_PT.docx."
                       % b["pt"]))
        indice.append((slug, b["en"], b["pt"], chaves))
    return indice


def escreve_indice_das_partes(indice):
    """O mapa da pasta partes/: o que existe, com que nome, e o que falta."""
    linhas = [
        u"PARTES DO ARTIGO -- FLAIRS-40",
        u"=============================",
        u"",
        u"Gerado por _gerar_artigo.py. Uma pasta por secao do artigo; em cada",
        u"uma, o capitulo em Word nos dois idiomas e um .zip por idioma",
        u"pronto para o Overleaf. O arquivo unificado fica uma pasta acima:",
        u"ARTIGO_EN.docx, ARTIGO_PT.docx, overleaf_en.zip e overleaf_pt.zip.",
        u"",
        u"Toda vez que _gerar_artigo.py roda, TUDO isto e reescrito -- o",
        u"artigo inteiro e cada parte, nos dois idiomas, do mesmo texto.",
        u"",
    ]
    for slug, en, pt, chaves in indice:
        p = PARTES / slug
        docx = sorted(x.name for x in p.glob("*.docx"))
        linhas.append(u"%-28s %s / %s" % (slug, en, pt))
        linhas.append(u"%-28s   Word : %s" % ("", ", ".join(docx) or "-"))
        linhas.append(u"%-28s   zips : overleaf_en.zip, overleaf_pt.zip" % "")
        linhas.append(u"%-28s   refs : %s" % (
            "", ", ".join(chaves) if chaves else "nenhuma ainda"))
        linhas.append(u"")
    alvo = PARTES / "LEIA-ME.txt"
    alvo.write_text("\n".join(linhas), encoding="utf-8")
    print("  [OK] partes/LEIA-ME.txt")


if __name__ == "__main__":
    # 1. conferir que toda chave citada existe no .bib -- a mesma protecao
    #    que cita() faz nos outros artigos
    faltam = [c for c in CHAVES_CITADAS if c not in BIB.entradas]
    if faltam:
        raise SystemExit("chave citada que nao esta no .bib: %s" % faltam)

    pastas = prepara_pastas()

    print("LaTeX (para o Overleaf):")
    L.gerar(pastas, titulo=TITULO, abstract=abstract, corpo=corpo,
            cabeca=CABECA, bib="references", figdir=AQUI / "figuras",
            autor=AUTOR, afiliacao=AFILIACAO)

    print("Word (para ler e revisar):")
    R.gerar(AQUI, corpo=corpo_word, abstract=abstract_word,
            refs=BIB.lista(CHAVES_CITADAS), figdir=AQUI / "figuras",
            titulo=tuple(t.replace("||", " ") for t in TITULO),
            palavras=PALAVRAS,
            aviso=("COMPLETE DRAFT — pieces 1 to 6 (abstract to conclusion). Generated from _gerar_artigo.py; every "
                   "figure comes from the project's JSON files.",
                   "RASCUNHO COMPLETO — pedaços 1 a 6 (do resumo à conclusão). Gerado por _gerar_artigo.py; "
                   "todo número vem dos JSON do projeto."))

    # 2. um .zip por idioma, pronto para "New Project > Upload Project"
    print("Pacotes para o Overleaf:")
    for lang, p in pastas.items():
        z = shutil.make_archive(str(AQUI / ("overleaf_%s" % lang)), "zip",
                                root_dir=str(p))
        print("  [OK] %s" % Path(z).name)

    # 3. o extrato para os orientadores: so o resumo e as referencias
    print("Extrato para revisao (so o resumo e as referencias):")
    gera_so_abstract()

    # 4. uma pasta por parte, com .docx e .zip por idioma
    print("Partes avulsas (uma pasta por secao):")
    escreve_indice_das_partes(gera_partes())

    # 5. os documentos de revisao: o .md e a fonte, o .docx e a saida
    print("Documentos de revisao (markdown -> Word):")
    import _md_para_docx as MD  # noqa: E402
    for nome in sorted(AQUI.glob("*.md")):
        # Caractere de controle no .md faz o python-docx estourar com
        # "All strings must be XML compatible", mensagem que nao diz onde
        # esta o problema. Ele chega quando um "\b" escapa num heredoc (o
        # bash come uma barra, e "\b" em string nao-crua e BACKSPACE).
        # Conferir aqui dá o nome do arquivo e a posicao.
        bruto = nome.read_text(encoding="utf-8")
        ruins = [m.start() for m in
                 re.finditer(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", bruto)]
        if ruins:
            print("  [CARACTERE DE CONTROLE] %s, posicao %s -- o .docx nao "
                  "pode ser gerado" % (nome.name, ruins[:5]))
            continue
        try:
            print("  [OK] %s" % MD.converte(nome).name)
        except PermissionError:
            # Word trava a escrita do .docx que esta aberto. Avisar e seguir:
            # um arquivo aberto nao pode abortar a geracao dos outros trinta.
            print("  [TRAVADO NO WORD, nao gravado] %s" % nome.stem)
