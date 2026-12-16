---
name: entregas-por-parte-do-artigo
description: "Todo artigo entrega cada seção separada (pasta + docx + zip por idioma) além do arquivo unificado, e tudo se regenera a cada mudança"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 08181b53-ca1d-41ae-a256-cc9d79527860
  modified: 2026-12-12T14:41:47.688Z
---

Pedido do autor em 12/12/2026, a partir do que foi feito com o resumo do
artigo do FLAIRS: **cada parte do artigo tem de sair sozinha** — uma pasta
por seção, com o `.docx` do capítulo e um `.zip` de projeto Overleaf por
idioma — **e também continuar existindo no arquivo unificado**. Qualquer
alteração numa parte obriga a regenerar tudo.

Layout implementado em `Artigos/Artigo_FLAIRS2027/_gerar_artigo.py`:
`partes/NN_slug/` com `NN_slug_EN.docx`, `NN_slug_PT.docx`, `overleaf_en/`,
`overleaf_pt/` e os dois `.zip`, mais `partes/LEIA-ME.txt` de índice. O
resumo é a parte `00_resumo`.

**Why:** ele circula um capítulo por vez entre os orientadores, sem o
rascunho do resto ao redor, mas precisa do artigo inteiro num arquivo para
ler a costura. Os dois usos são reais e simultâneos.

**How to apply:** a quebra sai de `blocos_do_corpo()`, que corta o próprio
`corpo()` em cada `("secao", …)` — nunca manter texto de parte em separado,
que divergiria do artigo. Três detalhes que já custaram correção: cada parte
leva o resumo na frente para dar contexto; parte que ainda não cita ninguém
sai **sem** `\bibliography`, senão o bibtex falha no Overleaf; e `R.gerar`
aceita `nomes=` e não aborta mais quando o Word trava um `.docx` — avisa
`[TRAVADO NO WORD, nao gravado]` e segue. Vale para os sete artigos, via
`Artigos/_render_bilingue.py` e `Artigos/_render_latex.py`. Ver
[[artigos-bilingues-en-pt]] e [[entregas-docx-e-dois-idiomas]].
