---
name: retorno-log-composto-errado
description: 30/10/2026 — ERRO MEU: a coluna Retorno do ohlcv_b3.csv é LOGARÍTMICA e dois scripts a compunham com prod(1+r); o comprar-e-segurar da PETR4 saía +71,0% em vez de +83,4%
metadata:
  type: project
---

**30/10/2026.** O orientando perguntou em quanto TEMPO a PETR4 rendeu os
"+71%" da tabela em reais. Ao derivar o período, o retorno por preço
(R$ 27,49 → R$ 50,43 = **+83,4%**) não fechou com os +71,0% da simulação.
A divergência era um **erro meu de composição**.

**A causa.** `CVM/06_coletar_ohlcv.py:98` grava
`Retorno = np.log(Fechamento / Fech_ant)` — retorno **logarítmico**. Retorno
log **soma**, não multiplica. Dois scripts compunham com `prod(1+r)`:

| script | linha | efeito |
|---|---|---|
| `CVM/24_simulacao_reais_por_investidor.py` | `simula()` | **corrigido** para `exp(sum(ret*sinal))`, reexecutado |
| `src/modelagem/07_analises_finais_petr4.py` | backtest (B) | **corrigido** (`np.expm1`), **NÃO reexecutado** |

O viés é sempre **para baixo** e composto em 579 pregões: na PETR4,
+71,0% → **+83,4%** (+30,0% ao ano). Buy-and-hold passa a vencer em **7 de
10** papéis (antes 8–9). Nenhuma conclusão qualitativa mudou — os modelos
continuam perdendo do comprar-e-segurar — mas os números de todos os
documentos em reais estavam subestimados.

**PENDÊNCIA BLOQUEADA.** O script 07 alimenta
`4-resultados.tex:630`, que afirma **"+22,1% da estratégia contra +2,6% da
passiva, Sharpe 0,7 contra 0,2"**. Esses números saíram do código com o erro
e **precisam ser recalculados**. Não dá nesta máquina: 07 lê
`Mestrado_PETR4/base_master_petr4.csv`, que não existe aqui (mesmo motivo de
`19_fr_vs_todos_comunicados.py` nunca ter rodado). **Rodar na máquina que tem
o corpus e corrigir o parágrafo da dissertação antes da defesa.** O sentido do
ajuste é alta nas duas pontas; a razão entre elas é que importa e pode mudar.

**How to apply:** antes de compor qualquer retorno desta base, conferir se a
coluna é log ou simples. `Retorno` e `Log_Retorno_Pct` são **log**. Para
capital: `exp(soma)` ou converter com `expm1` antes de `cumprod`. Para
direção e sinal, log e simples são equivalentes (mesmo sinal), então
[[retorno-anormal-e-inferencia-por-data]] e os experimentos de acurácia não
são afetados.
