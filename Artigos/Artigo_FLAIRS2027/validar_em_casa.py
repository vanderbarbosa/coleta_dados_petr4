# -*- coding: utf-8 -*-
"""VALIDACAO FINAL DO ARTIGO DO FLAIRS-40 -- rodar na maquina de CASA.

    git pull
    python Artigos/Artigo_FLAIRS2027/validar_em_casa.py

Na maquina do trabalho faltam tres JSONs de resultado, e o artigo foi gerado
com valores REGISTRADOS no repositorio (_valores_registrados.py). Este script
fecha essa pendencia, em oito etapas, sem reexecutar nenhum experimento:

  1. confere que nenhum .docx esta aberto no Word (trava a escrita);
  2. confere que os tres JSONs existem em Mestrado_PETR4/;
  3. compara, chave a chave, cada valor registrado com o JSON verdadeiro;
  4. compara o SVM e o XGBoost do Cap. 4 com resultados_modelos_petr4.csv,
     se o CSV existir;
  5. informa a base_master_petr4.csv (linhas e periodo), so para registro;
  6. regenera o artigo inteiro com _gerar_artigo.py, ja com os JSONs reais;
  7. mostra toda linha do main.tex (EN e PT) que mudou -- cada mudanca e um
     numero do artigo que estava diferente do resultado real;
  8. confere as regras do evento no main.tex em ingles (resumo <= 250
     palavras e sem citacao, anonimato, marcas de rascunho, citacoes no .bib).

Grava RELATORIO_VALIDACAO_CASA.md e .docx ao lado deste arquivo. Sai com
codigo 0 se tudo conferir e 1 se houver divergencia ou regra violada.

NAO rodar de novo o script 10 (comite quantilico) nem o 04: o 04 regrava a
base_master_petr4.csv com a safra 2016-2026, e o 10 passaria a usar ~2.590
pregoes em vez dos 1.964 (safra 2018-2025) que o artigo reporta.
"""
import difflib
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# O console do Windows abre em cp1252, que nao imprime o sinal de menos
# tipografico (U+2212) nem o traco medio (U+2013) -- os dois aparecem no
# relatorio. Sem isto o script morre de UnicodeEncodeError na etapa 5,
# DEPOIS de ter feito a conferencia inteira, e as etapas 6 a 8 nunca
# rodam. Como este script existe para ser rodado em outra maquina, ele
# nao pode depender da pagina de codigo do console. O .md continua UTF-8.
for _fluxo in (sys.stdout, sys.stderr):
    if hasattr(_fluxo, "reconfigure"):
        _fluxo.reconfigure(encoding="utf-8", errors="replace")

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
DADOS = RAIZ / "Mestrado_PETR4"
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent))
from _valores_registrados import CAP4_DIRECAO, SUBSTITUTO  # noqa: E402

REL = []          # linhas do relatorio
FALHAS = []       # o que impede dizer "conferido"
AVISOS = []       # o que nao impede, mas precisa de decisao


def diz(s=""):
    print(s)
    REL.append(s)


def falha(s):
    FALHAS.append(s)
    diz("- **FALHA:** " + s)


def aviso(s):
    AVISOS.append(s)
    diz("- **AVISO:** " + s)


def casas(v):
    """Casas decimais com que o valor foi registrado (0,4973 -> 4)."""
    t = repr(float(v))
    return 0 if float(v).is_integer() else len(t.split(".")[1])


def confere(registrado, real, caminho, linhas):
    """Desce pelo dicionario registrado e compara folha a folha. A tolerancia
    e meia unidade da ultima casa registrada: 0,4973 aceita 0,49727."""
    if isinstance(registrado, dict):
        if not isinstance(real, dict):
            linhas.append((caminho, registrado, real, "estrutura diferente"))
            return
        for k, v in registrado.items():
            if k not in real:
                linhas.append((f"{caminho}.{k}", v, "AUSENTE", "chave nao existe no JSON"))
            else:
                confere(v, real[k], f"{caminho}.{k}", linhas)
        return
    if isinstance(registrado, list):
        if not isinstance(real, list) or len(real) != len(registrado):
            linhas.append((caminho, registrado, real, "lista diferente"))
            return
        for i, (a, b) in enumerate(zip(registrado, real)):
            confere(a, b, f"{caminho}[{i}]", linhas)
        return
    try:
        tol = 0.5 * 10 ** (-casas(registrado)) + 1e-12
        ok = abs(float(registrado) - float(real)) <= tol
    except (TypeError, ValueError):
        ok = registrado == real
    linhas.append((caminho, registrado, real, "ok" if ok else "DIVERGE"))


