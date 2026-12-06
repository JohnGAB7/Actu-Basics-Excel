"""Remplace les schémas d'une timeline par des prises Excel réelles (suite d'images dans une séquence capture).

Usage : python3 tools/prises_reelles.py F01-0X/timeline-en.yaml   (les prises sont dans prises/<langue>/)
Les zones sont en pixels des prises (1456×819, Excel à 100 %).
"""
import re
import sys
from pathlib import Path

import yaml

COLS = "ABCDEFGHIJ"


# Géométrie de la grille selon la langue d'Excel (la police par défaut diffère : colonnes plus larges en FR).
GEO = {
    "en": dict(x0=50, w=79, y0=333, h=24.3, nb=[8, 258, 124, 282], fb=[250, 258, 1445, 282]),
    "fr": dict(x0=53, w=109.1, y0=331, h=23.6, nb=[8, 256, 124, 280], fb=[250, 256, 1445, 280]),
}
G = GEO["en"]


def langue(L):
    global G, NB, FB
    G = GEO[L]
    NB, FB = G["nb"], G["fb"]


def col(c):
    i = COLS.index(c)
    return G["x0"] + G["w"] * i, G["x0"] + G["w"] * (i + 1)


def row(r):
    return G["y0"] + G["h"] * (r - 1), G["y0"] + G["h"] * r


def cell(ref):
    m = re.findall(r"([A-J])(\d+)", ref)
    (c1, r1), (c2, r2) = (m[0], m[-1])
    x0, _ = col(c1); _, x1 = col(c2)
    y0, _ = row(int(r1)); _, y1 = row(int(r2))
    return [round(x0), round(y0), round(x1), round(y1)]


NB, FB = G["nb"], G["fb"]

T = {
    "en": dict(nb="Name Box", fb="Formula bar"),
    "fr": dict(nb="Zone de nom", fb="Barre de formule"),
}


def cadre(zone, de, a, label, focus=True, pos=(860, 560)):
    return {"type": "cadre", "zone": zone, "de": de, "a": a, "focus": focus, "etiquette": label,
            "etiquette_pos": list(pos), "ancre": "ml", "fleche": True, "taille": 30}


