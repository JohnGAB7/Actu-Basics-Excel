# F01-01 — Storyboard de production

**Titre FR :** Découvrir l'interface d'Excel  
**Title EN:** Discover the Excel interface  
**Durée cible :** 05:45  
**Format :** 16:9 — 1920 × 1080  
**Traitement :** captures réelles d'Excel + animations explicatives  
**Narration :** voix off séparée pour chaque langue

## Grammaire visuelle

Les écrans d'ouverture localisés sont disponibles dans `assets/animations/fr/a01-ouverture.svg` et `assets/animations/en/a01-opening.svg`. Ils servent de base graphique ; le mouvement de grille et les tracés seront animés au montage. Le conducteur détaillé des captures réelles se trouve dans `capture-plan.md`.

- **Capture écran :** plein cadre pour les manipulations réelles.
- **Animation :** fond clair, grille stylisée, tracés fins et repères sobres.
- **Surlignage :** cadre ou halo discret autour de la zone observée ; pas de flash ni de mouvement brusque.
- **Curseur :** visible pendant les actions, immobile pendant les explications.
- **Texte à l'écran :** mots-clés courts uniquement. La narration porte l'explication.
- **Transitions :** coupes franches ou fondus très courts ; éviter les transitions décoratives.
- **Son :** voix prioritaire, musique discrète uniquement sous l'introduction et la conclusion.

## Découpage scène par scène

| Timecode | Durée | Image et action | Traitement / texte écran | Son et montage |
|---|---:|---|---|---|
| 00:00–00:20 | 20 s | Ouverture sur une grille stylisée. Les cellules se dessinent, puis la fenêtre d'Excel réelle apparaît. | Titre FR : « Découvrir l'interface d'Excel ». EN : “Discover the Excel interface”. Sous-titre : « Niveau 1 · Fondations » / “Level 1 · Foundations”. | Signature sonore légère ; musique discrète. |
| 00:20–00:55 | 35 s | Capture réelle d'un classeur vierge. Vue globale, puis panoramique très lent des zones de l'écran. | Repères numérotés temporaires sur les sept zones. Ne pas afficher un long paragraphe. | Voix off. Chaque repère apparaît au moment où la zone est nommée. |
| 00:55–01:40 | 45 s | Zoom sur le ruban. Montrer les onglets Accueil/Home, Insertion/Insert, Formules/Formulas et Données/Data. Montrer ensuite un groupe de commandes sous Accueil/Home. | Libellés localisés selon l'édition. Mention discrète : « Les onglets peuvent varier selon la version ». | Voix off ; curseur lent, pas de clics inutiles. |
| 01:40–02:20 | 40 s | Animation d'une grille : colonnes A, B, C ; lignes 1, 2, 3. Mise en évidence de l'intersection B3. Retour à la capture Excel et sélection de B3. | « Colonne B » puis « Ligne 3 » puis « Cellule B3 ». L'animation doit respecter la logique de coordonnées. | Petit accent sonore au croisement ; pas de musique forte. |
| 02:20–02:55 | 35 s | Zoom sur la zone de nom. B3 est sélectionnée ; le champ affiche B3. | Encadré : « Zone de nom / Name Box ». Sous-texte : « Adresse de la sélection / Selected cell address ». | Voix off. Garder l'adresse lisible au moins 2 secondes. |
| 02:55–03:35 | 40 s | Zoom sur la barre de formule. Sélectionner B3, saisir Bonjour/Hello, valider, puis re-sélectionner B3 pour montrer son contenu dans la barre de formule. | « Barre de formule / Formula bar ». Afficher le texte saisi dans la langue de l'édition. | Voix off ; laisser le temps de voir la saisie et la validation. |
| 03:35–05:00 | 85 s | Démonstration complète : sélectionner B3, vérifier la zone de nom, saisir Bonjour/Hello, appuyer sur Entrée, re-sélectionner B3, lire la barre de formule. Ensuite sélectionner D5 et observer la zone de nom. | Consigne courte : « À vous : sélectionnez D5 ». Garder quelques secondes sans narration pour laisser pratiquer. | Voix off puis pause guidée. Ne pas accélérer la manipulation. |
| 05:00–05:45 | 45 s | Retour à la vue globale. Les sept zones sont rappelées successivement. Trois questions de vérification apparaissent, puis écran de fin. | Questions : rôle du ruban ? Que montre la zone de nom ? Où lire le contenu d'une cellule ? Écran final : « Leçon F01-01 — poursuivre avec la leçon et l'exercice ». | Voix off, pause de réflexion, réponses brèves, musique de sortie légère. |

