#!/usr/bin/env python3
"""Contrôles du Niveau 9 « Simulation et calculs financiers » : calculs, découpage de la voix, repères, FR/EN.

    python3 verifier.py      (liste tous les écarts, sort en erreur s'il y en a)

- Chaque nombre affiché (valeurs capitalisées et actuelles, mensualités, taux, VAN, TRI, tableau d'amortissement,
  valeurs cibles, tables de données, scénarios, solutions du Solveur, tirages et centiles) est recalculé ici par une
  autre méthode que ecrire_fr.py (formules fermées, méthode de Newton, recherche exhaustive, numpy pour les centiles),
  puis comparé aux cellules affichées.
- Voix (DEC-044) : chaque morceau commence par une majuscule et fait au moins quatre mots ; aucun « : » ni « ; »
  suivi d'une espace ; aucun sigle prononcé (les fonctions VA, VPM, VAN, TRI… sont dites en toutes lettres par
  lecture_excel.py, ce qui est contrôlé aussi).
- Repères « mot:… » présents dans la voix et dans l'ordre ; FR et EN ont les mêmes séquences, états et cellules.
"""
from __future__ import annotations

import random
import re
import sys
from pathlib import Path
from statistics import NormalDist

import numpy as np
import yaml

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[1] / "level-1" / "tools"))
import lecture_excel  # noqa: E402

erreurs: list[str] = []


def ok(cond: bool, msg: str):
    if not cond:
        erreurs.append(msg)


def eu(x: float, d: int = 2) -> str:
    return f"{x:,.{d}f}".replace(",", " ").replace(".", ",")


def pc(x: float, d: int = 2) -> str:
    return f"{x * 100:.{d}f}".replace(".", ",") + " %"


def feuille_finale(s: dict) -> dict:
    v = {}
    for e in s.get("etats", []):
        for k, x in (e.get("valeurs") or {}).items():
            v[k] = x
    return {k: x for k, x in v.items() if x is not None}


TL = {n: yaml.safe_load((ICI / f"{n}-fr.yaml").read_text(encoding="utf-8"))
      for n in [f"lecon-{k}" for k in range(1, 7)] + ["exercices"]}


def seq(nom, id_):
    for s in TL[nom]["sequences"]:
        if s["id"] == id_:
            return s
    ok(False, f"{nom} : séquence {id_} absente")
    return {"etats": []}


def attendu(nom, id_, cell, val):
    v = feuille_finale(seq(nom, id_)).get(cell)
    ok(str(v) == str(val), f"{nom} {id_} {cell} : {v!r} affiché, {val!r} attendu")


# ---------------------------------------------------------------- formules fermées et méthode de Newton
def capitalise(va, i, n):
    return va * (1 + i) ** n


def rente(p, i, n):                               # valeur actuelle d'une rente de fin de période
    return p * (1 - (1 + i) ** -n) / i


def mensualite(k, i, n):
    return k * i / (1 - (1 + i) ** -n)


def newton(f, x=0.05):
    for _ in range(100):
        h = 1e-7
        x -= f(x) / ((f(x + h) - f(x - h)) / (2 * h))
    return x


def van(r, flux):                                 # flux[0] à la date 0
    return sum(f / (1 + r) ** t for t, f in enumerate(flux))


# leçon 1
attendu("lecon-1", "l1-exemple-1", "B7", eu(capitalise(10000, 0.03, 5)))
attendu("lecon-1", "l1-exemple-1", "B8", "11 592,74")
attendu("lecon-1", "l1-exemple-2", "C12", eu(rente(2000, 0.04, 10)))
ok(eu(rente(2000, 0.04, 10)) == "16 221,79", "rente 2 000 × 10 ans à 4 %")
for k in range(10):
    attendu("lecon-1", "l1-exemple-2", f"C{k + 2}", eu(2000 * 1.04 ** -(k + 1)))
attendu("lecon-1", "l1-exemple-3", "B4", eu(-mensualite(20000, 0.005, 48)))
t480 = newton(lambda i: rente(480, i, 48) - 20000, 0.01)
attendu("lecon-1", "l1-exemple-3", "B6", pc(t480))
ok(pc(t480 * 12) == "7,12 %", f"taux annuel pour 480 € : {pc(t480 * 12)}")
attendu("lecon-1", "l1-erreur", "B4", eu(-mensualite(20000, 0.005, 48)))
ok(eu(mensualite(20000, 0.06, 48)) == "1 277,95", "mensualité au taux annuel (erreur)")

