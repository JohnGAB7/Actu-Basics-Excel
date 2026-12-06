# Captures Excel réelles — fiches F02 à F07 (Niveau 1)

Liste de prises pour remplacer les reconstitutions des fiches F02 à F07 par de **vraies captures de Microsoft Excel**, une série en interface française et une série en interface anglaise. Chaque prise correspond à une étape précise de la fiche ; les numéros d'annotation sont posés ensuite dans la fiche, en calque, sans toucher à l'image.

## État de la prise (2026-12-06)

Les 32 captures sont prises (16 FR dans `assets/screenshots/excel-fr/`, 16 EN dans `assets/screenshots/excel-en/`) et annotées en calque dans les fiches 02 à 07, à partir de `data/study-sheet-shots.json` (`python3 scripts/annotate_shots.py`).

- Version : Microsoft Excel pour Microsoft 365, Windows, version 2612, canal Insider ; plein écran, 1456 × 819 px, non modifiées sauf redimensionnement.
- Série FR : paramètres régionaux Français (France), sauf `02-structure`, `03-saisie-en-cours` et `03-annuler`, prises avec la région Windows États-Unis et les séparateurs français réglés dans Excel (la légende de chaque capture le précise).
- `05-poignee-recopie` : G2:G3 en FR, H2:H3 en EN.
- Libellés relevés dans la vraie interface et reportés dans les fiches : « Ajuster la largeur des colonnes » ; bouton « ZoneImpr » > « Définir » (Mise en page).

## Pourquoi il faut les prendre soi-même

