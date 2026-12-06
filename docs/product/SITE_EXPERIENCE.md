# Expérience produit — Actu-Basics Excel

**Statut :** site bilingue publié dans `master` ; Niveau 1 comporte 70 questions de maîtrise (10 par leçon, seuil 8/10), sept fiches illustrées et huit captures réelles ciblées. PR #19 fusionnée par squash le 4 décembre 2026 (commit `59bf9e4af521c261c78b5d348280f5dac2dbb384`). Contrôle qualité `47437574459` et déploiement GitHub Pages `47437574385` réussis. La recette visuelle dans un navigateur et les tests Excel Desktop/Web restent à effectuer.  
**Source de vérité pédagogique :** fichiers du dépôt GitHub.  
**Orientation produit :** plateforme d'apprentissage et de pratique, et non simple vitrine.

## Vision
Le site doit devenir le point d'entrée principal de l'apprenant. Il doit présenter le parcours, organiser toutes les ressources, guider la progression et permettre de réaliser directement dans le navigateur les activités qui s'y prêtent.

L'apprenant ne devrait pas avoir à naviguer dans l'arborescence GitHub pour trouver un cours, un exercice, un jeu de données, un corrigé ou un projet. GitHub reste le référentiel technique et éditorial en arrière-plan ; le site en fournit une présentation pédagogique organisée.

## Public et appareils
- Priorité à l'utilisation sur **ordinateur**, car les compétences enseignées concernent Excel et les tâches bureautiques professionnelles.
- Support tablette souhaité pour lire les cours et réaliser les activités web adaptées.
- Smartphone : consultation simple et navigation responsive suffisantes. Ne pas investir dans la reproduction d'une expérience complète de tableur sur téléphone.
- L'expérience desktop doit être la référence pour la conception, les démonstrations et les contrôles d'interface.

## Principes UX et pédagogiques
- Une action principale claire : commencer ou reprendre le parcours.
- Organiser les contenus par niveau, module, leçon et type de ressource.
- Distinguer visuellement les contenus disponibles, en préparation et non vérifiés.
- N'ouvrir que les niveaux dont les contenus ont atteint le niveau de maturité nécessaire.
- Français et anglais disponibles sur les mêmes parcours et ressources, avec une parité éditoriale contrôlée.
- Expliquer les mécanismes, faire pratiquer, puis apprendre à vérifier les résultats.
- Éviter les liens génériques ou les téléchargements qui ne correspondent pas à un fichier effectivement présent.
- La progression de la première version est locale au navigateur ; aucune synchronisation ni aucun compte utilisateur n'est implémenté.

## Organisation cible de la bibliothèque de ressources
Chaque leçon ou module doit regrouper ses ressources associées et les présenter selon leur usage :
1. **Cours** : contenu pédagogique, objectifs, notions, exemples et résumé.
2. **Démonstrations** : vidéos ou captures pédagogiques, lorsque les liens et médias sont confirmés.
3. **Exercices** : consignes, activités interactives dans le navigateur quand c'est pertinent, et fichiers de départ.
4. **Données** : jeux de données téléchargeables, avec description, format, origine et caractère fictif/réel.
5. **Classeurs** : fichiers Excel d'exercice ou modèles, versions et consignes d'ouverture.
6. **Corrigés** : solutions expliquées, résultats de contrôle et critères d'évaluation. Les corrigés ne doivent pas être confondus avec les consignes.
7. **Projets** : cas pratiques intégrateurs, livrables attendus et grilles d'évaluation.
8. **Références** : glossaire, compatibilité des versions, différences de fonctions/localisations et documentation utile.

La bibliothèque générale du site doit proposer des filtres par niveau, langue, type de ressource et disponibilité. Chaque ressource doit avoir un titre explicite, une courte description, son niveau/leçon, sa langue, son format et son statut.

