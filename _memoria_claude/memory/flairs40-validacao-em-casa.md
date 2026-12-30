---
name: flairs40-validacao-em-casa
description: "ROTEIRO para a máquina de casa (pedido de 28/12/2026): o comando único que valida o artigo do FLAIRS-40 contra os JSONs reais, o que fazer com o resultado e tudo o que falta antes de enviar aos orientadores"
metadata:
  type: project
---

**Contexto.** Em 28/12/2026 o artigo do FLAIRS-40 ficou completo na máquina
do TRABALHO, que não tem três JSONs de resultado. O texto foi gerado com
valores REGISTRADOS no repositório (`Artigos/Artigo_FLAIRS2027/
_valores_registrados.py`). Os JSONs verdadeiros estão na máquina de CASA. O
autor vai ler o artigo inteiro antes de mandar aos orientadores, e **só
envia depois da validação em casa**. Ver [[artigo-flairs40]].

## ATUALIZAÇÃO 30/12/2026 — revisão do autor (ler primeiro)

O autor leu o artigo e fez sete ponderações. Análise completa em
`Artigos/Artigo_FLAIRS2027/PEDACO_7_revisao_do_autor.md` (+ .docx). Mudou o
roteiro:

- **Script novo, `src/modelagem/14_revisao_flairs.py`**, que só roda em casa
  (precisa de `base_master_petr4.csv` e `noticias_com_sentimento.csv`). Faz
  duas coisas:
  - (A) a GARCH reestimada só no treino, refazendo o 06 e a seleção do 04;
  - (B) o Diebold-Mariano, o bootstrap estacionário e o MAE dos pesos iguais
    do comitê, no recorte 2018–2025 e na série 2016–2026.

  Ele reproduz antes de mudar e grava `Artigos/Artigo_FLAIRS2027/dados/
  revisao_flairs.json`, que é **VERSIONADO: commitar**.
- **O validador roda o script 14 sozinho** (etapa 5b) se o JSON não existir.
  O comando continua um só.
- **O gerador tem dois estados.** Sem o JSON, fica o texto de 28/12 com as
  correções de redação. Com o JSON, as frases da GARCH e do comitê saem do
  dado. Ele PARA em quatro travas:
  1. não reproduziu o 06 ou o 04;
  2. a direção mudou de natureza;
  3. o recorte não deu os 1.964 pregões;
  4. os pesos iguais superaram o ponderado.

  Ele AVISA quando o DM não é significativo e quando na série 2016–2026 o
  comitê não supera o HAR. Nesses casos, reler o resumo, a contribuição 2 e a
  conclusão.
- **Se a trava 3 disparar**, a decisão é do autor: (a) trocar o comitê pela
  série 2016–2026, que eu recomendo; ou (b) manter sem teste. Ver PEDACO_7,
  seção 5.
- **Correções de fato no texto**, feitas sem dado novo:
  - o escore é SIGMOIDE, não softmax;
  - o anotador leu manchete E resumo, e o modelo só a manchete;
  - anotador único, κ 0,37, 233/300 de confiança alta;
  - o alinhamento P0/P1 explicado com `acertividade_noticia.json`;
  - a varredura de 15 configurações (54,52%, p = 0,25 contra a classe
    majoritária);
  - "a barreira está no alvo" delimitada ao desenho.
- **Dissertação, antes da defesa:** o resumo ainda diz "54,5%, superior ao
  acaso" e a `tab:comparacao` diz "54,5%; ganho de 4,4 p.p." — corrigir
  (PARECER G1/G3).
