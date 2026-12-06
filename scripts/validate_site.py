#!/usr/bin/env python3
"""Structural quality checks for the Actu-Basics Excel static learning site."""
from __future__ import annotations

import csv
import json
import posixpath
import re
from decimal import Decimal, InvalidOperation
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
        if isinstance(path, dict):
            if not path.get("fr") or not path.get("en"):
                fail(f"{label} ({resource_id}) : un chemin par langue doit exister en français et en anglais.")
            paths = [value for value in path.values() if value]
        else:
            paths = [path] if path else []
        for one_path in paths:
            if not (ROOT / one_path).is_file():
                fail(f"{label} ({resource_id}) : fichier absent : {one_path}")
        guide_href = item.get("guide_href")
        if guide_href:
            guide_path = (ROOT / unquote(urlsplit(guide_href).path)).resolve()
            if not guide_path.is_file():
                fail(f"{label} ({resource_id}) : guide_href introuvable : {guide_href}")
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
    for html_file in (ROOT / "index.html", ROOT / "parcours.html", ROOT / "fondations.html", ROOT / "bibliotheque.html", ROOT / "laboratoires.html", ROOT / "pratique.html", ROOT / "pratique-en.html", *sorted((ROOT / "fiches").glob("fiche-*.html"))):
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
    site_script = (ROOT / "assets/site.js").read_text(encoding="utf-8")
    if "LEARNING, BUILT ON UNDERSTANDING" in home or '<span>Workbook.xlsx</span>' in home:
        fail("Des libellés anglais résiduels subsistent dans la page d'accueil française.")
    if 'data-i18n="eyebrow"' not in home or 'data-i18n="sampleWorkbook"' not in home:
        fail("Les libellés éditoriaux de l'accueil doivent être localisés.")
    if 'eyebrow:"APPRENDRE PAR LA COMPRÉHENSION"' not in site_script or 'eyebrow:"LEARNING THROUGH UNDERSTANDING"' not in site_script:
        fail("La signature éditoriale de l'accueil doit disposer de traductions FR et EN.")

    for section_id in ('foundations', 'curriculum', 'resources', 'lessonList', 'resourceGrid'):
        if f'id="{section_id}"' in home:
            fail(f"La page d'accueil ne doit pas intégrer la section détaillée {section_id}.")
    for page in ("parcours.html", "fondations.html", "bibliotheque.html", "pratique.html"):
        if not (ROOT / page).is_file():
            fail(f"Page de destination de navigation absente : {page}")
    for page in ("parcours.html", "fondations.html", "bibliotheque.html", "pratique.html"):
        if f'href="./{page}"' not in home:
            fail(f"La page d'accueil doit proposer un lien vers {page}.")
    if 'class="portal-card" href="./studio.html"' in home:
        fail("Excel Studio ne doit plus être une destination principale sur la page d'accueil.")

def check_lesson_labs() -> None:
    page = (ROOT / "fondations.html").read_text(encoding="utf-8")
    script = ROOT / "assets/lesson-labs.js"
    styles = ROOT / "assets/lesson-labs.css"
    if not script.is_file() or not styles.is_file():
        fail("Les ateliers intégrés et leurs styles doivent être présents.")
        return
    if 'href="./assets/lesson-labs.css"' not in page or 'src="./assets/lesson-labs.js"' not in page:
        fail("La page Fondations doit charger les styles et le moteur des ateliers intégrés.")
    source = script.read_text(encoding="utf-8")
    for index in range(7):
        if f"Atelier 0{index + 1}" not in source or f"Lab 0{index + 1}" not in source:
            fail(f"Atelier bilingue manquant pour la leçon {index + 1}.")
    for marker in ("window.renderLessonLab=render", "window.initLessonLab=init", "lesson-visual", "marker-end"):
        if marker not in source:
            fail(f"Le moteur des ateliers doit fournir le rendu visuel et interactif : {marker}")
    site_script = (ROOT / "assets/site.js").read_text(encoding="utf-8")
    if "window.renderLessonLab(index,lang)" not in site_script or "window.initLessonLab(index,lang)" not in site_script:
        fail("Le lecteur de leçons doit intégrer l'atelier correspondant après le cours.")
    if 'data-i18n="pathKicker"' not in (ROOT / "parcours.html").read_text(encoding="utf-8"):
        fail("Le libellé Learning Path doit être localisé sur la page Parcours.")
    if 'pathKicker:"MON PARCOURS D’APPRENTISSAGE"' not in site_script or 'pathKicker:"LEARNING PATH"' not in site_script:
        fail("Le libellé du parcours doit disposer de traductions FR et EN.")



