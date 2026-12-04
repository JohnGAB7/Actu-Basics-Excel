# Plan initial — Actu-Basics Excel

> **Statut :** plan de référence initial, évolutif.  
> **Principe :** ce document fixe la vision et les livrables envisagés ; il pourra être révisé à partir des retours pédagogiques, des contraintes techniques et des besoins des apprenants. Toute évolution importante doit être expliquée dans l'historique du projet.

## 1. Vision

Construire une formation bilingue (français/anglais) qui accompagne un débutant complet vers une utilisation autonome, rigoureuse et professionnelle de Microsoft Excel.

L'objectif n'est pas d'apprendre à reproduire mécaniquement des clics ou à mémoriser des formules. Chaque apprenant doit comprendre les concepts, savoir choisir une méthode, interpréter les résultats et contrôler la fiabilité de son travail.

Le parcours doit s'appuyer sur des situations concrètes, des données fictives, des exercices progressifs et des livrables réutilisables.

## 2. Public et promesse pédagogique

- **Public de départ :** personnes qui découvrent Excel, sans prérequis.
- **Progression visée :** utilisateurs souhaitant gagner en autonomie, puis mobiliser Excel dans un contexte professionnel.
- **Approche :** progressive, accessible, pratique, bilingue et techniquement rigoureuse.
- **Compétences transversales :** structuration des données, lisibilité, exactitude des calculs, contrôle, traçabilité, documentation et communication des résultats.

## 3. Écosystème de diffusion et rôle des supports

| Support | Rôle prévu | Livrables envisagés |
| --- | --- | --- |
| YouTube | Faire découvrir les notions et montrer leur utilisation | Vidéos explicatives, démonstrations, exercices guidés, éditions FR et EN |
| Site Actu-Basics | Structurer l'apprentissage et approfondir | Parcours par niveaux, leçons détaillées, ressources, exercices et navigation pédagogique |
| GitHub | Conserver les sources et ressources de référence | Leçons Markdown, données fictives, classeurs, corrigés, projets, documentation et historique des versions |
| Notion | Piloter le projet et partager son contexte | Décisions, état d'avancement, journal des contributions et prochaines étapes |

Les supports sont complémentaires : une vidéo introduit ou démontre, le cours approfondit, et le classeur permet de pratiquer. GitHub reste la source de vérité pour les fichiers pédagogiques et techniques.

## 4. Parcours pédagogique initial

Le parcours envisagé comprend six niveaux. Les contenus détaillés, prérequis et identifiants sont maintenus dans [ROADMAP.md](ROADMAP.md).

### Niveau 1 — Fondations

Prendre en main Excel : interface, classeur, feuilles, lignes, colonnes, cellules et plages ; saisie et modification ; types de données et formats ; organisation ; références et premiers calculs ; enregistrement, partage et impression.

**Rendu de synthèse prévu :** tableau de suivi commercial fictif, structuré, lisible, correctement formaté et prêt à être partagé.

### Niveau 2 — Formules essentielles

Comprendre les opérateurs et priorités de calcul, les fonctions fondamentales, les références, les conditions logiques et la gestion des erreurs.

**Rendu de synthèse prévu :** calcul d'indicateurs et application de règles de décision sur un jeu de données.

### Niveau 3 — Analyse de données

Structurer des tableaux, trier et filtrer, utiliser la validation des données, la mise en forme conditionnelle et les graphiques, nettoyer et contrôler les données.

**Rendu de synthèse prévu :** analyse argumentée d'un jeu de données commercial fictif.

### Niveau 4 — Fonctions avancées

Maîtriser les fonctions de recherche, les agrégations conditionnelles, le traitement du texte et des dates, ainsi que les fonctions dynamiques en tenant compte de leur compatibilité.

**Rendu de synthèse prévu :** rapprochement de tables et production d'une synthèse contrôlée.

### Niveau 5 — Automatisation et productivité

Utiliser les tableaux croisés dynamiques, Power Query, les macros et les bases du VBA ; documenter et maintenir les automatisations.

**Rendu de synthèse prévu :** automatisation d'un reporting récurrent.

### Niveau 6 — Excel en entreprise

Appliquer Excel au reporting, aux budgets, aux tableaux de bord, aux analyses commerciales et RH, à l'assurance et à l'actuariat, au contrôle et à l'audit de classeurs.

**Rendu final envisagé :** tableau de bord professionnel documenté, construit à partir de données fictives et accompagné de contrôles de cohérence.

## 5. Livrables attendus

À l'échelle du programme, les rendus prévus sont :

