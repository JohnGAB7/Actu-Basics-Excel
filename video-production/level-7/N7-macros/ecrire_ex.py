#!/usr/bin/env python3
"""Écrit exercices-fr.yaml du Niveau 7 « Les macros » : six exercices (un par leçon), le projet, le résumé et la clôture.
DEC-058 : énoncé complet à l'écran d'abord (cases de réponse vides), puis la correction ne complète que la partie manquante.
Tous les nombres sont recalculés dans verifier.py. Données fictives (entreprise fictive Actu-Basics Assurance)."""
from n7 import T, carton, schema, code, ecrire
from ecrire_fr import CONTRATS, P406, feuille_contrats, com, n, GRAS, REL

CMT = ("# Excel Niveau 7 — exercices gradués, projet de niveau, résumé et clôture (FR). Généré par ecrire_ex.py.\n"
       "# DEC-058 : énoncé complet d'abord, la correction ne complète que les cases vides. Chiffres recalculés par verifier.py.\n"
       "# Un exercice par leçon, dans l'ordre 1 à 6 (vidéos fusionnées : leçon k + exercice k). Données fictives.\n")
TOUS = CONTRATS + [P406]


def enonce_s(id_, cols, lignes, etat, voix, titre, n_ex, **kw):
    s = schema(id_, cols, lignes, [etat], voix, titre, image="john-prof-invite", etiquette=f"EXERCICE {n_ex}",
               bulle="Pause !", a_bulle="mot:pause", apres=6, **kw)
    s["compte_a_rebours"] = True
    return s


def correction_s(id_, cols, lignes, etats, voix, titre, n_ex, pouce, **kw):
    return schema(id_, cols, lignes, etats, voix, "Correction · " + titre, etiquette=f"EXERCICE {n_ex}", couleur="or",
                  poses=[("john-prof-pouce", pouce)], apres=2.0, fondu=0, **kw)


def enonce_c(id_, lignes, etat, voix, titre, n_ex, feuille, **kw):
    s = code(id_, lignes, [etat], voix, titre, feuille=feuille, etiquette=f"EXERCICE {n_ex}", apres=6, **kw)
    s["compte_a_rebours"] = True
    return s


def correction_c(id_, lignes, etats, voix, titre, n_ex, feuille, **kw):
    return code(id_, lignes, etats, voix, "Correction · " + titre, feuille=feuille, etiquette=f"EXERCICE {n_ex}",
                couleur="or", apres=2.0, fondu=0, **kw)


seq = [
 {"id": "ex-00-titre", "type": "chapitre", "numero": 7, "etapes": ["1", "2", "3", "4", "5", "6", "EX"],
  "surtitre": "DERNIÈRE ÉTAPE", "titre": "Exercices et projet de niveau",
  "detail": "Six exercices du plus simple au type examen, puis un projet complet", "duree_min": 4, "fondu": 0,
  "son": "jingle", "zoom_continu": True, "perso": {"image": "john-prof-pouce"}},
 carton("ex-00-methode", "MÉTHODE", "Lis l'énoncé, mets pause, cherche, puis compare", None,
  "Place maintenant aux exercices. Il y en a six, du plus simple au type examen, puis un projet qui répond à la "
  "question du début. Ils utilisent les contrats des leçons. Pour chacun, lis l'énoncé et le code, mets la vidéo en "
  "pause et cherche avant de regarder la correction.", image="john-prof-neutre",
  detail="Six exercices gradués, puis le projet du Niveau 7. Toutes les données sont fictives."),
]

# ---------------------------------------------------------------- exercice 1 : nom de macro et format
E1 = T([["Nom proposé", "Valide ?", "Pourquoi"], ["Mise en forme", None, None], ["MiseEnForme", None, None],
        ["1Total", None, None], ["Total_Mois", None, None], ["Format du classeur", None, None]])
R1 = dict(E1, B2="Non", C2="Une espace", B3="Oui", C3="Un seul mot", B4="Non", C4="Un chiffre au début",
          B5="Oui", C5="Lettre, puis _", B6=".xlsm", C6="Garde la macro")
