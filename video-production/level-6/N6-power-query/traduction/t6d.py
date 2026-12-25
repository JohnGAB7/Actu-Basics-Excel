from c6 import *
tr('ouverture', 'actu-basics-n6-opening-en', {
 'n6-00-titre': {'surtitre': 'ACTU-BASICS EXCEL · LEVEL 6 · FULL COURSE', 'titre': 'Excel Power Query', 'soustitre': '6 lessons, 6 solved exercises and a project'},
 'n6-01-accueil': {'surtitre': 'HELLO AND WELCOME', 'texte': 'All of Excel Level 6 in a single video',
  'points': [('Six lessons, with definitions and solved examples', 'mot:lessons'), ('Six exercises, from simple to exam style', 'mot:exercises'),
             ("A project, an insurer's automatic monthly report", 'mot:project')],
  'voix': "Hello and welcome to Actu-Basics! In this video, you will follow all of Excel Level 6, Power Query. There are six "
          "lessons, then six fully solved exercises, and finally a project, the automatic monthly report of an insurer."},
 'n6-02-accroche': {'bandeau_titre': 'Three files, one total per region', 'cues': {'mot:région': 'mot:region', "mot:d'avril": 'mot:april'},
  'voix': "Let's start with an exam question. Every month, the sales team sends a file of policies, with the advisor's code "
          "but without their region. The region sits in another workbook. What is the total premium of each region? And "
          "when the April file arrives, how do you redo the whole calculation without copying anything? Keep your method "
          "in mind. By the end of the video, you will do it in a single click."},
 'n6-03-programme': {'surtitre': 'WHAT YOU WILL LEARN', 'texte': 'Six lessons, then the exercises and the project',
  'detail': '1. Import with Power Query · 2. Clean the data · 3. Unpivot and pivot · 4. Merge queries · 5. Append and combine a folder · 6. Conditional columns and parameters',
  'voix': "Here is the plan of the video. First, you will learn to import a file with Power Query, then to clean the data. "
          "Next come unpivoting, merging two queries, combining a whole folder, and finally conditional columns and "
          "parameters. The examples follow the policies of Actu-Basics Insurance, a fictional company. The chapters are in "
          "the description, so go at your own pace."},
 'n6-04-prerequis': {'surtitre': 'BEFORE WE START', 'texte': 'This level builds on structured tables and PivotTables',
  'points': [('Structured tables from Level 3, PivotTables from Level 5', 'mot:structured'),
             ('Power Query is built into Excel 2016 and later, and Microsoft 365', 'mot:built'),
             ('On Mac, a recent Microsoft 365, with the same editor', 'mot:mac')],
  'voix': "Before we start, a word about what you need. This level builds on the structured tables of Level 3 and on the "
          "PivotTables of Level 5. Power Query has been built into Excel since version 2016, and into Microsoft 365. On "
          "Mac, you need a recent version of Microsoft 365, with the same editor."},
}, {'Quel est le total des primes de chaque région ?': 'What is the total premium of each region?',
    "Et comment l'obtenir chaque mois, sans rien recopier ?": 'And how do you get it every month, without copying?'})
CH = [('Import with Power Query', 'Data ready without copying', "Let's begin with the first chapter, Power Query. It imports a file and records every step, so you can redo everything in one click."),
 ('Clean the data', 'One piece of information per column', "You can import a file. The second chapter is about cleaning the data, so that every column is usable in calculations."),
 ('Unpivot and pivot', 'Long format first', "The columns are clean. The third chapter is about unpivoting a wide table into a long one, and going back again."),
 ('Merge queries', 'Complete a table through a key', "You can change the shape of a table. The fourth chapter is about merging two queries, to add the advisor and the region to every policy."),
 ('Append and combine a folder', 'Every month in a single table', "The tables now complete each other. The fifth chapter is about stacking the files of each month, and combining a whole folder into one query."),
 ('Conditional columns and parameters', 'Rules written only once', "Here is the last chapter before the exercises. Conditional columns and parameters let you write rules that recalculate on their own.")]