# leçon 2
FL = [-50000, 15000, 18000, 20000, 12000]
attendu("lecon-2", "l2-exemple-1", "C8", eu(van(0.08, FL)))
ok(eu(van(0.08, FL)) == "4 017,99", "VAN à 8 %")
tri = newton(lambda r: van(r, FL), 0.1)
attendu("lecon-2", "l2-exemple-2", "C8", pc(tri))
ok(abs(van(tri, FL)) < 1e-6, "VAN nulle au TRI")
attendu("lecon-2", "l2-erreur", "C8", eu(van(0.08, FL)))
ok(eu(van(0.08, FL) / 1.08) == "3 720,36", "VAN avec l'année 0 actualisée (erreur)")
a = mensualite(10000, 0.05, 4)
ok(eu(a) == "2 820,12", "annuité du prêt de 10 000 €")
solde = 10000.0
for k in range(1, 5):
    it, cap = solde * 0.05, a - solde * 0.05
    r = k + 1
    attendu("lecon-2", "l2-exemple-3", f"B{r}", eu(solde))
    attendu("lecon-2", "l2-exemple-3", f"C{r}", eu(it))
    attendu("lecon-2", "l2-exemple-3", f"D{r}", eu(cap))
    solde -= cap
    attendu("lecon-2", "l2-exemple-3", f"E{r}", eu(abs(solde)))
ok(abs(solde) < 1e-6, "solde final nul")

# leçon 3
ok(72000 / 0.8 == 90000, "seuil de rentabilité")
attendu("lecon-3", "l3-exemple-1", "B1", "90 000")
attendu("lecon-3", "l3-exemple-1", "B3", "18 000")
k400 = rente(400, 0.005, 48)
attendu("lecon-3", "l3-exemple-2", "B1", eu(k400))
attendu("lecon-3", "l3-exemple-2", "B6", eu(k400))
ok(eu(k400) == "17 032,13", "montant empruntable pour 400 €")
tx = newton(lambda i: capitalise(10000, i, 5) - 12000)
attendu("lecon-3", "l3-exemple-3", "B2", pc(tx))
# référence circulaire : on itère comme Excel (calcul itératif) jusqu'au point fixe, puis on compare aux cellules
b2 = b3 = 0.0
suite = []
for _ in range(100):
    b2, b3 = 0.02 * b3, 20000 + 0.02 * b3
    suite.append(b3)
    if len(suite) > 1 and abs(suite[-1] - suite[-2]) < 0.001:
        break
attendu("lecon-3", "l3-exemple-4", "B3", eu(b3))
attendu("lecon-3", "l3-exemple-4", "B2", eu(b2))
ok([round(x) for x in suite[:3]] == [20000, 20400, 20408] and eu(b3) == "20 408,16", "itérations de la référence circulaire")

# leçon 4
for k, t in enumerate([0.04, 0.05, 0.06, 0.07]):
    attendu("lecon-4", "l4-exemple-1", f"E{k + 2}", eu(-mensualite(20000, t / 12, 48)))
    for j, n in enumerate([36, 48, 60]):
        attendu("lecon-4", "l4-exemple-2", f"{'BCD'[j]}{k + 2}", eu(-mensualite(20000, t / 12, n)))
for k, (sin, f) in enumerate([(65000, 0.18), (72000, 0.20), (85000, 0.22)]):
    attendu("lecon-4", "l4-exemple-3", f"D{k + 2}", eu(100000 - sin - f * 100000, 0))
ok(eu(mensualite(20000, 0.05 / 12, 48) - mensualite(20000, 0.04 / 12, 48)) in ("9,01", "9,00", "8,99"),
   "un point de taux ≈ 9 € par mois")

# leçon 5 : recherche exhaustive (pas de Solveur ici)
best = max((0.07 * x + 0.03 * (1e6 - x), x) for x in range(0, 300001, 1000))
ok(best == (42000.0, 300000), f"placement optimal {best}")
attendu("lecon-5", "l5-exemple-1", "C4", "42 000")
ent = max((120 * a_ + 90 * h, a_, h) for a_ in range(100) for h in range(100) if 2 * a_ + 3 * h <= 175 and 3 * a_ + h <= 120)
ok(ent == (6810, 26, 41), f"mélange entier {ent}")
attendu("lecon-5", "l5-exemple-2", "B2", "26")
attendu("lecon-5", "l5-exemple-2", "C2", "41")
attendu("lecon-5", "l5-exemple-2", "D3", "6 810")
lp = np.linalg.solve([[2, 3], [3, 1]], [175, 120])
ok(f"{lp[0]:.2f}" == "26.43" and f"{lp[1]:.2f}" == "40.71", f"sommet continu {lp}")
attendu("lecon-5", "l5-exemple-3", "B9", pc(tri))

