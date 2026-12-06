# Signalements avant enregistrement — vidéos Niveau 1

Points relevés pendant la préparation du montage (5/12/2026). Aucun n'a été corrigé dans les scripts : le contenu
pédagogique reste celui des production packs tant que John n'a pas arbitré.

## 1. F01-04 (prise CAP-03) : dates et remises stockées comme du texte — corrigé dans la PR #32 (classeur d'exercices), à utiliser à la reprise

Dans `exercises/workbooks/Actu-Basics-Excel-Niveau1.xlsx`, feuille `Donnees` :

| Cellule | Contenu | Type réel |
|---|---|---|
| A2 | `05/01/2026` | texte |
| E2 | `4.9` | nombre |
| F2 | `5%` | texte |

Le script F01-04 demande « Appliquons le format Date à A, Monétaire en euros à E et Pourcentage à F ». Sur des
cellules texte, appliquer Date ou Pourcentage ne change rien à l'affichage : la prise ne peut pas montrer le
résultat annoncé. Il faut soit des dates et des remises numériques dans le classeur (0,05 au format
Pourcentage), soit une phrase et une prise qui montrent la conversion. Le CSV `ventes_fictives.csv` a la même forme.

## 2. F01-02 : « observons la plage dans la zone de nom »

Pendant un glisser A1:B2, la zone de nom affiche la taille de la sélection (« 2L x 2C » en français,
« 2R x 2C » en anglais) ; une fois le bouton relâché, elle affiche la cellule active A1, pas « A1:B2 ».
La prise CAP-04 montrera ce que fait réellement Excel ; la phrase pourrait devenir « observons la sélection »
ou montrer la saisie de A1:B2 dans la zone de nom. Même remarque pour A1:G10 (CAP-05).

## 3. Durées très inférieures aux cibles

Les scripts voix font 1 min 15 à 1 min 50 de parole par vidéo (cible 4 à 5 min). Les montages actuels durent
de 1 min 15 à 2 min 15 avec les pauses. Les pauses pendant les vraies manipulations ajouteront du temps, mais
pas 3 minutes. Atteindre 4 à 5 min demande des scripts plus longs (le storyboard F01-01 de la PR #23 prévoyait
5 min 45 avec questions de vérification) : décision éditoriale.

## 4. Tutoiement / vouvoiement en français

Les cours FR tutoient (« Clique sur la cellule B3 »). Les scripts voix FR utilisent « nous » (« Sélectionnons
B3 »), sauf F01-05 qui vouvoie (« Cliquez sur la lettre… », « placez le curseur… »). À harmoniser si souhaité.

## 5. Classeur unique en français pour la version anglaise

Il n'existe qu'un classeur (`Donnees`, `Calculs`, en-têtes Agence, Produit…). Les scripts EN le citent tel quel
(« on the Donnees worksheet »). Les prises EN de F01-03 à F01-06 montreront donc un contenu français dans une
interface anglaise. Un classeur EN localisé serait plus cohérent pour l'édition anglaise.

## 6. F01-01 : D5 sans phrase dans le script

Le storyboard et le registre prévoient « À vous : sélectionnez D5 » (CAP-06), mais le script voix n'en parle
pas. Le montage affiche un carton « À vous » sans voix, suivi de l'emplacement de la prise D5.

## 7. Captures de référence F01-01 : points visibles

