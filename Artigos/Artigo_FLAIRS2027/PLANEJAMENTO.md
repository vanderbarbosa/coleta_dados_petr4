# FLAIRS-40 — planejamento do artigo

**Evento:** The 40th International FLAIRS Conference
**Quando e onde:** 24 a 27 de maio de 2027, TradeWinds Resort, St. Pete Beach, Flórida
**Modalidade pretendida:** *full paper* — 6 páginas sem contar as referências
**Submissão:** EasyChair, `https://easychair.org/conferences/?conf=flairs40`
**Anais:** Florida Online Journals, indexados em DBLP e Scopus

Fontes: `flairs-40.info/call-for-papers`, `/important-dates` e `/special-tracks`,
consultadas em 10/12/2026; e o pacote `FLAIRS-Paper-Template.zip` da própria
organização (`flairsinc@gmail.com`, modificado em 11/03/2026), extraído em
`template/`.

---

## 1  Os prazos, e o que neles é armadilha

| Etapa | Data | Observação |
|---|---|---|
| **Registro do resumo no EasyChair** | **22/01/2027** | **Portão obrigatório** |
| Submissão do artigo completo | 01/02/2027 | PDF |
| Notificação | 09/03/2027 | |
| *Camera-ready* e registro | 05/04/2027 | |
| Conferência | 24–27/05/2027 | |

Todos os horários são 23h59 AoE (*Anywhere on Earth*), o que dá quase um dia
extra sobre o horário de Brasília.

**A armadilha é o primeiro prazo.** A submissão é em duas etapas: *"Without
registering an abstract on time, it will not be possible to submit the paper
later."* Quem perde 22 de janeiro não submete em 1º de fevereiro — não há
recurso. São **43 dias** a contar de hoje para ter o resumo registrado, e
**53** para o artigo pronto.

Três consequências práticas que convém levar aos orientadores:

- **A notificação cai em cima da defesa.** 09/03/2027 é o mesmo mês da defesa
  prevista. Se o artigo for aceito, o aceite chega a tempo de constar da
  defesa; se for recusado, chega a tempo de incomodar. Vale decidir desde já
  como isso entra na apresentação.
- **Alguém tem de viajar.** A conferência é presencial e exige que pelo menos
  um autor esteja fisicamente presente para apresentar, além de pelo menos uma
  inscrição de autor por artigo aceito (uma inscrição cobre até dois artigos).
- **Alguém tem de revisar.** O regulamento exige que pelo menos um autor por
  artigo se disponha a atuar como revisor, com nome e e-mail informados no ato
  da submissão.

---

## 2  O que o template impõe

O pacote tem quatro arquivos: `flairs.sty`, `flairs.bst`, e as instruções em
`.tex` e `.pdf`. É o estilo da AAAI, redistribuído como FLAIRS com mudanças
mínimas. Quatro restrições mudam o nosso modo de trabalhar:

1. **Papel *letter*, não A4.** `\documentclass[letterpaper]{article}`, com
   `\pdfpagewidth` de 8,5 polegadas. Nossos outros artigos são A4 — este não é.
2. **`flairs.sty` é incompatível com `natbib`.** As instruções são explícitas:
   *"The flairs.sty file is incompatible with the hyperref and natbib
   packages. If you use either, your references will be garbled."* O `\cite`
   do próprio estilo já produz "(Autor Ano)", e há `\shortcite`, `\citeauthor`
   e `\citeyear`. **A bibliografia usa `\bibliographystyle{flairs}` e mais
   nada.** (Observação: o `flairs.sty` carrega `hyperref` internamente, então
   a parte da advertência sobre `hyperref` é resíduo; a de `natbib` vale.)
3. **Seções não são numeradas.** O modelo fixa `\setcounter{secnumdepth}{0}`.
   Nada de "4.2.1" — só títulos. Isso muda como as referências internas
   funcionam e obriga a escrever "as shown in Table 2", não "see Section 4.2".
4. **Sem número de página, cabeçalho ou rodapé.** *"Do not **ever** print any
   page numbers on your paper."* E o aviso de *copyright* é obrigatório — o
   `\nocopyright` está comentado no estilo, de propósito.

Mais duas de forma: duas colunas, com `\columnsep` de 0,375 pol e caixa de
título de 2,25 pol; e as instruções pedem para **evitar figuras em cor**,
porque o revisor pode imprimir em tons de cinza. Nossas figuras precisam
funcionar em preto e branco.

