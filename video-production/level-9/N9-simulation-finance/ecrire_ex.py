#!/usr/bin/env python3
"""Écrit exercices-fr.yaml du Niveau 9 « Simulation et calculs financiers » : six exercices (un par leçon), le projet,
le résumé et la clôture. DEC-058 : énoncé complet à l'écran d'abord (cases de réponse vides), puis la correction ne
complète que la partie manquante. Tous les nombres sont recalculés dans verifier.py. Données fictives."""
from n9 import T, carton, sch, ecrire, money as m, pct
from ecrire_fr import VC, VA, VPM, VAN, TRI, NormalDist, SIM, MOY, C995, BOITE_VC, BOITE_TD, BOITE_S

CMT = ("# Excel Niveau 9 — exercices gradués, projet de niveau, résumé et clôture (FR). Généré par ecrire_ex.py.\n"
       "# DEC-058 : énoncé complet d'abord, la correction ne complète que les cases vides. Chiffres recalculés par verifier.py.\n"
       "# Un exercice par leçon, dans l'ordre 1 à 6 (vidéos fusionnées : leçon k + exercice k). Données fictives.\n")


def enonce(id_, cols, lignes, etat, voix, titre, n_ex, **kw):
    s = sch(id_, cols, lignes, etat if isinstance(etat, list) else [etat], voix, titre, image="john-prof-invite",
            etiquette=f"EXERCICE {n_ex}", bulle="Pause !", a_bulle="mot:pause", apres=6, **kw)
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
  "Place maintenant aux exercices. Il y en a six, du plus simple au type examen, puis un projet qui simule mille "
  "années de sinistres. Pour chacun, lis l'énoncé, mets la vidéo en pause et cherche, avant de regarder la "
  "correction.", image="john-prof-neutre",
  detail="Six exercices gradués, puis le projet du Niveau 9. Toutes les données sont fictives."),
]

# ---------------------------------------------------------------- exercice 1 : VC et VPM
V1, M1 = VC(0.02, 8, 0, -5000), VPM(0.048 / 12, 36, 15000)
E1 = T([["Placement", "5 000"], ["Taux annuel", "2 %"], ["Années", "8"], ["Valeur finale", None], ["", ""],
        ["Prêt", "15 000"], ["Taux annuel", "4,8 %"], ["Durée (mois)", "36"], ["Mensualité", None]])
seq += [
 enonce("ex-01-enonce", 2, 9, {"valeurs": E1, "actif": "B4", "zone_nom": "B4", "formule": ""},
  "Commençons par le premier exercice. Un assuré place cinq mille euros à deux pour cent par an pendant huit ans. "
  "Quelle somme aura-t-il à la fin ? Il emprunte aussi quinze mille euros à quatre virgule huit pour cent par an, "
  "remboursés en trente-six mois. Quelle est sa mensualité ? Mets la vidéo en pause et cherche.",
  "Un placement et un prêt", 1, larg=280, haut=44),
 correction("ex-01-correction", 2, 9, [
   {"valeurs": E1, "actif": "B4", "zone_nom": "B4", "formule": ""},
   {"a": "mot:capitalise", "formule": "=VC(B2;B3;0;-B1)", "valeurs": {"B4": m(V1)},
    "note": "5 000 × 1,02⁸ = 5 858,30"},
   {"a": "mot:douze", "actif": "B9", "zone_nom": "B9", "formule": "=VPM(B7/12;B8;B6)", "valeurs": {"B9": m(M1)},
    "note": "Taux mensuel : 4,8 % ÷ 12 = 0,4 %", "resultat": "5 858,30 € · mensualité 448,22 €"}],
  "Voici maintenant la correction. Pour le placement, on capitalise avec la fonction VC, au taux de deux pour cent, "
  "sur huit périodes, avec moins cinq mille en valeur actuelle. On trouve cinq mille huit cent cinquante-huit euros "
  "et trente centimes, c'est cinq mille fois un virgule zéro deux puissance huit. Pour le prêt, on divise le taux "
  "par douze, soit zéro virgule quatre pour cent par mois, sur trente-six mois. La mensualité vaut quatre cent "
  "quarante-huit euros et vingt-deux centimes.", "un placement et un prêt", 1, "mot:mensualité", larg=280, haut=44),
]

