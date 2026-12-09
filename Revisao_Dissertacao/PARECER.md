# Parecer de revisão geral da dissertação

**Documento revisto:** `Exame_qualificacao/PesquisaMestrado_Qualificacao/` —
`main.tex`, cinco capítulos, dezesseis subseções do Capítulo 4, três apêndices
e o *frontmatter*. 3.609 linhas de LaTeX, 72 legendas, 24 figuras, 107 citações.

**Data da revisão:** 09/12/2026. **Defesa prevista:** março de 2027.

**Como foi feito:** leitura integral do texto; conferência mecânica de 41
afirmações numéricas contra o arquivo de dados que cada uma declara como
fonte (`Revisao_Dissertacao/conferir_numeros.py`); verificação da aritmética
interna de todas as tabelas; checagem de citações, referências cruzadas,
ambientes e figuras; e auditoria da regra de escopo em todas as legendas.

---

## 1. Veredito

O texto é sólido. A prosa é de pesquisador, não de saída de script; o
tratamento dos resultados desfavoráveis é melhor que a média da área; e a
disciplina de escopo — declarar o ativo em toda tabela — está cumprida sem
exceção injustificada. **Trinta e uma das quarenta e uma afirmações numéricas
conferidas batem exatamente com o arquivo de origem**, e sete subseções
inteiras do Capítulo 4 conferem sem um único desvio.

O problema não está na qualidade do trabalho, e sim na **sedimentação**. A
pesquisa avançou em camadas, de julho a novembro de 2026, e cada camada
acrescentou seção sem reescrever o que a camada anterior havia afirmado. O
resultado é que o Capítulo 4 **confirma e rejeita a mesma hipótese**, em
seções separadas por vinte páginas, e que a avaliação econômica afirma o
contrário do que o seu próprio arquivo de dados contém.

São cinco falhas graves, oito médias e oito reparos menores. **Nenhuma delas
exige reexecutar experimento.** Todas são de redação, de reconciliação ou de
troca de número por número — o dado correto já está no repositório.

---

## 2. Falhas graves

### G1 — A hipótese H1 é confirmada e rejeitada no mesmo capítulo

Seis lugares do documento se pronunciam sobre a H1 (impacto direcional). Três
dizem uma coisa e três dizem o oposto.

| Onde | O que diz |
|---|---|
| Resumo e *abstract* | "eleva a acurácia de 50,1% para 54,5%, ganho estatisticamente superior ao acaso ($p=0{,}024$)" |
| Cap. 4, *Previsão de Direção e Significância Estatística* | "**a hipótese H1 não se confirma**, pois o sentimento não agrega poder preditivo estatisticamente distinguível do acaso" |
| Cap. 4, subseção 4q | "nenhum arranjo, em nenhum ativo, superou a respectiva classe majoritária com significância estatística" |
| Cap. 4, subseção 4r | "**não se obteve, em nenhuma especificação, ganho direcional estatisticamente demonstrável**" |
| Cap. 4, *Síntese e Verificação das Hipóteses* | "A hipótese H1 ... **é confirmada de forma modesta**" |
| Cap. 5, *Verificação das Hipóteses* | "A hipótese H1 ... **foi confirmada de forma modesta**" |

A seção de síntese do Capítulo 4 vem **depois** dos dezesseis `\input` das
subseções 4d a 4s, isto é, depois de tudo o que derruba a leitura antiga — e
ignora integralmente esse material. É o texto de julho de 2026 preservado no
fim de um capítulo cujo miolo foi reescrito em novembro.

**Por que é grave:** é a primeira hipótese do trabalho. Um arguidor que leia o
resumo e depois a seção de direção encontra a contradição em cinco minutos, e
a partir daí lê o resto do documento com desconfiança.

**O que fazer:** fixar um único veredito e propagá-lo. O veredito que os dados
sustentam é **H1 não confirmada** — é o que dizem a tabela principal de
direção, a subseção 4q, a 4r e o arquivo de significância. Reescrever, nessa
chave, o resumo, o *abstract*, a síntese do Capítulo 4 e a verificação de
hipóteses do Capítulo 5. Isso não enfraquece o trabalho: a contribuição se
desloca para a volatilidade e para o efeito de cauda, que é exatamente o que
as subseções novas sustentam e o que o Capítulo 5 já diz em outras seções.

