"""Construit le classeur et le jeu de données anglais du Niveau 1 à partir des fichiers français.

Les valeurs, les types (dates, nombres, pourcentages) et la mise en forme restent ceux du classeur français ;
seuls les textes, les noms de feuilles et les en-têtes sont traduits. Les noms anglais suivent les captures
d'Excel en anglais utilisées dans les fiches et les vidéos (feuille Sales, Branch, Product, Pen…).

Usage : python3 scripts/build_workbook_en.py         (écrit les fichiers anglais)
        python3 scripts/build_workbook_en.py --check (vérifie qu'ils sont à jour)
"""
import csv
import io
import sys
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
FR_BOOK = ROOT / "exercises/workbooks/Actu-Basics-Excel-Niveau1.xlsx"
EN_BOOK = ROOT / "exercises/workbooks/Actu-Basics-Excel-Level1.xlsx"
FR_CSV = ROOT / "exercises/datasets/ventes_fictives.csv"
EN_CSV = ROOT / "exercises/datasets/sales_fictional.csv"

SHEETS = {"Lisez-moi": "Read me", "Donnees": "Sales", "Calculs": "Calculations", "Exercices": "Exercises",
          "Corrige": "Solutions"}

WORDS = {  # valeurs des données
    "Bruxelles": "Brussels", "Liège": "Liège", "Namur": "Namur", "Charleroi": "Charleroi",
    "Classeur": "Binder", "Stylo": "Pen", "Cahier": "Notebook",
}

TEXT = {
    "Lisez-moi": {
        "A1": "ACTU-BASICS EXCEL — LEVEL 1: FOUNDATIONS",
        "A2": "Learning workbook — English edition. Exercises and answers are kept apart so you can practise "
              "before checking.",
        "A4": "Goal",
        "B4": "Get started with Excel, structure and format a table, then understand your first cell references.",
        "A5": "Path",
        "B5": "Read the instructions, explore Sales, complete the exercises and open Solutions only after trying.",
        "A6": "Working copy",
        "B6": "Save a copy of the file before editing cells. Keep an untouched reference version.",
        "A7": "Data",
        "B7": "All sales records are fictional and are used for learning only.",
        "A8": "Sheets",
        "B8": "Sales: source data; Calculations: practice area; Exercises: instructions; Solutions: explained answers.",
        "A9": "Tip",
        "B9": "Do not just copy a formula: explain what it calculates and check the result.",
        "A10": "Compatibility",
        "B10": "Designed for macro-free Excel .xlsx. Display formats may vary with your regional settings.",
    },
    "Donnees": {
        "A1": "Date", "B1": "Branch", "C1": "Product", "D1": "Quantity", "E1": "Unit price (€)",
        "F1": "Discount (%)", "G1": "Sales rep",
    },
    "Calculs": {
        "A1": "Date", "B1": "Product", "C1": "Quantity", "D1": "Unit price (€)", "E1": "Gross amount (€)",
        "F1": "Amount with rate (€)", "H1": "Assumption", "H2": "Adjustment rate",
        "A12": "To do",
        "B12": "E2: quantity × unit price; F2: gross amount × (1 + rate). Use an absolute reference for the rate "
               "($I$2).",
        "A13": "Teaching note",
        "B13": "The 10% rate is a fictional assumption used to learn absolute references.",
    },
    "Exercices": {
        "A1": "EXERCISES — LEVEL 1",
        "A2": "Try without looking at the solutions. You can type your answers in the last column.",
        "A4": "No.", "B4": "Lesson", "C4": "Instruction", "D4": "Your answer / observation",
        "C5": "On Sales, what is the address of the cell holding the product of the first record?",
        "C6": "How many cells does the range A1:G10 contain? Explain the calculation.",
        "C7": "What quantity is recorded for Liège / Pen? Change it temporarily, then undo.",
        "C8": "On Sales, apply the date format to A, euro to E and percentage to F.",
        "C9": "Turn on filters, adjust column widths and freeze the header row.",
        "C10": "In Calculations!E2, enter a formula that multiplies quantity by unit price.",
        "C11": "Copy the formula down and explain why the references change.",
        "C12": "In Calculations!F2, calculate the amount increased by the rate in I2 with an absolute reference.",
        "C13": "Save an .xlsx copy with a clear name and check the print preview.",
    },
    "Corrige": {
        "A1": "EXPLAINED SOLUTIONS — LEVEL 1",
        "A2": "Open this sheet after trying the exercises.",
        "A4": "No.", "B4": "Expected answer / result", "C4": "Explanation",
        "C5": "The first record starts on row 2; the product is in column C.",
        "B6": "70 cells", "C6": "7 columns × 10 rows = 70 cells.",
        "C7": "The Liège / Pen row holds 45 units. After undoing, the value must be back to 45.",
        "B8": "A: date; E: euro; F: percentage",
        "C8": "A format changes how a value is displayed, not the stored value. A 5% discount is stored as 0.05.",
        "B9": "Headers visible, filters on, row 1 frozen",
        "C9": "The table becomes easier to browse without changing the records.",
        "C10": "C2 holds the quantity and D2 the unit price. The formula calculates the gross amount.",
        "B11": "In E3: =C3*D3, and so on",
        "C11": "Relative references adapt to the position of the formula when it is copied.",
        "C12": "$I$2 is absolute: the reference to the rate stays fixed when the formula is copied. The 10% rate is "
               "fictional.",
        "B13": "Saved .xlsx copy and readable preview",
        "C13": "Check the name, the useful sheets, the printed columns and that no confidential data is included.",
    },
}

