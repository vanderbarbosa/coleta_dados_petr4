---
name: bonferroni-explicado
description: 20/11/2026 — ele leu a seção e não entendeu o Bonferroni; a explicação que funcionou é moeda com 20 pessoas + remédio de açúcar, e sobretudo mostrar que o limiar NÃO derruba tudo
metadata:
  type: feedback
---

**20/11/2026.** *"não entendi o Bonferroni, não entendi pra que serve (...) sou
completamente leigo e preciso de exemplos."* Ele já havia lido a seção 2.5 do
relatório e os dois slides. **A explicação anterior falhou** porque começava
pela aritmética (132 × 5% = 6,6) sem construir o problema antes.

**A sequência que funcionou, nesta ordem:**

1. **O que é o valor-p** — moeda honesta, 5 caras seguidas = 1 em 32 = p≈0,03.
   O limiar de 5% é uma aposta: aceito 1 erro em 20.
2. **O problema, com 20 pessoas** — peça a 20 pessoas que joguem a moeda 5
   vezes. Alguém VAI tirar 5 caras, e não tem poder nenhum: é a que teve sorte
   entre vinte.
3. **O segundo exemplo, o remédio** — laboratório testa pílula de açúcar em 20
   doenças; uma dá p<0,05; manchete "pílula cura insônia". Testaram vinte e
   publicaram a que deu sorte.
4. **A regra** — limiar = 0,05 ÷ nº de testes.
5. **Os três limiares da pesquisa** — 60 testes → 0,000833; 18 → 0,002778;
   132 → 0,000379.
6. **O que respondeu** — dos 60, 9 com p<0,05, ~3 esperados do nada, ZERO
   sobrevive. ABEV3 (p=0,0100) é **12×** fraco demais para o limiar de 60 e
   **26×** para o de 132.

**O PONTO QUE FALTAVA E É O MAIS IMPORTANTE: o limiar NÃO derruba tudo.** A
magnitude do Fato Relevante passa com p=1,2×10⁻⁵³ — **49 ordens de grandeza de
folga**, menos provável que ganhar a Mega-Sena **seis vezes seguidas** (cerca
de 5 milhões de vezes menos provável). Sem esse contraste, o Bonferroni parece
régua inventada para destruir resultados. Com ele: **mesmo critério, dois
destinos — quem decide é o dado, não o critério.**

**Lição geral, que vale além deste caso:** ao apresentar um critério que mata
um resultado, mostrar **na mesma tela** um resultado que ele poupa. Já estava
em [[seminario-novembro2026]] e eu não apliquei na primeira escrita da seção.

**Onde ficou:** relatório §2.5 reescrito em seis subseções; guia §3 idem; no
deck **dois slides viraram UM** (slide 10), porque ele tem só 20 minutos.
Relacionado: [[entregar-pouco-e-compreensivel]].
