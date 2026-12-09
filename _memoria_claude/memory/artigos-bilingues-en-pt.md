---
name: artigos-bilingues-en-pt
description: Cada artigo tem ARTIGO_EN.docx e ARTIGO_PT.docx gerados do MESMO código; a versão PT é só para leitura, não se submete
metadata:
  type: project
---

**Pedido do usuário em 09/12/2026:** "para cada artigo quero uma versão em
inglês e outra em português". Feito nos seis artigos.

**A versão em português NÃO é de submissão.** Os seis veículos exigem inglês.
O `ARTIGO_PT.docx` abre com um selo vermelho dizendo isso. Ele existe para o
usuário ler e revisar, e para levar aos orientadores.

**Como está montado, e por quê.** O conteúdo de cada artigo vive numa LISTA DE
TUPLAS com os dois idiomas lado a lado — `("p", texto_en, texto_pt)` — e
`Artigos/_render_bilingue.py` percorre a lista duas vezes. Dois `.docx`
editados à mão divergiriam na primeira correção de número, e o leitor não
teria como saber qual está certo. Mantendo o par adjacente no código, não há
como mexer num idioma e esquecer o outro.

- `Artigos/_artigo_docx.py` ganhou `set_idioma()`, `T(en, pt)`,
  `selo_idioma()` e `anonimo_bi()`.
- `corpo` e `abstract` são **funções**, não listas prontas: o formato do
  número muda com o idioma (vírgula decimal em PT, ponto em EN), e só uma
  função é avaliada depois de `set_idioma()`.
- Cada gerador define localmente `n()` / `f1()`, que trocam o separador
  conforme `X.IDIOMA`.

**Pendência conhecida:** os rótulos DENTRO das figuras `.png` continuam em
inglês nas duas versões. O conteúdo todo é bilíngue; as figuras, não.

**How to apply:** ao mexer em qualquer artigo, mexer na tupla, nunca no
`.docx`. Rodar `python _gerar_artigo.py` na pasta do artigo regenera os dois.
Ver [[seis-artigos-por-pasta]], [[armadilhas-numeros-medidos]].
