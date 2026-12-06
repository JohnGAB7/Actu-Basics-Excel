# Classeurs apprenants

## Niveau 1 — Fondations

Fichier de référence : `Actu-Basics-Excel-Niveau1.xlsx`.

**Statut au 4 décembre 2026 :** le classeur est maintenant présent dans le dépôt et accessible depuis la bibliothèque de ressources du site.

Le classeur contient cinq feuilles :

- **Lisez-moi** — objectif, mode d'emploi et précautions ;
- **Donnees** — neuf observations commerciales fictives ;
- **Calculs** — zone de pratique des références relatives et absolues ;
- **Exercices** — consignes sans réponses préremplies ;
- **Corrige** — solutions expliquées, à consulter après les exercices.

Le classeur utilise le format `.xlsx`, sans macro. Il peut être ouvert dans Excel Desktop et Excel Web. La compatibilité avec les versions et paramètres régionaux doit être vérifiée par l'apprenant ; les calculs et formats peuvent demander des ajustements. Les tests d'ouverture dans les applications Excel ne sont pas encore réalisés.

Pour travailler, créer une copie et ne pas modifier la version de référence. Les données sont fictives. Les plages peuvent être converties en tableaux et filtrées dans Excel pendant les exercices.

## Level 1 — English edition

English file: `Actu-Basics-Excel-Level1.xlsx` (sheets **Read me**, **Sales**, **Calculations**, **Exercises**,
**Solutions**), with its dataset `../datasets/sales_fictional.csv`. Both are generated from the French files by
`scripts/build_workbook_en.py`: same values, types and formatting, translated texts and names (Branch, Product,
Binder, Pen, Notebook…), ISO dates (yyyy-mm-dd). After any change to the French workbook or CSV, run
`python3 scripts/build_workbook_en.py`; the quality workflow fails if the English files are out of date.