### G2 — A avaliação econômica afirma o contrário do seu arquivo de dados

A seção *Avaliação Econômica* do Capítulo 4 relata que a estratégia guiada
pelo modelo venceu a passiva nos dois indicadores. O arquivo que produziu o
*backtest* diz o oposto nos dois.

| Indicador | No texto | Em `Mestrado_PETR4/resultados_backtest_petr4.json` |
|---|---|---|
| Retorno da estratégia | 22,1% | **19,26%** |
| Retorno do comprar e segurar | 2,6% | **43,95%** |
| Sharpe da estratégia | 0,7 | **0,449** |
| Sharpe do comprar e segurar | 0,2 | **0,687** |
| Trocas de posição | 181 | **230** |
| Pregões comprado | "cerca de metade" | **58,5%** |
| Período | jan/2024 a dez/2025 | **14/11/2023 a 29/06/2026** |

Não é desvio de arredondamento: **o vencedor troca de lado**. E todo o
parágrafo interpretativo que se segue cai junto, porque é construído sobre o
número invertido — "O índice de Sharpe quase quatro vezes superior indica que
o ganho não decorre simplesmente de uma maior exposição ao risco, mas de uma
alocação mais eficiente". No dado, o Sharpe da estratégia é **menor** que o do
comprar e segurar.

Agrava que **a própria dissertação já reporta o resultado certo, duas seções
adiante**: a subseção 4s registra, para a PETR4, "comprar e segurar: +83,44%"
contra "melhor modelo: +79,42%". O Capítulo contradiz a si mesmo, e o lado que
bate com o arquivo é o da 4s.

**O diagnóstico, contudo, não é erro de transcrição.** O arquivo registra 653
pregões no intervalo de 14/11/2023 a 29/06/2026 — isto é, a safra B. O texto
descreve 181 trocas em jan/2024 a dez/2025, que é a janela da safra A. Os
números do texto não estão errados em relação à rodada que os produziu: são os
da base antiga, mantidos no lugar depois que a base foi estendida. **É a mesma
causa de G1 e de G4**, e isso é tranquilizador — não há cálculo defeituoso,
há camada não reescrita.

O *backtest* é reexecutável: `src/modelagem/07_analises_finais_petr4.py`
produz esse JSON, e a base de que ele depende,
`Mestrado_PETR4/base_master_petr4.csv`, está no disco (ver **R10**). Se
houver qualquer dúvida sobre qual conjunto vale, rodar o script resolve.

A `tab:contribuicoes` do Capítulo 5 propaga o erro, ao listar entre as
contribuições práticas "uma avaliação econômica que indica valor da vantagem
preditiva no período analisado".

**O que fazer:** substituir os seis números, reescrever o parágrafo de leitura
para o que o dado diz — a estratégia ativa perde para a passiva em retorno e
em risco ajustado —, retirar a linha correspondente da tabela de
contribuições, e ajustar a menção em *Trabalhos Futuros* que hoje afirma que a
"vantagem preditiva supera a estratégia passiva no período de teste".

### G3 — A tabela principal de direção não bate com o arquivo que a produziu

| Quantidade | `tab:resultados_direcao` | `resultados_significancia_petr4.json` | `tab:suite_experimentos` (4d) |
|---|---|---|---|
| Pregões de teste | 652 | **653** | 653 |
| Acurácia do XGBoost com fusão | 52,22% | **51,45%** | **54,52%** |
| Acertos da fusão | 340 | **336** | — |
| Supera a classe majoritária? | não | não | **sim** |
| $p$ do binomial | ≈0,24 | 0,2406 | **0,012** |

O mesmo modelo, sobre a mesma base de 653 pregões, aparece com **três
acurácias diferentes** no mesmo capítulo, e duas delas levam a vereditos
opostos quanto a superar a linha de base trivial. O teste binomial e o
McNemar conferem com o arquivo; as acurácias e a contagem de acertos, não.

**O que fazer:** eleger o arquivo `resultados_significancia_petr4.json` como
fonte única, corrigir `tab:resultados_direcao` (653 pregões, 51,45%, 336
acertos) e reconciliar explicitamente com a `tab:suite_experimentos`, ou
retirar uma das duas tabelas. Se a diferença decorre de configuração distinta
do XGBoost, isso precisa estar escrito; hoje o leitor não tem como saber.