seq += [
 enonce_s("ex-01-enonce", 3, 6, {"valeurs": E1, "actif": "B2", "zone_nom": "B2", "formule": "",
  "note": "Quels noms de macro sont valides ? Quel format pour le classeur ?"},
  "Commençons par le premier exercice. Voici quatre noms proposés pour une macro. Lesquels sont valides, et "
  "pourquoi ? Et dans quel format faut-il enregistrer le classeur pour garder la macro ? Mets la vidéo en pause et "
  "cherche.", "Nommer et garder une macro", 1),
 correction_s("ex-01-correction", 3, 6, [
   {"valeurs": E1, "actif": "B2", "zone_nom": "B2", "formule": ""},
   {"a": "mot:d'espace", "valeurs": dict(E1, B2="Non", C2="Une espace", B3="Oui", C3="Un seul mot"),
    "remplissages": {"B2": "rouge", "B3": "vert"}},
   {"a": "mot:chiffre", "valeurs": dict(R1, B6=None, C6=None),
    "remplissages": {"B2": "rouge", "B3": "vert", "B4": "rouge", "B5": "vert"}},
   {"a": "mot:xlsm", "valeurs": R1, "remplissages": {"B2": "rouge", "B3": "vert", "B4": "rouge", "B5": "vert",
    "B6": "vert"}, "resultat": "Deux noms valides, et un classeur .xlsm"}],
  "Voici maintenant la correction. Mise en forme n'est pas valide, car un nom de macro ne contient pas d'espace. "
  "MiseEnForme est valide, en un seul mot. Un Total n'est pas valide, car un nom ne commence pas par un chiffre. "
  "Total, tiret bas, Mois est valide, le tiret bas est permis. Enfin, on enregistre le classeur au format .xlsm.",
  "noms et format", 1, "mot:xlsm"),
]

# ---------------------------------------------------------------- exercice 2 : références relatives
fc_d = feuille_contrats(d="Statut")
F2 = {"colonnes": 4, "lignes": 7, "nom": "Feuille Contrats", "largeur": 600}
seq += [
 enonce_c("ex-02-enonce", REL, {"visibles": 4, "valeurs": fc_d, "gras": GRAS, "cellule": "D3",
  "note": "Lancée trois fois depuis D3 : quelles cellules ? Où finit le curseur ?"},
  "Passons au deuxième exercice. Cette macro a été enregistrée avec les références relatives. On place le curseur en "
  "D3, puis on lance la macro trois fois de suite. Quelles cellules contiennent le mot Vérifié, et où se trouve le "
  "curseur à la fin ? Mets la vidéo en pause et cherche.", "Trois lancements depuis D3", 2, F2),
 correction_c("ex-02-correction", REL, [
   {"visibles": 4, "valeurs": fc_d, "gras": GRAS, "cellule": "D3"},
   {"a": "mot:premier", "actif": 2, "valeurs": {"D3": "Vérifié"}},
   {"a": "mot:descend", "actif": 3, "cellule": "D4"},
   {"a": "mot:deuxième", "actif": 2, "valeurs": {"D4": "Vérifié"}},
   {"a": "mot:troisième", "actif": 3, "valeurs": {"D5": "Vérifié"}, "cellule": "D6"},
   {"a": "mot:finit", "actif": None, "resultat": "Vérifié en D3, D4 et D5 · curseur en D6"}],
  "Voici maintenant la correction. Au premier lancement, la macro écrit Vérifié en D3, puis elle descend d'une "
  "ligne, en D4. Le deuxième lancement marque D4 et descend en D5. Le troisième lancement marque D5 et descend en D6. "
  "Le mot Vérifié est donc en D3, D4 et D5, et le curseur finit en D6.", "trois cellules marquées", 2, F2),
]

# ---------------------------------------------------------------- exercice 3 : lire une procédure
TITRE = ["Sub Titre()", "    ' Titre de la feuille", "    Range(\"A1\").Value = \"Contrats 2026\"",
         "    Range(\"A1\").Font.Bold = True", "    Range(\"A1\").Font.Size = 14", "End Sub"]
