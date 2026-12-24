# Pedaço 4 — Método, e a introdução na sua versão (24/12/2026)

**Onde está o texto:** em `partes/04_metodo/` (o capítulo sozinho, em `.docx`
e em `.zip` para o Overleaf, nos dois idiomas) e no artigo inteiro,
`ARTIGO_PT.docx` e `ARTIGO_EN.docx`.

Este documento cobre duas coisas: o que ficou da sua nova introdução e o
Método, que é o capítulo novo.

---

## 1  A introdução: o que entrou da sua versão

| Trecho | O que entrou | Por quê |
|---|---|---|
| Números altos da literatura | **a sua versão**, em uma frase, com as três citações e a remessa à seção seguinte | mais enxuta que a ponte anterior e sem repetir Trabalhos Relacionados |
| "Seção 2" | virou "a seção seguinte" | as seções do FLAIRS não têm número |
| Frase da eficiência de mercado | **saiu** | ficava solta, e já abre Trabalhos Relacionados |
| Os três degraus | **a sua enumeração (i), (ii), (iii)** | lê melhor e é mais curta |
| Degrau humano | voltou "avaliada sob a mesma regra de decisão do modelo" | é o que torna justa a comparação entre degraus |
| Degrau da CVM | voltou "antes deste estudo e sem conhecimento dele" | é o argumento de independência do rótulo |
| Por que estudo de evento | **corrigido**: a categoria só existe nos comunicados, e não "o volume de fatos de um emissor é restrito" | a PETR4 sozinha tem 537 fatos relevantes, com magnitude significativa (razão 1,268, p = 0,0001; `CVM/dados/petr4_em_foco.json`) |
| Retorno anormal nulo | mantido "no dia de divulgação de um **fato relevante**" | o Comunicado ao Mercado tem retorno anormal significativo (−0,06%, p = 0,027; `CVM/dados/estudo_evento_resultado.json`) |
| Contribuição 1 | **a sua versão**, enxuta | |
| Contribuição 3 | 261.960 notícias, e não 205.697 | o modelo de direção usa a safra 2016–2026; o resumo já diz 261.960 |
| Contribuição 3 | "teste de significância em toda comparação **exceto a do comitê**, cujo ganho é estimativa pontual" | o comitê não tem teste (o script 10 só calcula MAE e R²-OS); a versão anterior prometia teste em toda comparação principal |

A introdução em inglês ficou com cerca de 970 palavras (sem contar as chaves
de citação); o Método, com cerca de 920.

---

## 2  O Método: de onde sai cada afirmação

Os parâmetros citados no texto (grades, configuração fixa do XGBoost,
quantis, janelas do HAR, mínimo da janela de estimação, limiar de
Bonferroni) **são lidos dos próprios scripts e JSONs** pelo gerador, como já
acontecia com a janela de estimação. Se um script mudar, o texto muda junto;
se o padrão sumir, a geração para com erro.

| Subseção | Afirmação | Fonte |
|---|---|---|
| Atributos de sentimento | FinBERT-PT-BR sem ajuste; escore = polaridade × probabilidade da classe; média por pregão; pregão sem notícia = 0; só a manchete | `src/sentimento/03_analise_sentimento_bertimbau_petr4.py`; zero em `src/modelagem/06_…`, `fillna(0)` |
| Fusão e classificadores | alvo = sinal do log-retorno do pregão; preditores defasados; GARCH(1,1)-t; SVM-RBF e XGBoost com seleção pela AUC de validação | `src/modelagem/04_modelagem_garch_svm_xgboost_petr4.py` |
| Fusão e classificadores | XGBoost fixo, classe majoritária do treino, binomial e McNemar exatos | `src/modelagem/06_analises_complementares_petr4.py` |
| Teto | primeiro pregão na data ou depois; retorno do pregão seguinte; moda única por pregão; binomial; razão de medianas e Mann-Whitney unilateral | `src/sentimento/testar_teto_do_classificador.py` |
| Teto, 3º degrau | modelo de mercado no Ibovespa, janela −120 a −21, mínimo de 60; \|AR\| em [0,+1] sobre σ√(2/π), t contra 1; Welch | `CVM/03_estudo_de_evento.py`; limiar em `CVM/dados/petr4_em_foco.json` |
| Comitê | \|log-retorno\|; HAR com 1, 5 e 22 pregões; quantis 0,1 a 0,9; pesos = inverso do MAE na validação; com e sem sentimento; pesos iguais como comparador | `src/modelagem/10_volatilidade_quantilica_petr4.py` |

