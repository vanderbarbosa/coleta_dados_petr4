# Pedaço 2 — Abstract e Introduction (revisão de 11/12/2026)

**Onde está o texto:** em `ARTIGO_PT.docx` (para ler) e `ARTIGO_EN.docx` (o que
será submetido). Este documento **não repete o texto do artigo** — explica o que
mudou e por quê. A razão é prática: na primeira versão eu copiei os parágrafos
para cá, e os números das duas cópias divergiram em dois dias. Agora há uma
fonte só.

**Tamanho medido:** Abstract 220 palavras; Introduction 976 palavras, o que dá
0,98 de página em duas colunas.

---

## 1  As suas três objeções, e o que fiz com cada uma

### Objeção 1 — "o começo não contextualiza"

Você pediu para começar pelo mercado: a imprevisibilidade da direção e da
volatilidade, o fato de que a notícia move preço e volatilidade, e a
importância de usar IA para ler o sentimento junto com o preço histórico.

O artigo agora abre exatamente assim, e com uma distinção que dá estrutura ao
resto: **são duas perguntas, não uma feita duas vezes.** A direcional decide
manter ou vender; a de magnitude decide o tamanho da posição, o preço das opções
e o capital que a mesa reserva. Essa separação, posta no primeiro parágrafo, é o
que torna legítimo o desfecho do artigo — falhamos numa e ganhamos na outra, e
isso não é meia vitória: são duas perguntas diferentes.

### Objeção 2 — "quem relata? está afirmativo e superlativo"

Você estava certo, e o problema era pior do que parecia. A frase antiga dizia
que o ganho do sentimento "raramente sobrevive à replicação fora da amostra".
Isso é uma afirmação sobre a literatura inteira, que **eu não tinha como
sustentar com nenhum arquivo** — ou seja, violava a primeira regra do projeto.

Três mudanças:

1. **Nenhuma generalização.** Saiu o "relata-se amplamente". Cada número alto
   agora tem nome, ano e referência: Bollen, Mao e Zeng (2011) relatou 86,7%;
   Schumaker e Chen (2009) relatou 71,18%; Masterson e Marpaung (2025), deste
   mesmo evento, melhorou precisão e F1. Eu descrevo o que cada um relatou, e
   não o que "a área" faz.
2. **A crítica virou declaração do nosso próprio padrão.** Antes eu dizia que os
   trabalhos usam 50% como referência, o que soa como acusação a quem está
   citado no parágrafo acima — e talvez entre os revisores. Agora a frase é
   sobre nós: *nosso próprio ponto de referência é mais severo que 50%*, e segue
   o número da nossa janela de teste, 53,14%. Mesma força argumentativa, zero
   atrito.
3. **O fecho do parágrafo é pergunta, não veredito:** se a construção se
   transfere é pergunta distinta de se funcionou ali — e a eficiência de mercado
   é razão suficiente para fazê-la.

Para que o nome de um autor citado nunca saia errado, criei uma marcação que lê
o nome **do próprio `.bib`**: eu escrevo a chave, e o gerador escreve "Bollen,
Mao e Zeng (2011)". Não há nome de autor digitado à mão no artigo.

### Objeção 3 — a CVM ficou de fora, e ela é o rótulo mais forte

Esta objeção mudou o artigo de verdade. Você está certo, e a razão é mais forte
do que você formulou. É o assunto da seção seguinte, porque passou a ser o
coração do artigo.

---

## 2  Por que o rótulo da companhia é o argumento decisivo

O artigo propõe um **teste de teto do rótulo**: congelar a pipeline e trocar só
a coluna de sentimento, para ver se o limite está no modelo ou no alvo. Um
revisor atento tem uma objeção pronta a isso:

> "Você trocou o rótulo do modelo pelo seu próprio rótulo manual. Mas o seu
> rótulo manual também é um julgamento subjetivo. Você não provou nada sobre o
> alvo — provou só que dois julgamentos subjetivos falham igual."

**O rótulo da CVM destrói essa objeção.** E o motivo não é opinião minha: fui
conferir na norma e confirmei na fonte primária, o texto consolidado da própria
CVM.

| | O que a norma diz | Onde |
|---|---|---|
| O que é fato relevante | ato ou fato que "possa influir de modo ponderável" na **cotação** dos papéis, ou na decisão do investidor de comprar, vender ou manter | Res. CVM 44, art. 2º |
| Quem decide e protocola | o **Diretor de Relações com Investidores**, sob dever legal: "cumpre ao Diretor de Relações com Investidores enviar à CVM" | art. 3º |
| A norma que substituiu | Instrução CVM 358, de 03/01/2002 | art. 24, I |
| "Comunicado ao Mercado" | **o termo não aparece na norma** | conferido no texto inteiro |