### A restrição que mais pesa: revisão duplo-cega

*"Double-blind reviewing is used, so submitted papers must use anonymized
author names and affiliations."*

Isso tem um efeito que passa fácil: **o repositório público da pesquisa não
pode ser citado na versão submetida.** Um link para o GitHub do projeto
identifica o autor em um clique. O caminho é o que já usamos no WASSA — a
promessa de disponibilização entra como nota anônima e o endereço só aparece
no *camera-ready*.

Apêndices depois das referências são permitidos, mas *"might not be reviewed"*
e **não** são permitidos na versão final. Portanto: nada de essencial no
apêndice.

---

## 3  Qual trilha

Não há trilha de finanças nem de séries temporais. Mas "Finance and fintech"
consta da lista de *Applications* da chamada geral, e duas trilhas especiais
servem melhor que a geral:

| Trilha | Ajuste |
|---|---|
| **HYDRA** — *Heterogeneous Data, Uncertainty Reasoning and Applications* | **A melhor.** O artigo combina dado heterogêneo (texto e preço) e trata de incerteza (volatilidade) numa aplicação. Os três substantivos do nome da trilha são literalmente o artigo. |
| **ANLP** — *Applied Natural Language Processing* | Bom, mas põe o PLN no centro. O nosso achado é que o PLN **não** é o gargalo — o que enfraquece o artigo justamente onde a trilha julga. |
| Trilha geral | Possível, concorrência mais ampla e menos foco. |

**Recomendação: HYDRA**, com a trilha geral como segunda opção. As trilhas
especiais seguem o mesmo prazo e o mesmo padrão de avaliação, e publicam nos
mesmos anais.

### A trilha do TradeWise: pendente, e por quê

Pergunta levantada em 10/12/2026: submeter à mesma trilha do TradeWise. **Não
foi possível verificar qual foi.** As três vias de consulta recusam cliente
automatizado — `journals.flvc.org` devolve HTTP 403, o DBLP responde com
página de proteção anti-robô e o Semantic Scholar também dá 403. Um resumo de
motor de busca afirmou "Main Track", mas isso não é fonte e não deve ser
levado aos orientadores como fato.

Há, porém, uma razão estrutural para a pergunta pesar menos do que parece: **a
lista de trilhas mudou entre 2025 e 2027.**

| FLAIRS-38 (2025) | FLAIRS-40 (2027) |
|---|---|
| Neural Networks and Data Mining | **extinta** |
| Uncertain Reasoning | tornou-se **HYDRA** |
| Applied NLP | mantida |
| AI for Urban Traffic, Quantum ML, Autonomous Robots, Navigating AI | saíram |
| — | entraram SE4AI, AI and Education, Embodied AI, Deliberative and Generative AI, AI for Scientific Discovery |

Se o TradeWise saiu na trilha geral, o equivalente em 2027 é a trilha geral.
Se saiu em *Neural Networks and Data Mining* — o lar natural de um artigo de
previsão de ação em 2025 —, **essa trilha não existe mais**. E a *Uncertain
Reasoning* de 2025 é exatamente a que virou HYDRA, o que sustenta a
recomendação em vez de enfraquecê-la.

**A folha de abertura do PDF do TradeWise nomeia a trilha.** Como os PDFs
precisam ser baixados à mão de todo modo, a decisão fica parada até que o
arquivo esteja em `referencia/` — então sai com fonte, não com palpite.

---

## 4  A tese do artigo

Aqui está a decisão que define tudo o resto, e ela tem de ser enfrentada de
frente.

Os orientadores pediram um artigo que **demonstre o uso de algoritmos de IA na
previsão de direção e de volatilidade**. A pesquisa, porém, já estabeleceu que
a direção **não** é previsível no nosso desenho — e a revisão de ontem mostrou
que afirmar o contrário é a principal inconsistência da própria dissertação.
Escrever "nossa IA prevê a direção" seria, além de falso, facilmente refutável
por um revisor que olhasse o intervalo de confiança.

A saída não é abandonar a direção. É **fazer da direção o objeto de uma
medição**, e não de uma promessa. A tese proposta:

