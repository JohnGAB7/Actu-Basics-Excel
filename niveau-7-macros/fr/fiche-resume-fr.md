# Fiche-résumé — Excel Niveau 7 : les macros

## 1. Enregistrer une macro

**Définition.** Une macro est une suite d'actions enregistrée, qu'Excel peut rejouer en un seul clic. On l'enregistre dans l'onglet Développeur, avec le bouton Enregistrer une macro, puis Arrêter l'enregistrement. Pendant ce temps, Excel écrit chaque geste en code, dans le langage Visual Basic pour Applications. Pour rejouer la macro, on passe par Affichage, puis Macros, ou par son raccourci. Et pour la garder, le classeur doit être enregistré comme classeur prenant en charge les macros.

**À retenir.** On affiche l'onglet Développeur, on clique sur Enregistrer une macro, on fait les gestes, puis on clique sur Arrêter. On donne un nom en un seul mot, qui commence par une lettre. Le code se trouve dans un module de l'éditeur Visual Basic. Et on enregistre toujours le classeur en .xlsm.

## 2. Les références relatives

**Définition.** Par défaut, l'enregistreur note des adresses fixes, par exemple la cellule D2. La macro agit alors toujours sur les mêmes cellules. Si on active le bouton Utiliser les références relatives, dans l'onglet Développeur, l'enregistreur note plutôt des déplacements à partir de la cellule active, avec Offset, un nombre de lignes puis un nombre de colonnes. La macro agit alors là où se trouve le curseur.

**À retenir.** En absolu, la macro revient toujours aux mêmes cellules. En relatif, elle part de la cellule active. Offset compte d'abord les lignes, puis les colonnes, et le bas et la droite sont positifs. On active le bouton Utiliser les références relatives avant d'enregistrer les gestes.

## 3. Lire le code dans l'éditeur

**Définition.** Le raccourci Alt et F11 ouvre l'éditeur Visual Basic, où le code est rangé dans des modules. Une macro est une procédure, qui commence par Sub suivi de son nom, et se termine par End Sub. Entre les deux, chaque ligne est une instruction, et Excel les lit de haut en bas. Une instruction suit souvent le même modèle, un objet, un point, une propriété, puis le signe égal et la nouvelle valeur.

**À retenir.** Alt et F11 ouvre l'éditeur, et le code se trouve dans un module. Une macro va de Sub à End Sub, avec une instruction par ligne. Une instruction donne une valeur à la propriété d'un objet, et l'apostrophe commence un commentaire. F8 exécute pas à pas, et le code s'écrit en anglais.

## 4. Modifier le code

**Définition.** Range, suivi d'une adresse entre guillemets, désigne une cellule par son adresse, par exemple C2. Cells désigne la même cellule par son numéro de ligne, puis son numéro de colonne. Cells deux, trois, c'est la ligne deux et la colonne trois, donc C2. La propriété Value lit ou écrit le contenu d'une cellule. Une variable garde une valeur pendant la macro, et on la déclare avec Dim. Enfin, MsgBox affiche un message à l'écran.

**À retenir.** Range avec une adresse, ou Cells avec la ligne puis la colonne, désignent la même cellule. Value lit et écrit le contenu, et les décimales s'écrivent avec un point. On déclare une variable avec Dim, et l'esperluette colle du texte et un nombre. Enfin, une macro écrit des valeurs, qu'il faut relancer si les données changent.

## 5. Boucles et conditions

**Définition.** Une boucle For répète des instructions. Avec For i égal deux jusqu'à six, puis Next i, la variable i prend les valeurs deux, trois, quatre, cinq et six. Une condition If choisit entre deux chemins. Si la condition est vraie, Excel exécute la partie Then, sinon la partie Else, jusqu'à End If. Dans une boucle, Cells i, trois désigne une cellule différente à chaque tour. Et une ligne de code permet de trouver la dernière ligne remplie, pour que la boucle s'adapte au nombre de contrats.

**À retenir.** Une boucle For va de la ligne deux jusqu'à la dernière, puis Next. Une condition If, Then, Else, End If choisit pour chaque ligne. Avec Cells i, la cellule change à chaque tour. Et la dernière ligne remplie se calcule, pour que la macro serve tous les mois.

## 6. Bouton et sécurité

**Définition.** Pour lancer une macro d'un clic, on dessine une forme avec Insertion, puis Formes, et on fait un clic droit sur la forme, puis Affecter une macro. À l'ouverture d'un classeur .xlsm, une barre jaune indique que les macros sont désactivées, avec le bouton Activer le contenu. Pour un fichier venu d'Internet, une barre rouge indique que les macros sont bloquées. Enfin, Contrôle et Z n'annule pas une macro, il faut donc enregistrer le classeur avant de la lancer.

**À retenir.** Pour un bouton, on dessine une forme, puis clic droit et Affecter une macro. On active le contenu seulement pour une source de confiance. Une barre rouge signale des macros bloquées dans un fichier venu d'Internet. Et on pense à enregistrer avant de lancer une macro.
## Exercices et projet

1. Noms de macro : « Mise en forme » non (espace), MiseEnForme oui, 1Total non (chiffre au début), Total_Mois oui ; classeur .xlsm.
2. Macro relative lancée trois fois depuis D3 : Vérifié en D3, D4 et D5 ; curseur en D6.
3. Procédure Titre : 3 instructions exécutées (Sub, End Sub et le commentaire n'en sont pas) ; A1 = Contrats 2026, gras, taille 14.
4. Cells(3, 3) = C3 = 2 400 et Cells(6, 3) = C6 = 1 000 ; C8 = 3 400 ; message « Primes du Sud : 3400 ».
5. derniere = 7, six tours (i de 2 à 7) ; Petit, Gros, Petit, Gros, Petit, Gros ; trois Gros (seuil 1 500 €).
6. Effacer : enregistrer avant ; classeur du service : activer le contenu ; pièce jointe inconnue : ne pas activer ; un clic : forme + Affecter une macro.

Projet : macro RapportMensuel. En-têtes A1:D1 en gras ; derniere = 7 ; commissions 120, 288, 80, 192, 100 et 240 (12 % si la prime atteint 1 500 €, sinon 10 %) ; total = 1 020, affiché par MsgBox ; la macro est affectée à un bouton.

*Données fictives : Actu-Basics Assurance est une entreprise fictive.*
