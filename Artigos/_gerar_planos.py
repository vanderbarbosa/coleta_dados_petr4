# -*- coding: utf-8 -*-
# ==============================================================================
#   PLANOS DOS ARTIGOS DO ICEIS 2027 E DO DATA 2027
#
#   Mesma estrutura do plano do WASSA: contexto, título, resumo estruturado
#   com palavras-chave, outline, figuras e tabelas, referências e checklist.
#   Um gerador para os dois, porque a estrutura é a mesma e o que muda é o
#   conteúdo — repetir o esqueleto duas vezes convidaria a divergência.
#
#   Nenhuma referência inventada: todas conferidas contra o references.bib.
#   Nenhuma data suposta: as do ICEIS vêm de iceis.scitevents.org e as do
#   DATA de data.scitevents.org, consultados em 09/12/2026.
# ==============================================================================
import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
sys.path.insert(0, str(RAIZ / "src" / "comum"))
import abnt_docx as A  # noqa: E402

D = RAIZ / "CVM" / "dados"
A1 = json.loads((D / "numeros_artigo1.json").read_text(encoding="utf-8"))
EPP = json.loads((D / "estudo_evento_por_papel.json").read_text(encoding="utf-8"))

LIM = EPP["bonferroni"]["limiar"]
SIG = [t for t in EPP["papeis"] if EPP["papeis"][t]["magnitude"]["p"] < LIM]
CONC = {t: EPP["papeis"][t]["magnitude"]["p99"]
           / EPP["papeis"][t]["magnitude"]["mediana"] for t in EPP["papeis"]}
N_EV = sum(EPP["papeis"][t]["n_eventos"] for t in EPP["papeis"])
DEC = A1["horario"]["teste_decisivo"]

REFS_COMUNS = [
    ["fama_efficient_1970", "Fama, E. F. Efficient capital markets: a review "
     "of theory and empirical work. The Journal of Finance, v. 25, n. 2, "
     "p. 383–417, 1970.", "[a preencher]"],
    ["brown_using_1985", "Brown, S. J.; Warner, J. B. Using daily stock "
     "returns: the case of event studies. Journal of Financial Economics, "
     "v. 14, n. 1, p. 3–31, 1985.", "[a preencher]"],
    ["parkinson_extreme_1980", "Parkinson, M. The extreme value method for "
     "estimating the variance of the rate of return. The Journal of "
     "Business, v. 53, n. 1, p. 61–65, 1980.", "[a preencher]"],
    ["milgrom_information_1982", "Milgrom, P.; Stokey, N. Information, trade "
     "and common knowledge. Journal of Economic Theory, v. 26, n. 1, "
     "p. 17–27, 1982.", "[a preencher]"],
]


def capa(doc, titulo, sub, desc):
    A.capa(doc, titulo=titulo, subtitulo=sub,
           autor="Vanderlei Barbosa da Silva",
           orientador="Orientador: Prof. Dr. Julio Cesar Nievola\n"
                      "Coorientador: Prof. Dr. Emerson Cabrera Paraiso",
           instituicao="PUCPR — Programa de Pós-Graduação em Informática "
                       "(PPGIa)",
           descricao=desc)


def bloco_refs(doc, num, extras):
    A.tabela_abnt(doc, num, "Referências nucleares, conferidas contra o .bib",
        ["Chave no .bib", "Referência", "DOI / URL"],
        [[c, r, d] for c, r, d in extras + REFS_COMUNS],
        fonte="Exame_qualificacao/PesquisaMestrado_Qualificacao/references.bib")
    A.paragrafo(doc,
        "Os DOIs marcados **[a preencher]** não estão registrados no "
        "`references.bib` e precisam ser buscados na página do editor antes "
        "da submissão. Nenhum foi suposto.")


def checklist(doc, num, veiculo, itens):
    A.tabela_abnt(doc, num, f"Conferir antes de submeter ao {veiculo}",
        ["", "Item"], [["☐", i] for i in itens],
        fonte=f"Páginas oficiais do {veiculo}, consultadas em 09/12/2026")


