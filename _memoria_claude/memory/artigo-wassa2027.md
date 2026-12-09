---
name: artigo-wassa2027
description: O artigo do mestrado vai para o WASSA 2027 (A4, Macau) — prazo 19/01/2027, aceite 10/02; o tema é a auditoria do FinBERT-PT-BR
metadata:
  type: project
---

**Decidido em 09/12/2026.** O artigo exigido para o título vai para o **WASSA
2027** — 16th Workshop on Computational Approaches to Subjectivity, Sentiment
and Social Media Analysis, no COLING, Macau, 09–14/05/2027. **Qualis A4.**

| | |
|---|---|
| submissão direta | **19/01/2027**, 23h59 AoE |
| notificação | **10/02/2027** — antes da defesa de março |
| versão final | 19/03/2027 |
| formato | long paper (até 8 págs), escrito em ~6 |
| submissão | OpenReview, grupo coling-iccl.org/COLING/2027/Workshop/WASSA |
| regras | double-blind, template ACL, **inglês obrigatório** |

**Tema escolhido: o 5** — auditoria do FinBERT-PT-BR contra pareceres
profissionais. Bate em 4 dos 17 tópicos do call, e o WASSA convida
explicitamente línguas de poucos recursos e trabalhos interdisciplinares.
O tema 4 foi preterido: num workshop de PLN seria lido como aplicação
financeira, com a parte linguística como insumo.

**O achado que vende o artigo:** a degradação sob mudança de gênero é
**assimétrica** — o modelo concorda com o analista em 63,0% das notícias
desfavoráveis e em só 24,2% das favoráveis. Kappa 0,0749, concordância 29,02%.
Não é ruído, é viés de polaridade.

**Why:** é o caminho mais curto até um aceite A4 antes da defesa, e o único da
lista com apresentação remota provável.

**How to apply:** arquivos em `Artigos/Artigo_WASSA2027/` (`_gerar_artigo.py`,
`_figuras.py`) e `Artigos/WASSA2027_Tema5_PLANO.docx`. **Todo número do artigo
é lido de `resultado.json` em tempo de geração** — depois da auditoria, rodar
`_figuras.py` e `_gerar_artigo.py` atualiza tudo sozinho.
Relacionado: [[auditoria-224-pareceres]], [[escolha-de-eventos-2027]].
