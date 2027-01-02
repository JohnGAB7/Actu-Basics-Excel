#!/usr/bin/env python3
"""Génère les pages de niveau du site (Niveau 2, Niveau 3…) à partir des cours vidéo.

Chaque page reprend, pour chaque leçon, la définition et « À retenir » tels qu'ils sont dits
dans la vidéo (fichiers video-production/level-N/…/lecon-K-{fr,en}.yaml), si bien que le site
et les vidéos disent exactement la même chose.
Règles du site (DEC-098) : seule la vidéo longue est intégrée ; les Shorts ne sont qu'un lien,
dans la zone « Format court ».

Usage : python3 scripts/build_level_pages.py   (réécrit les pages des Niveaux 2 à 9 et leurs fiches résumés,
        fiches/niveau-0N.html et fiches/niveau-0N-en.html)
Pour un nouveau niveau : ajouter une entrée à NIVEAUX, puis relancer.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://johngab7.github.io/Actu-Basics-Excel/"
CHAINE = "https://www.youtube.com/@actu_basics_excel"

NIVEAUX = [
    {
        "page": "formules",
        "numero": 2,
        "dossier": "video-production/level-2/N2-formules-essentielles",
        "nom": {"fr": "Formules essentielles", "en": "Essential formulas"},
        "titre": {"fr": "Calculer, compter et décider avec des formules",
                  "en": "Calculate, count and decide with formulas"},
        "intro": {"fr": "Six compétences pour écrire des formules justes : l’ordre des calculs, les fonctions de synthèse, "
                        "le comptage, les décisions avec SI, les références absolues et la lecture des erreurs.",
                  "en": "Six skills to write correct formulas: the order of calculation, summary functions, counting, "
                        "decisions with IF, absolute references and reading error values."},
        "lecons": {"fr": ["Opérateurs et priorité des calculs", "SOMME, MOYENNE, MIN et MAX", "NB et NBVAL",
                          "SI, ET et OU", "Références absolues et recopie", "Les erreurs courantes"],
                   "en": ["Operators and order of calculation", "SUM, AVERAGE, MIN and MAX", "COUNT and COUNTA",
                          "IF, AND and OR", "Absolute references and copying", "Common errors"]},
        # Lien YouTube de la vidéo longue, à remplir dès que JG le donne (registre des publications).
        "video": {"fr": "ySTglmykN1U", "en": "YmDhKRgsnAQ"},   # en ligne depuis le 26/12/2026 (parcours Excel d'Actu-Basics)
        "sortie": {"fr": "Sortie prévue le 22 décembre 2026 sur la chaîne Actu-Basics Excel.",
                   "en": "Coming on 22 December 2026 on the Actu-Basics Excel channel."},
    },
    {
        "page": "analyse",
        "numero": 3,
        "dossier": "video-production/level-3/N3-analyse-donnees",
        "nom": {"fr": "Analyse de données", "en": "Data analysis"},
        "titre": {"fr": "Organiser, contrôler et montrer ses données",
                  "en": "Organise, check and show your data"},
        "intro": {"fr": "Six compétences pour exploiter un tableau : trier et filtrer, les tableaux structurés, "
                        "la mise en forme conditionnelle, la validation des données, le bon graphique et le nettoyage.",
                  "en": "Six skills to make the most of a table: sorting and filtering, structured tables, "
                        "conditional formatting, data validation, the right chart and data cleaning."},
        "lecons": {"fr": ["Trier et filtrer", "Les tableaux structurés", "La mise en forme conditionnelle",
                          "La validation des données", "Choisir le bon graphique", "Nettoyer et contrôler les données"],
                   "en": ["Sorting and filtering", "Structured tables", "Conditional formatting",
                          "Data validation", "Choosing the right chart", "Cleaning and checking data"]},
        "video": {"fr": "478RLaUE2kk", "en": "6FcXKMVb9e8"},   # en ligne depuis le 30/12/2026 (parcours Excel d'Actu-Basics)
        "sortie": {"fr": "Sortie prévue le mercredi 30 décembre 2026 sur la chaîne Actu-Basics Excel.",
                   "en": "Coming on Wednesday 30 December 2026 on the Actu-Basics Excel channel."},
    },
    {
        "page": "fonctions",
        "numero": 4,
        "dossier": "video-production/level-4/N4-fonctions-avancees",
        "nom": {"fr": "Fonctions avancées", "en": "Advanced functions"},
        "titre": {"fr": "Rapprocher des tables, compter sous conditions, maîtriser textes et dates",
                  "en": "Match tables, count with conditions, master text and dates"},
        "intro": {"fr": "Six compétences pour aller plus loin : RECHERCHEX, INDEX et EQUIV, SOMME.SI.ENS et NB.SI.ENS, "
                        "les fonctions de texte, les fonctions de dates et les fonctions dynamiques FILTRE, TRIER et UNIQUE.",
                  "en": "Six skills to go further: XLOOKUP, INDEX and MATCH, SUMIFS and COUNTIFS, text functions, "
                        "date functions and the dynamic functions FILTER, SORT and UNIQUE."},
        "lecons": {"fr": ["RECHERCHEX", "INDEX et EQUIV", "SOMME.SI.ENS et NB.SI.ENS", "Les fonctions de texte",
                          "Les fonctions de dates", "FILTRE, TRIER et UNIQUE"],
                   "en": ["XLOOKUP", "INDEX and MATCH", "SUMIFS and COUNTIFS", "Text functions", "Date functions",
                          "FILTER, SORT and UNIQUE"]},
        "video": {"fr": "GMWNs00ohDY", "en": "binSlyionJM"},   # en ligne depuis le 02/01/2027 (parcours Excel d'Actu-Basics)
        "sortie": {"fr": "Sortie prévue le samedi 2 janvier 2027 sur la chaîne Actu-Basics Excel.",
                   "en": "Coming on Saturday 2 January 2027 on the Actu-Basics Excel channel."},
    },    {
        "page": "tableaux-croises",
        "numero": 5,
        "dossier": "video-production/level-5/N5-tableaux-croises",
        "nom": {"fr": "Tableaux croisés dynamiques", "en": "PivotTables"},
        "titre": {"fr": "Résumer des milliers de lignes en quelques clics", "en": "Summarize thousands of rows in a few clicks"},
        "intro": {"fr": "Six compétences pour analyser un tableau : créer un tableau croisé dynamique, regrouper et afficher autrement, les champs calculés, les segments et chronologies, le graphique croisé dynamique, actualiser et lire le résultat.",
                  "en": "Six skills to analyse a table: create a PivotTable, group and show values differently, calculated fields, slicers and timelines, the PivotChart, refresh and read the result."},
        "lecons": {"fr": ['Créer un tableau croisé dynamique', 'Regrouper et afficher autrement', 'Les champs calculés', 'Segments et chronologies', 'Le graphique croisé dynamique', 'Actualiser et lire le tableau'],
                   "en": ['Create a PivotTable', 'Group and show values differently', 'Calculated fields', 'Slicers and timelines', 'The PivotChart', 'Refresh and read the table']},
        "video": {"fr": None, "en": None},
        "sortie": {"fr": "Sortie prévue le mardi 5 janvier 2027 sur la chaîne Actu-Basics Excel.",
                   "en": "Coming on Tuesday 5 January 2027 on the Actu-Basics Excel channel."},
        "classeur": None,
    },
    {
        "page": "power-query",
        "numero": 6,
        "dossier": "video-production/level-6/N6-power-query",
        "nom": {"fr": "Power Query", "en": "Power Query"},
        "titre": {"fr": "Importer, nettoyer et combiner les données sans les retaper", "en": "Import, clean and combine data without retyping it"},
        "intro": {"fr": "Six compétences pour préparer les données : importer avec Power Query, nettoyer, dépivoter et pivoter, fusionner des requêtes, ajouter et combiner un dossier, colonnes conditionnelles et paramètres.",
                  "en": "Six skills to prepare data: import with Power Query, clean, unpivot and pivot, merge queries, append and combine a folder, conditional columns and parameters."},
        "lecons": {"fr": ['Importer avec Power Query', 'Nettoyer les données', 'Dépivoter et pivoter', 'Fusionner des requêtes', 'Ajouter et combiner un dossier', 'Colonnes conditionnelles et paramètres'],
                   "en": ['Import with Power Query', 'Clean the data', 'Unpivot and pivot', 'Merge queries', 'Append and combine a folder', 'Conditional columns and parameters']},
        "video": {"fr": None, "en": None},
        "sortie": {"fr": "Sortie prévue le vendredi 8 janvier 2027 sur la chaîne Actu-Basics Excel.",
                   "en": "Coming on Friday 8 January 2027 on the Actu-Basics Excel channel."},
        "classeur": None,
    },
    {
        "page": "macros",
        "numero": 7,
        "dossier": "video-production/level-7/N7-macros",
        "nom": {"fr": "Les macros", "en": "Macros"},
        "titre": {"fr": "Automatiser les tâches répétitives avec les macros et VBA", "en": "Automate repetitive tasks with macros and VBA"},
        "intro": {"fr": "Six compétences pour automatiser : enregistrer une macro, les références relatives, lire le code dans l’éditeur, modifier le code, boucles et conditions, bouton et sécurité.",
                  "en": "Six skills to automate: record a macro, relative references, read the code in the editor, edit the code, loops and conditions, button and security."},
        "lecons": {"fr": ['Enregistrer une macro', 'Les références relatives', "Lire le code dans l'éditeur", 'Modifier le code', 'Boucles et conditions', 'Bouton et sécurité'],
                   "en": ['Record a macro', 'Relative references', 'Read the code in the editor', 'Edit the code', 'Loops and conditions', 'Button and security']},
        "video": {"fr": None, "en": None},
        "sortie": {"fr": "Sortie prévue le lundi 11 janvier 2027 sur la chaîne Actu-Basics Excel.",
                   "en": "Coming on Monday 11 January 2027 on the Actu-Basics Excel channel."},
        "classeur": {'fr': ['contrats-niveau-7.xlsx', 'macros-niveau-7.bas'], 'en': ['policies-level-7.xlsx', 'macros-level-7.bas']},
    },
    {
        "page": "formules-modernes",
        "numero": 8,
        "dossier": "video-production/level-8/N8-formules-modernes",
        "nom": {"fr": "Les formules modernes", "en": "Modern formulas"},
        "titre": {"fr": "Des formules plus claires, plus courtes et réutilisables", "en": "Clearer, shorter and reusable formulas"},
        "intro": {"fr": "Six compétences pour écrire des formules modernes : SI.CONDITIONS et SI.MULTIPLE, SIERREUR et SI.NON.DISP, LET, les matrices dynamiques avancées, SOMMEPROD et LAMBDA.",
                  "en": "Six skills to write modern formulas: IFS and SWITCH, IFERROR and IFNA, LET, advanced dynamic arrays, SUMPRODUCT and LAMBDA."},
        "lecons": {"fr": ['SI.CONDITIONS et SI.MULTIPLE', 'SIERREUR et SI.NON.DISP', 'LET', 'Matrices dynamiques avancées', 'SOMMEPROD', 'LAMBDA'],
                   "en": ['IFS and SWITCH', 'IFERROR and IFNA', 'LET', 'Advanced dynamic arrays', 'SUMPRODUCT', 'LAMBDA']},
        "video": {"fr": None, "en": None},
        "sortie": {"fr": "Sortie prévue le jeudi 14 janvier 2027 sur la chaîne Actu-Basics Excel.",
                   "en": "Coming on Thursday 14 January 2027 on the Actu-Basics Excel channel."},
        "classeur": {'fr': ['formules-modernes-niveau-8.xlsx'], 'en': ['modern-formulas-level-8.xlsx']},
    },
    {
        "page": "simulation",
        "numero": 9,
        "dossier": "video-production/level-9/N9-simulation-finance",
        "nom": {"fr": "Simulation et calculs financiers", "en": "Simulation and financial calculations"},
        "titre": {"fr": "Emprunter, investir, simuler et optimiser", "en": "Borrow, invest, simulate and optimize"},
        "intro": {"fr": "Six compétences pour décider avec Excel : VA, VC, VPM et TAUX, VAN, TRI et amortissement, la valeur cible et le calcul itératif, les tables de données et scénarios, le Solveur, ALEA et la simulation de Monte-Carlo.",
                  "en": "Six skills to decide with Excel: PV, FV, PMT and RATE, NPV, IRR and amortization, Goal Seek and iterative calculation, data tables and scenarios, Solver, RAND and Monte Carlo simulation."},
        "lecons": {"fr": ['VA, VC, VPM et TAUX', 'VAN, TRI et amortissement', 'La valeur cible', 'Tables de données et scénarios', 'Le Solveur', 'ALEA et Monte-Carlo'],
                   "en": ['PV, FV, PMT and RATE', 'NPV, IRR and amortization', 'Goal Seek', 'Data tables and scenarios', 'Solver', 'RAND and Monte Carlo']},
        "video": {"fr": None, "en": None},
        "sortie": {"fr": "Vidéo en production : elle rejoindra la chaîne Actu-Basics Excel après le Niveau 8.",
                   "en": "Video in production: it will join the Actu-Basics Excel channel after Level 8."},
        "classeur": {'fr': ['simulation-finance-niveau-9.xlsx'], 'en': ['simulation-finance-level-9.xlsx']},
    },
]

SUIVANT = {
    2: {"fr": ("Niveau 03 · Analyse de données", "./analyse.html"), "en": ("Level 03 · Data analysis", "./analyse.html")},
    3: {"fr": ("Niveau 04 · Fonctions avancées", "./fonctions.html"), "en": ("Level 04 · Advanced functions", "./fonctions.html")},
    4: {"fr": ("Niveau 05 · Tableaux croisés dynamiques", "./tableaux-croises.html"),
        "en": ("Level 05 · PivotTables", "./tableaux-croises.html")},
    5: {"fr": ("Niveau 06 · Power Query", "./power-query.html"), "en": ("Level 06 · Power Query", "./power-query.html")},
    6: {"fr": ("Niveau 07 · Les macros", "./macros.html"), "en": ("Level 07 · Macros", "./macros.html")},
    7: {"fr": ("Niveau 08 · Les formules modernes", "./formules-modernes.html"),
        "en": ("Level 08 · Modern formulas", "./formules-modernes.html")},
    8: {"fr": ("Niveau 09 · Simulation et calculs financiers", "./simulation.html"),
        "en": ("Level 09 · Simulation and financial calculations", "./simulation.html")},
    9: {"fr": ("Le parcours complet", "./parcours.html"), "en": ("The full learning path", "./parcours.html")},
}
PRECEDENT = {
    2: {"fr": ("Niveau 01 · Fondations", "./fondations.html"), "en": ("Level 01 · Foundations", "./fondations.html")},
    3: {"fr": ("Niveau 02 · Formules essentielles", "./formules.html"),
        "en": ("Level 02 · Essential formulas", "./formules.html")},
    4: {"fr": ("Niveau 03 · Analyse de données", "./analyse.html"), "en": ("Level 03 · Data analysis", "./analyse.html")},
    5: {"fr": ("Niveau 04 · Fonctions avancées", "./fonctions.html"), "en": ("Level 04 · Advanced functions", "./fonctions.html")},
    6: {"fr": ("Niveau 05 · Tableaux croisés dynamiques", "./tableaux-croises.html"),
        "en": ("Level 05 · PivotTables", "./tableaux-croises.html")},
    7: {"fr": ("Niveau 06 · Power Query", "./power-query.html"), "en": ("Level 06 · Power Query", "./power-query.html")},
    8: {"fr": ("Niveau 07 · Les macros", "./macros.html"), "en": ("Level 07 · Macros", "./macros.html")},
    9: {"fr": ("Niveau 08 · Les formules modernes", "./formules-modernes.html"),
        "en": ("Level 08 · Modern formulas", "./formules-modernes.html")},
}


def e(text: str) -> str:
    return html.escape(text, quote=True)


def bi(tag: str, fr: str, en: str, lang: str, attrs: str = "") -> str:
    """Élément bilingue : le texte de la langue de la page, et les deux versions pour la bascule FR/EN."""
    contenu = fr if lang == "fr" else en
    return f'<{tag}{attrs} data-fr="{e(fr)}" data-en="{e(en)}">{e(contenu)}</{tag}>'


# La voix dit les références structurées en toutes lettres ; le site les écrit comme dans Excel.
ECRITURE = {"Ventes Primes": "Ventes[Primes]", "Sales Premiums": "Sales[Premiums]"}


# La page anglaise suit l'orthographe américaine d'Excel (Analyze, summarize) ; le texte lu dans la vidéo ne change pas.
AMERICAIN = [(r"(?<=[cC])olour", "olor"), (r"(?<=[nN])eighbour", "eighbor"), (r"(?<=[fF])avour", "avor"),
             (r"(?<=[aA])fterwards\b", "fterward"), (r"(?<=[sS])ummaris(?=e|ing)", "ummariz"),
             (r"(?<=[oO])rganis(?=e|ing|ation)", "rganiz"), (r"(?<=[oO])ptimis(?=e|ing|ation)", "ptimiz"),
             (r"(?<=[rR])ecognis(?=e|ing)", "ecogniz"), (r"(?<=[aA])nalys(?=ed\b|ing\b)", "nalyz")]


def americain(texte: str) -> str:
    for motif, remplacement in AMERICAIN:
        texte = re.sub(motif, remplacement, texte)
    return texte


def sans_annonce(voix: str) -> str:
    """Retire la phrase d'annonce (« Voici d'abord la définition. », « Retenons l'essentiel… »)."""
    phrases = voix.strip().split(". ", 1)
    texte = phrases[1] if len(phrases) == 2 else voix.strip()
    for dit, ecrit in ECRITURE.items():
        texte = texte.replace(dit, ecrit)
    return texte


