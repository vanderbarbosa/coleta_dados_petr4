# -*- coding: utf-8 -*-
"""
Dados da pesquisa fora do git: conferir, empacotar e restaurar.

Por que existe
--------------
O `.gitignore` deixa de fora `Mestrado_PETR4/*` e todo `*.csv`. Na máquina de
casa, onde a pesquisa rodou, as bases centrais (base_master_petr4.csv,
noticias_com_sentimento.csv, base_financeira_petr4.csv, os JSONs de
resultado...) existem só no disco. Um `git clone` em outra máquina NÃO as
traz, e os scripts 06, 10, 14 e os geradores do artigo param.

Este utilitário resolve isso sem editar o `.gitignore` à mão:

  python reprodutibilidade/dados_da_pesquisa.py              # = conferir
  python reprodutibilidade/dados_da_pesquisa.py conferir     # lista o que falta no git
  python reprodutibilidade/dados_da_pesquisa.py empacotar    # (em casa) põe no git
  python reprodutibilidade/dados_da_pesquisa.py empacotar --repo-privado
  python reprodutibilidade/dados_da_pesquisa.py restaurar    # (máquina nova) descompacta

Regras do empacotamento
-----------------------
* Arquivo de dado <= 50 MB entra com `git add -f` no próprio caminho.
* Arquivo > 50 MB é comprimido em `reprodutibilidade/pacote/<caminho>.gz`
  (o GitHub recusa arquivo acima de 100 MB e avisa acima de 50 MB); se nem
  comprimido couber em 95 MB, é recusado e listado para outra via
  (Release do GitHub ou nuvem).
* CORPUS DE TEXTO (manchetes e resumos de portais) NÃO entra no público.
  `vanderbarbosa/coleta_dados_petr4` é público de propósito (publica o site
  pelo GitHub Pages, que em conta gratuita exige repositório público); o
  texto integral das notícias é conteúdo de terceiros. O corpus vai para o
  repositório PRIVADO `mestrado-continuidade`:

    python reprodutibilidade/dados_da_pesquisa.py exportar-privado --destino C:/caminho/mestrado-continuidade
    python reprodutibilidade/dados_da_pesquisa.py restaurar --origem C:/caminho/mestrado-continuidade

  `--repo-privado` só existe para o caso de o público deixar de ser público.
  Detecção: nome começando por `noticias_`/`base_textual_`/`corpus_`, ou CSV
  cujo cabeçalho tem coluna de texto (titulo, resumo, texto, conteudo...).

O script não faz commit: ele só prepara o índice (`git add`). O commit e o
push ficam com o autor, com a exclusão de sempre do DayOff.JPG.
"""
from __future__ import annotations

import argparse
import csv
import gzip
import shutil
import subprocess
import sys
from pathlib import Path

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

RAIZ = Path(__file__).resolve().parent.parent
PACOTE = RAIZ / "reprodutibilidade" / "pacote"

EXT_DADO = {".csv", ".json", ".xlsx", ".xls", ".txt", ".npy", ".npz",
            ".parquet", ".pkl", ".pickle", ".tsv"}
# Pastas que não são dado da pesquisa ou que se regeneram.
IGNORAR_PREFIXOS = (
    "node_modules/", ".venv/", "venv/", ".claude/", "Referencial_Teorico/",
    "reprodutibilidade/pacote/", "site/frontend/node_modules/",
)
IGNORAR_TRECHOS = ("/partes/", "/__pycache__/", "/node_modules/", "/overleaf_")
COLUNAS_TEXTO = {"titulo", "título", "title", "resumo", "summary", "texto",
                 "text", "conteudo", "conteúdo", "content", "manchete",
                 "headline", "corpo", "body"}

# Bases sem as quais o pipeline do artigo e da dissertação não roda.
ESSENCIAIS = [
    "Mestrado_PETR4/base_master_petr4.csv",
    "Mestrado_PETR4/base_financeira_petr4.csv",
    "Mestrado_PETR4/noticias_com_sentimento.csv",
    "Mestrado_PETR4/resultados_significancia_petr4.json",
    "Mestrado_PETR4/resultados_vol_quantilica_petr4.json",
    "Mestrado_PETR4/teto_do_classificador.json",
    "Mestrado_PETR4/resultados_modelos_petr4.csv",
    "Mestrado_PETR4/definicao_split_temporal.csv",
    "Mestrado_PETR4/conjunto_ouro/conjunto_ouro_gabarito_modelo.csv",
]