## Les sept zones à montrer

| Ordre | Français | English | Point de vigilance |
|---:|---|---|---|
| 1 | Barre de titre | Title bar | Nom du classeur et commandes de fenêtre. |
| 2 | Ruban | Ribbon | Les onglets regroupent les commandes ; leur présence peut varier. |
| 3 | Zone de nom | Name Box | Affiche l'adresse de la cellule ou plage sélectionnée ; permet aussi la navigation. |
| 4 | Barre de formule | Formula bar | Affiche et permet de modifier le contenu de la cellule active. |
| 5 | Grille de calcul | Worksheet grid | Colonnes en lettres, lignes en nombres. |
| 6 | Onglets de feuilles | Sheet tabs | Permettent de passer d'une feuille à une autre. |
| 7 | Barre d'état | Status bar | Informations contextuelles, par exemple somme ou moyenne d'une sélection. |

**Important :** la cellule active est un concept illustré dans la grille ; elle ne constitue pas une huitième zone de l'interface.

## Captures à produire

### Édition française

1. `fr/01-classeur-vierge.png` — vue globale du classeur.
2. `fr/02-ruban-accueil.png` — onglet Accueil et groupes de commandes.
3. `fr/03-cellule-b3.png` — cellule B3 sélectionnée.
4. `fr/04-zone-de-nom-b3.png` — zone de nom affichant B3.
5. `fr/05-barre-formule-bonjour.png` — B3 sélectionnée et contenu visible.
6. `fr/06-cellule-d5.png` — D5 sélectionnée pour l'exercice autonome.

### English edition

1. `en/01-blank-workbook.png` — workbook overview.
2. `en/02-home-ribbon.png` — Home tab and command groups.
3. `en/03-cell-b3.png` — selected cell B3.
4. `en/04-name-box-b3.png` — Name Box displaying B3.
5. `en/05-formula-bar-hello.png` — B3 selected and content visible.
6. `en/06-cell-d5.png` — D5 selected for independent practice.

## Animations à concevoir

- **A01 — Ouverture :** grille qui se construit puis révèle une fenêtre de tableur stylisée. Aucun faux logo Microsoft.
- **A02 — Coordonnées :** montrer clairement la colonne B et la ligne 3 qui se croisent en B3.
- **A03 — Repérage des zones :** sept repères autour d'une capture réelle, ajoutés en postproduction ; ne pas recréer une fausse interface.
- **A04 — Lien cellule/contenu :** relier visuellement la cellule B3 à la zone de nom (adresse B3) et à la barre de formule (contenu Bonjour/Hello).
- **A05 — Écran de fin :** rappel de la leçon et invitation à poursuivre sur le site.

## Règles de cohérence et de contrôle

- Les captures FR et EN sont enregistrées séparément dans l'application correspondante.
- Ne pas afficher un onglet ou une commande qui n'est pas visible dans la version capturée.
- La barre de formule doit rester visible pendant la démonstration.
- Lors de la validation de la saisie, Excel peut déplacer la sélection vers B4 ; re-sélectionner explicitement B3 avant de montrer son contenu.
- Pour afficher le contenu dans la barre de formule, sélectionner B3 après avoir validé la saisie.
- La barre d'état dépend du contexte ; ne pas promettre que somme et moyenne seront toujours affichées.
- La durée est une cible de montage : ajuster les pauses et la narration au rythme réel sans accélérer les gestes.
