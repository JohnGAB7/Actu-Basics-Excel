#!/usr/bin/env python3
"""Écrit les timelines FR du Niveau 9 « Simulation et calculs financiers » (leçons 1 à 6).
Données fictives (Actu-Basics Assurance). Fiche de conception : CONCEPTION.md.
Usage : python3 ecrire_fr.py   (régénère lecon-1-fr.yaml … lecon-6-fr.yaml)"""
import random
from statistics import NormalDist
from n9 import T, carton, sch, ecrire, graphique, money as m, pct

DEF, CLAIR, RET = "DÉFINITION", "EN CLAIR", "À RETENIR"
CMT = ("# Excel Niveau 9 — {t} (FR). Données fictives (Actu-Basics Assurance, entreprise fictive).\n"
       "# Généré par ecrire_fr.py ; le tableur est dessiné par le moteur (schéma), pas une capture d'Excel.\n")


# ------------------------------------------------------------------ fonctions financières (convention de signe d'Excel)
def VC(i, n, vpm, va=0.0):
    return -(va * (1 + i) ** n + vpm * ((1 + i) ** n - 1) / i)


def VA(i, n, vpm, vc=0.0):
    return -(vpm * (1 - (1 + i) ** -n) / i + vc * (1 + i) ** -n)


def VPM(i, n, va, vc=0.0):
    return -(va + vc * (1 + i) ** -n) * i / (1 - (1 + i) ** -n)


def VAN(r, flux):
    return sum(f / (1 + r) ** k for k, f in enumerate(flux, 1))


def zero(f, lo=1e-9, hi=1.0):
    """Racine d'une fonction décroissante sur [lo, hi] (dichotomie) : TAUX, TRI, valeur cible."""
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def TAUX(n, vpm, va):
    return zero(lambda i: VA(i, n, vpm) - va)


def TRI(flux):
    return zero(lambda r: VAN(r, flux[1:]) + flux[0])


# ======================================================================== leçon 1 : VA, VC, VPM et TAUX
SOLDES = [10000 * 1.03 ** k for k in range(6)]                       # 10 000 € à 3 % pendant 5 ans
F_VC = "=VC(3%;5;0;-10000)"
ACT = [2000 / 1.04 ** k for k in range(1, 11)]                        # rente de 2 000 € pendant 10 ans à 4 %
F_VA = "=VA(4%;10;-2000)"
PRET = {"montant": 20000, "taux": 0.06, "mois": 48}
MENS = VPM(0.06 / 12, 48, 20000)                                      # -469,70
F_VPM = "=VPM(B2/12;B3;B1)"
F_TAUX = "=TAUX(48;-480;20000)"
T480 = TAUX(48, -480, 20000)                                          # 0,593 % par mois
PRET_T = T([["Montant emprunté", "20 000"], ["Taux annuel", "6 %"], ["Durée (mois)", "48"], ["Mensualité", None]])
l1 = [
 carton("l1-definition", DEF, "La valeur temps de l'argent", [
   ("Taux par période et nombre de périodes, dans la même unité", "mot:unité"),
   ("VA : la valeur aujourd'hui · VC : la valeur à la fin", "mot:fin"),
   ("VPM : le paiement constant de chaque période", "mot:constant"),
   ("Signe : l'argent qui sort de ta poche est négatif", "mot:négatif")],
  "Voici d'abord la définition. Les fonctions financières d'Excel décrivent des flux d'argent dans le temps. On "
  "leur donne un taux par période et un nombre de périodes, toujours dans la même unité, des années avec un taux "
  "annuel, des mois avec un taux mensuel. La fonction VA donne la valeur d'aujourd'hui. La fonction VC donne la "
  "valeur à la fin, intérêts compris. La fonction VPM donne le montant constant versé à chaque période. "
  "Et Excel suit une convention de signe. L'argent qui sort de ta poche est négatif, l'argent que tu reçois est "
  "positif.", image="john-prof-montre"),
 carton("l1-intuition", CLAIR, "Un euro aujourd'hui vaut plus qu'un euro demain", [
   ("Placé, il rapporte des intérêts", "mot:rapporte"),
   ("Capitaliser : avancer dans le temps · actualiser : reculer", "mot:reculer")],
  "En clair, un euro aujourd'hui vaut plus qu'un euro dans un an. Placé, il rapporte des intérêts. Pour comparer "
  "des sommes versées à des dates différentes, on les ramène à la même date. Capitaliser, c'est avancer dans le "
  "temps en ajoutant les intérêts. Actualiser, c'est reculer en les retirant.", image="john-prof-livre"),
 sch("l1-exemple-1", 2, 8, [
   {"valeurs": T([["Année", "Solde"], ["0", m(SOLDES[0])]]), "actif": "B3", "zone_nom": "B3", "formule": "=B2*1,03",
    "note": "Chaque année, le solde est multiplié par 1,03"},
   {"a": "mot:multiplié", "valeurs": {"A3": "1", "B3": m(SOLDES[1])}, "calcul": "10 000 × 1,03 = 10 300"},
   {"a": "mot:recopie", "selection": "B3:B7",
    "valeurs": {**{f"A{k + 2}": str(k) for k in range(2, 6)}, **{f"B{k + 2}": m(SOLDES[k]) for k in range(2, 6)}},
    "calcul": "10 000 × 1,03 × 1,03 × 1,03 × 1,03 × 1,03 = 10 000 × 1,03⁵"},
   {"a": "mot:directement", "selection": None, "actif": "B8", "zone_nom": "B8", "formule": F_VC, "hl": "formule",
    "taper": True, "valeurs": {"A8": "VC"}},
   {"a": "mot:même", "hl": None, "taper": False, "valeurs": {"B8": m(VC(0.03, 5, 0, -10000))},
    "resultat": "VC = VA × (1 + i)ⁿ = 11 592,74 €"}],
  f"Voici un premier exemple. Actu-Basics Assurance, entreprise fictive, place dix mille euros à trois pour cent par "
  f"an, pendant cinq ans. Chaque année, le solde est multiplié par un virgule zéro trois. Après un an, on a dix mille "
  f"trois cents euros. On recopie la formule. Chaque ligne multiplie encore par un virgule zéro trois, et après cinq "
  f"ans, on a multiplié dix mille par un virgule zéro trois puissance cinq. La fonction VC fait ce calcul "
  f"directement. En B8, on écrit {F_VC}. Le taux est trois pour cent, il y a cinq périodes, aucun paiement "
  f"régulier, et la valeur actuelle est moins dix mille, car l'argent sort de la poche. On trouve le même résultat, "
  f"onze mille cinq cent quatre-vingt-douze euros et soixante-quatorze centimes.",
  "Capitaliser un placement avec VC", etiquette="EXEMPLE 1", haut=46, larg=300,
  poses=[("john-prof-pouce", "mot:même")]),
 sch("l1-exemple-2", 3, 12, [
   {"valeurs": T([["Année", "Versement", "Valeur actuelle"]] + [[str(k), "2 000", None] for k in range(1, 11)]
                 + [["Total", None, None]]), "actif": "C2", "zone_nom": "C2", "formule": "=B2/1,04^A2"},
   {"a": "mot:divise", "valeurs": {"C2": m(ACT[0])}, "note": "2 000 ÷ 1,04 = 1 923,08"},
   {"a": "mot:recopie", "selection": "C2:C11", "valeurs": {f"C{k + 2}": m(ACT[k]) for k in range(1, 10)},
    "note": "2 000 ÷ 1,04¹⁰ = 1 351,13"},
   {"a": "mot:additionne", "selection": None, "actif": "C12", "zone_nom": "C12", "formule": "=SOMME(C2:C11)",
    "valeurs": {"C12": m(sum(ACT))}, "calcul": "2 000 × (1 − 1,04⁻¹⁰) ÷ 0,04 = 16 221,79"},
   {"a": "mot:écrit", "formule": F_VA, "hl": "formule", "taper": True},
   {"a": "mot:identique", "hl": None, "taper": False, "resultat": "La rente vaut 16 221,79 € aujourd'hui"}],
  f"Passons au deuxième exemple. Un assuré doit recevoir deux mille euros par an, pendant dix ans. Combien vaut "
  f"cette rente aujourd'hui, au taux de quatre pour cent ? On actualise chaque versement. On divise le premier par un "
  f"virgule zéro quatre, le deuxième par un virgule zéro quatre au carré, et ainsi de suite. On recopie la formule "
  f"jusqu'à l'année dix. Puis on additionne les dix valeurs actuelles, et on obtient seize mille deux cent "
  f"vingt-et-un euros et soixante-dix-neuf centimes. La somme se simplifie en une formule de rente, deux mille fois "
  f"un moins un virgule zéro quatre puissance moins dix, divisé par zéro virgule zéro quatre. Dans Excel, on écrit "
  f"simplement {F_VA}. Le résultat est identique.", "La valeur actuelle d'une rente avec VA", etiquette="EXEMPLE 2",
  haut=38, larg=250, poses=[("john-prof-pouce", "mot:identique")]),
 sch("l1-exemple-3", 2, 6, [
   {"valeurs": PRET_T, "actif": "B4", "zone_nom": "B4", "formule": ""},
   {"a": "mot:écrit", "formule": F_VPM, "hl": "formule", "taper": True,
    "note": "Taux mensuel : 6 % ÷ 12 = 0,5 % · 48 mensualités"},
   {"a": "mot:négative", "hl": None, "taper": False, "valeurs": {"B4": m(MENS)},
    "note": "Négative : elle sort de la poche chaque mois"},
   {"a": "mot:l'inverse", "actif": "B6", "zone_nom": "B6", "formule": F_TAUX, "hl": "formule", "taper": True,
    "valeurs": {"A6": "Taux pour 480 €"}, "note": None},
   {"a": "mot:mois#2", "hl": None, "taper": False, "valeurs": {"B6": pct(T480)},
    "calcul": f"{pct(T480, 3)} × 12 = {pct(T480 * 12)} par an", "resultat": "VPM donne le paiement, TAUX le taux"}],
  f"Voici le troisième exemple. On emprunte vingt mille euros à six pour cent par an, remboursés en quarante-huit "
  f"mensualités. En B4, on écrit {F_VPM}. Le taux est divisé par douze, car les paiements sont mensuels. Excel "
  f"renvoie moins quatre cent soixante-neuf euros et soixante-dix centimes. La mensualité est négative, car elle "
  f"sort de la poche. La fonction TAUX fait l'inverse. Si la banque demande quatre cent quatre-vingts euros par "
  f"mois, quel est le taux ? On écrit alors la formule {F_TAUX}. Excel trouve zéro virgule cinq neuf pour cent par mois, soit "
  f"environ sept virgule douze pour cent par an.", "La mensualité d'un prêt avec VPM, le taux avec TAUX",
  etiquette="EXEMPLE 3", larg=300, poses=[("john-prof-pouce", "mot:mois#2")]),
 sch("l1-erreur", 2, 6, [
   {"valeurs": PRET_T, "actif": "B4", "zone_nom": "B4", "formule": "=VPM(B2;B3;B1)"},
   {"a": "mot:annuel", "valeurs": {"B4": m(VPM(0.06, 48, 20000))}, "faux": True,
    "note": "Taux annuel avec 48 périodes mensuelles"},
   {"a": "mot:douze", "faux": False, "formule": F_VPM, "valeurs": {"B4": m(MENS)},
    "note": "Taux mensuel : B2/12", "resultat": "Taux et périodes dans la même unité"}],
  "Attention à une erreur fréquente. Ici, on a écrit le taux annuel, six pour cent, avec quarante-huit périodes "
  "mensuelles. Excel calcule comme si chaque mois coûtait six pour cent, et la mensualité monte à mille deux cent "
  "soixante-dix-huit euros. Il faut diviser le taux annuel par douze, pour que le taux et les périodes soient dans "
  "la même unité.", "Taux annuel et périodes mensuelles", etiquette="ERREUR FRÉQUENTE", couleur="orange",
  image="john-prof-determine", larg=300),
 carton("l1-retenir", RET, "VA, VC, VPM et TAUX", [
   ("VC : capitaliser · VA : actualiser", "mot:capitaliser"),
   ("VPM : le paiement constant · TAUX : le taux qui équilibre", "mot:équilibre"),
   ("Taux et nombre de périodes dans la même unité", "mot:unité"),
   ("L'argent versé est négatif, l'argent reçu positif", "mot:positif")],
  "Ce qu'il faut retenir. La fonction VC sert à capitaliser, et la fonction VA à actualiser. La fonction VPM donne le "
  "paiement constant, et la fonction TAUX le taux qui équilibre les flux. Le taux et le nombre de périodes sont toujours dans la "
  "même unité. Et l'argent versé est négatif, l'argent reçu positif.", image="john-prof-pouce"),
]

