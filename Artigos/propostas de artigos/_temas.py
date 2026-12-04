# -*- coding: utf-8 -*-
# ==============================================================================
#   OS SETE TEMAS — conteudo das propostas.
#
#   Separado do gerador para que cada tema possa ser lido e corrigido sozinho.
#   Todos os numeros vem dos JSON do projeto; nenhuma referencia bibliografica
#   e criada aqui (as chaves passam por _art.cita, que valida contra o .bib).
# ==============================================================================
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "propostas_novembro2026"))

from _art import EPP, EV, PGX, A1, num, pval, JANELA_TESTE, N_TESTE  # noqa: E402

RAIZ = AQUI.parent.parent


def jl(c):
    return json.loads((RAIZ / c).read_text(encoding="utf-8"))


AUD = jl("Artigos/Artigo_2_Auditoria_do_Classificador/dados/resultado.json")
EXT = jl("CVM/dados/extremo_combinado.json")
FUNIL = jl("CVM/dados/funil_de_dados.json")

LIM = EPP["bonferroni"]["limiar"]
SIG = [t for t, v in EPP["papeis"].items() if v["magnitude"]["p"] < LIM]
P4 = EPP["papeis"]["PETR4"]
HOR = A1["horario"]
POS = next(v for k, v in HOR["grupos"].items() if "fechamento" in k)
ANT = next(v for k, v in HOR["grupos"].items() if "abertura" in k)
DEC = HOR["teste_decisivo"]
COL = FUNIL["etapas_da_coleta"]
VOL = A1["fr_vs_cm"]["volatilidade (sacolejo)"]
GIR = A1["fr_vs_cm"]["volume negociado"]

# os dois bracos comparados sao os que TEM o sentimento — e a mesma dupla que
# aparece no slide "Volatilidade: GARCH x Prophet" da apresentacao.
_har = [(t, v["volatilidade"]["arms"]["HAR + CVM"]["r2os_vs_ancorada"])
        for t, v in PGX["papeis"].items()]
_pro = [(t, v["volatilidade"]["arms"]["Prophet (volatilidade+CVM)"]["r2os_vs_ancorada"])
        for t, v in PGX["papeis"].items()]
HAR_MIN, HAR_MAX = min(_har, key=lambda x: x[1]), max(_har, key=lambda x: x[1])
PRO_MIN, PRO_MAX = min(_pro, key=lambda x: x[1]), max(_pro, key=lambda x: x[1])


def conc(v):
    return v["magnitude"]["p99"] / v["magnitude"]["mediana"]


ESC_CVM = (f"**Papéis:** {A1['n_papeis']} companhias da B3 (PETR4 incluída) · "
           f"{A1['periodo']} · divulgações da CVM.")
ESC_DEZ = (f"**Papéis:** os dez maiores do Ibovespa (PETR4 incluída) · "
           f"teste de {JANELA_TESTE} ({N_TESTE} pregões).")
ESC_PETR4 = "**Papel:** PETR4, e somente a PETR4."

CHECK = [
    "Título com menos de 15 palavras e sem sigla não explicada.",
    "Resumo dentro do limite de palavras do veículo.",
    "Palavras-chave conferidas contra o vocabulário do veículo.",
    "Todas as tabelas e figuras citadas no texto, em ordem.",
    "Toda tabela declara o escopo amostral: papéis, período e n.",
    "Todo número com medida de incerteza e tamanho de amostra.",
    "Referências no estilo do veículo, com DOI ou URL conferidos.",
    "Declaração de disponibilidade de dados e de código.",
    "Declaração de uso de ferramentas de IA, se exigida.",
    "Conflito de interesses e financiamento declarados.",
    "Autoria e ordem acordadas com os orientadores ANTES de submeter.",
    "Verificação de sobreposição com os demais artigos da série.",
]

JUST_COMUM = [
    "**Defasagem em t−1.** Nenhum atributo usa informação do próprio pregão "
    "previsto. Divulgação entregue às 17h ou depois conta para o pregão "
    "seguinte. Sem isso, o resultado é vazamento temporal, não previsão.",
    "**Corte cronológico, nunca aleatório.** Série temporal embaralhada "
    "permite que o modelo veja o futuro. O corte é 60 / 15 / 25, por "
    "truncamento.",
    "**A régua de comparação é declarada antes.** Para direção, a classe "
    "majoritária do próprio papel; para volatilidade, a previsão ingênua "
    "ancorada. Sem adversário declarado, qualquer número parece bom.",
]


