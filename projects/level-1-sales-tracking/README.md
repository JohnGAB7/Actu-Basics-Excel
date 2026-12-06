# Projet de synthèse — Niveau 1 : suivi commercial fictif

> **Statut :** brief pédagogique initial, à tester et à ajuster après expérimentation avec des apprenants.

## Version française

### Contexte

Une petite entreprise souhaite organiser un relevé de ventes de fournitures de bureau. Le jeu de données fourni contient neuf opérations fictives. Le but est de produire un classeur propre, lisible et réutilisable, sans utiliser de fonctions qui seront étudiées au Niveau 2.

### Fichiers de départ

- Données : [`ventes_fictives.csv`](../../exercises/datasets/ventes_fictives.csv)
- Leçons : [Niveau 1 — Fondations](../../courses/01-foundations/README.md)
- Classeur d'exercices : [documentation du classeur](../../exercises/workbooks/README.md)

### Travail demandé

1. Créer une copie de travail et conserver les données sources.
2. Créer une feuille `Donnees` avec les sept colonnes d'origine et les neuf observations.
3. Vérifier les en-têtes, les types de données et l'absence de lignes vides internes.
4. Convertir la plage en tableau Excel, activer les filtres et figer la ligne d'en-tête.
5. Appliquer les formats : date, euro pour le prix unitaire et pourcentage pour la remise.
6. Ajuster les largeurs de colonnes et appliquer une mise en forme sobre et cohérente.
7. Créer une feuille `Calculs` avec les colonnes : Date, Agence, Produit, Quantité, Prix unitaire, Remise, Montant brut et Montant net.
8. En G2, calculer le montant brut avec `=D2*E2`. En H2, calculer le montant net après remise avec `=G2*(1-F2)`.
9. Recopier les deux formules jusqu'à la dernière observation et vérifier que les références relatives s'adaptent à chaque ligne.
10. Créer une feuille `Lisez-moi` ou `Synthese` décrivant l'objectif, les feuilles, les unités et les hypothèses.
11. Enregistrer une copie au format `.xlsx`, puis contrôler l'aperçu avant impression.

### Résultats de contrôle

Pour vérifier les formules, comparer au moins les premières lignes :

| Ligne | Montant brut attendu | Montant net attendu |
|---:|---:|---:|
| 2 — Bruxelles / Classeur | 58,80 € | 55,86 € |
| 3 — Liège / Stylo | 54,00 € | 54,00 € |
| 4 — Namur / Cahier | 77,00 € | 69,30 € |

Les montants sont calculés à partir des quantités, prix unitaires et remises du jeu de données fictif. Les éventuels écarts d'affichage liés aux paramètres régionaux doivent être distingués des écarts de calcul.

### Livrables

- Un classeur `.xlsx` final avec au minimum les feuilles `Lisez-moi`, `Donnees` et `Calculs`.
- Une présentation lisible et une zone d'impression contrôlée.
- Une courte explication des formules utilisées et des contrôles réalisés.

### Grille d'évaluation

| Critère | Points |
|---|---:|
| Structure correcte, en-têtes et données intacts | 20 |
| Formats date, euro et pourcentage adaptés | 15 |
| Tableau, filtres, volets figés et lisibilité | 15 |
| Formules correctes et recopiées sans erreur | 25 |
| Explication des références relatives | 10 |
| Enregistrement, impression et contrôle final | 15 |
| **Total** | **100** |

**Hors périmètre volontaire :** fonctions SOMME, MOYENNE, SI, recherches, tableaux croisés dynamiques, graphiques et Power Query. Ces sujets appartiennent aux niveaux suivants.

---

## English version

### Context

A small business wants to organize a record of office-supply sales. The provided dataset contains nine fictional transactions. The goal is to create a clean, readable and reusable workbook without using functions taught in Level 2.

### Starting resources

- Dataset: [`sales_fictional.csv`](../../exercises/datasets/sales_fictional.csv)
- Lessons: [Level 1 — Foundations](../../courses/01-foundations/README.md)
- Exercise workbook: [workbook documentation](../../exercises/workbooks/README.md)

### Tasks

1. Create a working copy and preserve the source data.
2. Create a `Sales` worksheet with the original seven columns and nine records.
3. Check headers, data types and the absence of blank rows inside the data.
4. Convert the range into an Excel table, enable filters and freeze the header row.
5. Apply date, Euro currency and percentage formats.
6. Adjust column widths and use restrained, consistent formatting.
7. Create a `Calculations` worksheet with: Date, Branch, Product, Quantity, Unit price, Discount, Gross amount and Net amount.
8. In G2, calculate gross amount with `=D2*E2`. In H2, calculate net amount after discount with `=G2*(1-F2)`.
9. Copy both formulas down to the last record and check how relative references adjust.
10. Create a `Read me` or `Summary` worksheet describing the purpose, worksheets, units and assumptions.
11. Save a copy as `.xlsx` and review Print Preview.

### Check figures

| Row | Expected gross amount | Expected net amount |
|---:|---:|---:|
| 2 — Brussels / Binder | €58.80 | €55.86 |
| 3 — Liège / Pen | €54.00 | €54.00 |
| 4 — Namur / Notebook | €77.00 | €69.30 |

Amounts are calculated from the quantities, unit prices and discounts in the fictional dataset. Distinguish regional display differences from calculation errors.

### Deliverables

- A final `.xlsx` workbook with at least `Read me`, `Sales` and `Calculations` worksheets.
- Readable formatting and a checked print area.
- A short explanation of the formulas and checks performed.

### Assessment rubric

| Criterion | Points |
|---|---:|
| Correct structure, headers and preserved data | 20 |
| Appropriate date, Euro and percentage formats | 15 |
| Table, filters, frozen panes and readability | 15 |
| Correct formulas copied without errors | 25 |
| Explanation of relative references | 10 |
| Saving, printing and final checks | 15 |
| **Total** | **100** |

**Intentionally out of scope:** SUM, AVERAGE, IF, lookup functions, PivotTables, charts and Power Query. These topics belong to later levels.
