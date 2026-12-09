# -*- coding: utf-8 -*-
# ==============================================================================
#   RECALCULAR APÓS A AUDITORIA MANUAL
#
#   Lê 224_pareceres_PARA_AUDITAR.csv já preenchido, aplica as decisões da
#   auditoria e reescreve resultado.json com os números definitivos. A partir
#   daí, basta rodar os geradores do artigo — eles leem este arquivo.
#
#   COMO A AUDITORIA É LIDA:
#     AUDITORIA_correto?  =  S   -> o veredito extraído está certo, mantém
#                            N   -> está errado; usa AUDITORIA_rotulo_certo
#                            X   -> não há veredito profissional; REMOVE o caso
#     AUDITORIA_rotulo_certo  =  Positive | Negative | Neutral
#                                (só é lido quando a coluna acima é N)
#
#   Linhas em branco na coluna de auditoria são tratadas como NÃO AUDITADAS e
#   o script avisa — ele não supõe que "em branco" significa "certo".
#
#   Uso:
#     python recalcular_apos_auditoria.py           # confere e mostra
#     python recalcular_apos_auditoria.py --gravar  # reescreve o JSON
# ==============================================================================
from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

AQUI = Path(__file__).resolve().parent
CSV = AQUI / "dados" / "224_pareceres_PARA_AUDITAR.csv"
JSON = AQUI / "dados" / "resultado.json"
CLASSES = ["Negative", "Neutral", "Positive"]

# os três primeiros números do funil não mudam com a auditoria: descrevem a
# coleta, não o conjunto de avaliação. São relidos do JSON atual.
ANTERIOR = json.loads(JSON.read_text(encoding="utf-8"))


def kappa_cohen(a: pd.Series, b: pd.Series) -> float:
    """Kappa de Cohen entre duas séries de rótulos."""
    n = len(a)
    po = (a.values == b.values).mean()
    pe = sum((a == c).mean() * (b == c).mean() for c in CLASSES)
    return float((po - pe) / (1 - pe)) if pe < 1 else 0.0