TEMAS = [

    # =========================================================================
    {
        "arquivo": "01_HORA_OFICIAL_DA_CVM.docx",
        "titulo": "Tema 1 — A hora oficial de entrega e a atribuição do "
                  "pregão de reação",
        "subtitulo": "O artigo que já está escrito",
        "situacao": "**Situação: texto escrito, pendente de revisão e de "
                    "veículo.** É o único dos sete temas que já tem redação "
                    "feita. Os demais têm resultado medido e redação a fazer.",
        "idioma": "Português ou inglês — depende do veículo. [preencher]",
        "tipo": "Artigo original (empírico, com contribuição de método)",
        "base": "Divulgações obrigatórias da CVM com hora oficial de entrega",
        "escopo": ESC_CVM,
        "veiculos": [
            "**Periódico de finanças ou de mercado de capitais brasileiro** — "
            "o tema é de infraestrutura de dado do mercado nacional, e o "
            "público natural é o de finanças empíricas. [preencher]",
            "**Conferência de sistemas de informação ou de computação "
            "aplicada** — a contribuição de método (recuperação do recibo de "
            "entrega) cabe bem no formato de 8 a 12 páginas. [preencher]",
            "**Periódico internacional de finanças empíricas** — exige "
            "inglês e discussão comparada com outras jurisdições. "
            "[preencher]",
        ],
        "objetivo":
            "Demonstrar que a **hora oficial de entrega** de uma divulgação "
            "obrigatória determina a qual pregão a reação do preço deve ser "
            "atribuída, e que ignorá-la desloca sistematicamente o efeito "
            "medido para o dia errado.",
        "metodo": [
            f"Coleta de {num(COL['1_coletados']['total'], 0)} documentos do "
            f"portal de dados abertos da CVM, de {A1['n_papeis']} companhias, "
            f"período de {A1['periodo']}.",
            f"Recuperação da hora **oficial** de entrega a partir do recibo "
            f"do Protocolo de Entrega: "
            f"{num(COL['2_com_hora_oficial']['total'], 0)} documentos "
            f"({num(100 * COL['2_com_hora_oficial']['total'] / COL['1_coletados']['total'], 2)}% "
            f"da coleta).",
            "Estudo de evento com modelo de mercado: janela de estimação de "
            "−120 a −21 pregões, mínimo de 60 pregões, retorno anormal no "
            "entorno do evento.",
            f"Partição dos {num(HOR['n_total'], 0)} Fatos Relevantes com "
            "janela utilizável em três faixas de horário, e comparação da "
            "magnitude em D0 contra D+1 dentro de cada faixa.",
            "Teste decisivo em diferenças-em-diferenças: a dominância se "
            "inverte entre as faixas?",
        ],
        "achado":
            f"**A dominância do pregão de reação se inverte com o horário de "
            f"entrega.** Nas divulgações entregues antes da abertura "
            f"(n = {num(ANT['n'], 0)}), D0 domina D+1 "
            f"({num(ANT['D0'], 4)} contra {num(ANT['D1'], 4)}, "
            f"{pval(ANT['p_D0_vs_D1'])}). Nas entregues após o fechamento "
            f"(n = {num(POS['n'], 0)}), é D+1 que domina "
            f"({num(POS['D1'], 4)} contra {num(POS['D0'], 4)}, "
            f"{pval(POS['p_D0_vs_D1'])}). A diferença das diferenças é de "
            f"{num(DEC['dif'], 4)}, com t = {num(DEC['t'], 3)} e "
            f"{pval(DEC['p'])}. Sem a hora, parte do efeito é atribuída ao "
            f"pregão errado.",
        "justifica": [
            "**Por que o recibo de entrega, e não a data do documento.** A "
            "data informada no documento é a de referência do fato; a do "
            "recibo é a do ato de entrega. Só a segunda determina o que o "
            "mercado podia saber e quando.",
            "**Por que o modelo de mercado.** Separa o movimento do papel do "
            "movimento do índice. Sem isso, um dia de alta geral entra na "
            "medida como se fosse reação ao documento.",
            "**Por que três faixas e não duas.** A faixa intermediária "
            "(pregão aberto) é o controle: se a inversão fosse artefato, ela "
            "não se comportaria de forma intermediária.",
        ],
        "titulo_artigo":
            "A hora de entrega determina o pregão de reação: evidência de "
            f"{num(HOR['n_total'], 0)} fatos relevantes da CVM",
        "titulo_en":
            "Filing time determines the reaction day: evidence from Brazilian "
            "mandatory disclosures",
        "resumo": [
            ("Contexto",
             "Estudos de evento com divulgações obrigatórias costumam "
             "atribuir a reação ao dia da data do documento. No mercado "
             "brasileiro, a maior parte das divulgações é entregue após o "
             "fechamento do pregão."),
            ("Objetivo",
             "Verificar se a hora oficial de entrega altera a qual pregão a "
             "reação deve ser atribuída."),
            ("Método",
             f"Estudo de evento com modelo de mercado sobre "
             f"{num(A1['n_eventos'], 0)} divulgações de {A1['n_papeis']} "
             f"companhias, com a hora oficial obtida do recibo do Protocolo "
             f"de Entrega. Partição por faixa de horário e teste em "
             f"diferenças-em-diferenças."),
            ("Resultados",
             f"A dominância se inverte: D0 antes da abertura "
             f"({pval(ANT['p_D0_vs_D1'])}) e D+1 após o fechamento "
             f"({pval(POS['p_D0_vs_D1'])}); diferença de "
             f"{num(DEC['dif'], 4)}, {pval(DEC['p'])}."),
            ("Conclusão",
             "A hora de entrega é parte do desenho, não detalhe de coleta. "
             "Ignorá-la introduz erro sistemático de atribuição."),
        ],
        "palavras": "estudo de evento; divulgação obrigatória; CVM; "
                    "microestrutura de mercado; hora de entrega",
        "imrad": [
            ["1 · Introdução",
             "o problema da atribuição do pregão; por que o caso brasileiro "
             "é informativo", "a escrever — há rascunho"],
            ["2 · Trabalhos relacionados",
             "estudos de evento com divulgação obrigatória; tratamento do "
             "horário na literatura", "recorte da RSL — **existe**"],
            ["3 · Dados",
             "coleta na CVM; o recibo do Protocolo de Entrega; funil de "
             "exclusões", "**existe**"],
            ["4 · Método",
             "modelo de mercado; janelas; partição por horário; teste em "
             "diferenças", "**existe**"],
            ["5 · Resultados",
             "a tabela das três faixas e o teste decisivo", "**existe**"],
            ["6 · Discussão",
             "consequências para o desenho de estudos de evento no Brasil",
             "a escrever"],
            ["7 · Limitações e conclusão",
             "o recorte temporal; companhias cobertas", "a escrever"],
        ],
        "figuras": [
            ["1", "Funil da coleta: do total de documentos aos eventos "
                  "utilizáveis", "`CVM/dados/funil_de_dados.json`"],
            ["2", "Distribuição das entregas por faixa de horário",
             "`CVM/dados/numeros_artigo1.json` → `horario`"],
            ["3", "Magnitude em D0 e em D+1, por faixa de horário",
             "`numeros_artigo1.json` → `horario.grupos`"],
            ["4", "O teste decisivo em diferenças-em-diferenças",
             "`numeros_artigo1.json` → `horario.teste_decisivo`"],
            ["5", "Casos concretos de divulgação e reação",
             "`Artigo_1_O_Relogio_da_CVM/dados/casos_ilustrativos.csv`"],
        ],
        "refs": ("fama_efficient_1970", "gros-klusmann_when_2011",
                 "antweiler_is_2004", "tetlock_giving_2007",
                 "loughran_when_2011"),
        "checklist": CHECK,
        "situacao_itens": [
            ["Dado coletado e hora oficial recuperada", "**completo**"],
            ["Estudo de evento executado", "**completo**"],
            ["Figuras", "**6 figuras prontas**"],
            ["Redação", "**cerca de 3.600 palavras escritas**"],
            ["Veículo", "a definir"],
            ["Revisão final e submissão", "pendente"],
        ],
        "relacao":
            "Este é o tema de **método**; os temas 2, 3 e 6 usam o dado que "
            "ele produz. A sobreposição é de BASE, não de pergunta — mas "
            "precisa ser declarada em cada um dos outros artigos, com "
            "citação cruzada, para evitar autoplágio.",
        "alerta":
            "**Pendência registrada:** o orientador pediu, em 25/11/2026, que "
            "a apresentação deixasse de anunciar este artigo nos slides de "
            "contribuição. Antes de retomá-lo, convém esclarecer com ele o "
            "status pretendido do trabalho e a questão de coautoria do Prof. "
            "Emerson, já registrada na nota de novembro.",
    },

    # =========================================================================
    {
        "arquivo": "02_PETR4_EM_PERSPECTIVA_COMPARADA.docx",
        "titulo": "Tema 2 — A PETR4 é típica ou extrema?",
        "subtitulo": "O artigo pedido pelos orientadores",
        "situacao": "**Situação: resultado medido, redação a fazer.** Nenhum "
                    "experimento novo é necessário: o recorte por papel foi "
                    "obtido do arquivo de retornos anormais já existente, e "
                    "reproduz o agregado publicado com exatidão.",
        "idioma": "Português ou inglês. [preencher]",
        "tipo": "Artigo original (empírico, comparativo)",
        "base": "Estudo de evento desagregado por papel",
        "escopo": f"**Papéis:** os dez maiores do Ibovespa; {len(EPP['papeis'])} "
                  f"avaliáveis (mínimo de 30 Fatos Relevantes, fixado antes "
                  f"da apuração). ABEV3 excluída por ter apenas "
                  f"{EPP['nao_avaliaveis']['ABEV3']['n_eventos']} eventos.",
        "veiculos": [
            "**Periódico brasileiro de finanças ou de administração** — "
            "comparação entre ativos do Ibovespa tem público direto. "
            "[preencher]",
            "**Conferência de computação aplicada a finanças** — cabe no "
            "formato curto e dialoga com a comunidade de métodos. "
            "[preencher]",
            "**Periódico internacional de mercados emergentes** — exige "
            "inglês e enquadramento comparado. [preencher]",
        ],
        "objetivo":
            "Responder se o padrão observado na PETR4 — ausência de "
            "previsibilidade direcional acompanhada de elevação significativa "
            "de magnitude concentrada na cauda — se reproduz nos demais "
            "papéis de maior peso do Ibovespa, ou se a PETR4 é caso extremo.",
        "metodo": [
            "Recorte do estudo de evento já executado, por papel, sobre os "
            f"{num(EV['n_eventos'], 0)} eventos. Nada foi reestimado.",
            "Janela [0,+1], Fatos Relevantes, mínimo de 30 eventos por papel "
            "fixado antes da apuração.",
            f"Duas perguntas por papel (direção e magnitude), "
            f"{EPP['bonferroni']['n_testes']} testes na família, limiar de "
            f"Bonferroni de {num(LIM, 6)}.",
            "Decomposição por percentil: mediana, p75, p90, p95 e p99, para "
            "separar o evento típico do excepcional.",
        ],
        "achado":
            f"**A dissociação entre direção e magnitude é regra, e a "
            f"concentração na cauda é heterogênea.** Após Bonferroni, a "
            f"magnitude é significativa em {len(SIG)} dos "
            f"{len(EPP['papeis'])} papéis avaliáveis e a direção em "
            f"**nenhum**. Entre os papéis com magnitude significativa, a "
            f"PETR4 tem a **menor mediana** ({num(P4['magnitude']['mediana'], 3)}) "
            f"e a **maior razão p99/mediana** ({num(conc(P4), 2)}): o evento "
            f"típico move menos que um dia comum, e o efeito médio vem de uma "
            f"minoria de episódios.",
        "justifica": [
            "**Por que Bonferroni sobre a família inteira.** São duas "
            "perguntas por papel; avaliar cada uma a 5% produziria falsos "
            "achados por aritmética. O caso do ITSA4 é a demonstração.",
            "**Por que o mínimo de 30 eventos, fixado antes.** Critério "
            "declarado previamente não pode ser acusado de ter sido ajustado "
            "ao resultado.",
            "**Por que a razão p99/mediana, e não o p99 cru.** O que "
            "caracteriza a PETR4 não é a altura da cauda isolada — a BBDC4 "
            f"tem p99 maior ({num(EPP['papeis']['BBDC4']['magnitude']['p99'], 2)} "
            f"contra {num(P4['magnitude']['p99'], 2)}) — e sim a DISTÂNCIA "
            "entre o evento típico e o excepcional, que é o fenômeno que o "
            "artigo quer nomear.",
        ],
        "titulo_artigo":
            "Magnitude sem direção: heterogeneidade da reação a fatos "
            "relevantes entre os maiores papéis do Ibovespa",
        "titulo_en":
            "Magnitude without direction: heterogeneous reactions to "
            "mandatory disclosures across major Brazilian stocks",
        "resumo": [
            ("Contexto",
             "Estudos de evento costumam reportar o efeito médio de uma "
             "divulgação. A média esconde se o efeito é típico ou vem de "
             "poucos episódios."),
            ("Objetivo",
             "Verificar se a dissociação entre direção e magnitude observada "
             "na PETR4 se reproduz nos demais papéis de maior peso do "
             "índice, e como a concentração na cauda varia entre eles."),
            ("Método",
             f"Estudo de evento com modelo de mercado, janela [0,+1], "
             f"desagregado por papel; {EPP['bonferroni']['n_testes']} testes "
             f"com correção de Bonferroni; decomposição por percentil."),
            ("Resultados",
             f"Magnitude significativa em {len(SIG)} de "
             f"{len(EPP['papeis'])} papéis; direção em nenhum. A PETR4 reúne "
             f"a menor mediana ({num(P4['magnitude']['mediana'], 3)}) e a "
             f"maior razão p99/mediana ({num(conc(P4), 2)})."),
            ("Conclusão",
             "A divulgação informa o tamanho do movimento, não a sua "
             "direção — e a escolha do ativo muda materialmente o quanto "
             "esse efeito está concentrado."),
        ],
        "palavras": "estudo de evento; fato relevante; cauda da distribuição; "
                    "múltiplas comparações; Ibovespa",
        "imrad": [
            ["1 · Introdução",
             "a dissociação direção/magnitude; a lacuna da comparação papel "
             "a papel", "a escrever"],
            ["2 · Trabalhos relacionados",
             "recorte da RSL, com ênfase em estudos multiativo",
             "**existe**"],
            ["3 · Dados",
             "divulgações da CVM; critério de seleção dos papéis; funil",
             "**existe**"],
            ["4 · Método",
             "modelo de mercado; janelas; Bonferroni; percentis",
             "**existe**"],
            ["5 · Resultados",
             "tabela por papel; decomposição por percentil; o falso positivo "
             "do ITSA4", "**existe**"],
            ["6 · Discussão",
             "o que a heterogeneidade implica para a escolha do ativo em "
             "estudos de previsão", "a escrever"],
            ["7 · Limitações e conclusão",
             "potência desigual entre papéis; concentração setorial",
             "a escrever"],
        ],
        "figuras": [
            ["1", "Direção e magnitude por papel, com o limiar corrigido",
             "`CVM/dados/estudo_evento_por_papel.json`"],
            ["2", "Mediana, p99 e razão de concentração por papel",
             "mesma fonte"],
            ["3", "Distribuição da razão de magnitude: PETR4 contra os "
                  "demais", "mesma fonte"],
            ["4", "O falso positivo do ITSA4 antes e depois da correção",
             "mesma fonte → `ITSA4.direcao`"],
            ["5", "Peso no índice e número de eventos por papel",
             "`CVM/dados/comparativo_top10_acoes.json`"],
        ],
        "refs": ("fama_efficient_1970", "de_bondt_does_1985",
                 "fama_market_1998", "antweiler_is_2004",
                 "parkinson_extreme_1980"),
        "checklist": CHECK,
        "situacao_itens": [
            ["Recorte por papel executado e conferido contra o agregado",
             "**completo**"],
            ["Correção para múltiplas comparações", "**completo**"],
            ["Decomposição por percentil", "**completo**"],
            ["Seleção final dos papéis", "decisão dos orientadores"],
            ["Redação das seções 1, 6 e 7", "pendente"],
            ["Veículo", "a definir"],
        ],
        "relacao":
            "Compartilha a base com os temas 1 e 3. A pergunta é própria: "
            "nem o método de coleta (tema 1) nem a distinção legal entre "
            "tipos de documento (tema 3) respondem se o padrão varia entre "
            "papéis.",
        "alerta":
            "**Correção a aplicar antes de escrever.** A nota entregue aos "
            "orientadores em novembro afirma que a PETR4 tem o maior "
            "percentil 99 entre os papéis significativos. Está incorreto: o "
            f"maior é o da BBDC4 "
            f"({num(EPP['papeis']['BBDC4']['magnitude']['p99'], 2)} contra "
            f"{num(P4['magnitude']['p99'], 2)}). A tese se sustenta pela "
            "razão p99/mediana, em que a PETR4 lidera — mas a frase precisa "
            "ser corrigida.",
    },

    # =========================================================================
    {
        "arquivo": "03_FATO_RELEVANTE_E_COMUNICADO.docx",
        "titulo": "Tema 3 — A distinção legal entre Fato Relevante e "
                  "Comunicado ao Mercado tem conteúdo informacional?",
        "subtitulo": "A lei acerta ao chamar um de “relevante”?",
        "situacao": "**Situação: resultado medido, redação a fazer.** Há "
                    "rascunho avançado em "
                    "`propostas_novembro2026/B_FATO_RELEVANTE_VOLATILIDADE_E_VOLUME.docx`.",
        "idioma": "Português — o objeto é uma norma brasileira. [preencher]",
        "tipo": "Artigo original (empírico)",
        "base": "Divulgações da CVM entregues após o fechamento",
        "escopo": f"**Papéis:** {A1['n_papeis']} companhias da B3 (PETR4 "
                  f"incluída) · {num(A1['n_eventos'], 0)} divulgações "
                  f"entregues após o fechamento · {A1['periodo']}.",
        "veiculos": [
            "**Periódico brasileiro de finanças, contabilidade ou "
            "administração** — o objeto é a eficácia de uma norma da CVM. "
            "[preencher]",
            "**Periódico de direito e economia** — o enquadramento "
            "regulatório é central. [preencher]",
            "**Conferência de sistemas de informação** — se o foco for o "
            "pipeline de classificação legal do texto. [preencher]",
        ],
        "objetivo":
            "Testar se a presunção legal de relevância — a distinção que a "
            "Resolução CVM 44 faz entre Fato Relevante e Comunicado ao "
            "Mercado — corresponde a uma diferença mensurável na reação do "
            "preço e do volume.",
        "metodo": [
            "Rótulo de relevância tomado da própria norma, não atribuído "
            "pelos autores: é o tipo declarado do documento.",
            f"Medida M1 — razão do pregão de reação sobre a média da semana "
            f"anterior (dias −6 a −2), em volatilidade e em volume, sobre "
            f"{num(A1['n_eventos'], 0)} divulgações entregues após o "
            f"fechamento.",
            "Medida M2 — estudo de evento com modelo de mercado, como "
            "confirmação independente, com normalização diferente.",
            "Teste de Welch entre os dois grupos, e razão entre os excessos.",
        ],
        "achado":
            f"**A distinção legal tem conteúdo informacional mensurável, e "
            f"ele é de magnitude, não de direção.** O Fato Relevante produz "
            f"excesso de volatilidade de {num(VOL['exc_fr_pct'], 2)}% contra "
            f"{num(VOL['exc_cm_pct'], 2)}% do Comunicado "
            f"(razão {num(VOL['razao'], 2)}×, {pval(VOL['p'])}), e excesso de "
            f"volume de {num(GIR['exc_fr_pct'], 2)}% contra "
            f"{num(GIR['exc_cm_pct'], 2)}% (razão {num(GIR['razao'], 2)}×, "
            f"{pval(GIR['p'])}). Na direção, nenhum dos dois produz efeito "
            f"útil.",
        "justifica": [
            "**Por que o rótulo vem da norma.** A relevância do texto deixa "
            "de ser definida pelos autores e passa a ser definida pela lei. "
            "Isso elimina a circularidade de classificar o texto e depois "
            "testar a classificação.",
            "**Por que o recorte após o fechamento.** É o desenho da "
            "pesquisa desde o início: a divulgação entregue com o pregão "
            "fechado é a que permite atribuição limpa ao pregão seguinte.",
            "**Por que duas medidas com normalizações diferentes.** Se M1 e "
            "M2 concordam apesar de normalizações distintas, o achado não é "
            "artefato da escolha de normalização.",
            "**Por que Welch e não t pareado.** Os dois grupos têm variâncias "
            "e tamanhos muito diferentes.",
        ],
        "titulo_artigo":
            "A presunção legal de relevância tem conteúdo informacional? "
            "Fato Relevante e Comunicado ao Mercado sob teste",
        "titulo_en":
            "Does the legal presumption of materiality carry information? "
            "Evidence from Brazilian mandatory disclosures",
        "resumo": [
            ("Contexto",
             "A regulação brasileira separa divulgações em duas categorias "
             "com graus distintos de obrigatoriedade. Não se sabe se essa "
             "separação corresponde a diferença de impacto."),
            ("Objetivo",
             "Testar se o Fato Relevante produz reação mensuravelmente maior "
             "que o Comunicado ao Mercado."),
            ("Método",
             f"{num(A1['n_eventos'], 0)} divulgações de {A1['n_papeis']} "
             f"companhias, entregues após o fechamento; duas medidas de "
             f"excesso com normalizações independentes; teste de Welch."),
            ("Resultados",
             f"Volatilidade: razão de {num(VOL['razao'], 2)}× "
             f"({pval(VOL['p'])}). Volume: {num(GIR['razao'], 2)}× "
             f"({pval(GIR['p'])}). Direção: sem efeito útil em nenhum dos "
             f"dois grupos."),
            ("Conclusão",
             "A norma acerta ao distinguir os dois tipos — mas o que ela "
             "prevê é o tamanho do movimento, não o seu sentido."),
        ],
        "palavras": "Resolução CVM 44; fato relevante; divulgação "
                    "obrigatória; volatilidade; volume negociado",
        "imrad": [
            ["1 · Introdução",
             "a norma e a pergunta sobre sua eficácia informacional",
             "a escrever — há rascunho"],
            ["2 · Trabalhos relacionados",
             "conteúdo informacional de divulgações obrigatórias",
             "**existe**"],
            ["3 · Dados",
             "a coleta na CVM; o recorte após o fechamento; o funil",
             "**existe**"],
            ["4 · Método",
             "as duas medidas; por que normalizações diferentes; Welch",
             "**existe**"],
            ["5 · Resultados",
             "volatilidade, volume e direção, por tipo de documento",
             "**existe**"],
            ["6 · Discussão",
             "o que significa a norma acertar em magnitude e não em direção",
             "a escrever"],
            ["7 · Limitações e conclusão",
             "o método de obtenção da hora fica fora de escopo e será "
             "cobrado por parecerista", "a escrever"],
        ],
        "figuras": [
            ["1", "Excesso de volatilidade e de volume, por tipo de documento",
             "`CVM/dados/numeros_artigo1.json` → `fr_vs_cm`"],
            ["2", "Direção: retorno anormal acumulado por tipo",
             "`CVM/dados/estudo_evento_resultado.json` → `direcao`"],
            ["3", "Confirmação por M2, com normalização independente",
             "`estudo_evento_resultado.json` → `magnitude`"],
            ["4", "Distribuição do efeito por tipo de documento",
             "`numeros_artigo1.json` → `dist_por_categoria`"],
        ],
        "refs": ("fama_efficient_1970", "antweiler_is_2004",
                 "gros-klusmann_when_2011", "loughran_when_2011",
                 "tetlock_more_2008"),
        "checklist": CHECK,
        "situacao_itens": [
            ["Medidas M1 e M2 executadas", "**completo**"],
            ["Testes e razões", "**completo**"],
            ["Rascunho do artigo",
             "**existe** (`B_FATO_RELEVANTE_VOLATILIDADE_E_VOLUME.docx`)"],
            ["Redação final das seções 1, 6 e 7", "pendente"],
            ["Veículo", "a definir"],
        ],
        "relacao":
            "Usa o mesmo dado do tema 1 e responde a uma pergunta "
            "diferente: lá, COMO a hora foi obtida; aqui, SE a categoria "
            "legal prediz impacto. A sobreposição precisa ser declarada.",
        "alerta":
            "**Decisão já tomada pelo autor:** o método de recuperação da "
            "hora oficial fica FORA do escopo deste artigo. A consequência "
            "é que um parecerista vai cobrar a descrição — e a resposta "
            "pronta é a citação ao tema 1.",
    },

    # =========================================================================
    {
        "arquivo": "04_O_SENTIMENTO_ACRESCENTA_PODER_PREDITIVO.docx",
        "titulo": "Tema 4 — O sentimento acrescenta poder preditivo?",
        "subtitulo": "Um resultado nulo, estabelecido com rigor",
        "situacao": "**Situação: resultado medido, redação a fazer.** Há "
                    "rascunho em "
                    "`propostas_novembro2026/C_O_SENTIMENTO_ACRESCENTA_PODER_PREDITIVO.docx`. "
                    "É o tema que mais exige cuidado de enquadramento.",
        "idioma": "Inglês, preferencialmente — a literatura de referência é "
                  "internacional. [preencher]",
        "tipo": "Artigo original (empírico, com resultado negativo)",
        "base": "Comparação controlada entre modelos com e sem sentimento",
        "escopo": ESC_DEZ,
        "veiculos": [
            "**Conferência de inteligência artificial ou de aprendizado de "
            "máquina aplicado** — comunidade acostumada a comparação "
            "controlada e a correção para múltiplas comparações. "
            "[preencher]",
            "**Periódico de finanças comportamentais ou experimentais** — "
            "costuma aceitar resultado negativo bem desenhado. [preencher]",
            "**Periódico de sistemas inteligentes aplicados** — se o foco "
            "for o pipeline de fusão de dados. [preencher]",
        ],
        "objetivo":
            "Medir se o sentimento extraído de divulgações obrigatórias, "
            "acrescentado a um modelo que já usa preço e volatilidade "
            "condicional, melhora a previsão da direção diária do "
            "fechamento.",
        "metodo": [
            f"Dez papéis, teste de {JANELA_TESTE} ({N_TESTE} pregões por "
            f"papel), corte cronológico 60 / 15 / 25.",
            "Três braços por papel: só preço; preço mais o conjunto completo "
            "de divulgações; preço mais apenas Fatos Relevantes. Dois "
            "modelos: SVM e XGBoost.",
            "Sessenta testes binomiais, cada um contra a classe majoritária "
            "do próprio papel, com correção de Bonferroni (limiar de "
            "0,000833).",
            "Teste de McNemar, pareado, para a comparação com e sem "
            "sentimento — compara os dois braços nos mesmos pregões.",
            "Bootstrap em blocos de data, 2.000 reamostras, preservando a "
            "correlação transversal de 0,486 entre os papéis.",
            "Quatro tentativas de concentrar o sinal nos dias de evento, "
            "todas reportadas — inclusive as que falharam.",
        ],
        "achado":
            "**O sentimento não acrescenta poder preditivo à direção "
            "diária, e o nulo resiste a toda tentativa de salvá-lo.** Dos "
            "sessenta testes, nove pareceram significativos sem correção — "
            "cerca de três são esperados por acaso — e **nenhum** sobrevive "
            "ao limiar corrigido. O efeito médio do sentimento nos dez "
            "papéis fica entre −0,14 e +0,07 ponto percentual, com melhora "
            "em cinco de dez papéis: exatamente o padrão de uma moeda.",
        "justifica": JUST_COMUM + [
            "**Por que McNemar, e não comparação de acurácias.** A pergunta "
            "é pareada: os dois braços veem os mesmos dias. McNemar usa só "
            "os pregões em que eles discordaram, que são os únicos "
            "informativos.",
            "**Por que bootstrap em blocos de DATA.** Os dez papéis se movem "
            "na mesma direção em 64,5% dos pregões. Tratar cada papel-dia "
            "como independente estreitaria o intervalo artificialmente — os "
            "intervalos anteriores, que supunham independência, eram cerca "
            "de 2,3 vezes mais estreitos do que deveriam.",
            "**Por que reportar as quatro tentativas que falharam.** Um nulo "
            "só é crível se houve esforço honesto de encontrar o efeito. As "
            "tentativas são parte da evidência, não apêndice.",
        ],
        "titulo_artigo":
            "O sentimento de divulgações obrigatórias acrescenta poder "
            "preditivo à direção diária? Evidência de dez ativos brasileiros",
        "titulo_en":
            "Does disclosure sentiment add predictive power to daily "
            "direction? Evidence from ten Brazilian stocks",
        "resumo": [
            ("Contexto",
             "A literatura reporta ganhos de previsão com análise de "
             "sentimento, frequentemente sem correção para múltiplas "
             "comparações nem linha de base adequada."),
            ("Objetivo",
             "Medir, sob comparação controlada, se o sentimento acrescenta "
             "acerto à previsão da direção diária."),
            ("Método",
             f"Dez papéis, {N_TESTE} pregões de teste por papel, três braços "
             f"e dois modelos; sessenta testes binomiais com Bonferroni; "
             f"McNemar pareado; bootstrap em blocos de data."),
            ("Resultados",
             "Nenhum dos sessenta testes sobrevive à correção. Efeito médio "
             "entre −0,14 e +0,07 ponto, com melhora em cinco de dez "
             "papéis. Quatro tentativas de concentrar o sinal, todas "
             "negativas."),
            ("Conclusão",
             "Nesta forma de uso, o sentimento de divulgações obrigatórias "
             "não melhora a previsão direcional diária. O resultado delimita "
             "onde o ganho reportado na literatura não se reproduz."),
        ],
        "palavras": "análise de sentimento; previsão de direção; resultado "
                    "nulo; múltiplas comparações; FinBERT",
        "imrad": [
            ["1 · Introdução",
             "o ganho reportado na literatura e por que ele precisa de "
             "verificação", "a escrever"],
            ["2 · Trabalhos relacionados",
             "estudos de sentimento e previsão; o que cada um usou como "
             "linha de base", "**existe**"],
            ["3 · Dados",
             "preços; divulgações da CVM; o índice de sentimento diário",
             "**existe**"],
            ["4 · Método",
             "os três braços; o protocolo de avaliação; Bonferroni; "
             "McNemar; bootstrap em blocos", "**existe**"],
            ["5 · Resultados",
             "a apuração dos sessenta testes; o efeito médio; as quatro "
             "tentativas", "**existe**"],
            ["6 · Discussão",
             "poder do desenho; por que o nulo é informativo; onde o ganho "
             "da literatura pode vir de desenho", "a escrever"],
            ["7 · Limitações e conclusão",
             "qualidade do rótulo de sentimento; alvo diário; granularidade",
             "a escrever"],
        ],
        "figuras": [
            ["1", "Os três braços e o protocolo de avaliação (diagrama)",
             "elaborado pelo autor"],
            ["2", "Acurácia por papel, braço e modelo, contra a classe "
                  "majoritária", "`CVM/dados/comparativo_top10_acoes.json`"],
            ["3", "A apuração dos sessenta testes, etapa por etapa",
             "`comparativo_top10_acoes.json`, `CVM/dados/dias_com_evento.json`"],
            ["4", "Efeito do sentimento por papel, com intervalo por "
                  "bootstrap em blocos",
             "`CVM/dados/prophet_vs_garch_svm_xgboost.json`"],
            ["5", "As quatro tentativas de concentrar o sinal",
             "`CVM/dados/dias_com_evento.json`"],
        ],
        "refs": ("tetlock_giving_2007", "antweiler_is_2004",
                 "santos_finbert_2023", "cortes_support_1995",
                 "chen_xgboost_2016", "efron_bootstrap_1992",
                 "diebold_comparing_1995", "malkiel_efficient_2003"),
        "checklist": CHECK + [
            "O título é PERGUNTA, não afirmação — os dados refutam a "
            "afirmação.",
            "A seção de método demonstra que o desenho teria poder para "
            "detectar o efeito, se ele existisse.",
        ],
        "situacao_itens": [
            ["Experimentos nos dez papéis", "**completo**"],
            ["Correção para múltiplas comparações", "**completo**"],
            ["McNemar e bootstrap em blocos", "**completo**"],
            ["As quatro tentativas", "**completo**"],
            ["Rascunho do artigo", "**existe**"],
            ["Redação final das seções 1, 6 e 7", "pendente"],
        ],
        "relacao":
            "É o contraponto do tema 3: lá a divulgação move o preço; aqui "
            "esse movimento não vira previsão. Os dois juntos formam a tese "
            "da dissertação — radar de risco, não bússola de direção. O tema "
            "5 explica uma das causas possíveis do nulo.",
        "alerta":
            "**Enquadramento obrigatório.** O tema foi enunciado por "
            "terceiros como afirmação (“usar FinBERT melhora o acerto”). Os "
            "dados da pesquisa refutam essa afirmação. O artigo tem de ser "
            "escrito como PERGUNTA, com a resposta que foi medida — "
            "escrever o título como afirmação seria insustentável diante dos "
            "próprios resultados.",
    },

    # =========================================================================
    {
        "arquivo": "05_AUDITORIA_DO_CLASSIFICADOR.docx",
        "titulo": "Tema 5 — O que um classificador de sentimento financeiro "
                  "em português não enxerga",
        "subtitulo": "Auditoria contra referência externa independente",
        "situacao": "**Situação: material reunido, número principal ainda "
                    "PRELIMINAR.** O próprio arquivo de resultado registra "
                    "que exige auditoria manual antes de ser reportado. É o "
                    "tema que menos atende, hoje, ao critério de “estar "
                    "finalizado”.",
        "idioma": "Português ou inglês. [preencher]",
        "tipo": "Artigo original (avaliação de recurso / estudo de limites)",
        "base": "FinBERT-PT-BR confrontado com pareceres de casas de análise",
        "escopo": f"**Corpus:** {num(AUD['corpus'], 0)} manchetes; "
                  f"{num(AUD['petrobras_no_titulo'], 0)} com a companhia no "
                  f"título; {num(AUD['com_casa_de_analise'], 0)} com menção a "
                  f"casa de análise; **{AUD['conjunto_limpo']} com veredito "
                  f"profissional limpo**.",
        "veiculos": [
            "**Conferência de processamento de linguagem natural em "
            "português** — é o público que usa o modelo auditado. "
            "[preencher]",
            "**Periódico ou conferência de avaliação de recursos "
            "linguísticos** — o gênero “estudo de limites de "
            "aplicabilidade” é bem aceito. [preencher]",
            "**Conferência de IA aplicada a finanças** — se o enquadramento "
            "for o impacto sobre tarefas preditivas. [preencher]",
        ],
        "objetivo":
            "Medir o grau de concordância entre um classificador de "
            "sentimento financeiro treinado para o português e uma "
            "referência externa independente — o veredito de casas de "
            "análise publicado na própria notícia — e caracterizar o tipo de "
            "erro que o modelo comete.",
        "metodo": [
            f"Extração, do corpus de {num(AUD['corpus'], 0)} manchetes, das "
            f"notícias em que uma casa de análise declara publicamente se o "
            f"fato é favorável ou desfavorável à companhia.",
            f"Filtragem até o conjunto limpo de {AUD['conjunto_limpo']} "
            f"notícias com veredito atribuível.",
            "Comparação do rótulo do modelo com o veredito profissional: "
            "concordância bruta, kappa de Cohen e matriz de confusão.",
            "Caracterização do viés estrutural: distribuição de classes do "
            "modelo contra a dos especialistas.",
            "Documentação dos defeitos de configuração encontrados e das "
            "tentativas de correção.",
        ],
        "achado":
            f"**A concordância é baixa, e o erro é sistemático, não "
            f"aleatório.** A concordância bruta é de "
            f"{num(100 * AUD['concordancia_preliminar'], 2)}% e o kappa de "
            f"Cohen, {num(AUD['kappa_cohen'], 4)} — praticamente o acaso. O "
            f"viés é de polaridade: os especialistas classificam "
            f"{num(100 * AUD['dist_especialista']['Positive'], 2)}% dos "
            f"casos como favoráveis, e o modelo, apenas "
            f"{num(100 * AUD['dist_modelo']['Positive'], 2)}%. Das "
            f"{AUD['matriz']['Positive']['Negative'] + AUD['matriz']['Positive']['Neutral'] + AUD['matriz']['Positive']['Positive']} "
            f"notícias que os analistas consideraram favoráveis, o modelo "
            f"deu {AUD['matriz']['Positive']['Neutral']} como neutras e "
            f"{AUD['matriz']['Positive']['Negative']} como negativas.",
        "justifica": [
            "**Por que uma referência externa, e não um conjunto-ouro "
            "próprio.** Rotular o próprio conjunto de teste reintroduz o "
            "julgamento dos autores. O veredito de uma casa de análise é "
            "público, anterior e independente da pesquisa.",
            "**Por que kappa de Cohen, e não só acurácia.** Com "
            "distribuição de classes muito desbalanceada, a concordância "
            "bruta superestima o acordo. Kappa desconta o acaso.",
            "**Por que o enquadramento é de LIMITES, e não de crítica.** O "
            "modelo foi treinado para uma tarefa e está sendo cobrado por "
            "outra. O artigo mede onde ele deixa de servir, sem atacar quem "
            "o construiu.",
        ],
        "titulo_artigo":
            "Limites de aplicabilidade de um classificador de sentimento "
            "financeiro em português: auditoria contra pareceres "
            "profissionais",
        "titulo_en":
            "Applicability limits of a Portuguese financial sentiment "
            "classifier: an audit against professional assessments",
        "resumo": [
            ("Contexto",
             "Classificadores de sentimento financeiro em português são "
             "usados como atributo em modelos de previsão, em geral sem "
             "auditoria independente do rótulo que produzem."),
            ("Objetivo",
             "Medir a concordância entre o rótulo do modelo e uma "
             "referência externa, e caracterizar o tipo de erro."),
            ("Método",
             f"{AUD['conjunto_limpo']} notícias em que casas de análise "
             f"declaram o veredito; concordância, kappa de Cohen e matriz de "
             f"confusão."),
            ("Resultados",
             f"Concordância de {num(100 * AUD['concordancia_preliminar'], 2)}% "
             f"e kappa de {num(AUD['kappa_cohen'], 4)}; viés sistemático de "
             f"polaridade."),
            ("Conclusão",
             "O rótulo não é adequado a esta tarefa sem adaptação. "
             "Resultados de previsão que o usam como atributo precisam "
             "declarar essa limitação."),
        ],
        "palavras": "análise de sentimento; língua portuguesa; avaliação de "
                    "modelos; kappa de Cohen; FinBERT",
        "imrad": [
            ["1 · Introdução",
             "o uso do classificador como atributo e a ausência de "
             "auditoria", "a escrever"],
            ["2 · Trabalhos relacionados",
             "modelos de sentimento financeiro; avaliação de recursos em "
             "português", "**existe**"],
            ["3 · Dados",
             "o corpus; o critério de extração do veredito profissional",
             "**existe**"],
            ["4 · Método",
             "concordância; kappa; matriz; análise do viés", "**existe**"],
            ["5 · Resultados",
             "concordância por classe; matriz; defeitos de configuração",
             "**parcial — depende da auditoria manual**"],
            ["6 · Discussão",
             "onde o modelo serve e onde não serve; consequências para "
             "tarefas preditivas", "a escrever"],
            ["7 · Limitações e conclusão",
             "tamanho do conjunto; viés da própria fonte profissional",
             "a escrever"],
        ],
        "figuras": [
            ["1", "Funil: do corpus ao conjunto com veredito profissional",
             "`Artigo_2_Auditoria_do_Classificador/dados/resultado.json`"],
            ["2", "Matriz de confusão: modelo contra veredito profissional",
             "mesma fonte → `matriz`"],
            ["3", "Distribuição de classes: modelo contra especialistas",
             "mesma fonte → `dist_modelo`, `dist_especialista`"],
            ["4", "Concordância por classe", "mesma fonte → `por_classe`"],
        ],
        "refs": ("santos_finbert_2023", "cohen_coefficient_1960",
                 "souza_bertimbau_2020", "devlin_bert_2019",
                 "araci_finbert_2019", "loughran_when_2011"),
        "checklist": CHECK + [
            "A auditoria manual das notícias foi concluída e documentada.",
            "O texto não tem tom de ataque ao trabalho auditado.",
        ],
        "situacao_itens": [
            ["Extração do conjunto com veredito", "**completo**"],
            ["Concordância, kappa e matriz", "**calculado, preliminar**"],
            ["Auditoria manual das notícias",
             "**PENDENTE — cerca de duas horas**"],
            ["Redação", "não iniciada"],
            ["Veículo", "a definir"],
        ],
        "relacao":
            "É a causa possível do nulo do tema 4: se o rótulo de entrada é "
            "ruidoso, parte da ausência de sinal pode ser ruído de medida, e "
            "não ausência de informação. Os dois artigos se citam "
            "mutuamente.",
        "alerta":
            "**Dois números distintos, que não podem ser misturados.** "
            f"Contra os pareceres profissionais, kappa de "
            f"{num(AUD['kappa_cohen'], 4)}. Contra o conjunto-ouro humano "
            "usado na dissertação, 58% de acurácia e kappa de 0,371. São "
            "referências diferentes, com conjuntos diferentes. O artigo "
            "precisa reportar as duas e explicar a diferença — e o próprio "
            "arquivo de resultado registra que o primeiro número é "
            "preliminar até a auditoria manual.",
    },

    # =========================================================================
    {
        "arquivo": "06_ARMADILHAS_DE_MEDICAO.docx",
        "titulo": "Tema 6 — Quatro armadilhas de medição em estudos de "
                  "evento com dados textuais",
        "subtitulo": "Nota de pesquisa — cada armadilha foi cometida e "
                     "corrigida nesta pesquisa",
        "situacao": "**Situação: material reunido, redação a fazer.** É o "
                    "tema de menor custo de escrita: o gênero é nota de "
                    "pesquisa, mais curto que um artigo completo.",
        "idioma": "Inglês, preferencialmente — o público é metodológico e "
                  "internacional. [preencher]",
        "tipo": "Nota de pesquisa / breve comunicação",
        "base": "Erros de medição cometidos e corrigidos no curso da pesquisa",
        "escopo": f"**Base das correções:** {num(A1['n_eventos'], 0)} eventos "
                  f"e {num(A1['n_controle'], 0)} pregões de controle.",
        "veiculos": [
            "**Periódico que publique notas de pesquisa em finanças "
            "empíricas** — o formato curto é o natural para este conteúdo. "
            "[preencher]",
            "**Conferência de metodologia ou de ciência de dados** — "
            "armadilhas quantificadas têm bom acolhimento. [preencher]",
            "**Periódico de métodos quantitativos aplicados** — [preencher]",
        ],
        "objetivo":
            "Quantificar o efeito de quatro decisões de medição que parecem "
            "inócuas e alteram materialmente a conclusão publicada em "
            "estudos de evento com dados textuais.",
        "metodo": [
            "Cada armadilha é demonstrada sobre a MESMA base, comparando o "
            "número obtido com a decisão ingênua e o obtido com a decisão "
            "correta.",
            "As quatro foram efetivamente cometidas e corrigidas no curso da "
            "pesquisa — não são hipotéticas.",
            "Para cada uma: a razão pela qual o erro passa despercebido, a "
            "magnitude do desvio e o procedimento de correção.",
        ],
        "achado":
            "**Quatro decisões aparentemente técnicas mudam a conclusão.** "
            "O piso da razão de magnitude não é 1,00, e corrigi-lo leva o "
            "excesso medido de +21,9% para **+9,6%**. A regra ingênua de "
            "previsão degenera em constante, e a linha de base passa de "
            "47,8% para **53,8%** de acerto. A composição da amostra infla o "
            "excesso bruto de volume de +71,8% para **+16,5%**. E "
            "**28,8%** dos eventos ocorrem agrupados, o que impede atribuir "
            "a reação a um documento específico.",
        "justifica": [
            "**Por que uma nota de pesquisa, e não um artigo completo.** A "
            "contribuição é pontual e metodológica; esticá-la para o formato "
            "longo diluiria o argumento.",
            "**Por que quantificar, e não apenas apontar.** Apontar "
            "armadilhas é trivial e já foi feito. O que torna a nota "
            "publicável é medir cada desvio sobre uma mesma base real.",
            "**Por que admitir que foram cometidas.** A honestidade sobre o "
            "próprio erro é o que dá autoridade ao texto — e demonstra que "
            "as correções foram aplicadas antes de concluir, não depois.",
        ],
        "titulo_artigo":
            "Quatro armadilhas de medição em estudos de evento com dados "
            "textuais, e quanto cada uma custa",
        "titulo_en":
            "Four measurement pitfalls in text-based event studies, and what "
            "each one costs",
        "resumo": [
            ("Contexto",
             "Estudos de evento com dados textuais envolvem decisões de "
             "normalização e de linha de base que raramente são "
             "explicitadas."),
            ("Objetivo",
             "Quantificar o efeito de quatro dessas decisões sobre a "
             "conclusão reportada."),
            ("Método",
             f"Comparação, sobre a mesma base de {num(A1['n_eventos'], 0)} "
             f"eventos e {num(A1['n_controle'], 0)} pregões de controle, "
             f"entre a decisão ingênua e a correta."),
            ("Resultados",
             "Os desvios vão de um fator de dois a um fator de quatro e "
             "meio; em um dos casos, a linha de base muda de patamar e "
             "inverte o veredito sobre o modelo."),
            ("Conclusão",
             "São decisões de desenho, não detalhes de implementação, e "
             "precisam ser declaradas."),
        ],
        "palavras": "estudo de evento; metodologia; normalização; linha de "
                    "base; reprodutibilidade",
        "imrad": [
            ["1 · Introdução",
             "por que decisões de medição não declaradas comprometem a "
             "comparabilidade", "a escrever"],
            ["2 · As quatro armadilhas",
             "uma subseção por armadilha: o erro, o motivo, a correção",
             "**dados existem**"],
            ["3 · Quantificação",
             "a tabela com os números errados e os corretos",
             "**existe**"],
            ["4 · Discussão",
             "como declarar cada decisão em um artigo empírico",
             "a escrever"],
            ["5 · Conclusão", "uma lista de verificação", "a escrever"],
        ],
        "figuras": [
            ["1", "As quatro armadilhas: número ingênuo contra número "
                  "corrigido", "`Artigo_3_Armadilhas_de_Medicao/dados/`"],
            ["2", "O piso da razão de magnitude, demonstrado",
             "mesma fonte"],
            ["3", "A regra ingênua degenerando em constante",
             "`CVM/dados/prophet_vs_garch_svm_xgboost.json`"],
            ["4", "Eventos agrupados: distribuição dos intervalos entre "
                  "divulgações", "`CVM/dados/estudo_evento_resultado.json`"],
        ],
        "refs": ("diebold_comparing_1995", "hansen_forecast_2005",
                 "patton_volatility_2011", "andersen_answering_1998",
                 "efron_bootstrap_1992"),
        "checklist": CHECK,
        "situacao_itens": [
            ["As quatro quantificações", "**completo**"],
            ["Base comum de demonstração", "**completo**"],
            ["Redação", "não iniciada"],
            ["Veículo", "a definir — gênero de nota de pesquisa"],
        ],
        "relacao":
            "É transversal: cada uma das quatro armadilhas aparece em algum "
            "dos outros temas. Por isso convém que ele seja submetido DEPOIS "
            "de pelo menos um dos empíricos, podendo citá-lo como caso de "
            "aplicação.",
        "alerta": None,
    },

    # =========================================================================
    {
        "arquivo": "07_REANCORAGEM_E_PREVISAO_DE_VOLATILIDADE.docx",
        "titulo": "Tema 7 — Reancorar vale mais que trocar de modelo",
        "subtitulo": "Por que uma ferramenta popular de previsão falha em "
                     "volatilidade",
        "situacao": "**Situação: resultado medido, redação a fazer.** É o "
                    "tema ainda não proposto aos orientadores, e o de "
                    "achado mais inesperado.",
        "idioma": "Inglês, preferencialmente. [preencher]",
        "tipo": "Artigo original (empírico, comparativo) ou nota de pesquisa",
        "base": "Previsão de volatilidade em dez ativos",
        "escopo": ESC_DEZ,
        "veiculos": [
            "**Conferência ou periódico de previsão (forecasting)** — o "
            "objeto é a comparação de procedimentos de previsão. "
            "[preencher]",
            "**Periódico de finanças computacionais** — [preencher]",
            "**Conferência de ciência de dados aplicada** — se o foco for a "
            "advertência prática sobre o uso da ferramenta. [preencher]",
        ],
        "objetivo":
            "Comparar, sobre a mesma base e a mesma régua, um modelo "
            "econométrico de volatilidade condicional e uma ferramenta de "
            "previsão por decomposição de tendência e sazonalidade, e "
            "isolar o que explica a diferença.",
        "metodo": [
            f"Dez papéis, {N_TESTE} pregões de teste por papel, teste de "
            f"{JANELA_TESTE}.",
            "Régua comum: a previsão ingênua ancorada, com a mesma "
            "informação disponível aos dois competidores. R²-OS medido "
            "contra ela.",
            "A ferramenta de decomposição é reajustada a cada 21 pregões em "
            "janela expansiva, nunca prevendo além disso sem se reancorar.",
            "Diagnóstico da falha: amplitude da previsão contra amplitude da "
            "série real.",
            "Experimento colateral: variar a FREQUÊNCIA de reancoragem da "
            "régua, mantendo o modelo fixo.",
        ],
        "achado":
            f"**O modelo econométrico vence nos dez papéis, e a causa não é "
            f"sofisticação: é reancoragem.** O R²-OS contra a régua ancorada "
            f"vai de +{num(HAR_MIN[1], 1)}% ({HAR_MIN[0]}) a "
            f"+{num(HAR_MAX[1], 1)}% ({HAR_MAX[0]}) no modelo de "
            f"volatilidade condicional, e de {num(PRO_MIN[1], 1)}% "
            f"({PRO_MIN[0]}) a {num(PRO_MAX[1], 1)}% ({PRO_MAX[0]}) na "
            f"ferramenta de decomposição. O diagnóstico: preço de ação não "
            f"tem padrão de calendário, e a amplitude prevista pela "
            f"ferramenta é 0,15× a da série real. **O achado colateral é o "
            f"mais útil: só reatualizar a régua todo dia, em vez de uma vez "
            f"por mês, vale de +90% a +94% de R²-OS.**",
        "justifica": JUST_COMUM + [
            "**Por que a régua tem de ter a MESMA informação.** Comparar um "
            "modelo contra uma linha de base com menos informação produz "
            "vantagem artificial. A régua ingênua ancorada foi construída "
            "para ter o mesmo acesso que o competidor.",
            "**Por que reajustar a cada 21 pregões.** Ajustar uma vez para "
            "dois anos produziu R²-OS de −8.325%: resultado degenerado, não "
            "apenas ruim. Reportar um número degenerado como se fosse "
            "desempenho seria caricatura do competidor.",
        ],
        "titulo_artigo":
            "Frequência de reancoragem supera escolha de modelo na previsão "
            "de volatilidade diária",
        "titulo_en":
            "Re-anchoring frequency outweighs model choice in daily "
            "volatility forecasting",
        "resumo": [
            ("Contexto",
             "Ferramentas de previsão por decomposição de tendência e "
             "sazonalidade são amplamente adotadas fora da econometria, "
             "inclusive em séries financeiras."),
            ("Objetivo",
             "Comparar essa abordagem com um modelo de volatilidade "
             "condicional sobre a mesma base e a mesma régua, e identificar "
             "a causa da diferença."),
            ("Método",
             f"Dez papéis, {N_TESTE} pregões de teste; R²-OS contra régua "
             f"ingênua ancorada; reajuste periódico; variação da frequência "
             f"de reancoragem."),
            ("Resultados",
             "O modelo condicional vence em dez de dez papéis. A frequência "
             "de reancoragem da régua, isoladamente, responde por +90% a "
             "+94% de R²-OS."),
            ("Conclusão",
             "Em séries sem padrão de calendário, o que distingue um "
             "procedimento de previsão não é a família do modelo, e sim com "
             "que frequência ele se reancora no dado observado."),
        ],
        "palavras": "previsão de volatilidade; GARCH; reancoragem; R² "
                    "fora da amostra; linha de base",
        "imrad": [
            ["1 · Introdução",
             "a adoção de ferramentas de decomposição em séries financeiras",
             "a escrever"],
            ["2 · Trabalhos relacionados",
             "previsão de volatilidade; comparação de previsões",
             "**existe**"],
            ["3 · Dados e método",
             "os dez papéis; a régua ancorada; o protocolo de reajuste",
             "**existe**"],
            ["4 · Resultados",
             "R²-OS por papel; o diagnóstico de amplitude; o experimento de "
             "frequência", "**existe**"],
            ["5 · Discussão",
             "por que a reancoragem domina; quando a decomposição serve",
             "a escrever"],
            ["6 · Limitações e conclusão",
             "um mercado; alvo diário; uma única implementação da "
             "ferramenta", "a escrever"],
        ],
        "figuras": [
            ["1", "R²-OS por papel, nos dois procedimentos",
             "`CVM/dados/prophet_vs_garch_svm_xgboost.json`"],
            ["2", "Série real contra série prevista: o problema de amplitude",
             "mesma fonte"],
            ["3", "O efeito da frequência de reancoragem, isolado",
             "mesma fonte"],
            ["4", "O resultado degenerado do ajuste único, como advertência",
             "mesma fonte"],
        ],
        "refs": ("bollerslev_generalized_1986", "engle_autoregressive_1982",
                 "corsi_simple_2009", "taylor_forecasting_2018",
                 "hansen_forecast_2005", "patton_volatility_2011",
                 "diebold_comparing_1995", "andersen_answering_1998"),
        "checklist": CHECK + [
            "A comparação é justa: mesma informação, mesmo protocolo de "
            "reajuste, mesma régua.",
            "O resultado degenerado é reportado como advertência, não como "
            "desempenho do competidor.",
        ],
        "situacao_itens": [
            ["Experimentos nos dez papéis", "**completo**"],
            ["Régua ancorada e protocolo de reajuste", "**completo**"],
            ["Experimento de frequência de reancoragem", "**completo**"],
            ["Proposta aos orientadores", "**ainda não apresentada**"],
            ["Redação", "não iniciada"],
        ],
        "relacao":
            "Independente dos demais: não usa o corpus textual nem as "
            "divulgações da CVM como objeto. É o tema com menor "
            "sobreposição com os outros seis — e, por isso, o de menor risco "
            "de autoplágio.",
        "alerta":
            "**Cuidado de enquadramento.** O artigo não deve ser lido como "
            "crítica a uma ferramenta específica, e sim como delimitação de "
            "onde a decomposição por calendário se aplica. A ferramenta "
            "funciona bem no domínio para o qual foi feita.",
    },
]
