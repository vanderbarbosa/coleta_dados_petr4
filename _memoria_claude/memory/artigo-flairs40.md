---
name: artigo-flairs40
description: "sétimo artigo, decidido em 10/12/2026; o portão é o resumo de 22/01/2027, não o prazo de 01/02"
metadata:
  node_type: memory
  type: project
  originSessionId: 08181b53-ca1d-41ae-a256-cc9d79527860
  modified: 2026-12-10T21:18:39.179Z
---

Decidido em reunião com os orientadores em 10/12/2026: submeter *full paper*
(6 páginas sem referências) ao **FLAIRS-40**, 24 a 27 de maio de 2027,
TradeWinds Resort, St. Pete Beach, Flórida. Pasta
`Artigos/Artigo_FLAIRS2027/`, plano em `PLANEJAMENTO.md`.

**O portão é 22/01/2027, não 01/02.** A submissão tem duas etapas e a chamada
é taxativa: sem o resumo registrado no EasyChair até 22/01, a submissão do
artigo em 01/02 fica impossível. Notificação em **09/03/2027** — o mesmo mês
da defesa. *Camera-ready* em 05/04. A conferência é presencial e exige um
autor fisicamente presente, mais um autor disposto a atuar como revisor.

**Quatro restrições do template** (`FLAIRS-Paper-Template.zip`, da própria
organização, extraído em `Artigos/Artigo_FLAIRS2027/template/`): papel
**letter**, não A4; o `flairs.sty` é **incompatível com `natbib`** e o `\cite`
nativo já produz "(Autor Ano)"; **seções não numeradas**
(`secnumdepth{0}`); e **sem número de página**, com aviso de *copyright*
obrigatório. Figuras devem funcionar em preto e branco.

**A revisão é duplo-cega**, e isso tem um efeito que passa fácil: **o
repositório público não pode ser citado na versão submetida** — um link do
GitHub identifica o autor num clique. Ver [[dois-repositorios-um-publico]].

**A tese aprovada** (a decisão central, tomada em 10/12): os orientadores
pediram demonstração de IA nos dois alvos, mas a direção não é previsível na
base atual (51,45% contra majoritária de 53,14%, binomial p=0,24). Em vez de
prometer previsão direcional, o artigo **mede o teto da direção** e **entrega
o ganho na volatilidade**. As duas contribuições de método:

- **O teste de teto de rótulo** — troca-se o rótulo do modelo pelo rótulo
  humano e repete-se a previsão. A direção não se move (50,91% contra base de
  52,8%, p=0,876), mas a volatilidade se move (razão 1,205, p=0,098). Mata a
  objeção que atinge todo resultado negativo: *"e se o classificador fosse
  melhor?"*
- **O comitê quantílico ponderado** — +10,92% de R²-OS sobre o HAR, contra
  +3,76% com pesos iguais, o que mostra que a ponderação é o mecanismo.

Nenhum experimento novo é necessário. Ver [[material-para-novos-artigos]].

**Pendências de 10/12/2026:**

- **A trilha.** Recomendação: **HYDRA** (*Heterogeneous Data, Uncertainty
  Reasoning and Applications*) — os três substantivos do nome são o artigo. O
  autor perguntou pela trilha do TradeWise, e **não foi possível verificar
  qual foi**: `journals.flvc.org`, DBLP e Semantic Scholar todos recusam
  cliente automatizado. A folha de abertura do PDF nomeia a trilha, então a
  decisão espera o download. Pesa a favor da HYDRA que a *Neural Networks and
  Data Mining* de 2025 foi **extinta** e a *Uncertain Reasoning* de 2025 é
  justamente a que **virou HYDRA**.
- **Três PDFs a baixar à mão**, em `referencia/`. O que mais importa é
  **TradeWise: Towards Context-Aware Stock Market Predictions with Sentiment
  and Political Insights** (Marpaung e Masterson, FLAIRS-38, 2025,
  `journals.flvc.org/FLAIRS/article/view/139025`) — previsão de ação com
  sentimento usando Random Forest, SVM e KNN, o mais próximo da pesquisa que
  existe nos anais.
- **Vigiar o artigo do RANLP**, que é o mais próximo dos seis anteriores: a
  FLAIRS proíbe submissão concorrente. A separação é real (RANLP usa o corpus
  da CVM; a FLAIRS usa o de imprensa, e o teto e o comitê não aparecem no
  RANLP), mas precisa estar escrita. Ver [[seis-artigos-por-pasta]].

