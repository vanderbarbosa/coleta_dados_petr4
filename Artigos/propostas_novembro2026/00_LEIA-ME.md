# Três propostas de artigo — novembro de 2026

Os três temas pedidos pelos orientadores, cada um redigido como artigo em
versão preliminar, para que eles avaliem **quais valem a pena publicar**.

| Arquivo | Tema | Resposta que os dados sustentam |
|---|---|---|
| `A_COMPARACAO_PETR4_E_CINCO_PAPEIS.docx` | 1 · PETR4 contra cinco ações | a dissociação se reproduz; **e a cauda é heterogênea, com a PETR4 no extremo** |
| `B_FATO_RELEVANTE_VOLATILIDADE_E_VOLUME.docx` | 2 · Fato Relevante × Comunicado × notícia | a distinção legal tem conteúdo **na média** e é **falsa na maioria dos casos** |
| `C_O_SENTIMENTO_ACRESCENTA_PODER_PREDITIVO.docx` | 3 · o FinBERT melhora o acerto? | **não** — 40 testes pareados, menor p = 0,0768 |

Geradores: `_art.py` (construtor e carga de dados), `gerar_artigo_A.py`,
`gerar_artigo_B.py`, `gerar_artigo_C.py`.

```
python gerar_artigo_A.py
python gerar_artigo_B.py
python gerar_artigo_C.py
```

## Regras que os três respeitam

**Nenhum número foi digitado à mão.** Todas as tabelas vêm dos JSON de
resultado em `CVM/dados/`. Trocar um resultado e regerar propaga a mudança.

**Nenhuma chave de citação foi inventada.** `_art.py` mantém a lista
`CHAVES_OK`, conferida contra o `references.bib` do projeto, e o método
`cita()` **aborta** se receber chave fora dela. Foi o erro cometido ao escrever
a seção 4r da dissertação (ver `_memoria_claude/memory/retorno-anormal-e-inferencia-por-data.md`).

**Falta uma referência:** o critério de Bonferroni **não está no bib**. Os três
artigos o descrevem sem atribuição, e os três apêndices registram a pendência.
Precisa ser acrescentado antes de submeter qualquer um deles.

## Três observações de orientação que os documentos registram

### 1 · O tema 3 foi enunciado como afirmação, e os dados refutam

O pedido dizia "USAR FINBERT MELHORA O ACERTO DA DIREÇÃO E VOLATILIDADE". Os
nossos resultados dizem o contrário. O artigo C está formulado como
**pergunta**, com a resposta medida. Sustentar o enunciado afirmativo seria
insustentável diante das próprias tabelas do artigo — é o tipo de contradição
que um parecerista encontra no primeiro exame.

E o resultado é mais forte na forma negativa do que seria na positiva: **40
testes pareados de McNemar, nenhum significativo a 5% nem antes de correção**,
e no agregado 2.144 contra 2.131 acertos exclusivos — 13 casos de diferença em
4.275 discordâncias, p = 0,854. Um empate medido em escala de milhares.

### 2 · O tema 2 depende da hora, que foi posta fora de escopo

Os números de volume e de oscilação (+9,6%, +16,5%, +18,22%, +36,42%) foram
calculados **somente sobre os documentos entregues após as 17h** — portanto
dependem da obtenção da hora, retirada do escopo em 13/11/2026.

O artigo B foi construído de modo a **não depender dela no corpo**: as seções
1 a 5 usam o estudo de evento por **data**, que não emprega hora, e sustentam o
achado central (FR 1,3253 × CM 1,1811, p = 4,4×10⁻¹⁰; mediana 0,9672 contra p99
de 7,7116). A evidência que depende da hora está isolada na **seção 6**, com
caixa de alerta.

**Decisão necessária:** sem a seção 6 o artigo perde a evidência de volume
negociado, que é parte do tema. Há uma terceira via — recalcular volume e
oscilação por **data** de evento — que é estatística descritiva sobre dado já
coletado, não modelagem nova, mas **não está executada**.

### 3 · Agora existem seis artigos candidatos, e a defesa é em março

Esta é a observação mais importante, e não estava no pedido.

| # | Artigo | Estado |
|---|---|---|
| 1 | O relógio da CVM | **escrito**, ~3.600 palavras — porém sobre o tema posto fora de escopo |
| 2 | Auditoria do classificador | material reunido, falta escrever |
| 3 | Armadilhas de medição | material reunido, falta escrever |
| A | PETR4 × cinco papéis | resultados medidos, 5 de 8 seções prontas |
| B | Fato Relevante × Comunicado | resultados medidos, 5 de 9 seções prontas |
| C | O sentimento acrescenta? | resultados medidos, 5 de 8 seções prontas |

Seis artigos entre dezembro e fevereiro, em paralelo à redação da dissertação,
**não é factível**. E há sobreposição real: A e C ambos reportam direção e
volatilidade papel a papel; A e B ambos usam o estudo de evento; 3 e C ambos
tratam de armadilhas de medição.

**Recomendação, para a decisão deles:** priorizar **dois**. O candidato mais
forte é o **C** — o desenho pareado isola a variável de interesse, o resultado
é inequívoco, e nulos bem construídos são escassos na área. O segundo é o **B**,
porque avalia empiricamente um instrumento regulatório e interessa a público de
finanças além do de computação. O **A** é o mais fácil de escrever, mas é o
que mais se sobrepõe ao Capítulo 4 da dissertação, e seu achado próprio — a
heterogeneidade da cauda — cabe como seção do próprio B.
