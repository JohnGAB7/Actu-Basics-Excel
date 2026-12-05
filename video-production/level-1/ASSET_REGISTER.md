# Registre des médias à produire — Niveau 1

Ce registre est le manifeste des prises sources à enregistrer avant le montage. Chaque prise existe en deux versions localisées : suffixe `-fr` avec Excel FR et suffixe `-en` avec Excel EN. Les durées sont des repères ; enregistrer quelques secondes de marge avant et après l'action.

## Captures de référence fournies et validées par John
- Capture Excel Desktop FR : 1914×1135, classeur vierge, cellule A1 sélectionnée. À utiliser comme plan général de l'édition française de F01-01.
- Capture Excel Desktop EN : 1910×1136, classeur vierge, cellule A1 sélectionnée. À utiliser comme plan général de l'édition anglaise de F01-01.
- Elles montrent les interfaces réellement localisées et les principales zones d'Excel. Ne pas les confondre avec les prises vidéo des interactions (B3, saisie de texte, sélection D5). Garder le français dans la version FR et l'anglais dans la version EN.
- **Les deux fichiers sont déjà présents et vérifiés** à la racine du dossier `assets/` du dépôt, sur la branche de production :
  - FR : [`assets/01-interface-fr.webp.webp`](../../assets/01-interface-fr.webp.webp) — 1914 × 1135 px.
  - EN : [`assets/01-interface-en.webp.webp`](../../assets/01-interface-en.webp.webp) — 1910 × 1136 px.
- Le double suffixe `.webp.webp` est le nom réel des fichiers actuellement dans GitHub : conserver ces noms exacts lors du montage, ou demander une normalisation explicite avant de les renommer. Ne pas chercher des copies dans un sous-dossier `video-production/level-1/assets/captures-excel/`.
- Ces images fixes servent de plan général d'ouverture de F01-01 ; les manipulations et captures animées listées ci-dessous restent à enregistrer.