def check_workbook_practice_guide() -> None:
    workbooks = {"fr": "./exercises/workbooks/Actu-Basics-Excel-Niveau1.xlsx",
                 "en": "./exercises/workbooks/Actu-Basics-Excel-Level1.xlsx"}
    for page_name, language in (("pratique.html", "fr"), ("pratique-en.html", "en")):
        workbook = workbooks[language]
        page = ROOT / page_name
        if not page.is_file():
            fail(f"Guide de pratique Excel {language.upper()} absent.")
            continue
        content = page.read_text(encoding="utf-8")
        if f'<html lang="{language}">' not in content:
            fail(f"Guide de pratique Excel : attribut lang incorrect ({page_name}).")
        if f'href="{workbook}" download' not in content:
            fail(f"Guide de pratique Excel : téléchargement XLSX absent ({page_name}).")
        if "onedrive.live.com" not in content:
            fail(f"Guide de pratique Excel : accès OneDrive absent ({page_name}).")
        if 'data-i18n="practiceWeb' not in content or 'data-i18n="practiceDesktop' not in content:
            fail(f"Guide de pratique Excel : étapes Web et Desktop absentes ({page_name}).")
    catalog = json.loads((ROOT / "data/resources.json").read_text(encoding="utf-8"))
    workbook_item = next((item for item in catalog.get("items", []) if item.get("id") == "workbook-level1"), None)
    if not workbook_item or workbook_item.get("guide_href") != "./pratique.html":
        fail("La bibliothèque doit relier le classeur du Niveau 1 à son guide d'ouverture.")
    site = (ROOT / "assets/site.js").read_text(encoding="utf-8")
    if "workbookPracticeCallout()" not in site or "Actu-Basics-Excel-Niveau1.xlsx" not in site:
        fail("Chaque leçon doit proposer un accès au classeur réel du Niveau 1.")
    if 'href="./pratique.html"' not in (ROOT / "index.html").read_text(encoding="utf-8"):
        fail("La page d'accueil doit diriger vers le guide de pratique Excel.")
    pages_workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
    for page_name in ("pratique.html", "pratique-en.html"):
        if page_name not in pages_workflow:
            fail(f"Le workflow GitHub Pages doit publier {page_name}.")


