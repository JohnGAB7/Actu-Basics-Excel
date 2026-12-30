# Fiche résumé — Excel Niveau 8 : les formules modernes

## 1. SI.CONDITIONS et SI.MULTIPLE

**Définition.** La fonction SI.CONDITIONS reçoit des paires, un test puis la valeur à renvoyer si ce test est vrai. Excel teste les paires dans l'ordre, et le premier test vrai l'emporte. On termine souvent par le test VRAI, qui est toujours vrai, pour donner une valeur par défaut. La fonction SI.MULTIPLE, elle, prend une expression et la compare à une liste de valeurs, chacune avec son résultat, puis un résultat par défaut. Dans les deux cas, il n'y a qu'un seul jeu de parenthèses, au lieu de plusieurs SI imbriqués.

**À retenir.** SI.CONDITIONS reçoit des paires, un test puis une valeur, et le premier test vrai l'emporte. On écrit les tests du plus strict au plus large, et on finit par VRAI pour la valeur par défaut. SI.MULTIPLE compare une expression à une liste, avec un résultat par défaut. Et on n'a plus besoin de SI imbriqués.

## 2. SIERREUR et SI.NON.DISP

**Définition.** La fonction SIERREUR calcule une valeur, et si cette valeur est une erreur, quelle qu'elle soit, elle la remplace par ce qu'on lui donne. La fonction SI.NON.DISP est plus précise. Elle remplace seulement l'erreur #N/A, que les fonctions de recherche renvoient quand la valeur cherchée n'est pas trouvée. Avec SI.NON.DISP, les autres erreurs restent visibles, et une formule mal écrite se voit tout de suite.

**À retenir.** SIERREUR remplace toutes les erreurs, et SI.NON.DISP seulement l'erreur #N/A. Pour une recherche, on préfère SI.NON.DISP, car une faute de formule doit rester visible. Et on remplace une erreur par un texte clair, jamais par un faux zéro qui fausse les calculs.

## 3. LET

**Définition.** La fonction LET reçoit des paires, un nom puis sa valeur, et enfin un calcul qui utilise ces noms. Chaque valeur est calculée une seule fois, même si son nom revient plusieurs fois. Un nom peut servir dans les valeurs suivantes. Et le dernier argument est toujours le calcul que la formule renvoie.

**À retenir.** LET reçoit des paires, un nom et sa valeur, puis le calcul final. Chaque nom est calculé une fois et réutilisé partout. Pour vérifier une étape, on remplace un moment le calcul final par un nom. Et on n'oublie jamais le dernier argument.

## 4. Matrices dynamiques avancées

**Définition.** Ces fonctions renvoient un tableau entier, qui se déverse sur plusieurs cellules, comme FILTRE et TRIER au Niveau 4. SEQUENCE crée une suite de nombres, avec un nombre de lignes, de colonnes, un début et un pas. CHOISIRCOLS garde seulement certaines colonnes d'un tableau. PRENDRE garde les premières lignes. Et ASSEMB.V empile plusieurs tableaux les uns sous les autres.

**À retenir.** SEQUENCE crée une suite de nombres. CHOISIRCOLS garde des colonnes, et PRENDRE garde les premières lignes. ASSEMB.V empile des tableaux. On lit les formules emboîtées de l'intérieur, et on laisse libre la zone de déversement.

## 5. SOMMEPROD

**Définition.** SOMMEPROD reçoit plusieurs plages de même taille. Elle multiplie les valeurs ligne par ligne, puis additionne tous les produits. Un test sur une plage, par exemple les régions égales à Nord, donne vrai ou faux pour chaque ligne, que le calcul traite comme un ou zéro. En multipliant des tests, on applique plusieurs conditions à la fois.

**À retenir.** SOMMEPROD multiplie ligne par ligne, puis additionne. Un test sur une plage vaut un ou zéro, et sert de condition. On multiplie les tests pour cumuler les conditions. Et toutes les plages ont la même taille.

## 6. LAMBDA et fonctions nommées

**Définition.** La fonction LAMBDA crée une fonction personnalisée. Elle reçoit des noms de paramètres, puis un calcul qui les utilise. Pour la tester, on écrit les valeurs des paramètres entre parenthèses, juste après. Puis on lui donne un nom dans l'onglet Formules, avec le Gestionnaire de noms. Ensuite, on l'utilise dans tout le classeur, comme une fonction d'Excel.

**À retenir.** LAMBDA crée ta propre fonction, avec des paramètres puis un calcul. On la teste avec des valeurs entre parenthèses, puis on va la nommer dans le Gestionnaire de noms. Seule dans une cellule, sans valeur, elle renvoie #CALC!.

## Exercices et projet

1. Tranches et coefficients : 19 ans Jeune, 30 ans Adulte, 60 ans Senior (60 < 60 est faux), 75 ans Senior ; coefficients Est 1, Nord 1,1, Sud 0,9, Ouest 1.
2. Ratio 300 / 0 : #DIV/0!, SIERREUR ; code VIE absent : #N/A, SI.NON.DISP ; RECHERCHX : #NOM?, corriger la formule.
3. =LET(t;C2*1,5;f;t*0,1;t+f) avec C2 = 1 200 : t = 1 800, f = 180, résultat 1 980.
4. =PRENDRE(TRIER(CHOISIRCOLS(Contrats;1;3);2;1);2) : P-505 900 €, P-503 960 €.
5. =SOMMEPROD((D2:D6="Santé")*C2:C6) = 2 670 ; =SOMMEPROD((B2:B6="Nord")*(D2:D6="Santé")*C2:C6) = 1 320.
6. MARGE = LAMBDA(prime;sinistres;prime-sinistres) : 600, 600, −200 ; la LAMBDA seule renvoie #CALC!.
Projet : PRIME = LAMBDA(age;region;base;LET(ca;SI.CONDITIONS(age<25;1,3;age<60;1;VRAI;1,2);cr;SI.MULTIPLE(region;"Nord";1,1;"Sud";0,9;1);base*ca*cr)). Primes 1 430, 1 350, 960, 1 320, 900 ; Nord 2 750 € ; total 5 960 €.

Données fictives · Actu-Basics Assurance est une entreprise fictive. Fonctions de Microsoft 365 ou d'Excel 2021 et plus récents.
