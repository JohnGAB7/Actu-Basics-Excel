"""Fiches résumés FR et EN du Niveau 9 : définition et « À retenir » lus dans les timelines, formules, erreur fréquente, exercices.

    python3 ecrire_fiches.py   (depuis ce dossier) → fiche-resume-fr.md et fiche-resume-en.md
"""
import yaml, re
from pathlib import Path
OUT=Path(__file__).resolve().parent   # copie aussi dans la bibliothèque : actu-basics-excel/niveau-9-simulation-finance/
T={"fr":{"titre":"# Fiche résumé — Excel Niveau 9 : simulation et calculs financiers",
 "noms":["VA, VC, VPM et TAUX","VAN, TRI et tableau d'amortissement","La valeur cible","Tables de données et scénarios","Le Solveur","ALEA et Monte-Carlo"],
 "D":"**Définition.**","R":"**À retenir.**","F":"**Formules.**","E":"**Erreur fréquente.**","intro":["Voici d'abord la définition. ","Ce qu'il faut retenir. "],
 "formules":["VC = VA × (1 + i)ⁿ · VA d'une rente = R × (1 − (1 + i)⁻ⁿ) ÷ i · VPM = VA × i ÷ (1 − (1 + i)⁻ⁿ). Exemples de la vidéo : =VC(3%;5;0;-10000) = 11 592,74 ; =VA(4%;10;-2000) = 16 221,79 ; =VPM(6%/12;48;20000) = −469,70 ; =TAUX(48;-480;20000) = 0,59 % par mois, soit 7,12 % par an.",
  "VAN = Σ Fₜ ÷ (1 + i)ᵗ, flux de l'année 0 ajouté hors de la fonction : =VAN(8%;B3:B6)+B2 = 4 017,99. Le TRI est le taux qui annule la VAN : =TRI(B2:B6) = 11,62 %. Amortissement : intérêts = capital restant × taux, capital remboursé = annuité − intérêts (annuité 2 820,12 ; première ligne 500 / 2 320,12 / 7 679,88).",
  "Données, Analyse de scénarios, Valeur cible : cellule à définir (qui contient une formule), valeur à atteindre, cellule à modifier (une valeur). Seuil de rentabilité 90 000 ; montant empruntable pour 400 € par mois : 17 032,13 ; taux : 3,71 %. Référence circulaire voulue (frais de 2 % du montant emprunté) : Fichier, Options, Formules, Activer le calcul itératif ; 20 000 → 20 400 → 20 408 → 20 408,16 = 20 000 ÷ 0,98.",
  "Table à une entrée : la formule en haut de la colonne de résultats, les valeurs à tester dessous, Données, Analyse de scénarios, Table de données, cellule d'entrée en colonne. Table à deux entrées : la formule dans le coin, une entrée en ligne, une en colonne. Gestionnaire de scénarios : 17 000, 8 000 et −7 000.",
  "Cellule objectif, Max ou Min, cellules variables, contraintes, méthode du simplexe pour un modèle linéaire. Placement : 300 000 en actions, rendement 42 000. Mélange entier : 26 Auto et 41 Habitation, marge 6 810 (solution continue 26,43 / 40,71 = 6 835,71).",
  "=ALEA() uniforme sur [0 ; 1[ · =ALEA.ENTRE.BORNES(1;6) · =LOI.NORMALE.INVERSE.N(ALEA();500000;80000) tirage normal. Mille années simulées : moyenne 500 415, réserve =CENTILE.INCLURE(B2:B1001;0,995) = 706 175 (théorie 706 066)."],
 "erreurs":["Taux annuel avec des périodes mensuelles : 1 277,95 au lieu de 469,70. Le taux et le nombre de périodes sont toujours dans la même unité.",
  "Mettre l'année 0 dans la fonction VAN, =VAN(8%;B2:B6) : 3 720,36 au lieu de 4 017,99. VAN actualise dès la première valeur.",
  "Mettre une formule dans la cellule à modifier : « La cellule doit contenir une valeur. »",
  "Choisir une cellule d'entrée hors de la feuille de la table : « Référence de cellule d'entrée non valide. »",
  "Oublier la contrainte « entier » : 26,43 contrats n'existe pas.",
  "Les tirages changent à chaque calcul : on fige par Copier, Collage spécial, Valeurs."],
 "exo":"## Exercices et projet",
 "exos":["1. =VC(2%;8;0;-5000) = 5 858,30 ; =VPM(4,8%/12;36;15000) = −448,22.",
  "2. =VAN(10%;B3:B5)+B2 = −157,78 ; TRI = 9,70 % : projet refusé (TRI sous 10 %).",
  "3. Valeur cible : montant empruntable pour 400 € par mois sur 36 mois à 4,8 % = 13 386,35 (contrôle =VA(0,4%;36;-400)).",
  "4. Table à une entrée sur le taux : 1 % → 5 414,28 ; 2 % → 5 858,30 ; 3 % → 6 333,85.",
  "5. Solveur, au moins 40 % en obligations : 300 000 en actions, 200 000 en obligations, rendement 24 000.",
  "6. =LOI.NORMALE.INVERSE.N(0,5;200;30) = 200,00 ; (0,9 ; 200 ; 30) = 238,45 ; =ALEA.ENTRE.BORNES(1;4) donne 1, 2, 3 ou 4.",
  "Projet : mille années de sinistres =LOI.NORMALE.INVERSE.N(ALEA();500000;80000), figées par Collage spécial Valeurs ; moyenne, réserve à 99,5 % et marge de sécurité 205 760 ; puis valeur cible sur les primes pour un résultat moyen nul : 625 519."],
 "pied":"Données fictives · Actu-Basics Assurance est une entreprise fictive. Le Solveur est un complément d'Excel à activer (Fichier, Options, Compléments)."},
"en":{"titre":"# Summary sheet — Excel Level 9: simulation and financial calculations",
 "noms":["PV, FV, PMT and RATE","NPV, IRR and amortization table","Goal Seek","Data tables and scenarios","Solver","RAND and Monte Carlo"],
 "D":"**Definition.**","R":"**Key points.**","F":"**Formulas.**","E":"**Common mistake.**","intro":["Here is the definition first. ","Here are the key points. "],
 "formules":["FV = PV × (1 + i)ⁿ · PV of an annuity = R × (1 − (1 + i)⁻ⁿ) ÷ i · PMT = PV × i ÷ (1 − (1 + i)⁻ⁿ). Examples from the video: =FV(3%,5,0,-10000) = 11,592.74; =PV(4%,10,-2000) = 16,221.79; =PMT(6%/12,48,20000) = −469.70; =RATE(48,-480,20000) = 0.59% a month, 7.12% a year.",
  "NPV = Σ Fₜ ÷ (1 + i)ᵗ, with the year 0 flow added outside the function: =NPV(8%,B3:B6)+B2 = 4,017.99. IRR is the rate that makes NPV zero: =IRR(B2:B6) = 11.62%. Amortization: interest = balance × rate, principal repaid = payment − interest (payment 2,820.12; first row 500 / 2,320.12 / 7,679.88).",
  "Data, What-If Analysis, Goal Seek: set cell (holds a formula), to value, by changing cell (a value). Break-even 90,000; amount you can borrow for €400 a month: 17,032.13; rate: 3.71%. Intended circular reference (fees of 2% of the amount borrowed): File, Options, Formulas, Enable iterative calculation; 20,000 → 20,400 → 20,408 → 20,408.16 = 20,000 ÷ 0.98.",
  "One-variable table: the formula at the top of the result column, the values to test below, Data, What-If Analysis, Data Table, column input cell. Two-variable table: the formula in the corner, one input in a row, one in a column. Scenario Manager: 17,000, 8,000 and −7,000.",
  "Objective cell, Max or Min, variable cells, constraints, Simplex method for a linear model. Investment: 300,000 in stocks, return 42,000. Integer mix: 26 Car and 41 Home, margin 6,810 (continuous solution 26.43 / 40.71 = 6,835.71).",
  "=RAND() uniform on [0, 1) · =RANDBETWEEN(1,6) · =NORM.INV(RAND(),500000,80000) a normal draw. A thousand simulated years: mean 500,415, reserve =PERCENTILE.INC(B2:B1001,0.995) = 706,175 (theory 706,066)."],
 "erreurs":["Annual rate with monthly periods: 1,277.95 instead of 469.70. The rate and the number of periods are always in the same unit.",
  "Putting year 0 inside the NPV function, =NPV(8%,B2:B6): 3,720.36 instead of 4,017.99. NPV discounts from the first value.",
  "A formula in the by changing cell: “Cell must contain a value.”",
  "An input cell outside the table's sheet: “Input cell reference is not valid.”",
  "Forgetting the integer constraint: 26.43 policies do not exist.",
  "The draws change at every calculation: freeze them with Copy, Paste Special, Values."],
 "exo":"## Exercises and project",
 "exos":["1. =FV(2%,8,0,-5000) = 5,858.30; =PMT(4.8%/12,36,15000) = −448.22.",
  "2. =NPV(10%,B3:B5)+B2 = −157.78; IRR = 9.70%: project rejected (IRR below 10%).",
  "3. Goal Seek: amount you can borrow for €400 a month over 36 months at 4.8% = 13,386.35 (check =PV(0.4%,36,-400)).",
  "4. One-variable table on the rate: 1% → 5,414.28; 2% → 5,858.30; 3% → 6,333.85.",
  "5. Solver, at least 40% in bonds: 300,000 in stocks, 200,000 in bonds, return 24,000.",
  "6. =NORM.INV(0.5,200,30) = 200.00; (0.9, 200, 30) = 238.45; =RANDBETWEEN(1,4) gives 1, 2, 3 or 4.",
  "Project: a thousand years of claims =NORM.INV(RAND(),500000,80000), frozen with Paste Special Values; mean, 99.5% reserve and safety margin 205,760; then Goal Seek on premiums for a zero average result: 625,519."],
 "pied":"Fictional data · Actu-Basics Insurance is a fictional company. Solver is an Excel add-in to turn on (File, Options, Add-ins)."}}
for lg,t in T.items():
    L=[t["titre"],""]
    for k in range(1,7):
        s={x['id']:x for x in yaml.safe_load(open(OUT/f'lecon-{k}-{lg}.yaml'))['sequences']}
        d=s[f'l{k}-definition']['voix'].replace(t["intro"][0],"",1).strip()
        r=s[f'l{k}-retenir']['voix'].replace(t["intro"][1],"",1).strip()
        L+= [f"## {k}. {t['noms'][k-1]}","",f"{t['D']} {d}","",f"{t['F']} {t['formules'][k-1]}","",f"{t['E']} {t['erreurs'][k-1]}","",f"{t['R']} {r}",""]
    L+=[t["exo"],""]+t["exos"]+["",t["pied"],""]
    (OUT/f"fiche-resume-{lg}.md").write_text("\n".join(L),encoding="utf-8")
print("ok")
