# -*- coding: utf-8 -*-
# ==============================================================================
#   LEITOR DE .bib
#
#   Por que existe: os artigos em LaTeX citam por chave (\cite{bollen2011}) e
#   o BibTeX monta a lista de referencias. As versoes em Word nao tem BibTeX,
#   e escrever a lista a mao faria o .bib e o .docx divergirem na primeira
#   correcao -- exatamente o risco que o renderizador bilingue existe para
#   evitar.
#
#   Entao a verdade e uma so: o .bib. Este modulo le o arquivo e devolve
#     - curto("bollen2011")  ->  "(Bollen, Mao, and Zeng 2011)"
#     - lista()              ->  a lista de referencias formatada
#
#   Nada aqui inventa dado. Se a chave nao esta no .bib, levanta KeyError --
#   mesma protecao que cita() faz em propostas_novembro2026/_art.py.
# ==============================================================================
import re
from pathlib import Path

# acentos escritos em LaTeX dentro do .bib, para o Word
_ACENTOS = [
    (r"\\'a", "á"), (r"\\'e", "é"), (r"\\'i", "í"), (r"\\'o", "ó"),
    (r"\\'u", "ú"), (r"\\'c", "ć"), (r"\\`a", "à"), (r"\\`e", "è"),
    (r"\\\^a", "â"), (r"\\\^e", "ê"), (r"\\\^o", "ô"),
    (r"\\~a", "ã"), (r"\\~o", "õ"), (r"\\c\{c\}", "ç"),
    # caron: o BibTeX de 8 bits corta a inicial de "Štefan" no meio do UTF-8
    # (sai "�."), por isso o .bib escreve {\v{S}}tefan
    (r"\\v\{S\}", "Š"), (r"\\v\{s\}", "š"), (r"\\v\{C\}", "Č"), (r"\\v\{c\}", "č"),
    (r"\\&", "&"), (r"\\%", "%"), (r"\\_", "_"),
]


def _limpa(s):
    """Tira a marcacao do BibTeX e devolve texto corrido."""
    s = re.sub(r"\s+", " ", s).strip()
    for pad, sub in _ACENTOS:
        s = re.sub(pad, sub, s)
    s = s.replace("{", "").replace("}", "").replace("--", "–")
    # o que sobrou de "~" era espaco inseparavel do LaTeX ("No.~44")
    return s.replace("~", " ").strip()


def _campos(corpo):
    """Extrai os campos de uma entrada. Aceita valor entre chaves ou aspas."""
    out = {}
    pos = 0
    pad = re.compile(r"(\w+)\s*=\s*", re.S)
    while True:
        m = pad.search(corpo, pos)
        if not m:
            break
        nome = m.group(1).lower()
        i = m.end()
        if i >= len(corpo):
            break
        if corpo[i] == "{":
            nivel, j = 0, i
            while j < len(corpo):
                if corpo[j] == "{":
                    nivel += 1
                elif corpo[j] == "}":
                    nivel -= 1
                    if nivel == 0:
                        break
                j += 1
            out[nome] = corpo[i + 1:j]
            pos = j + 1
        elif corpo[i] == '"':
            j = corpo.index('"', i + 1)
            out[nome] = corpo[i + 1:j]
            pos = j + 1
        else:
            j = corpo.find(",", i)
            j = len(corpo) if j < 0 else j
            out[nome] = corpo[i:j]
            pos = j + 1
    return out


