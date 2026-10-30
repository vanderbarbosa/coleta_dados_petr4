---
name: janela-de-teste-e-o-que-ela-limita
description: 30/10/2026 — a base tem 2.316 pregões (2017–2026); 23/05/2024 é só onde o TESTE começa. Alargar o teste de 579 para 1.158 dias aperta a margem de ±4,1 para ±2,9 pontos — e nenhum resultado chega perto disso
metadata:
  type: project
---

**30/10/2026.** O orientando perguntou por que usamos só de 23/05/2024 para
frente. A pergunta é da banca, e a resposta ficou registrada em
`CVM/30_periodo_do_teste.py` → `dados/periodo_teste.json`, que o gerador do
.docx agora lê em vez de carregar datas digitadas.

| fatia | de | até | pregões |
|---|---|---|---|
| base completa (57 tickers) | 01/06/2017 | 15/09/2026 | **2.316** |
| treino + validação | 01/06/2017 | 22/05/2024 | 1.737 |
| **teste** | **23/05/2024** | 15/09/2026 | **579** (845 dias, 2,31 anos) |

**Dois limites distintos, e não confundir:**

1. **Para trás de 2018 não há texto.** Preço existe desde 2017 (e antes), mas
   os comunicados da CVM começam em **02/01/2018** (`Data_Entrega`) e as
   notícias coletadas também (`data_publicacao` 02/01/2018 a 31/08/2026,
   16.058 no corpus dos 3 ativos). Pesquisa sobre efeito de texto não usa
   período sem texto.
2. **O corte 60/15/25 é escolha nossa**, e é ele que fixa a precisão.
   Quantificado (IC95 = 1,96 × 0,5 / √n, acerto perto de 50%):

| corte | treino | teste | 1º dia do teste | IC por ação |
|---|---|---|---|---|
| **60/15/25 (atual)** | 1.737 | 579 | 23/05/2024 | **±4,07 pp** |
| 50/10/40 | 1.389 | 927 | 28/12/2022 | ±3,22 pp |
| 40/10/50 | 1.158 | 1.158 | 26/01/2022 | ±2,88 pp |

**O argumento que fecha a questão:** dobrar a janela de teste aperta a margem
para ±2,9 pp, e **nenhuma vantagem medida nesta pesquisa chega perto de 2,9
pp**. Logo o corte não é o que separa fracasso de sucesso — alargá-lo é ganho
de rigor, não caminho para resultado positivo. Coerente com
[[retorno-anormal-e-inferencia-por-data]]: o teto é (nº de dias ÷ correlação),
e só o HORIZONTE o move, não o nº de papéis.

**How to apply:** responder a pergunta sobre período citando os 2.316 pregões
da base primeiro — "23/05/2024" sozinho faz parecer que a pesquisa usa dois
anos de dados. E nunca mais digitar a janela de teste num gerador: ler de
`dados/periodo_teste.json`.
