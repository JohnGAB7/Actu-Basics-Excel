# Contrôle qualité — vidéos Niveau 1, version v01 (6/12/2026)

Rendu : GitHub Actions, workflow « Voix et vidéos Niveau 1 », run 47602054794 (commit 849a500).
Voix : Chatterbox Multilingual V3 (FR et EN), jamais accélérée ; pauses entre phrases ajoutées au montage.
Images : captures réelles des fiches (assets/screenshots/excel-fr, excel-en), montrées entières, mises à l'échelle
seulement ; mention « Used with permission from Microsoft. » sur l'écran de fin.

| Fichier | Durée | Format | Sonie | Sous-titres | Schémas | Statut |
|---|---|---|---|---|---|---|
| actu-basics-f01-01-en-v01.mp4 | 1 min 54 s | 1920×1080 H.264 / AAC 48 kHz | -16.7 LUFS | 21 | 4 | à refaire (schémas) |
| actu-basics-f01-01-fr-v01.mp4 | 1 min 58 s | 1920×1080 H.264 / AAC 48 kHz | -17.2 LUFS | 23 | 4 | à refaire (schémas) |
| actu-basics-f01-02-en-v01.mp4 | 1 min 19 s | 1920×1080 H.264 / AAC 48 kHz | -16.5 LUFS | 16 | 2 | à refaire (schémas) |
| actu-basics-f01-02-fr-v01.mp4 | 1 min 21 s | 1920×1080 H.264 / AAC 48 kHz | -17.1 LUFS | 16 | 2 | à refaire (schémas) |
| actu-basics-f01-03-en-v01.mp4 | 1 min 21 s | 1920×1080 H.264 / AAC 48 kHz | -16.9 LUFS | 19 | 1 | à refaire (schémas) |
| actu-basics-f01-03-fr-v01.mp4 | 1 min 25 s | 1920×1080 H.264 / AAC 48 kHz | -16.8 LUFS | 21 | 1 | à refaire (schémas) |
| actu-basics-f01-04-en-v01.mp4 | 1 min 19 s | 1920×1080 H.264 / AAC 48 kHz | -17.1 LUFS | 14 | 2 | à refaire (schémas) |
| actu-basics-f01-04-fr-v01.mp4 | 1 min 22 s | 1920×1080 H.264 / AAC 48 kHz | -17.2 LUFS | 17 | 2 | à refaire (schémas) |
| actu-basics-f01-05-en-v01.mp4 | 1 min 14 s | 1920×1080 H.264 / AAC 48 kHz | -17.0 LUFS | 17 | 1 | à refaire (schémas) |
| actu-basics-f01-05-fr-v01.mp4 | 1 min 18 s | 1920×1080 H.264 / AAC 48 kHz | -17.1 LUFS | 18 | 1 | à refaire (schémas) |
| actu-basics-f01-06-en-v01.mp4 | 1 min 54 s | 1920×1080 H.264 / AAC 48 kHz | -16.9 LUFS | 20 | 1 | à refaire (schémas) |
| actu-basics-f01-06-fr-v01.mp4 | 1 min 50 s | 1920×1080 H.264 / AAC 48 kHz | -17.1 LUFS | 21 | 1 | à refaire (schémas) |
| actu-basics-f01-07-en-v01.mp4 | 1 min 35 s | 1920×1080 H.264 / AAC 48 kHz | -16.7 LUFS | 20 | 0 | contrôlée, à valider par John |
| actu-basics-f01-07-fr-v01.mp4 | 1 min 39 s | 1920×1080 H.264 / AAC 48 kHz | -16.9 LUFS | 22 | 0 | contrôlée, à valider par John |

## Vérifications faites sur chaque vidéo

- ffprobe : 1920×1080, 30 i/s, H.264 yuv420p, AAC 48 kHz.
- Sonie intégrée (EBU R128) entre −17,2 et −16,5 LUFS (cible −16).
- Sous-titres : calés sur les phrases réellement dites, 2 lignes de 42 caractères au plus (aucune ligne plus longue).
- Planche de contrôle (`controle/planche.jpg` de chaque artefact) : encadrés et flèches sur les bonnes zones,
  aucune étiquette d'Excel masquée, captures FR dans les vidéos FR et EN dans les vidéos EN.
- Défauts trouvés au premier rendu et corrigés : texte des cartons rogné par la barre turquoise ; 3 lignes de
  sous-titres de 43–44 caractères.

## Reste à faire

- **Schémas** : John veut que l'enseignement porte sur l'interface réelle d'Excel (6/12/2026). Les 11 schémas par
  langue (F01-01 à F01-06) seront remplacés par de vraies prises faites sur son PC ; nouveau rendu ensuite.
- Points de contenu à arbitrer : voir `SIGNALEMENTS.md`.
