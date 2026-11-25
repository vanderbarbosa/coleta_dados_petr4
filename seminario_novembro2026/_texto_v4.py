# -*- coding: utf-8 -*-
# ==============================================================================
#  _texto_v4.py — o texto acrescentado ao documento de explicacao em 25/11/2026.
#
#  Fica em modulo proprio por dois motivos: o gerador ja tem 2.000 linhas, e
#  este texto responde a um pedido especifico, que vale registrar literalmente:
#
#     "preciso em toda explicacao saber explicar como se fosse para pessoas que
#      nao sao de TI, temos pessoas de varias areas entao eu preciso explicar
#      tecnicamente e em uma linguagem mais acessivel para quem nao tem
#      conhecimento tecnico, dessa forma facilita tambem minha compreensao"
#
#  Dai o GLOSSARIO (cada termo tecnico do deck em uma frase de portugues comum)
#  e as secoes 'simples' e 'colunas' dos blocos de slide.
#
#  Nenhum numero aqui e novo: todos ja aparecem no deck e foram conferidos por
#  conferir_deck_mentoria.py contra os JSON de CVM/dados/.
# ==============================================================================

GLOSSARIO = [
    ("Acurácia",
     "A porcentagem de vezes que o modelo acertou. Se ele opinou sobre 579 "
     "pregões e acertou 300, a acurácia é 51,8%."),
    ("Palpite fixo / classe majoritária",
     "O adversário de todo modelo de direção nesta pesquisa. É apostar sempre "
     "no lado que mais aconteceu naquele papel, sem ler nada. Se 53% dos "
     "pregões da PETR4 foram de alta, quem apostar sempre em alta acerta 53%. "
     "O modelo só vale alguma coisa se superar isso — e não os 50%."),
    ("Régua ingênua ancorada",
     "O mesmo papel de adversário, mas na volatilidade: prever que hoje será "
     "igual ao último valor conhecido. É o que se faz sem modelo nenhum."),
    ("Precisão",
     "Das vezes em que o modelo disse “vai subir”, quantas de fato subiram."),
    ("Revocação (recall)",
     "Dos pregões que de fato subiram, quantos o modelo conseguiu apontar."),
    ("F1",
     "Uma média que equilibra precisão e revocação. Cuidado: um modelo que diz "
     "“sobe” quase sempre tem F1 alto por artefato, não por mérito — é o que "
     "acontece com o SVM no slide de direção da PETR4."),
    ("AUC",
     "A capacidade de ORDENAR. Dado um pregão de alta e um de baixa, é a "
     "chance de o modelo dar nota maior ao de alta. 0,50 é o cara-ou-coroa; "
     "1,00 é perfeito. Na pesquisa, todas ficam entre 0,48 e 0,52."),
    ("Valor de p",
     "Responde a UMA pergunta: “se o efeito que eu acho ter encontrado não "
     "existisse, qual seria a chance de os dados saírem tão extremos quanto "
     "saíram, só por sorte do sorteio?”. p pequeno = seria muito improvável "
     "por acaso. O que o p NÃO é: a probabilidade de a conclusão estar certa."),
    ("Significativo",
     "Quer dizer apenas “com p abaixo do limiar adotado”. Não quer dizer "
     "“importante”, nem “grande”. Um efeito minúsculo pode ser significativo "
     "numa amostra enorme, e um efeito grande pode não ser significativo numa "
     "amostra pequena."),
    ("1,2 × 10⁻⁵³",
     "Notação científica: o número 1,2 seguido de 53 casas decimais à esquerda "
     "— 0,000…0012, com 52 zeros. É um p, e quer dizer que o acaso "
     "praticamente não produz um resultado assim. Para comparar: 10¹⁸ já é "
     "mais que o número de segundos desde o Big Bang."),
    ("Bonferroni",
     "A correção para quem faz muitos testes. Se eu aceito 5% de risco em cada "
     "teste e faço 132 testes, espero uns 7 “achados” falsos só por "
     "aritmética. Bonferroni divide o limiar pelo número de testes: "
     "0,05 ÷ 132 = 0,000379. Só passa quem for mais forte do que isso."),
    ("Teste binomial",
     "A conta que responde “esse número de acertos poderia sair de uma moeda "
     "viciada no palpite fixo?”. É o teste usado contra a classe majoritária."),
    ("Teste de McNemar",
     "O teste pareado. Compara dois modelos nos MESMOS dias, e olha só os dias "
     "em que eles discordam. É ele que responde “o texto acrescenta?”."),
    ("Granger-causa",
     "Nome infeliz: não significa causa de verdade. Significa “o passado de A "
     "ajuda a prever B, além do que o passado de B já previa”. É uma relação "
     "de precedência temporal, não de causalidade."),
    ("Intervalo de confiança de 95% (IC95)",
     "A faixa de valores compatível com os dados. Se o intervalo contém o "
     "zero, não dá para afirmar que o efeito é diferente de zero."),
    ("Margem de erro de ±4,1 pontos",
     "É a meia-largura do IC95. Com 579 pregões de teste, uma diferença menor "
     "que 4,1 pontos percentuais não se distingue de ruído."),
    ("Pontos percentuais (pp)",
     "A diferença entre duas porcentagens. De 50% para 52% são 2 pontos "
     "percentuais — e não “2%”, que seria de 50% para 51%."),
    ("Pontos-base (bps)",
     "Um centésimo de ponto percentual. 261 bps = 2,61 pontos percentuais."),
    ("Bootstrap em blocos de data",
     "Um jeito de medir incerteza reembaralhando os próprios dados. Sorteiam-"
     "se DATAS inteiras, com reposição, levando junto os dez papéis daquele "
     "dia, e repete-se duas mil vezes. Em blocos de data porque os dez papéis "
     "sobem e descem juntos (correlação 0,486): tratá-los como independentes "
     "fingiria dez vezes mais informação do que existe."),
    ("R²-OS (fora da amostra)",
     "A fração do erro da régua que o modelo elimina, em dias que ele nunca "
     "viu. +87% = de cada R$ 100 de erro da régua, o modelo apaga 87. "
     "NEGATIVO = o modelo é pior que não fazer nada."),
    ("Retorno bruto × retorno anormal",
     "Bruto é “o preço subiu?”. Anormal é “subiu mais do que se esperava "
     "DELE, dado o que o Ibovespa fez?”. Se o índice sobe 2% e a PETR4 sobe "
     "1%, o bruto diz “subiu” e o anormal diz “decepcionou”."),
    ("Beta (β)",
     "Quanto o papel amplifica o índice. O da PETR4 é 1,366: quando o "
     "Ibovespa anda 1%, espera-se que ela ande 1,366%. É o que se desconta "
     "para obter o retorno anormal."),
    ("Modelo de mercado",
     "A conta que usa o beta para separar o que foi do mercado inteiro do que "
     "foi da empresa. É a base do estudo de evento."),
    ("Estudo de evento",
     "O método clássico de finanças: marca-se a data do anúncio e mede-se o "
     "que o preço faz na janela ao redor dela, descontado o mercado."),
    ("Janela de estimação",
     "O período ANTES do evento usado para calibrar o que seria o "
     "comportamento normal do papel. Aqui são 120 pregões — e é ela que "
     "obriga a base de preços a começar em 06/2017."),
    ("Volatilidade",
     "O tamanho do sacolejo do preço, sem olhar se foi para cima ou para "
     "baixo. Não é o retorno: é a agitação."),
    ("GARCH(1,1)",
     "O modelo que estima a volatilidade de hoje a partir do susto de ontem e "
     "da tensão de ontem. Serve porque dia agitado chama dia agitado."),
    ("Agrupamento de volatilidade",
     "O fato de a turbulência vir em blocos de semanas, e a calma também. É o "
     "que o gráfico do slide do GARCH mostra."),
    ("Persistência (α + β)",
     "Quanto tempo o susto demora a passar. 0,984 é alto: metade de um choque "
     "ainda está no preço 43 pregões depois."),
    ("Caudas pesadas / curtose",
     "Dias extremos acontecem muito mais do que a curva de sino prevê. A "
     "curtose da PETR4 é 28,24 contra 3 da normal."),
    ("Efeito de cauda",
     "Quando a média de um fenômeno é puxada por poucos casos violentos. "
     "Metade dos Fatos Relevantes sacode MENOS que um dia comum; o efeito "
     "médio vem do 1% mais extremo."),
    ("Regressão quantílica",
     "Em vez de explicar a média, explica os extremos — o quantil 5% são os "
     "piores dias. É o que mostra o viés de negatividade."),
    ("FinBERT-PT-BR",
     "O modelo de linguagem que lê um texto em português e devolve "
     "positivo/neutro/negativo com um grau de confiança."),
    ("Embeddings",
     "A representação rica de um texto: 768 números em vez de um só. Nunca "
     "foram testados nesta pesquisa, e são a principal continuidade proposta."),
    ("Data Fusion",
     "Juntar informações de naturezas diferentes — texto, risco e preço — num "
     "único vetor por pregão, que entra no classificador."),
    ("Defasado em t−1",
     "Tudo o que entra na previsão de hoje é de ONTEM. É a salvaguarda contra "
     "usar informação do futuro."),
    ("Divisão cronológica 60 / 15 / 25",
     "Os 60% mais antigos dos pregões para treinar, os 15% seguintes para "
     "validar e os 25% finais para testar — nessa ordem, sem embaralhar "
     "datas. Embaralhar treinaria o modelo com pregões posteriores aos que "
     "ele deve prever."),
    ("Walk-forward",
     "Protocolo em que se repete treino e teste em janelas sucessivas. NÃO é "
     "o protocolo principal desta pesquisa: aparece só como verificação de "
     "robustez (oito janelas, 52,40%)."),
    ("Kappa (κ)",
     "A concordância entre dois avaliadores, descontado o acaso. O 0,371 do "
     "FinBERT contra o conjunto-ouro humano é concordância “razoável”, não "
     "boa — e por isso o rótulo de sentimento é declarado ruidoso."),
    ("Resultado nulo",
     "Não achar efeito, depois de procurar bem. É um resultado, não um "
     "fracasso — desde que o desenho tivesse força para achar o efeito caso "
     "ele existisse, o que aqui é discutido na margem de erro."),
]


