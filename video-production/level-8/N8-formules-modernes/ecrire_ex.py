#!/usr/bin/env python3
"""Écrit exercices-fr.yaml du Niveau 8 « Les formules modernes » : six exercices (un par leçon), le projet, le résumé
et la clôture. DEC-058 : énoncé complet à l'écran d'abord (cases de réponse vides), puis la correction ne complète que
la partie manquante. Tous les nombres sont recalculés dans verifier.py. Données fictives (Actu-Basics Assurance)."""
from n8 import T, carton, sch, schema, code, ecrire
from ecrire_fr import (CONTRATS, PRIMES, F_AGE, tranche, coef_age, coef_region, n, dec, TAB_C)

CMT = ("# Excel Niveau 8 — exercices gradués, projet de niveau, résumé et clôture (FR). Généré par ecrire_ex.py.\n"
       "# DEC-058 : énoncé complet d'abord, la correction ne complète que les cases vides. Chiffres recalculés par verifier.py.\n"
       "# Un exercice par leçon, dans l'ordre 1 à 6 (vidéos fusionnées : leçon k + exercice k). Données fictives.\n")


def enonce(id_, cols, lignes, etat, voix, titre, n_ex, **kw):
    s = sch(id_, cols, lignes, etat if isinstance(etat, list) else [etat], voix, titre, image="john-prof-invite", etiquette=f"EXERCICE {n_ex}",
            bulle="Pause !", a_bulle="mot:pause", apres=6, **kw)
    s["compte_a_rebours"] = True
    return s


def correction(id_, cols, lignes, etats, voix, titre, n_ex, pouce, **kw):
    return sch(id_, cols, lignes, etats, voix, "Correction · " + titre, etiquette=f"EXERCICE {n_ex}", couleur="or",
               poses=[("john-prof-pouce", pouce)], apres=2.0, fondu=0, **kw)


seq = [
 {"id": "ex-00-titre", "type": "chapitre", "numero": 7, "etapes": ["1", "2", "3", "4", "5", "6", "EX"],
  "surtitre": "DERNIÈRE ÉTAPE", "titre": "Exercices et projet de niveau",
  "detail": "Six exercices du plus simple au type examen, puis un projet complet", "duree_min": 4, "fondu": 0,
  "son": "jingle", "zoom_continu": True, "perso": {"image": "john-prof-pouce"}},
 carton("ex-00-methode", "MÉTHODE", "Lis l'énoncé, mets pause, cherche, puis compare", None,
  "Place maintenant aux exercices. Il y en a six, du plus simple au type examen, puis un projet qui répond à la "
  "question du début. Pour chacun, lis l'énoncé, mets la vidéo en pause et cherche, avant de regarder la correction.",
  image="john-prof-neutre", detail="Six exercices gradués, puis le projet du Niveau 8. Toutes les données sont fictives."),
]

