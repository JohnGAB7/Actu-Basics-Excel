#!/usr/bin/env python3
"""Fichiers d'exercice du Niveau 7 « Les macros » (FR et EN), pour refaire les leçons dans le vrai Excel.

    python3 creer_fichiers.py   → fichiers/fr/… et fichiers/en/…

- contrats-niveau-7.xlsx (policies-level-7.xlsx) : feuilles Contrats (5 contrats), Contrats6 (avec P-406, leçon 5
  et projet) et Février (leçon 1, exemple 3). À enregistrer en .xlsm dès qu'on y ajoute une macro (leçon 1).
- macros-niveau-7.bas (macros-level-7.bas) : toutes les procédures montrées dans la vidéo, dans l'ordre, prêtes à
  importer dans l'éditeur Visual Basic (Fichier > Importer un fichier), ou à copier dans un module.
On ne livre pas de classeur .xlsm : c'est l'occasion d'appliquer la leçon 6 (pas de macro d'une source inconnue).
Données fictives d'Actu-Basics Assurance (entreprise fictive) ; verifier.py recalcule les mêmes valeurs.
"""
from pathlib import Path

import yaml
from openpyxl import Workbook
from openpyxl.styles import Font

ICI = Path(__file__).resolve().parent
L = {
    "fr": {"xlsx": "contrats-niveau-7.xlsx", "bas": "macros-niveau-7.bas", "f": ["Contrats", "Contrats6", "Février"],
           "ent": ["Contrat", "Région", "Prime", "Commission"], "reg": {"Nord": "Nord", "Sud": "Sud", "Est": "Est"},
           "tete": "' Actu-Basics Excel, Niveau 7 « Les macros » : procédures de la vidéo (données fictives).\n"
                   "' Une seule procédure par nom dans un module : importer ce fichier, puis lancer chaque macro avec F5 ou F8.\n"},
    "en": {"xlsx": "policies-level-7.xlsx", "bas": "macros-level-7.bas", "f": ["Policies", "Policies6", "February"],
           "ent": ["Policy", "Region", "Premium", "Commission"], "reg": {"Nord": "North", "Sud": "South", "Est": "East"},
           "tete": "' Actu-Basics Excel, Level 7 \"Macros\": the procedures from the video (fictional data).\n"
                   "' One procedure per name in a module: import this file, then run each macro with F5 or F8.\n"},
}
CONTRATS = [("P-401", "Nord", 1200), ("P-402", "Sud", 2400), ("P-403", "Est", 800), ("P-404", "Nord", 1600),
            ("P-405", "Sud", 1000)]
P406 = ("P-406", "Est", 2000)
FEV = [("P-406", "Est", 2000), ("P-407", "Nord", 900), ("P-408", "Sud", 1500)]

for lg, t in L.items():
    d = ICI / "fichiers" / lg
    d.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    for i, (nom, lignes, n) in enumerate(zip(t["f"], [CONTRATS, CONTRATS + [P406], FEV], [4, 4, 3])):
        ws = wb.active if i == 0 else wb.create_sheet()
        ws.title = nom
        ws.append(t["ent"][:n])
        for c, r, p in lignes:
            ws.append([c, t["reg"][r], p])
        for col in "ABCD":
            ws.column_dimensions[col].width = 14
        if i == 2:
            for c in ws[1]:
                c.font = Font(bold=False)
    wb.save(d / t["xlsx"])
    # procédures : les séquences de code, sauf les erreurs fréquentes (code faux exprès), sans doublon de nom (la dernière version d'un nom l'emporte)
    procs = {}
    for f in [f"lecon-{k}" for k in range(1, 7)] + ["exercices"]:
        for s in yaml.safe_load((ICI / f"{f}-{lg}.yaml").read_text(encoding="utf-8"))["sequences"]:
            if s["type"] == "code" and s["lignes"][0].startswith("Sub ") and not s["id"].endswith("-erreur"):
                bloc = []
                for l in s["lignes"]:                 # une listing peut contenir plusieurs procédures
                    if l.startswith("Sub "):
                        bloc = [l]
                    elif bloc:
                        bloc.append(l)
                        if l.startswith("End Sub"):
                            procs[bloc[0].split()[1].split("(")[0]] = bloc
                            bloc = []
    txt = 'Attribute VB_Name = "Module1"\n' + t["tete"] + "\n" + "\n\n".join("\n".join(p) for p in procs.values()) + "\n"
    (d / t["bas"]).write_bytes(txt.replace("\n", "\r\n").encode("cp1252", errors="replace"))
    print(lg, len(procs), "procédures")