**Aprendizado operacional:** o heredoc do bash nesta máquina **engole
contrabarras** mesmo com delimitador entre apóstrofos — `\\begin` chega ao
Python como `\begin`, que vira caractere de controle. Para escrever LaTeX, usar
a ferramenta de escrita de arquivo, não heredoc.

**Estrutura da pasta, a partir de 11/12/2026:** `comum/` guarda o estilo e o
.bib; `overleaf_en/` e `overleaf_pt/` sao **geradas** por `_gerar_artigo.py`,
um projeto Overleaf cada — ver [[entregas-docx-e-dois-idiomas]]. A pasta
`overleaf/` unica deixou de existir.

**Numero corrigido pela geracao a partir do JSON:** a razao de volatilidade
sob rotulo humano e 1,2049, que arredonda para **1,20** — os textos escritos
a mao traziam 1,21.

## Virada de 11/12/2026: a CVM entrou como terceiro rotulo

O autor rejeitou a primeira versao do abstract e da introducao, com tres
objecoes certeiras, e a terceira mudou o artigo:

1. **Abrir pelo contexto do mercado**, nao por afirmacao sobre a literatura.
2. **"Quem relata?"** — ver [[nada-afirmar-sem-fonte]].
3. **"Voce so fala do meu rotulo, nao dos comunicados da CVM, que considero
   mais importantes porque foram rotulados pelas proprias empresas."**

Ele estava certo, e por razao mais forte do que formulou. O teste de teto agora
tem **tres degraus de independencia crescente**: (1) o transformer, (2) a
anotacao humana de 300 itens — independente do modelo mas NAO do pesquisador —
e (3) a categoria declarada pela companhia emissora a CVM, independente dos
dois. A direcao falha nos tres; a magnitude responde nos tres. Nenhum revisor
pode dizer "um classificador melhor resolveria".

A tese passa a ser dita pelo regulador: a companhia avisa por obrigacao legal
que vem movimento, acerta o TAMANHO (1,3253, p ~ 1,2e-53) e e silenciosa sobre
a DIRECAO (p = 0,908). Ver [[cvm-estudo-de-evento]] para a norma conferida.

**RISCO ABERTO, decisao dos orientadores:** com a CVM dentro, tres artigos
usam a mesma base — DATA ("Magnitude sem direcao", onde a CVM e O OBJETO),
RANLP (onde e O CORPUS) e agora FLAIRS (onde e O TERCEIRO ROTULO, citado em
duas frases, sem reproduzir o estudo de evento). O FLAIRS proibe submissao
concorrente. Registrado na secao 7 do PLANEJAMENTO. **Levar antes de
submeter.**

Tamanhos apos a reescrita: abstract 220 palavras, introducao 976 (0,98 de
pagina). Orcamento rebalanceado na secao 6 — o corte sai do Related Work.

## Auditoria do abstract revisado, 11/12/2026

O autor humanizou o abstract e pediu conferencia. **Doze de dezesseis valores
conferiam**; os quatro desvios valem como armadilhas permanentes.

**1. O 52,22% e um numero VIVO e errado no lugar errado.** Nao e invencao: esta
em `Mestrado_PETR4/modelo_meta.json` e impresso na `tab:resultados_direcao` do
Capitulo 4. Mas a fonte unica da direcao e
`resultados_significancia_petr4.json` — **653 pregoes, 51,45%, 336 acertos,
p = 0,2406** —, que e o arquivo cujo binomial e McNemar conferem (achado G3 do
parecer). O abstract tinha pego a acuracia de uma rodada e o n e o p de outra.
**Enquanto a tabela do Cap. 4 nao for corrigida, artigo e dissertacao vao
discordar sobre o mesmo modelo.** Esse numero vai voltar a aparecer: conferir
sempre contra o JSON, nunca contra o capitulo.

**2. O p = 0,24 e contra 50%, nao contra a classe majoritaria.** Escrever
"nao supera a majoritaria (51,45% contra 53,14%, p = 0,24)" faz o leitor ler o
p como teste contra 53,14%. Separar sempre as duas comparacoes.