LIMITE_DIRETO = 50 * 1024 * 1024
LIMITE_GZ = 95 * 1024 * 1024


def git(*args: str) -> str:
    r = subprocess.run(["git", *args], cwd=RAIZ, capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} falhou:\n{r.stderr}")
    return r.stdout


def rastreados() -> set[str]:
    return set(git("ls-files", "-z").split("\0")) - {""}


def candidatos() -> list[str]:
    """Arquivos de dado presentes no disco e fora do git (ignorados ou não)."""
    saida = git("ls-files", "-z", "--others", "--exclude-standard") + \
        git("ls-files", "-z", "--others", "--ignored", "--exclude-standard")
    vistos = []
    for p in sorted(set(saida.split("\0")) - {""}):
        if p.startswith(IGNORAR_PREFIXOS) or any(t in "/" + p for t in IGNORAR_TRECHOS):
            continue
        if Path(p).suffix.lower() not in EXT_DADO:
            continue
        if Path(p).name.startswith("~$"):
            continue
        vistos.append(p)
    return vistos


def e_corpus_texto(p: str) -> bool:
    nome = Path(p).name.lower()
    if nome.startswith(("noticias_", "base_textual_", "corpus_")):
        return True
    if nome.endswith((".csv", ".tsv")):
        try:
            with open(RAIZ / p, encoding="utf-8-sig", errors="replace", newline="") as f:
                cab = next(csv.reader(f, delimiter="\t" if nome.endswith(".tsv") else ","), [])
            cols = {c.strip().lower() for c in cab}
            if len(cab) == 1 and ";" in cab[0]:
                cols = {c.strip().lower() for c in cab[0].split(";")}
            return bool(cols & COLUNAS_TEXTO)
        except Exception:
            return False
    return False


def mb(n: int) -> str:
    return f"{n / 1024 / 1024:7.1f} MB"


def conferir() -> int:
    trk = rastreados()
    print("== Bases essenciais ==")
    falta = 0
    for p in ESSENCIAIS:
        f = RAIZ / p
        gz = PACOTE / (p + ".gz")
        if p in trk:
            st = "no git"
        elif f"reprodutibilidade/pacote/{p}.gz" in trk:
            st = "no git (comprimido; rode 'restaurar')" if not f.exists() else "no git (comprimido)"
        elif f.exists():
            st = "SÓ NO DISCO — rodar 'empacotar' nesta máquina"
            falta += 1
        else:
            st = "AUSENTE nesta máquina e fora do git"
            falta += 1
        tam = mb(f.stat().st_size) if f.exists() else ("   (gz)   " if gz.exists() else "     —    ")
        print(f"  {tam}  {st:<45} {p}")

    cands = candidatos()
    print(f"\n== Outros dados no disco e fora do git: {len(cands)} ==")
    for p in cands:
        tam = (RAIZ / p).stat().st_size
        marca = "TEXTO" if e_corpus_texto(p) else ("GZ" if tam > LIMITE_DIRETO else "")
        print(f"  {mb(tam)}  {marca:<6} {p}")
    if not cands:
        print("  (nenhum)")
    print("\nTEXTO = corpus com manchete/resumo: não vai ao público; usar 'exportar-privado'.")
    print("GZ    = acima de 50 MB: sobe comprimido em reprodutibilidade/pacote/.")
    return 1 if falta else 0


