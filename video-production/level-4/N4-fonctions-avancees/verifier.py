#!/usr/bin/env python3
"""Contrôles du Niveau 4 « Fonctions avancées » : calculs, découpage de la voix, repères, cohérence FR/EN.

    python3 verifier.py      (sort en erreur au premier écart)

- Chaque nombre montré dans les leçons, les exercices et le projet est recalculé ici avec une version Python des
  fonctions d'Excel (RECHERCHEX, INDEX, EQUIV, SOMME.SI.ENS, NB.SI.ENS, GAUCHE, DROITE, STXT, NBCAR, CNUM, DATE,
  FIN.MOIS, UNIQUE, FILTRE, TRIER), puis comparé aux cellules affichées dans les timelines.
- Voix (DEC-044) : chaque morceau commence par une majuscule et fait au moins quatre mots ; aucun « : » ni « ; » suivi
  d'une espace ; aucun code d'erreur au milieu d'une phrase.
- Repères « mot:… » présents dans la voix ; FR et EN ont les mêmes séquences, états, cellules et valeurs de graphique.
"""
from __future__ import annotations

import calendar
import re
import sys
from datetime import date, timedelta
from pathlib import Path

import yaml

ICI = Path(__file__).resolve().parent
erreurs: list[str] = []


def ok(cond: bool, msg: str):
    if not cond:
        erreurs.append(msg)


# ---------------------------------------------------------------- fonctions d'Excel, version Python
def recherchex(v, cherche, renvoie, defaut="#N/A"):
    return renvoie[cherche.index(v)] if v in cherche else defaut


def equiv(v, plage):
    return plage.index(v) + 1 if v in plage else "#N/A"


def index(plage, n):
    return plage[n - 1]


def somme_si_ens(somme, *paires):
    return sum(s for k, s in enumerate(somme) if all(cond(p[k]) for p, cond in zip(paires[::2], paires[1::2])))


def nb_si_ens(*paires):
    return sum(1 for k in range(len(paires[0])) if all(cond(p[k]) for p, cond in zip(paires[::2], paires[1::2])))


def serie(d: date) -> int:           # numéro de série d'Excel (calendrier 1900)
    return (d - date(1899, 12, 30)).days


def date_xl(a, m, j):                # DATE d'Excel : les mois et les jours qui débordent passent au suivant
    a, m = a + (m - 1) // 12, (m - 1) % 12 + 1
    return date(a, m, 1) + timedelta(days=j - 1)


def fin_mois(d: date, n: int) -> date:
    a, m = d.year + (d.month - 1 + n) // 12, (d.month - 1 + n) % 12 + 1
    return date(a, m, calendar.monthrange(a, m)[1])


def unique(l):
    return list(dict.fromkeys(l))


def eur(n: int) -> str:
    return f"{n:,}".replace(",", " ") + " €"


def fr(d: date) -> str:
    return d.strftime("%d/%m/%Y")


def cellules(nom: str, lg: str, sid: str, k: int = -1) -> dict:
    """Valeurs affichées dans l'état k d'une séquence (les ancres YAML sont déjà résolues)."""
    tl = yaml.safe_load((ICI / f"{nom}-{lg}.yaml").read_text(encoding="utf-8"))
    s = next(x for x in tl["sequences"] if x["id"] == sid)
    vals = {}
    for e in s["etats"][: (k % len(s["etats"])) + 1]:
        if e.get("valeurs") is not None:
            vals = dict(e["valeurs"])
    return {c: str(v) for c, v in vals.items()}


def attendu(nom, sid, cell, val, k=-1):
    v = cellules(nom, "fr", sid, k).get(cell)
    ok(v == str(val), f"{nom}-fr {sid} {cell} : affiché {v!r}, attendu {val!r}")


# ---------------------------------------------------------------- données des leçons
CONS = [("C01", "Awa", "Nord"), ("C02", "Bruno", "Sud"), ("C03", "Chloé", "Nord"), ("C04", "Daniel", "Est")]
CODE, NOM, REG = [c[0] for c in CONS], [c[1] for c in CONS], [c[2] for c in CONS]
CTR = [("P-101", "C02", "Auto", 1200), ("P-102", "C01", "Santé", 2500), ("P-103", "C04", "Auto", 900),
       ("P-104", "C03", "Habitation", 1600), ("P-105", "C01", "Auto", 1500), ("P-106", "C02", "Santé", 2000)]
