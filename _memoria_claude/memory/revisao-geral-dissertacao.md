---
name: revisao-geral-dissertacao
description: a revisão de 09/12/2026 achou cinco falhas graves; todas são camada não reescrita, nenhuma é cálculo errado
metadata:
  type: project
---

Revisão geral da dissertação em 09/12/2026, com conferência mecânica de 41
afirmações numéricas contra os arquivos de origem (31 batem). Parecer completo
em `Revisao_Dissertacao/PARECER.md`; conferidor em
`Revisao_Dissertacao/conferir_numeros.py`.

**O diagnóstico único das cinco falhas graves: sedimentação.** A pesquisa
avançou de julho a novembro de 2026 acrescentando seção sem reescrever o que a
camada anterior afirmava. Não há um cálculo defeituoso no documento — há
números de safra antiga mantidos no lugar.

- **G1** — H1 é confirmada e rejeitada no mesmo Capítulo 4. Seis lugares se
  pronunciam: resumo, síntese do Cap.4 e Cap.5 ficaram na leitura antiga; a
  tabela de direção, a 4q e a 4r dizem o contrário. **O veredito que os dados
  sustentam é H1 não confirmada.**
- **G2** — A avaliação econômica relata a estratégia vencendo a passiva (22,1%
  vs 2,6%, Sharpe 0,7 vs 0,2); `resultados_backtest_petr4.json` diz o oposto
  nos dois (19,26% vs 43,95%, Sharpe 0,449 vs 0,687, 230 trocas, 653 pregões
  de 14/11/2023 a 29/06/2026). A própria 4s já reporta o lado certo.
- **G3** — Três acurácias para o mesmo XGBoost com fusão sobre a mesma base:
  52,22% (`tab:resultados_direcao`), 51,45% (o JSON) e 54,52%
  (`tab:suite_experimentos`), com vereditos opostos quanto a superar a
  majoritária. O JSON é a fonte.
- **G4** — Duas safras convivem sem aviso: 1.986 pregões / 497 teste / 54,53%
  e 2.612 / 653 / 51,45%. O Cap.3 descreve só a primeira; o Cap.4 lidera com a
  segunda e troca de base no meio da seção de ROC.
- **G5** — A 4k cita duas vezes "o teste de teto reportado na Seção 4g", e a
  4g não o reporta. O dado existe em `Mestrado_PETR4/teto_do_classificador.json`.

Médias: contagem de pregões varia entre 1.964 e 1.989 em seções diferentes; o
funil 262.042 → 261.960 → 205.697 nunca é mostrado (explicado em 22/12/2026:
não é um funil, são duas safras — 2016–2026 com 261.960 e 2018–2025 com
205.697, esta pela limpeza leve de `docs/DOCUMENTACAO_BASES.md`; ver
[[artigo-flairs40]]); o resumo declara
2018–2025 e o Cap.3 coleta 2016–2026; `tab:ism_ponderado` foi refutada pela 4n
e segue como resultado; "empresa" designa 64.882 numa seção e 71.003 na
vizinha; e a distribuição de rótulos é usada como prova de H3, o que é
circular pela própria 4l.

Menores: o **coorientador não consta da folha de rosto** (`\coorientador`
comentado no `main.tex`, linha 21); `$\beta = $1{,}366$$` malformado na 4s;
cinco células truncadas na `tab:tecnicas_replicadas`.

**O que está certo e não se mexe:** LaTeX íntegro (107 citações, 108 rótulos,
todas resolvem); aritmética de todas as tabelas fecha; 60 de 72 legendas
declaram escopo e as 12 restantes são exceções defensáveis; e sete subseções
(4i, 4k, 4l, 4n, 4o, 4r, 4s) conferem sem um desvio. O tom autocrítico da 4n,
da 4q e da 4l é a parte mais forte do documento.

Ver [[material-para-novos-artigos]] para o que a revisão liberou de novo.

**Achado de 24/12/2026, ao escrever o Método do FLAIRS:** a GARCH(1,1) do
script 04 é estimada sobre a série inteira, teste incluído, e a volatilidade
condicional defasada entra como preditor da direção. Os parâmetros veem o
teste. Vale para a dissertação também (Cap. 3 e 4): declarar, ou reestimar a
GARCH só no treino. Ver [[artigo-flairs40]].

**Atualização de 30/12/2026:** a correção foi implementada no script
`src/modelagem/14_revisao_flairs.py` (bloco A: GARCH(1,1)-t estimada só nos
60% de treino e aplicada com parâmetros fixos à série inteira). Ele só lê, e
grava `Artigos/Artigo_FLAIRS2027/dados/revisao_flairs.json`. Quando o JSON
existir (rodada em casa), levar o mesmo número para os Caps. 3 e 4.
