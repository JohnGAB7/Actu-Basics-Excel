# Cours complet Excel Niveau 1 (vidéo longue FR et EN, Shorts)

Demande de JG (14/12/2026) : une vidéo longue par langue qui groupe les sept leçons du Niveau 1, avec des exercices
résolus à la fin, et des Shorts pour TikTok. Rien n'est publié : la publication reste manuelle, par JG.

## Contenu de la vidéo longue (environ 20 min)

1. Ouverture nouvelle (`ouverture-<langue>.yaml`) : salutations, question d'examen (accroche), programme.
2. Les sept leçons validées par JG le 06/12 (PR #53), prises telles quelles dans `videos/niveau-1/`.
   Seul leur carton de fin de 6 s (« Poursuivez avec la leçon… ») est retiré, remplacé par une fin unique.
3. Exercices résolus (`exercices-<langue>.yaml`) : six exercices gradués, du plus simple au type examen, un par
   compétence (plage, formats, organisation, premier calcul, recopie et référence absolue, enregistrement).
   Énoncé entier à l'écran, compte à rebours pour chercher, puis correction pas à pas (DEC-058). Les grilles sont des
   schémas marqués comme tels, jamais une fausse interface Excel. Données fictives.
4. Résumé, appel à l'action avec une question au public, suite (Niveau 2), mot de fin, carte de fin avec la mention
   « Used with permission from Microsoft. ».

Voix des parties nouvelles : Qwen3-TTS en français (DEC-077, consigne de JG du 14/12), Chatterbox en anglais. Les leçons gardent leur voix validée (Chatterbox).
Volume final : -14 LUFS. Chapitres calculés automatiquement.

## Shorts (`shorts.yaml`)

Onze Shorts par langue (DEC-072 : mardi à vendredi, semaine après semaine) : d'abord un par leçon (JG, 15/12/2026 :
« chaque leçon forme un short », leçon sans son carton titre, moins de 3 min), puis quatre exercices (énoncé puis correction).
1080 × 1920, sans logo, « Actu-Basics » en petit et discret, carte de fin « lien dans la bio », sans mention de
YouTube (DEC-071). Sous-titres incrustés et fichier `.srt` à part. Mêmes fichiers pour YouTube Shorts.

## Outils

- `verifier.py` : recalcule chaque nombre des corrections, contrôle le découpage de la voix (DEC-044) et la cohérence FR/EN.
- `assembler.py` : assemble la vidéo longue, ses sous-titres et ses chapitres.
- `shorts.py` : fabrique les Shorts à partir de la vidéo longue (leçons) et du rendu des exercices.
- `retouches.py` : retours de JG du 15/12/2026 sur les leçons dans la vidéo longue : carton titre redessiné sans le
  gros logo (gardé une seule fois, au début) ; pastille 7 de la leçon 1 replacée sur la barre d'état dans les vidéos
  validées (timelines corrigées pour les rendus à venir). John est désormais à gauche, main tendue vers le contenu.
- Workflow `.github/workflows/compilation-niveau1.yml` : voix, montage, assemblage, Shorts ; livrables en artefacts
  et sur la branche `<branche>-livrables` pour relecture.

## Ouverture et mise en scène (14/12/2026)
- Plan animé `../clips/ouverture-bureau.mp4` (DEC-078 : commun à toutes les vidéos Excel), placé par `assembler.py` avant le titre, jingle par-dessus.
- Parties nouvelles : John enseignant (`../personnages/john-prof-*`), bandeaux d'exercice, formule tapée, références en couleur, recopie animée, calculs ligne par ligne, carte du résultat, tampon FAUX !, bruitages. Les sept leçons validées ne changent pas.
- `verifier.py` contrôle aussi les repères `mot:` des personnages (poses, bulles).

## Enchaînement des leçons (retour de JG, 15/12/2026)
« Ça doit être une vidéo de haut niveau » : une seule salutation, au début. Chaque leçon est précédée d'une carte de
chapitre animée (`chapitres-<langue>.yaml`, type `chapitre` du moteur : parcours des 7 leçons et des exercices, numéro
en filigrane, John) dont la voix relie la leçon précédente à la suivante ; l'assemblage retire le titre et l'accueil
(« Bienvenue… ») de chaque leçon (coupe calée sur les sous-titres) et passe brièvement par le bleu nuit entre les parties.