def empacotar(repo_privado: bool, simular: bool) -> int:
    adicionados, comprimidos, recusados = [], [], []
    for p in candidatos():
        f = RAIZ / p
        if e_corpus_texto(p) and not repo_privado:
            recusados.append((p, "corpus de texto e repositório público"))
            continue
        tam = f.stat().st_size
        if tam <= LIMITE_DIRETO:
            adicionados.append(p)
            if not simular:
                git("add", "-f", "--", p)
            continue
        destino = PACOTE / (p + ".gz")
        if not simular:
            destino.parent.mkdir(parents=True, exist_ok=True)
            with open(f, "rb") as src, gzip.open(destino, "wb", compresslevel=9) as dst:
                shutil.copyfileobj(src, dst, 1024 * 1024)
            if destino.stat().st_size > LIMITE_GZ:
                destino.unlink()
                recusados.append((p, f"comprimido passa de 95 MB ({mb(tam)} original)"))
                continue
            git("add", "-f", "--", destino.relative_to(RAIZ).as_posix())
        comprimidos.append(p)

    rot = "[SIMULAÇÃO] " if simular else ""
    print(f"{rot}git add -f direto: {len(adicionados)}")
    for p in adicionados:
        print("   +", p)
    print(f"{rot}comprimidos em reprodutibilidade/pacote/: {len(comprimidos)}")
    for p in comprimidos:
        print("   z", p)
    print(f"{rot}RECUSADOS: {len(recusados)}")
    for p, why in recusados:
        print(f"   x {p}  ({why})")
    if not simular and (adicionados or comprimidos):
        print("\nAgora:\n  git add -A -- . ':!seminario_julho2026/DayOff.JPG'\n"
              "  git commit -m \"Dados da pesquisa versionados para outra máquina\"\n"
              "  git push")
    return 0


def exportar_privado(destino: Path) -> int:
    """Copia (comprimido) o corpus de texto para o clone do repositório PRIVADO.

    O público publica o site pelo GitHub Pages e não pode virar privado sem
    tirar o site do ar; o texto das notícias vai, então, para
    `mestrado-continuidade`, em `<destino>/dados_petr4/<caminho>.gz`.
    """
    if not (destino / ".git").exists():
        raise SystemExit(f"{destino} não é um clone git (esperado: o clone de "
                         "vanderbarbosa/mestrado-continuidade).")
    base = destino / "dados_petr4"
    n = 0
    for p in candidatos():
        if not e_corpus_texto(p):
            continue
        alvo = base / (p + ".gz")
        alvo.parent.mkdir(parents=True, exist_ok=True)
        with open(RAIZ / p, "rb") as src, gzip.open(alvo, "wb", compresslevel=9) as dst:
            shutil.copyfileobj(src, dst, 1024 * 1024)
        tam = alvo.stat().st_size
        aviso = "  << passa de 95 MB: o GitHub recusa; dividir ou usar nuvem" if tam > LIMITE_GZ else ""
        print(f"   > {mb(tam)}  {p}{aviso}")
        n += 1
    print(f"{n} arquivo(s) de corpus copiado(s) para {base}.")
    if n:
        print(f"\nAgora, no repositório privado:\n  cd \"{destino}\"\n"
              "  git add dados_petr4\n  git commit -m \"Corpus de texto da PETR4\"\n  git push")
    return 0


def restaurar(origem: Path | None = None) -> int:
    pacote = (origem / "dados_petr4") if origem else PACOTE
    if not pacote.exists():
        print(f"Nada a restaurar: {pacote} não existe.")
        return 0
    n = 0
    for gz in sorted(pacote.rglob("*.gz")):
        rel = gz.relative_to(pacote).as_posix()[:-3]
        destino = RAIZ / rel
        if destino.exists() and destino.stat().st_mtime >= gz.stat().st_mtime:
            print("   = já existe (mais novo):", rel)
            continue
        destino.parent.mkdir(parents=True, exist_ok=True)
        with gzip.open(gz, "rb") as src, open(destino, "wb") as dst:
            shutil.copyfileobj(src, dst, 1024 * 1024)
        print("   < restaurado:", rel)
        n += 1
    print(f"{n} arquivo(s) restaurado(s).")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("modo", nargs="?", default="conferir",
                    choices=["conferir", "empacotar", "exportar-privado", "restaurar"])
    ap.add_argument("--repo-privado", action="store_true",
                    help="permite subir o corpus de texto (só com o repositório privado)")
    ap.add_argument("--destino", type=Path,
                    help="em 'exportar-privado': pasta do clone de mestrado-continuidade")
    ap.add_argument("--origem", type=Path,
                    help="em 'restaurar': pasta do clone de mestrado-continuidade")
    ap.add_argument("--simular", action="store_true",
                    help="em 'empacotar', só mostra o que faria")
    a = ap.parse_args()
    if a.modo == "conferir":
        return conferir()
    if a.modo == "empacotar":
        return empacotar(a.repo_privado, a.simular)
    if a.modo == "exportar-privado":
        if not a.destino:
            raise SystemExit("exportar-privado exige --destino <clone do mestrado-continuidade>")
        return exportar_privado(a.destino)
    return restaurar(a.origem)


if __name__ == "__main__":
    sys.exit(main())
