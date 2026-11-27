# -*- coding: utf-8 -*-
# ==============================================================================
#  _texto_v4_detalhe.py — o aprofundamento pedido slide a slide em 25/11/2026.
#
#  Tudo aqui e indexado pelo NUMERO do slide no deck v4, e o gerador funde
#  automaticamente com o bloco ja existente. Quatro canais:
#
#     SUBSTITUI  troca campos do bloco (quando o slide mudou de verdade)
#     COLUNAS    "como ler cada coluna" — o pedido textual do autor
#     SIMPLES    a mesma coisa em linguagem de quem nao e da area
#     APROFUNDA  (titulo, [paragrafos]) — o tratamento longo de um conceito
#     PERGUNTAS  perguntas de banca acrescentadas aqui
#
#  Nenhum numero e novo. Todos ja estao no deck e sao conferidos contra
#  CVM/dados/*.json por conferir_deck_mentoria.py.
# ==============================================================================

SUBSTITUI = {
    19: dict(
        titulo="Volatilidade: o modelo GARCH(1,1) — REFEITO",
        escopo="Papel: PETR4, e somente a PETR4 · série de 2016 a 2026 · "
               "parâmetros da Tabela 4 do Capítulo de Resultados, estimados "
               "na janela de 2018–2025.",
        diz="O que é, exatamente, a volatilidade que a pesquisa usa como "
            "atributo e promete prever em H2 e H3. A equação do GARCH(1,1) "
            "decomposta termo a termo, com os parâmetros estimados, e a série "
            "real da PETR4 em que os agrupamentos de volatilidade aparecem.",
        numeros=[
            ("ω = 0,128 · α = 0,085 · β = 0,899",
             "Tabela do GARCH(1,1) t-Student no Capítulo de Resultados, "
             "estimada por máxima verossimilhança com o pacote arch"),
            ("α + β = 0,984",
             "soma dos dois coeficientes — é a persistência"),
            ("43 pregões",
             "meia-vida do choque, derivada da persistência: "
             "ln(0,5) ÷ ln(0,984) = 42,97"),
            ("ν = 4,27",
             "graus de liberdade estimados da t-Student — confirmam as caudas "
             "pesadas"),
            ("curtose 28,24",
             "estatística descritiva do log-retorno; a normal tem 3"),
            ("σ chega a 12,8 em mar/2020",
             "pico da série de volatilidade condicional, medido no próprio "
             "gráfico (o eixo tem 2 unidades de σ a cada 42,56 pixels)"),
        ],
        falar=[
            "Eu leio a equação em três pedaços. Ômega é o nível de base, o "
            "chão para onde a volatilidade sempre volta. Alfa é o susto: "
            "quanto a surpresa de ontem acrescenta de tensão hoje. Beta é a "
            "inércia: quanto da tensão de ontem permanece.",
            "O número que importa é a soma de alfa e beta, 0,984 — a "
            "persistência. Perto de um, o susto não passa no dia seguinte: "
            "metade dele ainda está no preço 43 pregões depois, cerca de dois "
            "meses.",
            "E é isso que o gráfico mostra. Os picos não são dias isolados: "
            "cada um abre um bloco de semanas turbulentas. Março de 2020 leva "
            "o sigma a 12,8; junho de 2018 e fevereiro de 2021 fazem o mesmo "
            "em escala menor. E a calmaria também vem em bloco, de 2024 a "
            "2026. Isso tem nome: agrupamento de volatilidade.",
            "A t-Student não é escolha estética: a curtose da PETR4 é 28,24 "
            "contra 3 da normal, e o Jarque-Bera rejeita a normalidade de "
            "forma contundente.",
            "E a salvaguarda, que eu digo sem esperar a pergunta: o que entra "
            "no vetor de atributos é o sigma de t−1 — a volatilidade de "
            "ONTEM, nunca a de hoje.",
        ],
    ),
    18: dict(
        titulo="Arquitetura da Solução — do texto ao número",
        diz="A figura que responde a três perguntas numa só imagem: como o "
            "texto vira sentimento, como o preço vira risco, e o que "
            "exatamente é a fusão. O autor renomeou este slide para "
            "“Arquitetura da Solução” e levou a figura antiga de arquitetura "
            "para a reserva (slide 59), porque as duas diziam quase a mesma "
            "coisa. A escolha está correta: esta figura é a que mostra o "
            "MECANISMO, e a outra, o organograma.",
    ),
    59: dict(
        titulo="Arquitetura da Solução — figura em quatro colunas  [RESERVA]",
    ),
    26: dict(
        titulo="Experimentos e Resultados: Direção — ATUALIZADO",
        diz="O resultado da previsão de direção da PETR4 na base da "
            "dissertação, com o adversário na primeira linha: o palpite fixo "
            "de 53,14%, que nenhum dos quatro preditores supera.",
    ),
    43: dict(
        titulo="Limitações e ameaças à validade — REFEITO E DE VOLTA AO CORPO",
        diz="As quatro limitações que ameaçam a validade do trabalho, "
            "declaradas por iniciativa própria, mais duas notas de "
            "honestidade sobre a simulação em reais e sobre um erro de "
            "cálculo que nós mesmos encontramos e corrigimos. O slide foi "
            "refeito em quatro cartões — a versão anterior eram seis itens de "
            "duas linhas num bloco corrido, e era confusa de apresentar.",
        falar=[
            "Declarar limitação antes que a banca a encontre é a postura que "
            "mais protege o trabalho. São quatro cartões, e nenhum é "
            "cosmético.",
            "Cartão 1, o alvo é diário: o mercado pode reagir em minutos, e o "
            "fechamento apaga isso. Dado intradiário não foi testado, e está "
            "proposto.",
            "Cartão 2, e é o mais duro: o FinBERT acerta 58% contra o "
            "conjunto-ouro humano, com kappa de 0,371 — concordância "
            "“razoável”, não boa. Todo filtro construído sobre o rótulo dele "
            "é um filtro ruidoso, e eu digo isso junto de cada resultado que "
            "o usa.",
            "Cartão 3, a representação: o sentimento entra como UM número por "
            "pregão. Os embeddings, 768 dimensões por texto, nunca foram "
            "testados. É a principal continuidade proposta.",
            "Cartão 4, a amostra, e aqui eu levanto dois pontos sozinho: a "
            "CVM começa em 01/2018 por decisão de desenho, não por limite da "
            "fonte; e a PETR4 pesa no próprio Ibovespa que eu uso como "
            "referência de mercado — há uma autoinclusão, e ela ATENUA o "
            "retorno anormal medido.",
            "E a faixa traz duas notas de honestidade: a simulação em reais é "
            "ilustrativa, sem custo nenhum; e um erro de cálculo que nós "
            "mesmos encontramos e corrigimos, depois do qual os valores em "
            "reais SUBIRAM e nenhuma conclusão qualitativa mudou.",
        ],
        atencao="**Por que este slide voltou ao corpo.**  Você o levou para a "
                "reserva porque ele estava confuso — e estava. Mas a objeção "
                "era de qualidade, não de pertinência. Uma banca que encontra "
                "sozinha uma limitação não declarada passa a duvidar de tudo "
                "o mais; uma banca que vê quatro limitações declaradas — "
                "incluindo a correção de um erro próprio — passa a confiar no "
                "resto. Refeito, o slide leva quarenta segundos. Se ainda "
                "assim você preferir mantê-lo fora, mova-o: mas então diga as "
                "quatro limitações EM VOZ ALTA no slide da mensagem central.",
    ),
}