Les deux captures officielles montrent la barre de formule agrandie (environ 200 px de haut) et le Verrouillage
du défilement actif (« Arrêt défil. » / « Scroll Lock » dans la barre d'état), déjà relevés dans la PR #23.
Elles sont utilisées telles quelles. Pour les prises vidéo à venir : barre de formule à sa hauteur normale,
Arrêt défil. désactivé.

## 8. Mention Microsoft

La politique Microsoft sur les captures d'écran demande la mention « Used with permission from Microsoft. »,
présente sur l'écran de fin de chaque vidéo. Le fil des fiches signale que cette politique limite aussi les
modifications des captures ; dans les vidéos, les captures ne sont que mises à l'échelle, et les encadrés sont
dessinés par-dessus. À confirmer par John.

## 9. Relevés pendant le montage v01 (captures des fiches)

- **F01-02** : la zone de nom de la capture n'affiche pas « A1:B2 ». La sélection A1:B2 est montrée par un schéma
  marqué « Schéma — illustration, pas une capture d'Excel ».
- **F01-03** : la voix dit « feuille Donnees » / « Donnees worksheet », mais les captures montrent la feuille
  Ventes / Sales. Texte de la voix laissé tel quel, à trancher.
- **F01-03 EN** : la capture anglaise montre « Pen », le script anglais dit « Stylo ». Laissé tel quel.
- **F01-05** : la capture d'ajustement automatique montre le chemin Format > Ajuster la largeur ; le
  double-clic sur le bord de l'en-tête n'est que montré du doigt (étiquette « Ou : Format > Ajuster la largeur »).
- **F01-05** : la conversion en tableau (Insertion > Tableau, Ctrl+T) n'a pas de capture ; elle passe par un
  carton texte.
- **Durées** : les vidéos v01 durent de 1 min 15 à 2 min, au lieu des 4 à 5 min visés par les packs : le texte des
  scripts n'a pas été allongé (contenu pédagogique, décision de John).
- **Règles de la chaîne ACTU-BASICS** (résumé avant la clôture, appel à liker / commenter / s'abonner avec une
  question au public, tutoiement en français dans la clôture) : les packs Niveau 1 ne les prévoient pas. Seule
  F01-01 a un récapitulatif. Non ajouté sans l'accord de John, car c'est du contenu.

## 10. Prises réelles EN (6/12/2026, sur le PC de John)

- Les 11 schémas de l'édition anglaise sont remplacés par 21 prises faites dans Excel (anglais), rangées dans
  `prises/en/` ; Excel a été mis temporairement au point décimal, puis rétabli.
- **F01-06 EN** : ~~prise sur une feuille neuve sans €~~ — refaite le 6/12 (demande de John) sur une feuille
  nommée « Calculs », montants au format €4.90, €58.80, €64.68 : conforme à la voix.
- **F01-04 EN** : après le format Pourcentage, la barre de formule affiche 15% (Excel l'affiche ainsi) ; la valeur
  stockée reste 0.15, comme le dit la voix.
- Édition française : prises faites le même jour (voir section 11).

## 11. Prises réelles FR (6/12/2026, sur le PC de John)

- Excel a été passé temporairement en affichage français pour ces prises, puis remis sur « Identique à Microsoft
  Windows [Anglais] » (le changement prend effet au prochain redémarrage d'Excel).
- Les 11 schémas de l'édition française sont remplacés par 21 prises réelles, rangées dans `prises/fr/`.
- Prises faites sur des feuilles neuves (Feuil1 à Feuil5, classeurs Classeur1 et Classeur2), pas sur des feuilles
  nommées « Données » ; **F01-06 FR** refaite (demande de John) sur une feuille « Calculs » au format Monétaire :
  4,90 €, 58,80 €, 64,68 €, conforme à la voix.
- L'indicateur « Verr. maj. » (verrouillage des majuscules) est visible dans la barre d'état des prises FR F01-01 à
  F01-05 (sans effet sur le contenu) ; il est éteint sur les prises F01-06 refaites.
- Les colonnes sont plus larges en FR (police Body Font) : `prises_reelles.py` a une géométrie par langue.

## 12. Contrôle éditorial des vidéos publiées (6/12/2026, issue #50)

Narration comparée à l'image des vidéos en ligne (run 47637442790). Aucune correction faite : à arbitrer par John.

- **F01-03 FR**, vers 1:15–1:28 : la voix dit « dans la feuille Donnees, retrouvons la ligne Liège et Stylo » ;
  l'écran montre l'onglet **Ventes** (ligne Liège / Stylo bien présente).
- **F01-03 EN**, vers 1:10–1:23 : la voix dit « on the Donnees worksheet, find the Liège and Stylo row » ; l'écran
  montre l'onglet **Sales** et le produit **Pen**. Les données affichées sont bien en anglais ; seule la narration
  est en écart.
- **F01-05 FR** : vouvoiement (« Cliquez », « placez le curseur ») ; les autres vidéos disent « nous » et l'accueil
  tutoie. La conversion en tableau n'est montrée que par un carton (point déjà relevé en section 9).
- **F01-06 EN** : la voix et l'écran disent « Calculs », nom d'onglet français, comme la fiche anglaise.
- **Classeur** : il n'existait qu'en français. Un classeur et un CSV anglais jumeaux sont proposés
  (`Actu-Basics-Excel-Level1.xlsx`, `sales_fictional.csv` : feuilles Read me, Sales, Calculations, Exercises,
  Solutions ; Branch, Product, Pen…), générés par `scripts/build_workbook_en.py` à partir du classeur français.
  Les noms suivent les captures anglaises (onglet Sales). Le classeur français garde l'onglet `Donnees` alors que
  ses captures montrent `Ventes` : à trancher.
- Les autres vidéos restent « à vérifier » jusqu'à un visionnage complet ; aucune n'est validée éditorialement.

## 13. Accents et orthographe (6/12/2026, demande de JG)

JG : les mots sans accent (« Donnees ») sont mal lus par la voix off. Relevé automatique (dictionnaire français)
des narrations, sous-titres, leçons, fiches, classeur et CSV français. Les narrations sont accentuées partout, sauf
le nom d'onglet `Donnees`. Corrections :

- classeur français : onglets `Donnees` → `Ventes` (nom visible dans les captures), `Corrige` → `Corrigé` ;
  en-tête `Quantite` → `Quantité` (classeur et `ventes_fictives.csv`) ; textes du classeur, leçons, fiches,
  page Pratique et documentation alignés ;
- F01-03 FR : « dans la feuille Ventes » ; F01-03 EN : « on the Sales worksheet, find the Liège and Pen row » ;
- projet Niveau 1 : `Synthese` → `Synthèse`.

## 14. Décision de John (6/12/2026)

F01-05 FR (vouvoiement) et F01-06 EN (onglet « Calculs ») restent tels quels. Les 14 vidéos v01 sont validées par John.