# --------------------------------------------------------------------------
diz("# Relatório de validação do artigo do FLAIRS-40")
diz()
diz(f"Gerado por `validar_em_casa.py` em {datetime.now():%d/%m/%Y %H:%M}.")
diz()

# 1. Word aberto
diz("## 1  Arquivos abertos no Word")
diz()
abertos = sorted(p.name for p in AQUI.rglob("~$*"))
if abertos:
    diz("Feche o Word e rode de novo. Arquivos travados: " + ", ".join(abertos))
    sys.exit(1)
diz("Nenhum. Pode gerar.")
diz()

# 2. os JSONs
diz("## 2  Os três JSONs de resultado")
diz()
faltam = [n for n in SUBSTITUTO if not (DADOS / n).exists()]
for n in SUBSTITUTO:
    diz(f"- `{n}`: {'**FALTA**' if n in faltam else 'presente'}")
diz()
if faltam:
    diz("Sem os três arquivos não há o que validar. Procure-os nesta máquina "
        "(em geral em `Mestrado_PETR4/`) ou num backup, copie para "
        f"`{DADOS}` e rode de novo.")
    sys.exit(1)

# 3. registrado x real
diz("## 3  Valores registrados contra os JSONs verdadeiros")
diz()
diz("| JSON | Chave | Registrado | Real | Situação |")
diz("|---|---|---|---|---|")
n_div = 0
for nome, reg in SUBSTITUTO.items():
    real = json.loads((DADOS / nome).read_text(encoding="utf-8"))
    linhas = []
    confere(reg, real, "", linhas)
    for cam, a, b, sit in linhas:
        if sit != "ok":
            n_div += 1
        diz(f"| `{nome.replace('.json', '')}` | `{cam.lstrip('.')}` | {a} | {b} | "
            f"{'ok' if sit == 'ok' else '**' + sit + '**'} |")
diz()
if n_div:
    falha(f"{n_div} valor(es) registrado(s) diferente(s) do JSON verdadeiro. "
          "A etapa 7 mostra onde o texto do artigo mudou por causa disso.")
else:
    diz("Todos os valores registrados conferem com os JSONs verdadeiros.")
diz()

# 4. SVM e XGBoost do Cap. 4 x CSV
diz("## 4  SVM e XGBoost: Cap. 4 da dissertação contra o CSV do script 04")
diz()
csv = DADOS / "resultados_modelos_petr4.csv"
if not csv.exists():
    aviso("`resultados_modelos_petr4.csv` não está nesta máquina; o artigo "
          "continua apoiado na tab:resultados_direcao do Cap. 4, conferida "
          "contra o modelo_meta.json.")
else:
    import pandas as pd
    df = pd.read_csv(csv)
    diz("| Modelo | Cap. 4 (acurácia; AUC) | CSV (acurácia; AUC) | Situação |")
    diz("|---|---|---|---|")
    for rot, (acc, auc) in CAP4_DIRECAO.items():
        lin = df[df["Modelo"] == rot]
        if lin.empty:
            falha(f"modelo '{rot}' não está no CSV")
            continue
        a, u = float(lin["Acurácia"].iloc[0]), float(lin["AUC-ROC"].iloc[0])
        ok = abs(a - acc) <= 0.005 and abs(u - auc) <= 0.0006
        diz(f"| {rot} | {acc}; {auc} | {a:.2f}; {u:.4f} | "
            f"{'ok' if ok else '**DIVERGE**'} |")
        if not ok:
            falha(f"{rot}: Cap. 4 diz {acc}/{auc}, o CSV diz {a:.2f}/{u:.4f}")
diz()

# 5. base_master (so registro)
diz("## 5  `base_master_petr4.csv` (só para registro)")
diz()
bm = DADOS / "base_master_petr4.csv"
if bm.exists():
    import pandas as pd
    d = pd.read_csv(bm, usecols=[0])
    datas = pd.to_datetime(d.iloc[:, 0], errors="coerce")
    diz(f"{len(d)} linhas, de {datas.min():%d/%m/%Y} a {datas.max():%d/%m/%Y}. "
        "O comitê do artigo (1.964 = 1.986 − 22) é da base 2018–2025; se esta "
        "base for a de 2016–2026, é o esperado depois do script 04, e **não** "
        "se deve rodar o script 10 de novo.")
else:
    diz("Não está nesta máquina. Nada a fazer: o artigo não a lê.")
diz()