CSV_HEADERS = {"Date": "Date", "Agence": "Branch", "Produit": "Product", "Quantite": "Quantity",
               "Prix unitaire (€)": "Unit price (€)", "Remise (%)": "Discount (%)", "Commercial": "Sales rep"}


def build_book():
    wb = openpyxl.load_workbook(FR_BOOK)
    for ws in wb.worksheets:
        fr = ws.title
        for ref, value in TEXT.get(fr, {}).items():
            ws[ref].value = value
        if fr in ("Donnees", "Calculs"):
            for row in ws.iter_rows(min_row=2, max_row=10):
                for c in row:
                    if isinstance(c.value, str) and c.value in WORDS:
                        c.value = WORDS[c.value]
                    if c.is_date:
                        c.number_format = "yyyy-mm-dd"  # format ISO, lisible quelle que soit la région
    for ws in wb.worksheets:
        ws.title = SHEETS[ws.title]
    leftovers = []
    for ws in wb.worksheets:
        for row in ws.iter_rows():
            for c in row:
                if isinstance(c.value, str) and any(w in c.value.replace("Liège", "") for w in ("Donnees", "Calculs", "Corrige", "Stylo",
                                                                            "Cahier", "Agence", "é", "è", "à ")):
                    leftovers.append(f"{ws.title}!{c.coordinate}: {c.value[:60]}")
    if leftovers:
        sys.exit("Texte français restant dans le classeur anglais :\n" + "\n".join(leftovers))
    return wb


def build_csv():
    rows = list(csv.DictReader(FR_CSV.open(encoding="utf-8-sig", newline="")))
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow([CSV_HEADERS[h] for h in rows[0].keys()])
    for r in rows:
        d, m, y = r["Date"].split("/")
        w.writerow([f"{y}-{m}-{d}", WORDS.get(r["Agence"], r["Agence"]), WORDS.get(r["Produit"], r["Produit"]),
                    r["Quantite"], r["Prix unitaire (€)"], r["Remise (%)"], r["Commercial"]])
    return out.getvalue()


def cells(wb):
    return {ws.title: {c.coordinate: (c.value, c.number_format) for row in ws.iter_rows() for c in row
                       if c.value is not None} for ws in wb.worksheets}


def main():
    wb, text = build_book(), build_csv()
    if "--check" in sys.argv:
        problems = []
        if not EN_BOOK.is_file() or cells(openpyxl.load_workbook(EN_BOOK)) != cells(wb):
            problems.append(str(EN_BOOK.relative_to(ROOT)))
        if not EN_CSV.is_file() or EN_CSV.read_text(encoding="utf-8") != text:
            problems.append(str(EN_CSV.relative_to(ROOT)))
        if problems:
            sys.exit("Fichiers anglais à régénérer (python3 scripts/build_workbook_en.py) : " + ", ".join(problems))
        print("OK — classeur et jeu de données anglais à jour.")
        return
    wb.save(EN_BOOK)
    EN_CSV.write_text(text, encoding="utf-8")
    print("Écrit :", EN_BOOK.relative_to(ROOT), EN_CSV.relative_to(ROOT))


if __name__ == "__main__":
    main()
