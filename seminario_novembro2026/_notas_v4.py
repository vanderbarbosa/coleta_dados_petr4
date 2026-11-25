# -*- coding: utf-8 -*-
# ==============================================================================
#  _notas_v4.py — as notas de orador escritas no refinamento de 25/11/2026.
#
#  Por que num arquivo proprio: o autor levou as caixas "Como ler" dos slides
#  para as notas, e varias notas ficaram SO com elas — duas linhas soltas no
#  lugar do roteiro de fala. Aqui cada nota volta inteira, e no formato que ele
#  pediu: primeiro COMO LER (as colunas, uma a uma), depois COMO EU FALO, e por
#  fim o que responder se perguntarem.
#
#  Regra de linguagem, pedida textualmente: "preciso em toda explicacao saber
#  explicar como se fosse para pessoas que nao sao de TI". Entao cada numero
#  aparece duas vezes — na forma tecnica e na forma corrente.
# ==============================================================================

GARCH = """
COMO LER — este slide responde a uma pergunta só: o que é, exatamente, a
volatilidade que eu uso como atributo e que eu prometo prever em H2 e H3.
Volatilidade, em português: o tamanho do sacolejo do preço num dia, sem olhar
se foi para cima ou para baixo.

A equação tem três pedaços, e eu os leio nesta ordem.
ÔMEGA é o nível de base — o chão para onde a volatilidade sempre volta.
ALFA é o susto: quanto a surpresa de ONTEM acrescenta de tensão hoje.
BETA é a inércia: quanto da tensão de ontem permanece hoje.
Os três são estimados por máxima verossimilhança — o computador procura os
valores que tornam a série observada a mais provável possível. Não sou eu que
os escolho.

O NÚMERO QUE IMPORTA é a soma de alfa e beta: 0,984. Chama-se persistência.
Perto de um, o susto não passa no dia seguinte: metade dele ainda está no preço
43 pregões depois — cerca de dois meses.

COMO EU FALO — e é isso que o gráfico mostra. Repare que os picos não são dias
isolados: cada um abre um BLOCO de semanas turbulentas. Março de 2020 leva o
sigma a 12,8 e só volta ao normal meses depois. Junho de 2018 e fevereiro de
2021 fazem a mesma coisa, em escala menor. E a calmaria também vem em bloco —
veja de 2024 a 2026. Esse fenômeno tem nome na literatura: agrupamento de
volatilidade. O GARCH existe exatamente para medi-lo.

Por que a t-Student e não a normal: porque os retornos da PETR4 têm curtose de
28,24, contra 3 da normal, e o teste de Jarque-Bera rejeita a normalidade de
forma contundente. Os graus de liberdade estimados, 4,27, confirmam as caudas
pesadas. Em português: dias extremos acontecem muito mais do que a curva de
sino prevê, e o modelo precisa saber disso.

E a salvaguarda, que eu digo sem esperar a pergunta: o que entra no vetor de
atributos é o sigma de t−1 — a volatilidade de ONTEM. Nunca a de hoje.

SE PERGUNTAREM por que não EGARCH ou GJR-GARCH: o teste ARCH-LM sobre os
resíduos ainda detecta efeito residual em defasagens longas, e isso está
registrado entre os trabalhos futuros. Para o propósito aqui — ter uma medida
diária de risco — o GARCH(1,1) é adequado, e o Ljung-Box não rejeita a ausência
de autocorrelação, o que indica que o modelo capturou bem a dinâmica.

NOTA DE RIGOR, e eu a declaro se perguntarem: a série do gráfico é da base
atual, de 2016 a 2026; os coeficientes da Tabela 4 foram estimados na janela de
2018 a 2025. A reestimação na base atual está prevista antes da defesa, e não
muda a leitura qualitativa — persistência alta é um fato estilizado da série, e
não um achado desta estimação em particular.
"""