F3 = {"colonnes": 3, "lignes": 3, "nom": "Feuille Synthèse", "largeur": 520}
seq += [
 enonce_c("ex-03-enonce", TITRE, {"visibles": 6, "valeurs": {}, "cellule": "A1",
  "note": "Combien d'instructions sont exécutées ? Que devient A1 ?"},
  "Voici le troisième exercice. Lis cette procédure ligne par ligne. Combien d'instructions Excel exécute-t-il "
  "vraiment, et que devient la cellule A1 de la feuille Synthèse ? Mets la vidéo en pause et cherche.",
  "Lire une procédure", 3, F3),
 correction_c("ex-03-correction", TITRE, [
   {"visibles": 6, "valeurs": {}, "cellule": "A1"},
   {"a": "mot:délimitent", "surligne": [1, 6], "note": "Sub et End Sub délimitent la procédure"},
   {"a": "mot:commentaire", "surligne": [2], "note": "Le commentaire n'est pas exécuté"},
   {"a": "mot:texte", "surligne": [3], "valeurs": {"A1": "Contrats 2026"}},
   {"a": "mot:gras", "surligne": [4, 5], "gras": ["A1"], "note": "Gras, puis taille 14"},
   {"a": "mot:trois", "surligne": [], "note": None, "resultat": "Trois instructions · A1 = Contrats 2026, en gras, taille 14"}],
  "Voici maintenant la correction. Sub et End Sub délimitent la procédure, ce ne sont pas des actions sur la feuille. "
  "La deuxième ligne est un commentaire, qui n'est pas exécuté. Il reste la ligne qui écrit le texte Contrats 2026 "
  "en A1, puis les deux lignes qui mettent A1 en gras et en taille quatorze. Excel exécute donc trois "
  "instructions.", "trois instructions", 3, F3),
]

# ---------------------------------------------------------------- exercice 4 : Cells, variable, MsgBox
SUD = ["Sub TotalSud()", "    Dim total As Double", "    total = Cells(3, 3).Value + Cells(6, 3).Value",
       "    Range(\"C8\").Value = total", "    MsgBox \"Primes du Sud : \" & total", "End Sub"]
F4 = {"colonnes": 3, "lignes": 8, "nom": "Feuille Contrats", "largeur": 520, "hauteur_cellule": 48}
sud = CONTRATS[1][2] + CONTRATS[4][2]
seq += [
 enonce_c("ex-04-enonce", SUD, {"visibles": 6, "valeurs": feuille_contrats(), "gras": GRAS[:3], "cellule": None,
  "note": "Quelles cellules ? Que contient C8 ? Quel message ?"},
  "Voici le quatrième exercice. Quelles cellules désignent Cells trois, trois et Cells six, trois ? Que contiendra "
  "la cellule C8, et quel message s'affichera ? Mets la vidéo en pause et cherche.", "Lire Cells et une variable",
  4, F4),
 correction_c("ex-04-correction", SUD, [
   {"visibles": 6, "valeurs": feuille_contrats(), "gras": GRAS[:3], "cellule": None},
   {"a": "mot:c3", "actif": 3, "cellule": "C3", "note": "Cells(3, 3) : ligne 3, colonne 3, donc C3 = 2 400"},
   {"a": "mot:c6", "cellule": "C6", "note": "Cells(6, 3) : ligne 6, colonne 3, donc C6 = 1 000"},
   {"a": "mot:total", "actif": 4, "cellule": "C8", "valeurs": {"C8": n(sud)}, "note": f"total = 2 400 + 1 000 = {n(sud)}"},
   {"a": "mot:message", "actif": 5, "message": f"Primes du Sud : {sud}", "note": None},
   {"a": "mot:sud", "actif": None, "resultat": "C8 = 3 400 · le message affiche 3400"}],
  "Voici maintenant la correction. Cells trois, trois, c'est la ligne trois et la colonne trois, donc la cellule C3, "
  "deux mille quatre cents. Cells six, trois, c'est la cellule C6, mille. Le total vaut donc trois mille quatre cents, "
  "et la macro l'écrit en C8. Enfin, le message affiche Primes du Sud, suivi de trois mille quatre cents.",
  "Cells et variable", 4, F4),
]

# ---------------------------------------------------------------- exercice 5 : boucle et condition (type examen)
CLASSER = ["Sub Classer()", "    Dim i As Long, derniere As Long", "    derniere = Cells(Rows.Count, 1).End(xlUp).Row",
           "    For i = 2 To derniere", "        If Cells(i, 3).Value >= 1500 Then",
           "            Cells(i, 4).Value = \"Gros\"", "        Else", "            Cells(i, 4).Value = \"Petit\"",
           "        End If", "    Next i", "End Sub"]
