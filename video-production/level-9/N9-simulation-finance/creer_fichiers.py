#!/usr/bin/env python3
"""Fichiers d'exercice du Niveau 9 « Simulation et calculs financiers » (FR et EN), pour refaire la vidéo dans le vrai Excel.

    python3 creer_fichiers.py   → fichiers/fr/simulation-finance-niveau-9.xlsx et fichiers/en/simulation-finance-level-9.xlsx

Une feuille par exemple résolu, puis une par exercice et par partie du projet. Chaque feuille reprend l'énoncé tel qu'il
apparaît à l'écran au début de la séquence (premier état du schéma), lu directement dans les timelines : les données sont
donc exactement celles de la vidéo, et les cases de réponse sont vides. On écrit soi-même les formules (VC, VA, VPM,
TAUX, VAN, TRI, valeur cible, tables de données, Solveur, ALEA…). Le Solveur est un complément à activer
(Fichier, Options, Compléments). Données fictives d'Actu-Basics Assurance (entreprise fictive).
"""
import re
from pathlib import Path

import yaml
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill
from openpyxl.utils import column_index_from_string, get_column_letter

ICI = Path(__file__).resolve().parent
TR = {
    "fr": {"fichier": "simulation-finance-niveau-9.xlsx", "exemple": "L{l} Exemple {k}", "exercice": "Exercice {k}",
           "projet": "Projet {k}", "intro": "Lire d'abord",
           "note": "Données fictives · Actu-Basics Assurance est une entreprise fictive",
           "lisez": ["Classeur d'exercice du Niveau 9 d'Actu-Basics Excel : simulation et calculs financiers.",
                     "Une feuille par exemple de la vidéo, puis les six exercices et le projet.",
                     "Les cases de réponse sont vides : écris toi-même les formules, puis compare avec la vidéo.",
                     "Les taux sont annuels : pour des mensualités, divise le taux par 12 et compte la durée en mois.",
                     "Le Solveur s'active dans Fichier, Options, Compléments, Compléments Excel, Solveur.",
                     "ALEA change à chaque calcul : fige un tirage par Copier puis Collage spécial, Valeurs.",
                     "Données fictives · Actu-Basics Assurance est une entreprise fictive."]},
    "en": {"fichier": "simulation-finance-level-9.xlsx", "exemple": "L{l} Example {k}", "exercice": "Exercise {k}",
           "projet": "Project {k}", "intro": "Read first",
           "note": "Fictional data · Actu-Basics Insurance is a fictional company",
           "lisez": ["Practice workbook for Actu-Basics Excel Level 9: simulation and financial calculations.",
                     "One sheet per example from the video, then the six exercises and the project.",
                     "The answer cells are empty: write the formulas yourself, then compare with the video.",
                     "Rates are annual: for monthly payments, divide the rate by 12 and count the term in months.",
                     "Turn on Solver in File, Options, Add-ins, Excel Add-ins, Solver.",
                     "RAND changes at every calculation: freeze a draw with Copy then Paste Special, Values.",
                     "Fictional data · Actu-Basics Insurance is a fictional company."]},
}
NOMBRE = re.compile(r"^[−-]?\d{1,3}(?:[ \u202f\u00a0,]\d{3})*(?:[.,]\d+)?$|^[−-]?\d+(?:[.,]\d+)?$")
REF = re.compile(r"^([A-Z]+)(\d+)$")


def valeur(texte, langue):
    """« 20 000 » → 20000, « 4,8 % » → 0,048 (format pourcentage) ; le reste reste du texte."""
    t = str(texte).strip()
    pourcent = t.endswith("%")
    brut = t.rstrip("%").strip().replace("€", "").strip()
    if langue == "fr":
        brut = brut.replace("\u202f", "").replace("\u00a0", "").replace(" ", "").replace(",", ".")
    else:
        brut = brut.replace(",", "")
    brut = brut.replace("−", "-")
    if NOMBRE.match(brut):
        x = float(brut)
        if pourcent:
            return x / 100, "0.00%" if "." in brut else "0%"
        if x.is_integer():
            return int(x), "#,##0"
        return x, "#,##0.00"
    return t, None