# 5b. a revisao do autor de 30/12/2026: GARCH so no treino e teste do comite
diz("## 5b  Revisão de 30/12: GARCH só no treino e teste formal do comitê")
diz()
REVJ = AQUI / "dados" / "revisao_flairs.json"
S14 = AQUI.parent.parent / "src" / "modelagem" / "14_revisao_flairs.py"
if REVJ.exists():
    diz(f"`{REVJ.name}` já existe (rodada anterior); não roda de novo. Para "
        "refazer, apagar o arquivo e rodar este validador outra vez.")
elif not ((DADOS / "base_master_petr4.csv").exists()
          and (DADOS / "noticias_com_sentimento.csv").exists()):
    falha("faltam `base_master_petr4.csv` ou `noticias_com_sentimento.csv` em "
          "Mestrado_PETR4: o script 14 não pode rodar.")
else:
    diz("Rodando `src/modelagem/14_revisao_flairs.py` (alguns minutos)...")
    r14 = subprocess.run([sys.executable, str(S14)], capture_output=True, text=True,
                         encoding="utf-8", errors="replace")
    diz("```")
    diz("\n".join((r14.stdout + r14.stderr).strip().splitlines()[-12:]))
    diz("```")
    if r14.returncode != 0:
        falha("o script 14 parou (saída acima).")
if REVJ.exists():
    rv = json.loads(REVJ.read_text(encoding="utf-8"))
    g, c = rv["garch_treino"], rv["comite"]
    for nome, ok in (("reproduz o script 06 com a GARCH original", g["significancia"]["reproduz"]),
                     ("reproduz o script 04 com a GARCH original", g["selecao_auc_validacao"]["reproduz"]),
                     ("reproduz os 1.964 pregões do comitê", c["reproduz_registrado"])):
        diz(f"- {nome}: **{'sim' if ok else 'NÃO'}**")
        if not ok and "script 04" in nome:
            aviso("a seleção do 04 (652 pregões) não se reproduz da base atual, "
                  "como era de esperar: o artigo passa a reportar a seleção "
                  "refeita pelo script 14 no teste de 653 pregões do 06")
        elif not ok:
            falha(f"não {nome} — o gerador vai parar; ver PEDACO_7, seção 5")
    gs = g["significancia"]
    diz(f"- Fusão: {gs['original']['acc_data_fusion']}% (GARCH na série) → "
        f"{gs['garch_treino']['acc_data_fusion']}% (GARCH no treino); classe "
        f"majoritária {gs['garch_treino']['acc_classe_majoritaria']}%.")
    t = c["recorte_2018_2025"]["testes"]
    diz(f"- Comitê ponderado × HAR, DM (quadrática): p = "
        f"{t['Q1_quantil_pesos_sent_vs_HAR']['dm_quadratica']['p_bicaudal']}; "
        f"ponderado × pesos iguais: p = "
        f"{t['ponderado_vs_iguais_Q1']['dm_quadratica']['p_bicaudal']}; IC95 do "
        f"R²-OS: {t['Q1_quantil_pesos_sent_vs_HAR']['bootstrap_R2_OS_pct']['ic95']}.")
    diz(f"- Série 2016–2026: R²-OS do comitê = "
        f"{c['serie_inteira_2016_2026']['R2_OS_vs_B0_pct']['Q1_quantil_pesos_sent']}%.")
    diz()
    diz("**Commitar `dados/revisao_flairs.json`**: ele é versionado, e é o que "
        "leva o resultado à máquina do trabalho.")
diz()

# 6. regenerar com os JSONs reais
diz("## 6  Regeneração do artigo com os JSONs verdadeiros")
diz()
antes = {lang: (AQUI / f"overleaf_{lang}" / "main.tex").read_text(encoding="utf-8")
         for lang in ("en", "pt")}
r = subprocess.run([sys.executable, str(AQUI / "_gerar_artigo.py")], cwd=str(AQUI),
                   capture_output=True, text=True, encoding="utf-8", errors="replace")
if r.returncode != 0:
    falha("`_gerar_artigo.py` parou. Saída final:")
    diz("```")
    diz("\n".join((r.stdout + r.stderr).strip().splitlines()[-25:]))
    diz("```")
    diz()
    diz("As conferências internas do gerador (653 = último quarto de 2.612; "
        "1.964 = 1.986 − 22; Cap. 4 = modelo_meta.json; citações no .bib) "
        "param a geração quando um dado não bate: a mensagem acima diz qual.")
else:
    diz("Gerado sem erro: `ARTIGO_EN/PT.docx`, `overleaf_en/pt`, partes e zips.")
    for l in (r.stdout + r.stderr).splitlines():
        if "[ATENCAO]" in l or "TRAVADO" in l:
            aviso(l.strip())
diz()

