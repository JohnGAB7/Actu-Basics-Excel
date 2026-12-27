# Excel Niveau 9 « Simulation et calculs financiers » (cours complet FR et EN)

Six leçons, six exercices corrigés et un projet (mille années de sinistres simulées, puis la prime qui couvre le risque),
sur les données fictives d'Actu-Basics Assurance (entreprise fictive). Même format que les niveaux 5 à 8 (DEC-077 à
DEC-080) : voix française Qwen3-TTS, voix anglaise Chatterbox, tableur dessiné par le moteur (schémas, jamais de capture).
Conception (ancrage examen FM, MO-211, cartes de conception, jumeau interactif proposé au site) : `CONCEPTION.md`.

| Leçon | Compétence |
|---|---|
| 1 | VA, VC, VPM et TAUX (PV, FV, PMT, RATE) |
| 2 | VAN, TRI et tableau d'amortissement (NPV, IRR) |
| 3 | La valeur cible (Goal Seek), référence circulaire voulue et calcul itératif |
| 4 | Tables de données à une et deux entrées, gestionnaire de scénarios |
| 5 | Le Solveur (contraintes, variables entières, méthode du simplexe) |
| 6 | ALEA, ALEA.ENTRE.BORNES, loi normale inverse et Monte-Carlo (RAND, RANDBETWEEN, NORM.INV) |

## Fichiers

- Le calcul itératif (référence circulaire voulue) est l'exemple 4 de la leçon 3, ajouté après le contrôle face au MO-211.
- `n9.py` : gabarits (cartons, schémas, éditeur, graphiques en colonnes), formats `money()` et `pct()`.
- `ecrire_fr.py`, `ecrire_ex.py`, `ecrire_ouv.py` : écrivent les timelines françaises (les calculs financiers et la
  simulation, graine 2027, sont faits dans le script : aucun nombre recopié à la main).
- `traduction/` : timelines anglaises (formules traduites mécaniquement, voix anglaise écrite à la main).
- `verifier.py` : recalcule chaque nombre affiché par une autre méthode (formules fermées, Newton, recherche exhaustive,
  numpy), contrôle la voix (DEC-044, sigles, débuts en minuscule une fois les fonctions lues), les repères et la
  cohérence FR/EN.
- `assembler.py`, `fusions.yaml`, `miniature.py`, `creer_fichiers.py` : vidéo longue, vidéos fusionnées TikTok et
  Instagram, miniatures, classeurs d'exercice (`fichiers/`, une feuille par exemple, exercice et partie du projet, lus
  dans les timelines).

## Refaire

```
python3 ecrire_fr.py && python3 ecrire_ex.py && python3 ecrire_ouv.py
cd traduction && python3 appliquer.py && cd .. && python3 verifier.py && python3 creer_fichiers.py
```
Rendu : workflow « Cours complet Niveau 9 » (`[compilation-n9]` dans le message du commit, ou lancement à la main).
Le rendu attend que le stock de vidéos Excel prêtes redescende à dix (DEC-115). Il produit aussi une version légère de
la vidéo longue (`…-leger-fr.mp4`, `…-leger-en.mp4` : 854 × 480, 24 i/s, CRF 30, ou 32 au-delà de 4 Mo par minute, son
AAC mono 48 kbit/s), format du fil Site pour DEC-136 ; la vidéo normale ne change pas.

Nouveautés du moteur apportées par ce niveau : lecture à voix haute de VA, VC, VPM, TAUX, VAN, TRI, ALEA,
ALEA.ENTRE.BORNES, LOI.NORMALE.INVERSE.N, CENTILE.INCLURE et de leurs noms anglais.
