---
name: artigo-2-comparacao-por-papel
description: 10/11/2026 — Artigo 2 pedido pelos orientadores (PETR4 × 5 ações influentes da B3). O recorte por papel mostra que a dissociação direção/magnitude se reproduz (5 de 9), MAS a cauda é heterogênea e a PETR4 é o extremo
metadata:
  type: project
---

**10/11/2026.** Os orientadores pediram um artigo comparando os resultados da
PETR4 com os de **cinco outras ações influentes da B3**. Proposta completa na
Parte II de `seminario_novembro2026/02_NOTA_AOS_ORIENTADORES.docx`.

**SELEÇÃO INDICADA** — peso na carteira teórica do Ibovespa, o mesmo critério
já defendido em [[comparativo-top10-ibovespa]]: **VALE3, ITUB4, SBSP3, BBDC4,
B3SA3**. Duas ressalvas declaradas: três dos seis papéis são financeiros
(reflete o índice real, mas limita leitura setorial), e BBDC4 (61 FR) e B3SA3
(65 FR) têm ~1/8 dos eventos da PETR4 (537). Alternativa de maior potência,
**registrada e não adotada**: trocar BBDC4 e B3SA3 por BBAS3 (155 FR) e ITSA4
(107 FR) — ganha precisão, perde consistência de critério.

**NÃO EXIGE EXPERIMENTO NOVO**, o que importa porque a fase experimental foi
encerrada ([[seminario-novembro2026]]). Direção, volatilidade, efeito do
FinBERT, betas e simulação econômica já estão medidos por papel. O único item
que faltava — estudo de evento **desagregado por papel** — saiu de recorte de
`dados/_ar_por_evento.csv`, que `03_estudo_de_evento.py` já havia gravado com
os 16.437 eventos. Rotina nova: `CVM/31_estudo_evento_por_papel.py` →
`dados/estudo_evento_por_papel.json`.

**ARMADILHA DE FÓRMULA, anotar:** a razão de magnitude é
`|AR| / (sigma_est · √(2/π))`, não `|AR| / sigma_est`. O fator √(2/π) converte
o desvio-padrão de uma normal no seu valor absoluto ESPERADO. Sem ele o número
sai 1,2533× menor e não fecha com o agregado publicado. O script confere o
agregado antes de seguir (razão 1,3253 e CAR −0,0413%, idênticos aos
publicados) — fazer sempre isso num recorte.

**O RESULTADO, Fatos Relevantes, janela [0,+1], mínimo 30 eventos fixado antes.
Limiar de Bonferroni 0,002778 (18 testes = 2 perguntas × 9 papéis):**

| papel | n | CAR% | p dir | razão | p magn | signif? | mediana | p99 |
|---|---|---|---|---|---|---|---|---|
| **PETR4** | 537 | −0,2551 | 0,093 | 1,268 | 1,2e−4 | **sim** | **0,860** | **10,11** |
| VALE3 | 203 | −0,6214 | 0,108 | 1,451 | 2,2e−4 | **sim** | 1,039 | 9,06 |
| ITUB4 | 84 | −0,1004 | 0,736 | 1,461 | 0,00253 | **sim** | 1,125 | 5,35 |
| SBSP3 | 137 | +0,0433 | 0,878 | 1,268 | 0,00123 | **sim** | 1,068 | 4,78 |
| BBDC4 | 61 | −0,8378 | 0,173 | 2,019 | 0,00107 | **sim** | 1,342 | 11,62 |
| B3SA3 | 65 | +0,0371 | 0,919 | 1,221 | 0,045 | não | 1,050 | 3,78 |
| BBAS3 | 155 | +0,0047 | 0,984 | 1,292 | 0,00838 | não | 0,943 | 7,33 |
| ITSA4 | 107 | +0,2905 | **0,045** | 1,049 | 0,500 | não | 0,831 | 3,28 |
| BPAC11 | 30 | +0,2262 | 0,721 | 1,118 | 0,368 | não | 0,997 | 3,15 |

ABEV3 excluída: 22 FR, abaixo do mínimo.

**ACHADO 1 — a dissociação se reproduz.** Magnitude significativa em **5 de 9**
papéis após Bonferroni; direção em **ZERO**. O nulo direcional da PETR4 é regra
entre os papéis de maior peso, não peculiaridade dela.

**ACHADO 2 — e é o conteúdo PRÓPRIO do artigo: a cauda é heterogênea e a PETR4
é o extremo.** Entre os significativos, a PETR4 reúne a **menor mediana**
(0,860) e o **maior p99** (10,11). Em VALE3, ITUB4, SBSP3 e BBDC4 a mediana
fica **acima de 1** — nesses papéis o Fato Relevante típico já move mais que um
dia comum, enquanto na PETR4 o evento típico move **menos** e o efeito médio vem
todo de uma minoria. **Consequência: a dissertação elegeu justamente o ativo
mais concentrado na cauda.** Isso ajuda a explicar por que a previsão direcional
diária fracassou tão limpo na PETR4, e é ressalva de validade externa que
devemos enunciar antes de um arguidor. Coerente com
[[efeito-de-cauda-auditoria-noticia]] e [[cvm-estudo-de-evento]].

**ACHADO 3 — falso positivo exemplar.** ITSA4 com direção p=0,045 e CAR
+0,29%, que NÃO sobrevive a 0,002778. Usar didaticamente: é o resultado que um
desenho sem correção para múltiplas comparações publicaria como descoberta.

**PENDÊNCIAS DOS ORIENTADORES** (seção 2.7 da nota): a seleção dos cinco; se
desagregar estudo já executado conta como experimento novo; veículo e idioma
(mesma pendência do [[artigo-1-relogio-da-cvm]]); autoria e a coautoria do
Prof. Emerson; e como os dois artigos se citam, para evitar autoplágio.

**How to apply:** ao escrever o artigo, 4 das 8 seções saem de material
existente (trabalhos relacionados, dados, método, resultados) e 3 são redação
nova. Janela dez/2026–fev/2027, em paralelo à dissertação, porque as seções 3 a
6 são reformulação do Cap. 4.