# ======================================================================== leçon 2 : VAN, TRI et amortissement
FLUX = [-50000, 15000, 18000, 20000, 12000]
VAN8 = VAN(0.08, FLUX[1:]) + FLUX[0]                                  # 4 017,99
TRI_P = TRI(FLUX)                                                     # 11,62 %
F_VAN = "=VAN(8%;B3:B6)+B2"
F_TRI = "=TRI(B2:B6)"
ANNU = -VPM(0.05, 4, 10000)                                           # 2 820,12
AM = []
s = 10000.0
for k in range(1, 5):
    it = s * 0.05
    cap = ANNU - it
    AM.append((k, s, it, cap, s - cap))
    s -= cap
FL_T = T([["Année", "Flux", "Actualisé"]] + [[str(k), m(f, 0), None] for k, f in enumerate(FLUX)])
l2 = [
 carton("l2-definition", DEF, "Juger un projet : VAN et TRI", [
   ("VAN(taux;flux1;flux2;…) : chaque flux actualisé, dès la période 1", "mot:période"),
   ("L'investissement de l'année 0 s'ajoute à part", "mot:part"),
   ("TRI(flux) : le taux qui rend la VAN égale à zéro", "mot:zéro"),
   ("VAN positive : le projet rapporte plus que le taux exigé", "mot:exigé")],
  "Voici d'abord la définition. La valeur actuelle nette ramène tous les flux d'un projet à aujourd'hui, "
  "puis les additionne. Dans Excel, la fonction VAN actualise le premier flux de sa liste d'une période, le "
  "deuxième de deux périodes, et ainsi de suite. L'investissement de l'année zéro, déjà aujourd'hui, s'ajoute donc à "
  "part. La fonction TRI renvoie le taux qui rend la VAN égale à zéro. Si la VAN "
  "est positive, le projet rapporte plus que le taux exigé.", image="john-prof-montre"),
 carton("l2-intuition", CLAIR, "Tout ramener à aujourd'hui, puis comparer", [
   ("VAN : ce que le projet ajoute, en euros d'aujourd'hui", "mot:ajoute"),
   ("TRI : le rendement propre du projet", "mot:propre")],
  "En clair, la VAN dit combien le projet ajoute, en euros d'aujourd'hui. Le TRI dit quel est son rendement propre. "
  "On accepte le projet si son rendement dépasse le taux qu'on exige.", image="john-prof-livre"),
 sch("l2-exemple-1", 3, 8, [
   {"valeurs": FL_T, "actif": "C3", "zone_nom": "C3", "formule": "=B3/1,08^A3",
    "note": "Projet fictif : 50 000 € investis, puis quatre flux"},
   {"a": "mot:actualise", "valeurs": {"C3": m(FLUX[1] / 1.08)}, "note": "15 000 ÷ 1,08 = 13 888,89"},
   {"a": "mot:recopie", "selection": "C3:C6", "valeurs": {f"C{k + 2}": m(FLUX[k] / 1.08 ** k) for k in range(2, 5)},
    "calcul": "13 888,89 + 15 432,10 + 15 876,64 + 8 820,36 = 54 017,99"},
   {"a": "mot:moins", "selection": None, "calcul": "54 017,99 − 50 000 = 4 017,99"},
   {"a": "mot:écrit", "actif": "C8", "zone_nom": "C8", "formule": F_VAN, "hl": "formule", "taper": True,
    "valeurs": {"A8": "VAN"}},
   {"a": "mot:positive", "hl": None, "taper": False, "valeurs": {"C8": m(VAN8)},
    "resultat": "VAN positive : le projet est rentable à 8 %"}],
  f"Voici un premier exemple. Actu-Basics Assurance envisage un projet. Elle investit cinquante mille euros, puis "
  f"reçoit quinze mille, dix-huit mille, vingt mille et douze mille euros sur quatre ans. Elle exige huit pour cent. "
  f"On actualise chaque flux, quinze mille divisé par un virgule zéro huit, puis les suivants. On recopie la "
  f"formule, et la somme des flux actualisés vaut cinquante-quatre mille dix-sept euros. On retire les cinquante "
  f"mille euros investis, moins cinquante mille, et il reste quatre mille dix-sept euros. Dans Excel, on écrit "
  f"{F_VAN}. La plage commence à l'année un, et l'investissement s'ajoute à part. La VAN est positive, donc le "
  f"projet est rentable au taux de huit pour cent.", "La VAN d'un projet", etiquette="EXEMPLE 1", larg=260,
  poses=[("john-prof-pouce", "mot:positive")]),
 sch("l2-exemple-2", 3, 8, [
   {"valeurs": FL_T, "actif": "C8", "zone_nom": "C8", "formule": "", "selection": "B2:B6"},
   {"a": "mot:écrit", "formule": F_TRI, "hl": "formule", "taper": True, "valeurs": {"A8": "TRI"}},
   {"a": "mot:onze", "hl": None, "taper": False, "valeurs": {"C8": pct(TRI_P)}, "selection": None},
   {"a": "mot:vérifie", "actif": "C7", "zone_nom": "C7", "formule": "=VAN(C8;B3:B6)+B2", "valeurs": {"A7": "Contrôle", "C7": "0,00"},
    "note": "Au taux du TRI, la VAN vaut zéro"},
   {"a": "mot:dépasse", "resultat": "TRI 11,62 % > 8 % : on accepte"}],
  f"Passons au deuxième exemple, avec les mêmes flux. Quel est le rendement propre du projet ? En C8, on écrit "
  f"{F_TRI}. Cette fois, la plage commence à l'année zéro, car le TRI ne dépend d'aucune date de départ. Excel "
  f"trouve onze virgule six deux pour cent. On vérifie ce résultat. En C7, on calcule la VAN au taux du TRI, et on trouve bien "
  f"zéro. Le TRI dépasse les huit pour cent exigés, ce qui confirme la VAN positive.", "Le TRI du même projet",
  etiquette="EXEMPLE 2", larg=260, poses=[("john-prof-pouce", "mot:dépasse")]),
 sch("l2-exemple-3", 5, 6, [
   {"valeurs": T([["Année", "Solde début", "Intérêt", "Capital", "Solde fin"], ["1", "10 000,00"]]),
    "actif": "C2", "zone_nom": "C2", "formule": "=B2*5%", "note": f"Prêt de 10 000 € à 5 % sur 4 ans : annuité {m(ANNU)} €"},
   {"a": "mot:l'intérêt", "valeurs": {"C2": m(AM[0][2])}, "calcul": "10 000 × 5 % = 500,00"},
   {"a": "mot:reste", "actif": "D2", "zone_nom": "D2", "formule": "=2820,12-C2", "valeurs": {"D2": m(AM[0][3])},
    "calcul": "2 820,12 − 500,00 = 2 320,12"},
   {"a": "mot:solde#3", "actif": "E2", "zone_nom": "E2", "formule": "=B2-D2", "valeurs": {"E2": m(AM[0][4])},
    "calcul": "10 000,00 − 2 320,12 = 7 679,88"},
   {"a": "mot:recopie", "selection": "A3:E5", "actif": "E5", "zone_nom": "E5", "formule": "=B5-D5", "calcul": None,
    "valeurs": {ref: v for k, b, i, c, e in AM[1:] for ref, v in
                ((f"A{k + 1}", str(k)), (f"B{k + 1}", m(b)), (f"C{k + 1}", m(i)), (f"D{k + 1}", m(c)), (f"E{k + 1}", m(e)))}},
   {"a": "mot:zéro", "selection": "E5", "resultat": "Le solde tombe à zéro : prêt remboursé"}],
  f"Voici le troisième exemple, le tableau d'amortissement. On emprunte dix mille euros à cinq pour cent, remboursés "
  f"en quatre annuités de deux mille huit cent vingt euros et douze centimes, données par la fonction VPM. La première année, "
  f"l'intérêt vaut le solde fois cinq pour cent, cinq cents euros. Le reste de l'annuité rembourse le capital, deux "
  f"mille trois cent vingt euros. Le solde de fin d'année vaut le solde du début moins ce capital. On recopie la "
  f"ligne. Chaque année, l'intérêt baisse et le capital remboursé augmente. À la fin, le solde tombe exactement à "
  f"zéro.", "Le tableau d'amortissement d'un prêt", etiquette="EXEMPLE 3", larg=200,
  poses=[("john-prof-pouce", "mot:zéro")]),
 sch("l2-erreur", 3, 8, [
   {"valeurs": dict(FL_T, A8="VAN"), "actif": "C8", "zone_nom": "C8", "formule": "=VAN(8%;B2:B6)", "selection": "B2:B6"},
   {"a": "mot:aussi", "valeurs": {"C8": m((VAN8) / 1.08)}, "faux": True,
    "note": "L'année 0 est actualisée d'une période de trop"},
   {"a": "mot:divisée", "note": "4 017,99 ÷ 1,08 = 3 720,36"},
   {"a": "mot:part", "faux": False, "formule": F_VAN, "valeurs": {"C8": m(VAN8)}, "selection": "B3:B6",
    "note": "La plage commence à l'année 1", "resultat": "L'année 0 s'ajoute hors de VAN"}],
  "Attention à une erreur fréquente. Ici, la plage de VAN commence à l'année zéro, et l'investissement est aussi "
  "actualisé. Excel le traite comme s'il arrivait dans un an. Toute la VAN est divisée par un virgule zéro huit, et "
  "on trouve trois mille sept cent vingt euros au lieu de quatre mille dix-sept. La plage de VAN commence à l'année "
  "un, et l'investissement s'ajoute à part.", "L'année zéro dans la VAN", etiquette="ERREUR FRÉQUENTE",
  couleur="orange", image="john-prof-determine", larg=260),
 carton("l2-retenir", RET, "VAN, TRI et amortissement", [
   ("VAN : flux de l'année 1 à n, puis + l'investissement", "mot:l'investissement"),
   ("TRI : toute la plage, année 0 comprise", "mot:comprise"),
   ("Intérêt = solde × taux · capital = annuité − intérêt", "mot:l'annuité"),
   ("VAN positive, ou TRI au-dessus du taux exigé : on accepte", "mot:accepte")],
  "Ce qu'il faut retenir. Dans VAN, on met les flux de l'année un à la dernière, puis on ajoute l'investissement. "
  "Dans TRI, on met toute la plage, année zéro comprise. Dans un tableau d'amortissement, l'intérêt vaut le solde "
  "fois le taux, et le capital vaut l'annuité moins l'intérêt. Avec une VAN positive, ou un TRI au-dessus du taux "
  "exigé, on accepte le projet.", image="john-prof-pouce"),
]

