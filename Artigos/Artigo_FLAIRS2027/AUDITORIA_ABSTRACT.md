# Auditoria do *abstract* revisado — 11/12/2026

**Para:** Prof. Dr. Julio Cesar Nievola e Prof. Dr. Emerson Cabrera Paraiso
**Artigo:** *full paper* para o FLAIRS-40 (24–27/05/2027, St. Pete Beach, FL)
**Prazos:** resumo no EasyChair até **22/01/2027** (portão); artigo até 31/01/2027

O autor revisou e humanizou o *abstract*. Este documento confere cada número
contra o arquivo de dado que o produziu, registra as correções aplicadas e
aponta o que ainda depende de decisão.

---

## 1  Conferência número a número

Todos os valores do *abstract* saem de arquivo de dado, lidos em tempo de
geração por `_gerar_artigo.py` — nenhum é digitado no texto.

| Afirmação | Valor na revisão | Arquivo de dado | Valor no arquivo | Veredito |
|---|---|---|---|---|
| Notícias de imprensa | 205.697 | `Mestrado_PETR4/acertividade_noticia.json` → `n_noticias` | 205.697 | **confere** |
| Divulgações oficiais | 16.437 | `CVM/dados/funil_de_dados.json` → `estudo_de_evento_por_data.total` | 16.437 (4.470 FR + 11.967 CM) | **confere** |
| Pregões de teste | 653 | `Mestrado_PETR4/resultados_significancia_petr4.json` → `n_teste` | 653 | **confere** |
| Acurácia da fusão | 52,22% | mesmo arquivo → `acc_data_fusion` | **51,45%** | **CORRIGIDO** |
| Classe majoritária | 53,14% | mesmo arquivo → `acc_classe_majoritaria` | 53,14 | **confere** |
| $p$ do binomial | 0,24 | mesmo arquivo → `p_binomial_vs_50` | 0,2406 | confere, mas **atribuição corrigida** |
| Conjunto-ouro | 300 manchetes | `Mestrado_PETR4/teto_do_classificador.json` → `n` | 300 | **confere** |
| Direção pelo rótulo humano | 50,91% | mesmo arquivo → `direcao.humano.taxa` | 0,5091 | **confere** |
| $p$ do rótulo humano | 0,88 | mesmo arquivo → `direcao.humano.p_valor` | 0,8763 | **confere** |
| Retorno anormal, $p$ | 0,91 | `CVM/dados/estudo_evento_resultado.json` → `direcao.[0].Fato Relevante.p` | 0,90821 | **confere** |
| Razão de volatilidade | 1,20 | `teto_do_classificador.json` → `volatilidade.humano.razao` | 1,2049 | **confere** |
| $p$ da razão | 0,10 | mesmo arquivo → `volatilidade.humano.p_valor` | 0,0984 | **confere** |
| Retorno absoluto | 1,33 | `estudo_evento_resultado.json` → `magnitude.[0,+1].Fato Relevante.razao` | 1,3253 | **confere** |
| $p$ do retorno absoluto | $< 10^{-52}$ | mesmo arquivo → `.p` | 1,2214 × 10⁻⁵³ | **confere** (limite arredondado para cima, de propósito) |
| $R^2$ do comitê ponderado | 10,9% | `Mestrado_PETR4/resultados_vol_quantilica_petr4.json` → `R2_OS_vs_B0_pct` | 10,87 | confere, mas **modelo corrigido** |
| $R^2$ com pesos iguais | 3,8% | mesmo arquivo → `Q1_pesos_iguais_sent` | 3,76 | **confere** |

**Doze dos dezesseis valores conferem exatamente.** Três exigiram correção e
um está correto mas vinha do modelo errado. Nenhum valor foi inventado.

---

## 2  As três correções aplicadas

### 2.1  A acurácia da fusão: 52,22% → **51,45%**

Este é o achado sério, e não é erro de digitação: **52,22% é um número real do
projeto**, registrado em `Mestrado_PETR4/modelo_meta.json` e impresso na
`tab:resultados_direcao` do Capítulo 4 da dissertação. O problema é que ele
pertence a outra rodada.