# leçon 6 : même graine, calcul indépendant des fréquences et du centile
rng = random.Random(2027)
de = np.array([rng.randint(1, 6) for _ in range(600)])
freq = [int((de == k).sum()) for k in range(1, 7)]
ok(seq("lecon-6", "l6-exemple-1")["valeurs"] == freq and sum(freq) == 600, f"fréquences du dé {freq}")
nd = NormalDist(500000, 80000)
sim = np.array([nd.inv_cdf(rng.random()) for _ in range(1000)])
h, _ = np.histogram(sim, bins=np.arange(250000, 800001, 50000))
ok(seq("lecon-6", "l6-exemple-3")["valeurs"] == [int(x) for x in h] and h.sum() == 1000, "histogramme")
c995 = float(np.percentile(sim, 99.5))
ok(eu(c995, 0) == "706 175" and eu(sim.mean(), 0) == "500 415", f"centile {c995}, moyenne {sim.mean()}")
ok(eu(nd.inv_cdf(0.995), 0) == "706 066", "réserve théorique")
for r, u in zip((2, 3, 4), (0.5, 0.8413, 0.975)):
    attendu("lecon-6", "l6-exemple-2", f"B{r}", eu(nd.inv_cdf(u), 0))

# exercices
E = "exercices"
attendu(E, "ex-01-correction", "B4", eu(capitalise(5000, 0.02, 8)))
attendu(E, "ex-01-correction", "B9", eu(-mensualite(15000, 0.004, 36)))
FL2 = [-30000, 12000, 12000, 12000]
attendu(E, "ex-02-correction", "B7", eu(van(0.10, FL2)))
attendu(E, "ex-02-correction", "B8", pc(newton(lambda r: van(r, FL2), 0.1)))
attendu(E, "ex-03-correction", "B1", eu(rente(400, 0.004, 36)))
for k, t in enumerate([0.01, 0.02, 0.03]):
    attendu(E, "ex-04-correction", f"E{k + 2}", eu(capitalise(5000, t, 8)))
best5 = max((0.06 * x + 0.03 * (500000 - x), x) for x in range(0, 300001, 1000))
ok(best5 == (24000.0, 300000), f"exercice 5 {best5}")
attendu(E, "ex-05-correction", "C4", "24 000")
attendu(E, "ex-06-correction", "B3", eu(NormalDist(200, 30).inv_cdf(0.9)))
attendu(E, "ex-07-projet-simulation", "E2", eu(sim.mean(), 0))
attendu(E, "ex-07-projet-simulation", "E3", eu(c995, 0))
attendu(E, "ex-07-projet-simulation", "E4", eu(c995 - sim.mean(), 0))
attendu(E, "ex-07-projet-primes", "B1", eu(sim.mean() / 0.8, 0))
for k in range(1, 7):
    attendu(E, "ex-07-projet-simulation", f"B{k + 1}", eu(sim[k - 1], 0))

# ---------------------------------------------------------------- voix et cohérence
FICHIERS = ["ouverture", "chapitres"] + [f"lecon-{k}" for k in range(1, 7)] + ["exercices"]
LEX = yaml.safe_load((ICI.parents[1] / "level-1" / "voix" / "voix.yaml").read_text(encoding="utf-8")).get("prononciation")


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
        tl[(nom, lg)] = yaml.safe_load(f.read_text(encoding="utf-8"))
        for s in tl[(nom, lg)]["sequences"]:
            v = (s.get("voix") or "").strip()
            ok(not re.search(r"[:;]\s", v), f"{f.name} {s['id']} : « : » ou « ; » dans la voix")
            dit = lecture_excel.lire(v, lg, LEX) if v else ""
            sig = set(re.findall(r"\b[A-Z]{2,}\b", dit)) - {"OK"}
            ok(not sig, f"{f.name} {s['id']} : sigle prononcé {sorted(sig)}")
            for p in morceaux(v):
                ok(p[0].isupper() or p[0] in "«“\"0123456789", f"{f.name} {s['id']} : minuscule au début de « {p[:40]} »")
                ok(mots(p) >= 4, f"{f.name} {s['id']} : moins de quatre mots « {p} »")
            for p in morceaux(dit):
                ok(p[0].isupper() or not p[0].isalpha(), f"{f.name} {s['id']} : voix dite en minuscule « {p[:40]} »")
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
            pos = []
            for e in s.get("etats", [])[1:]:
                m = re.match(r"mot:(.+?)(?:#(\d+))?$", str(e.get("a", "")))
                if m:
                    idx = [i for i, t in enumerate(toks) if t == m.group(1).lower()]
                    n = int(m.group(2) or 1)
                    pos.append(idx[n - 1] if len(idx) >= n else -1)
            ok(pos == sorted(pos), f"{f.name} {s['id']} : repères des états dans le désordre {pos}")
    if (nom, "fr") in tl and (nom, "en") in tl:
        a_, b_ = tl[(nom, "fr")]["sequences"], tl[(nom, "en")]["sequences"]
        ok([s["id"] for s in a_] == [s["id"] for s in b_], f"{nom} : séquences FR/EN différentes")
        for x, y in zip(a_, b_):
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

if erreurs:
    print("\n".join("ÉCART : " + e for e in erreurs))
    sys.exit(1)
print("Contrôles du Niveau 9 : calculs, voix, repères et cohérence FR/EN conformes.")
