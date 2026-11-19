---
name: objetivo-e-o-ativo-nao-o-indice
description: 19/11/2026 — CORREÇÃO DO ORIENTANDO: prever o índice NUNCA foi objetivo da pesquisa. Minha redação sobre o retorno anormal sugeria que era. O alvo sempre foi a direção do ATIVO; o anormal é refinamento de MEDIÇÃO, não mudança de objetivo
metadata:
  type: feedback
---

**19/11/2026.** Ele estudava a seção 2.3 do relatório pós-julho e corrigiu:
*"voce diz que estavamos tentar prever a direção da bolsa inteira, esse nunca
foi meu objetivo nem da pesquisa (...) deve ser retirado pois nunca tive esse
objetivo."*

**Ele está certo, e o erro era meu — de redação, não de experimento.**

**O que eu escrevia (errado):** "Pedir que ele preveja o movimento bruto é
pedir que ele preveja a bolsa inteira." Isso lê como se a pesquisa tivesse por
objetivo prever o índice. Nunca teve.

**O que é tecnicamente verdade:** o retorno de qualquer ação se decompõe em
parcela de mercado (β·R_m) e parcela idiossincrática. Na PETR4 o β é 1,37, e
cerca de metade da variação diária é movimento comum. Avaliando o acerto sobre
o retorno **bruto**, parte do acerto vem de movimento do índice, que nenhum
comunicado da empresa explicaria. **Isso é afirmação sobre a COMPOSIÇÃO DO
ALVO, não sobre o OBJETIVO DA PESQUISA.**

**O enquadramento correto, a usar daqui em diante:**

| | |
|---|---|
| objetivo | a direção da **PETR4** (do ativo) — sempre foi, não mudou |
| o que o retorno anormal muda | **a forma de medir o acerto**, não a pergunta |
| por que foi feito | o estudo de evento já descontava o índice e os modelos não: **as duas metades da pesquisa mediam coisas diferentes** |
| resultado **principal** | direção sobre o **retorno BRUTO** — é o objetivo declarado |
| retorno anormal | **análise de diagnóstico**, que explica parte dos nulos; não substitui o alvo |

**Onde estava e foi corrigido** (`gerar_relatorio.py` §2.3 e §3.5 e §4.9,
`gerar_apresentacao.py`, `gerar_apresentacao_novidades.py`,
`gerar_apresentacao_estrutura_julho.py`, `_gerar_guia.py` §4.4,
`_gerar_nota_orientadores.py`). Título da seção passou de "O alvo mudou:
retorno anormal" para **"A medição do alvo: também sobre o retorno anormal"**,
em todos os lugares.

**A DISSERTAÇÃO ESTAVA LIMPA — conferido.** O objetivo geral
(`1-introducao.tex:44`) diz "previsão da direção do preço e da volatilidade do
**ativo PETR4**". E `4r-retorno-anormal.tex` fala em "retorno cuja metade é
movimento de mercado (...) componente que o sentimento de uma empresa
específica não tem como explicar" — afirmação sobre a composição do alvo, e
correta. **Nada a retirar da dissertação.**

**How to apply:** nunca descrever o retorno anormal como "deixar de prever a
bolsa". Descrever como **alinhar a medição do acerto entre as duas metades da
pesquisa**. E sempre abrir a explicação declarando o que NÃO mudou — o
objetivo — antes de explicar o que mudou. Relacionado:
[[retorno-anormal-e-inferencia-por-data]], [[seminario-novembro2026]],
[[entregar-pouco-e-compreensivel]].
