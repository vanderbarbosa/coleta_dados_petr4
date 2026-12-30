# FLAIRS-40 — Pedaço 7: as ponderações da primeira revisão do autor

*30/12/2026. Análise das sete ponderações do autor, feita com o olhar de
orientador. Cada uma diz se procede, o que foi feito no artigo e de onde vem
cada número. A fonte de todo o texto continua sendo `_gerar_artigo.py`.*

---

## 1. Quadro geral

| # | Ponderação | Procede? | O que foi feito | Onde está |
|---|---|---|---|---|
| 1 | Vazamento da GARCH: reestimar só no treino | **Sim** | Script novo reestima e refaz direção e seleção; o texto troca a ressalva pela correção quando o resultado chegar | `src/modelagem/14_revisao_flairs.py`, bloco A |
| 2 | Teste formal do comitê e MAE dos pesos iguais | **Sim** | Diebold-Mariano, bootstrap estacionário e o MAE dos pesos iguais; Tabela 3 ganha a coluna "DM p" | script 14, bloco B |
| 3 | Anotação humana descrita como método | **Sim**, e era mais grave do que parecia | Parágrafo do conjunto-ouro reescrito; **dois erros de fato corrigidos** (ver 3.2) | Data, *Gold set*; Method |
| 4 | Alinhamento temporal do conjunto-ouro | **Sim**, mas o desenho estava certo | O Método explica o alinhamento com dado da auditoria P0/P1 | Method, teste de teto |
| 5 | 54,5% na dissertação contra o acaso no artigo | **Sim** | Uma frase nos Resultados e a explicação para a banca na seção 6 | Results, *Direction* |
| 6 | Tamanho, cortar 10–15% a partir dos Trabalhos Relacionados | **Em parte** | Cortes de −21% na Introdução e −21% nos Trabalhos Relacionados; o saldo é neutro porque as correções 1–4 acrescentam texto. O PDF compilado cabe nas 6 páginas | seção 7 |
| 7 | Suavizar "a barreira está no alvo, e não no algoritmo" | **Sim** | Virou "neste desenho, a barreira está no alvo, e não em quem lê o texto", em quatro lugares | Resumo, Results, Discussion, Conclusion |

O artigo agora tem **dois estados**. Na máquina do trabalho, sem a rodada de
casa, o texto é o de 28/12 com as correções 3 a 7. Quando
`dados/revisao_flairs.json` existir, o gerador troca automaticamente as frases
da GARCH e do comitê pelas que o dado sustenta. O veredicto
"significativo / não significativo" sai do p, nunca digitado, e o gerador
**para** se algo não reproduzir ou mudar de natureza (seção 5).

---

## 2. Ponderações 1 e 2: o que só a máquina de casa pode fazer

Nesta máquina faltam `base_master_petr4.csv` e `noticias_com_sentimento.csv`.
Por isso as duas correções foram escritas como **um script que roda em casa**
e que não sobrescreve nada: `src/modelagem/14_revisao_flairs.py`. Ele não chama
os scripts 04 e 10 e grava um único arquivo, versionado, fora de
`Mestrado_PETR4`: `Artigos/Artigo_FLAIRS2027/dados/revisao_flairs.json`.

A regra do script é **reproduzir antes de mudar**.

**Bloco A, a GARCH.**
1. Refaz o bloco (B) do script 06 com a GARCH original e confere contra o JSON
   verdadeiro: 51,45%, 53,14%, 336 acertos, McNemar.
2. Estima a GARCH(1,1)-t só até o último pregão do treino (60%), fixa os
   parâmetros e filtra a série inteira. O σ de cada dia continua usando só
   retornos passados. A defasagem é a mesma do 04.
3. Refaz o 06 e a seleção pela AUC do 04 com esse preditor.

**Bloco B, o comitê.**
1. Recorta a `base_master` de 2016–2026 em 2018–2025 e confere se reproduz os
   1.964 pregões e os R² registrados (10,92; 10,87; 3,76; −4,12).
2. Na mesma amostra, calcula:
   - o MAE dos pesos iguais, com e sem sentimento (o que faltava na Tabela 3);
   - o Diebold-Mariano, em perda quadrática (a mesma do R²-OS) e absoluta, com
     variância de Newey-West;
   - o intervalo de 95% do R²-OS por bootstrap estacionário: 5.000 réplicas,
     bloco médio de 10 pregões.
3. Como robustez, roda tudo na série inteira de 2016–2026, a safra do modelo
   de direção. Isso também responde à limitação das "duas safras".

