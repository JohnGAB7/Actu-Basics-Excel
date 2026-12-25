#!/usr/bin/env python3
"""Écrit exercices-fr.yaml du Niveau 6 « Power Query » : six exercices (un par leçon), le projet, le résumé et la clôture.
DEC-058 : énoncé complet à l'écran d'abord (cases de réponse vides), puis la correction ne complète que la partie manquante.
Tous les nombres sont recalculés dans verifier.py. Données fictives (entreprise fictive Actu-Basics Assurance)."""
from n6 import T, carton, schema, ecrire, ENTETE_G
from ecrire_fr import JAN, FEV, MAR, AVRIL, CONS, n

CMT = ("# Excel Niveau 6 — exercices gradués, projet de niveau, résumé et clôture (FR). Généré par ecrire_ex.py.\n"
       "# DEC-058 : énoncé complet d'abord, la correction ne complète que les cases vides. Chiffres recalculés par verifier.py.\n"
       "# Un exercice par leçon, dans l'ordre 1 à 6 (vidéos fusionnées : leçon k + exercice k). Données fictives.\n")


def enonce(id_, cols, lignes, etat, voix, titre, n_ex, **kw):
    s = schema(id_, cols, lignes, [etat], voix, titre, image="john-prof-invite", etiquette=f"EXERCICE {n_ex}",
               bulle="Pause !", a_bulle="mot:pause", apres=6, **kw)
    s["compte_a_rebours"] = True
    return s


def correction(id_, cols, lignes, etats, voix, titre, n_ex, pouce, **kw):
    return schema(id_, cols, lignes, etats, voix, "Correction · " + titre, etiquette=f"EXERCICE {n_ex}", couleur="or",
                  poses=[("john-prof-pouce", pouce)], apres=2.0, fondu=0, **kw)


def plus(base, **cases):
    return dict(base, **cases)


seq = [
 {"id": "ex-00-titre", "type": "chapitre", "numero": 7, "etapes": ["1", "2", "3", "4", "5", "6", "EX"],
  "surtitre": "DERNIÈRE ÉTAPE", "titre": "Exercices et projet de niveau",
  "detail": "Six exercices du plus simple au type examen, puis un projet complet", "duree_min": 4, "fondu": 0,
  "son": "jingle", "zoom_continu": True, "perso": {"image": "john-prof-pouce"}},
 carton("ex-00-methode", "MÉTHODE", "Lis l'énoncé, mets pause, cherche, puis compare", None,
  "Place maintenant aux exercices. Il y en a six, du plus simple au type examen, puis un projet qui répond à la "
  "question du début. Ils utilisent les contrats des leçons. Pour chacun, lis l'énoncé, mets la vidéo en pause et "
  "cherche avant de regarder la correction.", image="john-prof-neutre",
  detail="Six exercices gradués, puis le projet du Niveau 6. Toutes les données sont fictives."),
]

# ---------------------------------------------------------------- exercice 1 : importer (ligne de titre)
E1 = T([["Export 28/02", "Column2", "Column3"], ["Contrat", "Code", "Prime"], ["P-305", "C02", "1000"],
        ["P-306", "C04", "1500"], ["P-307", "C03", "2000"], ["Étape", "Action", None], ["1", None, None],
        ["2", None, None], ["3", None, None], ["Total", None, None]])
seq += [
 enonce("ex-01-enonce", 3, 10, {"valeurs": E1, "actif": "B7", "zone_nom": "B7", "formule": "",
  "note": "Quelles trois étapes, dans quel ordre ? Quel total ?"},
  "Commençons par le premier exercice. On importe le fichier de février, et Power Query affiche cet aperçu. Quelles "
  "trois étapes faut-il appliquer, et dans quel ordre, pour obtenir un tableau propre ? Et quel est le total des "
  "primes ? Mets la vidéo en pause et cherche.", "Un fichier qui commence mal", 1, haut=38),
 correction("ex-01-correction", 3, 10, [
   {"valeurs": E1, "actif": "B7", "zone_nom": "B7", "formule": ""},
   {"a": "mot:supprime", "valeurs": plus(E1, B7="Supprimer 1re ligne"), "remplissages": {"A1": "rouge", "B7": "vert"}},
   {"a": "mot:en-têtes", "valeurs": plus(E1, B7="Supprimer 1re ligne", B8="En-têtes promus"),
    "remplissages": {"B8": "vert", "A2": "bleu", "B2": "bleu", "C2": "bleu"}},
   {"a": "mot:type", "valeurs": plus(E1, B7="Supprimer 1re ligne", B8="En-têtes promus",
    B9="Prime en nombre", B10="4 500 €"), "remplissages": {"B9": "vert", "B10": "vert"},
    "calcul": "1 000 + 1 500 + 2 000 = 4 500 €", "resultat": "Supprimer, promouvoir, puis typer"}],
  "Voici maintenant la correction. D'abord, on supprime une ligne du haut, celle du titre de l'export. Ensuite, on "
  "utilise la première ligne pour les en-têtes. Enfin, on change le type de la prime en nombre. Le total vaut mille "
  "plus mille cinq cents plus deux mille, soit quatre mille cinq cents euros, comme le mois de février.",
  "supprimer, promouvoir, typer", 1, "mot:type", haut=38),
]