# ──────────────────────────────────────────────────────────────────────────────
def plano_iceis():
    doc = A.novo_documento()
    capa(doc, "Plano do artigo para o ICEIS 2027",
         "Tema 1 — a hora oficial de entrega e a atribuição do pregão de "
         "reação",
         "Documento de planejamento. O artigo está escrito e vive em "
         "ARTIGO.docx, nesta mesma pasta. Elaborado em 9 de dezembro de 2026.")

    A.secao(doc, "1", "Contexto do artigo")
    A.tabela_abnt(doc, "1", "Identificação do veículo",
        ["Campo", "Conteúdo"],
        [["Veículo", "ICEIS 2027 — 29th International Conference on "
          "Enterprise Information Systems"],
         ["Estrato Qualis", "A3 (Qualis Eventos 2025, Computação)"],
         ["Local e data", "Roma, Itália — 20 a 22 de abril de 2027"],
         ["Organizadora", "INSTICC"],
         ["PRAZO (2ª fase)", "21 de dezembro de 2026"],
         ["Notificação", "15 de fevereiro de 2027 — ANTES da defesa"],
         ["Versão final e inscrição", "1º de março de 2027"],
         ["Idioma", "Inglês"],
         ["Apresentação", "Presencial; remoto em caráter excepcional, "
          "A CONFIRMAR com a organização"],
         ["Diretrizes", "iceis.scitevents.org"]],
        fonte="iceis.scitevents.org/ImportantDates.aspx, consultado em "
              "09/12/2026")

    A.paragrafo(doc,
        "**Dois alertas de prazo.** A 1ª fase expirou em 1º de dezembro; o "
        "que resta é a 2ª, que aceita regular e position paper. E o aceite "
        "sozinho não fecha a publicação: **câmera-ready e inscrição paga até "
        "1º de março**.")

    A.secao(doc, "1.1", "Por que este tema para este veículo", nivel=2)
    A.paragrafo(doc,
        "O ICEIS é de sistemas de informação empresariais, e o artigo é "
        "exatamente isso: trata de um sistema de informação público — o de "
        "entrega de documentos do regulador —, da diferença entre o que ele "
        "guarda e o que publica, e de um procedimento para recuperar o campo "
        "que falta. **A contribuição é de infraestrutura de pesquisa, não de "
        "finanças**, e é assim que o texto a enquadra.")

    A.paragrafo(doc,
        "**O pedido do orientador de 25/11/2026 foi respeitado:** a "
        "contribuição de método ficou, a promessa de produto saiu. O artigo "
        "não anuncia base de dados nem serviço; descreve o procedimento e o "
        "que ele corrige.")

    A.secao(doc, "2", "A pesquisa, em três parágrafos")
    A.paragrafo(doc,
        "**Objetivo.** Mostrar que o registro público, que traz a data e "
        "omite a hora, não identifica o pregão que reagiu ao comunicado; "
        "recuperar a hora oficial do próprio sistema do regulador; e validar "
        "a recuperação contra uma previsão registrada antes do teste.")

    A.paragrafo(doc,
        f"**Método.** O comprovante de entrega de cada documento traz data e "
        f"hora ao segundo e continua acessível pela consulta pública. O "
        f"procedimento recupera, decodifica e lê esse comprovante, obtendo a "
        f"hora para {A1['n_com_hora']:,} de {A1['n_docs_cvm']:,} documentos "
        f"({100 * A1['n_com_hora'] / A1['n_docs_cvm']:.2f}%). A validação "
        f"compara a volatilidade do próprio pregão e a do seguinte, "
        f"separando por janela de divulgação.".replace(",", "."))

    A.paragrafo(doc,
        f"**Achado.** A previsão se confirma: quem divulga antes da abertura "
        f"move D0; quem divulga após o fechamento move D+1. A diferença "
        f"entre os dois grupos é de {DEC['dif']:.4f} "
        f"(t = {DEC['t']:.3f}, p = {DEC['p']:.2e}). **Uma hora inventada não "
        f"produziria esse padrão.**")

    A.secao(doc, "3", "Título e palavras-chave")
    A.tabela_abnt(doc, "2", "Título",
        ["", "Texto"],
        [["Inglês — é o do artigo",
          "Recovering Official Filing Timestamps to Resolve Event-Day "
          "Ambiguity in Mandatory Disclosure Studies"],
         ["Português — para a dissertação",
          "Recuperação da hora oficial de entrega para resolver a "
          "ambiguidade do pregão de reação em estudos de divulgação "
          "obrigatória"]],
        fonte="Elaborado pelo autor (2026)")

    A.paragrafo(doc,
        "**Palavras-chave:** Event Study · Regulatory Open Data · Data "
        "Quality · Temporal Attribution · Corporate Disclosure · Information "
        "Systems Research Methods.")

    A.secao(doc, "4", "Estrutura do artigo")
    A.tabela_abnt(doc, "3", "Seções, e o que cada uma carrega",
        ["Seção", "Conteúdo"],
        [["1 Introduction", "O defeito do registro só com data e o que ele "
          "custa; as três contribuições"],
         ["2 Related Work", "Estudo de evento (Fama, Brown e Warner, "
          "MacKinlay), o estimador de Parkinson, a razão teórica do nulo "
          "direcional (Milgrom e Stokey; Fama), e a lacuna em SI"],
         ["3 The ambiguity", "Figura 1 — quando as empresas divulgam"],
         ["4 Recovering the timestamp", "Fonte, procedimento, cobertura; e o "
          "atalho rejeitado"],
         ["5 Validation", "Figura 2 — a previsão registrada e o teste "
          "decisivo. É o coração do artigo"],
         ["6 What the corrected attribution shows", "O piso de controle, a "
          "Tabela 1, a diferença entre categorias (Figura 3) e a "
          "concentração"],
         ["7 Discussion", "As três lições generalizáveis"],
         ["8 Conclusion", "Três parágrafos"],
         ["Limitations", "Causalidade, agrupamento, conteúdo não lido, um "
          "só regulador"]],
        fonte="Elaborado pelo autor (2026)")

    A.secao(doc, "5", "Figuras e tabela")
    A.tabela_abnt(doc, "4", "O que cada peça prova",
        ["Peça", "Conteúdo", "O que demonstra"],
        [["Figura 1", "Quando divulgam: antes da abertura, durante o pregão, "
          "após o fechamento",
          f"Que {A1['quando']['depois']:.1f}% divulgam após o fechamento — "
          f"justamente o caso que a data sozinha erra"],
         ["Figura 2", "Volatilidade de D0 e de D+1 por janela de divulgação",
          "A VALIDAÇÃO. A ordem se inverte exatamente onde a previsão dizia"],
         ["Tabela 1", "Efeito contra o piso de controle",
          f"+{A1['vol']['exc']:.1f}% em volatilidade, "
          f"+{A1['qtd']['exc']:.1f}% em volume, nada em direção"],
         ["Figura 3", "Excesso por categoria de documento",
          "Que a distinção regulatória carrega informação"]],
        fonte="Elaborado pelo autor (2026)")

    A.secao(doc, "6", "Referências")
    bloco_refs(doc, "5", [
        ["mackinlay_event_1997", "MacKinlay, A. C. Event studies in economics "
         "and finance. Journal of Economic Literature, v. 35, n. 1, "
         "p. 13–39, 1997.", "[a preencher]"],
        ["fama_adjustment_1969", "Fama, E. F.; Fisher, L.; Jensen, M. C.; "
         "Roll, R. The adjustment of stock prices to new information. "
         "International Economic Review, v. 10, n. 1, p. 1–21, 1969.",
         "[a preencher]"],
        ["loughran_when_2011", "Loughran, T.; McDonald, B. When is a "
         "liability not a liability? The Journal of Finance, v. 66, n. 1, "
         "p. 35–65, 2011.", "[a preencher]"],
        ["kearney_textual_2014", "Kearney, C.; Liu, S. Textual sentiment in "
         "finance: a survey. International Review of Financial Analysis, "
         "v. 33, p. 171–185, 2014.", "[a preencher]"],
    ])

    A.secao(doc, "7", "Checklist de submissão")
    checklist(doc, "6", "ICEIS 2027", [
        "Artigo em inglês",
        "Template SCITEPRESS do ICEIS aplicado",
        "LIMITE DE PÁGINAS DA 2ª FASE CONFERIDO — não consta nas páginas que "
        "consultei; verificar antes de escrever mais",
        "Decidir entre regular paper e position paper — a 2ª fase aceita os "
        "dois, e o limite difere",
        "Submetido até 21/12/2026",
        "Perguntar à organização se aceita apresentação remota — resposta "
        "necessária ANTES de 21/12",
        "Reservar o custo de inscrição: câmera-ready e pagamento até 01/03/2027",
        "Remover o aviso vermelho do topo do ARTIGO.docx",
    ])

    A.secao(doc, "8", "O que decidir")
    A.lista(doc, [
        "**Regular ou position paper?** Muda o limite de páginas e o peso do "
        "aceite.",
        "**Vale correr pelos 12 dias?** O texto está escrito, mas o prazo é "
        "o mais curto dos três artigos.",
        "**A apresentação remota é condição?** Se for, a resposta da "
        "organização precisa chegar antes do prazo.",
    ])

    doc.save(AQUI / "Artigo_ICEIS2027" / "PLANO.docx")
    print("  [OK] Artigo_ICEIS2027/PLANO.docx")


