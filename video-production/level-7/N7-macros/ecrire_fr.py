#!/usr/bin/env python3
"""Écrit les timelines FR du Niveau 7 « Les macros » (leçons 1 à 6). Données fictives (Actu-Basics Assurance).
L'éditeur Visual Basic est dessiné par le moteur (type « code »), jamais une capture d'Excel.
Usage : python3 ecrire_fr.py   (régénère lecon-1-fr.yaml … lecon-6-fr.yaml)"""
from n7 import T, carton, schema, code, ecrire

# Feuille « Contrats » des leçons : colonne A contrat, B région, C prime (en euros), D commission.
CONTRATS = [("P-401", "Nord", 1200), ("P-402", "Sud", 2400), ("P-403", "Est", 800), ("P-404", "Nord", 1600),
            ("P-405", "Sud", 1000)]
P406 = ("P-406", "Est", 2000)
n = lambda x: f"{x:,}".replace(",", " ")
ENT = ["Contrat", "Région", "Prime"]


def feuille_contrats(lignes=CONTRATS, d=None):
    """Cellules de la feuille Contrats (A1 : en-têtes), avec la colonne D si d est donné."""
    v = T([ENT + ([d] if d else [])] + [[c, r, n(p)] for c, r, p in lignes])
    return v


def com(p, taux_haut=False):
    """Commission : 10 %, ou 12 % si la prime atteint 1 500 € (leçon 5 et projet)."""
    return round(p * (0.12 if taux_haut and p >= 1500 else 0.10))


F4 = {"colonnes": 4, "lignes": 7, "nom": "Feuille Contrats", "largeur": 600}
F4_6 = {"colonnes": 4, "lignes": 6, "nom": "Feuille Contrats", "largeur": 600}
CMT = ("# Excel Niveau 7 — {t} (FR). Données fictives (Actu-Basics Assurance, entreprise fictive).\n"
       "# Généré par ecrire_fr.py ; l'éditeur Visual Basic est dessiné par le moteur (type « code »), pas une capture d'Excel.\n")
DEF, CLAIR, RET = "DÉFINITION", "EN CLAIR", "À RETENIR"
GRAS = ["A1", "B1", "C1", "D1"]

# ======================================================================== leçon 1 : enregistrer une macro
ENR = ["Sub MiseEnForme()", "'", "' MiseEnForme Macro", "'", "    Range(\"A1:C1\").Select",
       "    Selection.Font.Bold = True", "    Columns(\"A:C\").EntireColumn.AutoFit", "End Sub"]
BOITE_ENR = {"titre": "Enregistrer une macro", "champs": [["Nom de la macro", "MiseEnForme"],
             ["Touche de raccourci", "Ctrl + Maj + M"], ["Enregistrer la macro dans", "Ce classeur"]]}