# ---------------------------------------------------------------- exercice 2 : nettoyer
E2 = T([["Contrat", "Code-Produit", "Prime"], ["P-308", "C04-HABITATION", "700 €"], [None], ["P-309", "C01-AUTO", "1 300 €"],
        ["P-309", "C01-AUTO", "1 300 €"], ["P-310", "C02-HABITATION", "900 €"], [None], ["Lignes restantes", None, None],
        ["Total des primes", None, None]])
seq += [
 enonce("ex-02-enonce", 3, 9, {"valeurs": E2, "actif": "B8", "zone_nom": "B8", "formule": "",
  "note": "Quelles transformations ? Combien de lignes ? Quel total ?"},
  "Passons au deuxième exercice, avec l'export brut de mars. Quelles transformations faut-il pour obtenir une table "
  "propre et utilisable ? Combien de lignes restera-t-il, et quel sera le total des primes ? Mets la vidéo en pause "
  "et cherche.", "L'export brut de mars", 2, haut=40),
 correction("ex-02-correction", 3, 9, [
   {"valeurs": E2, "actif": "B8", "zone_nom": "B8", "formule": ""},
   {"a": "mot:fractionne", "remplissages": {f"B{k}": "bleu" for k in (2, 4, 5, 6)}, "note": "Fractionner Code-Produit par « - »"},
   {"a": "mot:doublon", "remplissages": {"A3": "rouge", "B3": "rouge", "C3": "rouge", "A5": "rouge", "B5": "rouge", "C5": "rouge"},
    "valeurs": plus(E2, B8="3"), "note": "Supprimer les lignes vides, puis les doublons"},
   {"a": "mot:euro", "valeurs": plus(E2, B8="3", B9="2 900 €"), "remplissages": {"B8": "vert", "B9": "vert"},
    "calcul": "700 + 1 300 + 900 = 2 900 €", "resultat": "Trois contrats, 2 900 €"}],
  "Voici maintenant la correction. On fractionne la colonne Code-Produit au tiret, puis on met les produits en "
  "majuscule à chaque mot. On supprime la ligne vide, puis le doublon de P-309. On remplace le symbole euro et "
  "l'espace par rien, et on applique le type nombre entier. Il reste trois lignes, pour sept cents plus mille trois "
  "cents plus neuf cents, soit deux mille neuf cents euros.",
  "nettoyer, puis typer", 2, "mot:euro", haut=40),
]

# ---------------------------------------------------------------- exercice 3 : dépivoter, regrouper
E3 = T([["Produit", "Janv", "Févr", "Mars"], ["Auto", "1 200", "2 500", "1 300"], ["Santé", "4 000", "2 000", None],
        ["Habitation", "800", None, "1 600"], [None], ["Lignes après", None], ["Mois", "Janv", "Févr", "Mars"], ["Somme", None]])
