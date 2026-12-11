# -*- coding: utf-8 -*-
# ==============================================================================
#   RENDERIZADOR LATEX
#
#   Companheiro de _render_bilingue.py. Os dois percorrem a MESMA lista de
#   tuplas: aquele grava ARTIGO_EN.docx e ARTIGO_PT.docx para ler e revisar,
#   este grava main.tex para subir ao Overleaf -- um por idioma.
#
#   Por que o par: o .docx e legivel e comentavel, o .tex e o que o veiculo
#   recebe. Se fossem fontes separadas, divergiriam na primeira correcao de
#   numero, e o leitor nao teria como saber qual esta certo.
#
#   MARCACAO ACEITA NO TEXTO (a mesma nos dois renderizadores)
#     **assim**        negrito
#     //assim//        enfase (\emph no LaTeX; no Word sai sem marca, porque
#                      _artigo_docx.texto() so conhece o negrito)
#     [[chave]]        citacao; [[a,b]] cita as duas
#     <<R^2>>          matematica -- vira $R^2$ no LaTeX
#     --               travessao (vira --- no LaTeX, "—" no Word)
#
#   Fora de {{ }}, os caracteres % & _ # ~ sao escapados sozinhos. Isso
#   importa: um "%" cru num artigo cheio de porcentagens comenta o resto da
#   linha e o erro aparece como texto faltando, nao como falha de compilacao.
# ==============================================================================
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _artigo_docx as X  # noqa: E402

_ESCAPA = {"%": r"\%", "&": r"\&", "_": r"\_", "#": r"\#", "~": r"\textasciitilde{}"}


def _esc(s):
    return "".join(_ESCAPA.get(c, c) for c in s)


def tex(s):
    """Traduz a marcacao comum para LaTeX, escapando o que e preciso."""
    saida, pos = [], 0
    pad = re.compile(r"<<(.+?)>>|\[\[(.+?)\]\]|\*\*(.+?)\*\*|//(.+?)//",
                     re.S)
    for m in pad.finditer(s):
        if m.start() > pos:
            saida.append(_esc(s[pos:m.start()]))
        mat, cit, neg, ital = m.group(1), m.group(2), m.group(3), m.group(4)
        if mat is not None:
            # Virgula decimal em modo matematico: o LaTeX trata "," como
            # pontuacao e abre um espaco depois dela, de modo que "0,24"
            # sairia impresso "0, 24". Cercar com chaves tira o espaco.
            # So entre digitos, para nao mexer em "$x, y$" nem em expoente.
            saida.append("$%s$" % re.sub(r"(?<=\d),(?=\d)", "{,}", mat))
        elif cit is not None:
            # [[&chave]] = citacao narrativa, "Autor (ano)", para quando o
            # trabalho e o sujeito da frase. Escrita assim e nao com o nome
            # digitado, para que o nome venha sempre do .bib.
            if cit.startswith("&"):
                k = cit[1:].strip()
                saida.append(r"\citeauthor{%s} \shortcite{%s}" % (k, k))
            else:
                saida.append(r"\cite{%s}" % ",".join(
                    c.strip() for c in cit.split(",")))
        elif neg is not None:
            saida.append(r"\textbf{%s}" % _esc(neg))
        else:
            saida.append(r"\emph{%s}" % _esc(ital))
        pos = m.end()
    saida.append(_esc(s[pos:]))
    out = "".join(saida).replace("\u2014", "---")
    # travessao digitado como "--": o cerco e por espaco EM BRANCO, nao por
    # espaco literal -- quando o "--" cai no fim da linha do gerador, um
    # replace(" -- ") nao casa e o travessao sai pela metade
    return re.sub(r"(?<=\s)--(?=\s)", "---", out)


def _t(v):
    return X.T(v[0], v[1]) if isinstance(v, tuple) else v


# ------------------------------------------------------------------ preambulo
PREAMBULO = r"""%=======================================================================
%  GERADO POR _gerar_artigo.py -- NAO EDITAR A MAO.
%  Toda correcao vai no gerador, que reescreve as versoes EN e PT juntas.
%  Editar este arquivo faz os dois idiomas divergirem silenciosamente.
%
%  @@cabeca@@
%
%  Nao carregar natbib nem hyperref: flairs.sty e incompativel com natbib e
%  ja carrega hyperref. Nao imprimir numero de pagina, cabecalho ou rodape.
%  As secoes sao sem numero de proposito (\setcounter{secnumdepth}{0}).
%=======================================================================
\documentclass[letterpaper]{article}
\usepackage{xcolor}
\usepackage{flairs}
\usepackage{times}
\usepackage{helvet}
\usepackage{courier}
@@fontenc@@\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{amsmath}
\usepackage{amssymb}
\frenchspacing
\setlength{\pdfpagewidth}{8.5in}
\setlength{\pdfpageheight}{11in}

\pdfinfo{
/Title (@@pdftitle@@)
/Author (Anonymous)}

\setcounter{secnumdepth}{0}

\begin{document}

\title{@@titulo@@}

%--- AUTORES: ANONIMIZADO PARA REVISAO AS CEGAS ------------------------
\author{@@autor@@\\
@@afiliacao@@\\
}

\maketitle

\begin{abstract}
\begin{quote}
@@abstract@@
\end{quote}
\end{abstract}
"""

