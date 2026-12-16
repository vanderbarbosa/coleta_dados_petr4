---
name: escopo-em-toda-tabela
description: "Regra fixada em 20/11/2026 — toda tabela, grafico e resultado tem de declarar a que papel ou papeis se refere"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e67d9568-f237-42a4-98cf-b2171797bb18
  modified: 2026-11-20T16:46:47.192Z
---

Em 20/11/2026 o Vanderlei apontou que as tabelas, graficos e resultados nao diziam de que papel
eram, e pediu que isso fosse corrigido em todos os documentos, na apresentacao e na dissertacao.

**Por que:** a pesquisa tem SEIS recortes amostrais convivendo nos mesmos documentos, e uma tabela
sem essa indicacao e lida como se fosse de todos. Os recortes:

| recorte | papeis | amostra |
|---|---|---|
| estudo de evento (modelo de mercado) | **54** companhias | 16.437 divulgacoes, sem recorte de horario |
| relogio da CVM / Artigo 1 | **56** companhias | 11.161 divulgacoes apos as 17h |
| coleta bruta da CVM | **56** companhias | 20.421 documentos |
| modelagem (classificadores) | **10** papeis | teste 23/05/2024 a 15/09/2026 |
| estudo de evento por papel | **9** papeis (ABEV3 fora, 22 FR < minimo 30) | janela [0,+1] |
| vespera, Granger, quantilica, corpus de imprensa | **so PETR4** | 2.309 pregoes |

**Como aplicar:** `seminario_novembro2026/_escopo.py` e a fonte unica dos textos de escopo,
derivados dos JSON. Os geradores importam dali e o parametro `esc` e **obrigatorio** em
`tab()`, `fig()`, `tabela()`, `aba()` e `add_tabela()` — passar `"META"` e a unica forma de
omitir, e declara de proposito que a tabela nao traz dado de papel (cronograma, glossario, lista
de abas). Nos graficos o escopo e estampado DENTRO do PNG por `salva()`, porque o mesmo arquivo
entra no .pptx e la o slide aparece sozinho na tela. Na dissertacao a frase vai no fim da
legenda, por `docs/geradores/marcar_escopo_nas_legendas.py`.

Para um deck ja editado a mao, que nao pode ser regerado, usar
`seminario_novembro2026/aplicar_escopo_em_deck_editado.py`, que casa por titulo, e idempotente e
faz copia de seguranca.

`seminario_novembro2026/conferir_escopo_e_janelas.py` confere tudo e sai com codigo 1 se algo
falhar. Ver [[janelas-do-estudo-de-evento]].
