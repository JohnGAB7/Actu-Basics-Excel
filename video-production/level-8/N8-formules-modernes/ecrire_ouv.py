#!/usr/bin/env python3
"""Écrit ouverture-fr.yaml (seule salutation, DEC-057 et DEC-080) et chapitres-fr.yaml (DEC-080) du Niveau 8.
Données fictives (Actu-Basics Assurance, entreprise fictive)."""
import yaml
from n8 import ENTETE, carton, sch, T
from ecrire_fr import CONTRATS, n

ACC = T([["Contrat", "Âge", "Région", "Base", "Prime"]] + [[c[0], str(c[1]), c[2], n(c[4]), None] for c in CONTRATS])
ouv = [
 {"id": "n8-00-titre", "type": "titre", "surtitre": "ACTU-BASICS EXCEL · NIVEAU 8 · COURS COMPLET",
  "titre": "Excel, les formules modernes", "soustitre": "6 leçons, 6 exercices résolus et un projet", "duree_min": 5,
  "fondu": 0},
 carton("n8-01-accueil", "BONJOUR ET BIENVENUE", "Tout le Niveau 8 d'Excel en une seule vidéo", [
   ("Six leçons, avec définitions et exemples résolus", "mot:leçons"),
   ("Six exercices, du plus simple au type examen", "mot:exercices"),
   ("Un projet, la grille tarifaire d'un assureur en une fonction", "mot:projet")],
  "Bonjour et bienvenue sur Actu-Basics ! Dans cette vidéo, tu suis tout le Niveau 8 d'Excel, les formules modernes. "
  "Il y a six leçons, puis six exercices entièrement corrigés, et enfin un projet, la grille tarifaire d'un assureur "
  "en une seule fonction.", image="john-prof-invite", bulle="Bienvenue !", a_bulle=0.6),
 sch("n8-02-accroche", 5, 6, [
   {"valeurs": ACC, "actif": "E2", "zone_nom": "E2", "formule": ""},
   {"a": "mot:coefficient", "selection": "B2:C6", "note": "Âge : 1,3 · 1 · 1,2   Région : Nord 1,1 · Sud 0,9 · sinon 1"},
   {"a": "mot:change", "selection": "E2:E6", "note": "Une seule règle, écrite une fois, pour tout le classeur ?"}],
  "Commençons par une question d'examen. Chez Actu-Basics Assurance, entreprise fictive, la prime d'un contrat vaut "
  "la base, multipliée par un coefficient d'âge et par un coefficient régional. Comment écrire cette règle une seule "
  "fois, sans SI imbriqués, pour que tout le classeur l'utilise, et qu'il suffise de la modifier à un seul endroit "
  "quand un coefficient change ? Garde ta méthode en tête. À la fin de la vidéo, tu sauras écrire cette fonction.",
  "Cinq contrats, une règle de tarif", etiquette="LA QUESTION D'EXAMEN", couleur="or", apres=1.2, fondu=0),
]
ouv[1]["fondu"] = 0
d = dict(ENTETE, nom_fichier="actu-basics-n8-ouverture-fr", sequences=ouv)
d = {"langue": "fr", **{k: v for k, v in d.items() if k != "langue"}}
with open("ouverture-fr.yaml", "w", encoding="utf-8") as f:
    f.write("# Excel Niveau 8 « Les formules modernes » — ouverture (FR) : seule salutation de la vidéo (DEC-057, DEC-080).\n"
            "# Le clip du bureau (DEC-078) est placé avant par assembler.py. Données fictives (Actu-Basics Assurance).\n")
    f.write(yaml.dump(d, allow_unicode=True, sort_keys=False, width=120))

CH = [("SI.CONDITIONS et SI.MULTIPLE", "Choisir sans SI imbriqués",
       "Commençons par le premier chapitre, SI.CONDITIONS et SI.MULTIPLE, pour choisir parmi plusieurs cas sans SI imbriqués.",
       "john-prof-invite"),
      ("SIERREUR et SI.NON.DISP", "Maîtriser les erreurs",
       "Tu sais choisir entre plusieurs cas. Deuxième chapitre, SIERREUR et SI.NON.DISP, pour remplacer les erreurs prévues.",
       "john-prof-montre"),
      ("LET", "Nommer les étapes d'un calcul",
       "Les erreurs sont maîtrisées. Troisième chapitre, la fonction LET, pour donner un nom aux étapes d'un calcul.",
       "john-prof-livre"),
      ("Matrices dynamiques avancées", "SEQUENCE, CHOISIRCOLS, PRENDRE, ASSEMB.V",
       "Tes formules sont plus lisibles. Quatrième chapitre, les matrices dynamiques, qui renvoient des tableaux entiers.",
       "john-prof-montre"),
      ("SOMMEPROD", "Des totaux avec conditions",
       "Tu sais renvoyer des tableaux. Cinquième chapitre, SOMMEPROD, pour multiplier puis additionner, avec des conditions.",
       "john-prof-determine"),
      ("LAMBDA", "Créer ta propre fonction",
       "Il reste une étape. Sixième chapitre, LAMBDA, pour créer ta propre fonction et l'utiliser dans tout le classeur.",
       "john-prof-invite")]
chap = []
for k, (titre, detail, voix, img) in enumerate(CH, 1):
    chap.append({"id": f"ch-{k:02d}", "type": "chapitre", "numero": k, "etapes": ["1", "2", "3", "4", "5", "6", "EX"],
                 "surtitre": f"CHAPITRE {k} SUR 6", "titre": titre, "detail": detail, "voix": voix, "avant": 1.2,
                 "apres": 1.0, "fondu": 0, "bruitages": True, "son": "glisse", "son_gain": 0.6, "zoom_continu": True,
                 "perso": {"image": img}})
d = {"langue": "fr", "nom_fichier": "actu-basics-n8-chapitres-fr", "logo": ENTETE["logo"],
     "personnages": ENTETE["personnages"], "textes": {}, "sequences": chap}
with open("chapitres-fr.yaml", "w", encoding="utf-8") as f:
    f.write("# Excel Niveau 8 — cartes de chapitre (FR), placées avant chaque leçon (DEC-080 : pas de salutation).\n")
    f.write(yaml.dump(d, allow_unicode=True, sort_keys=False, width=120))
print("ouverture et chapitres écrits")
