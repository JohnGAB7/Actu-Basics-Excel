#!/usr/bin/env python3
"""Classeurs d'exemple du Niveau 5 (FR et EN), à ouvrir dans le vrai Excel pour les prises (captures réelles).

    python3 creer_classeurs.py   → classeurs/actu-basics-n5-contrats-fr.xlsx et -en.xlsx

Un tableau structuré nommé Contrats (Policies en anglais), huit contrats fictifs d'Actu-Basics Assurance
(entreprise fictive). Les mêmes données servent aux leçons du Niveau 5 ; verifier.py recalcule leurs totaux.
"""
import datetime as dt
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Font
from openpyxl.worksheet.table import Table, TableStyleInfo

ICI = Path(__file__).resolve().parent
CONTRATS = [  # contrat, date, région, produit, prime, sinistres
    ("P-201", dt.date(2026, 1, 15), "Nord", "Auto", 1200, 300),
    ("P-202", dt.date(2026, 1, 20), "Sud", "Santé", 2400, 1000),
    ("P-203", dt.date(2026, 1, 28), "Nord", "Habitation", 800, 0),
    ("P-204", dt.date(2026, 2, 5), "Est", "Auto", 1000, 600),
    ("P-205", dt.date(2026, 2, 12), "Sud", "Auto", 1500, 0),
    ("P-206", dt.date(2026, 2, 18), "Nord", "Santé", 2000, 900),
    ("P-207", dt.date(2026, 3, 3), "Est", "Habitation", 700, 200),
    ("P-208", dt.date(2026, 3, 10), "Nord", "Auto", 1300, 500),
]
LANGUES = {
    "fr": {"feuille": "Contrats", "table": "Contrats", "titres": ["Contrat", "Date", "Région", "Produit", "Prime", "Sinistres"],
           "trad": {}, "date": "dd/mm/yyyy", "euro": '#,##0 "€"'},
    "en": {"feuille": "Policies", "table": "Policies", "titres": ["Policy", "Date", "Region", "Product", "Premium", "Claims"],
           "trad": {"Nord": "North", "Sud": "South", "Est": "East", "Santé": "Health", "Habitation": "Home"},
           "date": "mm/dd/yyyy", "euro": '"€"#,##0'},
}


def main():
    for lg, c in LANGUES.items():
        wb = Workbook()
        ws = wb.active
        ws.title = c["feuille"]
        ws.append(c["titres"])
        for ligne in CONTRATS:
            ws.append([c["trad"].get(x, x) if isinstance(x, str) else x for x in ligne])
        n = len(CONTRATS) + 1
        for r in range(2, n + 1):
            ws.cell(r, 2).number_format = c["date"]
            ws.cell(r, 5).number_format = c["euro"]
            ws.cell(r, 6).number_format = c["euro"]
        t = Table(displayName=c["table"], ref=f"A1:F{n}")
        t.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(t)
        for col, larg in zip("ABCDEF", (11, 13, 11, 13, 11, 12)):
            ws.column_dimensions[col].width = larg
        ws["A1"].font = Font(bold=True)
        ws.sheet_view.zoomScale = 130
        wb.properties.creator = "Actu-Basics"
        wb.save(ICI / "classeurs" / f"actu-basics-n5-contrats-{lg}.xlsx")


if __name__ == "__main__":
    main()
