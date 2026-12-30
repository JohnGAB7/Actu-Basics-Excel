# Fiche résumé — Excel Niveau 9 : simulation et calculs financiers

## 1. VA, VC, VPM et TAUX

**Définition.** Les fonctions financières d'Excel décrivent des flux d'argent dans le temps. On leur donne un taux par période et un nombre de périodes, toujours dans la même unité, des années avec un taux annuel, des mois avec un taux mensuel. La fonction VA donne la valeur d'aujourd'hui. La fonction VC donne la valeur à la fin, intérêts compris. La fonction VPM donne le montant constant versé à chaque période. Et Excel suit une convention de signe. L'argent qui sort de ta poche est négatif, l'argent que tu reçois est positif.

**Formules.** VC = VA × (1 + i)ⁿ · VA d'une rente = R × (1 − (1 + i)⁻ⁿ) ÷ i · VPM = VA × i ÷ (1 − (1 + i)⁻ⁿ). Exemples de la vidéo : =VC(3%;5;0;-10000) = 11 592,74 ; =VA(4%;10;-2000) = 16 221,79 ; =VPM(6%/12;48;20000) = −469,70 ; =TAUX(48;-480;20000) = 0,59 % par mois, soit 7,12 % par an.

**Erreur fréquente.** Taux annuel avec des périodes mensuelles : 1 277,95 au lieu de 469,70. Le taux et le nombre de périodes sont toujours dans la même unité.

**À retenir.** La fonction VC sert à capitaliser, et la fonction VA à actualiser. La fonction VPM donne le paiement constant, et la fonction TAUX le taux qui équilibre les flux. Le taux et le nombre de périodes sont toujours dans la même unité. Et l'argent versé est négatif, l'argent reçu positif.

## 2. VAN, TRI et tableau d'amortissement

**Définition.** La valeur actuelle nette ramène tous les flux d'un projet à aujourd'hui, puis les additionne. Dans Excel, la fonction VAN actualise le premier flux de sa liste d'une période, le deuxième de deux périodes, et ainsi de suite. L'investissement de l'année zéro, déjà aujourd'hui, s'ajoute donc à part. La fonction TRI renvoie le taux qui rend la VAN égale à zéro. Si la VAN est positive, le projet rapporte plus que le taux exigé.

**Formules.** VAN = Σ Fₜ ÷ (1 + i)ᵗ, flux de l'année 0 ajouté hors de la fonction : =VAN(8%;B3:B6)+B2 = 4 017,99. Le TRI est le taux qui annule la VAN : =TRI(B2:B6) = 11,62 %. Amortissement : intérêts = capital restant × taux, capital remboursé = annuité − intérêts (annuité 2 820,12 ; première ligne 500 / 2 320,12 / 7 679,88).

**Erreur fréquente.** Mettre l'année 0 dans la fonction VAN, =VAN(8%;B2:B6) : 3 720,36 au lieu de 4 017,99. VAN actualise dès la première valeur.

**À retenir.** Dans VAN, on met les flux de l'année un à la dernière, puis on ajoute l'investissement. Dans TRI, on met toute la plage, année zéro comprise. Dans un tableau d'amortissement, l'intérêt vaut le solde fois le taux, et le capital vaut l'annuité moins l'intérêt. Avec une VAN positive, ou un TRI au-dessus du taux exigé, on accepte le projet.

## 3. La valeur cible

**Définition.** La valeur cible se trouve dans l'onglet Données, menu Analyse de scénarios. On lui donne trois choses. La cellule à définir est celle qui contient la formule. La valeur à atteindre est le résultat voulu. La cellule à modifier est une entrée du modèle, une valeur saisie, jamais une formule. Excel essaie des valeurs, de plus en plus proches, jusqu'à obtenir le résultat voulu.

**Formules.** Données, Analyse de scénarios, Valeur cible : cellule à définir (qui contient une formule), valeur à atteindre, cellule à modifier (une valeur). Seuil de rentabilité 90 000 ; montant empruntable pour 400 € par mois : 17 032,13 ; taux : 3,71 %. Référence circulaire voulue (frais de 2 % du montant emprunté) : Fichier, Options, Formules, Activer le calcul itératif ; 20 000 → 20 400 → 20 408 → 20 408,16 = 20 000 ÷ 0,98.

**Erreur fréquente.** Mettre une formule dans la cellule à modifier : « La cellule doit contenir une valeur. »

**À retenir.** La valeur cible est dans Données, puis Analyse de scénarios. La cellule à définir contient la formule, et la cellule à modifier est une entrée saisie. La valeur cible ne modifie qu'une seule cellule. On vérifie le résultat par une formule inverse quand elle existe. Et pour une référence circulaire voulue, on active le calcul itératif.

## 4. Tables de données et scénarios

**Définition.** La table de données, dans Analyse de scénarios, calcule un résultat pour chaque valeur d'une entrée. On écrit les valeurs à tester dans une colonne, la formule du résultat en haut, à droite, et on indique la cellule d'entrée qu'Excel doit remplacer. À deux entrées, on obtient une grille, avec la formule dans le coin. Le gestionnaire de scénarios, lui, enregistre des jeux de valeurs nommés, et sa synthèse les montre côte à côte.