def lecons(niveau: dict) -> list[dict]:
    dossier = ROOT / niveau["dossier"]
    sortie = []
    for k in range(1, 7):
        item = {}
        for lang in ("fr", "en"):
            seq = yaml.safe_load((dossier / f"lecon-{k}-{lang}.yaml").read_text(encoding="utf-8"))["sequences"]
            voix = {s["id"].split("-", 1)[1]: s.get("voix", "") for s in seq}
            item[lang] = {"titre": niveau["lecons"][lang][k - 1],
                          "definition": sans_annonce(voix["definition"]),
                          "retenir": sans_annonce(voix["retenir"])}
            if lang == "en":
                item[lang] = {cle: americain(texte) for cle, texte in item[lang].items()}
        sortie.append(item)
    return sortie


def sidebar(actif: str) -> str:
    liens = [
        ("./fondations.html", "foundationsNav", "Fondations", "fondations"),
        ("./formules.html", "level2Nav", "Niveau 2 · Formules", "formules"),
        ("./analyse.html", "level3Nav", "Niveau 3 · Analyse", "analyse"),
        ("./fonctions.html", "level4Nav", "Niveau 4 · Fonctions", "fonctions"),
        ("./tableaux-croises.html", "level5Nav", "Niveau 5 · Tableaux croisés", "tableaux-croises"),
        ("./power-query.html", "level6Nav", "Niveau 6 · Power Query", "power-query"),
        ("./macros.html", "level7Nav", "Niveau 7 · Macros", "macros"),
        ("./formules-modernes.html", "level8Nav", "Niveau 8 · Formules modernes", "formules-modernes"),
        ("./simulation.html", "level9Nav", "Niveau 9 · Simulation", "simulation"),
        ("./bibliotheque.html", "resources", "Bibliothèque", "bibliotheque"),
        ("./pratique.html", "practiceNav", "Pratiquer dans Excel", "pratique"),
    ]
    actif_attr = ' class="active"'
    explore = "".join(
        f'<a{actif_attr if cle == actif else ""} href="{href}" data-i18n="{k}">{t}</a>'
        for href, k, t, cle in liens)
    return ('<aside class="sidebar" id="sidebar"><a class="brand" href="./index.html"><img class="brand-logo" '
            'src="./assets/brand/logo-dark.webp" data-src-fr="./assets/brand/logo-dark.webp" '
            'data-src-en="./assets/brand/logo-dark-en.webp" width="44" height="44" alt=""><span>Actu-Basics'
            '<small>EXCEL</small></span></a><p class="side-label" data-i18n="space">ESPACE D’APPRENTISSAGE</p><nav>'
            '<a href="./index.html" data-i18n="overview">⌂　Vue d’ensemble</a><a href="./parcours.html" '
            'data-i18n="path">◫　Mon parcours</a><details class="side-menu" open><summary data-i18n="exploreMenu">'
            f'Explorer</summary><div>{explore}</div></details></nav><div class="sidebar-bottom"><small>© 2026 '
            'Actu-Basics</small></div></aside>')


