# -*- coding: utf-8 -*-
# ==============================================================================
#   PROPOSTAS DE ARTIGO — um documento por tema, no modelo pedido pelo autor
#   em 04/12/2026 ("CONTEXTO / REVISTA-ALVO / PESQUISA / REGRAS / ENTREGAVEIS /
#   FONTES"), mais um guia sobre o que e um artigo cientifico, para que serve,
#   que conteudo leva e com que profundidade.
#
#   REGRA QUE GOVERNA ESTE ARQUIVO: nenhuma referencia e inventada. As citacoes
#   passam por _art.cita(), que levanta excecao para qualquer chave que nao
#   esteja no references.bib do projeto. Nome de revista, link de diretrizes e
#   prazo de submissao NAO sao preenchidos aqui — ficam marcados para o autor
#   conferir na fonte, porque prazo e URL mudam e nao sao verificaveis offline.
#
#   Os numeros vem dos mesmos JSON que geram a dissertacao e a apresentacao.
#
#   Uso: python "gerar_propostas.py"
# ==============================================================================
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "propostas_novembro2026"))

from _art import Artigo  # noqa: E402
from _temas import TEMAS  # noqa: E402

FONTE = "Elaborado pelo autor, 2026."


# ==============================================================================
#   O GUIA — o autor disse: "nao sei a finalidade de um artigo, nem qual
#   conteudo e profundidade". Esta parte responde isso antes das propostas.
# ==============================================================================
def guia():
    A = Artigo()
    A.capa("Como funciona um artigo científico",
           "O que é, para que serve, o que leva dentro e com que profundidade",
           "**Leia este documento antes das propostas.** Ele não propõe tema "
           "nenhum: explica o gênero. As sete propostas que o acompanham usam "
           "o vocabulário que está definido aqui.")

    A.h1("1 · Para que serve um artigo")
    A.p("Um artigo científico tem uma finalidade só: **registrar uma "
        "contribuição nova, de forma que outra pessoa possa verificá-la**. "
        "Não é um resumo da sua dissertação, não é um relatório de atividades "
        "e não é um texto de divulgação. É o instrumento pelo qual uma "
        "comunidade de pesquisa aceita, rejeita ou corrige um resultado.")
    A.p("Daí decorrem três consequências práticas, e elas explicam quase tudo "
        "o que um parecerista cobra:")
    A.marc("**Uma pergunta, uma resposta.** A dissertação pode ter quatro "
           "perguntas de pesquisa. O artigo tem UMA. Se você tem quatro "
           "respostas boas, você tem quatro artigos — não um artigo longo.",
           num_lista=True)
    A.marc("**A resposta precisa ser nova.** Nova não quer dizer "
           "revolucionária: quer dizer que ninguém publicou ainda. Confirmar "
           "um achado conhecido numa base nova é contribuição; repetir o que "
           "já se sabe, não é.", num_lista=True)
    A.marc("**Tudo tem de ser verificável.** Dado, método, número e código. "
           "Um parecerista precisa conseguir, em princípio, refazer o que "
           "você fez e chegar ao mesmo lugar.", num_lista=True)

    A.h1("2 · Artigo e dissertação não são a mesma coisa")
    A.tab("As diferenças que mais importam na prática",
          ["Aspecto", "Dissertação", "Artigo"],
          [["Extensão", "100 a 200 páginas", "8 a 12 páginas (conferência) ou "
            "20 a 35 laudas (periódico)"],
           ["Perguntas", "uma principal e algumas secundárias", "**uma**"],
           ["Público", "a banca, que conhece o seu trabalho",
            "um parecerista que nunca ouviu falar de você"],
           ["Fundamentação", "capítulo inteiro, didático",
            "só o necessário para situar a sua contribuição"],
           ["Método", "descrito para ensinar",
            "descrito para permitir replicação"],
           ["Resultado nulo", "pode ser um capítulo",
            "precisa de veículo que aceite — e existem"],
           ["Tom", "mostra que você aprendeu",
            "mostra que o campo aprendeu algo"]],
          esc="Elaborado pelo autor, 2026.", larguras=[1.2, 2.3, 2.6])
    A.p("O erro mais comum de quem escreve o primeiro artigo é **recortar "
        "capítulos da dissertação e colar**. O resultado é um texto com "
        "introdução longa demais, método longo demais e contribuição "
        "diluída. O caminho certo é o inverso: escolher a contribuição "
        "primeiro, e trazer da dissertação apenas o que a sustenta.")

    A.h1("3 · A estrutura IMRaD, seção por seção")
    A.p("IMRaD é a sigla de **I**ntrodução, **M**étodos, **R**esultados **a**nd "
        "**D**iscussão. É a forma padrão de quase todo artigo empírico. Cada "
        "seção responde a uma pergunta, e só a ela:")
    A.tab("O que cada seção responde, e qual o tamanho típico",
          ["Seção", "A pergunta que ela responde", "Proporção", "Erro comum"],
          [["Introdução", "por que esse problema importa, e o que falta saber",
            "15%", "revisar a literatura inteira em vez de abrir a lacuna"],
           ["Trabalhos relacionados", "quem já tentou, e o que ficou de fora",
            "15%", "listar trabalhos sem dizer o que cada um deixou em aberto"],
           ["Métodos", "o que exatamente foi feito, e por quê",
            "20%", "omitir a justificativa das escolhas"],
           ["Resultados", "o que foi medido — sem interpretar",
            "25%", "misturar interpretação com medida"],
           ["Discussão", "o que isso significa, e onde não vale",
            "20%", "repetir os resultados em prosa"],
           ["Conclusão", "o que fica, em três frases",
            "5%", "introduzir resultado novo no fim"]],
          esc="Elaborado pelo autor, 2026.", larguras=[1.25, 2.3, 0.75, 1.9])
    A.caixa("**A regra de ouro da separação.** Em Resultados você escreve "
            "“a magnitude foi 1,325 vez a de um dia comum (p = 1,2 × 10⁻⁵³)”. "
            "Em Discussão você escreve “isso indica que a divulgação carrega "
            "informação sobre risco, e não sobre direção”. Trocar as duas de "
            "lugar é o defeito que mais aparece em primeira submissão.")

    A.h1("4 · Profundidade: quanto é suficiente")
    A.p("A medida de profundidade não é número de páginas, é esta: **um "
        "pesquisador da área consegue reproduzir o seu resultado lendo só o "
        "artigo?** Se a resposta é não, falta profundidade. Se a resposta é "
        "sim e você continuou escrevendo, sobra texto.")
    A.marc("Todo número reportado precisa de: a medida, a incerteza (intervalo "
           "ou valor-p), o tamanho da amostra e a régua de comparação. Número "
           "sozinho não é resultado.")
    A.marc("Toda escolha de método precisa de uma frase de justificativa. "
           "“Usamos GARCH(1,1)” é insuficiente; “usamos GARCH(1,1) porque a "
           "série apresenta agrupamento de volatilidade e curtose de 28,24, "
           "incompatível com variância constante” é suficiente.")
    A.marc("Toda limitação que você conhece tem de estar no texto. Limitação "
           "declarada pelo autor é rigor; encontrada pelo parecerista, é "
           "falha.")

    A.h1("5 · Conferência ou periódico")
    A.tab("Os dois caminhos, e quando cada um serve",
          ["", "Conferência", "Periódico"],
          [["Extensão", "8 a 12 páginas", "20 a 35 laudas"],
           ["Resposta", "semanas a poucos meses", "meses a mais de um ano"],
           ["Prazo", "data fixa de submissão", "fluxo contínuo"],
           ["Revisão", "uma rodada, em geral", "várias rodadas"],
           ["Serve para", "resultado delimitado; ganhar tempo",
            "resultado maduro; peso no currículo"]],
          esc="Elaborado pelo autor, 2026.", larguras=[1.1, 2.4, 2.6])
    A.p("Para um mestrado em andamento, com defesa marcada, a conferência "
        "costuma ser o caminho sensato: o prazo é conhecido, a extensão cabe "
        "no tempo disponível e a resposta chega antes da defesa.")
    A.alerta("**Escolha o veículo ANTES de escrever a primeira linha.** Ele "
             "determina idioma, extensão, formato de tabela, estilo de "
             "citação e até quantas figuras cabem. Reescrever depois custa "
             "mais do que escrever.")

    A.h1("6 · A ordem em que se escreve (não é a ordem em que se lê)")
    A.marc("**Tabelas e figuras primeiro.** Elas são o esqueleto. Se as "
           "tabelas contam a história sozinhas, o texto fica fácil.",
           num_lista=True)
    A.marc("**Métodos.** É a seção que você já sabe de cor — já executou "
           "tudo.", num_lista=True)
    A.marc("**Resultados.** Descrever o que as tabelas mostram, sem "
           "interpretar.", num_lista=True)
    A.marc("**Discussão.** Agora sim, o significado, as comparações com a "
           "literatura e os limites.", num_lista=True)
    A.marc("**Introdução.** Escrita por último, porque só aqui você já sabe "
           "exatamente qual é a contribuição que precisa anunciar.",
           num_lista=True)
    A.marc("**Resumo e título.** Os últimos de todos, e os mais lidos de "
           "todos.", num_lista=True)

    A.h1("7 · O que faz um artigo ser rejeitado")
    A.marc("Não há pergunta — o texto descreve um sistema em vez de responder "
           "a algo.")
    A.marc("Não há comparação — o resultado não é confrontado com nenhuma "
           "alternativa ou linha de base.")
    A.marc("A amostra não sustenta a afirmação — ou não há medida de "
           "incerteza nenhuma.")
    A.marc("Múltiplas comparações sem correção: testar muitas configurações e "
           "reportar a melhor.")
    A.marc("Vazamento temporal: usar informação que não estaria disponível no "
           "momento da previsão.")
    A.caixa("**Os dois últimos itens são, hoje, pontos fortes da sua "
            "pesquisa.** Você aplica correção de Bonferroni sobre a família "
            "acumulada de testes e defasa toda informação em t−1. Em vários "
            "dos temas propostos, isso deixa de ser detalhe de método e passa "
            "a ser parte da contribuição.")

    A.h1("8 · Sobre publicar um resultado nulo")
    A.p("Três dos temas propostos têm, no centro, um resultado **negativo**: "
        "o sentimento não melhora a previsão de direção. Isso é publicável, "
        "mas exige cuidado específico — um nulo só vale se o desenho tiver "
        "poder suficiente para detectar o efeito, caso ele existisse.")
    A.p("Por isso, nesses artigos, a seção de método precisa demonstrar três "
        "coisas: que a amostra é grande, que a margem de erro foi medida, e "
        "que foram feitas tentativas honestas de encontrar o efeito. A "
        "pesquisa já tem as três — as quatro tentativas de concentrar o "
        "sinal, o bootstrap em blocos de data e a correção para múltiplas "
        "comparações são exatamente esse material.")
    A.cita("efron_bootstrap_1992", "diebold_comparing_1995")

    A.h1("9 · Como usar as sete propostas que acompanham este guia")
    A.p("Cada proposta é um documento fechado, com o mesmo formato: contexto, "
        "revista-alvo, núcleo da pesquisa, entregáveis (título, resumo "
        "estruturado, palavras-chave, roteiro IMRaD, figuras e tabelas "
        "essenciais, referências e checklist) e um quadro final de situação, "
        "dizendo o que já existe e o que falta.")
    A.p("Os campos de **revista-alvo, link das diretrizes e prazo** estão em "
        "branco de propósito. São dados que mudam e que precisam ser "
        "conferidos na fonte — preenchê-los de memória seria exatamente o "
        "tipo de informação não verificada que um artigo não pode conter.")

    A.referencias()
    A.doc.save(str(AQUI / "00_COMO_FUNCIONA_UM_ARTIGO.docx"))
    print("gerado: 00_COMO_FUNCIONA_UM_ARTIGO.docx")


