#!/usr/bin/env python3
"""Écrit les timelines FR du Niveau 6 « Power Query » (leçons 1 à 6). Données fictives (Actu-Basics Assurance).
Usage : python3 ecrire_fr.py   (régénère lecon-1-fr.yaml … lecon-6-fr.yaml)"""
from n6 import T, carton, schema, ecrire, eur

JAN = [("P-301", "05/01/2026", "C01", "Auto", 1200), ("P-302", "12/01/2026", "C02", "Santé", 2400),
       ("P-303", "19/01/2026", "C03", "Habitation", 800), ("P-304", "26/01/2026", "C01", "Santé", 1600)]
FEV = [("P-305", "02/02/2026", "C02", "Auto", 1000), ("P-306", "09/02/2026", "C04", "Auto", 1500),
       ("P-307", "16/02/2026", "C03", "Santé", 2000)]
MAR = [("P-308", "02/03/2026", "C04", "Habitation", 700), ("P-309", "09/03/2026", "C01", "Auto", 1300),
       ("P-310", "16/03/2026", "C02", "Habitation", 900)]
CONS = [("C01", "Awa", "Nord"), ("C02", "Bruno", "Sud"), ("C03", "Chloé", "Nord"), ("C04", "Daniel", "Est"), ("C05", "Emma", "Sud")]
ENT = ["Contrat", "Date", "Code", "Produit", "Prime"]
n = lambda x: f"{x:,}".replace(",", " ")          # nombre dans l'éditeur Power Query (sans €)
lig = lambda L: [[c, d, k, p, n(m)] for c, d, k, p, m in L]
PQ = "Éditeur Power Query · "
CMT = "# Excel Niveau 6 — {t} (FR). Données fictives (Actu-Basics Assurance, entreprise fictive).\n# Généré par ecrire_fr.py ; l'éditeur Power Query est dessiné en schéma (pas une capture d'Excel).\n"
DEF, CLAIR, RET = "DÉFINITION", "EN CLAIR", "À RETENIR"

