# Corrigé — Niveau 1 : Fondations

Les données sont fictives. Les exercices vérifient la prise en main, la structure, les formats et les premières références.

## F01-02 — Structure

- Plage : A1:G10.
- Première cellule : A1.
- Dernière cellule : G10.
- Colonnes : 7.
- Lignes : 10.
- Cellules : 70.

## F01-03 — Saisie

La ligne Liège / Stylo contient la quantité 45. Après modification temporaire à 46 et annulation, la valeur doit revenir à 45.

## F01-04 — Formats

- Date : valeur date affichée au format choisi.
- Prix unitaire : format monétaire en euros.
- Remise : format pourcentage.
- Une valeur stockée de 0,05 affichée en 5 % n'est pas la même valeur qu'un 5 affiché en 500 %.

## F01-05 — Organisation

Le tableau doit avoir des en-têtes uniques, des colonnes lisibles et des filtres. La première ligne peut être figée. Les données doivent rester dans une plage continue sans ligne vide interne.

## F01-06 — Premier calcul : démonstration autonome

Avec B2 = 3 et C2 = 4,50, `=B2*C2` donne 13,50. Avec un taux de 10 % en F1, `=B2*C2*(1+$F$1)` donne 14,85. En recopiant la formule vers le bas, les références B2 et C2 évoluent, tandis que $F$1 reste fixe.

## Classeur d'exercices — feuille Calculs

Le classeur utilise une disposition différente de la démonstration autonome :

- C2 contient la quantité (12 pour la première observation).
- D2 contient le prix unitaire (4,90 €).
- E2 : `=C2*D2`, soit 58,80 €.
- I2 contient le taux d'ajustement fictif de 10 %.
- F2 : `=E2*(1+$I$2)`, soit 64,68 €.
- En recopiant vers le bas, C2, D2 et E2 évoluent selon la ligne ; la référence absolue $I$2 reste fixe.

Les formules sont écrites avec les noms de fonctions et opérateurs standards ; aucun nom de fonction localisé n'est nécessaire dans ces deux calculs.

## F01-07 — Livraison

Le fichier final est enregistré en .xlsx avec un nom explicite. L'aperçu d'impression ne coupe pas les colonnes et les informations confidentielles sont absentes.
