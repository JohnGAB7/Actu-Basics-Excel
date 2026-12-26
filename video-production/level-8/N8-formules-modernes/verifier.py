#!/usr/bin/env python3
"""Contrôles du Niveau 8 « Les formules modernes » : calculs, découpage de la voix, repères, cohérence FR/EN.

    python3 verifier.py      (liste tous les écarts, sort en erreur s'il y en a)

- Chaque nombre affiché dans les feuilles (tranches, coefficients, ratios, primes, totaux SOMMEPROD, résultats des
  fonctions LAMBDA) est recalculé ici à partir des contrats fictifs d'Actu-Basics Assurance, indépendamment de
  ecrire_fr.py, en appliquant les formules montrées à l'écran, puis comparé aux cellules affichées.
- Voix (DEC-044) : chaque morceau commence par une majuscule et fait au moins quatre mots ; aucun « : » ni « ; » suivi
  d'une espace ; aucun sigle prononcé.
- Repères « mot:… » présents dans la voix et dans l'ordre ; FR et EN ont les mêmes séquences, états, lignes de
  formule (mêmes nombres et retraits) et cellules.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ICI = Path(__file__).resolve().parent
erreurs: list[str] = []


def ok(cond: bool, msg: str):
    if not cond:
        erreurs.append(msg)


def nb(x: float) -> str:
    return f"{x:,.0f}".replace(",", " ")


def code_sans_textes(lignes: list[str]) -> list[tuple]:
    """Structure d'une formule affichée sur plusieurs lignes, comparable entre FR et EN : retrait et nombres
    (virgule décimale française ramenée au point ; les noms et les textes sont traduits)."""
    out = []
    for l in lignes:
        l2 = re.sub(r'"[^"]*"', '""', l)
        l2 = re.sub(r"(\d),(\d)", r"\1.\2", l2) if ";" in l2 or "," not in l2 else l2
        out.append((len(l) - len(l.lstrip()), re.findall(r"-?\d+(?:\.\d+)?", l2)))
    return out


def cellules(s: dict) -> set[str]:
    return {k for e in s.get("etats", []) for k in (e.get("valeurs") or {})}


def feuille_finale(s: dict) -> dict:
    v = {}
    for e in s.get("etats", []):
        for k, x in (e.get("valeurs") or {}).items():
            v[k] = x
    return {k: x for k, x in v.items() if x is not None}


# ---------------------------------------------------------------- données fictives et formules recalculées
CONTRATS = [("P-501", 22, "Nord", "Auto", 1000), ("P-502", 41, "Sud", "Santé", 1500), ("P-503", 67, "Est", "Habitation", 800),
            ("P-504", 25, "Nord", "Santé", 1200), ("P-505", 59, "Sud", "Auto", 1000)]


def si_conditions(*paires):                    # SI.CONDITIONS / IFS : le premier test vrai l'emporte
    for t, v in zip(paires[::2], paires[1::2]):
        if t:
            return v
    raise ValueError("#N/A")


def si_multiple(x, *args):                     # SI.MULTIPLE / SWITCH : la dernière valeur est le défaut
    for k, v in zip(args[:-1:2], args[1:-1:2]):
        if x == k:
            return v
    return args[-1]


def tranche(a):
    return si_conditions(a < 25, "Jeune", a < 60, "Adulte", True, "Senior")


def c_region(r):
    return si_multiple(r, "Nord", 1.1, "Sud", 0.9, 1)


def PRIME(age, region, base):                  # la fonction du projet : LAMBDA + LET
    ca = si_conditions(age < 25, 1.3, age < 60, 1, True, 1.2)
    cr = c_region(region)
    return round(base * ca * cr, 6)


def dec(x) -> str:
    return f"{x:g}".replace(".", ",")


def sommeprod(*plages):
    return sum(__import__("math").prod(v) for v in zip(*plages))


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


col = lambda c, ks: {f"{c}{i}": k for i, k in enumerate(ks, 2)}
primes = [PRIME(c[1], c[2], c[4]) for c in CONTRATS]
ok(primes == [1430, 1350, 960, 1320, 900], f"primes tarifées {primes}")
# leçon 1
for c_, v in col("C", [tranche(c[1]) for c in CONTRATS]).items():
    attendu("lecon-1", "l1-exemple-1", c_, v)
    attendu("lecon-1", "l1-exemple-3", c_, v)
for c_, v in col("C", [dec(c_region(c[2])) for c in CONTRATS]).items():
    attendu("lecon-1", "l1-exemple-2", c_, v)
ok(si_conditions(22 < 60, "Adulte", 22 < 25, "Jeune", True, "Senior") == "Adulte", "ordre des tests : Adulte")
attendu("lecon-1", "l1-erreur", "C2", "Jeune")
# leçon 2 : ratios, moyenne qui ignore le texte, recherche
rat = [(1000, 400), (1500, 900), (0, 200)]
aff = [f"{round(s_ / p * 100)} %" if p else "Sans prime" for p, s_ in rat]
for c_, v in col("D", aff).items():
    attendu("lecon-2", "l2-exemple-1", c_, v)
num = [s_ / p for p, s_ in rat if p]
attendu("lecon-2", "l2-erreur", "D5", f"{round(sum(num) / len(num) * 100)} %")
ok(round(sum(num + [0]) / 3 * 1000) == 333, "faux zéro : 33,3 %")
prod = {"AUT": "Auto", "SAN": "Santé", "HAB": "Habitation"}
for k in ("l2-exemple-2", "l2-exemple-3"):
    for c_, v in col("C", [prod.get(x, "Inconnu") for x in ("AUT", "SAN", "VIE")]).items():
        attendu("lecon-2", k, c_, v)
# leçon 3 : LET, remise de 5 % au-delà de 1 500
coef = [1.3, 1.2, 0.9, 1.4, 1.0]
let = []
for c, k in zip(CONTRATS, coef):
    p = round(c[4] * k, 6)
    let.append(round(p * 0.95 if p > 1500 else p))
ok(let == [1300, 1710, 720, 1596, 1000], f"primes LET {let}")
for k in ("l3-exemple-1", "l3-exemple-2", "l3-exemple-3"):
    for c_, v in col("D", [nb(x) for x in let]).items():
        attendu("lecon-3", k, c_, v)
ok(round(1500 * 1.2) == 1800, "étape p de P-502 : 1 800")
# leçon 4 : SEQUENCE, podium, empilement
for c_, v in col("A", [str(2026 + i) for i in range(5)]).items():
    attendu("lecon-4", "l4-exemple-1", c_, v)
top = sorted(zip([c[0] for c in CONTRATS], primes), key=lambda x: -x[1])[:3]
for i, (c, p) in enumerate(top, 2):
    attendu("lecon-4", "l4-exemple-2", f"E{i}", c)
    attendu("lecon-4", "l4-exemple-2", f"F{i}", nb(p))
pile = [("P-501", 1430), ("P-502", 1350)] + [("P-506", 1100), ("P-507", 1250)]
for i, (c, p) in enumerate(pile, 2):
    attendu("lecon-4", "l4-exemple-3", f"D{i}", c)
    attendu("lecon-4", "l4-exemple-3", f"E{i}", nb(p))
# leçon 5 : SOMMEPROD
attendu("lecon-5", "l5-exemple-1", "C5", nb(sommeprod([120, 80, 50], [1000, 1400, 900])))
ok(sommeprod([120, 80, 50], [1000, 1400, 900]) == 277000, "SOMMEPROD : 277 000")
attendu("lecon-5", "l5-exemple-2", "C7", nb(sommeprod([c[2] == "Nord" for c in CONTRATS], primes)))
attendu("lecon-5", "l5-exemple-3", "C7",
        nb(sommeprod([c[2] == "Sud" for c in CONTRATS], [c[3] == "Auto" for c in CONTRATS], primes)))
# leçon 6 : LAMBDA
taxer = lambda p: round(p * 1.09, 6)
attendu("lecon-6", "l6-exemple-1", "B2", nb(taxer(1000)))
for c_, v in col("C", [nb(taxer(c[4])) for c in CONTRATS]).items():
    attendu("lecon-6", "l6-exemple-2", c_, v)
tarif = lambda age, base: round(base * si_conditions(age < 25, 1.3, age < 60, 1, True, 1.2), 6)
for c_, v in col("D", [nb(tarif(c[1], c[4])) for c in CONTRATS]).items():
    attendu("lecon-6", "l6-exemple-3", c_, v)
# exercices
assures = [(19, "Est"), (30, "Nord"), (60, "Sud"), (75, "Ouest")]
for i, (a, r) in enumerate(assures, 2):
    attendu("exercices", "ex-01-correction", f"C{i}", tranche(a))
    attendu("exercices", "ex-01-correction", f"E{i}", dec(c_region(r)))
t = 1200 * 1.5
f_ = t * 0.1
for c_, v in (("C3", t), ("C4", f_), ("C5", t + f_)):
    attendu("exercices", "ex-03-correction", c_, nb(v))
ok(t + f_ == 1980, "LET de l'exercice 3 : 1 980")
bas = sorted(zip([c[0] for c in CONTRATS], primes), key=lambda x: x[1])[:2]
for i, (c, p) in enumerate(bas, 2):
    attendu("exercices", "ex-04-correction", f"E{i}", c)
    attendu("exercices", "ex-04-correction", f"F{i}", nb(p))
attendu("exercices", "ex-05-correction", "C7", nb(sommeprod([c[3] == "Santé" for c in CONTRATS], primes)))
attendu("exercices", "ex-05-correction", "C8",
        nb(sommeprod([c[2] == "Nord" for c in CONTRATS], [c[3] == "Santé" for c in CONTRATS], primes)))
marge = lambda prime, sinistres: prime - sinistres
for i, (p, s_) in enumerate([(1000, 400), (1500, 900), (800, 1000)], 2):
    attendu("exercices", "ex-06-correction", f"D{i}", nb(marge(p, s_)).replace("-", "−"))
attendu("exercices", "ex-06-correction", "D5", "#CALC!")
for i, p in enumerate(primes, 2):
    attendu("exercices", "ex-07-projet-correction", f"E{i}", nb(p))
attendu("exercices", "ex-07-projet-correction", "E7", nb(sommeprod([c[2] == "Nord" for c in CONTRATS], primes)))
attendu("exercices", "ex-07-projet-correction", "E8", nb(sum(primes)))
ok(sum(primes) == 5960, "total général : 5 960")

# aucun sigle prononcé (TTC, TVA… : les noms des fonctions LAMBDA sont des mots)
for n, d in TL.items():
    for s in d["sequences"]:
        ok(not re.search(r"\b(VBA|TTC|TVA|HT)\b", s.get("voix") or ""), f"{n} {s['id']} : sigle dans la voix")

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
            # les repères des états se suivent dans l'ordre de la voix (sinon un état passe avant le précédent)
            pos = []
            for e in s.get("etats", [])[1:]:
                m = re.match(r"mot:(.+?)(?:#(\d+))?$", str(e.get("a", "")))
                if m:
                    idx = [i for i, t in enumerate(toks) if t == m.group(1).lower()]
                    n = int(m.group(2) or 1)
                    pos.append(idx[n - 1] if len(idx) >= n else -1)
            ok(pos == sorted(pos), f"{f.name} {s['id']} : repères des états dans le désordre {pos}")
    if (nom, "fr") in tl and (nom, "en") in tl:
        a, b = tl[(nom, "fr")]["sequences"], tl[(nom, "en")]["sequences"]
        ok([s["id"] for s in a] == [s["id"] for s in b], f"{nom} : séquences FR/EN différentes")
        for x, y in zip(a, b):
            ok(x["type"] == y["type"] and len(x.get("etats", [])) == len(y.get("etats", []))
               and len(x.get("points", [])) == len(y.get("points", [])), f"{nom} {x['id']} : FR/EN")
            if x["type"] == "graphique":
                ok(x["valeurs"] == y["valeurs"] and len(x["categories"]) == len(y["categories"]),
                   f"{nom} {x['id']} : graphique FR/EN différent")
            if x["type"] == "code":
                ok(code_sans_textes(x["lignes"]) == code_sans_textes(y["lignes"]), f"{nom} {x['id']} : code FR/EN différent")
                ok(cellules(x) == cellules(y), f"{nom} {x['id']} : cellules FR/EN différentes")
                for ex, ey in zip(x["etats"], y["etats"]):
                    ok({k: ex.get(k) for k in ("visibles", "actif", "hl")} ==
                       {k: ey.get(k) for k in ("visibles", "actif", "hl")}, f"{nom} {x['id']} : états du code FR/EN")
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
print("Contrôles du Niveau 8 : calculs, voix, repères et cohérence FR/EN conformes.")