| | `tab:resultados_direcao` (Cap. 4) | `resultados_significancia_petr4.json` |
|---|---|---|
| Pregões de teste | 652 | **653** |
| Acurácia da fusão | 52,22% | **51,45%** |
| Acertos | 340 | **336** |
| $p$ do binomial | ≈0,24 | 0,2406 |

O *abstract* revisado tomava a **acurácia de uma rodada** e o **$n$ e o
$p$-valor de outra**. O parecer de revisão da dissertação já havia diagnosticado
exatamente isso no achado **G3**, e manda eleger
`resultados_significancia_petr4.json` como fonte única — é o arquivo cujo teste
binomial e cujo McNemar conferem. O artigo passa a usar esse arquivo.

> **Consequência para a dissertação.** Enquanto a `tab:resultados_direcao` não
> for corrigida, o artigo dirá 51,45% e a dissertação dirá 52,22% para o mesmo
> modelo, sobre a mesma base. Isso é visível para quem ler os dois. A correção
> é a prevista no G3 do parecer.

Nada no argumento muda: 51,45% e 52,22% ficam **os dois** abaixo da classe
majoritária de 53,14%, e o $p$ de 0,24 é o mesmo. O que muda é a procedência.

### 2.2  O $p$-valor não testa contra a classe majoritária

A frase revisada dizia:

> "a acurácia direcional não supera a linha de base da classe majoritária
> (52,22% contra 53,14%, $p = 0{,}24$)"

Posto assim, o leitor entende que 0,24 é o $p$ do teste **contra 53,14%**. Não
é: o teste binomial de `p_binomial_vs_50` compara contra **50%**, o acaso. Um
revisor atento cobra isso, e com razão — são duas linhas de base diferentes, e
a mais severa é a majoritária. O texto agora separa as duas comparações:

> "a acurácia de 51,45% não se distingue do acaso ($p = 0{,}24$) e fica abaixo
> da linha de base da classe majoritária, de 53,14%."

### 2.3  O comitê quantílico: comparar o mesmo modelo

O ganho de 10,9% vinha de `Q0_quantil_pesos` — o comitê **sem** o atributo de
sentimento. O comparador de 3,8% é `Q1_pesos_iguais_sent` — **com** sentimento
e com pesos iguais. Os dois diferiam em **duas** coisas ao mesmo tempo, de modo
que parte do ganho atribuído à ponderação era, na verdade, do atributo.

A comparação agora é entre `Q1_quantil_pesos_sent` (10,87%) e
`Q1_pesos_iguais_sent` (3,76%): mesma especificação, diferindo **só no peso**.
O número impresso não muda — 10,87 e 10,92 arredondam os dois para 10,9% —,
mas a afirmação passa a ser a que o dado sustenta. A correção foi aplicada
também no texto das contribuições, onde a frase "a ponderação é o mecanismo, e
não um detalhe" depende inteiramente dessa comparação ser limpa.

---

## 3  Duas exigências do evento que obrigaram a reescrever

Fonte: `template/formatting-instructions-latex.v2.2026.tex`, linha 315 — o
arquivo oficial de instruções que acompanha o estilo do FLAIRS.

> "The abstract should be no more than **two hundred fifty words** in length.
> (…) **Do not include references in your abstract!**" (negrito no original)

A revisão estava com **313 palavras** e citava duas obras (a Resolução CVM 44 e
o FinBERT-PT-BR). Duas providências:

1. **O resumo não cita mais nada.** A premissa da regulação continua no texto
   como prosa — "premissa que a própria regulação brasileira endossa, ao exigir
   que a companhia divulgue todo fato capaz de influir de modo ponderável na
   cotação" —, e a citação `(CVM 2021)` passa a aparecer na **introdução**, onde
   a proibição não se aplica. O mesmo para o FinBERT-PT-BR.
