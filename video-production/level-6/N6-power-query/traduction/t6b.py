from c6 import *
PQ = 'Power Query Editor · '
EPQ = 'Éditeur Power Query · '
tr('lecon-3', 'actu-basics-n6-lesson-3-en', {
 'l3-definition': {'texte': 'Unpivoting turns columns into rows, pivoting does the opposite',
  'points': [('Long format: one row per observation, one column per variable', 'mot:long'),
             ('Unpivot: the headers Jan, Feb, Mar become values of a Month column', 'mot:unpivoting'),
             ('Pivot: the values of a column become headers, with an aggregation', 'mot:pivoting'),
             ('Blank cells produce no row', 'mot:blank')],
  'voix': "Let's start with the definition. A table is in long format when each row holds a single observation, and each column a "
          "single variable. Unpivoting turns columns into rows. The headers Jan, Feb and Mar become the values of a new "
          "column, the month. Pivoting does the opposite. The values of a column become headers, and Power Query "
          "aggregates them, for example with a sum. Be careful, when you unpivot, blank cells produce no row."},
 'l3-intuition': {'texte': 'A month is a value, not a column',
  'points': [('Each new month would add a column to every formula', 'mot:add'), ('In long format, a new month only adds rows', 'mot:rows')],
  'voix': "In plain words, a month is a value, like North or Auto. If each month has its own column, each new month would "
          "add a column, and you would have to change every formula. In long format, a new month only adds rows, and the "
          "PivotTable picks them up on its own."},
 'l3-exemple-1': {'bandeau_titre': 'Unpivot Other Columns',
  'cues': {'mot:sélectionne': 'mot:select', 'mot:attribut': 'mot:attribute', 'mot:huit': 'mot:eight'},
  'voix': "Here is a first example. The finance team sends the premiums by region, with one month per column. You select "
          "the Region column, then, with a right click, you choose Unpivot Other Columns. Power Query creates two columns, "
          "Attribute and Value. You rename them Month and Premium. You get eight rows. Three regions times three months "
          "make nine, minus the blank cell of the East in January."},
 'l3-exemple-2': {'bandeau_titre': 'Pivot a column',
  'cues': {'mot:pivoter': 'mot:pivot', 'mot:trois': 'mot:three', 'mot:vide': 'mot:blank'},
  'voix': "Let's move on to the second example, the other way round. The table holds the ten policies, with the product, "
          "the month and the premium. You select the Month column, then click Pivot Column. You choose Premium for the "
          "values, and the sum for the aggregation. Three rows remain, one per product. In February, Auto gives one "
          "thousand plus one thousand five hundred, so two thousand five hundred. A cell stays blank when there is no "
          "policy, for example Health in March."},
 'l3-exemple-3': {'bandeau_titre': 'Group by region',
  'cues': {'mot:regrouper': 'mot:group', 'mot:nord': 'mot:north', 'mot:total': 'mot:total'},
  'voix': "Here is the third example. Once the table is in long format, you can summarize it directly in Power Query. You "
          "click Group By, on the Home tab. You group by region, with the sum of the premium. For the North, you add three "
          "thousand six hundred, two thousand and one thousand three hundred, so six thousand nine hundred. The South makes "
          "four thousand three hundred, and the East two thousand two hundred. The total is thirteen thousand four hundred "
          "euros, like the ten policies."},
 'l3-erreur': {'bandeau_titre': 'Unpivoting the wrong columns',
  'cues': {'mot:dépivoter': 'mot:unpivot', 'mot:reste': 'mot:stays', 'mot:autres': 'mot:other'},
  'voix': "Now here is the common mistake. You selected the three months, then clicked Unpivot Columns. The step has kept "
          "the names Jan, Feb and Mar. In April, the finance team adds an Apr column. After the refresh, Apr stays a "
          "separate column, repeated on every row. The April premiums are missing from the Premium column. The fix is to "
          "select the Region column, then Unpivot Other Columns. Every new month then becomes rows."},
 'l3-retenir': {'texte': 'Long format first',
  'points': [('Select the fixed columns, then Unpivot Other Columns', 'mot:fixed'), ('Rename Attribute and Value', 'mot:rename'),
             ('Pivot Column, with an aggregation', 'mot:pivot'), ('Group By to summarize', 'mot:group')],
  'voix': "Let's sum up this lesson. You select the fixed columns, then choose Unpivot Other Columns. Remember to rename "
          "Attribute and Value afterwards. To go back to a wide table, you use Pivot Column, with an aggregation. And to "
          "summarize a long table, you use Group By."},
}, {
 EPQ + 'le tableau de la finance, un mois par colonne': PQ + "the finance team's table, one month per column",
 'Clic droit sur Région > Dépivoter les autres colonnes': 'Right-click Region > Unpivot Other Columns',
 'Attribut renommé Mois, Valeur renommé Prime': 'Attribute renamed Month, Value renamed Premium',
 '3 régions × 3 mois − 1 case vide = 8 lignes': '3 regions × 3 months − 1 blank cell = 8 rows',
 'Une ligne par région et par mois': 'One row per region and per month',
 EPQ + 'les dix contrats, une ligne par contrat': PQ + 'the ten policies, one row per policy',
 'Transformer > Pivoter la colonne : valeurs Prime, somme': 'Transform > Pivot Column: values Premium, sum',
 'Une ligne par produit, une colonne par mois': 'One row per product, one column per month',
 'Févr, Auto : 1 000 + 1 500 = 2 500': 'Feb, Auto: 1,000 + 1,500 = 2,500',
 'Pas de contrat, pas de valeur': 'No policy, no value',
 EPQ + "la table longue de l'exemple 1": PQ + 'the long table from example 1',
 'Accueil > Regrouper par : Région, somme de Prime': 'Home > Group By: Region, sum of Premium',
 'Une ligne par région': 'One row per region',
 '3 600 + 2 000 + 1 300 = 6 900': '3,600 + 2,000 + 1,300 = 6,900',
 '6 900 + 4 300 + 2 200 = 13 400': '6,900 + 4,300 + 2,200 = 13,400',
 'Le format long se résume en un clic': 'The long format sums up in one click',
 'En avril, une colonne Avr arrive': 'In April, an Apr column arrives',
 'Étape écrite : Dépivoter les colonnes Janv, Févr, Mars': 'Recorded step: Unpivot Columns Jan, Feb, Mar',
 'Avr reste une colonne, répétée sur chaque ligne': 'Apr stays a column, repeated on every row',
 'Sélectionner Région > Dépivoter les autres colonnes': 'Select Region > Unpivot Other Columns',
 'Chaque nouveau mois devient des lignes': 'Every new month becomes rows',
})
tr('lecon-4', 'actu-basics-n6-lesson-4-en', {
 'l4-definition': {'texte': 'Merging adds columns from another table, through a common key',
  'points': [('Home > Merge Queries, then pick the key column in both tables', 'mot:key'),
             ('Left Outer join: every row of the first table', 'mot:left'),
             ('Inner join: only the rows found on both sides', 'mot:inner'),
             ('Left Anti join: the rows of the first table with no match', 'mot:anti')],
  'voix': "Let's start with the definition. Merge Queries adds to a table some columns coming from another table, through a common "
          "column, the key. On the Home tab, you click Merge Queries, and you pick the key column in both tables. The join "
          "kind decides which rows you keep. The left outer join keeps every row of the first table. The inner join keeps "
          "only the rows found on both sides. And the left anti join keeps the rows of the first table that have no match."},
 'l4-intuition': {'texte': 'An XLOOKUP done once for the whole column',
  'points': [("The advisor's code looks up their name and region", 'mot:looks'), ('No formula to copy, the step replays', 'mot:copy')],
  'voix': "In plain words, merging is like the XLOOKUP function from level four. The advisor's code looks up their name "
          "and region in another table. But here, there is no formula to copy down. The step replays at every refresh."},
 'l4-exemple-1': {'bandeau_titre': 'Merge two queries',
  'cues': {'mot:fusionner': 'mot:merge', 'mot:table': 'mot:table', 'mot:développe': 'mot:expand'},
  'voix': "Here is a first example. The Policies query holds ten rows, with the advisor's code. You click Merge Queries. At "
          "the top, you choose Policies and the Code column. At the bottom, Advisors and its Code column. You keep the left "
          "outer join. Power Query adds a column where each row holds a small table. You click the double arrow button, and "
          "you expand only Name and Region. Each policy now knows its advisor and its region."},
 'l4-exemple-2': {'bandeau_titre': 'Summarize by region',
  'cues': {'mot:regrouper': 'mot:group', 'mot:nord': 'mot:north', 'mot:total': 'mot:total'},
  'voix': "Let's move on to the second example. You start from the merged table, and click Group By. You group by region, "
          "with the sum of the premium. The North brings two advisors together. Awa has three policies, for four thousand one "
          "hundred euros. Chloé has two, for two thousand eight hundred euros. So the North makes six thousand nine hundred "
          "euros. The total of the three regions gives thirteen thousand four hundred euros again."},
 'l4-exemple-3': {'bandeau_titre': 'Find what is missing',
  'cues': {'mot:anti': 'mot:anti', 'mot:emma': 'mot:emma'},
  'voix': "Here is the third example. The manager wants to know which advisors have not signed any policy. This time, you "
          "merge starting from the advisors, with the policies second. You choose the left anti join. It keeps the advisors "
          "whose code appears in no policy. A single row remains, Emma, who arrived in March and has no policy yet."},
 'l4-erreur': {'bandeau_titre': 'Keys that do not match',
  'cues': {'mot:null': 'mot:null', 'mot:supprimer': 'mot:trim', 'mot:retrouve': 'mot:again'},
  'voix': "Now here is the common mistake. In one file, the code was typed in lowercase, with a space at the end. For Power "
          "Query, it is not the same code. The merge finds nothing, and shows null for the name and the region. The fix is "
          "made before the merge. You select the Code column, then Format, and Trim. Then you put the code in uppercase. "
          "The policy finds Chloé and the North again."},
 'l4-retenir': {'texte': 'A clean key, then the right join kind',
  'points': [('Merge Queries, then expand the useful columns', 'mot:expand'),
             ('Left outer to complete, left anti to find what is missing', 'mot:missing'), ('Clean the key: spaces and case', 'mot:spaces')],
  'voix': "Let's sum up this lesson. You merge queries through a key, then remember to expand only the useful columns. The "
          "left outer join completes a table, and the left anti join finds what is missing. And before merging, you clean "
          "the key, removing the spaces and making the case consistent."},
}, {
 EPQ + 'la requête Contrats, dix lignes': PQ + 'the Policies query, ten rows',
 'Fusionner des requêtes : Code dans Contrats, Code dans Conseillers, externe gauche': 'Merge Queries: Code in Policies, Code in Advisors, Left Outer',
 'Une nouvelle colonne contient une table par ligne': 'A new column holds one table per row',
 'Bouton Développer : cocher Nom et Région': 'Expand button: tick Name and Region',
 'Chaque contrat connaît son conseiller et sa région': 'Each policy knows its advisor and its region',
 EPQ + "la table fusionnée de l'exemple 1": PQ + 'the merged table from example 1',
 'Accueil > Regrouper par : Région, somme de Prime': 'Home > Group By: Region, sum of Premium',
 'Awa et Chloé sont au Nord': 'Awa and Chloé are in the North',
 'C01 : 1 200 + 1 600 + 1 300 = 4 100 · C03 : 800 + 2 000 = 2 800': 'C01: 1,200 + 1,600 + 1,300 = 4,100 · C03: 800 + 2,000 = 2,800',
 '4 100 + 2 800 = 6 900 · 6 900 + 4 300 + 2 200 = 13 400': '4,100 + 2,800 = 6,900 · 6,900 + 4,300 + 2,200 = 13,400',
 'Les primes par région, sans formule': 'Premiums by region, with no formula',
 EPQ + "Emma, C05, vient d'arriver": PQ + 'Emma, C05, has just arrived',
 "Fusionner : Conseillers d'abord, Contrats ensuite, jointure anti gauche": 'Merge: Advisors first, Policies second, Left Anti',
 'Les conseillers sans aucun contrat': 'The advisors with no policy at all',
 'Le code a été saisi en minuscules, avec une espace': 'The code was typed in lowercase, with a space',
 'Avant la fusion : Format > Supprimer les espaces, puis MAJUSCULES': 'Before the merge: Format > Trim, then UPPERCASE',
 'Des clés identiques, caractère par caractère': 'Identical keys, character by character',
})
fin()