def check_lesson_assessments_and_sheets() -> None:
    assessment_path = ROOT / "data/assessments.json"
    if not assessment_path.is_file():
        fail("Le référentiel des évaluations du Niveau 1 est absent.")
        return
    try:
        bank = json.loads(assessment_path.read_text(encoding="utf-8"))
    except Exception as exc:
        fail(f"Référentiel des évaluations illisible : {exc}")
        return
    if bank.get("passingScore") != 8 or bank.get("pointsPerQuestion") != 1:
        fail("Les évaluations doivent être notées sur 10 avec un seuil de réussite de 8/10.")
    lessons = bank.get("lessons", [])
    if len(lessons) != 7:
        fail("Le Niveau 1 doit contenir exactement sept évaluations.")
    for index, questions in enumerate(lessons, start=1):
        if len(questions) != 10:
            fail(f"Leçon {index} : dix questions sont attendues (1 point chacune).")
        for question in questions:
            if not question.get("question", {}).get("fr") or not question.get("question", {}).get("en"):
                fail(f"Leçon {index} : question non bilingue.")
            if len(question.get("options", {}).get("fr", [])) != 3 or len(question.get("options", {}).get("en", [])) != 3:
                fail(f"Leçon {index} : chaque question doit proposer trois choix FR/EN.")
            if question.get("answer") not in (0, 1, 2):
                fail(f"Leçon {index} : indice de réponse invalide.")
            if not question.get("explanation", {}).get("fr") or not question.get("explanation", {}).get("en"):
                fail(f"Leçon {index} : explication de correction non bilingue.")
            if not question.get("id"):
                fail(f"Leçon {index} : identifiant de question absent.")
    question_ids = [question.get("id") for questions in lessons for question in questions]
    if len(question_ids) != len(set(question_ids)):
        fail("Les identifiants des questions doivent être uniques.")
    if sum(len(questions) for questions in lessons) != 70:
        fail("Le Niveau 1 doit contenir 70 questions de compréhension.")
    assessment_js = ROOT / "assets/lesson-assessment.js"
    assessment_css = ROOT / "assets/lesson-assessment.css"
    foundations = (ROOT / "fondations.html").read_text(encoding="utf-8")
    site = (ROOT / "assets/site.js").read_text(encoding="utf-8")
    if not assessment_js.is_file() or not assessment_css.is_file():
        fail("Le moteur ou les styles des évaluations sont absents.")
    if 'src="./assets/lesson-assessment.js"' not in foundations or 'href="./assets/lesson-assessment.css"' not in foundations:
        fail("La page Fondations doit charger le moteur et les styles des évaluations.")
    for token in ("window.renderLessonAssessment", "window.initLessonAssessment", "window.lessonAssessmentIsPassed", "ab-assessment-passed"):
        if token not in assessment_js.read_text(encoding="utf-8"):
            fail(f"Le moteur d’évaluation doit exposer : {token}")
    if "window.lessonAssessmentIsPassed(index-1)" not in site or "window.renderLessonAssessment(index,lang)" not in site:
        fail("Le lecteur doit intégrer l’évaluation et bloquer l’accès à la leçon suivante.")
    assessment_source = assessment_js.read_text(encoding="utf-8")
    if "data.pointsPerQuestion" not in assessment_source or "data.passingScore" not in assessment_source:
        fail("Le calcul du score doit utiliser le barème et le seuil du référentiel.")
    if "ab-excel-assessment-v2" not in assessment_source:
        fail("Le changement de barème doit réinitialiser les anciennes validations locales.")
    if "cinq questions" in assessment_source.lower() or "five questions" in assessment_source.lower():
        fail("Le message de validation doit annoncer les dix questions.")
    for index in range(1, 8):
        fr_sheet = ROOT / f"fiches/fiche-{index:02d}.html"
        en_sheet = ROOT / f"fiches/fiche-{index:02d}-en.html"
        for sheet, language in ((fr_sheet, "fr"), (en_sheet, "en")):
            if not sheet.is_file():
                fail(f"Fiche pédagogique {language.upper()} absente : {sheet.relative_to(ROOT)}")
                continue
            content = sheet.read_text(encoding="utf-8")
            if f'<html lang="{language}">' not in content:
                fail(f"Fiche {index} : attribut lang incorrect pour la version {language}.")
            if "data-language" in content or "study-sheets.js" in content or "data-fr=" in content or "data-en=" in content:
                fail(f"Fiche {index} ({language}) : le contenu doit être une version statique dédiée, sans bascule de traduction.")
            if "ui-crosswalk" not in content:
                fail(f"Fiche {index} ({language}) : équivalences des commandes Excel FR/EN absentes.")
            check_sheet_images(index, language, content)
            if "github.com" in content.lower() or "github.io" in content.lower():
                fail(f"Fiche {index} ({language}) : aucun lien GitHub ne doit être présenté à l’apprenant.")
            practice = "../pratique-en.html" if language == "en" else "../pratique.html"
            if practice not in content:
                fail(f"Fiche {index} ({language}) : lien vers le guide de pratique dans Excel absent ({practice}).")
            if "full-tab-display-in-excel.png" in content:
                fail(f"Fiche {index} ({language}) : l'ancienne capture générique répétée doit être remplacée.")
        legacy = (ROOT / f"fiches/fiche-{index:02d}.html").read_text(encoding="utf-8")
        if 'lang="fr"' not in legacy:
            fail(f"Fiche {index} : la version française historique doit rester accessible.")
    for path in sorted((ROOT / "courses/01-foundations/fr").glob("*.md")):
        lesson = path.read_text(encoding="utf-8").lower()
        if "english summary" in lesson:
            fail(f"Un résumé anglais subsiste dans la leçon française : {path.name}")
        if not re.search(r"^##\s+(?:\d+\.\s*)?en bref\b", lesson, re.IGNORECASE | re.MULTILINE):
            fail(f"Résumé français « En bref » absent : {path.name}")
    for path in sorted((ROOT / "courses/01-foundations/en").glob("*.md")):
        lesson = path.read_text(encoding="utf-8").lower()
        if "french summary" in lesson:
            fail(f"Un résumé français subsiste dans la leçon anglaise : {path.name}")
        if not re.search(r"^##\s+(?:\d+\.\s*)?in brief\b", lesson, re.IGNORECASE | re.MULTILINE):
            fail(f"English summary « In brief » missing: {path.name}")