# ---------------------------------------------------------------- exercice 1 : SI.CONDITIONS et SI.MULTIPLE
ASSURES = [("A-1", 19, "Est"), ("A-2", 30, "Nord"), ("A-3", 60, "Sud"), ("A-4", 75, "Ouest")]
E1 = T([["Assuré", "Âge", "Tranche", "Région", "Coef"]] + [[a, str(g), None, r, None] for a, g, r in ASSURES])
TR1 = {f"C{i}": tranche(g) for i, (_, g, _) in enumerate(ASSURES, 2)}
CO1 = {f"E{i}": dec(coef_region(r)) for i, (_, _, r) in enumerate(ASSURES, 2)}
seq += [
 enonce("ex-01-enonce", 5, 5, {"valeurs": E1, "actif": "C2", "zone_nom": "C2", "formule": F_AGE,
  "note": "Coef : SI.MULTIPLE, Nord 1,1 · Sud 0,9 · sinon 1"},
  "Commençons par le premier exercice. On reprend la formule des tranches d'âge, et le coefficient régional de la "
  "leçon, un virgule un pour le Nord, zéro virgule neuf pour le Sud, et un ailleurs. Trouve la tranche et le "
  "coefficient de ces quatre assurés. Attention à l'assuré qui a soixante ans pile. Mets la vidéo en pause et cherche.",
  "Tranches et coefficients", 1),
 correction("ex-01-correction", 5, 5, [
   {"valeurs": E1, "actif": "C2", "zone_nom": "C2", "formule": F_AGE},
   {"a": "mot:dix-neuf", "valeurs": {"C2": TR1["C2"], "C3": TR1["C3"]}, "note": "19 < 25 : Jeune · 30 < 60 : Adulte"},
   {"a": "mot:pile", "valeurs": {"C4": TR1["C4"], "C5": TR1["C5"]}, "actif": "C4", "zone_nom": "C4",
    "note": "60 < 60 : faux, donc Senior", "remplissages": {"C4": "vert"}},
   {"a": "mot:coefficients", "valeurs": CO1, "actif": "E2", "zone_nom": "E2", "remplissages": {},
    "formule": '=SI.MULTIPLE(D2;"Nord";1,1;"Sud";0,9;1)', "note": "Est et Ouest : aucune valeur de la liste, donc 1",
    "resultat": "Jeune, Adulte, Senior, Senior · 1 ; 1,1 ; 0,9 ; 1"}],
  "Voici maintenant la correction. Dix-neuf ans, c'est moins de vingt-cinq, donc Jeune. Trente ans, c'est moins de "
  "soixante, donc Adulte. Soixante ans pile n'est pas plus petit que soixante, ce test est faux, et l'assuré est "
  "Senior, comme celui de soixante-quinze ans. Passons maintenant aux coefficients. L'Est et l'Ouest ne sont pas dans la liste, "
  "ils prennent la valeur par défaut, un. Le Nord donne un virgule un, et le Sud zéro virgule neuf.",
  "tranches et coefficients", 1, "mot:sud"),
]

# ---------------------------------------------------------------- exercice 2 : SIERREUR ou SI.NON.DISP
E2 = T([["Situation", "Erreur", "Que faire ?"], ["Ratio 300 / 0", None, None], ["Code VIE absent", None, None],
        ["RECHERCHX(…)", None, None]])
R2 = {"B2": "#DIV/0!", "C2": "SIERREUR", "B3": "#N/A", "C3": "SI.NON.DISP", "B4": "#NOM?", "C4": "Corriger"}
seq += [
 enonce("ex-02-enonce", 3, 4, {"valeurs": E2, "actif": "B2", "zone_nom": "B2", "formule": "",
  "note": "Quelle erreur, et faut-il la remplacer ?"},
  "Voici le deuxième exercice. Pour chaque situation, quelle erreur Excel affiche-t-il ? Et que faut-il faire, "
  "remplacer l'erreur avec SIERREUR, la remplacer avec SI.NON.DISP, ou corriger la formule ? Mets la vidéo en pause "
  "et cherche.", "Choisir la bonne réponse à une erreur", 2, larg=300),
 correction("ex-02-correction", 3, 4, [
   {"valeurs": E2, "actif": "B2", "zone_nom": "B2", "formule": ""},
   {"a": "mot:division", "valeurs": {"B2": R2["B2"], "C2": R2["C2"]}, "remplissages": {"C2": "vert"}},
   {"a": "mot:absent", "valeurs": {"B3": R2["B3"], "C3": R2["C3"]}, "remplissages": {"C2": "vert", "C3": "vert"}},
   {"a": "mot:cacher", "valeurs": {"B4": R2["B4"], "C4": R2["C4"]},
    "remplissages": {"C2": "vert", "C3": "vert", "C4": "rouge"},
    "resultat": "On remplace une erreur prévue, on corrige une faute"}],
  "Voici maintenant la correction. Une division par zéro donne l'erreur #DIV/0!. Elle est prévue, pour un contrat "
  "sans prime, et SIERREUR la remplace par un texte. Un code absent de la table donne l'erreur #N/A. On choisit "
  "SI.NON.DISP, qui ne remplace que cette erreur-là. Enfin, une faute dans le nom de la fonction donne l'erreur "
  "#NOM?. Il ne faut surtout pas la cacher, il faut corriger la formule.",
  "erreurs et remèdes", 2, "mot:corriger", larg=300),
]

