#!/usr/bin/env python3
"""Contrôles du Niveau 7 « Les macros » : calculs, découpage de la voix, repères, cohérence FR/EN.

    python3 verifier.py      (liste tous les écarts, sort en erreur s'il y en a)

- Chaque nombre que les macros écrivent dans la feuille (commissions, totaux, messages) est recalculé ici à partir des
  contrats fictifs d'Actu-Basics Assurance, indépendamment de ecrire_fr.py, en simulant le code montré à l'écran
  (boucle For, condition If, dernière ligne, références relatives), puis comparé aux cellules affichées.
- Voix (DEC-044) : chaque morceau commence par une majuscule et fait au moins quatre mots ; aucun « : » ni « ; » suivi
  d'une espace ; aucun sigle prononcé (VBA se dit « Visual Basic pour Applications »).
- Repères « mot:… » présents dans la voix et dans l'ordre ; FR et EN ont les mêmes séquences, états, lignes de code
  (hors textes entre guillemets) et cellules.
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
    """Structure du code comparable entre FR et EN : retrait, mots-clés et nombres de chaque ligne
    (les noms des macros, des variables, les textes et les commentaires sont traduits)."""
    out = []
    for l in lignes:
        l2 = re.sub(r'"[^"]*"', '""', l)
        com = l2.lstrip().startswith("'")
        out.append((len(l) - len(l.lstrip()), com, [] if com else re.findall(r"-?\d+(?:\.\d+)?", l2),
                    [] if com else [m for m in re.findall(r"[A-Za-z]+", l2) if m.lower() in MOTS_VBA]))
    return out


MOTS_VBA = {"sub", "end", "dim", "as", "for", "to", "next", "if", "then", "else", "long", "double", "range", "cells",
            "value", "font", "bold", "size", "true", "false", "offset", "select", "selection", "msgbox", "clearcontents",
            "worksheetfunction", "sum", "rows", "count", "row", "xlup", "activecell", "formular1c1", "autofit"}


def cellules(s: dict) -> set[str]:
    return {k for e in s.get("etats", []) for k in (e.get("valeurs") or {})}


def feuille_finale(s: dict) -> dict:
    v = {}
    for e in s.get("etats", []):
        for k, x in (e.get("valeurs") or {}).items():
            v[k] = x
    return {k: x for k, x in v.items() if x is not None}


# ---------------------------------------------------------------- données fictives et simulation des macros
CONTRATS = [("P-401", "Nord", 1200), ("P-402", "Sud", 2400), ("P-403", "Est", 800), ("P-404", "Nord", 1600),
            ("P-405", "Sud", 1000)]
P406 = ("P-406", "Est", 2000)


def commission(p, seuil=True):
    return p * (0.12 if seuil and p >= 1500 else 0.10)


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
    ok(v == val, f"{nom} {id_} {cell} : {v!r} affiché, {val!r} attendu")


def message(nom, id_, texte):
    m = [e.get("message") for e in seq(nom, id_)["etats"] if e.get("message")]
    ok(texte in m, f"{nom} {id_} : message {texte!r} absent ({m})")


def primes(nom, id_, contrats):
    for i, (c, r, p) in enumerate(contrats, 2):
        attendu(nom, id_, f"A{i}", c)
        attendu(nom, id_, f"B{i}", r)
        attendu(nom, id_, f"C{i}", nb(p))


# leçon 4 : une commission, une somme par région, une somme de colonne
primes("lecon-4", "l4-exemple-1", CONTRATS)
attendu("lecon-4", "l4-exemple-1", "D2", nb(commission(1200, False)))
message("lecon-4", "l4-exemple-2", f"Primes du Nord : {sum(p for _, r, p in CONTRATS if r == 'Nord'):.0f}")
attendu("lecon-4", "l4-exemple-3", "C7", nb(sum(p for *_, p in CONTRATS)))
# leçon 5 : boucle à 10 %, puis If à 12 %, puis dernière ligne avec P-406
for i, (_, _, p) in enumerate(CONTRATS, 2):
    attendu("lecon-5", "l5-exemple-1", f"D{i}", nb(commission(p, False)))
    attendu("lecon-5", "l5-exemple-2", f"D{i}", nb(commission(p)))
for i, (_, _, p) in enumerate(CONTRATS + [P406], 2):
    attendu("lecon-5", "l5-exemple-3", f"D{i}", nb(commission(p)))
primes("lecon-5", "l5-exemple-3", CONTRATS + [P406])
ok(sum(commission(p, False) for *_, p in CONTRATS) == 700, "total à 10 % : 700")
ok(round(sum(commission(p) for *_, p in CONTRATS)) == 780, "total avec seuil : 780")
# exercices
cur = 3                                  # REL lancée trois fois depuis D3 : écrit puis descend d'une ligne
for _ in range(3):
    attendu("exercices", "ex-02-correction", f"D{cur}", "Vérifié")
    cur += 1
ok(cur == 6, "curseur final en D6")
attendu("exercices", "ex-04-correction", "C8", nb(CONTRATS[1][2] + CONTRATS[4][2]))
message("exercices", "ex-04-correction", f"Primes du Sud : {CONTRATS[1][2] + CONTRATS[4][2]}")
tous = CONTRATS + [P406]
for i, (_, _, p) in enumerate(tous, 2):
    attendu("exercices", "ex-05-correction", f"D{i}", "Gros" if p >= 1500 else "Petit")
    attendu("exercices", "ex-07-projet-correction", f"D{i}", nb(commission(p)))
ok(sum(p >= 1500 for *_, p in tous) == 3, "trois Gros contrats")
message("exercices", "ex-07-projet-correction", f"Commissions : {round(sum(commission(p) for *_, p in tous))}")

# aucun sigle prononcé
for n, d in TL.items():
    for s in d["sequences"]:
        ok(not re.search(r"\bVBA\b", s.get("voix") or ""), f"{n} {s['id']} : sigle VBA dans la voix")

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
                    ok({k: ex.get(k) for k in ("visibles", "actif", "surligne")} ==
                       {k: ey.get(k) for k in ("visibles", "actif", "surligne")}, f"{nom} {x['id']} : états du code FR/EN")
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
print("Contrôles du Niveau 7 : calculs, voix, repères et cohérence FR/EN conformes.")