# ======================================================================== leçon 3 : valeur cible
BOITE_VC = lambda d, v, c: {"titre": "Valeur cible", "champs": [["Cellule à définir", d], ["Valeur à atteindre", v],
                                                                ["Cellule à modifier", c]]}
RES_T = T([["Primes", "100 000"], ["Sinistres", "72 000"], ["Frais (20 %)", "20 000"], ["Résultat", "8 000"]])
EMPR = VA(0.005, 48, -400)                                            # 17 032,13
TX12 = 1.2 ** (1 / 5) - 1                                             # 3,71 %
CIRC = 20000 / 0.98             # montant emprunté quand les frais valent 2 % de ce montant (point fixe)
l3 = [
 carton("l3-definition", DEF, "Valeur cible : faire marcher une formule à l'envers", [
   ("Données, Analyse de scénarios, Valeur cible", "mot:scénarios"),
   ("Cellule à définir : celle qui contient la formule", "mot:formule"),
   ("Valeur à atteindre : le résultat voulu", "mot:voulu"),
   ("Cellule à modifier : une valeur saisie, jamais une formule", "mot:jamais")],
  "Voici d'abord la définition. La valeur cible se trouve dans l'onglet Données, menu Analyse de scénarios. On lui "
  "donne trois choses. La cellule à définir est celle qui contient la formule. La valeur à atteindre est le "
  "résultat voulu. La cellule à modifier est une entrée du modèle, une valeur saisie, jamais une formule. Excel "
  "essaie des valeurs, de plus en plus proches, jusqu'à obtenir le résultat voulu.", image="john-prof-montre"),
 carton("l3-intuition", CLAIR, "On connaît la réponse, on cherche la donnée", [
   ("D'habitude : données, puis résultat", "mot:d'habitude"),
   ("Valeur cible : résultat voulu, puis donnée", "mot:puis")],
  "En clair, d'habitude, on part des données pour trouver le résultat. Avec la valeur cible, on part du résultat "
  "voulu, puis Excel trouve la donnée qui y mène.", image="john-prof-livre"),
 sch("l3-exemple-1", 2, 6, [
   {"valeurs": RES_T, "actif": "B4", "zone_nom": "B4", "formule": "=B1-B2-B3", "note": "B3 contient =20%*B1"},
   {"a": "mot:ouvre", "boite": BOITE_VC("B4", "0", "B1"), "note": None},
   {"a": "mot:ok", "boite": None, "valeurs": {"B1": "90 000", "B3": "18 000", "B4": "0"}, "selection": "B1"},
   {"a": "mot:vérifie", "calcul": "0,8 × P = 72 000, donc P = 72 000 ÷ 0,8 = 90 000",
    "resultat": "Seuil de rentabilité : 90 000 € de primes"}],
  "Voici un premier exemple. Actu-Basics Assurance encaisse cent mille euros de primes, paie soixante-douze mille "
  "euros de sinistres, et ses frais valent vingt pour cent des primes. Le résultat est de huit mille euros. Quel "
  "niveau de primes donne un résultat nul ? On ouvre la valeur cible. La cellule à définir est B4, la valeur à "
  "atteindre est zéro, et la cellule à modifier est B1. On clique sur OK. Excel trouve quatre-vingt-dix mille euros "
  "de primes. On vérifie à la main. Il reste zéro virgule huit fois les primes après les frais, et cela doit égaler "
  "soixante-douze mille. Les primes valent donc soixante-douze mille divisé par zéro virgule huit, "
  "quatre-vingt-dix mille.", "Le seuil de rentabilité", etiquette="EXEMPLE 1", larg=300,
  poses=[("john-prof-pouce", "mot:vérifie")]),
 sch("l3-exemple-2", 2, 6, [
   {"valeurs": dict(PRET_T, B4=m(MENS)), "actif": "B4", "zone_nom": "B4", "formule": F_VPM},
   {"a": "mot:ouvre", "boite": BOITE_VC("B4", "-400", "B1")},
   {"a": "mot:ok", "boite": None, "valeurs": {"B1": m(EMPR), "B4": "-400,00"}, "selection": "B1"},
   {"a": "mot:contrôle", "actif": "B6", "zone_nom": "B6", "formule": "=VA(0,5%;48;-400)",
    "valeurs": {"A6": "Contrôle", "B6": m(EMPR)}, "selection": None,
    "resultat": "Avec 400 € par mois : 17 032,13 € empruntables"}],
  "Passons au deuxième exemple, la question d'examen du début. On reprend le prêt de vingt mille euros. On ne peut "
  "payer que quatre cents euros par mois. Combien peut-on alors emprunter ? On ouvre la valeur cible. On veut que B4 "
  "atteigne moins quatre cents, en modifiant le montant B1. On clique sur OK. Excel trouve dix-sept mille trente-deux "
  "euros et treize centimes. Petit contrôle avec la fonction VA, qui fait ce calcul à l'envers directement. On "
  "trouve le même montant.", "Combien emprunter pour 400 € par mois ?", etiquette="EXEMPLE 2", larg=300,
  poses=[("john-prof-pouce", "mot:contrôle")]),
 sch("l3-exemple-3", 2, 6, [
   {"valeurs": T([["Placement", "10 000"], ["Taux annuel", "3,00 %"], ["Années", "5"],
                  ["Valeur finale", m(VC(0.03, 5, 0, -10000))]]), "actif": "B4", "zone_nom": "B4",
    "formule": "=VC(B2;B3;0;-B1)"},
   {"a": "mot:ouvre", "boite": BOITE_VC("B4", "12000", "B2")},
   {"a": "mot:ok", "boite": None, "valeurs": {"B2": pct(TX12), "B4": "12 000,00"}, "selection": "B2"},
   {"a": "mot:formule", "calcul": "1,2^(1/5) − 1 = 3,71 %", "resultat": "Il faut 3,71 % par an"}],
  "Voici le troisième exemple. Le placement de dix mille euros à trois pour cent donne onze mille cinq cent "
  "quatre-vingt-douze euros en cinq ans. Quel taux faudrait-il pour atteindre douze mille euros ? On ouvre la valeur "
  "cible, B4 doit valoir douze mille, en modifiant le taux B2. On clique sur OK. Excel trouve trois virgule sept un "
  "pour cent. Ici, une formule existe aussi. Un virgule deux puissance un cinquième, moins un, donne le même taux.",
  "Le taux pour atteindre 12 000 €", etiquette="EXEMPLE 3", larg=300, poses=[("john-prof-pouce", "mot:formule")]),
 sch("l3-exemple-4", 2, 5, [
   {"valeurs": T([["Besoin net", "20 000"], ["Frais (2 % du prêt)", ""], ["Montant emprunté", ""]]), "actif": "B2",
    "zone_nom": "B2", "formule": ""},
   {"a": "mot:écrit", "formule": "=2%*B3", "valeurs": {"B2": "0,00"}, "taper": True},
   {"a": "mot:b3#2", "actif": "B3", "zone_nom": "B3", "formule": "=B1+B2", "valeurs": {"B3": "0,00"}},
   {"a": "mot:avertissement", "boite": {"titre": "Microsoft Excel",
                                        "texte": "Il existe une ou plusieurs références circulaires…",
                                        "boutons": ["OK"]}},
   {"a": "mot:itératif", "boite": None,
    "note": "Fichier, Options, Formules : Activer le calcul itératif"},
   {"a": "mot:boucle", "calcul": "B3 : 20 000 → 20 400 → 20 408 → 20 408,16",
    "valeurs": {"B2": m(CIRC * 0.02), "B3": m(CIRC)}},
   {"a": "mot:vérification", "calcul": "20 000 ÷ 0,98 = 20 408,16",
    "resultat": "Emprunter 20 408,16 € pour garder 20 000 €"}],
  "Voici un quatrième exemple, une référence circulaire voulue. Une référence circulaire est une formule qui dépend "
  "de sa propre cellule, directement ou par d'autres cellules. Actu-Basics Assurance, entreprise fictive, a besoin de "
  "vingt mille euros nets. La banque prend des frais de deux pour cent du montant emprunté. Les frais dépendent donc "
  "du montant, et le montant dépend des frais. En B2, on écrit les frais, deux pour cent de B3. En B3, le montant "
  "emprunté vaut B1 plus B2. Excel affiche un avertissement de référence circulaire. Pour la résoudre volontairement, "
  "on active le calcul itératif, dans Fichier, Options, Formules. Excel recalcule alors en boucle. Vingt mille, puis "
  "vingt mille quatre cents, puis vingt mille quatre cent huit, et la valeur se stabilise. Vérification, vingt mille "
  "divisé par zéro virgule neuf huit donne vingt mille quatre cent huit euros et seize centimes. Il faut donc "
  "emprunter ce montant pour garder vingt mille euros.",
  "Une référence circulaire voulue", etiquette="EXEMPLE 4", larg=300, poses=[("john-prof-pouce", "mot:vérification")]),
 sch("l3-erreur", 2, 6, [
   {"valeurs": RES_T, "actif": "B4", "zone_nom": "B4", "formule": "=B1-B2-B3"},
   {"a": "mot:frais", "boite": BOITE_VC("B4", "0", "B3")},
   {"a": "mot:message", "boite": {"titre": "Valeur cible", "texte": "La cellule doit contenir une valeur.",
                                  "boutons": ["OK"]}, "faux": True},
   {"a": "mot:saisie", "boite": None, "faux": False, "selection": "B1", "note": "Cellule à modifier : B1, une valeur saisie",
    "resultat": "Modifier une entrée, jamais une formule"}],
  "Attention à une erreur fréquente. On veut un résultat nul, et on choisit de modifier les frais, la cellule B3. "
  "Excel affiche un message. La cellule doit contenir une valeur. La cellule B3 contient une formule, vingt pour cent des "
  "primes, et Excel ne peut pas l'écraser. La cellule à modifier doit être une entrée saisie, ici les primes en B1.",
  "Une formule comme cellule à modifier", etiquette="ERREUR FRÉQUENTE", couleur="orange",
  image="john-prof-determine", larg=300),
 carton("l3-retenir", RET, "La valeur cible", [
   ("Données, Analyse de scénarios, Valeur cible", "mot:scénarios"),
   ("À définir : la formule · à modifier : une entrée saisie", "mot:entrée"),
   ("Une seule cellule à modifier", "mot:seule"),
   ("Vérifier par une formule inverse quand elle existe", "mot:inverse"),
   ("Référence circulaire voulue : activer le calcul itératif", "mot:circulaire")],
  "Ce qu'il faut retenir. La valeur cible est dans Données, puis Analyse de scénarios. La cellule à définir contient "
  "la formule, et la cellule à modifier est une entrée saisie. La valeur cible ne modifie qu'une seule cellule. On "
  "vérifie le résultat par une formule inverse quand elle existe. Et pour une référence circulaire voulue, on active "
  "le calcul itératif.", image="john-prof-pouce"),
]