seq += [
 enonce("ex-03-enonce", 4, 8, {"valeurs": E3, "actif": "B6", "zone_nom": "B6", "formule": "",
  "note": "Dépivoter les autres colonnes, puis regrouper par Mois"},
  "Voici le troisième exercice. On dépivote ce tableau, en sélectionnant Produit puis Dépivoter les autres colonnes. "
  "Combien de lignes obtient-on ? Puis on regroupe par mois, avec la somme des primes. Quelles sont les trois sommes ? "
  "Mets la vidéo en pause et cherche.", "Du large au long", 3),
 correction("ex-03-correction", 4, 8, [
   {"valeurs": E3, "actif": "B6", "zone_nom": "B6", "formule": ""},
   {"a": "mot:sept", "valeurs": plus(E3, B6="7"), "remplissages": {"B6": "vert", "D3": "jaune", "C4": "jaune"},
    "calcul": "3 produits × 3 mois − 2 cases vides = 7 lignes"},
   {"a": "mot:janvier", "valeurs": plus(E3, B6="7", B8="6 000"), "remplissages": {"B8": "vert"},
    "calcul": "Janv : 1 200 + 4 000 + 800 = 6 000"},
   {"a": "mot:mars", "valeurs": plus(E3, B6="7", B8="6 000", C8="4 500", D8="2 900"), "remplissages": {"C8": "vert", "D8": "vert"},
    "calcul": "Févr : 2 500 + 2 000 = 4 500 · Mars : 1 300 + 1 600 = 2 900", "resultat": "6 000 + 4 500 + 2 900 = 13 400"}],
  "Voici maintenant la correction. Trois produits fois trois mois donnent neuf cases, mais les deux cases vides ne "
  "produisent aucune ligne. On obtient donc sept lignes. En regroupant par mois, janvier fait mille deux cents plus "
  "quatre mille plus huit cents, soit six mille. Février fait quatre mille cinq cents, et mars deux mille neuf cents. "
  "Au total, treize mille quatre cents euros.",
  "dépivoter, puis regrouper", 3, "mot:total"),
]

# ---------------------------------------------------------------- exercice 4 : fusionner (clé sale)
E4 = T([["Contrat", "Code", "Prime", "Nom", "Région"], ["P-305", "C02", "1 000"], ["P-306", "C04", "1 500"], ["P-307", "C03", "2 000"],
        ["P-308", "c04 ", "700"], [None], ["Total Est", None]])
seq += [
 enonce("ex-04-enonce", 5, 7, {"valeurs": E4, "actif": "D2", "zone_nom": "D2", "formule": "",
  "note": "Fusion externe gauche avec Conseillers · le code de P-308 est « c04 »"},
  "Voici le quatrième exercice, de type examen. On fusionne ces contrats avec la table des conseillers, par le code, en "
  "jointure externe gauche. Complète le nom et la région. Attention, le code de P-308 a été saisi en minuscules, avec "
  "une espace. Que donne la fusion pour ce contrat ? Et quel est le total de l'Est, une fois la clé nettoyée ? Mets la "
  "vidéo en pause et cherche.", "Compléter par le code", 4),
 correction("ex-04-correction", 5, 7, [
   {"valeurs": E4, "actif": "D2", "zone_nom": "D2", "formule": ""},
   {"a": "mot:bruno", "valeurs": plus(E4, D2="Bruno", E2="Sud", D3="Daniel", E3="Est", D4="Chloé", E4="Nord", D5="null", E5="null"),
    "remplissages": {"D5": "rouge", "E5": "rouge"}},
   {"a": "mot:majuscules", "valeurs": plus(E4, B5="C04", D2="Bruno", E2="Sud", D3="Daniel", E3="Est", D4="Chloé", E4="Nord",
    D5="Daniel", E5="Est"), "remplissages": {"B5": "vert", "D5": "vert", "E5": "vert"}},
   {"a": "mot:l'est#2", "valeurs": plus(E4, B5="C04", D2="Bruno", E2="Sud", D3="Daniel", E3="Est", D4="Chloé", E4="Nord",
    D5="Daniel", E5="Est", B7="2 200 €"), "remplissages": {"B7": "vert", "E3": "vert", "E5": "vert"},
    "calcul": "1 500 + 700 = 2 200 €", "resultat": "Une clé propre, sinon null"}],
  "Voici maintenant la correction. P-305 revient à Bruno, au Sud. P-306 à Daniel, à l'Est. P-307 à Chloé, au Nord. Pour "
  "P-308, la fusion ne trouve pas le code, et affiche null. On supprime donc les espaces et on met le code en "
  "majuscules avant la fusion. P-308 revient alors à Daniel. Le total de l'Est vaut mille cinq cents plus sept cents, "
  "soit deux mille deux cents euros.",
  "nettoyer la clé avant de fusionner", 4, "mot:soit"),
]

# ---------------------------------------------------------------- exercice 5 : combiner un dossier
E5 = T([["Fichier", "Lignes", "Prime"], ["2026-01.csv", None], ["2026-02.csv", None], ["2026-03.csv", None],
        ["2026-04.csv", None], ["Total", None]])