- **Avisar o Prof. Emerson** da terceira mudança no resumo ("neste desenho, a
  barreira está no alvo, e não em quem lê o texto").

## O comando (na máquina de casa)

```
git pull
python Artigos/Artigo_FLAIRS2027/validar_em_casa.py
```

Antes de rodar: **fechar o Word** (o script aborta se achar `~$*`).
O script grava `RELATORIO_VALIDACAO_CASA.md` e `.docx` e sai com código 0
(CONFERIDO) ou 1 (falha). Ele não reexecuta experimento nenhum. Faz oito
etapas:

1. Word fechado.
2. Os três JSONs em `Mestrado_PETR4/`: `resultados_significancia_petr4.json`,
   `teto_do_classificador.json` e `resultados_vol_quantilica_petr4.json`.
3. Cada valor registrado contra o JSON real, com tolerância de meia unidade
   da última casa registrada.
4. O SVM e o XGBoost do Cap. 4 contra `resultados_modelos_petr4.csv`, se o
   CSV existir.
5. Registra linhas e período da `base_master_petr4.csv`.
6. Regenera tudo com `_gerar_artigo.py`, que é o gerador oficial e não usa o
   substituto.
7. Mostra cada linha do `main.tex` (EN e PT) que mudou.
8. Regras do evento: resumo ≤ 250 palavras e sem citação; anonimato; nenhuma
   marca de rascunho; citações no `.bib`.

O validador foi testado em 28/12 com JSONs simulados. Com valores iguais, deu
código 0 e nenhuma linha mudou. Com uma razão alterada (1,2049 → 1,2449),
acusou DIVERGE e mostrou as 6 linhas afetadas em cada idioma.

## O que fazer com o resultado

- **CONFERIDO (código 0).** Commitar com
  `git add -A -- . ':!seminario_julho2026/DayOff.JPG'` e trailer de
  coautoria. Depois fazer a releitura de orientador descrita abaixo.
- **DIVERGE.** O JSON real manda: o artigo já foi regenerado com ele. Fazer
  três coisas:
  1. atualizar `_valores_registrados.py` com o valor real, para o substituto
     do trabalho não voltar ao valor velho;
  2. conferir se a frase que mudou ainda diz a verdade, por exemplo se um p
     cruzou 0,05 ou se a gradação 0,965 → 1,20 → 1,33 se manteve;
  3. registrar aqui o que divergiu.
- **Os valores mais frágeis** são o p (1,0) e o IC95 do teto com o rótulo do
  modelo: foram recalculados por scipy, não copiados. São os primeiros a
  olhar.
- **O gerador parou na etapa 6.** Ler a mensagem. As travas internas são
  quatro, e cada uma diz qual dado não bateu:
  - 653 = último quarto de 2.612;
  - 1.964 = 1.986 − 22;
  - Cap. 4 = `modelo_meta.json`;
  - citações no `.bib`.
- **Faltam os JSONs.** Procurar fora de `Mestrado_PETR4/` (backup, Downloads,
  OneDrive). O `.gitignore` exclui `Mestrado_PETR4/*`, por isso eles nunca
  foram para o git.

## NÃO fazer

(O script 14 pode rodar: ele só lê a base e não chama o 04 nem o 10.)

**Não rodar de novo os scripts 04 e 10.** O 04 regrava a
`base_master_petr4.csv` com a safra 2016–2026, e o 10 passaria a usar cerca de
2.590 pregões em vez dos 1.964 (safra 2018–2025) que o artigo reporta.

## Depois do CONFERIDO: releitura de orientador (Claude)

Ler o artigo inteiro em `ARTIGO_EN.docx` e `ARTIGO_PT.docx` de ponta a ponta:
coerência entre resumo, introdução, resultados e conclusão; nenhum número
diferente entre seções; texto humanizado. A lista do que já foi auditado em
28/12 está em `PEDACO_6_discussao_e_conclusao.md`, seções 2 e 3.

## Pendente antes de enviar aos orientadores

1. **Leitura do próprio autor**, que ele vai fazer antes de tudo.
2. **Validação em casa** (acima).
3. **Avisar o Prof. Emerson** das duas mudanças no resumo de 28/12:
   - "o ganho vem da ponderação, e não do texto";
   - "a barreira está no alvo, e não no algoritmo" (antes: "quase-eficiência
     do preço diário").
4. **Corrigir a dissertação**, Cap. 4, `4-resultados.tex`: diz "340 de 652",
   e o JSON diz 336 de 653. O validador avisa enquanto não for corrigido.
5. **Agradecimentos/bolsa.** Perguntar ao autor; não inventar. Só entram na
   camera-ready.
6. **Sobreposição com os artigos RANLP e DATA** (mesma base da CVM): decisão
   dos orientadores antes de submeter, porque o FLAIRS proíbe submissão
   concorrente.
7. **EasyChair:** resumo até **22/01/2027**; artigo até **01/02/2027**.