def specs(L):
    en = L == "en"
    t = T[L]
    return {
        "f01-01-08-cap03-selection-b3": dict(
            images=[("f01-01-a1", 0), ("f01-01-b3", "mot:select+0.4" if en else "mot:sélectionnons+0.4")],
            zones={"b3": cell("B3"), "nb": NB},
            ann=[cadre("b3", "mot:select+0.4" if en else "mot:sélectionnons+0.4", "mot:displays" if en else "mot:affiche",
                       "Column B + row 3 = B3" if en else "Colonne B + ligne 3 = B3"),
                 cadre("nb", "mot:displays" if en else "mot:affiche", "fin", f"{t['nb']}: B3" if en else f"{t['nb']} : B3", pos=(420, 470))]),
        "f01-01-10-cap04-saisie-bonjour": dict(
            images=[("f01-01-b3", 0), ("f01-01-saisie-hello", "mot:type+0.4" if en else "mot:saisissons+0.4"),
                    ("f01-01-b4", "mot:enter+0.3" if en else "mot:entrée+0.3")],
            zones={"fb": FB, "b4": cell("B4")},
            ann=[cadre("fb", "mot:type+0.4" if en else "mot:saisissons+0.4", "mot:enter+0.3" if en else "mot:entrée+0.3",
                       "Typing: Hello" if en else "Saisie en cours : Bonjour", pos=(700, 470)),
                 cadre("b4", "mot:enter+0.3" if en else "mot:entrée+0.3", "fin",
                       "Enter: the selection moves to B4" if en else "Entrée : la sélection descend en B4")]),
        "f01-01-11-cap05-barre-formule-bonjour": dict(
            images=[("f01-01-b4", 0), ("f01-01-b3-hello", "mot:select+0.4" if en else "mot:sélectionnons+0.4")],
            zones={"fb": FB, "b3": cell("B3")},
            ann=[cadre("fb", "mot:select+0.4" if en else "mot:sélectionnons+0.4", "fin",
                       "Hello: in the cell and in the formula bar" if en else "Bonjour : dans la cellule et dans la barre de formule",
                       pos=(700, 470)),
                 cadre("b3", "mot:select+0.4" if en else "mot:sélectionnons+0.4", "fin", "", focus=False)]),
        "f01-01-14-cap06-d5": dict(
            images=[("f01-01-a1", 0), ("f01-01-d5", 1.2)],
            zones={"d5": cell("D5"), "nb": NB},
            ann=[cadre("d5", 1.2, "fin", f"{t['nb']}: D5" if en else f"{t['nb']} : D5", focus=False),
                 cadre("nb", 1.2, "fin", "", focus=True)]),
        "f01-02-06-schema": dict(
            images=[("f01-02-a1", 0), ("f01-02-a1b2", "voix:0.25")],
            zones={"r": cell("A1:B2"), "nb": NB},
            ann=[cadre("r", "voix:0.25", "voix:0.6", "A1:B2: 2 columns × 2 rows" if en else "A1:B2 : 2 colonnes × 2 lignes"),
                 cadre("nb", "voix:0.6", "fin", f"{t['nb']}: active cell A1" if en else f"{t['nb']} : cellule active A1",
                       pos=(420, 470))]),
        "f01-02-08-schema": dict(
            images=[("f01-02-a1", 0), ("f01-02-a1g10", "voix:0.15")],
            zones={"r": cell("A1:G10")},
            ann=[cadre("r", "voix:0.15", "fin", "7 columns × 10 rows = 70 cells" if en else "7 colonnes × 10 lignes = 70 cellules",
                       pos=(860, 640))]),
        "f01-03-02-schema": dict(
            images=[("f01-03-b2", 0), ("f01-03-saisie", "voix:0.3"), ("f01-03-entree", "mot:enter" if en else "mot:entrée"),
                    ("f01-03-tab", "mot:tab")],
            zones={"fb": FB, "b3": cell("B3"), "c2": cell("C2")},
            ann=[cadre("fb", "voix:0.3", "mot:enter" if en else "mot:entrée", "Typing a text" if en else "Saisie d'un texte", pos=(700, 470)),
                 cadre("b3", "mot:enter" if en else "mot:entrée", "mot:tab", "Enter: the selection moves down" if en else "Entrée : la sélection descend"),
                 cadre("c2", "mot:tab", "fin", "Tab: the selection moves right" if en else "Tab : la sélection avance vers la droite")]),
        "f01-04-01-schema": dict(
            images=[("f01-04-015", 0), ("f01-04-15pct", "mot:percentage" if en else "mot:pourcentage")],
            zones={"b2": cell("B2")},
            ann=[cadre("b2", 0.4, "mot:percentage" if en else "mot:pourcentage", "Value: 0.15" if en else "Valeur : 0,15"),
                 cadre("b2", "mot:percentage" if en else "mot:pourcentage", "fin",
                       "Percentage format: 15%" if en else "Format Pourcentage : 15 %")]),
        "f01-04-03-schema": dict(
            images=[("f01-04-15pct", 0), ("f01-04-saisie5", "mot:type" if en else "mot:saisissons"),
                    ("f01-04-500pct", "mot:displays" if en else "mot:affiche")],
            zones={"b5": cell("B5")},
            ann=[cadre("b5", "mot:type" if en else "mot:saisissons", "mot:displays" if en else "mot:affiche", "Typed: 5" if en else "Saisie : 5"),
                 cadre("b5", "mot:displays" if en else "mot:affiche", "fin", "Percentage format: 500%" if en else "Format Pourcentage : 500 %")]),
        "f01-05-06-schema": dict(
            images=[("f01-05-h2h3", 0), ("f01-05-h2h6", "mot:drag" if en else "mot:tirons")],
            zones={"a": cell("H2:H3"), "b": cell("H2:H6")},
            ann=[cadre("a", 0.4, "mot:drag" if en else "mot:tirons", "1 and 2 selected" if en else "1 et 2 sélectionnés", pos=(900, 560)),
                 cadre("b", "mot:drag" if en else "mot:tirons", "fin",
                       "Excel extends the series: 3, 4, 5" if en else "Excel prolonge la série : 3, 4, 5", pos=(900, 560))]),
        "f01-06-08-schema": dict(
            images=[("f01-06-e2", 0), ("f01-06-f2", "mot:f2")],
            zones={"h": cell("C1:I2"), "fb": FB, "ef": cell("E2:F2")},
            ann=[cadre("h", 0.4, "mot:e2", "Quantity · Price · Gross · With rate · Rate" if en else "Quantité · Prix · Brut · Avec taux · Taux", pos=(700, 520)),
                 cadre("fb", "mot:e2", "mot:f2", "E2: =C2*D2" if en else "E2 : =C2*D2", pos=(700, 470)),
                 cadre("fb", "mot:f2", "mot:is" if en else "mot:vaut", "F2: =E2*(1+$I$2)" if en else "F2 : =E2*(1+$I$2)", pos=(700, 470)),
                 cadre("ef", "mot:is" if en else "mot:vaut", "fin", "E2 = €58.80 · F2 = €64.68" if en else "E2 = 58,80 € · F2 = 64,68 €", pos=(700, 520))]),
    }


def main(path):
    p = Path(path)
    L = re.search(r"timeline-(\w+)\.yaml", p.name).group(1)
    head = "".join(l for l in p.read_text(encoding="utf-8").splitlines(True) if l.startswith("#"))
    tl = yaml.safe_load(p.read_text(encoding="utf-8"))
    langue(L)
    sp = specs(L)
    n = 0
    for i, s in enumerate(tl["sequences"]):
        if s.get("type") != "schema" or s["id"] not in sp:
            continue
        x = sp[s["id"]]
        pref = s["id"]
        for name, _ in x["images"]:
            tl["sources"][name] = f"../prises/{L}/{name}.jpg"
        for k, z in x["zones"].items():
            tl["geometrie"][f"{pref}-{k}"] = z
        ann = []
        for a in x["ann"]:
            a = dict(a, zone=f"{pref}-{a['zone']}")
            if not a["etiquette"]:
                del a["etiquette"], a["etiquette_pos"], a["ancre"], a["fleche"], a["taille"]
            ann.append(a)
        new = {"id": s["id"], "type": "capture", "source": x["images"][0][0],
               "images": [{"source": nm, "a": at} for nm, at in x["images"]], "annotations": ann}
        for k in ("voix", "apres", "avant", "duree_min"):
            if k in s:
                new[k] = s[k]
        new.setdefault("apres", 1.8)
        tl["sequences"][i] = new
        n += 1
    head = head.replace("Les gestes sans capture sont des\n# schémas animés marqués « Schéma ».",
                        "Les gestes sont montrés par des\n# prises réelles faites dans Excel (prises/<langue>/).")
    p.write_text(head + yaml.safe_dump(tl, allow_unicode=True, sort_keys=False, width=120), encoding="utf-8")
    print(p, n, "schémas remplacés")


if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(a)