SINAL = """
COMO LER, coluna por coluna — e esta é a tabela que eu mais preciso saber ler.

"Dia excepcional" quer dizer: o pregão entrou no topo 10% de volatilidade do
período. É um dia de sacolejo grande, não um dia de alta ou de baixa.

COLUNA 1, O QUE HOUVE NA VÉSPERA: as quatro situações possíveis na noite
anterior ao pregão. São exclusivas entre si — cada noite cai em uma só.
COLUNA 2, NOITES ASSIM: quantas noites do período foram daquele tipo. É o
tamanho da amostra de cada linha, e é o que decide se dá para confiar.
COLUNA 3, DEU DIA EXCEPCIONAL EM: de quantas dessas noites saiu um dia
excepcional, em contagem e em porcentagem. "47 noites → 15,7%" significa que,
das 300 noites com Fato Relevante e muito noticiário, 47 foram seguidas de um
dia de sacolejo grande.
COLUNA 4, QUANTAS VEZES A BASE: a base é 9,4% — é a chance de um dia
excepcional quando não se olha nada. Esta coluna divide a coluna 3 por essa
base. 1,67× quer dizer "a chance subiu dois terços". 0,88× quer dizer "a chance
até CAIU".
COLUNA 5, PODE SER SÓ ACASO: é o valor de p, traduzido. O p responde a uma
pergunta e só a ela — "SE esse sinal não valesse nada, qual seria a chance de
eu ver uma diferença tão grande quanto esta, só por sorte do sorteio?". p de
0,517 quer dizer "metade das vezes o acaso produziria isto" — ou seja, não há
nada ali. p de 0,00015 quer dizer "o acaso produziria isto em 15 de cada cem
mil tentativas" — ou seja, há.

O QUE O p NÃO É, e isso a banca pode cobrar: o p NÃO é a probabilidade de a
minha conclusão estar certa. Ele é a probabilidade dos DADOS, supondo que o
efeito não existe.

COMO EU FALO — eu leio esta tabela de baixo para cima, porque a última linha é
a única que interessa.

As três primeiras linhas são os sinais ISOLADOS, e nenhuma delas se distingue
da base. Repare nos múltiplos: 0,88, 0,93 e 0,81 — todos ABAIXO de 1, e os três
valores de p altíssimos. Ou seja: uma noite de muito noticiário, sozinha, não
anuncia nada; e um Fato Relevante que ninguém repercutiu, sozinho, também não.

A quarta linha é outra história: Fato Relevante COM muita notícia eleva a
chance de 9,4% para 15,7% — 1,67 vez a base, com p de 0,00015, e são 300
noites, amostra respeitável.

A leitura econômica é bonita, e eu a defendo assim: o fato precisa de
repercussão para virar preço, e a repercussão precisa de fato para ter
conteúdo. É a CONJUNÇÃO que informa — e isso é um resultado com conteúdo, não
um nulo.

E há uma lição metodológica no rodapé que vale mais que o resultado: quando eu
tentei prever "acima ou abaixo da média da semana", NADA funcionou. Quando
troquei o alvo para "dia excepcional", apareceu sinal. Num fenômeno de cauda, a
escolha do ALVO importa mais que a escolha do modelo. Por isso eu sempre relato
este resultado como previsão de EVENTO EXTREMO — nunca como "acima da média".

SE PERGUNTAREM por que 92 noites na terceira linha e 300 na quarta: porque Fato
Relevante sem repercussão nenhuma é raro. E eu declaro: com 92 noites, a linha
3 teria pouca força para detectar um efeito pequeno mesmo que ele existisse.
"""

