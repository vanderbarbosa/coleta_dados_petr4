---
name: tres-artigos-em-paralelo
description: Três artigos escritos e em pastas próprias — WASSA (A4), ICEIS (A3) e DATA (A1); só os dois primeiros notificam antes da defesa
metadata:
  type: project
---

**Em 09/12/2026 havia três artigos escritos**, um por pasta em `Artigos/`,
cada uma com `ARTIGO.docx`, `PLANO.docx`, `_gerar_artigo.py`, `_figuras.py`
e `figuras/`.

| pasta | veículo | estrato | prazo | notificação | tema |
|---|---|---|---|---|---|
| `Artigo_WASSA2027` | WASSA, Macau | A4 | 19/01/2027 | **10/02** ✓ | 5 — auditoria do classificador |
| `Artigo_ICEIS2027` | ICEIS, Roma | A3 | **21/12/2026** | **15/02** ✓ | 1 — a hora oficial |
| `Artigo_DATA2027` | DATA, Roma | A1 | 16/02/2027 | 09/04 ✗ | 2 — magnitude sem direção |

**Só o WASSA e o ICEIS notificam antes da defesa de março.** O DATA vai para o
estrato mais alto disponível, mas não serve para o requisito do título — isso
está escrito no plano dele e precisa ser dito aos orientadores.

**Formatação comum em `Artigos/_artigo_docx.py`** — coluna única, para ser
transportado ao template do veículo (ACL no WASSA, SCITEPRESS nos outros dois).
Todo número é lido do JSON em tempo de geração, nos três.

**O que cada artigo defende:**
- **WASSA:** a degradação sob mudança de gênero é *assimétrica* — 63,0% de
  concordância nas notícias desfavoráveis contra 24,2% nas favoráveis.
- **ICEIS:** o registro só com data não identifica o pregão que reagiu, e
  64,5% das divulgações saem após o fechamento. A validação é uma previsão
  registrada antes do teste (p = 2,98e−23).
- **DATA:** magnitude significativa em 5 de 9 papéis sob Bonferroni, direção
  em nenhum; e o efeito é concentrado (p99 ÷ mediana até 11,76).

**Why:** o usuário pediu os três na mesma linha e numa pasta cada.

**How to apply:** os três têm aviso vermelho no topo dizendo que são versão de
trabalho — precisam ir para o template do veículo e ser anonimizados.
Ver [[artigo-wassa2027]], [[auditoria-224-pareceres]], [[escolha-de-eventos-2027]].