FECHO = r"""
%--- BIBLIOGRAFIA ------------------------------------------------------
% flairs.bst da citacao (Autor Ano) pelo \cite comum -- sem natbib.
\bibliographystyle{flairs}
\bibliography{@@bib@@}

\end{document}
"""

_SELO_PT = (r"\textcolor{red}{\textbf{VERS\~AO EM PORTUGU\^ES --- PARA "
            r"LEITURA E REVIS\~AO. N\~AO \'E A VERS\~AO DE SUBMISS\~AO: "
            r"o FLAIRS exige ingl\^es.}}")


def _corpo_tex(itens, figdir):
    """Converte a lista de tuplas em corpo LaTeX, agrupando os marcadores."""
    linhas, lote = [], []

    def fecha_lote():
        if lote:
            linhas.append(r"\begin{itemize}")
            linhas.extend(r"\item %s" % x for x in lote)
            linhas.append(r"\end{itemize}")
            linhas.append("")
            del lote[:]

    for item in itens:
        tipo = item[0]
        if tipo != "marc":
            fecha_lote()
        if tipo == "secao":
            linhas.append("%" + "=" * 71)
            linhas.append(r"\section{%s}" % tex(X.T(item[1], item[2])))
            linhas.append("%" + "=" * 71)
        elif tipo == "sub":
            linhas.append(r"\subsection{%s}" % tex(X.T(item[1], item[2])))
        elif tipo in ("p", "p0"):
            linhas.append(tex(X.T(item[1], item[2])))
            linhas.append("")
        elif tipo == "raw":
            # LaTeX literal, sem passar pela marcacao nem pelo escape. Serve
            # ao que nao e texto do artigo -- um \nocite, por exemplo. Nunca
            # usar para prosa: o escape e o que protege os "%" do artigo.
            linhas.append(item[1])
            linhas.append("")
        elif tipo == "marc":
            lote.append(tex(X.T(item[1], item[2])))
        elif tipo == "fig":
            linhas.append(r"\begin{figure}[t]")
            linhas.append(r"\centering")
            linhas.append(r"\includegraphics[width=\columnwidth]{%s}" % item[1])
            linhas.append(r"\end{figure}")
            linhas.append("")
        elif tipo == "leg":
            linhas.append(r"\caption{%s}" % tex(X.T(item[1], item[2])))
            linhas.append("")
        elif tipo == "tab":
            cab = [tex(_t(c)) for c in item[1]]
            corpo = [[tex(_t(c)) for c in lin] for lin in item[2]]
            linhas.append(r"\begin{table}[t]")
            linhas.append(r"\centering\small")
            linhas.append(r"\begin{tabular}{l%s}" % ("r" * (len(cab) - 1)))
            linhas.append(r"\toprule")
            linhas.append(" & ".join(cab) + r" \\")
            linhas.append(r"\midrule")
            for lin in corpo:
                linhas.append(" & ".join(lin) + r" \\")
            linhas.append(r"\bottomrule")
            linhas.append(r"\end{tabular}")
            linhas.append(r"\end{table}")
            linhas.append("")
        else:
            raise ValueError("tipo desconhecido no corpo: %s" % tipo)
    fecha_lote()
    return "\n".join(linhas)


def gerar(pastas, titulo, abstract, corpo, cabeca, bib="references",
          figdir=None, autor="Anonymous Author(s)",
          afiliacao="Affiliation withheld for double-blind review"):
    """Grava main.tex em cada pasta de pastas = {"en": Path, "pt": Path}."""
    saidas = []
    for lang, pasta in pastas.items():
        X.set_idioma(lang)
        cab = {
            "cabeca": X.T(cabeca[0], cabeca[1]),
            "fontenc": "" if lang == "en" else "\\usepackage[T1]{fontenc}\n",
            # "||" no titulo marca onde quebrar a linha na capa
            "pdftitle": re.sub(r"[^\w\s:,.-]", "",
                               _t(titulo).replace("||", " ")),
            "titulo": tex(_t(titulo)).replace("||", "\\\\\n"),
            "autor": autor,
            "afiliacao": afiliacao,
            "abstract": tex(_t(abstract() if callable(abstract) else abstract)),
        }
        texto = PREAMBULO
        for k, v in cab.items():
            texto = texto.replace("@@%s@@" % k, v)
        if lang == "pt":
            texto += "\n" + _SELO_PT + "\n"
        texto += "\n" + _corpo_tex(
            corpo() if callable(corpo) else corpo, figdir)
        texto += FECHO.replace("@@bib@@", bib)
        alvo = Path(pasta) / "main.tex"
        alvo.write_text(texto, encoding="utf-8")
        saidas.append(alvo)
        print("  [OK] %s/%s" % (alvo.parent.name, alvo.name))
    return saidas