SESSENTA = """
COMO LER — esta tabela tem duas colunas e cinco linhas, e ela conta uma
história em ordem. Eu a leio como uma apuração, linha por linha.

A COLUNA "ETAPA DA APURAÇÃO" é o passo do raciocínio. A COLUNA "RESULTADO" é o
que aquele passo devolveu. Não são medidas independentes: a linha 4 é
consequência das linhas 1 a 3.

O DESENHO, que está na faixa de cima: 10 papéis × 3 braços × 2 modelos = 60
testes. Os três braços são: só preço; preço mais o texto da CVM completo; preço
mais só os Fatos Relevantes. Os dois modelos são SVM e XGBoost. Cada um dos 60
é comparado com o "palpite fixo" do seu próprio papel — apostar sempre na
classe mais frequente daquele papel, sem ler nada.

LINHA 1 — nove dos sessenta testes deram p menor que 0,05. Em linguagem
corrente: nove pareceram significativos pela régua usual.
LINHA 2 — e aqui está a armadilha. "p menor que 0,05" aceita 5% de chance de
chamar de achado o que é acaso. Se eu faço isso sessenta vezes, eu ESPERO cerca
de três falsos achados só por aritmética — 5% de 60 é 3. Comparação: se você
joga 60 moedas e pergunta quantas deram uma sequência estranha, algumas vão
dar, e isso não diz nada sobre as moedas.
LINHA 3 — a correção de Bonferroni resolve isso da forma mais simples
possível: divide o limiar pelo número de testes. 0,05 dividido por 60 dá
0,000833. Só passa quem for mais forte do que isso.
LINHA 4 — e a resposta é: nenhum. ZERO dos 60 sobrevive.
LINHA 5 — o detalhe decisivo, e é contraintuitivo. Dos 9 que tinham p abaixo de
0,05, apenas UM estava ACIMA do palpite fixo. Os outros OITO estavam ABAIXO.
Quer dizer: o modelo não acertava mais que o palpite fixo — ele errava mais do
que o acaso permitiria. E a única exceção, a ABEV3, tem apenas 11 Fatos
Relevantes em nove anos; é significância construída sobre quase nada.

COMO EU FALO — eu digo esta tabela em quatro frases.

Primeira: nove testes em sessenta pareceram significativos.
Segunda: mas em sessenta testes eu já esperava uns três por puro acaso, então
nove não é tão impressionante quanto parece.
Terceira: a correção de Bonferroni exige p abaixo de 0,000833, e nenhum passa.
Quarta, e é a que importa: dos nove, oito estavam ABAIXO do palpite fixo. O
problema não é o modelo acertar pouco — é que, quando ele se distingue do
acaso, é para errar.

A conclusão sobre direção, portanto, é um NULO HONESTO, e não um fracasso de
modelagem. Eu a apresento assim.

SE PERGUNTAREM se Bonferroni não é conservador demais: é, sim — é o mais
conservador dos procedimentos de comparação múltipla. Eu o escolhi exatamente
por isso: num trabalho que conclui um nulo, usar a correção mais exigente
fortalece a conclusão em vez de enfraquecê-la. Se eu estivesse tentando
PROVAR um efeito, a escolha seria criticável; para delimitar um nulo, ela é a
escolha conservadora correta. E registro mais: a correção não é o que
decide a conclusão. Dos nove que passaram pela régua usual, oito estavam
ABAIXO do palpite fixo — e isso não depende de correção nenhuma.
"""

LIMITACOES = """
COMO EU FALO — eu abro este slide dizendo a frase que o resume: declarar a
limitação antes que a banca a encontre é a postura que mais protege o trabalho.
São quatro, e nenhuma é cosmética.

CARTÃO 1, o alvo é diário. Eu fecho o dia e pergunto "subiu ou desceu?". Mas o
mercado pode ter reagido em dez minutos e devolvido tudo até o fechamento — e
eu não veria. Dado intradiário mostraria isso. Não foi testado, e está
proposto.

CARTÃO 2, e é a mais dura: o FinBERT acerta 58% contra o conjunto-ouro humano,
com kappa de 0,371. Kappa é a concordância descontado o acaso; 0,371 é
concordância "razoável", não boa. Quer dizer que todo filtro que eu construí
sobre o rótulo dele é um filtro RUIDOSO. Eu digo isso junto de cada resultado
que usa o rótulo, e não só aqui.

CARTÃO 3, a representação: o sentimento entra como UM número por pregão, tirado
da cabeça de classificação do modelo. Os embeddings — 768 dimensões por texto,
que é a representação rica — nunca foram testados. Essa é a principal
continuidade proposta, e eu a declaro como proposta, não como resultado.

CARTÃO 4, a amostra. São 56 companhias, não o índice inteiro: cinco papéis
grandes ficaram fora por não terem comunicados coletados. A CVM começa em
janeiro de 2018 por DECISÃO DE DESENHO, não por limite da fonte — eu verifiquei
que os arquivos de 2016 e 2017 existem no portal, com a mesma estrutura, e que
os recibos de hora oficial funcionam para eles; a razão do corte é a janela de
estimação de 120 pregões, que exige a base de preços desde junho de 2017. E há
um ponto que eu levanto sozinho: a PETR4 pesa no próprio Ibovespa que eu uso
como referência de mercado para calcular o retorno anormal. Há uma
autoinclusão, e ela ATENUA o retorno anormal medido.

A FAIXA, por fim, traz duas notas de honestidade. A simulação em reais é
ilustrativa: sem custo nenhum, e com acerto perto de cara-ou-coroa o resultado
em reais é em boa parte sorte. E um erro de cálculo que nós mesmos encontramos:
a coluna de retorno é logarítmica e dois scripts a compunham por multiplicação.
Corrigido, os valores em reais SUBIRAM — a PETR4 foi de +71% para +83,4% — e
nenhuma conclusão qualitativa mudou.

SE PERGUNTAREM qual delas mais ameaça a conclusão: a segunda. Se o rótulo de
sentimento é ruidoso, parte do nulo de direção pode ser ruído de medida, e não
ausência de sinal. Eu não escondo isso — é justamente por isso que a
continuidade proposta é trocar o rótulo pelo embedding.
"""

