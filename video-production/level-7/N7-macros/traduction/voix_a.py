"""Voix anglaise : ouverture, chapitres, leçons 1 et 2 (repères FR → EN)."""
VOIX = {
 "n7-00-titre": ("", {}),
 "n7-01-accueil": (
  "Hello and welcome to Actu-Basics! In this video, you follow all of Excel Level 7, macros. There are six lessons, "
  "then six fully worked exercises, and finally a project, an insurer's monthly report in a single click.",
  {"leçons": "lessons", "exercices": "exercises", "projet": "project"}),
 "n7-02-accroche": (
  "Let's start with an exam question. Every month, you have to format the headers, then work out the commission of "
  "each policy, twelve percent if the premium reaches one thousand five hundred euros, and ten percent otherwise. You "
  "also have to give the total of the commissions. And next month, the number of policies changes. How can you redo "
  "everything in a single click? Keep your method in mind. By the end of the video, you will be able to write this macro.",
  {"commission": "commission", "change": "changes"}),
 "ch-01": ("Let's begin with the first chapter, recording a macro. Excel remembers your actions and replays them in one click.", {}),
 "ch-02": ("You can record a macro. Second chapter, relative references, so that the macro starts from the active cell.", {}),
 "ch-03": ("The macro is recorded. Third chapter, opening the editor and reading the code line by line.", {}),
 "ch-04": ("You can read the code. Fourth chapter, editing it yourself, with Range, Cells and variables.", {}),
 "ch-05": ("The code is yours. Fifth chapter, loops and conditions, to handle every policy.", {}),
 "ch-06": ("The macro is complete. Sixth chapter, running it with a button and opening macros safely.", {}),
 "l1-definition": (
  "First, here is the definition. A macro is a recorded sequence of actions that Excel can replay in a single click. "
  "You record it from the Developer tab, with the Record Macro button, then Stop Recording. Meanwhile, Excel writes "
  "every action as code, in the Visual Basic for Applications language. To run the macro again, you go to View, then "
  "Macros, or you use its shortcut. And to keep it, the workbook must be saved as a macro-enabled workbook.",
  {"développeur": "developer", "écrit": "writes", "rejouer": "again", "prenant": "macro-enabled"}),
 "l1-intuition": (
  "In plain words, the macro recorder is a tape recorder. You press record, you do the actions only once, then you "
  "press stop. After that, every playback repeats exactly the same actions, with nothing forgotten and no mistakes.",
  {"arrêter": "stop", "lecture": "playback"}),
 "l1-exemple-1": (
  "Here is a first example. The Developer tab is hidden at first. You show it in File, Options, Customize Ribbon, by "
  "ticking the Developer box. The new tab appears, with the Record Macro button. You click it, and a box asks you to "
  "name the macro. You type FormatHeaders, as one word, you choose the shortcut Control, Shift and M, then you keep "
  "This Workbook. Next, you do the actions only once. You select the headers, you make them bold, then you autofit "
  "the width of the columns. Finally, you stop recording.",
  {"apparaît": "appears", "nommer": "name", "gras": "bold", "arrête": "stop"}),
 "l1-exemple-2": (
  "Now let's see what Excel wrote. On the Developer tab, the Visual Basic button opens the editor, and the code sits "
  "in a module. The macro starts with the word Sub, followed by its name, and ends with End Sub. The lines that start "
  "with an apostrophe are comments, which the recorder adds and Excel ignores. Then the macro selects cells A1 to C1, "
  "and it makes the selection bold. The next line autofits the width of the columns. The whole code is a recipe, one "
  "line per action.",
  {"module": "module", "apostrophe": "apostrophe", "sélectionne": "selects", "largeur": "width", "recette": "recipe"}),
 "l1-exemple-3": (
  "Here is the third example. The next month, the February sheet arrives, with its three new policies and plain "
  "headers. You press the shortcut Control, Shift and M. The macro selects the headers, and it makes them bold. Then "
  "it autofits the columns. The job that took several clicks now takes a few seconds, always done the same way.",
  {"raccourci": "shortcut", "gras": "bold", "colonnes": "columns", "secondes": "seconds"}),
 "l1-erreur": (
  "Watch out for a very common mistake. The workbook is finished, and you save it as usual, in the ordinary Excel "
  "workbook format. Excel warns that the Visual Basic project cannot be saved in a macro-free workbook. If you click "
  "Yes without reading, the macro is lost. To keep it, you choose the type Excel Macro-Enabled Workbook, whose "
  "extension is .xlsm.",
  {"avertit": "warns", "perdue": "lost", "prenant": "macro-enabled"}),
 "l1-retenir": (
  "Here is what to remember. You show the Developer tab, you click Record Macro, you do the actions, then you click "
  "Stop. You give a one-word name that starts with a letter. The code sits in a module of the Visual Basic Editor. "
  "And you always save the workbook as .xlsm.",
  {"arrêter": "stop", "nom": "name", "module": "module", "toujours": "always"}),
 "l2-definition": (
  "First, here is the definition. By default, the recorder writes down fixed addresses, for example cell D2. The "
  "macro then always acts on the same cells. If you turn on the Use Relative References button, on the Developer tab, "
  "the recorder writes down moves from the active cell instead, with Offset, a number of rows then a number of "
  "columns. The macro then acts where the cursor is.",
  {"défaut": "default", "utiliser": "use", "déplacements": "moves", "curseur": "cursor"}),
 "l2-intuition": (
  "In plain words, an absolute reference is a precise address. Absolute means, go to twelve Lilac Street, wherever "
  "you start from. Relative means, move one door from where you are. The result then depends on the starting point.",
  {"absolu": "absolute", "relatif": "relative"}),
 "l2-exemple-1": (
  "Here is a first example. This macro was recorded as absolute, starting from cell D2. It selects D2, then it writes "
  "the word Checked there. Now we want to mark policy P-404, and we move to D5. We run the macro. It first goes back "
  "to D2, whatever the starting cell. Then it writes Checked in D2, and policy P-404 is still not marked.",
  {"enregistrée": "recorded", "marquer": "mark", "lance": "run", "écrit#2": "writes#2"}),
 "l2-exemple-2": (
  "Here is the second example. We record the same action, but with relative references. The code no longer has a "
  "fixed address. It writes Checked in the active cell, here D5, for policy P-404. Then it goes down one row, with "
  "Offset one, zero, one row down and zero columns. We run the macro again, and it marks D6, policy P-405. The cursor "
  "is already in place for the next policy.",
  {"relatives": "relative", "active": "active", "descend": "down", "relance": "again", "suivant": "next"}),
 "l2-exemple-3": (
  "Here is the third example, to count the moves correctly. In Offset, the first number counts the rows, and the "
  "second counts the columns. A positive number goes down or to the right, and a number such as minus one, minus two "
  "or minus three goes up or to the left. Here, Offset one, minus three goes down one row and back three columns. We "
  "run the macro from D3. Row three becomes row four, and column D moves back to column A. The cursor lands in A4, at "
  "the start of the next policy.",
  {"lignes": "rows", "moins": "minus", "lance": "run", "a4": "a4"}),
 "l2-erreur": (
  "Watch out for a common mistake. We want to go from C2 to D2, one column to the right. We think that writing "
  "Offset one, zero is enough. But the first number counts the rows, and the macro goes down one row, to C3. To go "
  "right, you need zero rows and one column, so Offset zero, one.",
  {"croit": "think", "descend": "down", "zéro#2": "zero#2"}),
 "l2-retenir": (
  "Here is what to remember. As absolute, the macro always goes back to the same cells. As relative, it starts from "
  "the active cell. Offset counts the rows first, then the columns, and down and right are positive. You turn on the "
  "Use Relative References button before recording the actions.",
  {"absolu": "absolute", "relatif": "relative", "offset": "offset", "avant": "before"}),
}