**Formules.** Table à une entrée : la formule en haut de la colonne de résultats, les valeurs à tester dessous, Données, Analyse de scénarios, Table de données, cellule d'entrée en colonne. Table à deux entrées : la formule dans le coin, une entrée en ligne, une en colonne. Gestionnaire de scénarios : 17 000, 8 000 et −7 000.

**Erreur fréquente.** Choisir une cellule d'entrée hors de la feuille de la table : « Référence de cellule d'entrée non valide. »

**À retenir.** Pour une table à une entrée, les valeurs vont en colonne et la formule en haut à droite. À deux entrées, la formule va dans le coin, avec une entrée en ligne et une en colonne. La cellule d'entrée est sur la même feuille que la table. Et les scénarios sont des jeux nommés, comparés par la synthèse.

## 5. Le Solveur

**Définition.** Le Solveur est un complément d'Excel, qu'on active une fois, dans Fichier, Options, Compléments. Il apparaît alors dans l'onglet Données. On lui donne un objectif, une cellule à rendre maximale, minimale, ou égale à une valeur. On lui donne les cellules variables, qui sont les leviers, et des contraintes, qui sont les règles à respecter. On choisit enfin une méthode, la méthode du simplexe quand le modèle est linéaire, et la méthode non linéaire sinon.

**Formules.** Cellule objectif, Max ou Min, cellules variables, contraintes, méthode du simplexe pour un modèle linéaire. Placement : 300 000 en actions, rendement 42 000. Mélange entier : 26 Auto et 41 Habitation, marge 6 810 (solution continue 26,43 / 40,71 = 6 835,71).

**Erreur fréquente.** Oublier la contrainte « entier » : 26,43 contrats n'existe pas.

**À retenir.** Le Solveur a un objectif, maximiser, minimiser ou atteindre une valeur. On lui donne les cellules variables, puis les contraintes, une par une. On choisit la méthode du simplexe si le modèle est linéaire, et la méthode non linéaire sinon. Et on ajoute la contrainte entier pour des quantités entières.

## 6. ALEA et Monte-Carlo

**Définition.** La fonction ALEA, sans argument, renvoie un nombre au hasard entre zéro et un, chaque valeur ayant la même chance, c'est la loi uniforme. La fonction ALEA.ENTRE.BORNES renvoie un nombre entier au hasard entre deux bornes. La fonction LOI.NORMALE.INVERSE.N reçoit une probabilité p, une moyenne et un écart type, et renvoie la valeur x telle que la probabilité d'être sous x vaut p. La fonction CENTILE.INCLURE renvoie la valeur sous laquelle tombe une part donnée des données. Et chaque appui sur F9 fait un nouveau tirage.

**Formules.** =ALEA() uniforme sur [0 ; 1[ · =ALEA.ENTRE.BORNES(1;6) · =LOI.NORMALE.INVERSE.N(ALEA();500000;80000) tirage normal. Mille années simulées : moyenne 500 415, réserve =CENTILE.INCLURE(B2:B1001;0,995) = 706 175 (théorie 706 066).

**Erreur fréquente.** Les tirages changent à chaque calcul : on fige par Copier, Collage spécial, Valeurs.

**À retenir.** La fonction ALEA tire un nombre uniforme entre zéro et un, et ALEA.ENTRE.BORNES un entier. La loi normale inverse appliquée à ALEA donne un tirage normal. On fait mille tirages, puis on calcule la moyenne et le centile voulu. Et on pense à figer le tirage avec un collage des valeurs.

## Exercices et projet

1. =VC(2%;8;0;-5000) = 5 858,30 ; =VPM(4,8%/12;36;15000) = −448,22.
2. =VAN(10%;B3:B5)+B2 = −157,78 ; TRI = 9,70 % : projet refusé (TRI sous 10 %).
3. Valeur cible : montant empruntable pour 400 € par mois sur 36 mois à 4,8 % = 13 386,35 (contrôle =VA(0,4%;36;-400)).
4. Table à une entrée sur le taux : 1 % → 5 414,28 ; 2 % → 5 858,30 ; 3 % → 6 333,85.
5. Solveur, au moins 40 % en obligations : 300 000 en actions, 200 000 en obligations, rendement 24 000.
6. =LOI.NORMALE.INVERSE.N(0,5;200;30) = 200,00 ; (0,9 ; 200 ; 30) = 238,45 ; =ALEA.ENTRE.BORNES(1;4) donne 1, 2, 3 ou 4.
Projet : mille années de sinistres =LOI.NORMALE.INVERSE.N(ALEA();500000;80000), figées par Collage spécial Valeurs ; moyenne, réserve à 99,5 % et marge de sécurité 205 760 ; puis valeur cible sur les primes pour un résultat moyen nul : 625 519.

Données fictives · Actu-Basics Assurance est une entreprise fictive. Le Solveur est un complément d'Excel à activer (Fichier, Options, Compléments).
