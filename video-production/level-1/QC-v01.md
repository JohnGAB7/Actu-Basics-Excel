# Contrôle qualité — vidéos Niveau 1, version v01 (6/12/2026, rendu avec prises réelles)

Rendu : GitHub Actions, workflow « Voix et vidéos Niveau 1 », run 47637442790 (commit cce78e5).
Voix : Chatterbox Multilingual V3 (FR et EN), jamais accélérée ; pauses entre phrases ajoutées au montage.
Images : captures réelles des fiches et **prises réelles faites dans Excel sur le PC de John** (`prises/fr`, `prises/en`),
montrées entières, mises à l'échelle seulement ; aucun schéma reconstitué. Mention « Used with permission from
Microsoft. » sur l'écran de fin. Chaque vidéo commence par une séquence d'accueil (BIENVENUE / WELCOME).

| Fichier | Durée | Format | Sonie | Sous-titres | Séquences à prises réelles | Contrôle technique | Contrôle éditorial | Validée par John |
|---|---|---|---|---|---|---|---|---|
| actu-basics-f01-01-en-v01.mp4 | 2 min 09 s | 1920×1080 H.264 / AAC 48 kHz | -16.9 LUFS | 25 | 4 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |
| actu-basics-f01-01-fr-v01.mp4 | 2 min 13 s | 1920×1080 H.264 / AAC 48 kHz | -17.2 LUFS | 27 | 4 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |
| actu-basics-f01-02-en-v01.mp4 | 1 min 33 s | 1920×1080 H.264 / AAC 48 kHz | -16.5 LUFS | 21 | 2 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |
| actu-basics-f01-02-fr-v01.mp4 | 1 min 36 s | 1920×1080 H.264 / AAC 48 kHz | -17.1 LUFS | 21 | 2 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |
| actu-basics-f01-03-en-v01.mp4 | 1 min 33 s | 1920×1080 H.264 / AAC 48 kHz | -16.9 LUFS | 23 | 1 | conforme | vérifiée conforme (rendu 47668522064, narration « Sales worksheet ») | oui (6/12/2026) |
| actu-basics-f01-03-fr-v01.mp4 | 1 min 37 s | 1920×1080 H.264 / AAC 48 kHz | -16.9 LUFS | 26 | 1 | conforme | vérifiée conforme (rendu 47668522064, narration « feuille Ventes ») | oui (6/12/2026) |
| actu-basics-f01-04-en-v01.mp4 | 1 min 31 s | 1920×1080 H.264 / AAC 48 kHz | -16.8 LUFS | 18 | 2 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |
| actu-basics-f01-04-fr-v01.mp4 | 1 min 35 s | 1920×1080 H.264 / AAC 48 kHz | -17.1 LUFS | 21 | 2 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |
| actu-basics-f01-05-en-v01.mp4 | 1 min 25 s | 1920×1080 H.264 / AAC 48 kHz | -17.0 LUFS | 20 | 1 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |
| actu-basics-f01-05-fr-v01.mp4 | 1 min 30 s | 1920×1080 H.264 / AAC 48 kHz | -17.0 LUFS | 23 | 1 | conforme | laissée telle quelle par décision de John (6/12/2026) | oui (6/12/2026) |
| actu-basics-f01-06-en-v01.mp4 | 2 min 07 s | 1920×1080 H.264 / AAC 48 kHz | -17.0 LUFS | 25 | 1 | conforme | laissée telle quelle par décision de John (6/12/2026) | oui (6/12/2026) |
| actu-basics-f01-06-fr-v01.mp4 | 2 min 03 s | 1920×1080 H.264 / AAC 48 kHz | -17.0 LUFS | 26 | 1 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |
| actu-basics-f01-07-en-v01.mp4 | 1 min 49 s | 1920×1080 H.264 / AAC 48 kHz | -16.7 LUFS | 24 | 0 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |
| actu-basics-f01-07-fr-v01.mp4 | 1 min 52 s | 1920×1080 H.264 / AAC 48 kHz | -16.8 LUFS | 27 | 0 | conforme | vérifiée conforme (visionnée par John) | oui (6/12/2026) |

Trois statuts distincts : **contrôle technique** (format, son, sous-titres, images de fin de séquence),
**contrôle éditorial** (narration comparée à ce qui est réellement affiché : vérifiée conforme / anomalie constatée /
à vérifier) et **validation de John**, la seule qui vaut validation éditoriale finale. Les anomalies sont détaillées
dans `SIGNALEMENTS.md`, section 12.

## Vérifications faites sur chaque vidéo

- ffprobe : 1920×1080, H.264, AAC.
- Sonie intégrée (EBU R128) entre −17,2 et −16,5 LUFS (cible −16).
- Sous-titres : calés sur les phrases réellement dites, 2 lignes de 42 caractères au plus (comptées en caractères).
- Images extraites à la fin de chaque séquence d'accueil et de chaque séquence à prises réelles, dans les deux
  langues : encadrés et flèches sur la bonne cellule, zone de nom ou barre de formule ; prises FR dans les vidéos FR,
  EN dans les vidéos EN ; F01-06 sur la feuille « Calculs » avec montants en euros.
- Rendus précédents (avec schémas) rangés dans `ancien-rendu-schemas/` de chaque dossier de la bibliothèque.

## Reste à faire

- Validation des 14 vidéos par John (contenu et rendu visible).
- Points de contenu à arbitrer : voir `SIGNALEMENTS.md`.
- Fiches de mise en ligne : à préparer après validation.