# ---------------------------------------------------------------- exercice 3 : LET
F3 = "=LET(t;C2*1,5;f;t*0,1;t+f)"
E3 = T([["Nom", "Calcul", "Valeur"], ["Base", "", "1 200"], ["t", "Base × 1,5", None], ["f", "t × 0,1", None],
        ["Résultat", "t + f", None]])
seq += [
 enonce("ex-03-enonce", 3, 5, {"valeurs": E3, "actif": "C5", "zone_nom": "C5", "formule": F3,
  "note": "Que vaut chaque nom, et quel est le résultat ?"},
  f"Voici le troisième exercice. La base vaut mille deux cents euros, en C2. On écrit la formule {F3}. Que valent "
  f"les noms t et f, et quel résultat la formule renvoie-t-elle ? Mets la vidéo en pause et cherche.",
  "Suivre un LET pas à pas", 3),
 correction("ex-03-correction", 3, 5, [
   {"valeurs": E3, "actif": "C5", "zone_nom": "C5", "formule": F3},
   {"a": "mot:multipliée", "valeurs": {"C3": "1 800"}, "note": "t = 1 200 × 1,5 = 1 800", "actif": "C3"},
   {"a": "mot:dixième", "valeurs": {"C4": "180"}, "note": "f = 1 800 × 0,1 = 180", "actif": "C4"},
   {"a": "mot:renvoie", "valeurs": {"C5": "1 980"}, "note": "t + f = 1 800 + 180 = 1 980", "actif": "C5",
    "resultat": "La formule renvoie 1 980"}],
  "Voici maintenant la correction. Le nom t reçoit la base multipliée par un virgule cinq, soit mille huit cents. Le "
  "nom f reçoit un dixième de t, soit cent quatre-vingts. Le dernier argument est le calcul final, t plus f. La "
  "formule renvoie donc mille huit cents plus cent quatre-vingts, soit mille neuf cent quatre-vingts euros.",
  "un LET pas à pas", 3, "mot:renvoie"),
]

# ---------------------------------------------------------------- exercice 4 : matrices dynamiques
CP = [(c[0], c[2], p) for c, p in zip(CONTRATS, PRIMES)]
BAS = sorted(CP, key=lambda x: x[2])[:2]
F4 = "=PRENDRE(TRIER(CHOISIRCOLS(Contrats;1;3);2;1);2)"
E4 = T([["Contrat", "Région", "Prime", "", "Contrat", "Prime"]] + [[c, r, n(p)] for c, r, p in CP])
seq += [
 enonce("ex-04-enonce", 6, 6, {"valeurs": E4, "actif": "E2", "zone_nom": "E2", "formule": "", "tableau": TAB_C,
  "note": "En E2 : les deux plus petites primes, en une formule"},
  "Voici le quatrième exercice. Le tableau Contrats contient les primes tarifées des cinq contrats. En E2, écris une "
  "seule formule qui affiche le contrat et la prime des deux plus petites primes, de la plus petite à la plus "
  "grande. Mets la vidéo en pause et cherche.", "Les deux plus petites primes", 4),
 correction("ex-04-correction", 6, 6, [
   {"valeurs": E4, "actif": "E2", "zone_nom": "E2", "formule": "", "tableau": TAB_C},
   {"a": "mot:choisircols", "formule": F4, "hl": "formule", "taper": True},
   {"a": "mot:croissant", "hl": None, "taper": False, "note": "CHOISIRCOLS : colonnes 1 et 3 · TRIER(…;2;1) : croissant"},
   {"a": "mot:premières", "selection": "E2:F3", "note": "PRENDRE(…;2) : les 2 premières lignes",
    "valeurs": {"E2": BAS[0][0], "F2": n(BAS[0][2]), "E3": BAS[1][0], "F3": n(BAS[1][2])},
    "resultat": "P-505 : 900 € · P-503 : 960 €"}],
  f"Voici maintenant la correction. En E2, on écrit {F4}. CHOISIRCOLS garde le contrat et la prime. TRIER range les "
  f"lignes selon la deuxième colonne, et le un demande l'ordre croissant. Enfin, PRENDRE garde les deux premières "
  f"lignes. Le résultat se déverse. P-505, neuf cents euros, puis P-503, neuf cent soixante euros.",
  "les deux plus petites primes", 4, "mot:déverse"),
]