| ID | Prise | Contenu / résultat à obtenir | Fichier FR / EN |
|---|---|---|---|
| F01-01 | REF-01 | Capture fixe Excel FR fournie par John, plan général | `assets/01-interface-fr.webp.webp` |
| F01-01 | REF-02 | Capture fixe Excel EN fournie par John, plan général | `assets/01-interface-en.webp.webp` |
| F01-01 | CAP-01 | Vue générale animée des sept zones, classeur vierge | `F01-01-CAP-01-fr/en.mp4` |
| F01-01 | CAP-02 | Ruban et onglets utiles ; zoom sur groupes Police/Alignement/Nombre | `F01-01-CAP-02-fr/en.mp4` |
| F01-01 | CAP-03 | Sélection B3 ; colonne B et ligne 3 visibles | `F01-01-CAP-03-fr/en.mp4` |
| F01-01 | CAP-04 | Saisie Bonjour/Hello dans B3, validation puis re-sélection | `F01-01-CAP-04-fr/en.mp4` |
| F01-01 | CAP-05 | Barre de formule montrant Bonjour/Hello pour B3 | `F01-01-CAP-05-fr/en.mp4` |
| F01-01 | CAP-06 | Onglets, barre d'état et sélection D5 | `F01-01-CAP-06-fr/en.mp4` |
| F01-02 | CAP-01 | Classeur avec plusieurs feuilles visibles | `F01-02-CAP-01-fr/en.mp4` |
| F01-02 | CAP-02 | Sélection C4 ; adresse et intersection colonne/ligne | `F01-02-CAP-02-fr/en.mp4` |
| F01-02 | CAP-03 | Mini-tableau A1:B2 : Produit/Quantité/Cahier/12 ou Product/Quantity/Notebook/12 | `F01-02-CAP-03-fr/en.mp4` |
| F01-02 | CAP-04 | Sélection A1:B2 puis ajout et renommage d'une feuille Synthèse/Summary | `F01-02-CAP-04-fr/en.mp4` |
| F01-02 | CAP-05 | Sélection A1:G10, zone de nom visible | `F01-02-CAP-05-fr/en.mp4` |
| F01-03 | CAP-01 | Tableau de ventes, en-têtes et lignes d'observations | `F01-03-CAP-01-fr/en.mp4` |
| F01-03 | CAP-02 | Saisie de texte, nombre et date ; validation Entrée puis Tab | `F01-03-CAP-02-fr/en.mp4` |
| F01-03 | CAP-03 | Modification d'une cellule et édition via barre de formule | `F01-03-CAP-03-fr/en.mp4` |
| F01-03 | CAP-04 | Ligne Liège / Stylo : 45 → 46 → Ctrl+Z → 45 | `F01-03-CAP-04-fr/en.mp4` |
| F01-04 | CAP-01 | Valeur 0,05 affichée 5 % et valeur 5 affichée 500 % | `F01-04-CAP-01-fr/en.mp4` |
| F01-04 | CAP-02 | Menus de formats General/Standard, Number/Nombre, Currency/Monétaire, Percentage/Pourcentage, Date, Text/Texte | `F01-04-CAP-02-fr/en.mp4` |
| F01-04 | CAP-03 | Appliquer Date à A, Euro à E, Pourcentage à F dans Donnees | `F01-04-CAP-03-fr/en.mp4` |
| F01-05 | CAP-01 | Sélectionner une colonne et une ligne ; masquer puis réafficher une colonne | `F01-05-CAP-01-fr/en.mp4` |
| F01-05 | CAP-02 | AutoFit par double-clic sur la limite droite de l'en-tête | `F01-05-CAP-02-fr/en.mp4` |
| F01-05 | CAP-03 | Figer la ligne supérieure et faire défiler la feuille | `F01-05-CAP-03-fr/en.mp4` |
| F01-05 | CAP-04 | Saisir 1 et 2, sélectionner les deux cellules, utiliser la poignée de recopie | `F01-05-CAP-04-fr/en.mp4` |
| F01-05 | CAP-05 | Convertir la plage en tableau via Insert/Insertion > Table/Tableau ou Ctrl+T sous Windows | `F01-05-CAP-05-fr/en.mp4` |
| F01-06 | CAP-01 | Démonstration autonome : B1:D2, 3 × 4,50/4.50 = 13,50/13.50 | `F01-06-CAP-01-fr/en.mp4` |
| F01-06 | CAP-02 | Recopier D2 vers D3 et montrer =B3*C3 | `F01-06-CAP-02-fr/en.mp4` |
| F01-06 | CAP-03 | F1=10 %, formule =B2*C2*(1+$F$1), résultat 14,85/14.85 | `F01-06-CAP-03-fr/en.mp4` |
| F01-06 | CAP-04 | Références mixtes F$1 et $F1 en exemple visuel | `F01-06-CAP-04-fr/en.mp4` |
| F01-06 | CAP-05 | Classeur Niveau 1, feuille Calculs : C2=12, D2=4,90, E2=58,80, I2=10 %, F2=64,68 | `F01-06-CAP-05-fr/en.mp4` |
| F01-07 | CAP-01 | Enregistrer sous et nommage clair, sans chemin personnel | `F01-07-CAP-01-fr/en.mp4` |
| F01-07 | CAP-02 | Vérifier feuilles, données masquées, commentaires, liens externes | `F01-07-CAP-02-fr/en.mp4` |
| F01-07 | CAP-03 | Mise en page : orientation, marges et zone d'impression | `F01-07-CAP-03-fr/en.mp4` |
| F01-07 | CAP-04 | Aperçu avant impression, pages lisibles sans colonnes coupées | `F01-07-CAP-04-fr/en.mp4` |

## Convention de nommage et dossiers

Ranger les prises dans :
- `deliverables/level-1/F01-xx/fr/sources/`
- `deliverables/level-1/F01-xx/en/sources/`

Exemple : `F01-03-CAP-04-fr-take-01.mp4`. Ne jamais écraser une prise : incrémenter `take-02`, etc. Exporter aussi des PNG des états utiles au montage.

## Préparation commune

- Créer une copie du classeur de référence pour chaque séance.
- Excel Desktop réel, interface localisée, zoom 100 %, ruban développé.
- Cadrage 16:9 ; masquer le compte et toute donnée privée.
- Curseur visible, sans masquer les cellules, menus ou commandes.
- Enregistrer sans voix ni musique ; audio ajouté en postproduction.
- Pause de 1 à 2 secondes avant et après chaque action.
- Rejouer chaque prise et confirmer le résultat avant de la déclarer exploitable.

## Ce qui n'est pas encore présent

Ce registre ne prétend pas que ces fichiers médias ont été enregistrés. Il liste les sources réelles à capturer avant que Claude puisse effectuer un montage final sans devoir inventer de manipulation.
