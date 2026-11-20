# -*- coding: utf-8 -*-
# ==============================================================================
#  aplicar_escopo_em_deck_editado.py — carimba a linha de ESCOPO num .pptx que
#  foi editado a mao e que, por isso, NAO pode ser regerado.
#
#  Os tres decks gerados por script ja recebem o escopo em add_tabela. O deck
#  que o mestrando editou a mao (…_v2.pptx) perderia as edicoes se fosse
#  regerado, entao recebe o mesmo carimbo por aqui, slide a slide, casando
#  pelo TITULO.
#
#  E idempotente: se o slide ja tem a linha, nao duplica. Faz copia de
#  seguranca antes de gravar.
#
#  Uso:  python aplicar_escopo_em_deck_editado.py [arquivo.pptx]
#        (sem argumento, usa Apresentacao_Novidades_Novembro2026_v2.pptx)
# ==============================================================================
from __future__ import annotations

import shutil
import sys
from datetime import date
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Emu, Inches, Pt

import _ppt as H
from _escopo import curto_de

AQUI = Path(__file__).resolve().parent
PADRAO = AQUI / "Apresentacao_Novidades_Novembro2026_v2.pptx"
VINHO = RGBColor(0x81, 0x05, 0x39)

# titulo exato do slide -> chave de _escopo.CURTO, ou texto livre
MAPA = {
    "O que mudou desde julho":
        "Papéis: à esquerda, só a PETR4; à direita, 56 companhias no estudo de evento "
        "e dez na modelagem",
    "Estudo de evento na CVM — o que o comunicado faz com o preço": "EV",
    "A lei acerta: Fato Relevante × Comunicado ao Mercado": "A1",
    "O efeito de cauda — a mediana desmente a média":
        "Papéis: 54 companhias da B3 (PETR4 incluída) · só os Fatos Relevantes · janela [0,+1]",
    "Em quanto por cento a notícia move a PETR4": "PETR4",
    "Direção nos dez papéis — o melhor braço de cada um": "TOP10",
    "Volatilidade: GARCH × Prophet — dez a zero": "TOP10",
    "A pergunta da dissertação: o FinBERT acrescenta?": "TOP10",
    "O que isso dá em dinheiro, por investidor": "SIM",
    "Quatro tentativas de concentrar o sinal — todas negativas":
        "Papéis: a tentativa 1 só na PETR4; as outras três, nos dez papéis (PETR4 incluída)",
    "Trocar o alvo inverte o sinal dos resultados": "PAINEL",
    "Resposta a cada pergunta de pesquisa":
        "Papéis: principal e Secundária 1, nas 54 companhias e nos dez papéis; "
        "Secundárias 2 e 3, SÓ na PETR4",
    "Veredito das hipóteses":
        "Papéis: H1 nos dez papéis · H2 no estudo de evento e na PETR4 · H3 SÓ na PETR4",
    "O resultado preliminar, por papel": "EPP",
    "Cronograma até a defesa": "META",
}

TOPO = 1.32          # o mesmo piso de _ppt_nov.faixa_escopo
ALTURA_SLIDE = 7.5


def ja_tem(slide) -> bool:
    for sh in slide.shapes:
        if sh.has_text_frame:
            t = sh.text_frame.text.strip()
            if t.startswith("Papéis:") or t.startswith("Papel:"):
                return True
    return False


def primeiro_conteudo_abaixo(slide, topo: float) -> float:
    """Topo do primeiro objeto abaixo de `topo`, ignorando o titulo e as linhas."""
    menor = ALTURA_SLIDE
    for sh in slide.shapes:
        if sh.top is None or sh.height is None:
            continue
        t = Emu(sh.top).inches
        if t <= topo - 0.01:
            continue
        if Emu(sh.height).inches < 0.10:      # as barras decorativas
            continue
        menor = min(menor, t)
    return menor


def carimba(slide, esc) -> str:
    texto = curto_de(esc)
    if not texto:
        return "META — sem dado de papel, nao recebe linha"
    if ja_tem(slide):
        return "ja tinha — nao duplicado"
    folga = primeiro_conteudo_abaixo(slide, TOPO) - TOPO
    if folga < 0.26:
        return f"SEM ESPACO em {TOPO} (folga {folga:.2f}) — nao carimbado"
    tb = slide.shapes.add_textbox(Inches(0.9), Inches(TOPO), Inches(11.5), Inches(0.24))
    tb.text_frame.word_wrap = True
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = texto
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.italic = True
    r.font.color.rgb = VINHO
    return texto


def main() -> None:
    alvo = Path(sys.argv[1]) if len(sys.argv) > 1 else PADRAO
    if not alvo.exists():
        raise SystemExit(f"nao encontrado: {alvo}")

    bkp = alvo.with_name(f"{alvo.stem}_BACKUP_{date.today():%Y%m%d}{alvo.suffix}")
    if not bkp.exists():
        shutil.copy2(alvo, bkp)
        print(f"  copia de seguranca: {bkp.name}")
    else:
        print(f"  copia de seguranca ja existia: {bkp.name}")

    prs = Presentation(str(alvo))
    antes = len(prs.slides._sldIdLst)
    print(f"  slides: {antes}\n")

    vistos, carimbados = set(), 0
    for i, s in enumerate(prs.slides, 1):
        tit = H.title_text(s).strip()
        if tit not in MAPA:
            continue
        vistos.add(tit)
        res = carimba(s, MAPA[tit])
        if not res.startswith(("META", "ja tinha", "SEM ESPACO")):
            carimbados += 1
        print(f"  slide {i:3}  {tit[:46]:46}  {res[:60]}")

    faltou = set(MAPA) - vistos
    if faltou:
        print("\n  AVISO — titulos do mapa que nao existem neste deck:")
        for t in sorted(faltou):
            print(f"    · {t}")

    depois = len(prs.slides._sldIdLst)
    if depois != antes:
        raise SystemExit(f"PARANDO: contagem de slides mudou ({antes} -> {depois})")

    prs.save(str(alvo))
    print(f"\n  {carimbados} slides carimbados · {alvo.name} regravado com {depois} slides")


if __name__ == "__main__":
    main()