COLUNAS = {
    19: [
        ("σ²(t)", "A tensão prevista para HOJE. É o que o modelo devolve."),
        ("ω (ômega) = 0,128",
         "O nível de base. Mesmo num período totalmente calmo, a volatilidade "
         "não vai a zero — ela volta para esse chão."),
        ("α (alfa) = 0,085",
         "O peso do SUSTO de ontem. Se ontem houve uma surpresa grande, 8,5% "
         "do quadrado dela entra na tensão de hoje."),
        ("β (beta) = 0,899",
         "A INÉRCIA. Quase 90% da tensão de ontem permanece hoje. É o termo "
         "que produz os blocos de turbulência."),
        ("α + β = 0,984",
         "A persistência. Quanto mais perto de 1, mais devagar o susto se "
         "dissipa. Aqui, metade de um choque ainda está no preço 43 pregões "
         "depois — cerca de dois meses de pregão."),
        ("ν (ni) = 4,27",
         "Os graus de liberdade da t-Student. Quanto menor, mais pesadas as "
         "caudas. 4,27 é baixo, e confirma que dias extremos são frequentes."),
        ("Eixo vertical do gráfico (σ)",
         "O tamanho típico do sacolejo daquele dia, em pontos percentuais. "
         "σ = 2 quer dizer um dia de oscilação de cerca de 2%."),
    ],
    31: [
        ("“Dia excepcional”",
         "O pregão entrar no topo 10% de volatilidade do período. É um dia de "
         "sacolejo GRANDE — não um dia de alta nem de baixa."),
        ("Coluna 1 — O que houve na véspera",
         "As quatro situações possíveis na noite anterior. São exclusivas "
         "entre si: cada noite do período cai em uma só delas."),
        ("Coluna 2 — Noites assim",
         "Quantas noites do período foram daquele tipo. É o tamanho da "
         "amostra de cada linha, e é o que decide se dá para confiar nela."),
        ("Coluna 3 — Deu dia excepcional",
         "De quantas dessas noites saiu um dia excepcional, em contagem e em "
         "porcentagem. “47 → 15,7%” quer dizer: das 300 noites com Fato "
         "Relevante e muito noticiário, 47 foram seguidas de um dia de "
         "sacolejo grande."),
        ("Coluna 4 — Contra a base de 9,4%",
         "A base é 9,4%: a chance de um dia excepcional quando não se olha "
         "nada. Esta coluna divide a coluna 3 por essa base. 1,67× = a chance "
         "subiu dois terços. 0,88× = a chance até CAIU."),
        ("Coluna 5 — Pode ser só acaso?",
         "É o valor de p, traduzido. “sim — p = 0,517” quer dizer que, se "
         "esse sinal não valesse nada, metade das vezes o acaso produziria "
         "uma diferença como essa. “NÃO — p = 0,00015” quer dizer que o acaso "
         "produziria isso em 15 de cada cem mil tentativas."),
    ],
    33: [
        ("O desenho (faixa de cima)",
         "10 papéis × 3 braços × 2 modelos = 60 testes. Os três braços são: "
         "só preço; preço + texto da CVM completo; preço + só Fato Relevante. "
         "Os dois modelos são SVM e XGBoost. Cada teste compara o modelo com "
         "o palpite fixo DO SEU PRÓPRIO papel."),
        ("Coluna “Etapa da apuração”",
         "O passo do raciocínio. Não são medidas independentes: as linhas se "
         "encadeiam, e a linha 4 é consequência das linhas 1 a 3."),
        ("Coluna “Resultado”",
         "O que aquele passo devolveu."),
        ("Linha 1 — pareceram significativos: 9 de 60",
         "Nove dos sessenta testes deram p abaixo de 0,05, que é a régua "
         "usual. À primeira vista, nove achados."),
        ("Linha 2 — já se espera cerca de 3 por acaso",
         "A armadilha. “p abaixo de 0,05” aceita 5% de risco de chamar de "
         "achado o que é acaso. Fazendo isso 60 vezes, espera-se cerca de "
         "três falsos achados só por aritmética: 5% de 60 é 3. Nove deixa de "
         "impressionar."),
        ("Linha 3 — limiar corrigido: 0,000833",
         "A correção de Bonferroni divide o limiar pelo número de testes: "
         "0,05 ÷ 60 = 0,000833. Só passa quem for mais forte do que isso."),
        ("Linha 4 — sobrevivem: ZERO",
         "Nenhum dos sessenta passa no limiar corrigido."),
        ("Linha 5 — dos 9, só 1 ficou ACIMA do palpite fixo",
         "O detalhe decisivo, e é contraintuitivo. Oito dos nove estavam "
         "ABAIXO do palpite fixo: o modelo não acertava mais que quem não lê "
         "nada — ele errava mais do que o acaso permitiria. A única exceção, "
         "a ABEV3, tem apenas 11 Fatos Relevantes em nove anos."),
    ],
    38: [
        ("Tentativa 1 · Filtro de relevância",
         "Em vez de usar TODAS as notícias do dia, usar só as que mencionam o "
         "ativo diretamente — “Petrobras”, “PETR4”, e os termos da taxonomia. "
         "A ideia: tirar o ruído de notícias de macroeconomia que estavam "
         "diluindo o sinal da empresa. Resultado: 52,11%, idêntico ao sem "
         "filtro. O ruído que foi tirado não estava atrapalhando."),
        ("Tentativa 2 · Só dias com comunicado",
         "Manter o modelo igual, mas AVALIAR só nos pregões em que houve "
         "divulgação na véspera. A ideia: em 60,4% dos pregões não há "
         "comunicado nenhum, e medir sobre todos dilui o efeito nos dias "
         "vazios. Resultado: PIOROU em 8 dos 9 papéis avaliáveis."),
        ("Tentativa 3 · Especialista em eventos",
         "Mais forte que a anterior: TREINAR um modelo só com dias de evento, "
         "e não apenas avaliá-lo neles. A ideia é a de um especialista — um "
         "modelo que só vê dias de divulgação deveria aprender melhor o que "
         "acontece neles. Resultado: PIOROU em 6 dos 7 que tinham treino "
         "suficiente. E a razão é direta: treinar só com dias de evento "
         "reduz o conjunto de treino a uma fração, e modelo com pouco "
         "exemplo aprende pior, não melhor."),
        ("Tentativa 4 · Só dias com tom declarado",
         "Descartar os pregões em que o FinBERT classificou tudo como neutro, "
         "ficando só com os dias em que há tom positivo ou negativo "
         "declarado. A ideia: se o tom é neutro, não há sinal a extrair. "
         "Resultado: 8 dos 10 papéis ficaram sem amostra utilizável — sobrou "
         "gente demais de fora."),
        ("A hipótese comum às quatro (faixa de cima)",
         "Todas partem do mesmo raciocínio, e ele é bom: restringir aos dias "
         "que importam deveria concentrar o sinal e elevar os índices. "
         "Qualquer pesquisador faria esse raciocínio."),
        ("O que as quatro entregaram (faixa de baixo)",
         "Todas trocaram sinal por TAMANHO DE AMOSTRA — e a amostra já era o "
         "gargalo. Na PETR4, restringir aos dias com divulgação derruba o "
         "teste de 579 para 165 pregões, e a margem de erro sobe de ±4,1 "
         "para ±7,6 pontos. O efeito procurado é de 2 a 3 pontos. É "
         "instrumento sem resolução para a pergunta."),
    ],
    39: [
        ("Coluna “O agregado”",
         "O resultado do conjunto: as 54 companhias nos três primeiros "
         "blocos, e os dez papéis nos quatro últimos. É o número que os "
         "slides anteriores mostraram."),
        ("Coluna “A PETR4”",
         "O MESMO cálculo, feito só para a PETR4. É isso que torna este "
         "slide o foco da pesquisa: a dissertação é sobre a PETR4, e os "
         "blocos anteriores reportaram médias."),
        ("Coluna “Confirma?”",
         "Se o comportamento da PETR4 segue o do agregado. Seis sim, um NÃO "
         "— e é o NÃO que importa."),
        ("Bloco 1 · Magnitude do Fato Relevante — 1,325× / 1,268× / sim",
         "Quantas vezes um dia de Fato Relevante sacode mais que um dia "
         "comum. A PETR4 fica muito perto do agregado, com p de 1,24×10⁻⁴, "
         "abaixo do limiar corrigido de 0,002778. O efeito existe nela."),
        ("Bloco 2 · Direção do Fato Relevante — −0,041% / −0,255% / sim",
         "Para onde o preço vai. Nos dois casos, nulo: o p da PETR4 é 0,0927. "
         "A divulgação não diz a direção — nem no conjunto, nem nela."),
        ("Bloco 3 · Mediana e cauda — 0,967 e 7,71 / 0,860 e 10,11 / NÃO",
         "É o único bloco que diverge, e é o mais importante. A PETR4 tem a "
         "MENOR mediana e a MAIOR cauda entre os papéis com magnitude "
         "significativa. Quer dizer: o Fato Relevante TÍPICO da PETR4 move "
         "MENOS que um dia comum dela, e o efeito médio vem de poucos "
         "episódios violentos."),
        ("Bloco 4 · Direção, melhor arranjo — 5 de 10 / −0,87 pp (±4,07)",
         "Na direção do fechamento, o melhor arranjo da PETR4 fica 0,87 ponto "
         "ABAIXO do palpite fixo dela, com margem de erro de ±4,07. "
         "Confirma o nulo."),
        ("Bloco 5 · Volatilidade GARCH × Prophet — +87,7% × −159,4%",
         "O melhor resultado da pesquisa, e vale também para a PETR4: o "
         "GARCH elimina 87,7% do erro da régua; o Prophet é pior que não "
         "fazer nada."),
        ("Bloco 6 · O FinBERT acrescenta? — menor p = 0,4684",
         "Dos quatro testes de McNemar na PETR4, o menor p é 0,4684. Não há "
         "sequer indício de que o sentimento acrescente."),
        ("Bloco 7 · Em dinheiro — +83,4% × +79,4%",
         "Comprar e segurar venceu o melhor modelo na PETR4, como em 7 dos "
         "10 papéis."),
    ],
    42: [
        ("Coluna “Hipótese”",
         "As três hipóteses como foram escritas no projeto, antes de "
         "qualquer apuração."),
        ("Coluna “Veredito”",
         "REJEITADA, SUSTENTADA ou SUSTENTADA COM RESSALVA. O veredito é "
         "sobre a hipótese, não sobre a pesquisa."),
        ("Coluna “Fundamento”",
         "A evidência que leva ao veredito, com o número que a sustenta."),
        ("“efeito médio entre −0,14 e +0,07 ponto”",
         "Vem da última coluna do slide 35. É a MÉDIA, nos dez papéis, da "
         "diferença de acurácia entre o braço COM FinBERT e o braço SEM "
         "FinBERT — em pontos percentuais. −0,14 é o valor com GARCH+SVM; "
         "+0,07, com GARCH+XGBoost. NÃO é a distância até o palpite fixo, e "
         "nenhum papel teve exatamente esse valor: é média."),
        ("“melhora em 5 de 10 papéis”",
         "Em cinco dos dez papéis o braço com FinBERT ficou acima do braço "
         "sem. Cinco em dez é exatamente o que uma moeda produz — é o "
         "argumento do slide 36."),
        ("“Granger p < 0,001”",
         "Dentro da amostra, o passado do sentimento ajuda a explicar a "
         "volatilidade além do que o passado da volatilidade já explicava. "
         "É o que sustenta H2 — mas é associação, não previsão."),
        ("“sem ganho preditivo fora da amostra”",
         "É a ressalva de H2, e ela tem duas partes. **Fora da amostra** "
         "quer dizer: nos 25% finais do período, que o modelo nunca viu no "
         "treino. Explicar o passado é fácil; acertar um dia novo é o que é "
         "difícil, e só esses dias novos contam. **Ganho preditivo** não é "
         "“o modelo prevê bem”: é o quanto o sentimento ACRESCENTA ao que o "
         "preço sozinho já previa. Esse acréscimo foi de **0,11%** — de cada "
         "R$ 100 de erro da régua de comparação, o sentimento apaga 11 "
         "centavos, sendo que a meta declarada no projeto era apagar R$ 5. E "
         "a margem dessa medida vai de −0,02% a +0,36%: como ela contém o "
         "zero, eu não posso nem afirmar que o ganho é positivo. Por isso o "
         "veredito é SUSTENTADA COM RESSALVA e não “confirmada”: dentro da "
         "amostra o tom antecede a volatilidade, com Granger abaixo de "
         "0,001; fora dela, isso não vira previsão melhor."),
    ],
    41: [
        ("Coluna “Pergunta”",
         "As quatro perguntas de pesquisa, como estão escritas na "
         "dissertação: uma principal e três secundárias."),
        ("Coluna “Resposta”",
         "A resposta em uma linha. Repare que a da Secundária 2 tem duas "
         "partes — “SIM, mas o ganho fora da amostra é desprezível” — e as "
         "duas partes importam."),
        ("Coluna “Evidência”",
         "O número que sustenta a resposta, com a amostra em que foi medido."),
        ("“1,325×”",
         "Razão de magnitude: quantas vezes um dia de evento sacode mais que "
         "um dia comum. É razão, não porcentagem de retorno."),
        ("“R²-OS +0,11% (meta: +5%)”",
         "A fração do erro da régua que o modelo elimina fora da amostra. "
         "De cada R$ 100 de erro da régua, ele apaga 11 centavos. A meta "
         "declarada no projeto era 5% — isto é, R$ 5 de cada R$ 100."),
        ("“quantílica τ=0,05: +261 bps, p=0,034”",
         "Regressão quantílica no quantil 5%, isto é, nos piores dias. "
         "261 pontos-base são 2,61 pontos percentuais de retorno."),
    ],
}