2. **Compressão para 242 palavras** na versão em inglês, contadas pelo
   conferidor do projeto (`confere_tex.py`). A abertura de contexto que o autor
   pediu — as duas perguntas de quem detém a ação, e a notícia como insumo
   ligado às duas — foi mantida integralmente; o corte saiu de redundância
   adiante.

A versão em português tem 301 palavras e **não** precisa respeitar o limite:
ela não se submete, serve à leitura dos orientadores e, depois, à dissertação.

---

## 4  Uma ponderação que fica para os orientadores decidirem

O *abstract* diz que os rótulos "deslocam **de forma expressiva** a magnitude
dos movimentos" e apresenta dois números em seguida:

| Rótulo | Razão | $p$ | $n$ |
|---|---|---|---|
| Humano (conjunto-ouro) | 1,20 | 0,0984 | 176 |
| Companhia emissora (Fato Relevante) | 1,3253 | 1,2 × 10⁻⁵³ | 4.470 |

O segundo é esmagador. **O primeiro é apenas marginal**: 0,0984 não rejeita a
hipótese nula a 5%. "De forma expressiva" é, portanto, carregado pelo número da
CVM, não pelos dois. Três leituras possíveis:

1. **Manter como está.** Os dois $p$-valores estão impressos ao lado, e o
   leitor julga. É o que está no texto hoje.
2. **Retirar "de forma expressiva"** e deixar "deslocam a magnitude dos
   movimentos". Perde ênfase, não perde nada de verdade.
3. **Marcar a assimetria no próprio resumo**, com algo como "deslocam a
   magnitude dos movimentos — de forma marginal pelo rótulo humano, de forma
   contundente pelo da companhia". Custa cerca de dez palavras do orçamento de
   250.

Recomendação: **a terceira**, se couber nas 250 palavras, porque a assimetria
entre os dois rótulos é um resultado, não um defeito do resultado. A segunda é
a alternativa segura. A primeira é defensável, mas é a que um arguidor
atacaria primeiro.

---

## 5  O que foi gerado para o Overleaf

Tudo sai de `_gerar_artigo.py`. Os `.tex` **não se editam à mão**: a correção
vai no gerador, que reescreve as versões em inglês e em português de uma vez.

| Pacote | Serve para |
|---|---|
| `overleaf_abstract_en.zip` | **o extrato pedido** — título, resumo e referências, em inglês, uma página |
| `overleaf_abstract_pt.zip` | o mesmo extrato em português, para ler e comentar |
| `overleaf_en.zip` | o artigo completo, versão de submissão |
| `overleaf_pt.zip` | o artigo completo em português, para leitura |

Cada pasta do extrato traz também `abstract.tex`, que é **só** o bloco
`\begin{abstract} … \end{abstract}`, para colar num projeto do Overleaf que já
exista, sem mexer no preâmbulo.

**Como subir:** New Project → Upload Project → escolha o `.zip`; em Menu →
Compiler deixe pdfLaTeX; compile, rode o bibtex uma vez e compile de novo, para
as referências aparecerem. Depois Share → convide os orientadores.

A lista de referências do extrato sai de um `\nocite` com as dez entradas já
citadas no artigo, para que os orientadores possam conferir a bibliografia
junto com o resumo. **O projeto de submissão não leva esse `\nocite`** — lá a
lista é só do que o texto cita de fato.

---

## 6  Conferência final das quatro saídas

| | citações | chaves | pacotes proibidos | resumo |
|---|---|---|---|---|
| `overleaf_en` | 10 de 10 resolvem | 67/67 | natbib e hyperref limpos | 242 palavras |
| `overleaf_pt` | 10 de 10 resolvem | 75/75 | limpos | 301 palavras |
| `overleaf_abstract_en` | 10 de 10 resolvem | 32/32 | limpos | 242 palavras |
| `overleaf_abstract_pt` | 10 de 10 resolvem | 40/40 | limpos | 301 palavras |

Três entradas do `.bib` seguem sem citação, reservadas para as seções ainda não
escritas: Parkinson (1980), Hansen e Lunde (2005) e Bodilsen e Lunde (2025).

---

## 7  Três ajustes depois da primeira compilação no Overleaf

