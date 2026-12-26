# Traduction anglaise du Niveau 7

Les timelines `*-en.yaml` sont produites à partir des `*-fr.yaml` (générés par `ecrire_fr.py`, `ecrire_ex.py` et
`ecrire_ouv.py`) :

    cd traduction && python3 appliquer.py && python3 ../verifier.py

- `textes.py` : textes anglais à l'écran (Excel en anglais : Developer, Record Macro, Excel Macro-Enabled Workbook…),
  noms anglais des macros et des variables (`MiseEnForme` → `FormatHeaders`, `derniere` → `lastRow`), textes entre
  guillemets et commentaires du code ;
- `voix_a.py` à `voix_d.py` : voix anglaise de chaque séquence et repères « mot:… » correspondants.

Toute chaîne sans traduction arrête `appliquer.py`. Les nombres et la structure du code (retraits, mots-clés, nombres)
sont comparés entre FR et EN par `verifier.py`.
