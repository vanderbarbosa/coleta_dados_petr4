---
name: destaque-da-petr4
description: "Regra de 20/11/2026 — toda tabela agregada tambem mostra o valor da PETR4, com as tres condicoes de rigor que acompanham o destaque"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e67d9568-f237-42a4-98cf-b2171797bb18
  modified: 2026-11-20T17:54:42.324Z
---

Em 20/11/2026 o Vanderlei pediu que, nas tabelas e graficos de resultado agregado, o valor da
**PETR4** aparecesse tambem em destaque, por ser o papel central da pesquisa. O exemplo que ele
deu foi a tabela do efeito do FinBERT, que mostrava so a media dos dez papeis.

**O pedido procede:** a dissertacao se chama "...na Previsao de Direcao e Volatilidade do Ativo
PETR4". Uma tabela cujo unico numero e a media de dez papeis deixa o ativo do titulo invisivel, e
e a primeira pergunta que um arguidor faz.

**As tres condicoes que acompanham o destaque — nao sao opcionais:**

1. **Nao e escolha a posteriori.** A PETR4 e o objeto declarado no titulo, fixado antes de
   qualquer apuracao. Destacar o papel que desse o melhor numero seria garimpo; destacar o papel
   do titulo nao e. Essa declaracao vai ESCRITA nos documentos, nao fica no entendimento tacito.
2. **Cada destaque vem com o seu adversario e a sua margem.** A majoritaria da PETR4 e 53,20%,
   diferente da dos outros papeis, e a margem de um unico papel e **±4,07 pontos** em todos os
   pregoes e **±7,63** nos dias com divulgacao. Sem esses dois numeros, o destaque convida a ler
   como achado o que e ruido.
3. **O destaque nao pode melhorar o resultado.** Na maior parte dos blocos o numero da PETR4 e
   nulo ou pior que o agregado — e para aparecer assim.

**O que a PETR4 diz, bloco a bloco** (de `CVM/dados/petr4_em_foco.json`, via
`CVM/34_petr4_em_foco.py`): confirma o agregado em **6 dos 7 blocos**. Diverge num so, e e o mais
importante: tem a **menor mediana (0,860** contra 0,9672) e a **maior cauda (10,11** contra
7,7116) — o Fato Relevante tipico da PETR4 move MENOS que um dia comum. Isso ajuda a explicar por
que a previsao diaria fracassou nela de forma tao limpa, e e ressalva de validade externa a
declarar por iniciativa propria. O melhor resultado do papel e a volatilidade: R²-OS de 87,73%.

**O caso do FinBERT, que foi o exemplo do pedido:** na PETR4 o efeito e **+0,35 pp no SVM e
−0,17 pp no XGBoost** — o sinal se inverte no mesmo papel, com os mesmos dados, variando so o
classificador. Isso por si caracteriza ruido, e ambos sao uma ordem de grandeza menores que a
margem.

**O que NAO e desagregavel:** o painel de retorno anormal treina um modelo unico sobre os dez
papeis empilhados. Nao existe "o numero da PETR4" ali — existe o beta, 1,366. Inventar uma
desagregacao seria erro, e o JSON declara isso.

**Onde esta:** secao 4.11 do relatorio + 6 caixas "PETR4, O ATIVO DA DISSERTACAO"; secao 5.11 do
guia; aba 13 da planilha; grafico `g11_petr4_em_foco.png`; dois slides nos quatro decks; secao
`4s-petr4-em-foco.tex` da dissertacao; secao 5.2.1 do Artigo C. Para um deck editado a mao, usar
`seminario_novembro2026/acrescentar_petr4_no_deck_editado.py`. Ver [[escopo-em-toda-tabela]].