### G4 — Duas safras de resultado convivem sem serem apresentadas como duas

A pesquisa tem dois conjuntos de preços e os usa em momentos diferentes, mas o
texto nunca os apresenta lado a lado.

| | Safra A | Safra B |
|---|---|---|
| Período | 2018–2025 | 2016–2026 |
| Pregões | 1.986 | 2.612 |
| Teste | 497 | 653 |
| Classe majoritária | 50,91% | 53,14% |
| Melhor acurácia reportada | 54,53% | 51,45% |

A consequência aparece de forma crua na sequência do Capítulo 4. A
`tab:resultados_direcao` é da safra B, e o texto que a acompanha conclui que
"nenhum dos classificadores supera esse patamar trivial". **Dois parágrafos
depois**, a seção *Curva ROC e Matriz de Confusão* relata "duzentos e setenta
e um acertos em quatrocentos e noventa e sete pregões ... acurácia de
cinquenta e quatro vírgula cinco por cento" e AUC de 0,545 — tudo da safra A,
sem aviso de troca de base.

Soma-se a isso que o Capítulo 3, na *Configuração concreta da modelagem*,
descreve **apenas a safra A** (1.986 pregões, divisão 1.191/298/497). A base
que produz o resultado principal do Capítulo 4 nunca é descrita no capítulo de
método.

**O que fazer:** abrir o Capítulo 4 com uma tabela das bases — as duas de
preço mais a base da CVM (2.314 pregões, 579 de teste, usada de 4p a 4s) — e
marcar em cada tabela de resultado a qual delas pertence. O Capítulo 3 precisa
descrever as três.

### G5 — O teste de teto é citado duas vezes e nunca é reportado

A subseção 4k invoca, em dois pontos, "o teste de teto reportado na
Seção~\ref{sec:validacao_sentimento}" — e constrói sobre ele um argumento
central, o de que o experimento do filtro de relevância fora "mal dirigido"
porque avaliava a direção, "eixo em que nenhuma melhoria do componente textual
poderia manifestar-se".

**A Seção 4g não reporta teste de teto algum.** A referência resolve (o
validador de LaTeX não acusa, porque o rótulo existe), mas aponta para uma
seção que mede outra coisa.

O resultado, contudo, **existe no repositório**:
`Mestrado_PETR4/teto_do_classificador.json`, execução de 08/08/2026.

| Rótulo usado para prever a direção | Pregões | Acerto | Base de alta | $p$ |
|---|---|---|---|---|
| Rótulo do FinBERT-PT-BR | 183 | 49,73% | 52,8% | 1,000 |
| **Rótulo humano do conjunto-ouro** | 165 | **50,91%** | 52,8% | 0,876 |

É o resultado mais forte que a dissertação possui sobre o limite da previsão
direcional, e ele está fora do texto: **mesmo substituindo o classificador por
um anotador humano, a direção não supera o palpite fixo.** Isso encerra, de
uma vez, a pergunta "e se o classificador fosse melhor?".

**O que fazer:** escrever a subseção que a 4k pressupõe, com esses números, e
apontar as duas referências para ela. É meia página e fecha um argumento que
hoje está suspenso no ar.

---

## 3. Falhas médias

**M1 — Quantos pregões tem o estudo?** Aparecem como "os pregões do período",
em seções diferentes: **1.964** (volatilidade quantílica), **1.986**
(estatística descritiva e tabela anual), **1.987** (previsão de volatilidade e
macro × empresa), **1.988** (recortes do ISM e ponderação sobre o corpus),
**1.989** (auditoria notícia a notícia) e **1.906/1.907** (recorte após as
17h). Cada experimento rodou sobre a base que tinha no dia, e as diferenças
são legítimas — mas o leitor não tem como saber disso. Falta uma nota única
que reconcilie os seis números.

**M2 — O funil do corpus nunca é mostrado.** O Capítulo 3 relata base bruta de
**262.042** notícias, das quais se removem 82, restando **261.960**. O resumo
e todo o Capítulo 4 trabalham com **205.697**. A ponte entre 261.960 e 205.697
não aparece em lugar nenhum, e a subseção 4s chega a citar "o corpus de
261.960 notícias" como se fosse o do Capítulo 4. Existe
`CVM/dados/funil_de_dados.json` no repositório; a tabela de funil precisa
entrar no Capítulo 3.