> Em previsão de ativos a partir de notícias, a capacidade do modelo de IA não
> é a restrição que limita a direção — o alvo é. Demonstramos isso com um
> **teste de teto de rótulo**: trocar o transformer por um anotador humano não
> melhora a direção, mas **move** a volatilidade. Em seguida mostramos onde a
> IA de fato paga: um comitê ponderado de regressões quantílicas supera o HAR
> em 10,9% de R² fora da amostra, e a ponderação é o que faz o ganho.

Por que isso é um artigo de IA, e não de finanças:

- **O teste de teto é uma contribuição de método**, aproveitável fora de
  finanças. É um diagnóstico barato que separa "o modelo é fraco" de "o alvo
  não é aprendível", e que quase ninguém roda. Responde à objeção que atinge
  todo artigo de resultado negativo: *"e se o classificador fosse melhor?"*
- **O comitê ponderado é um resultado positivo de aprendizado de máquina.** O
  ganho vem da arquitetura do comitê, não do texto: com pesos iguais cai de
  10,9% para 3,8%.
- **A pilha de algoritmos é inteira e real:** transformer para extração de
  atributo, SVM-RBF e XGBoost para classificação, HAR e GARCH como linha de
  base econométrica, e o comitê quantílico. Dois alvos, como pedido.

E o enquadramento é defensável diante do pedido dos orientadores: o artigo
**demonstra IA nos dois alvos** — e demonstra, com teste estatístico, que num
deles o resultado é um teto e no outro é um ganho. Essa é a forma honesta de
atender ao pedido, e é mais forte do que a alternativa.

---

## 5  Os números que sustentam o artigo

Todos já medidos e no repositório. Nenhum experimento novo é obrigatório.

| Afirmação | Valor | Arquivo |
|---|---|---|
| Direção, atributos de preço | 51,61% | `Mestrado_PETR4/resultados_significancia_petr4.json` |
| Direção, fusão com sentimento | 51,45% (336/653) | idem |
| Classe majoritária (o que há a bater) | 53,14% | idem |
| Binomial contra o acaso | p = 0,2406 | idem |
| McNemar, fusão contra preço | p = 1,0 (53 × 52) | idem |
| **Teto: direção com rótulo do modelo** | 49,73% (183 pregões) | `Mestrado_PETR4/teto_do_classificador.json` |
| **Teto: direção com rótulo humano** | **50,91%** (165), p = 0,876 | idem |
| Linha de base de alta no recorte do teto | 52,8% | idem |
| **Teto: volatilidade com rótulo do modelo** | razão 0,965, p = 0,502 | idem |
| **Teto: volatilidade com rótulo humano** | **razão 1,205**, p = 0,098 | idem |
| HAR puro, MAE | 0,8653 | `Mestrado_PETR4/resultados_vol_quantilica_petr4.json` |
| HAR + sentimento, R²-OS | **−4,12%** (piora) | idem |
| **Comitê quantílico ponderado, R²-OS** | **+10,92%** | idem |
| Comitê com pesos **iguais** | +3,76% | idem |
| Ganho do sentimento dentro do comitê | −0,05% | idem |
| HAR contra média histórica, R²-OS | +37,65% | idem |
| Coeficiente do ISM na volatilidade | −0,311, p = 0,0020 | `Mestrado_PETR4/previsao_volatilidade_ism.json` |
| Diebold-Mariano no quartil turbulento | p = 0,1803 | idem |

### O terceiro rótulo: o que a própria companhia declarou (acrescentado em 11/12/2026)

| Afirmação | Valor | Arquivo |
|---|---|---|
| Divulgações oficiais no estudo de evento | 16.437 (4.470 Fatos Relevantes, 11.967 Comunicados) | `CVM/dados/funil_de_dados.json` |
| Companhias no agregado dos Fatos Relevantes | 54 | `CVM/dados/petr4_em_foco.json` |
| **Direção: retorno anormal no dia, Fato Relevante** | **+0,0063%, p = 0,908 — nulo** | `CVM/dados/estudo_evento_resultado.json` |
| **Magnitude: razão em [0,+1], Fato Relevante** | **1,3253, p ≈ 1,2×10⁻⁵³** | idem |
| Fato Relevante × Comunicado, magnitude | 1,3253 contra 1,1811; diferença 0,1442, p ≈ 4,4×10⁻¹⁰ | idem |
| PETR4: 537 Fatos Relevantes, magnitude | razão 1,268, p = 1,24×10⁻⁴ (limiar de Bonferroni 0,002778) | `CVM/dados/petr4_em_foco.json` |
| PETR4: 537 Fatos Relevantes, direção | p = 0,0927 — não significativa | idem |
| Fato Relevante + noite de muita notícia → dia extremo | 1,671× sobre a base de 9,37% (n = 300, p = 0,00015) | `CVM/dados/extremo_combinado.json` |
| AUC do dia extremo: só mercado | 0,7943 | `CVM/dados/diagnostico_ml.json` |
| AUC do dia extremo: mercado + texto | 0,7862 — **o texto não acrescenta** (ΔAUC −0,0081, IC 95% [−0,0318; +0,0154]) | idem |

