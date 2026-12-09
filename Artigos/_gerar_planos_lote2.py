# -*- coding: utf-8 -*-
# ==============================================================================
#   PLANOS DO SEGUNDO LOTE: RANLP 2027, DATA 2027 (position) e ICDM 2027.
#
#   Mesma estrutura dos planos anteriores. Cada um traz, além do habitual,
#   uma seção nova: O QUE APRENDEMOS LENDO UM ARTIGO PUBLICADO DO EVENTO —
#   ideia do autor em 09/12/2026, e que mudou a forma como os artigos foram
#   escritos.
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(RAIZ / "src" / "comum"))
import abnt_docx as A  # noqa: E402

D = RAIZ / "CVM" / "dados"
PGX = json.loads((D / "prophet_vs_garch_svm_xgboost.json").read_text(encoding="utf-8"))
A1 = json.loads((D / "numeros_artigo1.json").read_text(encoding="utf-8"))

PAP = list(PGX["papeis"])
ARMS = list(PGX["papeis"][PAP[0]]["direcao"]["arms"])
N_TESTES = len(PAP) * len(ARMS)
LIM = 0.05 / N_TESTES
TODOS_P = [PGX["papeis"][t]["direcao"]["arms"][a]["p_vs_majoritaria"]
           for t in PAP for a in ARMS]
BRUTOS = sum(1 for p in TODOS_P if p < 0.05)
PASSAM = sum(1 for p in TODOS_P if p < LIM)
DELTAS = []
for t in PAP:
    a = PGX["papeis"][t]["direcao"]["arms"]
    for m in ["SVM", "XGBoost"]:
        DELTAS.append((a[f"{m} (preço+CVM)"]["acuracia"]
                       - a[f"{m} (preço)"]["acuracia"]) * 100)
N_POS = sum(1 for x in DELTAS if x > 0)


def medias(bloco, arms):
    return [sum(PGX["papeis"][t][bloco]["arms"][a]["mae"] for t in PAP) / len(PAP)
            for a in arms]


MP = medias("preco", ["Ingênua diária (fechamento de ontem)",
                      "Ingênua ancorada (mesma info do Prophet)",
                      "Prophet (preço)"])
MV = medias("volatilidade", ["HAR (GARCH, referência)",
                             "Ingênua ancorada (mesma info do Prophet)",
                             "Prophet (volatilidade)"])


def capa(doc, titulo, sub, desc):
    A.capa(doc, titulo=titulo, subtitulo=sub,
           autor="Vanderlei Barbosa da Silva",
           orientador="Orientador: Prof. Dr. Julio Cesar Nievola\n"
                      "Coorientador: Prof. Dr. Emerson Cabrera Paraiso",
           instituicao="PUCPR — Programa de Pós-Graduação em Informática "
                       "(PPGIa)",
           descricao=desc)


def checklist(doc, num, veiculo, itens):
    A.tabela_abnt(doc, num, f"Conferir antes de submeter ao {veiculo}",
        ["", "Item"], [["☐", i] for i in itens],
        fonte="Páginas oficiais do evento, consultadas em 09/12/2026")


