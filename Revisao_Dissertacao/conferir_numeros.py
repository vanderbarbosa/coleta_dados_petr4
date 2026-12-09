# -*- coding: utf-8 -*-
# ==============================================================================
#   CONFERIDOR DE NÚMEROS DA DISSERTAÇÃO
#
#   Para cada afirmação numérica relevante do texto, declara-se aqui o valor
#   ESCRITO no .tex e o caminho do valor REAL no arquivo de dados. O script
#   compara os dois e aponta a divergência.
#
#   Não substitui a leitura: cobre o que é mecanicamente conferível.
#
#   Uso:  python Revisao_Dissertacao/conferir_numeros.py
# ==============================================================================
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def carrega(rel):
    p = RAIZ / rel
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def pega(d, caminho):
    """pega(d, 'a.b.0.c') navega por dicionários e listas."""
    for parte in caminho.split("."):
        if d is None:
            return None
        d = d[int(parte)] if isinstance(d, list) else d.get(parte)
    return d


# (seção, o que diz, valor NO TEXTO, arquivo, caminho, tolerância[, escala])
# escala multiplica o valor do JSON antes de comparar — serve para os
# arquivos que guardam fração (0,5278) onde o texto usa porcentagem (52,78).
CONFERIR = [
 # ── backtest econômico (Cap. 4, "Avaliação Econômica") ───────────────────
 ("4 · Avaliação Econômica", "retorno da estratégia (%)", 22.1,
  "Mestrado_PETR4/resultados_backtest_petr4.json",
  "retorno_total_estrategia_pct", 0.5),
 ("4 · Avaliação Econômica", "retorno do buy-and-hold (%)", 2.6,
  "Mestrado_PETR4/resultados_backtest_petr4.json",
  "retorno_total_buyhold_pct", 0.5),
 ("4 · Avaliação Econômica", "Sharpe da estratégia", 0.7,
  "Mestrado_PETR4/resultados_backtest_petr4.json", "sharpe_estrategia", 0.06),
 ("4 · Avaliação Econômica", "Sharpe do buy-and-hold", 0.2,
  "Mestrado_PETR4/resultados_backtest_petr4.json", "sharpe_buyhold", 0.06),
 ("4 · Avaliação Econômica", "trocas de posição", 181,
  "Mestrado_PETR4/resultados_backtest_petr4.json", "num_trocas_posicao", 0),
 ("4 · Avaliação Econômica", "pregões em posição comprada (%)", 50.0,
  "Mestrado_PETR4/resultados_backtest_petr4.json", "dias_comprado_pct", 3.0),

 # ── direção e significância (Cap. 4, tab:resultados_direcao) ─────────────
 ("4 · tab:resultados_direcao", "pregões de teste", 652,
  "Mestrado_PETR4/resultados_significancia_petr4.json", "n_teste", 0),
 ("4 · tab:resultados_direcao", "classe majoritária (%)", 53.14,
  "Mestrado_PETR4/resultados_significancia_petr4.json",
  "acc_classe_majoritaria", 0.01),
 ("4 · tab:resultados_direcao", "XGBoost Data Fusion (%)", 52.22,
  "Mestrado_PETR4/resultados_significancia_petr4.json",
  "acc_data_fusion", 0.01),
 ("4 · texto do binomial", "acertos da fusão", 340,
  "Mestrado_PETR4/resultados_significancia_petr4.json", "acertos_fusion", 0),
 ("4 · texto do binomial", "p do teste binomial", 0.24,
  "Mestrado_PETR4/resultados_significancia_petr4.json",
  "p_binomial_vs_50", 0.005),
 ("4 · texto do McNemar", "fusão acerta e preço erra", 52,
  "Mestrado_PETR4/resultados_significancia_petr4.json",
  "mcnemar_fusion_acerta_precos_erra", 0),

 # ── volatilidade quantílica (Cap. 4, tab:vol_quantilica) ─────────────────
 ("4 · tab:vol_quantilica", "MAE do HAR linear", 0.865,
  "Mestrado_PETR4/resultados_vol_quantilica_petr4.json", "MAE.B0_HAR", 0.001),
 ("4 · tab:vol_quantilica", "MAE quantílico c/ pesos", 0.761,
  "Mestrado_PETR4/resultados_vol_quantilica_petr4.json",
  "MAE.Q0_quantil_pesos", 0.001),
 ("4 · tab:vol_quantilica", "R2-OS quantílico pesos variáveis (%)", 10.9,
  "Mestrado_PETR4/resultados_vol_quantilica_petr4.json",
  "R2_OS_vs_B0_pct.Q0_quantil_pesos", 0.05),
 ("4 · tab:vol_quantilica", "R2-OS pesos iguais (%)", 3.8,
  "Mestrado_PETR4/resultados_vol_quantilica_petr4.json",
  "R2_OS_vs_B0_pct.Q1_pesos_iguais_sent", 0.05),

 # ── filtro de relevância (4k) ────────────────────────────────────────────
 ("4k · tab:recortes_ism", "|r| do recorte A (todas)", 0.1385,
  "Mestrado_PETR4/filtro_relevancia_ism.json",
  "variantes.A_todas.abs_r_vol_prox", 0.0001),
 ("4k · tab:recortes_ism", "|r| do recorte B (empresa+petróleo)", 0.1704,
  "Mestrado_PETR4/filtro_relevancia_ism.json",
  "variantes.B_cat1_cat2.abs_r_vol_prox", 0.0001),
 ("4k · texto", "ganho de B sobre A", 0.0319,
  "Mestrado_PETR4/filtro_relevancia_ism.json",
  "comparacoes.0.delta_abs_r", 0.0001),
 ("4k · tab:previsao_vol_ism", "EQM do HAR isolado", 0.16451,
  "Mestrado_PETR4/previsao_volatilidade_ism.json",
  "modelos.BASE (so HAR).eqm", 0.00002),
 ("4k · tab:previsao_vol_ism", "previsões fora da amostra", 795,
  "Mestrado_PETR4/previsao_volatilidade_ism.json", "n_teste", 0),
 ("4k · texto", "coeficiente do índice filtrado", -0.2924,
  "Mestrado_PETR4/previsao_volatilidade_ism.json",
  "coeficientes.ISM CAT1+CAT2.coeficiente", 0.0001),

 # ── auditoria notícia a notícia (4l) ─────────────────────────────────────
 ("4l · texto", "pregões do período", 1989,
  "Mestrado_PETR4/acertividade_noticia.json", "n_pregoes", 0),
 ("4l · tab:auditoria_matriz", "notícias do corpus", 205697,
  "Mestrado_PETR4/acertividade_noticia.json", "n_noticias", 0),
 ("4l · referência", "pregões de alta no período (%)", 52.78,
  "Mestrado_PETR4/acertividade_noticia.json", "base_alta_mercado", 0.01, 100),
 ("4l · texto", "pregões de maioria negativa", 1488,
  "Mestrado_PETR4/acertividade_noticia.json",
  "volatilidade_por_classe.contagem_pregoes_por_classe.Negative", 0),
 ("4l · texto", "Spearman confiança x acerto", -0.0346,
  "Mestrado_PETR4/acertividade_noticia.json",
  "tendencia_confianca.spearman_rho", 0.0001),
 ("4l · tab:auditoria_cauda", "razão entre medianas dos terços", 1.048,
  "Mestrado_PETR4/acertividade_noticia.json",
  "volatilidade_por_classe.contraste_tercos_ism.razao", 0.001),

 # ── ponderação por confiança (4n) ────────────────────────────────────────
 ("4n · texto", "escores abaixo do piso softmax", 397,
  "Mestrado_PETR4/ponderacao_confianca.json",
  "escala_confianca.abaixo_do_piso_softmax", 0),
 ("4n · texto", "correlação entre ponderada e pura", 0.9903,
  "Mestrado_PETR4/ponderacao_confianca.json", "correlacao_A_B", 0.0001),
 ("4n · tab:revisao_ponderacao", "pregões do recorte após 17h", 1906,
  "Mestrado_PETR4/ponderacao_confianca_apos17h.json", "n_pregoes", 0),
 ("4n · tab:revisao_ponderacao", "acurácia de teste da ponderada (%)", 50.31,
  "Mestrado_PETR4/ponderacao_confianca_apos17h.json",
  "direcao.A_ponderada_confianca.acuracia_teste", 0.02, 100),

 # ── adaptação de domínio (4i) ────────────────────────────────────────────
 ("4i · tab:resultado_adaptacao", "F1 da condição A (publicado)", 0.579,
  "Mestrado_PETR4/comparacao_adaptacao_dominio.json",
  "modelos.A.f1_macro", 0.0005),
 ("4i · tab:resultado_adaptacao", "F1 da condição C (controle)", 0.584,
  "Mestrado_PETR4/comparacao_adaptacao_dominio.json",
  "modelos.C.f1_macro", 0.0005),
 ("4i · tab:resultado_adaptacao", "efeito da adaptação (C-B) no F1", 0.056,
  "Mestrado_PETR4/comparacao_adaptacao_dominio.json",
  "testes.0.delta_f1", 0.001),
 ("4i · texto", "perplexidade do BERTimbau", 7.195,
  "Mestrado_PETR4/comparacao_adaptacao_dominio.json",
  "perplexidade.BERTimbau (cabeca MLM treinada)", 0.001),

 # ── macro x empresa (4o) ─────────────────────────────────────────────────
 ("4o · tab:macro_empresa", "Empresa, horizonte de 1 dia (%)", 1.03,
  "Mestrado_PETR4/macro_vs_empresa.json",
  "resultados.0.ganho_pct", 0.01),

 # ── retorno anormal (4r) ─────────────────────────────────────────────────
 ("4r · texto", "beta da PETR4", 1.37,
  "CVM/dados/retorno_anormal_e_painel.json", "betas.PETR4", 0.005),
 ("4r · texto", "observações do painel", 23010,
  "CVM/dados/retorno_anormal_e_painel.json", "n_painel", 0),

 # ── PETR4 em foco (4s) ───────────────────────────────────────────────────
 ("4s · tab:petr4_em_foco", "retorno do comprar e segurar (%)", 83.44,
  "CVM/dados/petr4_em_foco.json",
  "blocos.simulacao.petr4.buy_and_hold_pct", 0.01),
 ("4s · texto", "beta da PETR4 no painel", 1.366,
  "CVM/dados/petr4_em_foco.json", "nao_desagregavel.beta_petr4", 0.001),
]