# ======================================================================== leçon 1 : importer
src1 = T([ENT] + lig(JAN))
l1 = [
 carton("l1-definition", DEF, "Power Query importe des données et les prépare, en enregistrant chaque étape", [
   ("Données > Obtenir des données : fichier texte, classeur, dossier, tableau", "mot:obtenir"),
   ("L'éditeur Power Query montre un aperçu et les étapes appliquées", "mot:l'éditeur"),
   ("Fermer et charger renvoie le résultat dans une feuille", "mot:fermer"),
   ("Actualiser rejoue toutes les étapes sur les nouvelles données", "mot:rejoue")],
  "Voici d'abord la définition. Power Query est l'outil d'Excel qui importe des données et les prépare avant de les "
  "mettre dans une feuille. On l'ouvre dans l'onglet Données, avec Obtenir des données, depuis un fichier texte, un "
  "classeur, un dossier ou un tableau. L'éditeur Power Query montre un aperçu des données et la liste des étapes "
  "appliquées. Chaque transformation devient une étape enregistrée. Fermer et charger renvoie le résultat dans une "
  "feuille, et Actualiser rejoue toutes les étapes sur les nouvelles données.", fondu=0),
 carton("l1-intuition", CLAIR, "Une recette écrite une fois, refaite chaque mois", [
   ("Chaque étape de nettoyage est une ligne de la recette", "mot:ligne"),
   ("Nouveaux ingrédients, même recette : on actualise", "mot:actualise")],
  "En clair, Power Query écrit une recette. Chaque étape de nettoyage est une ligne de la recette. Le mois suivant, "
  "les ingrédients changent, mais la recette reste la même. On actualise, et Excel refait tout le travail.",
  image="john-prof-neutre", transition="pinceau"),
 schema("l1-exemple-1", 5, 6, [
   {"valeurs": {}, "actif": "A1", "zone_nom": "A1", "formule": "",
    "note": "Données > Obtenir des données > À partir d'un fichier texte/CSV"},
   {"a": "mot:aperçu", "valeurs": src1, "remplissages": {c: "gris" for c in ("A1", "B1", "C1", "D1", "E1")},
    "note": "Aperçu de contrats-2026-01.csv · délimiteur : point-virgule"},
   {"a": "mot:transformer", "note": PQ + "étapes : Source, En-têtes promus, Type modifié"},
   {"a": "mot:charger", "remplissages": {}, "tableau": {"plage": "A1:E5", "nom": "contrats_2026_01"},
    "note": "Fermer et charger : un tableau dans une nouvelle feuille"},
   {"a": "mot:contrôle", "remplissages": {f"E{k}": "vert" for k in range(2, 6)}, "actif": "E5", "zone_nom": "E5",
    "calcul": "1 200 + 2 400 + 800 + 1 600 = 6 000 €", "resultat": "Quatre contrats importés, sans rien recopier"}],
  "Voici un premier exemple. Le service commercial envoie chaque mois un fichier texte avec les nouveaux contrats. "
  "Dans l'onglet Données, on clique sur Obtenir des données, puis À partir d'un fichier texte. Excel affiche un aperçu, "
  "et il a reconnu le point-virgule qui sépare les colonnes. On clique sur Transformer les données, et l'éditeur "
  "Power Query s'ouvre. À droite, trois étapes sont déjà enregistrées, la source, les en-têtes promus et le type "
  "modifié. On clique sur Fermer et charger, et les quatre contrats arrivent dans un tableau. Le contrôle donne six "
  "mille euros de primes, comme dans le fichier.",
  "Importer un fichier texte", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:contrôle")], fondu=0),
 schema("l1-exemple-2", 3, 6, [
   {"valeurs": T([["Code", "Nom", "Région"]] + [list(c) for c in CONS]), "tableau": {"plage": "A1:C6", "nom": "Conseillers"},
    "actif": "B2", "zone_nom": "B2", "formule": "Awa", "note": "Le tableau structuré Conseillers, déjà dans le classeur"},
   {"a": "mot:plage", "note": "Données > À partir d'un tableau ou d'une plage"},
   {"a": "mot:requête", "tableau": None, "note": PQ + "requête Conseillers · une seule étape, Source"},
   {"a": "mot:connexion", "note": "Fermer et charger dans… > Connexion uniquement",
    "resultat": "Une requête prête, sans copie dans une feuille"}],
  "Passons au deuxième exemple. La table des conseillers est déjà dans le classeur, sous forme de tableau structuré. "
  "On clique dedans, puis dans l'onglet Données, sur À partir d'un tableau ou d'une plage. L'éditeur s'ouvre avec une "
  "requête nommée Conseillers. Ici, on n'a rien à transformer. On choisit Fermer et charger dans, puis Connexion "
  "uniquement. La requête est prête, sans créer de copie dans une feuille. Elle servira à la leçon quatre.",
  "Une requête à partir d'un tableau", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:connexion")]),
 schema("l1-exemple-3", 5, 6, [
   {"valeurs": T([[f"Column{k}" for k in range(1, 6)], ENT] + lig(JAN)),
    "remplissages": {c: "jaune" for c in ("A2", "B2", "C2", "D2", "E2")}, "actif": "A1", "zone_nom": "A1", "formule": "",
    "note": PQ + "étape Source : les titres sont sur une ligne de données"},
   {"a": "mot:promus", "valeurs": T([ENT] + lig(JAN)), "remplissages": {c: "bleu" for c in ("A1", "B1", "C1", "D1", "E1")},
    "note": "Étape En-têtes promus : la première ligne devient l'en-tête"},
   {"a": "mot:type", "remplissages": {f"E{k}": "vert" for k in range(2, 6)},
    "note": "Étape Type modifié : Date en date, Prime en nombre entier"},
   {"a": "mot:rejoue", "resultat": "Les étapes se rejouent dans l'ordre à chaque actualisation"}],
  "Voici le troisième exemple, pour comprendre les étapes appliquées. On clique sur la première étape, Source. Power "
  "Query montre le fichier brut. Les colonnes s'appellent Column1 à Column5, et les vrais titres sont sur la première "
  "ligne de données. On clique sur l'étape suivante, En-têtes promus. La première ligne devient l'en-tête. Puis "
  "l'étape suivante change le type des colonnes. La date devient une vraie date, et la prime un nombre. À chaque "
  "actualisation, Power Query rejoue ces étapes dans le même ordre.",
  "Relire les étapes appliquées", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:rejoue")]),
 schema("l1-erreur", 5, 6, [
   {"valeurs": T([["Export du 31/01/2026", "Column2", "Column3", "Column4", "Column5"], ENT] + lig(JAN)[:4]),
    "remplissages": {c: "jaune" for c in ("A2", "B2", "C2", "D2", "E2")}, "actif": "A1", "zone_nom": "A1", "formule": "",
    "note": "Le fichier commence par une ligne de titre"},
   {"a": "mot:n'existe", "faux": True},
   {"a": "mot:supprimer", "faux": False, "valeurs": T([ENT] + lig(JAN)), "remplissages": {},
    "note": "Supprimer les lignes > Supprimer les lignes du haut : 1"},
   {"a": "mot:en-têtes", "remplissages": {c: "bleu" for c in ("A1", "B1", "C1", "D1", "E1")},
    "note": "Utiliser la première ligne pour les en-têtes", "resultat": "Les colonnes retrouvent leurs noms"}],
  "Voici maintenant l'erreur fréquente. Cette fois, le fichier commence par une ligne de titre, Export du trente et un "
  "janvier. Power Query prend cette ligne pour l'en-tête, et les vrais titres se retrouvent dans les données. Si on "
  "charge tel quel, la colonne Prime n'existe pas. La correction se fait dans l'éditeur. On choisit Supprimer les "
  "lignes du haut, avec une seule ligne. Puis on clique sur Utiliser la première ligne pour les en-têtes. Les colonnes "
  "retrouvent leurs noms.",
  "Une ligne de titre avant les en-têtes", etiquette="ERREUR FRÉQUENTE", couleur="or", image="john-prof-determine",
  poses=[("john-prof-montre", "mot:supprimer")], bulle="Pas d'en-tête !", a_bulle="mot:n'existe"),
 carton("l1-retenir", RET, "Importer, transformer, puis charger", [
   ("Données > Obtenir des données, puis Transformer les données", "mot:transformer"),
   ("Chaque action devient une étape appliquée, qu'on peut revoir", "mot:étape"),
   ("Fermer et charger, ou Connexion uniquement", "mot:connexion"),
   ("Vérifier les en-têtes avant de charger", "mot:vérifie")],
  "Retenons l'essentiel de cette leçon. On importe un fichier avec Obtenir des données, puis on clique sur Transformer "
  "les données. Chaque action devient une étape appliquée, qu'on peut revoir en cliquant dessus. On termine par Fermer "
  "et charger, ou par Connexion uniquement pour une table d'appoint. Et avant de charger, on vérifie toujours les "
  "en-têtes.", image="john-prof-livre", apres=1.5, transition="pinceau"),
]
ecrire("lecon-1", "actu-basics-n6-lecon-1-fr", l1, commentaire=CMT.format(t="leçon 1 : importer avec Power Query"))

# ======================================================================== leçon 2 : nettoyer
BRUT = [["Contrat", "Code-Produit", "Prime"], ["P-305", "C02-AUTO", "1 000 €"], [None, None, None],
        ["P-306", "C04-AUTO", "1 500 €"], ["P-307", "C03-SANTE", "2 000 €"], ["P-306", "C04-AUTO", "1 500 €"]]
SPLIT = [["Contrat", "Code", "Produit", "Prime"], ["P-305", "C02", "AUTO", "1 000 €"], [None] * 4,
         ["P-306", "C04", "AUTO", "1 500 €"], ["P-307", "C03", "SANTE", "2 000 €"], ["P-306", "C04", "AUTO", "1 500 €"]]
PROPRE = [["Contrat", "Code", "Produit", "Prime"], ["P-305", "C02", "AUTO", "1 000 €"], ["P-306", "C04", "AUTO", "1 500 €"],
          ["P-307", "C03", "SANTE", "2 000 €"]]
l2 = [
 carton("l2-definition", DEF, "Nettoyer, c'est rendre chaque colonne utilisable", [
   ("Une seule information par colonne : fractionner la colonne", "mot:fractionner"),
   ("Aucune ligne vide ni en double : supprimer les lignes", "mot:doublons"),
   ("Des textes cohérents : remplacer les valeurs, mettre en forme", "mot:remplacer"),
   ("Un seul type par colonne : texte, nombre entier, date", "mot:type")],
  "Voici d'abord la définition. Nettoyer des données, c'est rendre chaque colonne utilisable pour les calculs. Une "
  "colonne ne doit contenir qu'une seule information, sinon on la découpe avec Fractionner la colonne. La table ne "
  "doit contenir ni ligne vide ni doublons. Les textes doivent être écrits de la même façon, grâce à Remplacer les "
  "valeurs et aux outils de mise en forme. Enfin, chaque colonne reçoit un seul type de données, par exemple texte, "
  "nombre entier ou date.", fondu=0),
 carton("l2-intuition", CLAIR, "Trier le linge avant la machine", [
   ("Séparer ce qui est mélangé, jeter ce qui est en double", "mot:sépare"),
   ("Power Query retient le tri pour le mois suivant", "mot:retient")],
  "En clair, c'est comme trier le linge avant la machine. On sépare ce qui est mélangé, et on retire ce qui est en "
  "double. La différence, c'est que Power Query retient le tri, et le refait seul le mois suivant.",
  image="john-prof-neutre", transition="pinceau"),
 schema("l2-exemple-1", 4, 6, [
   {"valeurs": T(BRUT), "remplissages": {f"B{k}": "jaune" for k in (2, 4, 5, 6)}, "actif": "B2", "zone_nom": "B2",
    "formule": "C02-AUTO", "note": PQ + "deux informations dans la colonne Code-Produit"},
   {"a": "mot:fractionner", "note": "Accueil > Fractionner la colonne > Par délimiteur : « - »"},
   {"a": "mot:renomme", "valeurs": T(SPLIT), "remplissages": {f"{c}{k}": "vert" for c in "BC" for k in (2, 4, 5, 6)},
    "formule": "C02", "note": "Deux colonnes, renommées Code et Produit",
    "resultat": "Une information par colonne"}],
  "Voici un premier exemple, avec l'export brut de février. La colonne Code-Produit mélange deux informations, le code "
  "du conseiller et le produit, séparés par un tiret. On sélectionne la colonne, puis on clique sur Fractionner la "
  "colonne, par délimiteur, avec le tiret. Power Query crée deux colonnes. On les renomme Code et Produit, en double "
  "cliquant sur leur titre. Chaque colonne ne contient plus qu'une seule information.",
  "Fractionner une colonne", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:renomme")], fondu=0),
 schema("l2-exemple-2", 4, 6, [
   {"valeurs": T(SPLIT), "remplissages": {"A3": "rouge", "B3": "rouge", "C3": "rouge", "D3": "rouge",
    "A6": "jaune", "B6": "jaune", "C6": "jaune", "D6": "jaune"}, "actif": "A3", "zone_nom": "A3", "formule": "",
    "note": "Une ligne vide et le contrat P-306 en double"},
   {"a": "mot:vides", "valeurs": T([SPLIT[0], SPLIT[1], SPLIT[3], SPLIT[4], SPLIT[5]]),
    "remplissages": {c: "jaune" for c in ("A5", "B5", "C5", "D5")}, "note": "Supprimer les lignes > Supprimer les lignes vides"},
   {"a": "mot:doublons", "valeurs": T(PROPRE), "remplissages": {}, "note": "Clic sur Contrat > Supprimer les doublons"},
   {"a": "mot:trois", "calcul": "5 lignes − 1 vide − 1 doublon = 3 contrats", "resultat": "Un contrat, une ligne"}],
  "Passons au deuxième exemple. La table a une ligne vide, et le contrat P-306 apparaît deux fois. On clique sur "
  "Supprimer les lignes, puis Supprimer les lignes vides. Ensuite, on sélectionne la colonne Contrat, et on choisit "
  "Supprimer les doublons. Power Query garde la première ligne de chaque contrat. Il reste trois contrats, P-305, "
  "P-306 et P-307, comme dans le vrai fichier de février.",
  "Lignes vides et doublons", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:trois")]),
 schema("l2-exemple-3", 4, 6, [
   {"valeurs": T(PROPRE), "remplissages": {f"C{k}": "jaune" for k in (2, 3, 4)}, "actif": "C4", "zone_nom": "C4",
    "formule": "SANTE", "note": "Produits en majuscules, Santé sans accent"},
   {"a": "mot:majuscule", "valeurs": T([r[:2] + [r[2].capitalize() if r[2] != "Produit" else r[2], r[3]] for r in PROPRE]),
    "formule": "Sante", "note": "Transformer > Format > Majuscule à chaque mot"},
   {"a": "mot:remplacer", "valeurs": T([PROPRE[0], ["P-305", "C02", "Auto", "1 000 €"], ["P-306", "C04", "Auto", "1 500 €"],
    ["P-307", "C03", "Santé", "2 000 €"]]), "remplissages": {f"C{k}": "vert" for k in (2, 3, 4)}, "formule": "Santé",
    "note": "Remplacer les valeurs : Sante par Santé",
    "resultat": "Les mêmes noms de produits que dans les autres tables"}],
  "Voici le troisième exemple. Les produits sont écrits en majuscules, et Santé a perdu son accent. Le tableau croisé "
  "compterait donc deux produits différents pour la même santé. On sélectionne la colonne Produit, puis Format, et "
  "Majuscule à chaque mot. Ensuite, on clique sur Remplacer les valeurs, et on remplace Sante par Santé. Les produits "
  "portent maintenant les mêmes noms que dans les autres tables.",
  "Des textes cohérents", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:portent")]),
 schema("l2-erreur", 4, 6, [
   {"valeurs": T([PROPRE[0], ["P-305", "C02", "Auto", "1 000 €"], ["P-306", "C04", "Auto", "1 500 €"], ["P-307", "C03", "Santé", "2 000 €"]]),
    "actif": "D2", "zone_nom": "D2", "formule": "1 000 €", "note": "La colonne Prime est du texte, avec le symbole €"},
   {"a": "mot:error", "faux": True, "valeurs": T([PROPRE[0], ["P-305", "C02", "Auto", "Error"], ["P-306", "C04", "Auto", "Error"],
    ["P-307", "C03", "Santé", "Error"]]), "remplissages": {f"D{k}": "rouge" for k in (2, 3, 4)}, "formule": "Error",
    "note": "Type Nombre entier appliqué directement"},
   {"a": "mot:remplace", "faux": False, "valeurs": T([PROPRE[0], ["P-305", "C02", "Auto", "1000"], ["P-306", "C04", "Auto", "1500"],
    ["P-307", "C03", "Santé", "2000"]]), "remplissages": {}, "formule": "1000",
    "note": "Remplacer « € » par rien, puis l'espace par rien"},
   {"a": "mot:somme", "remplissages": {f"D{k}": "vert" for k in (2, 3, 4)},
    "calcul": "1 000 + 1 500 + 2 000 = 4 500 €", "resultat": "Le type en dernier, une fois le texte nettoyé"}],
  "Voici maintenant l'erreur fréquente. La prime est du texte, avec un espace et le symbole euro. Si on applique tout "
  "de suite le type nombre entier, chaque case affiche Error. Power Query ne sait pas lire le symbole euro dans un "
  "nombre. La correction consiste à nettoyer le texte d'abord. On remplace le symbole euro par rien, puis l'espace par "
  "rien. Ensuite seulement, on applique le type nombre entier, et la somme donne quatre mille cinq cents euros.",
  "Changer le type trop tôt", etiquette="ERREUR FRÉQUENTE", couleur="or", image="john-prof-determine",
  poses=[("john-prof-montre", "mot:remplace")], bulle="Error !", a_bulle="mot:error"),
 carton("l2-retenir", RET, "Une information, un type, une ligne par enregistrement", [
   ("Fractionner la colonne par délimiteur", "mot:fractionner"),
   ("Supprimer les lignes vides, puis les doublons", "mot:doublons"),
   ("Remplacer les valeurs et uniformiser la casse", "mot:remplacer"),
   ("Nettoyer le texte avant de changer le type", "mot:avant")],
  "Retenons l'essentiel de cette leçon. On découpe une colonne mélangée avec Fractionner la colonne. On supprime les "
  "lignes vides, puis les doublons. On uniformise les textes avec la mise en forme et Remplacer les valeurs. Et on "
  "nettoie toujours le texte avant de changer le type d'une colonne.",
  image="john-prof-livre", apres=1.5, transition="pinceau"),
]
ecrire("lecon-2", "actu-basics-n6-lecon-2-fr", l2, commentaire=CMT.format(t="leçon 2 : nettoyer avec Power Query"))

# ======================================================================== leçon 3 : dépivoter, pivoter
LARGE = [["Région", "Janv", "Févr", "Mars"], ["Nord", "3 600", "2 000", "1 300"], ["Sud", "2 400", "1 000", "900"],
         ["Est", None, "1 500", "700"]]
LONG = [["Région", "Mois", "Prime"], ["Nord", "Janv", "3 600"], ["Nord", "Févr", "2 000"], ["Nord", "Mars", "1 300"],
        ["Sud", "Janv", "2 400"], ["Sud", "Févr", "1 000"], ["Sud", "Mars", "900"], ["Est", "Févr", "1 500"], ["Est", "Mars", "700"]]
MOIS_C = {"P-301": "Janv", "P-302": "Janv", "P-303": "Janv", "P-304": "Janv", "P-305": "Févr", "P-306": "Févr",
          "P-307": "Févr", "P-308": "Mars", "P-309": "Mars", "P-310": "Mars"}
LISTE = [["Produit", "Mois", "Prime"]] + [[p, MOIS_C[c], n(m)] for c, d, k, p, m in JAN + FEV + MAR]
CROISE = [["Produit", "Janv", "Févr", "Mars"], ["Auto", "1 200", "2 500", "1 300"], ["Santé", "4 000", "2 000", None],
          ["Habitation", "800", None, "1 600"]]
AVR = {"Nord": "1 100", "Est": "1 900"}
LONG_AVR = [LONG[0]] + LONG[1:4] + [["Nord", "Avr", "1 100"]] + LONG[4:9] + [["Est", "Avr", "1 900"]]
l3 = [
 carton("l3-definition", DEF, "Dépivoter transforme des colonnes en lignes, pivoter fait l'inverse", [
   ("Table au format long : une ligne par observation, une colonne par variable", "mot:long"),
   ("Dépivoter : les en-têtes Janv, Févr, Mars deviennent des valeurs d'une colonne Mois", "mot:dépivoter"),
   ("Pivoter : les valeurs d'une colonne deviennent des en-têtes, avec une agrégation", "mot:pivoter"),
   ("Les cases vides ne produisent aucune ligne", "mot:vides")],
  "Voici d'abord la définition. Une table est au format long quand chaque ligne contient une seule observation, et "
  "chaque colonne une seule variable. Dépivoter transforme des colonnes en lignes. Les en-têtes Janv, Févr et Mars "
  "deviennent des valeurs d'une nouvelle colonne, le mois. Pivoter fait exactement l'inverse. Les valeurs d'une colonne "
  "deviennent des en-têtes, et Power Query les agrège, par exemple avec une somme. Attention, lors d'un dépivotage, "
  "les cases vides ne produisent aucune ligne.", fondu=0),
 carton("l3-intuition", CLAIR, "Un mois, c'est une valeur, pas une colonne", [
   ("Chaque nouveau mois ajouterait une colonne à toutes les formules", "mot:ajouterait"),
   ("Au format long, un nouveau mois ajoute seulement des lignes", "mot:lignes")],
  "En clair, un mois est une valeur, comme Nord ou Auto. Si chaque mois a sa colonne, chaque nouveau mois ajouterait "
  "une colonne, et il faudrait modifier toutes les formules. Au format long, un nouveau mois ajoute seulement des "
  "lignes, et le tableau croisé les prend tout seul.", image="john-prof-neutre", transition="pinceau"),
 schema("l3-exemple-1", 4, 10, [
   {"valeurs": T(LARGE), "remplissages": {c: "jaune" for c in ("B1", "C1", "D1")}, "actif": "A1", "zone_nom": "A1",
    "formule": "Région", "note": PQ + "le tableau de la finance, un mois par colonne"},
   {"a": "mot:sélectionne", "remplissages": {f"A{k}": "bleu" for k in range(1, 5)},
    "note": "Clic droit sur Région > Dépivoter les autres colonnes"},
   {"a": "mot:attribut", "valeurs": T(LONG), "remplissages": {f"B{k}": "vert" for k in range(2, 10)},
    "note": "Attribut renommé Mois, Valeur renommé Prime"},
   {"a": "mot:huit", "calcul": "3 régions × 3 mois − 1 case vide = 8 lignes", "resultat": "Une ligne par région et par mois"}],
  "Voici un premier exemple. La finance envoie les primes par région, avec un mois par colonne. On sélectionne la "
  "colonne Région, puis, avec un clic droit, on choisit Dépivoter les autres colonnes. Power Query crée deux colonnes, "
  "Attribut et Valeur. On les renomme Mois et Prime. On obtient huit lignes. Trois régions fois trois mois donnent "
  "neuf, moins la case vide de l'Est en janvier.",
  "Dépivoter les autres colonnes", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:huit")], haut=40, fondu=0),
 schema("l3-exemple-2", 4, 11, [
   {"valeurs": T(LISTE), "actif": "B1", "zone_nom": "B1", "formule": "Mois", "remplissages": {"B1": "jaune"},
    "note": PQ + "les dix contrats, une ligne par contrat"},
   {"a": "mot:pivoter", "remplissages": {f"B{k}": "bleu" for k in range(1, 12)},
    "note": "Transformer > Pivoter la colonne : valeurs Prime, somme"},
   {"a": "mot:trois", "valeurs": T(CROISE), "remplissages": {"C3": "vert", "C2": "vert"},
    "formule": "Produit", "actif": "A1", "zone_nom": "A1", "note": "Une ligne par produit, une colonne par mois"},
   {"a": "mot:vide", "remplissages": {"D3": "jaune", "C4": "jaune"},
    "calcul": "Févr, Auto : 1 000 + 1 500 = 2 500", "resultat": "Pas de contrat, pas de valeur"}],
  "Passons au deuxième exemple, dans l'autre sens. La table contient les dix contrats, avec le produit, le mois et la "
  "prime. On sélectionne la colonne Mois, puis on clique sur Pivoter la colonne. On choisit Prime pour les valeurs, et "
  "la somme pour l'agrégation. Il reste trois lignes, une par produit. En février, l'auto donne mille plus mille cinq "
  "cents, soit deux mille cinq cents. Une case reste vide quand il n'y a aucun contrat, par exemple la santé en mars.",
  "Pivoter une colonne", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:vide")], haut=36),
 schema("l3-exemple-3", 3, 10, [
   {"valeurs": T(LONG), "actif": "A1", "zone_nom": "A1", "formule": "Région", "note": PQ + "la table longue de l'exemple 1"},
   {"a": "mot:regrouper", "remplissages": {f"A{k}": "bleu" for k in range(1, 10)},
    "note": "Accueil > Regrouper par : Région, somme de Prime"},
   {"a": "mot:nord", "valeurs": T([["Région", "Prime"], ["Nord", "6 900"], ["Sud", "4 300"], ["Est", "2 200"]]),
    "remplissages": {"B2": "vert"}, "actif": "B2", "zone_nom": "B2", "formule": "6900",
    "calcul": "3 600 + 2 000 + 1 300 = 6 900", "note": "Une ligne par région"},
   {"a": "mot:total", "remplissages": {"B2": "vert", "B3": "vert", "B4": "vert"},
    "calcul": "6 900 + 4 300 + 2 200 = 13 400", "resultat": "Le format long se résume en un clic"}],
  "Voici le troisième exemple. Une fois la table au format long, on peut la résumer directement dans Power Query. On "
  "clique sur Regrouper par, dans l'onglet Accueil. On regroupe par région, avec la somme de la prime. Pour le Nord, "
  "on additionne trois mille six cents, deux mille et mille trois cents, soit six mille neuf cents. Le Sud fait quatre "
  "mille trois cents, et l'Est deux mille deux cents. Le total vaut treize mille quatre cents euros, comme les dix "
  "contrats.",
  "Regrouper par région", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:total")], haut=40),
 schema("l3-erreur", 5, 11, [
   {"valeurs": T([r + [v] for r, v in zip(LARGE, ["Avr", "1 100", None, "1 900"])]), "actif": "E1", "zone_nom": "E1",
    "formule": "Avr", "remplissages": {"E1": "jaune"}, "note": "En avril, une colonne Avr arrive"},
   {"a": "mot:dépivoter", "note": "Étape écrite : Dépivoter les colonnes Janv, Févr, Mars"},
   {"a": "mot:reste", "faux": True, "valeurs": T([LONG[0] + ["Avr"]] + [r + [AVR.get(r[0])] for r in LONG[1:]]),
    "remplissages": {f"D{k}": "rouge" for k in range(1, 10)}, "note": "Avr reste une colonne, répétée sur chaque ligne"},
   {"a": "mot:autres", "faux": False, "valeurs": T(LONG_AVR), "remplissages": {c: "vert" for c in ("A5", "B5", "C5", "A11", "B11", "C11")},
    "actif": "B5", "zone_nom": "B5", "formule": "Avr",
    "note": "Sélectionner Région > Dépivoter les autres colonnes", "resultat": "Chaque nouveau mois devient des lignes"}],
  "Voici maintenant l'erreur fréquente. On a sélectionné les trois mois, puis cliqué sur Dépivoter les colonnes. "
  "L'étape a retenu les noms Janv, Févr et Mars. En avril, la finance ajoute une colonne Avr. Après l'actualisation, "
  "Avr reste une colonne à part, répétée sur chaque ligne. Les primes d'avril manquent dans la colonne Prime. La "
  "correction consiste à sélectionner la colonne Région, puis Dépivoter les autres colonnes. Chaque nouveau mois "
  "devient alors des lignes.",
  "Dépivoter les mauvaises colonnes", etiquette="ERREUR FRÉQUENTE", couleur="or", image="john-prof-determine",
  poses=[("john-prof-montre", "mot:autres")], bulle="Avr oublié !", a_bulle="mot:reste", haut=36),
 carton("l3-retenir", RET, "Le format long d'abord", [
   ("Sélectionner les colonnes fixes, puis Dépivoter les autres colonnes", "mot:fixes"),
   ("Renommer Attribut et Valeur", "mot:renommer"),
   ("Pivoter la colonne, avec une agrégation", "mot:pivoter"),
   ("Regrouper par pour résumer", "mot:regrouper")],
  "Retenons l'essentiel de cette leçon. On sélectionne les colonnes fixes, puis on choisit Dépivoter les autres "
  "colonnes. On pense à renommer ensuite Attribut et Valeur. Pour revenir à une table large, on utilise Pivoter la "
  "colonne, avec une agrégation. Et pour résumer une table longue, on utilise Regrouper par.", image="john-prof-livre", apres=1.5, transition="pinceau"),
]
ecrire("lecon-3", "actu-basics-n6-lecon-3-fr", l3, commentaire=CMT.format(t="leçon 3 : dépivoter et pivoter"))

# ======================================================================== leçon 4 : fusionner
TOUS = JAN + FEV + MAR
CP = [["Contrat", "Code", "Prime"]] + [[c, k, n(m)] for c, d, k, p, m in TOUS]
NOMS = {k: (nm, rg) for k, nm, rg in CONS}
FUS = [["Contrat", "Code", "Prime", "Nom", "Région"]] + [[c, k, n(m), NOMS[k][0], NOMS[k][1]] for c, d, k, p, m in TOUS]
l4 = [
 carton("l4-definition", DEF, "Fusionner ajoute à une table des colonnes d'une autre table, par une clé commune", [
   ("Accueil > Fusionner des requêtes, puis choisir la colonne clé dans les deux tables", "mot:clé"),
   ("Jointure externe gauche : toutes les lignes de la première table", "mot:gauche"),
   ("Jointure interne : seulement les lignes trouvées des deux côtés", "mot:interne"),
   ("Jointure anti gauche : les lignes de la première table sans correspondance", "mot:anti")],
  "Voici d'abord la définition. Fusionner des requêtes ajoute à une table des colonnes venues d'une autre table, grâce "
  "à une colonne commune, la clé. Dans l'onglet Accueil, on clique sur Fusionner des requêtes, et on choisit la colonne "
  "clé dans les deux tables. Le type de jointure dit quelles lignes on garde. La jointure externe gauche garde toutes "
  "les lignes de la première table. La jointure interne garde seulement les lignes trouvées des deux côtés. Et la "
  "jointure anti gauche garde les lignes de la première table qui n'ont aucune correspondance.", fondu=0),
 carton("l4-intuition", CLAIR, "Une RECHERCHEX faite une fois pour toute la colonne", [
   ("Le code du conseiller va chercher son nom et sa région", "mot:chercher"),
   ("Pas de formule à recopier, l'étape se rejoue", "mot:recopier")],
  "En clair, fusionner ressemble à la fonction RECHERCHEX du niveau quatre. Le code du conseiller va chercher son nom "
  "et sa région dans une autre table. Mais ici, il n'y a aucune formule à recopier. L'étape se rejoue à chaque "
  "actualisation.", image="john-prof-neutre", transition="pinceau"),
 schema("l4-exemple-1", 5, 11, [
   {"valeurs": T(CP), "actif": "B1", "zone_nom": "B1", "formule": "Code", "remplissages": {f"B{k}": "jaune" for k in range(1, 12)},
    "note": PQ + "la requête Contrats, dix lignes"},
   {"a": "mot:fusionner", "note": "Fusionner des requêtes : Code dans Contrats, Code dans Conseillers, externe gauche"},
   {"a": "mot:table", "valeurs": T([r + ["Conseillers"] if i == 0 else r + ["Table"] for i, r in enumerate(CP)]),
    "remplissages": {f"D{k}": "bleu" for k in range(2, 12)}, "note": "Une nouvelle colonne contient une table par ligne"},
   {"a": "mot:développe", "valeurs": T(FUS), "remplissages": {f"{c}{k}": "vert" for c in "DE" for k in range(2, 12)},
    "actif": "E2", "zone_nom": "E2", "formule": "Nord", "note": "Bouton Développer : cocher Nom et Région",
    "resultat": "Chaque contrat connaît son conseiller et sa région"}],
  "Voici un premier exemple. La requête Contrats contient dix lignes, avec le code du conseiller. On clique sur "
  "Fusionner des requêtes. En haut, on choisit Contrats et la colonne Code. En bas, Conseillers et sa colonne Code. "
  "On garde la jointure externe gauche. Power Query ajoute une colonne où chaque ligne contient une petite table. On "
  "clique sur le bouton à double flèche, et on développe seulement Nom et Région. Chaque contrat connaît maintenant "
  "son conseiller et sa région.",
  "Fusionner deux requêtes", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:développe")], haut=36, fondu=0),
 schema("l4-exemple-2", 5, 11, [
   {"valeurs": T(FUS), "actif": "E1", "zone_nom": "E1", "formule": "Région", "remplissages": {f"E{k}": "jaune" for k in range(1, 12)},
    "note": PQ + "la table fusionnée de l'exemple 1"},
   {"a": "mot:regrouper", "note": "Accueil > Regrouper par : Région, somme de Prime"},
   {"a": "mot:nord", "valeurs": T([["Région", "Prime"], ["Nord", "6 900"], ["Sud", "4 300"], ["Est", "2 200"]]),
    "remplissages": {"B2": "vert"}, "actif": "B2", "zone_nom": "B2", "formule": "6900",
    "calcul": "C01 : 1 200 + 1 600 + 1 300 = 4 100 · C03 : 800 + 2 000 = 2 800", "note": "Awa et Chloé sont au Nord"},
   {"a": "mot:total", "remplissages": {"B2": "vert", "B3": "vert", "B4": "vert"},
    "calcul": "4 100 + 2 800 = 6 900 · 6 900 + 4 300 + 2 200 = 13 400", "resultat": "Les primes par région, sans formule"}],
  "Passons au deuxième exemple. On part de la table fusionnée, et on clique sur Regrouper par. On regroupe par région, "
  "avec la somme de la prime. Le Nord réunit deux conseillers. Awa a trois contrats, pour quatre mille cent euros. "
  "Chloé en a deux, pour deux mille huit cents euros. Le Nord fait donc six mille neuf cents euros. Le total des trois "
  "régions redonne treize mille quatre cents euros.",
  "Résumer par région", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:total")], haut=36),
 schema("l4-exemple-3", 3, 7, [
   {"valeurs": T([["Code", "Nom", "Région"]] + [list(c) for c in CONS]), "actif": "A6", "zone_nom": "A6", "formule": "C05",
    "remplissages": {c: "jaune" for c in ("A6", "B6", "C6")}, "note": PQ + "Emma, C05, vient d'arriver"},
   {"a": "mot:anti", "note": "Fusionner : Conseillers d'abord, Contrats ensuite, jointure anti gauche"},
   {"a": "mot:emma", "valeurs": T([["Code", "Nom", "Région"], ["C05", "Emma", "Sud"]]), "actif": "B2", "zone_nom": "B2",
    "formule": "Emma", "remplissages": {c: "vert" for c in ("A2", "B2", "C2")},
    "resultat": "Les conseillers sans aucun contrat"}],
  "Voici le troisième exemple. Le directeur veut savoir quels conseillers n'ont signé aucun contrat. Cette fois, on "
  "fusionne en partant des conseillers, avec les contrats en second. On choisit la jointure anti gauche. Elle garde "
  "les conseillers dont le code ne se trouve dans aucun contrat. Il reste une seule ligne, Emma, arrivée en mars, qui "
  "n'a pas encore de contrat.",
  "Trouver ce qui manque", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:emma")]),
 schema("l4-erreur", 5, 6, [
   {"valeurs": T([FUS[0][:3] + ["Nom", "Région"], ["P-303", "c03 ", "800", "null", "null"], ["P-307", "C03", "2 000", "Chloé", "Nord"]]),
    "actif": "B2", "zone_nom": "B2", "formule": "c03 ", "remplissages": {"D2": "rouge", "E2": "rouge", "B2": "jaune"},
    "note": "Le code a été saisi en minuscules, avec une espace"},
   {"a": "mot:null", "faux": True},
   {"a": "mot:supprimer", "faux": False, "valeurs": T([FUS[0], ["P-303", "C03", "800", "Chloé", "Nord"], ["P-307", "C03", "2 000", "Chloé", "Nord"]]),
    "formule": "C03", "remplissages": {"B2": "vert"}, "note": "Avant la fusion : Format > Supprimer les espaces, puis MAJUSCULES"},
   {"a": "mot:retrouve", "remplissages": {"B2": "vert", "D2": "vert", "E2": "vert"},
    "resultat": "Des clés identiques, caractère par caractère"}],
  "Voici maintenant l'erreur fréquente. Dans un fichier, le code a été saisi en minuscules, avec une espace à la fin. "
  "Pour Power Query, ce n'est pas le même code. La fusion ne trouve rien, et affiche null pour le nom et la région. "
  "La correction se fait avant la fusion. On sélectionne la colonne Code, puis Format, et Supprimer les espaces. Puis "
  "on met le code en majuscules. Le contrat retrouve Chloé et le Nord.",
  "Des clés qui ne se ressemblent pas", etiquette="ERREUR FRÉQUENTE", couleur="or", image="john-prof-determine",
  poses=[("john-prof-montre", "mot:supprimer")], bulle="null ?", a_bulle="mot:null"),
 carton("l4-retenir", RET, "Une clé propre, puis le bon type de jointure", [
   ("Fusionner des requêtes, puis développer les colonnes utiles", "mot:développer"),
   ("Externe gauche pour compléter, anti gauche pour trouver les absents", "mot:absents"),
   ("Nettoyer la clé : espaces et majuscules", "mot:espaces")],
  "Retenons l'essentiel de cette leçon. On fusionne des requêtes par une clé, puis on pense à développer seulement les "
  "colonnes utiles. La jointure externe gauche complète une table, et la jointure anti gauche trouve les absents. Et "
  "avant de fusionner, on nettoie la clé, en retirant les espaces et en uniformisant les majuscules.",
  image="john-prof-livre", apres=1.5, transition="pinceau"),
]
ecrire("lecon-4", "actu-basics-n6-lecon-4-fr", l4, commentaire=CMT.format(t="leçon 4 : fusionner des requêtes"))

# ======================================================================== leçon 5 : ajouter, dossier
AVRIL = [("P-311", "06/04/2026", "C03", "Auto", 1100), ("P-312", "13/04/2026", "C04", "Santé", 1900)]
SRC = lambda L, f: [[f, c, n(m)] for c, d, k, p, m in L]
l5 = [
 carton("l5-definition", DEF, "Ajouter empile des tables qui ont les mêmes colonnes", [
   ("Accueil > Ajouter des requêtes : les lignes de la deuxième table viennent sous la première", "mot:ajouter"),
   ("Les colonnes sont associées par leur nom, pas par leur position", "mot:nom"),
   ("Obtenir des données > À partir d'un dossier : tous les fichiers du dossier, empilés", "mot:dossier"),
   ("Un nouveau fichier dans le dossier entre à la prochaine actualisation", "mot:actualisation")],
  "Voici d'abord la définition. Ajouter des requêtes empile des tables qui ont les mêmes colonnes. Les lignes de la "
  "deuxième table viennent sous celles de la première. Power Query associe les colonnes par leur nom, et non par leur "
  "position. Pour empiler tous les fichiers d'un dossier, on utilise Obtenir des données, À partir d'un dossier. Un "
  "nouveau fichier déposé dans ce dossier entre alors à la prochaine actualisation.", fondu=0),
 carton("l5-intuition", CLAIR, "Fusionner élargit, ajouter allonge", [
   ("Fusionner ajoute des colonnes à droite", "mot:droite"),
   ("Ajouter ajoute des lignes en dessous", "mot:dessous")],
  "En clair, fusionner et ajouter ne font pas la même chose. Fusionner ajoute des colonnes à droite, comme à la leçon "
  "quatre. Ajouter ajoute des lignes en dessous, pour réunir les mois dans une seule table.",
  image="john-prof-neutre", transition="pinceau"),
 schema("l5-exemple-1", 3, 9, [
   {"valeurs": T([["Contrat", "Code", "Prime"]] + [[c, k, n(m)] for c, d, k, p, m in JAN]), "actif": "A1", "zone_nom": "A1",
    "formule": "Contrat", "remplissages": {f"{c}{k}": "bleu" for c in "ABC" for k in range(2, 6)}, "note": PQ + "requête Janvier, quatre lignes"},
   {"a": "mot:ajouter", "note": "Accueil > Ajouter des requêtes : Janvier, puis Février"},
   {"a": "mot:dessous", "valeurs": T([["Contrat", "Code", "Prime"]] + [[c, k, n(m)] for c, d, k, p, m in JAN + FEV]),
    "remplissages": {**{f"{c}{k}": "bleu" for c in "ABC" for k in range(2, 6)}, **{f"{c}{k}": "vert" for c in "ABC" for k in range(6, 9)}},
    "note": "Les trois contrats de février viennent dessous"},
   {"a": "mot:sept", "calcul": "6 000 + 4 500 = 10 500 €", "resultat": "Quatre lignes plus trois lignes, sept lignes"}],
  "Voici un premier exemple. On a deux requêtes, Janvier avec quatre contrats, et Février avec trois contrats. On "
  "clique sur Ajouter des requêtes, et on choisit Janvier, puis Février. Les lignes de février viennent dessous. La "
  "nouvelle table a sept lignes, et ses primes font six mille plus quatre mille cinq cents, soit dix mille cinq cents "
  "euros.",
  "Ajouter deux requêtes", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:sept")], haut=40, fondu=0),
 schema("l5-exemple-2", 3, 11, [
   {"valeurs": T([["Nom du fichier", "Taille", "Date"], ["2026-01.csv", "1 ko", "31/01/2026"],
    ["2026-02.csv", "1 ko", "28/02/2026"], ["2026-03.csv", "1 ko", "31/03/2026"]]), "actif": "A2", "zone_nom": "A2",
    "formule": "2026-01.csv", "note": "Obtenir des données > À partir d'un dossier : Contrats 2026"},
   {"a": "mot:combiner", "note": "Combiner et transformer les données : le premier fichier sert d'exemple"},
   {"a": "mot:source.name", "valeurs": T([["Source.Name", "Contrat", "Prime"]] + SRC(JAN, "2026-01.csv") + SRC(FEV, "2026-02.csv") + SRC(MAR, "2026-03.csv")),
    "remplissages": {f"A{k}": "bleu" for k in range(2, 12)}, "actif": "A2", "formule": "2026-01.csv",
    "note": "Une colonne Source.Name dit de quel fichier vient chaque ligne"},
   {"a": "mot:treize", "calcul": "6 000 + 4 500 + 2 900 = 13 400 €", "resultat": "Trois fichiers, une seule table de dix lignes"}],
  "Passons au deuxième exemple. Les fichiers mensuels sont rangés dans un dossier, Contrats 2026. On clique sur "
  "Obtenir des données, À partir d'un dossier, et on choisit ce dossier. Power Query liste les trois fichiers. On "
  "clique sur Combiner et transformer les données. Le premier fichier sert d'exemple, et ses étapes s'appliquent à "
  "tous les autres. La colonne Source.Name indique de quel fichier vient chaque ligne. On obtient dix lignes, et "
  "treize mille quatre cents euros de primes.",
  "Combiner un dossier", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:treize")], haut=36),
 schema("l5-exemple-3", 3, 13, [
   {"valeurs": T([["Source.Name", "Contrat", "Prime"]] + SRC(JAN, "2026-01.csv") + SRC(FEV, "2026-02.csv") + SRC(MAR, "2026-03.csv")),
    "actif": "A1", "zone_nom": "A1", "formule": "Source.Name", "note": "Le fichier 2026-04.csv est déposé dans le dossier"},
   {"a": "mot:actualiser", "note": "Données > Actualiser tout"},
   {"a": "mot:douze", "valeurs": T([["Source.Name", "Contrat", "Prime"]] + SRC(JAN, "2026-01.csv") + SRC(FEV, "2026-02.csv") + SRC(MAR, "2026-03.csv") + SRC(AVRIL, "2026-04.csv")),
    "remplissages": {f"{c}{k}": "vert" for c in "ABC" for k in (12, 13)}, "actif": "C13", "zone_nom": "C13", "formule": "1900",
    "calcul": "13 400 + 1 100 + 1 900 = 16 400 €", "resultat": "Avril est entré sans rien refaire"}],
  "Voici le troisième exemple, celui qui fait gagner le plus de temps. Début mai, le fichier d'avril arrive. On le "
  "dépose simplement dans le dossier Contrats 2026. Dans Excel, on clique sur Actualiser tout, dans l'onglet Données. "
  "Power Query rejoue toutes les étapes. La table passe à douze lignes, avec les deux contrats d'avril. Le total vaut "
  "treize mille quatre cents, plus mille cent, plus mille neuf cents, soit seize mille quatre cents euros.",
  "Un nouveau fichier chaque mois", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:douze")], haut=32),
 schema("l5-erreur", 4, 7, [
   {"valeurs": T([["Source.Name", "Contrat", "Prime", "Montant"], ["2026-03.csv", "P-309", "1 300", "null"], ["2026-03.csv", "P-310", "900", "null"],
    ["2026-04.csv", "P-311", "null", "1 100"], ["2026-04.csv", "P-312", "null", "1 900"]]), "actif": "D1", "zone_nom": "D1", "formule": "Montant",
    "remplissages": {"D1": "jaune"}, "note": "Dans le fichier d'avril, la colonne s'appelle Montant"},
   {"a": "mot:null", "faux": True, "remplissages": {"C4": "rouge", "C5": "rouge", "D1": "jaune"}},
   {"a": "mot:renomme", "faux": False, "valeurs": T([["Source.Name", "Contrat", "Prime"], ["2026-03.csv", "P-309", "1 300"], ["2026-03.csv", "P-310", "900"],
    ["2026-04.csv", "P-311", "1 100"], ["2026-04.csv", "P-312", "1 900"]]), "remplissages": {"C4": "vert", "C5": "vert"}, "actif": "C1",
    "zone_nom": "C1", "formule": "Prime", "note": "Corriger l'en-tête du fichier, ou renommer Montant en Prime"},
   {"a": "mot:seize", "calcul": "13 400 + 1 100 + 1 900 = 16 400 €", "resultat": "Les mêmes noms de colonnes dans tous les fichiers"}],
  "Voici maintenant l'erreur fréquente. Dans le fichier d'avril, quelqu'un a appelé la colonne Montant au lieu de "
  "Prime. Comme Power Query associe les colonnes par leur nom, il crée une colonne Montant à part. Les contrats "
  "d'avril ont null dans la colonne Prime, et le total reste à treize mille quatre cents euros. La correction est "
  "simple. On corrige l'en-tête du fichier, ou bien on renomme Montant en Prime dans la requête d'exemple. Le total "
  "remonte à seize mille quatre cents euros.",
  "Un en-tête différent", etiquette="ERREUR FRÉQUENTE", couleur="or", image="john-prof-determine",
  poses=[("john-prof-montre", "mot:renomme")], bulle="Prime vide !", a_bulle="mot:null"),
 carton("l5-retenir", RET, "Un dossier, des fichiers identiques, un clic", [
   ("Ajouter des requêtes pour empiler deux tables", "mot:empiler"),
   ("À partir d'un dossier, puis Combiner et transformer", "mot:combiner"),
   ("Déposer le nouveau fichier, puis Actualiser tout", "mot:déposer"),
   ("Mêmes noms de colonnes dans tous les fichiers", "mot:noms")],
  "Retenons l'essentiel de cette leçon. On utilise Ajouter des requêtes pour empiler deux tables. Pour un dossier "
  "entier, on choisit À partir d'un dossier, puis Combiner et transformer. Chaque mois, il suffit de déposer le "
  "nouveau fichier, puis de cliquer sur Actualiser tout. Et tous les fichiers doivent garder les mêmes noms de "
  "colonnes.", image="john-prof-livre", apres=1.5, transition="pinceau"),
]
ecrire("lecon-5", "actu-basics-n6-lecon-5-fr", l5, commentaire=CMT.format(t="leçon 5 : ajouter des requêtes et combiner un dossier"))

# ======================================================================== leçon 6 : colonne conditionnelle, paramètre
TR = lambda m: "Gros" if m >= 2000 else ("Moyen" if m >= 1000 else "Petit")
TRANCHE = [["Contrat", "Prime", "Tranche"]] + [[c, n(m), TR(m)] for c, d, k, p, m in TOUS]
COUL = {"Gros": "vert", "Moyen": "bleu", "Petit": "gris"}
COMM = [["Contrat", "Prime", "Commission"]] + [[c, n(m), n(m // 10)] for c, d, k, p, m in TOUS]
l6 = [
 carton("l6-definition", DEF, "Une colonne conditionnelle teste des règles dans l'ordre, un paramètre stocke une valeur réutilisable", [
   ("Ajouter une colonne > Colonne conditionnelle : si… alors… sinon", "mot:conditionnelle"),
   ("Les règles sont testées de haut en bas, la première vraie l'emporte", "mot:l'emporte"),
   ("Accueil > Gérer les paramètres : une valeur nommée, utilisée par les étapes", "mot:paramètre"),
   ("Colonne personnalisée : un calcul sur chaque ligne, comme [Prime] × Taux", "mot:personnalisée")],
  "Voici d'abord la définition. Une colonne conditionnelle se crée dans l'onglet Ajouter une colonne. On écrit des "
  "règles de la forme si, alors, sinon. Power Query teste les règles de haut en bas, et la première règle vraie "
  "l'emporte. Un paramètre est une valeur nommée, créée avec Gérer les paramètres, que les étapes peuvent utiliser. "
  "Enfin, une colonne personnalisée fait un calcul sur chaque ligne, par exemple la prime multipliée par le taux.", fondu=0),
 carton("l6-intuition", CLAIR, "Les règles de gestion écrites une seule fois", [
   ("Changer le taux à un seul endroit change tout le calcul", "mot:endroit"),
   ("La règle s'applique aussi aux contrats des mois suivants", "mot:suivants")],
  "En clair, on écrit les règles de gestion une seule fois. Si le taux de commission change, on le modifie à un seul "
  "endroit, et tout le calcul suit. Et la même règle s'applique aux contrats des mois suivants.",
  image="john-prof-neutre", transition="pinceau"),
 schema("l6-exemple-1", 3, 11, [
   {"valeurs": T([r[:2] for r in TRANCHE]), "actif": "B1", "zone_nom": "B1", "formule": "Prime", "note": PQ + "les dix contrats"},
   {"a": "mot:conditionnelle", "note": "Si Prime ≥ 2 000 alors Gros · sinon si Prime ≥ 1 000 alors Moyen · sinon Petit"},
   {"a": "mot:gros#2", "valeurs": T(TRANCHE), "remplissages": {f"C{i + 2}": COUL[TR(m)] for i, (c, d, k, p, m) in enumerate(TOUS)},
    "note": "La colonne Tranche est calculée pour chaque ligne"},
   {"a": "mot:compte", "calcul": "Gros : 2 · Moyen : 5 · Petit : 3 · 2 + 5 + 3 = 10", "resultat": "Chaque contrat a sa tranche"}],
  "Voici un premier exemple. La direction classe les contrats en trois tranches. On clique sur Colonne conditionnelle, "
  "dans l'onglet Ajouter une colonne. Première règle, si la prime est supérieure ou égale à deux mille, alors Gros. "
  "Deuxième règle, si elle est supérieure ou égale à mille, alors Moyen. Sinon, le contrat est Petit. Le contrat P-302, à deux mille "
  "quatre cents, est un gros contrat. On compte deux gros, cinq moyens et trois petits, soit les dix contrats.",
  "Classer avec une colonne conditionnelle", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:compte")], haut=36, fondu=0),
 schema("l6-exemple-2", 3, 11, [
   {"valeurs": T([r[:2] for r in COMM]), "actif": "A1", "zone_nom": "A1", "formule": "", "note": "Gérer les paramètres > Nouveau : Taux, nombre décimal, 0,10"},
   {"a": "mot:personnalisée", "note": "Colonne personnalisée : Commission = [Prime] × Taux"},
   {"a": "mot:vingt", "valeurs": T(COMM), "remplissages": {f"C{k}": "vert" for k in range(2, 12)}, "actif": "C2", "zone_nom": "C2",
    "formule": "= [Prime] × Taux", "calcul": "1 200 × 0,10 = 120", "note": "Un calcul par ligne"},
   {"a": "mot:douze", "calcul": "13 400 × 0,10 = 1 340 € · avec 0,12 : 13 400 × 0,12 = 1 608 €",
    "resultat": "Le taux change à un seul endroit"}],
  "Passons au deuxième exemple. La commission des conseillers vaut dix pour cent de la prime. On crée d'abord un "
  "paramètre, avec Gérer les paramètres. On l'appelle Taux, et on lui donne la valeur zéro virgule dix. Puis on ajoute "
  "une colonne personnalisée, la prime multipliée par Taux. Pour P-301, mille deux cents fois zéro virgule dix donnent "
  "cent vingt euros. Au total, les commissions font mille trois cent quarante euros. Si le taux passe à douze pour "
  "cent, on change seulement le paramètre, et le total devient mille six cent huit euros.",
  "Un paramètre pour le taux", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:douze")], haut=36),
 schema("l6-exemple-3", 3, 4, [
   {"valeurs": T([["Tranche", "Contrats", "Commission"], ["Gros", "2", "440"], ["Moyen", "5", "660"], ["Petit", "3", "240"]]),
    "actif": "A1", "zone_nom": "A1", "formule": "Tranche", "note": "Requête Résumé, chargée dans une feuille"},
   {"a": "mot:actualiser", "note": "Fichier d'avril déposé · Données > Actualiser tout"},
   {"a": "mot:moyen#2", "valeurs": T([["Tranche", "Contrats", "Commission"], ["Gros", "2", "440"], ["Moyen", "7", "960"], ["Petit", "3", "240"]]),
    "remplissages": {"B3": "vert", "C3": "vert"}, "actif": "C3", "zone_nom": "C3", "formule": "960",
    "calcul": "660 + 110 + 190 = 960", "resultat": "Tranche et commission calculées pour avril aussi"}],
  "Voici le troisième exemple. La requête Résumé regroupe les contrats par tranche, avec leur nombre et leur "
  "commission. On dépose le fichier d'avril dans le dossier, puis on clique sur Actualiser tout. P-311, à mille cent "
  "euros, et P-312, à mille neuf cents euros, entrent dans la tranche Moyen. La tranche Moyen passe à sept contrats, "
  "et sa commission à six cent soixante, plus cent dix, plus cent quatre-vingt-dix, soit neuf cent soixante euros.",
  "Tout se recalcule", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:sept")]),
 schema("l6-erreur", 4, 5, [
   {"valeurs": T([["Ordre", "Si Prime ≥", "Alors", "Contrats"], ["1", "1 000", "Moyen", "7"], ["2", "2 000", "Gros", "0"],
    ["Sinon", None, "Petit", "3"]]), "actif": "B2", "zone_nom": "B2", "formule": "1000", "remplissages": {"B2": "jaune", "C2": "jaune"},
    "note": "La règle la plus large est en premier"},
   {"a": "mot:jamais", "faux": True, "remplissages": {"C3": "rouge", "D3": "rouge"}},
   {"a": "mot:monter", "faux": False, "valeurs": T([["Ordre", "Si Prime ≥", "Alors", "Contrats"], ["1", "2 000", "Gros", "2"],
    ["2", "1 000", "Moyen", "5"], ["Sinon", None, "Petit", "3"]]), "remplissages": {"B2": "vert", "C2": "vert", "D2": "vert", "D3": "vert"},
    "formule": "2000", "note": "Flèche Monter : la règle la plus stricte d'abord", "resultat": "De la règle la plus stricte à la plus large"}],
  "Voici maintenant l'erreur fréquente. On a écrit la règle Moyen avant la règle Gros. Le contrat P-302, à deux mille "
  "quatre cents euros, est d'abord testé avec la règle Moyen, qui est vraie. Power Query s'arrête là. La règle Gros "
  "n'est donc jamais atteinte, et on obtient zéro gros contrat et sept moyens. La correction consiste à cliquer sur la "
  "flèche Monter, pour placer la règle la plus stricte en premier.",
  "Les règles dans le mauvais ordre", etiquette="ERREUR FRÉQUENTE", couleur="or", image="john-prof-determine",
  poses=[("john-prof-montre", "mot:monter")], bulle="Zéro gros ?", a_bulle="mot:jamais"),
 carton("l6-retenir", RET, "Des règles écrites une fois, recalculées à chaque actualisation", [
   ("Colonne conditionnelle : de la règle la plus stricte à la plus large", "mot:stricte"),
   ("Un paramètre pour chaque valeur qui peut changer", "mot:changer"),
   ("Colonne personnalisée pour un calcul par ligne", "mot:ligne"),
   ("Actualiser tout recalcule l'ensemble", "mot:recalcule")],
  "Retenons l'essentiel de cette leçon. Dans une colonne conditionnelle, on écrit les règles de la plus stricte à la "
  "plus large. On crée un paramètre pour chaque valeur qui peut changer, comme un taux. Une colonne personnalisée fait "
  "un calcul sur chaque ligne. Et Actualiser tout recalcule l'ensemble, nouveaux contrats compris.",
  image="john-prof-livre", apres=1.5, transition="pinceau"),
]
ecrire("lecon-6", "actu-basics-n6-lecon-6-fr", l6, commentaire=CMT.format(t="leçon 6 : colonnes conditionnelles et paramètres"))