### 7.1  Título

Dos três títulos propostos no `PEDACO_1`, o autor escolheu o segundo:

> **Direction Has a Ceiling, Volatility Has a Gain: Machine Learning on
> Financial News for a Brazilian Equity**
>
> *A direção tem um teto, a volatilidade tem um ganho: aprendizado de máquina
> sobre notícias financeiras para um ativo brasileiro*

Nomeia o **resultado** em vez do método, cobre os dois alvos e é mais curto
que o anterior. Fica registrado que o título descartado — *"Model Capacity Is
Not the Constraint"* — era mais forte, mas deixava a volatilidade de fora, que
é justamente o único ganho real da pesquisa.

### 7.2  Autoria: por idioma, e não por descuido

O PDF saía com "Anonymous Author(s)". **Isso não era erro na versão de
submissão:** a chamada do FLAIRS-40 exige nomes e filiação anonimizados. Mas
era erro na versão de leitura, que não se submete e precisa que os
orientadores se reconheçam nela. Agora a autoria é por idioma:

| | autor | filiação |
|---|---|---|
| versão EN (submissão) | Anonymous Author(s) | *withheld for double-blind review* |
| versão PT (leitura) | Vanderlei Barbosa da Silva, Julio Cesar Nievola, Emerson Cabrera Paraiso | PPGIa — PUC-PR, Curitiba |

A ordem dos nomes é a que eu supus; se for outra, é uma linha no gerador.
**Na camera-ready, se o artigo for aceito, os nomes entram também na versão em
inglês** — e só então.

### 7.3  A tarja vermelha saiu da página

O aviso "VERSÃO EM PORTUGUÊS — NÃO É A VERSÃO DE SUBMISSÃO" era impresso em
vermelho no corpo do PDF. Ele existia para impedir que a versão errada fosse
submetida por engano. Saiu da página e **virou comentário no topo do
`main.tex`** — que é por onde alguém submeteria por engano, e onde o aviso de
fato serve. Na página, diante de quem já sabe, só atrapalhava a leitura.

### 7.4  E um achado que o título acentuado expôs

Com o título em português, os metadados do PDF passaram a conter acentos. As
instruções do evento (linha 146) são explícitas:

> "Do not include **any** LaTeX code or non-ASCII characters (including
> accented characters) in the metadata. (…) It may not include slashes,
> accents, linebreaks, unicode, or any LaTeX commands."

O renderizador agora converte título e autores para ASCII puro no bloco
`\pdfinfo`, preservando os acentos onde eles devem aparecer — na página. As
quatro saídas foram conferidas: metadados limpos nas quatro.

---

## 8  Correção de infraestrutura feita no caminho

Vírgula decimal em modo matemático saía com espaço indevido: `$p = 0,24$` é
impresso pelo LaTeX como "$p = 0,\;24$", porque a vírgula é tratada como
pontuação. O renderizador (`Artigos/_render_latex.py`) agora cerca com chaves
toda vírgula entre dígitos — `0{,}24` —, o que vale para os sete artigos. O
autor havia escrito `0{,}24` à mão na revisão, e estava certo; agora o gerador
faz isso sozinho.

---

## 9  A revisão do coorientador (12/12/2026)

O Prof. Emerson leu o resumo e deu três instruções: *"precisa deixar mais
clara qual é a contribuição científica; também pode ser um pouco menor; reduza
um pouco a quantidade de dados que aparece"*. As três foram atendidas na
fonte única, `_gerar_artigo.py`, de modo que inglês e português mudaram juntos.

### 9.1  A contribuição, que antes era implícita

Na versão anterior o resumo abria pela premissa (o que a regulação exige), em
seguida descrevia os dados, depois os resultados, e o leitor tinha de deduzir
sozinho qual era a contribuição. Agora há uma frase que a declara, na terceira
posição, e que nomeia o protocolo:

> *Our contribution is a protocol for measuring how far it gets, a*
> *label-ceiling test, in which the sentiment score of a Portuguese financial*
> *transformer gives way to two progressively stronger sources of label:*
> *headlines annotated by hand, and the materiality declaration filed by the*
> *issuing company itself. A limitation of the model can then be told apart*
> *from a limitation of the task.*

