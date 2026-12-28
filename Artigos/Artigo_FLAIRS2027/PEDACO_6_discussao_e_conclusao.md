# Pedaço 6 — Discussão, Conclusão e auditoria final (28/12/2026)

**Onde está o texto:** em `partes/06_discussao_e_limitacoes/` e
`partes/07_conclusao/` (cada capítulo sozinho, em `.docx` e `.zip`, nos dois
idiomas), e no artigo inteiro, `ARTIGO_PT.docx` e `ARTIGO_EN.docx`.

Com este pedaço, o artigo está **completo**, do resumo à conclusão.

---

## 1  O que a Discussão faz — e por que nessa ordem

Vanderlei, o revisor do FLAIRS lê a Discussão para saber uma coisa: **o autor
entende os limites do que mostrou?** Por isso a seção tem três blocos, cada
um com abertura em negrito (economiza espaço em relação a subseções):

1. **Por que a direção tem um teto.** A explicação vem da eficiência de
   mercado (Fama) e do estudo de evento (o emissor avisa que algo material
   aconteceu, o preço se move mais, mas sem direção média). E o texto
   diz o que o teste **não** prova: não prova que a direção é inaprendível a
   partir de qualquer informação; mostra que trocar o leitor do texto não move
   a taxa de acerto. Afirmar menos aqui é o que torna a afirmação defensável.
2. **O que é o ganho na volatilidade.** O resultado positivo é da ponderação,
   não da notícia. Duas leituras possíveis (diluição na média diária; ausência
   de dados intradiários e de muitos ativos, que Bodilsen e Halousková têm),
   declaradas como leituras — o desenho não as separa.
3. **Limitações**, em prosa corrida, todas já ancoradas no Método ou nos
   Dados: ativo único (e o que o compensa: o estudo de evento em 54
   companhias); corte único e janela única; comitê sem teste formal; duas
   safras; GARCH na série inteira (e por que isso não pode produzir o
   resultado negativo); degrau humano com 300 manchetes dos pesquisadores e
   efeito não significativo; gradação ordinal; a **discricionariedade do DRI**
   no terceiro degrau; só manchetes; fim de semana descartado.

A **Conclusão** responde à pergunta da introdução, dá a lição prática
(apontar a notícia para o risco; rodar o teste de teto antes de trocar o
codificador), diz onde o teste se generaliza e lista três próximos passos,
todos já apontados nos pedaços anteriores.

**Nenhum número novo** entrou nestes dois capítulos.

---

## 2  Auditoria do artigo inteiro, do resumo à conclusão

| Achado | Onde | O que foi feito |
|---|---|---|
| O resumo e a introdução deixavam entender que o ganho do comitê vinha da notícia | resumo; introdução, parágrafo 6 | entrou "o ganho vem da ponderação, e não do texto" (o sentimento muda o erro em −0,05% dentro do comitê, e o MAE sem ele é menor) |
| "barreira na quase-eficiência do preço diário" afirmava uma causa que o desenho não testa | resumo | virou "a barreira está no alvo, e não no algoritmo", que é o que o teste mede; a eficiência fica na Discussão, como leitura |
| **SVM citado no resumo sem número nos Resultados** | Resultados, Direção | **resolvido**: os números estão na `tab:resultados_direcao` do Cap. 4 (SVM com fusão 51,91%, AUC 0,518; só preço 51,91%, AUC 0,484). O gerador lê a tabela e **confere** a linha do XGBoost contra `modelo_meta.json` (52,22%, AUC 0,514); se divergirem, a geração para |
| **Período do comitê "[a confirmar]" e "(?)" na Tabela 1** | Dados, Tabela 1 | **resolvido**: a base 2018–2025 tem 1.986 pregões (Cap. 4, `tab:descritiva`); o script 10 descarta exatamente as 22 primeiras linhas (`RV22`), e 1.986 − 22 = 1.964, o *n* da rodada. A conta está no gerador e para a geração se deixar de bater |
| Inicial de "Štefan" Lyócsa saía como "�." | referências | o BibTeX corta o caractere UTF-8 ao abreviar; o `.bib` agora usa `{\v{S}}tefan`, e o `_bib.py` converte para o Word |

**Números conferidos entre seções** (EN): 653, 51,45%, 53,14%, 10,9% e 3,8%
iguais no resumo, introdução, resultados e conclusão; 16.437 = 4.470 FR +
11.967 CM; 1,33 no texto é o 1,325 da tabela arredondado; 1,20 é o 1,205.

**Ainda divergente, fora do artigo:** a dissertação diz "340 de 652" no
Cap. 4; o JSON da direção diz 336 de 653. O artigo segue o JSON (achado G3 do
parecer). **Corrigir a dissertação**, ou o arguidor vai comparar os dois.

---

## 3  Conferência das regras do FLAIRS-40

| Regra (fonte) | Situação |
|---|---|
| 6 páginas sem as referências (chamada) | **ok**: o corpo termina no meio da página 6; referências nas págs. 6–7 |
| Resumo ≤ 250 palavras, sem citação (instruções, linha 315) | **ok**: 248 palavras, nenhuma citação |
| Revisão duplo-cega (chamada) | **ok**: EN com "Anonymous Author(s)", sem nome, filiação, URL nem agradecimentos |
| Papel *letter*, seções sem número, sem número de página (template) | **ok** |
| Sem `\input`, `\vspace` junto a seção, natbib (instruções, l. 179–186) | **ok** |
| Metadados do PDF em ASCII (instruções, l. 146) | **ok** |
| Aviso de *copyright* (`flairs.sty`) | **ok**; o ano sai do relógio — compilar em 2027 imprime 2027 |
| Sem *overfull* | **ok**: 0 linhas estouradas |
| Agradecimentos | **omitidos na EN** (identificariam os autores). Na camera-ready, se houver bolsa (CAPES?), entram — **não sei se há; confirme**, não vou inventar |
| Resumo registrado no EasyChair até **22/01/2027**; artigo até **01/02/2027** | pendente, com o autor |
| Submissão concorrente proibida | **pendente**: a separação com o RANLP e o DATA (mesma base CVM) precisa ser levada aos orientadores antes de submeter (PLANEJAMENTO §7) |

Palavras por seção (EN, sem as chaves de citação): Introdução 985,
Trabalhos Relacionados 503, Dados 610, Método 895, Resultados 697, Discussão
442, Conclusão 198. Sobra cerca de meia coluna — **não encher**: é a folga
para as correções dos orientadores.

---

## 4  O que falta para submeter

1. **Sua leitura e a dos orientadores** do artigo completo (`ARTIGO_PT.docx`
   para ler; a EN é a que vai).
2. **Avisar o Prof. Emerson** das duas mudanças no resumo, que ele já tinha
   revisado.
3. **Os três JSONs** de resultado da outra máquina. Quando voltarem a
   `Mestrado_PETR4/`, rodar `python _gerar_artigo.py` direto: se algum valor
   registrado estiver errado, o texto muda sozinho.
4. A decisão sobre a sobreposição com RANLP/DATA.
5. Corrigir na dissertação o "340 de 652".

---

## 5  Como mexer no texto

Editar somente `_gerar_artigo.py` e rodar `python _gerar_com_substituto.py`
nesta máquina. Os `.tex`, `.docx` e `.zip` gerados não se editam à mão.
