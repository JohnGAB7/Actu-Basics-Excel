# F01-04 — Types de données et formats

- **Durée :** 20 à 25 minutes

## 1. Valeur et affichage ne sont pas la même chose

Une cellule contient une valeur ou une formule. Son format détermine comment cette valeur est présentée. Par exemple, la valeur numérique 0,15 peut être affichée comme 0,15 ou comme 15 %.

Le format ne transforme pas automatiquement le contenu en une autre valeur.

## 2. Formats courants

- **Standard :** affichage choisi automatiquement par Excel.
- **Nombre :** nombres avec un nombre défini de décimales.
- **Monétaire :** montant accompagné d'un symbole monétaire.
- **Pourcentage :** valeur multipliée par 100 pour l'affichage, avec le symbole %.
- **Date :** affichage d'une valeur de date selon un motif.
- **Texte :** contenu interprété comme texte.

## 3. Exemple du pourcentage

Une remise de 5 % correspond généralement à la valeur numérique 0,05. Si tu saisis 5 puis appliques le format Pourcentage, Excel affichera 500 %. Pour obtenir 5 %, saisis 5 % directement ou saisis 0,05 puis applique le format Pourcentage.

## 4. Démonstration

Dans la feuille Donnees :
1. Sélectionne la colonne A et applique un format de date.
2. Sélectionne la colonne E et applique un format monétaire en euros.
3. Sélectionne la colonne F et applique le format Pourcentage.
4. Compare l'affichage avant et après.

## 5. Attention aux paramètres régionaux

Selon la configuration, Excel peut utiliser la virgule ou le point décimal, et des séparateurs différents dans les formules. Les noms de fonctions peuvent aussi être localisés. Le classeur doit préciser les paramètres utilisés lors de sa création.

## 6. Exercice

Explique pourquoi une valeur 0,05 affichée en 5 % n'est pas égale à une valeur 5 affichée en 500 %.

## 7. À retenir

Le format contrôle l'affichage ; la valeur stockée reste distincte. Vérifie toujours le type de donnée avant d'effectuer des calculs.

## 8. En bref

Un format de nombre permet de présenter une valeur comme un nombre, une date, un montant ou un pourcentage. 0,05 affiché en pourcentage donne 5 %. Les paramètres régionaux peuvent modifier les séparateurs et les noms de fonctions.