def main() -> None:
    gravar = "--gravar" in sys.argv
    d = pd.read_csv(CSV)
    print("=" * 74)
    print("  RECÁLCULO APÓS A AUDITORIA MANUAL")
    print("=" * 74)
    print(f"\n  linhas no arquivo: {len(d)}")

    col_ok = "AUDITORIA_correto?"
    col_rot = "AUDITORIA_rotulo_certo"
    if col_ok not in d.columns:
        sys.exit(f"  ERRO: coluna '{col_ok}' não existe no CSV.")

    marca = d[col_ok].astype(str).str.strip().str.upper()
    nao_auditadas = marca.isin(["", "NAN", "NONE"])
    if nao_auditadas.any():
        print(f"\n  ATENÇÃO: {int(nao_auditadas.sum())} linha(s) ainda SEM "
              f"auditoria.")
        print("  O script NÃO as conta como corretas. Preencha antes de "
              "gravar.")
        if gravar:
            sys.exit("\n  Gravação cancelada: auditoria incompleta.")

    validas = marca.isin(["S", "N"])
    removidas = marca.eq("X")
    print(f"\n  mantidas  (S) : {int(marca.eq('S').sum())}")
    print(f"  corrigidas(N) : {int(marca.eq('N').sum())}")
    print(f"  REMOVIDAS (X) : {int(removidas.sum())}")

    if not validas.any():
        print("\n  Nenhuma linha auditada ainda. Nada a calcular.")
        print("  Leia o GUIA_DA_AUDITORIA.docx e preencha o CSV primeiro.")
        return

    cor = d[validas].copy()
    # onde a auditoria disse N, o rótulo verdadeiro vem da coluna de correção
    troca = marca[validas].eq("N")
    cor["perito"] = cor["Rotulo_Especialista"]
    cor.loc[troca.values, "perito"] = (
        cor.loc[troca.values, col_rot].astype(str).str.strip().str.capitalize())

    ruins = ~cor["perito"].isin(CLASSES)
    if ruins.any():
        print(f"\n  ERRO: {int(ruins.sum())} linha(s) marcadas como N sem um "
              f"rótulo válido em '{col_rot}'.")
        for _, r in cor[ruins].head(5).iterrows():
            print(f"    · {str(r['Noticia'])[:70]}  -> '{r[col_rot]}'")
        if gravar:
            sys.exit("\n  Gravação cancelada.")
        cor = cor[~ruins]

    cor["modelo"] = cor["Sentimento_Rotulo"].astype(str).str.strip().str.capitalize()
    n = len(cor)
    acordo = float((cor["perito"] == cor["modelo"]).mean())
    kappa = kappa_cohen(cor["perito"], cor["modelo"])

    matriz = {a: {b: int(((cor["perito"] == a) & (cor["modelo"] == b)).sum())
                  for b in CLASSES} for a in CLASSES}
    por_classe = []
    for c in ["Positive", "Neutral", "Negative"]:
        sub = cor[cor["perito"] == c]
        por_classe.append({
            "classe": c, "n": int(len(sub)),
            "concordancia": round(float((sub["perito"] == sub["modelo"]).mean())
                                  if len(sub) else 0.0, 4)})

    novo = {
        "corpus": ANTERIOR["corpus"],
        "petrobras_no_titulo": ANTERIOR["petrobras_no_titulo"],
        "com_casa_de_analise": ANTERIOR["com_casa_de_analise"],
        "veredictos": ANTERIOR.get("veredictos", {}),
        "conjunto_limpo": n,
        "concordancia_preliminar": round(acordo, 4),
        "kappa_cohen": round(kappa, 4),
        "por_classe": por_classe,
        "matriz": matriz,
        "dist_especialista": {c: round(float((cor["perito"] == c).mean()), 4)
                              for c in ["Positive", "Negative", "Neutral"]},
        "dist_modelo": {c: round(float((cor["modelo"] == c).mean()), 4)
                        for c in ["Neutral", "Negative", "Positive"]},
        "auditoria": {
            "feita_em": pd.Timestamp.today().strftime("%Y-%m-%d"),
            "linhas_originais": int(len(d)),
            "mantidas": int(marca.eq("S").sum()),
            "corrigidas": int(marca.eq("N").sum()),
            "removidas": int(removidas.sum()),
            "anotador": "autor (anotador único)",
        },
    }

    print("\n" + "=" * 74)
    print("  O QUE MUDOU")
    print("=" * 74)
    print(f"\n  {'':<22} {'antes':>12} {'depois':>12}")
    print("  " + "-" * 50)
    for rot, a, b in [
        ("conjunto limpo", ANTERIOR["conjunto_limpo"], n),
        ("concordância", f"{ANTERIOR['concordancia_preliminar']:.2%}",
         f"{acordo:.2%}"),
        ("kappa de Cohen", f"{ANTERIOR['kappa_cohen']:.4f}", f"{kappa:.4f}"),
    ]:
        print(f"  {rot:<22} {str(a):>12} {str(b):>12}")

    print(f"\n  concordância por classe:")
    for pc in por_classe:
        print(f"    {pc['classe']:<10} n={pc['n']:>4}   {pc['concordancia']:.1%}")

    if gravar:
        JSON.write_text(json.dumps(novo, indent=1, ensure_ascii=False),
                        encoding="utf-8")
        print(f"\n  GRAVADO: {JSON.name} — o campo AVISO foi removido.")
        print("\n  Agora rode, nesta ordem:")
        print("    python ../Artigo_WASSA2027/_figuras.py")
        print("    python ../Artigo_WASSA2027/_gerar_artigo.py")
        print("    python ../_gerar_plano_wassa.py")
    else:
        print("\n  Nada foi gravado. Para gravar:")
        print("    python recalcular_apos_auditoria.py --gravar")


if __name__ == "__main__":
    main()
