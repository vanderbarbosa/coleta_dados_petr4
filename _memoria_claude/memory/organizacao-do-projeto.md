---
name: organizacao-do-projeto
description: como o repositório está organizado — pastas de Artigo e de Mentoria — e como restaurar esta memória noutra máquina
metadata:
  type: project
---

Em 20/09/2026 o repositório foi reorganizado a pedido do Vanderlei, que precisa
estudar o material de outra máquina e apresentar aos orientadores.

**Estrutura:**
- `Artigos/Artigo_N_.../` — um diretório por artigo, com `00_LEIA-ME.md`, o texto,
  `fontes/`, `dados/` e `codigo/`. As propostas comparadas ficam em
  `Artigos/00_TRES_PROPOSTAS.docx`; os PDFs das pesquisas citadas em
  `Artigos/_fontes_bibliograficas/`.
- `Mentorias/AAAA-MM-DD_Professores/` — um diretório por reunião, com `00_LEIA-ME.md`
  contendo o que foi pedido, o que foi feito em linguagem simples, e os artefatos.
- `Painel/` — o painel interativo e `00_COMO_APRESENTAR.md`, com roteiro de sete
  minutos.
- `_memoria_claude/` — **esta memória, versionada**.

**A memória é portátil.** Ela vive fora do repositório, em
`~/.claude/projects/<nome-derivado-do-caminho>/memory`, e não vem no clone. Por isso:

    python _memoria_claude/restaurar_memoria.py            # ao abrir noutra máquina
    python _memoria_claude/restaurar_memoria.py --salvar   # ao fim da sessão

O script **procura** a pasta em vez de adivinhar a convenção de nome — a primeira
versão errou ao supor `.lower()` e manter `_`, quando o Claude preserva a
capitalização e troca `_` por `-`.

Dois scripts reconstroem tudo, e são idempotentes: `_organizar_projeto.py` (copia,
não move) e `_gerar_indices.py` (reescreve os LEIA-ME).

Ver [[artigo-1-relogio-da-cvm]] e [[cvm-estudo-de-evento]].

## A armadilha do índice órfão (descoberta em 15/12/2026)

`restaurar_memoria.py` usa `copytree(..., dirs_exist_ok=True)`, que **copia e
sobrescreve, mas nunca apaga**. Isso torna o script seguro nos dois sentidos —
e cria um problema silencioso.

Em 15/12/2026, ao preparar a troca de máquina, as duas cópias divergiam **nos
dois sentidos**: 10 memórias novas só existiam na máquina, e **17 só existiam
no repositório**. Essas 17 tinham sumido da memória viva numa migração — o
`MEMORY.md.bak-pre-migracao` ao lado é o rastro — e o `MEMORY.md` reconstruído
não as listava mais.

**E uma memória fora do `MEMORY.md` é uma memória morta.** O índice é o que
entra no contexto a cada sessão; o arquivo no disco, sozinho, nunca é lido. As
17 continuaram no repositório por meses sem nunca serem carregadas, e entre
elas havia correção de erro de medição ([[retorno-log-composto-errado]],
[[funil-de-dados-da-cvm]]), correção do próprio orientando
([[objetivo-e-o-ativo-nao-o-indice]]) e a analogia que funcionou para explicar
o Bonferroni ([[bonferroni-explicado]]).

Todas foram devolvidas à memória viva e religadas ao índice, numa seção
própria que diz de onde vieram. **Conferência obrigatória depois de todo
`--salvar` e de todo `--restaurar`:** o número de linhas `- [` do `MEMORY.md`
tem de bater com o número de arquivos `.md` menos um (o próprio índice).

    ls memory/*.md | wc -l        # arquivos, inclui o MEMORY.md
    grep -c '^- \[' MEMORY.md     # linhas do índice

Em 15/12/2026, depois do resgate: 75 arquivos e 74 linhas. Confere.

## Sequência para retomar na máquina do serviço

    git clone https://github.com/vanderbarbosa/coleta_dados_petr4.git
    cd coleta_dados_petr4
    python _memoria_claude/restaurar_memoria.py

O clone traz o corpus da CVM, o OHLCV e os JSON de resultado, porque foram
rastreados antes de entrarem no `.gitignore`. **Não vem** `Referencial_Teorico/`
nem os `.docx`, `.pdf` e `.png` — estes se refazem rodando os geradores. Para
o artigo do FLAIRS, um comando só reconstrói tudo:

    python Artigos/Artigo_FLAIRS2027/_gerar_artigo.py

Fechar o Word antes de rodar: um `.docx` aberto não é mais fatal (o gerador
avisa `[TRAVADO NO WORD, nao gravado]` e segue), mas o arquivo travado fica
desatualizado sem que o resultado final acuse.

Ao fim da sessão na outra máquina, o caminho inverso:

    python _memoria_claude/restaurar_memoria.py --salvar
    git add -A -- . ':!seminario_julho2026/DayOff.JPG'
    git commit && git push
