# Expérience produit — Actu-Basics Excel

**Statut :** première implémentation de l'interface publique, à revoir avant publication.  
**Source de vérité pédagogique :** fichiers Markdown et ressources du dépôt.

## Objectif
Créer une plateforme d'apprentissage bilingue qui transforme le dépôt pédagogique en expérience guidée. Le site doit aider un débutant à savoir où commencer, ce qu'il va apprendre, comment pratiquer et comment mesurer sa progression.

## Principes UX
- Une seule action principale claire : commencer le parcours.
- Un niveau ouvert à la fois selon la maturité réelle des contenus.
- Les niveaux futurs sont visibles comme vision du programme, sans fausse promesse de disponibilité.
- Les leçons sont chargées depuis les fichiers Markdown du dépôt pour éviter une seconde source éditoriale.
- Le français et l'anglais sont accessibles depuis le même écran.
- La progression est locale à l'appareil dans cette première version ; aucune synchronisation ni compte utilisateur n'est implémenté.
- Le statut des ressources est explicite : ne pas afficher de téléchargement si le binaire n'est pas dans GitHub.

## Architecture technique V1
- Site statique HTML/CSS/JavaScript sans framework ni dépendance d'exécution.
- `index.html` : structure et navigation.
- `assets/site.css` : design responsive, composants et accessibilité de base.
- `assets/site.js` : contenu de navigation, langue, progression locale et lecteur Markdown.
- Le lecteur récupère les leçons depuis `raw.githubusercontent.com/JohnGAB7/Actu-Basics-Excel/master/`.
- Le dépôt reste l'unique source de vérité pour le contenu pédagogique.
- Hébergement envisageable : GitHub Pages à la racine du dépôt ou Vercel en projet statique. Aucun déploiement n'est réalisé par cette PR.

## Périmètre livré
- Page d'accueil / vue d'ensemble.
- Présentation du parcours en six niveaux.
- Niveau 1 ouvert avec sept leçons bilingues.
- Recherche locale parmi les leçons.
- Lecteur de leçon avec chargement à la demande depuis GitHub.
- Marquage des leçons terminées et barre de progression via `localStorage`.
- Lien vers le projet de synthèse.
- Liens vers GitHub et la roadmap.
- Mise en page responsive pour ordinateur, tablette et mobile.

## Limites et prochaines améliorations
- Pas de comptes, synchronisation multi-appareils, certificats, notation persistante ou espace administrateur.
- Le rendu Markdown intégré couvre les titres, paragraphes, listes, citations, code et liens ; les tableaux complexes et médias intégrés nécessiteront une amélioration.
- Les vidéos YouTube ne sont pas encore reliées à des URL de leçons vérifiées.
- Le classeur du Niveau 1 n'est pas proposé en téléchargement tant que son binaire n'est pas présent et vérifié dans le dépôt.
- Ajouter des tests automatisés, métadonnées SEO avancées, sitemap, politique de confidentialité et revue d'accessibilité avant lancement.
- Tester les liens de toutes les leçons FR/EN et les comportements sur navigateurs cibles.
- Vérifier les règles de publication GitHub Pages / Vercel avant de déclarer le site public.

## Direction visuelle
- Univers éditorial professionnel, calme et lumineux.
- Bleu nuit pour la navigation, vert profond pour les actions, fonds ivoire/gris clair et accent or discret.
- Typographie Manrope pour les titres et DM Sans pour les interfaces.
- Cartes sobres, hiérarchie claire, espacements généreux, animations limitées.
- L'expérience doit rester lisible et utilisable sur mobile.