class Bib(object):
    """Um .bib carregado em memoria."""

    def __init__(self, caminho):
        self.caminho = Path(caminho)
        txt = self.caminho.read_text(encoding="utf-8")
        txt = re.sub(r"^\s*%.*$", "", txt, flags=re.M)   # comentarios
        self.entradas = {}
        for m in re.finditer(r"@(\w+)\s*\{\s*([^,]+),", txt):
            tipo, chave = m.group(1).lower(), m.group(2).strip()
            # corpo = da virgula apos a chave ate a chave de fechamento
            i = txt.index("{", m.start())
            nivel, j = 0, i
            while j < len(txt):
                if txt[j] == "{":
                    nivel += 1
                elif txt[j] == "}":
                    nivel -= 1
                    if nivel == 0:
                        break
                j += 1
            d = _campos(txt[m.end():j])
            d["_tipo"] = tipo
            self.entradas[chave] = d

    # ---------------------------------------------------------------- autores
    @staticmethod
    def _autores(bruto):
        """Devolve [(sobrenome, nome)], na ordem do .bib."""
        pares = []
        for a in re.split(r"\s+and\s+", bruto):
            # autor institucional: no .bib vem entre chaves duplas, e o
            # nome inteiro e o "sobrenome" -- sem isso, "Comissao de Valores
            # Mobiliarios" sairia citada como "(Mobiliarios 2021)"
            if a.strip().startswith("{") and a.strip().endswith("}"):
                pares.append((_limpa(a), ""))
                continue
            a = _limpa(a)
            if "," in a:
                sob, nom = a.split(",", 1)
            else:
                partes = a.rsplit(" ", 1)
                sob, nom = (partes[1], partes[0]) if len(partes) == 2 else (a, "")
            pares.append((sob.strip(), nom.strip()))
        return pares

    def curto(self, chave):
        """A citacao no corpo do texto, no formato autor-ano do flairs.bst."""
        e = self.entradas[chave]
        aut = self._autores(e["author"])
        ano = _limpa(e.get("year", "s.d."))
        sob = [s for s, _ in aut]
        if len(sob) == 1:
            quem = sob[0]
        elif len(sob) == 2:
            quem = "%s and %s" % (sob[0], sob[1])
        elif len(sob) == 3:
            quem = "%s, %s, and %s" % tuple(sob)
        else:
            quem = sob[0] + " et al."
        return "(%s %s)" % (quem, ano)

    def autor_ano(self, chave):
        """Citacao narrativa: "Bollen, Mao, and Zeng (2011)"."""
        s = self.curto(chave)
        i = s.rfind(" ")
        return "%s (%s" % (s[1:i], s[i + 1:])

    def referencia(self, chave):
        """A linha da lista de referencias."""
        e = self.entradas[chave]
        aut = self._autores(e["author"])
        nomes = ["%s %s" % (n, s) if n else s for s, n in aut]
        if len(nomes) == 1:
            quem = nomes[0]
        elif len(nomes) == 2:
            quem = "%s and %s" % (nomes[0], nomes[1])   # dois: sem virgula
        else:
            quem = ", ".join(nomes[:-1]) + ", and " + nomes[-1]
        # rstrip(".") em cada parte: um sobrenome como "Bassett Jr." ja traz
        # o ponto, e sem isso a linha sai com dois
        p = ["%s. %s. %s." % (quem.rstrip("."),
                              _limpa(e.get("year", "s.d.")),
                              _limpa(e["title"]).rstrip("."))]
        if "journal" in e:
            loc = _limpa(e["journal"])
            if "volume" in e:
                loc += " %s" % _limpa(e["volume"])
                if "number" in e:
                    loc += "(%s)" % _limpa(e["number"])
            if "pages" in e:
                loc += ":%s" % _limpa(e["pages"])
            p.append(loc + ".")
        elif "booktitle" in e:
            loc = "In %s" % _limpa(e["booktitle"])
            if "pages" in e:
                loc += ", pages %s" % _limpa(e["pages"])
            if "publisher" in e:
                loc += ". %s" % _limpa(e["publisher"])
            p.append(loc.rstrip(".") + ".")
        else:
            # @misc, @techreport, norma: nao ha periodico nem anais
            for campo in ("institution", "publisher", "organization",
                          "howpublished", "note"):
                if campo in e:
                    p.append(_limpa(e[campo]).rstrip(".") + ".")
        if "doi" in e:
            p.append("DOI: %s." % _limpa(e["doi"]))
        return " ".join(p)

    def lista(self, chaves=None):
        """Referencias em ordem alfabetica de sobrenome, como exige o estilo."""
        chaves = list(self.entradas) if chaves is None else list(chaves)
        def ordem(k):
            return self._autores(self.entradas[k]["author"])[0][0].lower()
        return [self.referencia(k) for k in sorted(chaves, key=ordem)]


# ---------------------------------------------------------------- para o Word
_MAT = [("^2", "\u00b2"), ("^{2}", "\u00b2"), (r"\times", "\u00d7"),
        (r"\%", "%"), (r"\,", " "), (r"\alpha", "alfa"), (r"\beta", "beta"),
        # \sqrt{2/\pi} antes de \pi, para a raiz nao virar "\sqrt{2/π}"
        (r"\sqrt{2/\pi}", "√(2/π)"), (r"\sigma", "σ"),
        (r"\tau", "τ"), (r"\pi", "π"), (r"\{", "{"), (r"\}", "}")]


_SOBRESCRITO = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")


def para_word(s, bib):
    """Traduz a marcacao comum para texto corrido, para as versoes em Word.

    Mesma marcacao que _render_latex.tex() entende, so que aqui [[chave]]
    vira "(Autor Ano)" -- no Word nao ha BibTeX para montar a citacao.
    """
    def troca(m):
        mat, cit = m.group(1), m.group(2)
        if mat is not None:
            for a, b in _MAT:
                mat = mat.replace(a, b)
            # expoente entre chaves vira sobrescrito: 10^{-52} -> 10⁻⁵²
            return re.sub(r"\^\{([-\d]+)\}",
                          lambda e: e.group(1).translate(_SOBRESCRITO), mat)
        if cit.startswith("&"):                      # citacao narrativa
            return bib.autor_ano(cit[1:].strip())
        return " ".join(bib.curto(c.strip()) for c in cit.split(","))

    s = re.sub(r"<<(.+?)>>|\[\[(.+?)\]\]", troca, s, flags=re.S)
    s = re.sub(r"//(.+?)//", r"\1", s, flags=re.S)   # enfase: sem marca aqui
    # cerco por espaco em branco, nao por espaco literal: o "--" no fim de
    # uma linha do gerador tambem e travessao
    s = re.sub(r"(?<=\s)--(?=\s)", "\u2014", s)
    # o texto e escrito em linhas de 75 colunas por legibilidade do gerador;
    # no Word isso nao pode virar quebra de linha dentro do paragrafo
    return re.sub(r"\s+", " ", s).strip()
