# -*- coding: utf-8 -*-
# ==============================================================================
#   PLANO DO ARTIGO — Tema 5 no WASSA 2027
#
#   Estrutura pedida pelo autor em 08/12/2026: contexto, título, resumo
#   estruturado com palavras-chave, outline IMRaD, figuras e tabelas
#   essenciais, referências no formato do evento e checklist de submissão.
#
#   REGRAS QUE GOVERNAM ESTE ARQUIVO:
#   · Nenhuma referência inventada. Toda chave citada existe em
#     Exame_qualificacao/PesquisaMestrado_Qualificacao/references.bib, e o DOI
#     só aparece quando está lá. Onde não há, o campo fica marcado para
#     preenchimento, não preenchido por suposição.
#   · Todo número sai de Artigos/Artigo_2_Auditoria_do_Classificador/dados/
#     resultado.json, lido em tempo de geração.
#   · Toda escolha metodológica vem justificada, como manda o CLAUDE.md.
#
#   Saída: Artigos/WASSA2027_Tema5_PLANO.docx
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(RAIZ / "src" / "comum"))
import abnt_docx as A  # noqa: E402

AUD = json.loads(
    (AQUI / "Artigo_2_Auditoria_do_Classificador" / "dados" / "resultado.json")
    .read_text(encoding="utf-8"))

FONTE = ("Elaborado pelo autor (2026), a partir de "
         "Artigos/Artigo_2_Auditoria_do_Classificador/dados/resultado.json")

M = AUD["matriz"]
POS_N = sum(M["Positive"].values())
NEG_N = sum(M["Negative"].values())
NEU_N = sum(M["Neutral"].values())


def pc(x, n=2):
    return f"{x * 100:.{n}f}".replace(".", ",") + "%"


def nm(x, n=4):
    return f"{x:.{n}f}".replace(".", ",")


def mil(x):
    return f"{x:,}".replace(",", ".")


