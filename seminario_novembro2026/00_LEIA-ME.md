# Seminário de Acompanhamento — semana de 26 de novembro de 2026

## O que esta pasta contém

| Arquivo | O que é |
|---|---|
| `Apresentacao_PosJulho_Estrutura_Julho.pptx` | **A APRESENTAR** — o pós-julho **na estrutura de julho** (Introdução → Fundamentação → Trabalhos Relacionados → Método → Resultados → Conclusões → Cronograma), **53 slides, 10 gráficos** |
| `03_RELATORIO_DETALHADO_POS_JULHO.docx` | **LER ANTES** — o relatório detalhado: 25 tabelas, 10 gráficos, e em cada resultado "como ler" e "o que dizer no seminário" |
| `04_RESULTADOS_POS_JULHO.xlsx` | a planilha, 12 abas com todas as tabelas completas |
| `graficos/` | os 10 gráficos em PNG |
| `Apresentacao_Novidades_Novembro2026.pptx` | **APRESENTAR ESTA AGORA** — só as novidades, **44 slides**, para validação dos orientadores |
| `gerar_apresentacao_novidades.py` | gera o deck das novidades a partir do completo |
| `Apresentacao_Seminario_Novembro2026.pptx` | a apresentação completa, **78 slides** — para depois de validadas as novidades |
| `01_GUIA_PARA_APRESENTAR.docx` | o guia em linguagem comum: cada número explicado, o roteiro de 20 min e as perguntas prováveis com resposta |
| `02_NOTA_AOS_ORIENTADORES.docx` | **para enviar aos professores**: Parte I com o que foi acrescentado à apresentação, Parte II com a proposta do Artigo 2 |
| `_gerar_nota_orientadores.py` | gera o `02_…docx` |
| `_ppt_nov.py` | toolkit e carga dos dados reais (os JSON de `CVM/dados/`) |
| `gerar_apresentacao.py` | gera o `.pptx` a partir do deck de julho |
| `_gerar_guia.py` | gera o `.docx` |
| `_ppt.py` | cópia do toolkit do deck de julho (`duplicate_slide`, `fill_definitions`, …) |

Para regerar tudo:

```
python ../CVM/31_estudo_evento_por_papel.py   # recorte por papel, p/ o Artigo 2
python _gerar_graficos.py                     # os 10 PNG — rode ANTES do relatório e do deck
python _gerar_planilha.py                     # a planilha de 12 abas
python gerar_relatorio.py                     # o relatório detalhado
python gerar_apresentacao_estrutura_julho.py  # o deck na estrutura de julho
python gerar_apresentacao.py                  # deck completo (78)
python gerar_apresentacao_novidades.py        # deck das novidades (44) - depende do completo
python _gerar_guia.py                         # lê o deck completo, então rode depois dele
python _gerar_nota_orientadores.py
```

## As três apresentações, e qual usar

| Deck | Slides | Organização | Para quê |
|---|---|---|---|
| **`Apresentacao_PosJulho_Estrutura_Julho.pptx`** | **53** | **estrutura de julho**, com gráficos | **o que apresentar** |
| `Apresentacao_Novidades_Novembro2026.pptx` | 44 | por bloco de novidade, sem gráficos | versão anterior, superada |
| `Apresentacao_Seminario_Novembro2026.pptx` | 78 | julho + novidades integradas | para depois de validadas as novidades |

O deck de 53 slides **supera** o de 44: mesmo conteúdo, mas organizado nas seções
de julho, como pedido, e com os dez gráficos embutidos.

## Qual apresentação usar

**Decisão do orientando (13/11/2026):** apresentar aos professores **somente as
novidades**. Validadas, elas entram na apresentação final.

`Apresentacao_Novidades_Novembro2026.pptx` tem **44 slides** e nenhum slide de
julho: capa e agenda próprias, os 4 blocos novos, mais dois slides novos que só
existem nela — a explicação da correção para múltiplas comparações (slides 9 e
10) e os quatro slides da proposta do Artigo 2 (36 a 39).

Os slides 9 e 10 foram escritos porque o orientando leu o guia e **não entendeu
o Bonferroni**. A falha da redação original era não mostrar que o limiar
corrigido **não derruba tudo**: a magnitude passa por 49 ordens de grandeza e só
a direção morre. Sem isso o parágrafo parecia dizer "inventamos uma régua dura e
nada sobreviveu".

### O que ficou de fora, por decisão do orientando

**A obtenção da hora dos comunicados** — o Protocolo de Entrega e o Artigo 1 —
sai da apresentação e da dissertação por ora. Removidos: o slide dedicado, a
linha "Marcação de hora" do quadro comparativo, a contribuição correspondente, a
citação do Artigo 1 como fonte no slide de FR × CM, e a linha nominal do Artigo
1 no cronograma (passou a "Artigos — redação, revisão e submissão").

**O que foi mantido, e por quê:** a afirmação de que os comunicados são
atribuídos ao pregão correto. O *lead-lag* — usar apenas informação anterior ao
pregão que se tenta prever — é estrutural ao método e não se sustenta sem ela.
Se a intenção for remover também isso, o desenho precisa ser rediscutido, não
apenas editado.

## O Artigo 2 (Parte II da nota)

Os professores pediram um artigo comparando a PETR4 com cinco outras ações
influentes da B3. A proposta está na Parte II de `02_NOTA_AOS_ORIENTADORES.docx`.

**Seleção indicada** (peso na carteira teórica do Ibovespa, mesmo critério já
usado): VALE3, ITUB4, SBSP3, BBDC4 e B3SA3. Alternativa de maior potência,
registrada e não adotada: trocar BBDC4 e B3SA3 por BBAS3 e ITSA4.