# ======================================================================== leçon 4 : tables de données et scénarios
TAUX4 = [0.04, 0.05, 0.06, 0.07]
DUREES = [36, 48, 60]
BOITE_TD = lambda l, c: {"titre": "Table de données", "champs": [["Cellule d'entrée en ligne", l],
                                                                   ["Cellule d'entrée en colonne", c]]}
MOD = T([["Montant", "20 000"], ["Taux annuel", "6 %"], ["Durée (mois)", "48"], ["Mensualité", m(MENS)]])
SCEN = [("Optimiste", 65000, 0.18), ("Central", 72000, 0.20), ("Pessimiste", 85000, 0.22)]
res_s = lambda sin, f: 100000 - sin - round(f * 100000)
l4 = [
 carton("l4-definition", DEF, "Faire varier les entrées d'un modèle", [
   ("Table de données : un résultat pour chaque valeur d'une entrée", "mot:chaque"),
   ("À deux entrées : une grille, formule dans le coin", "mot:coin"),
   ("Gestionnaire de scénarios : des jeux de valeurs nommés", "mot:nommés"),
   ("Synthèse : tous les scénarios côte à côte", "mot:côte")],
  "Voici d'abord la définition. La table de données, dans Analyse de scénarios, calcule un résultat pour chaque "
  "valeur d'une entrée. On écrit les valeurs à tester dans une colonne, la formule du résultat en haut, à droite, "
  "et on indique la cellule d'entrée qu'Excel doit remplacer. À deux entrées, on obtient une grille, avec la "
  "formule dans le coin. Le gestionnaire de scénarios, lui, enregistre des jeux de valeurs nommés, et sa synthèse "
  "les montre côte à côte.", image="john-prof-montre"),
 carton("l4-intuition", CLAIR, "Toutes les hypothèses d'un coup d'œil", [
   ("Plus besoin de retaper chaque valeur", "mot:retaper"),
   ("On voit comment le résultat réagit", "mot:réagit")],
  "En clair, au lieu de retaper chaque valeur pour voir ce qui change, on voit toutes les hypothèses d'un coup "
  "d'œil, et on comprend comment le résultat réagit.", image="john-prof-livre"),
 sch("l4-exemple-1", 5, 6, [
   {"valeurs": dict(MOD, **T([["Taux", "Mensualité"]] + [[pct(t, 0), None] for t in TAUX4], c0=3)),
    "actif": "E1", "zone_nom": "E1", "formule": "=B4"},
   {"a": "mot:renvoie", "valeurs": {"E1": m(MENS)}, "selection": "D1:E5"},
   {"a": "mot:ouvre", "boite": BOITE_TD("", "B2")},
   {"a": "mot:ok", "boite": None, "valeurs": {f"E{k + 2}": m(VPM(t / 12, 48, 20000)) for k, t in enumerate(TAUX4)},
    "note": "Chaque ligne remplace B2 par son taux"},
   {"a": "mot:point", "selection": "E2:E5", "resultat": "Un point de taux : environ 9 € par mois"}],
  "Voici un premier exemple. On reprend le prêt de vingt mille euros sur quarante-huit mois. En D2 à D5, on écrit "
  "quatre taux, de quatre à sept pour cent. En E1, la formule =B4 renvoie la mensualité du modèle. On sélectionne "
  "D1 à E5 et on ouvre la table de données. Les taux sont en colonne, donc la cellule d'entrée en colonne est B2. On "
  "clique sur OK. Chaque ligne remplace B2 par son taux et recalcule la mensualité. Un point de taux coûte environ "
  "neuf euros par mois.", "Une table de données à une entrée", etiquette="EXEMPLE 1", larg=200,
  poses=[("john-prof-pouce", "mot:point")]),
 sch("l4-exemple-2", 4, 6, [
   {"valeurs": T([[m(MENS)] + [str(n_) for n_ in DUREES]] + [[pct(t, 0)] for t in TAUX4]), "actif": "A1",
    "zone_nom": "A1", "formule": "=B4", "note": "Durées en ligne, taux en colonne, formule dans le coin",
    "selection": "A1:D5"},
   {"a": "mot:ouvre", "boite": BOITE_TD("B3", "B2"), "note": None},
   {"a": "mot:ok", "boite": None, "valeurs": {f"{'BCD'[j]}{k + 2}": m(VPM(t / 12, n_, 20000))
                                              for k, t in enumerate(TAUX4) for j, n_ in enumerate(DUREES)}},
   {"a": "mot:allonger", "selection": "B4:D4", "note": "À 6 % : 608,44 · 469,70 · 386,66",
    "resultat": "Allonger la durée baisse la mensualité"}],
  "Passons au deuxième exemple, une table à deux entrées. Dans le coin, A1, la formule =B4. Les durées, trente-six, "
  "quarante-huit et soixante mois, sont en ligne. Les taux sont en colonne. On sélectionne toute la grille et on "
  "ouvre la table de données. La cellule d'entrée en ligne est la durée, B3, et la cellule d'entrée en colonne est "
  "le taux, B2. On clique sur OK, et les douze mensualités apparaissent. Allonger la durée baisse la mensualité, "
  "mais on paie plus longtemps.", "Une grille taux et durée", etiquette="EXEMPLE 2", larg=230,
  poses=[("john-prof-pouce", "mot:allonger")]),
 sch("l4-exemple-3", 4, 5, [
   {"valeurs": T([["", "Sinistres", "Frais", "Résultat"]] + [[n_, None, None, None] for n_, _, _ in SCEN]),
    "actif": "B3", "zone_nom": "B3", "formule": ""},
   {"a": "mot:ajoute", "boite": {"titre": "Modifier le scénario", "champs": [["Nom du scénario", "Optimiste"],
                                                                            ["Cellules variables", "B2;B3"]]}},
   {"a": "mot:synthèse", "boite": None, "valeurs": {
       f"{c}{k + 2}": v for k, (n_, sin, f) in enumerate(SCEN)
       for c, v in (("B", m(sin, 0)), ("C", pct(f, 0)), ("D", m(res_s(sin, f), 0)))}},
   {"a": "mot:pessimiste#2", "selection": "D4", "calcul": "100 000 − 85 000 − 22 000 = −7 000",
    "resultat": "Le scénario pessimiste fait perdre 7 000 €"}],
  "Voici le troisième exemple, le gestionnaire de scénarios. Pour cent mille euros de primes, Actu-Basics Assurance "
  "imagine trois scénarios de sinistres et de frais. Dans le gestionnaire, on ajoute le scénario Optimiste, avec ses "
  "cellules variables, puis le Central et le Pessimiste. Le bouton Synthèse crée un tableau qui montre les trois "
  "côte à côte. Optimiste, le résultat est de dix-sept mille euros. Central, il reste huit mille. Dans le scénario "
  "pessimiste, cent mille moins quatre-vingt-cinq mille moins vingt-deux mille donne une perte de sept mille euros.",
  "Trois scénarios et leur synthèse", etiquette="EXEMPLE 3", larg=230, poses=[("john-prof-pouce", "mot:pessimiste#2")]),
 sch("l4-erreur", 5, 6, [
   {"valeurs": dict(MOD, **T([["Taux", "Mensualité"]] + [[pct(t, 0), None] for t in TAUX4], c0=3)), "actif": "E1",
    "zone_nom": "E1", "formule": "=B4", "selection": "D1:E5"},
   {"a": "mot:feuille", "boite": BOITE_TD("", "Hypothèses!B2")},
   {"a": "mot:message", "boite": {"titre": "Table de données", "texte": "Référence de cellule d'entrée non valide.",
                                  "boutons": ["OK"]}, "faux": True},
   {"a": "mot:même", "boite": None, "faux": False, "note": "La cellule d'entrée doit être sur la même feuille que la table",
    "resultat": "Table et cellule d'entrée sur la même feuille"}],
  "Attention à une erreur fréquente. La table est sur une feuille, et on choisit une cellule d'entrée sur une autre "
  "feuille, celle des hypothèses. Excel affiche un message. Référence de cellule d'entrée non valide. La cellule "
  "d'entrée doit être sur la même feuille que la table. On place la table à côté du modèle, ou on relie une cellule "
  "de cette feuille aux hypothèses.", "Une cellule d'entrée sur une autre feuille", etiquette="ERREUR FRÉQUENTE",
  couleur="orange", image="john-prof-determine", larg=200),
 carton("l4-retenir", RET, "Tables de données et scénarios", [
   ("Une entrée : valeurs en colonne, formule en haut à droite", "mot:droite"),
   ("Deux entrées : formule dans le coin, une entrée en ligne, une en colonne", "mot:coin"),
   ("Cellule d'entrée sur la même feuille que la table", "mot:feuille"),
   ("Scénarios : des jeux nommés, comparés par la synthèse", "mot:synthèse")],
  "Ce qu'il faut retenir. Pour une table à une entrée, les valeurs vont en colonne et la formule en haut à droite. "
  "À deux entrées, la formule va dans le coin, avec une entrée en ligne et une en colonne. La cellule d'entrée est "
  "sur la même feuille que la table. Et les scénarios sont des jeux nommés, comparés par la synthèse.",
  image="john-prof-pouce"),
]

