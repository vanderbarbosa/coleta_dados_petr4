# -*- coding: utf-8 -*-
"""Converte PARECER.md em PARECER.docx para leitura fora do git.

Fonte: Revisao_Dissertacao/PARECER.md (unica fonte de verdade).
Este script nao cria conteudo; apenas formata o que esta no .md.

A conversao propriamente dita vive em Artigos/_md_para_docx.py, compartilhada
com os documentos de revisao dos artigos -- antes havia duas copias da mesma
rotina, e so uma delas entendia citacao em bloco.
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "Artigos"))
import _md_para_docx as MD  # noqa: E402

if __name__ == "__main__":
    print("gravado:", MD.converte(AQUI / "PARECER.md"))