# 7. o que mudou no texto
diz("## 7  O que mudou no texto do artigo")
diz()
mudou = False
for lang in ("en", "pt"):
    depois = (AQUI / f"overleaf_{lang}" / "main.tex").read_text(encoding="utf-8")
    dif = [l for l in difflib.unified_diff(antes[lang].splitlines(),
                                           depois.splitlines(), lineterm="", n=0)
           if l[:1] in "+-" and not l.startswith(("+++", "---"))
           and "Status:" not in l]
    if dif:
        mudou = True
        diz(f"**{lang.upper()}** — {len(dif)} linha(s):")
        diz()
        diz("```")
        diz("\n".join(dif[:200]))
        diz("```")
        diz()
if not mudou:
    diz("Nenhuma linha mudou: o artigo gerado com os valores registrados é "
        "idêntico ao gerado com os JSONs verdadeiros.")
elif n_div == 0:
    aviso("o texto mudou sem divergência de valor registrado: ver as linhas "
          "acima (pode ser arredondamento de borda).")
diz()

# 8. regras do evento
diz("## 8  Regras do FLAIRS-40 no main.tex em inglês")
diz()
tex = (AQUI / "overleaf_en" / "main.tex").read_text(encoding="utf-8")
corpo = tex[tex.find("\\begin{document}"):]
# os comentarios do LaTeX nao vao para o PDF (e citam "natbib" de proposito)
corpo = re.sub(r"(?<!\\)%.*", "", corpo)
m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", corpo, re.S)
resumo = re.sub(r"\\(begin|end)\{quote\}", "", m.group(1)) if m else ""
n_pal = len(resumo.split())
diz(f"- Resumo: {n_pal} palavras (limite 250).")
if n_pal > 250:
    falha(f"resumo com {n_pal} palavras")
if re.search(r"\\cite[a-z]*\{", resumo):
    falha("o resumo tem citação (proibido pelas instruções, linha 315)")
for proibido in ("Piece ", "Pedaço", "[to confirm]", "(?)", "TODO", "??",
                 "\\input", "natbib"):
    if proibido in corpo:
        falha(f"marca proibida no main.tex EN: `{proibido}`")
for nome in ("Vanderlei", "Nievola", "Paraiso", "PUCPR", "PUC-PR", "PUCPR",
             "github", "http://", "https://", "Acknowledg"):
    if nome.lower() in corpo.lower():
        falha(f"a versão EN identifica os autores: `{nome}`")
bib = (AQUI / "overleaf_en" / "references.bib").read_text(encoding="utf-8")
chaves_bib = set(re.findall(r"@\w+\{([^,]+),", bib))
citadas = set(c.strip() for g in re.findall(r"\\cite[a-z]*\{([^}]*)\}", corpo)
              for c in g.split(","))
fora = sorted(citadas - chaves_bib)
diz(f"- Citações: {len(citadas)} chaves, {len(fora)} fora do .bib.")
if fora:
    falha("citações sem entrada no .bib: " + ", ".join(fora))
if not FALHAS:
    diz("- Anonimato, marcas de rascunho e citações: ok.")
diz()

# extra: divergencia conhecida na dissertacao
cap4 = (RAIZ / "Exame_qualificacao" / "PesquisaMestrado_Qualificacao" /
        "capitulos" / "4-resultados.tex").read_text(encoding="utf-8")
if "trezentos e quarenta em seiscentos e cinquenta e dois" in cap4:
    aviso("a dissertação (Cap. 4) ainda diz \"340 de 652\"; o JSON da direção "
          "diz 336 de 653. O artigo segue o JSON. Corrigir a dissertação.")
    diz()

# resultado
diz("## Resultado")
diz()
if FALHAS:
    diz(f"**NÃO CONFERIDO** — {len(FALHAS)} falha(s). Corrigir antes de enviar "
        "aos orientadores:")
    for f in FALHAS:
        diz(f"- {f}")
else:
    diz("**CONFERIDO.** Os números do artigo são os dos resultados verdadeiros, "
        "e as regras do evento estão cumpridas. Pode enviar aos orientadores.")
if AVISOS:
    diz()
    diz("Avisos (não impedem o envio, pedem decisão):")
    for a in AVISOS:
        diz(f"- {a}")

md = AQUI / "RELATORIO_VALIDACAO_CASA.md"
md.write_text("\n".join(REL) + "\n", encoding="utf-8")
try:
    import _md_para_docx as MD
    MD.converte(md)
    print(f"\nRelatório: {md} (e .docx)")
except Exception as e:  # o .docx e conveniencia; o .md basta
    print(f"\nRelatório: {md} (o .docx falhou: {e})")
sys.exit(1 if FALHAS else 0)