**M3 — O período declarado no resumo não acompanha o texto.** O resumo e o
*abstract* dizem "de 2018 a 2025". O Capítulo 3 coleta preços "de 2016 a
2026", e o Capítulo 4 atribui a queda de desempenho justamente à "extensão do
período para o intervalo de dois mil e dezesseis a dois mil e vinte e seis".
O resumo descreve a safra antiga.

**M4 — A tabela de ablação não fecha com nenhuma acurácia declarada.** Os
impactos da `tab:ablacao` só são aritmeticamente consistentes contra uma
acurácia de modelo completo de **50,91%** — valor que a tabela não informa e
que não coincide com nenhum dos números de destaque do capítulo. Além disso, a
linha "Sanções e Navegação" registra **55,13%** ao remover a categoria: é a
**maior acurácia direcional de toda a dissertação**, e passa sem comentário.

**M5 — Uma tabela refutada segue apresentada como resultado.** A
`tab:ism_ponderado` reporta "Média simples 54,53%" contra "Saldo de votos
50,30%". A subseção 4n demonstra que as duas construções são, por identidade
algébrica, **a mesma quantidade**, e que portanto não podiam divergir; e
registra que o código daquela rodada não foi preservado. A tabela continua no
corpo do capítulo com apenas uma nota de rodapé que remete ao reexame. O selo
de superada precisa estar na própria legenda.

**M6 — A palavra "empresa" designa dois conjuntos diferentes.** Na 4k,
"apenas empresa" são 64.882 notícias (só a categoria Empresa). Na 4o,
"Empresa" são 71.003 (Empresa somada a Governança). As duas tabelas estão a
poucas páginas uma da outra e os conjuntos são comparados entre si no texto.

**M7 — A categoria Infraestrutura some dos recortes.** Os cinco recortes
temáticos da 4o somam 203.351 notícias; as 2.346 de Infraestrutura não entram
em nenhum deles, embora apareçam na linha "Todas". O leitor que somar as
linhas encontra o buraco.

**M8 — A distribuição de rótulos é usada como prova de H3, e é circular.** O
Capítulo 4 e o Capítulo 5 oferecem "48,5% das notícias são negativas contra
14,0% positivas" como corroboração do viés de negatividade *do mercado*. Mas a
subseção 4l estabelece que isso é propriedade **da priori do classificador**,
não do noticiário — e chama "nenhum pregão de maioria positiva em 1.989" de "a
evidência mais crua do viés" do artefato. A H3 tem sustentação legítima e
independente na regressão quantílica; a distribuição de rótulos deve sair do
rol de evidências.

---

## 4. Reparos menores

| # | Onde | O quê |
|---|---|---|
| R1 | `main.tex`, linha 20 | `\coorientador` está comentado. **O Prof. Dr. Emerson Cabrera Paraiso não consta da folha de rosto.** |
| R2 | `4s`, linha 34 | `$\beta = $1{,}366$$` — matemática malformada: o `$$` abre modo display e joga o resto da frase para dentro dele. O validador conta cifrões e não detecta. |
| R3 | `4d`, `tab:tecnicas_replicadas` | Cinco células truncadas no meio da palavra: "meta-classificado", "OTIMIZAÇÃO de hiperparâmetros (a", "métrica ", "deep learnin", "fica como". |
| R4 | `4d`, última linha da tabela | "quantílica τ=0,05 **+261bps**"; a `tab:quantilica` reporta **+541,8 bps**. |
| R5 | `4g` × `4h` | O mesmo *kappa* do FinBERT aparece como 0,371 e 0,370; o mesmo F1-macro, como 57,9% e 57,6%. |
| R6 | `4n`, `tab:revisao_ponderacao` | A legenda declara 1.906 pregões; o arquivo tem 1.907. |
| R7 | `figuras/` | `grafico_preço_petroleo.png` tem acento no nome. Não é usada, mas convém renomear antes de empacotar para o Overleaf. |
| R8 | Resumo e Cap. 5 | Dizem "oito intervenções, nenhuma com ganho" e omitem a nona, o filtro de relevância, que **teve** ganho significativo. Subdimensiona o próprio trabalho. |
| R9 | `4g`, `4h`, `4i` | As três tabelas do conjunto-ouro não declaram escopo. É defensável — medem o classificador, não o ativo —, mas o selo `META` deve ser explícito, não implícito. |
| R10 | `CLAUDE.md` do projeto | Declara `Mestrado_PETR4/base_master_petr4.csv` como "ausente desta máquina e não recuperável", e acrescenta que isso "bloqueia o backtest econômico". **O arquivo existe** (330 KB, 01/07/2026). A nota está desatualizada e precisa sair — sobretudo porque é a base do *backtest* da falha **G2**, que portanto pode ser reexecutado se houver dúvida sobre qual dos dois conjuntos de números está certo. |