SIMPLES = {
    19: [
        "Volatilidade não é o preço subir ou descer. É o TAMANHO do sacolejo "
        "do dia, para qualquer lado. Um dia em que a ação cai 0,2% e um dia "
        "em que ela sobe 0,2% têm a mesma volatilidade.",
        "O GARCH é uma receita para estimar o sacolejo de hoje a partir de "
        "duas coisas de ontem: o tamanho do susto de ontem e o nível de "
        "tensão em que o mercado já estava. É como prever o quanto o mar vai "
        "estar agitado amanhã: olha-se a tempestade de ontem e o estado atual "
        "do mar, não o calendário.",
        "A persistência de 0,984 é a parte que vale repetir: susto grande não "
        "passa no dia seguinte. Em março de 2020 o sacolejo típico da PETR4 "
        "foi a quase 13% ao dia e levou meses para voltar ao normal de 2%.",
        "E para que isso serve na pesquisa: esse número, o sigma de ontem, é "
        "um dos poucos atributos que de fato ajudam. Ele é a parte do modelo "
        "que funciona.",
    ],
    31: [
        "A pergunta deste slide, sem jargão: “na véspera, o que precisa "
        "acontecer para que o dia seguinte seja um dia agitado?”.",
        "A resposta curta: nada funciona sozinho. Nem muita notícia sozinha, "
        "nem comunicado oficial sozinho. Só os dois juntos.",
        "Os números, em frases: normalmente, 9 em cada 100 pregões são "
        "agitados. Depois de uma noite em que não houve nada, 8 em 100 — "
        "igual. Depois de uma noite só de muito noticiário, 9 em 100 — igual. "
        "Depois de um Fato Relevante que ninguém comentou, 8 em 100 — igual. "
        "Mas depois de um Fato Relevante QUE REPERCUTIU, 16 em 100 — quase o "
        "dobro.",
        "A leitura econômica cabe numa frase: o fato precisa de repercussão "
        "para virar preço, e a repercussão precisa de fato para ter conteúdo.",
    ],
    33: [
        "Imagine que você testa 60 remédios contra uma doença, e nenhum "
        "funciona. Mesmo assim, uns três vão “parecer” funcionar, porque em "
        "60 tentativas o acaso produz coincidências. É exatamente isso que "
        "esta tabela mede.",
        "Nove dos sessenta testes pareceram bons. Três eram esperados por "
        "acaso. Quando se aplica a correção que a estatística exige para "
        "quem faz muitos testes, nenhum dos nove sobrevive.",
        "E o detalhe que mais surpreende: dos nove, oito eram piores que não "
        "fazer nada. O modelo não estava acertando mais — estava errando "
        "mais, de forma sistemática.",
        "A conclusão, portanto, não é “não conseguimos provar”. É “medimos "
        "com rigor e o efeito não está lá”. Isso tem nome: resultado nulo, e "
        "é um resultado.",
    ],
    36: [
        "Jogue uma moeda dez vezes. Vai dar cara umas cinco. Ninguém conclui "
        "daí que a moeda tem poder de previsão.",
        "É exatamente isso que acontece quando se diz “o sentimento melhorou "
        "o modelo em 5 dos 10 papéis”. Cinco em dez não é meio caminho "
        "andado: é o resultado que o acaso entrega.",
        "A conclusão honesta é que o sentimento dos comunicados, da forma "
        "como foi usado aqui, não acrescenta poder de previsão.",
        "Mas há uma segunda metade, e ela é o valor da pesquisa: o texto "
        "informa o RISCO, e isso está confirmado com 16.437 eventos e uma "
        "margem de erro praticamente nula.",
    ],
    38: [
        "A ideia das quatro tentativas, em uma frase de todo dia: “se o sinal "
        "está nos dias que têm notícia, vamos olhar só esses dias”.",
        "É um raciocínio correto. O problema é que ele tem um custo: ao "
        "escolher só os dias com notícia, sobram poucos dias — e com poucos "
        "dias a medida fica imprecisa.",
        "Uma analogia: é como tentar pesar um grão de arroz trocando uma "
        "balança de cozinha por outra balança de cozinha. O problema não é "
        "qual balança; é que nenhuma delas tem precisão para um grão.",
        "Na PETR4 o teste cai de 579 para 165 dias, e a margem de erro sobe "
        "de ±4,1 para ±7,6 pontos. O efeito procurado é de 2 a 3 pontos. O "
        "instrumento não tem resolução para a pergunta — e saber disso É o "
        "resultado.",
    ],
    39: [
        "Este é o slide que responde “e a PETR4, que é o tema do título?”.",
        "Em seis dos sete blocos, ela se comporta como o conjunto: a notícia "
        "faz o preço sacudir, não diz para onde ele vai, o sentimento não "
        "acrescenta, e a volatilidade é previsível.",
        "No sétimo, ela diverge — e é o mais interessante. Entre os papéis "
        "com efeito significativo, a PETR4 é o mais extremo: o comunicado "
        "típico dela mexe MENOS que um dia comum, e o efeito médio vem de uns "
        "poucos episódios violentos.",
        "Em linguagem simples: a PETR4 é um ativo que fica quieto e de repente "
        "explode. A dissertação escolheu justamente esse ativo — e isso "
        "ajuda a explicar por que prever o dia a dia dela falhou de forma tão "
        "limpa. Quando o efeito vive nos extremos, a média de cada dia quase "
        "não se mexe.",
    ],
    41: [
        "R²-OS é uma nota de prova, e a prova é comparativa.",
        "Funciona assim: existe um jeito bobo de prever — repetir o último "
        "valor conhecido. Esse jeito bobo erra uma certa quantidade. O "
        "modelo também erra. O R²-OS pergunta: de todo o erro do jeito bobo, "
        "que fração o modelo conseguiu eliminar?",
        "+87% quer dizer que o modelo apagou 87 de cada 100 reais de erro — é "
        "o que o GARCH faz com a volatilidade, e é excelente. +0,11% quer "
        "dizer que ele apagou 11 CENTAVOS de cada 100 reais — é o que o "
        "sentimento acrescenta, e é desprezível. Negativo quer dizer que o "
        "modelo errou MAIS que o jeito bobo.",
        "E por que 0,11% e não outro valor: porque foi o que a medida deu. "
        "O valor cheio é 0,114%. As outras três configurações testadas deram "
        "0,089%, −0,166% e 0,32% — e nenhuma é significativa. A meta que eu "
        "declarei no projeto era 5%.",
    ],
    42: [
        "Três hipóteses, três vereditos, e eu não escondo o que foi "
        "rejeitado.",
        "H1 dizia que o sentimento melhoraria a previsão de DIREÇÃO. Não "
        "melhorou: está rejeitada, e o fundamento é que o efeito médio é "
        "praticamente zero e a melhora ocorre em metade dos papéis — o "
        "padrão de uma moeda.",
        "H2 dizia que o sentimento ANTECEDE a volatilidade. Está sustentada, "
        "com ressalva: a associação existe e é forte dentro da amostra, mas "
        "não vira ganho de previsão em dias novos.",
        "H3 dizia que há VIÉS DE NEGATIVIDADE — que o mercado reage mais a "
        "notícia ruim que a boa. Está sustentada: o efeito se concentra nos "
        "piores dias e enfraquece no meio da distribuição.",
    ],
    43: [
        "Este slide é o que mais protege o trabalho, e por isso ele voltou "
        "para o corpo da apresentação.",
        "A lógica é simples: toda pesquisa tem limites. Se eu os declaro, "
        "eles viram rigor. Se a banca os encontra primeiro, viram falha.",
        "São quatro, e eu as digo em quatro frases: o alvo é o dia inteiro e "
        "o mercado pode reagir em minutos; o modelo que lê o tom das notícias "
        "acerta 58% contra um gabarito humano, o que é pouco; o tom entra "
        "como um número só por dia, quando poderia entrar como 768; e a "
        "amostra tem recortes que nós mesmos escolhemos.",
    ],
}

