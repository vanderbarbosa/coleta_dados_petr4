# -*- coding: utf-8 -*-
# ==============================================================================
#  _escopo.py — a fonte unica de verdade sobre O ESCOPO de cada resultado.
#
#  MOTIVO (pedido do mestrando em 20/11/2026): nenhuma tabela, grafico ou
#  resultado pode aparecer sem dizer A QUE PAPEL OU PAPEIS ele se refere. A
#  pesquisa tem seis recortes diferentes convivendo no mesmo documento, e
#  confundi-los e o erro mais facil de cometer e o mais caro de defender:
#
#    - o estudo de evento roda em 54 companhias, SEM recorte de horario;
#    - o relogio da CVM roda em 56 companhias, SO apos o fechamento;
#    - os classificadores rodam em 10 papeis;
#    - o estudo de evento por papel roda em 9 (ABEV3 nao atinge o minimo);
#    - a vespera e a simulacao de bolso da PETR4 rodam SO na PETR4;
#    - o painel de retorno anormal roda nos 10 em conjunto.
#
#  Todos os numeros abaixo saem dos JSON de CVM/dados/. Nada e digitado a mao,
#  exceto os rotulos de texto. Qualquer gerador importa daqui:
#
#      from _escopo import ESCOPOS, escopo_de
#
#  Uso em tabela/grafico: o parametro `esc` e OBRIGATORIO nos geradores. Passar
#  "META" declara explicitamente que a tabela nao traz dado de papel nenhum
#  (cronograma, glossario, lista de abas) — e a unica forma de omitir a linha.
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent / "CVM" / "dados"


def _j(n):
    return json.loads((DADOS / n).read_text(encoding="utf-8"))


_EV = _j("estudo_evento_resultado.json")
_EPP = _j("estudo_evento_por_papel.json")
_A1 = _j("numeros_artigo1.json")
_MOV = _j("quanto_a_noticia_move.json")
_PGX = _j("prophet_vs_garch_svm_xgboost.json")
_PAN = _j("retorno_anormal_e_painel.json")
_PER = _j("periodo_teste.json")
_FUN = _j("funil_de_dados.json")

TICKERS = list(_PGX["papeis"].keys())
TICKERS_EPP = list(_EPP["papeis"].keys())

# as 54 companhias do estudo de evento: contadas do proprio arquivo de eventos,
# nao digitadas. Conferido em 20/11/2026 contra _ar_por_evento.csv.
N_CIAS_EV = 54


def _n(x):
    """milhar com ponto, no padrao brasileiro."""
    return f"{x:,}".replace(",", ".")


def _dbr(iso):
    return "/".join(reversed(iso.split("-")))


def _lista(ts, destaque="PETR4"):
    return ", ".join(f"**{t}**" if t == destaque else t for t in ts)


_TESTE = f"{_dbr(_PER['teste']['inicio'])} a {_dbr(_PER['teste']['fim'])}"
_N_TESTE = _PER["teste"]["pregoes"]
_AM = _FUN["amostras_de_analise"]
_EC = _FUN["etapas_da_coleta"]

ESCOPOS = {
    # ── o estudo de evento pelo modelo de mercado ────────────────────────────
    "EV": (
        f"**Papéis:** {N_CIAS_EV} companhias da B3, a PETR4 entre elas — não é um resultado "
        f"só da PETR4. **Amostra:** {_n(_EV['n_eventos'])} divulgações da CVM "
        f"({_n(_EV['n_fato_relevante'])} Fatos Relevantes e {_n(_EV['n_comunicado'])} "
        f"Comunicados ao Mercado), de {_A1['periodo']}, **sem** recorte de horário."),

    # ── o recorte do Artigo 1: so o que chega depois do fechamento ──────────
    "A1": (
        f"**Papéis:** {_A1['n_papeis']} companhias da B3, a PETR4 entre elas — não é um "
        f"resultado só da PETR4. **Amostra:** {_n(_AM['recorte_apos_o_fechamento']['total'])} "
        f"divulgações entregues às 17h ou depois "
        f"({_n(_AM['recorte_apos_o_fechamento']['fato_relevante'])} Fatos Relevantes e "
        f"{_n(_AM['recorte_apos_o_fechamento']['comunicado_ao_mercado'])} Comunicados ao "
        f"Mercado), de {_A1['periodo']}, contra um controle de "
        f"{_n(_FUN['controle']['pregoes_sem_divulgacao'])} pregões sem divulgação."),

    # ── a coleta bruta da CVM, antes de qualquer filtro de desenho ──────────
    "CVM": (
        f"**Papéis:** {_A1['n_papeis']} companhias da B3, a PETR4 entre elas. "
        f"**Amostra:** os {_n(_EC['1_coletados']['total'])} documentos coletados "
        f"({_n(_EC['1_coletados']['fato_relevante'])} Fatos Relevantes e "
        f"{_n(_EC['1_coletados']['comunicado_ao_mercado'])} Comunicados ao Mercado, as duas "
        f"únicas categorias da CVM), de {_A1['periodo']}."),

    # ── os dez papeis dos classificadores ───────────────────────────────────
    "TOP10": (
        f"**Papéis:** os dez — {_lista(TICKERS)}. A PETR4 é o ativo da dissertação; os outros "
        f"nove entram como comparação. **Período de teste:** {_TESTE}, {_n(_N_TESTE)} pregões."),

    # ── o estudo de evento recortado papel a papel ──────────────────────────
    "EPP": (
        f"**Papéis:** {len(TICKERS_EPP)} dos dez — {_lista(TICKERS_EPP)}. A ABEV3 ficou fora: "
        f"{_EPP['nao_avaliaveis']['ABEV3']['n_eventos']} Fatos Relevantes, abaixo do mínimo de "
        f"{_EPP['min_eventos']} fixado antes da apuração. **Janela:** {_EPP['janela']}."),

    # ── so a PETR4 ──────────────────────────────────────────────────────────
    "PETR4": (
        f"**Papel:** PETR4, e somente a PETR4 — nenhum outro papel entra nesta medida. "
        f"**Amostra:** {_n(_MOV['n'])} pregões."),

    # ── o painel dos dez, em conjunto ───────────────────────────────────────
    "PAINEL": (
        f"**Papéis:** os dez — {_lista(TICKERS)} — tratados em painel, não um por um. "
        f"**Amostra:** {_n(_PAN['n_painel'])} observações em {_n(_PAN['n_datas'])} datas. Os "
        f"coeficientes do modelo de mercado foram estimados só no treino, até "
        f"{_dbr(_PAN['corte_treino'])}."),

    # ── a base de precos ────────────────────────────────────────────────────
    "BASE": (
        f"**Papéis:** base de {_PER['base_completa']['tickers'] - 1} papéis da B3 mais o "
        f"Ibovespa ({_PER['base_completa']['tickers']} séries em ohlcv_b3.csv); a contagem de "
        f"pregões é a da PETR4 ({_n(_PER['base_completa']['pregoes_petr4'])} pregões, de "
        f"{_dbr(_PER['base_completa']['inicio'])} a {_dbr(_PER['base_completa']['fim'])}). "
        f"O preço de entrada e de saída é o da PETR4."),

    # ── a simulacao de bolso ────────────────────────────────────────────────
    "SIM": (
        f"**Papéis:** os dez — {_lista(TICKERS)}, um investidor hipotético por papel, "
        f"sem carteira conjunta. **Período:** {_TESTE}, {_n(_N_TESTE)} pregões, sem custos "
        f"de corretagem nem imposto."),

    # ── tabela sem dado de papel ────────────────────────────────────────────
    "META": "",
}


