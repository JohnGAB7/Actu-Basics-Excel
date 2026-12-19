#!/usr/bin/env python3
"""Contrôles du cours complet Niveau 1 : calculs des exercices, découpage de la voix, cohérence FR/EN.

    python3 verifier.py      (sort en erreur au premier écart)

- Chaque nombre des corrections est recalculé ici (règle : aucun résultat non vérifié).
- Voix (DEC-044) : chaque morceau commence par une majuscule et fait au moins quatre mots ; aucune coupure
  après « : » ou « ; » (le découpeur de la voix coupe aussi à ces signes, donc ils sont interdits dans la voix).
- FR et EN ont les mêmes séquences, dans le même ordre, avec les mêmes états de schéma.
"""
from __future__ import annotations

import re
import sys
from decimal import Decimal as D
from pathlib import Path

import yaml

ICI = Path(__file__).resolve().parent
erreurs: list[str] = []


def ok(cond: bool, msg: str):
    if not cond:
        erreurs.append(msg)


# ---------------------------------------------------------------- calculs
def col(l: str) -> int:
    return ord(l) - 64

# Exercice 1 : plage B3:E8
ncol = col("E") - col("B") + 1
nlig = 8 - 3 + 1
ok((ncol, nlig, ncol * nlig) == (4, 6, 24), "ex1")
ok(8 - 3 == 5, "ex1 piège")
# Exercice 2 : format Pourcentage appliqué après la saisie (affichage = valeur × 100)
ok(D("0.08") * 100 == 8 and D(8) * 100 == 800, "ex2")
# Exercice 4 : =B2*C2
ok(6 * 2 == 12 and 6 * D("0.50") == 3 and 12 + 3 == 15 and 6 * D("2.50") == 15, "ex4")
# Exercice 5 : =Bn*Cn*(1+$F$1), F1 = 20 %
taux = D("0.20")
lignes = {2: (6, D("2.50")), 3: (8, D("1.25")), 4: (3, D("4.00"))}
attendu = {2: D("18.00"), 3: D("12.00"), 4: D("14.40")}
ok(1 + taux == D("1.2"), "ex5 1+20 %")
for n, (q, p) in lignes.items():
    ok(q * p * (1 + taux) == attendu[n], f"ex5 D{n}")
ok(lignes[2][0] * lignes[2][1] == 15 and lignes[3][0] * lignes[3][1] == 10 and lignes[4][0] * lignes[4][1] == 12,
   "ex5 produits intermédiaires")
# erreur fréquente : =B3*C3*(1+F2) avec F2 vide (compté 0)
ok(lignes[3][0] * lignes[3][1] * (1 + 0) == 10, "ex5 erreur")


# ---------------------------------------------------------------- voix
def morceaux(texte: str) -> list[str]:
    texte = re.sub(r"\s+", " ", texte).strip()
    return [p for p in re.split(r"(?<=[.!?…;:])\s+(?=\S)", texte) if p.strip()]


def mots(p: str) -> int:
    p = re.sub(r"=[A-Z0-9$*+\-/().,]+", " formule ", p)
    return len(re.findall(r"[\wÀ-ÿ€%$.'’-]+", p))


tl = {}
for nom in ("ouverture", "chapitres", "exercices"):
    for lg in ("fr", "en"):
        f = ICI / f"{nom}-{lg}.yaml"
        tl[(nom, lg)] = yaml.safe_load(f.read_text(encoding="utf-8"))
        for s in tl[(nom, lg)]["sequences"]:
            v = (s.get("voix") or "").strip()
            for p in morceaux(v):
                ok(p[0].isupper() or p[0] in "«“\"0123456789.", f"{f.name} {s['id']} : minuscule au début de « {p[:40]} »")
                ok(mots(p) >= 4, f"{f.name} {s['id']} : moins de quatre mots « {p} »")
                ok(not p.rstrip().endswith((":", ";")), f"{f.name} {s['id']} : coupure après : ou ; « {p[:40]} »")
            # repères mot:… présents dans la voix
            pr = s.get("perso") or {}
            reperes = [e.get("a", "") for e in s.get("etats", [])[1:]] + [c.get("a", "") for c in pr.get("poses", [])] \
                + [pr.get("a_bulle", ""), pr.get("fin_bulle", "")]
            for r in reperes:
                m = re.match(r"mot:(.+?)(?:#(\d+))?$", str(r))
                if m:
                    toks = [t.lower().strip(".") for t in re.findall(r"\w[\w'’.-]*", v)]
                    ok(m.group(1).lower() in toks, f"{f.name} {s['id']} : repère {m.group(1)!r} absent de la voix")
    a, b = tl[(nom, "fr")]["sequences"], tl[(nom, "en")]["sequences"]
    ok([s["id"] for s in a] == [s["id"] for s in b], f"{nom} : séquences FR/EN différentes")
    for x, y in zip(a, b):
        ok(x["type"] == y["type"] and len(x.get("etats", [])) == len(y.get("etats", [])), f"{nom} {x['id']} : FR/EN")
        if x["type"] == "schema":
            for ex, ey in zip(x["etats"], y["etats"]):
                vx, vy = ex.get("valeurs"), ey.get("valeurs")
                ok((vx is None) == (vy is None) and (vx is None or set(vx) == set(vy)),
                   f"{nom} {x['id']} : cellules FR/EN différentes")

# cartes de chapitre : aucune salutation (retour de JG du 15/12/2026 : une seule, au début de la vidéo)
for lg in ("fr", "en"):
    for s in tl[("chapitres", lg)]["sequences"]:
        ok(not re.search(r"bienvenue|bonjour|welcome|hello", s["voix"], re.I), f"chapitres-{lg} {s['id']} : salutation")
        ok(":" not in s["voix"] and ";" not in s["voix"], f"chapitres-{lg} {s['id']} : deux-points ou point-virgule")

if erreurs:
    print("\n".join("ÉCART : " + e for e in erreurs))
    sys.exit(1)
print("Contrôles du cours complet : calculs, voix et cohérence FR/EN conformes.")
