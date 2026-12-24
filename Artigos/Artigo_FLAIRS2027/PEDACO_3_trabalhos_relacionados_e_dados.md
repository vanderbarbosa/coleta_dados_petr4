# Pedaço 3 — Trabalhos relacionados e Dados (22/12/2026)

**Onde está o texto:** em `partes/02_trabalhos_relacionados/` e `partes/03_dados/`
(Word e Overleaf, nos dois idiomas), e no artigo inteiro, `ARTIGO_PT.docx`. Este
documento não repete o texto: diz de onde vem cada afirmação e o que você
precisa decidir.

**Tamanho medido no `main.tex`:** Trabalhos relacionados com cerca de 330
palavras em inglês (o plano previa 0,55 de página, ~550); Dados com cerca de
530 palavras mais a Tabela 1 (o plano previa 0,70). A folga dos Trabalhos
relacionados compensa a introdução, que cresceu na sua revisão.

---

## 1  O que cada parágrafo afirma, e a fonte

| Afirmação | Fonte no repositório |
|---|---|
| Tetlock (2007): medida diária de pessimismo a partir de uma coluna do *Wall Street Journal* | RSL da qualificação (`datasets_refino/`, coluna Fonte_Noticias); `.bib` da qualificação |
| Loughran e McDonald (2011): dicionários de uso geral leem mal documentos financeiros | `.bib` da qualificação; Cap. 2 |
| FinBERT de Araci (2019), ajustado; FinBERT de Huang, Wang e Yang (2023), pré-treinado em corpus financeiro | memória `encoders-ingles-levantamento` (levantamento de 13/08/2026) |
| HAR com três médias (diária, semanal, mensal) | definição do próprio modelo; é o que `10_volatilidade_quantilica_petr4.py` usa (RV1, RV5, RV22) |
| Hansen e Lunde (2005): nada supera com clareza o GARCH(1,1) em câmbio | título e resultado do próprio artigo (`.bib`) |
| Bodilsen e Lunde (2025) e Halousková e Lyócsa (2025) superam o HAR com notícias | memória `onde-a-literatura-nos-supera` — os dois trabalhos que superam esta pesquisa de forma legítima |
| Cinco portais, alinhamento das 17h, conjunto-ouro estratificado | `Exame_qualificacao/.../capitulos/3-metodologia.tex` |
| Volatilidade = valor absoluto do log-retorno | `src/modelagem/10_volatilidade_quantilica_petr4.py`, linha `df["RV"] = df["Log_Retorno_Pct"].abs()` |
| Corte único 60/15/25, não *walk-forward* | os dois scripts (`int(n*0.60)`, `int(n*0.75)`) e o CLAUDE.md |
| Janela de estimação de −120 a −21 | lida pelo gerador de `CVM/03_estudo_de_evento.py` |
| Período da CVM, 01/2018 a 08/2026 | `CVM/dados/numeros_artigo1.json` |
| 20.421 coletados, 16.437 no estudo, 4.470 FR, 11.967 CM, 537 da PETR4 | `CVM/dados/funil_de_dados.json` e `petr4_em_foco.json` |
| 183 e 165 pregões no teto | `teto_do_classificador.json` (ausente nesta máquina; valores do `PLANEJAMENTO.md`) |
| 491 de 1.964 pregões no comitê | `resultados_vol_quantilica_petr4.json` (idem) |

**Os dois números sem JSON próprio estão conferidos pelo gerador.** O total de
2.612 pregões não está em nenhum JSON — vem do Cap. 3 da qualificação. Para não
ficar solto, o gerador **para com erro** se o teste da direção (653) não for o
último quarto de 2.612; o mesmo para 491 contra 1.964.

---

## 2  Três achados desta etapa

**1. A volatilidade do comitê não é o Parkinson.** O plano dizia "Parkinson" e
"795 pregões". Lendo o script, o comitê quantílico mede a volatilidade pelo
valor absoluto do log-retorno. O Parkinson só entra numa outra análise, a do
ISM com 795 pregões (`previsao_volatilidade_ism.json`), que o artigo não
reporta. Por isso a Tabela 1 não traz o 795, e a referência de Parkinson (1980)
saiu do `.bib`. **Se você quiser essa análise nos Resultados, ela volta — mas
com a sua base e o seu estimador declarados.**