def main():
    doc = A.novo_documento()
    A.capa(doc,
        titulo="Plano do artigo para o WASSA 2027",
        subtitulo="Tema 5 — Limites de aplicabilidade de um classificador de "
                  "sentimento financeiro em português",
        autor="Vanderlei Barbosa da Silva",
        orientador="Orientador: Prof. Dr. Julio Cesar Nievola\n"
                   "Coorientador: Prof. Dr. Emerson Cabrera Paraiso",
        instituicao="PUCPR — Programa de Pós-Graduação em Informática (PPGIa)",
        descricao="Documento de planejamento, não o artigo. Traz o "
                  "enquadramento para o evento, o título, o resumo "
                  "estruturado, o esqueleto IMRaD com orçamento de páginas, "
                  "as figuras e tabelas essenciais, as referências conferidas "
                  "contra o references.bib do projeto e o checklist de "
                  "submissão. Elaborado em 9 de dezembro de 2026.",
    )

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "1", "Contexto do artigo")

    A.tabela_abnt(doc, "1", "Identificação do veículo e do trabalho",
        ["Campo", "Conteúdo"],
        [["Papel", "Artigo científico original, de avaliação de recurso"],
         ["Idioma do artigo", "INGLÊS — é exigência do veículo, ver §1.2"],
         ["Idioma deste plano", "Português do Brasil"],
         ["Veículo-alvo",
          "WASSA 2027 — 16th Workshop on Computational Approaches to "
          "Subjectivity, Sentiment and Social Media Analysis"],
         ["Natureza do veículo",
          "Workshop de conferência internacional — NÃO é revista"],
         ["Conferência hospedeira",
          "COLING 2027 — 32nd International Conference on Computational "
          "Linguistics"],
         ["Estrato Qualis", "A4 (Qualis Eventos 2025, área de Computação)"],
         ["Local e data", "Macau, China — 9 a 14 de maio de 2027"],
         ["Diretrizes aos autores",
          "workshop-wassa.github.io/2027/call-for-papers/ e "
          "workshop-wassa.github.io/2027/submissions/"],
         ["Formato", "ACL Author Guidelines + template do ACL Rolling Review"],
         ["Submissão", "OpenReview, grupo COLING/2027/Workshop/WASSA"],
         ["Tipo de artigo", "Short paper (4 páginas) — justificativa em §1.3"],
         ["PRAZO DE SUBMISSÃO", "19 de janeiro de 2027, 23h59 AoE"],
         ["Notificação do aceite", "10 de fevereiro de 2027"],
         ["Versão final", "19 de março de 2027"]],
        fonte="Páginas oficiais do WASSA 2027, consultadas em 09/12/2026")

    A.secao(doc, "1.1", "Por que este tema foi escolhido para este evento",
            nivel=2)

    A.paragrafo(doc,
        "A escolha não foi por conveniência de calendário. O WASSA publica "
        "uma lista de dezessete tópicos de interesse, e este trabalho cai "
        "dentro de quatro deles ao mesmo tempo:")

    A.tabela_abnt(doc, "2", "Aderência do tema aos tópicos declarados do WASSA",
        ["Tópico, como está no call for papers", "Como o artigo se encaixa"],
        [["Evaluation methods for subjective language",
          "O artigo é, literalmente, um método de avaliação: confronta o "
          "classificador com uma referência externa que ele nunca viu."],
         ["Resources for subjectivity, sentiment, emotion and social media "
          "analysis",
          "O objeto auditado é um recurso público para o português, e o "
          "artigo mede onde ele deixa de servir."],
         ["Transfer learning for domain, language and genre portability in "
          "subjective language",
          "O modelo foi treinado num gênero e está sendo cobrado em outro — "
          "manchete de imprensa, não relatório financeiro. É exatamente a "
          "questão de portabilidade de gênero."],
         ["Limitations of current methods using LLMs and deep learning",
          "O achado é uma limitação medida, não uma hipótese."]],
        fonte="workshop-wassa.github.io/2027/call-for-papers/, item a item")

    A.paragrafo(doc,
        "Há ainda dois fatores de posicionamento que o próprio call for "
        "papers declara, e que favorecem este trabalho: a organização "
        "**convida especialmente contribuições sobre línguas de poucos "
        "recursos e contribuições interdisciplinares**. O artigo é as duas "
        "coisas — português do Brasil, e na fronteira entre processamento de "
        "linguagem natural e finanças.")

    A.paragrafo(doc,
        "**O tema 4 foi considerado e preterido.** Ele mede se o sentimento "
        "acrescenta poder preditivo à direção diária do preço. O achado é "
        "sólido, mas o veículo é errado: num workshop de PLN, o artigo seria "
        "lido como uma aplicação financeira em que a parte linguística é "
        "insumo, não contribuição. O tema 5 inverte isso — o objeto é o "
        "classificador, e a contribuição é sobre ele.")

    A.secao(doc, "1.2", "Sobre o idioma, que não é opcional", nivel=2)

    A.paragrafo(doc,
        "O WASSA é workshop da ACL hospedado no COLING, e a língua de "
        "trabalho é o inglês. **O artigo tem de ser escrito em inglês**, "
        "ainda que o objeto de estudo seja um modelo de português. Isso é "
        "comum e até favorável: o trabalho passa a dialogar com a literatura "
        "internacional de FinBERT, e o fato de o alvo ser uma língua de "
        "menor recurso é parte do argumento.")

    A.secao(doc, "1.3", "Por que short paper, e não long paper", nivel=2)

    A.paragrafo(doc,
        "O WASSA aceita artigo longo de até oito páginas de conteúdo e "
        "artigo curto de até quatro, em ambos os casos com páginas de "
        "referências ilimitadas e apêndices fora do limite. **A recomendação "
        "é o short paper**, por três razões:")

    A.lista(doc, [
        "**O conjunto de avaliação tem 224 casos.** Uma contribuição com "
        "essa dimensão sustenta uma tese afiada e bem medida; esticada para "
        "oito páginas, convida ao enchimento — que é o que revisor de "
        "workshop pune primeiro.",
        "**O achado é único e nítido:** a concordância é quase nula e o erro "
        "é de polaridade, não de ruído. Isso cabe em quatro páginas com "
        "folga, e ganha força com a concisão.",
        "**O prazo é de 41 dias**, e inclui uma auditoria manual pendente "
        "(§7). Quatro páginas bem feitas até 19 de janeiro valem mais que "
        "oito páginas apressadas.",
    ])

    A.paragrafo(doc,
        "**A contrapartida, e ela é real:** o call diz que artigos longos "
        "são em parte apresentados oralmente e que a maioria dos curtos vai "
        "para sessão de pôster. Se a apresentação remota for decisiva, "
        "convém perguntar à organização como o pôster é conduzido para quem "
        "não viaja — ver §8.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "2", "A pesquisa, em três parágrafos")

    A.secao(doc, "2.1", "Objetivo", nivel=2)
    A.paragrafo(doc,
        "Medir o grau de concordância entre um classificador de sentimento "
        "financeiro treinado para o português — o FinBERT-PT-BR, de "
        "Santos, Bianchi e Costa (2023) — e uma referência externa "
        "independente, que é o veredito de casas de análise publicado dentro "
        "da própria notícia; e caracterizar o tipo de erro que o modelo "
        "comete quando é aplicado a um gênero textual diferente daquele em "
        "que foi treinado.")

    A.secao(doc, "2.2", "Método", nivel=2)
    A.paragrafo(doc,
        f"De um corpus de {mil(AUD['corpus'])} manchetes do mercado "
        f"brasileiro, extraíram-se as notícias em que uma casa de análise "
        f"declara publicamente se o fato é favorável ou desfavorável à "
        f"companhia. O funil é estreito de propósito: "
        f"{mil(AUD['petrobras_no_titulo'])} manchetes trazem a companhia no "
        f"título, {mil(AUD['com_casa_de_analise'])} mencionam uma casa de "
        f"análise, e **{AUD['conjunto_limpo']} contêm um veredito "
        f"profissional atribuível sem ambiguidade**. O rótulo do modelo é "
        f"então confrontado com esse veredito por concordância bruta, kappa "
        f"de Cohen (1960) e matriz de confusão, com a distribuição de "
        f"classes de cada lado reportada em separado.")

    A.secao(doc, "2.3", "Achado e contribuição", nivel=2)
    A.paragrafo(doc,
        f"**A concordância é de {pc(AUD['concordancia_preliminar'])} e o "
        f"kappa de Cohen é {nm(AUD['kappa_cohen'])} — praticamente o "
        f"acaso.** E o erro não é ruído: é um viés de polaridade. Os "
        f"especialistas julgam {pc(AUD['dist_especialista']['Positive'])} "
        f"dos casos como favoráveis; o modelo, apenas "
        f"{pc(AUD['dist_modelo']['Positive'])}. Das {POS_N} notícias que os "
        f"analistas consideraram favoráveis, o modelo classificou "
        f"{M['Positive']['Neutral']} como neutras e "
        f"{M['Positive']['Negative']} como negativas, acertando "
        f"{M['Positive']['Positive']}.")

    A.paragrafo(doc,
        "**A contribuição é um limite de aplicabilidade medido contra "
        "referência externa.** Não é crítica ao modelo nem a quem o "
        "construiu: ele foi treinado para uma tarefa e está sendo cobrado em "
        "outra. O artigo documenta onde a transferência falha, e mostra que "
        "a falha tem direção — o que é informação acionável para quem for "
        "reusar o recurso.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "3", "Título")

    A.tabela_abnt(doc, "3", "Título proposto, nas duas línguas",
        ["", "Título"],
        [["Inglês — é o que vai no artigo",
          "Applicability Limits of a Portuguese Financial Sentiment "
          "Classifier: An Audit Against Professional Assessments"],
         ["Português — para a dissertação e para os orientadores",
          "Limites de aplicabilidade de um classificador de sentimento "
          "financeiro em português: auditoria contra pareceres profissionais"],
         ["Alternativa, se o foco virar o viés",
          "What a Portuguese Financial Sentiment Classifier Does Not See: "
          "Polarity Bias Under Genre Shift"]],
        fonte=FONTE)

    A.paragrafo(doc,
        "**Por que este título.** Ele diz o gênero (*audit*), o objeto (*a "
        "Portuguese financial sentiment classifier*) e a régua (*against "
        "professional assessments*) — os três em sete palavras de conteúdo. "
        "A palavra *limits* enquadra como estudo de aplicabilidade, que é "
        "gênero aceito, e não como denúncia.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "4", "Resumo estruturado e palavras-chave")

    A.paragrafo(doc,
        "O WASSA não exige resumo estruturado em seções rotuladas; o padrão "
        "ACL é parágrafo único. O quadro abaixo traz a estrutura lógica, e "
        "logo depois o texto corrido que vai no artigo.")

    A.tabela_abnt(doc, "4", "A estrutura lógica do resumo",
        ["Movimento", "Conteúdo"],
        [["Contexto",
          "Modelos de sentimento financeiro específicos de língua vêm sendo "
          "reusados fora do gênero textual em que foram treinados, sem que o "
          "custo dessa transferência seja medido."],
         ["Lacuna",
          "A avaliação costuma usar conjunto-ouro anotado pelos próprios "
          "autores, o que reintroduz o julgamento de quem avalia."],
         ["Objetivo",
          "Medir a concordância de um classificador de sentimento financeiro "
          "em português com uma referência externa, pública e anterior à "
          "pesquisa."],
         ["Método",
          f"Auditoria de {AUD['conjunto_limpo']} manchetes em que uma casa "
          f"de análise declara o veredito; concordância bruta, kappa de "
          f"Cohen e matriz de confusão."],
         ["Resultado",
          f"Concordância de {pc(AUD['concordancia_preliminar'])}, kappa de "
          f"{nm(AUD['kappa_cohen'])}, e viés de polaridade: "
          f"{pc(AUD['dist_especialista']['Positive'])} contra "
          f"{pc(AUD['dist_modelo']['Positive'])} de casos favoráveis."],
         ["Conclusão",
          "A transferência de gênero degrada o classificador de forma "
          "direcionada, não aleatória — e isso precisa ser medido antes do "
          "reúso."]],
        fonte=FONTE)

    A.paragrafo(doc, "**Palavras-chave propostas (cinco):**")
    A.lista(doc, [
        "financial sentiment analysis",
        "model evaluation",
        "Portuguese",
        "domain and genre transfer",
        "inter-annotator agreement",
    ])

    A.paragrafo(doc,
        "**Por que estas.** As três primeiras situam o artigo nas buscas por "
        "tarefa, por tipo de contribuição e por língua. *Domain and genre "
        "transfer* é o termo que o próprio WASSA usa na lista de tópicos. "
        "*Inter-annotator agreement* conecta ao instrumento — kappa — e é "
        "como a comunidade de PLN indexa esse tipo de medida.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "5", "Outline IMRaD, com orçamento de páginas")

    A.paragrafo(doc,
        "Quatro páginas de conteúdo, referências fora do limite. O orçamento "
        "abaixo é apertado de propósito: em short paper da ACL, o que "
        "costuma estourar é a introdução.")

    A.tabela_abnt(doc, "5", "Esqueleto do artigo e distribuição do espaço",
        ["Seção", "Espaço", "O que entra"],
        [["1. Introduction", "~0,6 pág.",
          "O problema em dois parágrafos: modelos de sentimento financeiro "
          "específicos de língua são reusados fora do gênero de treino, e o "
          "custo disso raramente é medido. Fechar com as três contribuições "
          "em lista: (i) um protocolo de auditoria com referência externa; "
          "(ii) a medida para um modelo público de português; (iii) a "
          "caracterização do erro como viés de polaridade."],
         ["2. Related Work", "~0,5 pág.",
          "Três blocos curtos: sentimento financeiro em inglês (Loughran e "
          "McDonald; Malo et al.; Araci; Huang et al.); modelos de "
          "português (BERTimbau; FinBERT-PT-BR); e adaptação de domínio "
          "(Gururangan et al.). Encerrar com a lacuna: avaliação quase "
          "sempre intradomínio e com gabarito dos próprios autores."],
         ["3. Data and Method", "~1,2 pág.",
          "O funil de dados (Figura 1), o critério de extração do veredito "
          "profissional, o que conta como veredito limpo, e as três medidas. "
          "É aqui que a auditoria manual precisa estar descrita — ver §7."],
         ["4. Results", "~1,0 pág.",
          "Tabela 1 (concordância e kappa), Tabela 2 (matriz de confusão) e "
          "Figura 2 (as duas distribuições lado a lado). Texto mínimo: as "
          "tabelas falam."],
         ["5. Discussion", "~0,5 pág.",
          "Por que o erro tem direção. A hipótese do deslocamento de gênero: "
          "o modelo foi treinado em texto financeiro formal e aplicado a "
          "manchete de imprensa, que é mais curta, mais elíptica e carregada "
          "de convenção jornalística. Dizer o que isso implica para quem for "
          "reusar o recurso."],
         ["6. Limitations", "~0,2 pág.",
          "Seção obrigatória na ACL e NÃO conta no limite de páginas. Ver §5.1."],
         ["7. Conclusion", "~0,2 pág.",
          "Três frases. Sem promessa de trabalho futuro genérico."]],
        fonte=FONTE)

    A.secao(doc, "5.1", "A seção de limitações, que é obrigatória", nivel=2)

    A.paragrafo(doc,
        "As diretrizes da ACL exigem uma seção de limitações, que **não "
        "conta no limite de páginas** e que revisores leem com atenção. "
        "Escrevê-la bem é vantagem competitiva, não ônus. Devem constar, no "
        "mínimo:")

    A.lista(doc, [
        f"**O conjunto tem {AUD['conjunto_limpo']} casos**, e é de uma única "
        f"companhia — o que limita a generalização a outros emissores.",
        f"**As classes são muito desbalanceadas** do lado da referência: "
        f"{pc(AUD['dist_especialista']['Positive'])} favoráveis contra "
        f"{pc(AUD['dist_especialista']['Neutral'])} neutras. Com {NEU_N} "
        f"casos neutros, a linha correspondente da matriz é ilustrativa, "
        f"não conclusiva.",
        "**A referência externa não é um gabarito anotado**, e sim um "
        "veredito profissional extraído de texto. O critério de extração é "
        "parte do método e pode introduzir erro próprio — por isso a "
        "auditoria manual.",
        "**O artigo mede concordância, não correção.** Casa de análise erra, "
        "e discordar dela não é necessariamente errar.",
    ])

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "6", "Figuras e tabelas essenciais")

    A.paragrafo(doc,
        "Em quatro páginas não cabe mais do que isto, e não falta nada.")

    A.tabela_abnt(doc, "6", "O mínimo necessário, e o que cada peça prova",
        ["Peça", "Conteúdo", "O que ela demonstra"],
        [["Figura 1", "Funil do corpus, em quatro degraus: "
          f"{mil(AUD['corpus'])} → {mil(AUD['petrobras_no_titulo'])} → "
          f"{mil(AUD['com_casa_de_analise'])} → {AUD['conjunto_limpo']}",
          "Que o conjunto é pequeno por rigor, não por falta de dado. "
          "Antecipa a objeção do tamanho."],
         ["Tabela 1", "Concordância bruta e kappa, no total e por classe da "
          "referência",
          f"O número central: kappa {nm(AUD['kappa_cohen'])}. E que a "
          f"concordância varia muito por classe — "
          f"{pc(AUD['por_classe'][2]['concordancia'])} nas desfavoráveis "
          f"contra {pc(AUD['por_classe'][0]['concordancia'])} nas "
          f"favoráveis."],
         ["Tabela 2", "Matriz de confusão 3×3, linhas = especialista, "
          "colunas = modelo, com totais",
          "Onde o erro mora. A linha das favoráveis é o artigo inteiro em "
          "três células."],
         ["Figura 2", "Duas barras empilhadas lado a lado: distribuição de "
          "classes do especialista e do modelo",
          "O viés de polaridade de relance, sem o leitor ter de calcular."]],
        fonte=FONTE)

    A.paragrafo(doc,
        "**Uma recomendação de execução:** a Tabela 2 deve trazer os totais "
        "marginais. Sem eles, o leitor não consegue checar o kappa, e "
        "revisor de avaliação costuma querer checar.")

    A.tabela_abnt(doc, "7", "Tabela 2 do artigo, já com os valores atuais",
        ["Veredito do analista", "Modelo: Negative", "Modelo: Neutral",
         "Modelo: Positive", "Total"],
        [["Negative", str(M["Negative"]["Negative"]),
          str(M["Negative"]["Neutral"]), str(M["Negative"]["Positive"]),
          str(NEG_N)],
         ["Neutral", str(M["Neutral"]["Negative"]),
          str(M["Neutral"]["Neutral"]), str(M["Neutral"]["Positive"]),
          str(NEU_N)],
         ["Positive", str(M["Positive"]["Negative"]),
          str(M["Positive"]["Neutral"]), str(M["Positive"]["Positive"]),
          str(POS_N)],
         ["Total",
          str(M["Negative"]["Negative"] + M["Neutral"]["Negative"]
              + M["Positive"]["Negative"]),
          str(M["Negative"]["Neutral"] + M["Neutral"]["Neutral"]
              + M["Positive"]["Neutral"]),
          str(M["Negative"]["Positive"] + M["Neutral"]["Positive"]
              + M["Positive"]["Positive"]),
          str(AUD["conjunto_limpo"])]],
        fonte=FONTE)

    A.paragrafo(doc,
        f"**Leia a terceira linha.** Dos {POS_N} casos que o analista "
        f"considerou favoráveis, o modelo acertou {M['Positive']['Positive']} "
        f"e chamou {M['Positive']['Neutral']} de neutros. Não é um modelo que "
        f"erra para os dois lados: é um modelo que não enxerga o positivo.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "7", "O bloqueio, e ele é real")

    A.paragrafo(doc,
        "**O número principal ainda é preliminar, e o próprio arquivo de "
        "resultado diz isso.** O campo de aviso do `resultado.json` registra, "
        "textualmente, que o valor exige auditoria manual antes de ser "
        "reportado.")

    A.citacao_longa(doc,
        "Número preliminar. Exige auditoria manual de "
        "_v2_para_auditoria.csv antes de ser reportado como resultado.",
        "Artigos/Artigo_2_Auditoria_do_Classificador/dados/resultado.json")

    A.paragrafo(doc,
        f"A razão é metodológica e não é contornável: o veredito "
        f"profissional foi extraído de texto por regra automática, e uma "
        f"versão anterior dessa regra cometeu erros de precisão graves — "
        f"marcou como favorável uma notícia que dizia que a corretora "
        f"retirava a companhia da carteira, e atribuiu à empresa errada um "
        f"parecer sobre outra. **As {AUD['conjunto_limpo']} notícias do "
        f"conjunto limpo precisam ser conferidas à mão, uma a uma.**")

    A.paragrafo(doc,
        "São cerca de duas horas de trabalho, e **é a primeira coisa a "
        "fazer** — antes de escrever qualquer parágrafo. Dois motivos:")

    A.lista(doc, [
        "**Os números podem mudar.** Se a auditoria eliminar casos mal "
        "extraídos, o kappa muda, a matriz muda e o resumo muda. Escrever "
        "antes é escrever duas vezes.",
        "**A auditoria vira método.** Uma vez feita, ela deixa de ser "
        "pendência e passa a ser um parágrafo forte da seção 3: o conjunto "
        "foi verificado manualmente, caso a caso, por um avaliador. Isso "
        "responde de antemão à objeção mais provável do revisor.",
    ])

    A.paragrafo(doc,
        "**Sugestão de cronograma**, contando a partir de 9 de dezembro:")

    A.tabela_abnt(doc, "8", "Caminho até 19 de janeiro",
        ["Quando", "O quê"],
        [["até 15/12", "Auditoria manual dos 224 pareceres e recálculo dos "
          "números"],
         ["até 20/12", "Criar o perfil no OpenReview — o site pede que ele "
          "esteja completo duas semanas antes da submissão"],
         ["até 22/12", "Seções 3 e 4 escritas, com as tabelas prontas"],
         ["até 05/01", "Seções 1, 2 e 5 escritas"],
         ["até 12/01", "Limitações, conclusão e referências; revisão de "
          "inglês"],
         ["até 16/01", "Anonimização, conferência de formato e leitura final "
          "dos orientadores"],
         ["19/01", "Submissão — com folga de três dias, de propósito"]],
        fonte=FONTE)

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "8", "Referências")

    A.paragrafo(doc,
        "Todas as entradas abaixo **existem no `references.bib` do projeto** "
        "e foram conferidas uma a uma. O DOI aparece quando está registrado "
        "lá; onde não está, o campo vem marcado para preenchimento — nenhum "
        "identificador foi suposto. O formato final é o da ACL, que usa "
        "estilo autor-ano com a bibliografia em `acl_natbib`.")

    A.tabela_abnt(doc, "9", "Referências nucleares, conferidas contra o .bib",
        ["Chave no .bib", "Referência", "DOI / URL", "Papel no artigo"],
        [["santos_finbert_2023",
          "Santos, L. L.; Bianchi, R. A. C.; Costa, A. H. R. FinBERT-PT-BR: "
          "análise de sentimentos de textos em português do mercado "
          "financeiro. Anais do II BWAIF, SBC, p. 144–155, 2023.",
          "[a preencher]", "É o modelo auditado. Citação obrigatória."],
         ["cohen_coefficient_1960",
          "Cohen, J. A coefficient of agreement for nominal scales. "
          "Educational and Psychological Measurement, v. 20, n. 1, "
          "p. 37–46, 1960.",
          "[a preencher]", "O instrumento de medida."],
         ["malo_good_2014",
          "Malo, P. et al. Good debt or bad debt: detecting semantic "
          "orientations in economic texts. JASIST, v. 65, n. 4, "
          "p. 782–796, 2014.",
          "10.1002/asi.23062",
          "O Financial PhraseBank — referência de como a área constrói "
          "gabarito."],
         ["araci_finbert_2019",
          "Araci, D. FinBERT: financial sentiment analysis with pre-trained "
          "language models. arXiv:1908.10063, 2019.",
          "arXiv:1908.10063", "O FinBERT original, em inglês."],
         ["huang_finbert_2023",
          "Huang, A. H.; Wang, H.; Yang, Y. FinBERT: a large language model "
          "for extracting information from financial text. Contemporary "
          "Accounting Research, v. 40, n. 2, p. 806–841, 2023.",
          "[a preencher]", "A linhagem FinBERT na contabilidade."],
         ["souza_bertimbau_2020",
          "Souza, F.; Nogueira, R.; Lotufo, R. BERTimbau: pretrained BERT "
          "models for Brazilian Portuguese. BRACIS 2020, LNCS v. 12319, "
          "p. 403–417, Springer.",
          "[a preencher]", "A base do modelo auditado."],
         ["devlin_bert_2019",
          "Devlin, J. et al. BERT: pre-training of deep bidirectional "
          "transformers for language understanding. NAACL-HLT, "
          "p. 4171–4186, 2019.",
          "[a preencher]", "A arquitetura."],
         ["gururangan_dont_2020",
          "Gururangan, S. et al. Don't stop pretraining: adapt language "
          "models to domains and tasks. ACL 2020.",
          "10.18653/v1/2020.acl-main.740",
          "O enquadramento teórico do deslocamento de domínio e gênero."],
         ["loughran_when_2011",
          "Loughran, T.; McDonald, B. When is a liability not a liability? "
          "Textual analysis, dictionaries, and 10-Ks. The Journal of "
          "Finance, v. 66, n. 1, p. 35–65, 2011.",
          "[a preencher]",
          "O argumento de que léxico financeiro é específico de domínio."],
         ["shah_when_2022",
          "Shah, R. et al. When FLUE meets FLANG: benchmarks and large "
          "pretrained language model for financial domain. EMNLP 2022.",
          "[a preencher]", "Benchmark de domínio financeiro."],
         ["kearney_textual_2014",
          "Kearney, C.; Liu, S. Textual sentiment in finance: a survey of "
          "methods and models. International Review of Financial Analysis, "
          "v. 33, p. 171–185, 2014.",
          "[a preencher]", "A revisão que situa o campo."]],
        fonte="Exame_qualificacao/PesquisaMestrado_Qualificacao/references.bib")

    A.paragrafo(doc,
        "**Duas advertências sobre as referências.** A primeira: antes da "
        "submissão, os DOIs marcados precisam ser buscados na fonte "
        "original — não aceite DOI sugerido por ferramenta sem conferir na "
        "página do editor. A segunda: o `_art.py` do projeto já valida "
        "chaves de citação contra o `.bib` e aborta em chave inexistente; "
        "**use esse mecanismo também neste artigo**, porque é a salvaguarda "
        "que impede citação inventada.")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "9", "Checklist de submissão do WASSA 2027")

    A.tabela_abnt(doc, "10", "Conferir item a item antes de submeter",
        ["", "Item", "Fonte da exigência"],
        [["☐", "Artigo em INGLÊS", "Língua de trabalho da ACL/COLING"],
         ["☐", "Até 4 páginas de conteúdo (short paper); referências não "
          "contam; apêndices depois das referências e também fora do limite",
          "call-for-papers, seção Papers"],
         ["☐", "Template do ACL Rolling Review, seguindo as ACL Author "
          "Guidelines", "submissions"],
         ["☐", "PDF ANONIMIZADO — sem nomes, sem afiliação, sem "
          "agradecimentos, sem autocitação que identifique",
          "“All papers must be anonymised for double-blind reviewing”"],
         ["☐", "Material suplementar (dados/código) também anonimizado, em "
          ".tgz ou .zip, até 100 MB", "submissions"],
         ["☐", "Seção de Limitations incluída (não conta no limite)",
          "ACL Author Guidelines"],
         ["☐", "Perfil do OpenReview completo, com pelo menos duas semanas "
          "de antecedência", "submissions"],
         ["☐", "Submissão no grupo correto do OpenReview: "
          "coling-iccl.org/COLING/2027/Workshop/WASSA", "submissions"],
         ["☐", "Submetido até 19/01/2027, 23h59 AoE", "dates"],
         ["☐", "Se houver submissão paralela a outro veículo, retirar "
          "imediatamente do WASSA caso seja publicado no outro",
          "call-for-papers, política de double submission"],
         ["☐", "Checar se há exigência de declaração de uso de IA "
          "generativa na escrita — NÃO foi encontrada nas páginas do WASSA, "
          "mas a ACL vem adotando a regra; confirmar nas ACL Author "
          "Guidelines antes de submeter", "a confirmar"]],
        fonte="Páginas oficiais do WASSA 2027, consultadas em 09/12/2026")

    A.secao(doc, "9.1", "O que ainda precisa ser perguntado à organização",
            nivel=2)

    A.paragrafo(doc,
        "Duas coisas não constam nas páginas do WASSA e precisam de resposta "
        "antes de a decisão ficar firme:")

    A.lista(doc, [
        "**Apresentação remota.** As páginas do WASSA não mencionam "
        "apresentação virtual. A indicação de que os workshops do COLING "
        "2027 teriam opção virtual veio de outra fonte, e **não foi "
        "confirmada no site do próprio WASSA** — é preciso perguntar aos "
        "organizadores, e a resposta é decisiva.",
        "**Como funciona o pôster para quem não viaja**, caso o artigo seja "
        "aceito como short paper.",
    ])

    A.paragrafo(doc,
        "Os organizadores estão listados na página de comitê: Jeremy Barnes "
        "(UPV/EHU), Valentin Barriere (Universidad de Chile), Orphée De "
        "Clercq (Ghent), Roman Klinger (Bamberg), Célia Nouri (Inria e "
        "Sciences Po), Debora Nozza (Bocconi) e Pranaydeep Singh (Ghent).")

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "10", "Justificativa das escolhas metodológicas")

    A.paragrafo(doc,
        "O que segue não é formalidade: são as perguntas que um revisor de "
        "avaliação faz primeiro, e tê-las respondidas no texto é o que "
        "separa aceite de recusa.")

    A.tabela_abnt(doc, "11", "As cinco decisões, e por que cada uma",
        ["Decisão", "Justificativa"],
        [["Referência externa, e não conjunto-ouro próprio",
          "Anotar o próprio conjunto de teste reintroduz o julgamento de "
          "quem avalia. O veredito da casa de análise é público, anterior à "
          "pesquisa e independente dela — e isso é o argumento mais forte do "
          "artigo."],
         ["Kappa de Cohen, e não apenas acurácia",
          f"Com {pc(AUD['dist_especialista']['Positive'])} dos casos numa "
          f"única classe, a concordância bruta superestima o acordo. O kappa "
          f"desconta o que o acaso explicaria."],
         ["Matriz de confusão completa, com marginais",
          "É o que permite ao leitor verificar o kappa e ver que o erro tem "
          "direção. Sem ela, a afirmação de viés de polaridade seria "
          "asserção, não evidência."],
         ["Enquadramento de LIMITES, não de crítica",
          "O modelo foi treinado para uma tarefa e está sendo cobrado em "
          "outra. Dizer isso explicitamente protege o artigo da leitura como "
          "ataque e é, além disso, o enquadramento correto."],
         ["Auditoria manual antes de reportar",
          "A extração automática do veredito é parte do método e pode errar. "
          "Conferir à mão os 224 casos converte uma fragilidade em "
          "procedimento declarado."]],
        fonte=FONTE)

    # ══════════════════════════════════════════════════════════════════════
    A.secao(doc, "11", "O que decidir antes de começar")

    A.lista(doc, [
        "**Short ou long paper?** A recomendação é short, por §1.3 — mas é "
        "decisão dos orientadores.",
        "**Quem assina, e em que ordem.** Precisa estar resolvido antes da "
        "versão final, e convém resolver antes de escrever.",
        "**O Prof. Emerson entra como coautor?** A pergunta está aberta "
        "desde a proposta dos artigos e não foi respondida.",
        "**A apresentação remota é condição?** Se for, a resposta da "
        "organização (§9.1) precisa chegar antes de 19 de janeiro.",
    ])

    doc.save(AQUI / "WASSA2027_Tema5_PLANO.docx")
    print("  [OK] WASSA2027_Tema5_PLANO.docx")


if __name__ == "__main__":
    main()
