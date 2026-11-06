# Seminário de Acompanhamento — semana de 26 de novembro de 2026

## O que esta pasta contém

| Arquivo | O que é |
|---|---|
| `Apresentacao_Seminario_Novembro2026.pptx` | a apresentação, **78 slides** |
| `01_GUIA_PARA_APRESENTAR.docx` | o guia em linguagem comum: cada número explicado, o roteiro de 20 min e as perguntas prováveis com resposta |
| `_ppt_nov.py` | toolkit e carga dos dados reais (os JSON de `CVM/dados/`) |
| `gerar_apresentacao.py` | gera o `.pptx` a partir do deck de julho |
| `_gerar_guia.py` | gera o `.docx` |
| `_ppt.py` | cópia do toolkit do deck de julho (`duplicate_slide`, `fill_definitions`, …) |

Para regerar tudo:

```
python gerar_apresentacao.py
python _gerar_guia.py          # lê o .pptx, então rode nesta ordem
```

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
