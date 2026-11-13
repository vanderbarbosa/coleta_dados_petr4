---
name: tres-propostas-de-artigo-nov2026
description: 13/11/2026 — três artigos redigidos em versão preliminar (PETR4×5 papéis, FR×Comunicado, o FinBERT acrescenta?). O tema 3 foi pedido como afirmação e os dados o refutam; e agora há SEIS artigos candidatos para uma defesa em março
metadata:
  type: project
---

**13/11/2026.** Os orientadores pediram um artigo para cada um de três temas,
para avaliarem o que vale publicar. Entregues em
`Artigos/propostas_novembro2026/` como artigos em versão preliminar — resumo,
seções, tabelas de resultado real, referências e apêndice com o estado do
material e as decisões pendentes.

| doc | tema | resposta medida |
|---|---|---|
| A | PETR4 × 5 papéis | dissociação se reproduz; **cauda heterogênea, PETR4 no extremo** |
| B | FR × Comunicado × notícia | distinção legal vale **na média**, falsa **na maioria dos casos** |
| C | o FinBERT melhora? | **não** — 40 McNemar, menor p = 0,0768 |

**ACHADO NOVO E O MAIS LIMPO DA PESQUISA, para o artigo C.** Os testes
**pareados de McNemar** já estavam em `comparativo_top10_acoes.json` e eu não
os havia agregado. São 40 (10 papéis × 2 modelos × 2 recortes de divulgação):

| | |
|---|---|
| menor valor-p dos 40 | **0,0768** |
| testes com p < 0,05 | **ZERO** (nem antes de Bonferroni) |
| mediana dos valores-p | 0,514 |
| acertos exclusivos COM sentimento | **2.144** |
| acertos exclusivos SÓ PREÇO | **2.131** |
| saldo | 13 em 4.275 discordâncias, **p = 0,854** |

**É o melhor enunciado do nulo que a pesquisa tem** — muito superior a
"melhorou em 5 de 10", porque o McNemar é pareado e descarta as concordâncias.
Usar este daqui em diante. Ver [[finbert-nao-acrescenta-nos-dois-times]], que
guarda a versão fraca.

**DOIS PROBLEMAS DO PEDIDO, que registrei nos documentos em vez de contornar:**

1. **O tema 3 foi enunciado como afirmação** ("usar FinBERT melhora o acerto") e
   os dados refutam. O artigo C está formulado como **pergunta**. Não escrever
   título afirmativo contrariado pelas próprias tabelas.
2. **O tema 2 depende da hora**, retirada de escopo no mesmo dia (ver
   [[seminario-novembro2026]]). Os números de volume e oscilação (+9,6%,
   +16,5%, +18,22%, +36,42%) saem de `_gerar_artigo1.py`, que **retém só
   documentos entregues às 17h ou depois** (linha 291). O corpo do artigo B foi
   reconstruído sobre o estudo de evento por **DATA**
   (`estudo_evento_resultado.json`, que não usa hora) e a evidência dependente
   da hora ficou isolada na seção 6, sinalizada. Terceira via registrada e
   **não executada**: recalcular volume e oscilação por data de evento.

**OBSERVAÇÃO QUE NÃO ESTAVA NO PEDIDO e é a mais importante:** agora existem
**seis** artigos candidatos — os três pré-existentes (1 relógio da CVM, escrito
mas sobre o tema fora de escopo; 2 auditoria do classificador; 3 armadilhas de
medição) mais estes três. Seis entre dez/2026 e fev/2027, em paralelo à redação
da dissertação, **não é factível**, e há sobreposição real (A e C reportam
direção e volatilidade por papel; A e B usam o estudo de evento; 3 e C tratam
de armadilhas). **Recomendei priorizar dois: C (desenho pareado, resultado
inequívoco, nulos são escassos) e B (avalia instrumento regulatório, interessa
além da computação).** O A é o mais fácil mas o que mais se sobrepõe ao Cap. 4,
e seu achado próprio cabe como seção do B.

**SALVAGUARDA DE CITAÇÃO IMPLEMENTADA.** `_art.py` guarda `CHAVES_OK`
(46 chaves conferidas contra o `references.bib`) e o método `cita()` **aborta**
se receber chave fora dela — testado com `mackinlay_event_1997`, que foi o erro
de [[retorno-anormal-e-inferencia-por-data]]. Validado também no sentido
inverso: nenhuma das 46 está ausente do bib.

**PENDÊNCIA:** o critério de **Bonferroni não tem chave no bib**. Os três
artigos o descrevem sem atribuição e os três apêndices registram a falta.
Acrescentar antes de submeter.

**How to apply:** nenhum número foi digitado nos geradores — todos leem os JSON
de `CVM/dados/`. Ao atualizar um resultado, regerar os três. Relacionado:
[[artigo-2-comparacao-por-papel]] (o A é o desenvolvimento daquela proposta),
[[artigo-1-relogio-da-cvm]], [[janela-de-teste-e-o-que-ela-limita]].