**A norma, conferida na fonte primária em 11/12/2026** (texto consolidado da
própria CVM, não em segunda mão):

| Ponto | O que diz | Onde |
|---|---|---|
| Definição | fato que "possa influir de modo ponderável" na **cotação** dos papéis, ou na decisão de comprar, vender ou manter | Res. CVM 44, art. 2º |
| Quem decide e protocola | "cumpre ao **Diretor de Relações com Investidores** enviar à CVM" | art. 3º |
| Norma revogada | Instrução CVM 358, de 03/01/2002 | art. 24, I |
| Assimetria das duas categorias | o termo "comunicado ao mercado" **não aparece na norma** | texto inteiro |

É a única citação do artigo que não veio do `references.bib` do projeto. O
`.bib` do FLAIRS registra em comentário o que foi conferido, para auditoria.

**A limitação a declarar, e não a esconder:** a decisão do DRI é discricionária.
Ele julga se o fato é ponderável, e críticos da norma apontam justamente essa
margem. Mas é *a subjetividade dele*, com dever legal e responsabilidade
atrelados, exercida antes deste estudo e sem conhecimento dele — e é
exatamente essa independência que o segundo degrau do teste de teto, o
conjunto-ouro anotado por nós, não tem.

**Atenção às bases.** Os três arquivos usam recortes diferentes: 653 pregões
de teste na direção, 491 no comitê quantílico (de 1.964) e 795 na volatilidade
com ISM (de 1.987). **Isso tem de aparecer numa tabela de reconciliação no
artigo** — é exatamente a falha G4/M1 que a revisão de ontem apontou na
dissertação, e seria tolo repeti-la num artigo de seis páginas.

---

## 6  A estrutura das seis páginas

Duas colunas da AAAI em corpo 10 rendem cerca de mil palavras por página.
Orçamento **revisado em 11/12/2026**, quando o rótulo declarado pela própria
companhia emissora entrou como terceiro degrau do teste de teto:

| Seção (título em inglês, sem numeração) | Antes | Páginas | Conteúdo |
|---|---|---|---|
| *Abstract* | — | — | 220 palavras, **com os números** |
| **Introduction** | 0,75 | **0,98** | As duas perguntas; a norma que presume o elo; os números altos **atribuídos um a um**; a lacuna de diagnóstico; os **três rótulos**; três contribuições em lista |
| **Related Work** | 0,75 | **0,55** | Sentimento financeiro com transformers; volatilidade (HAR, GARCH); e o que falta — ninguém mede o teto. Encurtada porque a introdução já faz parte do trabalho dela |
| **Data** | 0,6 | **0,70** | **Dois corpora**: imprensa e divulgações oficiais; série do PETR4; a **tabela de reconciliação das amostras**; o alinhamento às 17h |
| **Method** | 1,4 | **1,00** | Extração com transformer; fusão e classificadores; o **teste de teto com três rótulos**; o **comitê quantílico ponderado** |
| **Results** | 1,6 | 1,60 | Direção (com o teto nos três rótulos), volatilidade (com comitê), e os testes |
| **Discussion and Limitations** | 0,5 | 0,60 | Por que a direção tem teto; a discricionariedade do DRI; o que generaliza e o que não |
| **Conclusion** | 0,2 | 0,25 | Curta, três frases |
| *References* | fora | fora | 20 a 25 entradas |

Com o bloco de título (o `\titlebox` é fixo em 2,25 in), a soma cabe em seis
páginas **sem folga**. Se apertar, o corte sai do *Related Work* — não do teste
de teto, que é a contribuição.