NUM, CCODE, PROD, PRIME = ([c[i] for c in CTR] for i in range(4))
ok(sum(PRIME) == 9700, "total des primes des leçons")

# leçon 1 : RECHERCHEX
ok(recherchex("C03", CODE, NOM) == "Chloé", "l1 ex1")
attendu("lecon-1", "l1-exemple-1", "B7", "Chloé")
noms = [recherchex(c, CODE, NOM) for c in CCODE]
ok(noms == ["Bruno", "Awa", "Daniel", "Chloé", "Awa", "Bruno"], "l1 ex2 colonne Nom")
for k, n in enumerate(noms, 2):
    attendu("lecon-1", "l1-exemple-2", f"C{k}", n)
ok(recherchex("C09", CODE, NOM) == "#N/A" and recherchex("C09", CODE, NOM, "Inconnu") == "Inconnu", "l1 ex3")
attendu("lecon-1", "l1-exemple-3", "B7", "Inconnu")
ok(recherchex("C03 ", CODE, NOM) == "#N/A" and recherchex("C03 ".strip(), CODE, NOM) == "Chloé", "l1 erreur espace")

# leçon 2 : INDEX et EQUIV
ok(index(NOM, 3) == "Chloé", "l2 ex1")
attendu("lecon-2", "l2-exemple-1", "B7", "Chloé")
ok(equiv("C04", CODE) == 4, "l2 ex2")
attendu("lecon-2", "l2-exemple-2", "B7", 4)
ok(index(REG, equiv("C04", CODE)) == "Est", "l2 ex3")
attendu("lecon-2", "l2-exemple-3", "B7", "Est")

# leçon 3 : SOMME.SI.ENS et NB.SI.ENS
auto = lambda p: p == "Auto"
s1 = somme_si_ens(PRIME, PROD, auto)
n1 = nb_si_ens(PROD, auto)
s2 = somme_si_ens(PRIME, PROD, auto, PRIME, lambda x: x >= 1000)
ok((s1, n1, s2) == (3600, 3, 2700) and s1 / n1 == 1200, "l3 exemples")
attendu("lecon-3", "l3-exemple-1", "D2", eur(s1))
attendu("lecon-3", "l3-exemple-2", "D5", n1)
attendu("lecon-3", "l3-exemple-3", "D8", eur(s2))

# leçon 4 : texte
REFS = ["AUT-2026-0142", "SAN-2025-0087", "HAB-2026-0019"]
r = REFS[0]
ok((r[:3], r[-4:], len(r), r[4:8]) == ("AUT", "0142", 13, "2026"), "l4 GAUCHE, DROITE, NBCAR, STXT")
attendu("lecon-4", "l4-exemple-1", "D2", 13)
for k, x in enumerate(REFS, 2):
    attendu("lecon-4", "l4-exemple-2", f"B{k}", x[4:8])
    attendu("lecon-4", "l4-erreur", f"C{k}", int(x[-4:]))
ok("Awa" + "-" + "C01" == "Awa-C01", "l4 esperluette")
attendu("lecon-4", "l4-exemple-3", "C2", "Awa-C01")
ok(sum(int(x[-4:]) for x in REFS) == 248, "l4 erreur CNUM")
attendu("lecon-4", "l4-erreur", "C5", 248)

# leçon 5 : dates
d0 = date(2026, 1, 1)
ok(serie(d0) == 46023 and serie(d0) + 30 == serie(date(2026, 1, 31)), "l5 ex1 numéro de série")
attendu("lecon-5", "l5-exemple-1", "B2", "46 023")
attendu("lecon-5", "l5-exemple-1", "C2", "31/01/2026")
d1 = date(2026, 3, 15)
anniv = date_xl(d1.year + 1, d1.month, d1.day)
ok(anniv == date(2027, 3, 15) and (anniv - d1).days == 365, "l5 ex2 anniversaire")
attendu("lecon-5", "l5-exemple-2", "B2", fr(anniv))
attendu("lecon-5", "l5-exemple-2", "C2", 365)
ok(fin_mois(d1, 0) == date(2026, 3, 31) and fin_mois(d1, 1) == date(2026, 4, 30), "l5 ex3 FIN.MOIS")
attendu("lecon-5", "l5-exemple-3", "C2", "30/04/2026")
attendu("lecon-5", "l5-erreur", "B2", fr(d1 + timedelta(days=30)))