APROFUNDA = {
    36: ("O QUE É “p = 1,2 × 10⁻⁵³” — como ler, e onde ele entra", [
        "**Como se lê o número.**  “1,2 × 10⁻⁵³” é notação científica. O "
        "expoente negativo diz quantas casas a vírgula anda para a esquerda: "
        "o número é 0,000…0012, com cinquenta e dois zeros antes do 12. É um "
        "número absurdamente pequeno, e escrevê-lo por extenso ocuparia três "
        "linhas — por isso a notação.",
        "**O que ele é.**  É um valor de p. E o valor de p responde sempre à "
        "mesma pergunta, que vale decorar nesta forma: “SE o efeito que eu "
        "acho ter encontrado não existisse de verdade, qual seria a chance de "
        "os dados saírem tão extremos quanto saíram, só por sorte do "
        "sorteio?”",
        "**O que ele mede aqui, especificamente.**  Este p vem do estudo de "
        "evento com 16.437 divulgações. A hipótese testada é: *o dia de Fato "
        "Relevante sacode exatamente tanto quanto um dia comum* — ou seja, a "
        "razão de magnitude seria 1,000. O que se observou foi 1,325. O p diz "
        "qual seria a chance de observar 1,325, ou algo ainda mais distante "
        "de 1, se a verdade fosse 1,000. A resposta: 1,2 em 10⁵³.",
        "**Para dar escala.**  10¹⁸ já é maior que o número de segundos "
        "desde o Big Bang. 10⁵³ é incomparavelmente maior. Na prática, isso "
        "não é “improvável”: é “não acontece”.",
        "**Por que ele é tão pequeno.**  Por duas razões somadas, e eu as "
        "digo juntas para não parecer que o número é mágica. Primeira, o "
        "efeito é real e razoavelmente grande — 32,5% a mais de sacolejo. "
        "Segunda, e tão importante quanto, a amostra é enorme: 16.437 "
        "eventos. Em amostras grandes, até efeitos pequenos produzem p "
        "minúsculos. Por isso eu nunca apresento o p sozinho: apresento o p "
        "**junto da magnitude**, que é 1,325×.",
        "**Onde ele entra na pesquisa, e por que está NESTE slide.**  Este "
        "slide trata do resultado negativo: o sentimento não acrescenta à "
        "previsão de direção. O p de 1,2 × 10⁻⁵³ aparece no último bloco "
        "porque ele é a âncora da outra metade da tese. A frase que eu digo "
        "é: “a tese central não depende disso — a tese é que o texto informa "
        "o RISCO, não a DIREÇÃO, e essa metade está confirmada com 16.437 "
        "eventos e p de 1,2 × 10⁻⁵³”. Ele está ali para impedir que a banca "
        "leia o slide como “a pesquisa não achou nada”.",
        "**O que o p NÃO é, e a banca pode cobrar.**  Ele não é a "
        "probabilidade de a minha conclusão estar certa. Ele não é a "
        "probabilidade de a hipótese nula ser verdadeira. Ele é a "
        "probabilidade dos DADOS, calculada SUPONDO que a hipótese nula seja "
        "verdadeira. Inverter essas duas coisas é o erro mais comum com "
        "valores de p, e responder corretamente a isso vale pontos.",
    ]),
    41: ("O QUE É O R²-OS, PASSO A PASSO — e por que 0,11% e não outro número", [
        "**O nome.**  R² fora da amostra, ou *out-of-sample R²*. “Fora da "
        "amostra” é a parte que importa: ele é medido em dias que o modelo "
        "NUNCA viu, nem no treino nem na validação.",
        "**A conta, em três passos.**  (1) Escolhe-se uma régua: um modelo "
        "de referência, deliberadamente simples. Aqui é a *ingênua ancorada* "
        "— prever que hoje será igual ao último valor conhecido. (2) Mede-se "
        "o erro total da régua nos dias de teste, e o erro total do modelo "
        "nos mesmos dias. (3) R²-OS = 1 − (erro do modelo ÷ erro da régua). "
        "Se o modelo erra metade do que a régua erra, o R²-OS é 50%.",
        "**Como se lê o sinal.**  Positivo = o modelo é melhor que a régua. "
        "Zero = empate. **Negativo = o modelo é PIOR que não fazer nada** — e "
        "isso acontece de verdade nesta pesquisa: o Prophet dá até −264,8%.",
        "**Para que ele serve, e por que não basta a acurácia.**  Porque "
        "volatilidade não é “subiu ou desceu”: é um número contínuo. Não dá "
        "para contar acertos; é preciso medir a distância entre o previsto e "
        "o realizado. O R²-OS faz isso e ainda traz embutida a comparação com "
        "um adversário, que é a regra da pesquisa inteira.",
        "**Onde ele aparece, em dois lugares que NÃO se misturam.**  Primeiro, "
        "no slide 34: o GARCH prevê a volatilidade da PETR4 com R²-OS de "
        "**+87,7%** contra a régua ingênua. Isso é o melhor resultado do "
        "trabalho. Segundo, aqui, na Secundária 2: acrescentar o SENTIMENTO a "
        "um modelo que já tem a volatilidade rende **+0,11%**. São duas "
        "perguntas diferentes, com réguas diferentes. Confundi-las seria "
        "dizer que o sentimento explica 87% da volatilidade, o que é falso.",
        "**Por que 0,11%, e por que não outro valor.**  Porque foi o que a "
        "medida deu nessa configuração: volatilidade ANORMAL (descontado o "
        "movimento do mercado), em TODOS os dias, nos dez papéis em painel. O "
        "valor cheio é 0,114%. Eu reporto essa configuração porque é a de "
        "maior amostra. As outras três testadas deram 0,089% (volatilidade "
        "bruta, todos os dias), −0,166% (bruta, só dias com comunicado) e "
        "0,32% (anormal, só dias com comunicado) — e nenhuma delas é "
        "significativa. Nenhum valor foi escolhido por conveniência: os "
        "quatro estão reportados.",
        "**Por que 0,11% é “desprezível” e não “positivo”.**  Por duas "
        "razões. A primeira é o tamanho: 0,11% de redução de erro é, em "
        "dinheiro, onze centavos em cem reais. A segunda, e decisiva, é a "
        "incerteza: o intervalo de confiança de 95% vai de −0,02% a +0,36%, "
        "com p de 0,116. O intervalo **contém o zero**. Portanto eu não posso "
        "nem sequer afirmar que o ganho é positivo. Daí a resposta na tabela "
        "ser “SIM, mas o ganho fora da amostra é desprezível”, e não “SIM”.",
        "**A meta de 5%.**  Esse número não foi inventado depois: é a meta "
        "declarada no projeto de pesquisa, antes de qualquer apuração. "
        "Declarar a meta antes e reportar que ela não foi atingida é o "
        "contrário de ajustar a régua ao resultado — e eu digo isso à banca "
        "com essas palavras.",
    ]),
    42: ("OS DOIS NÚMEROS DE H1 E A FRASE DA MARGEM DE ERRO", [
        "*“Efeito médio entre −0,14 e +0,07 ponto” — o que é.**  São duas "
        "médias, vindas da última coluna do slide 35. Para cada um dos dez "
        "papéis calcula-se a diferença de acurácia entre o braço COM o "
        "FinBERT e o braço SEM o FinBERT, em pontos percentuais; depois "
        "tira-se a média dos dez. Com GARCH+SVM essa média é **−0,14 ponto**; "
        "com GARCH+XGBoost, **+0,07 ponto**. Os dois extremos definem a "
        "faixa.",
        "**O que esses números NÃO são.**  Não são a distância até o palpite "
        "fixo — essa distância está na coluna “Ganho” do slide 32, e vai de "
        "−1,90 a +5,35 pontos. E não são o valor de nenhum papel: são média, "
        "e nenhum dos dez teve exatamente −0,14 nem exatamente +0,07.",
        "**Por que a média, e não o melhor caso.**  Porque reportar o melhor "
        "dos dez seria escolher o resultado depois de vê-lo. A média dos dez, "
        "com os dez reportados individualmente no slide 32, é a forma honesta "
        "— e ela mostra o essencial: o efeito muda de SINAL conforme o "
        "modelo. Um efeito que é negativo com SVM e positivo com XGBoost, "
        "ambos perto de zero, é ruído.",
        "**Nota de leitura.**  Nas anotações da mentoria o valor aparece "
        "como “+0,17”; o número correto, na tabela e no slide, é **+0,07**.",
        "**A frase da margem de erro, destrinchada.**  “Com 579 pregões de "
        "teste por papel, a margem de erro de 95% é de ±4,1 pontos. Dobrar a "
        "janela de teste a levaria para ±2,9 pontos — e nenhum efeito medido "
        "na pesquisa chega perto de 2,9 pontos.”",
        "Parte 1 — **o que é a margem de erro.**  Quando se mede a acurácia "
        "em 579 pregões, o número obtido não é exato: ele tem uma faixa de "
        "incerteza em volta. Com 579 observações, essa faixa é de cerca de "
        "4,1 pontos percentuais para cada lado. Quer dizer: uma diferença "
        "menor que 4,1 pontos não se distingue de ruído, por melhor que seja "
        "o modelo.",
        "Parte 2 — **por que “dobrar a janela” leva a ±2,9.**  Porque a "
        "margem de erro encolhe com a RAIZ do número de observações, não com "
        "o número. Dobrar a amostra divide a margem por raiz de 2, que é "
        "1,414: 4,1 ÷ 1,414 = 2,9. É aritmética, não estimativa.",
        "Parte 3 — **o que a frase responde.**  Ela antecipa a pergunta mais "
        "óbvia da banca: “e se vocês tivessem mais dados?”. A resposta é: "
        "mesmo com o DOBRO de pregões de teste, a margem continuaria em 2,9 "
        "pontos — e o maior efeito que a pesquisa mediu (o da ABEV3, +5,35) é "
        "a única exceção, com 11 Fatos Relevantes em nove anos. Os efeitos "
        "típicos estão entre −1,90 e +2,25 pontos, todos dentro de 2,9. "
        "Portanto: **o corte dos dados não é o que separa o fracasso do "
        "sucesso.** A conclusão não mudaria.",
        "Parte 4 — **como eu digo isso em voz alta, em uma frase.**  “Nem "
        "com o dobro de dias de teste a conclusão mudaria: a imprecisão do "
        "instrumento continuaria maior que o efeito que a gente procura.”",
    ]),
    31: ("O QUE É “SIGNIFICÂNCIA”, NO PÉ DA LETRA", [
        "**A palavra engana.**  Em português corrente, “significativo” quer "
        "dizer “importante”, “grande”. Em estatística, não quer dizer nada "
        "disso. Quer dizer apenas: *o valor de p ficou abaixo do limiar que "
        "eu adotei antes de olhar os dados*.",
        "**O que o limiar significa.**  Adotar 5% é dizer: “eu aceito "
        "correr 5% de risco de chamar de achado uma coincidência”. Não é uma "
        "lei da natureza; é uma convenção, e ela é discutível — por isso a "
        "pesquisa também reporta o limiar corrigido por Bonferroni.",
        "**Como a quinta coluna traduz isso.**  Em vez de deixar o leitor "
        "converter mentalmente, a coluna responde à pergunta de interesse: "
        "*isto pode ser só acaso?* Para as três primeiras linhas, a resposta "
        "é “sim, perfeitamente” — p de 0,517, 0,560 e 0,714, todos altos. "
        "Para a quarta, “não” — p de 0,00015.",
        "**Dois cuidados que a banca pode cobrar.**  Primeiro: significância "
        "não é tamanho. Um efeito minúsculo fica significativo numa amostra "
        "enorme. Por isso a tabela traz o lift (1,67×) ao lado do p: o lift "
        "é o tamanho, o p é a confiança. Segundo: as três primeiras linhas "
        "não provam que o efeito é zero — provam que, com 292, 596 e 92 "
        "noites, não foi possível distingui-lo de zero. Ausência de evidência "
        "não é evidência de ausência, e eu digo isso explicitamente quando a "
        "amostra é pequena, como nas 92 noites da terceira linha.",
    ]),
}