1. **Cours bilingues FR/EN** : leçons structurées, définitions, explications, démonstrations et exemples.
2. **Vidéos pédagogiques** : présentations de notions, démonstrations dans Excel et exercices guidés.
3. **Classeurs d'apprentissage** : fichiers de démonstration, classeurs apprenants, modèles et versions corrigées.
4. **Jeux de données** : données fictives, documentées et adaptées aux objectifs des exercices.
5. **Exercices et corrigés** : pratique guidée, travail autonome, solutions expliquées et erreurs fréquentes.
6. **Projets de synthèse** : cas concrets à la fin des niveaux, avec critères de réussite.
7. **Évaluations** : vérifications de compréhension, exercices pratiques et grilles de validation des compétences.
8. **Ressources de référence** : glossaire, guides de compatibilité, documentation et liens entre les supports.

Le contenu exact et le nombre de vidéos, exercices ou fichiers par niveau seront définis au fil de la production ; ils ne sont pas figés par ce plan initial.

## 6. Structure pédagogique type d'une leçon

Selon le sujet, une leçon doit contenir :

1. une situation concrète ou un problème à résoudre ;
2. des objectifs d'apprentissage observables ;
3. une explication progressive des concepts et mécanismes ;
4. une démonstration reproductible dans Excel ;
5. une pratique guidée ;
6. un exercice autonome ;
7. un corrigé expliqué ;
8. les erreurs fréquentes et les contrôles de fiabilité ;
9. un résumé ou une vérification de compréhension.

La structure peut être adaptée au sujet, sans sacrifier la compréhension ni la pratique.

## 7. Standards transversaux

### Bilinguisme

- Maintenir des versions françaises et anglaises cohérentes.
- Adapter naturellement la terminologie sans changer les objectifs, hypothèses ou résultats.
- Indiquer les noms localisés des fonctions lorsqu'ils sont pertinents.

### Compatibilité

- Préciser les versions et plateformes visées lorsque cela change le résultat : Microsoft 365, versions perpétuelles, Excel Desktop et Excel Web.
- Documenter les différences de fonctions disponibles, de séparateurs d'arguments et de paramètres régionaux.
- Tester les classeurs sur les environnements annoncés avant de les déclarer compatibles.

### Fiabilité et sécurité des données

- Utiliser des données fictives ou explicitement autorisées.
- Ne publier aucune donnée personnelle, confidentielle ou appartenant à un employeur.
- Vérifier les formules, références, unités, formats, résultats et liens.
- Distinguer la valeur stockée de son format d'affichage.
- Documenter les hypothèses, limites et contrôles nécessaires.

## 8. Priorité opérationnelle : terminer le Niveau 1 avant le Niveau 2

La décision de pilotage est de **finaliser et vérifier le Niveau 1 avant de lancer la production du Niveau 2**.

Ordre de travail prévu :

1. Vérifier et compléter les ressources du Niveau 1, notamment le classeur apprenant et son corrigé.
2. Relire les sept leçons FR/EN : exactitude, clarté, cohérence terminologique, accessibilité et liens.
3. Tester le classeur dans Excel Desktop et Excel Web, notamment les formules, références, dates, devises, pourcentages et paramètres régionaux.
4. Enrichir les exercices et s'assurer que les corrigés sont explicatifs et reproductibles.
5. Construire le projet de synthèse : tableau de suivi commercial fictif, propre et exploitable.
6. Définir une évaluation formative et une grille de validation des compétences.
7. Préparer les rendus de diffusion (cours sur le site et vidéos) et vérifier les liens avec les ressources GitHub.
8. Faire un bilan de fin de niveau, consigner les limites et décider des ajustements avant d'ouvrir le Niveau 2.

Le Niveau 1 ne sera considéré comme **vérifié** qu'après exécution des contrôles annoncés et revue des contenus. La présence d'un fichier dans Git ne suffit pas à démontrer qu'il fonctionne ou qu'il est prêt à être publié.

## 9. Gouvernance et évolution du plan

- Ce plan est une base de travail et peut évoluer.
- Les décisions confirmées, propositions, travaux en cours et éléments vérifiés doivent être distingués.
- Toute modification substantielle de la progression ou des livrables doit être motivée et reportée dans le journal du projet.
- Avant chaque contribution, consulter le document de pilotage Notion, la roadmap et l'état courant du dépôt.
- Préserver les contributions existantes et utiliser des branches/PR lorsque plusieurs intervenants travaillent en parallèle.
- Après une contribution significative, mettre à jour le journal de projet dans Notion avec la branche, la PR ou le commit, les fichiers touchés, les contrôles exécutés et les limites restantes.

## 10. Documents associés

- [README du dépôt](../../README.md)
- [Roadmap détaillée](ROADMAP.md)
- [Méthode de contribution](../../CONTRIBUTING.md)
- [Leçons du Niveau 1](../../courses/01-foundations/README.md)
- [Exercices et ressources](../../exercises/)

---

*Version initiale — 4 décembre 2026. À réviser à mesure que le projet progresse.*