# ---------------------------------------------------------------- exercice 2 : VAN et TRI
FL2 = [-30000, 12000, 12000, 12000]
V2, T2 = VAN(0.10, FL2[1:]) + FL2[0], TRI(FL2)
E2 = T([["Année", "Flux"], ["0", "-30 000"], ["1", "12 000"], ["2", "12 000"], ["3", "12 000"], ["", ""],
        ["VAN à 10 %", None], ["TRI", None]])
seq += [
 enonce("ex-02-enonce", 2, 8, {"valeurs": E2, "actif": "B7", "zone_nom": "B7", "formule": ""},
  "Voici le deuxième exercice, de type examen. Un projet coûte trente mille euros, puis rapporte douze mille euros "
  "par an pendant trois ans. L'entreprise exige dix pour cent. Calcule la VAN et le TRI. Faut-il accepter le "
  "projet ? Mets la vidéo en pause et cherche.", "Accepter ou refuser un projet", 2, larg=280),
 correction("ex-02-correction", 2, 8, [
   {"valeurs": E2, "actif": "B7", "zone_nom": "B7", "formule": ""},
   {"a": "mot:écrit", "formule": "=VAN(10%;B3:B5)+B2", "valeurs": {"B7": m(V2)},
    "note": "12 000 × 2,4869 − 30 000 = −157,78"},
   {"a": "mot:tri", "actif": "B8", "zone_nom": "B8", "formule": "=TRI(B2:B5)", "valeurs": {"B8": pct(T2)}},
   {"a": "mot:refuse", "note": "TRI 9,70 % < 10 % exigés", "resultat": "VAN négative : on refuse le projet"}],
  "Voici maintenant la correction. En B7, on écrit =VAN(10%;B3:B5)+B2. Les trois flux actualisés valent ensemble "
  "vingt-neuf mille huit cent quarante-deux euros, un peu moins que les trente mille investis. La VAN est négative, "
  "moins cent cinquante-huit euros environ. Le TRI confirme ce verdict. Il vaut neuf virgule sept pour cent, sous les dix pour "
  "cent exigés. On refuse donc le projet, de justesse.", "accepter ou refuser", 2, "mot:refuse", larg=280),
]

# ---------------------------------------------------------------- exercice 3 : valeur cible
A3 = VA(0.004, 36, -400)
E3 = T([["Montant emprunté", "15 000"], ["Taux annuel", "4,8 %"], ["Durée (mois)", "36"], ["Mensualité", m(M1)]])
seq += [
 enonce("ex-03-enonce", 2, 6, {"valeurs": E3, "actif": "B4", "zone_nom": "B4", "formule": "=VPM(B2/12;B3;B1)",
  "note": "Quelles cellules dans la boîte, et quel montant ?"},
  "Voici le troisième exercice. On reprend le prêt de l'exercice un. L'assuré ne peut payer que quatre cents euros "
  "par mois. Avec la valeur cible, combien peut-il emprunter ? Donne les trois cases de la boîte, puis le montant. "
  "Mets la vidéo en pause et cherche.", "Le montant pour 400 € par mois", 3, larg=280),
 correction("ex-03-correction", 2, 6, [
   {"valeurs": E3, "actif": "B4", "zone_nom": "B4", "formule": "=VPM(B2/12;B3;B1)"},
   {"a": "mot:boîte", "boite": BOITE_VC("B4", "-400", "B1")},
   {"a": "mot:trouve", "boite": None, "valeurs": {"B1": m(A3), "B4": "-400,00"}, "selection": "B1"},
   {"a": "mot:contrôle", "note": "Contrôle : =VA(0,4%;36;-400) = 13 386,35", "resultat": "13 386,35 € empruntables"}],
  "Voici maintenant la correction. Dans la boîte, la cellule à définir est la mensualité B4, la valeur à atteindre "
  "est moins quatre cents, car c'est un paiement, et la cellule à modifier est le montant B1. Excel trouve treize "
  "mille trois cent quatre-vingt-six euros et trente-cinq centimes. Petit contrôle avec la fonction VA, qui donne "
  "le même montant.", "le montant pour 400 € par mois", 3, "mot:contrôle", larg=280),
]

