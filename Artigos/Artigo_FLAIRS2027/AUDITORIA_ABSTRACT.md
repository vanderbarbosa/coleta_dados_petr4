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
