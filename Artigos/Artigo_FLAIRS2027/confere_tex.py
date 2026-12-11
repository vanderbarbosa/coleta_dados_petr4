# -*- coding: utf-8 -*-
"""Conferidor do main.tex do FLAIRS: citacoes, balanceamento e tamanho."""
import io
import re
import sys

TEX = sys.argv[1]
BIB = sys.argv[2]

t = io.open(TEX, encoding="utf-8").read()
b = io.open(BIB, encoding="utf-8").read()

print("=== CITACOES ===")
chaves = set()
# \cite, e tambem a forma narrativa \citeauthor + \shortcite -- sem esta
# segunda o conferidor fica cego e acusa de "nao citada" uma entrada que
# esta citada no texto
for m in re.finditer(
        r"\\(?:cite|citeauthor|shortcite|citeyear|nocite)\{([^}]+)\}", t):
    for k in m.group(1).split(","):
        chaves.add(k.strip())
nobib = set(re.findall(r"@\w+\{([^,]+),", b))
for k in sorted(chaves):
    print("  %-16s %s" % (k, "OK" if k in nobib else ">>> AUSENTE NO BIB"))
orfas = nobib - chaves
if orfas:
    print("  entradas no bib nao citadas:", ", ".join(sorted(orfas)))

print()
print("=== PACOTES PROIBIDOS ===")
for p in ("natbib", "hyperref"):
    usos = re.findall(r"^\s*\\usepackage(?:\[[^\]]*\])?\{[^}]*%s[^}]*\}" % p,
                      t, re.M)
    print("  %-10s %s" % (p, "limpo" if not usos else ">>> CARREGADO: %s" % usos))

print()
print("=== BALANCEAMENTO ===")
print("  chaves:   %d abre / %d fecha" % (t.count("{"), t.count("}")))
amb = re.findall(r"\\(begin|end)\{(\w+\*?)\}", t)
pilha = []
erro = False
for tipo, nome in amb:
    if tipo == "begin":
        pilha.append(nome)
    else:
        if not pilha or pilha[-1] != nome:
            print("  >>> desbalanceado em end{%s}" % nome)
            erro = True
        else:
            pilha.pop()
if pilha:
    print("  >>> sem fechar:", pilha)
    erro = True
if not erro:
    print("  ambientes: todos balanceados (%d pares)" % (len(amb) // 2))

print()
print("=== TAMANHO DAS SECOES (palavras de texto corrido) ===")
corpo = t[t.index("\\begin{document}"):]
secs = [(m.start(), m.group(1)) for m in re.finditer(r"\\section\{([^}]+)\}", corpo)]
abst = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", corpo, re.S)
if abst:
    txt = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^}]*\})?", " ", abst.group(1))
    print("  %-28s %4d palavras" % ("Abstract", len(txt.split())))
for i, (pos, nome) in enumerate(secs):
    fim = secs[i + 1][0] if i + 1 < len(secs) else len(corpo)
    txt = corpo[pos:fim]
    txt = re.sub(r"%.*", "", txt)
    txt = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", txt)
    txt = txt.replace("{", " ").replace("}", " ")
    n = len(txt.split())
    marca = ""
    if nome == "Introduction":
        marca = "  (~%.2f pagina de 2 colunas, a 1000 pal/pag)" % (n / 1000.0)
    print("  %-28s %4d palavras%s" % (nome, n, marca))
