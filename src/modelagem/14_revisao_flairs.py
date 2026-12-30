# -*- coding: utf-8 -*-
# ==============================================================================
#   DISSERTACAO PETR4 -- Etapa 14: as duas correcoes pedidas na revisao do
#   artigo do FLAIRS-40 (revisao do autor, 30/12/2026)
#
#   (A) GARCH SO NO TREINO. Os scripts 04 e 06 usam a volatilidade condicional
#       de uma GARCH(1,1)-t estimada UMA VEZ sobre a serie inteira: o preditor
#       e defasado, mas os parametros viram o quarto de teste. Aqui a GARCH e
#       estimada so ate o ultimo pregao do TREINO (60%) e os parametros,
#       fixos, filtram a serie toda -- o sigma de cada dia continua usando so
#       retornos passados. Depois se refazem, com esse preditor:
#         - o bloco (B) do script 06 (XGBoost fixo, classe majoritaria,
#           binomial e McNemar exatos);
#         - a selecao pela AUC de validacao do script 04 (SVM e XGBoost).
#
#   (B) TESTE FORMAL DO COMITE QUANTILICO (script 10). Acrescenta:
#         - o MAE do comite de pesos iguais (com e sem sentimento);
#         - Diebold-Mariano (perda quadratica, a do R2-OS; e absoluta), com
#           variancia HAC de Newey-West;
#         - intervalo de 95% do R2-OS por bootstrap estacionario
#           (Politis-Romano), que preserva a dependencia serial.
#
#   REGRA DE OURO: REPRODUZIR ANTES DE MUDAR. Cada bloco primeiro refaz o
#   numero que o artigo ja publica, com o preditor original; so se bater ele
#   troca uma coisa. Se nao bater, o bloco grava "reproduz": false e o
#   gerador do artigo PARA, em vez de misturar duas rodadas.
#
#   NAO SOBRESCREVE NADA. Nao chama o 04 nem o 10 (o 04 regrava a
#   base_master). So le:
#       Mestrado_PETR4/base_master_petr4.csv
#       Mestrado_PETR4/noticias_com_sentimento.csv
#   e grava UM arquivo, versionado (fora de Mestrado_PETR4, que o git ignora):
#       Artigos/Artigo_FLAIRS2027/dados/revisao_flairs.json
#
#   A amostra do comite. O JSON do script 10 tem 1.964 pregoes da safra
#   2018-2025 (1.986 - 22). A base_master de hoje e a de 2016-2026. O bloco B
#   recorta 2018-01-01 a 2025-12-31 e confere se reproduz o registrado; e,
#   a parte, roda tudo na serie inteira (a mesma safra da direcao), como
#   robustez.
#
#   Uso:  python src/modelagem/14_revisao_flairs.py
# ==============================================================================
import argparse
import hashlib
import json
import sys
import warnings
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
RAIZ = Path(__file__).resolve().parents[2]
ART = RAIZ / "Artigos" / "Artigo_FLAIRS2027"
sys.path.insert(0, str(ART))
from _valores_registrados import SUBSTITUTO, CAP4_DIRECAO  # noqa: E402

SEED = 42
QS = [0.10, 0.30, 0.50, 0.70, 0.90]


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:16]


def _registrado(pasta, nome):
    """O JSON verdadeiro, se estiver no disco; senao, o valor registrado."""
    p = pasta / nome
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8")), "json"
    return SUBSTITUTO[nome], "registrado"


def split3(n):
    return int(n * 0.60), int(n * 0.75)


# ==============================================================================
#  (A) GARCH estimada so no treino
# ==============================================================================
def garch_sigma(ret, ate):
    """sigma condicional de uma GARCH(1,1)-t, parametros estimados em ret[:ate]
    e fixados para filtrar a serie inteira. Mesma especificacao do script 04
    (media constante, p=q=1, dist t)."""
    from arch import arch_model
    est = arch_model(ret.iloc[:ate], vol="Garch", p=1, q=1, dist="t").fit(disp="off")
    filt = arch_model(ret, vol="Garch", p=1, q=1, dist="t").fix(est.params)
    return pd.Series(np.asarray(filt.conditional_volatility), index=ret.index), est.params


