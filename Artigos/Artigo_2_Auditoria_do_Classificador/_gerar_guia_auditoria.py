# -*- coding: utf-8 -*-
# ==============================================================================
#   GUIA DA AUDITORIA MANUAL DOS 224 PARECERES
#   Documento operacional: o que fazer, linha a linha, com casos reais do
#   próprio arquivo. Elaborado em 09/12/2026.
# ==============================================================================
import sys
from pathlib import Path

import pandas as pd

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
sys.path.insert(0, str(RAIZ / "src" / "comum"))
import abnt_docx as A  # noqa: E402

CSV = AQUI / "dados" / "224_pareceres_PARA_AUDITAR.csv"
D = pd.read_csv(CSV)
FONTE = "dados/224_pareceres_PARA_AUDITAR.csv, lido em 09/12/2026"

GEN = D["Casa"].astype(str).str.contains("analista", case=False, na=False)
RISCO = D["Noticia"].astype(str).str.contains(
    r"retir|remov|sai |saiu|exclu|corta|reduz|rebaix|troca|substitu",
    case=False, na=False)


def main():
    doc = A.novo_documento()
    A.capa(doc,
        titulo="Auditoria dos 224 pareceres",
        subtitulo="O que fazer, linha a linha — guia operacional",
        autor="Vanderlei Barbosa da Silva",
        orientador="Orientador: Prof. Dr. Julio Cesar Nievola\n"
                   "Coorientador: Prof. Dr. Emerson Cabrera Paraiso",
        instituicao="PUCPR — Programa de Pós-Graduação em Informática (PPGIa)",
        descricao="Procedimento para conferir à mão as 224 notícias que "
                  "sustentam o artigo do WASSA 2027. É a última pendência "
                  "antes de o número principal deixar de ser preliminar. "
                  "Tempo estimado: 2 a 3 horas. Elaborado em 9 de dezembro "
                  "de 2026.",
    )

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "1", "Por que esta auditoria existe")

    A.paragrafo(doc,
        "O artigo do WASSA se apoia num argumento simples e forte: **a "
        "referência contra a qual o classificador é medido não foi escrita "
        "por nós**. É o parecer que uma casa de análise publicou, antes e "
        "independentemente da pesquisa.")

    A.paragrafo(doc,
        "Esse argumento só se sustenta se o parecer tiver sido extraído "
        "corretamente do texto. E a extração foi feita por **regra "
        "automática** — que acerta na maioria dos casos e erra em alguns, de "
        "maneiras previsíveis. Um revisor de conferência de avaliação vai "
        "perguntar exatamente isso, e a resposta precisa ser: *cada um dos "
        "224 casos foi conferido à mão*.")

    A.citacao_longa(doc,
        "Número preliminar. Exige auditoria manual de "
        "_v2_para_auditoria.csv antes de ser reportado como resultado.",
        "Campo de aviso do próprio dados/resultado.json")

    A.paragrafo(doc,
        "**Há um ganho que não é defensivo.** Feita a auditoria, ela deixa de "
        "ser pendência e vira um parágrafo do método — e dos bons. A seção "
        "3.3 do artigo já está escrita contando com ela.")

    A.secao(doc, "1.1", "O que depende disto", nivel=2)

    A.lista(doc, [
        "**O kappa**, que é o número central do artigo, e que pode mudar.",
        "**A matriz de confusão** e, portanto, a Tabela 1.",
        "**As três figuras**, que são geradas a partir do mesmo arquivo.",
        "**A frase de abertura do resumo**, que cita a concordância.",
        "**O artigo inteiro**, que hoje carrega um aviso em vermelho no topo "
        "dizendo que os números são preliminares.",
    ])

    A.paragrafo(doc,
        "Por isso o guia insiste: **faça a auditoria antes de ler o artigo "
        "com olhos de revisão**. Os números vão mudar, e ler duas vezes "
        "cansa à toa.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "2", "O arquivo e as colunas")

    A.paragrafo(doc,
        f"O arquivo é **`dados/224_pareceres_PARA_AUDITAR.csv`**, com "
        f"{len(D)} linhas. Abra no Excel ou no LibreOffice. As colunas que "
        f"importam são estas:")

    A.tabela_abnt(doc, "1", "As colunas do arquivo",
        ["Coluna", "O que é", "Você mexe?"],
        [["Data_Publicacao", "Quando a notícia saiu", "não"],
         ["Portal", "O site que publicou", "não"],
         ["Casa", "A casa de análise identificada pela regra", "não"],
         ["Noticia", "O título da notícia — É O QUE VOCÊ LÊ", "não"],
         ["Resumo", "O subtítulo, quando existe. Ajuda nos casos duvidosos",
          "não"],
         ["Rotulo_Especialista",
          "O veredito que a regra extraiu: é ISTO que você audita", "não"],
         ["Evidencia", "O trecho que fez a regra decidir", "não"],
         ["Sentimento_Rotulo", "O que o modelo respondeu", "não"],
         ["Concorda", "Se os dois coincidiram", "não"],
         ["URL", "O link da notícia, para os casos em que o título não basta",
          "não"],
         ["AUDITORIA_correto?", "SUA RESPOSTA — S, N ou X", "SIM"],
         ["AUDITORIA_rotulo_certo",
          "SUA CORREÇÃO, só quando a anterior for N", "SIM"]],
        fonte=FONTE)

    A.paragrafo(doc,
        "**Atenção a uma confusão fácil de cometer.** Você **não** está "
        "julgando se o modelo acertou. Você está julgando se **o veredito do "
        "analista foi extraído corretamente do título**. A coluna "
        "`Sentimento_Rotulo` existe só para contexto — ignore-a enquanto "
        "decide.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "3", "O que fazer em cada linha")

    A.paragrafo(doc,
        "Para cada uma das 224 linhas, leia o título e faça **quatro "
        "perguntas, nesta ordem**. A primeira que falhar já decide.")

    A.tabela_abnt(doc, "2", "As quatro perguntas",
        ["#", "Pergunta", "Se a resposta for NÃO"],
        [["1", "Há mesmo um parecer de casa de análise, agência de rating ou "
          "analista neste título? (e não apenas um resultado da empresa, uma "
          "notícia de mercado ou uma opinião de jornalista)",
          "Marque X — o caso sai do conjunto"],
         ["2", "O trecho da coluna Evidencia está realmente no título, e é "
          "dele que vem o parecer?", "Marque X"],
         ["3", "O parecer é sobre A PETROBRAS, e não sobre outra empresa "
          "citada no mesmo título?", "Marque X"],
         ["4", "A direção está certa? Favorável = Positive, desfavorável = "
          "Negative, parecer explicitamente neutro = Neutral",
          "Marque N e escreva o rótulo certo"]],
        fonte=FONTE)

    A.paragrafo(doc,
        "Se as quatro passarem, marque **S** e siga. A maioria das linhas "
        "será S, e isso é esperado — a auditoria existe para pegar a "
        "minoria.")

    A.secao(doc, "3.1", "Como preencher as duas colunas", nivel=2)

    A.tabela_abnt(doc, "3", "O código a usar",
        ["Em AUDITORIA_correto?", "Significa", "Em AUDITORIA_rotulo_certo"],
        [["S", "O veredito extraído está correto", "deixe em branco"],
         ["N", "Há parecer, mas a DIREÇÃO está errada",
          "escreva: Positive, Negative ou Neutral"],
         ["X", "Não há parecer profissional atribuível — o caso deve sair",
          "deixe em branco"]],
        fonte=FONTE)

    A.paragrafo(doc,
        "**Escreva exatamente assim:** `S`, `N` ou `X` em maiúscula, e os "
        "rótulos com a primeira letra maiúscula — `Positive`, `Negative`, "
        "`Neutral`. O script de recálculo reclama se encontrar outra coisa, "
        "em vez de adivinhar.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "4", "Os quatro erros que a regra comete")

    A.paragrafo(doc,
        "Estes não são hipotéticos: todos foram encontrados no próprio "
        "arquivo. Os exemplos abaixo são reais e estão lá dentro.")

    A.secao(doc, "4.1", "Erro 1 — inversão de polaridade", nivel=2)

    A.paragrafo(doc,
        "É o mais grave, porque produz um rótulo confiante e errado. "
        "Acontece quando o título contém uma expressão de sinal contrário ao "
        "fato principal.")

    A.citacao_longa(doc,
        "Petrobras: S&P rebaixa perspectiva de nota de crédito para estável "
        "diante de pandemia\n"
        "→ evidência capturada: “positiva para” · veredito atribuído: "
        "Positive",
        "Caso real do arquivo")

    A.paragrafo(doc,
        "**Está errado.** A S&P *rebaixa* a perspectiva — é notícia "
        "desfavorável. A regra pegou a expressão “positiva para” de outro "
        "ponto da frase. **Marque N e escreva `Negative`.**")

    A.paragrafo(doc,
        f"Para ajudar, filtre a coluna `Noticia` por verbos de corte e "
        f"remoção — *rebaixa, corta, reduz, retira, exclui, substitui*. **São "
        f"{int(RISCO.sum())} linhas**, e é por elas que eu começaria.")

    A.secao(doc, "4.2", "Erro 2 — a empresa errada", nivel=2)

    A.paragrafo(doc,
        "Títulos que citam várias empresas podem ter o parecer atribuído à "
        "errada. Quando a Petrobras aparece ao lado de outras, confira de "
        "quem é o veredito.")

    A.citacao_longa(doc,
        "Guide substitui Duratex e Cyrela por Petrobras e CCR na carteira "
        "recomendada da semana\n"
        "→ veredito atribuído: Positive",
        "Caso real do arquivo")

    A.paragrafo(doc,
        "**Aqui está certo** — a Petrobras *entra* na carteira, o que é "
        "favorável a ela. Mas repare como o mesmo título seria negativo para "
        "a Duratex e para a Cyrela. É esse o tipo de leitura que a regra não "
        "faz sozinha.")

    A.secao(doc, "4.3", "Erro 3 — não é parecer de analista", nivel=2)

    A.paragrafo(doc,
        "Este é o mais comum, e o que mais vai render X. Resultado "
        "financeiro da empresa, movimento de preço, notícia operacional — "
        "nada disso é parecer de casa de análise, mesmo quando o título traz "
        "a palavra “analistas”.")

    A.citacao_longa(doc,
        "Petrobras lucra R$ 10,07 bilhões no 2º tri de 2018, alta de 3.087% "
        "e acima do esperado pelo mercado\n"
        "→ evidência capturada: “acima do esperado” · casa: “analistas”",
        "Caso real do arquivo")

    A.paragrafo(doc,
        "**Isto não é um parecer.** É um resultado da empresa comparado à "
        "expectativa. Ninguém emitiu recomendação. **Marque X.**")

    A.paragrafo(doc,
        f"A coluna `Casa` tem **{int(GEN.sum())} linhas** em que a casa é "
        f"genérica — “analista”, “analistas”. **Essas {int(GEN.sum())} "
        f"merecem leitura mais atenta que as demais**, porque é nelas que "
        f"este erro se concentra. Não significa que todas sejam X: "
        f"“analistas recomendam compra” é parecer legítimo, ainda que "
        f"coletivo.")

    A.secao(doc, "4.4", "Erro 4 — a evidência não está no título", nivel=2)

    A.paragrafo(doc,
        "Às vezes o trecho da coluna `Evidencia` veio do resumo, não do "
        "título — ou não aparece em lugar nenhum. Se você não conseguir "
        "localizar a evidência no texto que está vendo, **marque X**. Na "
        "dúvida, abra a URL.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "5", "Casos-limite, e o que fazer com eles")

    A.tabela_abnt(doc, "4", "Regras de decisão para os casos difíceis",
        ["Situação", "O que fazer", "Por quê"],
        [["“Analistas estão divididos sobre a Petrobras”", "X",
          "Não há direção. Um parecer sem direção não serve de referência."],
         ["“Casa mantém recomendação de compra”", "S, Positive",
          "Manter recomendação favorável é parecer favorável, mesmo sem "
          "mudança."],
         ["“Casa reduz preço-alvo mas mantém compra”", "N, Positive",
          "Quando há conflito, vale a RECOMENDAÇÃO, não o preço-alvo. Mas "
          "anote a dúvida."],
         ["“Casa inicia cobertura com recomendação neutra”", "S, Neutral",
          "Parecer explicitamente neutro é Neutral, não é X."],
         ["“Petrobras é a preferida do setor”", "S, Positive",
          "“Preferida” e “top pick” são recomendação favorável."],
         ["“Ação sobe após relatório do banco X”", "X",
          "O movimento do preço não é o parecer. Mede-se o parecer, não a "
          "reação."],
         ["Título ambíguo mesmo depois de abrir a URL", "X",
          "Na dúvida, fora. O conjunto precisa ser limpo, não grande."]],
        fonte=FONTE)

    A.paragrafo(doc,
        "**A regra geral para a dúvida é esta: exclua.** O argumento do "
        "artigo é a qualidade da referência, não o tamanho dela. Perder "
        "trinta casos duvidosos custa pouco; manter um caso errado custa a "
        "credibilidade do número.")

    A.paragrafo(doc,
        "**E anote as dúvidas.** Se durante a auditoria você hesitar em mais "
        "de uns dez casos pelo mesmo motivo, isso vira um parágrafo do "
        "artigo — é informação sobre o método, não falha sua.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "6", "Como organizar o trabalho")

    A.paragrafo(doc,
        "São 224 linhas. A um ritmo de trinta a quarenta segundos por linha, "
        "dá entre duas e três horas. A sugestão é não fazer de uma vez.")

    A.tabela_abnt(doc, "5", "Uma ordem que economiza tempo",
        ["Bloco", "O que fazer", "Tempo"],
        [["1º", f"Filtre a coluna `Noticia` pelos verbos de corte e remoção "
          f"({int(RISCO.sum())} linhas). É onde está o erro de inversão, que "
          f"é o mais grave.", "~25 min"],
         ["2º", f"Filtre `Casa` por “analista” ({int(GEN.sum())} linhas). É "
          f"onde se concentra o “não é parecer”.", "~45 min"],
         ["3º", "As demais linhas, em ordem de data. A maioria será S.",
          "~60 min"],
         ["4º", "Volte às que você marcou com dúvida e decida.", "~20 min"]],
        fonte=FONTE)

    A.paragrafo(doc,
        "**Salve o arquivo com frequência**, e feche o Excel antes de rodar "
        "o script de recálculo — arquivo aberto trava a escrita e gera "
        "`PermissionError`, como já aconteceu outras vezes neste projeto.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "7", "Quando terminar")

    A.paragrafo(doc,
        "Feche o Excel. Então, na pasta "
        "`Artigos/Artigo_2_Auditoria_do_Classificador`, rode:")

    A.quadro_codigo(doc, "1", "Conferência, sem gravar nada",
        "python recalcular_apos_auditoria.py",
        fonte="Elaborado pelo autor (2026)")

    A.paragrafo(doc,
        "Ele mostra quantas linhas ficaram S, N e X, avisa se alguma ficou em "
        "branco, e exibe o kappa novo ao lado do antigo — **sem gravar "
        "nada**. Confira se os números fazem sentido. Se fizerem:")

    A.quadro_codigo(doc, "2", "Gravar e regenerar o artigo inteiro",
        "python recalcular_apos_auditoria.py --gravar\n"
        "python ../Artigo_WASSA2027/_figuras.py\n"
        "python ../Artigo_WASSA2027/_gerar_artigo.py\n"
        "python ../_gerar_plano_wassa.py",
        fonte="Elaborado pelo autor (2026)")

    A.paragrafo(doc,
        "**O artigo se atualiza sozinho.** Todos os números dele são lidos "
        "do `resultado.json` em tempo de geração — resumo, tabela, figuras e "
        "conclusão. O aviso vermelho do topo também some sozinho, porque ele "
        "depende do campo de alerta que o recálculo remove.")

    A.secao(doc, "7.1", "Se o kappa mudar muito", nivel=2)

    A.paragrafo(doc,
        "É possível, e não é problema — desde que você não tente contornar. "
        "Dois cenários e o que fazer em cada:")

    A.lista(doc, [
        "**O kappa sobe bastante** (digamos, para acima de 0,40). O artigo "
        "muda de tese: deixa de ser “a transferência falha” e passa a ser "
        "“a transferência degrada, e aqui está quanto”. O texto precisa de "
        "reescrita nas seções 5 e 6 — me avise e eu refaço.",
        "**O conjunto encolhe muito** (digamos, para menos de 120 casos). "
        "Aí a seção de limitações precisa ficar mais dura, e talvez valha "
        "submeter como short paper de quatro páginas. Também me avise.",
        "**Os números ficam parecidos.** É o cenário mais provável, e aí não "
        "há nada a fazer além de tirar o aviso vermelho e revisar o inglês.",
    ])

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "8", "Resumo de uma página")

    A.tabela_abnt(doc, "6", "O essencial",
        ["", ""],
        [["Arquivo", "dados/224_pareceres_PARA_AUDITAR.csv"],
         ["Linhas", f"{len(D)}"],
         ["Tempo", "2 a 3 horas"],
         ["O que você julga",
          "Se o VEREDITO DO ANALISTA foi extraído certo — não se o modelo "
          "acertou"],
         ["Códigos", "S = certo · N = direção errada · X = não é parecer"],
         ["Quando marcar N", "Escreva também Positive, Negative ou Neutral"],
         ["Na dúvida", "X. Conjunto limpo vale mais que conjunto grande"],
         ["Comece por", f"As {int(RISCO.sum())} linhas com verbo de corte, "
          f"depois as {int(GEN.sum())} com casa genérica"],
         ["Ao terminar", "Feche o Excel e rode recalcular_apos_auditoria.py"]],
        fonte=FONTE)

    doc.save(AQUI / "GUIA_DA_AUDITORIA.docx")
    print("  [OK] GUIA_DA_AUDITORIA.docx")


if __name__ == "__main__":
    main()
