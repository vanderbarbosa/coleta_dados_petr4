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
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _artigo_docx as X  # noqa: E402

# "<" e ">" em modo texto saem como "¡" e "¿" na codificacao OT1 (a padrao
# do times); a marcacao <<...>> e reconhecida antes do escape, nao e afetada
_ESCAPA = {"%": r"\%", "&": r"\&", "_": r"\_", "#": r"\#", "~": r"\textasciitilde{}",
           "<": r"\textless{}", ">": r"\textgreater{}"}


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
    # replace(" -- ") nao casa e o travessao sai pela metade.
    # A direita aceita tambem pontuacao, porque o travessao de fechamento de
    # aposto costuma vir colado numa virgula ("--, o que faz dela") e, com a
    # exigencia de espaco dos dois lados, o par saia assimetrico: "---" na
    # abertura e "--" no fechamento. O lookbehind de espaco preserva o
    # intervalo numerico, que nao leva espaco ("2016--2026").
    return re.sub(r"(?<=\s)--(?=[\s,.;:!?])", "---", out)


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

% Os metadados tem de ser ASCII puro, sem acento, sem barra e sem comando
% de LaTeX -- exigencia das instrucoes do evento (linha 146 do
% formatting-instructions). Por isso passam pelo _ascii().
\pdfinfo{
/Title (@@pdftitle@@)
/Author (@@pdfautor@@)}

\setcounter{secnumdepth}{0}

\begin{document}

\title{@@titulo@@}

%--- AUTORES -----------------------------------------------------------
%  A versao de SUBMISSAO vai anonimizada: o FLAIRS-40 exige nomes e
%  filiacao anonimizados. A versao de leitura, que nao se submete, traz
%  os nomes para os orientadores se reconhecerem nela.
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

# Parte que ainda nao cita ninguem (uma secao so, pendente de escrita) nao
# pode levar \bibliography: o bibtex sai com erro "I found no \citation
# commands" e o Overleaf mostra isso como falha, assustando quem abriu o
# extrato para apenas ler. Documento sem citacao nao tem bibliografia.
FECHO_SEM_BIB = r"""
%--- SEM BIBLIOGRAFIA --------------------------------------------------
% Esta parte ainda nao cita nenhuma obra, e um \bibliography sem \cite faz
% o bibtex reclamar. A bibliografia volta sozinha quando o texto citar.

\end{document}
"""

# O aviso de que a versao PT nao se submete sai em COMENTARIO, nao impresso
# na pagina (pedido do autor, 11/12/2026: os orientadores leem o PDF e a
# tarja vermelha atrapalha a leitura). O lugar util do aviso e o arquivo,
# que e por onde alguem submeteria por engano; na pagina ele so ocupa
# espaco diante de quem ja sabe.
_SELO_PT = (
    "%" + "=" * 71 + "\n"
    "%  ATENCAO: esta e a versao em PORTUGUES, de LEITURA e REVISAO.\n"
    "%  NAO submeter -- o FLAIRS exige ingles, e a submissao sai de\n"
    "%  overleaf_en/main.tex. Esta versao tambem nao respeita o limite de\n"
    "%  250 palavras do resumo, de proposito.\n"
    "%" + "=" * 71)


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
            # A legenda pertence a figura ou tabela que vem logo antes. Antes
            # ela saia solta, depois do \end{...}, e "\caption outside float"
            # e erro de compilacao. Agora entra dentro do ambiente, antes do
            # \end. O "**Table 1:**" que o texto traz se apaga: o \caption do
            # LaTeX ja numera e escreve "Table 1:" sozinho.
            leg = re.sub(r"^\s*\\textbf\{(Table|Tabela|Figure|Figura)\s+\d+:\}\s*",
                         "", tex(X.T(item[1], item[2])))
            k = len(linhas) - 1
            while k >= 0 and linhas[k] == "":
                k -= 1
            if k >= 0 and linhas[k] in (r"\end{table}", r"\end{figure}"):
                linhas.insert(k, r"\caption{%s}" % leg)
            else:
                linhas.append(r"\caption{%s}" % leg)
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


