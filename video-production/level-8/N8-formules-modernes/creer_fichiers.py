#!/usr/bin/env python3
"""Fichiers d'exercice du Niveau 8 « Les formules modernes » (FR et EN), pour refaire les leçons dans le vrai Excel.

    python3 creer_fichiers.py   → fichiers/fr/formules-modernes-niveau-8.xlsx et fichiers/en/modern-formulas-level-8.xlsx

Un classeur, une feuille par leçon, puis les exercices et le projet : les données de la vidéo, avec les tableaux
structurés qu'utilisent les formules (Produits, Contrats, Janvier, Février). Les cases de réponse sont vides : on
écrit soi-même les formules (Microsoft 365 ou Excel 2021 et plus récents pour LET, LAMBDA, PRENDRE, ASSEMB.V…).
Données fictives d'Actu-Basics Assurance (entreprise fictive) ; verifier.py recalcule les mêmes valeurs.
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.worksheet.table import Table, TableStyleInfo

ICI = Path(__file__).resolve().parent
CONTRATS = [("P-501", 22, "Nord", "Auto", 1000), ("P-502", 41, "Sud", "Santé", 1500), ("P-503", 67, "Est", "Habitation", 800),
            ("P-504", 25, "Nord", "Santé", 1200), ("P-505", 59, "Sud", "Auto", 1000)]
PRIMES = [1430, 1350, 960, 1320, 900]
TR = {
    "fr": {"fichier": "formules-modernes-niveau-8.xlsx", "Nord": "Nord", "Sud": "Sud", "Est": "Est", "Ouest": "Ouest",
           "Auto": "Auto", "Santé": "Santé", "Habitation": "Habitation", "Contrat": "Contrat", "Âge": "Âge",
           "Région": "Région", "Produit": "Produit", "Base": "Base", "Prime": "Prime", "Tranche": "Tranche",
           "Coef": "Coef", "Sinistres": "Sinistres", "Ratio": "Ratio", "Code": "Code", "Libellé": "Libellé",
           "Coefficient": "Coefficient", "Nombre": "Nombre", "Prime moyenne": "Prime moyenne", "Total": "Total",
           "Année": "Année", "Avec taxe": "Avec taxe", "Tarif": "Tarif", "Marge": "Marge", "Assuré": "Assuré",
           "Situation": "Situation", "Erreur": "Erreur", "Que faire ?": "Que faire ?", "Nom": "Nom", "Calcul": "Calcul",
           "Valeur": "Valeur", "Moyenne": "Moyenne", "Nord et Santé": "Nord et Santé", "Sud et Auto": "Sud et Auto",
           "LAMBDA seule": "LAMBDA seule", "Résultat": "Résultat",
           "feuilles": ["L1 Conditions", "L2 Erreurs", "L3 LET", "L4 Matrices", "L5 SOMMEPROD", "L6 LAMBDA",
                        "Exercices", "Projet"],
           "tables": {"Produits": "Produits", "Contrats": "Contrats", "Janvier": "Janvier", "Février": "Février"},
           "ex": ["Exercice 1", "Exercice 2", "Exercice 3", "Exercice 4 : utiliser le tableau Contrats de la feuille L4",
                  "Exercice 5", "Exercice 6"],
           "situations": ["Ratio 300 / 0", "Code VIE absent", "RECHERCHX(…)"],
           "calc": ["", "Base × 1,5", "t × 0,1", "t + f"],
           "note": "Données fictives · Actu-Basics Assurance est une entreprise fictive"},
    "en": {"fichier": "modern-formulas-level-8.xlsx", "Nord": "North", "Sud": "South", "Est": "East", "Ouest": "West",
           "Auto": "Car", "Santé": "Health", "Habitation": "Home", "Contrat": "Policy", "Âge": "Age",
           "Région": "Region", "Produit": "Product", "Base": "Base", "Prime": "Premium", "Tranche": "Band",
           "Coef": "Factor", "Sinistres": "Claims", "Ratio": "Ratio", "Code": "Code", "Libellé": "Label",
           "Coefficient": "Factor", "Nombre": "Count", "Prime moyenne": "Average premium", "Total": "Total",
           "Année": "Year", "Avec taxe": "With tax", "Tarif": "Rate", "Marge": "Margin", "Assuré": "Insured",
           "Situation": "Situation", "Erreur": "Error", "Que faire ?": "What to do?", "Nom": "Name", "Calcul": "Formula",
           "Valeur": "Value", "Moyenne": "Average", "Nord et Santé": "North and Health", "Sud et Auto": "South and Car",
           "LAMBDA seule": "LAMBDA alone", "Résultat": "Result",
           "feuilles": ["L1 Conditions", "L2 Errors", "L3 LET", "L4 Arrays", "L5 SUMPRODUCT", "L6 LAMBDA",
                        "Exercises", "Project"],
           "tables": {"Produits": "Products", "Contrats": "Policies", "Janvier": "January", "Février": "February"},
           "ex": ["Exercise 1", "Exercise 2", "Exercise 3", "Exercise 4: use the Policies table on sheet L4",
                  "Exercise 5", "Exercise 6"],
           "situations": ["Ratio 300 / 0", "Code LIF missing", "XLOOKP(…)"],
           "calc": ["", "Base × 1.5", "t × 0.1", "t + f"],
           "note": "Fictional data · Actu-Basics Insurance is a fictional company"},
}
CODES = {"fr": ["AUT", "SAN", "VIE", "HAB"], "en": ["CAR", "HEA", "LIF", "HOM"]}


def table(ws, nom, ref):
    t = Table(displayName=nom, ref=ref)
    t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
    ws.add_table(t)


for lg, t in TR.items():
    w = lambda x: t.get(x, x)
    wb = Workbook()
    f = t["feuilles"]
    ws = wb.active
    ws.title = f[0]
    ws.append([w("Contrat"), w("Âge"), w("Tranche"), w("Région"), w("Coefficient")])
    for c in CONTRATS:
        ws.append([c[0], c[1], None, w(c[2]), None])
    ws = wb.create_sheet(f[1])
    ws.append([w("Contrat"), w("Prime"), w("Sinistres"), w("Ratio"), None, w("Contrat"), w("Code"), w("Produit"), None,
               w("Code"), w("Libellé")])
    co = CODES[lg]
    for (c, p, s_), cd in zip([("P-501", 1000, 400), ("P-502", 1500, 900), ("P-503", 0, 200)], co[:3]):
        ws.append([c, p, s_, None, None, c, cd])
    ws["D5"], ws["A5"] = None, w("Moyenne")
    for i, (cd, lib) in enumerate(zip([co[0], co[1], co[3]], [w("Auto"), w("Santé"), w("Habitation")]), 2):
        ws[f"J{i}"], ws[f"K{i}"] = cd, lib
    table(ws, t["tables"]["Produits"], "J1:K4")
    ws = wb.create_sheet(f[2])
    ws.append([w("Contrat"), w("Base"), w("Coef"), w("Prime")])
    for c, k in zip(CONTRATS, [1.3, 1.2, 0.9, 1.4, 1.0]):
        ws.append([c[0], c[4], k, None])
    ws = wb.create_sheet(f[3])
    ws.append([w("Contrat"), w("Région"), w("Prime"), None, w("Contrat"), w("Prime"), None, w("Année")])
    for c, p in zip(CONTRATS, PRIMES):
        ws.append([c[0], w(c[2]), p])
    table(ws, t["tables"]["Contrats"], "A1:C6")
    for r, (c, p) in enumerate([("P-501", 1430), ("P-502", 1350)], 10):
        ws[f"A{r}"], ws[f"B{r}"] = c, p
    ws["A9"], ws["B9"] = w("Contrat"), w("Prime")
    table(ws, t["tables"]["Janvier"], "A9:B11")
    for r, (c, p) in enumerate([("P-506", 1100), ("P-507", 1250)], 14):
        ws[f"A{r}"], ws[f"B{r}"] = c, p
    ws["A13"], ws["B13"] = w("Contrat"), w("Prime")
    table(ws, t["tables"]["Février"], "A13:B15")
    ws = wb.create_sheet(f[4])
    ws.append([w("Produit"), w("Nombre"), w("Prime moyenne")])
    for p, n_, m in [("Auto", 120, 1000), ("Santé", 80, 1400), ("Habitation", 50, 900)]:
        ws.append([w(p), n_, m])
    ws.append([w("Total")])
    ws["E1"], ws["F1"], ws["G1"], ws["H1"] = w("Contrat"), w("Région"), w("Prime"), w("Produit")
    for i, (c, p) in enumerate(zip(CONTRATS, PRIMES), 2):
        ws[f"E{i}"], ws[f"F{i}"], ws[f"G{i}"], ws[f"H{i}"] = c[0], w(c[2]), p, w(c[3])
    ws = wb.create_sheet(f[5])
    ws.append([w("Contrat"), w("Âge"), w("Base"), w("Avec taxe"), w("Tarif")])
    for c in CONTRATS:
        ws.append([c[0], c[1], c[4]])
    # exercices : un bloc par exercice, les cases de réponse vides (DEC-058)
    ws = wb.create_sheet(f[6])
    r = 1

    def bloc(titre, lignes):
        global r
        ws.cell(r, 1, titre).font = Font(bold=True)
        r += 1
        for li in lignes:
            for j, v in enumerate(li, 1):
                ws.cell(r, j, v)
            r += 1
        r += 1
    bloc(t["ex"][0], [[w("Assuré"), w("Âge"), w("Tranche"), w("Région"), w("Coef")]]
         + [[a, g, None, w(rg)] for a, g, rg in [("A-1", 19, "Est"), ("A-2", 30, "Nord"), ("A-3", 60, "Sud"),
                                                 ("A-4", 75, "Ouest")]])
    bloc(t["ex"][1], [[w("Situation"), w("Erreur"), w("Que faire ?")]] + [[x] for x in t["situations"]])
    bloc(t["ex"][2], [[w("Nom"), w("Calcul"), w("Valeur")], [w("Base"), "", 1200], ["t", t["calc"][1]],
                      ["f", t["calc"][2]], [w("Résultat"), t["calc"][3]]])
    bloc(t["ex"][3], [[w("Contrat"), w("Prime")]])
    bloc(t["ex"][4], [[w("Contrat"), w("Région"), w("Prime"), w("Produit")]]
         + [[c[0], w(c[2]), p, w(c[3])] for c, p in zip(CONTRATS, PRIMES)] + [[w("Santé")], [w("Nord et Santé")]])
    bloc(t["ex"][5], [[w("Contrat"), w("Prime"), w("Sinistres"), w("Marge")]]
         + [[c, p, s_] for c, p, s_ in [("P-501", 1000, 400), ("P-502", 1500, 900), ("P-503", 800, 1000)]]
         + [[w("LAMBDA seule")]])
    ws = wb.create_sheet(f[7])
    ws.append([w("Contrat"), w("Âge"), w("Région"), w("Base"), w("Prime")])
    for c in CONTRATS:
        ws.append([c[0], c[1], w(c[2]), c[4]])
    ws.append([w("Nord")])
    ws.append([w("Total")])
    for s in wb.worksheets:
        for col in "ABCDEFGHIJK":
            s.column_dimensions[col].width = 16
        s.cell(s.max_row + 2, 1, t["note"]).font = Font(italic=True)
        if s.title not in (f[6],):
            for c in s[1]:
                if c.value:
                    c.font = Font(bold=True)
    d = ICI / "fichiers" / lg
    d.mkdir(parents=True, exist_ok=True)
    wb.save(d / t["fichier"])
    print(lg, d / t["fichier"])