seq += [
 enonce("ex-05-enonce", 3, 6, {"valeurs": E5, "actif": "B2", "zone_nom": "B2", "formule": "",
  "note": "Dans 2026-04.csv, la colonne s'appelle Montant"},
  "Passons au cinquième exercice. Le dossier Contrats 2026 contient maintenant quatre fichiers, de janvier à avril. "
  "Dans celui d'avril, la colonne s'appelle Montant. Combien de lignes vient de chaque fichier, et quelle prime ? Quel "
  "total obtient-on avant, puis après la correction de l'en-tête ? Mets la vidéo en pause et cherche.",
  "Quatre fichiers, un dossier", 5),
 correction("ex-05-correction", 3, 6, [
   {"valeurs": E5, "actif": "B2", "zone_nom": "B2", "formule": ""},
   {"a": "mot:lignes", "valeurs": plus(E5, B2="4", B3="3", B4="3", B5="2", B6="12"), "remplissages": {f"B{k}": "vert" for k in range(2, 7)},
    "calcul": "4 + 3 + 3 + 2 = 12 lignes"},
   {"a": "mot:avant", "valeurs": plus(E5, B2="4", B3="3", B4="3", B5="2", B6="12", C2="6 000", C3="4 500", C4="2 900", C5="null",
    C6="13 400"), "remplissages": {"C5": "rouge", "C6": "rouge"}, "calcul": "Avant : 6 000 + 4 500 + 2 900 = 13 400 €"},
   {"a": "mot:après", "valeurs": plus(E5, B2="4", B3="3", B4="3", B5="2", B6="12", C2="6 000", C3="4 500", C4="2 900", C5="3 000",
    C6="16 400"), "remplissages": {"C5": "vert", "C6": "vert"},
    "calcul": "Avril : 1 100 + 1 900 = 3 000 · 13 400 + 3 000 = 16 400 €", "resultat": "Les mêmes en-têtes partout"}],
  "Voici maintenant la correction. Les fichiers donnent quatre, trois, trois et deux lignes, soit douze lignes. Avant "
  "la correction, les contrats d'avril ont null dans la colonne Prime, et le total reste à treize mille quatre cents "
  "euros. Après avoir renommé Montant en Prime, avril apporte mille cent plus mille neuf cents, soit trois mille. Le "
  "total devient seize mille quatre cents euros.",
  "combiner, puis vérifier les en-têtes", 5, "mot:devient"),
]

# ---------------------------------------------------------------- exercice 6 : tranches et paramètre (type examen)
TOUS12 = JAN + FEV + MAR + AVRIL
E6 = T([["Tranche", "Contrats", "Primes", "Commission"], ["Gros"], ["Moyen"], ["Petit"], ["Total"]])
seq += [
 enonce("ex-06-enonce", 4, 5, {"valeurs": E6, "actif": "B2", "zone_nom": "B2", "formule": "",
  "note": "Douze contrats · Gros ≥ 2 000 · Moyen ≥ 1 000 · Petit · Taux = 0,08"},
  "Voici le sixième exercice, de type examen. On travaille sur les douze contrats, de janvier à avril. La tranche vaut "
  "Gros dès deux mille euros, Moyen dès mille euros, et Petit sinon. Le paramètre Taux vaut maintenant zéro virgule "
  "zéro huit. Complète le nombre de contrats, les primes et la commission de chaque tranche. Mets la vidéo en pause et "
  "cherche.", "Tranches et commission", 6),
 correction("ex-06-correction", 4, 5, [
   {"valeurs": E6, "actif": "B2", "zone_nom": "B2", "formule": ""},
   {"a": "mot:gros", "valeurs": plus(E6, B2="2", C2="4 400", D2="352"), "remplissages": {"B2": "vert", "C2": "vert", "D2": "vert"},
    "calcul": "Gros : 2 400 + 2 000 = 4 400 · 4 400 × 0,08 = 352"},
   {"a": "mot:moyen", "valeurs": plus(E6, B2="2", C2="4 400", D2="352", B3="7", C3="9 600", D3="768"),
    "remplissages": {"B3": "vert", "C3": "vert", "D3": "vert"},
    "calcul": "Moyen : 7 contrats, 9 600 × 0,08 = 768"},
   {"a": "mot:contrôle", "valeurs": plus(E6, B2="2", C2="4 400", D2="352", B3="7", C3="9 600", D3="768", B4="3", C4="2 400", D4="192",
    B5="12", C5="16 400", D5="1 312"), "remplissages": {"B4": "vert", "C4": "vert", "D4": "vert", "B5": "vert", "C5": "vert", "D5": "vert"},
    "calcul": "16 400 × 0,08 = 1 312 = 352 + 768 + 192", "resultat": "Changer le taux, c'est changer une seule valeur"}],
  "Voici maintenant la correction. Les gros contrats sont P-302 et P-307, pour quatre mille quatre cents euros, et une "
  "commission de trois cent cinquante-deux euros. La tranche Moyen compte sept contrats, pour neuf mille six cents "
  "euros, soit sept cent soixante-huit euros de commission. Les trois petits font deux mille quatre cents euros, et "
  "cent quatre-vingt-douze euros de commission. Le contrôle donne seize mille quatre cents fois zéro virgule zéro "
  "huit, soit mille trois cent douze euros.",
  "classer, puis calculer", 6, "mot:contrôle"),
]

