#!/usr/bin/env python3
"""Contrôles du Niveau 5 « Tableaux croisés dynamiques » : calculs, découpage de la voix, repères, cohérence FR/EN.

    python3 verifier.py      (sort en erreur au premier écart)

- Chaque nombre montré dans les leçons, les exercices et le projet est recalculé ici à partir des huit contrats
  fictifs (et des contrats ajoutés P-209, P-210), avec une version Python du tableau croisé dynamique (regrouper,
  additionner, compter, grouper par mois et par tranches, % du total, champ calculé, filtres de segment et de
  chronologie, tri, plage fixe ou tableau structuré), puis comparé aux cellules affichées dans les timelines.
- Voix (DEC-044) : chaque morceau commence par une majuscule et fait au moins quatre mots ; aucun « : » ni « ; » suivi
  d'une espace ; aucun code d'erreur au milieu d'une phrase.
- Repères « mot:… » présents dans la voix ; FR et EN ont les mêmes séquences, états, cellules et valeurs de graphique.
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

import yaml

ICI = Path(__file__).resolve().parent
erreurs: list[str] = []


def ok(cond: bool, msg: str):
    if not cond:
        erreurs.append(msg)


def eur(n: int) -> str:
    return f"{n:,}".replace(",", " ") + " €"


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


# ---------------------------------------------------------------- les contrats (mêmes données que creer_classeurs.py)
CONTRATS = [  # contrat, date, région, produit, prime, sinistres
    ("P-201", date(2026, 1, 15), "Nord", "Auto", 1200, 300),
    ("P-202", date(2026, 1, 20), "Sud", "Santé", 2400, 1000),
    ("P-203", date(2026, 1, 28), "Nord", "Habitation", 800, 0),
    ("P-204", date(2026, 2, 5), "Est", "Auto", 1000, 600),
    ("P-205", date(2026, 2, 12), "Sud", "Auto", 1500, 0),
    ("P-206", date(2026, 2, 18), "Nord", "Santé", 2000, 900),
    ("P-207", date(2026, 3, 3), "Est", "Habitation", 700, 200),
    ("P-208", date(2026, 3, 10), "Nord", "Auto", 1300, 500),
]
AJOUTS = [("P-209", date(2026, 3, 20), "Sud", "Santé", 1000, 0), ("P-210", date(2026, 3, 25), "Est", "Auto", 900, 0)]
CHAMPS = {"Contrat": 0, "Date": 1, "Région": 2, "Produit": 3, "Prime": 4, "Sinistres": 5}
MOIS = {1: "janv", 2: "févr", 3: "mars"}


def pivot(lignes, cle, valeur="Prime", f=lambda c: True, agr="somme"):
    """Tableau croisé : regroupe par cle (fonction ou nom de champ), filtre f, somme ou nombre ; groupes triés."""
    k = cle if callable(cle) else (lambda c, i=CHAMPS[cle]: c[i])
    g: dict = {}
    for c in lignes:
        if f(c):
            g.setdefault(k(c), []).append(c[CHAMPS[valeur]])
    r = {x: (sum(v) if agr == "somme" else len(v)) for x, v in sorted(g.items())}
    return r, (sum(r.values()))


ok(len(CONTRATS) == 8 and sum(c[4] for c in CONTRATS) == 10900 and sum(c[5] for c in CONTRATS) == 3500, "totaux des contrats")
attendu("ouverture", "n5-02-accroche", "C9", eur(CONTRATS[7][4]))
attendu("ouverture", "n5-02-accroche", "D9", eur(CONTRATS[7][5]))
attendu("lecon-1", "l1-exemple-1", "D9", eur(CONTRATS[7][4]), k=0)

# leçon 1 : créer, croiser, compter
reg, tot = pivot(CONTRATS, "Région")
ok(list(reg) == ["Est", "Nord", "Sud"], "l1 ordre alphabétique des régions")
colonne("lecon-1", "l1-exemple-1", "B", range(4, 8), [eur(v) for v in list(reg.values()) + [tot]])
for col, p in zip("BCD", ["Auto", "Habitation", "Santé"]):
    r, t = pivot(CONTRATS, "Région", f=lambda c, p=p: c[3] == p)
    colonne("lecon-1", "l1-exemple-2", col, range(4, 8), [eur(r[x]) if x in r else None for x in reg] + [eur(t)])
nb, n = pivot(CONTRATS, "Région", agr="nombre")
colonne("lecon-1", "l1-exemple-3", "B", range(4, 8), list(nb.values()) + [n])
colonne("lecon-1", "l1-erreur", "B", range(4, 8), [eur(v) for v in list(reg.values()) + [tot]])

# leçon 2 : grouper par mois, % du total, tranches
mois, tm = pivot(CONTRATS, lambda c: c[1].month)
colonne("lecon-2", "l2-exemple-1", "B", range(4, 8), [eur(v) for v in list(mois.values()) + [tm]])
ok(max(mois, key=mois.get) == 2, "l2 février, meilleur mois")
colonne("lecon-2", "l2-exemple-2", "B", range(4, 8), [pct(v / tot) for v in reg.values()] + ["100,0 %"])
ok(round(sum(round(v / tot * 100, 1) for v in reg.values()), 1) == 100.0, "l2 les parts font 100 %")
tr, nt = pivot(CONTRATS, lambda c: c[4] // 1000, agr="nombre")
colonne("lecon-2", "l2-exemple-3", "B", range(4, 8), list(tr.values()) + [nt])
colonne("lecon-2", "l2-exemple-3", "A", range(4, 7), [f"{k * 1000}-{k * 1000 + 999}" for k in tr])
colonne("lecon-2", "l2-erreur", "B", range(4, 8), [eur(v) for v in list(mois.values()) + [tm]])

# leçon 3 : champ calculé
sin, ts = pivot(CONTRATS, "Région", "Sinistres")
colonne("lecon-3", "l3-exemple-1", "C", range(4, 8), [eur(v) for v in list(sin.values()) + [ts]])
colonne("lecon-3", "l3-exemple-1", "D", range(4, 8), [pct(sin[x] / reg[x]) for x in reg] + [pct(ts / tot)])
est = [c for c in CONTRATS if c[2] == "Est"]
attendu("lecon-3", "l3-exemple-2", "B6", eur(sum(c[4] for c in est)))
attendu("lecon-3", "l3-exemple-2", "C6", eur(sum(c[5] for c in est)))
attendu("lecon-3", "l3-exemple-2", "D6", pct(sin["Est"] / reg["Est"]))
colonne("lecon-3", "l3-exemple-3", "C", range(4, 8), [eur(round(v * 0.1)) for v in list(reg.values()) + [tot]])
ratios = [c[5] / c[4] for c in est]
colonne("lecon-3", "l3-erreur", "D", (4, 5), [pct(r) for r in ratios], k=0)
attendu("lecon-3", "l3-erreur", "D6", pct(sum(ratios) / 2), k=0)
ok(pct(sum(ratios) / 2) != pct(sin["Est"] / reg["Est"]), "l3 la moyenne des ratios diffère du bon ratio")

# leçon 4 : segments et chronologie
for nom_, sid, f in [("lecon-4", "l4-exemple-1", lambda c: c[3] == "Auto"),
                     ("lecon-4", "l4-exemple-2", lambda c: c[3] in ("Auto", "Santé")),
                     ("lecon-4", "l4-exemple-3", lambda c: c[1].month == 2)]:
    r, t = pivot(CONTRATS, "Région", f=f)
    colonne(nom_, sid, "B", range(4, 8), [eur(r.get(x, 0)) for x in reg] + [eur(t)])
r, t = pivot(CONTRATS, "Région", f=lambda c: c[3] == "Auto")
colonne("lecon-4", "l4-erreur", "B", range(4, 8), [eur(v) for v in list(r.values()) + [t]], k=0)

# leçon 5 : graphique croisé
graphique("lecon-5", "l5-exemple-1", list(reg), list(reg.values()))
r, t = pivot(CONTRATS, "Région", f=lambda c: c[3] == "Auto")
graphique("lecon-5", "l5-exemple-2", list(r), list(r.values()))
tri = sorted(reg.items(), key=lambda x: -x[1])
graphique("lecon-5", "l5-exemple-3", [x for x, _ in tri], [v for _, v in tri])
graphique("lecon-5", "l5-erreur", list(reg) + ["Total général"], list(reg.values()) + [tot])

# leçon 6 : actualiser, LIREDONNEESTABCROISDYNAMIQUE
apres = CONTRATS + AJOUTS[:1]
r6, t6 = pivot(apres, "Région")
colonne("lecon-6", "l6-exemple-1", "B", range(4, 8), [eur(v) for v in list(reg.values()) + [tot]], k=2)
colonne("lecon-6", "l6-exemple-1", "B", range(4, 8), [eur(v) for v in list(r6.values()) + [t6]])
attendu("lecon-6", "l6-exemple-2", "D4", eur(r6["Nord"]))
for col, p in zip("BCD", ["Auto", "Habitation", "Santé"]):
    r, t = pivot(apres, "Région", f=lambda c, p=p: c[3] == p)
    colonne("lecon-6", "l6-exemple-3", col, range(4, 8), [eur(r[x]) if x in r else None for x in reg] + [eur(t)])
attendu("lecon-6", "l6-exemple-3", "B9", eur(r6["Nord"]))

# ---------------------------------------------------------------- exercices
r, t = pivot(CONTRATS, "Produit", "Sinistres")
colonne("exercices", "ex-01-correction", "B", range(4, 8), [eur(v) for v in list(r.values()) + [t]])
nbm, n = pivot(CONTRATS, lambda c: c[1].month, agr="nombre")
colonne("exercices", "ex-02-correction", "B", range(4, 8), list(nbm.values()) + [n])
colonne("exercices", "ex-02-correction", "C", range(4, 8), [pct(v / tm) for v in mois.values()] + ["100,0 %"])
pp, tp = pivot(CONTRATS, "Produit")
colonne("exercices", "ex-03-correction", "B", range(4, 8), [eur(v) for v in list(pp.values()) + [tp]])
colonne("exercices", "ex-03-correction", "D", range(4, 8), [pct(r[x] / pp[x]) for x in pp] + [pct(t / tp)])
ok(max(pp, key=lambda x: r[x] / pp[x]) == "Santé", "ex3 la Santé a le ratio le plus élevé")
r4, t4 = pivot(CONTRATS, "Produit", f=lambda c: c[2] == "Nord" and c[1].month <= 2)
colonne("exercices", "ex-04-correction", "B", range(4, 8), [eur(v) for v in list(r4.values()) + [t4]])
ok([x for x, _ in sorted(pp.items(), key=lambda x: -x[1])] == ["Auto", "Santé", "Habitation"], "ex5 tri décroissant")
r5, _ = pivot(CONTRATS, "Produit", f=lambda c: c[2] == "Est")
graphique("exercices", "ex-05-correction", list(r5), list(r5.values()))
plage, tpl = pivot(CONTRATS, "Région")                       # plage fixe A1:D9 : les ajouts sont ignorés
r6b, t6b = pivot(CONTRATS + AJOUTS, "Région")               # tableau structuré : tout est pris
colonne("exercices", "ex-06-correction", "B", range(4, 8), [eur(v) for v in list(plage.values()) + [tpl]], k=0)
colonne("exercices", "ex-06-correction", "B", range(4, 8), [eur(v) for v in list(r6b.values()) + [t6b]])
attendu("exercices", "ex-06-enonce", "D11", eur(AJOUTS[1][4]))
# projet : région × mois, ratio, graphique
for col, m in zip("BCD", (1, 2, 3)):
    r, t = pivot(CONTRATS, "Région", f=lambda c, m=m: c[1].month == m)
    colonne("exercices", "ex-07-projet-correction", col, range(4, 8),
            [eur(r[x]) if x in r else None for x in reg] + [eur(t)], k=2)
colonne("exercices", "ex-07-projet-correction", "D", range(4, 8), [pct(sin[x] / reg[x]) for x in reg] + [pct(ts / tot)])
ok(max(mois, key=mois.get) == 2 and max(reg, key=lambda x: sin[x] / reg[x]) == "Est", "projet réponses")
graphique("exercices", "ex-08-projet-graphique", [MOIS[m] for m in mois], list(mois.values()))

# ---------------------------------------------------------------- voix et cohérence
FICHIERS = ["ouverture", "chapitres"] + [f"lecon-{k}" for k in range(1, 7)] + ["exercices"]


def morceaux(texte: str) -> list[str]:
    texte = re.sub(r"\s+", " ", texte).strip()
    return [p for p in re.split(r"(?<=[.!?…])\s+(?=\S)", texte) if p.strip()]


def mots(p: str) -> int:
    p = re.sub(r"=[^\s]+", " formule ", p)
    return len(re.findall(r"[\wÀ-ÿ€%$.'’-]+", p))


PRISES_EN = set()   # parties dont la prise anglaise est filmée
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
        # séquences des prises réelles d'Excel (prises/prises.yaml) : seulement dans la langue déjà filmée
        a = [s for s in tl[(nom, "fr")]["sequences"] if not s["id"].startswith("l1-excel-") or (nom, "en") in PRISES_EN]
        b = tl[(nom, "en")]["sequences"]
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
print("Contrôles du Niveau 5 : calculs, voix, repères et cohérence FR/EN conformes.")