Figuras e tabelas, em preto e branco, no máximo cinco objetos:

1. **Diagrama do método** (uma coluna) — dos dois corpora ao alvo.
2. **Tabela de direção** — preço, fusão, majoritária, com binomial e McNemar.
3. **Tabela do teto** — os **três rótulos**, nos dois alvos. *É a tabela central
   do artigo*, e agora tem uma linha a mais que a versão de 10/12.
4. **Tabela de volatilidade** — HAR, HAR+sentimento, comitê, comitê com pesos
   iguais, por MAE e R²-OS.
5. **Figura dos pesos do comitê** por quantil — mostra que a ponderação não é
   uniforme, que é o mecanismo do ganho.

---

## 7  Como não colidir com os outros seis artigos

| Artigo | Veículo | O que cobre | Risco de sobreposição |
|---|---|---|---|
| Relógio da CVM | ICEIS | Recuperação do horário oficial | Nenhum |
| Auditoria do classificador | WASSA | Degradação do FinBERT-PT-BR | Baixo — aqui o classificador é insumo, não objeto |
| Armadilhas de medição | DATA (*position*) | Quatro armadilhas | Nenhum |
| **Magnitude sem direção** | **DATA** | **Estudo de evento na CVM** | **ALTO desde 11/12/2026** |
| **Sentimento de divulgação** | **RANLP** | **Nulo direcional no corpus da CVM** | **Médio** |
| Frequência de reancoragem | ICDM | Reancoragem × escolha de modelo | Nenhum |

### A colisão que apareceu em 11/12/2026, e que os orientadores precisam decidir

Até 10/12 o artigo do FLAIRS usava **somente** o corpus de imprensa, e o risco
estava todo no do RANLP. Isso mudou: o autor pediu que a CVM entrasse, com a
razão correta — o rótulo da divulgação oficial é **declarado pela própria
companhia emissora**, e por isso é a evidência mais forte que a pesquisa tem
sobre o teto do rótulo.

Com a CVM dentro, três artigos passam a usar a mesma base, e o FLAIRS proíbe
submissão concorrente do mesmo trabalho. A separação que proponho é esta, e
precisa estar **escrita no artigo** e aprovada pelos orientadores:

| Artigo | O que a CVM é ali | O que ele reporta da CVM |
|---|---|---|
| DATA | **o objeto** — o estudo de evento é o resultado | as quatro janelas, os recortes por papel, Fato Relevante × Comunicado |
| RANLP | **o corpus** — o sentimento da divulgação é a variável | o nulo direcional do sentimento de divulgação |
| **FLAIRS** | **o terceiro rótulo** — evidência sobre o teto | duas frases: a direção nula e a magnitude de 1,33 |

No FLAIRS o estudo de evento **não é reproduzido**: nem as quatro janelas, nem
os recortes por papel, nem a comparação entre as duas categorias. A CVM entra
como fonte de um rótulo independente, não como objeto de estudo.

Minha leitura é que a separação é real e defensável. Mas três artigos sobre a
mesma base é o tipo de coisa que um comitê de programa nota, e a decisão é dos
orientadores — não minha. **Levar antes de submeter, não depois.**

---

## 8  Como o artigo é gerado: uma fonte, sete saídas

Este é o sétimo artigo do projeto, e os seis anteriores já tinham resolvido
metade do problema. Eles guardam o texto **uma vez**, com os dois idiomas
lado a lado no mesmo arquivo de código, e geram `ARTIGO_EN.docx` e
`ARTIGO_PT.docx` a cada rodada. A razão é prática: dois documentos editados à
mão divergem na primeira correção de número, e o leitor não tem como saber
qual está certo.

O FLAIRS acrescenta uma exigência que os outros seis não tinham: o veículo
recebe **LaTeX**, não Word. Então a mesma fonte passou a alimentar também os
dois `main.tex`.

| Saída | Para quê | Quem lê |
|---|---|---|
| `ARTIGO_EN.docx` | ler e revisar em inglês | você e os orientadores |
| `ARTIGO_PT.docx` | ler e revisar em português | você e os orientadores |
| `overleaf_en/main.tex` | **a submissão** | os revisores do FLAIRS |
| `overleaf_pt/main.tex` | a versão de leitura | você e os orientadores |
| `overleaf_en.zip` / `overleaf_pt.zip` | subir no Overleaf de uma vez | — |
| `PLANEJAMENTO.docx`, `PEDACO_*.docx` | revisar fora do git | você |