def _ascii(s):
    """Texto para os metadados do PDF: ASCII puro, sem comando de LaTeX.

    As instrucoes do evento sao explicitas: "Do not include any LaTeX code or
    non-ASCII characters (including accented characters) in the metadata.
    (...) It may not include slashes, accents, linebreaks, unicode, or any
    LaTeX commands." Um titulo em portugues quebra isso so por ter acento.
    """
    s = re.sub(r"\\[a-zA-Z]+\{([^}]*)\}", r"\1", s)   # \'os -> fica abaixo
    s = re.sub(r"\\[`'^~\"c]\{?([a-zA-Z])\}?", r"\1", s)  # acento do LaTeX
    s = re.sub(r"\\\\|\\", " ", s)                    # resto de comando
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.encode("ascii", "ignore").decode("ascii")
    s = re.sub(r"[^\w\s:,.-]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def _por_idioma(v, lang):
    """Aceita um valor unico ou {"en": ..., "pt": ...}.

    Existe porque autor e filiacao divergem entre os dois idiomas: o FLAIRS-40
    exige nome e filiacao ANONIMIZADOS na submissao, enquanto a versao de
    leitura, que nao se submete, tem de trazer os nomes para os orientadores
    se reconhecerem nela.
    """
    return v[lang] if isinstance(v, dict) else v


def gerar(pastas, titulo, abstract, corpo, cabeca, bib="references",
          figdir=None, autor="Anonymous Author(s)",
          afiliacao="Affiliation withheld for double-blind review"):
    """Grava main.tex em cada pasta de pastas = {"en": Path, "pt": Path}."""
    saidas = []
    for lang, pasta in pastas.items():
        X.set_idioma(lang)
        cab = {
            "cabeca": X.T(cabeca[0], cabeca[1]),
            # Na versao PT, "Tabela"/"Figura" no \caption: sem babel o LaTeX
            # escreveria "Table 1" e "Figure 1" no meio do texto em portugues.
            # (A PT nao se submete; a EN fica intocada.)
            "fontenc": "" if lang == "en" else (
                "\\usepackage[T1]{fontenc}\n"
                "\\renewcommand{\\tablename}{Tabela}\n"
                "\\renewcommand{\\figurename}{Figura}\n"),
            # "||" no titulo marca onde quebrar a linha na capa
            "pdftitle": _ascii(_t(titulo).replace("||", " ")),
            "pdfautor": _ascii(_por_idioma(autor, lang)),
            "titulo": tex(_t(titulo)).replace("||", "\\\\\n"),
            "autor": _por_idioma(autor, lang),
            "afiliacao": _por_idioma(afiliacao, lang),
            "abstract": tex(_t(abstract() if callable(abstract) else abstract)),
        }
        texto = PREAMBULO
        for k, v in cab.items():
            texto = texto.replace("@@%s@@" % k, v)
        if lang == "pt":
            texto += "\n" + _SELO_PT + "\n"
        corpo_tex = _corpo_tex(corpo() if callable(corpo) else corpo, figdir)
        texto += "\n" + corpo_tex
        tem_citacao = re.search(
            r"\\(?:cite|citeauthor|shortcite|citeyear|nocite)\{", corpo_tex)
        texto += (FECHO.replace("@@bib@@", bib) if tem_citacao
                  else FECHO_SEM_BIB)
        alvo = Path(pasta) / "main.tex"
        alvo.write_text(texto, encoding="utf-8")
        saidas.append(alvo)
        # duas pastas no caminho, nao uma: com as partes avulsas existem
        # varios "overleaf_en/main.tex", e o log precisa dizer de qual
        print("  [OK] %s" % "/".join(alvo.parts[-3:]))
    return saidas
