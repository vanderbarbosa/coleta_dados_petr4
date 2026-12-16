---
name: janelas-do-estudo-de-evento
description: "Por que o estudo de evento usa quatro janelas ([0], [0,+1], [-1,+1], [0,+5]) e a decomposicao dia-a-dia da razao de magnitude"
metadata:
  node_type: memory
  type: project
  originSessionId: e67d9568-f237-42a4-98cf-b2171797bb18
  modified: 2026-11-20T16:09:22.929Z
---

`CVM/03_estudo_de_evento.py` roda quatro janelas (`JANELAS` na linha 41): `[0]`, `[0,+1]`
(principal), `[-1,+1]` e `[0,+5]`. Janela de estimacao do modelo de mercado: −120 a −21 pregoes,
minimo 60 observacoes. Cada janela responde a uma pergunta diferente — `[0]` reacao imediata,
`[0,+1]` absorve a incerteza da hora da divulgacao, `[-1,+1]` testa vazamento/antecipacao,
`[0,+5]` testa persistencia (drift). Juntas, servem de teste de robustez: a conclusao
"magnitude sim, direcao nao" vale nas quatro, o que derruba a critica de janela escolhida a dedo.

Diferenca de leitura das duas colunas: **CAR e soma** (acumula com a janela), **razao de
magnitude e media POR DIA** (`np.abs(ar).mean()`), logo e comparavel entre janelas e se DILUI
quando a janela estica.

Decomposicao dia-a-dia, calculada da subamostra comum de `CVM/dados/_ar_por_evento.csv`
(4.465 FR / 11.942 CM, todas as quatro janelas presentes):

| dia | Fato Relevante | Comunicado ao Mercado |
|---|---|---|
| −1 | 1,0519 | 1,1357 |
| 0 | 1,2870 | 1,2130 |
| +1 | **1,3648** | 1,1495 |
| +2 a +5 (media) | 1,0511 | 1,0216 |

Isso bate com o resultado ja publicado do Artigo 1 (`numeros_artigo1.json`,
`horario/janela`): D0 = 1,2862 e D+1 = 1,3644. O pico em +1 no Fato Relevante vem da hora de
entrega: apos o fechamento D+1 domina (1,4187 contra 1,0921, p = 2,0×10⁻¹⁷); antes da abertura
D0 domina (1,6397 contra 1,1801). Ver [[relogio-da-cvm]].

Cuidado ao citar `[-1,+1]` como teste de vazamento: `searchsorted(side="left")` mapeia a entrega
para o pregao do proprio dia, entao num documento entregue apos as 17h o dia 0 ja e um dia
ANTERIOR a noticia. Em `[-1,+1]` do FR entram portanto dois dias pre-noticia — e a razao cai de
1,3253 para 1,2343, consistente com vespera normal, nao com antecipacao.

Os tres valores-p de direcao do Comunicado ao Mercado abaixo de 0,05 (`[0]` 0,027, `[0,+1]`
0,016, `[0,+5]` 0,047) nao sobrevivem a Bonferroni dos 8 testes da propria tabela
(0,05/8 = 0,00625), e o efeito e menor que 0,13 ponto percentual. Ver [[bonferroni-explicado]].

A tabela vive em `seminario_novembro2026/03_RELATORIO_DETALHADO_POS_JULHO.docx` como **Tabela 10**
(secao 4.1), nao Tabela 7 — no Artigo B ela aparece partida em Tabela 6 (magnitude) e Tabela 8
(CAR).