def main():
    print(f"{'seção':<28} {'o que é':<42} {'texto':>12} {'dado':>12}  ")
    print("-" * 104)
    nao_achou, divergem, batem = [], [], []
    for item in CONFERIR:
        sec, oque, no_texto, arq, cam, tol = item[:6]
        escala = item[6] if len(item) > 6 else 1.0
        d = carrega(arq)
        if d is None:
            nao_achou.append((sec, oque, arq, "arquivo ausente"))
            continue
        try:
            real = pega(d, cam)
        except (KeyError, TypeError, ValueError, IndexError):
            real = None
        if real is None:
            nao_achou.append((sec, oque, arq, f"caminho ausente: {cam}"))
            continue
        real = float(real) * escala
        ok = abs(real - float(no_texto)) <= tol
        marca = "OK " if ok else "!! "
        print(f"{marca}{sec:<25} {oque:<42} {no_texto:>12} {real:>12}")
        (batem if ok else divergem).append((sec, oque, no_texto, real))

    print("-" * 104)
    print(f"conferem: {len(batem)}   DIVERGEM: {len(divergem)}   "
          f"nao localizados: {len(nao_achou)}")
    if divergem:
        print("\nDIVERGENCIAS:")
        for sec, oque, t, r in divergem:
            print(f"  {sec} | {oque}: texto={t}  dado={r}")
    if nao_achou:
        print("\nNAO LOCALIZADOS (conferir caminho no JSON):")
        for sec, oque, arq, motivo in nao_achou:
            print(f"  {sec} | {oque} | {arq} | {motivo}")


if __name__ == "__main__":
    main()
