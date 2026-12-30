# Baixar o projeto em outra máquina

Este arquivo existe para ser lido **pelo navegador, direto no GitHub**, antes
de clonar qualquer coisa — porque os primeiros passos acontecem antes de você
ter o repositório na mão.

A pesquisa mora em dois repositórios:

| repositório | visibilidade | conteúdo |
|---|---|---|
| `vanderbarbosa/coleta_dados_petr4` | público | código, dados, dissertação, slides |
| `vanderbarbosa/mestrado-continuidade` | **privado** | memória do projeto, transcrição das sessões, dossiê de retomada |

> **Antes de abandonar a máquina antiga**, rode nela
> `C:\mestrado\continuidade\atualizar_transcricao.ps1`. A transcrição é um
> arquivo que vai sendo escrito enquanto a conversa acontece: qualquer
> snapshot anterior está desatualizado.

---

## 1. Ache o clone antigo, se houver

```powershell
Get-ChildItem C:\, D:\ -Directory -Recurse -Depth 3 -Filter "coleta_dados_petr4" `
  -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName
```

## 2. Diagnostique antes de tocar em nada

```powershell
cd <a pasta que apareceu>
git status                 # trabalho local não commitado?
git log --oneline -1       # em que commit ela parou?
git stash list             # algo guardado?
git remote -v              # aponta para o repositório certo?

Test-Path Mestrado_PETR4\base_master_petr4.csv
Test-Path Referencial_Teorico
```

**Os dois últimos são o motivo de não apagar a pasta antiga.** São arquivos
que o `.gitignore` mantém fora do versionamento e que **já não existem na
máquina de origem**: `base_master_petr4.csv` é o que bloqueia o backtest
econômico, e `Referencial_Teorico/` guarda os PDFs do referencial. Se algum
devolver `True`, um clone antigo tem material que o git não traz. Copie.

## 3. Salve o que for local

```powershell
git stash push -u -m "trabalho local antes da atualizacao"   # alterações
git branch backup-local                                      # commits locais
```

## 4. Atualize o código

**O caminho importa, e só por um motivo:** a pasta de histórico de conversas
deriva do diretório de trabalho — `C:\mestrado` virou `c--mestrado`. O código
roda em qualquer lugar; o histórico só é encontrado no caminho igual.

Se o clone antigo **já está** em `C:\mestrado\coleta_dados_petr4`:

```powershell
cd C:\mestrado\coleta_dados_petr4
git fetch origin
git pull origin main
```

Se está **em outro lugar**, renomeie a antiga e clone no caminho certo:

```powershell
Rename-Item <pasta antiga> coleta_dados_petr4_antigo
New-Item -ItemType Directory -Force C:\mestrado
cd C:\mestrado
git clone https://github.com/vanderbarbosa/coleta_dados_petr4.git
```

E traga o que não vem pelo git, se o passo 2 achou:

```powershell
Copy-Item "<antiga>\Mestrado_PETR4\base_master_petr4.csv" `
          "C:\mestrado\coleta_dados_petr4\Mestrado_PETR4\" -ErrorAction SilentlyContinue
Copy-Item "<antiga>\Referencial_Teorico" `
          "C:\mestrado\coleta_dados_petr4\" -Recurse -ErrorAction SilentlyContinue
```

O clone pesa **cerca de 250 MB**: o corpus da CVM (34 MB), o OHLCV e os
embeddings estão versionados, apesar das regras de ignore, porque foram
rastreados antes delas. A base vem com o clone.

Se o `pull` reclamar que um arquivo **não rastreado** seria sobrescrito, é um
arquivo que passou a ser versionado. Renomeie o seu, refaça o `pull`, compare
depois.

## 5. Memória e transcrição

```powershell
cd C:\mestrado
git clone https://github.com/vanderbarbosa/mestrado-continuidade.git continuidade
cd continuidade
.\restaurar.ps1
```

Esse repositório é privado, então o git pede autenticação. Se abrir o
navegador, autorize. Se pedir usuário e senha no terminal, a senha **não** é a
do GitHub — é um Personal Access Token (Settings → Developer settings →
Personal access tokens, escopo `repo`).

Se o PowerShell recusar o script por política de execução:

```powershell
powershell -ExecutionPolicy Bypass -File .\restaurar.ps1
```

O script descompacta a transcrição e grava a memória em
`%USERPROFILE%\.claude\projects\c--mestrado\memory\`. Se a pasta de histórico
tiver outro nome, passe `-Projeto <nome>`.

## 5b. Dados da pesquisa que o `.gitignore` deixa fora (desde 30/12/2026)

`Mestrado_PETR4/*` e `*.csv` são ignorados. As bases centrais
(`base_master_petr4.csv`, `noticias_com_sentimento.csv`,
`base_financeira_petr4.csv`, os JSONs de resultado) só entram no git por
`reprodutibilidade/dados_da_pesquisa.py`:

```powershell
cd C:\mestrado\coleta_dados_petr4
python reprodutibilidade\dados_da_pesquisa.py                 # o que falta?
# Na máquina QUE TEM os dados (a de casa):
python reprodutibilidade\dados_da_pesquisa.py empacotar       # numéricos -> público
python reprodutibilidade\dados_da_pesquisa.py exportar-privado --destino C:\mestrado\continuidade
# Na máquina NOVA, depois do pull dos dois repositórios:
python reprodutibilidade\dados_da_pesquisa.py restaurar       # .gz do público
python reprodutibilidade\dados_da_pesquisa.py restaurar --origem C:\mestrado\continuidade
```

O corpus de texto (manchetes e resumos) **não** vai para o público, que
publica o site e não pode virar privado sem derrubá-lo: vai para o
`mestrado-continuidade`.

## 6. Ambiente Python

```powershell
cd C:\mestrado\coleta_dados_petr4
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

`torch` baixa alguns GB. O `prophet` às vezes exige compilador no Windows — se
ele falhar, comente a linha dele, instale o resto e trate-o à parte; ele só é
usado no braço de volatilidade por séries temporais.

## 7. Confira

```powershell
cd C:\mestrado\coleta_dados_petr4
git log --oneline -1
Test-Path CLAUDE.md
(Get-ChildItem "$env:USERPROFILE\.claude\projects\c--mestrado\memory\*.md").Count
```

Espere o commit mais recente de `main`, `True`, e a contagem de arquivos de
memória. Depois abra o VS Code em **`C:\mestrado`**, não na subpasta.

Documentos e figuras não são versionados — recrie o que precisar:

```powershell
python "Artigos\propostas de artigos\gerar_propostas.py"
python seminario_novembro2026\_gerar_explicacao_slides.py
python seminario_novembro2026\_figuras_mentoria.py
```

**Antes de rodar qualquer gerador, leia o `CLAUDE.md`** — ele traz as regras do
projeto e os riscos operacionais, em especial o de que
`Apresentacao_Seminario_Novembro2026_v4.pptx` foi editado à mão e seria
destruído por uma reexecução de `refinar_deck_v4.py`.
