# Projeto — dissertação de mestrado (PUCPR / PPGIa)

**Título:** *O Impacto do Sentimento de Notícias Financeiras na Previsão de
Direção e Volatilidade do Ativo PETR4: Uma Abordagem via Transformers e
Machine Learning*

**Autor:** Vanderlei Barbosa da Silva
**Orientador:** Prof. Dr. Julio Cesar Nievola
**Coorientador:** Prof. Dr. Emerson Cabrera Paraiso

**Marcos:** seminário apresentado em novembro de 2026; defesa prevista para
março de 2027.

O idioma de todo o material — código, comentários, documentos, slides e
conversa — é o **português do Brasil**.

---

## Regras permanentes do autor

Estas são instruções do autor, não preferências de estilo. Valem para
dissertação, artigos, slides, planilhas e qualquer texto gerado aqui.

1. **Não inventar nada.** Nenhum número, nenhuma referência, nenhuma data.
   Todo valor sai de um arquivo de dado do repositório, e o arquivo é citado.
2. **Sempre declarar a fonte.** Cada tabela, figura e afirmação aponta para o
   JSON, CSV ou script que a produziu.
3. **Texto humanizado** na dissertação e nos artigos — prosa de pesquisador,
   não enumeração de saída de script.
4. **Usar somente o que a pesquisa de fato usa:** os encoders, as bases, os
   classificadores, os parâmetros e os recortes que estão no repositório.
   Nada de método hipotético nem de resultado esperado.
5. **Olhar clínico de orientador.** Apontar o que um arguidor apontaria,
   inclusive quando o achado é desfavorável.
6. **Toda entrega sai em formato de leitura, e nos dois idiomas** (pedido do
   autor, 11/12/2026). Markdown não serve para revisar. Então:
   - todo documento de revisão tem um `.docx` gerado ao lado do `.md`, que
     continua sendo a fonte versionada;
   - todo artigo sai em **inglês e português**, de uma fonte única com os
     dois idiomas lado a lado — nunca dois arquivos editados à mão, que
     divergem na primeira correção de número;
   - quando o veículo recebe LaTeX, a mesma fonte gera **um projeto Overleaf
     por idioma**, e os `.tex` gerados não se editam à mão;
   - **cada parte do artigo também sai sozinha** (pedido de 12/12/2026):
     `partes/NN_slug/` com o `.docx` do capítulo nos dois idiomas e um
     `.zip` por idioma, ao lado do arquivo unificado. A quebra sai do
     próprio `corpo()`, cortando em cada `("secao", …)` — nunca à mão. Toda
     alteração de texto regenera as partes e o artigo de uma vez.

   Infraestrutura: `Artigos/_render_bilingue.py` (Word),
   `Artigos/_render_latex.py` (Overleaf), `Artigos/_md_para_docx.py`
   (documentos de revisão) e `Artigos/_bib.py` (citações a partir do `.bib`,
   para o Word, que não tem BibTeX). Modelo de uso:
   `Artigos/Artigo_FLAIRS2027/_gerar_artigo.py`.

### Referências bibliográficas

`Artigos/propostas_novembro2026/_art.py` protege contra citação inventada: a
função `cita()` lança `SystemExit` para qualquer chave fora de `CHAVES_OK`,
conferida contra o `references.bib`. **Toda citação passa por ela.**

---

## Como commitar

```
git add -A -- . ':!seminario_julho2026/DayOff.JPG'
```

O `DayOff.JPG` está apagado no disco, mas a remoção **não** deve entrar em
commit — daí a exclusão explícita, que precisa ser repetida em todo `git add`.

---

## Regras de rigor que valem para toda saída

- **Escopo em toda tabela.** Seis recortes amostrais convivem nos mesmos
  documentos; uma tabela sem o papel declarado é lida como se fosse de todos.
  Fonte única dos textos: `seminario_novembro2026/_escopo.py`. O parâmetro
  `esc` é obrigatório nos geradores; `"META"` é a única forma de omitir, e
  declara de propósito que a tabela não traz dado de papel. Conferência:
  `seminario_novembro2026/conferir_escopo_e_janelas.py` (sai com código 1 se
  algo falhar).
