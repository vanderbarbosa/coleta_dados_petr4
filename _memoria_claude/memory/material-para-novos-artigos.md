---
name: material-para-novos-artigos
description: três resultados fortes ficaram fora dos seis artigos; o teste de teto é o mais desperdiçado
metadata:
  type: project
---

Achado da revisão de 09/12/2026 (ver [[revisao-geral-dissertacao]]): os seis
artigos de [[seis-artigos-por-pasta]] deixaram três resultados fortes de fora,
e **todos os seis reportam resultados negativos**.

- **A1 · O teste de teto** — `Mestrado_PETR4/teto_do_classificador.json`.
  Trocar o rótulo do modelo pelo **rótulo humano** do conjunto-ouro não
  melhora a direção: 50,91% em 165 pregões contra base de alta de 52,8%
  (p=0,876); com o rótulo do modelo, 49,73% em 183. Responde a objeção óbvia a
  todos os outros artigos — *"e se o classificador fosse melhor?"* —, custa
  trocar uma coluna, e ninguém na área roda esse controle. **O mais
  desperdiçado dos três.**
- **A2 · A inversão de Bodilsen e Lunde (2025, JAE)** — subseção 4o. No JAE,
  macro ajuda e empresa não; aqui a empresa é o único recorte com ganho em
  todos os horizontes (+1,77% em 22 pregões) e o macro **degrada** com
  significância (p=0,0146 em 5 e p=0,0200 em 22). Publicável pelo diagnóstico:
  o "macro" deles é macroeconomia doméstica dos EUA, o nosso é geopolítica
  internacional (46.412 de 76.438 notícias), e a PETR4 é estatal. A metade da
  hipótese relativa ao horizonte confirma-se.
- **A3 · A combinação quantílica com pesos variáveis** — +10,9% de R²-OS sobre
  o HAR linear, MAE de 0,865 para 0,761; com pesos iguais o ganho cai a +3,8%.
  **É o único resultado positivo de método da pesquisa.** O ângulo honesto é o
  que a dissertação já adota: o ganho vem da metodologia quantílica, não do
  sentimento — logo é artigo de previsão de volatilidade, não de PLN.

Dois não viram artigo de propósito, por risco de salame:

- O colapso P₀→P₁ da 4l (ordenamento perfeito no pregão que reage, dissolvido
  no seguinte) **entra no RANLP**, que trata do mesmo nulo.
- "Os dois critérios não premiam o mesmo corte" da 4o (o recorte que maximiza
  associação não é o que maximiza previsão) entra como **quinta armadilha** no
  position paper do DATA, que hoje tem quatro.