AUTHENTIC_CAPTURE = re.compile(r"^\.\./assets/(?:01-interface-(fr|en)\.webp|screenshots/excel-(fr|en)/[a-z0-9-]+\.(?:png|webp))$")
MS_PERMISSION = "Used with permission from Microsoft."


def image_size(path: Path) -> tuple[int, int] | None:
    """Dimensions d'une image PNG ou WebP sans dépendance externe."""
    data = path.read_bytes()[:64]
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        chunk = data[12:16]
        if chunk == b"VP8X":
            return 1 + int.from_bytes(data[24:27], "little"), 1 + int.from_bytes(data[27:30], "little")
        if chunk == b"VP8 ":
            return int.from_bytes(data[26:28], "little") & 0x3FFF, int.from_bytes(data[28:30], "little") & 0x3FFF
        if chunk == b"VP8L":
            bits = int.from_bytes(data[21:25], "little")
            return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    return None


def glossary_pairs(content: str) -> list[tuple[str, str]]:
    table = re.search(r'<table class="term-table">(.*?)</table>', content, re.S)
    if not table:
        return []
    return re.findall(r"<tr><th>(.*?)</th><td>(.*?)</td></tr>", table.group(1))


def check_sheet_images(index: int, language: str, content: str) -> None:
    """Captures réelles annotées (calque) ou schémas pédagogiques localisés."""
    image_tags = re.findall(r"<img\b[^>]*>", content)
    if not image_tags:
        fail(f"Fiche {index} ({language}) : aucun visuel.")
    for image_tag in image_tags:
        match = re.search(r'\bsrc="([^"]+)"', image_tag)
        if not match:
            fail(f"Fiche {index} ({language}) : source de visuel absente.")
            continue
        image_path = match.group(1)
        if re.search(r'\balt="[^"]{20,}"', image_tag) is None:
            fail(f"Fiche {index} ({language}) : texte alternatif descriptif obligatoire ({image_path}).")
        if "https://" in image_path or "fr-fr" in image_path.lower():
            fail(f"Fiche {index} ({language}) : aucune image externe ne doit être utilisée ({image_path}).")
            continue
        asset = (ROOT / "fiches" / image_path).resolve()
        if not asset.is_file():
            fail(f"Fiche {index} ({language}) : visuel introuvable ({image_path}).")
            continue
        brand_logo = "../assets/brand/logo-light-en.webp" if language == "en" else "../assets/brand/logo-light.webp"
        if image_path.startswith("../assets/brand/"):
            if image_path != brand_logo:
                fail(f"Fiche {index} ({language}) : logo de la mauvaise langue ou variante ({image_path}).")
            continue
        capture = AUTHENTIC_CAPTURE.match(image_path)
        if capture:
            if (capture.group(1) or capture.group(2)) != language:
                fail(f"Fiche {index} ({language}) : capture Excel d'une autre langue ({image_path}).")
            if image_size(asset) is None:
                fail(f"Fiche {index} ({language}) : capture illisible ({image_path}).")
            continue
        fail(f"Fiche {index} ({language}) : seules les vraies captures d'Excel (et le logo) sont admises, pas de schéma reconstitué ({image_path}).")
    for figure in re.findall(r'<figure class="annotated-shot".*?</figure>', content, re.S):
        if MS_PERMISSION not in figure:
            fail(f"Fiche {index} ({language}) : mention « {MS_PERMISSION} » absente d'une capture.")
        pins = len(re.findall(r'class="shot-pin', figure))
        items = len(re.findall(r"<li>", figure))
        if pins == 0 or pins != items:
            fail(f"Fiche {index} ({language}) : {pins} repère(s) pour {items} légende(s).")
        if not AUTHENTIC_CAPTURE.match(re.search(r'<img\b[^>]*\bsrc="([^"]+)"', figure).group(1)):
            fail(f"Fiche {index} ({language}) : une figure annotée doit contenir une capture Excel réelle.")


