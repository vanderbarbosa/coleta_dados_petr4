---
name: duas-bases-um-protocolo
description: As duas bases de preço (2.612 e 2.314 pregões), o protocolo 60/15/25 idêntico nas duas, e as duas safras que convivem dentro do Capítulo 4
metadata:
  node_type: memory
  type: project
  originSessionId: e67d9568-f237-42a4-98cf-b2171797bb18
  modified: 2026-11-25T18:28:59.387Z
---

Convivem **duas bases de preço** na pesquisa, e elas precisam ser declaradas
juntas — senão um arguidor que cruze o slide de separação dos dados com as
tabelas de resultado encontra uma incoerência que, na verdade, só não estava
dita.

| Base | Papéis | Período | Pregões | Treino / Validação / Teste |
|---|---|---|---|---|
| Dissertação (imprensa) | PETR4 | 2016–2026 | 2.612 | 1.567 / 392 / 653 |
| Experimentos com a CVM | PETR4 + 9 | 01/06/2017–15/09/2026 | 2.314 | 1.388 / 347 / 579 |

O **protocolo é o mesmo nas duas**: corte cronológico 60/15/25, por truncamento
— `a = int(n·0,60)`, `b = int(n·0,75)`, exatamente como em
`CVM/22_comparativo_top10_acoes.py → corta()`. Aplicar isso a 2.612 dá
1.567/392/653, e **não** 1.566/391/653, que circulou nos slides até 11/2026.

Duas armadilhas associadas:

- `periodo_teste.json` diz 2.316 pregões para a PETR4, mas o modelo vê **2.314**
  (`comparativo_top10_acoes.json → PETR4 → n → total`): `painel_preco()` descarta
  linhas sem retorno ou sem volatilidade.
- O protocolo principal é a **divisão cronológica única**, não walk-forward. O
  walk-forward existe só como verificação de robustez (experimento E8 do
  Capítulo 4, 8 janelas, 52,40%). Chamar o trabalho de walk-forward promete o
  que ele não entrega.

E uma terceira, descoberta em 25/11/2026, que é sobre o TEXTO e não sobre o
código: **o Capítulo 4 da dissertação mistura duas safras**. A tabela de
direção já é da base de 2016–2026 (52,22% contra 53,14% de classe majoritária,
652 pregões de teste), mas a estatística descritiva, a Tabela do GARCH(1,1) e
as figuras de ROC e matriz de confusão continuam na safra anterior, de **1.986
pregões, 2018–2025**. Os sintomas visíveis: AUC 0,545 no texto da ROC contra
0,514 na tabela, e "271 acertos em 497 pregões" na matriz de confusão. E
`figuras/garch_clusters.png` e `garch_correlograma.png` são citadas por
`\includegraphics` e não existem no diretório.

**Como aplicar:** toda figura ou slide sobre separação dos dados mostra as duas
bases, com o protocolo idêntico declarado entre elas. E qualquer número do
Capítulo 4 precisa ter a safra conferida antes de ir para slide ou artigo — o
run vivo é `Mestrado_PETR4/modelo_meta.json` (treino 06/01/2016–22/04/2022,
teste 14/11/2023–29/06/2026).
Relacionado: [[inicio-2018-da-cvm]], [[escopo-em-toda-tabela]].