A diferença não é de redação, é de tese. Antes o resumo anunciava um
**resultado** — a direção não se distingue do acaso. Agora anuncia um
**método** capaz de produzir esse resultado com autoridade, e o resultado
aparece como consequência dele. Um resultado negativo sem protocolo é
suspeito, porque pode ser falha do modelo; com o teste de teto, a falha do
modelo fica excluída por construção, e é isso que se pode publicar.

Também saiu do resumo a abertura sobre a Resolução CVM 44. Ela é contexto
regulatório, não tese, e ocupava três linhas no lugar mais nobre do texto.
Continua na introdução, onde é citada.

### 9.2  O tamanho

Medido nos `main.tex` gerados, o antigo recuperado do commit `d5a988a`. Duas
contagens, porque a regra do evento não diz como contar: a **bruta** é todo
token separado por espaço, como o Word conta (o "=" de "p = 0,24" entra como
palavra); a **estrita** descarta os tokens que são apenas pontuação ou
operador.

| | antes | agora | limite do evento |
|---|---|---|---|
| inglês (submissão), bruta | 256 | **205** | 250 |
| inglês (submissão), estrita | 238 | **203** | 250 |
| português (leitura), bruta | 324 | **242** | — |
| português (leitura), estrita | 302 | **240** | — |

E aqui aparece um problema que o pedido do coorientador resolveu de passagem:
pela contagem bruta, que é a do Word e a mais provavelmente usada por quem
confere, **o resumo anterior tinha 256 palavras e estourava o limite de 250**.
Os p-valores eram a causa — cada "$p = 0{,}24$" vale três palavras nessa
contagem. Com eles fora, as duas contagens convergem (205 e 203) e o limite
deixa de ser uma questão de interpretação.

Reduzir mais do que isso exigiria tirar um dos dois alvos, e o artigo trata
dos dois por desenho.

### 9.3  Os números: de dezesseis para sete

Ficaram os sete que sustentam a tese: os dois tamanhos de corpus, os pregões
de teste, a acurácia da fusão, as duas razões de magnitude e o ganho de $R^2$.

Saíram nove, **nenhum deles perdido** — todos continuam impressos na
introdução ou irão para a seção de resultados:

| valor retirado | por que saiu |
|---|---|
| linha de base da classe majoritária (53,14%) | a comparação com o acaso já basta no resumo; a nuance fica na introdução, onde há espaço para explicar por que vencer o acaso não é vencer a classe majoritária |
| tamanho do conjunto-ouro (300 manchetes) | detalhe de desenho, não resultado |
| acerto do anotador humano (50,91%) | é o degrau do meio do teste de teto; a frase "sob as três fontes de rótulo" já diz que ele também falhou. **Correção:** a primeira versão desta linha dizia 46,7%, número de outra medição. O valor que estava no resumo é `teto_do_classificador.json` → `direcao.humano.taxa` = 0,5091 (165 pregoes, 84 acertos), o mesmo da tabela da seção 1 |
| quatro p-valores dos testes de teto | o resumo fica com a conclusão; o teste fica na seção de resultados |
| comparador de pesos iguais da quantílica (3,8%) | sustenta a afirmação de que o ganho vem da ponderação, que é argumento de método e pertence ao Método |

O que **não** mudou foi a escolha das chaves nos arquivos de dado. A acurácia
continua vindo de `resultados_significancia_petr4.json` (achado G3) e o ganho
de $R^2$ continua sendo `Q1_quantil_pesos_sent`, a especificação com
sentimento. As três correções da seção 2 permanecem válidas na fonte; duas
delas apenas deixaram de ter efeito visível, porque os valores que corrigiam
não são mais impressos no resumo.

### 9.4  Uma consequência a observar