RESPOSTAS = """
COMO LER — a tabela tem três colunas: a pergunta como ela está escrita na
dissertação, a resposta em uma linha, e a evidência que sustenta a resposta.
Quatro perguntas: uma principal e três secundárias.

AS TRÊS NOTAÇÕES DA FAIXA, e é delas que vêm as perguntas.

"1,325×" é razão de magnitude. Eu comparo o sacolejo de um dia COM divulgação
contra o sacolejo de um dia comum do mesmo papel. 1,325 quer dizer: o dia de
Fato Relevante sacode 32,5% mais que um dia comum. É uma razão, não uma
porcentagem de retorno.

"R²-OS +0,11%" é o coeficiente de determinação FORA DA AMOSTRA, e esta é a
notação que mais exige cuidado. Funciona assim: eu tenho uma régua de
comparação — um modelo bobo que serve de referência. Eu meço o erro da régua e
o erro do meu modelo, nos mesmos dias de teste, que o modelo nunca viu. O R²-OS
é a fração do erro da régua que o meu modelo elimina. Em dinheiro: de cada
R$ 100 de erro que a régua comete, o meu modelo apaga 11 centavos. Positivo,
sim — mas desprezível. A meta que eu declarei no projeto era 5%, ou seja,
R$ 5 de cada R$ 100. Estou mais de quarenta vezes abaixo dela. E o intervalo de confiança vai
de −0,02% a +0,36%, com p de 0,116: ele contém o zero, o que significa que nem
sequer posso afirmar que o ganho é positivo. Por isso a resposta da linha é
"SIM, mas o ganho fora da amostra é desprezível" — e não "SIM".

Por que 0,11% e não outro número: porque é o que a medida deu nesse teste
específico — volatilidade ANORMAL, todos os dias, nos dez papéis em painel.
Não é um valor escolhido nem arredondado para parecer melhor; o valor cheio é
0,114%, e as outras três configurações testadas deram 0,089%, −0,166% e 0,32%,
todas igualmente não significativas. Eu reporto a de todos os dias porque é a
de maior amostra.

"+261 bps" são pontos-base. Cem pontos-base é um ponto percentual, então 261
bps são 2,61 pontos percentuais de retorno. O número vem da regressão
quantílica no quantil 5% — isto é, nos piores dias — com p de 0,034.

COMO EU FALO — eu respondo as quatro perguntas em quatro frases, e paro.

À principal: o sentimento impacta a VOLATILIDADE e não impacta a DIREÇÃO. A
evidência são 16.437 eventos e uma magnitude de 1,325 vez.
À secundária 1: não, o tom não prevê a direção do fechamento — 60 testes em dez
papéis, e zero sobrevive à correção de Bonferroni.
À secundária 2: sim, o tom antecipa a inércia do risco dentro da amostra, com
Granger abaixo de 0,001; mas fora da amostra o ganho é de 0,11%, contra uma
meta de 5%. Eu registro o sinal, não o efeito.
À secundária 3: sim, o mercado precifica de forma assimétrica — o efeito
concentra-se nos piores dias.

E a leitura conjunta, que é a tese: o texto é radar de risco, não bússola de
direção.
"""