- **Destaque da PETR4.** Toda tabela agregada mostra também o valor do ativo
  do título, com as três condições: não é escolha a posteriori; vem sempre com
  o adversário e a margem; e não pode melhorar o resultado.
- **Duas bases de preço.** 2.612 pregões (PETR4, imprensa, 2016–2026) e 2.314
  (dez papéis, CVM, 2017–2026), com o mesmo protocolo 60/15/25 por
  truncamento. O protocolo principal é corte cronológico único, **não**
  walk-forward.
- **O corte de 2018 na CVM é delimitação, não limitação da fonte.** O portal
  tem 2016 e 2017; o corte é decisão de desenho, pela janela de estimação de
  −120 a −21 pregões.
- **O artigo da hora oficial não se anuncia** (pedido do orientador,
  25/11/2026): a contribuição de método fica, a promessa de produto sai.

Cada uma dessas regras tem um registro longo, com os números e o porquê, na
memória do projeto — ver o repositório privado de continuidade.

---

## Riscos operacionais

- **`Apresentacao_Seminario_Novembro2026_v4.pptx` foi editado à mão** (59
  slides: corpo 1–46, reserva 47–59). `refinar_deck_v4.py` regenera o v4 a
  partir do v3 e **destrói essas edições**. Caminho seguro: promover o v4
  editado a v3 antes de rodar o script.
- **O v3 embute os PNGs.** Regerar uma figura não atualiza o v4 — a imagem
  tem de ser trocada no lugar, preservando `(left, top, width, height)`.
- **O heredoc do bash engole uma camada de barra invertida** nesta máquina,
  mesmo com o delimitador entre apóstrofos (`<<'PY'`). Um `"\\times"` escrito
  no heredoc chega ao Python como `"\times"`, que é tabulação + `imes`, e o
  erro não aparece: a substituição só deixa de casar. **Arquivo com LaTeX ou
  com expressão regular se escreve com a ferramenta de escrita, nunca por
  heredoc.**
- **Word e Excel travam a escrita.** Um `.docx` ou `.xlsx` aberto causa
  `PermissionError: [Errno 13]`. Fechar o arquivo antes de rodar o gerador;
  a presença de um `~$nome` ao lado indica que ainda está aberto.
- **Para decks já editados à mão**, que não podem ser regerados, usar
  `seminario_novembro2026/aplicar_escopo_em_deck_editado.py` e
  `seminario_novembro2026/acrescentar_petr4_no_deck_editado.py` — casam por
  título, são idempotentes e fazem cópia de segurança.

---

## O que não está versionado

`.gitignore` deixa fora, por serem regeneráveis ou grandes:

- `*.docx`, `*.pdf`, `*.png` — reconstruídos pelos scripts de
  `docs/geradores/` e de `seminario_novembro2026/`.
- `*.mp4` e demais vídeos; `node_modules/`; `__pycache__/`; `.venv/`.
- `Referencial_Teorico/` e `.claude/`.

**Atenção:** o `.gitignore` não remove o que já estava rastreado. O corpus da
CVM (`CVM/dados/cvm_comunicados_2018_2026.csv`, 34 MB), o OHLCV, os embeddings
e o zip do Overleaf **estão** no repositório, apesar das regras — um `clone`
traz a base.

Ausente desta máquina e não recuperável pelo repositório:
`Referencial_Teorico/`.

`Mestrado_PETR4/base_master_petr4.csv` **está no disco** (330 KB) — a nota
anterior, que o dava por perdido e por bloquear o backtest econômico, estava
desatualizada e foi corrigida em 09/12/2026. O backtest é reexecutável por
`src/modelagem/07_analises_finais_petr4.py`.