def check_annotated_shots() -> None:
    spec_path = ROOT / "data/study-sheet-shots.json"
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    for shot_id, shot in spec.items():
        if shot_id.startswith("_"):
            continue
        asset = (ROOT / "fiches" / shot["src"]).resolve()
        size = image_size(asset) if asset.is_file() else None
        if size != tuple(shot["size"]):
            fail(f"Capture {shot_id} : dimensions {size} différentes de celles des annotations {shot['size']}.")
            continue
        width, height = size
        numbers = [mark["n"] for mark in shot["marks"]]
        if numbers != list(range(1, len(numbers) + 1)):
            fail(f"Capture {shot_id} : repères non numérotés dans l'ordre ({numbers}).")
        for mark in shot["marks"]:
            x, y, w, h = mark["box"]
            px, py = mark["pin"]
            if x < 0 or y < 0 or w <= 0 or h <= 0 or x + w > width or y + h > height:
                fail(f"Capture {shot_id} : encadré {mark['n']} hors de l'image.")
            if not (0 <= px <= width and 0 <= py <= height):
                fail(f"Capture {shot_id} : repère {mark['n']} hors de l'image.")
            if x < px < x + w and y < py < y + h:
                fail(f"Capture {shot_id} : le repère {mark['n']} masque sa propre cible.")


def check_glossary_mirrors() -> None:
    for index in range(1, 8):
        fr = glossary_pairs((ROOT / f"fiches/fiche-{index:02d}.html").read_text(encoding="utf-8"))
        en = glossary_pairs((ROOT / f"fiches/fiche-{index:02d}-en.html").read_text(encoding="utf-8"))
        if not fr or [(b, a) for a, b in fr] != en:
            fail(f"Fiche {index} : le glossaire anglais doit reprendre les paires françaises dans l'ordre anglais → français.")


def check_no_github_learner_links() -> None:
    files = (
        "index.html", "parcours.html", "fondations.html", "bibliotheque.html",
        "laboratoires.html", "pratique.html", "pratique-en.html", "assets/site.js", "assets/lesson-labs.js", "data/resources.json",
    )
    for relative in files:
        content = (ROOT / relative).read_text(encoding="utf-8").lower()
        if "github.com" in content or "githubusercontent.com" in content:
            fail(f"Un lien ou une URL GitHub reste exposé dans l'interface apprenant : {relative}")
    home = (ROOT / "index.html").read_text(encoding="utf-8")
    if 'href="./laboratoires.html"' in home:
        fail("La page d'accueil ne doit plus proposer un onglet autonome de laboratoires.")
    for page in ("index.html", "parcours.html", "fondations.html", "bibliotheque.html"):
        content = (ROOT / page).read_text(encoding="utf-8")
        if 'href="./laboratoires.html"' in content:
            fail(f"La navigation de {page} ne doit plus présenter un onglet Laboratoires.")