# ---------------------------------------------------------------- exercice 4 : table de données
TX4 = [0.01, 0.02, 0.03]
E4 = dict(T([["Placement", "5 000"], ["Taux annuel", "2 %"], ["Années", "8"], ["Valeur finale", m(V1)]]),
          **T([["Taux", m(V1)]] + [[pct(t, 0), None] for t in TX4], c0=3))
seq += [
 enonce("ex-04-enonce", 5, 5, {"valeurs": E4, "actif": "E1", "zone_nom": "E1", "formule": "=B4", "selection": "D1:E4",
  "note": "Quelle cellule d'entrée, et quelles valeurs ?"},
  "Voici le quatrième exercice. On reprend le placement de cinq mille euros sur huit ans. On veut la valeur finale "
  "pour trois taux, un, deux et trois pour cent, avec une table de données. Quelle cellule d'entrée faut-il donner, "
  "et en ligne ou en colonne ? Quelles valeurs obtient-on alors ? Mets la vidéo en pause et cherche.",
  "Trois taux d'un coup", 4, larg=200),
 correction("ex-04-correction", 5, 5, [
   {"valeurs": E4, "actif": "E1", "zone_nom": "E1", "formule": "=B4", "selection": "D1:E4"},
   {"a": "mot:colonne#2", "boite": BOITE_TD("", "B2")},
   {"a": "mot:ok", "boite": None, "valeurs": {f"E{k + 2}": m(VC(t, 8, 0, -5000)) for k, t in enumerate(TX4)}},
   {"a": "mot:points", "note": "De 1 % à 3 % : + 919,57 €", "resultat": "5 414,28 · 5 858,30 · 6 333,85"}],
  "Voici maintenant la correction. Les taux sont écrits en colonne, donc on remplit la cellule d'entrée en colonne, "
  "avec le taux du modèle, B2. On clique sur OK. Un pour cent donne cinq mille quatre cent quatorze euros, deux pour "
  "cent cinq mille huit cent cinquante-huit, et trois pour cent six mille trois cent trente-quatre. Deux points de "
  "taux rapportent plus de neuf cents euros sur huit ans.", "trois taux d'un coup", 4, "mot:points", larg=200),
]

# ---------------------------------------------------------------- exercice 5 : Solveur
E5 = T([["", "Montant", "Rendement"], ["Actions (6 %)", None, None], ["Obligations (3 %)", None, None],
        ["Total", "500 000", None]])
seq += [
 enonce("ex-05-enonce", 3, 5, {"valeurs": E5, "actif": "C4", "zone_nom": "C4", "formule": "=C2+C3",
  "note": "Au moins 40 % en obligations : quelle répartition ?"},
  "Voici le cinquième exercice. On place cinq cent mille euros. Les actions rapportent six pour cent, les "
  "obligations trois pour cent. La règle impose au moins quarante pour cent en obligations. Écris les paramètres du "
  "Solveur, puis donne la meilleure répartition et son rendement. Mets la vidéo en pause et cherche.",
  "Placer 500 000 € au mieux", 5, larg=250),
 correction("ex-05-correction", 3, 5, [
   {"valeurs": E5, "actif": "C4", "zone_nom": "C4", "formule": "=C2+C3"},
   {"a": "mot:paramètres", "boite": BOITE_S("C4", "Max", "B2:B3", "B4 = 500 000 · B3 >= 40 % × B4")},
   {"a": "mot:résoudre", "boite": None, "valeurs": {"B2": "300 000", "B3": "200 000", "C2": "18 000", "C3": "6 000",
                                                   "C4": "24 000"}},
   {"a": "mot:plafond", "note": "300 000 × 6 % + 200 000 × 3 % = 24 000", "resultat": "Rendement maximal : 24 000 €"}],
  "Voici maintenant la correction. Dans les paramètres du Solveur, l'objectif est le rendement C4, à maximiser, les "
  "variables sont les deux montants, et les contraintes sont un total de cinq cent mille, et des obligations d'au "
  "moins quarante pour cent du total. On clique sur Résoudre. Les actions rapportent plus, donc le Solveur les "
  "pousse jusqu'au plafond permis, trois cent mille euros, et laisse deux cent mille en obligations. Le rendement "
  "vaut vingt-quatre mille euros.", "placer 500 000 € au mieux", 5, "mot:plafond", larg=250),
]