PERGUNTAS = {
    19: [
        ("Esse slide é mesmo necessário numa apresentação de 15 minutos?",
         "É. Duas das três hipóteses da pesquisa são sobre volatilidade, e o "
         "melhor resultado do trabalho — o R²-OS de 87,7% contra o Prophet — "
         "só faz sentido para quem sabe o que o GARCH produz. Sem este slide, "
         "o slide de resultado vira um número sem referente."),
        ("Por que GARCH e não uma rede neural para a volatilidade?",
         "Porque o GARCH opera sobre o dado da véspera, em vez de projetar "
         "tendência — e o slide do Prophet mostra o que acontece com um "
         "modelo que projeta. Além disso, a pesquisa tem um achado colateral "
         "nessa direção: reancorar a previsão todos os dias vale de +90% a "
         "+94% de R²-OS, muito mais do que trocar de família de modelo."),
        ("Os parâmetros valem para a base atual?",
         "Os coeficientes da Tabela 4 foram estimados na janela de 2018 a "
         "2025, e a série mostrada é a da base atual, de 2016 a 2026. Eu "
         "declaro isso na própria linha de escopo do slide. A reestimação na "
         "base atual está prevista antes da defesa e não deve alterar a "
         "leitura qualitativa: persistência alta é um fato estilizado da "
         "série, não um achado desta estimação em particular."),
    ],
    31: [
        ("A terceira linha tem só 92 noites. Isso não é pouco?",
         "É pouco, e eu declaro: com 92 noites o teste teria pouca força para "
         "detectar um efeito pequeno mesmo que ele existisse. O que a linha "
         "mostra é que Fato Relevante sem nenhuma repercussão é raro — e é "
         "justamente por isso que a quarta linha, com 300 noites, é a que "
         "carrega o argumento."),
        ("Por que o alvo é “dia excepcional” e não “acima da média”?",
         "Porque “acima da média da semana” foi tentado e não funcionou em "
         "nada. Quando o alvo mudou para “entrar no topo 10% de "
         "volatilidade”, apareceu sinal. Essa é a lição metodológica do "
         "rodapé: num fenômeno de cauda, a escolha do ALVO importa mais que a "
         "escolha do modelo. E eu relato o resultado sempre como previsão de "
         "evento extremo, nunca como “acima da média”."),
    ],
    33: [
        ("Bonferroni não é conservador demais?",
         "É o mais conservador dos procedimentos de comparação múltipla, e "
         "foi escolhido exatamente por isso. Num trabalho que conclui um "
         "NULO, usar a correção mais exigente fortalece a conclusão em vez de "
         "enfraquecê-la. E há um argumento que dispensa a correção: dos nove "
         "testes que passaram pela régua usual, oito estavam ABAIXO do "
         "palpite fixo — isso não depende de correção nenhuma."),
        ("A ABEV3 não é uma evidência a favor?",
         "Não, e por dois motivos. Primeiro, o p dela é 0,0100, muito acima "
         "do limiar corrigido de 0,000833. Segundo, a ABEV3 tem 11 Fatos "
         "Relevantes em nove anos: é significância construída sobre quase "
         "nada. Se eu a apresentasse como achado, estaria fazendo exatamente "
         "o que esta tabela existe para desmontar."),
    ],
    38: [
        ("“Especialista em eventos” — o que exatamente é isso?",
         "É treinar um modelo usando SÓ os pregões em que houve divulgação na "
         "véspera, em vez de todos os pregões. A ideia é a de um "
         "especialista: um modelo que só vê dias de evento deveria aprender "
         "melhor o que acontece neles. Piorou em 6 dos 7 papéis com treino "
         "suficiente, e a razão é direta — treinar só com dias de evento "
         "reduz o conjunto de treino a uma fração, e modelo com pouco exemplo "
         "aprende pior."),
        ("“Filtro de relevância” — filtro de quê, exatamente?",
         "Das notícias de imprensa. Em vez de usar todas as manchetes do dia, "
         "usar só as que mencionam o ativo diretamente, pelos termos da "
         "taxonomia. A hipótese era que notícias de macroeconomia estivessem "
         "diluindo o sinal da empresa. O resultado foi 52,11%, idêntico ao "
         "sem filtro: o ruído removido não estava atrapalhando."),
        ("Quatro tentativas negativas não indicam que o desenho está errado?",
         "Indicam que o desenho tem um limite, e ele foi MEDIDO. As quatro "
         "falham pela mesma razão, e isso é informativo: todas trocam sinal "
         "por tamanho de amostra, e a amostra já era o gargalo. Um padrão de "
         "falha único e explicado é mais forte que quatro falhas "
         "independentes — é o que permite dizer que o limite é a raridade do "
         "evento, e não a modelagem."),
    ],
    39: [
        ("Por que a PETR4 merece um slide só para ela?",
         "Porque é o ativo do título. Todos os blocos anteriores reportam "
         "agregados — 54 companhias ou dez papéis — e um agregado pode "
         "esconder o comportamento de um papel específico. Este slide mostra "
         "que não esconde: em seis de sete blocos a PETR4 acompanha o "
         "conjunto."),
        ("E o bloco em que ela diverge, não enfraquece a pesquisa?",
         "Enfraquece a generalização, e eu declaro isso sem esperar a "
         "pergunta. A PETR4 tem a menor mediana e a maior cauda entre os "
         "papéis com magnitude significativa: a dissertação elegeu justamente "
         "o ativo em que o efeito é mais concentrado na cauda. Mas isso não "
         "é escolha a posteriori — a PETR4 está no título, fixada antes de "
         "qualquer apuração, e os outros nove estão integralmente "
         "reportados."),
        ("Por que não há um número da PETR4 no bloco do painel?",
         "Porque o painel treina um modelo ÚNICO sobre as dez ações "
         "empilhadas. Não existe “o número da PETR4” ali. O que existe é o "
         "beta dela, 1,366, usado para descontar o Ibovespa. Reportar um "
         "valor seria inventar uma desagregação que o desenho não produz."),
    ],
    41: [
        ("A meta de 5% não foi definida depois, para justificar o resultado?",
         "Não. Está no projeto de pesquisa, antes de qualquer apuração. "
         "Declarar a meta antes e reportar que ela não foi atingida é o "
         "oposto de ajustar a régua ao resultado."),
        ("Se o R²-OS é positivo, por que não dizer que H2 se confirma?",
         "Porque o intervalo de confiança de 95% vai de −0,02% a +0,36% e "
         "contém o zero, com p de 0,116. Eu não posso afirmar sequer que o "
         "ganho é positivo. A formulação honesta é a que está na tabela: "
         "sim, o tom antecipa o risco dentro da amostra, mas o ganho fora "
         "dela é desprezível."),
    ],
    43: [
        ("Por que trazer este slide de volta ao corpo, se o tempo é curto?",
         "Porque declarar a limitação antes que a banca a encontre é a "
         "postura que mais protege o trabalho — e porque, refeito em quatro "
         "cartões, ele leva quarenta segundos. Um slide de limitações "
         "ausente é a primeira coisa que um arguidor nota."),
        ("Qual dessas quatro mais ameaça a conclusão?",
         "A segunda. Se o rótulo de sentimento é ruidoso — 58% de acerto, "
         "kappa 0,371 — parte do nulo de direção pode ser ruído de medida, e "
         "não ausência de sinal. Eu não escondo isso: é justamente por isso "
         "que a continuidade proposta é trocar o rótulo pelo embedding."),
    ],
}
