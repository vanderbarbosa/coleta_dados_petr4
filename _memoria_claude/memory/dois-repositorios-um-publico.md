---
name: dois-repositorios-um-publico
description: "O código vive num repositório público que publica um site; memória, transcrições e correspondência vivem num repositório privado separado"
metadata:
  node_type: memory
  type: project
  originSessionId: e67d9568-f237-42a4-98cf-b2171797bb18
  modified: 2026-12-05T13:25:20.950Z
---

Em 05/12/2026, na troca de máquina, ficou fixado que a pesquisa mora em
**dois repositórios**, e a separação não é arrumação — é contenção.

| repositório | visibilidade | conteúdo |
|---|---|---|
| `vanderbarbosa/coleta_dados_petr4` | **público** | código, dados, dissertação, slides |
| `vanderbarbosa/mestrado-continuidade` | **privado** | memória, transcrições, dossiê de retomada |

**Por que o público não pode receber tudo.** Ele publica um site pelo GitHub
Pages (`vanderbarbosa.github.io/coleta_dados_petr4`, no ar), e em conta
gratuita Pages exige repositório público — então torná-lo privado tiraria o
site do ar. Logo o repositório fica público, e nada de transcrição de conversa,
memória ou correspondência com os orientadores entra nele: resultados não
defendidos, o e-mail do autor e o material do colega ficariam na internet
aberta. O próprio `.gitignore` já carregava essa preocupação, na linha
"Apresentação de colega (não versionar em repo público)".

**Duas armadilhas do `.gitignore` desse repositório**, ambas verificadas:

1. Ele **não** remove o que já estava rastreado. O corpus da CVM (34 MB), o
   OHLCV, os embeddings e o zip do Overleaf **estão** versionados apesar das
   regras `*.csv` e `*.npz` — um `clone` traz a base. Não presumir que uma
   regra de ignore signifique arquivo ausente.
2. Em troca, ele deixava fora dois arquivos insubstituíveis, acrescentados à
   força no commit `b1c9775`: `capitulos/4s-petr4-em-foco.tex` e
   `CVM/dados/distribuicao_capital_papeis.csv`.

**O `CLAUDE.md` nasceu nessa mesma migração.** Até 05/12/2026 o repositório não
tinha nenhum, e as regras permanentes do autor existiam **somente** na memória
externa — que não viaja num clone. Agora viajam as duas vias: o `CLAUDE.md` no
repositório público e os registros longos na `memoria/` do privado.

**Como aplicar:** antes de versionar qualquer coisa, perguntar em qual dos dois
ela entra. Transcrição, memória, nota aos orientadores, e-mail → privado. Se
for preciso reconstituir uma sessão em outra máquina, o caminho tem de ser
recriado idêntico (`C:\mestrado\coleta_dados_petr4`), porque a pasta de
histórico deriva do diretório de trabalho — `C:\mestrado` virou `c--mestrado`.
E a transcrição é arquivo **vivo**: todo snapshot nasce desatualizado, daí o
`atualizar_transcricao.ps1`, que roda por último.

Relacionado: [[escopo-em-toda-tabela]], [[artigo-da-hora-nao-se-anuncia]].
