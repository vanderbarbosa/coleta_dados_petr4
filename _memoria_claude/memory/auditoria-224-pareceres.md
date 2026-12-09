---
name: auditoria-224-pareceres
description: Pendência que bloqueia o artigo do WASSA — conferir à mão os 224 pareceres; 2 a 3 h; guia pronto e script de recálculo testado
metadata:
  type: project
---

**O número principal do artigo do WASSA ainda é preliminar.** O próprio
`Artigos/Artigo_2_Auditoria_do_Classificador/dados/resultado.json` traz um
campo de aviso dizendo que exige auditoria manual antes de ser reportado.

**Por quê:** o veredito do analista foi extraído do título por regra
automática, e a regra erra de três maneiras já documentadas — inversão de
polaridade, empresa errada, e "não é parecer de analista".

**O que já está pronto (09/12/2026):**
- `GUIA_DA_AUDITORIA.docx` — procedimento linha a linha, com casos REAIS do
  arquivo, as quatro perguntas de verificação e a ordem de trabalho
- `recalcular_apos_auditoria.py` — **testado com simulação**: lê o CSV
  preenchido, aplica S/N/X, recalcula kappa, matriz e distribuições, e
  reescreve o JSON removendo o aviso

**Os códigos:** `S` = extração certa · `N` = direção errada (preencher
`AUDITORIA_rotulo_certo`) · `X` = não é parecer, remove o caso.

**Prioridade de leitura:** as 15 linhas com verbo de corte/remoção no título
(é onde mora a inversão de polaridade) e as 64 com casa genérica "analista"
(é onde mora o "não é parecer").

**Erro real já encontrado:** *"S&P rebaixa perspectiva de nota de crédito"*
foi rotulado **Positive** porque a regra pegou "positiva para" de outro ponto
da frase.

**Why:** sem isso o artigo não pode ser submetido — o revisor de conferência
de avaliação pergunta exatamente por esse procedimento.

**How to apply:** o autor pretende fazer em 10/12/2026. Se o kappa subir muito
(>0,40) ou o conjunto encolher muito (<120), as seções 5 e 6 do artigo precisam
de reescrita — ele foi avisado disso no guia. Ver [[artigo-wassa2027]].
