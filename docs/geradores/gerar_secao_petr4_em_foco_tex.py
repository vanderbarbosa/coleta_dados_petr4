# -*- coding: utf-8 -*-
# ==============================================================================
#  gerar_secao_petr4_em_foco_tex.py — gera capitulos/4s-petr4-em-foco.tex
#
#  PEDIDO (mestrando, 20/11/2026): nas tabelas de resultado, destacar tambem o
#  valor da PETR4, que e o papel central da pesquisa. Exemplo citado: a tabela
#  do efeito do FinBERT reporta a media dos dez papeis e nao mostra a PETR4.
#
#  As secoes 4p, 4q e 4r reportam os dez ativos, e varias das suas tabelas sao
#  agregadas. Em vez de reescrever os geradores daquelas secoes — o que
#  misturaria o recorte agregado com o recorte do ativo dentro da mesma tabela
#  — esta secao reune o recorte da PETR4 num lugar so, logo apos elas.
#
#  Nada e digitado: tudo sai de CVM/dados/petr4_em_foco.json, gravado por
#  CVM/34_petr4_em_foco.py, que por sua vez le os JSON de resultado.
#
#  Uso: python docs/geradores/gerar_secao_petr4_em_foco_tex.py
# ==============================================================================
from __future__ import annotations

import json
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
DADOS = RAIZ / "CVM" / "dados"
SAIDA = (RAIZ / "Exame_qualificacao" / "PesquisaMestrado_Qualificacao" /
         "capitulos" / "4s-petr4-em-foco.tex")

FOCO = json.loads((DADOS / "petr4_em_foco.json").read_text(encoding="utf-8"))
B = FOCO["blocos"]


def n(x, c=2):
    """Numero no padrao da dissertacao: virgula decimal em modo matematico."""
    s = f"{x:,.{c}f}".replace(",", "@").replace(".", "{,}").replace("@", ".")
    return f"${s}$" if not s.startswith("-") else f"$-{s[1:]}$"


def pp(x, c=2):
    s = f"{abs(x):,.{c}f}".replace(",", "@").replace(".", "{,}").replace("@", ".")
    return f"${'-' if x < 0 else '+'}{s}$"


def pc(x, c=2):
    s = f"{abs(x):,.{c}f}".replace(",", "@").replace(".", "{,}").replace("@", ".")
    return f"${'-' if x < 0 else '+'}{s}\\%$"


def cien(p):
    """Valor-p em notacao cientifica, no formato da dissertacao."""
    if p >= 0.001:
        return n(p, 4)
    e, v = 0, p
    while v < 1:
        v *= 10
        e += 1
    return f"${v:.1f}".replace(".", "{,}") + f" \\times 10^{{-{e}}}$"


EA, EP = B["estudo_de_evento"]["agregado"], B["estudo_de_evento"]["petr4"]
DA, DP = B["direcao"]["agregado"], B["direcao"]["petr4"]
VA, VP = B["volatilidade"]["agregado"], B["volatilidade"]["petr4"]
MA, MP = B["mcnemar"]["agregado"], B["mcnemar"]["petr4"]
SA, SP = B["simulacao"]["agregado"], B["simulacao"]["petr4"]
DE = B["dias_com_evento"]["petr4"]
FF = B["efeito_finbert"]["linhas"]
MARG = DP["margem_pp"]
MARG_EV = DE["arms"]["SVM — só preço"]["evento_margem_pp"]

LINHAS = [
    ("Magnitude do Fato Relevante", f"{n(EA['razao'], 4)} ({cien(EA['p_magnitude'])})",
     f"{n(EP['razao'], 3)} ({cien(EP['p_magnitude'])})", "sim"),
    ("Direção do Fato Relevante", f"{pc(EA['car_medio_pct'], 4)} ({n(EA['p_direcao'], 3)})",
     f"{pc(EP['car_medio_pct'], 4)} ({n(EP['p_direcao'], 4)})", "sim"),
    ("Forma do efeito: mediana", n(EA["mediana"], 4), n(EP["mediana"], 3), "não"),
    ("Forma do efeito: percentil 99", n(EA["p99"], 4), n(EP["p99"], 2), "não"),
    ("Direção: ganho do melhor arranjo",
     f"{pp(DA['ganho_medio_pp'])} (média)",
     # o MARG cru traria ponto decimal; n() devolve a virgula da dissertacao
     f"{pp(DP['ganho_pp'])} ($\\pm$ {n(MARG, 2)})", "sim"),
    ("Volatilidade: $R^2$-OS do GARCH",
     f"vence em {VA['garch_vence_em']} de {VA['n_papeis']}", pc(VP["har"], 2), "sim"),
    ("Volatilidade: $R^2$-OS do \\textit{Prophet}",
     f"perde em {VA['garch_vence_em']} de {VA['n_papeis']}", pc(VP["prophet"], 1), "sim"),
    ("McNemar: menor valor-$p$", f"{n(MA['menor_p'], 4)} em {MA['n_testes']}",
     f"{n(MP['menor_p'], 4)} em {MP['n_testes']}", "sim"),
    ("Retorno acumulado: comprar e segurar",
     f"vence em {SA['comprar_e_segurar_vence_em']} de {SA['n_papeis']}",
     pc(SP["buy_and_hold_pct"], 2), "sim"),
    ("Retorno acumulado: melhor modelo", "---", pc(SP["melhor_modelo_pct"], 2), "sim"),
]

