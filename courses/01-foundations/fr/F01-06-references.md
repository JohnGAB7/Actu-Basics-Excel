# F01-06 — Références de cellules et premier calcul

- **Durée :** 25 minutes

## 1. Une formule commence par le signe égal

Dans Excel, une formule commence par `=`. Elle peut utiliser des nombres, des opérateurs et des références à des cellules. Exemple : `=B2*C2`.

## 2. Référence relative

Une référence comme `B2` est relative. Lorsque tu recopies une formule vers le bas, Excel adapte normalement la référence à la nouvelle ligne.

Exemple : en D2, `=B2*C2`. Recopiée en D3, elle devient `=B3*C3`.

## 3. Référence absolue

Une référence comme `$F$1` est absolue : la colonne et la ligne restent fixes lors de la recopie. Elle est utile lorsqu'une formule doit toujours utiliser une hypothèse stockée dans une cellule précise, par exemple un taux de TVA.

## 4. Démonstration guidée

Dans une feuille vierge :
- B1 : Quantité ; C1 : Prix unitaire ; D1 : Total.
- B2 : 3 ; C2 : 4,50.
- D2 : saisis `=B2*C2`.

Le résultat attendu est 13,50. Change B2 de 3 à 4 : le résultat doit devenir 18,00.

## 5. Comprendre le symbole $

Le symbole $ bloque la partie qui le précède. `$F$1` bloque colonne et ligne ; `F$1` bloque seulement la ligne ; `$F1` bloque seulement la colonne. Le raccourci F4 permet souvent de faire défiler ces formes pendant l'édition d'une formule sous Windows.

## 6. Exercice guidé

En F1, saisis un taux fictif de 10 %. En D2, calcule le montant de B2*C2 augmenté du taux en F1 : `=B2*C2*(1+$F$1)`. Recopie vers le bas. Vérifie que la référence au taux reste toujours F1.

## 7. Application au classeur du Niveau 1

Dans la feuille `Calculs` du classeur d'exercices :
- C : Quantité ; D : Prix unitaire ; E : Montant brut ; F : Montant avec taux.
- I2 contient un taux d'ajustement fictif de 10 %.
- En E2, saisis `=C2*D2`, puis recopie la formule vers le bas.
- En F2, saisis `=E2*(1+$I$2)`, puis recopie vers le bas.

Ici, `C2`, `D2` et `E2` sont des références relatives ; `$I$2` est une référence absolue. La disposition du classeur est différente de la démonstration autonome ci-dessus : ne transpose pas les adresses de cellules sans regarder les en-têtes.

## 8. Limite de cette leçon

Cette leçon introduit la logique des références. Les fonctions, les conditions, les erreurs de formule et les calculs plus complexes seront étudiés au Niveau 2.

## 9. En bref

Une formule commence par `=`. Les références relatives s'adaptent lors de la recopie ; les références absolues comme `$I$2` restent fixes. Utilise des références de cellules pour rendre les hypothèses faciles à modifier.