# ---------------------------------------------------------------- exercice 6 : loi normale inverse
N6 = NormalDist(200, 30)
E6 = T([["Formule", "Résultat"], ["=LOI.NORMALE.INVERSE.N(0,5;200;30)", None], ["=LOI.NORMALE.INVERSE.N(0,9;200;30)", None],
        ["=ALEA.ENTRE.BORNES(1;4)", None]])
seq += [
 enonce("ex-06-enonce", 2, 5, {"valeurs": E6, "actif": "B2", "zone_nom": "B2", "formule": "",
  "note": "Valeur exacte pour les deux premières, valeurs possibles pour la troisième"},
  "Voici le sixième exercice, de type examen. Le coût d'un sinistre suit une loi normale de moyenne deux cents "
  "euros et d'écart type trente. Que renvoient ces trois formules ? Pour la dernière, donne les valeurs possibles. "
  "Un indice, le quantile à quatre-vingt-dix pour cent de la loi normale centrée réduite vaut un virgule deux huit "
  "un six. Mets la vidéo en pause et cherche.", "Lire une loi normale inverse", 6, larg=560),
 correction("ex-06-correction", 2, 5, [
   {"valeurs": E6, "actif": "B2", "zone_nom": "B2", "formule": ""},
   {"a": "mot:médiane", "valeurs": {"B2": m(N6.inv_cdf(0.5))}, "note": "La moitié des sinistres coûte moins de 200 €"},
   {"a": "mot:ajoute", "valeurs": {"B3": m(N6.inv_cdf(0.9))}, "note": "200 + 1,2816 × 30 = 238,45"},
   {"a": "mot:entier", "valeurs": {"B4": "1, 2, 3 ou 4"}, "note": None,
    "resultat": "200,00 · 238,45 · un entier de 1 à 4"}],
  "Voici maintenant la correction. Avec une probabilité de zéro virgule cinq, on obtient la médiane, qui vaut la "
  "moyenne pour une loi normale, deux cents euros. Avec zéro virgule neuf, on ajoute un virgule deux huit un six "
  "écart type, deux cents plus un virgule deux huit un six fois trente, deux cent trente-huit euros et quarante-cinq "
  "centimes. Neuf sinistres sur dix coûtent moins. La dernière formule renvoie un entier au hasard, un, deux, trois "
  "ou quatre, avec la même chance.", "lire une loi normale inverse", 6, "mot:entier", larg=560),
]

# ---------------------------------------------------------------- projet du niveau
SIM_P = dict(T([["Année", "Sinistres", "", "Indicateur", "Valeur"]] + [[str(k), m(SIM[k - 1], 0)] for k in range(1, 7)]),
             A1001="1000", B1001=m(SIM[999], 0))