**3. No `resultados_vol_quantilica_petr4.json`, Q0 e SEM sentimento e Q1 e COM.**
O texto comparava `Q0_quantil_pesos` (10,92) com `Q1_pesos_iguais_sent` (3,76),
que diferem em DUAS coisas. O par limpo e `Q1_quantil_pesos_sent` (10,87) contra
`Q1_pesos_iguais_sent` (3,76) — so o peso muda. Os dois arredondam para 10,9%,
por isso o erro era invisivel.

**4. Duas regras do FLAIRS que eu nao conhecia**, em
`template/formatting-instructions-latex.v2.2026.tex` **linha 315**: resumo de
**no maximo 250 palavras** e, em negrito, **"Do not include references in your
abstract!"**. O resumo estava com 313 palavras e citava duas obras. Ficou com
242 (EN) e sem citacao nenhuma; a CVM e o FinBERT-PT-BR passam a ser citados na
introducao. **A versao PT nao respeita o limite de proposito** — nao se submete.

**Pendente de decisao dos orientadores:** "deslocam de forma expressiva a
magnitude" e carregado pelo numero da CVM (p ~ 1e-53); o do rotulo humano e
apenas marginal (1,20, p = 0,0984, n = 176). Tres redacoes propostas na secao 4
de `AUDITORIA_ABSTRACT.md`; a recomendada marca a assimetria no proprio resumo.

**Saida nova, pedido do autor:** `overleaf_abstract_en.zip` e
`overleaf_abstract_pt.zip` — titulo, resumo e referencias, uma pagina, para
circular entre os orientadores a parte pronta. Geradas pelo mesmo
`abstract()` do artigo, por `gera_so_abstract()`. A lista de referencias sai de
um `\nocite` com as dez chaves ja citadas, para a bibliografia poder ser
conferida junto; **o projeto de submissao nao leva esse `\nocite`**. Cada pasta
traz tambem `abstract.tex`, so o bloco, para colar em projeto que ja exista.

**Correcao de infra que vale para os sete artigos:** virgula decimal em modo
matematico saia com espaco ("0, 24"), porque o LaTeX trata "," como pontuacao.
`_render_latex.py` agora cerca com chaves toda virgula entre digitos.

## Por que o artigo e UM arquivo so (pergunta do autor, 11/12/2026)

Ele estranhou que o projeto do FLAIRS nao tem um .tex por secao, como a
dissertacao tem por capitulo, e achou que teria de reimportar o projeto a cada
correcao. Duas respostas:

**`\input` e PROIBIDO pelo FLAIRS.** E o primeiro item da lista "Illegal
Commands" em `template/formatting-instructions-latex.v2.2026.tex`, linhas
179-186 (junto com `\vspace` perto de secao, `\addtolength`, `\columnsep` e
`\topmargin`). Como e `\input` que faz a separacao por capitulo funcionar, o
artigo **tem** de ser um arquivo so. Nao e escolha de desenho.

**Nao e preciso reimportar o projeto.** No Overleaf, arrastar o `main.tex`
para dentro sobrescreve o arquivo e preserva historico, comentarios e os
convites. So dois arquivos mudam alguma vez: `main.tex` e `references.bib`
(mexer no `flairs.sty`/`.bst` e motivo de rejeicao).

E mesmo que fosse permitido seria pior: na dissertacao ele edita um capitulo a
mao e sobe um arquivo; aqui o gerador reescreve o texto inteiro a cada rodada,
entao sete arquivos significariam subir sete em vez de um. Quem faz o papel da
separacao e o proprio `_gerar_artigo.py`.

## Titulo, autoria e metadados (11/12/2026, depois da 1a compilacao)

**Titulo escolhido** pelo autor, entre os tres do PEDACO_1 — o que nomeia o
RESULTADO, nao o metodo:

  EN: "Direction Has a Ceiling, Volatility Has a Gain: Machine Learning on
      Financial News for a Brazilian Equity"
  PT: "A direcao tem um teto, a volatilidade tem um ganho: aprendizado de
      maquina sobre noticias financeiras para um ativo brasileiro"

O descartado, "Model Capacity Is Not the Constraint", era mais forte mas
deixava a volatilidade fora — e a volatilidade e o unico ganho real.