---

## 5. O que está certo e deve ser preservado

Registro o que passou na conferência, porque é o que não deve ser mexido ao
corrigir o resto.

- **A regra de escopo está cumprida nas tabelas de resultado.** Das 72
  legendas, 60 declaram o ativo. Das 12 que não declaram, nove são as exceções
  previstas na convenção — quadros de método, bibliotecas do 	extit{pipeline}
  e figuras da revisão de literatura, que não trazem dado de ativo. As outras
  três (4g, 4h e 4i) são tabelas do conjunto-ouro: medem o classificador, não
  o ativo, o que as torna defensavelmente exentas, mas convém declarar isso na
  legenda em lugar de deixar por omissão. **Não há uma única tabela de
  resultado de ativo sem escopo.**
- **A estrutura LaTeX está íntegra.** 107 citações distintas, todas com
  entrada no `references.bib`; 108 rótulos, todas as `\ref` resolvem;
  ambientes balanceados em todos os 32 arquivos; e as 24 figuras referenciadas
  existem na pasta.
- **A aritmética interna das tabelas fecha.** As sete categorias somam
  205.697 exatamente; os três rótulos de sentimento somam 205.697; os pregões
  por ano somam 1.986; os recortes temáticos da 4o reproduzem as somas da
  taxonomia. A matriz de confusão do conjunto-ouro fecha nas três margens, e
  recalcular a acurácia e o *kappa* a partir dela devolve 58,0% e 0,371.
- **Sete subseções conferem sem desvio** contra os seus arquivos de origem:
  4i (adaptação de domínio), 4k (filtro de relevância), 4l (auditoria
  notícia a notícia), 4n (revisão da ponderação), 4o (macro × empresa),
  4r (retorno anormal) e 4s (PETR4 em foco).
- **O padrão de honestidade das subseções novas é alto.** A 4n corrige uma
  afirmação anterior da própria dissertação e explica por que ela não se
  sustentava. A 4q registra a expectativa **antes** de executar o experimento
  e aplica correção de Bonferroni sobre a família acumulada de 132 testes. A
  4l conduz a auditoria sem modelo interposto e reporta que a regra ingênua
  perde para o mercado. A 4s mostra o resultado em que o ativo do título
  **diverge** do agregado. Esse material é a parte mais forte do documento.

---

## 6. Material disponível para novos artigos

Os seis artigos já escritos cobrem a hora oficial da CVM, a auditoria do
classificador, a magnitude sem direção, o nulo do sentimento, as quatro
armadilhas de medição e a frequência de reancoragem. **Três resultados fortes
ficaram de fora de todos eles**, e um quarto encaixa melhor como acréscimo.

### A1 · O teste de teto — *o resultado mais desperdiçado*

`Mestrado_PETR4/teto_do_classificador.json`. Substituir o rótulo do modelo
pelo **rótulo humano** do conjunto-ouro não melhora a previsão direcional:
50,91% contra uma base de 52,8%, $p = 0{,}876$. Com o rótulo do modelo,
49,73%.

A pergunta que isso responde é a que toda a literatura de sentimento
financeiro faz implicitamente e ninguém testa: *vale investir num classificador
melhor?* A resposta, neste desenho, é não — e a demonstração é barata, consiste
em trocar uma coluna. É um controle que qualquer trabalho da área poderia
rodar e nenhum roda.

Encaixe natural: trilha metodológica curta. Não conflita com o RANLP, que
argumenta que o sentimento é nulo; este argumenta por que **melhorar o
classificador não resolveria**, que é a objeção óbvia a esse artigo.

### A2 · A inversão de Bodilsen e Lunde (2025)

