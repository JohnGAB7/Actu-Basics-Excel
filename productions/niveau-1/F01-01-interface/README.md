# Production vidéo — F01-01 Découvrir l'interface d'Excel

- **Identifiant :** F01-01
- **Niveau :** 1 — Fondations
- **Statut :** première version de production — à relire avant enregistrement
- **Format :** hybride (animations pédagogiques + captures réelles d'Excel)
- **Narration :** voix off, sans présentateur à l'écran
- **Éditions :** française et anglaise séparées
- **Cadre :** 16:9, 1920 × 1080, 25 ou 30 i/s
- **Durée cible :** environ 5 min 45, démonstrations comprises
- **Référence pédagogique :** `courses/01-foundations/fr/F01-01-interface.md` et `courses/01-foundations/en/F01-01-interface.md`

## Intention pédagogique

À la fin de la vidéo, un débutant doit pouvoir reconnaître les sept zones principales de l'interface, comprendre le rôle de la zone de nom et de la barre de formule, puis effectuer une première manipulation simple dans B3.

La vidéo complète la leçon écrite de 15 à 20 minutes ; elle ne la remplace pas. Elle donne une première visite guidée et renvoie vers la leçon et la pratique intégrée sur le site.

## Choix de réalisation

1. **Captures authentiques pour les manipulations.** Les menus, onglets, cellules et interactions doivent provenir d'une vraie capture d'Excel, pas d'une interface générée.
2. **Animations pour expliquer.** Utiliser des schémas sobres pour faire apparaître les lignes, colonnes, intersections et relations entre la cellule active, la zone de nom et la barre de formule.
3. **Une action par plan.** Le zoom, le surlignage et le curseur doivent guider l'attention sans masquer l'interface.
4. **Éditions localisées.** Enregistrer deux captures distinctes : Excel en français pour la version FR et Excel en anglais pour la version EN. Ne pas incruster une traduction artificielle sur une capture de l'autre langue.
5. **Accessibilité.** Sous-titres relus, contraste suffisant, taille de texte lisible et informations essentielles non transmises uniquement par la couleur.

## Configuration de capture de référence

- **Référence principale :** Excel Desktop sous Windows, Microsoft 365, interface standard.
- **Compatibilité annoncée dans la leçon :** Microsoft 365 et Excel 2021 ; Excel Web et Mac peuvent présenter des différences.
- **À vérifier avant capture :** version exacte, langue d'affichage, niveau de zoom, largeur de fenêtre, ruban développé, barre de formule visible et classeur vierge.
- **À ne pas prétendre :** que tous les utilisateurs verront exactement la même disposition sur Windows, Mac et Web.

## Arborescence de production

- `storyboard.md` — découpage visuel commun et instructions de réalisation.
- `capture-plan.md` — conducteur détaillé des prises d'écran FR/EN.
- `scripts/voiceover-fr.md` — texte français prêt pour la prise de voix.
- `scripts/voiceover-en.md` — texte anglais adapté pour la prise de voix.
- `assets/captures-excel/fr/` — captures de l'édition française.
- `assets/captures-excel/en/` — captures de l'édition anglaise.
- `assets/animations/` — schémas et animations pédagogiques, dont les écrans d'ouverture localisés.
- `assets/audio/` — voix off, musique et effets autorisés.
- `exports/` — rendus finaux, après validation.

Les dossiers d'assets seront alimentés au fur et à mesure ; aucune capture ou vidéo finale n'est incluse dans cette première livraison documentaire.

## Vérifications avant publication

- [ ] Relire le storyboard et les deux scripts.
- [ ] Confirmer que la capture correspond à Excel Desktop Windows Microsoft 365.
- [ ] Enregistrer les captures FR et EN dans les dossiers correspondants.
- [ ] Vérifier les sept zones : barre de titre, ruban, zone de nom, barre de formule, grille, onglets de feuilles, barre d'état.
- [ ] Vérifier que la cellule B3 contient bien « Bonjour » / “Hello” après la démonstration.
- [ ] Vérifier que la zone de nom affiche B3 lorsque B3 est sélectionnée.
- [ ] Vérifier que la barre de formule affiche le contenu de B3.
- [ ] Relire les sous-titres et la terminologie FR/EN.
- [ ] Vérifier le niveau sonore, les silences de démonstration et la durée finale.
- [ ] Exporter séparément les éditions FR et EN en 1080p.
- [ ] Tester les deux rendus sur ordinateur et mobile avant de les déclarer publiés.

## Sources de référence

- Leçon FR : `courses/01-foundations/fr/F01-01-interface.md`
- Leçon EN : `courses/01-foundations/en/F01-01-interface.md`
- Méthode pédagogique : `docs/methodology/TEACHING_METHOD.md`
- Consignes de contribution : `CONTRIBUTING.md`

Les éléments visuels doivent être originaux ou correctement licenciés. Ne pas reprendre de capture ou d'illustration externe sans vérifier les droits et documenter la source.