FEV = [("P-406", "Est", 2000), ("P-407", "Nord", 900), ("P-408", "Sud", 1500)]
l1 = [
 carton("l1-definition", DEF, "Une macro est une suite d'actions enregistrée, qu'Excel rejoue en un clic", [
   ("Onglet Développeur > Enregistrer une macro, puis Arrêter l'enregistrement", "mot:développeur"),
   ("Excel écrit chaque geste en code, dans le langage VBA", "mot:écrit"),
   ("Affichage > Macros, ou un raccourci, pour la rejouer", "mot:rejouer"),
   ("Classeur .xlsm obligatoire pour garder les macros", "mot:prenant")],
  "Voici d'abord la définition. Une macro est une suite d'actions enregistrée, qu'Excel peut rejouer en un seul "
  "clic. On l'enregistre dans l'onglet Développeur, avec le bouton Enregistrer une macro, puis Arrêter "
  "l'enregistrement. Pendant ce temps, Excel écrit chaque geste en code, dans le langage Visual Basic pour "
  "Applications. Pour rejouer la macro, on passe par Affichage, puis Macros, ou par son raccourci. Et pour la "
  "garder, le classeur doit être enregistré comme classeur prenant en charge les macros.", fondu=0),
 carton("l1-intuition", CLAIR, "Un magnétophone pour tes gestes dans Excel", [
   ("Enregistrer, faire les gestes une fois, puis arrêter", "mot:arrêter"),
   ("Lecture : Excel refait les mêmes gestes, sans erreur", "mot:lecture")],
  "En clair, l'enregistreur de macros est un magnétophone. On appuie sur enregistrer, on fait les gestes une "
  "seule fois, puis on appuie sur arrêter. Ensuite, chaque lecture refait exactement les mêmes gestes, sans "
  "oubli et sans erreur.", image="john-prof-neutre", transition="pinceau"),
 schema("l1-exemple-1", 3, 6, [
   {"valeurs": feuille_contrats(), "actif": "A1", "zone_nom": "A1", "formule": "Contrat",
    "note": "Fichier > Options > Personnaliser le ruban > cocher Développeur"},
   {"a": "mot:apparaît", "note": "Un nouvel onglet : Développeur, avec Enregistrer une macro"},
   {"a": "mot:nommer", "selection": "A1:C1", "actif": "A1",
    "note": "Nom MiseEnForme · raccourci Ctrl + Maj + M · Ce classeur"},
   {"a": "mot:gras", "remplissages": {"A1:C1": "bleu"}, "note": "Les gestes : en-têtes en gras, colonnes ajustées"},
   {"a": "mot:arrête", "selection": None, "remplissages": {}, "actif": "A1",
    "note": "Développeur > Arrêter l'enregistrement",
    "resultat": "La macro MiseEnForme est enregistrée"}],
  "Voici un premier exemple. L'onglet Développeur est caché au départ. On l'affiche dans Fichier, Options, "
  "Personnaliser le ruban, en cochant la case Développeur. Le nouvel onglet apparaît, avec le bouton Enregistrer "
  "une macro. On clique dessus, et une boîte demande de nommer la macro. On écrit MiseEnForme, en un seul mot, on "
  "choisit le raccourci Contrôle, Majuscule et M, puis on garde Ce classeur. Ensuite, on fait les gestes une seule "
  "fois. On sélectionne les en-têtes, on les met en gras, puis on ajuste la largeur des colonnes. Enfin, on arrête "
  "l'enregistrement.", "Enregistrer la macro MiseEnForme", etiquette="EXEMPLE 1",
  poses=[("john-prof-pouce", "mot:arrête")], fondu=0),
 code("l1-exemple-2", ENR, [
   {"visibles": 0, "boite": BOITE_ENR},
   {"a": "mot:module", "boite": None, "visibles": 8, "note": "Développeur > Visual Basic : le code écrit par Excel"},
   {"a": "mot:apostrophe", "surligne": [2, 3, 4], "note": "Lignes vertes : des commentaires, ignorés par Excel"},
   {"a": "mot:sélectionne", "surligne": [5, 6], "note": "Sélectionner A1:C1, puis mettre la sélection en gras"},
   {"a": "mot:largeur", "surligne": [7], "note": "Ajuster la largeur des colonnes A à C"},
   {"a": "mot:recette", "surligne": [], "resultat": "Chaque geste est devenu une ligne de code"}],
  "Voyons maintenant ce qu'Excel a écrit. Dans l'onglet Développeur, le bouton Visual Basic ouvre l'éditeur, et "
  "le code se trouve dans un module. La macro commence par le mot Sub, suivi de son nom, et finit par End Sub. "
  "Les lignes qui commencent par une apostrophe sont des commentaires, que l'enregistreur ajoute et qu'Excel "
  "ignore. Puis la macro sélectionne les cellules A1 à C1, et elle met la sélection en gras. La ligne suivante "
  "ajuste la largeur des colonnes. Tout le code forme une recette, une ligne par geste.",
  "Le code écrit par l'enregistreur", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:recette")]),
 code("l1-exemple-3", ENR, [
   {"visibles": 8, "valeurs": feuille_contrats(FEV), "cellule": "A1"},
   {"a": "mot:raccourci", "actif": 5, "note": "Ctrl + Maj + M lance MiseEnForme"},
   {"a": "mot:gras", "actif": 6, "gras": ["A1", "B1", "C1"], "cellule": None},
   {"a": "mot:colonnes", "actif": 7},
   {"a": "mot:secondes", "actif": None, "resultat": "La feuille de février est prête en une seconde"}],
  "Voici le troisième exemple. Le mois suivant, la feuille de février arrive, avec ses trois nouveaux contrats et "
  "des en-têtes ordinaires. On appuie sur le raccourci Contrôle, Majuscule et M. La macro sélectionne les "
  "en-têtes, et elle les met en gras. Puis elle ajuste les colonnes. Le travail qui demandait plusieurs clics se "
  "fait maintenant en quelques secondes, toujours de la même façon.", "Rejouer la macro le mois suivant",
  feuille={"colonnes": 3, "lignes": 4, "nom": "Feuille Février", "largeur": 500}, etiquette="EXEMPLE 3"),
 schema("l1-erreur", 3, 6, [
   {"valeurs": feuille_contrats(), "actif": "A1", "zone_nom": "A1", "formule": "Contrat",
    "note": "Fichier > Enregistrer sous > Classeur Excel (*.xlsx)"},
   {"a": "mot:avertit", "alerte": {"titre": "Microsoft Excel",
    "texte": "Les éléments suivants ne peuvent pas être enregistrés dans des classeurs sans macros : projet VB"}},
   {"a": "mot:perdue", "alerte": None, "faux": True, "note": "En .xlsx, la macro est supprimée à l'enregistrement"},
   {"a": "mot:prenant", "faux": False,
    "note": "Type : Classeur Excel (prenant en charge les macros) (*.xlsm)",
    "resultat": "contrats-2026.xlsm garde la macro"}],
  "Attention à une erreur très fréquente. Le classeur est terminé, et on l'enregistre comme d'habitude, au format "
  "classeur Excel ordinaire. Excel avertit que le projet Visual Basic ne peut pas être enregistré dans un classeur "
  "sans macros. Si on clique sur Oui sans lire, la macro est perdue. Pour la garder, on choisit le type classeur "
  "Excel prenant en charge les macros, dont l'extension est .xlsm.",
  "Une macro perdue à l'enregistrement", etiquette="ERREUR FRÉQUENTE", couleur="orange", image="john-prof-determine"),
 carton("l1-retenir", RET, "Enregistrer une macro", [
   ("Développeur > Enregistrer une macro, les gestes, puis Arrêter", "mot:arrêter"),
   ("Un nom en un seul mot, qui commence par une lettre", "mot:nom"),
   ("Le code est dans l'éditeur Visual Basic, dans un module", "mot:module"),
   ("Toujours enregistrer en .xlsm", "mot:toujours")],
  "Ce qu'il faut retenir. On affiche l'onglet Développeur, on clique sur Enregistrer une macro, on fait les gestes, "
  "puis on clique sur Arrêter. On donne un nom en un seul mot, qui commence par une lettre. Le code se trouve dans "
  "un module de l'éditeur Visual Basic. Et on enregistre toujours le classeur en .xlsm.", image="john-prof-pouce"),
]

# ======================================================================== leçon 2 : références relatives
ABS = ["Sub Verifier()", "    Range(\"D2\").Select", "    ActiveCell.FormulaR1C1 = \"Vérifié\"", "End Sub"]
REL = ["Sub VerifierIci()", "    ActiveCell.FormulaR1C1 = \"Vérifié\"",
       "    ActiveCell.Offset(1, 0).Range(\"A1\").Select", "End Sub"]
SUIV = ["Sub LigneSuivante()", "    ActiveCell.Offset(1, -3).Range(\"A1\").Select", "End Sub"]
fc_d = feuille_contrats(d="Statut")
l2 = [
 carton("l2-definition", DEF, "Références absolues ou relatives : où la macro agit-elle ?", [
   ("Par défaut, des adresses fixes : Range(\"D2\")", "mot:défaut"),
   ("Développeur > Utiliser les références relatives", "mot:utiliser"),
   ("Relatif : des déplacements depuis la cellule active, Offset(lignes, colonnes)", "mot:déplacements"),
   ("La macro agit là où se trouve le curseur", "mot:curseur")],
  "Voici d'abord la définition. Par défaut, l'enregistreur note des adresses fixes, par exemple la cellule D2. La "
  "macro agit alors toujours sur les mêmes cellules. Si on active le bouton Utiliser les références relatives, "
  "dans l'onglet Développeur, l'enregistreur note plutôt des déplacements à partir de la cellule active, avec "
  "Offset, un nombre de lignes puis un nombre de colonnes. La macro agit alors là où se trouve le curseur.",
  fondu=0),
 carton("l2-intuition", CLAIR, "Une adresse fixe, ou un pas à partir d'ici", [
   ("Absolu : « va au 12, rue des Lilas »", "mot:absolu"),
   ("Relatif : « avance d'une porte vers la droite »", "mot:relatif")],
  "En clair, une référence absolue est une adresse précise. Absolu veut dire, va au douze, rue des Lilas, d'où que "
  "tu partes. Relatif veut dire, avance d'une porte à partir de l'endroit où tu es. Le résultat dépend alors du "
  "point de départ.", image="john-prof-neutre", transition="pinceau"),
 code("l2-exemple-1", ABS, [
   {"visibles": 4, "valeurs": fc_d, "gras": GRAS, "cellule": "D2"},
   {"a": "mot:enregistrée", "surligne": [2, 3], "note": "Enregistrée en absolu, depuis D2"},
   {"a": "mot:marquer", "surligne": [], "cellule": "D5", "note": "On veut marquer P-404 · cellule active D5"},
   {"a": "mot:lance", "actif": 2, "cellule": "D2"},
   {"a": "mot:écrit#2", "actif": 3, "valeurs": {"D2": "Vérifié"}, "faux": True, "note": "Vérifié s'écrit en D2, pas en D5"}],
  "Voici un premier exemple. Cette macro a été enregistrée en absolu, en partant de la cellule D2. Elle sélectionne "
  "D2, puis elle y écrit le mot Vérifié. On veut maintenant marquer le contrat P-404, et on se place en D5. On lance "
  "la macro. Elle retourne d'abord en D2, quelle que soit la cellule de départ. Puis elle écrit Vérifié en D2, et "
  "le contrat P-404 n'est toujours pas marqué.", "Une macro enregistrée en absolu", feuille=F4_6,
  etiquette="EXEMPLE 1"),
 code("l2-exemple-2", REL, [
   {"visibles": 4, "valeurs": fc_d, "gras": GRAS, "cellule": "D5"},
   {"a": "mot:relatives", "surligne": [2, 3], "note": "Enregistrée avec les références relatives"},
   {"a": "mot:active", "surligne": [], "actif": 2, "valeurs": {"D5": "Vérifié"}},
   {"a": "mot:descend", "actif": 3, "cellule": "D6", "note": "Offset(1, 0) : une ligne plus bas, même colonne"},
   {"a": "mot:relance", "actif": 2, "valeurs": {"D6": "Vérifié"}},
   {"a": "mot:suivant", "actif": 3, "cellule": "D7", "resultat": "Une macro qui marque la ligne où l'on est"}],
  "Voici le deuxième exemple. On enregistre la même action, mais avec les références relatives. Le code n'a plus "
  "d'adresse fixe. Il écrit Vérifié dans la cellule active, ici D5, pour le contrat P-404. Puis il descend d'une "
  "ligne, avec Offset un, zéro, une ligne plus bas et zéro colonne. On relance la macro, et elle marque D6, le "
  "contrat P-405. Le curseur est déjà prêt pour le contrat suivant.", "La même macro en relatif",
  feuille=F4, etiquette="EXEMPLE 2"),
 code("l2-exemple-3", SUIV, [
   {"visibles": 3, "valeurs": dict(fc_d, D2="Vérifié", D3="Vérifié"), "gras": GRAS, "cellule": "D3"},
   {"a": "mot:lignes", "surligne": [2], "note": "Offset(lignes, colonnes) : d'abord les lignes"},
   {"a": "mot:moins", "note": "1 ligne vers le bas, 3 colonnes vers la gauche"},
   {"a": "mot:lance", "surligne": [], "actif": 2, "cellule": "A4", "calcul": "D3 → ligne 3 + 1 = 4, colonne D − 3 = A"},
   {"a": "mot:a4", "actif": None, "resultat": "De D3, Offset(1, -3) mène en A4"}],
  "Voici le troisième exemple, pour bien compter les déplacements. Dans Offset, le premier nombre compte les "
  "lignes, et le second compte les colonnes. Un nombre positif va vers le bas ou vers la droite, et un nombre "
  "moins un, moins deux ou moins trois va vers le haut ou vers la gauche. Ici, Offset un, moins trois descend "
  "d'une ligne et recule de trois colonnes. On lance la macro depuis D3. La ligne trois devient la ligne quatre, et "
  "la colonne D recule jusqu'à la colonne A. Le curseur arrive en A4, au début du contrat suivant.",
  "Compter un déplacement Offset", feuille=F4_6, etiquette="EXEMPLE 3"),
 code("l2-erreur", ["Sub Droite()", "    ActiveCell.Offset(1, 0).Range(\"A1\").Select", "End Sub"], [
   {"visibles": 3, "valeurs": fc_d, "gras": GRAS, "cellule": "C2",
    "note": "But : passer de C2 à D2, une colonne à droite"},
   {"a": "mot:croit", "surligne": [2], "note": "Offset(1, 0) pour aller à droite ?"},
   {"a": "mot:descend", "surligne": [], "actif": 2, "cellule": "C3", "faux": True,
    "note": "Offset(1, 0) descend d'une ligne : C3"},
   {"a": "mot:zéro#2", "actif": None, "faux": False, "cellule": "D2", "note": "Pour aller à droite : Offset(0, 1)",
    "resultat": "Offset(lignes, colonnes), jamais l'inverse"}],
  "Attention à une erreur fréquente. On veut passer de C2 à D2, une colonne à droite. On croit qu'il suffit "
  "d'écrire Offset un, zéro. Mais le premier nombre compte les lignes, et la macro descend d'une ligne, en C3. Pour "
  "aller à droite, il faut zéro ligne et une colonne, donc Offset zéro, un.", "Lignes et colonnes inversées",
  feuille=F4_6, etiquette="ERREUR FRÉQUENTE", couleur="orange"),
 carton("l2-retenir", RET, "Les références relatives", [
   ("Absolu : la macro revient toujours aux mêmes cellules", "mot:absolu"),
   ("Relatif : elle part de la cellule active", "mot:relatif"),
   ("Offset(lignes, colonnes), bas et droite positifs", "mot:offset"),
   ("Bouton Utiliser les références relatives, avant d'enregistrer", "mot:avant")],
  "Ce qu'il faut retenir. En absolu, la macro revient toujours aux mêmes cellules. En relatif, elle part de la "
  "cellule active. Offset compte d'abord les lignes, puis les colonnes, et le bas et la droite sont positifs. On "
  "active le bouton Utiliser les références relatives avant d'enregistrer les gestes.", image="john-prof-pouce"),
]

# ======================================================================== leçon 3 : lire le code dans l'éditeur
SIMPLE = ["Sub MiseEnForme2()", "    ' En-têtes en gras, colonnes ajustées", "    Range(\"A1:C1\").Font.Bold = True",
          "    Columns(\"A:C\").AutoFit", "End Sub"]
l3 = [
 carton("l3-definition", DEF, "L'éditeur Visual Basic : modules, procédures et instructions", [
   ("Alt + F11 ouvre l'éditeur, le code est rangé dans des modules", "mot:modules"),
   ("Une macro est une procédure : Sub Nom() … End Sub", "mot:procédure"),
   ("Une instruction par ligne, lue de haut en bas", "mot:haut"),
   ("Objet.Propriété = valeur, par exemple Range(\"A1\").Font.Bold = True", "mot:objet")],
  "Voici d'abord la définition. Le raccourci Alt et F11 ouvre l'éditeur Visual Basic, où le code est rangé dans des "
  "modules. Une macro est une procédure, qui commence par Sub suivi de son nom, et se termine par End Sub. Entre "
  "les deux, chaque ligne est une instruction, et Excel les lit de haut en bas. Une instruction suit souvent le même "
  "modèle, un objet, un point, une propriété, puis le signe égal et la nouvelle valeur.", fondu=0),
 carton("l3-intuition", CLAIR, "Une phrase : quoi, quelle caractéristique, quelle valeur", [
   ("Range(\"A1\") : la cellule A1, le quoi", "mot:quoi"),
   (".Font.Bold : sa police, en gras, la caractéristique", "mot:caractéristique"),
   ("= True : la nouvelle valeur, vrai", "mot:vrai")],
  "En clair, une instruction se lit comme une phrase. D'abord le quoi, la cellule A1. Puis la caractéristique, sa "
  "police en gras. Enfin la valeur, True, qui veut dire vrai. La cellule A1 est mise en gras.",
  image="john-prof-neutre", transition="pinceau"),
 code("l3-exemple-1", ["Sub Titre()", "    ' Titre de la feuille", "    Range(\"A1\").Value = \"Contrats 2026\"",
                       "    Range(\"A1\").Font.Bold = True", "    Range(\"A1\").Font.Size = 14", "End Sub"], [
   {"visibles": 6},
   {"a": "mot:sub", "surligne": [1, 6], "note": "Le début et la fin de la procédure Titre"},
   {"a": "mot:commentaire", "surligne": [2], "note": "Un commentaire : Excel ne l'exécute pas"},
   {"a": "mot:value", "surligne": [3], "note": "Range(\"A1\").Value : le contenu de A1"},
   {"a": "mot:police", "surligne": [4, 5], "note": "Font.Bold et Font.Size : la police de A1"},
   {"a": "mot:trois", "surligne": [], "resultat": "Trois instructions, lues de haut en bas"}],
  "Voici un premier exemple, à lire ligne par ligne. Sub Titre ouvre la procédure, et End Sub la ferme. La "
  "deuxième ligne commence par une apostrophe, c'est un commentaire, qu'Excel n'exécute pas. Ensuite, la propriété "
  "Value de la cellule A1 reçoit le texte Contrats 2026. Les deux lignes suivantes changent la police de A1, en "
  "gras, puis en taille quatorze. La macro exécute donc trois instructions, lues de haut en bas.",
  "Lire une procédure", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:trois")]),
 code("l3-exemple-2", ENR[:1] + ENR[4:] + ["", "Sub MiseEnForme2()"] + SIMPLE[1:4] + ["End Sub"], [
   {"visibles": 5},
   {"a": "mot:select", "surligne": [2, 3], "note": "Select, puis Selection : deux lignes pour un seul geste"},
   {"a": "mot:directement", "visibles": 11, "taper": True, "surligne": [], "note": "On agit directement sur l'objet"},
   {"a": "mot:même", "surligne": [9, 10], "resultat": "Même résultat, sans rien sélectionner"}],
  "Voici le deuxième exemple. L'enregistreur écrit tout ce qu'on fait, y compris les sélections. Il sélectionne "
  "les cellules avec Select, puis il agit sur la Selection. On peut simplifier en agissant directement sur l'objet. "
  "On tape une nouvelle procédure, avec un commentaire, puis une ligne qui met A1 à C1 en gras, et une ligne qui "
  "ajuste les colonnes. Le résultat est le même, avec moins de lignes, et la macro ne change pas la sélection.",
  "Simplifier le code enregistré", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:même")],
  fenetre="Module1 (Code)", lignes_min=11),
 code("l3-exemple-3", SIMPLE, [
   {"visibles": 5, "valeurs": feuille_contrats(), "cellule": None},
   {"a": "mot:f8", "actif": 1, "note": "Curseur dans la procédure, puis F8 : pas à pas"},
   {"a": "mot:commentaire", "actif": 3, "note": "Le commentaire est sauté"},
   {"a": "mot:gras", "actif": 4, "gras": ["A1", "B1", "C1"], "note": "La ligne 3 est exécutée : en-têtes en gras"},
   {"a": "mot:fin", "actif": 5, "note": "End Sub : la macro se termine"},
   {"a": "mot:repérer", "actif": None, "resultat": "F8 montre l'effet de chaque ligne"}],
  "Voici le troisième exemple. On place le curseur dans la procédure, puis on appuie sur F8. La première ligne "
  "s'allume en jaune, c'est la prochaine instruction à exécuter. On appuie encore sur F8, et le commentaire est "
  "sauté. Un nouvel appui exécute la ligne en jaune, et les en-têtes passent en gras dans la feuille. Encore un "
  "appui, puis on arrive à la fin. Le pas à pas permet de repérer l'effet de chaque ligne.",
  "Exécuter pas à pas avec F8", feuille={"colonnes": 3, "lignes": 6, "nom": "Feuille Contrats", "largeur": 500},
  etiquette="EXEMPLE 3"),
 code("l3-erreur", ["Sub Gras()", "    Range(\"A1:C1\").Font.Bold = Vrai", "End Sub"], [
   {"visibles": 3, "valeurs": feuille_contrats(), "cellule": None},
   {"a": "mot:français", "surligne": [2], "note": "Vrai, comme dans une formule Excel en français ?"},
   {"a": "mot:aucun", "surligne": [], "actif": 2, "faux": True, "note": "Aucun message, et rien n'est mis en gras"},
   {"a": "mot:anglais", "actif": None, "faux": False, "gras": ["A1", "B1", "C1"],
    "note": "Le code est en anglais : True et False", "resultat": "Range(\"A1:C1\").Font.Bold = True"}],
  "Attention à une erreur fréquente. On veut mettre les en-têtes en gras, et on écrit Vrai, en français, comme "
  "dans une formule Excel. On lance la macro. Il n'y a aucun message, et pourtant rien n'est mis en gras, car le "
  "mot Vrai n'a aucun sens pour le langage. Le code s'écrit toujours en anglais, avec True pour vrai et False pour "
  "faux.", "Vrai n'est pas True", feuille={"colonnes": 3, "lignes": 6, "nom": "Feuille Contrats", "largeur": 500},
  etiquette="ERREUR FRÉQUENTE", couleur="orange"),
 carton("l3-retenir", RET, "Lire le code", [
   ("Alt + F11 : l'éditeur, le code est dans un module", "mot:module"),
   ("Sub Nom() … End Sub, une instruction par ligne", "mot:instruction"),
   ("Objet.Propriété = valeur ; l'apostrophe commente", "mot:l'apostrophe"),
   ("F8 exécute pas à pas ; le code est en anglais", "mot:anglais")],
  "Ce qu'il faut retenir. Alt et F11 ouvre l'éditeur, et le code se trouve dans un module. Une macro va de Sub à End "
  "Sub, avec une instruction par ligne. Une instruction donne une valeur à la propriété d'un objet, et "
  "l'apostrophe commence un commentaire. F8 exécute pas à pas, et le code s'écrit en anglais.",
  image="john-prof-pouce"),
]

# ======================================================================== leçon 4 : modifier le code
l4 = [
 carton("l4-definition", DEF, "Range, Cells, Value, les variables et MsgBox", [
   ("Range(\"C2\") : une cellule par son adresse", "mot:adresse"),
   ("Cells(2, 3) : la même cellule, ligne 2 et colonne 3", "mot:ligne"),
   (".Value lit ou écrit le contenu d'une cellule", "mot:value"),
   ("Dim total As Double : une variable ; MsgBox affiche un message", "mot:variable")],
  "Voici d'abord la définition. Range, suivi d'une adresse entre guillemets, désigne une cellule par son adresse, "
  "par exemple C2. Cells désigne la même cellule par son numéro de ligne, puis son numéro de colonne. Cells deux, "
  "trois, c'est la ligne deux et la colonne trois, donc C2. La propriété Value lit ou écrit le contenu d'une "
  "cellule. Une variable garde une valeur pendant la macro, et on la déclare avec Dim. Enfin, MsgBox affiche un "
  "message à l'écran.", fondu=0),
 carton("l4-intuition", CLAIR, "Cells, ce sont des coordonnées", [
   ("D'abord la ligne, puis la colonne, comme une case d'un plateau de jeu", "mot:plateau"),
   ("Une variable, c'est une boîte avec une étiquette", "mot:boîte")],
  "En clair, Cells fonctionne avec des coordonnées, comme la case d'un plateau de jeu. On donne d'abord la ligne, "
  "puis la colonne. Et une variable, c'est une boîte avec une étiquette, dans laquelle la macro range un nombre "
  "pour s'en servir plus tard.", image="john-prof-neutre", transition="pinceau"),
 code("l4-exemple-1", ["Sub Commission1()", "    Cells(2, 4).Value = Cells(2, 3).Value * 0.1", "End Sub"], [
   {"visibles": 3, "valeurs": feuille_contrats(d="Commission"), "gras": GRAS, "cellule": None},
   {"a": "mot:quatre", "surligne": [2], "cellule": "D2", "note": "Cells(2, 4) : ligne 2, colonne 4, donc D2"},
   {"a": "mot:c2", "cellule": "C2", "note": "Cells(2, 3) : ligne 2, colonne 3, donc C2"},
   {"a": "mot:lance", "surligne": [], "actif": 2, "cellule": "D2", "valeurs": {"D2": "120"},
    "calcul": "D2 = 1 200 × 0,1 = 120"},
   {"a": "mot:point", "actif": None, "resultat": "Dans le code, 0.1 s'écrit avec un point"}],
  "Voici un premier exemple. On veut la commission du contrat P-401, dix pour cent de sa prime. Cells deux, quatre, "
  "c'est la ligne deux et la colonne quatre, donc la cellule D2. Cells deux, trois, c'est la cellule C2, la prime. "
  "On lance la macro. D2 reçoit mille deux cents fois zéro virgule un, soit cent vingt euros. Attention, dans le "
  "code, zéro virgule un s'écrit avec un point.", "Écrire une commission avec Cells",
  feuille=F4_6, etiquette="EXEMPLE 1"),
 code("l4-exemple-2", ["Sub TotalNord()", "    Dim total As Double", "    total = Range(\"C2\").Value + Range(\"C5\").Value",
                       "    MsgBox \"Primes du Nord : \" & total", "End Sub"], [
   {"visibles": 5, "valeurs": feuille_contrats(), "gras": GRAS[:3], "cellule": None},
   {"a": "mot:déclare", "surligne": [2], "note": "Dim : une variable total, de type nombre décimal"},
   {"a": "mot:reçoit", "surligne": [], "actif": 3, "cellule": "C5", "note": "total = 1 200 + 1 600 = 2 800"},
   {"a": "mot:affiche", "actif": 4, "message": "Primes du Nord : 2800",
    "note": "L'esperluette & colle le texte et le nombre"},
   {"a": "mot:feuille", "actif": None, "resultat": "La variable a gardé 2 800 pour le message"}],
  "Voici le deuxième exemple. On veut le total des primes du Nord, les contrats P-401 et P-404. On déclare d'abord "
  "une variable total, de type Double, un nombre décimal. Puis la variable reçoit la valeur de C2 plus celle de "
  "C5, donc mille deux cents plus mille six cents, soit deux mille huit cents. Enfin, MsgBox affiche le message "
  "Primes du Nord, suivi du total, collé par l'esperluette. Rien n'a été écrit dans la feuille.",
  "Une variable et un message", feuille=F4_6, etiquette="EXEMPLE 2"),
 code("l4-exemple-3", ["Sub TotalPrimes()", "    Dim total As Double",
                       "    total = WorksheetFunction.Sum(Range(\"C2:C6\"))", "    Range(\"C7\").Value = total",
                       "    Range(\"A7\").Value = \"Total\"", "End Sub"], [
   {"visibles": 6, "valeurs": feuille_contrats(), "gras": GRAS[:3], "cellule": None},
   {"a": "mot:worksheetfunction", "actif": 3, "note": "WorksheetFunction : les fonctions d'Excel dans le code"},
   {"a": "mot:somme", "calcul": "1 200 + 2 400 + 800 + 1 600 + 1 000 = 7 000"},
   {"a": "mot:écrit", "actif": 4, "cellule": "C7", "valeurs": {"C7": "7 000"}},
   {"a": "mot:l'étiquette", "actif": 5, "valeurs": {"A7": "Total"}, "cellule": "A7"},
   {"a": "mot:valeur", "actif": None, "resultat": "C7 contient la valeur 7 000, pas une formule"}],
  "Voici le troisième exemple. Dans le code, WorksheetFunction donne accès aux fonctions d'Excel, comme la somme. "
  "La variable total reçoit la somme des primes de C2 à C6, soit sept mille euros. La macro écrit ce total en C7, "
  "puis elle ajoute l'étiquette Total en A7. Attention, C7 contient maintenant la valeur sept mille, et non une "
  "formule. Si une prime change, il faudra relancer la macro.", "Utiliser une fonction d'Excel",
  feuille=F4, etiquette="EXEMPLE 3"),
 code("l4-erreur", ["Sub Commission1()", "    Cells(2, 4).Value = Cells(3, 2).Value * 0.1", "End Sub"], [
   {"visibles": 3, "valeurs": feuille_contrats(d="Commission"), "gras": GRAS, "cellule": None},
   {"a": "mot:inversé", "surligne": [2], "cellule": "B3", "note": "Cells(3, 2) : ligne 3, colonne 2, donc B3"},
   {"a": "mot:texte", "surligne": [], "actif": 2, "faux": True,
    "message": "Erreur d'exécution '13' : Incompatibilité de type", "note": "B3 contient « Sud », un texte"},
   {"a": "mot:ligne#2", "actif": None, "message": None, "faux": False, "cellule": "C2",
    "note": "La prime de P-401 : Cells(2, 3)", "resultat": "Cells(ligne, colonne), toujours dans cet ordre"}],
  "Attention à une erreur fréquente. Pour la prime de P-401, on a inversé les nombres, et on a écrit Cells trois, "
  "deux. Mais c'est la ligne trois et la colonne deux, donc la cellule B3, qui contient le texte Sud. Un texte ne "
  "se multiplie pas, et Excel affiche une erreur d'incompatibilité de type. Il faut toujours donner la ligne "
  "d'abord, puis la colonne, donc Cells deux, trois.", "Ligne et colonne inversées",
  feuille=F4_6, etiquette="ERREUR FRÉQUENTE", couleur="orange"),
 carton("l4-retenir", RET, "Modifier le code", [
   ("Range(\"C2\") ou Cells(2, 3) : la même cellule", "mot:cells"),
   (".Value lit et écrit le contenu ; 0.1 avec un point", "mot:point"),
   ("Dim pour une variable, & pour coller du texte", "mot:dim"),
   ("Une macro écrit des valeurs : la relancer si les données changent", "mot:relancer")],
  "Ce qu'il faut retenir. Range avec une adresse, ou Cells avec la ligne puis la colonne, désignent la même "
  "cellule. Value lit et écrit le contenu, et les décimales s'écrivent avec un point. On déclare une variable avec "
  "Dim, et l'esperluette colle du texte et un nombre. Enfin, une macro écrit des valeurs, qu'il faut relancer si "
  "les données changent.", image="john-prof-pouce"),
]

# ======================================================================== leçon 5 : boucles et conditions
BOUCLE = ["Sub Commissions()", "    Dim i As Long", "    For i = 2 To 6", "        Cells(i, 4).Value = Cells(i, 3).Value * 0.1",
          "    Next i", "End Sub"]
SI = ["Sub Commissions2()", "    Dim i As Long", "    For i = 2 To 6", "        If Cells(i, 3).Value >= 1500 Then",
      "            Cells(i, 4).Value = Cells(i, 3).Value * 0.12", "        Else",
      "            Cells(i, 4).Value = Cells(i, 3).Value * 0.1", "        End If", "    Next i", "End Sub"]
DERN = ["Sub Commissions3()", "    Dim i As Long, derniere As Long", "    derniere = Cells(Rows.Count, 1).End(xlUp).Row",
        "    For i = 2 To derniere", "        If Cells(i, 3).Value >= 1500 Then",
        "            Cells(i, 4).Value = Cells(i, 3).Value * 0.12", "        Else",
        "            Cells(i, 4).Value = Cells(i, 3).Value * 0.1", "        End If", "    Next i", "End Sub"]
fc_c = feuille_contrats(d="Commission")
c10 = {f"D{k}": n(com(p)) for k, (_, _, p) in enumerate(CONTRATS, 2)}
c12 = {f"D{k}": n(com(p, True)) for k, (_, _, p) in enumerate(CONTRATS, 2)}
l5 = [
 carton("l5-definition", DEF, "For … Next répète, If … Then … Else choisit", [
   ("For i = 2 To 6 … Next i : i prend 2, 3, 4, 5 et 6", "mot:prend"),
   ("If condition Then … Else … End If : deux chemins", "mot:condition"),
   ("Cells(i, 3) : la cellule change à chaque tour", "mot:tour"),
   ("Cells(Rows.Count, 1).End(xlUp).Row : la dernière ligne remplie", "mot:dernière")],
  "Voici d'abord la définition. Une boucle For répète des instructions. Avec For i égal deux jusqu'à six, puis Next "
  "i, la variable i prend les valeurs deux, trois, quatre, cinq et six. Une condition If choisit entre deux "
  "chemins. Si la condition est vraie, Excel exécute la partie Then, sinon la partie Else, jusqu'à End If. Dans une "
  "boucle, Cells i, trois désigne une cellule différente à chaque tour. Et une ligne de code permet de trouver la "
  "dernière ligne remplie, pour que la boucle s'adapte au nombre de contrats.", fondu=0),
 carton("l5-intuition", CLAIR, "Un tampon sur chaque fiche de la pile", [
   ("La boucle prend les fiches une à une, de haut en bas", "mot:fiches"),
   ("La condition choisit le tampon selon la fiche", "mot:choisit")],
  "En clair, la boucle prend les fiches de la pile une à une, de haut en bas, et elle fait le même geste sur "
  "chacune. La condition regarde chaque fiche et choisit le bon tampon.", image="john-prof-neutre",
  transition="pinceau"),
 code("l5-exemple-1", BOUCLE, [
   {"visibles": 6, "valeurs": fc_c, "gras": GRAS, "cellule": None},
   {"a": "mot:deux", "actif": 4, "cellule": "D2", "valeurs": {"D2": c10["D2"]}, "calcul": "i = 2 : D2 = 1 200 × 0,1 = 120"},
   {"a": "mot:trois", "actif": 4, "cellule": "D3", "valeurs": {"D3": c10["D3"]}, "calcul": "i = 3 : D3 = 2 400 × 0,1 = 240"},
   {"a": "mot:quatre#2", "actif": 4, "cellule": "D4", "valeurs": {"D4": c10["D4"], "D5": c10["D5"], "D6": c10["D6"]},
    "calcul": "i = 4, 5, 6 : 80, 160 et 100"},
   {"a": "mot:sept", "actif": 6, "cellule": None, "resultat": "Cinq commissions, 700 € en tout"}],
  "Voici un premier exemple. On calcule la commission de dix pour cent de chaque contrat. Au premier tour, i vaut "
  "deux. La ligne quatre du code écrit en D2 mille deux cents fois zéro virgule un, soit cent vingt. Au deuxième "
  "tour, i vaut trois, et D3 reçoit deux cent quarante. Puis i vaut quatre, cinq et six, pour quatre-vingts, cent "
  "soixante et cent. Après le dernier tour, la boucle s'arrête. Les cinq commissions font sept cents euros.",
  "Une boucle sur les contrats", feuille=F4, etiquette="EXEMPLE 1"),
 code("l5-exemple-2", SI, [
   {"visibles": 10, "valeurs": fc_c, "gras": GRAS, "cellule": None},
   {"a": "mot:mille", "surligne": [4], "note": "Prime ≥ 1 500 € : 12 %, sinon 10 %"},
   {"a": "mot:fausse", "surligne": [], "actif": 7, "cellule": "D2", "valeurs": {"D2": c12["D2"]},
    "note": "1 200 < 1 500 : 1 200 × 0,1 = 120"},
   {"a": "mot:seuil", "actif": 5, "cellule": "D3", "valeurs": {"D3": c12["D3"]}, "note": "2 400 ≥ 1 500 : 2 400 × 0,12 = 288"},
   {"a": "mot:quatre-vingts", "actif": 5, "cellule": "D5", "valeurs": {"D4": c12["D4"], "D5": c12["D5"]},
    "note": "800 × 0,1 = 80 · 1 600 × 0,12 = 192"},
   {"a": "mot:enfin", "actif": None, "cellule": "D6", "valeurs": {"D6": c12["D6"]},
    "note": "1 000 × 0,1 = 100", "resultat": "120 + 288 + 80 + 192 + 100 = 780 €"}],
  "Voici le deuxième exemple. La commission devient douze pour cent quand la prime atteint mille cinq cents "
  "euros, et reste à dix pour cent sinon. Pour P-401, mille deux cents est plus petit que mille cinq cents, la "
  "condition est fausse, et Excel passe par Else, pour cent vingt. Pour P-402, deux mille quatre cents dépasse le "
  "seuil, et la partie Then donne deux cent quatre-vingt-huit. P-403 reçoit quatre-vingts, et P-404 reçoit cent "
  "quatre-vingt-douze. Enfin, P-405 reçoit cent. Le total vaut sept cent quatre-vingts euros.",
  "Une condition dans la boucle", feuille=F4, etiquette="EXEMPLE 2", taille_code=27),
 code("l5-exemple-3", DERN, [
   {"visibles": 11, "valeurs": dict(fc_c, **c12, A7=P406[0], B7=P406[1], C7=n(P406[2])), "gras": GRAS,
    "cellule": "A7", "note": "Un sixième contrat arrive : P-406, ligne 7"},
   {"a": "mot:rows.count", "actif": 3, "note": "Depuis le bas de la colonne A, on remonte"},
   {"a": "mot:remonte", "cellule": "A7", "calcul": "derniere = 7"},
   {"a": "mot:jusqu'à", "actif": 6, "cellule": "D7", "valeurs": {"D7": n(com(P406[2], True))},
    "calcul": "i = 7 : 2 000 ≥ 1 500, 2 000 × 0,12 = 240"},
   {"a": "mot:rien", "actif": None, "cellule": None, "resultat": "780 + 240 = 1 020 €, sans changer le code"}],
  "Voici le troisième exemple. Un sixième contrat arrive, P-406, à la ligne sept. Avec une boucle de deux à six, il "
  "serait oublié. La troisième ligne du code part tout en bas de la colonne A, avec Rows.Count, puis elle remonte "
  "jusqu'à la dernière cellule remplie. La variable derniere vaut donc sept. La boucle va de deux jusqu'à "
  "derniere, et P-406 reçoit deux mille fois zéro virgule douze, soit deux cent quarante. Le total passe à mille "
  "vingt euros, et il n'y a rien à changer dans le code le mois prochain.", "S'adapter au nombre de contrats",
  feuille=F4, etiquette="EXEMPLE 3", taille_code=26),
 code("l5-erreur", ["Sub Commissions()", "    Dim i As Long", "    For i = 1 To 6",
                    "        Cells(i, 4).Value = Cells(i, 3).Value * 0.1", "    Next i", "End Sub"], [
   {"visibles": 6, "valeurs": fc_c, "gras": GRAS, "cellule": None},
   {"a": "mot:un", "surligne": [3], "note": "La boucle commence à 1 ?"},
   {"a": "mot:l'en-tête", "surligne": [], "actif": 4, "cellule": "C1", "faux": True,
    "message": "Erreur d'exécution '13' : Incompatibilité de type", "note": "Ligne 1 : C1 contient « Prime »"},
   {"a": "mot:deux", "actif": None, "message": None, "faux": False, "cellule": "C2",
    "note": "For i = 2 To … : on saute la ligne des en-têtes", "resultat": "La boucle commence à la première donnée"}],
  "Attention à une erreur fréquente. On fait commencer la boucle à un. Au premier tour, i vaut un, et la macro "
  "multiplie la cellule C1, l'en-tête Prime, par zéro virgule un. Un texte ne se multiplie pas, et Excel affiche "
  "une erreur d'incompatibilité de type. La boucle doit commencer à deux, la première ligne de données.",
  "La ligne des en-têtes dans la boucle", feuille=F4_6, etiquette="ERREUR FRÉQUENTE", couleur="orange"),
 carton("l5-retenir", RET, "Boucles et conditions", [
   ("For i = 2 To derniere … Next i, à partir de la ligne 2", "mot:ligne"),
   ("If … Then … Else … End If choisit pour chaque ligne", "mot:choisit"),
   ("Cells(i, colonne) change de cellule à chaque tour", "mot:tour"),
   ("La dernière ligne remplie se trouve avec End(xlUp)", "mot:dernière")],
  "Ce qu'il faut retenir. Une boucle For va de la ligne deux jusqu'à la dernière, puis Next. Une condition If, "
  "Then, Else, End If choisit pour chaque ligne. Avec Cells i, la cellule change à chaque tour. Et la dernière ligne "
  "remplie se calcule, pour que la macro serve tous les mois.", image="john-prof-pouce"),
]

# ======================================================================== leçon 6 : bouton et sécurité
EFF = ["Sub Effacer()", "    Range(\"D2:D7\").ClearContents", "End Sub"]
l6 = [
 carton("l6-definition", DEF, "Un bouton pour lancer la macro, et des macros en sécurité", [
   ("Insertion > Formes, puis clic droit > Affecter une macro", "mot:affecter"),
   ("À l'ouverture : barre jaune, Activer le contenu", "mot:jaune"),
   ("Fichier d'Internet : barre rouge, macros bloquées", "mot:rouge"),
   ("Ctrl + Z n'annule pas une macro : enregistrer avant", "mot:n'annule")],
  "Voici d'abord la définition. Pour lancer une macro d'un clic, on dessine une forme avec Insertion, puis Formes, "
  "et on fait un clic droit sur la forme, puis Affecter une macro. À l'ouverture d'un classeur .xlsm, une barre "
  "jaune indique que les macros sont désactivées, avec le bouton Activer le contenu. Pour un fichier venu "
  "d'Internet, une barre rouge indique que les macros sont bloquées. Enfin, Contrôle et Z n'annule pas une macro, "
  "il faut donc enregistrer le classeur avant de la lancer.", fondu=0),
 carton("l6-intuition", CLAIR, "Une macro peut tout faire, alors on choisit qui on laisse entrer", [
   ("Un bouton : un interrupteur pour la macro", "mot:interrupteur"),
   ("Une macro inconnue : un inconnu à qui l'on donne ses clés", "mot:clés")],
  "En clair, le bouton est un interrupteur, qui allume la macro. Mais une macro peut tout faire dans le classeur, "
  "et même sur l'ordinateur. Activer la macro d'un inconnu, c'est comme lui donner les clés de la maison.",
  image="john-prof-neutre", transition="pinceau"),
 schema("l6-exemple-1", 5, 7, [
   {"valeurs": feuille_contrats(d="Commission"), "actif": "E2", "zone_nom": "E2", "formule": "",
    "note": "Insertion > Formes > Rectangle, dessiné à côté du tableau"},
   {"a": "mot:texte", "valeurs": dict(feuille_contrats(d="Commission"), E2="Calculer"), "remplissages": {"E2": "bleu"},
    "note": "Texte de la forme : Calculer les commissions"},
   {"a": "mot:droit", "alerte": None, "note": "Clic droit sur la forme > Affecter une macro > Commissions3"},
   {"a": "mot:clic#2", "valeurs": dict(feuille_contrats(d="Commission"), E2="Calculer", **c12),
    "remplissages": {"E2": "bleu", "D2:D6": "vert"}, "actif": "D6", "zone_nom": "D6",
    "resultat": "Un clic sur le bouton lance la macro"}],
  "Voici un premier exemple. À côté du tableau, on dessine un rectangle avec Insertion, puis Formes. On écrit le "
  "texte Calculer les commissions dans la forme. Puis on fait un clic droit sur la forme, on choisit Affecter une "
  "macro, et on sélectionne la macro Commissions3. Désormais, un clic sur le bouton calcule toutes les "
  "commissions.", "Un bouton pour la macro", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:clic#2")]),
 code("l6-exemple-2", EFF, [
   {"visibles": 3, "valeurs": dict(fc_c, **c12, A7=P406[0], B7=P406[1], C7=n(P406[2]), D7="240"), "gras": GRAS,
    "cellule": None},
   {"a": "mot:efface", "surligne": [2], "note": "ClearContents vide les cellules D2 à D7"},
   {"a": "mot:lance", "surligne": [], "actif": 2,
    "valeurs": {f"D{k}": None for k in range(2, 8)}, "note": "Les commissions sont effacées"},
   {"a": "mot:revient", "actif": None, "faux": True, "note": "Ctrl + Z : rien ne revient"},
   {"a": "mot:enregistre", "faux": False, "note": "Enregistrer avant, ou tester sur une copie",
    "resultat": "Une macro ne s'annule pas"}],
  "Voici le deuxième exemple. Cette macro efface le contenu des cellules D2 à D7. On la lance, et les commissions "
  "disparaissent. On appuie sur Contrôle et Z, mais rien ne revient, car Excel n'annule pas une macro. La règle est "
  "simple. On enregistre le classeur avant de lancer une macro, ou on la teste sur une copie.",
  "Ctrl + Z n'annule pas une macro", feuille=F4, etiquette="EXEMPLE 2"),
 schema("l6-exemple-3", 3, 4, [
   {"valeurs": T([["Fichier .xlsm", "Origine", "Activer ?"], ["calculs-commissions.xlsm", "Réseau du service", None],
                  ["facture-urgente.xlsm", "Inconnu, e-mail", None], ["mon-rapport.xlsm", "Mon ordinateur", None]]),
    "actif": "C2", "zone_nom": "C2", "formule": "", "note": "Barre jaune : Avertissement de sécurité, Activer le contenu"},
   {"a": "mot:service", "valeurs": T([["Fichier .xlsm", "Origine", "Activer ?"], ["calculs-commissions.xlsm",
    "Réseau du service", "Oui"], ["facture-urgente.xlsm", "Inconnu, e-mail", None], ["mon-rapport.xlsm",
    "Mon ordinateur", None]]), "remplissages": {"C2": "vert"}},
   {"a": "mot:inconnu", "valeurs": T([["Fichier .xlsm", "Origine", "Activer ?"], ["calculs-commissions.xlsm",
    "Réseau du service", "Oui"], ["facture-urgente.xlsm", "Inconnu, e-mail", "Non"], ["mon-rapport.xlsm",
    "Mon ordinateur", None]]), "remplissages": {"C2": "vert", "C3": "rouge"}, "actif": "C3", "zone_nom": "C3"},
   {"a": "mot:propre", "valeurs": T([["Fichier .xlsm", "Origine", "Activer ?"], ["calculs-commissions.xlsm",
    "Réseau du service", "Oui"], ["facture-urgente.xlsm", "Inconnu, e-mail", "Non"], ["mon-rapport.xlsm",
    "Mon ordinateur", "Oui"]]), "remplissages": {"C2": "vert", "C3": "rouge", "C4": "vert"}, "actif": "C4",
    "zone_nom": "C4", "resultat": "On active seulement une source de confiance"}],
  "Voici le troisième exemple. Trois classeurs avec macros s'ouvrent avec la barre jaune. Le premier vient du "
  "réseau du service actuariat, de collègues connus. On peut activer le contenu. Le deuxième arrive par e-mail "
  "d'un inconnu, avec un nom pressant. On ne l'active jamais. Le troisième est ton propre rapport, sur ton "
  "ordinateur, et on peut l'activer.", "Activer le contenu, ou pas", etiquette="EXEMPLE 3", larg=330,
  poses=[("john-prof-pouce", "mot:propre")]),
 schema("l6-erreur", 3, 2, [
   {"valeurs": T([["Pièce jointe", "Expéditeur", "Barre"], ["facture-urgente.xlsm", "Inconnu", "Jaune"]]),
    "actif": "A2", "zone_nom": "A2", "formule": "", "note": "« Activez le contenu pour voir la facture »"},
   {"a": "mot:active", "faux": True, "note": "Activer le contenu d'un inconnu"},
   {"a": "mot:ferme", "faux": False, "note": "On ferme le fichier, on ne l'active pas",
    "resultat": "Aucune macro d'une source inconnue"}],
  "Attention à une erreur grave. Un e-mail inconnu contient une facture urgente au format .xlsm, et le fichier "
  "demande d'activer le contenu pour voir la facture. Si on active le contenu, la macro peut faire n'importe quoi "
  "sur l'ordinateur. On ferme le fichier sans l'activer, et on le signale.", "Activer la macro d'un inconnu",
  etiquette="ERREUR FRÉQUENTE", couleur="orange", image="john-prof-determine"),
 carton("l6-retenir", RET, "Bouton et sécurité", [
   ("Une forme, clic droit, Affecter une macro", "mot:forme"),
   ("Activer le contenu seulement pour une source de confiance", "mot:confiance"),
   ("Barre rouge : macros bloquées, fichier venu d'Internet", "mot:rouge"),
   ("Enregistrer avant de lancer une macro", "mot:enregistrer")],
  "Ce qu'il faut retenir. Pour un bouton, on dessine une forme, puis clic droit et Affecter une macro. On active le "
  "contenu seulement pour une source de confiance. Une barre rouge signale des macros bloquées dans un fichier "
  "venu d'Internet. Et on pense à enregistrer avant de lancer une macro.", image="john-prof-pouce"),
]

if __name__ == "__main__":
    for k, (seqs, t) in enumerate([(l1, "leçon 1 : enregistrer une macro"), (l2, "leçon 2 : les références relatives"),
                                   (l3, "leçon 3 : lire le code dans l'éditeur"), (l4, "leçon 4 : modifier le code"),
                                   (l5, "leçon 5 : boucles et conditions"), (l6, "leçon 6 : bouton et sécurité")], 1):
        ecrire(f"lecon-{k}", f"actu-basics-n7-lecon-{k}-fr", seqs, commentaire=CMT.format(t=t))
    print("leçons 1 à 6 écrites")