**O FLAIRS-40 exige nome e filiacao ANONIMIZADOS na submissao** (confirmado na
chamada do evento). Por isso autor e filiacao agora sao POR IDIOMA em
`_render_latex.gerar` (aceitam `{"en":..., "pt":...}`): a EN fica anonima ate
a camera-ready, a PT traz os tres nomes e o PPGIa/PUC-PR. O autor estranhou o
"Anonymous Author(s)" no PDF — na versao de submissao nao era erro.

**A tarja vermelha "VERSAO EM PORTUGUES" saiu da pagina** e virou comentario no
topo do main.tex. O aviso serve no arquivo, que e por onde alguem submeteria
por engano; na pagina so atrapalhava a leitura dos orientadores.

**Metadados do PDF tem de ser ASCII puro** — "no LaTeX code or non-ASCII
characters (including accented characters)", linha 146 das instrucoes. O
titulo em portugues quebrava isso so por ter acento. `_render_latex._ascii()`
agora converte titulo e autores no bloco `\pdfinfo`, mantendo o acento na
pagina. Vale para os sete artigos.

## Onde o artigo parou em 15/12/2026 (para retomar noutra máquina)

**Escrito e revisado:** título, resumo e introdução. **Tudo o mais é marca de
lugar** — em `_gerar_artigo.py`, as seções de "Related Work" em diante trazem
só um `("p0", "//Piece N.//")`. A próxima tarefa é o **Pedaço 3: Related Work
e Data**, que já tem o escopo anotado no próprio marcador: os dois corpora
lado a lado e a tabela que reconcilia as amostras de avaliação (653, 491 e 795
pregões de teste, porque elas diferem por alvo). Três chaves do `.bib` ainda
não citadas esperam esse pedaço: `parkinson1980`, `hansen2005` e
`bodilsen2025`.

**O resumo passou pelo parecer do Prof. Emerson** (12/12/2026), com os três
pedidos aplicados um a um: contribuição explícita ("Our contribution is", na
terceira frase), texto menor e menos dados (de dezesseis valores para sete).
Está documentado no `docstring` de `abstract()` e na seção 9 de
`AUDITORIA_ABSTRACT.md`.

**Tamanhos medidos em 15/12/2026**, direto do `_gerar_artigo.py`:

- resumo EN **207 palavras** na contagem bruta — dentro do limite de 250;
- resumo PT **244** — não se submete, é para ler;
- introdução **910 palavras** na contagem estrita e **944** como sai impressa,
  com as citações expandidas em "(Autor Ano)", em 8 parágrafos mais os três
  marcadores de contribuição.

**Divergência a conferir antes de fechar o orçamento de páginas:** em
12/12/2026 ficou registrado que a introdução tinha 864 palavras depois do
corte. A medição de hoje dá 910 estritas. O texto cresceu depois daquela
contagem — entraram as frases do DRI e a terceira contribuição foi
reescrita —, então **o orçamento da seção 6 do PLANEJAMENTO está defasado** e
precisa ser refeito com os números de hoje. Não reaproveitar o 864.

**O autor parou de editar o Overleaf à mão** (declarado em 12/12/2026): "ok,
não vou mais alterar diretamente no overleaf". Toda mudança de texto passa
pelo `_gerar_artigo.py`. Isso importa porque a edição à mão dele no resumo PT
se perdeu na primeira regeração — ver a seção 11 da `AUDITORIA_ABSTRACT.md`.

**A objeção dos professores ao rótulo humano já está respondida no texto**, e
não pela defesa da anotação dele: o terceiro degrau é a categoria que a própria
companhia declarou à CVM, atribuída pelo Diretor de Relações com Investidores
— um profissional de finanças, sob dever legal, antes deste estudo e sem
conhecê-lo. Especialista contratado ficaria ENTRE o segundo e o terceiro
degrau, e os dois extremos falham na direção; por isso a conclusão do artigo
não depende da qualidade da anotação do autor, e a rotulagem manual suspensa
não bloqueia este artigo. Ver a seção 12 da `AUDITORIA_ABSTRACT.md` e
[[conjunto-ouro-quatro-rotulos]].

**Decisão ainda aberta para os Resultados:** o experimento que o autor imaginou
— a CVM como atributo, rotulada pelo mesmo BERT — **já está rodado** em
`CVM/dados/pesquisa_com_cvm.json`: fusão + CVM chega a 54,36% (SVM-RBF), a
única configuração acima da majoritária de 53,14%. Mas o McNemar dá p = 0,162,
a AUC é 0,489 (abaixo de 0,5) e **o arquivo é de outra rodada** — a fusão ali
vale 52,53/52,83, não 51,45. Citar 54,36% ao lado de 51,45% repetiria o erro
G3. Se entrar nos Resultados, ou se reconcilia a rodada, ou cada valor declara
a sua procedência na tabela.