F5 = {"colonnes": 4, "lignes": 7, "nom": "Feuille Contrats", "largeur": 600}
fc5 = feuille_contrats(TOUS, d="Taille")
cl = {f"D{k}": ("Gros" if p >= 1500 else "Petit") for k, (_, _, p) in enumerate(TOUS, 2)}
seq += [
 enonce_c("ex-05-enonce", CLASSER, {"visibles": 11, "valeurs": fc5, "gras": GRAS, "cellule": None,
  "note": "Valeur de derniere ? Combien de tours ? Colonne D ? Combien de Gros ?"},
  "Voici le cinquième exercice, de type examen. Quelle est la valeur de la variable derniere, et combien de tours "
  "fait la boucle ? Qu'écrit la macro dans la colonne D, et combien de contrats sont classés Gros ? Mets la vidéo en "
  "pause et cherche.", "Classer les contrats", 5, F5, taille_code=27),
 correction_c("ex-05-correction", CLASSER, [
   {"visibles": 11, "valeurs": fc5, "gras": GRAS, "cellule": None},
   {"a": "mot:sept", "actif": 3, "cellule": "A7", "note": "derniere = 7 : la boucle va de 2 à 7, six tours"},
   {"a": "mot:sous", "actif": 8, "cellule": "D2", "valeurs": {"D2": cl["D2"]}, "note": "1 200 < 1 500 : Petit"},
   {"a": "mot:atteint", "actif": 6, "cellule": "D3", "valeurs": {"D3": cl["D3"]}, "note": "2 400 ≥ 1 500 : Gros"},
   {"a": "mot:suivants", "actif": 10, "cellule": None,
    "valeurs": {k: v for k, v in cl.items() if k not in ("D2", "D3")}, "note": "800 Petit · 1 600 Gros · 1 000 Petit · 2 000 Gros"},
   {"a": "mot:donc#2", "actif": None, "remplissages": {k: "vert" for k, v in cl.items() if v == "Gros"},
    "note": None, "resultat": "derniere = 7 · six tours · trois Gros, trois Petit"}],
  "Voici maintenant la correction. La dernière cellule remplie de la colonne A est en ligne sept, donc derniere vaut "
  "sept, et la boucle fait six tours, de deux à sept. Pour P-401, mille deux cents est sous le seuil, et la macro "
  "écrit Petit. Pour P-402, deux mille quatre cents atteint le seuil, et elle écrit Gros. Les contrats suivants "
  "donnent Petit, Gros, Petit et Gros. Il y a donc trois contrats Gros et trois contrats Petit.",
  "boucle et condition", 5, F5, taille_code=27),
]

# ---------------------------------------------------------------- exercice 6 : bouton et sécurité
E6 = T([["Situation", "Bonne pratique"], ["Lancer la macro Effacer", None], ["Classeur du service, barre jaune", None],
        ["Pièce jointe inconnue .xlsm", None], ["Lancer une macro d'un clic", None]])
R6 = dict(E6, B2="Enregistrer avant", B3="Activer le contenu", B4="Ne pas activer", B5="Forme + Affecter")
seq += [
 enonce_s("ex-06-enonce", 2, 5, {"valeurs": E6, "actif": "B2", "zone_nom": "B2", "formule": "",
  "note": "Quelle bonne pratique pour chaque situation ?"},
  "Voici le sixième exercice. Pour chacune de ces quatre situations, quelle est la bonne pratique ? Mets la vidéo en "
  "pause et cherche.", "Les bons réflexes", 6, larg=440),
 correction_s("ex-06-correction", 2, 5, [
   {"valeurs": E6, "actif": "B2", "zone_nom": "B2", "formule": ""},
   {"a": "mot:effacer", "valeurs": dict(E6, B2=R6["B2"]), "remplissages": {"B2": "vert"}},
   {"a": "mot:service", "valeurs": dict(E6, B2=R6["B2"], B3=R6["B3"]), "remplissages": {"B2": "vert", "B3": "vert"}},
   {"a": "mot:inconnue", "valeurs": dict(R6, B5=None), "remplissages": {"B2": "vert", "B3": "vert", "B4": "rouge"}},
   {"a": "mot:forme", "valeurs": R6, "remplissages": {"B2": "vert", "B3": "vert", "B4": "rouge", "B5": "vert"},
    "resultat": "Sauvegarde, confiance, et un bouton"}],
  "Voici maintenant la correction. Avant de lancer la macro Effacer, on enregistre le classeur, car elle ne "
  "s'annule pas. Le classeur du service vient d'une source de confiance, on peut activer le contenu. La pièce jointe "
  "inconnue ne doit jamais être activée. Et pour lancer une macro d'un clic, on dessine une forme, puis on lui "
  "affecte la macro.", "bons réflexes", 6, "mot:forme", larg=440),
]

