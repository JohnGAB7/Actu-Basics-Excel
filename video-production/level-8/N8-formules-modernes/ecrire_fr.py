#!/usr/bin/env python3
"""Écrit les timelines FR du Niveau 8 « Les formules modernes » (leçons 1 à 6). Données fictives (Actu-Basics Assurance).
Usage : python3 ecrire_fr.py   (régénère lecon-1-fr.yaml … lecon-6-fr.yaml)"""
from n8 import T, carton, sch, ecrire

n = lambda x: f"{x:,}".replace(",", " ")
DEF, CLAIR, RET = "DÉFINITION", "EN CLAIR", "À RETENIR"
CMT = ("# Excel Niveau 8 — {t} (FR). Données fictives (Actu-Basics Assurance, entreprise fictive).\n"
       "# Généré par ecrire_fr.py ; le tableur est dessiné par le moteur (schéma), pas une capture d'Excel.\n")

# Contrats du niveau : contrat, âge de l'assuré, région, produit, prime de base (euros).
CONTRATS = [("P-501", 22, "Nord", "Auto", 1000), ("P-502", 41, "Sud", "Santé", 1500), ("P-503", 67, "Est", "Habitation", 800),
            ("P-504", 25, "Nord", "Santé", 1200), ("P-505", 59, "Sud", "Auto", 1000)]


def tranche(age):
    return "Jeune" if age < 25 else "Adulte" if age < 60 else "Senior"


def coef_age(age):
    return 1.3 if age < 25 else 1.0 if age < 60 else 1.2


def coef_region(r):
    return {"Nord": 1.1, "Sud": 0.9}.get(r, 1.0)


def prime(c):
    return round(c[4] * coef_age(c[1]) * coef_region(c[2]))


PRIMES = [prime(c) for c in CONTRATS]          # 1 430, 1 350, 960, 1 320, 900
dec = lambda x: f"{x:g}".replace(".", ",")


def lignes(cols, ent):
    """Cellules d'une table des contrats : cols = indices des champs de CONTRATS, ent = en-têtes (+ colonnes vides)."""
    rows = [ent] + [[(n(c[i]) if isinstance(c[i], int) and i == 4 else c[i]) for i in cols] for c in CONTRATS]
    return T(rows)