Três consequências, e cada uma vale uma frase do artigo:

**Primeira: a companhia declara, por obrigação legal, que aquela notícia vai
mover o preço dela.** Não é um proxy de materialidade; é uma declaração de
materialidade, feita por quem tem mais informação sobre o fato do que qualquer
pesquisador ou modelo jamais terá — e feita antes deste estudo, sem
conhecimento dele.

**Segunda: a declaração acerta o quanto e erra o para que lado.** Nas 16.437
divulgações, o retorno anormal médio no dia é indistinguível de zero (p = 0,91
nos Fatos Relevantes), enquanto o retorno absoluto no dia da divulgação e no
seguinte sobe por um fator de 1,33, com p abaixo de 10⁻⁵². **A tese do artigo
passa a ser dita pelo próprio regulador:** a companhia avisa que vem
movimento, está certa sobre o tamanho e silenciosa sobre a direção.

**Terceira: as duas categorias são assimétricas em direito.** O Fato Relevante é
definido pela norma; o Comunicado ao Mercado é o canal residual, para o que a
companhia julga não relevante, e a norma **não o define**. Isso não é detalhe
burocrático: é o que transforma o par numa variável ordenada de materialidade
declarada, em vez de duas etiquetas quaisquer.

### O teste de teto agora tem três degraus

| Degrau | Quem atribui o rótulo | Independente do modelo? | Independente do pesquisador? |
|---|---|---|---|
| 1 | o transformer FinBERT-PT-BR | não — é o que está sob teste | não |
| 2 | anotação humana, conjunto-ouro de 300 itens | sim | **não** |
| 3 | **a companhia emissora**, no protocolo à CVM | sim | **sim** |

A direção falha nos três. A magnitude responde nos três. É essa escada que
sustenta a conclusão — **a capacidade do modelo não é a restrição que limita** —
e contra ela nenhum revisor pode dizer "um classificador melhor resolveria".

---

## 3  Uma citação que não veio do repositório

A Resolução CVM 44 é a única entrada do `.bib` deste artigo que **não** foi
copiada do `references.bib` do projeto. Eu a li na fonte primária e registrei no
comentário do `.bib` o que conferi, artigo por artigo, para você poder auditar.

Se preferir não citar norma em artigo de IA, a alternativa é descrever a
categoria sem citar — mas aí se perde a palavra "ponderável", que é justamente o
que faz a declaração ser sobre **preço**, e não sobre importância genérica.
Recomendo manter.

---

## 4  Duas consequências que você precisa decidir

### 4.1  O orçamento de páginas mudou

A introdução passou de 738 para 976 palavras, porque ganhou um parágrafo inteiro
sobre os três rótulos. Com seis páginas, isso obriga a rebalancear:

| Seção | Orçamento antigo | Proposto | Por quê |
|---|---|---|---|
| Introduction | 0,75 | **0,98** | os três rótulos e a norma |
| Related Work | 0,75 | **0,55** | a introdução já faz parte do trabalho dela |
| Data | 0,55 | **0,70** | agora são dois corpora |
| Method | 1,00 | 1,00 | |
| Results | 1,60 | 1,60 | |
| Discussion + Limitations | 0,60 | 0,60 | |
| Conclusion | 0,25 | 0,25 | |

Com o bloco de título, cabe em seis páginas — mas sem folga. Se apertar, o corte
sai do Related Work, não do teste de teto.

### 4.2  O risco de colisão com o artigo do DATA — leve isso aos orientadores

Isto é o que mais me preocupa, e é decisão deles, não minha.

O estudo de evento da CVM — as 16.437 divulgações, a razão de 1,33, a
dissociação entre magnitude e direção — **já é o artigo "Magnitude sem
direção", do DATA**. E o do RANLP usa o mesmo corpus para perguntar do
sentimento de divulgação. O FLAIRS proíbe submissão concorrente do mesmo
trabalho.

Minha leitura da separação, que precisa estar escrita no artigo e aprovada por
eles:

| Artigo | O que a CVM é ali |
|---|---|
| DATA | **o objeto** — o estudo de evento é o resultado |
| RANLP | **o corpus** — o sentimento da divulgação é a variável |
| **FLAIRS** | **o terceiro rótulo** — evidência sobre o teto, não um estudo de evento |

