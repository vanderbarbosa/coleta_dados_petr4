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

**DOIS PROBLEMAS DO PEDIDO, levantados por mim e RESOLVIDOS pelo orientando no
mesmo dia:**

1. **O tema 3 foi enunciado como afirmação** ("usar FinBERT melhora o acerto") e
   os dados refutam. Escrevi como **pergunta**; ele confirmou que a intenção era
   interrogativa. Não escrever título afirmativo contrariado pelas tabelas.
2. **O tema 2 e a hora.** Ele decidiu: *"vamos tratar sempre das notícias e
   comunicados disponibilizados depois do fechamento do pregão como estamos
   fazendo desde o início da pesquisa."* **O recorte após o fechamento é o
   DESENHO, não um complemento** — a sua justificativa é de identificação
   (afasta a ambiguidade de ordem temporal entre informação e preço). O artigo B
   foi **reestruturado**: a evidência de volatilidade e volume entrou no corpo e
   a seção pendente foi eliminada. **O que fica fora é só o MÉTODO de
   recuperação da hora** — o artigo afirma o recorte, não descreve como a hora
   foi obtida.

**DUAS MEDIDAS NO ARTIGO B, nunca intercambiáveis — conferi no código antes de
escrever:**

| | medida | fonte | fornece |
|---|---|---|---|
| **M1** principal | razão do dia de reação ÷ média da semana anterior (−6 a −2) | `numeros_artigo1.json`, recorte após 17h | volatilidade **e volume**, e unidades de mercado |
| **M2** confirmação | \|AR\| ÷ (σ·√(2/π)), modelo de mercado, **sem** recorte horário | `estudo_evento_resultado.json` | a cauda e o recorte por papel |

A convergência é o argumento de robustez (diferem em normalização, amostra e
remoção do fator de mercado, e ambas ordenam FR acima de CM). **Nunca somar nem
comparar número de M1 com número de M2** — M1 dá FR mediana 1,065 e 51,9% sem
movimento; M2 dá mediana 0,9672 e p99 7,7116. São quantidades diferentes.

**ALERTA REGISTRADO NO APÊNDICE DO ARTIGO B, e é a ponderação que importa:**
para **apresentar ao programa** a omissão do método da hora é inconsequente;
para **submeter a avaliação por pares, não** — a descrição é a condição de
replicabilidade do recorte e um parecerista a cobrará na primeira leitura. Três
saídas registradas: descrever numa subseção de dados; remeter a trabalho
anterior; ou reformular sobre a amostra por data, abandonando a evidência de
volume, que é parte do tema.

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