SIM_P.update(T([["Moyenne"], ["Réserve à 99,5 %"], ["Marge de sécurité"]], r0=2, c0=3))
PRIME_E = MOY / 0.8
seq += [
 carton("ex-07-projet-enonce", "PROJET DU NIVEAU 9", "Mille années de sinistres", [
   ("Sinistres annuels : loi normale, 500 000 € et 80 000 €", "mot:normale"),
   ("Moyenne et réserve à 99,5 % de 1 000 années simulées", "mot:réserve"),
   ("Primes qui couvrent les sinistres moyens et 20 % de frais", "mot:frais")],
  "Voici enfin le projet du Niveau 9. Chez Actu-Basics Assurance, entreprise fictive, les sinistres d'une année "
  "suivent une loi normale de moyenne cinq cent mille euros et d'écart type quatre-vingt mille. Simule ensuite mille années. "
  "Calcule la moyenne des sinistres simulés, la réserve qui suffit pour quatre-vingt-dix-neuf virgule cinq pour cent "
  "des années, et la marge de sécurité, l'écart entre les deux. Enfin, avec la valeur cible, trouve les primes qui "
  "couvrent les sinistres moyens et des frais de vingt pour cent des primes. Mets la vidéo en pause, et construis "
  "le classeur.", image="john-prof-invite", apres=10, compte_a_rebours=True, transition="pinceau"),
 sch("ex-07-projet-simulation", 5, 8, [
   {"valeurs": {k: v for k, v in SIM_P.items() if k[0] in "ADE" or k == "B1"}, "actif": "B2", "zone_nom": "B2",
    "formule": "", "lignes_affichees": [1, 2, 3, 4, 5, 6, 7, 1001]},
   {"a": "mot:écrit", "formule": "=LOI.NORMALE.INVERSE.N(ALEA();500000;80000)", "hl": "formule", "taper": True},
   {"a": "mot:recopie", "hl": None, "taper": False, "valeurs": SIM_P, "selection": "B2:B7",
    "note": "Puis Copier, Collage spécial, Valeurs, pour figer le tirage"},
   {"a": "mot:moyenne", "selection": None, "actif": "E2", "zone_nom": "E2", "formule": "=MOYENNE(B2:B1001)",
    "valeurs": {"E2": m(MOY, 0)}, "note": None},
   {"a": "mot:centile.inclure", "actif": "E3", "zone_nom": "E3", "formule": "=CENTILE.INCLURE(B2:B1001;0,995)",
    "valeurs": {"E3": m(C995, 0)}},
   {"a": "mot:l'écart", "actif": "E4", "zone_nom": "E4", "formule": "=E3-E2", "valeurs": {"E4": m(C995 - MOY, 0)},
    "resultat": "Réserve 706 175 € · marge de sécurité 205 760 €"}],
  "Voici maintenant la correction. En B2, on écrit la formule de la leçon six, la loi normale inverse appliquée à "
  "ALEA. On recopie la formule jusqu'à la ligne mille un, puis on fige le tirage par un collage des valeurs. En E2, "
  "la moyenne des mille années vaut cinq cent mille quatre cent quinze euros. En E3, CENTILE.INCLURE à zéro virgule "
  "neuf neuf cinq donne la réserve, sept cent six mille cent soixante-quinze euros. En E4, l'écart entre les deux, "
  "la marge de sécurité, vaut deux cent cinq mille sept cent soixante euros.", "Correction · simuler et lire",
  etiquette="PROJET DU NIVEAU 9", couleur="or", poses=[("john-prof-pouce", "mot:l'écart")], apres=2.0, fondu=0,
  larg=240, haut=44),
 sch("ex-07-projet-primes", 2, 6, [
   {"valeurs": T([["Primes", "500 000"], ["Frais (20 %)", "100 000"], ["Sinistres moyens", m(MOY, 0)],
                  ["Résultat moyen", m(500000 - 100000 - MOY, 0)]]), "actif": "B4", "zone_nom": "B4",
    "formule": "=B1-B2-B3", "note": "B2 contient =20%*B1 · B3 contient =E2"},
   {"a": "mot:ouvre", "boite": BOITE_VC("B4", "0", "B1"), "note": None},
   {"a": "mot:ok", "boite": None, "selection": "B1",
    "valeurs": {"B1": m(PRIME_E, 0), "B2": m(0.2 * PRIME_E, 0), "B4": "0"}},
   {"a": "mot:vérifie", "calcul": "0,8 × P = 500 415, donc P = 500 415 ÷ 0,8 = 625 519",
    "resultat": "Primes nécessaires : 625 519 €"}],
  "Pour les primes, le résultat moyen vaut les primes, moins les frais, moins les sinistres moyens. On ouvre la "
  "valeur cible. La cellule B4 doit valoir zéro, en modifiant les primes B1. On clique sur OK. Excel trouve six cent "
  "vingt-cinq mille cinq cent dix-neuf euros. On vérifie à la main. Après les frais, il reste zéro virgule huit fois "
  "les primes, qui doivent couvrir cinq cent mille quatre cent quinze euros. Et la réserve, elle, protège "
  "l'assureur contre les mauvaises années.", "Correction · les primes nécessaires", etiquette="PROJET DU NIVEAU 9",
  couleur="or", poses=[("john-prof-pouce", "mot:vérifie")], apres=2.5, fondu=0, larg=300),
]

