#!/usr/bin/env python3
"""Structural quality checks for the Actu-Basics Excel static learning site."""
from __future__ import annotations

import csv
import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []


def fail(message: str) -> None:
    ERRORS.append(message)


class LocalReferenceParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.references: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.references.append(value.strip())


def check_catalog() -> None:
    try:
        catalog = json.loads((ROOT / "data/resources.json").read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Catalogue JSON illisible : {exc}")
        return
    items = catalog.get("items")
    if not isinstance(items, list) or not items:
        fail("Le catalogue doit contenir une liste items non vide.")
        return
    ids: set[str] = set()
    for index, item in enumerate(items):
        label = f"Ressource #{index + 1}"
        resource_id = item.get("id")
        if not resource_id or resource_id in ids:
            fail(f"{label} : identifiant absent ou dupliqué ({resource_id!r}).")
        ids.add(resource_id)
        for field in ("title", "description"):
            value = item.get(field)
            if not isinstance(value, dict) or not value.get("fr") or not value.get("en"):
                fail(f"{label} ({resource_id}) : {field} doit exister en français et en anglais.")
        if item.get("status") not in {"available", "in_preparation", "coming_soon"}:
            fail(f"{label} ({resource_id}) : statut inconnu {item.get('status')!r}.")
        path = item.get("path")
        if path and not (ROOT / path).is_file():
            fail(f"{label} ({resource_id}) : fichier absent : {path}")
        if item.get("action") == "download" and not path:
            fail(f"{label} ({resource_id}) : une ressource à télécharger doit déclarer path.")
    if len([item for item in items if item.get("type") == "lesson"]) != 7:
        fail("Le catalogue doit référencer exactement les sept leçons du Niveau 1.")


def check_practice_resources() -> None:
    try:
        catalog = json.loads((ROOT / "data/resources.json").read_text(encoding="utf-8"))
    except Exception:
        return
    for item in catalog.get("items", []):
        if item.get("type") == "practice" and item.get("status") == "available":
            href = item.get("href")
            if not href:
                fail(f"Ressource pratique disponible sans lien d'accès : {item.get('id')}")
                continue
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc:
                continue
            target = (ROOT / unquote(parsed.path)).resolve()
            if not target.is_file():
                fail(f"Page de laboratoire introuvable pour {item.get('id')} : {href}")


def check_lessons() -> None:
    pairs = [
        ("fr/F01-01-interface.md", "en/F01-01-interface.md"),
        ("fr/F01-02-structure.md", "en/F01-02-structure.md"),
        ("fr/F01-03-saisie.md", "en/F01-03-entry.md"),
        ("fr/F01-04-formats.md", "en/F01-04-formats.md"),
        ("fr/F01-05-organisation.md", "en/F01-05-organization.md"),
        ("fr/F01-06-references.md", "en/F01-06-references.md"),
        ("fr/F01-07-enregistrer.md", "en/F01-07-save-print.md"),
    ]
    base = ROOT / "courses/01-foundations"
    for fr, en in pairs:
        for relative in (fr, en):
            path = base / relative
            if not path.is_file() or not path.read_text(encoding="utf-8").strip():
                fail(f"Leçon manquante ou vide : courses/01-foundations/{relative}")


def check_html_references() -> None:
    for html_file in (ROOT / "index.html", ROOT / "parcours.html", ROOT / "fondations.html", ROOT / "bibliotheque.html", ROOT / "laboratoires.html", ROOT / "studio.html"):
        if not html_file.is_file():
            fail(f"Page HTML absente : {html_file.relative_to(ROOT)}")
            continue
        parser = LocalReferenceParser()
        parser.feed(html_file.read_text(encoding="utf-8"))
        for reference in parser.references:
            parsed = urlsplit(reference)
            if not parsed.path or parsed.scheme or parsed.netloc or parsed.path.startswith("/"):
                continue
            target = (html_file.parent / unquote(parsed.path)).resolve()
            if target.is_dir():
                target = target / "index.html"
            if not target.is_file():
                fail(f"Référence locale cassée dans {html_file.name} : {reference}")


def check_homepage_is_high_level() -> None:
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    for section_id in ('foundations', 'curriculum', 'resources', 'lessonList', 'resourceGrid'):
        if f'id="{section_id}"' in home:
            fail(f"La page d'accueil ne doit pas intégrer la section détaillée {section_id}.")
    for page in ("parcours.html", "fondations.html", "bibliotheque.html"):
        if not (ROOT / page).is_file():
            fail(f"Page de destination de navigation absente : {page}")
    for page in ("parcours.html", "fondations.html", "bibliotheque.html", "laboratoires.html", "studio.html"):
        if f'href="./{page}"' not in home:
            fail(f"La page d'accueil doit proposer un lien vers {page}.")

def check_labs_bilingual_experience() -> None:
    html = (ROOT / "laboratoires.html").read_text(encoding="utf-8")
    required_html = (
        'data-fr="ESPACE D’APPRENTISSAGE" data-en="LEARNING SPACE"',
        'data-fr="⌂　Accueil" data-en="⌂　Home"',
        'data-fr="Explorer" data-en="Explore"',
        'data-fr="2 laboratoires interactifs" data-en="2 interactive labs"',
        'data-fr-aria-label="Produit avec le chiffre d’affaires le plus élevé" data-en-aria-label="Product with the highest revenue"',
    )
    for fragment in required_html:
        if fragment not in html:
            fail(f"Traduction FR/EN manquante dans les laboratoires : {fragment}")
    script = (ROOT / "assets/labs.js").read_text(encoding="utf-8")
    for fragment in ('binder:{fr:"Classeur",en:"Binder"}', 'pen:{fr:"Stylo",en:"Pen"}', 'notebook:{fr:"Cahier",en:"Notebook"}'):
        if fragment not in script:
            fail(f"Traduction des produits du laboratoire absente : {fragment}")


def check_lab_reference_cell() -> None:
    html = ROOT / "laboratoires.html"
    if not html.is_file():
        fail("Page des laboratoires absente.")
        return
    content = html.read_text(encoding="utf-8")
    if 'id="tax-rate-cell" data-cell="F1"' not in content:
        fail("Le taux de TVA du laboratoire 01 doit être représenté dans la cellule F1.")
    for index in range(3):
        if f'id="tax-result-{index}"' not in content:
            fail(f"Cellule de résultat du laboratoire 01 absente : tax-result-{index}.")
    if 'data-field="quantity"' not in content or 'data-field="unit-price"' not in content:
        fail("Les données d'entrée du laboratoire 01 doivent être identifiables pour le calcul.")


def check_workbook_and_dataset() -> None:
    workbook = ROOT / "exercises/workbooks/Actu-Basics-Excel-Niveau1.xlsx"
    if not workbook.is_file():
        fail("Classeur du Niveau 1 absent du dépôt.")
    else:
        try:
            with ZipFile(workbook) as archive:
                bad_member = archive.testzip()
                if bad_member:
                    fail(f"Archive XLSX corrompue : {bad_member}")
                xml = ET.fromstring(archive.read("xl/workbook.xml"))
                ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
                sheets = {node.attrib.get("name") for node in xml.findall(".//m:sheet", ns)}
                expected = {"Lisez-moi", "Donnees", "Calculs", "Exercices", "Corrige"}
                if sheets != expected:
                    fail(f"Feuilles XLSX inattendues : {sorted(sheets)}")
        except Exception as exc:
            fail(f"Classeur XLSX illisible : {exc}")
    dataset = ROOT / "exercises/datasets/ventes_fictives.csv"
    try:
        with dataset.open(encoding="utf-8-sig", newline="") as stream:
            rows = list(csv.reader(stream))
        if len(rows) < 2 or not rows[0] or any(len(row) != len(rows[0]) for row in rows[1:]):
            fail("Le CSV des ventes doit avoir un en-tête et des lignes de largeur cohérente.")
    except Exception as exc:
        fail(f"Jeu de données CSV illisible : {exc}")


def main() -> int:
    check_catalog()
    check_practice_resources()
    check_lessons()
    check_html_references()
    check_homepage_is_high_level()
    if not (ROOT / "package.json").is_file() or not (ROOT / "vite.config.js").is_file():
        fail("Configuration de build d’Excel Studio absente.")
    if not (ROOT / "src/studio/main.js").is_file():
        fail("Point d’entrée JavaScript d’Excel Studio absent.")
    check_labs_bilingual_experience()
    check_lab_reference_cell()
    check_workbook_and_dataset()
    if ERRORS:
        print("ÉCHEC — contrôles structurels Actu-Basics Excel")
        for error in ERRORS:
            print(f"- {error}")
        return 1
    print("SUCCÈS — catalogue, leçons FR/EN, références HTML, CSV et classeur XLSX vérifiés.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