**O artigo não exige experimento novo.** Direção, volatilidade, efeito do
FinBERT, betas e simulação econômica já estão medidos por papel. O único item
que faltava — o estudo de evento **desagregado por papel** — foi obtido por
recorte de `dados/_ar_por_evento.csv`, que o estudo do Artigo 1 já havia
gravado. `CVM/31_estudo_evento_por_papel.py` confere o agregado antes de
seguir: razão 1,3253 e CAR −0,0413%, idênticos aos publicados.

**O achado preliminar, que é o conteúdo próprio do artigo:** após Bonferroni
(limiar 0,002778, 18 testes), a magnitude é significativa em **5 de 9** papéis
avaliáveis e a direção em **nenhum** — a dissociação se reproduz. Mas a
concentração na cauda é **heterogênea**, e a PETR4 é o extremo: reúne a menor
mediana (0,860) e o maior p99 (10,11). Em VALE3, ITUB4, SBSP3 e BBDC4 a mediana
fica acima de 1, isto é, nesses papéis o Fato Relevante típico já move mais que
um dia comum. **Isso qualifica a validade externa da dissertação** e deve ser
enunciado por nós antes que o seja por um arguidor.

ITSA4 serve de exemplo didático: direção com p = 0,045, que não sobrevive ao
limiar corrigido — exatamente o resultado que um desenho sem correção para
múltiplas comparações publicaria como descoberta.

## O que o seminário precisa entregar

Decisão dos orientadores nesta semana: **os experimentos e a coleta estão
encerrados.** O seminário apresenta, além do que foi apresentado em julho:

1. a **evolução** da pesquisa desde julho/2026;
2. os **resultados** dos experimentos;
3. as **conclusões**;
4. o **cronograma** e a data prevista de defesa — **março de 2027**.

## Como a apresentação foi construída

Partiu de `seminario_julho2026/Apresentacao_Seminario_Julho2026_v2.pptx` e
**preservou a estrutura**: introdução, perguntas e hipóteses, fundamentação,
trabalhos relacionados, método, resultados, cronograma. Sobre ela:

**Slides atualizados:** capa (subtítulo do seminário), agenda (4 blocos novos),
Conceitos Fundamentais (entraram HAR, Prophet, modelo de mercado e bootstrap
em blocos de data), e o divisor de resultados — que deixou de ser
"Preliminares".

**Quatro blocos novos, 31 slides acrescentados** (os blocos ocupam 40 slides,
porque 9 deles são slides de julho que ficaram dentro do bloco de resultados):

- **A Evolução desde Julho de 2026** — slides 37 a 43: o que mudou, a fonte da
  CVM, o relógio da CVM, de um ativo para dez, a troca de alvo e o rigor
  estatístico.
- **Resultados dos Experimentos** — slides 44 a 66. Os slides 45 a 49 são os de
  julho (corpus de jornal, PETR4); de 50 a 66 são novos: estudo de evento, Fato
  Relevante × Comunicado, efeito de cauda, quanto a notícia move, direção nos
  dez papéis, GARCH × Prophet, o efeito do FinBERT, a simulação em reais, as
  quatro tentativas de filtrar e a troca de alvo.
- **Conclusões** — slides 67 a 73: resposta a cada pergunta, veredito das
  hipóteses, o gargalo, limitações, contribuições e a mensagem central.
- **Cronograma e Defesa** — slides 74 a 76.

**Quatro slides de julho saíram**, por redundância com as seções novas:
"Discussão dos Resultados", "Próximas etapas" (substituída pelo cronograma
novo), "Modelagem Preditiva Direcional" (repetia em texto a tabela de
"Experimentos e Resultados: Direção") e duas das três "Lacunas da Literatura",
que eram o mesmo slide em construção progressiva.

## Procedência dos números

**Nenhum número foi digitado à mão.** Os geradores leem os JSON de resultado:

| JSON | O que fornece |
|---|---|
| `numeros_artigo1.json` | Artigo 1: 20.421 documentos, 56 papéis, FR × CM |
| `estudo_evento_resultado.json` | 16.437 eventos: direção, magnitude, cauda |
| `quanto_a_noticia_move.json` | PETR4: quanto cada tipo de noite move |
| `comparativo_top10_acoes.json` | direção nos 10 papéis |
| `prophet_vs_garch_svm_xgboost.json` | GARCH × Prophet e o efeito do FinBERT |
| `simulacao_reais_por_investidor.json` | a simulação em reais |
| `retorno_anormal_e_painel.json` | betas, braços bruto × anormal, bootstrap |
| `reexecucao_alvo_anormal.json` | volatilidade e direção com alvo anormal |
| `periodo_teste.json` | a janela de teste, derivada do split |

## Dois pontos a declarar na sessão

**1. A pendência do backtest.** O parágrafo do Cap. 4 que reporta "+22,1% da
estratégia contra +2,6% da passiva, Sharpe 0,7 contra 0,2" saiu de
`src/modelagem/07_analises_finais_petr4.py`, que compunha retorno **logarítmico**
por multiplicação. O código foi corrigido; **falta reexecutar** — depende de
`Mestrado_PETR4/base_master_petr4.csv`, ausente nesta máquina. Ver
`_memoria_claude/memory/retorno-log-composto-errado.md`.

**2. O tempo.** 78 slides não cabem em 20 minutos. A seção 8 do guia traz o
roteiro curto, com os números de slide lidos do próprio arquivo.

## Limitação do ambiente

A exportação de slides para PNG via PowerPoint COM **não funciona nesta
máquina** — falha também no arquivo de julho, que é o que o Vanderlei
apresentou, então não é problema do arquivo gerado. A conferência de
formatação foi feita por cálculo de densidade de texto: nenhum slide novo é
mais denso que o mais denso de julho (34 caracteres por polegada quadrada).