# ---------------------------------------------------------------- exercice 5 : SOMMEPROD
CPD = [[c[0], c[2], n(p), c[3]] for c, p in zip(CONTRATS, PRIMES)]
SANTE = sum(p for c, p in zip(CONTRATS, PRIMES) if c[3] == "Santé")
NORD_SANTE = sum(p for c, p in zip(CONTRATS, PRIMES) if c[2] == "Nord" and c[3] == "Santé")
E5 = T([["Contrat", "Région", "Prime", "Produit"]] + CPD + [["Santé", "", None], ["Nord et Santé", "", None]])
seq += [
 enonce("ex-05-enonce", 4, 8, {"valeurs": E5, "actif": "C7", "zone_nom": "C7", "formule": "",
  "note": "Avec SOMMEPROD : total Santé, puis total Nord et Santé"},
  "Voici le cinquième exercice. Avec SOMMEPROD, calcule en C7 le total des primes du produit Santé, puis en C8 le "
  "total des primes à la fois du Nord et du produit Santé. Écris les formules et les résultats. Mets la vidéo en "
  "pause et cherche.", "Totaux avec conditions", 5),
 correction("ex-05-correction", 4, 8, [
   {"valeurs": E5, "actif": "C7", "zone_nom": "C7", "formule": ""},
   {"a": "mot:sommeprod", "formule": '=SOMMEPROD((D2:D6="Santé")*C2:C6)', "hl": "formule", "taper": True},
   {"a": "mot:soit", "hl": None, "taper": False, "valeurs": {"C7": n(SANTE)}, "note": "1 350 + 1 320 = 2 670"},
   {"a": "mot:multiplie", "actif": "C8", "zone_nom": "C8", "hl": "formule", "taper": True,
    "formule": '=SOMMEPROD((B2:B6="Nord")*(D2:D6="Santé")*C2:C6)'},
   {"a": "mot:passe", "hl": None, "taper": False, "valeurs": {"C8": n(NORD_SANTE)},
    "note": "Seul P-504 est du Nord et en Santé : 1 320", "resultat": "Santé : 2 670 € · Nord et Santé : 1 320 €"}],
  "Voici maintenant la correction. En C7, on écrit =SOMMEPROD((D2:D6=\"Santé\")*C2:C6). Le test vaut un pour P-502 et "
  "P-504, les deux contrats Santé. Le total vaut mille trois cent cinquante plus mille trois cent vingt, soit deux "
  "mille six cent soixante-dix. En C8, on multiplie les deux tests, et on écrit "
  "=SOMMEPROD((B2:B6=\"Nord\")*(D2:D6=\"Santé\")*C2:C6). Seul P-504 passe les deux tests, et le total vaut mille "
  "trois cent vingt.", "totaux avec conditions", 5, "mot:trois#3"),
]

# ---------------------------------------------------------------- exercice 6 : LAMBDA (type examen)
F6 = "=LAMBDA(prime;sinistres;prime-sinistres)"
M6 = [("P-501", 1000, 400), ("P-502", 1500, 900), ("P-503", 800, 1000)]
E6 = T([["Contrat", "Prime", "Sinistres", "Marge"]] + [[c, n(p), n(s), None] for c, p, s in M6]
       + [["LAMBDA seule", "", "", None]])