As comparações testadas são seis:
- ponderado contra o HAR, com e sem sentimento;
- pesos iguais contra o HAR;
- **ponderado contra pesos iguais**, que é o teste da afirmação "o ganho vem
  da ponderação";
- com contra sem sentimento;
- HAR + sentimento contra o HAR.

Escolhas de método, para defender na banca:
- **Perda quadrática** porque o alvo, |r|, é uma medida ruidosa da
  volatilidade. Patton (2011) mostra que o erro quadrático ordena as previsões
  de modo consistente com uma medida imperfeita; o erro absoluto não tem essa
  garantia e fica como conferência.
- **Diebold-Mariano, e não Clark-West**, porque o comitê e o HAR não são
  modelos aninhados no sentido de Clark-West, e as previsões vêm de um corte
  fixo, sem reestimação.
- **Bootstrap estacionário** porque os erros diários de volatilidade são
  autocorrelacionados; o bootstrap simples daria um intervalo estreito demais.

Referências novas no `.bib`, todas reais:
- `diebold1995` e `patton2011`, copiadas do `.bib` da dissertação;
- `politis1994`: Politis & Romano, *JASA* 89(428), 1303–1313.

Elas só entram no artigo quando o teste existir.

**O script foi testado aqui com dados sintéticos**, só para exercitar o
código: o teste de 653 pregões sai certo e as seis comparações e o bootstrap
rodam. O estado do artigo com a rodada também foi gerado e compilado com
esses dados e depois apagado. Os números do artigo não usam nada disso.

---

## 3. Ponderação 3: a anotação humana

### 3.1 O que o artigo agora diz

A fonte de cada item:

| Afirmação | Fonte |
|---|---|
| 300 itens, estratificados pela classe prevista pelo transformer e por ano, com piso para a classe mais rara | `src/sentimento/preparar_conjunto_ouro_petr4.py`, blocos 2 e 3 |
| **um único anotador, um dos autores** (o autor) | planilha com uma coluna `Confianca_Rotulador`; `orientacoes/CITACOES_E_GAPS_2026-08-10.md` e as fichas da mentoria registram "anotador único, sem métrica de concordância" |
| leu manchete **e resumo**, segundo um guia escrito | aba `Instruções` da planilha |
| a planilha mostrava data, fonte, categoria e link, **sem o rótulo do modelo e sem preço ou retorno** | colunas da aba `Rotular`; o gabarito do modelo foi gravado em arquivo separado "para não ancorar" |
| 233 de 300 rótulos com confiança alta | planilha, coluna `Confianca_Rotulador` |
| concordância com o modelo de 58,0%, κ = 0,37 | `conjunto_ouro/relatorio_validacao_ouro.txt` |

Sobre a **cegueira ao retorno**: a planilha não tinha retorno, mas mostrava a
data. Um anotador que se lembre do mercado daquele dia não está formalmente
cego. O texto diz exatamente o que a planilha mostrava, nem mais nem menos.

A falta de um segundo anotador entrou nas Limitações e nos próximos passos.
**Para a banca:** com um anotador, o degrau humano mede "a leitura de um
pesquisador", e o artigo agora diz isso com essas palavras. O degrau que
supera essa limitação é o terceiro, a declaração do emissor, e é por isso
que ele existe.

### 3.2 Dois erros de fato achados nesta conferência

1. **"Softmax" no Método estava errado.** O `config.json` publicado do
   FinBERT-PT-BR declara `multi_label_classification`, e a pipeline aplica
   sigmoide (memória `bug-problem-type-sigmoide`; Cap. 4, seção 4n, que conta
   397 escores abaixo de 1/3). Os scripts 04, 06 e 10 leem
   `noticias_com_sentimento.csv`, que é a escala sigmoide; a versão softmax
   foi gravada em arquivos à parte, que os modelos não usam. O texto agora diz
   que o escore é sigmoide e que a classe prevista não muda, só a escala.
2. **"Só a manchete é avaliada, o mesmo texto que o conjunto-ouro anota"
   estava errado.** O modelo pontua só o `Titulo`
   (`03_analise_sentimento_bertimbau_petr4.py`), mas o anotador leu título e
   resumo. O texto agora diz isso. A correção **favorece** o argumento: o
   degrau humano teve pelo menos tanta informação quanto o modelo e, ainda
   assim, a direção não saiu do acaso.

---

## 4. Ponderação 4: o alinhamento temporal

