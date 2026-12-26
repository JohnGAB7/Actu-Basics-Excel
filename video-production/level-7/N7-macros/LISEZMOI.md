# Excel Niveau 7 « Les macros »

Vidéo longue FR et EN (DEC-078, DEC-080) : clip du bureau, ouverture, puis pour chaque leçon sa carte de chapitre et la
leçon entière, puis exercices, projet, résumé, appel à l'action, suite et fin. Une vidéo fusionnée par compétence pour
TikTok et Instagram (`fusions.yaml`, DEC-071). Données fictives : Actu-Basics Assurance / Insurance, entreprise fictive.

| Fichier | Rôle |
|---|---|
| `n7.py` | en-tête commun et aides (`carton`, `schema`, `code`…) |
| `ecrire_fr.py`, `ecrire_ex.py`, `ecrire_ouv.py` | écrivent les timelines françaises |
| `traduction/` | écrit les timelines anglaises (voir son LISEZMOI) |
| `verifier.py` | recalcule tous les nombres en simulant les macros, contrôle voix, repères, FR/EN |
| `assembler.py` | monte la vidéo longue d'une langue, sous-titres, chapitres, -14 LUFS |
| `miniature.py` | miniature 1280 × 720 à partir d'une image du projet |

Le type de séquence `code` du moteur (`level-1/tools/montage.py`, méthode `draw_code`) dessine l'éditeur Visual Basic :
`lignes`, et par état `visibles` (avec `taper`), `actif` (ligne exécutée), `surligne`, plus une `feuille` facultative
dont les `valeurs` s'accumulent d'un état à l'autre, `message`, `boite`, `note`, `resultat`.

Régénérer et contrôler :

    python3 ecrire_fr.py && python3 ecrire_ex.py && python3 ecrire_ouv.py
    cd traduction && python3 appliquer.py && cd .. && python3 verifier.py

Rendu : workflow `compilation-niveau7.yml` (commit avec `[compilation-n7]`).
