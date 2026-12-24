"""Roda _gerar_artigo.py nesta maquina, onde faltam tres JSONs de resultado.

Os arquivos abaixo nao estao no git nem neste disco, e os scripts que os
gravam nao podem ser reexecutados aqui (faltam base_master_petr4.csv antigo,
noticias_com_sentimento.csv, base_financeira_petr4.csv e
conjunto_ouro_gabarito_modelo.csv):

    Mestrado_PETR4/resultados_significancia_petr4.json   (script 06)
    Mestrado_PETR4/teto_do_classificador.json             (testar_teto)
    Mestrado_PETR4/resultados_vol_quantilica_petr4.json   (script 10)

Este substituto entrega ao gerador os MESMOS nomes de chave que os scripts
gravam, com valores copiados de registros do repositorio -- nenhum inventado:

  SIG: PLANEJAMENTO.md sec. 5 (copiado do JSON em 10/12/2026); p da binomial
       conferido por scipy (336/653, unilateral = 0,2406).
  TET: PLANEJAMENTO.md sec. 5; acertos = taxa x n (91/183 e 84/165); p e IC
       da binomial recalculados por scipy a partir de k e n -- o humano
       reproduz o 0,876 registrado, o que valida o calculo.
  VOL: PLANEJAMENTO.md sec. 5; AUDITORIA_ABSTRACT.md (Q1 = 10,87); Tabela
       tab:vol_quantilica da dissertacao (4-resultados.tex). Q0 = 10,92 e
       Q1 = 10,87 sao coerentes com ganho_sentimento = -0,05%
       (1 - SSE_Q1/SSE_Q0), e os dois saem 10,9 com uma casa.

Quando os JSONs verdadeiros voltarem para Mestrado_PETR4/, o substituto deixa
de ser usado para eles automaticamente (o arquivo real tem precedencia).
"""
import json
import os
from pathlib import Path

A = Path(__file__).resolve().parent
DADOS = A.parents[1] / "Mestrado_PETR4"

SUBSTITUTO = {
    "resultados_significancia_petr4.json": {
        "n_teste": 653, "classe_majoritaria": 1, "acc_classe_majoritaria": 53.14,
        "acc_apenas_precos": 51.61, "acc_data_fusion": 51.45, "acertos_fusion": 336,
        "p_binomial_vs_50": 0.2406, "mcnemar_precos_acerta_fusion_erra": 53,
        "mcnemar_fusion_acerta_precos_erra": 52, "p_mcnemar_fusion_vs_precos": 1.0},
    "teto_do_classificador.json": {
        "n": 300, "baseline_alta": 0.528,
        "direcao": {
            "Label_Sentimento": {"n_pregoes": 183, "acertos": 91, "taxa": 0.4973,
                                 "p_valor": 1.0, "ic95": [0.4227, 0.572]},
            "humano": {"n_pregoes": 165, "acertos": 84, "taxa": 0.5091,
                       "p_valor": 0.8763, "ic95": [0.4302, 0.5876]}},
        "ganho_direcao_pp": 1.18,
        "volatilidade": {"Label_Sentimento": {"razao": 0.965, "p_valor": 0.502},
                         "humano": {"razao": 1.2049, "p_valor": 0.098}}},
    "resultados_vol_quantilica_petr4.json": {
        "n": 1964, "n_teste": 491,
        "MAE": {"B0_HAR": 0.8653, "B1_HAR_sent": 0.897, "Q0_quantil_pesos": 0.761,
                "Q1_quantil_pesos_sent": 0.769, "media_historica": 1.274},
        "R2_OS_vs_B0_pct": {"B1_HAR_sent": -4.12, "Q0_quantil_pesos": 10.92,
                            "Q1_quantil_pesos_sent": 10.87,
                            "Q1_pesos_iguais_sent": 3.76},
        "R2_OS_vs_media_hist_pct": {"B0_HAR": 37.65},
        "ganho_sentimento_no_quantil_pct": -0.05},
}
# so substitui o que de fato falta no disco
STUB = {k: v for k, v in SUBSTITUTO.items() if not (DADOS / k).exists()}
for k in STUB:
    print(f"[substituto] {k} ausente -- usando valores registrados no repositorio")

src = (A / "_gerar_artigo.py").read_text(encoding="utf-8")
velho = 'return json.loads((DADOS / nome).read_text(encoding="utf-8"))'
assert src.count(velho) == 1, "o leitor _j mudou; ajustar o substituto"
src = src.replace(velho, "return STUB[nome] if nome in STUB else " + velho[len("return "):])
os.chdir(A)
exec(compile(src, str(A / "_gerar_artigo.py"), "exec"),
     {"__name__": "__main__", "__file__": str(A / "_gerar_artigo.py"), "STUB": STUB})