DIRECAO_PETR4 = """
COMO LER — quatro linhas, quatro preditores, e a comparação que interessa é
entre a primeira dupla e a segunda.

As duas primeiras linhas usam SÓ PREÇO: retorno e volatilidade da véspera. As
duas últimas são o DATA FUSION: os mesmos atributos mais o sentimento do texto.
Se a fusão valesse alguma coisa, as duas últimas linhas seriam visivelmente
melhores que as duas primeiras.

AS QUATRO MÉTRICAS, em linguagem corrente:
ACURÁCIA é a porcentagem de pregões em que o modelo acertou a direção.
PRECISÃO é: das vezes em que ele disse "vai subir", quantas de fato subiram.
F1 é uma média que equilibra precisão e cobertura — ele é alto quando o modelo
acerta as altas sem deixar muitas de fora.
AUC é a capacidade de ORDENAR: dado um dia de alta e um de baixa, qual a chance
de o modelo dar nota maior ao de alta. 0,50 é o palpite cego; 1,00 é perfeito.

A cruz no F1 marca os casos em que o modelo prevê quase sempre "alta": o F1
fica alto por construção, e não por mérito. É um aviso de leitura, não um
resultado.

COMO EU FALO — a melhor acurácia da tabela é 52,22%, do XGBoost com Data
Fusion. Parece melhor que 50%, e é por isso que a primeira linha da tabela
existe: nesta mesma base, apostar SEMPRE na alta acerta 53,14%. Ou seja, quem
não lê nada acerta MAIS do que o melhor modelo.

CUIDADO para não misturar réguas: 53,14% é o palpite fixo DESTA base — a da
dissertação, a PETR4 com o corpus de imprensa. O 53,20% que aparece no slide
dos dez papéis é o palpite fixo da PETR4 na OUTRA base, a da CVM, com outro
período de teste. São duas apurações, e eu não as comparo entre si.

E as AUCs contam a mesma história: 0,484, 0,501, 0,518 e 0,514. Todas coladas
em 0,50, que é o valor do palpite cego.

Eu apresento este slide, portanto, como o primeiro sinal do nulo de direção —
e não como um resultado positivo. Os slides seguintes confirmam o mesmo padrão
em mais nove papéis.
"""

EVENTO = """
COMO LER — esta é a tabela central da dissertação, e ela tem duas linhas que
dizem coisas opostas de propósito.

A estrutura: duas perguntas nas linhas, dois tipos de documento nas colunas do
meio, o veredito na última.

16.437 divulgações, 54 companhias, modelo de mercado. "Modelo de mercado"
quer dizer que eu desconto do retorno do papel o que o Ibovespa fez naquele
dia, usando um beta estimado antes do evento. Em português: eu não quero saber
se a ação subiu porque a bolsa inteira subiu; quero saber o que foi DELA.

LINHA DIREÇÃO — o preço sobe ou desce depois da divulgação? Fato Relevante:
−0,0413%, com p de 0,639. Comunicado: −0,0933%, com p de 0,016. Mesmo o
segundo, que tem p pequeno, é um efeito de nove centésimos de ponto percentual
— irrelevante na prática, e some depois da correção de múltiplas comparações.
Veredito: nada de útil.

LINHA MAGNITUDE — o preço sacode mais? Fato Relevante: 1,325 vez um dia comum,
com p de 1,2 vezes dez elevado a menos cinquenta e três. Comunicado: 1,181 vez,
com p ainda menor. Veredito: forte.

COMO EU FALO — eu resumo em uma frase: a divulgação não diz para onde o preço
vai, mas diz, com enorme segurança, que ele vai se mexer mais. É a dissociação
entre direção e magnitude, e é o achado central do trabalho.

SE PERGUNTAREM por que não há recorte de horário aqui: porque nesta tabela eu
quero o efeito de TODAS as divulgações, e o recorte das 17h entra nas análises
de previsão, onde o vazamento de informação importa. Está declarado no rodapé.
"""

