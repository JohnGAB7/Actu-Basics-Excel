#!/usr/bin/env python3
"""Contrôles du Niveau 6 « Power Query » : calculs, découpage de la voix, repères, cohérence FR/EN.

    python3 verifier.py      (liste tous les écarts, sort en erreur s'il y en a)

- Chaque nombre montré dans les leçons, les exercices et le projet est recalculé ici, indépendamment de ecrire_fr.py,
  à partir des fichiers mensuels fictifs (janvier à avril) et de la table des conseillers, avec une version Python des
  étapes Power Query (dépivoter, pivoter, regrouper, fusionner, jointure anti, ajouter, colonne conditionnelle,
  colonne personnalisée avec paramètre), puis comparé aux cellules affichées dans les timelines.
- Voix (DEC-044) : chaque morceau commence par une majuscule et fait au moins quatre mots ; aucun « : » ni « ; » suivi
  d'une espace ; aucun code d'erreur au milieu d'une phrase.
- Repères « mot:… » présents dans la voix ; FR et EN ont les mêmes séquences, états, cellules et valeurs de graphique.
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


def eur(n: int) -> str:
    return f"{n:,}".replace(",", " ") + " €"


def nb(n: int) -> str:            # nombre affiché dans l'éditeur Power Query (sans symbole)
    return f"{n:,}".replace(",", " ")


def pct(x: float) -> str:
    return f"{x * 100:.1f}".replace(".", ",") + " %"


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
    if val is None:                  # case vide d'un tableau croisé : aucun contrat ne correspond
        ok(v in (None, ""), f"{nom}-fr {sid} {cell} : affiché {v!r}, attendu une case vide")
        return
    ok(v == str(val), f"{nom}-fr {sid} {cell} : affiché {v!r}, attendu {val!r}")


def colonne(nom, sid, col, lignes, vals, k=-1):
    for r, v in zip(lignes, vals):
        attendu(nom, sid, f"{col}{r}", v, k)


def graphique(nom, sid, cats, vals):
    for lg in ("fr", "en"):
        s = next(x for x in yaml.safe_load((ICI / f"{nom}-{lg}.yaml").read_text(encoding="utf-8"))["sequences"]
                 if x["id"] == sid)
        ok(s["valeurs"] == vals, f"{nom}-{lg} {sid} : valeurs du graphique {s['valeurs']} au lieu de {vals}")
        if lg == "fr":
            ok(s["categories"] == cats, f"{nom}-fr {sid} : catégories {s['categories']} au lieu de {cats}")


# ---------------------------------------------------------------- les données (fichiers CSV mensuels + conseillers)
FICHIERS_CSV = {  # fichier : [(contrat, code, produit, prime)]
    "2026-01.csv": [("P-301", "C01", "Auto", 1200), ("P-302", "C02", "Santé", 2400), ("P-303", "C03", "Habitation", 800),
                    ("P-304", "C01", "Santé", 1600)],
    "2026-02.csv": [("P-305", "C02", "Auto", 1000), ("P-306", "C04", "Auto", 1500), ("P-307", "C03", "Santé", 2000)],
    "2026-03.csv": [("P-308", "C04", "Habitation", 700), ("P-309", "C01", "Auto", 1300), ("P-310", "C02", "Habitation", 900)],
    "2026-04.csv": [("P-311", "C03", "Auto", 1100), ("P-312", "C04", "Santé", 1900)],
}
MOIS = {"2026-01.csv": "Janv", "2026-02.csv": "Févr", "2026-03.csv": "Mars", "2026-04.csv": "Avr"}
CONSEILLERS = {"C01": ("Awa", "Nord"), "C02": ("Bruno", "Sud"), "C03": ("Chloé", "Nord"), "C04": ("Daniel", "Est"), "C05": ("Emma", "Sud")}
Q1 = [(MOIS[f],) + c for f in list(FICHIERS_CSV)[:3] for c in FICHIERS_CSV[f]]          # (mois, contrat, code, produit, prime)
Q1A = Q1 + [("Avr",) + c for c in FICHIERS_CSV["2026-04.csv"]]
REGIONS, PRODUITS, M3 = ["Nord", "Sud", "Est"], ["Auto", "Santé", "Habitation"], ["Janv", "Févr", "Mars"]


def somme(lignes, **filtre):
    """Regrouper par : somme des primes des lignes qui vérifient le filtre (mois, code, produit, region)."""
    t = 0
    for m, c, k, p, v in lignes:
        d = {"mois": m, "code": k, "produit": p, "region": CONSEILLERS[k][1]}
        if all(d[a] == b for a, b in filtre.items()):
            t += v
    return t


def tranche(v, ordre=((2000, "Gros"), (1000, "Moyen"))):
    for seuil, nom in ordre:          # colonne conditionnelle : première règle vraie
        if v >= seuil:
            return nom
    return "Petit"


def pq(v):                             # case de Power Query : vide quand aucune ligne (pivot) ou valeur absente
    return nb(v) if v else None


TOT = {m: somme(Q1, mois=m) for m in M3}
ok(sum(TOT.values()) == 13400, "total du trimestre")
# ---------------------------------------------------------------- leçon 1 : importer
colonne("lecon-1", "l1-exemple-1", "E", range(2, 6), [nb(c[4]) for c in Q1[:4]])
ok(TOT["Janv"] == 6000, "janvier")
# ---------------------------------------------------------------- leçon 2 : nettoyer (février)
fev = [c for c in Q1 if c[0] == "Févr"]
colonne("lecon-2", "l2-exemple-2", "A", range(2, 5), [c[1] for c in fev])
colonne("lecon-2", "l2-erreur", "D", range(2, 5), [str(c[4]) for c in fev], k=2)
ok(sum(c[4] for c in fev) == 4500, "février")
# ---------------------------------------------------------------- leçon 3 : dépivoter, pivoter, regrouper
large = {r: [somme(Q1, region=r, mois=m) for m in M3] for r in REGIONS}
for i, r in enumerate(REGIONS):
    for col, v in zip("BCD", large[r]):
        attendu("lecon-3", "l3-exemple-1", f"{col}{i + 2}", pq(v), k=0)
long_ = [(r, m, v) for r in REGIONS for m, v in zip(M3, large[r]) if v]         # les cases vides ne donnent aucune ligne
ok(len(long_) == 8, "dépivotage : huit lignes")
for i, (r, m, v) in enumerate(long_):
    for col, x in zip("ABC", (r, m, nb(v))):
        attendu("lecon-3", "l3-exemple-1", f"{col}{i + 2}", x)
        attendu("lecon-3", "l3-exemple-3", f"{col}{i + 2}", x, k=0)
for i, p in enumerate(PRODUITS):
    for col, m in zip("BCD", M3):
        attendu("lecon-3", "l3-exemple-2", f"{col}{i + 2}", pq(somme(Q1, produit=p, mois=m)))
for i, r in enumerate(REGIONS):
    attendu("lecon-3", "l3-exemple-3", f"B{i + 2}", nb(somme(Q1, region=r)))
    attendu("lecon-4", "l4-exemple-2", f"B{i + 2}", nb(somme(Q1, region=r)))
avr = {r: somme(Q1A, region=r, mois="Avr") for r in REGIONS}
long_a = [(r, m, somme(Q1A, region=r, mois=m)) for r in REGIONS for m in M3 + ["Avr"] if somme(Q1A, region=r, mois=m)]
for i, (r, m, v) in enumerate(long_a):
    attendu("lecon-3", "l3-erreur", f"C{i + 2}", nb(v))
    attendu("lecon-3", "l3-erreur", f"B{i + 2}", m)
for i, (r, m, v) in enumerate(long_):           # mauvaise étape : Avr reste une colonne répétée
    attendu("lecon-3", "l3-erreur", f"D{i + 2}", pq(avr[r]), k=2)
# ---------------------------------------------------------------- leçon 4 : fusionner
for i, (m, c, k, p, v) in enumerate(Q1):
    attendu("lecon-4", "l4-exemple-1", f"D{i + 2}", CONSEILLERS[k][0])
    attendu("lecon-4", "l4-exemple-1", f"E{i + 2}", CONSEILLERS[k][1])
anti = [k for k in CONSEILLERS if not any(c[2] == k for c in Q1)]
ok(anti == ["C05"], f"jointure anti : {anti}")
attendu("lecon-4", "l4-exemple-3", "A2", anti[0])
# ---------------------------------------------------------------- leçon 5 : ajouter, dossier
ok(somme(Q1, mois="Janv") + somme(Q1, mois="Févr") == 10500, "ajout janvier + février")
for i, (m, c, k, p, v) in enumerate(Q1A):
    attendu("lecon-5", "l5-exemple-3", f"B{i + 2}", c)
    attendu("lecon-5", "l5-exemple-3", f"C{i + 2}", nb(v))
ok(sum(c[4] for c in Q1A) == 16400, "total avec avril")
# ---------------------------------------------------------------- leçon 6 : tranches, paramètre
for i, (m, c, k, p, v) in enumerate(Q1):
    attendu("lecon-6", "l6-exemple-1", f"C{i + 2}", tranche(v))
    attendu("lecon-6", "l6-exemple-2", f"C{i + 2}", nb(round(v * 0.10)))
TR = ["Gros", "Moyen", "Petit"]


def resume(lignes, taux, ordre=((2000, "Gros"), (1000, "Moyen"))):
    return {t: (sum(1 for x in lignes if tranche(x[4], ordre) == t), sum(x[4] for x in lignes if tranche(x[4], ordre) == t),
                round(sum(x[4] for x in lignes if tranche(x[4], ordre) == t) * taux)) for t in TR}


r10, r10a = resume(Q1, 0.10), resume(Q1A, 0.10)
for i, t in enumerate(TR):
    attendu("lecon-6", "l6-exemple-3", f"B{i + 2}", str(r10[t][0]), k=0)
    attendu("lecon-6", "l6-exemple-3", f"C{i + 2}", nb(r10[t][2]), k=0)
    attendu("lecon-6", "l6-exemple-3", f"B{i + 2}", str(r10a[t][0]))
    attendu("lecon-6", "l6-exemple-3", f"C{i + 2}", nb(r10a[t][2]))
faux = resume(Q1, 0.10, ordre=((1000, "Moyen"), (2000, "Gros")))
for i, t in enumerate(["Moyen", "Gros", "Petit"]):
    attendu("lecon-6", "l6-erreur", f"D{i + 2}", str(faux[t][0]), k=0)
for i, t in enumerate(TR):
    attendu("lecon-6", "l6-erreur", f"D{i + 2}", str(r10[t][0]))
ok(round(13400 * 0.12) == 1608 and sum(r10[t][2] for t in TR) == 1340, "commissions à 10 % et 12 %")
# ---------------------------------------------------------------- exercices
attendu("exercices", "ex-01-correction", "B10", eur(somme(Q1, mois="Févr")))
mars = [c for c in Q1 if c[0] == "Mars"]
attendu("exercices", "ex-02-correction", "B8", str(len(mars)))
attendu("exercices", "ex-02-correction", "B9", eur(sum(c[4] for c in mars)))
for i, p in enumerate(PRODUITS):
    for col, m in zip("BCD", M3):
        attendu("exercices", "ex-03-enonce", f"{col}{i + 2}", pq(somme(Q1, produit=p, mois=m)))
n_long = sum(1 for p in PRODUITS for m in M3 if somme(Q1, produit=p, mois=m))
attendu("exercices", "ex-03-correction", "B6", str(n_long))
for col, m in zip("BCD", M3):
    attendu("exercices", "ex-03-correction", f"{col}8", nb(TOT[m]))
ex4 = [c for c in Q1 if c[1] in ("P-305", "P-306", "P-307", "P-308")]
for i, (m, c, k, p, v) in enumerate(ex4):
    attendu("exercices", "ex-04-correction", f"D{i + 2}", CONSEILLERS[k][0])
    attendu("exercices", "ex-04-correction", f"E{i + 2}", CONSEILLERS[k][1])
attendu("exercices", "ex-04-correction", "B7", eur(sum(c[4] for c in ex4 if CONSEILLERS[c[2]][1] == "Est")))
for i, f in enumerate(FICHIERS_CSV):
    attendu("exercices", "ex-05-correction", f"B{i + 2}", str(len(FICHIERS_CSV[f])))
    attendu("exercices", "ex-05-correction", f"C{i + 2}", nb(sum(c[3] for c in FICHIERS_CSV[f])))
attendu("exercices", "ex-05-correction", "B6", str(len(Q1A)))
attendu("exercices", "ex-05-correction", "C6", nb(sum(c[4] for c in Q1A)))
attendu("exercices", "ex-05-correction", "C6", nb(sum(c[4] for c in Q1)), k=2)       # avant : Montant à part
r8 = resume(Q1A, 0.08)
for i, t in enumerate(TR):
    for col, x in zip("BCD", (str(r8[t][0]), nb(r8[t][1]), nb(r8[t][2]))):
        attendu("exercices", "ex-06-correction", f"{col}{i + 2}", x)
attendu("exercices", "ex-06-correction", "B5", str(len(Q1A)))
attendu("exercices", "ex-06-correction", "C5", nb(sum(c[4] for c in Q1A)))
attendu("exercices", "ex-06-correction", "D5", nb(round(sum(c[4] for c in Q1A) * 0.08)))
ok(sum(r8[t][2] for t in TR) == round(16400 * 0.08), "commissions à 8 %")
# projet : région × mois, puis avril
for i, r in enumerate(["Est", "Nord", "Sud"]):
    for col, m in zip("BCDE", M3 + ["Avr"]):
        attendu("exercices", "ex-07-projet-correction", f"{col}{i + 2}", pq(somme(Q1A, region=r, mois=m)))
for col, m in zip("BCDE", M3 + ["Avr"]):
    attendu("exercices", "ex-07-projet-correction", f"{col}5", nb(somme(Q1A, mois=m)))
graphique("exercices", "ex-08-projet-graphique", REGIONS, [somme(Q1A, region=r) for r in REGIONS])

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
print("Contrôles du Niveau 6 : calculs, voix, repères et cohérence FR/EN conformes.")