# ---------------------------------------------------------------- projet du niveau
RAPPORT = ["Sub RapportMensuel()", "    Dim i As Long, derniere As Long, total As Double", "    Range(\"A1:D1\").Font.Bold = True",
           "    derniere = Cells(Rows.Count, 1).End(xlUp).Row", "    For i = 2 To derniere",
           "        If Cells(i, 3).Value >= 1500 Then", "            Cells(i, 4).Value = Cells(i, 3).Value * 0.12",
           "        Else", "            Cells(i, 4).Value = Cells(i, 3).Value * 0.1", "        End If", "    Next i",
           "    total = WorksheetFunction.Sum(Range(\"D2:D\" & derniere))", "    MsgBox \"Commissions : \" & total",
           "End Sub"]
FP = {"colonnes": 4, "lignes": 7, "nom": "Feuille Contrats", "largeur": 560, "hauteur_cellule": 48}
fcp = feuille_contrats(TOUS, d="Commission")
cp = {f"D{k}": n(com(p, True)) for k, (_, _, p) in enumerate(TOUS, 2)}
tot = sum(com(p, True) for _, _, p in TOUS)
seq += [
 carton("ex-07-projet-enonce", "PROJET DU NIVEAU 7", "Le rapport mensuel en un clic", [
   ("1. Mettre les en-têtes A1:D1 en gras", "mot:gras"),
   ("2. Trouver la dernière ligne remplie", "mot:dernière"),
   ("3. Commission : 12 % si la prime atteint 1 500 €, sinon 10 %", "mot:commission"),
   ("4. Afficher le total des commissions, puis un bouton", "mot:bouton")],
  "Voici enfin le projet du Niveau 7, la question du début. Écris une macro RapportMensuel en quatre étapes. Un, "
  "mettre les en-têtes en gras. Deux, trouver la dernière ligne remplie. Trois, calculer la commission de chaque "
  "contrat, douze pour cent si la prime atteint mille cinq cents euros, sinon dix pour cent. Quatre, afficher le "
  "total des commissions, et lancer la macro avec un bouton. Mets la vidéo en pause, et écris tout le code.",
  image="john-prof-invite", apres=10, compte_a_rebours=True, transition="pinceau"),
 code("ex-07-projet-correction", RAPPORT, [
   {"visibles": 0, "valeurs": fcp, "cellule": None},
   {"a": "mot:procédure", "visibles": 14, "taper": True},
   {"a": "mot:gras", "actif": 3, "gras": GRAS},
   {"a": "mot:derniere", "actif": 4, "cellule": "A7", "note": "derniere = 7"},
   {"a": "mot:calcule", "actif": 9, "cellule": "D2", "valeurs": {"D2": cp["D2"], "D3": cp["D3"]},
    "note": "1 200 × 0,1 = 120 · 2 400 × 0,12 = 288"},
   {"a": "mot:autres", "actif": 11, "cellule": "D7", "valeurs": cp,
    "note": "80 · 192 · 100 · 2 000 × 0,12 = 240"},
   {"a": "mot:somme", "actif": 12, "cellule": None, "note": "total = 120 + 288 + 80 + 192 + 100 + 240 = 1 020"},
   {"a": "mot:message", "actif": 13, "message": f"Commissions : {tot}"},
   {"a": "mot:bouton", "actif": None, "resultat": "Un bouton, et tout le rapport se refait chaque mois"}],
  "Voici maintenant la correction. On tape la procédure RapportMensuel. La première instruction met les en-têtes en "
  "gras. Puis la variable derniere trouve la ligne sept, celle de P-406. La boucle calcule ensuite chaque "
  "commission. Pour P-401, cent vingt euros, et pour P-402, deux cent quatre-vingt-huit. Les autres contrats "
  "donnent quatre-vingts, cent quatre-vingt-douze, cent, et deux cent quarante pour P-406. La variable total reçoit "
  "la somme des commissions, et le message affiche mille vingt euros. Il ne reste qu'à affecter la macro à un bouton, et le rapport se refait chaque mois "
  "en un clic.", "Correction · le rapport mensuel", feuille=FP, etiquette="PROJET DU NIVEAU 7", couleur="or",
  apres=2.5, fondu=0, taille_code=27, lignes_min=14),
]