Subseção 4o. O *Journal of Applied Econometrics* publicou, em 2025, que o
sentimento de notícia **macroeconômica** melhora a previsão de volatilidade e
o de notícia **da empresa** não, com ganho maior em horizontes longos. Medido
aqui, o padrão se inverte: a empresa é o único recorte com ganho positivo em
todos os horizontes (+1,77% em 22 pregões), e o macro **degrada** a previsão
com significância ($p = 0{,}0146$ em 5 pregões e $p = 0{,}0200$ em 22).

O que torna isso publicável não é a discordância, é o **diagnóstico**: o
"macro" daquele trabalho é macroeconomia doméstica aplicada a ações do mesmo
país, enquanto o nosso é geopolítica internacional (46.412 de 76.438 notícias)
aplicada a um ativo brasileiro; e a PETR4 é estatal, com risco idiossincrático
muito acima do de uma ação típica do S&P 500. A metade da hipótese relativa ao
horizonte, aliás, **confirma-se**. Uma replicação falhada com explicação
testável é contribuição legítima.

### A3 · A combinação quantílica com pesos variáveis

`Mestrado_PETR4/resultados_vol_quantilica_petr4.json`. Combinar regressões
quantílicas com pesos inversamente proporcionais ao erro de validação reduz o
erro de previsão de volatilidade em **+10,9% de $R^2$ fora da amostra** sobre
o HAR linear, com o MAE caindo de 0,865 para 0,761. E os pesos são essenciais:
com pesos iguais o ganho cai para **+3,8%**.

Vale notar o que isso significa para o portfólio de submissões: **os seis
artigos atuais reportam, todos, resultados negativos.** Este é o único
resultado de método positivo que a pesquisa produziu, e um revisor cansado de
ler nulos pode recebê-lo melhor. O ângulo honesto é o que a própria
dissertação já adota — o ganho vem da metodologia quantílica, não do
sentimento —, o que o torna um artigo de previsão de volatilidade, não de PLN.

### A4 · O colapso de $P_0$ para $P_1$ — *melhor incorporar que publicar*

Subseção 4l. No pregão que reage, o ordenamento é perfeito e monotônico
(positiva 55,0%, neutra 53,2%, negativa 51,6%); no pregão seguinte ele se
dissolve (52,5%, 52,4%, 51,5%). É uma demonstração limpa de que o sentimento
**acompanha** o mercado em vez de antecedê-lo.

Publicá-lo à parte seria salame fatiado do artigo do RANLP, que trata do
mesmo nulo. A recomendação é incorporá-lo lá como evidência adicional.

### A5 · A quinta armadilha — *acréscimo ao position paper*

Subseção 4o: o recorte do corpus que maximiza a **associação** (empresa mais
petróleo, +23% de correlação) não é o que maximiza a **previsão** (empresa e
governança, cujo ganho cai de +1,06% para +0,03% quando se acrescenta o
petróleo). Os dois critérios não premiam o mesmo corte, e um trabalho que
escolha o corpus por correlação e reporte previsão está otimizando a coisa
errada.

Encaixe natural: **quinta armadilha** no *position paper* do DATA, que hoje
tem quatro. É do mesmo gênero e mede-se no mesmo corpus.

---

## 7. Ordem de ataque sugerida

1. **G2** (avaliação econômica) e **G3** (tabela de direção) — são troca de
   número por número, o dado correto está no repositório, e são o que um
   arguidor que abra os JSON encontra primeiro.
2. **G1** (veredito da H1) — é redação, mas toca resumo, *abstract* e dois
   capítulos; fazer de uma vez, com o veredito único já fixado.
3. **R1** (coorientador) — uma linha descomentada, e é a folha de rosto.
4. **G4** (as três bases) e **M1** (contagem de pregões) — a mesma tabela de
   reconciliação resolve os dois.
5. **G5** (teste de teto) — meia página nova, com números que já existem.
6. **M2** a **M8** e os reparos **R2** a **R8**.
7. Só então os artigos **A1**, **A2** e **A3**.

---

*Fontes: todo número deste parecer provém do arquivo citado ao lado dele. A
conferência mecânica é reproduzível por
`python Revisao_Dissertacao/conferir_numeros.py`, cuja saída está em
`Revisao_Dissertacao/conferencia_numeros.txt`.*