**2. O renderizador do LaTeX tinha um defeito que valia para os sete
artigos.** A legenda saía *depois* do `\end{table}`, e isso é erro de
compilação ("caption outside float"). Corrigido em `Artigos/_render_latex.py`:
a legenda entra dentro da tabela ou da figura. Na versão PT, a legenda agora diz
"Tabela" e "Figura", e não "Table" e "Figure".

**3. A tabela foi feita para caber numa coluna.** Sem LaTeX nesta máquina, não
pude compilar. As células são curtas de propósito, e a unidade de *n* está na
legenda. **Confira no Overleaf se ela não estoura a coluna.**

---

## 3  O que você precisa confirmar

1. ~~De 261.960 para 205.697 notícias: qual é o filtro?~~ **Resolvido no
   mesmo dia — não é filtro, são duas safras** (seção 4 abaixo).
2. **"Rotuladas à mão".** O texto não diz quem rotulou, por causa da revisão
   duplo-cega. Na versão final, ou na dissertação, vale dizer.
3. **Mino e Williamson (2025)** ficaram de fora: o título do arXiv diz que é uma
   *revisão*, e a memória o trata como estudo empírico. Antes de citar, é
   preciso abrir o PDF.

---

## 4  As duas safras do corpus (22/12/2026, depois da sua pergunta)

O 205.697 e o 261.960 não são um filtro um do outro: são **dois períodos de
coleta**.

| Safra | Coletadas | Depois da limpeza | Fonte | Quem usa |
|---|---|---|---|---|
| 2018–2025 | 205.716 | **205.697** (sai título vazio ou com menos de 15 caracteres) | `docs/DOCUMENTACAO_BASES.md`, seções 1 e 2 | conjunto-ouro (datas de 2018 a 2025, lidas do `.xlsx`), auditoria notícia a notícia (1.989 pregões) |
| 2016–2026 | 262.042 | **261.960** (mesma limpeza + duplicatas entre portais, `_merge_noticias.py`) | Cap. 3 da dissertação, citado no `Revisao_Dissertacao/PARECER.md`, item M2 | modelo de direção (2.612 pregões; teste de 14/11/2023 a 29/06/2026, `modelo_meta.json`) |

**O que mudou no artigo:**

- **Resumo, introdução (3ª contribuição) e Dados** citavam 205.697 como o corpus
  do classificador de direção. O classificador é da safra 2016–2026: agora o
  texto diz **261.960 notícias (2016–2026)**. Resumo EN com 248 palavras.
- **Dados** mostra o funil das duas safras e diz qual análise usa qual.
- **Tabela 1** ganhou a coluna **Período**, uma por análise.

**Ainda aberto — o período do comitê quantílico.** Os 1.964 pregões batem com
a base de 2018–2025 (que tinha cerca de 1.986, menos as defasagens de 22 dias),
mas o `resultados_vol_quantilica_petr4.json` não está nesta máquina e não grava
o período. O texto e a tabela marcam **"2018–2025 [a confirmar]"** e **"(?)"**.
Para fechar: trazer o JSON, conferir, e trocar `PERIODO_VOL` no gerador (e
tirar o "(?)" da Tabela 1). **Se for 2018–2025 e você quiser uma safra só, o
comitê precisa ser rodado de novo em 2016–2026** — o script é
`src/modelagem/10_volatilidade_quantilica_petr4.py`.

**Vale também para a dissertação:** é o item M2 do parecer. O Cap. 3 precisa da
mesma tabela de funil, e `CVM/34_petr4_em_foco.py` ainda diz "o Capítulo 4
sobre o corpus de 261.960 notícias", quando o Cap. 4 usa as duas safras.

---

## 5  A sua versão de Trabalhos relacionados (24/12/2026)

Você reescreveu a seção em três subseções. A estrutura ficou, e a seção
passou a cobrir o que a versão de 22/12 não cobria: a fusão de dados, a
linha brasileira (Nizer, Silva) e a evolução dos classificadores. Antes de
entrar no artigo, cada afirmação foi conferida contra a prosa do Cap. 2 da
dissertação, as memórias do projeto e o script do comitê.

### 5.1 Correções de conteúdo

