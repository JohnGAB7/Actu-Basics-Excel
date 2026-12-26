"""Voix anglaise : leçons 3 et 4 (repères FR → EN)."""
VOIX = {
 "l3-definition": (
  "First, here is the definition. The shortcut Alt and F11 opens the Visual Basic Editor, where the code is stored in "
  "modules. A macro is a procedure, which starts with Sub followed by its name, and ends with End Sub. In between, "
  "every line is a statement, and Excel reads them from top to bottom. A statement often follows the same pattern, an "
  "object, a dot, a property, then the equals sign and the new value.",
  {"modules": "modules", "procédure": "procedure", "haut": "top", "objet": "object"}),
 "l3-intuition": (
  "In plain words, a statement reads like a sentence. First the what, cell A1. Then the feature, its font in bold. "
  "Finally the value, True. Cell A1 is made bold.",
  {"quoi": "what", "caractéristique": "feature", "vrai": "true"}),
 "l3-exemple-1": (
  "Here is a first example, to read line by line. Sub Title opens the procedure, and End Sub closes it. The second "
  "line starts with an apostrophe, so it is a comment, which Excel does not run. Next, the Value property of cell A1 "
  "receives the text Policies 2026. The next two lines change the font of A1, to bold, then to size fourteen. So the "
  "macro runs three statements, read from top to bottom.",
  {"sub": "sub", "commentaire": "comment", "value": "value", "police": "font", "trois": "three"}),
 "l3-exemple-2": (
  "Here is the second example. The recorder writes down everything you do, selections included. It selects the cells "
  "with Select, then it acts on the Selection. You can simplify by acting directly on the object. You type a new "
  "procedure, with a comment, then a line that makes A1 to C1 bold, and a line that autofits the columns. The result "
  "is the same, with fewer lines, and the macro does not change the selection.",
  {"select": "select", "directement": "directly", "même": "same"}),
 "l3-exemple-3": (
  "Here is the third example. You place the cursor in the procedure, then you press F8. The first line lights up in "
  "yellow, it is the next statement to run. You press F8 again, and the comment is skipped. One more press runs the "
  "yellow line, and the headers turn bold on the sheet. One more press, and you reach the end. Stepping through lets "
  "you spot the effect of each line.",
  {"f8": "f8", "commentaire": "comment", "gras": "bold", "fin": "end", "repérer": "spot"}),
 "l3-erreur": (
  "Watch out for a common mistake. We want to make the headers bold, and we write Yes, as in everyday speech. We run "
  "the macro. There is no message, and yet nothing turns bold, because the word Yes means nothing to the language. "
  "The code always uses its own keywords, with True for yes and False for no.",
  {"français": "speech", "aucun": "no", "anglais": "keywords"}),
 "l3-retenir": (
  "Here is what to remember. Alt and F11 opens the editor, and the code sits in a module. A macro goes from Sub to End "
  "Sub, with one statement per line. A statement gives a value to the property of an object, and the apostrophe "
  "starts a comment. F8 steps through the code, and the code is written in English.",
  {"module": "module", "instruction": "statement", "l'apostrophe": "apostrophe", "anglais": "english"}),
 "l4-definition": (
  "First, here is the definition. Range, followed by an address in quotes, points to a cell by its address, for "
  "example C2. Cells points to the same cell by its row number, then its column number. Cells two, three is row two "
  "and column three, so C2. The Value property reads or writes the content of a cell. A variable keeps a value while "
  "the macro runs, and you declare it with Dim. Finally, MsgBox shows a message on the screen.",
  {"adresse": "address", "ligne": "row", "value": "value", "variable": "variable"}),
 "l4-intuition": (
  "In plain words, Cells works with coordinates, like a square on a game board. You give the row first, then the "
  "column. And a variable is a box with a label, where the macro stores a number to use it later.",
  {"plateau": "board", "boîte": "box"}),
 "l4-exemple-1": (
  "Here is a first example. We want the commission of policy P-401, ten percent of its premium. Cells two, four is "
  "row two and column four, so cell D2. Cells two, three is cell C2, the premium. We run the macro. D2 receives one "
  "thousand two hundred times zero point one, which is one hundred twenty euros. Note that in the code, zero point "
  "one is written with a point, never with a comma.",
  {"quatre": "four", "c2": "c2", "lance": "run", "point": "comma"}),
 "l4-exemple-2": (
  "Here is the second example. We want the total of the North premiums, policies P-401 and P-404. First, we declare "
  "a variable total, of type Double, a decimal number. Then the variable receives the value of C2 plus that of C5, so "
  "one thousand two hundred plus one thousand six hundred, which is two thousand eight hundred. Finally, MsgBox shows "
  "the message North premiums, followed by the total, joined by the ampersand. Nothing was written on the sheet.",
  {"déclare": "declare", "reçoit": "receives", "affiche": "shows", "feuille": "sheet"}),
 "l4-exemple-3": (
  "Here is the third example. In the code, WorksheetFunction gives access to Excel functions, such as the sum. The "
  "variable total receives the sum of the premiums from C2 to C6, which is seven thousand euros. The macro writes "
  "this total in C7, then it adds the label Total in A7. Watch out, C7 now holds the value seven thousand, not a "
  "formula. If a premium changes, you will have to run the macro again.",
  {"worksheetfunction": "worksheetfunction", "somme": "sum", "écrit": "writes", "l'étiquette": "label",
   "valeur": "value"}),
 "l4-erreur": (
  "Watch out for a common mistake. For the premium of P-401, we swapped the numbers, and we wrote Cells three, two. "
  "But that is row three and column two, so cell B3, which holds the text South. A text cannot be multiplied, and "
  "Excel shows a type mismatch error. You must always give the row first, then the column, so Cells two, three.",
  {"inversé": "swapped", "texte": "text", "ligne#2": "row#2"}),
 "l4-retenir": (
  "Here is what to remember. Range with an address, or Cells with the row then the column, point to the same cell. "
  "Value reads and writes the content, and decimals are written with a point. You declare a variable with Dim, and "
  "the ampersand joins text and a number. Finally, a macro writes values, so you run it again if the data changes.",
  {"cells": "cells", "point": "point", "dim": "dim", "relancer": "again"}),
}