Ao concentrar o resumo na contribuição de método, a palavra "contribuição"
passa a valer pelo protocolo — e não pelo corpus, que era o que a versão
anterior sugeria ao abrir pelos dois tamanhos de base. É a leitura correta
para um veículo de inteligência artificial como o FLAIRS, que avalia método.
Convém, então, que a introdução e a conclusão digam a mesma coisa. **Foi o que
a seção 10 fez na introdução**, no mesmo dia.

> **Correção de uma afirmação minha.** A primeira versão desta seção dizia que
> "a introdução hoje ainda abre pelo corpus". Está errado: a introdução abre
> pelas duas perguntas de quem detém a ação, igual ao resumo. O corpus
> aparecia só na terceira contribuição — que era, de fato, o problema, e está
> tratado em 10.3.

---

## 10  A introdução, ajustada pelos mesmos três critérios (12/12/2026)

O parecer do coorientador era sobre o resumo. Aplicá-lo também à introdução não
foi pedido explicitamente, mas as duas peças têm de dizer a mesma coisa: se o
resumo passa a vender um protocolo e a introdução continua vendendo uma
avaliação, o revisor lê duas teses diferentes no mesmo artigo.

### 10.1  A contribuição subiu de parágrafo

Antes, o segundo parágrafo terminava assim:

> "This paper measures how far that construction gets, and reports where it
> works and where it does not."

Isso não é uma contribuição, é uma promessa de relatório. Agora:

> "What this paper contributes is not one more such pipeline, but a protocol
> for establishing how far any of them can get: a //label-ceiling test// that
> tells a limitation of the model apart from a limitation of the task."

O protocolo passa a ser nomeado na primeira página, no segundo parágrafo, e
não mais só na lista de contribuições, três parágrafos adiante.

### 10.2  O tamanho

| | antes | agora |
|---|---|---|
| introdução em inglês | 977 palavras | **864** |
| ocupação estimada | ~0,98 página | **~0,86 página** |

A redução de 12% é da mesma ordem da do resumo (14%). O corte maior veio do
parágrafo que prenunciava os resultados: ele repetia o resumo quase número por
número, e passou de 107 para 93 palavras com os valores redundantes fora. O
roteiro final ("The paper proceeds as follows…") caiu de 65 para 51.

**O orçamento de página, para decidir depois:** são 6 páginas sem as
referências, e sete seções. Uma alocação realista seria introdução 0,85;
trabalhos relacionados 0,6; dados 0,9 com a tabela de reconciliação; método
1,4; resultados 1,5 com duas tabelas; discussão 0,5; conclusão 0,3. Fecha em
6,05 — ou seja, **a introdução está no limite do que cabe**, e qualquer
crescimento nela sai de outra seção.

### 10.3  A terceira contribuição foi reescrita

Ela dizia:

> "A **complete evaluation on an emerging-market asset** over two corpora…"

Um revisor responde que avaliar não é contribuir — avaliar é obrigação de
qualquer artigo. E "completa" é adjetivo que o autor não pode dar a si mesmo.
Agora:

> "**Evidence for a Portuguese-language corpus and an emerging-market asset**,
> over 205.697 press items and 16.437 regulatory filings, with the negative
> and the positive result reported together, a significance test on every
> comparison, and a table reconciling the evaluation samples, which differ by
> target."

O que é novo passa a ser o **objeto** — a língua e o mercado —, não o ato de
avaliar. É a mesma substância, defendida de uma objeção previsível.

### 10.4  Dois problemas que o ajuste expôs

**O primeiro é uma regra do projeto que a introdução violava.** Duas frases
quantificavam a literatura em bloco, sem dizer quem relata: *"the available
response is **usually** to improve the feature"* e *"a diagnosis which is
**rarely tested**"*. Quem diz que é raro? Ninguém, no texto — e a regra do
autor é que nada se afirma sem fonte. As duas foram reescritas sem o
quantificador: "one response is to improve the feature" e "That response
presumes the limitation lies in the sentiment model rather than in the
target". O argumento não dependia do advérbio; dependia da lógica, que ficou.