# ══════════════════════════════════════════════════════════════════════════
#  OS SLIDES DE RESERVA — 50 a 57
#  Cada um e (numero, titulo, quando_usar, diz, falar, perguntas)
# ══════════════════════════════════════════════════════════════════════════
RESERVA_BLOCOS = [
    (50, "Coleta com data e hora (WordPress REST API)",
     "Use se perguntarem COMO as notícias foram coletadas, ou se duvidarem de "
     "que há hora de publicação confiável.",
     "O método de coleta do corpus de imprensa: a interface pública do "
     "WordPress dos cinco portais, que devolve o histórico completo com hora "
     "de publicação em Brasília e em UTC.",
     ["Três serviços foram tentados antes e falharam: o GDELT passou a "
      "bloquear por excesso de requisições, uma API comercial só cobre os "
      "trinta dias mais recentes, e o serviço de cotações impunha limite de "
      "requisição.",
      "A descoberta foi que portais de economia rodam sobre WordPress e expõem "
      "/wp-json/wp/v2/posts, que devolve 'date' e 'date_gmt' de graça e sem "
      "janela curta.",
      "Isso resolveu o problema que havia comprometido a etapa de "
      "qualificação: sem hora, não há recorte das 17h, e sem recorte das 17h a "
      "previsão usa informação do futuro."],
     [("Por que cinco portais, e não um?",
       "Para não depender de uma linha editorial única. A fonte fica "
       "registrada em cada notícia, o que permite verificar se algum resultado "
       "é efeito de um portal específico."),
      ("Raspagem de tela não seria mais simples?",
       "Seria mais frágil e juridicamente mais delicada. A interface "
       "/wp-json é pública e documentada pelo próprio WordPress, e devolve "
       "dado estruturado — inclusive o horário, que a página renderizada "
       "muitas vezes não traz com precisão.")]),

    (51, "Arquitetura em 5 etapas",
     "Use se pedirem o pipeline passo a passo, em palavras, em vez da figura.",
     "As cinco etapas do pipeline — coleta, sentimento, risco, fusão e "
     "classificação — mais a regra de marcação temporal.",
     ["Eu leio as cinco etapas em sequência e paro na marcação temporal, que é "
      "a que responde à pergunta sobre vazamento de informação.",
      "Atenção: este slide foi CORRIGIDO em 25/11/2026. A versão anterior "
      "dizia 'validação walk-forward' e citava só o XGBoost — ambos errados "
      "em relação ao protocolo executado, que é a divisão cronológica 60/15/25 "
      "com SVM-RBF e XGBoost lado a lado."],
     [("Por que dois classificadores, e não um?",
       "Porque a conclusão é um nulo, e um nulo obtido com um só modelo é "
       "frágil. Com dois famílias diferentes — margem máxima e árvores "
       "impulsionadas — dando o mesmo resultado, a conclusão deixa de ser "
       "sobre o modelo e passa a ser sobre o dado.")]),

    (52, "Fusão de Dados e Predição da Direção",
     "Use se perguntarem o que exatamente significa “Data Fusion” aqui.",
     "A definição operacional da fusão: sentimento, risco, retorno e "
     "categorias temáticas concatenados num único vetor por pregão, todos "
     "defasados em t−1.",
     ["Data Fusion, neste trabalho, não é metáfora: é literalmente a "
      "concatenação de atributos de naturezas diferentes num vetor só.",
      "E a pergunta do estudo é direta: esse vetor fundido prevê melhor do que "
      "usar apenas os preços? A resposta, na direção, é não."],
     [("Fusão tardia (late fusion) não seria melhor?",
       "Possivelmente. O que foi testado é a fusão precoce, por concatenação "
       "de atributos. Treinar um modelo por fonte e combinar as saídas é uma "
       "variante não testada, e está registrada entre os trabalhos futuros.")]),

    (53, "Notícias Divergentes no Mesmo Pregão",
     "Use se perguntarem o que se faz quando há notícia positiva e negativa no "
     "mesmo dia.",
     "A regra de agregação diária: a polaridade de cada texto é ponderada pela "
     "confiança do modelo, e o saldo forma um índice por pregão.",
     ["A pergunta é legítima e eu a respondo com a fórmula: soma de "
      "(polaridade × confiança) dividida pela soma das confianças.",
      "Uma manchete classificada como negativa com 95% de confiança pesa mais "
      "que uma classificada como negativa com 55%.",
      "E eu declaro a limitação junto: isso produz UM número por pregão. É "
      "exatamente a representação que a continuidade proposta pretende "
      "substituir pelos embeddings."],
     [("Ponderar pela confiança não é arbitrário?",
       "É uma escolha, e ela foi testada. O experimento de revisão da "
       "ponderação está no capítulo de experimentos: a ponderação por "
       "confiança não alterou materialmente o resultado em relação à média "
       "simples.")]),

    (54, "Algoritmo 1 — construção da base diária",
     "Use se a banca quiser ver a construção da base, e não só a modelagem. O "
     "Algoritmo 2, que está no corpo, cobre a parte de decisão e julgamento.",
     "O pseudocódigo da construção da base diária: categorização, sentimento, "
     "recorte das 17h, índice diário, log-retorno, volatilidade e rótulo.",
     ["Eu leio as linhas 1 a 5 como o tratamento do texto, e as 6 a 12 como a "
      "montagem do pregão.",
      "A linha 4 é a que responde sobre vazamento: notícia das 17h em diante "
      "conta para o pregão SEGUINTE.",
      "A linha 11 é a que responde sobre o vetor: tudo em t−1."],
     [("A taxonomia de 152 termos não é uma escolha subjetiva?",
       "É, e é justamente por isso que a CVM entrou na pesquisa: lá a "
       "relevância é definida pela Resolução CVM 44, e não por nós. Este "
       "algoritmo descreve a fase da imprensa.")]),

    (55, "A nova fonte: dados abertos da CVM",
     "Use se perguntarem o que é a CVM, por que ela é superior ao corpus de "
     "jornal, ou de onde vieram os 20.421 documentos.",
     "A segunda fonte de texto: documentos oficiais que toda companhia aberta "
     "é obrigada por lei a divulgar, no portal de dados abertos do regulador.",
     ["O ponto que eu quero que fique: a relevância vem da LEI, não de um "
      "filtro nosso. A Resolução CVM 44 obriga a companhia a divulgar todo "
      "fato capaz de influir na cotação.",
      "A atribuição à empresa é exata, por CNPJ — não há ambiguidade sobre de "
      "quem a notícia fala.",
      "E o poder estatístico sobe de 1 papel para 56, que era exatamente a "
      "fraqueza apontada frente à literatura.",
      "Dos 20.421 coletados, 11.161 entram na análise após o recorte de "
      "desenho — e esse recorte é declarado, não escondido."],
     [("Por que 56 companhias e não todas as da B3?",
       "Porque são as que têm papel negociado com histórico de preço "
       "suficiente e comunicados coletados no período. Cinco papéis grandes "
       "ficaram de fora e estão nomeados no slide de limitações."),
      ("Essa fonte não torna o corpus de imprensa dispensável?",
       "Não, e o contraste entre as duas é parte do argumento: a imprensa dá "
       "a REPERCUSSÃO, a CVM dá o FATO. O slide da conjunção mostra que "
       "nenhum dos dois, sozinho, prediz evento extremo — só os dois juntos.")]),

    (56, "O que o foco na PETR4 revela — e o que ele não permite dizer",
     "Use se a banca questionar a validade externa, ou perguntar “e se a PETR4 "
     "for um caso atípico?”.",
     "A versão em texto do slide Resultados PETR4: confirma em 6 de 7 blocos, "
     "diverge em 1 — e o que diverge é o mais importante.",
     ["Eu abro pela divergência, não pela confirmação, porque é o que mostra "
      "honestidade: a PETR4 tem a MENOR mediana (0,860) e a MAIOR cauda "
      "(10,11) entre os papéis com magnitude significativa.",
      "Quer dizer que a dissertação elegeu justamente o ativo em que o efeito "
      "é mais concentrado na cauda — e isso ajuda a explicar por que a "
      "previsão diária fracassou nela de forma tão limpa.",
      "E eu fecho com as três salvaguardas: não é escolha a posteriori (a "
      "PETR4 é o ativo do título, fixado antes da apuração); a margem de erro "
      "de um papel só é de ±4,07 pontos; e o painel não é desagregável — o que "
      "a PETR4 tem ali é o seu beta de 1,366."],
     [("Se a PETR4 é atípica, a dissertação não está comprometida?",
       "Ao contrário: a atipicidade foi MEDIDA e declarada, com os outros nove "
       "papéis integralmente reportados. O que ela compromete é a "
       "generalização, e eu a delimito. O que ela não compromete é a "
       "conclusão sobre a PETR4, que é o objeto do título.")]),

    (57, "O gargalo: raridade do evento, não sofisticação do modelo",
     "Use se perguntarem “por que não tentaram uma rede neural / um LLM / mais "
     "dados?” — é a resposta completa.",
     "A conclusão metodológica da pesquisa, em seis blocos: nove tentativas de "
     "melhorar modelo ou representação, uma só com ganho; quatro tentativas de "
     "concentrar o sinal, todas negativas.",
     ["O padrão é o argumento: mexer no CORPUS às vezes funcionou; mexer no "
      "MODELO não funcionou nenhuma vez. O que falta não é capacidade de "
      "aprendizado — é informação na base.",
      "E a medida do limite responde à pergunta óbvia: com 579 pregões de "
      "teste a margem de erro é de ±4,1 pontos; dobrar a janela a levaria para "
      "±2,9, e nenhum efeito medido na pesquisa chega perto de 2,9 pontos. Nem "
      "com o dobro de dias a conclusão mudaria.",
      "A interpretação econômica é a que a teoria prevê: se o tom de um "
      "comunicado PÚBLICO antecipasse a direção do preço de forma explorável, "
      "a informação já estaria no preço."],
     [("Um modelo maior não resolveria?",
       "Nove tentativas dizem que não. E há um argumento mais forte que a "
       "evidência empírica: o limite medido é de ±4,1 pontos de margem de "
       "erro contra um efeito procurado de 2 a 3 pontos. Nenhum modelo "
       "resolve falta de resolução do instrumento.")]),
]
