#!/usr/bin/env python3
"""Contrôles du Niveau 2 « Formules essentielles » : calculs, découpage de la voix, repères, cohérence FR/EN.

    python3 verifier.py      (sort en erreur au premier écart)

- Chaque nombre montré dans les leçons, les exercices et le projet est recalculé ici (aucun résultat non vérifié).
- Voix (DEC-044) : chaque morceau commence par une majuscule et fait au moins quatre mots ; aucun « : » ni « ; » suivi
  d'une espace (le découpeur anglais coupe aussi à ces signes) ; aucun code d'erreur au milieu d'une phrase (« ! » et
  « ? » coupent la voix).
- Repères « mot:… » présents dans la voix ; FR et EN ont les mêmes séquences, états et cellules.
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


def moyenne(v):
    v = [x for x in v if x is not None]          # MOYENNE ignore les cellules vides
    return sum(v) / len(v)


# ---------------------------------------------------------------- leçon 1 : priorité
ok(2 + 3 * 4 == 14 and (2 + 3) * 4 == 20, "l1 ex1")
ok(D(80) * (1 + D("0.20")) == 96 and D(80) * 1 + D("0.20") == D("80.2"), "l1 ex2 / erreur")
ok((-2) ** 2 == 4 and 0 - 2 ** 2 == -4 and -(2 ** 2) == -4, "l1 piège (négation avant ^ dans Excel)")
# ---------------------------------------------------------------- leçon 2
contrats = [12, 8, 15, 6, 9]
primes = [3600, 2400, 4500, 1800, 2700]
ok(sum(contrats) == 50 and moyenne(contrats) == 10, "l2 ex1")
ok(min(primes) == 1800 and max(primes) == 4500 and 4500 - 1800 == 2700, "l2 ex2")
ok(sum(contrats[:4]) == 41, "l2 erreur plage")
ok(moyenne([12, 8, 15, None, 9]) == 11 and D(44) / 5 == D("8.8"), "l2 piège vide / zéro")
# ---------------------------------------------------------------- leçon 3
plage = [12, 8, "en congé", 6, None, 9]
nb = sum(isinstance(x, int) for x in plage)
nbval = sum(x is not None for x in plage)
ok((nb, nbval, len(plage) - nbval) == (4, 5, 1), "l3 ex1")
ok(round(D(4) / 6 * 100, 1) == D("66.7"), "l3 ex2 taux de saisie")
ok(sum(isinstance(x, int) for x in [12, 8, 15, "'6", 10, 9]) == 5, "l3 erreur texte")
# ---------------------------------------------------------------- leçon 4
ok([c >= 10 for c in contrats] == [True, False, True, False, False], "l4 ex1")
bonus = [p * D("0.05") if c >= 10 else 0 for c, p in zip(contrats, primes)]
ok(bonus == [180, 0, 225, 0, 0] and sum(bonus) == 405, "l4 ex2")
et = [c >= 10 and p >= 4000 for c, p in zip(contrats[:3], primes[:3])]
ou = [c >= 10 or p >= 4000 for c, p in zip(contrats[:3], primes[:3])]
ok(et == [False, False, True] and ou == [True, False, True], "l4 ex3")
ok(not (10 > 10) and 10 >= 10, "l4 erreur frontière")
# ---------------------------------------------------------------- leçon 5
total = sum(primes)
parts = [D(p) / total * 100 for p in primes]
ok(total == 15000 and parts == [24, 16, 30, 12, 18] and sum(parts) == 100, "l5 ex1")
ok([[a * t / 100 for t in (5, 10)] for a in (2000, 3000)] == [[100, 200], [150, 300]], "l5 ex2 mixte")
# ---------------------------------------------------------------- leçon 6
ok([D(12) / 30, D(8) / 20, D(15) / 25] == [D("0.4"), D("0.4"), D("0.6")], "l6 ex1")
ok(D(2400) * D("0.05") == 120 and D(3600) * D("0.05") == 180, "l6 ex2")
# ---------------------------------------------------------------- exercices et projet
ok(10 - 4 / 2 * 3 == 4 and (10 - 4) / 2 * 3 == 9, "ex1")
s2 = [14, 9, None, 11, 6]
v2 = [x for x in s2 if x is not None]
ok((sum(v2), moyenne(s2), min(v2), max(v2)) == (40, 10, 6, 14) and sum(v2) / 5 == 8, "ex2")
p3 = [25, "n.c.", 18, None, 30, "'12"]
ok(sum(isinstance(x, int) for x in p3) == 3 and sum(x is not None for x in p3) == 5, "ex3")
e4 = [(12, 3600), (10, 2950), (7, 2100)]
ok(["Bonus" if c >= 10 and p >= 3000 else "Non" for c, p in e4] == ["Bonus", "Non", "Non"], "ex4 ET")
ok(["Bonus" if c >= 10 or p >= 3000 else "Non" for c, p in e4] == ["Bonus", "Bonus", "Non"], "ex4 OU")
ok([[a * t / 100 for t in (2, 3)] for a in (1000, 2500)] == [[20, 30], [50, 75]], "ex5")
pc, pp = [11, 7, 14, 10, 8], [3300, 2100, 4200, 3000, 2400]
ok(sum(pc) == 50 and sum(pp) == 15000, "projet totaux")
ok([1 if c >= 10 else 0 for c in pc] == [1, 0, 1, 1, 0] and sum(1 for c in pc if c >= 10) == 3, "projet objectif")
ok([D(p) / 15000 * 100 for p in pp] == [22, 14, 28, 20, 16], "projet parts")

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
                + [pr.get("a_bulle", ""), pr.get("fin_bulle", "")] + [p.get("a", "") for p in s.get("points", [])]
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
print("Contrôles du Niveau 2 : calculs, voix, repères et cohérence FR/EN conformes.")