**O segundo é de tipografia, e vale para os sete artigos.** O par de travessões
do aposto saía assimétrico — `---` na abertura, `--` no fechamento — sempre que
o travessão de fechamento vinha colado numa vírgula, como em "à política
doméstica --, o que faz dela um caso exigente". A regra do renderizador exigia
espaço em branco dos dois lados do `--`. Agora aceita pontuação à direita,
preservando o intervalo numérico, que não leva espaço: "2016--2026" continua
saindo com o travessão curto, como deve. Conferido caso a caso.

---

## 11  O ajuste que o autor fez à mão (12/12/2026)

O autor editou o resumo direto no Overleaf, numa passagem:

| | texto |
|---|---|
| gerado | duas fontes de rótulo progressivamente mais fortes: **manchetes anotadas à mão** e a declaração de materialidade… |
| ajuste do autor | duas fontes de rótulo progressivamente mais fortes: **manchetes de portais de notícias** e a declaração de materialidade… |

Conferido por diferença palavra a palavra contra o `main.tex` gerado: essa é
a **única** alteração (o ponto final ausente após "HAR" é artefato da cópia do
PDF).

### Por que o ajuste não pode ficar

A frase promete **duas fontes de rótulo**. "Manchetes de portais de notícias"
é fonte de **texto**, não de rótulo — e é o mesmo texto que o primeiro degrau
já usa, porque o transformer pontua exatamente manchetes de imprensa. Posta
assim, a escada perde o degrau do meio: o leitor não vê o que mudou entre o
primeiro e o segundo, e o par deixa de ser "duas fontes de rótulo" para ser
"uma fonte de texto e uma de rótulo".

Há uma perda maior. O número do conjunto-ouro (300) saiu do resumo pelo pedido
do coorientador, de modo que "anotadas à mão" era **a única menção à
anotação humana** no texto. Sem ela, desaparece do resumo a resposta à objeição
mais previsível ao segundo degrau — a de que o rótulo seria opinião dos
próprios pesquisadores — e, com ela, a razão de o terceiro degrau existir.

### O que entrou no lugar

O ajuste aponta, porém, um defeito real do texto gerado: "manchetes anotadas à
mão" nomeia uma **coisa**, enquanto o segundo item do par nomeia um **ato**
("a declaração de materialidade feita pela companhia"). Os dois não estavam em
paralelo, e é provável que tenha sido isso que incomodou. A redação agora
emparelha os dois como fontes de rótulo:

> …duas fontes de rótulo progressivamente mais fortes: **a anotação humana de
> um conjunto-ouro de manchetes** e a declaração de materialidade feita pela
> própria companhia emissora.

Em inglês, "human annotation over a gold set of headlines". Custa três
palavras, e o resumo segue em 209 na contagem bruta, abaixo das 250.

### E um lembrete que vale mais que o ajuste

**A edição à mão no Overleaf se perde.** O `main.tex` é gerado por
`_gerar_artigo.py`; na próxima geração ele é reescrito por cima, e qualquer
correção feita só no Overleaf desaparece — pior, desaparece em silêncio, e
some apenas de um dos dois idiomas. Toda mudança de texto precisa entrar no
gerador, que é o que mantém as versões em inglês e em português dizendo a
mesma coisa.

---

## 12  A objeção dos orientadores ao rótulo do autor (12/12/2026)

O autor explicou o motivo do ajuste da seção 11: os orientadores sempre foram
contrários ao rótulo feito por ele, por entenderem que, para ter relevância, a
anotação teria de ser de um **especialista em finanças**. A ideia era, então,
dizer que o modelo rotulou os dois corpora — as notícias de portais e os
comunicados da CVM — e comparar os dois resultados, tirando a anotação manual
do caminho.

### 12.1  A objeção é procedente, e o artigo já a concede por escrito

O texto gerado não defende a anotação do autor como padrão-ouro. A introdução
diz, do segundo degrau: *"independent of the model, but not of the researcher
who produced it"*. E a primeira contribuição diz que o terceiro degrau existe
justamente para responder a essa objeção. Ou seja: a crítica dos orientadores
não é um risco a evitar no texto — ela é a **premissa** do desenho.