FRXCM = """
COMO LER — quatro colunas, e a terceira é a que carrega o argumento.

A lei distingue dois tipos de documento: o FATO RELEVANTE, que por definição é
capaz de mover a cotação, e o COMUNICADO AO MERCADO, que é informativo. A
pergunta deste slide é: essa distinção, que é jurídica, aparece no preço?

COLUNA EXCESSO DE VOLATILIDADE — quanto o sacolejo do dia do evento supera o
sacolejo normal do papel. +18,22% para o Fato Relevante, +6,87% para o
Comunicado.
COLUNA RAZÃO — divide uma pela outra: 2,65×. O Fato Relevante mexe duas vezes e
meia mais.
COLUNA SIGNIFICÂNCIA — o valor de p.

O QUE O VALOR DE p RESPONDE AQUI, e vale decorar a frase: "SE o Fato Relevante
e o Comunicado tivessem exatamente o MESMO efeito, qual seria a chance de eu
observar uma diferença tão grande quanto esta, só por sorte do sorteio?" Na
volatilidade, essa chance é de 7 em 10 elevado a 18 — sete em um quintilhão.
No volume, menor ainda.

Para dar escala: 10 elevado a 18 é mais que o número de segundos desde o Big
Bang. Não é "improvável"; é "não acontece".

O QUE O p NÃO DIZ: ele não diz que a minha hipótese tem 99,99...% de chance de
estar certa. Ele diz que os DADOS seriam absurdamente improváveis se não
houvesse diferença. A distinção é sutil e a banca pode cobrá-la — eu respondo
exatamente assim.

COMO EU FALO — a distinção legal não é retórica: ela aparece no preço, nas duas
medidas, com margem enorme. E isso valida a decisão de desenho de tratar os
dois tipos separadamente em vez de jogar tudo num saco só.
"""

CAUDA = """
COMO LER — a tabela percorre a distribuição, do meio para a ponta. Cada linha é
um percentil.

PERCENTIL, em português: se eu enfileirar os 4.470 Fatos Relevantes do menor
efeito para o maior, o percentil 50 é o do meio, o percentil 99 é o que tem
apenas 1% acima dele.

A COLUNA DO MEIO é a razão de volatilidade daquele evento: quantas vezes ele
sacode mais que um dia comum. A COLUNA DA DIREITA traduz.

A PRIMEIRA LINHA é a que eu quero que a banca leve: a mediana é 0,967. Menor
que 1. Quer dizer que o Fato Relevante TÍPICO sacode MENOS que um dia comum.
METADE dos Fatos Relevantes não faz nada.

E a última linha mostra onde o efeito mora: no percentil 99, a razão é 7,71 —
quase oito vezes.

COMO EU FALO — a média de 1,33 que eu mostrei no slide anterior é verdadeira, e
é puxada por uma minoria violenta. Isso tem uma consequência delicada e eu a
declaro: a presunção legal de relevância é verdadeira EM MÉDIA e falsa na
MAIORIA dos casos individuais.

É um achado com valor regulatório, e eu o apresento assim: se o regulador
quisesse saber quais divulgações realmente mexem no preço, a resposta é "uma
minoria delas", e o rótulo jurídico sozinho não as separa.

SE PERGUNTAREM por que isso importa para a dissertação: porque explica o nulo
de direção. Num fenômeno em que o efeito vive na cauda, a média diária quase
não se mexe — e é a média diária que o classificador vê.
"""

QUANTO = """
COMO LER — as linhas são tipos de noite; as colunas, o que aconteceu no pregão
seguinte, em comparação com uma noite vazia. O asterisco marca o que é
significativo a 5%, ANTES da correção de Bonferroni — e eu digo isso, porque é
uma ressalva importante.

COLUNA VOLATILIDADE: quanto o sacolejo do dia aumenta.
COLUNA TAMANHO DA VARIAÇÃO: o tamanho do movimento do preço, sem sinal.
COLUNA VOLUME: quanto mais dinheiro girou no papel.

As duas primeiras linhas são negativas ou nulas: muita notícia sem CVM não faz
nada; Comunicado ao Mercado sozinho não faz nada.
A terceira sobe. A quarta sobe muito: +13,2% de volatilidade, +38,2% no tamanho
da variação, +19,4% de volume.

COMO EU FALO — este slide existe para tirar o resultado do terreno abstrato.
Em números concretos: a PETR4 oscila 1,31% depois de uma noite vazia e 1,70%
depois de um Fato Relevante com repercussão. O giro vai de 46,3 para 62,5
milhões de reais.

É o mesmo achado do slide da conjunção, agora em unidades que qualquer um
entende: o fato com repercussão é o que move o papel.

SE PERGUNTAREM sobre o asterisco: eu declaro de frente que estes são
significativos a 5% sem correção, e que o slide da correção de Bonferroni vem
adiante. Não apresento isto como prova; apresento como magnitude.
"""