# ---------------------------------------------------------------- clôture (DEC-057, DEC-029, résumé)
seq += [
 carton("ex-90-resume", "RÉSUMÉ DU NIVEAU 9", "Ce qu'il faut retenir", [
   ("VA, VC, VPM, TAUX · taux et périodes dans la même unité", "mot:unité"),
   ("VAN de l'année 1 à n, plus l'investissement · TRI sur toute la plage", "mot:plage"),
   ("Valeur cible : une formule à l'envers", "mot:l'envers"),
   ("Tables de données et scénarios · Solveur sous contraintes", "mot:contraintes"),
   ("ALEA et LOI.NORMALE.INVERSE.N : la méthode de Monte-Carlo", "mot:monte-carlo")],
  "Résumons le Niveau 9. Les fonctions VA, VC, VPM et TAUX calculent les flux d'argent dans le temps, avec un taux et des périodes "
  "dans la même unité. La VAN prend les flux de l'année un à la dernière, plus l'investissement, et le TRI prend "
  "toute la plage. La valeur cible fait marcher une formule à l'envers. Les tables de données et les scénarios font "
  "varier les hypothèses, et le Solveur optimise sous contraintes. Enfin, les fonctions ALEA et LOI.NORMALE.INVERSE.N permettent "
  "la méthode de Monte-Carlo.", image="john-prof-livre", apres=1.5, transition="pinceau"),
 carton("ex-91-action", "À TOI DE JOUER", "Quel projet vas-tu simuler ?", None,
  "Si cette vidéo t'a aidé, clique sur j'aime, partage-la et abonne-toi. Et dis-moi en commentaire combien "
  "d'exercices tu as réussis sur six, et ce que tu aimerais simuler avec Excel !",
  image="john-prof-joie", detail="Réponds en commentaire · clique sur j'aime · partage la vidéo · abonne-toi"),
 carton("ex-92-suite", "LA SUITE", "Niveau 10 : statistiques avec Excel", None,
  "La suite, ce sera le Niveau 10, les statistiques avec Excel. Tu y feras des statistiques descriptives, des "
  "histogrammes, des lois de probabilité et des régressions, sur les sinistres d'un portefeuille.",
  image="john-prof-cahier", detail="Statistiques descriptives, lois, régression. Bientôt sur la chaîne."),
 carton("ex-93-merci", "MERCI", "Bravo, tu as terminé le Niveau 9 !", None,
  "Merci d'avoir suivi tout le Niveau 9. Bravo pour ton travail, et à très bientôt sur Actu-Basics !",
  image="john-prof-pouce", detail="Parcours Excel · Actu-Basics"),
 {"id": "ex-99-fin", "type": "fin", "texte": "Merci et à bientôt !",
  "lien": "Actu-Basics Excel · Niveau 9 · Simulation et calculs financiers",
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
    ecrire("exercices", "actu-basics-n9-exercices-fr", seq, commentaire=CMT)
    print("exercices écrits")