## Revisão da introdução e do resumo, 22/12/2026 (máquina nova)

**Pergunta do autor ao revisar:** "usamos os encoders de Bollen, Schumaker e
TradeWise? Por que eles tiveram acurácia tão maior? Não dá para usar os mesmos?"
Resposta: nenhum dos três usou transformer (léxico, saco de palavras, VADER);
os números altos vêm do desenho — Bollen 13/15 pregões sobre índice, refutado
por Lachanski e Pav (2017); Schumaker preço a 20 min, melhor entre esquemas;
TradeWise operações de set–dez/2024, modelo de 70% com atributos NÃO
divulgados (li o PDF em `referencia/`). E o teste de teto já mostra que nem o
rótulo perfeito acerta a direção. **A explicação entrou na própria introdução**,
no parágrafo que cita os três — é onde o revisor faz a mesma pergunta. Nova
chave no `.bib`: `lachanski2017` (copiada do `.bib` da qualificação, onde é
`lachanski_shy_2017`). Ver [[numeros-altos-da-literatura]].

**Quatro afirmações corrigidas**, achadas conferindo o texto contra os scripts:

1. "A pipeline é mantida fixa" era FALSO: o degrau humano roda numa regra de
   decisão simples (`src/sentimento/testar_teto_do_classificador.py`, 165
   pregões), não no SVM/XGBoost; a CVM é estudo de evento em 54 companhias.
   Agora: "a pergunta é mantida fixa".
2. "Os mesmos rótulos deslocam a magnitude" era FALSO para o degrau 1 (razão
   0,965, p = 0,502). Agora em gradação: nada / marginal (1,20, p = 0,098) /
   forte (CVM 1,33). **Corrigido também no resumo** — que já tinha passado
   pelo Emerson; avisar a ele da mudança.
3. Retorno anormal nulo vale para Fato Relevante (p = 0,91); Comunicado ao
   Mercado tem p = 0,027. O texto diz "fato relevante".
4. "Teste em cada comparação" → "cada comparação principal com seu teste".

**Tamanhos:** resumo EN 219 palavras brutas (limite 250); introdução ~1.150
(era ~910). O corte de página sai do Related Work, que não precisa mais
discutir esses três trabalhos.

**Risco aberto:** a frase sobre os atributos não divulgados do TradeWise é
fato do artigo deles, mas o texto será lido no mesmo evento. O autor pode
pedir para suavizar.

**BLOQUEIO NESTA MÁQUINA:** faltam em `Mestrado_PETR4/` os JSONs
`resultados_significancia_petr4.json`, `teto_do_classificador.json` e
`resultados_vol_quantilica_petr4.json` (o `.gitignore` exclui
`Mestrado_PETR4/*`; busca em C:\Mestrado, Documentos, Downloads, Desktop e
OneDrive não achou). A geração de 22/12 usou um script de substituição com os
valores JÁ impressos no `main.tex` versionado, e antes conferiu que ele
reproduzia o `main.tex` byte a byte nos dois idiomas. Trazer os JSONs da outra
máquina e rodar `python _gerar_artigo.py` de novo.

**Segunda revisão, do próprio autor, no mesmo 22/12:** ele reescreveu título,
resumo e introdução em PT; a EN foi traduzida dele. Título novo: "A direção
encontra um teto, a volatilidade revela um ganho" / "Direction Meets a
Ceiling, Volatility Reveals a Gain". Seis ajustes meus, tabela na seção 8 do
`PEDACO_2_introducao.md`. Os dois que valem como armadilha:
- **Nunca "Seção N"**: o FLAIRS não numera seções.
- **"Uma empresa só tem poucos fatos relevantes para inferência" é FALSO**: os
  537 FR da PETR4 dão magnitude significativa sozinhos (petr4_em_foco.json).
Resumo EN foi a 253 palavras e voltou a <=250 cortando quatro expressões. O
autor reintroduziu 53,14% e 3,8% no resumo, contra o pedido do Emerson de menos
dados — decisão dele, avisar o Emerson.

## Pedaço 3 escrito em 22/12/2026: Related Work e Data