def page(niveau: dict, lang: str) -> str:
    n = niveau["numero"]
    nom = niveau["nom"]
    fichier = niveau["page"] + (".html" if lang == "fr" else "-en.html")
    titre_page = {"fr": f"Niveau {n} · {nom['fr']} — Actu-Basics Excel",
                  "en": f"Level {n} · {nom['en']} — Actu-Basics Excel"}
    desc = niveau["intro"][lang]
    head = (
        f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" '
        f'content="width=device-width,initial-scale=1"><meta name="description" content="{e(desc)}">'
        f'<title>{e(titre_page[lang])}</title><link rel="icon" type="image/png" sizes="32x32" '
        f'href="./assets/brand/favicon-32.png"><link rel="apple-touch-icon" href="./assets/brand/apple-touch-icon.png">'
        f'<link rel="canonical" href="{SITE}{fichier}"><link rel="alternate" hreflang="fr" '
        f'href="{SITE}{niveau["page"]}.html"><link rel="alternate" hreflang="en" href="{SITE}{niveau["page"]}-en.html">'
        f'<link rel="alternate" hreflang="x-default" href="{SITE}{niveau["page"]}.html"><meta property="og:type" '
        f'content="website"><meta property="og:site_name" content="Actu-Basics Excel"><meta property="og:locale" '
        f'content="{"fr_FR" if lang == "fr" else "en_US"}"><meta property="og:title" content="{e(titre_page[lang])}">'
        f'<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{SITE}{fichier}">'
        f'<meta property="og:image" content="{SITE}assets/brand/partage-logo-light{"" if lang == "fr" else "-en"}.jpg"><meta property="og:image:width" '
        'content="600"><meta property="og:image:height" content="600"><meta property="og:image:alt" '
        + ('content="Logo ACTU-BASICS : Éveiller par les chiffres.">' if lang == "fr"
           else 'content="ACTU-BASICS logo: Enlightening through numbers.">')
        + '<meta name="twitter:card" content="summary">'
        '<link rel="stylesheet" href="./assets/site.css"><link rel="stylesheet" href="./assets/levels.css">'
        '<script defer src="./assets/site.js"></script></head>'
        f'<body data-title-fr="{e(titre_page["fr"])}" data-title-en="{e(titre_page["en"])}"'
        # Sans cet attribut, assets/site.js repasse la page anglaise en français au chargement.
        + (' data-lang-default="en">' if lang == "en" else ">")
    )
    kicker_fr, kicker_en = f"NIVEAU 0{n} · {nom['fr'].upper()}", f"LEVEL 0{n} · {nom['en'].upper()}"
    corps = [sidebar(niveau["page"]), '<main><div class="wrap"><header class="topbar"><button id="menuToggle" '
             'aria-label="Menu" data-i18n-aria-label="menu">☰</button><div><span data-i18n="learning">Apprentissage'
             '</span>　/　' + bi("b", f"Niveau {n}", f"Level {n}", lang) + '</div><div class="top-right"><div '
             'class="language"><button class="selected" data-lang="fr">FR</button><button data-lang="en">EN</button>'
             '</div></div></header>']
    corps.append('<section class="page-intro">' + bi("p", kicker_fr, kicker_en, lang, ' class="kicker"')
                 + bi("h1", niveau["titre"]["fr"], niveau["titre"]["en"], lang)
                 + bi("p", niveau["intro"]["fr"], niveau["intro"]["en"], lang) + '</section>')
    corps.append('<div class="page-content"><div class="page-toolbar"><a href="./parcours.html" '
                 'data-i18n="backToPath">← Retour au parcours</a>'
                 + bi("span", f"●　Niveau 0{n} · {nom['fr']}", f"●　Level 0{n} · {nom['en']}", lang, ' class="pill"')
                 + '</div>')
    # Vidéo longue : intégrée seulement quand elle est en ligne (DEC-098).
    video = niveau["video"][lang]
    corps.append('<section class="course-video" aria-labelledby="courseVideoTitle">'
                 '<p class="kicker" data-i18n="courseVideoKicker">COURS COMPLET EN VIDÉO</p>'
                 + bi("h2", f"Tout le Niveau {n} en une vidéo", f"All of Level {n} in one video", lang,
                      ' id="courseVideoTitle"')
                 + bi("p", "Les six leçons, leurs exemples résolus pas à pas, les exercices corrigés jusqu’au type "
                           "examen et le projet du niveau, enchaînés en un seul cours.",
                      "The six lessons, their step-by-step worked examples, the exercises solved up to exam level "
                      "and the level project, in a single course.", lang))
    if video:
        corps.append(f'<div class="lesson-video-frame"><iframe src="https://www.youtube-nocookie.com/embed/{e(video)}'
                     f'?rel=0" title="{e(titre_page[lang])}" loading="lazy" allow="accelerometer; clipboard-write; '
                     'encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-'
                     'cross-origin" allowfullscreen></iframe></div>')
    else:
        corps.append('<div class="video-soon"><span aria-hidden="true">▷</span><div>'
                     + bi("strong", niveau["sortie"]["fr"], niveau["sortie"]["en"], lang)
                     + f'<a href="{CHAINE}" rel="noopener">'
                     + bi("span", "S’abonner à la chaîne pour la recevoir ↗", "Subscribe to the channel to get it ↗",
                          lang) + '</a></div></div>')
    corps.append('</section>')
    # Fiche résumé imprimable et classeur d'exercice (le site montre ce qui est prêt, même avant la sortie).
    fiche = f"./fiches/niveau-0{n}{'' if lang == 'fr' else '-en'}.html"
    ressources = ('<section class="short-format">' + bi("h2", "Fiche résumé et classeur", "Summary sheet and workbook", lang)
                  + bi("p", "La fiche reprend chaque définition et l’essentiel à retenir, à imprimer ou à garder en PDF.",
                       "The sheet gathers every definition and the key points, to print or keep as a PDF.", lang)
                  + f'<a class="plain" href="{fiche}">'
                  + bi("span", "Ouvrir la fiche résumé du niveau ↗", "Open the level summary sheet ↗", lang) + '</a>')
    for nom_fichier in (niveau.get("classeur") or {}).get(lang, []):
        ressources += (f'<br><a class="plain" href="./classeurs/niveau-0{n}/{e(nom_fichier)}" download>'
                       + bi("span", f"Télécharger {nom_fichier} ↓", f"Download {nom_fichier} ↓", lang) + '</a>')
    corps.append(ressources + '</section>')
    # Les six compétences : définition puis « À retenir », comme dans la vidéo.
    corps.append('<section class="skills" aria-label="Leçons">'
                 + bi("h2", "Les six leçons", "The six lessons", lang)
                 + bi("p", "Pour chaque leçon : la définition formelle, puis l’essentiel à retenir. Les exemples résolus, "
                           "les erreurs fréquentes et les exercices sont dans la vidéo.",
                      "For each lesson: the formal definition, then the key points to remember. The worked examples, "
                      "common mistakes and exercises are in the video.", lang, ' class="skills-lead"')
                 + '<div class="skill-list">')
    for k, lec in enumerate(lecons(niveau), start=1):
        corps.append(f'<article class="skill"><b>0{k}</b><div>'
                     + bi("h3", lec["fr"]["titre"], lec["en"]["titre"], lang)
                     + bi("p", "Définition", "Definition", lang, ' class="skill-label"')
                     + bi("p", lec["fr"]["definition"], lec["en"]["definition"], lang)
                     + bi("p", "À retenir", "Key points", lang, ' class="skill-label"')
                     + bi("p", lec["fr"]["retenir"], lec["en"]["retenir"], lang, ' class="skill-key"')
                     + '</div></article>')
    corps.append('</div></section>')
    # Format court : un simple lien (DEC-098).
    corps.append('<section class="short-format">'
                 + bi("h2", "Format court", "Short format", lang)
                 + bi("p", "Chaque leçon existe aussi en Short d’une à trois minutes, pour réviser vite. Ils sortent deux "
                           "fois par jour sur la chaîne.",
                      "Every lesson also exists as a one-to-three-minute Short, for a quick review. They come out "
                      "twice a day on the channel.", lang)
                 + f'<a class="plain" href="{CHAINE}/shorts" rel="noopener">'
                 + bi("span", "Voir les Shorts Excel ↗", "Watch the Excel Shorts ↗", lang) + '</a></section>')
    prec, suiv = PRECEDENT[n][lang], SUIVANT[n][lang]
    corps.append('<nav class="level-nav">'
                 f'<a href="{prec[1]}">← {bi("span", PRECEDENT[n]["fr"][0], PRECEDENT[n]["en"][0], lang)}</a>'
                 f'<a href="{suiv[1]}">{bi("span", SUIVANT[n]["fr"][0], SUIVANT[n]["en"][0], lang)} →</a></nav>')
    corps.append('</div><footer class="page-footer"><b>Actu-Basics <i>EXCEL</i></b><span data-i18n="footer">Apprendre '
                 'Excel pour comprendre, pratiquer et travailler efficacement.</span><span>FR / EN · 2026</span></footer>'
                 '</div></main></body></html>\n')
    return head + "".join(corps)


