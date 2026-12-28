# Pedaço 5 — Trabalhos Relacionados enxutos e Resultados (24/12/2026)

**Onde está o texto:** em `partes/02_trabalhos_relacionados/` e
`partes/05_resultados/` (cada capítulo sozinho, em `.docx` e em `.zip` para o
Overleaf, nos dois idiomas), e no artigo inteiro, `ARTIGO_PT.docx` e
`ARTIGO_EN.docx`.

---

## 1  Trabalhos Relacionados: o que saiu e por quê

Vanderlei, o FLAIRS dá seis páginas. Trabalhos Relacionados não é o lugar de
mostrar que você leu tudo — a dissertação já faz isso. Aqui a seção tem uma
única tarefa: situar as **três afirmações do artigo** (a direção tem teto, a
magnitude responde ao rótulo independente, o comitê ponderado paga). Toda
referência que não sustenta nem contrasta uma dessas três saiu.

A seção caiu para **três subseções e cerca de 510 palavras** em inglês:
"Sentimento e previsão de direção", "Representação de texto e o caso
brasileiro" e "Modelagem de volatilidade".

| Saiu | Por quê |
|---|---|
| Corredor; Gross-Klussmann; Nguyen | ilustravam o efeito da notícia sobre o preço, que a introdução e Bollen/Tetlock já estabelecem |
| Fernández-Gavilanes; Ballings; Omuya | comparações de classificadores sem relação com o teste de teto |
| Nobre; Vargas; Carta; Wang; Barak; Huang | arquiteturas de previsão (híbridos, redes profundas) que o artigo **não** usa; citá-las convida a pergunta "por que não usou?" sem ganho de argumento |
| Li (2014) | reforço de um ponto já coberto por Loughran-McDonald |
| Nizer; Oliveira | trabalhos brasileiros substituídos pelas referências de corpus e encoder que o artigo de fato usa (FinBERT-PT-BR, BERTimbau) |

O que **ficou** é o que um revisor do FLAIRS precisa para julgar a novidade:
os números altos da literatura e por que não são comparáveis (Bollen,
Schumaker, Masterson); o léxico contra o transformer (Loughran-McDonald,
FinBERT e as variantes em português); e a linha econométrica que serve de
adversário (GARCH, HAR, regressão quantílica). As entradas retiradas
continuam no `references.bib` — não são impressas, porque o BibTeX só imprime
o que é citado. O artigo cita agora 26 chaves, todas conferidas contra o
`.bib` nos dois idiomas.

Nenhum conteúdo de argumento se perdeu: as frases-ponte que diziam *por que*
cada linha da literatura não resolve o problema foram mantidas e reescritas
mais curtas.

---

## 2  Resultados: de onde sai cada número

| Afirmação | Valor | Fonte |
|---|---|---|
| Fusão, acurácia de teste | 51,45% (336 de 653) | `Mestrado_PETR4/resultados_significancia_petr4.json` (script 06) ¹ |
| Classe majoritária | 53,14% | idem ¹ |
| Binomial unilateral contra 50% | p = 0,2406 | idem ¹, recalculado por scipy |
| Só preço; McNemar | 51,61%; 53 contra 52, p = 1,0 | idem ¹ |
| Fusão escolhida pela AUC de validação | 52,22%, AUC 0,514, teste nov/2023–jun/2026 | `Mestrado_PETR4/modelo_meta.json` (script 04) |
| Teto, rótulo do modelo | 49,73% (91/183), p = 1,0 | `Mestrado_PETR4/teto_do_classificador.json` ¹ |
| Teto, rótulo humano | 50,91% (84/165), p = 0,876 | idem ¹ |
| Linha de base de alta no recorte | 52,8% | idem ¹ |
| Magnitude, modelo; humano | razão 0,965 (p = 0,502); 1,205 (p = 0,098) | idem ¹ |
| CVM, FR, retorno anormal no dia 0 | +0,0063%, p = 0,908 | `CVM/dados/estudo_evento_resultado.json` |
| CVM, FR, magnitude | 1,325, p ≈ 10⁻⁵³ | idem |
| FR contra CM (Welch) | 1,325 contra 1,181, p ≈ 4·10⁻¹⁰ | idem |
| PETR4, 537 FR | razão 1,268, p = 0,0001; direção p = 0,093 | `CVM/dados/petr4_em_foco.json` |
| HAR, MAE; média histórica | 0,865; 1,274; HAR supera a média em 37,65% de R²-OS | `Mestrado_PETR4/resultados_vol_quantilica_petr4.json` (script 10) ¹ |
| HAR + sentimento | R²-OS −4,12% | idem ¹ |
| Comitê ponderado sem / com sentimento | MAE 0,761 / 0,769; R²-OS +10,92% / +10,87% (ambos 10,9 impressos) | idem ¹ |
| Comitê de pesos iguais, + sentimento | +3,76% | idem ¹ |
| Ganho do sentimento dentro do comitê | −0,05% | idem ¹ |