# ──────────────────────────────────────────────────────────────────────────────
def plano_ranlp():
    doc = A.novo_documento()
    capa(doc, "Plano do artigo para o RANLP 2027",
         "Tema 4 — o sentimento acrescenta poder preditivo? Um resultado nulo",
         "O artigo está escrito e vive em ARTIGO.docx, nesta pasta. "
         "Elaborado em 9 de dezembro de 2026.")

    A.secao(doc, "1", "Contexto do artigo")
    A.tabela_abnt(doc, "1", "Identificação do veículo",
        ["Campo", "Conteúdo"],
        [["Veículo", "RANLP 2027 — 16th International Conference on Recent "
          "Advances in Natural Language Processing"],
         ["Estrato Qualis", "A2"],
         ["Local e data", "Varna, Bulgária — 6 a 8 de setembro de 2027"],
         ["Periodicidade", "Bienal"],
         ["PRAZO, ciclo 1", "resumo 15/03/2027 · artigo 25/03/2027"],
         ["Notificação, ciclo 1", "1º de maio de 2027"],
         ["PRAZO, ciclo 2", "resumo 15/05 · artigo 25/05 · aviso 01/07/2027"],
         ["Tipo escolhido", "Regular paper — até 8 páginas"],
         ["Referências", "NÃO contam no limite de páginas"],
         ["Idioma", "Inglês"],
         ["Apresentação", "Ao menos um autor deve se inscrever e apresentar "
          "EM VARNA. Não há opção remota documentada"],
         ["Template", "A SER DIVULGADO no 2º call, esperado para dezembro "
          "de 2026 — acompanhar"]],
        fonte="ranlp.org/2027 e o 1º Call for Papers em PDF, consultados em "
              "09/12/2026")

    A.paragrafo(doc,
        "**Uma regra importante do ciclo:** artigo recusado no ciclo 1 **não "
        "pode** ser reenviado no ciclo 2. Isso torna a escolha do ciclo uma "
        "decisão real, e não apenas de calendário.")

    A.secao(doc, "1.1", "O que aprendemos lendo um artigo publicado no RANLP",
            nivel=2)
    A.paragrafo(doc,
        "A pedido do autor, li um artigo recente dos anais para aprender o "
        "estilo da casa: *Evaluating Large Language Models on Multiword "
        "Expressions in Multilingual and Code-Switched Contexts*, de "
        "Laureano De Leon, Abbas, Tayyar Madabushi e Lee, RANLP 2025, "
        "páginas 644–653. **Nosso artigo foi escrito seguindo esse "
        "esqueleto.**")

    A.tabela_abnt(doc, "2", "O que o artigo publicado mostra, e o que adotamos",
        ["Característica observada", "Como aplicamos"],
        [["Introdução com subseção explícita **1.1 Contributions**",
          "Adotado. Nosso artigo tem a mesma subseção, com três marcadores"],
         ["Related work curto, de um terço de página",
          "Adotado. Três parágrafos, sem exaustividade"],
         ["Datasets em seção própria, separada de Experimental Setup",
          "Adotado. Seções 3 e 4 separadas"],
         ["Results and Discussion fundidos, com subseção de análise de erro",
          "Adotado, com a subseção 5.4 dedicada às quatro tentativas que "
          "falharam"],
         ["**Limitations sem numeração**, depois da conclusão",
          "Adotado — é a convenção da ACL, que o RANLP segue"],
         ["Primeira pessoa do plural, usada com parcimônia "
          "(“we provide” 3×, “we show” 1× no artigo inteiro)",
          "Adotado. Evitamos “In this paper” e voz passiva pesada"],
         ["Resultado negativo no resumo, em linguagem direta "
          "(“fail to outperform the baselines”)",
          "Adotado — é o que nos autoriza a enunciar o nulo sem rodeios"],
         ["Cerca de 5.700 palavras em 10 páginas",
          "O nosso tem menos; cabe folgado nas 8 do regular paper"]],
        fonte="aclanthology.org/2025.ranlp-1.75, lido em 09/12/2026")

    A.secao(doc, "2", "A pesquisa")
    A.paragrafo(doc,
        f"**Objetivo.** Testar, sob condições que dificultem um resultado "
        f"positivo, se o sentimento extraído de divulgações obrigatórias "
        f"melhora a previsão da direção diária.")

    A.paragrafo(doc,
        f"**Método.** {len(PAP)} papéis, {PGX['papeis'][PAP[0]]['direcao']['n_teste']} "
        f"pregões de teste cada, corte cronológico 60/15/25, "
        f"{len(ARMS)} braços por papel. Linha de base: a classe majoritária "
        f"**do próprio papel**, não 50%. Correção de Bonferroni sobre os "
        f"{N_TESTES} testes (limiar {LIM:.6f}), mais McNemar pareado.")

    A.paragrafo(doc,
        f"**Achado.** {BRUTOS} dos {N_TESTES} testes passam no nível nominal "
        f"— cerca de três seriam esperados por acaso — e **{PASSAM} sobrevive "
        f"à correção**. O sentimento melhora {N_POS} de {len(DELTAS)} "
        f"comparações pareadas: uma moeda.")

    A.secao(doc, "3", "O que torna este artigo publicável")
    A.paragrafo(doc,
        "Resultado nulo não se publica sozinho. O que sustenta este é a "
        "combinação de três coisas, e a seção 5.4 é a mais importante:")
    A.lista(doc, [
        "**A linha de base é dura** — a classe majoritária do próprio papel, "
        "não 50%. É a escolha que mais frequentemente transforma um nulo em "
        "positivo quando feita de outro jeito.",
        "**A correção é declarada e conservadora.** O artigo diz "
        f"explicitamente que um trabalho reportando só o melhor dos "
        f"{N_TESTES} braços teria podido anunciar melhora sem dizer nada "
        "falso.",
        "**Quatro tentativas de salvar o efeito, todas reportadas.** É isto "
        "que separa um nulo crível de um experimento mal feito.",
    ])

    A.secao(doc, "4", "Checklist de submissão")
    checklist(doc, "3", "RANLP 2027", [
        "Artigo em inglês",
        "Até 8 páginas de conteúdo (regular paper); referências não contam",
        "TEMPLATE — aguardar o 2º call, esperado para dezembro de 2026",
        "PLATAFORMA DE SUBMISSÃO — idem, ainda não anunciada",
        "ANONIMATO — não consta nas páginas lidas; confirmar no 2º call",
        "Resumo submetido até 15/03/2027 e artigo até 25/03/2027",
        "DECIDIR o ciclo: recusado no ciclo 1 NÃO pode voltar no ciclo 2",
        "Lembrar que exige apresentação presencial em Varna",
        "Remover o aviso vermelho do topo do ARTIGO.docx",
    ])

    A.secao(doc, "5", "O que decidir")
    A.lista(doc, [
        "**Ciclo 1 ou ciclo 2?** O ciclo 1 notifica em 01/05 e o 2 em 01/07. "
        "Como não há reenvio, a escolha é definitiva.",
        "**Vale o custo da viagem a Varna?** Não há remoto documentado. Se "
        "a apresentação for impedimento, este artigo talvez deva ir para "
        "outro veículo.",
    ])

    doc.save(AQUI / "Artigo_RANLP2027" / "PLANO.docx")
    print("  [OK] Artigo_RANLP2027/PLANO.docx")