# ---------------------------------------------------------------- projet du niveau : la question du début
P0 = T([["Région", "Janv", "Févr", "Mars", "Avr"], ["Est"], ["Nord"], ["Sud"], ["Total"]])
P1 = plus(P0, C2="1 500", D2="700", B3="3 600", C3="2 000", D3="1 300", B4="2 400", C4="1 000", D4="900")
P2 = plus(P1, B5="6 000", C5="4 500", D5="2 900")
seq += [
 schema("ex-07-projet-enonce", 5, 5, [{"valeurs": P0, "actif": "B2", "zone_nom": "B2", "barre_formule": False,
   "note": "Dossier · nettoyer · fusionner · tranche · tableau croisé · actualiser"}],
  "Voici enfin le projet du Niveau 6, la question du début. Il y a quatre étapes. Un, combiner le dossier des trois "
  "fichiers mensuels, et nettoyer la table. Deux, fusionner avec les conseillers pour obtenir la région. Trois, charger "
  "la requête et construire le tableau croisé des primes, avec la région en lignes et le mois en colonnes. Quatre, "
  "ajouter le fichier d'avril et actualiser tout. Mets la vidéo en pause, et fais tout le projet.",
  "Le reporting mensuel automatique", image="john-prof-invite", etiquette="PROJET DU NIVEAU 6", couleur="orange",
  bulle="À toi !", a_bulle="mot:pause", apres=10, compte_a_rebours=True),
 schema("ex-07-projet-correction", 5, 5, [
   {"valeurs": P0, "actif": "B2", "zone_nom": "B2", "formule": ""},
   {"a": "mot:nord", "valeurs": P1, "remplissages": {"B3": "vert", "C3": "vert", "D3": "vert"},
    "calcul": "Nord, janvier : Awa 1 200 + 1 600, Chloé 800 = 3 600"},
   {"a": "mot:mois", "valeurs": P2, "remplissages": {"B5": "vert", "C5": "vert", "D5": "vert"},
    "calcul": "Nord 6 900 · Sud 4 300 · Est 2 200 · total 13 400 €"},
   {"a": "mot:d'avril", "valeurs": plus(P2, E2="1 900", E3="1 100", E5="3 000"), "remplissages": {"E2": "vert", "E3": "vert", "E5": "vert"},
    "calcul": "Avril : Chloé 1 100 au Nord, Daniel 1 900 à l'Est · 13 400 + 3 000 = 16 400 €",
    "resultat": "Un clic chaque mois : Actualiser tout"}],
  "Voici maintenant la correction. La fusion donne la région de chaque contrat. Pour le Nord en janvier, Awa apporte "
  "mille deux cents plus mille six cents, et Chloé huit cents, soit trois mille six cents euros. L'Est n'a aucun "
  "contrat en janvier, et sa case reste vide. Les totaux des mois donnent six mille, quatre mille cinq cents et deux "
  "mille neuf cents euros. Puis on dépose le fichier d'avril et on clique sur Actualiser tout. Une colonne Avr "
  "apparaît, avec trois mille euros de plus. Le total passe à seize mille quatre cents euros, sans rien recopier.",
  "Correction · combiner, fusionner, croiser", etiquette="PROJET DU NIVEAU 6", couleur="or",
  poses=[("john-prof-pouce", "mot:recopier")], apres=2.5, fondu=0),
 {"id": "ex-08-projet-graphique", "type": "graphique", "genre": "colonnes", "categories": ["Nord", "Sud", "Est"],
  "valeurs": [8000, 4300, 4100], "unite": "€", "axe_max": 9000, "pas": 1000,
  "titre_graphique": "Somme de Prime par région, janvier à avril (€)", "trace_a": "mot:colonnes", "duree_trace": 2.0,
  "surligne": [{"index": 0, "a": "mot:nord"}],
  "notes": [{"texte": "8 000 + 4 300 + 4 100 = 16 400 €", "a": "mot:total"}],
  "resultat": {"texte": "Le Nord mène, avec 8 000 €", "a": "mot:mène"},
  "voix": "Le graphique croisé en colonnes suit le tableau à chaque actualisation. Avec avril, le Nord atteint huit "
          "mille euros, le Sud reste à quatre mille trois cents, et l'Est passe à quatre mille cent. Le total des trois "
          "colonnes fait seize mille quatre cents euros. Le Nord mène donc nettement.",
  "apres": 2.5, "bruitages": True, "zoom_continu": True,
  "bandeau": {"etiquette": "PROJET DU NIVEAU 6", "titre": "Correction · le graphique", "couleur": "or"},
  "perso": {"image": "john-prof-montre", "poses": [{"image": "john-prof-pouce", "a": "mot:mène"}],
            "bulle": "Projet réussi !", "a_bulle": "mot:mène"}},
]

