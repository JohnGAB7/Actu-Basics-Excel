# Excel Niveau 8 « Les formules modernes » (cours complet FR et EN)

Six leçons, six exercices corrigés et un projet (la grille tarifaire d'un assureur en une fonction), sur les données
fictives d'Actu-Basics Assurance (entreprise fictive). Même format que les niveaux 5 à 7 (DEC-077 à DEC-080) :
voix française Qwen3-TTS, voix anglaise Chatterbox, tableur dessiné par le moteur (schémas, jamais de capture).

| Leçon | Compétence |
|---|---|
| 1 | SI.CONDITIONS et SI.MULTIPLE (IFS, SWITCH) |
| 2 | SIERREUR et SI.NON.DISP (IFERROR, IFNA) |
| 3 | LET |
| 4 | SEQUENCE, CHOISIRCOLS, PRENDRE, ASSEMB.V (SEQUENCE, CHOOSECOLS, TAKE, VSTACK) |
| 5 | SOMMEPROD (SUMPRODUCT) |
| 6 | LAMBDA et fonctions nommées |

## Fichiers

- `n8.py` : gabarits (cartons, schémas, éditeur) ; `sch()` cumule les valeurs d'un état à l'autre.
- `ecrire_fr.py`, `ecrire_ex.py`, `ecrire_ouv.py` : écrivent les timelines françaises.
- `traduction/` : timelines anglaises (formules traduites mécaniquement, voix anglaise écrite à la main).
- `verifier.py` : recalcule chaque nombre affiché, contrôle la voix (DEC-044), les repères et la cohérence FR/EN.
- `assembler.py`, `fusions.yaml`, `miniature.py`, `creer_fichiers.py` : vidéo longue, vidéos fusionnées TikTok et
  Instagram, miniatures, classeurs d'exercice (`fichiers/`).

## Refaire

```
python3 ecrire_fr.py && python3 ecrire_ex.py && python3 ecrire_ouv.py
cd traduction && python3 appliquer.py && cd .. && python3 verifier.py
```
Rendu : workflow « Cours complet Niveau 8 » (`[compilation-n8]` dans le message du commit, ou lancement à la main).

Nouveautés du moteur apportées par ce niveau : boîte de dialogue (« Nouveau nom ») dans les schémas, compte à rebours
placé sous les points d'un carton, lecture à voix haute des nouvelles fonctions et des erreurs #N/A, #CALC!,
#PROPAGATION! / #SPILL!.