# ======================================================================== leçon 5 : Solveur
BOITE_S = lambda obj, sens, var, contr: {"titre": "Paramètres du solveur", "champs": [
    ["Objectif", obj], ["À", sens], ["Cellules variables", var], ["Contraintes", contr]]}
AG_LP = (185 / 7, 120 - 3 * 185 / 7)                                 # 26,43 et 40,71 contrats
AG_ENT = max((120 * a + 90 * h, a, h) for a in range(60) for h in range(80) if 2 * a + 3 * h <= 175 and 3 * a + h <= 120)
d1 = lambda x: f"{x:.2f}".replace(".", ",")
l5 = [
 carton("l5-definition", DEF, "Le Solveur : optimiser sous contraintes", [
   ("Un complément à activer une fois : Fichier, Options, Compléments", "mot:active"),
   ("Objectif : une cellule à maximiser, minimiser ou fixer", "mot:égale"),
   ("Cellules variables : les leviers · contraintes : les règles", "mot:règles"),
   ("Méthode : Simplex PL si le modèle est linéaire", "mot:linéaire")],
  "Voici d'abord la définition. Le Solveur est un complément d'Excel, qu'on active une fois, dans Fichier, Options, "
  "Compléments. Il apparaît alors dans l'onglet Données. On lui donne un objectif, une cellule à rendre maximale, "
  "minimale, ou égale à une valeur. On lui donne les cellules variables, qui sont les leviers, et des contraintes, "
  "qui sont les règles à respecter. On choisit enfin une méthode, la méthode du simplexe quand le modèle est linéaire, et la "
  "méthode non linéaire sinon.", image="john-prof-montre"),
 carton("l5-intuition", CLAIR, "Une valeur cible avec plusieurs leviers et des règles", [
   ("Plusieurs cellules à la fois", "mot:fois"),
   ("La meilleure solution, pas seulement une solution", "mot:meilleure")],
  "En clair, le Solveur est une valeur cible plus puissante. Il fait bouger plusieurs cellules à la fois, il "
  "respecte des règles, et il cherche la meilleure solution, pas seulement une solution.", image="john-prof-livre"),
 sch("l5-exemple-1", 3, 6, [
   {"valeurs": T([["", "Montant", "Rendement"], ["Actions (7 %)", "500 000", "35 000"], ["Obligations (3 %)", "500 000", "15 000"],
                  ["Total", "1 000 000", "50 000"]]), "actif": "C4", "zone_nom": "C4", "formule": "=C2+C3",
    "note": "Règle : au plus 30 % en actions"},
   {"a": "mot:ouvre", "boite": BOITE_S("C4", "Max", "B2:B3", "B4 = 1 000 000 · B2 <= 30 % × B4"), "note": None},
   {"a": "mot:résoudre", "boite": None, "valeurs": {"B2": "300 000", "B3": "700 000", "C2": "21 000", "C3": "21 000",
                                                   "C4": "42 000"}},
   {"a": "mot:points", "calcul": "300 000 × 7 % + 700 000 × 3 % = 42 000",
    "resultat": "Le plus d'actions permis : 42 000 € par an"}],
  "Voici un premier exemple. Actu-Basics Assurance place un million d'euros. Les actions rapportent sept pour cent, "
  "les obligations trois pour cent, mais la règle de prudence limite les actions à trente pour cent du total. On "
  "ouvre le Solveur. L'objectif est le rendement total C4, à maximiser. Les cellules variables sont les deux "
  "montants. Les contraintes sont un total d'un million, et des actions inférieures ou égales à trente pour cent du "
  "total. On clique sur Résoudre. Le Solveur met trois cent mille euros en actions et sept cent mille en "
  "obligations, pour quarante-deux mille euros par an. C'est tout à fait logique. Chaque euro en actions rapporte quatre points "
  "de plus, donc on en met le maximum permis.", "Placer un million sous une règle de prudence",
  etiquette="EXEMPLE 1", larg=250, poses=[("john-prof-pouce", "mot:points")]),
 sch("l5-exemple-2", 4, 6, [
   {"valeurs": T([["", "Auto", "Habitation", "Total"], ["Contrats", "0", "0", ""], ["Marge unitaire", "120", "90", "0"],
                  ["Conseil (h)", "2", "3", "0 / 175"], ["Vérification (h)", "3", "1", "0 / 120"]]),
    "actif": "D3", "zone_nom": "D3", "formule": "=SOMMEPROD(B2:C2;B3:C3)", "note": "Combien de contrats de chaque sorte ?"},
   {"a": "mot:ouvre", "boite": BOITE_S("D3", "Max", "B2:C2", "D4 <= 175 · D5 <= 120 · B2:C2 = entier"), "note": None},
   {"a": "mot:résoudre", "boite": None,
    "valeurs": {"B2": str(AG_ENT[1]), "C2": str(AG_ENT[2]), "D3": m(AG_ENT[0], 0), "D4": "175 / 175", "D5": "119 / 120"}},
   {"a": "mot:vérifie", "calcul": "26 × 120 + 41 × 90 = 3 120 + 3 690 = 6 810",
    "note": "2 × 26 + 3 × 41 = 175 h · 3 × 26 + 41 = 119 h", "resultat": "26 Auto et 41 Habitation : 6 810 €"}],
  f"Passons au deuxième exemple. Une agence vend des contrats Auto, avec une marge de cent vingt euros, et des "
  f"contrats Habitation, avec une marge de quatre-vingt-dix euros. Un contrat Auto demande deux heures de conseil et "
  f"trois heures de vérification. Un contrat Habitation, trois heures de conseil et une de vérification. L'agence a "
  f"cent soixante-quinze heures de conseil et cent vingt de vérification. La marge totale se calcule avec SOMMEPROD, "
  f"vu au Niveau 8. On ouvre le Solveur, objectif D3 à maximiser, variables B2 et C2, contraintes sur les heures, et "
  f"des nombres entiers de contrats. On clique sur Résoudre. Vingt-six contrats Auto et quarante-et-un Habitation. "
  f"On vérifie le résultat. La marge vaut six mille huit cent dix euros, et les heures restent dans les limites.",
  "Le meilleur mélange de contrats", etiquette="EXEMPLE 2", larg=230, poses=[("john-prof-pouce", "mot:vérifie")]),
 sch("l5-exemple-3", 3, 9, [
   {"valeurs": dict(FL_T, A8="VAN", B8="4 017,99", A9="Taux", B9="8,00 %"), "actif": "B8", "zone_nom": "B8",
    "formule": "=VAN(B9;B3:B6)+B2", "note": "Taux d'essai en B9 : 8 %"},
   {"a": "mot:ouvre", "boite": BOITE_S("B8", "Valeur 0", "B9", "B9 >= 0 · méthode non linéaire"), "note": None},
   {"a": "mot:résoudre", "boite": None, "valeurs": {"B8": "0,00", "B9": pct(TRI_P)}, "selection": "B9", "note": f"Le Solveur trouve B9 = {pct(TRI_P)}"},
   {"a": "mot:tri", "resultat": "Le même taux que la fonction TRI"}],
  "Voici le troisième exemple. Le Solveur peut aussi fixer une cellule à une valeur. On reprend le projet de la "
  "leçon précédente. En B9, on met un taux d'essai, et en B8, la VAN à ce taux. On ouvre le Solveur. L'objectif B8 "
  "doit valoir zéro, la variable est le taux B9, qui doit rester positif. Le modèle n'est pas linéaire, on choisit "
  "donc la méthode non linéaire. On clique sur Résoudre. Le Solveur trouve onze virgule six deux pour cent, "
  "exactement le TRI.", "Retrouver le TRI avec le Solveur", etiquette="EXEMPLE 3", larg=260,
  poses=[("john-prof-pouce", "mot:tri")]),
 sch("l5-erreur", 4, 6, [
   {"valeurs": T([["", "Auto", "Habitation", "Total"], ["Contrats", "0", "0", ""], ["Marge unitaire", "120", "90", "0"],
                  ["Conseil (h)", "2", "3", "0 / 175"], ["Vérification (h)", "3", "1", "0 / 120"]]),
    "actif": "D3", "zone_nom": "D3", "formule": "=SOMMEPROD(B2:C2;B3:C3)"},
   {"a": "mot:oublie", "boite": BOITE_S("D3", "Max", "B2:C2", "D4 <= 175 · D5 <= 120"), "note": None},
   {"a": "mot:moitié", "boite": None, "valeurs": {"B2": d1(AG_LP[0]), "C2": d1(AG_LP[1]), "D3": d1(6835.714285714285), "D4": "175 / 175", "D5": "120 / 120"},
    "faux": True, "note": "26,43 contrats ? Impossible"},
   {"a": "mot:entier", "faux": False, "valeurs": {"B2": "26", "C2": "41", "D3": "6 810", "D4": "175 / 175", "D5": "119 / 120"},
    "note": "Contrainte B2:C2 = entier", "resultat": "Des contrats entiers : 26 et 41"}],
  "Attention à une erreur fréquente. On oublie la contrainte des nombres entiers. Le Solveur répond vingt-six "
  "contrats Auto et quarante-trois centièmes, et quarante contrats Habitation et soixante-et-onze centièmes. On ne "
  "vend pas une moitié de contrat. On ajoute la contrainte entier sur B2 et C2, et on retrouve vingt-six et "
  "quarante-et-un. Attention, arrondir la première réponse ne suffit pas toujours, et peut violer une contrainte.",
  "Des contrats en morceaux", etiquette="ERREUR FRÉQUENTE", couleur="orange", image="john-prof-determine", larg=230),
 carton("l5-retenir", RET, "Le Solveur", [
   ("Objectif : maximiser, minimiser ou atteindre une valeur", "mot:atteindre"),
   ("Cellules variables, puis contraintes, une par une", "mot:une"),
   ("Simplex PL si linéaire, non linéaire sinon", "mot:sinon"),
   ("Contrainte entier pour des quantités entières", "mot:entières")],
  "Ce qu'il faut retenir. Le Solveur a un objectif, maximiser, minimiser ou atteindre une valeur. On lui donne les "
  "cellules variables, puis les contraintes, une par une. On choisit la méthode du simplexe si le modèle est linéaire, et la "
  "méthode non linéaire sinon. Et on ajoute la contrainte entier pour des quantités entières.",
  image="john-prof-pouce"),
]