# ──────────────────────────────────────────────────────────────────────────────
def plano_armadilhas():
    doc = A.novo_documento()
    capa(doc, "Plano do position paper para o DATA 2027",
         "Tema 6 — quatro armadilhas de medição, e quanto cada uma custa",
         "O artigo está escrito e vive em ARTIGO.docx, nesta pasta. É o "
         "SEGUNDO trabalho enviado ao DATA: o outro, sobre heterogeneidade, "
         "está em Artigo_DATA2027 e vai pela trilha regular, com prazo "
         "diferente. Elaborado em 9 de dezembro de 2026.")

    A.secao(doc, "1", "Contexto do artigo")
    A.tabela_abnt(doc, "1", "Identificação do veículo",
        ["Campo", "Conteúdo"],
        [["Veículo", "DATA 2027 — 16th International Conference on Data "
          "Science, Technology and Applications"],
         ["Estrato Qualis", "A1"],
         ["Trilha", "POSITION PAPER — 2ª fase"],
         ["PRAZO", "25 de março de 2027"],
         ["Notificação", "17 de maio de 2027"],
         ["Limite", "8 páginas no camera-ready (FAQ do DATA)"],
         ["Local e data", "Roma, Itália — 19 a 21 de julho de 2027"],
         ["Publicação", "SCITEPRESS, indexado em SCOPUS e DBLP"],
         ["Idioma", "Inglês"]],
        fonte="data.scitevents.org/FAQ.aspx e ImportantDates.aspx, "
              "consultados em 09/12/2026")

    A.secao(doc, "1.1", "Por que position paper, e não artigo regular",
            nivel=2)
    A.paragrafo(doc,
        "A trilha de position paper existe para um argumento metodológico "
        "que não é um experimento novo, e é exatamente isso que temos. "
        "Esticar as quatro armadilhas num artigo regular de doze páginas "
        "diluiria o argumento, que é curto e afiado. **E há uma vantagem "
        "prática:** o prazo da 2ª fase é 25/03, não 16/02, o que evita "
        "disputar atenção com o outro artigo que vai ao mesmo evento.")

    A.paragrafo(doc,
        "**Dois artigos no mesmo evento é aceitável** — são trilhas, prazos "
        "e gêneros diferentes. Mas convém que os orientadores saibam, e que "
        "a decisão seja consciente.")

    A.secao(doc, "2", "A pesquisa")
    A.paragrafo(doc,
        f"**Objetivo.** Quantificar o custo de quatro decisões de medição "
        f"que parecem técnicas e mudam a conclusão publicada.")

    A.paragrafo(doc,
        f"**Método.** As quatro são demonstradas sobre a MESMA base — "
        f"{A1['n_eventos']:,} eventos e {A1['n_controle']:,} pregões de "
        f"controle — comparando o número ingênuo com o corrigido. Todas as "
        f"quatro foram efetivamente cometidas e corrigidas no curso da "
        f"pesquisa.".replace(",", "."))

    A.tabela_abnt(doc, "2", "As quatro armadilhas e o custo de cada uma",
        ["Armadilha", "Ingênuo", "Corrigido", "Fator"],
        [["1. O piso da razão não é 1,00",
          f"+{A1['concreto']['oscilacao_dia']['bruto_pct']:.1f}%",
          f"+{A1['vol']['exc']:.1f}%",
          f"{A1['concreto']['oscilacao_dia']['bruto_pct'] / A1['vol']['exc']:.1f}×"],
         ["2. A regra degenera em constante", "47,8% de acerto",
          "53,8% de acerto", "abaixo da majoritária"],
         ["3. Composição da amostra",
          f"+{A1['concreto']['volume']['bruto_pct']:.1f}%",
          f"+{A1['qtd']['exc']:.1f}%",
          f"{A1['concreto']['volume']['bruto_pct'] / A1['qtd']['exc']:.1f}×"],
         ["4. Eventos agrupados", "28,8% dos eventos", "—",
          "impede atribuição"]],
        fonte="CVM/dados/numeros_artigo1.json")

    A.secao(doc, "3", "O que torna este artigo publicável")
    A.paragrafo(doc,
        "**Apontar armadilhas é trivial e já foi feito.** O que torna a nota "
        "publicável é medir cada desvio sobre uma mesma base real, e "
        "declarar que os erros foram nossos. Um autor que reporta o número "
        "errado ao lado do certo é mais crível que um que reporta só o "
        "certo — porque o leitor vê o que estava em jogo.")

    A.secao(doc, "4", "Checklist de submissão")
    checklist(doc, "3", "DATA 2027 (position paper)", [
        "Artigo em inglês",
        "Template SCITEPRESS; 8 páginas no camera-ready",
        "Submetido até 25/03/2027",
        "Conferir se a trilha de position paper exige anonimato",
        "Avisar os orientadores que são DOIS artigos ao mesmo evento",
        "A Figura 1 tem forma ILUSTRATIVA — a seção de limitações já declara "
        "isso; conferir que a legenda também diz",
        "Remover o aviso vermelho do topo do ARTIGO.docx",
    ])

    doc.save(AQUI / "Artigo_DATA2027_Armadilhas" / "PLANO.docx")
    print("  [OK] Artigo_DATA2027_Armadilhas/PLANO.docx")