tr('chapitres', 'actu-basics-n6-chapters-en', {f'ch-0{i}': {'surtitre': f'CHAPTER {i} OF 6', 'titre': t, 'detail': d, 'voix': v} for i, (t, d, v) in enumerate(CH, 1)}, {})
P = 'Pause the video and work it out.'
tr('exercices', 'actu-basics-n6-exercises-en', {
 'ex-00-titre': {'surtitre': 'LAST STAGE', 'titre': 'Exercises and level project', 'detail': 'Six exercises from simple to exam style, then a full project'},
 'ex-00-methode': {'surtitre': 'METHOD', 'texte': 'Read the question, pause, work it out, then compare',
  'detail': 'Six graded exercises, then the Level 6 project. All the data is fictional.',
  'voix': "Now it is time for the exercises. There are six of them, from simple to exam style, then a project that answers "
          "the question from the start. They use the policies from the lessons. For each one, read the question, pause the "
          "video and work it out before you look at the solution."},
 'ex-01-enonce': {'bandeau_titre': 'A file that starts badly', 'cues': {'mot:pause': 'mot:pause'},
  'voix': "Let's start with the first exercise. You import the February file, and Power Query shows this preview. Which "
          "three steps must you apply, and in which order, to get a clean table? And what is the total premium? " + P},
 'ex-01-correction': {'bandeau_titre': 'Solution · remove, promote, set the type',
  'cues': {'mot:supprime': 'mot:remove', 'mot:en-têtes': 'mot:headers', 'mot:type': 'mot:type'},
  'voix': "Here is the solution. First, you remove one top row, the title of the export. Next, you use the first row as "
          "headers. Finally, you change the type of the premium to a number. The total is one thousand plus one thousand "
          "five hundred plus two thousand, so four thousand five hundred euros, as for the month of February."},
 'ex-02-enonce': {'bandeau_titre': 'The raw March export', 'cues': {'mot:pause': 'mot:pause'},
  'voix': "Let's move on to the second exercise, with the raw March export. Which transformations do you need to get a "
          "clean and usable table? How many rows will remain, and what will the total premium be? " + P},
 'ex-02-correction': {'bandeau_titre': 'Solution · clean, then set the type',
  'cues': {'mot:fractionne': 'mot:split', 'mot:doublon': 'mot:duplicate', 'mot:euro': 'mot:euro'},
  'voix': "Here is the solution. You split the Code-Product column at the hyphen, then capitalize each word of the "
          "products. You remove the blank row, then the duplicate of P-309. You replace the euro sign and the comma with "
          "nothing, and apply the whole number type. Three rows remain, for seven hundred plus one thousand three hundred "
          "plus nine hundred, so two thousand nine hundred euros."},
 'ex-03-enonce': {'bandeau_titre': 'From wide to long', 'cues': {'mot:pause': 'mot:pause'},
  'voix': "Here is the third exercise. You unpivot this table, by selecting Product then Unpivot Other Columns. How many "
          "rows do you get? Then you group by month, with the sum of the premiums. What are the three sums? " + P},
 'ex-03-correction': {'bandeau_titre': 'Solution · unpivot, then group',
  'cues': {'mot:sept': 'mot:seven', 'mot:janvier': 'mot:january', 'mot:mars': 'mot:march', 'mot:total': 'mot:total'},
  'voix': "Here is the solution. Three products times three months give nine cells, but the two blank cells produce no "
          "row. So you get seven rows. Grouping by month, January makes one thousand two hundred plus four thousand plus "
          "eight hundred, so six thousand. February makes four thousand five hundred, and March two thousand nine hundred. "
          "In total, thirteen thousand four hundred euros."},
 'ex-04-enonce': {'bandeau_titre': 'Complete through the code', 'cues': {'mot:pause': 'mot:pause'},
  'voix': "Here is the fourth exercise, exam style. You merge these policies with the advisors table, through the code, "
          "with a left outer join. Fill in the name and the region. Be careful, the code of P-308 was typed in lowercase, "
          "with a space. What does the merge give for this policy? And what is the East total, once the key is clean? " + P},
 'ex-04-correction': {'bandeau_titre': 'Solution · clean the key before merging',
  'cues': {'mot:bruno': 'mot:bruno', 'mot:majuscules': 'mot:uppercase', "mot:l'est#2": 'mot:east#2', 'mot:soit': 'mot:so'},
  'voix': "Here is the solution. P-305 goes to Bruno, in the South. P-306 to Daniel, in the East. P-307 to Chloé, in the "
          "North. For P-308, the merge does not find the code, and shows null. So you trim the spaces and put the code in "
          "uppercase before the merge. P-308 then goes to Daniel. The East total is one thousand five hundred plus seven "
          "hundred, so two thousand two hundred euros."},
 'ex-05-enonce': {'bandeau_titre': 'Four files, one folder', 'cues': {'mot:pause': 'mot:pause'},
  'voix': "Let's move on to the fifth exercise. The Policies 2026 folder now holds four files, from January to April. In "
          "the April one, the column is called Amount. How many rows come from each file, and what premium? What total do "
          "you get before, then after fixing the header? " + P},
 'ex-05-correction': {'bandeau_titre': 'Solution · combine, then check the headers',
  'cues': {'mot:lignes': 'mot:rows', 'mot:avant': 'mot:before', 'mot:après': 'mot:after', 'mot:devient': 'mot:becomes'},
  'voix': "Here is the solution. The files give four, three, three and two rows, so twelve rows. Before the fix, the April "
          "policies have null in the Premium column, and the total stays at thirteen thousand four hundred euros. After "
          "renaming Amount to Premium, April brings one thousand one hundred plus one thousand nine hundred, so three "
          "thousand. The total becomes sixteen thousand four hundred euros."},
 'ex-06-enonce': {'bandeau_titre': 'Bands and commission', 'cues': {'mot:pause': 'mot:pause'},
  'voix': "Here is the sixth exercise, exam style. You work on the twelve policies, from January to April. The band is "
          "Large from two thousand euros, Medium from one thousand euros, and Small otherwise. The Rate parameter is now "
          "zero point zero eight. Fill in the number of policies, the premiums and the commission of each band. " + P},
 'ex-06-correction': {'bandeau_titre': 'Solution · classify, then compute',
  'cues': {'mot:gros': 'mot:large', 'mot:moyen': 'mot:medium', 'mot:contrôle': 'mot:check'},
  'voix': "Here is the solution. The large policies are P-302 and P-307, for four thousand four hundred euros, and a "
          "commission of three hundred fifty two euros. The Medium band has seven policies, for nine thousand six hundred "
          "euros, so seven hundred sixty eight euros of commission. The three small ones make two thousand four hundred "
          "euros, and one hundred ninety two euros of commission. The check gives sixteen thousand four hundred times zero "
          "point zero eight, so one thousand three hundred twelve euros."},
 'ex-07-projet-enonce': {'bandeau_titre': 'The automatic monthly report', 'cues': {'mot:pause': 'mot:pause'},
  'voix': "Finally, here is the Level 6 project, the question from the start. There are four steps. One, combine the folder "
          "of the three monthly files, and clean the table. Two, merge with the advisors to get the region. Three, load the "
          "query and build the PivotTable of premiums, with the region in rows and the month in columns. Four, add the "
          "April file and refresh all. Pause the video, and do the whole project."},
 'ex-07-projet-correction': {'bandeau_titre': 'Solution · combine, merge, pivot',
  'cues': {'mot:nord': 'mot:north', 'mot:mois': 'mot:month', "mot:d'avril": 'mot:april', 'mot:recopier': 'mot:copying'},
  'voix': "Here is the solution. The merge gives the region of every policy. For the North in January, Awa brings one "
          "thousand two hundred plus one thousand six hundred, and Chloé eight hundred, so three thousand six hundred euros. "
          "The East has no policy in January, and its cell stays blank. The totals of each month give six thousand, four "
          "thousand five hundred and two thousand nine hundred euros. Then you drop the April file and click Refresh All. "
          "An Apr column appears, with three thousand euros more. The total grows to sixteen thousand four hundred euros, "
          "without copying anything."},
 'ex-08-projet-graphique': {'bandeau_titre': 'Solution · the chart', 'titre_graphique': 'Sum of Premium by region, January to April (€)',
  'categories': ['North', 'South', 'East'],
  'cues': {'mot:colonnes': 'mot:column', 'mot:nord': 'mot:north', 'mot:total': 'mot:total', 'mot:mène': 'mot:leads'},
  'voix': "The column PivotChart follows the table at every refresh. With April, the North reaches eight thousand euros, "
          "the South stays at four thousand three hundred, and the East rises to four thousand one hundred. The total of "
          "the three columns makes sixteen thousand four hundred euros. So the North clearly leads."},
 'ex-90-resume': {'surtitre': 'LEVEL 6 SUMMARY', 'texte': 'What to remember',
  'points': [('Get Data, transform, then load · every action is a step', 'mot:step'),
             ('Clean · one piece of information, one type, one row per policy', 'mot:clean'),
             ('Unpivot Other Columns for the long format', 'mot:unpivot'),
             ('Merge through a clean key · append or combine a folder', 'mot:merge'),
             ('Rules from strictest to broadest · parameters · Refresh All', 'mot:refresh')],
  'voix': "Let's sum up Level 6. Power Query imports data, and every action becomes a step that replays. You clean the data "
          "to get one piece of information and one type per column, and one row per policy. You unpivot the other columns "
          "to get the long format. You merge through a clean key, and you combine a whole folder. Finally, you write the "
          "rules from the strictest to the broadest, with parameters, and you refresh everything in one click."},
 'ex-91-action': {'surtitre': 'YOUR TURN', 'texte': 'Which report will you automate with Power Query?',
  'detail': 'Answer in the comments · like · share the video · subscribe',
  'voix': "If this video helped you, like it, share it and subscribe. And tell me in the comments how many exercises out "
          "of six you got right, and which report you will automate with Power Query!"},
 'ex-92-suite': {'surtitre': 'COMING NEXT', 'texte': 'Level 7: macros', 'detail': 'Automate repetitive tasks. Coming soon on the channel.',
  'voix': "Coming next is Level 7, with macros. You will learn to record a sequence of actions, then run it again in one click."},
 'ex-93-merci': {'surtitre': 'THANK YOU', 'texte': 'Well done, you have finished Level 6!', 'detail': 'Excel path · Actu-Basics',
  'voix': "Thank you for following all of Level 6. Well done for your work, and see you very soon on Actu-Basics!"},
 'ex-99-fin': {'texte': 'Thank you and see you soon!', 'lien': 'Actu-Basics Excel · Level 6 · Power Query'},
}, {
 'Quelles trois étapes, dans quel ordre ? Quel total ?': 'Which three steps, in which order? What total?',
 '1 000 + 1 500 + 2 000 = 4 500 €': '1,000 + 1,500 + 2,000 = €4,500',
 'Supprimer, promouvoir, puis typer': 'Remove, promote, then set the type',
 'Quelles transformations ? Combien de lignes ? Quel total ?': 'Which transformations? How many rows? What total?',
 'Fractionner Code-Produit par « - »': 'Split Code-Product by "-"',
 'Supprimer les lignes vides, puis les doublons': 'Remove blank rows, then duplicates',
 '700 + 1 300 + 900 = 2 900 €': '700 + 1,300 + 900 = €2,900', 'Trois contrats, 2 900 €': 'Three policies, €2,900',
 'Dépivoter les autres colonnes, puis regrouper par Mois': 'Unpivot Other Columns, then group by Month',
 '3 produits × 3 mois − 2 cases vides = 7 lignes': '3 products × 3 months − 2 blank cells = 7 rows',
 'Janv : 1 200 + 4 000 + 800 = 6 000': 'Jan: 1,200 + 4,000 + 800 = 6,000',
 'Févr : 2 500 + 2 000 = 4 500 · Mars : 1 300 + 1 600 = 2 900': 'Feb: 2,500 + 2,000 = 4,500 · Mar: 1,300 + 1,600 = 2,900',
 '6 000 + 4 500 + 2 900 = 13 400': '6,000 + 4,500 + 2,900 = 13,400',
 'Fusion externe gauche avec Conseillers · le code de P-308 est « c04 »': 'Left outer merge with Advisors · the code of P-308 is "c04 "',
 '1 500 + 700 = 2 200 €': '1,500 + 700 = €2,200', 'Une clé propre, sinon null': 'A clean key, otherwise null',
 "Dans 2026-04.csv, la colonne s'appelle Montant": 'In 2026-04.csv, the column is called Amount',
 '4 + 3 + 3 + 2 = 12 lignes': '4 + 3 + 3 + 2 = 12 rows',
 'Avant : 6 000 + 4 500 + 2 900 = 13 400 €': 'Before: 6,000 + 4,500 + 2,900 = €13,400',
 'Avril : 1 100 + 1 900 = 3 000 · 13 400 + 3 000 = 16 400 €': 'April: 1,100 + 1,900 = 3,000 · 13,400 + 3,000 = €16,400',
 'Les mêmes en-têtes partout': 'The same headers everywhere',
 'Douze contrats · Gros ≥ 2 000 · Moyen ≥ 1 000 · Petit · Taux = 0,08': 'Twelve policies · Large ≥ 2,000 · Medium ≥ 1,000 · Small · Rate = 0.08',
 'Gros : 2 400 + 2 000 = 4 400 · 4 400 × 0,08 = 352': 'Large: 2,400 + 2,000 = 4,400 · 4,400 × 0.08 = 352',
 'Moyen : 7 contrats, 9 600 × 0,08 = 768': 'Medium: 7 policies, 9,600 × 0.08 = 768',
 '16 400 × 0,08 = 1 312 = 352 + 768 + 192': '16,400 × 0.08 = 1,312 = 352 + 768 + 192',
 "Changer le taux, c'est changer une seule valeur": 'Changing the rate means changing one value',
 'Dossier · nettoyer · fusionner · tranche · tableau croisé · actualiser': 'Folder · clean · merge · band · PivotTable · refresh',
 'Nord, janvier : Awa 1 200 + 1 600, Chloé 800 = 3 600': 'North, January: Awa 1,200 + 1,600, Chloé 800 = 3,600',
 'Nord 6 900 · Sud 4 300 · Est 2 200 · total 13 400 €': 'North 6,900 · South 4,300 · East 2,200 · total €13,400',
 "Avril : Chloé 1 100 au Nord, Daniel 1 900 à l'Est · 13 400 + 3 000 = 16 400 €": 'April: Chloé 1,100 North, Daniel 1,900 East · 13,400 + 3,000 = €16,400',
 'Un clic chaque mois : Actualiser tout': 'One click every month: Refresh All',
 '8 000 + 4 300 + 4 100 = 16 400 €': '8,000 + 4,300 + 4,100 = €16,400', 'Le Nord mène, avec 8 000 €': 'The North leads, with €8,000',
})
fin()