# ======================================================================== leçon 6 : ALEA et Monte-Carlo
rng = random.Random(2027)                                             # tirage figé : la vidéo montre un tirage précis
DE = [rng.randint(1, 6) for _ in range(600)]
FREQ = [DE.count(k) for k in range(1, 7)]
ND = NormalDist(500000, 80000)
SIM = [ND.inv_cdf(rng.random()) for _ in range(1000)]
BORNES = list(range(250000, 850000, 50000))                           # tranches de 50 000 € pour l'histogramme
HISTO = [sum(1 for x in SIM if b <= x < b + 50000) for b in BORNES[:-1]]
HISTO_CAT = [f"{b // 1000}k" for b in BORNES[:-1]]


def centile_inclure(xs, k):
    xs = sorted(xs)
    h = (len(xs) - 1) * k
    lo = int(h)
    return xs[lo] + (h - lo) * (xs[min(lo + 1, len(xs) - 1)] - xs[lo])


MOY = sum(SIM) / len(SIM)
C995 = centile_inclure(SIM, 0.995)
THEO = ND.inv_cdf(0.995)                                              # 706 066 €
F_NORM = "=LOI.NORMALE.INVERSE.N(ALEA();500000;80000)"
U_EX = [0.5, 0.8413, 0.975]
SIM_T = dict(T([["Année", "Sinistres"]] + [[str(k), m(SIM[k - 1], 0)] for k in range(1, 7)]),
             A1001="1000", B1001=m(SIM[999], 0))