# ---------------------------------------------------------------- clôture (DEC-057, DEC-029, résumé)
seq += [
 carton("ex-90-resume", "RÉSUMÉ DU NIVEAU 7", "Ce qu'il faut retenir", [
   ("Enregistrer une macro, puis l'enregistrer en .xlsm", "mot:enregistre"),
   ("Références relatives · Offset(lignes, colonnes)", "mot:relatives"),
   ("Sub … End Sub · Objet.Propriété = valeur · F8", "mot:lit"),
   ("Range, Cells(ligne, colonne), Dim, MsgBox", "mot:cells"),
   ("For … Next, If … Then … Else, dernière ligne · un bouton, et la sécurité", "mot:boucle")],
  "Résumons le Niveau 7. On enregistre une macro, puis on garde le classeur au format .xlsm. Les références "
  "relatives font partir la macro de la cellule active. On lit le code dans l'éditeur, une instruction par ligne, et "
  "on l'exécute pas à pas avec F8. On désigne les cellules avec Range ou Cells, on range des valeurs dans des "
  "variables, et MsgBox affiche un message. Enfin, une boucle et une condition traitent chaque contrat, un bouton "
  "lance la macro, et on n'active que les macros de confiance.", image="john-prof-livre", apres=1.5,
  transition="pinceau"),
 carton("ex-91-action", "À TOI DE JOUER", "Quelle tâche répétitive vas-tu automatiser ?", None,
  "Si cette vidéo t'a aidé, clique sur j'aime, partage-la et abonne-toi. Et dis-moi en commentaire combien "
  "d'exercices tu as réussis sur six, et quelle tâche répétitive tu vas automatiser avec une macro !",
  image="john-prof-joie", detail="Réponds en commentaire · clique sur j'aime · partage la vidéo · abonne-toi"),
 carton("ex-92-suite", "LA SUITE", "Niveau 8 : les formules modernes", None,
  "La suite, ce sera le Niveau 8, les formules modernes. Tu y écriras des formules plus courtes et plus sûres, qui "
  "choisissent, nomment leurs étapes et renvoient des tableaux entiers.", image="john-prof-cahier",
  detail="Conditions multiples, erreurs maîtrisées, LET, LAMBDA. Bientôt sur la chaîne."),
 carton("ex-93-merci", "MERCI", "Bravo, tu as terminé le Niveau 7 !", None,
  "Merci d'avoir suivi tout le Niveau 7. Bravo pour ton travail, et à très bientôt sur Actu-Basics !",
  image="john-prof-pouce", detail="Parcours Excel · Actu-Basics"),
 {"id": "ex-99-fin", "type": "fin", "texte": "Merci et à bientôt !", "lien": "Actu-Basics Excel · Niveau 7 · Les macros",
  "mentions": ["Données fictives · Actu-Basics Assurance est une entreprise fictive"], "duree_min": 6},
]
for s in seq:
    if s["id"] == "ex-91-action":
        s["perso"].update(bulle="Ton score ?", a_bulle=1.0)
    if s["id"] == "ex-93-merci":
        s["perso"].update(bulle="À bientôt !", a_bulle=1.0)
    if s["id"] in ("ex-91-action", "ex-92-suite", "ex-93-merci", "ex-00-methode"):
        s.pop("transition", None)
if __name__ == "__main__":
    ecrire("exercices", "actu-basics-n7-exercices-fr", seq, commentaire=CMT)
    print("exercices écrits")
