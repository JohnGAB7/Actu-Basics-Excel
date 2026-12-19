#!/usr/bin/env python3
"""Contrôles du Niveau 3 « Analyse de données » : calculs, découpage de la voix, repères, cohérence FR/EN.

    python3 verifier.py      (sort en erreur au premier écart)

- Chaque nombre montré dans les leçons, les exercices et le projet est recalculé ici (aucun résultat non vérifié),
  y compris l'ordre des tris, les lignes masquées par un filtre et les cellules colorées par une règle.
- Voix (DEC-044) : chaque morceau commence par une majuscule et fait au moins quatre mots ; aucun « : » ni « ; » suivi
  d'une espace ; aucun code d'erreur au milieu d'une phrase.
- Repères « mot:… » présents dans la voix (schémas, cartons, graphiques) ; FR et EN ont les mêmes séquences, états,
  cellules et valeurs de graphique.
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


# Données des leçons : (conseiller, région, produit, primes)
V = [("Awa", "Nord", "Auto", 3600), ("Bruno", "Sud", "Habitation", 2400), ("Chloé", "Nord", "Santé", 4500),
     ("Daniel", "Est", "Auto", 1800), ("Emma", "Sud", "Auto", 2700), ("Farid", "Est", "Santé", 3000)]
total = sum(v[3] for v in V)
ok(total == 18000, "total des leçons")
# ---------------------------------------------------------------- leçon 1 : tri et filtre
tri = sorted(V, key=lambda v: -v[3])
ok([v[0] for v in tri] == ["Chloé", "Awa", "Farid", "Emma", "Bruno", "Daniel"], "l1 ex1 tri décroissant")
tri2 = sorted(V, key=lambda v: (v[1], -v[3]))
ok([v[0] for v in tri2] == ["Farid", "Daniel", "Chloé", "Awa", "Emma", "Bruno"], "l1 ex2 tri à deux niveaux")
visibles = [i + 2 for i, v in enumerate(V) if v[2] == "Auto"]
ok(visibles == [2, 5, 6], "l1 ex3 lignes visibles du filtre Auto")
ok(sum(v[3] for v in V if v[2] == "Auto") == 8100, "l1 piège SOUS.TOTAL")
faux_tri = list(zip([v[0] for v in V], sorted((v[3] for v in V), reverse=True)))
ok(faux_tri[0] == ("Awa", 4500), "l1 erreur tri d'une colonne seule")
# ---------------------------------------------------------------- leçon 2 : tableaux
comm = [D(v[3]) * D("0.05") for v in V]
ok(comm == [180, 120, 225, 90, 135, 150] and sum(comm) == 900, "l2 ex2 colonne calculée")
ok(total + 2000 == 20000, "l2 ex3 extension du tableau")
# ---------------------------------------------------------------- leçon 3 : mise en forme conditionnelle
ok([i + 2 for i, v in enumerate(V) if v[3] > 3000] == [2, 4], "l3 ex1 supérieur à 3 000")
ok(3200 > 3000 and [i + 2 for i, v in enumerate(V) if v[3] < 2000] == [5], "l3 ex2")
ok([i + 2 for i, v in enumerate(V) if v[3] >= 3000] == [2, 4, 7], "l3 ex3 ligne entière")
# ---------------------------------------------------------------- leçon 4 : validation
ok(not (0 <= 120 <= 50) and 0 <= 6 <= 50 and not (0 <= 80 <= 50), "l4 bornes")
# ---------------------------------------------------------------- leçon 5 : graphiques
reg = {r: sum(v[3] for v in V if v[1] == r) for r in ("Nord", "Sud", "Est")}
ok(reg == {"Nord": 8100, "Sud": 5100, "Est": 4800}, "l5 ex1 primes par région")
mois = [12000, 13500, 12800, 15200, 16000, 17500]
ok(mois[-1] - mois[0] == 5500 and round(D(5500) / 12000 * 100, 1) == D("45.8") and mois[2] < mois[1], "l5 ex2 courbe")
prod = {p: sum(v[3] for v in V if v[2] == p) for p in ("Auto", "Habitation", "Santé")}
parts = {p: round(D(x) / total * 100, 1) for p, x in prod.items()}
ok(prod == {"Auto": 8100, "Habitation": 2400, "Santé": 7500} and parts == {"Auto": 45, "Habitation": D("13.3"),
   "Santé": D("41.7")} and sum(parts.values()) == 100, "l5 ex3 secteurs")
ok(round(D(8100 - 4500) / (4800 - 4500)) == 12 and round(D(8100) / 4800, 1) == D("1.7"), "l5 axe tronqué")
# ---------------------------------------------------------------- leçon 6 : nettoyage
ok(" ".join("  Awa".split()) == "Awa" and len("  Awa") == 5 and " ".join("Chloé Martin   ".split()) == "Chloé Martin",
   "l6 ex1 SUPPRESPACE")
ok(total + 2400 == 20400 and 20400 - 18000 == 2400, "l6 ex2 doublon")
ok(total - 2700 == 15300 and sum(1 for v in V if v[0] != "Emma") == 5, "l6 erreur nombre en texte")
# ---------------------------------------------------------------- exercices et projet
E = [("Gaël", "Nord", "Auto", 3300), ("Hana", "Sud", "Santé", 2100), ("Ibrahim", "Nord", "Santé", 4200),
     ("Jade", "Est", "Auto", 3000), ("Kofi", "Sud", "Habitation", 2400), ("Lou", "Est", "Santé", 1800)]
ok([v[0] for v in sorted(E, key=lambda v: -v[3])] == ["Ibrahim", "Gaël", "Jade", "Kofi", "Hana", "Lou"], "ex1 tri")
ok(sum(v[3] for v in E) == 16800 and sum(v[3] for v in E if v[2] == "Santé") == 8100, "ex2 SOMME / SOUS.TOTAL")
ok([i + 3 for i, v in enumerate(E[1:]) if v[2] == "Santé"] == [3, 4, 7], "ex2 lignes visibles")
ok([v[0] for v in E if v[3] > 3000] == ["Gaël", "Ibrahim"], "ex3 supérieur à (frontière exclue)")
ok([i + 2 for i, v in enumerate(E) if v[3] >= 3000] == [2, 4, 5] and 3 * 3 == 9, "ex5 lignes entières")
e6 = [("Gaël", 3300), (" Hana ", "2100"), ("Ibrahim", 4200), ("Gaël", 3300), ("Jade", 3000)]
nb_av = sum(isinstance(x, int) for _, x in e6)
so_av = sum(x for _, x in e6 if isinstance(x, int))
propre = []
for n, x in e6:
    l = (n.strip(), int(x))
    if l not in propre:
        propre.append(l)
ok((nb_av, so_av) == (4, 13800) and (len(propre), sum(x for _, x in propre)) == (4, 12600), "ex6 nettoyage")
proj = {r: sum(v[3] for v in E if v[1] == r) for r in ("Nord", "Est", "Sud")}
ok(proj == {"Nord": 7500, "Est": 4800, "Sud": 4500} and sum(proj.values()) == 16800, "projet régions")
ok([v[0] for v in sorted(E, key=lambda v: -v[3]) if v[3] >= 3000] == ["Ibrahim", "Gaël", "Jade"], "projet vert")

# ---------------------------------------------------------------- voix et cohérence
FICHIERS = ["ouverture", "chapitres"] + [f"lecon-{k}" for k in range(1, 7)] + ["exercices"]


def morceaux(texte: str) -> list[str]:
    texte = re.sub(r"\s+", " ", texte).strip()
    return [p for p in re.split(r"(?<=[.!?…])\s+(?=\S)", texte) if p.strip()]


def mots(p: str) -> int:
    p = re.sub(r"=[^\s]+", " formule ", p)
    return len(re.findall(r"[\wÀ-ÿ€%$.'’-]+", p))


tl = {}
for nom in FICHIERS:
    for lg in ("fr", "en"):
        f = ICI / f"{nom}-{lg}.yaml"
        if not f.exists():
            ok(False, f"{f.name} absent")
            continue
        brut = f.read_text(encoding="utf-8")
        tl[(nom, lg)] = yaml.safe_load(brut)
        for s in tl[(nom, lg)]["sequences"]:
            v = (s.get("voix") or "").strip()
            ok(not re.search(r"[:;]\s", v), f"{f.name} {s['id']} : « : » ou « ; » dans la voix")
            for p in morceaux(v):
                ok(p[0].isupper() or p[0] in "«“\"0123456789", f"{f.name} {s['id']} : minuscule au début de « {p[:40]} »")
                ok(mots(p) >= 4, f"{f.name} {s['id']} : moins de quatre mots « {p} »")
            for m in re.finditer(r"#[A-Z/0]+[!?]\s+(\S+)", v):
                ok(m.group(1)[0].isupper(), f"{f.name} {s['id']} : code d'erreur au milieu d'une phrase")
            pr = s.get("perso") or {}
            reperes = [e.get("a", "") for e in s.get("etats", [])[1:]] + [c.get("a", "") for c in pr.get("poses", [])] \
                + [pr.get("a_bulle", ""), pr.get("fin_bulle", "")] + [p.get("a", "") for p in s.get("points", [])] \
                + [s.get("trace_a", ""), s.get("faux_a", ""), s.get("corrige_a", "")] \
                + [h.get("a", "") for h in s.get("surligne") or []] + [n.get("a", "") for n in s.get("notes") or []] \
                + [(s.get("resultat") or {}).get("a", "") if isinstance(s.get("resultat"), dict) else ""]
            toks = [t.lower().strip(".") for t in re.findall(r"\w[\w'’.-]*", v)]
            for r in reperes:
                m = re.match(r"mot:(.+?)(?:#(\d+))?$", str(r))
                if m:
                    ok(m.group(1).lower() in toks, f"{f.name} {s['id']} : repère {m.group(1)!r} absent de la voix")
                    ok(toks.count(m.group(1).lower()) >= int(m.group(2) or 1), f"{f.name} {s['id']} : {r} trop loin")
    if (nom, "fr") in tl and (nom, "en") in tl:
        a, b = tl[(nom, "fr")]["sequences"], tl[(nom, "en")]["sequences"]
        ok([s["id"] for s in a] == [s["id"] for s in b], f"{nom} : séquences FR/EN différentes")
        for x, y in zip(a, b):
            ok(x["type"] == y["type"] and len(x.get("etats", [])) == len(y.get("etats", []))
               and len(x.get("points", [])) == len(y.get("points", [])), f"{nom} {x['id']} : FR/EN")
            if x["type"] == "graphique":
                ok(x["valeurs"] == y["valeurs"] and len(x["categories"]) == len(y["categories"]),
                   f"{nom} {x['id']} : graphique FR/EN différent")
            if x["type"] == "schema":
                for ex, ey in zip(x["etats"], y["etats"]):
                    vx, vy = ex.get("valeurs"), ey.get("valeurs")
                    ok((vx is None) == (vy is None) and (vx is None or set(vx) == set(vy)),
                       f"{nom} {x['id']} : cellules FR/EN différentes")

for lg in ("fr", "en"):
    for s in tl.get(("chapitres", lg), {}).get("sequences", []):
        ok(not re.search(r"bienvenue|bonjour|welcome|hello", s["voix"], re.I), f"chapitres-{lg} {s['id']} : salutation")
        ok(":" not in s["voix"] and ";" not in s["voix"], f"chapitres-{lg} {s['id']} : deux-points ou point-virgule")

if erreurs:
    print("\n".join("ÉCART : " + e for e in erreurs))
    sys.exit(1)
print("Contrôles du Niveau 3 : calculs, voix, repères et cohérence FR/EN conformes.")
