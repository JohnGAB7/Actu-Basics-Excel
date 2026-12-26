#!/usr/bin/env python3
"""Écrit ouverture-fr.yaml (seule salutation, DEC-057 et DEC-080) et chapitres-fr.yaml (DEC-080) du Niveau 7.
Données fictives (Actu-Basics Assurance, entreprise fictive)."""
import yaml
from n7 import ENTETE, carton, schema
from ecrire_fr import CONTRATS, P406, feuille_contrats

TOUS = CONTRATS + [P406]
ouv = [
 {"id": "n7-00-titre", "type": "titre", "surtitre": "ACTU-BASICS EXCEL · NIVEAU 7 · COURS COMPLET",
  "titre": "Excel, les macros", "soustitre": "6 leçons, 6 exercices résolus et un projet", "duree_min": 5, "fondu": 0},
 carton("n7-01-accueil", "BONJOUR ET BIENVENUE", "Tout le Niveau 7 d'Excel en une seule vidéo", [
   ("Six leçons, avec définitions et exemples résolus", "mot:leçons"),
   ("Six exercices, du plus simple au type examen", "mot:exercices"),
   ("Un projet, le rapport mensuel d'un assureur en un clic", "mot:projet")],
  "Bonjour et bienvenue sur Actu-Basics ! Dans cette vidéo, tu suis tout le Niveau 7 d'Excel, les macros. Il y a six "
  "leçons, puis six exercices entièrement corrigés, et enfin un projet, le rapport mensuel d'un assureur en un seul "
  "clic.", image="john-prof-invite", bulle="Bienvenue !", a_bulle=0.6),
 schema("n7-02-accroche", 4, 7, [
   {"valeurs": feuille_contrats(TOUS, d="Commission"), "actif": "D2", "zone_nom": "D2", "formule": ""},
   {"a": "mot:commission", "selection": "D2:D7", "note": "12 % si la prime atteint 1 500 €, sinon 10 %"},
   {"a": "mot:change", "selection": None, "note": "Et le mois prochain, avec un autre nombre de contrats ?"}],
  "Commençons par une question d'examen. Chaque mois, il faut mettre les en-têtes en forme, puis calculer la "
  "commission de chaque contrat, douze pour cent si la prime atteint mille cinq cents euros, et dix pour cent sinon. "
  "Il faut aussi donner le total des commissions. Et le mois prochain, le nombre de contrats change. Comment tout "
  "refaire en un seul clic ? Garde ta méthode en tête. À la fin de la vidéo, tu sauras écrire cette macro.",
  "Six contrats, un rapport en un clic", etiquette="LA QUESTION D'EXAMEN", couleur="or", apres=1.2, fondu=0),
]
ouv[1]["fondu"] = 0
d = dict(ENTETE, nom_fichier="actu-basics-n7-ouverture-fr", sequences=ouv)
d = {"langue": "fr", **{k: v for k, v in d.items() if k != "langue"}}
with open("ouverture-fr.yaml", "w", encoding="utf-8") as f:
    f.write("# Excel Niveau 7 « Les macros » — ouverture (FR) : seule salutation de la vidéo (DEC-057, DEC-080).\n"
            "# Le clip du bureau (DEC-078) est placé avant par assembler.py. Données fictives (Actu-Basics Assurance).\n")
    f.write(yaml.dump(d, allow_unicode=True, sort_keys=False, width=120))

CH = [("Enregistrer une macro", "Excel écrit le code pour toi",
       "Commençons par le premier chapitre, enregistrer une macro. Excel retient tes gestes et les rejoue en un clic.",
       "john-prof-invite"),
      ("Les références relatives", "Agir là où est le curseur",
       "Tu sais enregistrer une macro. Deuxième chapitre, les références relatives, pour que la macro parte de la cellule active.",
       "john-prof-montre"),
      ("Lire le code dans l'éditeur", "Une instruction par ligne",
       "La macro est enregistrée. Troisième chapitre, ouvrir l'éditeur et lire le code ligne par ligne.",
       "john-prof-livre"),
      ("Modifier le code", "Range, Cells et les variables",
       "Tu sais lire le code. Quatrième chapitre, le modifier toi-même, avec Range, Cells et les variables.",
       "john-prof-montre"),
      ("Boucles et conditions", "Traiter chaque contrat",
       "Le code est à toi. Cinquième chapitre, les boucles et les conditions, pour traiter chaque contrat.",
       "john-prof-determine"),
      ("Bouton et sécurité", "Un clic, en toute confiance",
       "La macro est complète. Sixième chapitre, la lancer avec un bouton et ouvrir les macros en toute sécurité.",
       "john-prof-invite")]
chap = []
for k, (titre, detail, voix, img) in enumerate(CH, 1):
    chap.append({"id": f"ch-{k:02d}", "type": "chapitre", "numero": k, "etapes": ["1", "2", "3", "4", "5", "6", "EX"],
                 "surtitre": f"CHAPITRE {k} SUR 6", "titre": titre, "detail": detail, "voix": voix, "avant": 1.2,
                 "apres": 1.0, "fondu": 0, "bruitages": True, "son": "glisse", "son_gain": 0.6, "zoom_continu": True,
                 "perso": {"image": img}})
d = {"langue": "fr", "nom_fichier": "actu-basics-n7-chapitres-fr", "logo": ENTETE["logo"],
     "personnages": ENTETE["personnages"], "textes": {}, "sequences": chap}
with open("chapitres-fr.yaml", "w", encoding="utf-8") as f:
    f.write("# Excel Niveau 7 — cartes de chapitre (FR), placées avant chaque leçon (DEC-080 : pas de salutation).\n")
    f.write(yaml.dump(d, allow_unicode=True, sort_keys=False, width=120))
print("ouverture et chapitres écrits")