l6 = [
 carton("l6-definition", DEF, "Tirer au hasard dans Excel", [
   ("ALEA() : un nombre au hasard entre 0 et 1, loi uniforme", "mot:uniforme"),
   ("ALEA.ENTRE.BORNES(min;max) : un entier au hasard", "mot:entier"),
   ("LOI.NORMALE.INVERSE.N(p;moyenne;écart_type) : le x tel que P(X ≤ x) = p", "mot:telle"),
   ("CENTILE.INCLURE(plage;k) : la valeur sous laquelle tombe la part k", "mot:part"),
   ("F9 : nouveau tirage", "mot:tirage")],
  "Voici d'abord la définition. La fonction ALEA, sans argument, renvoie un nombre au hasard entre zéro et un, "
  "chaque valeur ayant la même chance, c'est la loi uniforme. La fonction ALEA.ENTRE.BORNES renvoie un nombre entier au hasard "
  "entre deux bornes. La fonction LOI.NORMALE.INVERSE.N reçoit une probabilité p, une moyenne et un écart type, et renvoie la "
  "valeur x telle que la probabilité d'être sous x vaut p. La fonction CENTILE.INCLURE renvoie la valeur sous laquelle tombe une "
  "part donnée des données. Et chaque appui sur F9 fait un nouveau tirage.", image="john-prof-montre"),
 carton("l6-intuition", CLAIR, "Rejouer l'année mille fois", [
   ("On ne connaît pas les sinistres de l'an prochain", "mot:prochain"),
   ("On simule mille années possibles, puis on compte", "mot:compte")],
  "En clair, on ne connaît pas les sinistres de l'an prochain. Alors on rejoue l'année mille fois, au hasard, selon "
  "un modèle, puis on compte. C'est la méthode de Monte-Carlo.", image="john-prof-livre"),
 graphique("l6-exemple-1", ["1", "2", "3", "4", "5", "6"], FREQ,
  "Voici un premier exemple, pour voir le hasard. En A2, on écrit =ALEA.ENTRE.BORNES(1;6), et on recopie la formule "
  "sur six cents lignes. On compte chaque face avec NB.SI. Sur ce tirage, chaque face sort environ cent fois, "
  "entre quatre-vingt-quatorze et cent huit fois. Les colonnes ne sont pas parfaitement égales. C'est normal, c'est le "
  "hasard. Plus on lance, plus les fréquences se rapprochent d'un sixième.",
  "Six cents lancers de dé simulés", "Nombre de sorties de chaque face (600 lancers)", "mot:compte", axe_max=140, pas=20,
  notes=[("=ALEA.ENTRE.BORNES(1;6), puis NB.SI pour chaque face", "mot:compte"),
         (f"Attendu : 600 ÷ 6 = 100 · obtenu : de {min(FREQ)} à {max(FREQ)}", "mot:égales")],
  resultat=("Plus de lancers : fréquences plus proches de 1/6", "mot:rapprochent"), etiquette="EXEMPLE 1",
  image="john-prof-montre"),
 sch("l6-exemple-2", 3, 5, [
   {"valeurs": T([["u", "Sinistres", "Lecture"]] + [[f"{u:g}".replace(".", ","), None, None] for u in U_EX]),
    "actif": "B2", "zone_nom": "B2", "formule": "=LOI.NORMALE.INVERSE.N(A2;500000;80000)",
    "note": "Modèle fictif : sinistres annuels de loi normale, moyenne 500 000 €, écart type 80 000 €"},
   {"a": "mot:moitié", "valeurs": {"B2": m(ND.inv_cdf(0.5), 0), "C2": "la médiane"}, "note": None},
   {"a": "mot:écart", "valeurs": {"B3": m(ND.inv_cdf(0.8413), 0), "C3": "+ 1 écart type"},
    "calcul": "500 000 + 1 × 80 000 ≈ 580 000"},
   {"a": "mot:quatre-vingt-seize", "valeurs": {"B4": m(ND.inv_cdf(0.975), 0), "C4": "+ 1,96 écart type"},
    "calcul": "500 000 + 1,96 × 80 000 = 656 800"},
   {"a": "mot:remplace", "formule": F_NORM, "hl": "formule", "taper": True, "calcul": None,
    "resultat": "ALEA() à la place de u : une année tirée au hasard"}],
  "Passons au deuxième exemple. Chez Actu-Basics Assurance, entreprise fictive, on modélise les sinistres d'une "
  "année par une loi normale, de moyenne cinq cent mille euros et d'écart type quatre-vingt mille. "
  "La fonction LOI.NORMALE.INVERSE.N transforme une probabilité u en montant. Pour u égal à zéro virgule cinq, on obtient cinq "
  "cent mille, la moitié des années font moins. Pour zéro virgule huit quatre un trois, on ajoute un écart type, "
  "cinq cent quatre-vingt mille. Pour zéro virgule neuf sept cinq, on ajoute un virgule quatre-vingt-seize écart "
  "type, six cent cinquante-six mille huit cents. Si on remplace u par ALEA, chaque recalcul tire une année au "
  "hasard selon ce modèle.", "D'une probabilité à un montant de sinistres", etiquette="EXEMPLE 2", larg=270,
  poses=[("john-prof-pouce", "mot:remplace")]),
 graphique("l6-exemple-3", HISTO_CAT, HISTO,
  "Voici le troisième exemple. On recopie la formule sur mille lignes, mille années simulées. On classe les montants "
  "par tranches de cinquante mille euros, et l'histogramme se construit. Il prend la forme d'une cloche, centrée "
  "vers cinq cent mille. La moyenne de ce tirage vaut cinq cent mille quatre cent quinze euros. Combien faut-il en "
  "réserve pour payer les sinistres de quatre-vingt-dix-neuf virgule cinq pour cent des années ? Dans Excel, on écrit "
  "=CENTILE.INCLURE(B2:B1001;0,995). Sur ce tirage, on trouve "
  "sept cent six mille cent soixante-quinze euros. La théorie donne sept cent six mille soixante-six euros. Avec plus de tirages, le résultat "
  "s'en rapproche.",
  "Mille années de sinistres", "Années simulées par tranche de sinistres (1 000 tirages)", "mot:construit",
  notes=[(f"=CENTILE.INCLURE(B2:B1001;0,995) : {m(C995, 0)} €", "mot:trouve"),
         (f"Théorie : 500 000 + 2,576 × 80 000 = {m(THEO, 0)} €", "mot:théorie")],
  resultat=("Réserve à 99,5 % : environ 706 000 €", "mot:rapproche"), etiquette="EXEMPLE 3",
  image="john-prof-montre"),
 sch("l6-erreur", 2, 8, [
   {"valeurs": SIM_T, "actif": "B2", "zone_nom": "B2", "formule": F_NORM, "lignes_affichees": [1, 2, 3, 4, 5, 6, 7, 1001]},
   {"a": "mot:changent", "valeurs": {"B2": m(SIM[1] + 23411, 0), "B3": m(SIM[3] - 51200, 0), "B4": m(SIM[0] + 8800, 0)},
    "faux": True, "note": "Chaque modification recalcule tous les tirages"},
   {"a": "mot:collage", "faux": False, "formule": m(SIM[0], 0),
    "note": "Copier, puis Collage spécial, Valeurs", "valeurs": {"B2": m(SIM[0], 0), "B3": m(SIM[1], 0), "B4": m(SIM[2], 0)},
    "resultat": "Figer le tirage avant de comparer"}],
  "Attention à une erreur fréquente. La fonction ALEA se recalcule à chaque modification du classeur. On note la réserve, on "
  "tape une valeur ailleurs, et tous les tirages changent. Les chiffres qu'on compare ne viennent plus du même "
  "tirage. Pour figer un tirage, on copie la colonne, puis on fait un collage spécial des valeurs.",
  "Des tirages qui changent sans prévenir", etiquette="ERREUR FRÉQUENTE", couleur="orange",
  image="john-prof-determine", larg=300, haut=42),
 carton("l6-retenir", RET, "ALEA et Monte-Carlo", [
   ("ALEA : uniforme entre 0 et 1 · ALEA.ENTRE.BORNES : un entier", "mot:entier"),
   ("LOI.NORMALE.INVERSE.N(ALEA();moyenne;écart_type) : un tirage normal", "mot:normal"),
   ("Mille tirages, puis MOYENNE et CENTILE.INCLURE", "mot:mille"),
   ("Figer le tirage avec un collage des valeurs", "mot:figer")],
  "Ce qu'il faut retenir. La fonction ALEA tire un nombre uniforme entre zéro et un, et ALEA.ENTRE.BORNES un entier. "
  "La loi normale inverse appliquée à ALEA donne un tirage normal. On fait mille tirages, puis on calcule la moyenne "
  "et le centile voulu. Et on pense à figer le tirage avec un collage des valeurs.", image="john-prof-pouce"),
]

if __name__ == "__main__":
    for k, (seqs, t) in enumerate([(l1, "leçon 1 : VA, VC, VPM et TAUX"), (l2, "leçon 2 : VAN, TRI et amortissement"),
                                   (l3, "leçon 3 : valeur cible"), (l4, "leçon 4 : tables de données et scénarios"),
                                   (l5, "leçon 5 : Solveur"), (l6, "leçon 6 : ALEA et Monte-Carlo")], 1):
        ecrire(f"lecon-{k}", f"actu-basics-n9-lecon-{k}-fr", seqs, commentaire=CMT.format(t=t))
    print("leçons 1 à 6 écrites")