def bloco_06(base, col_vol):
    """O bloco (B) do script 06, identico, com a coluna de volatilidade dada."""
    from scipy.stats import binomtest
    from sklearn.metrics import accuracy_score
    from statsmodels.stats.contingency_tables import mcnemar
    from xgboost import XGBClassifier

    def xgb():
        return XGBClassifier(n_estimators=300, max_depth=3, learning_rate=0.05,
                             subsample=0.9, colsample_bytree=0.9,
                             eval_metric="logloss", random_state=SEED, n_jobs=4)
    a, b = split3(len(base))
    tr, te = base.iloc[:a], base.iloc[b:]
    maj = int(tr["Alvo"].mode().iloc[0])
    acc_maj = (te["Alvo"] == maj).mean() * 100
    f_prec = ["Retorno_Ontem", col_vol]
    f_fus = f_prec + ["ISM_simples_L1"]
    pp = xgb().fit(tr[f_prec].values, tr["Alvo"].values).predict(te[f_prec].values)
    pf = xgb().fit(tr[f_fus].values, tr["Alvo"].values).predict(te[f_fus].values)
    y = te["Alvo"].values
    k = int((pf == y).sum())
    b01 = int(((pp == y) & (pf != y)).sum())
    b10 = int(((pp != y) & (pf == y)).sum())
    return {"n_teste": int(len(y)), "classe_majoritaria": maj,
            "acc_classe_majoritaria": round(acc_maj, 2),
            "acc_apenas_precos": round(accuracy_score(y, pp) * 100, 2),
            "acc_data_fusion": round(accuracy_score(y, pf) * 100, 2),
            "acertos_fusion": k,
            "p_binomial_vs_50": round(binomtest(k, len(y), 0.5,
                                                alternative="greater").pvalue, 4),
            "p_binomial_vs_majoritaria": round(binomtest(
                k, len(y), acc_maj / 100, alternative="greater").pvalue, 4),
            "mcnemar_precos_acerta_fusion_erra": b01,
            "mcnemar_fusion_acerta_precos_erra": b10,
            "p_mcnemar_fusion_vs_precos": round(float(
                mcnemar([[0, b01], [b10, 0]], exact=True).pvalue), 4)}


def selecao_04(df, col_vol):
    """A selecao pela AUC de validacao do script 04 (mesmas grades, mesmos
    construtores), sobre as linhas da base_master."""
    from sklearn.metrics import accuracy_score, roc_auc_score
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVC
    from xgboost import XGBClassifier

    def svm(p):
        return SVC(kernel="rbf", C=p["C"], gamma="scale", probability=True,
                   random_state=42)

    def xgb(p):
        return XGBClassifier(n_estimators=100, max_depth=p["max_depth"],
                             learning_rate=p["learning_rate"], subsample=0.8,
                             colsample_bytree=0.8, eval_metric="logloss",
                             random_state=42, verbosity=0)
    g_svm = [{"C": c} for c in (0.5, 1.0, 10.0)]
    g_xgb = [{"max_depth": d, "learning_rate": lr} for d in (3, 5) for lr in (0.05, 0.1)]
    Y = df["Alvo"].values
    a, b = split3(len(Y))
    out = {"_n_teste": int(len(Y) - b),
           "_periodo_teste": [str(pd.to_datetime(df["Date"].iloc[b]).date()),
                              str(pd.to_datetime(df["Date"].iloc[-1]).date())]}
    for rot, cols in (("Apenas Preços", ["Retorno_Ontem", col_vol]),
                      ("Data Fusion — GARCH + NLP",
                       ["Retorno_Ontem", col_vol, "Sentimento_Ontem"])):
        X = df[cols].values
        for nome, criar, grade, norm in (("SVM", svm, g_svm, True),
                                         ("XGBoost", xgb, g_xgb, False)):
            Xtr, Xva, Xte = X[:a], X[a:b], X[b:]
            if norm:
                sc = StandardScaler().fit(Xtr)
                Xtr, Xva, Xte = sc.transform(Xtr), sc.transform(Xva), sc.transform(Xte)
            melhor, auc_m = None, -1.0
            for p in grade:
                m = criar(p).fit(Xtr, Y[:a])
                auc = roc_auc_score(Y[a:b], m.predict_proba(Xva)[:, 1])
                if auc > auc_m:
                    melhor, auc_m = m, auc
            out[f"{nome} ({rot})"] = (
                round(accuracy_score(Y[b:], melhor.predict(Xte)) * 100, 2),
                round(roc_auc_score(Y[b:], melhor.predict_proba(Xte)[:, 1]), 4))
    return out