Um comando só produz todas:

```
cd Artigos/Artigo_FLAIRS2027
python _gerar_artigo.py
```

### A regra que isso impõe

**Não editar `main.tex` nem os `.docx` à mão.** Toda correção vai em
`_gerar_artigo.py`. Quem edita o `.tex` direto faz os dois idiomas divergirem
em silêncio — e o cabeçalho de cada arquivo gerado avisa isso.

Os documentos de revisão seguem a mesma lógica ao contrário: o `.md` é a
fonte, versionada no git, e o `.docx` é a saída, regerada. Por isso o
`.gitignore` do projeto deixa os `.docx` de fora: eles são reconstruíveis.

### De onde vem cada número

Nenhum número é digitado no gerador. Todos são lidos do JSON no momento da
geração, o que atende à primeira regra permanente do projeto — não inventar
nada — e tem uma consequência prática: se um experimento for refeito, rodar
o gerador de novo atualiza as sete saídas nos dois idiomas, sozinho.

| Arquivo de dado | O que fornece |
|---|---|
| `Mestrado_PETR4/acertividade_noticia.json` | tamanho do corpus da safra 2018–2025 (205.697). **Atenção (22/12/2026):** o modelo de direção é da safra 2016–2026, com 261.960 notícias — ver seção 4 do `PEDACO_3_trabalhos_relacionados_e_dados.md` |
| `Mestrado_PETR4/resultados_significancia_petr4.json` | direção, binomial, McNemar |
| `Mestrado_PETR4/teto_do_classificador.json` | o teto do rótulo, nos dois alvos |
| `Mestrado_PETR4/resultados_vol_quantilica_petr4.json` | o comitê quantílico |

A proteção contra citação inventada também está lá: antes de gerar qualquer
coisa, o script confere cada chave citada contra o `comum/references.bib` e
aborta se faltar uma — o mesmo papel que a função `cita()` cumpre nos outros
artigos.

**Um número corrigido por esse caminho.** A razão de volatilidade sob rótulo
humano é 1,2049, que arredondado para duas casas dá **1,20**. Os textos
escritos à mão traziam 1,21. O gerador, lendo o JSON, corrigiu sozinho — que
é exatamente o motivo de existir.

### Cada parte também sai sozinha (pedido do autor, 12/12/2026)

O que foi feito para o resumo vale para toda parte do artigo: **pasta
própria, `.docx` do capítulo nos dois idiomas e um `.zip` por idioma**, todos
reescritos a cada geração, ao lado do arquivo unificado. Assim dá para
circular um capítulo por vez entre os orientadores, sem o rascunho do resto
ao redor, e continuar tendo o artigo inteiro num arquivo.

```
partes/
  LEIA-ME.txt                  o índice: o que existe e o que cita o quê
  00_resumo/
    00_resumo_EN.docx          o capítulo em Word, inglês
    00_resumo_PT.docx          o capítulo em Word, português
    overleaf_en/  overleaf_en.zip
    overleaf_pt/  overleaf_pt.zip
  01_introducao/   … e assim por diante até 07_conclusao
```

**A quebra não é manual.** `blocos_do_corpo()` corta o próprio `corpo()` em
cada `("secao", …)`, de modo que não existe "o texto da parte" — existe o
texto do artigo, recortado. É o que impede a parte e o artigo de divergirem:
são oito pastas e dezesseis `.docx`, e manter isso à mão seria impossível.

Três decisões de desenho, cada uma por um motivo:

- **Cada parte leva o resumo na frente.** Quem recebe o capítulo isolado
  precisa saber do que o artigo trata antes de ler a seção. Não custa página
  no artigo final, porque a parte não é o artigo.
- **Parte que ainda não cita ninguém sai sem bibliografia.** Um
  `\bibliography` sem `\cite` faz o bibtex falhar com "I found no citation
  commands", e o Overleaf mostra isso como erro — o que assustaria quem abriu
  o extrato só para ler. A bibliografia volta sozinha quando o texto citar.
- **O `.docx` travado no Word não aborta mais a geração.** Antes um arquivo
  aberto derrubava tudo o que vinha depois, em silêncio; agora o gerador avisa
  `[TRAVADO NO WORD, nao gravado]` e segue com os outros trinta.

