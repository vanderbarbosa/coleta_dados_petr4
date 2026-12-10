---
name: artigo-flairs40
description: "sétimo artigo, decidido em 10/12/2026; o portão é o resumo de 22/01/2027, não o prazo de 01/02"
metadata:
  node_type: memory
  type: project
  originSessionId: 08181b53-ca1d-41ae-a256-cc9d79527860
  modified: 2026-12-10T21:18:39.179Z
---

Decidido em reunião com os orientadores em 10/12/2026: submeter *full paper*
(6 páginas sem referências) ao **FLAIRS-40**, 24 a 27 de maio de 2027,
TradeWinds Resort, St. Pete Beach, Flórida. Pasta
`Artigos/Artigo_FLAIRS2027/`, plano em `PLANEJAMENTO.md`.

**O portão é 22/01/2027, não 01/02.** A submissão tem duas etapas e a chamada
é taxativa: sem o resumo registrado no EasyChair até 22/01, a submissão do
artigo em 01/02 fica impossível. Notificação em **09/03/2027** — o mesmo mês
da defesa. *Camera-ready* em 05/04. A conferência é presencial e exige um
autor fisicamente presente, mais um autor disposto a atuar como revisor.

**Quatro restrições do template** (`FLAIRS-Paper-Template.zip`, da própria
organização, extraído em `Artigos/Artigo_FLAIRS2027/template/`): papel
**letter**, não A4; o `flairs.sty` é **incompatível com `natbib`** e o `\cite`
nativo já produz "(Autor Ano)"; **seções não numeradas**
(`secnumdepth{0}`); e **sem número de página**, com aviso de *copyright*
obrigatório. Figuras devem funcionar em preto e branco.

**A revisão é duplo-cega**, e isso tem um efeito que passa fácil: **o
repositório público não pode ser citado na versão submetida** — um link do
GitHub identifica o autor num clique. Ver [[dois-repositorios-um-publico]].

**A tese aprovada** (a decisão central, tomada em 10/12): os orientadores
pediram demonstração de IA nos dois alvos, mas a direção não é previsível na
base atual (51,45% contra majoritária de 53,14%, binomial p=0,24). Em vez de
prometer previsão direcional, o artigo **mede o teto da direção** e **entrega
o ganho na volatilidade**. As duas contribuições de método:

- **O teste de teto de rótulo** — troca-se o rótulo do modelo pelo rótulo
  humano e repete-se a previsão. A direção não se move (50,91% contra base de
  52,8%, p=0,876), mas a volatilidade se move (razão 1,205, p=0,098). Mata a
  objeção que atinge todo resultado negativo: *"e se o classificador fosse
  melhor?"*
- **O comitê quantílico ponderado** — +10,92% de R²-OS sobre o HAR, contra
  +3,76% com pesos iguais, o que mostra que a ponderação é o mecanismo.

Nenhum experimento novo é necessário. Ver [[material-para-novos-artigos]].

**Pendências de 10/12/2026:**

- **A trilha.** Recomendação: **HYDRA** (*Heterogeneous Data, Uncertainty
  Reasoning and Applications*) — os três substantivos do nome são o artigo. O
  autor perguntou pela trilha do TradeWise, e **não foi possível verificar
  qual foi**: `journals.flvc.org`, DBLP e Semantic Scholar todos recusam
  cliente automatizado. A folha de abertura do PDF nomeia a trilha, então a
  decisão espera o download. Pesa a favor da HYDRA que a *Neural Networks and
  Data Mining* de 2025 foi **extinta** e a *Uncertain Reasoning* de 2025 é
  justamente a que **virou HYDRA**.
- **Três PDFs a baixar à mão**, em `referencia/`. O que mais importa é
  **TradeWise: Towards Context-Aware Stock Market Predictions with Sentiment
  and Political Insights** (Marpaung e Masterson, FLAIRS-38, 2025,
  `journals.flvc.org/FLAIRS/article/view/139025`) — previsão de ação com
  sentimento usando Random Forest, SVM e KNN, o mais próximo da pesquisa que
  existe nos anais.
- **Vigiar o artigo do RANLP**, que é o mais próximo dos seis anteriores: a
  FLAIRS proíbe submissão concorrente. A separação é real (RANLP usa o corpus
  da CVM; a FLAIRS usa o de imprensa, e o teto e o comitê não aparecem no
  RANLP), mas precisa estar escrita. Ver [[seis-artigos-por-pasta]].

**Aprendizado operacional:** o heredoc do bash nesta máquina **engole
contrabarras** mesmo com delimitador entre apóstrofos — `\\begin` chega ao
Python como `\begin`, que vira caractere de controle. Para escrever LaTeX, usar
a ferramenta de escrita de arquivo, não heredoc.