Detalhes e fontes em `PEDACO_3_trabalhos_relacionados_e_dados.md`. O que vale
lembrar:

- **A volatilidade do comitê é |log-retorno|, NÃO Parkinson** (script 10,
  `RV = Log_Retorno_Pct.abs()`). O Parkinson e os 795 pregões são da análise
  do ISM, que o artigo não reporta. `parkinson1980` saiu do `.bib`.
- Tabela 1 (reconciliação): 653 direção / 183 e 165 teto / 491 comitê / 4.470
  FR em 54 companhias / 537 da PETR4. O gerador **confere** 653 = último quarto
  de 2.612 e 491 = último quarto de 1.964 — o 2.612 não tem JSON (vem do Cap. 3
  da qualificação).
- Janela de estimação −120/−21 é lida de `CVM/03_estudo_de_evento.py`; período
  da CVM, de `numeros_artigo1.json`.
- Novas chaves: tetlock2007, loughran2011, araci2019, huang2023,
  halouskova2025 (copiadas do `.bib` da qualificação); hansen2005 e
  bodilsen2025 passaram a ser citadas.
- **Defeito corrigido em `Artigos/_render_latex.py`, vale para os 7 artigos:**
  a legenda (`leg`) saía fora do `\end{table}` → "caption outside float". Na
  PT, `\tablename`/`\figurename` em português.
- **AS DUAS SAFRAS (resolvido em 22/12):** 205.697 NÃO é filtro de 261.960.
  São dois períodos: 2018–2025 (205.716 → 205.697 pela limpeza leve,
  `docs/DOCUMENTACAO_BASES.md`) e 2016–2026 (262.042 → 261.960, Cap. 3 da
  dissertação via `PARECER.md` M2, `_merge_noticias.py`). **A direção (653,
  51,45%) é da safra 2016–2026** → o artigo cita 261.960 no resumo, na 3ª
  contribuição e nos Dados; conjunto-ouro e auditoria notícia a notícia são
  2018–2025. Tabela 1 tem coluna Período. **O comitê quantílico (491/1.964) é
  provavelmente 2018–2025, NÃO CONFIRMADO** — `PERIODO_VOL` no gerador e "(?)"
  na tabela até conferir o JSON da outra máquina; se o autor quiser safra
  única, rodar de novo o script 10 em 2016–2026.
- **Pendentes com o autor:** Mino e
  Williamson (2025) é revisão ou estudo empírico (o título diz revisão);
  conferir no Overleaf se a Tabela 1 cabe numa coluna (não há LaTeX nesta
  máquina).
- Próximo: Pedaço 4, Method.

**Entregáveis versionados a pedido do autor (22/12):** os `.docx` e `.zip` do
resumo e da introdução, apesar do `.gitignore`, foram adicionados com
`git add -f`.

## Related Work na versão do autor (24/12/2026)

O autor reescreveu Trabalhos relacionados em três subseções (sentimento e
direção; representação, ML e Brasil; volatilidade e quantílica). Entrou com
correções; tabela completa na seção 5 de `PEDACO_3_trabalhos_relacionados_e_dados.md`.

- **O parágrafo Bollen/Schumaker/Masterson saiu da introdução** e foi para o
  Related Work (repetiria o texto). Na introdução ficou uma ponte e a linha
  de base majoritária.
- **Afirmações sem fonte removidas:** Tetlock com volatilidade (o resumo dele
  fala em volume), Corredor "em crises" (só a tabela-resumo do Cap. 2 diz
  isso), Calomiris "risco político", Nizer "modelos econométricos".
- **Narde et al. e Cardoso e Nakane fora:** as entradas do .bib da
  dissertação não têm ano; o 2024 só está na tabela-resumo do Cap. 2.
- **Parkinson, QLIKE e Diebold-Mariano fora:** o comitê usa |log-retorno|,
  MAE e R²-OS. Citar o padrão que não aplicamos convida a pergunta.
- **O comitê é adaptação de Silva (2018)** (pesos variáveis nos quantis), e
  os pesos são o inverso do MAE **na validação**. O próprio script 10 diz
  isso. O Related Work agora atribui.