# ---------------------------------------------------------------- clôture (DEC-057, DEC-029, résumé)
seq += [
 carton("ex-90-resume", "RÉSUMÉ DU NIVEAU 6", "Ce qu'il faut retenir", [
   ("Obtenir des données, transformer, puis charger · chaque action est une étape", "mot:étape"),
   ("Nettoyer · une information, un type, une ligne par contrat", "mot:nettoie"),
   ("Dépivoter les autres colonnes pour le format long", "mot:dépivote"),
   ("Fusionner par une clé propre · ajouter ou combiner un dossier", "mot:fusionne"),
   ("Règles de la plus stricte à la plus large · paramètres · Actualiser tout", "mot:actualise")],
  "Résumons le Niveau 6. Power Query importe des données, et chaque action devient une étape qui se rejoue. On "
  "nettoie pour avoir une information et un type par colonne, et une ligne par contrat. On dépivote les autres "
  "colonnes pour obtenir le format long. On fusionne par une clé propre, et on combine tout un dossier. Enfin, on "
  "écrit les règles de la plus stricte à la plus large, avec des paramètres, et on actualise tout en un clic.",
  image="john-prof-livre", apres=1.5, transition="pinceau"),
 carton("ex-91-action", "À TOI DE JOUER", "Quel rapport vas-tu automatiser avec Power Query ?", None,
  "Si cette vidéo t'a aidé, clique sur j'aime, partage-la et abonne-toi. Et dis-moi en commentaire combien d'exercices "
  "tu as réussis sur six, et quel rapport tu vas automatiser avec Power Query !", image="john-prof-joie",
  detail="Réponds en commentaire · clique sur j'aime · partage la vidéo · abonne-toi"),
 carton("ex-92-suite", "LA SUITE", "Niveau 7 : les macros", None,
  "La suite, ce sera le Niveau 7, avec les macros. Tu y apprendras à enregistrer une suite d'actions, puis à la "
  "relancer en un clic.", image="john-prof-cahier", detail="Automatiser les tâches répétitives. Bientôt sur la chaîne."),
 carton("ex-93-merci", "MERCI", "Bravo, tu as terminé le Niveau 6 !", None,
  "Merci d'avoir suivi tout le Niveau 6. Bravo pour ton travail, et à très bientôt sur Actu-Basics !",
  image="john-prof-pouce", detail="Parcours Excel · Actu-Basics"),
 {"id": "ex-99-fin", "type": "fin", "texte": "Merci et à bientôt !", "lien": "Actu-Basics Excel · Niveau 6 · Power Query",
  "mentions": ["Données fictives · Actu-Basics Assurance est une entreprise fictive"], "duree_min": 6},
]
for s in seq:
    if s["id"] == "ex-91-action":
        s["perso"].update(bulle="Ton score ?", a_bulle=1.0)
    if s["id"] == "ex-93-merci":
        s["perso"].update(bulle="À bientôt !", a_bulle=1.0)
    if s["id"] in ("ex-91-action", "ex-92-suite", "ex-93-merci", "ex-00-methode"):
        s.pop("transition", None)
    s.pop("colonnes_note", None)
    for e in s.get("etats", []):
        e.pop("colonnes_note", None)
ecrire("exercices", "actu-basics-n6-exercices-fr", seq, entete=ENTETE_G, commentaire=CMT)