A pasta `overleaf_abstract_en/` e `_pt/` continua existindo, com o mesmo
conteúdo de `partes/00_resumo/`, porque o projeto do Overleaf já foi
compartilhado com os orientadores sob aquele nome.

### O mapa da pasta

| Pasta | O que é |
|---|---|
| `comum/` | `flairs.sty`, `flairs.bst` e `references.bib`: a origem, copiada para as pastas do Overleaf |
| `overleaf_en/`, `overleaf_pt/` | **geradas**. O artigo inteiro, um projeto Overleaf cada |
| `overleaf_abstract_en/`, `_pt/` | **gerada**. O extrato do resumo já compartilhado |
| `partes/` | **gerada**. Uma pasta por seção, com `.docx` e `.zip` próprios |
| `referencia/` | os três PDFs publicados no FLAIRS que servem de modelo |
| `template/` | o pacote oficial do evento, como baixado |

---

## 9  O plano de trabalho, pedaço por pedaço

Combinado com o seu método: cada pedaço vai para os orientadores e só avança
com aprovação.

| # | Entrega | Prazo sugerido | O que vai para aprovação |
|---|---|---|---|
| 0 | **Projeto no Overleaf com o template** | 11/12 | Esqueleto compilando, anônimo, com título e as seções vazias |
| 1 | Título, *abstract* e as três contribuições | 15/12 | Uma página. **É o pedaço que decide o artigo** |
| 2 | *Introduction* e *Related Work* | 22/12 | Com as referências já no `.bib` |
| 3 | *Data* e *Method* | 05/01 | Inclui a tabela de reconciliação das bases |
| 4 | *Results* com as quatro tabelas e as duas figuras | 15/01 | Todo número conferido contra o JSON |
| 5 | **Resumo registrado no EasyChair** | **até 20/01** | Dois dias de folga sobre o portão |
| 6 | *Discussion*, *Limitations*, *Conclusion* | 25/01 | |
| 7 | Revisão final, contagem de páginas, anonimização | 29/01 | Conferidor de números rodado |
| 8 | **Submissão** | até 31/01 | Um dia de folga sobre o prazo |

As duas folgas são de propósito. O portão de 22 de janeiro não perdoa, e o
fuso AoE não deve ser usado como colchão.

---

## 10  O que ainda falta, e o que pode dar errado

**Pendências de insumo:**

- **Os três artigos da FLAIRS para espelhar a estrutura.** O portal
  `journals.flvc.org` recusa qualquer cliente automatizado (HTTP 403 em todas
  as tentativas, pelo agente e por linha de comando). Preciso que você baixe
  os PDFs no navegador e os deixe numa pasta aqui. São três:
  os dois que você achou, e o que localizei e interessa mais —
  **"TradeWise: Towards Context-Aware Stock Market Predictions with Sentiment
  and Political Insights"**, de Marpaung e Masterson, FLAIRS-38 (2025),
  em `journals.flvc.org/FLAIRS/article/view/139025`. É previsão de ação com
  sentimento, usando *Random Forest*, SVM e KNN — o mais próximo da sua
  pesquisa que existe nos anais do evento.
- **Confirmar a trilha** com os orientadores (recomendação: HYDRA).
- **Quem atua como revisor** e quem viaja à Flórida.

**Riscos:**

- **O prazo é curto e concorre com a dissertação.** 53 dias, e a defesa é em
  março. O artigo reusa material já medido, o que ajuda, mas a escrita em
  inglês de seis páginas densas não é trabalho de uma semana.
- **O revisor pode querer mais novidade de método.** O comitê quantílico
  ponderado é sólido mas não é inédito como técnica; o que é pouco usual é o
  teste de teto. Se a avaliação vier fria, a defesa é que a contribuição é o
  **diagnóstico**, não o estimador.
- **O enquadramento pode desagradar aos orientadores.** Eles pediram
  demonstração de IA nos dois alvos; o artigo entrega demonstração num e um
  teto medido no outro. É melhor resolver isso no pedaço 1 do que na véspera.

---

*Preparado em 10/12/2026. Todo número deste plano vem do arquivo citado ao
lado dele; os prazos e as regras vêm das páginas oficiais do FLAIRS-40 e do
pacote do template, ambos consultados na mesma data.*