# ======================================================================== leçon 1 : SI.CONDITIONS et SI.MULTIPLE
F_AGE = '=SI.CONDITIONS(B2<25;"Jeune";B2<60;"Adulte";VRAI;"Senior")'
F_REG = '=SI.MULTIPLE(B2;"Nord";1,1;"Sud";0,9;1)'
TR = {f"C{i}": tranche(c[1]) for i, c in enumerate(CONTRATS, 2)}
l1 = [
 carton("l1-definition", DEF, "Choisir parmi plusieurs cas, sans SI imbriqués", [
   ("SI.CONDITIONS(test1;valeur1;test2;valeur2;…) : le premier test vrai l'emporte", "mot:premier"),
   ("VRAI comme dernier test : la valeur par défaut", "mot:défaut"),
   ("SI.MULTIPLE(expression;valeur1;résultat1;…;défaut) : compare à une liste", "mot:compare"),
   ("Un seul jeu de parenthèses, lu de gauche à droite", "mot:parenthèses")],
  "Voici d'abord la définition. La fonction SI.CONDITIONS reçoit des paires, un test puis la valeur à renvoyer si ce "
  "test est vrai. Excel teste les paires dans l'ordre, et le premier test vrai l'emporte. On termine souvent par le "
  "test VRAI, qui est toujours vrai, pour donner une valeur par défaut. La fonction SI.MULTIPLE, elle, prend une "
  "expression et la compare à une liste de valeurs, chacune avec son résultat, puis un résultat par défaut. Dans les "
  "deux cas, il n'y a qu'un seul jeu de parenthèses, au lieu de plusieurs SI imbriqués.", image="john-prof-montre"),
 carton("l1-intuition", CLAIR, "Un aiguillage, de haut en bas", [
   ("SI.CONDITIONS : on descend la liste jusqu'au premier oui", "mot:descend"),
   ("SI.MULTIPLE : on cherche l'étiquette qui correspond", "mot:l'étiquette")],
  "En clair, SI.CONDITIONS est un aiguillage. On descend la liste des questions, et on s'arrête au premier oui. "
  "SI.MULTIPLE ressemble plutôt à un vestiaire. On cherche l'étiquette qui correspond, et on prend ce qui est rangé "
  "derrière.", image="john-prof-livre"),
 sch("l1-exemple-1", 3, 6, [
   {"valeurs": lignes([0, 1], ["Contrat", "Âge", "Tranche"]), "actif": "C2", "zone_nom": "C2", "formule": ""},
   {"a": "mot:écrit", "formule": F_AGE, "hl": "formule", "taper": True},
   {"a": "mot:vingt-deux", "hl": None, "taper": False, "note": "22 < 25 : vrai, donc Jeune", "valeurs": {"C2": "Jeune"}},
   {"a": "mot:recopie", "selection": "C2:C6", "valeurs": {k: v for k, v in TR.items() if k != "C2"},
    "note": "41 : Adulte · 67 : Senior · 59 : Adulte"},
   {"a": "mot:vingt-cinq#3", "selection": "C5", "actif": "C5", "zone_nom": "C5",
    "note": "25 < 25 : faux · 25 < 60 : vrai, donc Adulte", "resultat": "À 25 ans pile, l'assuré est Adulte"}],
  f"Voici un premier exemple. Chez Actu-Basics Assurance, entreprise fictive, l'âge de l'assuré donne une tranche. "
  f"Moins de vingt-cinq ans, c'est Jeune, moins de soixante ans, c'est Adulte, et sinon c'est Senior. En C2, on écrit "
  f"{F_AGE}. Pour P-501, vingt-deux est plus petit que vingt-cinq, le premier test est vrai, et Excel renvoie Jeune. "
  f"On recopie la formule jusqu'en C6. Regardons P-504, qui a vingt-cinq ans pile. Le test vingt-cinq plus petit que "
  f"vingt-cinq est faux. Le test suivant est vrai, donc P-504 est Adulte.",
  "La tranche d'âge avec SI.CONDITIONS", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:vingt-cinq#3")]),
 sch("l1-exemple-2", 3, 6, [
   {"valeurs": lignes([0, 2], ["Contrat", "Région", "Coefficient"]), "actif": "C2", "zone_nom": "C2", "formule": ""},
   {"a": "mot:écrit", "formule": F_REG, "hl": "formule", "taper": True},
   {"a": "mot:nord#3", "hl": None, "taper": False, "note": "B2 vaut Nord : résultat 1,1", "valeurs": {"C2": "1,1"}},
   {"a": "mot:recopie", "selection": "C2:C6",
    "valeurs": {f"C{i}": dec(coef_region(c[2])) for i, c in enumerate(CONTRATS, 2)},
    "note": "Sud : 0,9 · Est : aucune valeur de la liste, donc 1"},
   {"a": "mot:défaut", "selection": "C4", "actif": "C4", "zone_nom": "C4", "resultat": "Est prend le coefficient par défaut"}],
  f"Passons au deuxième exemple. Chaque région a un coefficient, un virgule un pour le Nord, zéro virgule neuf pour le "
  f"Sud, et un partout ailleurs. En C2, on écrit {F_REG}. Excel compare B2 à la liste. B2 vaut Nord, donc le résultat "
  f"est un virgule un. On recopie la formule. Le Sud reçoit zéro virgule neuf. Pour l'Est, aucune valeur de la liste "
  f"ne correspond, et Excel prend le dernier argument, la valeur par défaut, un.",
  "Le coefficient régional avec SI.MULTIPLE", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:défaut")]),
 sch("l1-exemple-3", 3, 6, [
   {"valeurs": dict(lignes([0, 1], ["Contrat", "Âge", "Tranche"]), **TR), "actif": "C2", "zone_nom": "C2",
    "formule": '=SI(B2<25;"Jeune";SI(B2<60;"Adulte";"Senior"))', "note": "Deux SI imbriqués, deux parenthèses à fermer"},
   {"a": "mot:remplace", "formule": F_AGE, "hl": "formule", "taper": True, "note": "Une seule fonction, des paires lisibles"},
   {"a": "mot:mêmes", "hl": None, "taper": False, "selection": "C2:C6", "note": None,
    "resultat": "Même résultat, formule plus lisible"}],
  "Voici le troisième exemple. Avant, on écrivait la tranche avec deux SI imbriqués. Le second SI se cache dans le "
  "troisième argument du premier, et il faut fermer deux parenthèses à la fin. Avec plus de cas, la formule devient "
  "illisible. On remplace donc les SI imbriqués par SI.CONDITIONS. Les cinq tranches restent les mêmes, et chaque cas "
  "se lit comme une paire, un test puis sa valeur.", "Remplacer des SI imbriqués", etiquette="EXEMPLE 3",
  poses=[("john-prof-pouce", "mot:mêmes")]),
 sch("l1-erreur", 3, 6, [
   {"valeurs": lignes([0, 1], ["Contrat", "Âge", "Tranche"]), "actif": "C2", "zone_nom": "C2",
    "formule": '=SI.CONDITIONS(B2<60;"Adulte";B2<25;"Jeune";VRAI;"Senior")'},
   {"a": "mot:adulte", "valeurs": {"C2": "Adulte"}, "faux": True, "note": "22 < 60 est déjà vrai : Adulte"},
   {"a": "mot:jamais", "note": "Le test B2 < 25 n'est jamais atteint"},
   {"a": "mot:strict", "faux": False, "formule": F_AGE, "valeurs": {"C2": "Jeune"},
    "note": "Du test le plus strict au plus large", "resultat": "P-501 redevient Jeune"}],
  "Attention à une erreur fréquente. Ici, on a écrit le test moins de soixante ans avant le test moins de "
  "vingt-cinq ans. Pour P-501, vingt-deux est plus petit que soixante, ce premier test est vrai, et Excel renvoie "
  "Adulte. Le test des moins de vingt-cinq ans n'est jamais atteint. Il faut écrire les tests du plus strict au plus "
  "large, d'abord moins de vingt-cinq, puis moins de soixante.", "L'ordre des tests",
  etiquette="ERREUR FRÉQUENTE", couleur="orange", image="john-prof-determine"),
 carton("l1-retenir", RET, "SI.CONDITIONS et SI.MULTIPLE", [
   ("SI.CONDITIONS : des paires test, valeur ; le premier test vrai l'emporte", "mot:paires"),
   ("Les tests du plus strict au plus large, VRAI pour finir", "mot:strict"),
   ("SI.MULTIPLE : une expression comparée à une liste, puis un défaut", "mot:liste"),
   ("Plus de SI imbriqués", "mot:imbriqués")],
  "Ce qu'il faut retenir. SI.CONDITIONS reçoit des paires, un test puis une valeur, et le premier test vrai "
  "l'emporte. On écrit les tests du plus strict au plus large, et on finit par VRAI pour la valeur par défaut. "
  "SI.MULTIPLE compare une expression à une liste, avec un résultat par défaut. Et on n'a plus besoin de SI imbriqués.",
  image="john-prof-pouce"),
]

# ======================================================================== leçon 2 : SIERREUR et SI.NON.DISP
RATIOS = [("P-501", 1000, 400), ("P-502", 1500, 900), ("P-503", 0, 200)]     # prime 0 : contrat résilié
R_ENT = ["Contrat", "Prime", "Sinistres", "Ratio"]
F_RAT = '=SIERREUR(C2/B2;"Sans prime")'
PROD = T([["Contrat", "Code", "Produit", "", "Code", "Libellé"], ["P-501", "AUT", None, None, "AUT", "Auto"],
          ["P-502", "SAN", None, None, "SAN", "Santé"], ["P-503", "VIE", None, None, "HAB", "Habitation"]])
F_ND = '=SI.NON.DISP(RECHERCHEX(B2;Produits[Code];Produits[Libellé]);"Inconnu")'
TAB_P = {"nom": "Produits", "plage": "E1:F4"}
l2 = [
 carton("l2-definition", DEF, "Des erreurs prévues et maîtrisées", [
   ("SIERREUR(valeur;valeur_si_erreur) : remplace toute erreur", "mot:soit"),
   ("SI.NON.DISP(valeur;valeur_si_na) : remplace seulement #N/A", "mot:seulement"),
   ("#N/A : une valeur cherchée et pas trouvée", "mot:trouvée"),
   ("Les autres erreurs restent visibles : une formule fausse se voit", "mot:visibles")],
  "Voici d'abord la définition. La fonction SIERREUR calcule une valeur, et si cette valeur est une erreur, quelle "
  "qu'elle soit, elle la remplace par ce qu'on lui donne. La fonction SI.NON.DISP est plus précise. Elle remplace "
  "seulement l'erreur #N/A, que les fonctions de recherche renvoient quand la valeur cherchée n'est pas trouvée. "
  "Avec SI.NON.DISP, les autres erreurs restent visibles, et une formule mal écrite se voit tout de suite.",
  image="john-prof-montre"),
 carton("l2-intuition", CLAIR, "Un filet de sécurité, large ou ciblé", [
   ("SIERREUR : un grand filet qui attrape tout", "mot:attrape"),
   ("SI.NON.DISP : un filet qui ne rattrape qu'un seul cas prévu", "mot:prévu")],
  "En clair, SIERREUR est un grand filet qui attrape tout ce qui tombe, même ce qu'on aurait voulu voir. SI.NON.DISP "
  "est un filet ciblé, qui ne rattrape que le cas prévu, la valeur introuvable.", image="john-prof-livre"),
 sch("l2-exemple-1", 4, 5, [
   {"valeurs": T([R_ENT] + [[c, n(p), n(s)] for c, p, s in RATIOS]), "actif": "D2", "zone_nom": "D2", "formule": "=C2/B2",
    "note": "Ratio = sinistres ÷ prime"},
   {"a": "mot:division", "valeurs": {"D2": "40 %", "D3": "60 %", "D4": "#DIV/0!"}, "selection": "D4",
    "note": "200 ÷ 0 : #DIV/0!"},
   {"a": "mot:entoure", "formule": F_RAT, "hl": "formule", "taper": True, "selection": None},
   {"a": "mot:affiche", "hl": None, "taper": False, "valeurs": {"D4": "Sans prime"}, "selection": "D4",
    "resultat": "40 %, 60 %, et Sans prime au lieu de #DIV/0!"}],
  f"Voici un premier exemple. Le ratio sinistres sur prime divise les sinistres par la prime. Pour P-501, quatre cents "
  f"divisé par mille donne quarante pour cent, et pour P-502, neuf cents divisé par mille cinq cents donne soixante "
  f"pour cent. Mais P-503 est résilié, sa prime vaut zéro, et la division par zéro renvoie #DIV/0!. On entoure le "
  f"calcul avec SIERREUR, et on écrit {F_RAT}. P-503 affiche maintenant Sans prime, à la place de l'erreur.",
  "Un ratio sans erreur de division", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:affiche")]),
 sch("l2-exemple-2", 6, 4, [
   {"valeurs": PROD, "tableau": TAB_P, "actif": "C2", "zone_nom": "C2",
    "formule": "=RECHERCHEX(B2;Produits[Code];Produits[Libellé])"},
   {"a": "mot:trouve", "valeurs": {"C2": "Auto", "C3": "Santé", "C4": "#N/A"}, "selection": "C4",
    "note": "VIE n'est pas dans la table Produits : #N/A"},
   {"a": "mot:entoure", "formule": F_ND, "hl": "formule", "taper": True, "selection": None},
   {"a": "mot:inconnu#2", "hl": None, "taper": False, "valeurs": {"C4": "Inconnu"}, "selection": "C4",
    "resultat": "Le code absent devient Inconnu"}],
  f"Passons au deuxième exemple. En C2, RECHERCHEX cherche le code du produit dans la table Produits. Elle trouve "
  f"Auto pour P-501 et Santé pour P-502. Mais le code VIE de P-503 n'existe pas dans la table, et RECHERCHEX renvoie "
  f"#N/A. On entoure la recherche avec SI.NON.DISP, et on écrit {F_ND}. Le code absent affiche maintenant Inconnu.",
  "Une recherche sans #N/A", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:inconnu#2")]),
 sch("l2-exemple-3", 6, 4, [
   {"valeurs": PROD, "tableau": TAB_P, "actif": "C2", "zone_nom": "C2",
    "formule": '=SIERREUR(RECHERCHX(B2;Produits[Code];Produits[Libellé]);"Inconnu")'},
   {"a": "mot:faute", "valeurs": {"C2": "Inconnu", "C3": "Inconnu", "C4": "Inconnu"}, "faux": True,
    "note": "RECHERCHX n'existe pas : #NOM?, caché par SIERREUR"},
   {"a": "mot:si.non.disp", "faux": False, "formule": '=SI.NON.DISP(RECHERCHX(B2;Produits[Code];Produits[Libellé]);"Inconnu")',
    "valeurs": {"C2": "#NOM?", "C3": "#NOM?", "C4": "#NOM?"}, "note": "#NOM? reste visible : on voit la faute"},
   {"a": "mot:corrige", "formule": F_ND, "valeurs": {"C2": "Auto", "C3": "Santé", "C4": "Inconnu"},
    "note": None, "resultat": "Seul le vrai code absent devient Inconnu"}],
  "Voici le troisième exemple, pour choisir entre les deux. Ici, on a fait une faute de frappe dans le nom de la "
  "fonction, RECHERCHX sans le E. Excel renvoie l'erreur #NOM?, mais SIERREUR la cache, et les trois contrats "
  "affichent Inconnu, même Auto et Santé. Avec SI.NON.DISP, l'erreur de nom reste visible, car seule l'erreur #N/A "
  "est remplacée. On voit donc la faute, on corrige le nom de la fonction, et seul le vrai code absent affiche "
  "Inconnu.",
  "SIERREUR cache aussi les fautes", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:corrige")]),
 sch("l2-erreur", 4, 6, [
   {"valeurs": T([R_ENT] + [[c, n(p), n(s)] for c, p, s in RATIOS] + [["Moyenne"]]), "actif": "D2", "zone_nom": "D2",
    "formule": "=SIERREUR(C2/B2;0)"},
   {"a": "mot:zéro#2", "valeurs": {"D2": "40 %", "D3": "60 %", "D4": "0 %"}, "selection": "D4",
    "note": "P-503 n'a pas un ratio de 0 %, il n'a pas de ratio"},
   {"a": "mot:moyenne", "valeurs": {"D5": "33,3 %"}, "selection": "D5", "actif": "D5", "zone_nom": "D5",
    "formule": "=MOYENNE(D2:D4)", "faux": True, "note": "(40 + 60 + 0) ÷ 3 = 33,3 %"},
   {"a": "mot:ignore", "faux": False, "valeurs": {"D4": "Sans prime", "D5": "50 %"},
    "note": "MOYENNE ignore le texte : (40 + 60) ÷ 2 = 50 %", "resultat": "Un texte, pas un faux zéro"}],
  "Attention à une erreur fréquente. On a remplacé l'erreur par zéro, avec SIERREUR, C2 divisé par B2, point-virgule, "
  "zéro. P-503 affiche zéro pour cent, comme si ce contrat n'avait aucun sinistre. Et la moyenne des ratios tombe à "
  "trente-trois virgule trois pour cent, au lieu de cinquante. Avec le texte Sans prime, MOYENNE ignore la cellule, "
  "et la moyenne de quarante et soixante donne bien cinquante pour cent.", "Un faux zéro qui fausse la moyenne",
  etiquette="ERREUR FRÉQUENTE", couleur="orange", image="john-prof-determine"),
 carton("l2-retenir", RET, "SIERREUR et SI.NON.DISP", [
   ("SIERREUR remplace toutes les erreurs, SI.NON.DISP seulement #N/A", "mot:toutes"),
   ("Pour une recherche, préférer SI.NON.DISP", "mot:recherche"),
   ("Une faute de formule doit rester visible", "mot:visible"),
   ("Remplacer par un texte, pas par un faux zéro", "mot:texte")],
  "Ce qu'il faut retenir. SIERREUR remplace toutes les erreurs, et SI.NON.DISP seulement l'erreur #N/A. Pour une "
  "recherche, on préfère SI.NON.DISP, car une faute de formule doit rester visible. Et on remplace une erreur par un "
  "texte clair, jamais par un faux zéro qui fausse les calculs.", image="john-prof-pouce"),
]

# ======================================================================== leçon 3 : LET
COEF = [1.3, 1.2, 0.9, 1.4, 1.0]
L3 = [(c[0], c[4], k) for c, k in zip(CONTRATS, COEF)]
remise = lambda p: round(p * 0.95) if p > 1500 else round(p)
L3_ENT = ["Contrat", "Base", "Coef", "Prime"]
L3V = T([L3_ENT] + [[c, n(b), dec(k)] for c, b, k in L3])
F_SANS = "=SI(B2*C2>1500;B2*C2*0,95;B2*C2)"
F_LET = "=LET(p;B2*C2;SI(p>1500;p*0,95;p))"
F_LET2 = "=LET(base;B2;coef;C2;p;base*coef;SI(p>1500;p*0,95;p))"
PRI3 = {f"D{i}": n(remise(b * k)) for i, (c, b, k) in enumerate(L3, 2)}
l3 = [
 carton("l3-definition", DEF, "LET donne un nom aux étapes d'un calcul", [
   ("LET(nom1;valeur1;nom2;valeur2;…;calcul)", "mot:paires"),
   ("Chaque nom est calculé une seule fois", "mot:fois"),
   ("Un nom peut servir dans les valeurs suivantes", "mot:suivantes"),
   ("Le dernier argument est le calcul renvoyé", "mot:dernier")],
  "Voici d'abord la définition. La fonction LET reçoit des paires, un nom puis sa valeur, et enfin un calcul qui "
  "utilise ces noms. Chaque valeur est calculée une seule fois, même si son nom revient plusieurs fois. Un nom peut "
  "servir dans les valeurs suivantes. Et le dernier argument est toujours le calcul que la formule renvoie.",
  image="john-prof-montre"),
 carton("l3-intuition", CLAIR, "Des étiquettes sur les étapes", [
   ("Comme en mathématiques : posons p = base × coefficient", "mot:posons"),
   ("La formule se lit comme un raisonnement", "mot:raisonnement")],
  "En clair, LET fait ce qu'on fait sur une copie de mathématiques. Posons p égal à la base fois le coefficient, puis "
  "calculons avec p. La formule se lit alors comme un raisonnement, étape par étape.", image="john-prof-livre"),
 sch("l3-exemple-1", 4, 6, [
   {"valeurs": L3V, "actif": "D2", "zone_nom": "D2", "formule": F_SANS,
    "note": "B2*C2 écrit trois fois"},
   {"a": "mot:trois", "valeurs": {"D2": "1 300"}, "note": "1 000 × 1,3 = 1 300, pas plus de 1 500 : 1 300"},
   {"a": "mot:nomme", "formule": F_LET, "hl": "formule", "taper": True, "note": "p = B2*C2, calculé une fois"},
   {"a": "mot:recopie", "hl": None, "taper": False, "selection": "D2:D6", "valeurs": PRI3,
    "note": "P-502 : 1 500 × 1,2 = 1 800 > 1 500, donc 1 800 × 0,95 = 1 710"},
   {"a": "mot:même", "selection": None, "resultat": "Même résultat, p écrit une seule fois"}],
  f"Voici un premier exemple. La prime vaut la base fois le coefficient, avec une remise de cinq pour cent quand elle "
  f"dépasse mille cinq cents euros. Sans LET, on écrit {F_SANS}. Le produit B2 fois C2 apparaît trois fois. Pour "
  f"P-501, mille fois un virgule trois donne mille trois cents, sans remise. On nomme ce produit p, et on écrit "
  f"{F_LET}. On recopie la formule. Pour P-502, mille cinq cents fois un virgule deux donne mille huit cents, qui "
  f"dépasse le seuil, et la remise donne mille sept cent dix. Le résultat est le même, mais p n'est écrit qu'une fois.",
  "Nommer un calcul répété", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:même")]),
 sch("l3-exemple-2", 4, 6, [
   {"valeurs": dict(L3V, **PRI3), "actif": "D2", "zone_nom": "D2", "formule": F_LET},
   {"a": "mot:plusieurs", "formule": F_LET2, "hl": "formule", "taper": True},
   {"a": "mot:base#3", "hl": None, "taper": False, "note": "base = B2 · coef = C2 · p = base*coef"},
   {"a": "mot:lit", "selection": "D2:D6", "resultat": "Chaque étape a un nom qui se lit"}],
  f"Passons au deuxième exemple. On peut poser plusieurs noms dans le même LET. En D2, on écrit maintenant {F_LET2}. La base est en B2, "
  f"le coefficient en C2, et p se calcule avec les deux noms précédents, base fois coef. Les primes ne changent pas, "
  f"mais la formule se lit comme une phrase, sans chercher ce que contient chaque cellule.",
  "Plusieurs noms dans un LET", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:lit")]),
 sch("l3-exemple-3", 4, 6, [
   {"valeurs": dict(L3V, **PRI3), "actif": "D3", "zone_nom": "D3", "formule": "=LET(p;B3*C3;SI(p>1500;p*0,95;p))",
    "selection": "D3"},
   {"a": "mot:remplace", "formule": "=LET(p;B3*C3;p)", "valeurs": {"D3": "1 800"},
    "note": "Le calcul final remplacé par p : on voit l'étape"},
   {"a": "mot:dépasse", "note": "1 800 > 1 500 : la remise s'applique bien"},
   {"a": "mot:remet", "formule": "=LET(p;B3*C3;SI(p>1500;p*0,95;p))", "valeurs": {"D3": "1 710"}, "note": None,
    "resultat": "Vérifier une étape, puis remettre le calcul"}],
  "Voici le troisième exemple, une astuce pour vérifier une formule. Sur la ligne de P-502, on remplace le calcul "
  "final par le nom p. La cellule affiche mille huit cents, la valeur de cette étape. On voit qu'elle dépasse bien "
  "mille cinq cents, donc la remise doit s'appliquer. Puis on remet le calcul final, et la cellule revient à mille "
  "sept cent dix.", "Vérifier une étape", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:remet")]),
 sch("l3-erreur", 4, 6, [
   {"valeurs": L3V, "actif": "D2", "zone_nom": "D2", "formule": "=LET(p;B2*C2)"},
   {"a": "mot:valide", "alerte": {"titre": "Microsoft Excel",
                                  "texte": "Vous avez tapé trop peu d'arguments pour cette fonction."}},
   {"a": "mot:manque", "alerte": None, "note": "Il manque le calcul final"},
   {"a": "mot:ajoute", "formule": F_LET, "valeurs": {"D2": "1 300"}, "note": None,
    "resultat": "Toujours un calcul après les paires"}],
  "Attention à une erreur fréquente. On a écrit LET avec le nom p et sa valeur, puis on a fermé la parenthèse. On "
  "valide, et Excel refuse la formule, avec le message trop peu d'arguments. Il manque le calcul final, le dernier "
  "argument. On ajoute le calcul après les paires, et la formule renvoie mille trois cents.",
  "Oublier le calcul final", etiquette="ERREUR FRÉQUENTE", couleur="orange", image="john-prof-determine"),
 carton("l3-retenir", RET, "LET", [
   ("LET(nom;valeur;…;calcul) : des paires, puis le calcul", "mot:paires"),
   ("Un nom calculé une fois, réutilisé partout", "mot:réutilisé"),
   ("Remplacer le calcul final par un nom pour vérifier une étape", "mot:vérifier"),
   ("Ne jamais oublier le dernier argument", "mot:n'oublie")],
  "Ce qu'il faut retenir. LET reçoit des paires, un nom et sa valeur, puis le calcul final. Chaque nom est calculé "
  "une fois et réutilisé partout. Pour vérifier une étape, on remplace un moment le calcul final par un nom. Et on "
  "n'oublie jamais le dernier argument.", image="john-prof-pouce"),
]

# ======================================================================== leçon 4 : matrices dynamiques avancées
CP = [(c[0], c[2], p) for c, p in zip(CONTRATS, PRIMES)]      # contrat, région, prime tarifée
CPV = T([["Contrat", "Région", "Prime"]] + [[c, r, n(p)] for c, r, p in CP])
TAB_C = {"nom": "Contrats", "plage": "A1:C6"}
TOP = sorted(CP, key=lambda x: -x[2])[:3]
F_SEQ = "=SEQUENCE(5;1;2026)"
F_TOP = "=PRENDRE(TRIER(CHOISIRCOLS(Contrats;1;3);2;-1);3)"
JAN, FEVR = [("P-501", 1430), ("P-502", 1350)], [("P-506", 1100), ("P-507", 1250)]
l4 = [
 carton("l4-definition", DEF, "Des formules qui renvoient des tableaux entiers", [
   ("SEQUENCE(lignes;colonnes;début;pas) : une suite de nombres", "mot:suite"),
   ("CHOISIRCOLS(tableau;n°1;n°2…) : garde certaines colonnes", "mot:garde"),
   ("PRENDRE(tableau;n) : les n premières lignes", "mot:premières"),
   ("ASSEMB.V(tableau1;tableau2) : empile des tableaux", "mot:empile")],
  "Voici d'abord la définition. Ces fonctions renvoient un tableau entier, qui se déverse sur plusieurs cellules, "
  "comme FILTRE et TRIER au Niveau 4. SEQUENCE crée une suite de nombres, avec un nombre de lignes, de colonnes, un "
  "début et un pas. CHOISIRCOLS garde seulement certaines colonnes d'un tableau. PRENDRE garde les premières lignes. "
  "Et ASSEMB.V empile plusieurs tableaux les uns sous les autres.", image="john-prof-montre"),
 carton("l4-intuition", CLAIR, "Des briques qui s'emboîtent", [
   ("Chaque fonction reçoit un tableau et en renvoie un autre", "mot:renvoie"),
   ("On les emboîte, de l'intérieur vers l'extérieur", "mot:l'intérieur")],
  "En clair, ces fonctions sont des briques. Chacune reçoit un tableau et en renvoie un autre. On les emboîte, et on "
  "lit la formule de l'intérieur vers l'extérieur.", image="john-prof-livre"),
 sch("l4-exemple-1", 2, 6, [
   {"valeurs": T([["Année", "Prime prévue"]]), "actif": "A2", "zone_nom": "A2", "formule": ""},
   {"a": "mot:écrit", "formule": F_SEQ, "hl": "formule", "taper": True},
   {"a": "mot:déverse", "hl": None, "taper": False, "selection": "A2:A6",
    "valeurs": {f"A{i}": str(2026 + i - 2) for i in range(2, 7)}, "note": "5 lignes, 1 colonne, début 2026, pas de 1"},
   {"a": "mot:pas", "note": "SEQUENCE(5;1;2026;5) : 2026, 2031, 2036…", "resultat": "Cinq années en une formule"}],
  f"Voici un premier exemple. On prépare un tableau de prévisions sur cinq ans. En A2, on écrit {F_SEQ}. Cinq lignes, "
  f"une colonne, en commençant à deux mille vingt-six. Excel déverse les années de deux mille vingt-six à deux mille "
  f"trente, de A2 à A6. Un quatrième argument donnerait le pas, par exemple cinq, pour avancer de cinq ans en cinq ans.",
  "Une suite d'années avec SEQUENCE", etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:pas")], larg=260),
 sch("l4-exemple-2", 6, 6, [
   {"valeurs": dict(CPV, E1="Contrat", F1="Prime"), "tableau": TAB_C, "actif": "E2", "zone_nom": "E2", "formule": ""},
   {"a": "mot:écrit", "formule": F_TOP, "hl": "formule", "taper": True},
   {"a": "mot:choisircols#2", "hl": None, "taper": False, "note": "CHOISIRCOLS : colonnes 1 et 3, Contrat et Prime",
    "selection": "A2:A6"},
   {"a": "mot:trier#2", "note": "TRIER : colonne 2, ordre -1, décroissant", "selection": "C2:C6"},
   {"a": "mot:prendre#2", "selection": "E2:F4", "note": "PRENDRE : les 3 premières lignes",
    "valeurs": dict(T([[c, n(p)] for c, _, p in TOP], r0=2, c0=4))},
   {"a": "mot:podium", "resultat": "Les trois plus grosses primes"}],
  f"Passons au deuxième exemple. On veut les trois plus grosses primes. En E2, on écrit {F_TOP}. On lit de "
  f"l'intérieur. CHOISIRCOLS garde les colonnes un et trois, le contrat et la prime. TRIER classe ce tableau selon sa "
  f"deuxième colonne, avec moins un pour l'ordre décroissant. Enfin, PRENDRE garde les trois premières lignes. Le "
  f"podium s'affiche, P-501, P-502 et P-504.",
  "Le podium des primes", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:podium")], larg=150),
 sch("l4-exemple-3", 5, 7, [
   {"valeurs": dict(T([["Janvier", "Prime"]] + [[c, n(p)] for c, p in JAN]),
                    **T([["Février", "Prime"]] + [[c, n(p)] for c, p in FEVR], r0=5), D1="Contrat", E1="Prime"),
    "actif": "D2", "zone_nom": "D2", "formule": ""},
   {"a": "mot:écrit", "formule": "=ASSEMB.V(Janvier;Février)", "hl": "formule", "taper": True,
    "note": "Janvier : A2:B3 · Février : A6:B7, deux tableaux structurés"},
   {"a": "mot:dessous", "hl": None, "taper": False, "selection": "D2:E5",
    "valeurs": T([[c, n(p)] for c, p in JAN + FEVR], r0=2, c0=3), "note": None},
   {"a": "mot:ligne", "resultat": "Un seul tableau, à jour avec les deux mois"}],
  "Voici le troisième exemple. Les contrats de janvier et ceux de février sont dans deux tableaux structurés. En D2, "
  "on écrit =ASSEMB.V(Janvier;Février). Excel place les lignes de février juste en dessous de celles de janvier, et "
  "on obtient quatre contrats dans un seul tableau. Si on ajoute une ligne à l'un des deux tableaux, elle apparaît "
  "aussi dans le résultat.", "Empiler deux mois", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:ligne")],
  larg=200),
 sch("l4-erreur", 2, 6, [
   {"valeurs": T([["Année", "Prime prévue"], [None], [None], ["à vérifier"]]), "actif": "A2", "zone_nom": "A2",
    "formule": F_SEQ},
   {"a": "mot:propagation", "valeurs": {"A2": "#PROPAGATION!"}, "faux": True, "selection": "A2:A6",
    "note": "A4 n'est pas vide : le résultat ne peut pas se déverser"},
   {"a": "mot:vide", "faux": False, "valeurs": {"A4": None}, "note": "On vide A4"},
   {"a": "mot:déverse", "valeurs": {"A2": "2026", "A3": "2027", "A4": "2028", "A5": "2029", "A6": "2030"},
    "note": None, "resultat": "La zone de déversement doit être libre"}],
  "Attention à une erreur fréquente. La cellule A4 contient une note, à vérifier. On écrit la même formule SEQUENCE "
  "en A2, et Excel affiche #PROPAGATION!. Le résultat a besoin des cellules A2 à A6, mais A4 n'est pas vide. On vide "
  "A4, et Excel déverse aussitôt les cinq années.", "Une cellule qui bloque le déversement",
  etiquette="ERREUR FRÉQUENTE", couleur="orange", image="john-prof-determine", larg=260),
 carton("l4-retenir", RET, "Matrices dynamiques avancées", [
   ("SEQUENCE : une suite de nombres", "mot:suite"),
   ("CHOISIRCOLS et PRENDRE : des colonnes, puis des lignes", "mot:colonnes"),
   ("ASSEMB.V : empiler des tableaux", "mot:empile"),
   ("Laisser libre la zone de déversement", "mot:libre")],
  "Ce qu'il faut retenir. SEQUENCE crée une suite de nombres. CHOISIRCOLS garde des colonnes, et PRENDRE garde les "
  "premières lignes. ASSEMB.V empile des tableaux. On lit les formules emboîtées de l'intérieur, et on laisse libre "
  "la zone de déversement.", image="john-prof-pouce"),
]

# ======================================================================== leçon 5 : SOMMEPROD
PRODS = [("Auto", 120, 1000), ("Santé", 80, 1400), ("Habitation", 50, 900)]
TOT5 = sum(a * b for _, a, b in PRODS)
CPD = T([["Contrat", "Région", "Prime", "Produit"]] + [[c[0], c[2], n(p), c[3]] for c, p in zip(CONTRATS, PRIMES)])
NORD = sum(p for c, p in zip(CONTRATS, PRIMES) if c[2] == "Nord")
SUDAUTO = sum(p for c, p in zip(CONTRATS, PRIMES) if c[2] == "Sud" and c[3] == "Auto")
F_P1 = "=SOMMEPROD(B2:B4;C2:C4)"
F_P2 = '=SOMMEPROD((B2:B6="Nord")*C2:C6)'
F_P3 = '=SOMMEPROD((B2:B6="Sud")*(D2:D6="Auto")*C2:C6)'
l5 = [
 carton("l5-definition", DEF, "SOMMEPROD multiplie terme à terme, puis additionne", [
   ("SOMMEPROD(matrice1;matrice2;…) : Σ des produits ligne par ligne", "mot:ligne"),
   ("Les matrices ont toutes la même taille", "mot:taille"),
   ("Un test comme (B2:B6=\"Nord\") donne 1 ou 0", "mot:test"),
   ("Multiplier des tests : toutes les conditions à la fois", "mot:conditions")],
  "Voici d'abord la définition. SOMMEPROD reçoit plusieurs plages de même taille. Elle multiplie les valeurs ligne "
  "par ligne, puis additionne tous les produits. Un test sur une plage, par exemple les régions égales à Nord, donne "
  "vrai ou faux pour chaque ligne, que le calcul traite comme un ou zéro. En multipliant des tests, on applique "
  "plusieurs conditions à la fois.", image="john-prof-montre"),
 carton("l5-intuition", CLAIR, "Le ticket de caisse", [
   ("Quantité × prix sur chaque ligne, puis le total", "mot:total"),
   ("Un test à 0 efface la ligne du total", "mot:efface")],
  "En clair, SOMMEPROD fait un ticket de caisse. Sur chaque ligne, la quantité fois le prix, puis le total en bas. Et "
  "un test qui vaut zéro efface simplement la ligne du total.", image="john-prof-livre"),
 sch("l5-exemple-1", 3, 5, [
   {"valeurs": T([["Produit", "Nombre", "Prime moyenne"]] + [[p, str(a), n(b)] for p, a, b in PRODS] + [["Total"]]),
    "actif": "C5", "zone_nom": "C5", "formule": ""},
   {"a": "mot:écrit", "formule": F_P1, "hl": "formule", "taper": True},
   {"a": "mot:multiplie", "hl": None, "taper": False, "selection": "B2:C4",
    "note": "120 × 1 000 = 120 000 · 80 × 1 400 = 112 000 · 50 × 900 = 45 000"},
   {"a": "mot:additionne", "selection": "C5", "valeurs": {"C5": n(TOT5)}, "note": "120 000 + 112 000 + 45 000",
    "resultat": f"{n(TOT5)} € de primes au total"}],
  f"Voici un premier exemple. Pour chaque produit, on connaît le nombre de contrats et la prime moyenne. En C5, on "
  f"écrit {F_P1}. Excel multiplie ligne par ligne. Cent vingt fois mille, quatre-vingts fois mille quatre cents, et "
  f"cinquante fois neuf cents. Puis il additionne, cent vingt mille plus cent douze mille plus quarante-cinq mille, "
  f"soit deux cent soixante-dix-sept mille euros de primes.", "Un total sans colonne intermédiaire",
  etiquette="EXEMPLE 1", poses=[("john-prof-pouce", "mot:additionne")], larg=250),
 sch("l5-exemple-2", 4, 7, [
   {"valeurs": dict(CPD, A7="Nord"), "actif": "C7", "zone_nom": "C7", "formule": ""},
   {"a": "mot:écrit", "formule": F_P2, "hl": "formule", "taper": True},
   {"a": "mot:teste", "hl": None, "taper": False, "selection": "B2:B6",
    "remplissages": {"B2": "vert", "B3": "rouge", "B4": "rouge", "B5": "vert", "B6": "rouge"}, "note": "1, 0, 0, 1, 0"},
   {"a": "mot:multiplie", "selection": "C2:C6", "note": "1 430 + 0 + 0 + 1 320 + 0"},
   {"a": "mot:deux", "selection": "C7", "remplissages": {}, "valeurs": {"C7": n(NORD)}, "note": None,
    "resultat": f"Primes du Nord : {n(NORD)} €"}],
  f"Passons au deuxième exemple. On veut le total des primes du Nord. En C7, on écrit {F_P2}. Excel teste chaque "
  f"région, et obtient un, zéro, zéro, un, zéro. Il multiplie ces chiffres par les primes, et il ne reste que mille "
  f"quatre cent trente et mille trois cent vingt. Le total du Nord vaut deux mille sept cent cinquante euros.",
  "Un total avec une condition", etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:deux")]),
 sch("l5-exemple-3", 4, 7, [
   {"valeurs": dict(CPD, A7="Sud et Auto"), "actif": "C7", "zone_nom": "C7", "formule": ""},
   {"a": "mot:écrit", "formule": F_P3, "hl": "formule", "taper": True},
   {"a": "mot:produit", "hl": None, "taper": False, "selection": "B2:D6", "note": "Sud : 0, 1, 0, 0, 1 · Auto : 1, 0, 0, 0, 1"},
   {"a": "mot:seul", "note": "Les deux tests valent 1 seulement pour P-505", "selection": "A6:D6"},
   {"a": "mot:neuf", "selection": "C7", "valeurs": {"C7": n(SUDAUTO)}, "note": None,
    "resultat": f"Sud et Auto : {n(SUDAUTO)} €"}],
  f"Voici le troisième exemple, avec deux conditions. On veut les primes Auto du Sud. En C7, on écrit {F_P3}. Le "
  f"premier test vaut un pour les contrats du Sud, et le second pour les contrats Auto. Leur produit vaut un "
  f"seulement quand les deux sont vrais, ici pour le seul contrat P-505. Le total vaut neuf cents euros.",
  "Deux conditions à la fois", etiquette="EXEMPLE 3", poses=[("john-prof-pouce", "mot:neuf")]),
 sch("l5-erreur", 3, 6, [
   {"valeurs": T([["Produit", "Nombre", "Prime moyenne"]] + [[p, str(a), n(b)] for p, a, b in PRODS] + [["Total"]]),
    "actif": "C5", "zone_nom": "C5", "formule": "=SOMMEPROD(B2:B4;C2:C5)"},
   {"a": "mot:valeur", "valeurs": {"C5": "#VALEUR!"}, "faux": True, "note": "B2:B4 : 3 lignes · C2:C5 : 4 lignes"},
   {"a": "mot:même", "faux": False, "formule": F_P1, "valeurs": {"C5": n(TOT5)}, "note": "Deux plages de 3 lignes",
    "resultat": "Des plages de même taille"}],
  "Attention à une erreur fréquente. On a écrit SOMMEPROD avec la plage B2 à B4, de trois lignes, et la plage C2 à "
  "C5, de quatre lignes. Excel ne peut pas associer les lignes, et il renvoie l'erreur #VALEUR!. Les plages doivent "
  "avoir la même taille, ici B2 à B4 et C2 à C4.", "Des plages de tailles différentes",
  etiquette="ERREUR FRÉQUENTE", couleur="orange", image="john-prof-determine", larg=250),
 carton("l5-retenir", RET, "SOMMEPROD", [
   ("Multiplier ligne par ligne, puis additionner", "mot:additionne"),
   ("(plage=valeur) : 1 ou 0, une condition", "mot:condition"),
   ("Multiplier les tests pour cumuler les conditions", "mot:cumuler"),
   ("Des plages de même taille", "mot:taille")],
  "Ce qu'il faut retenir. SOMMEPROD multiplie ligne par ligne, puis additionne. Un test sur une plage vaut un ou "
  "zéro, et sert de condition. On multiplie les tests pour cumuler les conditions. Et toutes les plages ont la même "
  "taille.", image="john-prof-pouce"),
]

# ======================================================================== leçon 6 : LAMBDA et fonctions nommées
TAXER = lambda p: round(p * 1.09)
F_TARIF = "=LAMBDA(age;base;base*SI.CONDITIONS(age<25;1,3;age<60;1;VRAI;1,2))"
BOITE_NOM = {"titre": "Nouveau nom", "champs": [["Nom", "TAXER"], ["Zone", "Classeur"],
                                                ["Fait référence à", "=LAMBDA(p;p*1,09)"]]}
l6 = [
 carton("l6-definition", DEF, "LAMBDA crée ta propre fonction", [
   ("LAMBDA(paramètre1;paramètre2;…;calcul)", "mot:paramètres"),
   ("Pour tester : =LAMBDA(p;p*1,09)(1000)", "mot:tester"),
   ("Formules > Gestionnaire de noms > Nouveau : on lui donne un nom", "mot:gestionnaire"),
   ("Ensuite : =TAXER(B2), comme une fonction d'Excel", "mot:ensuite")],
  "Voici d'abord la définition. La fonction LAMBDA crée une fonction personnalisée. Elle reçoit des noms de "
  "paramètres, puis un calcul qui les utilise. Pour la tester, on écrit les valeurs des paramètres entre parenthèses, "
  "juste après. Puis on lui donne un nom dans l'onglet Formules, avec le Gestionnaire de noms. Ensuite, on l'utilise "
  "dans tout le classeur, comme une fonction d'Excel.", image="john-prof-montre"),
 carton("l6-intuition", CLAIR, "Une recette à ton nom", [
   ("Les paramètres : les ingrédients", "mot:ingrédients"),
   ("Le calcul : la recette, écrite une seule fois", "mot:recette")],
  "En clair, une fonction LAMBDA est une recette à ton nom. Les paramètres sont les ingrédients, le calcul est la "
  "recette. On l'écrit une seule fois, et chacun peut la cuisiner avec ses propres ingrédients.",
  image="john-prof-livre"),
 sch("l6-exemple-1", 2, 4, [
   {"valeurs": T([["Prime", "Avec taxe"], ["1 000"]]), "actif": "B2", "zone_nom": "B2", "formule": ""},
   {"a": "mot:écrit", "formule": "=LAMBDA(p;p*1,09)(1000)", "hl": "formule", "taper": True},
   {"a": "mot:p#3", "hl": None, "taper": False, "note": "p reçoit 1 000"},
   {"a": "mot:mille#3", "valeurs": {"B2": n(TAXER(1000))}, "note": "1 000 × 1,09 = 1 090",
    "resultat": "La fonction marche : on peut la nommer"}],
  "Voici un premier exemple. Chez Actu-Basics Assurance, une taxe fictive de neuf pour cent s'ajoute à la prime. On "
  "écrit la fonction et on la teste tout de suite, avec =LAMBDA(p;p*1,09)(1000). Le paramètre p reçoit la valeur "
  "mille, écrite entre les dernières parenthèses. Le calcul donne mille fois un virgule zéro neuf, soit mille "
  "quatre-vingt-dix.", "Tester une fonction LAMBDA", etiquette="EXEMPLE 1",
  poses=[("john-prof-pouce", "mot:mille#3")], larg=300),
 sch("l6-exemple-2", 3, 6, [
   {"valeurs": T([["Contrat", "Base", "Avec taxe"]] + [[c[0], n(c[4])] for c in CONTRATS]), "actif": "C2", "zone_nom": "C2",
    "formule": "", "boite": BOITE_NOM},
   {"a": "mot:ok", "boite": None, "note": "La fonction TAXER existe dans tout le classeur"},
   {"a": "mot:écrit#2", "formule": "=TAXER(B2)", "hl": "formule", "taper": True},
   {"a": "mot:recopie", "hl": None, "taper": False, "selection": "C2:C6",
    "valeurs": {f"C{i}": n(TAXER(c[4])) for i, c in enumerate(CONTRATS, 2)}, "note": "1 500 × 1,09 = 1 635"},
   {"a": "mot:change", "resultat": "Une règle écrite une fois, utilisée partout"}],
  "Passons au deuxième exemple. Dans l'onglet Formules, on ouvre le Gestionnaire de noms, puis Nouveau. On donne le "
  "nom TAXER, et dans Fait référence à, on écrit la fonction LAMBDA, sans les valeurs de test. On clique sur OK. En "
  "C2, on écrit =TAXER(B2), et on recopie la formule. Pour P-502, mille cinq cents fois un virgule zéro neuf donne "
  "mille six cent trente-cinq. Si la taxe change, on modifie le nom une seule fois.", "Nommer la fonction TAXER",
  etiquette="EXEMPLE 2", poses=[("john-prof-pouce", "mot:change")]),
 sch("l6-exemple-3", 4, 6, [
   {"valeurs": T([["Contrat", "Âge", "Base", "Tarif"]] + [[c[0], str(c[1]), n(c[4])] for c in CONTRATS]),
    "actif": "D2", "zone_nom": "D2", "formule": F_TARIF, "note": "Nom TARIF, deux paramètres : age et base"},
   {"a": "mot:écrit", "formule": "=TARIF(B2;C2)", "hl": "formule", "taper": True, "note": None},
   {"a": "mot:jeune", "hl": None, "taper": False, "valeurs": {"D2": n(round(1000 * 1.3))}, "note": "22 ans : 1 000 × 1,3 = 1 300"},
   {"a": "mot:recopie", "selection": "D2:D6",
    "valeurs": {f"D{i}": n(round(c[4] * coef_age(c[1]))) for i, c in enumerate(CONTRATS, 2)},
    "note": "67 ans : 800 × 1,2 = 960", "resultat": "Une fonction à deux paramètres"}],
  f"Voici le troisième exemple, avec deux paramètres. On nomme TARIF la fonction {F_TARIF}. Elle multiplie la base "
  f"par un coefficient d'âge. En D2, on écrit =TARIF(B2;C2). P-501 a vingt-deux ans, il est jeune, et sa base de "
  f"mille euros devient mille trois cents. On recopie la formule. P-503, à soixante-sept ans, passe de huit cents à "
  f"neuf cent soixante.", "Une fonction à deux paramètres", etiquette="EXEMPLE 3",
  poses=[("john-prof-pouce", "mot:recopie")]),
 sch("l6-erreur", 2, 4, [
   {"valeurs": T([["Prime", "Avec taxe"], ["1 000"]]), "actif": "B2", "zone_nom": "B2", "formule": "=LAMBDA(p;p*1,09)"},
   {"a": "mot:calc", "valeurs": {"B2": "#CALC!"}, "faux": True, "note": "Une fonction sans valeur pour p"},
   {"a": "mot:l'appelle", "faux": False, "formule": "=LAMBDA(p;p*1,09)(A2)", "valeurs": {"B2": "1 090"},
    "note": "On lui donne une valeur, ou on la nomme", "resultat": "Une LAMBDA s'appelle ou se nomme"}],
  "Attention à une erreur fréquente. On écrit la fonction LAMBDA dans une cellule, sans valeur pour le paramètre. "
  "Excel affiche l'erreur #CALC!, car il ne sait pas quelle valeur donner à p. Une LAMBDA seule ne calcule rien. On "
  "l'appelle avec une valeur entre parenthèses, ici A2, ou on la nomme dans le Gestionnaire de noms.",
  "Une LAMBDA sans valeur", etiquette="ERREUR FRÉQUENTE", couleur="orange", image="john-prof-determine", larg=300),
 carton("l6-retenir", RET, "LAMBDA et fonctions nommées", [
   ("LAMBDA(paramètres;calcul) : ta propre fonction", "mot:propre"),
   ("La tester avec des valeurs entre parenthèses", "mot:teste"),
   ("La nommer dans le Gestionnaire de noms", "mot:nommer"),
   ("Seule dans une cellule : #CALC!", "mot:seule")],
  "Ce qu'il faut retenir. LAMBDA crée ta propre fonction, avec des paramètres puis un calcul. On la teste avec des "
  "valeurs entre parenthèses, puis on va la nommer dans le Gestionnaire de noms. Seule dans une cellule, sans valeur, "
  "elle renvoie #CALC!.", image="john-prof-pouce"),
]

if __name__ == "__main__":
    for k, (seqs, t) in enumerate([(l1, "leçon 1 : SI.CONDITIONS et SI.MULTIPLE"), (l2, "leçon 2 : SIERREUR et SI.NON.DISP"),
                                   (l3, "leçon 3 : LET"), (l4, "leçon 4 : matrices dynamiques avancées"),
                                   (l5, "leçon 5 : SOMMEPROD"), (l6, "leçon 6 : LAMBDA et fonctions nommées")], 1):
        ecrire(f"lecon-{k}", f"actu-basics-n8-lecon-{k}-fr", seqs, commentaire=CMT.format(t=t))
    print("leçons 1 à 6 écrites")