---

## 3  Quatro achados que o arguidor apontaria, e que o texto agora declara

**3.1 A GARCH é estimada na série inteira.** O script 04 ajusta a GARCH(1,1)
sobre todos os retornos, teste incluído, e usa a volatilidade condicional
defasada como preditor. O valor de cada dia não vaza, mas os **parâmetros**
viram o teste. O efeito atinge igualmente o modelo só de preço e o de fusão,
e o texto diz isso. A correção definitiva é reestimar a GARCH só no treino.

**3.2 Duas rodadas de direção, dois números.** O script 04 treina SVM e
XGBoost com seleção pela AUC de validação; o melhor modelo de fusão dá
**52,22%** (`Mestrado_PETR4/modelo_meta.json`). O script 06 usa um XGBoost
de configuração fixa, que dá os **51,45%** e os testes binomial e de McNemar.
O Método descreve as duas coisas. É o item da divergência 51,45 × 52,22 do
PARECER da dissertação. **Os números do SVM estão em
`resultados_modelos_petr4.csv`, que falta nesta máquina.** Sem eles, os
Resultados não sustentam o "SVM (RBF kernel) and XGBoost" do resumo. Ou o
arquivo vem da outra máquina, ou o SVM sai do resumo.

**3.3 O contraste de magnitude não é o mesmo nos três degraus.** No
conjunto-ouro, a razão compara manchetes negativas com positivas. No estudo
de evento, compara o dia do evento com o dia comum do papel. A gradação
0,965 → 1,20 → 1,33 põe lado a lado razões de contrastes diferentes. O texto
agora declara que as duas perguntam se o rótulo separa os movimentos
maiores, mas que as razões não estão na mesma escala.

**3.4 Notícia de fim de semana se perde.** O código passa a notícia das 17h
em diante para o **dia de calendário** seguinte, e não para o pregão
seguinte. A de sexta à noite cai no sábado e some no cruzamento com os
pregões. A seção de Dados dizia "pregão seguinte"; agora descreve o que o
código faz e declara a escolha como conservadora.

---

## 4  O problema de espaço

Compilado localmente (Tectonic, com o pacote de acessibilidade desligado só
na cópia de medição), o artigo em inglês tem **7 páginas no total**, e o
corpo, do resumo ao fim do Método, termina por volta de três quartos da
página 5. Sobram cerca de **1,4 página** para Resultados, Discussão e
Conclusão, que o planejamento orça em quase 2,5 com as tabelas. **Falta
perto de uma página.**

| Seção | Orçamento (PLANEJAMENTO, §6) | Hoje |
|---|---|---|
| Introdução | 0,98 | cerca de 0,9 |
| Trabalhos relacionados | 0,55 | **cerca de 1,1** |
| Dados (com a Tabela 1) | 0,70 | cerca de 0,7 |
| Método | 1,00 | cerca de 1,0 |

O corte natural é Trabalhos Relacionados, que está com o dobro do orçado. Na
ordem: o parágrafo de fusão de dados, a enumeração de classificadores do 2.2
e a lista de trabalhos de representação textual (juntos, cerca de 450
palavras, meia página). O resto sai de enxugar Dados e Método. **A decisão é
sua**, porque o texto de Trabalhos Relacionados é seu; a recomendação é
fazer o corte antes de escrever os Resultados.

---

## 5  O que falta para os Resultados

- `resultados_significancia_petr4.json`, `teto_do_classificador.json` e
  `resultados_vol_quantilica_petr4.json` faltam nesta máquina; a geração
  usa os valores já impressos no `main.tex` versionado.
- `resultados_modelos_petr4.csv` (números do SVM), pelo item 3.2.
- O período do comitê (`PERIODO_VOL`), ainda "a confirmar".

---

## 6  Como mexer no texto

Igual aos pedaços anteriores: toda mudança vai em `_gerar_artigo.py`, que
regenera os dois idiomas, o artigo inteiro e as partes.
