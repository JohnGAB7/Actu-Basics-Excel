from c6 import *
PQ = 'Power Query Editor · '
tr('lecon-1', 'actu-basics-n6-lesson-1-en', {
 'l1-definition': {'texte': 'Power Query imports data and prepares it, recording every step',
  'points': [('Data > Get Data: text file, workbook, folder, table', 'mot:get'),
             ('The Power Query Editor shows a preview and the applied steps', 'mot:editor'),
             ('Close & Load sends the result to a worksheet', 'mot:close'),
             ('Refresh replays every step on the new data', 'mot:replays')],
  'voix': "Let's start with the definition. Power Query is the Excel tool that imports data and prepares it before putting it on a "
          "worksheet. You open it from the Data tab, with Get Data, from a text file, a workbook, a folder or a table. The "
          "Power Query Editor shows a preview of the data and the list of applied steps. Every transformation becomes a "
          "recorded step. Close and Load sends the result to a worksheet, and Refresh replays every step on the new data."},
 'l1-intuition': {'texte': 'A recipe written once, cooked again every month',
  'points': [('Each cleaning step is one line of the recipe', 'mot:line'), ('New ingredients, same recipe: you refresh', 'mot:refresh')],
  'voix': "In plain words, Power Query writes a recipe. Each cleaning step is one line of the recipe. The next month, the "
          "ingredients change, but the recipe stays the same. You refresh, and Excel does all the work again."},
 'l1-exemple-1': {'bandeau_titre': 'Import a text file',
  'cues': {'mot:aperçu': 'mot:preview', 'mot:transformer': 'mot:transform', 'mot:charger': 'mot:load', 'mot:contrôle': 'mot:check'},
  'voix': "Here is a first example. Every month, the sales team sends a text file with the new policies. On the Data tab, "
          "you click Get Data, then From Text. Excel shows a preview, and it has recognized the semicolon that "
          "separates the columns. You click Transform Data, and the Power Query Editor opens. On the right, three steps are "
          "already recorded, the source, the promoted headers and the changed type. You click Close and Load, and the four "
          "policies arrive in a table. The check gives six thousand euros of premium, as in the file."},
 'l1-exemple-2': {'bandeau_titre': 'A query from a table',
  'cues': {'mot:plage': 'mot:range', 'mot:requête': 'mot:query', 'mot:connexion': 'mot:connection'},
  'voix': "Let's move on to the second example. The advisors table is already in the workbook, as a structured table. You "
          "click inside it, then on the Data tab, From Table or Range. The editor opens with a query named Advisors. Here, "
          "there is nothing to transform. You choose Close and Load To, then Only Create Connection. The query is ready, "
          "without making a copy on a worksheet. It will be used in lesson four."},
 'l1-exemple-3': {'bandeau_titre': 'Read the applied steps again',
  'cues': {'mot:promus': 'mot:promoted', 'mot:type': 'mot:type', 'mot:rejoue': 'mot:replays'},
  'voix': "Here is the third example, to understand the applied steps. You click the first step, Source. Power Query shows "
          "the raw file. The columns are called Column1 to Column5, and the real titles sit on the first row of data. You "
          "click the next step, Promoted Headers. The first row becomes the header. Then the next step changes the type of "
          "the columns. The date becomes a real date, and the premium a number. At every refresh, Power Query replays these "
          "steps in the same order."},
 'l1-erreur': {'bandeau_titre': 'A title row above the headers',
  'cues': {"mot:n'existe": 'mot:exist', 'mot:supprimer': 'mot:remove', 'mot:en-têtes': 'mot:headers'},
  'voix': "Now here is the common mistake. This time, the file starts with a title row, Export of January thirty first. "
          "Power Query takes this row as the header, and the real titles end up in the data. If you load it as it is, the "
          "Premium column does not exist. The fix is made in the editor. You choose Remove Top Rows, with a single row. "
          "Then you click Use First Row as Headers. The columns get their names back."},
 'l1-retenir': {'texte': 'Import, transform, then load',
  'points': [('Data > Get Data, then Transform Data', 'mot:transform'),
             ('Every action becomes an applied step that you can review', 'mot:step'),
             ('Close & Load, or Only Create Connection', 'mot:connection'), ('Check the headers before loading', 'mot:check')],
  'voix': "Let's sum up this lesson. You import a file with Get Data, then you click Transform Data. Every action becomes an "
          "applied step, which you can review by clicking it. You finish with Close and Load, or with Only Create Connection "
          "for a lookup table. And before loading, you always check the headers."},
}, {
 "Données > Obtenir des données > À partir d'un fichier texte/CSV": 'Data > Get Data > From Text/CSV',
 'Aperçu de contrats-2026-01.csv · délimiteur : point-virgule': 'Preview of policies-2026-01.csv · delimiter: semicolon',
 PQ.replace('Power Query Editor', 'Éditeur Power Query') + 'étapes : Source, En-têtes promus, Type modifié': PQ + 'steps: Source, Promoted Headers, Changed Type',
 'Fermer et charger : un tableau dans une nouvelle feuille': 'Close & Load: a table on a new worksheet',
 '1 200 + 2 400 + 800 + 1 600 = 6 000 €': '1,200 + 2,400 + 800 + 1,600 = €6,000',
 'Quatre contrats importés, sans rien recopier': 'Four policies imported, nothing copied by hand',
 'Le tableau structuré Conseillers, déjà dans le classeur': 'The Advisors structured table, already in the workbook',
 "Données > À partir d'un tableau ou d'une plage": 'Data > From Table/Range',
 'Éditeur Power Query · requête Conseillers · une seule étape, Source': PQ + 'Advisors query · a single step, Source',
 'Fermer et charger dans… > Connexion uniquement': 'Close & Load To… > Only Create Connection',
 'Une requête prête, sans copie dans une feuille': 'A query ready, with no copy on a worksheet',
 'Éditeur Power Query · étape Source : les titres sont sur une ligne de données': PQ + 'Source step: the titles sit on a data row',
 "Étape En-têtes promus : la première ligne devient l'en-tête": 'Promoted Headers step: the first row becomes the header',
 'Étape Type modifié : Date en date, Prime en nombre entier': 'Changed Type step: Date as date, Premium as whole number',
 "Les étapes se rejouent dans l'ordre à chaque actualisation": 'The steps replay in order at every refresh',
 'Le fichier commence par une ligne de titre': 'The file starts with a title row',
 'Supprimer les lignes > Supprimer les lignes du haut : 1': 'Remove Rows > Remove Top Rows: 1',
 'Utiliser la première ligne pour les en-têtes': 'Use First Row as Headers',
 'Les colonnes retrouvent leurs noms': 'The columns get their names back',
})
tr('lecon-2', 'actu-basics-n6-lesson-2-en', {
 'l2-definition': {'texte': 'Cleaning means making every column usable',
  'points': [('One piece of information per column: Split Column', 'mot:split'),
             ('No blank or duplicate rows: Remove Rows', 'mot:duplicates'),
             ('Consistent text: Replace Values, Format', 'mot:replace'),
             ('One type per column: text, whole number, date', 'mot:type')],
  'voix': "Let's start with the definition. Cleaning data means making every column usable for calculations. A column must hold a "
          "single piece of information, otherwise you cut it with Split Column. The table must contain no blank rows and no "
          "duplicates. Text must be written the same way, thanks to Replace Values and the format tools. Finally, each "
          "column gets a single data type, for example text, whole number or date."},
 'l2-intuition': {'texte': 'Sorting the laundry before the machine',
  'points': [('Separate what is mixed, throw away what is doubled', 'mot:separate'),
             ('Power Query remembers the sorting for next month', 'mot:remembers')],
  'voix': "In plain words, it is like sorting the laundry before the machine. You separate what is mixed, and you remove "
          "what is doubled. The difference is that Power Query remembers the sorting, and does it again on its own next month."},
 'l2-exemple-1': {'bandeau_titre': 'Split a column',
  'cues': {'mot:fractionner': 'mot:split', 'mot:renomme': 'mot:rename'},
  'voix': "Here is a first example, with the raw February export. The Code-Product column mixes two pieces of information, "
          "the advisor's code and the product, separated by a hyphen. You select the column, then click Split Column, by "
          "delimiter, with the hyphen. Power Query creates two columns. You rename them Code and Product, by double "
          "clicking their title. Each column now holds a single piece of information."},
 'l2-exemple-2': {'bandeau_titre': 'Blank rows and duplicates',
  'cues': {'mot:vides': 'mot:blank#2', 'mot:doublons': 'mot:duplicates', 'mot:trois': 'mot:three'},
  'voix': "Let's move on to the second example. The table has a blank row, and policy P-306 appears twice. You click "
          "Remove Rows, then Remove Blank Rows. Next, you select the Policy column, and choose Remove Duplicates. Power "
          "Query keeps the first row of each policy. Three policies remain, P-305, P-306 and P-307, as in the real February file."},
 'l2-exemple-3': {'bandeau_titre': 'Consistent text',
  'cues': {'mot:majuscule': 'mot:capitalize', 'mot:remplacer': 'mot:replace', 'mot:portent': 'mot:carry'},
  'voix': "Here is the third example. The products are written in capitals, and Health has been typed with a missing "
          "letter. The PivotTable would therefore count two different products for the same health cover. You select the Product "
          "column, then Format, and Capitalize Each Word. Next, you click Replace Values, and you replace Helth with Health. "
          "The products now carry the same names as in the other tables."},
 'l2-erreur': {'bandeau_titre': 'Changing the type too early',
  'cues': {'mot:error': 'mot:error', 'mot:remplace': 'mot:replace', 'mot:somme': 'mot:sum'},
  'voix': "Now here is the common mistake. The premium is text, with the euro sign and a thousands comma. If you apply the whole "
          "number type right away, every cell shows Error. Power Query cannot read the euro sign inside a number. The fix "
          "is to clean the text first. You replace the euro sign with nothing, then the comma with nothing. Only then do "
          "you apply the whole number type, and the sum gives four thousand five hundred euros."},
 'l2-retenir': {'texte': 'One piece of information, one type, one row per record',
  'points': [('Split Column by delimiter', 'mot:split'), ('Remove blank rows, then duplicates', 'mot:duplicates'),
             ('Replace values and make the case consistent', 'mot:replace'), ('Clean the text before changing the type', 'mot:before')],
  'voix': "Let's sum up this lesson. You cut a mixed column with Split Column. You remove blank rows, then duplicates. "
          "You make the text consistent with the format tools and Replace Values. And you always clean the text before "
          "changing the type of a column."},
}, {
 'Éditeur Power Query · deux informations dans la colonne Code-Produit': PQ + 'two pieces of information in Code-Product',
 'Accueil > Fractionner la colonne > Par délimiteur : « - »': 'Home > Split Column > By Delimiter: "-"',
 'Deux colonnes, renommées Code et Produit': 'Two columns, renamed Code and Product',
 'Une information par colonne': 'One piece of information per column',
 'Une ligne vide et le contrat P-306 en double': 'A blank row and policy P-306 twice',
 'Supprimer les lignes > Supprimer les lignes vides': 'Remove Rows > Remove Blank Rows',
 'Clic sur Contrat > Supprimer les doublons': 'Click Policy > Remove Duplicates',
 '5 lignes − 1 vide − 1 doublon = 3 contrats': '5 rows − 1 blank − 1 duplicate = 3 policies',
 'Un contrat, une ligne': 'One policy, one row',
 'Produits en majuscules, Santé sans accent': 'Products in capitals, Health misspelled',
 'Transformer > Format > Majuscule à chaque mot': 'Transform > Format > Capitalize Each Word',
 'Remplacer les valeurs : Sante par Santé': 'Replace Values: Helth with Health',
 'Les mêmes noms de produits que dans les autres tables': 'The same product names as in the other tables',
 'La colonne Prime est du texte, avec le symbole €': 'The Premium column is text, with the € sign',
 'Type Nombre entier appliqué directement': 'Whole Number type applied right away',
 "Remplacer « € » par rien, puis l'espace par rien": 'Replace "€" with nothing, then "," with nothing',
 '1 000 + 1 500 + 2 000 = 4 500 €': '1,000 + 1,500 + 2,000 = €4,500',
 'Le type en dernier, une fois le texte nettoyé': 'The type last, once the text is clean',
})
fin()
