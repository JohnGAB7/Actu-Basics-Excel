#!/usr/bin/env python3
"""Produit les timelines anglaises *-en.yaml du Niveau 8 à partir des *-fr.yaml.

    cd traduction && python3 appliquer.py && python3 ../verifier.py

- textes.py : textes à l'écran (puces, notes, boîtes, cellules), noms anglais des fonctions, des tableaux et des
  paramètres, textes entre guillemets des formules ;
- voix_a.py … voix_d.py : voix anglaise de chaque séquence et repères « mot:… » correspondants.
Les formules sont traduites mécaniquement : noms des fonctions (SI.CONDITIONS → IFS, SOMMEPROD → SUMPRODUCT…),
séparateur « ; » → « , », virgule décimale → point, VRAI → TRUE, tableaux, paramètres et textes entre guillemets ;
les nombres et la structure ne changent pas (contrôlé par verifier.py). Toute chaîne sans traduction arrête le script.
"""
import re
import sys
from pathlib import Path

import yaml

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))
from textes import TR, FONCTIONS, NOMS, LITTERAUX, ENTETE_TEXTES  # noqa: E402
from voix_a import VOIX as VA  # noqa: E402
from voix_b import VOIX as VB  # noqa: E402
from voix_c import VOIX as VC  # noqa: E402
from voix_d import VOIX as VD  # noqa: E402

VOIX = {**VA, **VB, **VC, **VD}
NOMS_FICHIERS = {"ouverture": "opening", "chapitres": "chapters", "exercices": "exercises"}
GARDER = {"id", "type", "image", "son", "transition", "couleur", "fenetre_couleur", "hl"}
manque = []


def nombre(v: str) -> str | None:
    """Cellules et textes purement numériques : 1 200 → 1,200 ; 0,1 → 0.1 ; 1 500 € → €1,500 ; 12 % → 12%."""
    if not re.fullmatch(r"[\d  ,.€%×=+\-−<>≥·:()]+", v) or not re.search(r"\d", v):
        return None
    t = re.sub(r"(\d),(\d)", r"\1.\2", v)
    t = re.sub(r"(\d)[  ](?=\d{3}\b)", r"\1,", t)
    t = re.sub(r"(\d[\d,.]*) ?€", r"€\1", t)
    return re.sub(r"(\d) %", r"\1%", t)


def formule(f: str) -> str:
    """=SI.CONDITIONS(B2<25;"Jeune";VRAI;"Senior") → =IFS(B2<25,"Young",TRUE,"Senior") (aussi un morceau de formule)."""
    textes = []

    def garde(m):
        v = m.group(1)
        if v not in LITTERAUX:
            manquant(v, "texte de formule")
        textes.append('"' + LITTERAUX.get(v, v) + '"')
        return f"\x00{len(textes) - 1}\x00"
    f = re.sub(r'"([^"]*)"', garde, f)
    f = re.sub(r"(\d),(\d)", r"\1.\2", f).replace(";", ",")
    for fr, en in sorted(FONCTIONS.items(), key=lambda x: -len(x[0])):
        f = re.sub(rf"(?<![\w.]){re.escape(fr)}(?![\w.])", en, f)
    for fr, en in sorted(NOMS.items(), key=lambda x: -len(x[0])):
        f = re.sub(rf"(?<![\w.]){re.escape(fr)}(?![\w])", en, f)
    return re.sub(r"\x00(\d+)\x00", lambda m: textes[int(m.group(1))], f)


def code(l: str) -> str:
    return formule(l)


def manquant(s, ou):
    manque.append(f"{ou} : {s!r}")
    return s


def texte(s, chemin):
    if s in TR:
        return TR[s]
    if s.startswith("="):
        return formule(s)
    n = nombre(s)
    if n is not None:
        return n
    if re.fullmatch(r"[A-Z]{1,2}\d+(:[A-Z]{1,2}\d+)?|P-\d+|[A-Z]|", s):
        return s
    return manquant(s, "/".join(chemin))


def trad(o, chemin, reperes, sid):
    if isinstance(o, dict):
        return {k: v if k in GARDER or k == "remplissages" else trad(v, chemin + [str(k)], reperes, sid)
                for k, v in o.items()}
    if isinstance(o, list):
        if chemin and chemin[-1] == "lignes":
            return [code(l) for l in o]
        return [trad(v, chemin + [str(i)], reperes, sid) for i, v in enumerate(o)]
    if isinstance(o, str):
        if o.startswith("mot:"):
            k = o[4:]
            if k not in reperes:
                return manquant(o, f"{sid} repère")
            return "mot:" + reperes[k]
        if chemin[-1] == "voix":
            return o
        return texte(o, chemin)
    return o


for nom in ["ouverture", "chapitres"] + [f"lecon-{k}" for k in range(1, 7)] + ["exercices"]:
    fr = yaml.safe_load((ICI.parent / f"{nom}-fr.yaml").read_text(encoding="utf-8"))
    en = {"langue": "en", "nom_fichier": fr["nom_fichier"].replace("-fr", "-en").replace("lecon", "lesson")}
    for fa, fb in NOMS_FICHIERS.items():
        en["nom_fichier"] = en["nom_fichier"].replace(fa, fb)
    en["logo"] = fr["logo"].replace("-fr.png", "-en.png")
    en["personnages"] = fr["personnages"]
    en["textes"] = {k: ENTETE_TEXTES[k] for k in fr.get("textes", {})}
    seqs = []
    for s in fr["sequences"]:
        sid = s["id"]
        if sid not in VOIX:
            manque.append(f"{sid} : voix absente")
            continue
        v, reperes = VOIX[sid]
        t = trad({k: x for k, x in s.items() if k != "voix"}, [sid], reperes, sid)
        if s.get("voix"):
            t["voix"] = v
        seqs.append(t)
    en["sequences"] = seqs
    tete = (ICI.parent / f"{nom}-fr.yaml").read_text(encoding="utf-8").split("\n")
    com = [l for l in tete if l.startswith("#")]
    with (ICI.parent / f"{nom}-en.yaml").open("w", encoding="utf-8") as f:
        f.write("\n".join(com).replace("(FR)", "(EN)") + "\n# Traduction : traduction/appliquer.py\n")
        f.write(yaml.dump(en, allow_unicode=True, sort_keys=False, width=120))

if manque:
    print("\n".join(dict.fromkeys(manque)))
    sys.exit(1)
print("timelines anglaises écrites")