# ==============================================================================
#   O RENDERIZADOR DAS PROPOSTAS
# ==============================================================================
def proposta(t):
    A = Artigo()
    A.capa(t["titulo"], t["subtitulo"], t["situacao"])

    A.h1("1 · Contexto do artigo")
    A.tab(None, ["Campo", "Conteúdo"],
          [["Papel", "Assistente para escrita de artigo científico"],
           ["Idioma", t["idioma"]],
           ["Tipo de artigo", t["tipo"]],
           ["Base da pesquisa", t["base"]],
           ["Escopo amostral", t["escopo"]]],
          esc=FONTE, larguras=[1.3, 4.8])

    A.h1("2 · Revista-alvo")
    A.p("**A preencher pelo autor.** Veículo, link das diretrizes e prazo não "
        "são preenchidos aqui: mudam a cada edição e precisam ser conferidos "
        "na fonte oficial.")
    A.tab(None, ["Campo", "Preencher"],
          [["Nome do veículo", "[preencher]"],
           ["Diretrizes aos autores", "[colar o link]"],
           ["Tipo de artigo", t["tipo"]],
           ["Prazo para submissão", "[DD/MM/AAAA]"],
           ["Idioma exigido", "[preencher]"],
           ["Extensão máxima", "[preencher]"],
           ["Estilo de citação", "[preencher]"]],
          esc=FONTE, larguras=[1.8, 4.3])
    A.p("**Candidatos sugeridos**, a conferir — a lista indica o perfil do "
        "veículo, não substitui a leitura das diretrizes:")
    for v in t["veiculos"]:
        A.marc(v)

    A.h1("3 · A pesquisa — o núcleo do artigo")
    A.h2("Objetivo")
    A.p(t["objetivo"])
    A.h2("Método")
    for m in t["metodo"]:
        A.marc(m)
    A.h2("Achado / contribuição principal")
    A.caixa(t["achado"])
    A.h2("Justificativa das escolhas metodológicas")
    for j in t["justifica"]:
        A.marc(j)

    A.h1("4 · Entregáveis")

    A.h2("4.1 Título proposto")
    A.p(f"**{t['titulo_artigo']}**")
    if t.get("titulo_en"):
        A.p(f"Versão em inglês: {t['titulo_en']}", it=True)

    A.h2("4.2 Resumo estruturado")
    A.tab(None, ["Elemento", "Conteúdo"],
          [[k, v] for k, v in t["resumo"]],
          esc=FONTE, larguras=[1.2, 4.9])
    A.p(f"**Palavras-chave:** {t['palavras']}")

    A.h2("4.3 Roteiro IMRaD")
    A.tab("Seções, conteúdo e origem do material",
          ["Seção", "O que entra", "Origem"],
          t["imrad"], esc=FONTE, larguras=[1.45, 3.3, 1.35])

    A.h2("4.4 Figuras e tabelas essenciais")
    A.tab("O esqueleto do artigo — cada item com a sua fonte de dado",
          ["#", "O que mostra", "Arquivo de origem"],
          t["figuras"], esc=FONTE, larguras=[0.35, 3.3, 2.4])

    A.h2("4.5 Referências de partida")
    A.p("Somente obras já presentes no references.bib do projeto. A lista "
        "não é a bibliografia final do artigo — é o núcleo a partir do qual "
        "ela cresce. **Nenhuma chave foi criada para este documento.**")
    A.cita(*t["refs"])
    A.p("As entradas completas estão ao fim deste documento. **O DOI de cada "
        "uma precisa ser conferido na fonte antes da submissão: o arquivo "
        ".bib do projeto não traz DOI para a maior parte das obras.** "
        "[Fonte necessária]")

    A.h2("4.6 Checklist de submissão")
    A.p("Lista genérica, a ser substituída pela checklist oficial do veículo "
        "assim que ele for escolhido:")
    for c in t["checklist"]:
        A.marc(c)

    A.h1("5 · Situação do material")
    A.tab("O que já existe, o que falta",
          ["Item", "Situação"], t["situacao_itens"],
          esc=FONTE, larguras=[3.4, 2.7])
    A.h2("Relação com os outros temas")
    A.p(t["relacao"])
    if t.get("alerta"):
        A.alerta(t["alerta"])

    A.h1("6 · Fontes admitidas")
    A.marc("Os arquivos de resultado do projeto, nomeados em 4.4.")
    A.marc("O references.bib do projeto, para a bibliografia.")
    A.marc("Bases científicas para a ampliação da revisão: Scopus, Web of "
           "Science, IEEE Xplore, ACM Digital Library, SciELO e Google "
           "Scholar. [definir com os orientadores quais serão declaradas no "
           "artigo]")
    A.marc("**Nada além disso.** Nenhuma referência é criada sem registro "
           "verificável.")

    A.referencias()
    A.doc.save(str(AQUI / t["arquivo"]))
    print(f"gerado: {t['arquivo']}")


def main() -> None:
    guia()
    for t in TEMAS:
        proposta(t)
    print("")
    print(f"{len(TEMAS)} propostas + 1 guia, em {AQUI.name}/")


if __name__ == "__main__":
    main()
