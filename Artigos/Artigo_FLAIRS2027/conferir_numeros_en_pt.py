# -*- coding: utf-8 -*-
"""Confere se as duas versoes do artigo carregam os MESMOS numeros.

O gerador e fonte unica, mas a formatacao e por idioma: em ingles o decimal e
ponto e o milhar e virgula; em portugues o inverso. Um erro de formatacao
trocaria 1.325 por 1,325 ou 261,960 por 261.960 sem que ninguem percebesse.
Este script normaliza os dois e compara o multiconjunto de valores.
"""
import re
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parent

# Numero com milhar e/ou decimal, nos dois estilos.
PADRAO = re.compile(r"\d[\d.,]*\d|\d")


def corpo(caminho):
    """So o texto: fora o preambulo, os comentarios e os comandos de estilo."""
    t = caminho.read_text(encoding="utf-8")
    t = t.split(r"\maketitle", 1)[-1]
    t = t.split(r"\bibliographystyle", 1)[0]
    t = "\n".join(l for l in t.splitlines() if not l.lstrip().startswith("%"))
    # Em portugues o decimal sai em modo matematico como 0{,}24, para o
    # LaTeX nao tratar a virgula como pontuacao. Sem desfazer isso, o
    # numero seria lido como 0 e 24 separados.
    t = t.replace("{,}", ",").replace("{.}", ".")
    # Dois casos que NAO sao valor de resultado e que o normalizador
    # leria como numero: o nome do modelo GARCH(1,1), e a hora do
    # fechamento, escrita 17:00 em ingles e 17h em portugues -- a
    # mesma hora, na convencao de cada idioma.
    t = t.replace("GARCH(1,1)", "GARCH")
    return t.replace("17:00", "FECHAMENTO").replace("17h", "FECHAMENTO")


def valores(t, en):
    """Normaliza cada numero para float, no estilo do idioma."""
    fora = Counter()
    for bruto in PADRAO.findall(t):
        s = bruto.rstrip(".,")
        if not s:
            continue
        if en:
            s = s.replace(",", "")
        else:
            s = s.replace(".", "").replace(",", ".")
        try:
            fora[float(s)] += 1
        except ValueError:
            fora[bruto] += 1
    return fora


def main():
    en = valores(corpo(BASE / "overleaf_en" / "main.tex"), True)
    pt = valores(corpo(BASE / "overleaf_pt" / "main.tex"), False)

    so_en = en - pt
    so_pt = pt - en

    print(f"  numeros distintos: EN {len(en)}, PT {len(pt)}")
    if not so_en and not so_pt:
        print("\n  CONFEREM: os dois idiomas carregam exatamente os mesmos "
              "valores, nas mesmas quantidades.")
        return 0

    print("\n  DIVERGEM:")
    for rotulo, c in (("so em EN", so_en), ("so em PT", so_pt)):
        for v, n in sorted(c.items(), key=lambda kv: str(kv[0])):
            print(f"    {rotulo}: {v!r} x{n}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
