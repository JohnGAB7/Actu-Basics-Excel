# Actu-Basics Excel

**Apprendre Excel pour comprendre, pratiquer et travailler efficacement.**

Actu-Basics Excel est la branche pédagogique consacrée à Microsoft Excel au sein de l'écosystème Actu-Basics. Elle accompagne les apprenants du niveau débutant aux usages professionnels avancés, avec une approche bilingue français/anglais.

## Vision et plan initial

Le projet vise à construire une formation progressive, pratique et bilingue, fondée sur la compréhension des mécanismes, la qualité des données et la vérification des résultats.

Le [plan initial évolutif](docs/curriculum/PLAN_INITIAL.md) présente la vision, les supports de diffusion, les livrables attendus et les étapes de finalisation des niveaux. Il constitue une base de travail et pourra évoluer.

## Objectifs pédagogiques

- Comprendre les concepts avant de mémoriser les fonctions.
- Apprendre par des démonstrations et des exercices reproductibles.
- Travailler sur des situations inspirées de l'entreprise, avec des données fictives.
- Développer de bonnes pratiques de fiabilité, de lisibilité, de contrôle et de documentation.
- Relier les vidéos, les cours détaillés et les classeurs d'exercices.

## Parcours pédagogique

1. **Fondations** — interface, classeurs, feuilles, cellules, formats, références.
2. **Formules essentielles** — calculs, logique, références et fonctions courantes.
3. **Analyse de données** — tableaux, tris, filtres, validation, graphiques et qualité des données.
4. **Fonctions avancées** — recherches, agrégations conditionnelles, texte, dates et fonctions dynamiques.
5. **Automatisation** — tableaux croisés dynamiques, Power Query, macros et VBA.
6. **Excel en entreprise** — reporting, tableaux de bord, contrôles et cas métiers.

La [roadmap détaillée](docs/curriculum/ROADMAP.md) précise les contenus et projets envisagés. Le parcours et ses livrables restent évolutifs.

## État d'avancement (19/12/2026)

- **Niveau 1 · Fondations** : sept leçons écrites (FR/EN), quiz, fiches, classeur et vidéo longue en ligne.
- **Niveau 2 · Formules essentielles** : six leçons en vidéo (FR/EN), page `formules.html`, vidéo longue prévue le 22/12/2026.
- **Niveau 3 · Analyse de données** : six leçons en vidéo (FR/EN) en cours de rendu, page `analyse.html`.
- **Niveaux 4 à 6** : en préparation.

Les pages des niveaux 2 et suivants sont générées par `scripts/build_level_pages.py` à partir des textes des vidéos (`video-production/level-N/`) : le site et les vidéos disent la même chose. Pour intégrer une vidéo longue dès sa mise en ligne, renseigner son identifiant YouTube dans ce script puis le relancer. Les Shorts ne sont qu'un lien, dans la zone « Format court ».

## Langues et compatibilité

Le projet vise le français et l'anglais. Chaque leçon devra préciser les noms des fonctions en FR/EN, les séparateurs régionaux et les versions Excel testées (Microsoft 365, Excel 2021, Web, etc.) lorsque ces différences ont un impact.

## Supports disponibles

- **Site Actu-Basics :** [parcours Excel](https://johngab7.github.io/Actu-Basics-Excel/), [Pratiquer dans Excel](https://johngab7.github.io/Actu-Basics-Excel/pratique.html) avec le classeur du niveau 1 dans le vrai Excel, et [laboratoires interactifs](https://johngab7.github.io/Actu-Basics-Excel/laboratoires.html).
- **YouTube :** découverte des notions et démonstrations.
- **Site Actu-Basics :** cours détaillés, parcours et pratique.
- **GitHub :** leçons, données fictives, classeurs, corrigés, projets et documentation.
- **Notion :** pilotage, décisions et suivi des contributions.

## État du dépôt

Le Niveau 1 est intégré dans le dépôt, mais sa revue pédagogique complète, les tests d'exécution des classeurs et sa validation finale restent à effectuer. Un fichier présent dans le dépôt n'est pas automatiquement considéré comme testé ou publié.

## Contribution

Lire [CONTRIBUTING.md](CONTRIBUTING.md) avant de proposer une modification. Pour le contexte opérationnel partagé et le journal des contributions, consulter le document de pilotage Actu-Basics Excel dans Notion.