def bloco_A(pasta):
    master = pd.read_csv(pasta / "base_master_petr4.csv", parse_dates=["Date"])
    master = master.sort_values("Date").reset_index(drop=True)
    news = pd.read_csv(pasta / "noticias_com_sentimento.csv")
    news["idx"] = news["Indice_Sentimento"].astype(float)
    news["dia"] = pd.to_datetime(news["Data_Ajustada"], errors="coerce")
    news = news.dropna(subset=["dia"])
    ism = news.groupby("dia")["idx"].mean().rename("ISM_simples").reset_index() \
              .rename(columns={"dia": "Date"})

    # 1. a GARCH na serie inteira, como o 04 -- so diagnostico: a base_master
    #    comeca um pregao depois da base financeira, por isso nao e identica
    ret = master.set_index("Date")["Log_Retorno_Pct"]
    from arch import arch_model
    s_full = np.asarray(arch_model(ret, vol="Garch", p=1, q=1, dist="t")
                        .fit(disp="off").conditional_volatility)
    diag = {"corr_com_coluna_da_base": round(float(np.corrcoef(
        s_full, master["Volatilidade_GARCH"])[0, 1]), 6),
        "dif_abs_max": round(float(np.max(np.abs(
            s_full - master["Volatilidade_GARCH"].values))), 6)}

    # 2. o corte do treino: o MESMO pregao em que o 06 e o 04 terminam o treino
    base = master[["Date", "Retorno_Ontem", "Volatilidade_Ontem", "Alvo"]] \
        .merge(ism, on="Date", how="left")
    base["ISM_simples_L1"] = base["ISM_simples"].shift(1)
    base = base.dropna(subset=["Retorno_Ontem", "Volatilidade_Ontem", "Alvo"]) \
               .fillna(0.0).reset_index(drop=True)
    a, _ = split3(len(base))
    fim_treino = base["Date"].iloc[a - 1]
    ate = int((master["Date"] <= fim_treino).sum())

    sigma, params = garch_sigma(ret, ate)
    # defasagem igual a do 04: o preditor do dia t e o sigma de t-1. A primeira
    # linha da base_master nao tem o dia anterior na base; recebe o sigma
    # inicial do filtro (o backcast), para o n de pregoes nao mudar.
    lag = sigma.shift(1)
    lag.iloc[0] = sigma.iloc[0]
    master["Volatilidade_Ontem_treino"] = lag.values
    base = base.merge(master[["Date", "Volatilidade_Ontem_treino"]], on="Date",
                      how="left")

    sig_reg, origem = _registrado(pasta, "resultados_significancia_petr4.json")
    orig = bloco_06(base, "Volatilidade_Ontem")
    chaves = ["n_teste", "acc_classe_majoritaria", "acc_apenas_precos",
              "acc_data_fusion", "acertos_fusion", "p_mcnemar_fusion_vs_precos"]
    reproduz_06 = all(abs(float(orig[k]) - float(sig_reg[k])) < 0.006 for k in chaves)
    novo = bloco_06(base, "Volatilidade_Ontem_treino")

    sel_orig = selecao_04(master, "Volatilidade_Ontem")
    # A rodada publicada do 04 tem 652 pregoes de teste (resultados_modelos_
    # petr4.csv; commit 9c07cdd); a base_master de hoje da 653. Se nao
    # reproduzir, o artigo passa a reportar a selecao refeita AQUI, no mesmo
    # teste do 06 -- o gerador avisa, nao para.
    reproduz_04 = all(abs(sel_orig[k][0] - v[0]) < 0.006 and abs(sel_orig[k][1] - v[1]) < 0.0006
                      for k, v in CAP4_DIRECAO.items())
    sel_novo = selecao_04(master, "Volatilidade_Ontem_treino")

    return {
        "base_master": {"linhas": int(len(master)),
                        "inicio": str(master["Date"].min().date()),
                        "fim": str(master["Date"].max().date()),
                        "sha256_16": _sha(pasta / "base_master_petr4.csv")},
        "fim_do_treino": str(fim_treino.date()), "pregoes_na_estimacao": ate,
        "parametros_garch_treino": {k: round(float(v), 6) for k, v in params.items()},
        "diagnostico_garch_serie_inteira": diag,
        "significancia": {"referencia": origem, "reproduz": bool(reproduz_06),
                          "original": orig, "garch_treino": novo},
        "selecao_auc_validacao": {"reproduz": bool(reproduz_04),
                                  "original": sel_orig, "garch_treino": sel_novo},
    }