**O desenho está certo, e é o mesmo dos classificadores.**

| | Notícia publicada | Retorno que ela tenta prever |
|---|---|---|
| Classificador (scripts 03 e 04) | pregão *t*, antes das 17h | fechamento *t* → fechamento *t+1* (`Sentimento_Ontem`) |
| Conjunto-ouro (`testar_teto_do_classificador.py`) | data *D* → primeiro pregão ≥ *D* | fechamento *D* → fechamento *D+1* (`pct_change().shift(-1)`) |

O pregão em que a notícia sai é pulado **de propósito**: o retorno dele contém
a reação, e medi-lo seria medir a reação, não a previsão. O dado que sustenta
isso já estava no repositório, em `acertividade_noticia.json` (205.697
notícias, 2018–2025):

| | Positivas, % de alta | Negativas, % de alta |
|---|---|---|
| P0, o pregão que reage | 55,0% | 51,6% |
| P1, o pregão seguinte | 52,5% | 51,5% |

A separação existe em P0 e some em P1: é a imprensa narrando o movimento.

Duas diferenças, declaradas no texto:
- O conjunto-ouro tem data **sem hora**. Uma notícia publicada depois do
  fechamento aposta num retorno que contém a sua própria reação noturna. O
  viés é **a favor** do rótulo, não contra.
- O estudo de evento (terceiro degrau) **inclui** o dia da reação, porque mede
  a direção no dia 0. Mesmo assim, a direção é nula. Isso fecha a objeção pelo
  outro lado.

---

## 5. As travas do gerador

Quando `dados/revisao_flairs.json` existir, o gerador **para** com mensagem se:

1. a GARCH original não reproduzir o 06 ou o 04 (seria outra rodada);
2. com a GARCH no treino, a fusão alcançar a classe majoritária, ou a binomial
   ou o McNemar ficarem significativos (o resultado de direção mudaria de
   natureza, e o texto teria de ser reescrito, não regenerado);
3. o recorte 2018–2025 não reproduzir os 1.964 pregões do comitê;
4. os pesos iguais superarem o comitê ponderado.

**Se a trava 3 disparar**, a causa provável é o preço ajustado: um
reajuste retroativo por proventos muda o retorno histórico. Nesse caso a
decisão é do autor:
- **(a)** trocar o comitê inteiro pela rodada de 2016–2026, que fica no mesmo
  JSON (`serie_inteira_2016_2026`). Mudam os números do resumo, e as duas
  safras viram uma só.
- **(b)** manter o comitê de 1.964 pregões sem teste e declarar isso.

Eu recomendo a (a), porque é a mais forte para o revisor.

Além disso, o gerador **avisa, sem parar**, em dois casos:
- se o Diebold-Mariano do ponderado contra o HAR, ou do ponderado contra os
  pesos iguais, não for significativo a 5%. O texto já se ajusta sozinho
  ("não confirmado a 5%"; "as duas ponderações não se distinguem"), mas o
  resumo, a contribuição 2 e a conclusão precisam de releitura.
- se na série 2016–2026 o comitê não superar o HAR. Aí a frase "o risco é o
  alvo mais sólido" fica dependente da safra e precisa ser reescrita.

---

## 6. Ponderação 5: os 54,5% da dissertação, para a banca

São **duas cifras diferentes** com o mesmo arredondamento.

| Cifra | De onde vem | Teste | Classe majoritária |
|---|---|---|---|
| 54,53% (271/497) | safra 2018–2025, rodada de julho de 2026 (E0, `tab:refinamento`; matriz de confusão) | 497 pregões | 50,91% |
| 54,52% | suíte de 15 configurações, script 13 (`tab:suite_experimentos`, 04/07/2026) | **os mesmos 653 pregões do artigo** | **53,14%** |
| **51,45%** (artigo) | script 06, XGBoost fixo, `resultados_significancia_petr4.json` | 653 pregões | 53,14% |

**A explicação, em três frases, para qualquer arguidor:**
1. Os 54,52% são o **máximo de 15 configurações, ordenadas pela acurácia de
   teste**, com o limiar de decisão calibrado na validação. É seleção sobre o
   próprio teste.
2. Contra a classe majoritária, 356 acertos em 653 dão **p = 0,25** (binomial
   unilateral contra 53,14%). Contra 50%, o p = 0,012 não resiste à correção
   para 15 comparações (Bonferroni: 0,0033).
