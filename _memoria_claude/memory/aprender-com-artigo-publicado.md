---
name: aprender-com-artigo-publicado
description: Ideia do autor que mudou o método — ler um artigo publicado do evento antes de escrever, para aprender o esqueleto da casa
metadata:
  type: feedback
---

**Sugestão do autor em 09/12/2026**, e foi boa: *"para cada evento, buscar um
modelo de artigo publicado recentemente para que você possa aprender como o
evento funciona, como deve ser cada artigo, características e estruturas."*

**Funcionou no RANLP.** Li *Evaluating Large Language Models on Multiword
Expressions in Multilingual and Code-Switched Contexts* (Laureano De Leon et
al., RANLP 2025, pp. 644–653) e descobri convenções que eu não teria adotado
sozinho:

- Introdução com **subseção explícita "1.1 Contributions"**
- **Datasets** em seção própria, separada de **Experimental Setup**
- Results e Discussion **fundidos**, com subseção de análise de erro
- **Limitations SEM numeração**, depois da conclusão (convenção ACL)
- Primeira pessoa do plural **com parcimônia** — "we provide" 3×, "we show" 1×
  no artigo inteiro; nunca "In this paper"
- Resultado negativo enunciado direto no resumo: *"fail to outperform the
  baselines"*

**Como fazer:** o site do evento muitas vezes é JavaScript e não abre para
leitura automática. O caminho que funciona é a **ACL Anthology** para eventos
de PLN (`aclanthology.org/venues/<sigla>/`), que serve PDF legível. Baixar o
PDF e extrair com `pypdf` — o agente de fetch devolve binário, mas salva o
arquivo, e aí dá para ler.

**O que NÃO funcionou:** o site do ICDM caiu por DNS e o do SBSI é
renderizado em JavaScript — nos dois casos nada foi obtido, e isso foi
registrado como "não confirmado" em vez de suposto.

**Why:** escrever no esqueleto da casa aumenta a chance de aceite mais do que
qualquer polimento de prosa.

**How to apply:** repetir para todo veículo novo, ANTES de escrever.
Ver [[seis-artigos-por-pasta]].