- Aucune capture FR/EN réutilisable n'a été trouvée : les captures d'Excel publiées sur Wikipédia sont « non libres » (usage loyal propre à Wikipédia), et les images de support.microsoft.com ne sont pas proposées sous une licence de réutilisation (seul le lien est autorisé).
- La politique de Microsoft sur ses contenus ([Use of Microsoft Copyrighted Content](https://www.microsoft.com/en-us/legal/copyright/permissions)) autorise des captures de ses produits commercialisés dans de la documentation et sur un site, à condition notamment de **ne pas modifier la capture sauf pour la redimensionner**, de **ne pas en utiliser des portions**, de ne pas y montrer de contenu tiers ni de personne identifiable, et d'ajouter la mention « Used with permission from Microsoft. ».
- Conséquence pratique : on ne recadre pas, on ne floute pas, on ne dessine pas dans le fichier. Le cadrage se décide **au moment de la prise**, et les flèches et numéros sont superposés par la page web.

## Réglages communs (avant la première prise)

1. Excel pour Microsoft 365, Windows, **même version** pour les deux langues. Noter la version (Fichier > Compte > À propos d'Excel / File > Account > About Excel).
2. Langue d'affichage : Fichier > Options > Langue / File > Options > Language. Prendre toute la série FR, basculer en anglais, redémarrer Excel, prendre la série EN, puis revenir au français.
3. Fenêtre Excel **agrandie**, écran 1920 × 1080, mise à l'échelle Windows 100 %, zoom de la feuille **130 %** (lisible une fois réduit dans la fiche).
4. Barre de formule **sur une ligne** (Ctrl+Maj+U si elle est déployée). Ruban **déployé**. Arrêt défil. / Scroll Lock **désactivé**.
5. Aucun nom de personne, adresse e-mail, chemin personnel ni fichier récent visible : utiliser le compte « Actu - Basics » et un dossier neutre `Documents\Actu-Basics`. Fermer les notifications et le volet Copilot.
6. Outil : Capture d'écran Windows (Win+Maj+S), mode **Fenêtre**, en cliquant sur la fenêtre Excel (ou sur la boîte de dialogue quand la prise la concerne). Enregistrer en **PNG**, sans retouche.
7. Les menus déroulants doivent rester ouverts pendant la prise : ouvrir le menu, puis Win+Maj+S, mode **Plein écran** si le mode Fenêtre le ferme (on garde alors l'écran entier, sans recadrer).

## Données de démonstration

Classeur neuf, feuille renommée **Ventes** (FR) / **Sales** (EN), valeurs **saisies au clavier** (pas collées en texte) :

| | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| 1 | Date | Agence / Branch | Produit / Product | Quantité / Quantity | Prix unitaire (€) / Unit price (€) | Remise / Discount |
| 2 | 05/01/2026 | Bruxelles | Classeur / Binder | 12 | 4,9 / 4.9 | 0,05 / 0.05 |
| 3 | 07/01/2026 | Liège | Stylo / Pen | 45 | 1,2 / 1.2 | 0 |
| 4 | 08/01/2026 | Namur | Cahier / Notebook | 28 | 2,75 / 2.75 | 0,1 / 0.1 |

En anglais, saisir les dates au format de la région configurée (01/05/2026 en États-Unis, 05/01/2026 au Royaume-Uni) et noter la région utilisée.

## Liste des prises (16 états × 2 langues = 32 fichiers)

Nommer chaque fichier exactement ainsi et le placer dans `assets/screenshots/excel-fr/` ou `assets/screenshots/excel-en/` (ou le déposer dans le fil du projet).

| Fichier | Fiche · étape | État à montrer (FR / EN) | Doit être visible |
|---|---|---|---|
| `02-structure.png` | F02 · étapes 1-4 | Saisir Produit/Quantité en A1:B1, Cahier/12 en A2:B2 ; ajouter une feuille avec **+** et la nommer **Synthèse** / **Summary** ; revenir sur la première feuille et sélectionner **A1:C4** | Zone de nom (A1), en-têtes de colonnes A-C et lignes 1-4, plage A1:C4 surlignée, onglets **Feuil1 / Synthèse** (Sheet1 / Summary), bouton +, barre d'état avec « Nb (non vides) : 4 » / « Count: 4 » |
| `03-saisie-en-cours.png` | F03 · étapes 1-2, 4 | Sur la feuille Ventes, cliquer **D3** (45), taper **46** sans valider | Zone de nom D3, barre de formule « 46 » avec les boutons ✕ et ✓, cellule en mode saisie, barre d'état **Entrer** / **Enter** |
| `03-annuler.png` | F03 · étape 4 | Valider 46 avec Entrée, puis ouvrir la **flèche de la liste Annuler** (barre d'outils Accès rapide) | Liste « Saisie de "46" dans D3 » / « Typing '46' in D3 », bouton Annuler, D4 active après Entrée |
| `04-liste-formats.png` | F04 · étapes 1-3 | Sélectionner **F2:F4**, ouvrir la liste **Format de nombre** (Accueil > Nombre) / **Number Format** (Home > Number) | Liste ouverte : Standard, Nombre, Monétaire, Comptabilité, Date courte, Date longue, Heure, Pourcentage, Fraction, Scientifique, Texte / General … Text |
| `04-format-cellule.png` | F04 · étape 3 | F2:F4 sélectionnées, **Ctrl+1**, onglet Nombre, catégorie **Pourcentage** / **Percentage**, 0 décimale | Boîte **Format de cellule** / **Format Cells**, catégorie et aperçu « 5 % » / « 5% » |
| `04-valeur-affichage.png` | F04 · exemple | Formats appliqués (A : Date courte, E : Monétaire €, F : Pourcentage) ; sélectionner **E2** | Cellule « 4,90 € » / « €4.90 » et barre de formule « 4,9 » / « 4.9 » (valeur stockée ≠ affichage) |
| `05-ajuster-largeur.png` | F05 · étape 1 | Taper un texte long en B6 qui déborde ; sélectionner la colonne B ; Accueil > Cellules > **Format** ouvert / Home > Cells > **Format** | Menu ouvert avec **Ajuster la largeur des colonnes** / **AutoFit Column Width**, limite droite de l'en-tête B |
| `05-poignee-recopie.png` | F05 · étape 3 | Taper 1 en H2 et 2 en H3, sélectionner **H2:H3** | Petit carré de la poignée de recopie en bas à droite de la sélection (survoler pour que le pointeur devienne une croix noire si l'outil le capture) |
| `05-trier-filtrer.png` | F05 · trier et filtrer | Cliquer dans A1:F4, Données > **Filtrer** / Data > **Filter** activé, puis ouvrir la flèche de filtre de **Agence / Branch** | Onglet Données actif, boutons **Trier de A à Z**, **Trier**, **Filtrer** (Sort A to Z, Sort, Filter) ; menu du filtre ouvert avec Trier de A à Z et la liste des agences |
| `05-figer-volets.png` | F05 · étape 2 | Sélectionner **A2**, Affichage > **Figer les volets** ouvert / View > **Freeze Panes** | Menu avec **Figer les volets**, **Figer la ligne supérieure**, **Figer la première colonne** / Freeze Panes, Freeze Top Row, Freeze First Column |
| `06-saisie-formule.png` | F06 · étape 2 | Feuille vierge : B1 Quantité, C1 Prix unitaire, D1 Total ; B2 3, C2 4,50, B3 2, C3 1,20 ; en D2 taper **=B2*C2** sans valider | Barre de formule `=B2*C2`, références colorées B2 et C2 encadrées dans la grille, zone de nom D2 |
| `06-recopie-relative.png` | F06 · étape 3 bis | Valider, recopier D2 vers D3 avec la poignée, sélectionner **D3** | D2 = 13,50 (13.50), D3 = 2,40 (2.40), barre de formule **=B3*C3** |
| `06-reference-absolue.png` | F06 · étape 4 | B2 remis à 3 ; F1 = 10 % ; E2 = `=B2*C2*(1+$F$1)` recopiée en E3 ; sélectionner **E3** | Barre de formule `=B3*C3*(1+$F$1)` (la partie $F$1 n'a pas bougé), E2 = 14,85, E3 = 2,64, F1 = 10 % |
| `07-enregistrer-sous.png` | F07 · étapes 1-2 | Fichier > **Enregistrer sous** / File > **Save As**, dossier neutre, liste des **types de fichier** ouverte | Classeur Excel (*.xlsx), le type .xlsm (libellé exact selon la version, à relever sur la capture), CSV UTF-8 (*.csv) / Excel Workbook, Excel Macro-Enabled Workbook, CSV UTF-8 ; nom de fichier `Suivi_Ventes_2026-01_v01` / `Sales_Tracking_2026-01_v01` |
| `07-zone-impression.png` | F07 · étape 4 | Sélectionner **A1:F4**, Mise en page > **Zone d'impression** ouvert / Page Layout > **Print Area** | Onglet Mise en page actif, groupe Mise en page (Orientation, Marges), commande **Définir la zone d'impression** / **Set Print Area** |
| `07-apercu.png` | F07 · étape 4 | Fichier > **Imprimer** (Ctrl+P) / File > **Print** | Aperçu de la page, réglages Orientation et Marges, **Imprimer la zone d'impression** / Print Selection-Print Area, nombre de pages |

Avec la paire F01 déjà présente, les 14 fiches disposeront alors chacune de captures réelles dans leur langue.

## Contrôle avant envoi

- Même état, même zoom et même fenêtre en FR et en EN ; les libellés diffèrent seulement par la langue.
- Aucune donnée personnelle ; rien n'est recadré, flouté ou dessiné dans le PNG.
- Les nombres affichés correspondent au tableau ci-dessus (13,50 ; 18,00 si B2 = 4 ; 2,40 ; 14,85 ; 2,64).

Après réception, chaque image est intégrée avec ses numéros, encadrés et légendes localisés, posés en calque HTML au-dessus de l'image non modifiée (voir `assets/study-sheets.css`, classe `.annotated-shot`).