¹ **Atenção:** esses três JSONs não estão no git nem nesta máquina, e os
scripts que os gravam não rodam aqui (faltam as entradas). O artigo é gerado
por `_gerar_com_substituto.py`, que entrega ao gerador os valores
**registrados** em `PLANEJAMENTO.md` §5, em `AUDITORIA_ABSTRACT.md` e na
Tabela `tab:vol_quantilica` da dissertação — nenhum valor inventado. Quando os
JSONs verdadeiros voltarem a `Mestrado_PETR4/`, eles passam a valer sozinhos.

**Uma correção feita nesta rodada:** o substituto local trocava os R²-OS do
comitê (Q0 = 10,9 e Q1 = 10,92). Os registros dizem Q0 = 10,92 e Q1 = 10,87,
e só essa ordem é coerente com o ganho do sentimento de −0,05%
(1 − SSE_Q1/SSE_Q0). O número impresso não muda.

---

## 3  O que o arguidor apontaria nos Resultados — e o texto já declara

1. **A fusão perde da classe majoritária.** O texto diz isso na primeira
   frase, sem amortecer. É o resultado, não um defeito a esconder.
2. **As duas razões de magnitude da Tabela 2 medem contrastes diferentes**
   (mediana negativo/positivo no conjunto-ouro; |RA| relativo a um dia comum
   no estudo de evento). A legenda e o texto dizem isso; não se pode ler a
   tabela como uma escala única.
3. **O comitê não tem teste de significância.** O texto chama os ganhos de
   estimativas pontuais numa única janela de teste, sem teste de acurácia
   preditiva (Diebold-Mariano não foi rodado). Se o orientador quiser, o DM
   é o primeiro reforço a fazer depois da submissão do resumo.
4. **O sentimento não ajuda o comitê.** O resultado positivo é de
   aprendizado de máquina (como ponderar quantis), e não de texto. O artigo
   afirma isso abertamente — é mais forte do que forçar um ganho de −0,05%.
5. **O SVM está no resumo, mas não nos Resultados.** *Resolvido em
   28/12/2026* (ver `PEDACO_6_discussao_e_conclusao.md`): os números saem da
   `tab:resultados_direcao` da dissertação, conferida contra o
   `modelo_meta.json`.

---

## 4  Espaço

Compilação do projeto em inglês (Tectonic, `flairs.sty`): **6 páginas**, 0
linhas estouradas, e o corpo termina no fim da página 5 (o título "Discussion
and Limitations" está na linha 90 de 105). Sobra cerca de **1,1 página** para
Discussão e Conclusão — o orçamento previsto era 0,85. O corte de Trabalhos
Relacionados é o que abriu essa folga.

Palavras por seção (inglês, sem chaves de citação): Introdução 971,
Trabalhos Relacionados 511, Dados 632, Método 921, Resultados 768.

Correção técnica desta rodada: o "<0,001" das tabelas saía como "¡0,001" no
PDF (a fonte Times em OT1 não tem "<" em modo texto). `_render_latex.py` agora
escreve `\textless{}` e `\textgreater{}`.

---

## 5  O que falta — Pedaço 6

Discussão e Limitações, e Conclusão. Pontos obrigatórios: por que a direção
tem teto; a discricionariedade do diretor de RI no rótulo da CVM; o GARCH
ajustado na série inteira; ativo único; ausência de teste para o comitê;
contrastes de magnitude que não estão na mesma escala; notícias de fim de
semana perdidas; e o que generaliza (o teste de teto como diagnóstico).

Pendências com o autor: os três JSONs. (SVM e `PERIODO_VOL` resolvidos em 28/12/2026.)

---

## 6  Como mexer no texto

Editar somente `_gerar_artigo.py` e rodar, nesta máquina,
`python _gerar_com_substituto.py` (em máquina com os JSONs, o próprio
`_gerar_artigo.py`). Os `.tex`, `.docx` e `.zip` gerados não se editam à mão.
