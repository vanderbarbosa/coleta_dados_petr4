---
name: entregas-docx-e-dois-idiomas
description: "Regra permanente de 11/12/2026 — todo documento de revisão sai em .docx e todo artigo sai em EN+PT, de fonte única, com um projeto Overleaf por idioma"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 08181b53-ca1d-41ae-a256-cc9d79527860
  modified: 2026-12-11T14:32:12.667Z
---

Pedido do autor em 11/12/2026, ao receber o pedaço 2 do artigo do FLAIRS em
Markdown: **"isso dificulta a minha leitura para revisão... Sempre faça isso,
gere o documento de revisão em docx e o arquivo para eu colocar no overleaf,
por hora vamos fazer um documento em ingles e um em portugues, vou criar dois
overleaf um para cada idioma."**

**Why:** ele revisa em Word, não em Markdown — e revisa nos dois idiomas,
porque o texto em português também alimenta a dissertação. Markdown no
terminal não é superfície de revisão para quem vai comentar o texto.

**How to apply:**

- Todo documento de revisão: o `.md` continua sendo a fonte versionada e um
  `.docx` é gerado ao lado. O `.gitignore` do projeto já deixa `*.docx` fora,
  porque é reconstruível.
- Todo artigo: **inglês e português**, de uma fonte única com os dois idiomas
  lado a lado. Nunca dois arquivos editados à mão — divergem na primeira
  correção de número.
- Veículo que recebe LaTeX: a mesma fonte gera **um projeto Overleaf por
  idioma** (`overleaf_en/`, `overleaf_pt/`), e os `.tex` gerados não se
  editam à mão. O cabeçalho de cada arquivo gerado avisa isso.
- A versão em português nunca é a de submissão — ver
  [[artigos-bilingues-en-pt]].

**A infraestrutura (já existia metade dela):**

| Arquivo | Papel |
|---|---|
| `Artigos/_render_bilingue.py` | tuplas (en, pt) → `ARTIGO_EN.docx` + `ARTIGO_PT.docx`. Já servia os seis artigos anteriores |
| `Artigos/_render_latex.py` | **novo** — as mesmas tuplas → `main.tex`, um por idioma |
| `Artigos/_md_para_docx.py` | **novo** — `.md` → `.docx`; entende tabela, citação em bloco e bloco de código |
| `Artigos/_bib.py` | **novo** — lê o `.bib` e monta `(Autor Ano)` e a lista de referências para o Word, que não tem BibTeX |

Modelo de uso completo: `Artigos/Artigo_FLAIRS2027/_gerar_artigo.py` — um
comando, sete saídas. `Revisao_Dissertacao/gerar_parecer_docx.py` virou um
invólucro de cinco linhas sobre `_md_para_docx.py`.

**Marcação comum aos dois renderizadores** (importante: `{{ }}` NÃO serve
como marcador de matemática, porque colide com o escape de f-string e chega
como `{ }`; por isso é `<< >>`):

| Marca | LaTeX | Word |
|---|---|---|
| `**x**` | `\textbf{x}` | negrito |
| `//x//` | `\emph{x}` | sem marca |
| `[[chave]]` | `\cite{chave}` | `(Autor Ano)`, do `.bib` |
| `<<R^2>>` | `$R^2$` | `R²` |
| ` -- ` | `---` | travessão |

Ver também [[dissertacao-latex-overleaf]] e [[artigo-flairs40]].
