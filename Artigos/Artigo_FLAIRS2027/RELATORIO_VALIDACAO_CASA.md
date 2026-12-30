# Relatório de validação do artigo do FLAIRS-40

Gerado por `validar_em_casa.py` em 29/12/2026 20:03.

## 1  Arquivos abertos no Word

Nenhum. Pode gerar.

## 2  Os três JSONs de resultado

- `resultados_significancia_petr4.json`: presente
- `teto_do_classificador.json`: presente
- `resultados_vol_quantilica_petr4.json`: presente

## 3  Valores registrados contra os JSONs verdadeiros

| JSON | Chave | Registrado | Real | Situação |
|---|---|---|---|---|
| `resultados_significancia_petr4` | `n_teste` | 653 | 653 | ok |
| `resultados_significancia_petr4` | `classe_majoritaria` | 1 | 1 | ok |
| `resultados_significancia_petr4` | `acc_classe_majoritaria` | 53.14 | 53.14 | ok |
| `resultados_significancia_petr4` | `acc_apenas_precos` | 51.61 | 51.61 | ok |
| `resultados_significancia_petr4` | `acc_data_fusion` | 51.45 | 51.45 | ok |
| `resultados_significancia_petr4` | `acertos_fusion` | 336 | 336 | ok |
| `resultados_significancia_petr4` | `p_binomial_vs_50` | 0.2406 | 0.2406 | ok |
| `resultados_significancia_petr4` | `mcnemar_precos_acerta_fusion_erra` | 53 | 53 | ok |
| `resultados_significancia_petr4` | `mcnemar_fusion_acerta_precos_erra` | 52 | 52 | ok |
| `resultados_significancia_petr4` | `p_mcnemar_fusion_vs_precos` | 1.0 | 1.0 | ok |
| `teto_do_classificador` | `n` | 300 | 300 | ok |
| `teto_do_classificador` | `baseline_alta` | 0.528 | 0.528 | ok |
| `teto_do_classificador` | `direcao.Label_Sentimento.n_pregoes` | 183 | 183 | ok |
| `teto_do_classificador` | `direcao.Label_Sentimento.acertos` | 91 | 91 | ok |
| `teto_do_classificador` | `direcao.Label_Sentimento.taxa` | 0.4973 | 0.4973 | ok |
| `teto_do_classificador` | `direcao.Label_Sentimento.p_valor` | 1.0 | 1.0 | ok |
| `teto_do_classificador` | `direcao.Label_Sentimento.ic95[0]` | 0.4227 | 0.4227 | ok |
| `teto_do_classificador` | `direcao.Label_Sentimento.ic95[1]` | 0.572 | 0.572 | ok |
| `teto_do_classificador` | `direcao.humano.n_pregoes` | 165 | 165 | ok |
| `teto_do_classificador` | `direcao.humano.acertos` | 84 | 84 | ok |
| `teto_do_classificador` | `direcao.humano.taxa` | 0.5091 | 0.5091 | ok |
| `teto_do_classificador` | `direcao.humano.p_valor` | 0.8763 | 0.8763 | ok |
| `teto_do_classificador` | `direcao.humano.ic95[0]` | 0.4302 | 0.4302 | ok |
| `teto_do_classificador` | `direcao.humano.ic95[1]` | 0.5876 | 0.5876 | ok |
| `teto_do_classificador` | `ganho_direcao_pp` | 1.18 | 1.18 | ok |
| `teto_do_classificador` | `volatilidade.Label_Sentimento.razao` | 0.9651 | 0.9651 | ok |
| `teto_do_classificador` | `volatilidade.Label_Sentimento.p_valor` | 0.502 | 0.502 | ok |
| `teto_do_classificador` | `volatilidade.humano.razao` | 1.2049 | 1.2049 | ok |
| `teto_do_classificador` | `volatilidade.humano.p_valor` | 0.0984 | 0.0984 | ok |
| `resultados_vol_quantilica_petr4` | `n` | 1964 | 1964 | ok |
| `resultados_vol_quantilica_petr4` | `n_teste` | 491 | 491 | ok |
| `resultados_vol_quantilica_petr4` | `MAE.B0_HAR` | 0.8653 | 0.8653 | ok |
| `resultados_vol_quantilica_petr4` | `MAE.B1_HAR_sent` | 0.8965 | 0.8965 | ok |
| `resultados_vol_quantilica_petr4` | `MAE.Q0_quantil_pesos` | 0.7609 | 0.7609 | ok |
| `resultados_vol_quantilica_petr4` | `MAE.Q1_quantil_pesos_sent` | 0.7687 | 0.7687 | ok |
| `resultados_vol_quantilica_petr4` | `MAE.media_historica` | 1.2738 | 1.2738 | ok |
| `resultados_vol_quantilica_petr4` | `R2_OS_vs_B0_pct.B1_HAR_sent` | -4.12 | -4.12 | ok |
| `resultados_vol_quantilica_petr4` | `R2_OS_vs_B0_pct.Q0_quantil_pesos` | 10.92 | 10.92 | ok |
| `resultados_vol_quantilica_petr4` | `R2_OS_vs_B0_pct.Q1_quantil_pesos_sent` | 10.87 | 10.87 | ok |
| `resultados_vol_quantilica_petr4` | `R2_OS_vs_B0_pct.Q1_pesos_iguais_sent` | 3.76 | 3.76 | ok |
| `resultados_vol_quantilica_petr4` | `R2_OS_vs_media_hist_pct.B0_HAR` | 37.65 | 37.65 | ok |
| `resultados_vol_quantilica_petr4` | `ganho_sentimento_no_quantil_pct` | -0.05 | -0.05 | ok |

Todos os valores registrados conferem com os JSONs verdadeiros.

## 4  SVM e XGBoost: Cap. 4 da dissertação contra o CSV do script 04

| Modelo | Cap. 4 (acurácia; AUC) | CSV (acurácia; AUC) | Situação |
|---|---|---|---|
| SVM (Apenas Preços) | 51.91; 0.484 | 51.91; 0.4843 | ok |
| XGBoost (Apenas Preços) | 49.77; 0.501 | 49.77; 0.5014 | ok |
| SVM (Data Fusion — GARCH + NLP) | 51.91; 0.518 | 51.91; 0.5181 | ok |
| XGBoost (Data Fusion — GARCH + NLP) | 52.22; 0.514 | 52.22; 0.5139 | ok |

## 5  `base_master_petr4.csv` (só para registro)

2610 linhas, de 06/01/2016 a 29/06/2026. O comitê do artigo (1.964 = 1.986 − 22) é da base 2018–2025; se esta base for a de 2016–2026, é o esperado depois do script 04, e **não** se deve rodar o script 10 de novo.

## 6  Regeneração do artigo com os JSONs verdadeiros

Gerado sem erro: `ARTIGO_EN/PT.docx`, `overleaf_en/pt`, partes e zips.

## 7  O que mudou no texto do artigo

Nenhuma linha mudou: o artigo gerado com os valores registrados é idêntico ao gerado com os JSONs verdadeiros.

## 8  Regras do FLAIRS-40 no main.tex em inglês

- Resumo: 248 palavras (limite 250).
- Citações: 26 chaves, 0 fora do .bib.
- Anonimato, marcas de rascunho e citações: ok.

## Resultado

**CONFERIDO.** Os números do artigo são os dos resultados verdadeiros, e as regras do evento estão cumpridas. Pode enviar aos orientadores.
