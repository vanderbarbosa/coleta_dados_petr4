---
name: regra-destaque-petr4-aplicada
description: No artigo do DATA a terceira condição do destaque da PETR4 foi testada de verdade — e o destaque NÃO melhora o resultado
metadata:
  type: feedback
---

O `CLAUDE.md` exige que toda tabela agregada mostre também a PETR4, com três
condições: não ser escolha a posteriori, vir com o adversário e a margem, e
**não poder melhorar o resultado**.

**No artigo do DATA 2027 a terceira condição foi posta à prova, e segurou.**
Seria conveniente dizer que a PETR4 tem a cauda mais extrema. **Não tem:** o
maior percentil 99 é da **BBDC4, 11,62 contra 10,11**. O que a PETR4 lidera é
a razão p99 ÷ mediana, com **11,76**, porque sua mediana é a mais baixa do
grupo.

O artigo diz isso em voz alta, na seção 4.3, sob o título *"A correction we owe
the reader"* — e explica por que a razão de concentração é a medida melhor
pelos seus méritos, e não por favorecer um papel.

**Why:** é o tipo de passagem que um arguidor procura. Tê-la escrita antes de
ser perguntado inverte o ônus.

**How to apply:** ao gerar qualquer tabela agregada nova, verificar se o
destaque da PETR4 melhora ou piora o número — e, se melhorar sem razão
independente, desconfiar da métrica escolhida.
Ver [[destaque-da-petr4]], [[tres-artigos-em-paralelo]].