No FLAIRS eu cito o resultado da magnitude em duas frases e não reproduzo o
estudo de evento: nem as quatro janelas, nem os recortes por papel, nem a
comparação Fato Relevante × Comunicado ao Mercado. Acho a separação real. Mas
**três artigos sobre a mesma base é o tipo de coisa que um comitê de programa
nota**, e é melhor que os orientadores decidam antes do que depois.

---

## 5  O que já está medido e cabe nos Results

Nenhum experimento novo é necessário. Além do que já estava previsto, estes
números existem e são do seu repositório:

| Resultado | Valor | Arquivo |
|---|---|---|
| Fato Relevante + noite de muita notícia → dia extremo | 1,671× sobre a base de 9,37% (n = 300, p = 0,00015) | `CVM/dados/extremo_combinado.json` |
| Fato Relevante na PETR4, magnitude | razão 1,268 (p = 1,24×10⁻⁴, abaixo do limiar de Bonferroni de 0,002778) | `CVM/dados/petr4_em_foco.json` |
| Fato Relevante na PETR4, direção | não significativa (p = 0,0927) | idem |
| AUC do dia extremo: só mercado × mercado + texto | 0,794 × 0,786; o texto **não** acrescenta (ΔAUC −0,008, IC de 95% [−0,032; +0,015]) | `CVM/dados/diagnostico_ml.json` |

O último é desfavorável e **tem de entrar**. É ele que mantém o artigo honesto:
a notícia ajuda a localizar o dia excepcional quando combinada com a divulgação
oficial, mas não acrescenta poder preditivo sobre o que o mercado já diz
sozinho.

---

## 6  O que entra no pedaço 3

Related Work e Data, com:

- os dois corpora lado a lado, e o que cada um pode e não pode responder;
- a tabela que reconcilia as amostras de avaliação (653, 491 e 795 pregões), que
  é a lição aprendida da revisão da dissertação;
- as três referências do `.bib` que ainda não foram citadas e pertencem a essas
  seções: Parkinson (1980), Hansen e Lunde (2005) e Bodilsen e Lunde (2025).

---

## 7  Revisão de 22/12/2026 — por que a literatura tem números altos

Sua pergunta: *"nós usamos os encoders dessas pesquisas? Por que elas tiveram
acurácia tão superior?"* A resposta entrou na própria introdução, no parágrafo
que cita os três trabalhos, porque é ali que o leitor faz a mesma pergunta.

| Trabalho | Como leu o texto | O que previu | Fonte da ressalva |
|---|---|---|---|
| Bollen, Mao e Zeng (2011) | léxico, sem transformer | índice DJIA; 86,7% = 13 de 15 pregões; não confirmado fora da amostra por Lachanski e Pav (2017) | Cap. 4 da qualificação, `4-resultados.tex` |
| Schumaker e Chen (2009) | saco de palavras, sem transformer | preço 20 minutos após a notícia; melhor entre vários esquemas | idem |
| Masterson e Marpaung (2025) | VADER (léxico) | operações de set. a dez. de 2024; o modelo de 70% usa atributos não divulgados | `referencia/TradeWise ... .pdf` |

Nenhum dos três usou transformer. O que separa os números deles dos nossos é
alvo, horizonte e janela de teste. E o teste de teto mostra que nem um rótulo
perfeito (o seu) acerta a direção: trocar de encoder não resolveria.

**Quatro correções feitas na mesma revisão**, apontadas na conferência contra
os scripts:

1. "A pipeline é mantida fixa" era impreciso: o rótulo humano roda numa regra
   de decisão (`src/sentimento/testar_teto_do_classificador.py`), não no
   SVM/XGBoost, e a CVM num estudo de evento. Agora: "a pergunta é mantida
   fixa".
2. "Os mesmos rótulos deslocam a magnitude" era falso para o transformer
   (razão 0,965, p = 0,502). Agora a magnitude é dita em gradação: nada sob o
   transformer, marginal sob o humano (1,20, p = 0,098), forte sob a CVM
   (1,33, p < 10⁻⁵²). **Corrigido também no resumo.**
3. O retorno anormal nulo vale para o Fato Relevante (p = 0,91), não para o
   Comunicado ao Mercado (p = 0,027). O texto agora diz "fato relevante".
4. "Teste de significância em cada comparação" virou "cada comparação
   principal acompanhada do seu teste".