DEZPAPEIS = """
COMO LER — e a coluna que decide é a segunda, não a terceira.

"PALPITE FIXO" é o adversário: acertar sempre a classe majoritária do papel,
sem ler nada. Se 53,20% dos pregões da PETR4 foram de alta, quem apostar sempre
em alta acerta 53,20%. É o chão que qualquer modelo tem de superar para valer
alguma coisa.

"MELHOR MODELO" é o melhor resultado entre os braços e os dois classificadores,
naquele papel.
"GANHO" é a diferença, em pontos percentuais. Note: PONTOS, não por cento.
"+2,25 pp" quer dizer que o modelo acertou 2,25 pregões a mais em cada cem.
"SUPEROU?" é o veredito.

COMO EU FALO — quatro papéis têm ganho positivo e seis têm ganho negativo. E
mesmo os positivos vêm com a ressalva "sim, mas não significativo": a margem de
erro de 95% com 579 pregões de teste é de mais ou menos 4,1 pontos, e nenhum
dos ganhos chega perto disso. O maior, da ABEV3, é +5,35 — e aquele papel tem
só 11 Fatos Relevantes em nove anos.

A PETR4, que é o ativo da dissertação, perde para o próprio palpite fixo por
0,87 ponto.

Eu apresento esta tabela como a confirmação, em dez papéis, do que a PETR4 já
mostrava sozinha: na direção do fechamento, o texto não ajuda.
"""

GARCHPROPHET = """
COMO LER — a régua aqui é o R²-OS contra a "ingênua ancorada": um modelo bobo
que simplesmente segura o último valor conhecido, com a mesma informação
disponível. Positivo quer dizer melhor que a régua; negativo, pior que não
fazer nada.

COLUNA DO MEIO-ESQUERDA: o GARCH, com os atributos do tipo HAR.
COLUNA DO MEIO-DIREITA: o Prophet, com a mesma informação.
COLUNA DA DIREITA: quem venceu.

COMO EU FALO — este é o melhor resultado da pesquisa, e eu o digo assim: o
GARCH vence nos DEZ papéis, sem exceção, com R²-OS entre 83% e 93%. Para a
PETR4, 87,7%. Em linguagem corrente: de cada R$ 100 de erro que a régua comete,
o GARCH apaga quase 88.

E o Prophet não só perde: ele dá negativo em todos — até −264,8%. Negativo
quer dizer que seria melhor não ter modelo nenhum.

A leitura que eu defendo: a volatilidade é previsível e o GARCH a prevê bem.
Essa é a metade da tese que se sustenta. O slide de reserva sobre o Prophet
explica POR QUE ele falha, se perguntarem.

CUIDADO para não confundir: este R²-OS de 87,7% é a previsão da VOLATILIDADE
pelo GARCH contra a régua ingênua. Ele não tem relação com o R²-OS de 0,11% do
slide de respostas, que mede outra coisa — o que o SENTIMENTO acrescenta a um
modelo que já tem a volatilidade. São duas réguas diferentes e duas perguntas
diferentes.
"""