mg = lambda p, s: p - s
seq += [
 enonce("ex-06-enonce", 4, 5, [{"valeurs": E6, "actif": "D2", "zone_nom": "D2", "formule": "",
  "boite": {"titre": "Nouveau nom", "champs": [["Nom", "MARGE"], ["Zone", "Classeur"], ["Fait référence à", F6]]}},
  {"a": "mot:renvoie", "boite": None, "note": "=MARGE(B2;C2) en D2:D4 · et la LAMBDA seule en D5 ?"}],
  "Voici le sixième exercice, de type examen. On a nommé MARGE la fonction LAMBDA, avec deux paramètres, la prime et "
  "les sinistres, et le calcul prime moins sinistres. Que renvoie =MARGE(B2;C2) pour chaque contrat ? Et que "
  "renvoie la fonction LAMBDA seule, écrite dans une cellule sans valeur ? Mets la vidéo en pause et cherche.",
  "Une fonction MARGE", 6),
 correction("ex-06-correction", 4, 5, [
   {"valeurs": E6, "actif": "D2", "zone_nom": "D2", "formule": "=MARGE(B2;C2)"},
   {"a": "mot:aussi", "valeurs": {"D2": n(mg(1000, 400)), "D3": n(mg(1500, 900))}, "selection": "D2:D3",
    "note": "1 000 − 400 = 600 · 1 500 − 900 = 600"},
   {"a": "mot:négative", "valeurs": {"D4": n(mg(800, 1000)).replace("-", "−")}, "actif": "D4", "zone_nom": "D4",
    "selection": None, "note": "800 − 1 000 = −200 : les sinistres dépassent la prime", "remplissages": {"D4": "rouge"}},
   {"a": "mot:calc", "actif": "D5", "zone_nom": "D5", "formule": F6, "valeurs": {"D5": "#CALC!"}, "faux": True,
    "note": "Sans valeurs, la fonction ne calcule rien", "resultat": "600 · 600 · −200 · et #CALC!"}],
  "Voici maintenant la correction. Pour P-501, mille moins quatre cents donne six cents. Pour P-502, mille cinq "
  "cents moins neuf cents donne aussi six cents. Pour P-503, huit cents moins mille donne moins deux cents. La marge "
  "est négative, car les sinistres dépassent la prime. Enfin, la fonction LAMBDA seule, sans valeurs, renvoie "
  "l'erreur #CALC!.", "une fonction MARGE", 6, "mot:calc"),
]

# ---------------------------------------------------------------- projet du niveau : la grille tarifaire
PROJ = [(c[0], c[1], c[2], c[4]) for c in CONTRATS]
EP = T([["Contrat", "Âge", "Région", "Base", "Prime"]] + [[c, str(a), r, n(b), None] for c, a, r, b in PROJ]
       + [["Nord", "", "", "", None], ["Total", "", "", "", None]])
NORD = sum(p for c, p in zip(CONTRATS, PRIMES) if c[2] == "Nord")
TOTAL = sum(PRIMES)
F_PRIME = ["=LAMBDA(age;region;base;", "  LET(ca;SI.CONDITIONS(age<25;1,3;", "               age<60;1;VRAI;1,2);",
           '      cr;SI.MULTIPLE(region;"Nord";1,1;', '                     "Sud";0,9;1);', "      base*ca*cr))"]
