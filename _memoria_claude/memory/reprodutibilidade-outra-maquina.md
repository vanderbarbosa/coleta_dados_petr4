---
name: reprodutibilidade-outra-maquina
description: O que o git traz e o que não traz para rodar a pesquisa em qualquer máquina; o utilitário dados_da_pesquisa.py e a regra de que o corpus de texto vai só para o repositório privado
metadata:
  type: project
---

Em 30/12/2026, na máquina do trabalho, o autor pediu que a pesquisa rodasse
**100% de qualquer máquina**, não só da de casa. O inventário mostrou que um
clone traz o código, o braço da CVM inteiro (34 MB de comunicados,
embeddings), o OHLCV e 14 arquivos de `Mestrado_PETR4/` (acertividade,
conjunto-ouro xlsx/txt, modelo_meta...), mas **não** traz as bases que os
scripts 06, 10, 14 e os geradores do FLAIRS leem. Na máquina do trabalho todas
estão ausentes; só a de casa as tem.

**Faltam no git (lidas pelos scripts):** `base_master_petr4.csv`,
`base_financeira_petr4.csv`, `noticias_com_sentimento.csv`,
`resultados_significancia_petr4.json`, `resultados_vol_quantilica_petr4.json`,
`teto_do_classificador.json`, `resultados_modelos_petr4.csv`,
`definicao_split_temporal.csv`, `conjunto_ouro/conjunto_ouro_gabarito_modelo.csv`,
além de índices de sentimento, `base_master_enriquecida`, os `base_textual_*`
e dezenas de JSONs de resultado. A causa é o `.gitignore`
(`Mestrado_PETR4/*` e `*.csv` global).

**A ferramenta:** `reprodutibilidade/dados_da_pesquisa.py`, testada em par de
repositórios sintéticos em 30/12.
- `conferir` (padrão) lista as bases essenciais e todo dado fora do git;
  sai com 1 se falta essencial.
- `empacotar` (em casa) faz `git add -f` dos numéricos ≤ 50 MB e comprime
  os maiores em `reprodutibilidade/pacote/*.gz` (recusa acima de 95 MB).
- `exportar-privado --destino C:\mestrado\continuidade` copia o corpus de
  texto, comprimido, para `dados_petr4/` do repositório privado.
- `restaurar [--origem ...]` descomprime na máquina nova.

**Por que o corpus de texto não vai ao público.** `coleta_dados_petr4` é
público de propósito: publica o site pelo GitHub Pages, que em conta gratuita
exige repositório público (ver [[dois-repositorios-um-publico]]). Manchete e
resumo de portal são conteúdo de terceiros. Por isso eles vão para
`mestrado-continuidade`, que é privado. A detecção pega nomes `noticias_`,
`base_textual_` e `corpus_`, e CSVs com coluna titulo, resumo ou texto.
`noticias_com_sentimento.csv` cai nessa regra, e o script 14 depende dele:
sem o privado clonado, o 14 não roda em máquina nova.

**Roteiro em casa (uma vez):**
1. `git pull`
2. `python _memoria_claude/restaurar_memoria.py`
3. `python Artigos/Artigo_FLAIRS2027/validar_em_casa.py` (roda o 14 e gera
   `dados/revisao_flairs.json`)
4. `python reprodutibilidade/dados_da_pesquisa.py empacotar`
5. `python reprodutibilidade/dados_da_pesquisa.py exportar-privado --destino C:\mestrado\continuidade`
6. Commit e push nos dois repositórios.

Depois disso, em qualquer máquina: clonar os dois, rodar `restaurar` duas
vezes (sem e com `--origem`) e depois `conferir`.

**Riscos que ficaram registrados:**
- **Duplo-cego do FLAIRS.** O repositório público traz a versão PT do artigo
  com os nomes dos autores, ao lado da EN anônima. Um revisor que busque o
  título acha a autoria. Decidir com os orientadores antes de 01/02/2027:
  tirar `Artigos/Artigo_FLAIRS2027/` do público até a decisão ou aceitar o
  risco. Esta memória também está no público (`_memoria_claude/`), o que
  contradiz a regra de [[dois-repositorios-um-publico]]. A contradição é
  antiga e não foi resolvida aqui.
- `Referencial_Teorico/` não tem cópia recuperável.
- PyTorch local quebrado ([[ambiente-torch-quebrado]]). Os scripts 06, 10 e
  14 não usam torch; o 03 (sentimento) usa.
- O disco C: do trabalho chegou a 100% em 30/12 e causou "unable to write new
  index file". Depois ficou com 35 GB livres.
- Não rodar os scripts 04 e 10 para "regerar" dados: o 04 reescreve
  `base_master_petr4.csv` (ver [[flairs40-validacao-em-casa]]).