# ==============================================================================
#  (B) o comite quantilico: MAE dos pesos iguais, Diebold-Mariano e bootstrap
# ==============================================================================
def _dm(e_modelo, e_ref, perda):
    """Diebold-Mariano, H0: perdas iguais. d = L(ref) - L(modelo): d > 0
    favorece o modelo. Variancia HAC de Newey-West, banda de Andrews
    floor(4 (T/100)^(2/9)). Bicaudal, normal."""
    import statsmodels.api as sm
    from scipy.stats import norm
    L = (lambda e: e ** 2) if perda == "quadratica" else np.abs
    d = L(e_ref) - L(e_modelo)
    T = len(d)
    lag = int(np.floor(4 * (T / 100) ** (2 / 9)))
    ols = sm.OLS(d, np.ones(T)).fit(cov_type="HAC", cov_kwds={"maxlags": lag})
    t = float(ols.tvalues[0])
    return {"d_medio": round(float(d.mean()), 6), "estatistica": round(t, 3),
            "p_bicaudal": round(float(2 * (1 - norm.cdf(abs(t)))), 4),
            "p_unicaudal_modelo_melhor": round(float(1 - norm.cdf(t)), 4),
            "lags_hac": lag}


def _bootstrap_estacionario(T, bloco_medio, B, rng):
    """Indices do bootstrap estacionario de Politis e Romano (1994)."""
    p = 1.0 / bloco_medio
    out = np.empty((B, T), dtype=int)
    for b in range(B):
        i = rng.integers(T)
        for t in range(T):
            if t > 0 and rng.random() < p:
                i = rng.integers(T)
            elif t > 0:
                i = (i + 1) % T
            out[b, t] = i
    return out


def _ic_r2(e_modelo, e_ref, idx):
    num = (e_modelo[idx] ** 2).sum(axis=1)
    den = (e_ref[idx] ** 2).sum(axis=1)
    r2 = (1 - num / den) * 100
    lo, hi = np.percentile(r2, [2.5, 97.5])
    return {"ic95": [round(float(lo), 2), round(float(hi), 2)],
            "fracao_ate_zero": round(float((r2 <= 0).mean()), 4)}


def comite(df, B, bloco_medio):
    """A logica do script 10, linha a linha, e os testes por cima."""
    import statsmodels.api as sm
    from statsmodels.regression.quantile_regression import QuantReg
    df = df.sort_values("Date").copy()
    df["RV"] = df["Log_Retorno_Pct"].abs()
    df["RV1"] = df["RV"].shift(1)
    df["RV5"] = df["RV"].rolling(5).mean().shift(1)
    df["RV22"] = df["RV"].rolling(22).mean().shift(1)
    df["SENT"] = df["Sentimento_Ontem"].abs()
    df = df.dropna(subset=["RV", "RV1", "RV5", "RV22", "SENT"]).reset_index(drop=True)
    n = len(df)
    a, b = split3(n)
    tr, va, te = df.iloc[:a], df.iloc[a:b], df.iloc[b:]
    BASE = ["RV1", "RV5", "RV22"]

    def ols(cols):
        m = sm.OLS(tr["RV"], sm.add_constant(tr[cols])).fit()
        return m.predict(sm.add_constant(te[cols], has_constant="add")).values

    def quantil(cols):
        Xtr = sm.add_constant(tr[cols])
        pte, err = {}, {}
        for q in QS:
            m = QuantReg(tr["RV"], Xtr).fit(q=q)
            pva = m.predict(sm.add_constant(va[cols], has_constant="add")).values
            pte[q] = m.predict(sm.add_constant(te[cols], has_constant="add")).values
            err[q] = float(np.mean(np.abs(va["RV"].values - pva)))
        inv = np.array([1 / err[q] for q in QS])
        w = inv / inv.sum()
        return (sum(w[i] * pte[q] for i, q in enumerate(QS)),
                np.mean([pte[q] for q in QS], axis=0))

    y = te["RV"].values
    P = {"B0_HAR": ols(BASE), "B1_HAR_sent": ols(BASE + ["SENT"])}
    P["Q0_quantil_pesos"], P["Q0_pesos_iguais"] = quantil(BASE)
    P["Q1_quantil_pesos_sent"], P["Q1_pesos_iguais_sent"] = quantil(BASE + ["SENT"])
    P["media_historica"] = np.full_like(y, tr["RV"].mean(), dtype=float)
    E = {k: y - v for k, v in P.items()}
    sse = {k: float((e ** 2).sum()) for k, e in E.items()}
    res = {"n": int(n), "n_teste": int(len(te)),
           "inicio": str(df["Date"].min().date()), "fim": str(df["Date"].max().date()),
           "MAE": {k: round(float(np.mean(np.abs(e))), 4) for k, e in E.items()},
           "R2_OS_vs_B0_pct": {k: round((1 - sse[k] / sse["B0_HAR"]) * 100, 2)
                               for k in P if k not in ("B0_HAR", "media_historica")}}
    res["ganho_sentimento_no_quantil_pct"] = round(
        (1 - sse["Q1_quantil_pesos_sent"] / sse["Q0_quantil_pesos"]) * 100, 2)

    pares = {"Q1_quantil_pesos_sent_vs_HAR": ("Q1_quantil_pesos_sent", "B0_HAR"),
             "Q0_quantil_pesos_vs_HAR": ("Q0_quantil_pesos", "B0_HAR"),
             "Q1_pesos_iguais_sent_vs_HAR": ("Q1_pesos_iguais_sent", "B0_HAR"),
             "ponderado_vs_iguais_Q1": ("Q1_quantil_pesos_sent", "Q1_pesos_iguais_sent"),
             "com_vs_sem_sentimento": ("Q1_quantil_pesos_sent", "Q0_quantil_pesos"),
             "HAR_sent_vs_HAR": ("B1_HAR_sent", "B0_HAR")}
    rng = np.random.default_rng(SEED)
    idx = _bootstrap_estacionario(len(y), bloco_medio, B, rng)
    res["testes"] = {}
    for nome, (m, r) in pares.items():
        res["testes"][nome] = {
            "dm_quadratica": _dm(E[m], E[r], "quadratica"),
            "dm_absoluta": _dm(E[m], E[r], "absoluta"),
            "bootstrap_R2_OS_pct": _ic_r2(E[m], E[r], idx)}
    res["bootstrap"] = {"metodo": "estacionario (Politis e Romano, 1994)",
                        "replicas": B, "bloco_medio": bloco_medio, "semente": SEED}
    return res