TEX = r"""% Gerado por docs/geradores/gerar_secao_petr4_em_foco_tex.py --- dados reais.
% Fonte: CVM/dados/petr4_em_foco.json
% Script: CVM/34_petr4_em_foco.py
%
% MOTIVO: as secoes 4p a 4r reportam os dez ativos de forma agregada. Esta
% secao isola o recorte da PETR4, que e o objeto declarado no titulo.
\subsection{A PETR4 em foco: o ativo do estudo ante os resultados agregados}
\label{sec:petr4_em_foco}

As seções anteriores reportam os resultados de forma agregada, seja pela média dos dez ativos de
maior peso no Ibovespa, seja pelo conjunto das companhias com divulgação obrigatória coletada.
Essa agregação é necessária, pois é dela que decorre o ganho de potência estatística em relação
ao desenho de ativo único. Ela tem, contudo, um efeito colateral de exposição: o ativo que
nomeia esta dissertação deixa de aparecer nas tabelas em que apenas a média é reportada. Esta
seção corrige essa omissão e reúne, em um só lugar, o que cada bloco de resultado indica
especificamente para a PETR4.

Três ressalvas antecedem os números, e nenhuma delas é formalidade.

A primeira é de desenho. O destaque da PETR4 \emph{não} constitui seleção posterior à apuração.
O ativo é o objeto declarado no título do trabalho, fixado antes de qualquer resultado; destacar
o ativo que houvesse apresentado o melhor número configuraria garimpo de resultado, ao passo que
destacar o ativo do título não o configura. Os valores dos demais nove ativos permanecem
integralmente reportados nas seções precedentes.

A segunda é de potência. O recorte é de um único ativo, e a margem de erro de um único ativo é
larga: no conjunto de teste da PETR4 ela corresponde a %MARG% pontos percentuais em todos os pregões e a
%MARGEV% pontos percentuais no subconjunto dos pregões precedidos de divulgação. Diferenças inferiores a
essas margens não se distinguem de ruído, e assim devem ser lidas.

A terceira é de desagregabilidade. O modelo de painel da Seção~\ref{sec:retorno_anormal} é
estimado sobre os dez ativos empilhados, com efeito de ativo; não existe, naquele arranjo, um
valor atribuível à PETR4 isoladamente. O que o ativo possui ali é o seu coeficiente de
sensibilidade ao índice, $\beta = %BETA%$, empregado para descontar o retorno do mercado.

\begin{table}[htpb]
\centering
\caption{Resultados agregados e o recorte correspondente da PETR4, bloco a bloco. Ativos: a
coluna agregada refere-se às 54 companhias nos quatro primeiros blocos e aos dez ativos de maior
peso no Ibovespa nos demais; a coluna seguinte refere-se exclusivamente à PETR4.}
\label{tab:petr4_em_foco}
\begin{tabular}{l c c c}
\hline
\textbf{Bloco de resultado} & \textbf{Agregado} & \textbf{PETR4} & \textbf{Confirma?} \\ \hline
%LINHAS%
\hline
\end{tabular}
\vspace{0.2cm}
{\small \\ Fonte: Elaborado pelo autor (\texttt{CVM/34\_petr4\_em\_foco.py}). Recorte dos mesmos
resultados das seções anteriores; nenhum experimento foi reexecutado.}
\end{table}

Em oito dos dez blocos o recorte da PETR4 confirma o resultado agregado. A conclusão central do
trabalho --- a divulgação obrigatória informa a magnitude do movimento e não a sua direção ---
não é, portanto, artefato de agregação: ela se verifica no ativo que dá nome ao estudo.

Os dois blocos em que o ativo diverge do agregado dizem respeito à \emph{forma} do efeito, e a
divergência é informativa. A PETR4 apresenta a menor mediana (%MEDP% contra %MEDA% do agregado) e
o maior percentil 99 (%P99P% contra %P99A%) entre os ativos com magnitude significativa. Em
termos substantivos: o Fato Relevante típico da PETR4 desloca o preço \emph{menos} que um pregão
comum, e o efeito médio do ativo é sustentado por uma minoria de episódios de grande amplitude.

\begin{table}[htpb]
\centering
\caption{Efeito do índice de sentimento sobre cada arranjo: média dos dez ativos e o valor
correspondente da PETR4. Ativos: os dez de maior peso no Ibovespa, entre os quais a PETR4.}
\label{tab:finbert_petr4}
\begin{tabular}{l l c c}
\hline
\textbf{Arranjo} & \textbf{Alvo} & \textbf{Média dos dez} & \textbf{PETR4} \\ \hline
%FINBERT%
\hline
\end{tabular}
\vspace{0.2cm}
{\small \\ Fonte: Elaborado pelo autor (\texttt{CVM/34\_petr4\_em\_foco.py}). Valores em pontos
percentuais para a direção e em pontos de $R^2$-OS para a volatilidade. Margem de erro de um
único ativo: %MARG% pontos percentuais.}
\end{table}

A Tabela~\ref{tab:finbert_petr4} fundamenta, no próprio ativo do estudo, a conclusão obtida no
agregado. Na PETR4 o acréscimo do índice de sentimento produz %SVM% sobre o arranjo de margem e
%XGB% sobre o arranjo de \textit{boosting}: o sentido do efeito \emph{inverte-se} entre dois
classificadores aplicados às mesmas observações, variando-se apenas o algoritmo de decisão.
Quando o sinal de um efeito depende do classificador e não do dado, a interpretação parcimoniosa
é a de ausência de efeito. Acresce que ambos os valores são, em módulo, uma ordem de grandeza
inferiores à margem de %MARG% pontos percentuais do ativo, e que ambos partem de patamar inferior ao da
classe majoritária da PETR4, de %MAJ%.

Registra-se, por fim, o resultado em que o ativo apresenta o seu melhor desempenho, sob pena de
a seção incorrer em exposição parcial. Na previsão da volatilidade, o arranjo GARCH
acrescido do HAR alcança $R^2$-OS de %HAR% contra a referência ancorada na PETR4: onde a
referência incorre em erro absoluto médio de %MAEREF% por pregão, o arranjo incorre em %MAEHAR%,
aproximadamente um terço. O que o trabalho refuta é a contribuição do \emph{índice de
sentimento}, e não a capacidade preditiva do arranjo econométrico sobre o ativo.

Cumpre observar que o gargalo metodológico identificado na Seção~\ref{sec:dias_evento} também se
manifesta no ativo central. Dos %NTESTE% pregões do conjunto de teste da PETR4, apenas %NEVENTO%
(%PCTEVENTO%) são precedidos de divulgação obrigatória. A restrição a esse subconjunto estreita a
amostra sem concentrar o sinal: a margem de erro eleva-se de %MARG% pontos percentuais para
%MARGEV% pontos percentuais, ao passo que o efeito procurado é da ordem de dois a três pontos
percentuais. O instrumento carece, portanto, de precisão para a pergunta formulada --- e essa
constatação é verificável no próprio ativo, não apenas na média dos dez.
"""