## Apprendre et travailler depuis le site
### À intégrer directement dans le site lorsque c'est pertinent
- Lecture des cours et démonstrations intégrées.
- Quiz de compréhension et questions de contrôle.
- Exercices courts interactifs (saisie de formule, choix d'une fonction, interprétation d'un résultat, repérage d'erreur).
- Correction immédiate avec explication pédagogique, pas seulement une note.
- Suivi de progression et sauvegarde des réponses dans le navigateur pour la V1/V1.1.

### À réaliser dans Excel sur ordinateur
Les manipulations complètes de classeur — feuilles, tableaux, formules dans une grille, mise en forme, impression, Power Query, macros — doivent être pratiquées dans Excel Desktop ou dans une solution compatible sur ordinateur. Le site doit fournir le classeur, les données, les instructions et les contrôles nécessaires, puis permettre de revenir au parcours.

### Édition de classeurs dans le navigateur
L'édition complète d'un fichier .xlsx directement dans le site est une possibilité à étudier, pas une fonctionnalité promise. Elle nécessitera une évaluation technique, juridique, de sécurité, de coûts et de compatibilité (notamment formules, macros, confidentialité et formats). Ne pas choisir un fournisseur ou intégrer un éditeur embarqué sans décision explicite et prototype évalué.

## Ressources du Niveau 1 actuellement référencées
- Cours : `courses/01-foundations/` — sept leçons FR/EN.
- Données : `exercises/datasets/ventes_fictives.csv`.
- Corrigé : `exercises/solutions/Niveau1-Corrige.md`.
- Documentation classeur : `exercises/workbooks/README.md`. Le classeur `exercises/workbooks/Actu-Basics-Excel-Niveau1.xlsx` est intégré au dépôt et proposé en téléchargement depuis la bibliothèque.
- Projet intégrateur : `projects/level-1-sales-tracking/README.md`.
- Plan de curriculum : `docs/curriculum/PLAN_INITIAL.md`.

## Architecture technique V1
- Site statique HTML/CSS/JavaScript sans framework ni dépendance d'exécution.
- `index.html` : structure, navigation et bibliothèque de ressources.
- `assets/site.css` : design responsive, desktop-first, composants et styles d'accessibilité de base.
- `assets/site.js` : langue, progression locale, lecteur Markdown, ouverture des ressources internes et rendu/recherche du catalogue.\n- `assets/lesson-labs.js` et `assets/lesson-labs.css` : ateliers interactifs bilingues et schémas SVG étape par étape intégrés au lecteur de chacune des sept leçons.
- `data/resources.json` : catalogue structuré des ressources avec identifiant, type, niveau, langues, statut, titre, description, format et action éventuelle.
- Le lecteur récupère les leçons et ressources par des chemins relatifs servis par le site publié ; aucune URL GitHub ne doit être exposée comme destination à l’apprenant.
- Les liens de ressources pointent vers des fichiers ou pages réellement présents dans le dépôt.
- GitHub reste la source de vérité des contenus et des versions.
- Hébergement retenu : GitHub Pages avec source de publication GitHub Actions. Le workflow `.github/workflows/pages.yml` prépare `_site` et publie uniquement les fichiers du site et les ressources pédagogiques nécessaires.

## Périmètre implémenté dans cette PR
- Page d'accueil et vue d'ensemble du parcours.
- Présentation des six niveaux ; Niveau 1 seul est ouvert.
- Sept leçons FR/EN chargées depuis les fichiers Markdown existants.
- Recherche des leçons, lecteur, barre de progression et marquage local des leçons terminées.
- Bibliothèque de ressources du Niveau 1 organisée par usage : cours, données, projet, corrigés, classeur et vidéos.
- Catalogue alimenté par `data/resources.json` : 7 leçons bilingues et 5 ressources complémentaires, avec recherche et filtre par type.
- Distinction claire entre ressources disponibles et ressources encore en préparation.
- Présentation du modèle de travail cible : lire sur le site, pratiquer dans le navigateur lorsque pertinent, travailler dans Excel sur ordinateur pour les tâches de tableur.
- Mise en page responsive, avec priorité à l'ordinateur et support tablette.

## Limites et prochaines étapes
- Les cartes de ressources constituent une première bibliothèque ; une vraie navigation catalogue avec filtres, pages de détail et métadonnées cohérentes devra être construite à mesure que le volume de contenus augmente.
- Deux laboratoires interactifs sont intégrés dans `laboratoires.html` : références relatives/absolues et mini-application de suivi des ventes. Ils fournissent un feedback immédiat, mais ne sauvegardent pas encore les réponses dans la progression.
- Pas de comptes, synchronisation multi-appareils, certificats, notation persistante ou espace administrateur.
- Le rendu Markdown intégré couvre les titres, paragraphes, listes, citations, code, liens et tableaux ; les images et médias intégrés nécessiteront encore une amélioration.
- Vidéos du Niveau 1 : chaque leçon commence par sa vidéo (FR ou EN selon la langue du site), lue depuis
  `videos/niveau-1/` avec ses sous-titres. Quand une vidéo est publiée sur YouTube, renseigner son identifiant dans
  `assets/lesson-video.js` (table `YOUTUBE`) : le site affiche alors le lecteur YouTube, et les visionnages comptent
  comme vues YouTube.
- Le classeur du Niveau 1 est proposé en téléchargement. Sa structure a été vérifiée avec une bibliothèque XLSX, mais l'ouverture dans Excel Desktop et Excel Web reste à tester.
- Pas de tests visuels navigateur, d'accessibilité ou de compatibilité complets réalisés à ce stade. Prioriser les contrôles sur ordinateur et tablette ; ne pas consacrer de chantier spécifique à une édition Excel complète sur smartphone.
- Ajouter tests automatisés, métadonnées SEO, sitemap, politique de confidentialité et revue accessibilité avant lancement.
- Évaluer séparément toute solution d'édition .xlsx dans le navigateur avant engagement.

## Direction visuelle
- Univers éditorial professionnel, calme et lumineux.
- Bleu nuit pour la navigation, vert profond pour les actions, fonds ivoire/gris clair et accent or discret.
- Typographie Manrope pour les titres et DM Sans pour les interfaces.
- Cartes sobres, hiérarchie claire, espacements généreux et animations limitées.
- L'expérience doit être confortable sur grand écran et ordinateur portable, puis adaptée à la tablette.


## Évolution — laboratoires interactifs et applications pratiques (4 décembre 2026)

Une première page de laboratoires est ajoutée dans `laboratoires.html`, accessible depuis la navigation et l'appel à l'action de la page d'accueil.

### Laboratoire 01 — Références relatives et absolues
- Simulation de feuille de calcul avec trois produits et un taux de TVA fictif.
- Saisie libre de formule et validation de la structure attendue : références relatives pour les cellules de quantité/prix et référence absolue pour la cellule du taux.
- Affichage des résultats et explication pédagogique dépliable.

### Laboratoire 02 — Mini-application de suivi des ventes
- Données fictives sur deux périodes, sélection de la période et d'une remise.
- Recalcul des chiffres d'affaires bruts et nets, et identification du produit ayant la contribution la plus élevée.
- Question de compréhension avec retour immédiat.

### Principes et limites
- Les laboratoires sont des simulations pédagogiques dans le navigateur, pas une reproduction complète d'Excel.
- Les activités sont bilingues FR/EN et conçues d'abord pour ordinateur, avec adaptation responsive.
- Les manipulations complètes de classeur restent à réaliser dans Excel Desktop à partir des fichiers du parcours.
- Les données utilisées dans ces deux activités sont fictives et codées dans l'application ; aucun service externe ni compte utilisateur n'est requis.
- Cette première version n'enregistre pas encore les réponses ou résultats dans la progression personnelle.
- Tests automatisés de navigateur, accessibilité et revue pédagogique par débutant restent à effectuer avant publication.


## Ressources consultables directement sur le site

La bibliothèque pédagogique est alimentée par `data/resources.json`. Les leçons ouvrent le lecteur intégré. Les ressources Markdown du projet de synthèse et du corrigé sont désormais chargées dans une fenêtre de lecture du site ; leurs tableaux sont rendus sous forme de tableaux HTML. Le jeu de données CSV dispose d'un aperçu tabulaire et d'un lien de téléchargement direct.

Les liens Markdown relatifs sont résolus depuis le fichier source afin que les références vers les données, cours et documentation restent correctes sur GitHub Pages. Les laboratoires interactifs restent accessibles depuis la bibliothèque et depuis leur page dédiée.

Le classeur `exercises/workbooks/Actu-Basics-Excel-Niveau1.xlsx` est présent dans le dépôt et proposé en téléchargement depuis la bibliothèque. Il contient les feuilles Lisez-moi, Donnees, Calculs, Exercices et Corrige. Le fichier a été ouvert et relu avec une bibliothèque XLSX ; les tests dans Excel Desktop et Excel Web restent à effectuer.

## Publication GitHub Pages

Le workflow publie uniquement les commits de master. Il prépare un répertoire temporaire _site contenant les pages HTML, les ressources statiques, les cours, les exercices et les projets ; le dépôt complet et les documents internes ne sont pas envoyés comme artefact public. Les leçons sont chargées depuis les chemins relatifs du site publié. Le déploiement n'est déclenché qu'après intégration dans master ou lancement manuel.


## Contrôles qualité automatisés — 4 décembre 2026

Le dépôt ajoute un contrôle continu sur les pull requests et les mises à jour de `master` :

- validation du JSON du catalogue, de l'unicité des identifiants et des métadonnées bilingues ;
- vérification de l'existence des chemins locaux référencés par les ressources et les pages HTML ;
- contrôle de la présence des sept paires de leçons FR/EN ;
- intégrité de l'archive XLSX, présence des cinq feuilles attendues et cohérence des ressources CSV ;
- vérification syntaxique JavaScript avec Node.js pour le site et les laboratoires.

Ces contrôles détectent des régressions structurelles ; ils ne remplacent pas une revue pédagogique, un test visuel en navigateur, les tests dans Excel Desktop/Web ni un audit d'accessibilité.


### Correction pédagogique — Lab 01 : position réelle de la cellule F1

La simulation de références absolues affiche désormais le taux de TVA directement dans la cellule F1 de la grille (colonne F, ligne 1), conformément à la formule demandée `=B2*C2*(1+$F$1)`. Les cellules de quantité et de prix sont identifiées dans la simulation ; les montants TTC sont calculés à partir de ces valeurs et du taux affiché. Un contrôle automatisé vérifie la présence de la cellule F1 et des trois cellules de résultat.


### Correction — accès aux laboratoires depuis la bibliothèque

L'entrée `lab-foundations` du catalogue avait le statut `available` mais aucun champ `href`. Le moteur de la bibliothèque affichait donc l'action générique « En préparation » au lieu d'un lien, même si la page existait. L'entrée pointe maintenant vers `./laboratoires.html`. Le validateur vérifie désormais que chaque ressource pratique disponible possède un lien local qui résout vers un fichier existant.


## Évolution — Excel Studio, premier tableur interactif (4 décembre 2026)

- Décision produit : intégrer Univer Sheets Core dans une page dédiée, construite avec Vite et publiée sur GitHub Pages.
- L'apprenant dispose d'une grille de cellules modifiables, d'une barre de formule native, de recalculs et des fonctions du moteur de formules Univer. Le classeur d'exemple contient les feuilles Ventes et Exercices.
- L'interface Univer est localisée en français ; l'habillage Actu-Basics propose les libellés FR/EN.
- Le bouton de sauvegarde conserve un instantané JSON du classeur dans le stockage local du navigateur. Il ne s'agit pas d'une sauvegarde cloud ni d'un export XLSX.
- La navigation latérale est regroupée en deux accès directs (Accueil et Excel Studio) et un menu Explorer déroulant.
- Licence : le cœur Univer utilisé est Apache-2.0. Aucun module commercial ni service cloud Univer n'est requis pour ce MVP. L'import/export XLSX n'est pas inclus.
- Déploiement : Vite compile la page autonome `studio.html`; GitHub Actions publie le résultat du build avec le site statique.
- Portée MVP : édition et calcul dans le navigateur, exemple guidé, feuilles multiples, sauvegarde locale. La compatibilité XLSX, collaboration, graphiques et fonctions avancées commerciales restent hors périmètre.
- Validation attendue : build npm, contrôles structurels, revue des formules, tests manuels du clavier/saisie/édition et vérification visuelle sur ordinateur et tablette. Le succès du build ne vaut pas validation navigateur.


### Mise à jour après fusion — Excel Studio publié (4 décembre 2026)

- PR [#10 — Build interactive Excel Studio MVP with Univer](https://github.com/JohnGAB7/Actu-Basics-Excel/pull/10) fusionnée par squash dans `master`.
- Commit de fusion : `252498fb9804305224470d8f9b65ddc1370c38dc`.
- Le dernier commit de la PR intégrait aussi les liens de transition depuis les laboratoires existants, la robustesse de restauration d'un instantané local et l'entrée Excel Studio dans la bibliothèque.
- Contrôle qualité sur `master` : run [47404958649](https://github.com/JohnGAB7/Actu-Basics-Excel/actions/runs/47404958649), succès. Les dépendances npm, le build Vite, le validateur de contenu/classeur et les vérifications syntaxiques JavaScript ont réussi.
- Déploiement GitHub Pages : run [47404958559](https://github.com/JohnGAB7/Actu-Basics-Excel/actions/runs/47404958559), succès. URL publiée : [Excel Studio](https://johngab7.github.io/Actu-Basics-Excel/studio.html).
- Limite : l'outil de consultation navigateur n'a pas pu ouvrir l'URL publiée dans cette intervention. Le déploiement est confirmé par GitHub Actions, mais le rendu visuel réel et les interactions ne sont pas encore validés manuellement. Il reste à tester la saisie de cellules, les formules/recalculs, la barre de formule, le changement de feuille, la sauvegarde/restauration, la réinitialisation, le clavier et l'affichage tablette.


### Note opérationnelle — relance GitHub Pages

Une relance d'un même workflow Pages après téléversement peut conserver l'artefact précédent et en ajouter un second sous le même nom `github-pages`. L'action `deploy-pages` échoue alors avec « Multiple artifacts named github-pages ». Pour obtenir un déploiement propre, déclencher un nouveau run sur un nouveau commit de `master` plutôt que relancer plusieurs fois le même run.


## Évolution — navigation multi-page et page d'accueil synthétique (4 décembre 2026)

- Décision UX : la page d'accueil est une page d'orientation courte, de niveau stratégique. Elle ne doit plus dérouler les leçons, le programme complet ni le catalogue de ressources en dessous du premier écran.
- Les accès se font par des liens vers des pages autonomes : parcours (parcours.html), fondations et leçons (fondations.html), bibliothèque (bibliotheque.html), laboratoires (laboratoires.html) et Excel Studio (studio.html).
- La progression locale et le lecteur de leçons restent sur la page Fondations ; le catalogue et ses filtres restent sur la Bibliothèque.
- La navigation latérale des laboratoires et d'Excel Studio est alignée sur cette architecture.
- Les pages partagent le même système visuel et les choix de langue FR/EN.
- Contrôle structurel ajouté : la page d'accueil ne doit pas contenir les sections détaillées et ses liens vers les pages dédiées doivent être résolus.
- Cette évolution est proposée dans une PR dédiée ; elle ne sera considérée comme publiée qu'après intégration et succès du déploiement GitHub Pages.

## Décision UX — ateliers intégrés à chaque leçon et navigation apprenant sans GitHub (4 décembre 2026)

Cette décision remplace l'organisation précédente qui présentait les laboratoires comme une page autonome.

### Principes confirmés
- Le parcours FR affiche « Mon parcours d’apprentissage » ou un libellé français équivalent ; « Learning Path » reste réservé à l'interface EN.
- Aucun lien cliquable destiné à l'apprenant ne doit l'envoyer vers le dépôt GitHub. Les contenus, briefs, corrigés et aperçus de données sont lus sur le site ; les fichiers utiles sont téléchargés depuis des chemins publiés par le site.
- GitHub reste un outil de maintenance et la source de vérité du code et des contenus, mais n'est pas une destination de navigation de l'apprenant.
- Il n'y a plus de grand onglet Laboratoires dans la navigation principale ni de carte dédiée sur l'accueil. La page historique `laboratoires.html` devient une page de transition vers les leçons.
- Chaque leçon contient son atelier pratique propre, immédiatement après l'explication : démonstration visuelle, étapes numérotées, schéma SVG avec flèches, consigne interactive et feedback explicatif.
- Les ateliers sont bilingues FR/EN et liés à l'objectif précis de la leçon. Ils ne doivent pas être un exercice générique réutilisé sans adaptation.

### Ateliers prévus pour le Niveau 1
1. Interface : identifier la zone de nom et les principales zones d'Excel.
2. Structure : lire une plage et calculer son nombre de cellules.
3. Saisie : modifier une valeur puis simuler son annulation.
4. Formats : distinguer valeur stockée et affichage en pourcentage.
5. Organisation : ajuster une colonne, figer les en-têtes et utiliser la poignée de recopie.
6. Références : construire une formule avec références relatives et absolue, puis vérifier les résultats.
7. Enregistrement : choisir le format adapté, contrôler l'aperçu d'impression et préparer le partage.

### Mise en œuvre en cours
- `assets/lesson-labs.js` : définitions FR/EN, diagrammes SVG, interactions et feedback des sept ateliers.
- `assets/lesson-labs.css` : présentation responsive des ateliers dans le lecteur de leçons.
- `assets/site.js` : injection de l'atelier correspondant après le Markdown de chaque leçon ; rechargement du contenu lors du changement de langue ; lecture des ressources internes.
- `data/resources.json` : les données, le brief et les corrigés sont désormais associés à des chemins locaux ; la ressource « laboratoires Niveau 1 » séparée est supprimée.
- `fondations.html` : le brief de synthèse ouvre le lecteur de ressource du site ; la page charge le moteur d'ateliers.
- `scripts/validate_site.py` : contrôles de présence des sept ateliers, de leur intégration, de la localisation du libellé du parcours et de l'absence d'URL GitHub dans les interfaces apprenant.
- `.github/workflows/quality.yml` : vérification syntaxique du nouveau moteur d'ateliers.

### Statut et limites
- Branche de travail : `feat/lesson-integrated-practice`.
- Les changements sont en cours de préparation et ne sont pas encore considérés comme intégrés ou publiés.
- Les contrôles statiques et syntaxiques locaux doivent être complétés par la CI GitHub.
- Les schémas SVG sont des illustrations vectorielles explicatives, pas des captures d'écran d'Excel. Ils devront être relus sur ordinateur et tablette pour confirmer leur lisibilité et leur fidélité aux gestes enseignés.
- Aucune recette visuelle réelle dans un navigateur n'est revendiquée à ce stade.


### Incident de publication GitHub Pages — 4 décembre 2026

- Le contrôle qualité post-fusion du commit `c7f7177a4d98e804ce710513bdb1e2a86a508d93` est terminé avec succès (run `47430853154`).
- Le premier déploiement `47430852999` a correctement préparé et téléversé l'artefact `github-pages`, mais l'action `deploy-pages` n'a pas retrouvé l'artefact lors de sa première tentative.
- La relance du même job a créé un second artefact du même nom dans le même workflow ; GitHub Pages a alors refusé le déploiement car deux artefacts `github-pages` étaient présents.
- Règle opérationnelle : ne pas relancer à répétition un workflow Pages qui a déjà téléversé son artefact. Après ce cas, déclencher un nouveau workflow à partir d'un nouveau commit sur `master`, afin de repartir avec un identifiant de run et un artefact uniques.
- Statut : le commit est intégré dans `master`, mais sa publication GitHub Pages reste à confirmer par un nouveau run de déploiement réussi. Ne pas annoncer la version comme publiée avant ce contrôle.


## Première version publiée — évaluations bloquantes et fiches illustrées (PR #18, 4 décembre 2026)

Cette section décrit la première version déployée dans `master`. La recette approfondie ci-dessous la remplace sur la branche de correction.

### Évaluations de maîtrise du Niveau 1
- Chaque leçon du Niveau 1 est suivie d'un questionnaire bilingue de cinq questions à choix multiples.
- Chaque bonne réponse vaut 2 points ; le résultat est noté sur 10. Le seuil de validation est fixé à 8/10 (au moins quatre bonnes réponses sur cinq).
- Une note inférieure à 8/10 ne valide pas la leçon et ne débloque pas la suivante. L'apprenant voit les corrections et explications, puis peut recommencer.
- À partir de 8/10, la leçon est validée et la suivante devient accessible. Les résultats, meilleures notes et tentatives sont conservés localement dans le navigateur ; aucune synchronisation multi-appareils ni compte n'est prévu dans cette version.
- Le bouton de validation manuelle de la leçon est désactivé : la progression dépend du questionnaire.
- Le référentiel est `data/assessments.json`; le moteur est `assets/lesson-assessment.js` et ses styles `assets/lesson-assessment.css`.

### Fiches pédagogiques illustrées
- Chaque leçon dispose d'une fiche dédiée dans `fiches/fiche-01.html` à `fiches/fiche-07.html`.
- Chaque fiche résume les notions, les étapes de manipulation, un exemple et un point de vigilance ; elle comporte un schéma explicatif et un lien vers Excel Studio.
- Les fiches intègrent une capture réelle de l'interface Excel provenant de Microsoft Support (`full-tab-display-in-excel.png`), avec attribution et lien vers la documentation Microsoft. Les schémas spécifiques sont des illustrations pédagogiques, et non des captures d'écran de manipulations réelles.
- La fiche peut être imprimée ou enregistrée en PDF depuis le navigateur. Elle existe en français et en anglais via le sélecteur de langue.
- Excel Studio reste un aperçu pédagogique interactif en ligne ; il ne reproduit pas l'interface complète de Microsoft Excel et ne remplace pas Excel pour ordinateur ou Excel pour le Web.

### Contrôles et limites
- Le validateur vérifie les sept évaluations, le bilinguisme des questions, le seuil 8/10, la présence des sept fiches, la capture Excel et les liens Excel Studio.
- Le workflow Pages copie le répertoire `fiches/` avec les ressources du site. Le déploiement GitHub Pages `47435219846` est terminé avec succès après fusion de la PR #18.
- Les scripts d'évaluation et de fiches sont contrôlés par Node.js dans le workflow qualité.
- La PR #18 est fusionnée par squash dans `master` via le commit `da02c55229dc51a621e259729cca9f2036472f80` ; le contrôle qualité `47435219872` est réussi.
- La validation syntaxique et structurelle ne remplace pas un test complet en navigateur. Le rendu de la capture Microsoft, l'impression PDF, le déroulement des tentatives, le verrouillage/déverrouillage, l'accessibilité clavier et la conservation des résultats restent à vérifier visuellement et fonctionnellement avant de considérer la recette terminée.


## Recette approfondie — captures ciblées et évaluations de maîtrise (4 décembre 2026)

### Évolution publiée dans `master` — PR #19
- Remplacement de la capture générique répétée par huit captures d'interface Excel différentes, réparties sur les sept fiches.
- Les captures sont choisies en fonction de la leçon : repérage de l'interface, structure de feuille, barre de formule, format de pourcentage, ajustement de colonnes, références relatives/absolues, enregistrement et impression.
- Chaque image possède un texte alternatif français et anglais ainsi qu'une légende avec attribution et lien vers la source. Les sources comprennent Microsoft Support et des ressources pédagogiques tierces identifiées dans les légendes.
- La fiche 7 contient deux images (Enregistrer sous et aperçu avant impression). Les fiches restent imprimables/enregistrables en PDF depuis le navigateur ; elles ne sont pas encore des fichiers PDF binaires servis directement.
- Les libellés statiques de la page Fondations (titre du niveau, retour au parcours, fil d'Ariane et attributs d'accessibilité) sont maintenant localisés lors du passage FR/EN.
- Les sept leçons françaises possèdent un résumé « En bref » en français ; les sept leçons anglaises possèdent un résumé « In brief » en anglais. Le validateur interdit désormais les titres de résumé dans la mauvaise langue.

### Évaluations de maîtrise — barème renforcé
- Le référentiel contient 70 questions bilingues : dix questions pour chacune des sept leçons.
- Chaque bonne réponse vaut un point ; score maximal 10 ; seuil de validation 8/10.
- Les questions couvrent les objectifs, les définitions, les manipulations et les erreurs fréquentes décrites dans les leçons.
- Le moteur utilise `passingScore` et `pointsPerQuestion` du JSON au lieu de dupliquer le barème dans le code.
- Le stockage local passe à `ab-excel-assessment-v2` pour que les anciennes validations obtenues avec le questionnaire de cinq questions ne contournent pas le nouveau contrôle. Le bouton de réinitialisation efface les versions v1 et v2.
- Le validateur exige dix questions par leçon, 70 questions au total, des options et explications bilingues, des identifiants uniques, huit images distinctes et un lien Excel Studio par fiche.
- Le workflow qualité exécute `scripts/test_learning.mjs` : tests de régression du score 8/10, du refus à 7/10, de la reprise, des meilleures notes/tentatives, du verrouillage de la leçon suivante, de la réinitialisation et du changement de langue des fiches.

### Vérifications en attente
- Le contrôle qualité GitHub Actions de la PR `47437442203` et le contrôle sur `master` `47437574459` sont réussis ; le workflow Pages `47437574385` a terminé le déploiement avec succès.
- Les images sont servies depuis les domaines des sources citées ; leur chargement réel sur GitHub Pages et leur présence à l'impression doivent être contrôlés dans un navigateur.
- Le verrouillage, les scores, les tentatives, le changement de langue, la persistance locale, le redémarrage du quiz et l'impression PDF doivent encore être testés de bout en bout.
- La PR #19 est fusionnée et les changements sont publiés. La consultation automatisée du site via le navigateur de recherche reste inaccessible ; aucune recette visuelle réelle n'est revendiquée. Le chargement des images externes, le rendu responsive, le clavier et l'impression PDF doivent encore être vérifiés manuellement.


### Correctif de microcopie post-déploiement — 4 décembre 2026
- Après la fusion de PR #19, une recherche dans le code livré a repéré le dernier message d'erreur qui demandait encore de répondre aux cinq questions.
- Le texte est maintenant aligné sur le questionnaire de dix questions, en français et en anglais.
- Le validateur interdit le retour accidentel de ces anciennes formulations.
- Branche corrective : `fix/assessment-validation-copy`. À fusionner et redéployer après CI.


## Fiches pédagogiques réellement localisées — 4 décembre 2026

- Décision produit confirmée : une fiche française et une fiche anglaise distinctes pour chacune des sept leçons. Le sélecteur FR/EN du site choisit le bon document ; il ne traduit pas une fiche déjà ouverte.
- Les fiches françaises utilisent un contenu statique en français et déclarent `lang="fr"`. Les fiches anglaises utilisent un contenu statique en anglais et déclarent `lang="en"`. Le bouton de bascule linguistique interne est supprimé.
- Chaque fiche ajoute un tableau de repères terminologiques FR ↔ EN adapté à la leçon. Il permet de retrouver les commandes lorsque la capture d'écran et la langue de l'installation Excel ne correspondent pas : ruban/ribbon, zone de nom/Name Box, format de cellule/Format Cells, ajuster automatiquement/AutoFit Column Width, figer les volets/Freeze Panes, Enregistrer sous/Save As, etc.
- Les liens de l'évaluation pointent vers la fiche correspondant à la langue courante : version française historique `fiches/fiche-NN.html`, version anglaise `fiches/fiche-NN-en.html`.
- Les libellés éditoriaux restants de la page d'accueil (« Learning, built on understanding », « Workbook.xlsx ») sont localisés en français/anglais. Le validateur et les tests de régression contrôlent désormais les 14 fiches, leurs cartes d'équivalences et l'absence de traduction dynamique dans ces documents.
- Les captures d'écran sont conservées et les équivalences textuelles explicites compensent les différences de langue de l'interface. Leur chargement réel doit encore être confirmé dans un navigateur.
- Statut : correctif préparé sur la branche `fix/localized-excel-study-sheets`; intégration et publication à confirmer après CI.


## Fiches Excel — visuels réellement distincts par langue (4 décembre 2026)

- Retour utilisateur : les fiches anglaises réutilisaient encore les mêmes images d'interface française ; certaines captures externes étaient sombres ou visuellement datées. Une traduction de légende ne rend pas une capture adaptée à l'apprenant anglophone.
- Décision appliquée sur la branche `fix/excel-study-sheet-language-visuals` : chaque fiche FR et EN doit charger un visuel propre à sa langue, avec les libellés, flèches et annotations dans cette langue. Les équivalences FR ↔ EN restent un complément textuel, pas un substitut à l'interface localisée.
- 16 illustrations SVG originales en thème clair ont été ajoutées sous `assets/study-sheets/` : une par langue pour les fiches 1 à 6, et deux par langue pour la fiche 7 (Enregistrer sous / Save As et Impression / Print).
- Les illustrations représentent une interface Excel Microsoft 365 schématisée, avec ruban clair, zone de nom, barre de formule, grille, onglets et commandes localisées. Elles sont explicitement présentées comme des schémas pédagogiques originaux, et non comme des captures réelles de Microsoft Excel.
- Les quatorze fiches utilisent désormais exclusivement les SVG locaux correspondant à leur langue. Les images externes précédentes, notamment celles en français dans les fiches anglaises, ne sont plus référencées.
- La fiche 7 présente ses deux schémas en pleine largeur pour préserver la lisibilité des flèches et des libellés.
- Les contrôles automatisés ont été adaptés pour vérifier les chemins locaux, les 1/2 visuels attendus par fiche, les attributs alt, la présence de flèches et les libellés propres à chaque langue.
- Limite : les visuels sont des reconstitutions pédagogiques fidèles aux concepts et aux noms de commandes, mais ne sont pas des captures certifiées de l'application installée. Les variations de version, plateforme et compte Microsoft 365 doivent être signalées lorsque pertinentes.
- Statut : branche de correction en cours ; CI, revue des SVG et intégration à confirmer avant publication.


### PR #24 fusionnée — visuels localisés en thème clair

- PR [#24 — Create language-specific light Excel interface visuals](https://github.com/JohnGAB7/Actu-Basics-Excel/pull/24) fusionnée par squash dans `master`.
- Commit de fusion : `193b141a8ca04ca267ebb3ee74f6603badf391a3`.
- CI de la PR sur le commit `eeaf514cbbaac935bb784bcc5b79717ee91c5842` : run `47444335592` — succès complet. Le build Excel Studio, le validateur de contenu/liens/classeur, les contrôles JavaScript et les tests de régression des fiches et évaluations ont tous réussi.
- Les 14 fiches utilisent désormais les 16 SVG locaux de leur langue ; aucune capture française externe n'est réutilisée dans les fiches anglaises.
- Les diagrammes sont des illustrations pédagogiques schématisées en thème clair et non des captures réelles de Microsoft Excel. Les légendes le précisent.
- Les libellés, flèches et descriptions alternatives sont localisés. Les deux diagrammes de la fiche 7 sont empilés et leur taille n'est plus réduite dans la version imprimée.
- Déploiement GitHub Pages sur le commit de fusion : à confirmer ; le workflow de publication n'était pas encore visible au dernier contrôle.
- Recette visuelle réelle dans un navigateur et capture éventuelle de l'interface Excel Desktop dans les deux langues : toujours à effectuer.


## Décision validée — pratiquer dans Excel réel, sans cloner Excel (6 décembre 2026)

La direction produit est désormais confirmée : Actu-Basics enseigne Excel et guide la pratique, mais ne cherche pas à reconstruire un tableur complet dans le navigateur.

### Architecture cible
- **Site Actu-Basics** : parcours, leçons bilingues, explications, évaluations et progression.
- **Mini-laboratoires intégrés** : activités courtes, contextualisées à chaque leçon, avec une consigne, une réponse à vérifier et un feedback explicatif. Ils servent à vérifier la compréhension ; ils ne prétendent pas reproduire une manipulation réelle dans Excel.
- **Classeur XLSX** : pratique complète dans Microsoft Excel Desktop ou Excel pour le Web.
- **Vidéos** : démonstrations visuelles associées aux leçons dès que leurs URL sont confirmées.

### Première étape de transition — guide du classeur Niveau 1
- Nouvelle page bilingue : `pratique.html` et `pratique-en.html`.
- Téléchargement direct du classeur `exercises/workbooks/Actu-Basics-Excel-Niveau1.xlsx`.
- Instructions distinctes pour Excel Desktop et Excel pour le Web : téléchargement, chargement dans OneDrive, ouverture depuis OneDrive et création d'une copie de travail.
- Le guide précise que le site ne synchronise pas les modifications et qu'un classeur intégré dans une page web n'est pas un éditeur Excel complet. Aucun fichier n'est hébergé dans un compte OneDrive Actu-Basics et aucun partage public n'est présumé.
- La bibliothèque propose un lien vers ce guide ; chaque leçon ajoute un accès direct au XLSX et au mode d'emploi.
- La page d'accueil met désormais en avant « Pratiquer dans Excel » plutôt que le Studio. Le Studio reste accessible dans la navigation secondaire pendant la transition.

### Audit et exactitude pédagogique
- Les sept ateliers intégrés existent déjà ; ils sont conservés et réutilisés, plutôt que de créer un second moteur d'exercices.
- L'atelier 03 est une simulation de compréhension et ne modifie pas le classeur XLSX. Son feedback le précise désormais et renvoie à la vraie manipulation dans Excel.
- Le classeur contient les feuilles Lisez-moi, Donnees, Calculs, Exercices et Corrige. Les tests d'ouverture réelle dans Excel Desktop et Excel pour le Web restent à effectuer.
- La QA navigateur de la nouvelle navigation et des deux versions linguistiques reste à effectuer après CI et déploiement.

### Portée de cette étape
- Aucun retrait, désactivation ou suppression d'Excel Studio.
- Aucun embed Excel ni connexion OneDrive automatisée.
- Aucune modification des branches de production vidéo ou des contributions ouvertes d'autres agents.
- Les prochaines étapes sont la QA FR/EN, le test réel du classeur dans les applications Excel, puis une décision informée sur la place finale du Studio.
- Branche : `feat/level1-excel-practice-path`. Intégration et publication à confirmer après CI.

## Fiches : vraies captures d'Excel uniquement (6 décembre 2026)

Décision de JG : l'enseignement des fiches porte sur l'interface réelle d'Excel. Les 16 schémas SVG reconstitués (`assets/study-sheets/`) ont été retirés des fiches 02 à 07 puis déplacés dans `archive/study-sheets/assets/study-sheets/`, où les fiches archivées v1 continuent de les afficher. Ils ne sont plus publiés sur le site. Le validateur et les tests refusent tout schéma reconstitué dans une fiche. Le pied de fiche renvoie vers le guide « Pratiquer dans Excel » au lieu d'Excel Studio.

## Évolution — retrait d'Excel Studio (6 décembre 2026)

Décision de JG : les fiches enseignent sur de vraies captures d'Excel et la pratique se fait dans le vrai Excel, avec le classeur du niveau 1. Excel Studio, tableur simulé dans le navigateur, n'a donc plus de rôle.

- Retiré de la navigation de toutes les pages (FR et EN), du sitemap et de la bibliothèque (`data/resources.json`).
- `studio.html` et `studio-en.html` restent publiées, mais comme simples redirections vers `pratique.html` et `pratique-en.html` (marquées `noindex`), pour qu'aucun lien existant ne casse.
- Le code est archivé, pas supprimé : `archive/studio/` contient `src/`, `vite.config.js`, l'ancien `package.json`, les deux pages d'origine, `scripts/test_studio.mjs` et `docs/EXCEL_STUDIO.md`.
- Le build Vite et la dépendance Univer (environ 7,7 Mo de JavaScript) disparaissent du déploiement ; `package.json` ne garde que `parse5`, utile au pré-rendu des pages anglaises.
- Le validateur vérifie désormais que les redirections existent et qu'aucune page ni la bibliothèque ne mène encore au Studio.