FINBERT = """
COMO LER — até aqui, os dois times usavam o FinBERT. Aqui a pergunta é outra: o
que muda se ele for RETIRADO?

COLUNA "O FINBERT MELHOROU EM": em quantos dos dez papéis o braço com
sentimento ficou melhor que o braço sem.
COLUNA "EFEITO MÉDIO NOS 10": a média da diferença, em pontos percentuais.

COMO EU FALO — e é o slide mais importante da dissertação, porque é a pergunta
do título.

Cinco de dez. Cinco de dez. Três de dez. Quatro de dez. Cinco de dez. E os
efeitos médios: −0,14, +0,07, 0,00, −0,07, −0,70 ponto. Praticamente zero, e
com o sinal trocado dependendo do modelo.

"Melhorou em cinco de dez" soa como metade do caminho. Não é: é exatamente o
que uma moeda produz. O slide seguinte existe só para desarmar essa leitura.

A conclusão honesta: o sentimento dos comunicados da CVM, NESTA forma de uso,
não acrescenta poder de previsão a nenhuma das duas famílias de modelo.

"Nesta forma de uso" é literal e eu insisto nele: o sentimento entrou como UM
número por pregão. Os embeddings nunca foram testados. Essa é a continuidade
proposta.
"""

DINHEIRO = """
COMO LER — a coluna "Investido (médio)" é o valor médio que cada acionista tem
naquele papel, calculado do número de acionistas e das ações em circulação que
a própria empresa divulga. Não é um valor que eu escolhi: é o retrato da base
acionária.

As três colunas seguintes são o retorno ACUMULADO no período de teste — 579
pregões, de 23/05/2024 a 15/09/2026 — sob três estratégias: comprar e segurar,
o melhor modelo clássico, e o FinBERT com Prophet.

COMO EU FALO — comprar e segurar vence em 7 dos 10 papéis. Na PETR4: 83,4%
contra 79,4% do melhor modelo e 16,4% do Prophet com sentimento.

Eu uso este slide para uma coisa só: traduzir "o modelo não ajuda" para a
linguagem de quem investe. Um acionista médio de PETR4, com R$ 336 mil no
papel, teria ganho mais ficando parado.

E eu declaro a ressalva na mesma frase, sem esperar a pergunta: a simulação é
ILUSTRATIVA. Não há corretagem, emolumentos, imposto de renda nem spread. E com
acerto perto de cara-ou-coroa, o resultado em reais é em boa parte sorte — o
que o slide mostra é a ordem de grandeza, não uma recomendação.
"""

CRONOGRAMA = """
COMO LER — cada marca indica o mês em que a etapa está prevista. São nove
etapas até março de 2027.

COMO EU FALO — o ponto que eu faço questão de dizer: os experimentos foram
ENCERRADOS por decisão dos orientadores. O que resta é redação, revisão e
defesa. Não há mais apuração pendente que possa mudar as conclusões
apresentadas aqui.

As duas etapas que eu destaco: a correção do backtest econômico, que está em
andamento e já tem a direção definida; e a submissão do Artigo 1, sobre o
método de obtenção da hora oficial da CVM, que é a contribuição de método do
trabalho.

SE PERGUNTAREM se o prazo é realista: as etapas de experimento, que são as
imprevisíveis, estão encerradas. O que resta é trabalho de escrita, cuja
duração eu controlo.
"""

PADRAO_TENTATIVAS = """
COMO LER — a tabela confronta o que cada filtro PROMETIA com o que ele
ENTREGOU. Quatro linhas, quatro promessas, quatro desmentidos.

COMO EU FALO — a lição está na faixa, e é a conclusão metodológica da pesquisa:
o limite não é o modelo, nem a representação do sentimento. É a RARIDADE DO
FENÔMENO.

Comunicado após o fechamento ocorre em 1% a 28% dos pregões, segundo o papel.
Quando eu restrinjo a análise a esses dias, eu troco sinal por tamanho de
amostra — e a amostra já era o gargalo. Na PETR4, o teste cai de 579 para 165
pregões, e a margem de erro sobe de ±4,1 para ±7,6 pontos. O efeito que eu
procuro é de dois a três pontos. É instrumento sem precisão para a pergunta.

E há uma sutileza que eu faço questão de dizer, porque mostra rigor: quando eu
restrinjo o subconjunto, o ADVERSÁRIO muda junto. A classe majoritária dos dias
com evento não é a mesma do total. Cada subconjunto foi julgado contra a SUA
própria classe majoritária, e não contra a do conjunto inteiro — do contrário a
comparação seria enviesada a favor do modelo.

O caminho adiante, portanto, é base maior — mais ativos e horizonte mais longo
— e não modelo mais elaborado.
"""
