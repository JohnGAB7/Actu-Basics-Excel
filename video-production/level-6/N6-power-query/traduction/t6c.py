from c6 import *
PQ = 'Power Query Editor · '
EPQ = 'Éditeur Power Query · '
tr('lecon-5', 'actu-basics-n6-lesson-5-en', {
 'l5-definition': {'texte': 'Appending stacks tables that have the same columns',
  'points': [('Home > Append Queries: the rows of the second table go below the first', 'mot:append'),
             ('Columns are matched by name, not by position', 'mot:name'),
             ('Get Data > From Folder: every file of the folder, stacked', 'mot:folder'),
             ('A new file in the folder comes in at the next refresh', 'mot:refresh')],
  'voix': "Let's start with the definition. Append Queries stacks tables that have the same columns. The rows of the second table "
          "go below those of the first. Power Query matches the columns by their name, not by their position. To stack "
          "every file of a folder, you use Get Data, From Folder. A new file dropped into that folder then comes in at the "
          "next refresh."},
 'l5-intuition': {'texte': 'Merging widens, appending lengthens',
  'points': [('Merging adds columns on the right', 'mot:right'), ('Appending adds rows below', 'mot:below')],
  'voix': "In plain words, merging and appending do not do the same thing. Merging adds columns on the right, as in lesson "
          "four. Appending adds rows below, to bring the months together in a single table."},
 'l5-exemple-1': {'bandeau_titre': 'Append two queries',
  'cues': {'mot:ajouter': 'mot:append', 'mot:dessous': 'mot:below', 'mot:sept': 'mot:seven'},
  'voix': "Here is a first example. You have two queries, January with four policies, and February with three policies. "
          "You click Append Queries, and choose January, then February. The February rows go below. The new table has "
          "seven rows, and its premiums make six thousand plus four thousand five hundred, so ten thousand five hundred euros."},
 'l5-exemple-2': {'bandeau_titre': 'Combine a folder',
  'cues': {'mot:combiner': 'mot:combine', 'mot:source.name': 'mot:source.name', 'mot:treize': 'mot:thirteen'},
  'voix': "Let's move on to the second example. The monthly files are stored in a folder, Policies 2026. You click Get "
          "Data, From Folder, and choose this folder. Power Query lists the three files. You click Combine and Transform "
          "Data. The first file is used as the sample, and its steps apply to all the others. The Source.Name column tells "
          "which file each row comes from. You get ten rows, and thirteen thousand four hundred euros of premium."},
 'l5-exemple-3': {'bandeau_titre': 'A new file every month',
  'cues': {'mot:actualiser': 'mot:refresh', 'mot:douze': 'mot:twelve'},
  'voix': "Here is the third example, the one that saves the most time. In early May, the April file arrives. You simply "
          "drop it into the Policies 2026 folder. In Excel, you click Refresh All, on the Data tab. Power Query replays "
          "every step. The table grows to twelve rows, with the two April policies. The total is thirteen thousand four "
          "hundred, plus one thousand one hundred, plus one thousand nine hundred, so sixteen thousand four hundred euros."},
 'l5-erreur': {'bandeau_titre': 'A different header',
  'cues': {'mot:null': 'mot:null', 'mot:renomme': 'mot:rename', 'mot:seize': 'mot:sixteen'},
  'voix': "Now here is the common mistake. In the April file, someone named the column Amount instead of Premium. Since "
          "Power Query matches columns by their name, it creates a separate Amount column. The April policies have null in "
          "the Premium column, and the total stays at thirteen thousand four hundred euros. The fix is simple. You correct "
          "the header of the file, or you rename Amount to Premium in the sample query. The total goes back up to sixteen "
          "thousand four hundred euros."},
 'l5-retenir': {'texte': 'One folder, identical files, one click',
  'points': [('Append Queries to stack two tables', 'mot:stack'), ('From Folder, then Combine and Transform', 'mot:combine'),
             ('Drop the new file, then Refresh All', 'mot:drop'), ('The same column names in every file', 'mot:names')],
  'voix': "Let's sum up this lesson. You use Append Queries to stack two tables. For a whole folder, you choose From Folder, "
          "then Combine and Transform. Every month, you just drop the new file, then click Refresh All. And every file must "
          "keep the same column names."},
}, {
 EPQ + 'requête Janvier, quatre lignes': PQ + 'January query, four rows',
 'Accueil > Ajouter des requêtes : Janvier, puis Février': 'Home > Append Queries: January, then February',
 'Les trois contrats de février viennent dessous': 'The three February policies go below',
 '6 000 + 4 500 = 10 500 €': '6,000 + 4,500 = €10,500',
 'Quatre lignes plus trois lignes, sept lignes': 'Four rows plus three rows, seven rows',
 "Obtenir des données > À partir d'un dossier : Contrats 2026": 'Get Data > From Folder: Policies 2026',
 "Combiner et transformer les données : le premier fichier sert d'exemple": 'Combine & Transform Data: the first file is the sample',
 'Une colonne Source.Name dit de quel fichier vient chaque ligne': 'A Source.Name column tells which file each row comes from',
 '6 000 + 4 500 + 2 900 = 13 400 €': '6,000 + 4,500 + 2,900 = €13,400',
 'Trois fichiers, une seule table de dix lignes': 'Three files, a single table of ten rows',
 'Le fichier 2026-04.csv est déposé dans le dossier': 'The file 2026-04.csv is dropped into the folder',
 'Données > Actualiser tout': 'Data > Refresh All',
 '13 400 + 1 100 + 1 900 = 16 400 €': '13,400 + 1,100 + 1,900 = €16,400',
 'Avril est entré sans rien refaire': 'April came in with nothing redone',
 "Dans le fichier d'avril, la colonne s'appelle Montant": 'In the April file, the column is called Amount',
 "Corriger l'en-tête du fichier, ou renommer Montant en Prime": 'Fix the header in the file, or rename Amount to Premium',
 'Les mêmes noms de colonnes dans tous les fichiers': 'The same column names in every file',
})
tr('lecon-6', 'actu-basics-n6-lesson-6-en', {
 'l6-definition': {'texte': 'A conditional column tests rules in order, a parameter stores a reusable value',
  'points': [('Add Column > Conditional Column: if… then… else', 'mot:conditional'),
             ('Rules are tested from top to bottom, the first true one wins', 'mot:wins'),
             ('Home > Manage Parameters: a named value used by the steps', 'mot:parameter'),
             ('Custom Column: one calculation per row, such as [Premium] × Rate', 'mot:custom')],
  'voix': "Let's start with the definition. A conditional column is created on the Add Column tab. You write rules of the form if, "
          "then, else. Power Query tests the rules from top to bottom, and the first true rule wins. A parameter is a named "
          "value, created with Manage Parameters, that the steps can use. Finally, a custom column computes one result per "
          "row, for example the premium multiplied by the rate."},
 'l6-intuition': {'texte': 'Business rules written only once',
  'points': [('Changing the rate in one place changes the whole calculation', 'mot:place'),
             ("The rule also applies to the following months' policies", 'mot:following')],
  'voix': "In plain words, you write the business rules only once. If the commission rate changes, you change it in a "
          "single place, and the whole calculation follows. And the same rule applies to the policies of the following months."},
 'l6-exemple-1': {'bandeau_titre': 'Classify with a conditional column',
  'cues': {'mot:conditionnelle': 'mot:conditional', 'mot:gros#2': 'mot:large#2', 'mot:compte': 'mot:count'},
  'voix': "Here is a first example. Management sorts the policies into three bands. You click Conditional Column, on the "
          "Add Column tab. First rule, if the premium is greater than or equal to two thousand, then Large. Second rule, if "
          "it is greater than or equal to one thousand, then Medium. Otherwise, the policy is Small. Policy P-302, at two thousand four "
          "hundred, is a large policy. You count two large, five medium and three small, which makes the ten policies."},
 'l6-exemple-2': {'bandeau_titre': 'A parameter for the rate',
  'cues': {'mot:personnalisée': 'mot:custom', 'mot:vingt': 'mot:twenty', 'mot:douze': 'mot:twelve'},
  'voix': "Let's move on to the second example. The advisors' commission is ten percent of the premium. First, you create a "
          "parameter, with Manage Parameters. You call it Rate, and give it the value zero point one zero. Then you add a "
          "custom column, the premium multiplied by Rate. For P-301, one thousand two hundred times zero point one zero gives "
          "one hundred twenty euros. In total, the commissions make one thousand three hundred forty euros. If the rate "
          "goes up to twelve percent, you only change the parameter, and the total becomes one thousand six hundred eight euros."},
 'l6-exemple-3': {'bandeau_titre': 'Everything recalculates',
  'cues': {'mot:actualiser': 'mot:refresh', 'mot:moyen#2': 'mot:medium#2', 'mot:sept': 'mot:seven'},
  'voix': "Here is the third example. The Summary query groups the policies by band, with their count and their "
          "commission. You drop the April file into the folder, then click Refresh All. P-311, at one thousand one hundred "
          "euros, and P-312, at one thousand nine hundred euros, fall into the Medium band. The Medium band grows to seven "
          "policies, and its commission to six hundred sixty, plus one hundred ten, plus one hundred ninety, so nine "
          "hundred sixty euros."},
 'l6-erreur': {'bandeau_titre': 'Rules in the wrong order',
  'cues': {'mot:jamais': 'mot:never', 'mot:monter': 'mot:up'},
  'voix': "Now here is the common mistake. The Medium rule was written before the Large rule. Policy P-302, at two "
          "thousand four hundred euros, is first tested with the Medium rule, which is true. Power Query stops there. The "
          "Large rule is therefore never reached, and you get zero large policies and seven medium ones. The fix is to "
          "click the Move Up arrow, to put the strictest rule first."},
 'l6-retenir': {'texte': 'Rules written once, recalculated at every refresh',
  'points': [('Conditional column: from the strictest rule to the broadest', 'mot:strictest'),
             ('A parameter for every value that may change', 'mot:change'), ('Custom column for a calculation per row', 'mot:row'),
             ('Refresh All recalculates everything', 'mot:recalculates')],
  'voix': "Let's sum up this lesson. In a conditional column, you write the rules from the strictest to the broadest. You "
          "create a parameter for every value that may change, such as a rate. A custom column computes one result per row. "
          "And Refresh All recalculates everything, new policies included."},
}, {
 EPQ + 'les dix contrats': PQ + 'the ten policies',
 'Si Prime ≥ 2 000 alors Gros · sinon si Prime ≥ 1 000 alors Moyen · sinon Petit': 'If Premium ≥ 2,000 then Large · else if Premium ≥ 1,000 then Medium · else Small',
 'La colonne Tranche est calculée pour chaque ligne': 'The Band column is computed for every row',
 'Gros : 2 · Moyen : 5 · Petit : 3 · 2 + 5 + 3 = 10': 'Large: 2 · Medium: 5 · Small: 3 · 2 + 5 + 3 = 10',
 'Chaque contrat a sa tranche': 'Every policy has its band',
 'Gérer les paramètres > Nouveau : Taux, nombre décimal, 0,10': 'Manage Parameters > New: Rate, decimal number, 0.10',
 'Colonne personnalisée : Commission = [Prime] × Taux': 'Custom Column: Commission = [Premium] × Rate',
 'Un calcul par ligne': 'One calculation per row',
 '1 200 × 0,10 = 120': '1,200 × 0.10 = 120',
 '13 400 × 0,10 = 1 340 € · avec 0,12 : 13 400 × 0,12 = 1 608 €': '13,400 × 0.10 = €1,340 · with 0.12: 13,400 × 0.12 = €1,608',
 'Le taux change à un seul endroit': 'The rate changes in one place only',
 'Requête Résumé, chargée dans une feuille': 'Summary query, loaded on a worksheet',
 "Fichier d'avril déposé · Données > Actualiser tout": 'April file dropped · Data > Refresh All',
 '660 + 110 + 190 = 960': '660 + 110 + 190 = 960',
 'Tranche et commission calculées pour avril aussi': 'Band and commission computed for April too',
 'La règle la plus large est en premier': 'The broadest rule comes first',
 "Flèche Monter : la règle la plus stricte d'abord": 'Move Up arrow: the strictest rule first',
 'De la règle la plus stricte à la plus large': 'From the strictest rule to the broadest',
})
fin()
