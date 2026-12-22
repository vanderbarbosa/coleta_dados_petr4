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

## 5  Como mexer no texto

Igual aos pedaços anteriores: toda mudança vai em `_gerar_artigo.py`, que
regenera os dois idiomas, o artigo inteiro e as partes.
