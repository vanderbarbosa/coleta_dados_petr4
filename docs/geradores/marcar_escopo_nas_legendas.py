# -*- coding: utf-8 -*-
# ==============================================================================
#  marcar_escopo_nas_legendas.py — acrescenta a QUE ATIVO cada tabela e cada
#  figura da dissertacao se refere, na propria legenda.
#
#  MOTIVO (pedido do mestrando em 20/11/2026): as tabelas, graficos e
#  resultados nao diziam de que papel eram. A dissertacao tem tres recortes
#  convivendo no mesmo capitulo — a PETR4, os dez ativos de maior peso no
#  Ibovespa e as 54 companhias do estudo de evento sobre divulgacoes a CVM — e
#  uma tabela sem essa indicacao e lida como se fosse de todos.
#
#  REGRAS
#   - so mexe em \caption{...} dentro de table/figure/quadro;
#   - pula a legenda que JA nomeia o seu recorte (nao duplica a informacao);
#   - pula o Capitulo 2 (figuras da literatura), o Capitulo 3 (metodo) e o
#     Apendice B (bibliotecas): nenhum deles traz dado de ativo;
#   - e idempotente: rodar duas vezes nao acrescenta duas vezes;
#   - imprime o que mudou e o que pulou, com o motivo.
#
#  Uso:  python docs/geradores/marcar_escopo_nas_legendas.py [--aplicar]
#        Sem --aplicar, apenas simula e mostra o que faria.
# ==============================================================================
from __future__ import annotations

import io
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
BASE = RAIZ / "Exame_qualificacao" / "PesquisaMestrado_Qualificacao"

# As frases sao curtas de proposito: entram em dezenas de legendas e precisam
# informar sem pesar. A MISTO e longa porque aparece uma vez em cada documento.
PETR4 = "Ativo: PETR4."
OURO = ("Ativo: PETR4 --- conjunto-ouro de 300 manchetes do corpus, com rótulo "
        "humano.")
INGLES = ("Confronto com a literatura de língua inglesa; os números desta pesquisa "
          "referem-se à PETR4.")
TOP10 = ("Ativos: os dez de maior peso no Ibovespa, entre os quais a PETR4.")
MISTO = ("Ativos: a PETR4 nos resultados do corpus de imprensa; os dez de maior peso no "
         "Ibovespa nos resultados de extensão; e as 54 companhias com ação na B3 no "
         "estudo de evento sobre as divulgações à CVM.")

# arquivo -> (frase de escopo, termo que, se ja estiver na legenda, dispensa a frase)
MAPA = {
    "capitulos/4-resultados.tex": (PETR4, r"PETR4"),
    "capitulos/4d-experimentos-suite.tex": (PETR4, r"PETR4"),
    "capitulos/4e-filtro-relevancia.tex": (PETR4, r"PETR4"),
    "capitulos/4g-validacao-sentimento.tex": (OURO, r"conjunto-ouro"),
    "capitulos/4h-experimento-encoder.tex": (OURO, r"conjunto-ouro"),
    "capitulos/4i-adaptacao-dominio.tex": (OURO, r"conjunto-ouro"),
    "capitulos/4k-relevancia-volatilidade.tex": (PETR4, r"PETR4"),
    "capitulos/4l-auditoria-noticia.tex": (PETR4, r"PETR4"),
    # a segunda tabela deste arquivo confronta o desenho dos dois trabalhos; por
    # isso a frase serve as duas e nao diz "nao se refere a esta pesquisa".
    "capitulos/4m-contraste-encoders-ingles.tex": (INGLES, r"(?!)"),
    "capitulos/4n-revisao-ponderacao.tex": (PETR4, r"PETR4"),
    "capitulos/4o-macro-versus-empresa.tex": (PETR4, r"PETR4"),
    "capitulos/4p-prophet-series-temporais.tex": (TOP10, r"dez maiores|dez ativos"),
    "capitulos/4q-dias-com-evento.tex": (TOP10, r"dez ativos"),
    "capitulos/4r-retorno-anormal.tex": (TOP10, r"dez ativos"),
    "capitulos/5-conclusao.tex": (MISTO, r"^$"),
    "apendices/D-painel-resultados.tex": (MISTO, r"^$"),
}

AMB = re.compile(r"\\begin\{(table|figure|quadro)\}.*?\\end\{\1\}", re.S)
CAP = re.compile(r"\\caption\{", re.S)


def fim_das_chaves(s: str, i: int) -> int:
    """Indice do '}' que fecha a chave aberta em s[i-1]. Conta aninhamento."""
    nivel, j = 1, i
    while j < len(s) and nivel:
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == "{":
            nivel += 1
        elif s[j] == "}":
            nivel -= 1
        j += 1
    return j - 1


def processa(texto: str, frase: str, dispensa: str):
    mudou, saltos = 0, []
    saida, pos = [], 0
    for amb in AMB.finditer(texto):
        bloco = amb.group(0)
        c = CAP.search(bloco)
        if not c:
            saltos.append("(ambiente sem caption)")
            continue
        ini = c.end()
        fim = fim_das_chaves(bloco, ini)
        legenda = bloco[ini:fim]
        plano = legenda.replace("\n", " ")
        if frase in plano:
            saltos.append(f"ja marcada: {plano[:58]}")
            continue
        if re.search(dispensa, plano):
            saltos.append(f"ja nomeia o recorte: {plano[:58]}")
            continue
        nova = legenda.rstrip()
        if not nova.endswith("."):
            nova += "."
        nova += " " + frase
        abs_ini = amb.start() + ini
        abs_fim = amb.start() + fim
        saida.append((abs_ini, abs_fim, nova))
        mudou += 1
    novo = texto
    for abs_ini, abs_fim, nova in reversed(saida):
        novo = novo[:abs_ini] + nova + novo[abs_fim:]
    return novo, mudou, saltos


def main() -> None:
    aplicar = "--aplicar" in sys.argv
    tot_mud = tot_pul = 0
    for rel, (frase, dispensa) in MAPA.items():
        arq = BASE / rel
        if not arq.exists():
            print(f"  AUSENTE: {rel}")
            continue
        texto = io.open(arq, encoding="utf-8").read()
        novo, mudou, saltos = processa(texto, frase, dispensa)
        tot_mud += mudou
        tot_pul += len(saltos)
        print(f"\n### {rel}")
        print(f"    {mudou} legenda(s) marcada(s), {len(saltos)} pulada(s)")
        for s in saltos:
            print(f"      · {s}")
        if aplicar and mudou:
            io.open(arq, "w", encoding="utf-8", newline="").write(novo)
    print(f"\n{tot_mud} legendas marcadas, {tot_pul} puladas"
          f"{'' if aplicar else '  (SIMULACAO — use --aplicar para gravar)'}")


if __name__ == "__main__":
    main()
