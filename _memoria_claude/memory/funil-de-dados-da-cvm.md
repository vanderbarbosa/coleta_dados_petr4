---
name: funil-de-dados-da-cvm
description: 20/11/2026 — ERRO MEU: os documentos diziam "20.421 coletados, dos quais 3.292 FR e 7.869 CM" e a conta não fechava. São DUAS categorias apenas; o que varia entre etapas é quantos sobrevivem aos filtros
metadata:
  type: project
---

**20/11/2026.** O orientando conferiu e viu que **a conta não fechava**:
3.292 + 7.869 = 11.161, não 20.421. Ele perguntou o que era o restante.

**A causa era minha:** eu apresentava como UMA contagem o que são **etapas
distintas de um funil**. As categorias da CVM são **apenas duas** — Fato
Relevante e Comunicado ao Mercado. **Não existe terceira.** O que muda de uma
etapa para outra é quantos documentos sobrevivem aos filtros de desenho.

**O funil, apurado por `CVM/32_funil_de_dados.py` → `dados/funil_de_dados.json`:**

| etapa | total | FR | CM | exigência |
|---|---|---|---|---|
| 1 · coletados | **20.421** | **5.628** | **14.793** | nada |
| 2 · com hora oficial | 20.419 | 5.628 | 14.791 | recibo localizado |
| 3 · após o fechamento | 13.178 | 3.850 | 9.328 | entregue ≥17h |
| **4a · estudo por data** | **16.437** | 4.470 | 11.967 | preço utilizável, **sem** recorte de hora |
| **4b · recorte após o fechamento** | **11.161** | **3.292** | **7.869** | as duas exigências juntas |

5.628 + 14.793 = 20.421 ✓

**ARMADILHA A NÃO REPETIR: 4a e 4b são AMOSTRAS DE ANÁLISE distintas, não
etapas sucessivas.** A 4a não aplica recorte de horário; a 4b aplica. Por isso
a 4a tem MAIS eventos que a 4b, o que parece contraditório numa leitura de
funil linear. **Ao citar uma contagem, dizer sempre de que etapa ela é.**

Distribuição por horário de entrega (sobre os 20.419 com hora): antes da
abertura 4.878 · pregão aberto 2.363 · **após o fechamento 13.178**.

**Corrigido em:** `gerar_relatorio.py` (§3.1 ganhou a tabela do funil e uma
caixa declarando o erro anterior), `gerar_apresentacao_estrutura_julho.py`
(slide 14), `_gerar_guia.py`, `gerar_apresentacao.py`,
`_gerar_nota_orientadores.py` e `_gerar_planilha.py` (aba 1).

**How to apply:** nunca citar FR/CM sem dizer a etapa. E ao escrever qualquer
contagem derivada de filtro, **conferir se as partes somam o todo** antes de
publicar — foi a verificação que faltou.