3. O artigo reporta a configuração fixada **antes** de ver o teste (51,45%) e
   menciona a varredura numa frase, como evidência de que procurar mais não
   resolve. Os dois números dizem a mesma coisa: nenhum supera a classe
   majoritária.

O valor 54,53% da safra 2018–2025 já tem a sua explicação no próprio
parecer (G4): é outra base, com outra classe majoritária.

**Pendente na dissertação** (já registrado no PARECER, G1 e G3):
- o resumo da dissertação ainda diz "eleva a acurácia de 50,1% para 54,5%,
  ganho estatisticamente superior ao acaso";
- a `tab:comparacao` ainda traz "54,5%; ganho de 4,4 p.p.".

Os dois precisam ser corrigidos antes da defesa, senão a banca vê o artigo
contradizer a dissertação.

Fontes:
- `4d-experimentos-suite.tex`, de onde o gerador lê as 15 acurácias e confere
  que o teste é de 653 pregões com classe majoritária de 53,14%;
- `Revisao_Dissertacao/PARECER.md`, G3 e G4;
- o p contra a classe majoritária, calculado no gerador a partir de k e n.

---

## 7. Ponderação 6: o tamanho

Palavras por seção no `main.tex` em inglês (contagem do LaTeX sem comandos):

| Seção | 28/12 | Agora, sem a rodada | Agora, com a rodada |
|---|---|---|---|
| Resumo | 248* | 248* | 248–250* |
| Introdução | 992 | 778 | 770 |
| Trabalhos relacionados | 548 | 431 | 431 |
| Dados | 616 | ≈ 709 | ≈ 709 |
| Método | 923 | ≈ 1.060 | ≈ 1.090 |
| Resultados | 786 | ≈ 800 | ≈ 885 |
| Discussão e limitações | 444 | ≈ 420 | ≈ 400 |
| Conclusão | 202 | ≈ 200 | ≈ 205 |

\* Contagem do validador, que é a do evento. O resumo dá 248 palavras se o
Diebold-Mariano confirmar o ganho e 250 se não confirmar. O validador confere
de novo em casa.

Leitura franca:
- **Os cortes foram feitos**: −21% na Introdução (saiu o parágrafo de
  organização, que o FLAIRS dispensa) e −21% nos Trabalhos Relacionados.
- **O saldo é neutro**, porque as ponderações 1–4 pedem texto: a anotação como
  método, o alinhamento, os testes e a reconciliação.
- **A medida que decide é o PDF.** Compilado no `flairs.sty`, no estado mais
  longo (com a rodada), o artigo tem 7 páginas: o corpo termina no meio da
  página 6 e as Referências começam ali. Não há linha estourada. Cabe nas 6
  páginas sem as referências; a folga é de cerca de meia página.

A estimativa de 5.348 palavras provavelmente contou legendas, tabelas e
referências do `.docx`.

Se o Overleaf der um resultado diferente, há onde cortar mais sem perder
conteúdo:
- o segundo parágrafo da Introdução (a Resolução CVM 44), de 100 para cerca
  de 60 palavras;
- a frase das "duas leituras" da Discussão.

---

## 8. Ponderação 7: a afirmação suavizada

| Onde | Antes | Agora |
|---|---|---|
| Resumo | *which places the barrier in the target, not in the algorithm* | *within this design, the barrier lies in the target rather than in the reader of the text* |
| Resultados | *the bottleneck lies in the target, not in the encoder* | *within this design, the bottleneck is not the encoder* |
| Discussão | *for this stock and this horizon* | *for this stock, this horizon and these three label sources* |
| Conclusão | *places it in the target* | *points to the target* |

A troca de "algoritmo" por "quem lê o texto" não é cosmética. O teste troca
**a fonte do rótulo**; ele não testa todos os algoritmos possíveis. A frase
nova afirma só o que o teste mede, e é por isso que aumenta a confiança do
revisor.

**Avisar o Prof. Emerson** desta terceira mudança no resumo, junto com as
duas de 28/12.

---

## 9. Em casa: o comando

```
git pull
python Artigos/Artigo_FLAIRS2027/validar_em_casa.py
```

O validador agora tem a **etapa 5b**: se `dados/revisao_flairs.json` não
existir, ele roda o script 14 (alguns minutos), mostra se reproduziu e os
resultados principais, e só então regenera o artigo e mostra cada linha que
mudou. **Commitar `dados/revisao_flairs.json` junto**: é ele que leva o
resultado de volta à máquina do trabalho.