def bloco_B(pasta, B, bloco_medio):
    master = pd.read_csv(pasta / "base_master_petr4.csv", parse_dates=["Date"])
    reg, origem = _registrado(pasta, "resultados_vol_quantilica_petr4.json")
    recorte = master[(master["Date"] >= "2018-01-01") & (master["Date"] <= "2025-12-31")]
    r18 = comite(recorte, B, bloco_medio)
    r2r = reg["R2_OS_vs_B0_pct"]
    reproduz = (r18["n"] == reg["n"]
                and all(abs(r18["R2_OS_vs_B0_pct"][k] - r2r[k]) < 0.05
                        for k in ("B1_HAR_sent", "Q0_quantil_pesos",
                                  "Q1_quantil_pesos_sent", "Q1_pesos_iguais_sent"))
                and all(abs(r18["MAE"][k] - reg["MAE"][k]) < 0.0006
                        for k in reg["MAE"]))
    return {"referencia": origem, "reproduz_registrado": bool(reproduz),
            "registrado": {"n": reg["n"], "R2_OS_vs_B0_pct": r2r, "MAE": reg["MAE"]},
            "recorte_2018_2025": r18,
            "serie_inteira_2016_2026": comite(master, B, bloco_medio)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pasta", type=Path, default=RAIZ / "Mestrado_PETR4")
    ap.add_argument("--saida", type=Path, default=ART / "dados" / "revisao_flairs.json")
    ap.add_argument("--replicas", type=int, default=5000)
    ap.add_argument("--bloco", type=float, default=10.0)
    args = ap.parse_args()
    for f in ("base_master_petr4.csv", "noticias_com_sentimento.csv"):
        if not (args.pasta / f).exists():
            raise SystemExit(f"falta {args.pasta / f}")

    print("(A) GARCH so no treino ...")
    A = bloco_A(args.pasta)
    print("    reproduz o 06:", A["significancia"]["reproduz"],
          "| reproduz o 04:", A["selecao_auc_validacao"]["reproduz"])
    print("    fusao original -> treino:",
          A["significancia"]["original"]["acc_data_fusion"], "->",
          A["significancia"]["garch_treino"]["acc_data_fusion"])
    print("(B) comite quantilico: testes formais ...")
    Bres = bloco_B(args.pasta, args.replicas, args.bloco)
    print("    reproduz os 1.964 pregoes registrados:", Bres["reproduz_registrado"])
    t = Bres["recorte_2018_2025"]["testes"]["Q1_quantil_pesos_sent_vs_HAR"]
    print("    DM (quadratica) ponderado vs HAR, p =", t["dm_quadratica"]["p_bicaudal"],
          "| IC95 R2-OS:", t["bootstrap_R2_OS_pct"]["ic95"])

    out = {"data_execucao": date.today().isoformat(),
           "script": "src/modelagem/14_revisao_flairs.py",
           "garch_treino": A, "comite": Bres}
    args.saida.parent.mkdir(parents=True, exist_ok=True)
    args.saida.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("[OK]", args.saida)


if __name__ == "__main__":
    main()
