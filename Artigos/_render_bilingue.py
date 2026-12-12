# -*- coding: utf-8 -*-
# ==============================================================================
#   RENDERIZADOR BILÍNGUE
#
#   Cada artigo guarda seu conteúdo como uma LISTA DE TUPLAS, com os dois
#   idiomas lado a lado. Este módulo percorre a lista duas vezes e grava
#   ARTIGO_EN.docx e ARTIGO_PT.docx.
#
#   Por que assim, e não dois arquivos separados: manter o par adjacente é o
#   que impede que as versões divirjam quando um número muda. Um .docx em
#   inglês e outro em português, editados à mão, divergem na primeira
#   correção — e o leitor não tem como saber qual está certo.
#
#   A versão em português NÃO é de submissão: os veículos exigem inglês.
#
#   FORMATO DAS TUPLAS
#     ("secao",  en, pt)            título de seção
#     ("sub",    en, pt)            subtítulo (nível 2)
#     ("p",      en, pt)            parágrafo com recuo
#     ("p0",     en, pt)            parágrafo sem recuo (primeiro da seção)
#     ("marc",   en, pt)            item com marcador
#     ("fig",    arquivo, largura)  figura
#     ("leg",    en, pt)            legenda
#     ("tab",    cab, linhas, dest) tabela; cab e cada célula podem ser
#                                   (en, pt) ou texto único
# ==============================================================================
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _artigo_docx as X  # noqa: E402


def _t(v):
    """Aceita (en, pt) ou um texto único que vale para os dois idiomas."""
    return X.T(v[0], v[1]) if isinstance(v, tuple) else v


def render(corpo, titulo, abstract, palavras, refs, aviso, figdir):
    """Monta o documento no idioma corrente."""
    d = X.novo()
    X.selo_idioma(d)
    X.aviso(d, _t(aviso))
    X.titulo(d, _t(titulo))
    X.anonimo_bi(d)

    X.secao(d, X.T("Abstract", "Resumo"))
    X.texto(d, _t(abstract() if callable(abstract) else abstract), recuo=False)
    X.palavras_chave(d, _t(palavras))

    # corpo pode ser uma lista ou uma função que a devolve — função é o
    # necessário quando os números mudam de formato conforme o idioma
    # (vírgula decimal em português, ponto em inglês).
    for item in (corpo() if callable(corpo) else corpo):
        tipo = item[0]
        if tipo == "secao":
            X.secao(d, X.T(item[1], item[2]))
        elif tipo == "sub":
            X.secao(d, X.T(item[1], item[2]), nivel=2)
        elif tipo == "p":
            X.texto(d, X.T(item[1], item[2]))
        elif tipo == "p0":
            X.texto(d, X.T(item[1], item[2]), recuo=False)
        elif tipo == "marc":
            X.marcador(d, X.T(item[1], item[2]))
        elif tipo == "fig":
            X.figura(d, figdir / item[1], item[2])
        elif tipo == "leg":
            X.legenda(d, X.T(item[1], item[2]))
        elif tipo == "raw":
            # LaTeX literal (\nocite, por exemplo). Não tem equivalente no
            # Word e não é texto do artigo: ignorar é o comportamento certo,
            # não um remendo. A lista de referências do .docx vem de `refs`.
            continue
        elif tipo == "tab":
            cab = [_t(c) for c in item[1]]
            linhas = [[_t(c) for c in linha] for linha in item[2]]
            X.tabela(d, cab, linhas, item[3] if len(item) > 3 else None)
        else:
            raise ValueError(f"tipo desconhecido no corpo: {tipo}")

    X.referencias(d, refs)
    return d


def gerar(pasta, nomes=None, **kw):
    """Grava as duas versões e informa o que saiu.

    `nomes` permite outro par de nomes de arquivo — é o que as partes
    avulsas usam, uma por seção, para não colidirem entre si. Omitido,
    mantém ARTIGO_EN.docx e ARTIGO_PT.docx, como sempre.

    Um `.docx` aberto no Word não pode ser reescrito (`PermissionError`).
    Antes isso abortava a geração inteira, e as saídas seguintes ficavam
    desatualizadas em silêncio. Agora avisa e segue: o que dá para gravar
    é gravado, e o que ficou travado aparece na tela.
    """
    nomes = nomes or {"en": "ARTIGO_EN.docx", "pt": "ARTIGO_PT.docx"}
    travados = []
    for lang in ("en", "pt"):
        arq = nomes[lang]
        X.set_idioma(lang)
        try:
            render(**kw).save(pasta / arq)
            print(f"  [OK] {pasta.name}/{arq}")
        except PermissionError:
            travados.append(arq)
            print(f"  [TRAVADO NO WORD, nao gravado] {pasta.name}/{arq}")
    return travados