def check_lesson_videos() -> None:
    """Chaque leçon du Niveau 1 a sa vidéo FR et EN, ses sous-titres et son poster, et le lecteur est chargé."""
    script = ROOT / "assets/lesson-video.js"
    if not script.is_file():
        fail("Lecteur vidéo des leçons absent (assets/lesson-video.js).")
        return
    for page in ("fondations.html", "fondations-en.html"):
        if "./assets/lesson-video.js" not in (ROOT / page).read_text(encoding="utf-8"):
            fail(f"{page} : le lecteur vidéo des leçons n'est pas chargé.")
    if "renderLessonVideo" not in (ROOT / "assets/site.js").read_text(encoding="utf-8"):
        fail("assets/site.js : la vidéo n'est pas insérée en tête des leçons.")
    for index in range(1, 8):
        for language in ("fr", "en"):
            base = ROOT / f"videos/niveau-1/actu-basics-f01-{index:02d}-{language}-v01"
            for suffix in (".mp4", ".vtt", ".jpg"):
                media = base.with_suffix(suffix)
                if not media.is_file() or media.stat().st_size == 0:
                    fail(f"Vidéo F01-{index:02d} {language.upper()} : fichier absent ou vide ({media.relative_to(ROOT)}).")
            vtt = base.with_suffix(".vtt")
            if vtt.is_file():
                text = vtt.read_text(encoding="utf-8")
                if not text.startswith("WEBVTT") or "-->" not in text:
                    fail(f"Sous-titres F01-{index:02d} {language.upper()} : fichier VTT invalide.")


def check_workbook_and_dataset() -> None:
    workbook = ROOT / "exercises/workbooks/Actu-Basics-Excel-Niveau1.xlsx"
    workbook_cells: dict[str, dict[str, tuple[str, str]]] = {}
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
                rel_ns = {"r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships"}
                package_rel_ns = {"p": "http://schemas.openxmlformats.org/package/2006/relationships"}
                sheet_nodes = xml.findall(".//m:sheet", ns)
                sheets = {node.attrib.get("name") for node in sheet_nodes}
                expected = {"Lisez-moi", "Donnees", "Calculs", "Exercices", "Corrige"}
                if sheets != expected:
                    fail(f"Feuilles XLSX inattendues : {sorted(sheets)}")
                relationships = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
                targets = {
                    node.attrib["Id"]: node.attrib["Target"]
                    for node in relationships.findall("p:Relationship", package_rel_ns)
                }
                for sheet in sheet_nodes:
                    if sheet.attrib.get("name") != "Calculs":
                        continue
                    relation_id = sheet.attrib.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
                    target = targets.get(relation_id or "")
                    if not target:
                        fail("Feuille Calculs : relation XML introuvable.")
                        break
                    sheet_path = target.lstrip("/") if target.startswith("/") else posixpath.normpath(posixpath.join("xl", target))
                    sheet_xml = ET.fromstring(archive.read(sheet_path))
                    workbook_cells["Calculs"] = {}
                    for cell in sheet_xml.findall(".//m:c", ns):
                        address = cell.attrib.get("r")
                        if not address:
                            continue
                        formula_node = cell.find("m:f", ns)
                        value_node = cell.find("m:v", ns)
                        formula = (formula_node.text or "") if formula_node is not None else ""
                        value = (value_node.text or "") if value_node is not None else ""
                        workbook_cells["Calculs"][address] = (formula, value)
                    break
        except Exception as exc:
            fail(f"Classeur XLSX illisible : {exc}")

    calculations = workbook_cells.get("Calculs", {})
    if not calculations:
        fail("Feuille Calculs : cellules de référence introuvables dans le classeur.")
    else:
        for address in ("E2", "F2"):
            formula, value = calculations.get(address, ("", ""))
            if formula or value:
                fail(f"Feuille Calculs : {address} doit rester vide dans le fichier d'exercice pour que l'apprenant saisisse la formule.")

        for address, expected_value in (("C2", Decimal("12")), ("D2", Decimal("4.9")), ("I2", Decimal("0.1"))):
            raw_value = calculations.get(address, ("", ""))[1]
            try:
                actual_value = Decimal(raw_value)
            except (InvalidOperation, TypeError):
                fail(f"Feuille Calculs : valeur de référence {address} absente ou non numérique.")
                continue
            if actual_value != expected_value:
                fail(f"Feuille Calculs : valeur {address} inattendue ({actual_value} ; attendu {expected_value}).")

    dataset = ROOT / "exercises/datasets/ventes_fictives.csv"
    try:
        with dataset.open(encoding="utf-8-sig", newline="") as stream:
            records = list(csv.DictReader(stream))
        if len(records) != 9:
            fail(f"Le jeu de données doit contenir exactement 9 observations (actuellement {len(records)}).")
        required = {"Date", "Agence", "Produit", "Quantite", "Prix unitaire (€)", "Remise (%)", "Commercial"}
        if not records or not required.issubset(records[0]):
            fail("Les colonnes du jeu de données ne correspondent pas au brief du projet de Niveau 1.")
            return
        expected_checks = [
            (Decimal("58.80"), Decimal("55.86")),
            (Decimal("54.00"), Decimal("54.00")),
            (Decimal("77.00"), Decimal("69.30")),
        ]
        for index, (expected_gross, expected_net) in enumerate(expected_checks):
            row = records[index]
            quantity = Decimal(row["Quantite"])
            unit_price = Decimal(row["Prix unitaire (€)"])
            discount = Decimal(row["Remise (%)"].replace("%", "").replace(",", ".")) / Decimal("100")
            gross = (quantity * unit_price).quantize(Decimal("0.01"))
            net = (gross * (Decimal("1") - discount)).quantize(Decimal("0.01"))
            if (gross, net) != (expected_gross, expected_net):
                fail(f"Jeu de données : montants de contrôle incorrects à la ligne {index + 2} ({gross} / {net}).")
        project = (ROOT / "projects/level-1-sales-tracking/README.md").read_text(encoding="utf-8")
        for amount in ("58,80 €", "55,86 €", "54,00 €", "77,00 €", "69,30 €"):
            if amount not in project:
                fail(f"Brief du projet de Niveau 1 : montant de contrôle absent ({amount}).")
        expected_formula_docs = (
            ROOT / "courses/01-foundations/fr/F01-06-references.md",
            ROOT / "courses/01-foundations/en/F01-06-references.md",
            ROOT / "exercises/solutions/Niveau1-Corrige.md",
        )
        for document in expected_formula_docs:
            content = document.read_text(encoding="utf-8")
            for formula in ("=C2*D2", "=E2*(1+$I$2)"):
                if formula not in content:
                    fail(f"{document.relative_to(ROOT)} : formule attendue absente ({formula}).")
    except Exception as exc:
        fail(f"Jeu de données ou contrôles du projet illisibles : {exc}")