# ──────────────────────────────────────────────────────────────────────────────
def plano_data():
    doc = A.novo_documento()
    capa(doc, "Plano do artigo para o DATA 2027",
         "Tema 2 — magnitude sem direção: heterogeneidade entre os maiores "
         "papéis do Ibovespa",
         "Documento de planejamento. O artigo está escrito e vive em "
         "ARTIGO.docx, nesta mesma pasta. É o tema pedido pelos "
         "orientadores. Elaborado em 9 de dezembro de 2026.")

    A.secao(doc, "1", "Contexto do artigo")
    A.tabela_abnt(doc, "1", "Identificação do veículo",
        ["Campo", "Conteúdo"],
        [["Veículo", "DATA 2027 — 16th International Conference on Data "
          "Science, Technology and Applications"],
         ["Estrato Qualis", "A1 — o mais alto a que temos acesso neste ciclo"],
         ["Local e data", "Roma, Itália — 19 a 21 de julho de 2027"],
         ["Organizadora", "INSTICC — a mesma do ICEIS"],
         ["PRAZO (regular, 1ª fase)", "16 de fevereiro de 2027"],
         ["Notificação", "9 de abril de 2027 — DEPOIS da defesa"],
         ["2ª fase (position)", "25/03/2027, com notificação em 17/05/2027"],
         ["Idioma", "Inglês"],
         ["Apresentação", "Presencial; remoto a confirmar, como no ICEIS"],
         ["Diretrizes", "data.scitevents.org"]],
        fonte="data.scitevents.org/ImportantDates.aspx, consultado em "
              "09/12/2026")

    A.paragrafo(doc,
        "**Seja explícito com os orientadores sobre o calendário.** Este "
        "artigo **não serve para o requisito do título**: a notificação cai "
        "em 9 de abril, depois da defesa de março. Ele vai para o DATA "
        "porque é o veículo de estrato mais alto disponível, e porque o tema "
        "merece. O requisito do título depende do WASSA e, se houver corrida, "
        "do ICEIS.")

    A.secao(doc, "1.1", "Por que este tema para este veículo", nivel=2)
    A.paragrafo(doc,
        "O DATA é de ciência de dados e aplicações, e o artigo é um estudo "
        "de decomposição com correção para comparações múltiplas — um "
        "problema de análise de dados antes de ser um problema de finanças. "
        "A contribuição metodológica (não reportar média agregada sem "
        "dispersão; corrigir quando se decompõe) é transportável para "
        "qualquer domínio com subgrupos, que é o público do DATA.")

    A.secao(doc, "2", "A pesquisa, em três parágrafos")
    A.paragrafo(doc,
        "**Objetivo.** Verificar se o efeito agregado da divulgação "
        "obrigatória descreve cada emissor individualmente, ou se a média "
        "esconde heterogeneidade suficiente para não representar ninguém.")

    A.paragrafo(doc,
        f"**Método.** Decomposição de um único estudo de evento em "
        f"{len(EPP['papeis'])} papéis com pelo menos "
        f"{EPP['min_eventos']} fatos relevantes cada, somando "
        f"{N_EV} eventos, janela {EPP['janela']}. Dois canais medidos "
        f"separadamente — magnitude e direção — e correção de Bonferroni "
        f"sobre os {EPP['bonferroni']['n_testes']} testes "
        f"(limiar {LIM:.6f}). **Nada foi reestimado:** a reagregação "
        f"reproduz o valor publicado, {EPP['conferencia_agregado']['razao_media_fr']:.4f} "
        f"contra {EPP['conferencia_agregado']['valor_publicado']:.4f}.")

    A.paragrafo(doc,
        f"**Achado.** Magnitude significativa em {len(SIG)} de "
        f"{len(EPP['papeis'])} papéis; **direção em nenhum**. E, dentro de "
        f"cada papel, o efeito é concentrado: a razão entre o percentil 99 e "
        f"a mediana chega a {max(CONC.values()):.2f}.")

    A.secao(doc, "3", "Título e palavras-chave")
    A.tabela_abnt(doc, "2", "Título",
        ["", "Texto"],
        [["Inglês — é o do artigo",
          "Magnitude Without Direction: Heterogeneous Market Reaction to "
          "Mandatory Disclosures Across Major Brazilian Stocks"],
         ["Português — para a dissertação",
          "Magnitude sem direção: heterogeneidade da reação a fatos "
          "relevantes entre os maiores papéis do Ibovespa"]],
        fonte="Elaborado pelo autor (2026)")

    A.paragrafo(doc,
        "**Palavras-chave:** Event Study · Market Microstructure · Multiple "
        "Comparisons · Heterogeneity · Corporate Disclosure · Heavy-Tailed "
        "Distributions.")

    A.secao(doc, "4", "Estrutura do artigo")
    A.tabela_abnt(doc, "3", "Seções, e o que cada uma carrega",
        ["Seção", "Conteúdo"],
        [["1 Introduction", "A média agregada descreve alguém? As três "
          "contribuições"],
         ["2 Related Work", "O estudo de evento e seu hábito de reportar "
          "média; Fama (1998) sobre fragilidade metodológica; Parkinson; "
          "Engle e Corsi sobre cauda pesada; Milgrom e Stokey"],
         ["3 Data and Method", "Escopo declarado, a conferência de que nada "
          "foi reestimado, os dois canais, a correção de Bonferroni"],
         ["4 Results", "Figura 1 e Tabela 1 (magnitude), Figura 2 (o ponto "
          "do artigo), Figura 3 (concentração)"],
         ["5 Discussion", "As três consequências para como se reporta "
          "estudo de evento"],
         ["6 Conclusion", "Um parágrafo"],
         ["Limitations", "Nove papéis, Bonferroni conservador, "
          "observacional, um só mercado"]],
        fonte="Elaborado pelo autor (2026)")

    A.secao(doc, "5", "Figuras e tabela")
    A.tabela_abnt(doc, "4", "O que cada peça prova",
        ["Peça", "Conteúdo", "O que demonstra"],
        [["Figura 1", "Razão média por papel, com o limiar de Bonferroni",
          f"Que {len(SIG)} de {len(EPP['papeis'])} passam, e que a dispersão "
          f"é larga"],
         ["Tabela 1", "Magnitude e direção por papel, com escopo declarado",
          "Os dois canais lado a lado, com a PETR4 em negrito"],
         ["Figura 2", "Magnitude contra direção, num gráfico de dispersão",
          "O PONTO DO ARTIGO: todos acima de 1,0 em magnitude, espalhados em "
          "torno de zero na direção"],
         ["Figura 3", "Concentração — percentil 99 dividido pela mediana",
          "Que o efeito é carregado por uma minoria de eventos"]],
        fonte="Elaborado pelo autor (2026)")

    A.secao(doc, "5.1", "Duas regras do projeto aplicadas aqui", nivel=2)
    A.paragrafo(doc,
        "**Escopo em toda tabela.** A legenda da Tabela 1 e a da Figura 3 "
        "declaram papéis, número de eventos e janela, como manda o "
        "`CLAUDE.md`.")

    A.paragrafo(doc,
        f"**Destaque da PETR4, com as três condições.** A PETR4 aparece em "
        f"negrito na Tabela 1, junto dos adversários e com a margem à "
        f"vista. E a terceira condição está satisfeita de modo incômodo e "
        f"honesto: **o destaque NÃO melhora o resultado**. A PETR4 não "
        f"lidera o percentil 99 — quem lidera é a BBDC4, com "
        f"{EPP['papeis']['BBDC4']['magnitude']['p99']:.2f} contra "
        f"{EPP['papeis']['PETR4']['magnitude']['p99']:.2f}. O que a PETR4 "
        f"lidera é a razão p99 ÷ mediana, com {CONC['PETR4']:.2f}. **O "
        f"artigo diz isso em voz alta**, na seção 4.3.")

    A.secao(doc, "6", "Referências")
    bloco_refs(doc, "5", [
        ["mackinlay_event_1997", "MacKinlay, A. C. Event studies in economics "
         "and finance. Journal of Economic Literature, v. 35, n. 1, "
         "p. 13–39, 1997.", "[a preencher]"],
        ["fama_adjustment_1969", "Fama, E. F.; Fisher, L.; Jensen, M. C.; "
         "Roll, R. The adjustment of stock prices to new information. "
         "International Economic Review, v. 10, n. 1, p. 1–21, 1969.",
         "[a preencher]"],
        ["fama_market_1998", "Fama, E. F. Market efficiency, long-term "
         "returns, and behavioral finance. Journal of Financial Economics, "
         "v. 49, n. 3, p. 283–306, 1998.", "[a preencher]"],
        ["engle_autoregressive_1982", "Engle, R. F. Autoregressive "
         "conditional heteroscedasticity. Econometrica, v. 50, n. 4, "
         "p. 987–1007, 1982.", "[a preencher]"],
        ["corsi_simple_2009", "Corsi, F. A simple approximate long-memory "
         "model of realized volatility. Journal of Financial Econometrics, "
         "v. 7, n. 2, p. 174–196, 2009.", "[a preencher]"],
    ])

    A.secao(doc, "7", "Checklist de submissão")
    checklist(doc, "6", "DATA 2027", [
        "Artigo em inglês",
        "Template SCITEPRESS do DATA aplicado",
        "Limite de páginas da trilha escolhida conferido",
        "Decidir entre 1ª fase (16/02, regular) e 2ª fase (25/03, position)",
        "PDF anonimizado, se a trilha exigir — confirmar",
        "Submetido até 16/02/2027",
        "Perguntar sobre apresentação remota — mesma organizadora do ICEIS, "
        "uma só pergunta serve para os dois",
        "Remover o aviso vermelho do topo do ARTIGO.docx",
        "DIZER AOS ORIENTADORES que este artigo notifica depois da defesa",
    ])

    A.secao(doc, "8", "O que decidir")
    A.lista(doc, [
        "**1ª ou 2ª fase?** A 1ª é regular paper e notifica em 09/04; a 2ª é "
        "position paper e notifica em 17/05. A 1ª tem mais peso.",
        "**Vale mirar mais alto?** O tema também caberia no ICDM (A1, "
        "prazo 06/06) ou no ECML PKDD. Com 69 dias de folga, dá para "
        "conversar antes de decidir.",
        "**Quem assina, e em que ordem.** Continua em aberto nos três "
        "artigos.",
    ])

    doc.save(AQUI / "Artigo_DATA2027" / "PLANO.docx")
    print("  [OK] Artigo_DATA2027/PLANO.docx")


if __name__ == "__main__":
    plano_iceis()
    plano_data()