- 23 referências novas no `comum/references.bib`; o artigo cita 41.
- **Espaço medido:** compilado com o Tectonic (acessibilidade desligada só na
  cópia), o EN fecha em 6 páginas no total, e o corpo termina na página 4.
  Sobram cerca de 2,4 páginas para Método, Resultados, Discussão e Conclusão.
  Se faltar espaço, cortar primeiro a fusão de dados e a lista de
  classificadores do 2.2. **A Tabela 1 cabe** (nenhuma linha estoura a
  margem): pendência resolvida.

## Introdução do autor e Pedaço 4, Método (24/12/2026)

**Introdução:** entrou o que ficou melhor na versão nova do autor (o
parágrafo dos números altos em uma frase, a enumeração (i)-(iii) dos
degraus, a contribuição 1 enxuta). Duas regressões dele, corrigidas pela
segunda vez:
- "volume de fatos de um emissor é restrito para inferência" (a PETR4 tem 537
  FRs, com magnitude significativa);
- "retorno anormal nulo no dia do evento", sem dizer fato relevante (o CM tem
  p = 0,027).
Mais duas: a safra 205.697, quando o certo é 261.960, e a promessa de teste em
toda comparação. **O comitê não tem teste de significância**; a contribuição 3
agora diz isso. Se ele voltar a escrever essas frases, apontar de novo.

**Método escrito.** Parâmetros lidos dos scripts por expressão regular
(`_ler()` no gerador). Quatro achados, agora declarados no texto e em
`PEDACO_4_metodo.md`:
1. **A GARCH(1,1) é estimada na série inteira** (script 04), e o preditor de
   volatilidade defasado usa parâmetros que viram o teste. Atinge os dois
   modelos igualmente. A correção definitiva é reestimar só no treino.
2. **Duas rodadas de direção.** O script 04 (SVM e XGBoost com seleção pela
   AUC de validação) dá 52,22% (`modelo_meta.json`); o script 06 (XGBoost
   fixo, 300 árvores) dá os 51,45% e os testes. **Os números do SVM estão em
   `resultados_modelos_petr4.csv`, que falta nesta máquina**; sem eles, o
   "SVM" do resumo fica sem sustentação nos Resultados.
3. **O contraste de magnitude difere entre os degraus**: negativa contra
   positiva no conjunto-ouro, evento contra dia comum na CVM. A gradação
   0,965 → 1,20 → 1,33 não está na mesma escala; o texto declara.
4. **A notícia das 17h em diante vai para o dia de calendário seguinte**, e
   não para o pregão seguinte. A de fim de semana se perde. A seção de Dados
   foi corrigida.

**Espaço:** com o Método, o EN tem 7 páginas no total, e o corpo termina em
cerca de 3/4 da página 5. **Falta perto de uma página** para Resultados,
Discussão e Conclusão. O corte recomendado é Trabalhos Relacionados (1.050
palavras, contra 0,55 página orçada): fusão de dados, a lista de
classificadores e a de representação textual. A decisão ficou com o autor.

Próximo: Pedaço 5, Resultados, depois de decidir o corte.

## Related Work enxuto e Pedaço 5, Resultados (24/12/2026)

- **Related Work cortado** para 3 subseções, ~511 palavras EN (Sentiment and
  Directional Prediction; Text Representation and the Brazilian Case;
  Volatility Modelling). Saíram 15 referências que não sustentam nenhuma das
  três teses (Corredor, Gross-Klussmann, Nguyen, Fernández-Gavilanes,
  Ballings, Nobre, Omuya, Vargas, Carta, Wang, Barak, Li2014, Huang, Nizer,
  Oliveira). Ficam no .bib, não impressas. CHAVES_CITADAS = 26.
- **Resultados escritos**: Direção (fusão 51,45% < majoritária 53,14%; McNemar
  53×52 p=1; rodada AUC 52,22%) + Tabela 2 (teto: Transformer, Humano, CVM
  todos FR, CVM FR PETR4; colunas n, p dir., razão, p mag.); Magnitude + Tabela
  3 (comitê; sentimento não ajuda; estimativa pontual sem teste).
- **Gerar nesta máquina:** `python Artigos/Artigo_FLAIRS2027/_gerar_com_substituto.py`
  (versionado). Substitui os 3 JSONs ausentes por valores registrados; o JSON
  real tem precedência se voltar ao disco.
- **Correção:** o substituto antigo (scratchpad) trocava R²-OS do comitê.
  Certo: Q0 (sem sent.) = 10,92, Q1 (com) = 10,87 — única ordem coerente com
  ganho_sentimento −0,05% = 1 − SSE_Q1/SSE_Q0. Impresso 10,9 nos dois.
