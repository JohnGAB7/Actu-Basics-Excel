# Niveau 9 — Simulation et calculs financiers : fiche de conception

Écrite le 27/12/2026 selon la compétence `concevoir-une-video` (DEC-134 du dépôt Actu-Basics). Le rendu attend que le
stock Excel prêt redescende à 10 vidéos (DEC-115) ; l'écriture se fait maintenant.

## Ancrage

- **Compétence** : à la fin, tu sais calculer une valeur actuelle, une valeur capitalisée, une mensualité, un taux, une
  VAN et un TRI dans Excel, construire un tableau d'amortissement, faire parler un modèle (valeur cible, tables de
  données, scénarios, Solveur) et simuler un risque par la méthode de Monte-Carlo pour estimer une réserve.
- **Ancrages** : SOA examen FM (Financial Mathematics) : valeur temps de l'argent, rentes certaines, prêts et
  amortissement, VAN et TRI ; Microsoft MO-211 (Excel Expert) : analyse de scénarios, valeur cible, tables de données,
  Solveur, fonctions financières ; cours de mathématiques financières de baccalauréat (ACT-1001 ou équivalent) ;
  simulation : SOA examen ATPA et cours de méthodes numériques.
- **Prérequis** (Niveaux 1 à 8) : références absolues et relatives (N1), formules et recopie (N1-N2), SI (N2), noms et
  tableaux structurés (N4), LET (N8), graphiques (N3), NB.SI et MOYENNE (N2-N3).
- **Ordre changé par rapport au programme proposé** : les fonctions financières passent en premier, pour que la valeur
  cible, les tables de données et le Solveur s'appliquent à des modèles déjà compris (rien n'est utilisé avant d'être
  enseigné).
- **Question d'examen (accroche)** : « Un emprunt de 20 000 € sur 48 mois à 6 % par an. Quelle mensualité ? Et
  combien peut-on emprunter si l'on ne peut payer que 400 € par mois ? » Réponses : 469,70 € et 17 032,13 €.

## Les six leçons (carte de conception)

| Leçon | Définition | Signature visuelle | Démonstration | Exemples | Erreur fréquente |
|---|---|---|---|---|---|
| 1. VA, VC, VPM, TAUX | taux par période, nombre de périodes, convention de signe | solde qui grandit ligne à ligne (× 1,03), flux actualisés | VC = VA × (1 + i)ⁿ ; rente : (1 − (1 + i)⁻ⁿ) / i | 10 000 € à 3 % sur 5 ans = 11 592,74 ; rente 2 000 € × 10 ans à 4 % = 16 221,79 ; prêt 20 000 € / 48 mois / 6 % = 469,70 ; TAUX(48;-480;20000) = 0,593 % par mois (7,12 % par an) | taux annuel non divisé par 12 : 1 277,95 au lieu de 469,70 |
| 2. VAN, TRI, amortissement | VAN = Σ Fₖ / (1 + r)ᵏ − I₀ ; TRI : taux qui annule la VAN | colonnes des flux, puis flux actualisés ; tableau d'amortissement rempli ligne à ligne | intérêt = solde × taux, capital = annuité − intérêt | projet −50 000 puis 15 000, 18 000, 20 000, 12 000 à 8 % : VAN 4 017,99, TRI 11,62 % ; prêt 10 000 € à 5 % sur 4 ans, annuité 2 820,12 | flux de l'année 0 mis dans VAN : 3 720,36 au lieu de 4 017,99 |
| 3. Valeur cible | trouver l'entrée qui donne une sortie voulue | boîte Valeur cible, cellule qui change | la formule inverse quand elle existe (contrôle) | seuil de rentabilité : primes 90 000 € ; montant empruntable pour 400 €/mois : 17 032,13 € ; taux pour passer de 10 000 à 12 000 en 5 ans : 3,71 % ; exemple 4, référence circulaire voulue et calcul itératif (frais de 2 % du prêt : 20 408,16 €), ajouté après le contrôle face au MO-211 | cellule à modifier qui contient une formule |
| 4. Tables de données, scénarios | table à une ou deux entrées ; scénarios nommés | grille des mensualités qui se remplit | — | VPM selon 4 taux ; grille taux × durée (36, 48, 60 mois) ; trois scénarios de sinistres | cellule d'entrée en ligne au lieu de colonne |
| 5. Solveur | objectif, cellules variables, contraintes, méthode | boîte Solveur, contraintes ajoutées une à une | sommets de la région admissible vérifiés | placement 1 000 000 € avec au plus 30 % d'actions : 42 000 € ; agents : 30 Auto et 40 Habitation, marge 7 200 € | variables non contraintes à être positives |
| 6. ALEA, Monte-Carlo | ALEA, ALEA.ENTRE.BORNES, LOI.NORMALE.INVERSE.N | histogramme des 1 000 années qui prend forme | inverse de la fonction de répartition : u uniforme donne x de loi normale | dé simulé ; sinistres annuels de loi normale (500 000 ; 80 000) ; réserve au centile 99,5 % (théorie 706 066 €) | comparer des tirages qui changent à chaque recalcul |

Projet : simuler 1 000 années de sinistres d'Actu-Basics Assurance (entreprise fictive), estimer la réserve à 99,5 %,
puis trouver par valeur cible la prime qui couvre la moyenne des sinistres et les frais.

Jumeau interactif proposé au fil du site : le tableau d'amortissement (taux et durée réglables) et l'histogramme de
Monte-Carlo (nombre de tirages réglable), avec les mêmes exemples chiffrés.
