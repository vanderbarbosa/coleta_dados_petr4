
## RESULTADO: CONFERIDO em 29/12/2026, na máquina de casa

O validador terminou com **código 0, sem falha e sem aviso**, e o artigo
gerado com os valores registrados ficou **idêntico** ao gerado com os JSONs
verdadeiros. Os 42 valores batem, e o SVM e o XGBoost do Cap. 4 batem com o
`resultados_modelos_petr4.csv`. O artigo pode ir aos orientadores no que
depende de número. Quatro coisas foram consertadas no caminho.

**1. O validador morria na etapa 5, depois de ter conferido tudo.** O console
do Windows abre em cp1252 e não imprime o sinal de menos tipográfico (U+2212)
nem o traço médio (U+2013) — os dois estão no texto do relatório. O
`UnicodeEncodeError` derrubava o script **depois** da conferência e **antes**
das etapas 6, 7 e 8, que são a regeração, o diff do texto e as regras do
evento. O arredondamento salvou: as etapas 1 a 4 só tinham acentos, que o
cp1252 aceita. Consertado na raiz, com `reconfigure(encoding="utf-8")` em
`stdout` e `stderr`. **Um script feito para rodar noutra máquina não pode
depender da página de código do console.**

**2. Seis valores registrados estavam na versão ARREDONDADA.** Tinham sido
copiados do `PLANEJAMENTO.md`, não do JSON: razão 0,965 contra 0,9651; p do
humano 0,098 contra 0,0984; e os quatro MAE 0,897/0,761/0,769/1,274 contra
0,8965/0,7609/0,7687/1,2738. O desvio passava na tolerância do validador, mas
o gerador formata 0,8965 como **0,896**, e a tabela do artigo saía diferente
conforme a máquina — foi exatamente a linha que a etapa 7 acusou. Trocados
pelo valor exato, lido do JSON por script, e registrado no `docstring`:
**valor novo sai do JSON, nunca do PLANEJAMENTO.md.**

**3. O "340 de 652" do Cap. 4 não era número velho: eram DUAS rodadas.**
652 × 52,22% = 340 é a rodada da `tab:resultados_direcao`
(`resultados_modelos_petr4.csv`); 653 × 51,45% = 336 é a do
`resultados_significancia_petr4.json`. O capítulo misturava as duas, e trocar
só a contagem teria criado incoerência nova com a tabela logo acima, que o
capítulo também usa na linha 287. Não dá para reconciliar reescrevendo a
tabela: precisão, F1 e AUC da rodada de 653 não existem em arquivo nenhum, e
rodar o script 04 de novo está proibido. Então a correção foi dupla — a
contagem passou a 336/653 **e** o parágrafo declara a procedência das duas
rodadas. O artigo já fazia isso certo, na seção de resultados.

**4. Faltava conferir se os dois idiomas carregam os mesmos números.** O
validador compara o texto contra os JSONs, mas não compara EN contra PT, e a
formatação é por idioma (decimal com ponto em inglês, com vírgula e em modo
matemático em português). Script novo:
`Artigos/Artigo_FLAIRS2027/conferir_numeros_en_pt.py`. **110 valores
distintos, multiconjuntos idênticos.** Duas armadilhas dele, já tratadas: o
`GARCH(1,1)` do nome do modelo é lido como número, e a hora do fechamento sai
como `17:00` em inglês e `17h` em português — a mesma hora, na convenção de
cada idioma. Não foi embutido no validador de propósito: o validador acabara
de passar verde e não valia o risco de mexer nele.

## Duas observações da releitura de orientador (não são erro)

- **As tabelas são referenciadas por número escrito à mão** ("Table 1",
  "Table 2", "Table 3"), sem rótulo nem referência do LaTeX. Funciona
  enquanto a ordem dos flutuantes não mudar; se uma tabela trocar de lugar,
  o texto aponta para a errada e nada acusa.
- **A lateralidade do binomial muda entre análises:** unilateral no modelo de
  direção (p = 0,2406) e bilateral nas linhas do teste de teto, conforme a
  legenda da Tabela 2. Está declarado, mas um revisor pode perguntar por quê.

## O que ainda depende do autor ou dos orientadores

1. A leitura do próprio autor, de ponta a ponta.
2. Avisar o Prof. Emerson das duas mudanças no resumo de 28/12.
3. Agradecimentos e bolsa — perguntar, não inventar; só na camera-ready.
4. A sobreposição com o RANLP e o DATA, que usam a mesma base da CVM: decisão
   dos orientadores antes de submeter, porque o FLAIRS proíbe submissão
   concorrente.
5. EasyChair: resumo até 22/01/2027, artigo até 01/02/2027.