- `_render_latex.py`: "<" e ">" escapam para \textless{}/\textgreater{} (OT1
  imprimia "¡0,001"). `_bib.py`: √(2/π), σ, τ, π, chaves e expoentes
  sobrescritos no Word.
- **Espaço:** 6 págs, 0 overfull, corpo termina na pág. 5 linha ~90/105 →
  ~1,1 pág. para Pedaço 6 (Discussão e Limitações + Conclusão).
- Pedaço 6 deve cobrir: teto da direção; discricionariedade do DRI; GARCH na
  série inteira; ativo único; comitê sem teste (DM é o 1º reforço); contrastes
  de magnitude em escalas diferentes; notícias de fim de semana perdidas; o
  que generaliza.
- Pendente com o autor: CSV do SVM (ou tirar SVM do resumo), 3 JSONs,
  PERIODO_VOL.

## Pedaço 6 e auditoria final — ARTIGO COMPLETO (28/12/2026)

- **Discussão e Limitações** (~440 palavras EN, três blocos com abertura em
  negrito: por que a direção tem teto / o que é o ganho na volatilidade /
  limitações) e **Conclusão** (~200). Nenhum número novo.
- **SVM resolvido:** números da `tab:resultados_direcao` do Cap. 4 (SVM
  fusão 51,91% AUC 0,518; só preço 51,91% AUC 0,484). O gerador lê a tabela
  (`_linha_cap4`) e confere a linha do XGBoost contra `modelo_meta.json`
  (52,22/0,514); para se divergir.
- **PERIODO_VOL resolvido = 2018–2025:** base 2018–2025 tem 1.986 pregões
  (Cap. 4 tab:descritiva); script 10 descarta 22 linhas (RV22) → 1.964 = n.
  Conferência aritmética no gerador. "(?)" saiu da Tabela 1.
- **Resumo corrigido** (avisar o Emerson): "o ganho vem da ponderação, e não
  do texto"; "barreira na quase-eficiência" → "barreira no alvo, não no
  algoritmo". 248 palavras EN. Introdução ganhou a mesma ressalva.
- **.bib:** `{\v{S}}tefan` (BibTeX 8 bits cortava "Š" → "�."); `_bib.py`
  converte \v{S}/\v{s}/\v{C}/\v{c}.
- **Espaço:** 7 págs no total, corpo termina no meio da pág. 6, referências
  6–7; 0 overfull. Folga ~meia coluna — reservar para os orientadores.
- **Regras FLAIRS conferidas** (tabela em PEDACO_6 §3): anônimo, sem
  agradecimentos na EN (bolsa? perguntar, não inventar), copyright do sty.
- **Tectonic:** o scratchpad perdeu o .exe e o flairs.bst da cópia `flen`;
  reextrair de `scratchpad/tectonic/t.zip` e copiar o .bst de overleaf_en.
- Divergência FORA do artigo: Cap. 4 diz "340 de 652"; JSON 336/653.
- Falta: leitura do autor e orientadores; 3 JSONs; decisão RANLP/DATA;
  EasyChair 22/01/2027.

**28/12/2026, fim do dia:** o autor vai ler o artigo e validar na máquina de
casa antes de enviar aos orientadores. Roteiro completo em
[[flairs40-validacao-em-casa]]. Valores registrados agora em
`_valores_registrados.py` (fonte única do substituto e do validador).

**30/12/2026 — revisão do autor (7 ponderações).** Todas procedem; análise em
`PEDACO_7_revisao_do_autor.md`. Correções de fato achadas na conferência:
- o escore é sigmoide, e não softmax (o bug do `problem_type`);
- o anotador leu manchete e resumo; o modelo, só a manchete.

GARCH no treino e teste formal do comitê ficam para o script 14, que roda em
casa (ver [[flairs40-validacao-em-casa]]). O gerador tem dois estados
(`dados/revisao_flairs.json`). Cortes: Introdução −21%, Trabalhos
Relacionados −21%; o saldo é neutro pelas adições, e o PDF cabe nas 6
páginas. Tectonic: na cópia `flen`, comentar
`\usepackage[tagged, highstructure]{accessibility}` no flairs.sty, porque o
XeTeX não o aceita.
