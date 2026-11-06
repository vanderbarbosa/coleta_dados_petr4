---
name: seminario-novembro2026
description: 06/11/2026 — orientadores ENCERRARAM experimentos e coleta; seminário na semana de 26/11/2026 e defesa prevista para março/2027. Deck de 78 slides e guia para leigo em seminario_novembro2026/
metadata:
  type: project
---

**06/11/2026.** O Vanderlei mostrou aos orientadores o acumulado dos
experimentos e eles **encerraram a fase de experimentos e de coleta**. A
pesquisa entra em modo redação-revisão-defesa.

**Dois marcos novos, ambos definidos pelos orientadores:**

| marco | data |
|---|---|
| Seminário de acompanhamento | **semana de 26/11/2026** |
| **Defesa da dissertação** | **março de 2027** |

O seminário deve apresentar, além do que foi apresentado em julho/2026
(ver [[seminario-julho2026]]): a **evolução** da pesquisa, os **resultados**
dos experimentos, as **conclusões**, o **cronograma** e a data de defesa.

**Entregue em `seminario_novembro2026/`:**

- `Apresentacao_Seminario_Novembro2026.pptx` — **78 slides**, partindo do deck
  de julho e **preservando a estrutura**. Blocos novos: Evolução (37–43),
  Resultados (44–66, dos quais 50–66 são novos), Conclusões (67–73),
  Cronograma e Defesa (74–76). Saíram 4 slides de julho por redundância
  ("Discussão dos Resultados", "Próximas etapas", "Modelagem Preditiva
  Direcional" e duas das três "Lacunas da Literatura", que eram construção
  progressiva do mesmo slide).
- `01_GUIA_PARA_APRESENTAR.docx` — o guia em linguagem comum, 10 seções: cada
  número traduzido, o **roteiro de 20 minutos** (os 78 slides não cabem) e
  **10 perguntas prováveis com resposta pronta**.
- `gerar_apresentacao.py`, `_gerar_guia.py`, `_ppt_nov.py`, `00_LEIA-ME.md`.

**NENHUM número digitado à mão** — os dois geradores leem os JSON de
`CVM/dados/`. O guia lê os números de slide do próprio `.pptx`, porque na
primeira versão eu escrevi o roteiro com índices estimados e eles estavam
errados.

**Três bugs meus, corrigidos, que valem para a próxima vez que eu editar um
PPTX deste projeto:**

1. **Âncora por substring pega a agenda.** `slide_index_by_text(prs, "Conclusões")`
   acha o slide 2, onde a agenda diz "7 · Conclusões" — e os slides novos vão
   para o início do deck. Criado `idx_titulo()`, que compara o TÍTULO exato, e
   `resolve_idx()`, que tenta título antes de substring.
2. **Divisor duplicando o slide errado.** `add_divisor` buscava "Resultados
   Preliminares" como referência; depois de eu renomear aquele slide, a busca
   devolvia −1 e `duplicate_slide(prs, -1)` duplicava o ÚLTIMO slide do deck
   ("Fim"). Referência fixada em "Fundamentação Teórica", por título exato.
3. **Pontos percentuais formatados como porcentagem.** `ganho_pp` é diferença
   entre duas taxas: "+0,95 pp", nunca "+0,95%". Criado `pp()` separado de `pc()`.

**PowerPoint COM não funciona nesta máquina** — `Presentations.Open` falha com
"could not open the file" **também no arquivo de julho**, que é o que ele
apresentou. Logo não é problema do arquivo gerado. Conferência de formatação
feita por **densidade de texto**: nenhum slide novo passa dos 34 caracteres por
polegada quadrada, que é o máximo do deck de julho.

**A narrativa fechada do seminário, em cinco frases** (está na seção 2 do guia):
direção **não** se prevê (132 configurações, nenhuma sobrevive a Bonferroni);
volatilidade **sim** o texto informa (magnitude 1,325×, p≈10⁻⁵³), mas o ganho
preditivo é desprezível; a pesquisa ficou mais forte como **evidência** (1→56
papéis, fonte oficial, testes mais duros) sem mudar de resultado; e a conclusão
é que o gargalo é a **raridade do evento**, não a falta de engenho.

**Veredito das hipóteses, para citar sem hesitar:** H1 (direção) **REJEITADA**;
H2 (antecipa risco) **SUSTENTADA com ressalva** — antecipar não é prever com
utilidade prática; H3 (viés de negatividade) **SUSTENTADA**.

**How to apply:** a pendência de [[retorno-log-composto-errado]] deve ser
declarada na sessão: o backtest do Cap. 4 (+22,1% × +2,6%) precisa ser
recalculado e depende de `base_master_petr4.csv`, ausente nesta máquina.
Relacionado: [[janela-de-teste-e-o-que-ela-limita]],
[[finbert-nao-acrescenta-nos-dois-times]], [[artigo-1-relogio-da-cvm]],
[[entregar-pouco-e-compreensivel]].
