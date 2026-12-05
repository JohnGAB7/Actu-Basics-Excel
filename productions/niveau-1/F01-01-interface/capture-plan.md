# Plan de capture écran — F01-01

Ce document est un conducteur opérationnel pour enregistrer les manipulations réelles dans Excel. Il ne remplace pas les captures : aucune image factice ne doit être présentée comme une capture Microsoft Excel.

## Environnement à préparer

- Excel Desktop sous Windows, Microsoft 365 ; enregistrer la version exacte dans le journal de production.
- Deux sessions distinctes : interface française pour la vidéo FR, interface anglaise pour la vidéo EN.
- Résolution de capture : 1920 × 1080, mise à l'échelle Windows constante, fenêtre Excel maximisée.
- Zoom de feuille : 100 % ; ruban développé ; barre de formule visible ; barre d'état visible.
- Nouveau classeur vierge, sans données personnelles, sans notifications et sans fenêtres flottantes.
- Curseur Windows visible et taille standard ; désactiver les animations système intrusives.
- Enregistrer sans narration et sans musique ; la voix off sera ajoutée au montage.

## Conducteur des prises

| ID | Durée utile | Action exacte | Résultat attendu / contrôle |
|---|---:|---|---|
| CAP-01 | 8–10 s | Ouvrir un classeur vierge et ne pas déplacer la souris pendant 2 s. | Vue d'ensemble nette ; les sept zones sont visibles. |
| CAP-02 | 10–12 s | Pointer la barre de titre, puis le ruban. Ne pas cliquer. | Le spectateur suit le regard sans changement de fenêtre. |
| CAP-03 | 12–15 s | Montrer successivement les onglets Accueil, Insertion, Formules et Données (Home, Insert, Formulas, Data en anglais). | Les noms sont lisibles ; les commandes restent dans leur contexte. |
| CAP-04 | 10–12 s | Cliquer sur B3 une seule fois. Attendre 2 s. | B3 est active ; la zone de nom affiche B3. |
| CAP-05 | 8–10 s | Zoom de montage sur la zone de nom, sans changer la sélection. | Adresse B3 clairement lisible. |
| CAP-06 | 10–12 s | Avec B3 active, saisir Bonjour (Hello en anglais), puis appuyer sur Entrée. | Le texte apparaît en B3 ; Excel peut déplacer la sélection vers B4. |
| CAP-07 | 8–10 s | Cliquer à nouveau sur B3 et maintenir la sélection. | La barre de formule affiche Bonjour (Hello). |
| CAP-08 | 10–12 s | Cliquer sur D5. Attendre 2 s. | La zone de nom affiche D5. |
| CAP-09 | 8–10 s | Montrer les onglets de feuilles puis la barre d'état. | Les deux zones du bas restent visibles et lisibles. |

Les prises peuvent être plus longues que leur durée utile pour permettre des coupes propres. Enregistrer chaque prise deux fois si le curseur masque une information.

## Correspondance des libellés

| Français | English |
|---|---|
| Barre de titre | Title bar |
| Ruban | Ribbon |
| Zone de nom | Name Box |
| Barre de formule | Formula bar |
| Grille de calcul | Worksheet grid |
| Onglets de feuilles | Sheet tabs |
| Barre d'état | Status bar |
| Accueil | Home |
| Insertion | Insert |
| Formules | Formulas |
| Données | Data |

## Nommage et livraison

- FR : `CAP-01-vue-generale-fr.mp4`, `CAP-02-barre-titre-ruban-fr.mp4`, etc.
- EN : `CAP-01-workbook-overview-en.mp4`, `CAP-02-title-bar-ribbon-en.mp4`, etc.
- Ranger les fichiers sous `assets/captures-excel/fr/` et `assets/captures-excel/en/`.
- Garder les originaux non montés ; ne pas écraser les prises précédentes. Ajouter `-take-02` en cas de nouvelle prise.
- Créer une capture fixe PNG de chaque état clé en plus des vidéos si le montage nécessite des arrêts sur image.

## Contrôle qualité avant transfert au montage

- [ ] Aucun nom de fichier personnel, compte connecté ou donnée privée visible.
- [ ] Les menus et libellés sont ceux de la langue attendue.
- [ ] La zone de nom indique bien B3 puis D5 au bon moment.
- [ ] La barre de formule affiche bien Bonjour / Hello après re-sélection de B3.
- [ ] La saisie et la validation sont visibles, sans coupe prématurée.
- [ ] Le curseur ne masque ni la zone de nom ni la barre de formule.
- [ ] Les prises FR et EN ont le même cadrage et le même zoom.
- [ ] Les fichiers s'ouvrent et leur durée est conforme au conducteur.
