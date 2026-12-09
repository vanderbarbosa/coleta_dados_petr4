---
name: armadilhas-numeros-medidos
description: O artigo das armadilhas citava 98,8% e 28,8% sem fonte, e confundia o piso da razão com a composição; os quatro números foram medidos e os fatores mudaram
metadata:
  type: project
---

**Em 09/12/2026, ao converter o artigo do DATA position paper para bilíngue,
dois defeitos apareceram.** Ambos corrigidos.

**Defeito 1 — número sem fonte.** O rascunho afirmava que a regra ingênua
previa a mesma classe em "98,8%" dos pregões e que "28,8%" dos eventos eram
agrupados. **Nenhum dos dois saía de arquivo algum** — estavam digitados no
texto, contra a regra 1 do `CLAUDE.md`. Foram medidos em
`Artigo_DATA2027_Armadilhas/codigo/armadilhas_2_e_4.py`, que grava
`dados/armadilhas_2_e_4.json`.

**Defeito 2 — atribuição trocada.** As armadilhas 1 (piso da razão) e 3
(composição) estavam usando **a mesma correção** aplicada a medidas
diferentes. São correções distintas, de arquivos distintos:

| armadilha | ingênuo | correto | fator | arquivo |
|---|---|---|---|---|
| 1 · piso, volatilidade | +13,0% | +9,6% | ×1,36 | `numeros_artigo1.json` |
| 1 · piso, volume | +23,5% | +16,5% | ×1,42 | `numeros_artigo1.json` |
| 3 · composição, volume | +71,8% | +16,5% | **×4,35** | `composicao_vs_efeito.json` |
| 3 · composição, volatilidade | +10,9% | +9,6% | ×1,14 | `composicao_vs_efeito.json` |

**O que mudou de substância.** A armadilha 2 é a mais instrutiva depois da
medição: o desbalanceamento entre positivo e negativo é **brando** (razão
1,25, não 3,5). A degeneração vem da terceira classe — **16.182 de 20.421
documentos são neutros**, então o contraste é exatamente zero em **76,8%**
dos papel-pregões, e a regra emite a mesma classe em **90,1%** deles. E a
correção óbvia (comparar com a mediana recente em vez de com zero) **não
funciona**, porque a mediana recente também é zero; o que funciona é
restringir aos 23,2% de pregões com tom.

Armadilha 4: **17,8% dos papel-pregões** agrupados, mas **34,1% dos
documentos** — fator de ×1,9 entre as duas formas de reportar o mesmo fato.

**Why:** a regra 1 do projeto não admite número sem arquivo, e a regra 5 pede
que o achado desfavorável apareça. Os fatores novos são menores que os que o
rascunho prometia, e o texto agora diz isso em vez de escondê-lo.

**How to apply:** a mesma auditoria rodou nos outros cinco geradores e não
achou nada — só número de página de referência e o limiar nominal de 0,05.
Ver [[seis-artigos-por-pasta]], [[artigos-bilingues-en-pt]].
