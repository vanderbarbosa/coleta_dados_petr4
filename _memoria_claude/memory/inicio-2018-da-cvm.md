---
name: inicio-2018-da-cvm
description: "Por que o corpus da CVM começa em 01/2018 — é decisão de desenho, não limite da fonte, e a cadeia que a justifica"
metadata:
  node_type: memory
  type: project
  originSessionId: e67d9568-f237-42a4-98cf-b2171797bb18
  modified: 2026-11-25T02:28:31.548Z
---

O corpus da CVM da pesquisa começa em **janeiro de 2018** por decisão de desenho
nossa, **não** por limite do portal. Verificado em 24/11/2026 baixando os
arquivos: `ipe_cia_aberta_2015/2016/2017.zip` existem em
`dados.cvm.gov.br/dados/CIA_ABERTA/DOC/IPE/DADOS/` com **colunas idênticas** às
de 2018, `Protocolo_Entrega` preenchido em 100% das linhas, e o endpoint
`rad.cvm.gov.br/ENETWeb/.../RetornarProtocoloPDF` devolve recibo PDF válido para
documentos de 2016 e 2017 (a Petrobras tem 69 Fatos Relevantes em 2016 e 65 em
2017).

A cadeia que justifica o corte, e é a resposta a dar à banca:

1. `CVM/01_coletar_ipe.py` tem `ANOS = range(2018, 2027)`.
2. O estudo de evento usa o modelo de mercado, com janela de estimação de −120 a
   −21 pregões.
3. `CVM/02_coletar_precos.py` e `06_coletar_ohlcv.py` começam em **01/06/2017**,
   com o comentário "folga antes de 2018 p/ janela de estimação".
4. O primeiro evento de `CVM/dados/_ar_por_evento.csv` é **02/01/2018** — nenhum
   evento é descartado por falta de janela.

Estender a 2016 exigiria recuar o OHLCV dos 57 papéis a meados de 2015 e colher
alguns milhares de recibos a mais (≈0,7 s cada).

**Como aplicar:** declarar sempre como *delimitação*, nunca como limitação da
fonte — dizer "o portal tem 2016 e 2017; o corte é nosso, e a razão é a janela
de estimação". Está no slide 19 e na lista de limitações do slide 49.
Relacionado: [[duas-bases-um-protocolo]], [[escopo-em-toda-tabela]].
