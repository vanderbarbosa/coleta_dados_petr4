# Três propostas de artigo — novembro de 2026

Os três temas pedidos pelos orientadores, cada um redigido como artigo em
versão preliminar, para que eles avaliem **quais valem a pena publicar**.

| Arquivo | Tema | Resposta que os dados sustentam |
|---|---|---|
| `A_COMPARACAO_PETR4_E_CINCO_PAPEIS.docx` | 1 · PETR4 contra cinco ações | a dissociação se reproduz; **e a cauda é heterogênea, com a PETR4 no extremo** |
| `B_FATO_RELEVANTE_VOLATILIDADE_E_VOLUME.docx` | 2 · Fato Relevante × Comunicado × notícia | distinção legal informativa sobre magnitude e volume, **silenciosa sobre direção**, e falsa em ~metade dos casos |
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

### 1 · O tema 3 era, de fato, uma pergunta — confirmado pelo orientando

O pedido dizia "USAR FINBERT MELHORA O ACERTO DA DIREÇÃO E VOLATILIDADE", e os
nossos resultados dizem o contrário. O artigo C está formulado como
**pergunta**, com a resposta medida. O orientando confirmou em 13/11/2026 que a
intenção era interrogativa.

E o resultado é mais forte na forma negativa do que seria na positiva: **40
testes pareados de McNemar, nenhum significativo a 5% nem antes de correção**,
e no agregado 2.144 contra 2.131 acertos exclusivos — 13 casos de diferença em
4.275 discordâncias, p = 0,854. Um empate medido em escala de milhares.

### 2 · O tema 2 trata do recorte após o fechamento — que é o desenho

**Decisão do orientando (13/11/2026):** "vamos tratar sempre das notícias e
comunicados disponibilizados depois do fechamento do pregão como estamos fazendo
desde o início da pesquisa."

O artigo B foi, por isso, **reestruturado**: o recorte após o fechamento passou
a ser apresentado como o **desenho** da pesquisa — com a sua justificativa de
identificação, que é afastar a ambiguidade de ordem temporal entre informação e
preço — e a evidência de volatilidade e volume entrou no **corpo**, não numa
seção pendente.

O artigo emprega **duas medidas, deliberadamente separadas**, porque não são
intercambiáveis:

| | medida | o que fornece |
|---|---|---|
| **M1** principal | razão do dia de reação sobre a média da semana anterior (−6 a −2) | volatilidade **e volume**, e as unidades de mercado |
| **M2** confirmação | \|AR\| ÷ (σ·√(2/π)), modelo de mercado, sem recorte horário | a cauda e o recorte por papel |

A convergência das duas é o argumento de robustez: diferem em normalização,
amostra e remoção do fator de mercado, e ambas ordenam Fato Relevante acima de
Comunicado.

**O que permanece fora: o método de recuperação da hora.** O artigo *afirma* o
recorte; não descreve *como* a hora foi determinada.

**E aqui há uma decisão que o apêndice do artigo B registra em caixa de
alerta:** para apresentar ao programa, a omissão é inconsequente. **Para
submeter a avaliação por pares, não** — a descrição é a condição de
replicabilidade do recorte, e um parecerista a cobrará na primeira leitura. Três
saídas: descrever o procedimento numa subseção de dados; remeter a trabalho
anterior que o descreva; ou reformular sobre a amostra por data, abandonando a
evidência de volume, que é parte do tema.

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