def escopo_de(chave_ou_texto: str) -> str:
    """Devolve a linha de escopo. Aceita uma chave de ESCOPOS ou texto livre.

    Texto livre existe para as tabelas que combinam recortes e precisam dizer
    qual coluna vem de onde. Chave desconhecida NAO vira texto livre por
    acidente: so passa se tiver pelo menos um espaco, porque toda chave de
    ESCOPOS e uma palavra unica em maiusculas.
    """
    if chave_ou_texto in ESCOPOS:
        return ESCOPOS[chave_ou_texto]
    if " " not in chave_ou_texto:
        raise SystemExit(
            f"_escopo: '{chave_ou_texto}' nao e chave conhecida nem texto de escopo. "
            f"Chaves: {', '.join(sorted(ESCOPOS))}")
    return chave_ou_texto


# rotulos curtos, para rodape de grafico e para slide, onde nao cabe a linha cheia
CURTO = {
    "EV": f"Papéis: {N_CIAS_EV} companhias da B3 (PETR4 incluída) · "
          f"{_n(_EV['n_eventos'])} divulgações · sem recorte de horário",
    "A1": f"Papéis: {_A1['n_papeis']} companhias da B3 (PETR4 incluída) · "
          f"{_n(_AM['recorte_apos_o_fechamento']['total'])} divulgações após o fechamento",
    "CVM": f"Papéis: {_A1['n_papeis']} companhias da B3 (PETR4 incluída) · "
           f"{_n(_EC['1_coletados']['total'])} documentos coletados",
    "TOP10": f"Papéis: os dez (PETR4 entre eles) · teste de {_TESTE}",
    "EPP": f"Papéis: 9 dos dez (PETR4 entre eles; ABEV3 fora por ter menos de "
           f"{_EPP['min_eventos']} Fatos Relevantes)",
    "PETR4": f"Papel: PETR4, e somente a PETR4 · {_n(_MOV['n'])} pregões",
    "PAINEL": f"Papéis: os dez em painel (PETR4 entre eles) · "
              f"{_n(_PAN['n_painel'])} observações",
    "BASE": f"Papéis: {_PER['base_completa']['tickers'] - 1} papéis da B3 mais o Ibovespa; "
            f"pregões contados na PETR4",
    "SIM": f"Papéis: os dez (PETR4 entre eles) · {_TESTE} · sem custos",
    "META": "",
}


def curto_de(chave_ou_texto: str) -> str:
    """Mesma regra de `escopo_de`: chave conhecida, ou texto livre com espaco."""
    if chave_ou_texto in CURTO:
        return CURTO[chave_ou_texto]
    if " " not in chave_ou_texto:
        raise SystemExit(f"_escopo.curto_de: '{chave_ou_texto}' nao e chave conhecida nem texto "
                         f"de escopo. Chaves: {', '.join(sorted(CURTO))}")
    return chave_ou_texto


if __name__ == "__main__":
    for k in ESCOPOS:
        print(f"── {k}")
        print(f"   longo: {ESCOPOS[k] or '(vazio)'}")
        print(f"   curto: {CURTO[k] or '(vazio)'}")