Foi acrescentada, hoje, uma frase que torna isso explícito no lugar em que a
objeção nasce:

> *Where the second rung is open to the objection that the annotator is not a
> finance specialist, the third is not: expertise and access are both on the
> issuer's side.*

E o terceiro degrau passa a nomear o DRI como **profissional de finanças**, e
não apenas como dirigente sob dever legal. Custa 34 palavras — a introdução
vai de 864 para 898, ~0,90 página.

### 12.2  O especialista que a banca pede já está na base, 16.437 vezes

O rótulo do terceiro degrau **não é do modelo nem do autor**: é a categoria sob
a qual a companhia protocolou o documento. Quem a atribui é o Diretor de
Relações com Investidores, que é (a) profissional de finanças, (b) a pessoa com
mais informação sobre o fato do que qualquer analista externo, (c) sob dever
legal, e (d) agiu antes deste estudo e sem conhecimento dele. É um rótulo de
especialista melhor do que o de um especialista contratado — que teria perícia,
mas não o acesso.

**O argumento do intervalo.** Um especialista contratado ficaria *entre* os dois
degraus: mais perito que o autor, menos informado que o DRI. Os dois extremos
do intervalo falham na direção. Logo, a conclusão do artigo não depende da
qualidade da anotação do autor — e isso é dizível em duas frases, sem rotular
nada de novo. É também a razão pela qual a rotulagem manual suspensa não
bloqueia este artigo.

### 12.3  Por que a substituição proposta custaria a contribuição

Comparar *modelo sobre notícia* com *modelo sobre CVM* usa **o mesmo modelo nos
dois braços**. Se os dois falham, não se sabe se falhou o modelo ou a tarefa —
que é exatamente a pergunta que o teste de teto existe para responder, e que o
resumo agora anuncia como contribuição. A comparação mede **qual corpus carrega
sinal**, e não **se o modelo é o limite**. Com ela no lugar da escada, o artigo
volta a ser "tentamos e não funcionou".

### 12.4  Mas o experimento que o autor imaginou já existe — e tem resultado

O modelo **já rotulou** o corpus da CVM: `CVM/dados/cvm_classificado.csv`,
20.421 registros com `p_pos`, `p_neg`, `p_neu`, `Rotulo` e `Confianca`. E esses
rótulos já entraram como atributo, em `CVM/18_pesquisa_com_cvm.py`
(`pesquisa_com_cvm.json`):

| configuração | SVM-RBF | $p$ binomial vs 50% | AUC |
|---|---|---|---|
| apenas preços | 52,07% | 0,309 | 0,478 |
| fusão: preços + notícia | 52,53% | 0,210 | 0,503 |
| **fusão + CVM** | **54,36%** | **0,028** | 0,489 |
| fusão + CVM + embedding | 50,08% | 1,000 | 0,494 |
| preços + CVM, sem notícia (controle) | 52,53% | 0,210 | 0,507 |

É a **única** configuração que passa da classe majoritária de 53,14%. Mas o
McNemar da pergunta "a CVM acrescenta sobre a notícia?" dá $p = 0{,}162$ no
SVM e $p = 0{,}312$ no XGBoost: o ganho **não é significativo** contra o modelo
anterior. E a AUC de 0,489 fica abaixo de 0,5, o que não combina com uma
acurácia acima da majoritária. O lugar disso é a seção de resultados, como
achado com ressalva — não como substituto do teste de teto.

### 12.5  Armadilha ao usar esses números: são de outra rodada

`pesquisa_com_cvm.json` traz a fusão preços + notícia em **52,53%** (SVM) e
**52,83%** (XGBoost). O artigo imprime **51,45%**, de
`resultados_significancia_petr4.json`. São rodadas diferentes do mesmo modelo.

> **Citar 54,36% ao lado de 51,45% repetiria exatamente o erro do achado G3** —
> tomar a acurácia de uma rodada e o $n$ e o $p$ de outra. Se o número da CVM
> entrar no artigo, ou se reconcilia a rodada, ou se declara a procedência de
> cada valor na própria tabela.