def en_ligne(texte: str) -> str:
    """Gras **…** et code `…` d'une ligne de fiche, le reste échappé."""
    t = e(texte)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", t)


def fiche(niveau: dict, lang: str) -> str:
    """Fiche résumé imprimable : la fiche écrite du niveau (fiche-resume-xx.md) quand elle existe, sinon la définition
    et « À retenir » de chaque leçon, tels qu'ils sont dits dans la vidéo."""
    n, nom = niveau["numero"], niveau["nom"][lang]
    source = ROOT / niveau["dossier"] / f"fiche-resume-{lang}.md"
    titre = (f"Fiche résumé — Excel Niveau {n} : {nom}" if lang == "fr"
             else f"Summary sheet — Excel Level {n}: {nom}")
    corps = []
    if source.exists():
        for ligne in source.read_text(encoding="utf-8").splitlines():
            ligne = ligne.strip() if lang == "fr" else americain(ligne.strip())
            if not ligne:
                continue
            if ligne.startswith("# "):
                titre = ligne[2:]
            elif ligne.startswith("## "):
                corps.append(f"<h2>{en_ligne(ligne[3:])}</h2>")
            else:
                corps.append(f"<p>{en_ligne(ligne)}</p>")
    else:
        for k, lec in enumerate(lecons(niveau), start=1):
            l = lec[lang]
            corps.append(f"<h2>{k}. {e(l['titre'])}</h2>")
            corps.append(f"<p><strong>{'Définition.' if lang == 'fr' else 'Definition.'}</strong> {e(l['definition'])}</p>")
            corps.append(f"<p><strong>{'À retenir.' if lang == 'fr' else 'Key points.'}</strong> {e(l['retenir'])}</p>")
        corps.append('<p class="note">' + ("Exemples résolus, erreurs fréquentes et exercices corrigés : dans la vidéo du "
                                         "niveau." if lang == "fr" else "Worked examples, common mistakes and solved "
                                         "exercises: in the level video.") + "</p>")
    page_niveau = f"../{niveau['page']}{'' if lang == 'fr' else '-en'}.html"
    marque = f"ACTU-BASICS · EXCEL · {'NIVEAU' if lang == 'fr' else 'LEVEL'} {n}"
    imprimer = "Imprimer / enregistrer en PDF" if lang == "fr" else "Print / save as PDF"
    retour = "← Page du niveau" if lang == "fr" else "← Level page"
    pied = ("Données fictives · Actu-Basics Assurance est une entreprise fictive." if lang == "fr"
            else "Fictional data · Actu-Basics Insurance is a fictional company.")
    return (f'<!doctype html>\n<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" '
            f'content="width=device-width,initial-scale=1"><meta name="description" content="{e(titre)}">'
            f'<title>{e(titre)}</title><link rel="icon" type="image/png" sizes="32x32" '
            'href="../assets/brand/favicon-32.png"><link rel="stylesheet" href="../assets/study-sheets.css"></head>\n<body><main class="sheet">'
            f'<div class="sheet-top"><div class="brand">{marque}</div><div class="actions"><a href="{page_niveau}">'
            f'{retour}</a><button type="button" class="print" onclick="window.print()">{imprimer}</button></div></div>'
            f'<p class="kicker">{"FICHE RÉSUMÉ" if lang == "fr" else "SUMMARY SHEET"}</p><h1>{e(titre)}</h1>'
            + "".join(corps)
            + f'<div class="sheet-footer"><span>{pied}</span><span>Actu-Basics Excel</span></div></main></body></html>\n')


def main() -> None:
    (ROOT / "fiches").mkdir(exist_ok=True)
    for niveau in NIVEAUX:
        for lang in ("fr", "en"):
            nom = niveau["page"] + (".html" if lang == "fr" else "-en.html")
            (ROOT / nom).write_text(page(niveau, lang), encoding="utf-8")
            f = f"fiches/niveau-0{niveau['numero']}{'' if lang == 'fr' else '-en'}.html"
            (ROOT / f).write_text(fiche(niveau, lang), encoding="utf-8")
            print("écrit", nom, "et", f)


if __name__ == "__main__":
    main()