def check_studio_retired() -> None:
    """Excel Studio est retiré : ses anciennes adresses redirigent vers le guide de pratique."""
    for page, target in (("studio.html", "./pratique.html"), ("studio-en.html", "./pratique-en.html")):
        path = ROOT / page
        if not path.is_file():
            fail(f"Redirection absente : {page} doit rester publiée pour ne casser aucun lien.")
            continue
        content = path.read_text(encoding="utf-8")
        if f'url={target}' not in content or f'href="{target}"' not in content:
            fail(f"{page} doit rediriger vers {target}.")
        if "univer" in content.lower() or "src/studio" in content:
            fail(f"{page} ne doit plus charger Excel Studio.")
    for page in ("index.html", "index-en.html", "parcours.html", "parcours-en.html", "fondations.html", "fondations-en.html",
                 "bibliotheque.html", "bibliotheque-en.html", "laboratoires.html", "laboratoires-en.html", "pratique.html", "pratique-en.html"):
        if "studio.html" in (ROOT / page).read_text(encoding="utf-8"):
            fail(f"{page} ne doit plus mener à Excel Studio.")
    if "studio.html" in (ROOT / "data/resources.json").read_text(encoding="utf-8"):
        fail("La bibliothèque ne doit plus proposer Excel Studio.")


def main() -> int:
    check_catalog()
    check_practice_resources()
    check_lessons()
    check_html_references()
    check_homepage_is_high_level()
    check_studio_retired()
    check_lesson_labs()
    check_workbook_practice_guide()
    check_lesson_assessments_and_sheets()
    check_lesson_videos()
    check_annotated_shots()
    check_glossary_mirrors()
    check_no_github_learner_links()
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