def remplir_annees(vals, lignes):
    """Une grille montrée en extrait (lignes 1 à 7 puis 1001) : la colonne A numérotée est complétée de 1 à 1000."""
    if not lignes or max(lignes) < 100:
        return vals
    a2, afin = vals.get("A2"), vals.get(f"A{max(lignes)}")
    if a2 == "1" and afin and str(afin).replace(" ", "").isdigit():
        for r in range(2, max(lignes) + 1):
            vals.setdefault(f"A{r}", str(r - 1))
    return vals


def feuille(wb, nom, seq, langue):
    ws = wb.create_sheet(nom[:31])
    etat = seq["etats"][0]
    vals = remplir_annees(dict(etat.get("valeurs") or {}), etat.get("lignes_affichees"))
    titre = re.sub(r"^(Correction|Solution) · ", "", (seq.get("bandeau") or {}).get("titre", ""))
    titre = titre[:1].upper() + titre[1:]
    ws["A1"] = titre
    ws["A1"].font = Font(bold=True, size=13)
    decal = 2                      # la grille de la vidéo commence à la ligne 3 du classeur
    for ref, v in vals.items():
        m = REF.match(ref)
        if not m or v in (None, ""):
            continue
        c = ws.cell(row=int(m.group(2)) + decal, column=column_index_from_string(m.group(1)))
        c.value, fmt = valeur(v, langue)
        if isinstance(c.value, str) and c.value.startswith("="):
            c.data_type, c.quotePrefix = "s", True     # formule à recopier : affichée comme texte, pas calculée
        if fmt:
            c.number_format = fmt
        if int(m.group(2)) == 1:
            c.font = Font(bold=True)
    for k in range(1, (seq.get("colonnes") or 3) + 1):
        ws.column_dimensions[get_column_letter(k)].width = 22
    if etat.get("note"):
        ws.cell(row=(seq.get("lignes") or 8) + decal + 2, column=1, value=etat["note"]).font = Font(italic=True)
    ws.freeze_panes = "A4" if any(REF.match(r) and int(REF.match(r).group(2)) > 50 for r in vals) else None
    return ws


def classeur(langue):
    t = TR[langue]
    wb = Workbook()
    ws = wb.active
    ws.title = t["intro"]
    for i, ligne in enumerate(t["lisez"], 1):
        ws.cell(row=i, column=1, value=ligne).font = Font(bold=(i == 1), size=13 if i == 1 else 11)
    ws.column_dimensions["A"].width = 100
    ws.sheet_properties.tabColor = "13B8B0"
    for l in range(1, 7):
        seqs = {s["id"]: s for s in yaml.safe_load((ICI / f"lecon-{l}-{langue}.yaml").read_text(encoding="utf-8"))["sequences"]}
        for k in range(1, 4):
            s = seqs.get(f"l{l}-exemple-{k}")
            if s and s.get("type") == "schema":
                feuille(wb, t["exemple"].format(l=l, k=k), s, langue)
    seqs = yaml.safe_load((ICI / f"exercices-{langue}.yaml").read_text(encoding="utf-8"))["sequences"]
    for s in seqs:
        m = re.match(r"ex-0([1-6])-enonce$", s["id"])
        if m and s.get("type") == "schema":
            feuille(wb, t["exercice"].format(k=m.group(1)), s, langue).sheet_properties.tabColor = "D6A94A"
    projet = [s for s in seqs if s["id"].startswith("ex-07-projet-") and s.get("type") == "schema"]
    for k, s in enumerate(projet, 1):
        feuille(wb, t["projet"].format(k=k), s, langue).sheet_properties.tabColor = "0B1F33"
    sortie = ICI / "fichiers" / langue / t["fichier"]
    sortie.parent.mkdir(parents=True, exist_ok=True)
    wb.save(sortie)
    return sortie, len(wb.sheetnames)


if __name__ == "__main__":
    for lg in ("fr", "en"):
        f, n = classeur(lg)
        print(f.relative_to(ICI), n, "feuilles")
