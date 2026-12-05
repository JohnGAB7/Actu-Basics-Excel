# F01-06 — Références de cellules et premier calcul / Cell references and your first calculation

**Durée cible :** 5–6 min · **Statut :** préparation éditoriale ; non validée par John.

## Sources
- FR : `courses/01-foundations/fr/F01-06-references.md`
- EN : `courses/01-foundations/en/F01-06-references.md`
- Méthode : `docs/methodology/TEACHING_METHOD.md`
- Parcours : `courses/01-foundations/README.md`

## Storyboard / séquences
Montrer = et opérateurs ; encadrer B2 et C2 puis résultat. Comparer D2 =B2*C2 et D3 =B3*C3 après recopie. Mettre les deux $ de $F$1 en évidence ; F$1 et $F1 en schéma. Carton « Démonstration autonome » puis « Classeur Niveau 1 ». Montrer en-têtes de Calculs avant adresses. Vérifier 58,80 et 64,68.

## Script voix off — Français
FR : Une formule Excel commence par le signe égal. Dans notre exemple autonome, B1 contient Quantité, C1 Prix unitaire et D1 Total. Saisissons 3 en B2 et 4,50 en C2. En D2, écrivons =B2*C2 : le résultat est 13,50. B2 et C2 sont des références relatives. En recopiant la formule vers D3, elle devient =B3*C3. Pour garder une hypothèse fixe, saisissons 10 % en F1 et utilisons =B2*C2*(1+$F$1). Les deux signes dollar bloquent colonne et ligne de F1. En recopiant, B2 et C2 évoluent mais F1 reste fixe. F$1 bloque seulement la ligne ; $F1 bloque seulement la colonne. Sous Windows, F4 permet souvent de faire défiler ces formes. Appliquons au classeur : dans Calculs, C contient la quantité, D le prix unitaire, E le montant brut, F le montant avec taux ; I2 contient 10 %. En E2, saisissons =C2*D2 ; en F2, =E2*(1+$I$2). Pour la première ligne, E2 vaut 58,80 € et F2 64,68 €. Cette disposition diffère de l'exemple autonome.

## Voice-over script — English
EN: An Excel formula starts with an equals sign. In our standalone example, B1 is Quantity, C1 is Unit price and D1 is Total. Enter 3 in B2 and 4.50 in C2. In D2, type =B2*C2: the result is 13.50. B2 and C2 are relative references. When copied to D3, the formula becomes =B3*C3. To keep an assumption fixed, enter 10% in F1 and use =B2*C2*(1+$F$1). The two dollar signs lock the F1 column and row. When copied, B2 and C2 change but F1 stays fixed. F$1 locks only the row; $F1 locks only the column. On Windows, F4 often cycles through these forms. Now apply this to the workbook: on Calculs, C contains quantity, D unit price, E gross amount, F amount with rate; I2 contains 10%. In E2, enter =C2*D2; in F2, enter =E2*(1+$I$2). On the first data row, E2 is €58.80 and F2 is €64.68. This layout differs from the standalone example.

## Captures et médias à préparer
Deux démonstrations séparées. A) Feuille vierge : B1 Quantité/Quantity, C1 Prix unitaire/Unit price, D1 Total ; B2=3, C2=4,50/4.50 ; D2 =B2*C2 => 13,50/13.50 ; F1=10%, formule =B2*C2*(1+$F$1) => 14,85/14.85. B) Feuille Calculs du classeur : C2 quantité 12, D2 prix 4,90, E2 =C2*D2 => 58,80 ; I2=10%, F2 =E2*(1+$I$2) => 64,68. Ne jamais mélanger adresses et résultats.

## Annotations et contrôle
Les cadres doivent être recalibrés sur le média réel exact, pas sur des coordonnées copiées d'une autre capture. Encadrer au plus près, sans objets voisins ; flèche externe si la cible est petite ; ne jamais masquer un libellé Excel. Un seul objet principal par plan. Vérifier les cadres à 100 % sur image fixe et pendant toute l'animation. Captures FR/EN séparées, menus réellement localisés, sous-titres séparés. Ne jamais présenter une maquette comme une vraie interface ni une action comme réalisée si elle n'apparaît pas à l'écran.

- [ ] Valeurs, adresses, formules et résultats exacts.
- [ ] Chaque étape est visible dans les captures.
- [ ] Encadrés et flèches pointent précisément vers la cible pendant toute l'animation.
- [ ] Voix naturelle, articulée, sans accélération forcée.
- [ ] Sous-titres synchronisés et localisés.
- [ ] Aucune donnée personnelle.
- [ ] Export visionné intégralement.
