#!/usr/bin/env python3
"""Fichiers d'exercice du Niveau 6 « Power Query » (FR et EN), pour refaire les leçons dans le vrai Excel.

    python3 creer_fichiers.py   → fichiers/fr/… et fichiers/en/…

- Contrats 2026/ (Policies 2026/) : les fichiers mensuels 2026-01.csv à 2026-03.csv, séparés par des points-virgules,
  à combiner avec Obtenir des données > À partir d'un dossier (leçon 5, projet).
- a-deposer-plus-tard/2026-04.csv : le fichier d'avril, à déposer dans le dossier puis Actualiser tout.
- bruts/ : les exports à nettoyer (ligne de titre, Code-Produit, ligne vide, doublon, € dans la prime ; leçons 1 et 2).
- conseillers.xlsx (advisors.xlsx) : le tableau structuré Conseillers (leçon 4).
Données fictives d'Actu-Basics Assurance (entreprise fictive) ; verifier.py recalcule les mêmes totaux.
"""
import csv
from pathlib import Path

from openpyxl import Workbook
from openpyxl.worksheet.table import Table, TableStyleInfo

ICI = Path(__file__).resolve().parent
MOIS = {
    "2026-01": [("P-301", "05/01/2026", "C01", "Auto", 1200), ("P-302", "12/01/2026", "C02", "Santé", 2400),
                ("P-303", "19/01/2026", "C03", "Habitation", 800), ("P-304", "26/01/2026", "C01", "Santé", 1600)],
    "2026-02": [("P-305", "02/02/2026", "C02", "Auto", 1000), ("P-306", "09/02/2026", "C04", "Auto", 1500),
                ("P-307", "16/02/2026", "C03", "Santé", 2000)],
    "2026-03": [("P-308", "02/03/2026", "C04", "Habitation", 700), ("P-309", "09/03/2026", "C01", "Auto", 1300),
                ("P-310", "16/03/2026", "C02", "Habitation", 900)],
    "2026-04": [("P-311", "06/04/2026", "C03", "Auto", 1100), ("P-312", "13/04/2026", "C04", "Santé", 1900)],
}
CONS = [("C01", "Awa", "Nord"), ("C02", "Bruno", "Sud"), ("C03", "Chloé", "Nord"), ("C04", "Daniel", "Est"), ("C05", "Emma", "Sud")]
L = {
    "fr": {"dossier": "Contrats 2026", "plus_tard": "a-deposer-plus-tard", "bruts": "bruts", "cons": "conseillers.xlsx",
           "table": "Conseillers", "ent": ["Contrat", "Date", "Code", "Produit", "Prime"], "ent_c": ["Code", "Nom", "Région"],
           "trad": {}, "date": lambda d: d, "titre": "Export du 31/01/2026", "cp": "Code-Produit",
           "brut": {"Santé": "SANTE"}, "f1": "2026-01-avec-titre.csv", "f2": "2026-02-brut.csv",
           "prime": lambda v: f"{v:,} €".replace(",", " ")},
    "en": {"dossier": "Policies 2026", "plus_tard": "drop-in-later", "bruts": "raw", "cons": "advisors.xlsx",
           "table": "Advisors", "ent": ["Policy", "Date", "Code", "Product", "Premium"], "ent_c": ["Code", "Name", "Region"],
           "trad": {"Santé": "Health", "Habitation": "Home", "Nord": "North", "Sud": "South", "Est": "East"},
           "date": lambda d: f"{int(d[3:5])}/{int(d[:2])}/{d[6:]}", "titre": "Export of 1/31/2026", "cp": "Code-Product",
           "brut": {"Santé": "HELTH", "Habitation": "HOME"}, "f1": "2026-01-with-title.csv", "f2": "2026-02-raw.csv",
           "prime": lambda v: f"€{v:,}"},
}


def ecrire_csv(chemin, lignes):
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with chemin.open("w", newline="", encoding="utf-8-sig") as f:
        csv.writer(f, delimiter=";").writerows(lignes)


for lg, c in L.items():
    t = lambda x: c["trad"].get(x, x)
    base = ICI / "fichiers" / lg
    for m, rows in MOIS.items():
        dest = base / (c["plus_tard"] if m == "2026-04" else c["dossier"]) / f"{m}.csv"
        ecrire_csv(dest, [c["ent"]] + [[p, c["date"](d), k, t(pr), v] for p, d, k, pr, v in rows])
    # exports bruts : ligne de titre (leçon 1), colonnes mélangées et prime en texte (leçon 2)
    ecrire_csv(base / c["bruts"] / c["f1"],
               [[c["titre"]], c["ent"]] + [[p, c["date"](d), k, t(pr), v] for p, d, k, pr, v in MOIS["2026-01"]])
    f2 = [[p, f"{k}-{c['brut'].get(pr, pr.upper())}", c["prime"](v)] for p, d, k, pr, v in MOIS["2026-02"]]
    ecrire_csv(base / c["bruts"] / c["f2"], [[c["ent"][0], c["cp"], c["ent"][4]], f2[0], ["", "", ""], f2[1], f2[2], f2[1]])
    wb = Workbook()
    ws = wb.active
    ws.title = c["table"]
    ws.append(c["ent_c"])
    for k, n, r in CONS:
        ws.append([k, n, t(r)])
    tab = Table(displayName=c["table"], ref=f"A1:C{len(CONS) + 1}")
    tab.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(tab)
    wb.save(base / c["cons"])
    print("écrit :", base)