# ──────────────────────────────────────────────────────────────────────────────
def plano_icdm():
    doc = A.novo_documento()
    capa(doc, "Plano do artigo para o ICDM 2027",
         "Tema 7 — reancorar vale mais que trocar de modelo",
         "O artigo está escrito e vive em ARTIGO.docx, nesta pasta. "
         "ATENÇÃO: os requisitos do ICDM não puderam ser confirmados. "
         "Elaborado em 9 de dezembro de 2026.")

    A.secao(doc, "1", "Contexto, e uma ressalva que vem primeiro")

    A.paragrafo(doc,
        "**O site do ICDM não respondeu.** Em 9 de dezembro de 2026 o "
        "endereço falhou por erro de DNS, e **o limite de páginas, o "
        "template e a política de anonimato NÃO foram verificados na "
        "fonte**. O artigo foi escrito num tamanho que serve tanto ao ICDM "
        "quanto à alternativa, mas **nada aqui substitui a conferência no "
        "site oficial antes de escrever mais.**")

    A.tabela_abnt(doc, "1", "Identificação do veículo e o que falta confirmar",
        ["Campo", "Conteúdo", "Verificado?"],
        [["Veículo", "ICDM 2027 — IEEE International Conference on Data "
          "Mining", "sim"],
         ["Estrato Qualis", "A1", "sim — Anexo B do Qualis Eventos 2025"],
         ["Local e data", "Brisbane, Austrália — 15 a 18/11/2027",
          "sim, por fonte secundária"],
         ["PRAZO", "6 de junho de 2027", "sim, por fonte secundária"],
         ["Notificação", "16 de agosto de 2027", "sim, por fonte secundária"],
         ["Limite de páginas", "não obtido", "NÃO"],
         ["Template", "presumivelmente IEEE, não confirmado", "NÃO"],
         ["Anonimato", "não obtido", "NÃO"],
         ["Apresentação", "política IEEE: no-show é removido do Xplore",
          "por analogia, não confirmado para o ICDM"]],
        fonte="Tentativa de leitura em 09/12/2026; o site não respondeu")

    A.paragrafo(doc,
        "**Alternativa já identificada:** o **ICTAI 2027** (IEEE "
        "International Conference on Tools with Artificial Intelligence), "
        "estrato A2, com prazo em 22/07/2027. O artigo cabe nos dois, e a "
        "escolha pode esperar a confirmação dos requisitos.")

    A.paragrafo(doc,
        "**Um conselho de calibragem.** O ICDM é A1 no Qualis e é "
        "genuinamente seletivo — bem mais que o DATA, que também é A1 na "
        "lista da CAPES. Para um primeiro artigo internacional, o ICTAI é "
        "aposta mais realista. Vale conversar com os orientadores sobre "
        "isso antes de decidir.")

    A.secao(doc, "2", "A pesquisa")
    A.paragrafo(doc,
        "**Objetivo.** Separar dois fatores que as comparações entre modelo "
        "de domínio e biblioteca de propósito geral costumam confundir: a "
        "capacidade do modelo e a frequência com que ele se reancora nas "
        "observações recentes.")

    A.paragrafo(doc,
        f"**Método.** Três braços sobre {len(PAP)} papéis e "
        f"{PGX['papeis'][PAP[0]]['volatilidade']['n_teste']} pregões de "
        f"teste: o preditor trivial com reancoragem diária; o MESMO "
        f"preditor trivial restrito ao calendário de 21 pregões da "
        f"biblioteca; e a biblioteca. Os braços 1 e 2 diferem só no "
        f"calendário; os braços 2 e 3, só no modelo. **É isso que "
        f"identifica a decomposição.**")

    A.tabela_abnt(doc, "2", "O achado, em dois números por alvo",
        ["Alvo", "Custo da reancoragem", "Custo do modelo", "Qual pesa mais"],
        [["Preço", f"×{MP[1] / MP[0]:.1f}", f"×{MP[2] / MP[1]:.1f}",
          "a reancoragem"],
         ["Volatilidade", f"×{MV[1] / MV[0]:.1f}", f"×{MV[2] / MV[1]:.1f}",
          "a reancoragem"]],
        fonte="CVM/dados/prophet_vs_garch_svm_xgboost.json")

    A.paragrafo(doc,
        "**E a ordenação vale para os dez papéis, um a um** — não é efeito "
        "de um ativo. É o que a Figura 2 mostra.")

    A.secao(doc, "3", "O que torna este artigo publicável")
    A.paragrafo(doc,
        "A contribuição não é dizer que a biblioteca vai mal em série "
        "financeira — isso já foi reportado. É mostrar que **a atribuição "
        "estava errada**: a maior parte do desvio apareceria mesmo com um "
        "modelo sem parâmetro algum, desde que rodado no mesmo calendário. "
        "O braço de controle custa nada para computar e deveria constar de "
        "qualquer comparação desse tipo.")

    A.paragrafo(doc,
        "**E o viés tem sinal.** O modelo de domínio é quase sempre o que "
        "reancora mais, porque é assim que ele é especificado. Comparações "
        "sem o controle tendem portanto a superestimar o modelo de domínio "
        "de forma sistemática, não aleatória.")

    A.secao(doc, "4", "Checklist de submissão")
    checklist(doc, "3", "ICDM 2027 (ou ICTAI)", [
        "CONFIRMAR o site oficial, que não respondeu em 09/12/2026",
        "CONFIRMAR limite de páginas, template e anonimato",
        "DECIDIR entre ICDM (A1, 06/06) e ICTAI (A2, 22/07)",
        "Artigo em inglês",
        "Conferir a política de no-show do veículo escolhido",
        "Remover o aviso vermelho do topo do ARTIGO.docx",
    ])

    doc.save(AQUI / "Artigo_ICDM2027" / "PLANO.docx")
    print("  [OK] Artigo_ICDM2027/PLANO.docx")


if __name__ == "__main__":
    plano_ranlp()
    plano_armadilhas()
    plano_icdm()