seq += [
 carton("ex-07-projet-enonce", "PROJET DU NIVEAU 8", "La grille tarifaire", [
   ("Âge : 1,3 avant 25 ans · 1 avant 60 ans · sinon 1,2", "mot:d'âge"),
   ("Région : Nord 1,1 · Sud 0,9 · ailleurs 1", "mot:régional"),
   ("Une fonction PRIME(âge;région;base) avec LET", "mot:fonction"),
   ("Cinq primes, total du Nord, total général", "mot:total")],
  "Voici enfin le projet du Niveau 8, la question du début. La prime d'un contrat vaut la base, multipliée par un "
  "coefficient d'âge et par un coefficient régional. Le coefficient d'âge vaut un virgule trois avant vingt-cinq ans, "
  "un avant soixante ans, et sinon un virgule deux. Le coefficient régional vaut un virgule un pour le Nord, zéro "
  "virgule neuf pour le Sud, et un ailleurs. Crée une fonction PRIME, avec LET et LAMBDA. Puis calcule les cinq "
  "primes, le total du Nord avec SOMMEPROD, et le total général. Mets la vidéo en pause, et écris tout.",
  image="john-prof-invite", apres=10, compte_a_rebours=True, transition="pinceau"),
 code("ex-07-projet-fonction", F_PRIME, [
   {"visibles": 0},
   {"a": "mot:paramètres", "visibles": 1, "actif": 1},
   {"a": "mot:ca", "visibles": 3, "actif": None, "hl": [2, 3]},
   {"a": "mot:cr", "visibles": 5, "hl": [4, 5]},
   {"a": "mot:produit", "visibles": 6, "hl": [6], "note": "PRIME = base × coefficient d'âge × coefficient régional"}],
  "Voici maintenant la correction. Dans le Gestionnaire de noms, on crée le nom PRIME. La fonction LAMBDA reçoit "
  "trois paramètres, l'âge, la région et la base. Dans un LET, le nom ca reçoit le coefficient d'âge, calculé avec "
  "SI.CONDITIONS. Le nom cr reçoit le coefficient régional, calculé avec SI.MULTIPLE. Le calcul final est le produit "
  "de la base par ca et par cr.", "Correction · la fonction PRIME", etiquette="PROJET DU NIVEAU 8", couleur="or",
  fenetre="Gestionnaire de noms · PRIME · Fait référence à", apres=1.5, taille_code=30),
 schema("ex-07-projet-correction", 5, 8, [
   {"valeurs": EP, "actif": "E2", "zone_nom": "E2", "formule": ""},
   {"a": "mot:écrit", "formule": "=PRIME(B2;C2;D2)", "hl": "formule", "taper": True},
   {"a": "mot:quatre", "hl": None, "taper": False, "valeurs": dict(EP, E2=n(PRIMES[0])),
    "note": "1 000 × 1,3 × 1,1 = 1 430"},
   {"a": "mot:recopie", "selection": "E2:E6", "note": "1 500 × 1 × 0,9 = 1 350 · 800 × 1,2 × 1 = 960",
    "valeurs": dict(EP, **{f"E{i}": n(p) for i, p in enumerate(PRIMES, 2)})},
   {"a": "mot:e7", "selection": None, "actif": "E7", "zone_nom": "E7", "formule": '=SOMMEPROD((C2:C6="Nord")*E2:E6)',
    "valeurs": dict(EP, **{f"E{i}": n(p) for i, p in enumerate(PRIMES, 2)}, E7=n(NORD)), "note": "1 430 + 1 320 = 2 750"},
   {"a": "mot:général", "actif": "E8", "zone_nom": "E8", "formule": "=SOMME(E2:E6)",
    "valeurs": dict(EP, **{f"E{i}": n(p) for i, p in enumerate(PRIMES, 2)}, E7=n(NORD), E8=n(TOTAL)),
    "note": "1 430 + 1 350 + 960 + 1 320 + 900 = 5 960",
    "resultat": "Une fonction, cinq primes : Nord 2 750 €, total 5 960 €"}],
  "En E2, on écrit =PRIME(B2;C2;D2). Pour P-501, vingt-deux ans dans le Nord, mille fois un virgule trois fois un "
  "virgule un donne mille quatre cent trente. On recopie la formule. P-502 donne mille trois cent cinquante, P-503 "
  "neuf cent soixante, P-504 mille trois cent vingt, et P-505 neuf cents. En E7, la somme des primes du Nord vaut "
  "deux mille sept cent cinquante. En E8, le total général vaut cinq mille neuf cent soixante euros. Si un "
  "coefficient change, on modifie la fonction PRIME une seule fois.", "Correction · cinq primes et deux totaux",
  etiquette="PROJET DU NIVEAU 8", couleur="or", poses=[("john-prof-pouce", "mot:général")], apres=2.5, fondu=0,
  larg=160),
]