**Custo:** a introdução passou de ~910 para ~1.150 palavras. O corte sai dos
Trabalhos Relacionados, que não precisam mais discutir esses três trabalhos.

---

## 8  A sua revisão de 22/12/2026, e o que ajustei nela

Você reescreveu título, resumo e introdução em português. O texto entrou no
gerador como veio, a versão em inglês foi traduzida dele, e todos os números
continuam lidos dos JSON. Ajustei seis pontos, cada um por uma razão
verificável:

| # | Onde | O que estava | O que ficou | Por quê |
|---|---|---|---|---|
| 1 | último parágrafo | "a Seção 2 … a Seção 6" | as seções citadas pelo conteúdo, sem número | o FLAIRS exige seções **sem numeração** (`secnumdepth{0}`); "Seção 2" não existiria no PDF. E Discussão e Conclusão são duas seções, não uma |
| 2 | 5º parágrafo | "o volume de fatos relevantes de uma única empresa é restrito para inferência estatística" | "a mesma dissociação reaparece nos 537 fatos relevantes da própria PETR4" | a frase era desmentida pelos dados: só com a PETR4 a magnitude é significativa (1,268, p = 1,24×10⁻⁴) e a direção não (p = 0,093) — `CVM/dados/petr4_em_foco.json`. Atende também à regra do destaque da PETR4 |
| 3 | resumo | "(51,45% contra 53,14% …)" logo após "sob as três fontes" | "(com os rótulos do Transformer, 51,45% …)" | o número é só do primeiro degrau; o humano tem outra amostra (165 pregões) |
| 4 | 4º parágrafo | "a reação habitual na literatura" | "uma resposta" | afirmação sobre a literatura em bloco, sem fonte — a sua regra "quem relata?" |
| 5 | 5º parágrafo | "o anotador acadêmico não é um operador de mercado" | "… não é especialista em finanças" | o terceiro degrau é um executivo de finanças, não um operador: só responde à objeção se ela for sobre especialidade em finanças, que é a objeção dos professores |
| 6 | 3º parágrafo e 3ª contribuição | "a atributos históricos entre setembro e dezembro"; "acompanhada de seu teste … e de uma tabela" | "a atributos históricos de preço, em operações realizadas entre setembro e dezembro"; "…teste de significância, e uma tabela" | o período é o das operações do TradeWise, não dos atributos; e a tabela não acompanha cada comparação |

**Título em inglês** acompanhou o seu: *Direction Meets a Ceiling, Volatility
Reveals a Gain*.

**Resumo em inglês:** a tradução literal dava 253 palavras, acima do limite de
250. Tirei quatro expressões sem conteúdo próprio ("dimensions", "actually",
"financial", "in volatility forecasting"). O português, que não se submete,
ficou como você escreveu.

**Uma decisão sua que contraria o parecer do Prof. Emerson:** o resumo voltou
a ter a classe majoritária (53,14%) e o comparador de pesos iguais (3,8%), que
ele tinha pedido para tirar ("reduza a quantidade de dados"). Não mexi — é
escolha sua, mas vale avisá-lo.

---

## 9  24/12/2026 — o parágrafo dos números altos mudou de seção

A sua versão de Trabalhos relacionados trouxe Bollen, Schumaker e Masterson
para a subseção de previsão direcional. O parágrafo da introdução dizia a
mesma coisa quase com as mesmas palavras, e o artigo repetiria o texto duas
vezes. **O parágrafo foi movido inteiro para Trabalhos relacionados**, sem
mudança de conteúdo. A frase da hipótese de mercados eficientes foi junto,
porque agora abre aquela subseção.

Na introdução ficou uma ponte: a literatura relata números bem mais altos,
mas com desenho diferente no alvo, no horizonte e na janela, como mostra a
seção seguinte; e a linha de base é a classe majoritária, não 50%. A
introdução caiu de cerca de 1.250 para 1.040 palavras em inglês. Detalhes na
seção 5 de `PEDACO_3_trabalhos_relacionados_e_dados.md`.

## 10  Como mexer no texto

**Não edite o `main.tex` nem os `.docx`.** São gerados. Toda correção vai em
`_gerar_artigo.py`, que reescreve as duas línguas juntas — foi assim que o 1,21
virou 1,20 sozinho. Me diga o que mudar, ou mexa no gerador e rode:

```
cd Artigos/Artigo_FLAIRS2027
python _gerar_artigo.py
```
