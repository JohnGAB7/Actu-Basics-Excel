#!/usr/bin/env python3
"""Écrit ouverture-fr.yaml (seule salutation, DEC-057 et DEC-080) et chapitres-fr.yaml (DEC-080) du Niveau 9.
Données fictives (Actu-Basics Assurance, entreprise fictive)."""
import yaml
from n9 import ENTETE, carton, sch, T

ouv = [
 {"id": "n9-00-titre", "type": "titre", "surtitre": "ACTU-BASICS EXCEL · NIVEAU 9 · COURS COMPLET",
  "titre": "Excel, simulation et calculs financiers", "soustitre": "6 leçons, 6 exercices résolus et un projet",
  "duree_min": 5, "fondu": 0},
 carton("n9-01-accueil", "BONJOUR ET BIENVENUE", "Tout le Niveau 9 d'Excel en une seule vidéo", [
   ("Six leçons, avec définitions et exemples résolus", "mot:leçons"),
   ("Six exercices, du plus simple au type examen", "mot:exercices"),
   ("Un projet, mille années de sinistres simulées", "mot:projet")],
  "Bonjour et bienvenue sur Actu-Basics ! Dans cette vidéo, tu suis tout le Niveau 9 d'Excel, la simulation et les "
  "calculs financiers. Il y a six leçons, puis six exercices entièrement corrigés, et enfin un projet, mille années "
  "de sinistres simulées pour estimer une réserve.", image="john-prof-invite", bulle="Bienvenue !", a_bulle=0.6),
 sch("n9-02-accroche", 2, 6, [
   {"valeurs": T([["Montant emprunté", "20 000"], ["Taux annuel", "6 %"], ["Durée (mois)", "48"], ["Mensualité", None]]),
    "actif": "B4", "zone_nom": "B4", "formule": ""},
   {"a": "mot:mensualité", "selection": "B4", "note": "Quelle mensualité ?"},
   {"a": "mot:emprunter", "selection": "B1", "note": "Et combien emprunter avec 400 € par mois ?"}],
  "Commençons par une question d'examen. Un emprunt de vingt mille euros, sur quarante-huit mois, à six pour cent "
  "par an. Quelle est la mensualité ? Et si l'on ne peut payer que quatre cents euros par mois, combien peut-on "
  "emprunter ? Garde ta méthode en tête. Tu sauras répondre aux deux questions dès la leçon trois.",
  "Un prêt, deux questions", etiquette="LA QUESTION D'EXAMEN", couleur="or", apres=1.2, fondu=0, larg=300),
]
ouv[1]["fondu"] = 0
d = dict(ENTETE, nom_fichier="actu-basics-n9-ouverture-fr", sequences=ouv)
d = {"langue": "fr", **{k: v for k, v in d.items() if k != "langue"}}
with open("ouverture-fr.yaml", "w", encoding="utf-8") as f:
    f.write("# Excel Niveau 9 « Simulation et calculs financiers » — ouverture (FR) : seule salutation (DEC-057, DEC-080).\n"
            "# Le clip du bureau (DEC-078) est placé avant par assembler.py. Données fictives (Actu-Basics Assurance).\n")
    f.write(yaml.dump(d, allow_unicode=True, sort_keys=False, width=120))

CH = [("VA, VC, VPM et TAUX", "La valeur temps de l'argent",
       "Commençons par le premier chapitre, les fonctions VA, VC, VPM et TAUX, pour calculer avec la valeur temps de l'argent.",
       "john-prof-invite"),
      ("VAN, TRI et amortissement", "Juger un projet, rembourser un prêt",
       "Tu sais capitaliser et actualiser. Deuxième chapitre, la VAN, le TRI et le tableau d'amortissement d'un prêt.",
       "john-prof-montre"),
      ("La valeur cible", "Une formule à l'envers",
       "Tu sais juger un projet. Troisième chapitre, la valeur cible, pour trouver la donnée qui mène au résultat voulu.",
       "john-prof-livre"),
      ("Tables de données et scénarios", "Toutes les hypothèses d'un coup d'œil",
       "Tu sais viser un résultat. Quatrième chapitre, les tables de données et les scénarios, pour comparer des hypothèses.",
       "john-prof-montre"),
      ("Le Solveur", "Optimiser sous contraintes",
       "Tu sais comparer des hypothèses. Cinquième chapitre, le Solveur, pour trouver la meilleure solution sous contraintes.",
       "john-prof-determine"),
      ("ALEA et Monte-Carlo", "Simuler le hasard",
       "Il reste une étape. Sixième chapitre, ALEA et la méthode de Monte-Carlo, pour simuler mille années de sinistres.",
       "john-prof-invite")]
chap = []
for k, (titre, detail, voix, img) in enumerate(CH, 1):
    chap.append({"id": f"ch-{k:02d}", "type": "chapitre", "numero": k, "etapes": ["1", "2", "3", "4", "5", "6", "EX"],
                 "surtitre": f"CHAPITRE {k} SUR 6", "titre": titre, "detail": detail, "voix": voix, "avant": 1.2,
                 "apres": 1.0, "fondu": 0, "bruitages": True, "son": "glisse", "son_gain": 0.6, "zoom_continu": True,
                 "perso": {"image": img}})
d = {"langue": "fr", "nom_fichier": "actu-basics-n9-chapitres-fr", "logo": ENTETE["logo"],
     "personnages": ENTETE["personnages"], "textes": {}, "sequences": chap}
with open("chapitres-fr.yaml", "w", encoding="utf-8") as f:
    f.write("# Excel Niveau 9 — cartes de chapitre (FR), placées avant chaque leçon (DEC-080 : pas de salutation).\n")
    f.write(yaml.dump(d, allow_unicode=True, sort_keys=False, width=120))
print("ouverture et chapitres écrits")