# ---------------------------------------------------------------- clôture (DEC-057, DEC-029, résumé)
seq += [
 carton("ex-90-resume", "RÉSUMÉ DU NIVEAU 8", "Ce qu'il faut retenir", [
   ("SI.CONDITIONS et SI.MULTIPLE · plus de SI imbriqués", "mot:imbriqués"),
   ("SIERREUR pour une erreur prévue · SI.NON.DISP pour #N/A seulement", "mot:prévue"),
   ("LET : nommer les étapes d'un calcul", "mot:étapes"),
   ("SEQUENCE, CHOISIRCOLS, PRENDRE, ASSEMB.V · zone de déversement libre", "mot:déversement"),
   ("SOMMEPROD avec conditions · LAMBDA : ta propre fonction", "mot:lambda")],
  "Résumons le Niveau 8. SI.CONDITIONS et SI.MULTIPLE remplacent les SI imbriqués. SIERREUR remplace une erreur "
  "prévue, et SI.NON.DISP ne remplace que l'erreur #N/A. LET donne un nom aux étapes d'un calcul. SEQUENCE, "
  "CHOISIRCOLS, PRENDRE et ASSEMB.V renvoient des tableaux entiers, à condition que la zone de déversement soit libre. "
  "SOMMEPROD fait des totaux avec conditions, et LAMBDA crée ta propre fonction.", image="john-prof-livre",
  apres=1.5, transition="pinceau"),
 carton("ex-91-action", "À TOI DE JOUER", "Quelle formule vas-tu moderniser ?", None,
  "Si cette vidéo t'a aidé, clique sur j'aime, partage-la et abonne-toi. Et dis-moi en commentaire combien "
  "d'exercices tu as réussis sur six, et quelle vieille formule tu vas remplacer par une formule moderne !",
  image="john-prof-joie", detail="Réponds en commentaire · clique sur j'aime · partage la vidéo · abonne-toi"),
 carton("ex-92-suite", "LA SUITE", "Niveau 9 : simulation et calculs financiers", None,
  "La suite, ce sera le Niveau 9, la simulation et les calculs financiers. Tu y feras des tables de scénarios, des "
  "valeurs cibles, des emprunts et des placements, avec les formules de ce niveau.", image="john-prof-cahier",
  detail="Scénarios, valeur cible, emprunts, placements. Bientôt sur la chaîne."),
 carton("ex-93-merci", "MERCI", "Bravo, tu as terminé le Niveau 8 !", None,
  "Merci d'avoir suivi tout le Niveau 8. Bravo pour ton travail, et à très bientôt sur Actu-Basics !",
  image="john-prof-pouce", detail="Parcours Excel · Actu-Basics"),
 {"id": "ex-99-fin", "type": "fin", "texte": "Merci et à bientôt !",
  "lien": "Actu-Basics Excel · Niveau 8 · Les formules modernes",
  "mentions": ["Données fictives · Actu-Basics Assurance est une entreprise fictive"], "duree_min": 6},
]
for s in seq:
    if s["id"] == "ex-91-action":
        s["perso"].update(bulle="Ton score ?", a_bulle=1.0)
    if s["id"] == "ex-93-merci":
        s["perso"].update(bulle="À bientôt !", a_bulle=1.0)
    if s["id"] in ("ex-91-action", "ex-92-suite", "ex-93-merci", "ex-00-methode", "ex-07-projet-fonction"):
        s.pop("transition", None)
if __name__ == "__main__":
    ecrire("exercices", "actu-basics-n8-exercices-fr", seq, commentaire=CMT)
    print("exercices écrits")