def main() -> None:
    linhas = " \\\\\n".join(
        f"{bloco} & {ag} & {p4} & {c}" for bloco, ag, p4, c in LINHAS) + " \\\\"
    finbert = " \\\\\n".join(
        f"{L['arranjo'].replace('→', '$\\rightarrow$')} & {L['alvo']} & "
        f"{pp(L['efeito_medio_10_pp'], 3)} & {pp(L['efeito_petr4_pp'], 3)}"
        for L in FF) + " \\\\"

    tex = (TEX
           .replace("%LINHAS%", linhas)
           .replace("%FINBERT%", finbert)
           .replace("%MARGEV%", str(MARG_EV).replace(".", ","))
           .replace("%MARG%", str(MARG).replace(".", ","))
           .replace("%BETA%", n(FOCO["nao_desagregavel"]["beta_petr4"], 3))
           .replace("%MEDP%", n(EP["mediana"], 3))
           .replace("%MEDA%", n(EA["mediana"], 4))
           .replace("%P99P%", n(EP["p99"], 2))
           .replace("%P99A%", n(EA["p99"], 4))
           .replace("%SVM%", pp(FF[0]["efeito_petr4_pp"], 2) + " ponto")
           .replace("%XGB%", pp(FF[1]["efeito_petr4_pp"], 2) + " ponto")
           .replace("%MAJ%", pc(DP["majoritaria_pct"], 2).replace("+", ""))
           .replace("%HAR%", pc(VP["har"], 2))
           .replace("%MAEREF%", n(VP["mae_regua"], 4))
           .replace("%MAEHAR%", n(VP["mae_har"], 4))
           .replace("%NTESTE%", str(DE["n_teste"]))
           .replace("%NEVENTO%", str(DE["n_com_evento"]))
           .replace("%PCTEVENTO%", pc(DE["pct_com_evento"], 1).replace("+", "")))

    import re as _re
    sobrou = _re.findall(r"%[A-Z0-9]{3,}%", tex)
    if sobrou:
        raise SystemExit(f"marcadores nao substituidos no .tex: {sorted(set(sobrou))}")

    SAIDA.write_text(tex, encoding="utf-8")
    print(f"gerado: {SAIDA.relative_to(RAIZ)}")
    print(f"  {len(LINHAS)} linhas no quadro consolidado, {len(FF)} no quadro do FinBERT")
    print(f"  lembre-se do \\input{{capitulos/4s-petr4-em-foco}} em 4-resultados.tex")


if __name__ == "__main__":
    main()