| Onde | Sua versão | Problema | Como ficou |
|---|---|---|---|
| 2.1, Tetlock (2007) | pessimismo antecede queda **e elevação da volatilidade** | a volatilidade não está no resumo do artigo nem tem fonte no repositório | queda seguida de reversão, e pessimismo extremo antecede **volume** elevado (o que o resumo afirma) |
| 2.1, Corredor et al. (2013) | efeitos assimétricos **mais pronunciados em crises** | só a tabela-resumo do Cap. 2 diz isso; a prosa do mesmo capítulo e o título do artigo falam em características do ativo e fatores do país | quatro mercados europeus; a intensidade depende do ativo e do país |
| 2.1, Calomiris e Mamaysky (2019) | sensibilidade maior **por risco político** | a fonte fala em incerteza institucional, não em risco político | efeito mais forte em emergentes, sem o mecanismo |
| 2.1, 2º parágrafo | Bollen, Schumaker e Masterson | o parágrafo é quase literal ao da introdução; o artigo repetiria o mesmo texto duas vezes | **movido da introdução para cá**; na introdução ficou uma ponte de uma frase e a linha de base majoritária |
| 2.2, Henrique et al. (2019) | predominância de SVM, florestas e *gradient boosting* | a dissertação só atribui à revisão as SVM entre as mais adequadas | SVM entre as técnicas mais adequadas |
| 2.2, Nizer (2011) | BoW/TF-IDF **e modelos econométricos** | os modelos econométricos não aparecem na fonte | só BoW e TF-IDF |
| 2.2, Narde et al. e Cardoso e Nakane | 2024 | as duas entradas do `.bib` da dissertação **não têm ano**; o 2024 só aparece na tabela-resumo | **ficaram de fora**: data sem fonte não entra (regra 1) |
| 2.3, Parkinson, QLIKE, Diebold-Mariano | citados como padrão de avaliação do HAR | o comitê do artigo não usa nenhum dos três (proxy \|log-retorno\|, MAE e R²-OS); o arguidor perguntaria "por que não aplicaram?" | **saíram** |
| 2.3, última frase | comitê ponderado pelo **inverso do erro fora da amostra** supera o HAR por **margem substancial** | (a) os pesos são o inverso do MAE na **validação**, não fora da amostra; (b) é resultado, e resultado vai em Resultados, com número; (c) a frase deixava entender que o texto produz o ganho, quando o planejamento diz o contrário | o comitê é apresentado como **adaptação do desenho de Silva (2018)**, que obteve o ganho em volatilidade com quantis de pesos variáveis, e a seção só anuncia o teste |
| 2.3, Halousková e Lyócsa | — | a versão anterior dizia que eles têm o que nós não temos (dados intradiários, 404 ativos); a sua não dizia | o balanço volta (memória *onde-a-literatura-nos-supera*) |

A atribuição a Silva (2018) não é cortesia: o próprio script do comitê
(`src/modelagem/10_volatilidade_quantilica_petr4.py`, linhas 4 e 9) diz que
o desenho é inspirado nela. Um revisor que conheça a tese veria a omissão.

### 5.2 O que foi mantido da versão de 22/12

Loughran e McDonald (2011), Huang et al. (2023), Hansen e Lunde (2005) e
Bodilsen e Lunde (2025) não estavam na sua versão. Voltaram, cada um em uma
oração, porque sustentam afirmações que o resto do artigo usa: o léxico
geral lê mal finanças, existem dois FinBERT diferentes, o GARCH(1,1) é
difícil de vencer e a notícia supera o HAR quando medida em escala.

### 5.3 Referências novas

Vinte e três entradas copiadas do `.bib` da dissertação para
`comum/references.bib`, com a chave original em comentário e sem os campos
pesados (`abstract`, `url`, `file`). O artigo passa a citar 41 trabalhos,
todos resolvidos nas duas versões.

### 5.4 Espaço

Compilado localmente (Tectonic, com o pacote de acessibilidade desligado só
na cópia de medição), o artigo em inglês fecha em **6 páginas no total**, e
o corpo, do resumo até Dados, termina na página 4, onde começam as
referências. Sobram cerca de 2,4 páginas para Método, Resultados, Discussão
e Conclusão, com as tabelas e a figura. **É apertado, mas cabe.** Se não
couber, os candidatos a corte, nesta ordem, são o parágrafo de fusão de dados
(Wang, Barak, Li e Li) e a enumeração de classificadores do 2.2 (cerca de
250 palavras juntos). A Tabela 1 cabe na coluna: a compilação não teve
nenhuma linha estourando a margem.

---

## 6  Como mexer no texto

Igual aos pedaços anteriores: toda mudança vai em `_gerar_artigo.py`, que
regenera os dois idiomas, o artigo inteiro e as partes.