# leçon 6 : UNIQUE, FILTRE, TRIER
ok(unique(PROD) == ["Auto", "Santé", "Habitation"], "l6 ex1 UNIQUE")
f = [n for n, p in zip(NUM, PROD) if p == "Auto"]
ok(f == ["P-101", "P-103", "P-105"], "l6 ex2 FILTRE")
t = sorted([x for x, p in zip(PRIME, PROD) if p == "Auto"], reverse=True)
ok(t == [1500, 1200, 900], "l6 ex3 TRIER")
for k, x in enumerate(t, 2):
    attendu("lecon-6", "l6-exemple-3", f"D{k}", eur(x))

# ---------------------------------------------------------------- exercices
C2_ = [("C05", "Emma", "Sud"), ("C06", "Farid", "Est"), ("C07", "Gaël", "Nord")]
EC, EN_, ER = [c[0] for c in C2_], [c[1] for c in C2_], [c[2] for c in C2_]
attendu("exercices", "ex-01-correction", "B6", recherchex("C06", EC, EN_))
attendu("exercices", "ex-01-correction", "B7", recherchex("C07", EC, ER))
attendu("exercices", "ex-02-correction", "B6", equiv("C07", EC))
attendu("exercices", "ex-02-correction", "B7", index(ER, equiv("C07", EC)))
E3 = [("P-201", "C07", "Santé", 1800), ("P-202", "C05", "Auto", 1100), ("P-203", "C06", "Santé", 2400),
      ("P-204", "C07", "Habitation", 1300), ("P-205", "C05", "Auto", 700)]
EP, EPR = [c[2] for c in E3], [c[3] for c in E3]
attendu("exercices", "ex-03-correction", "D2", eur(somme_si_ens(EPR, EP, lambda p: p == "Santé")))
attendu("exercices", "ex-03-correction", "D4", nb_si_ens(EP, auto))
attendu("exercices", "ex-03-correction", "D6", eur(somme_si_ens(EPR, EP, auto, EPR, lambda x: x >= 1000)))
r = "HAB-2027-0058"
attendu("exercices", "ex-04-correction", "B2", r[:3])
attendu("exercices", "ex-04-correction", "C2", r[4:8])
attendu("exercices", "ex-04-correction", "D2", int(r[-4:]))
d5 = date(2026, 1, 31)
attendu("exercices", "ex-05-correction", "B2", fr(date_xl(d5.year, d5.month + 1, d5.day)))
ok(date_xl(2026, 2, 31) == date(2026, 3, 3), "ex5 débordement de DATE")
attendu("exercices", "ex-05-correction", "C2", fr(fin_mois(d5, 1)))
lignes = sorted([c for c in E3 if c[2] == "Santé"], key=lambda c: -c[3])
for k, c in enumerate(lignes, 2):
    for col, v in zip("DEF", (c[0], c[2], eur(c[3]))):
        attendu("exercices", "ex-06-correction", f"{col}{k}", v, k=2)
# projet
regs = [recherchex(c, CODE, REG) for c in CCODE]
for k, x in enumerate(regs, 2):
    attendu("exercices", "ex-07-projet-correction", f"D{k}", x)
tot = {g: somme_si_ens(PRIME, regs, lambda x, g=g: x == g) for g in unique(REG)}
ok(tot == {"Nord": 5600, "Sud": 3200, "Est": 900} and sum(tot.values()) == sum(PRIME), "projet totaux et contrôle")
attendu("exercices", "ex-07-projet-correction", "C9", eur(tot["Nord"]))
attendu("exercices", "ex-07-projet-correction", "C10", eur(tot["Sud"]))
attendu("exercices", "ex-07-projet-correction", "C11", eur(tot["Est"]))
for lg in ("fr", "en"):
    f_ = ICI / f"exercices-{lg}.yaml"
    if f_.exists():
        g = next(s for s in yaml.safe_load(f_.read_text(encoding="utf-8"))["sequences"] if s["id"] == "ex-08-projet-graphique")
        ok(g["valeurs"] == [tot["Nord"], tot["Sud"], tot["Est"]], f"graphique du projet ({lg})")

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
print("Contrôles du Niveau 4 : calculs, voix, repères et cohérence FR/EN conformes.")
