"""Voix anglaise : leçons 5 et 6 (repères FR → EN)."""
VOIX = {
 "l5-definition": (
  "First, here is the definition. A For loop repeats statements. With For i equals two to six, then Next i, the "
  "variable i takes the values two, three, four, five and six. An If condition chooses between two paths. If the "
  "condition is true, Excel runs the Then part, otherwise the Else part, up to End If. Inside a loop, Cells i, three "
  "points to a different cell on every pass. And one line of code finds the last filled row, so that the loop adapts "
  "to the number of policies.",
  {"prend": "takes", "condition": "condition", "tour": "pass", "dernière": "last"}),
 "l5-intuition": (
  "In plain words, the loop takes the cards from the pile one by one, from top to bottom, and it does the same action "
  "on each one. The condition looks at each card and chooses the right stamp.",
  {"fiches": "cards", "choisit": "chooses"}),
 "l5-exemple-1": (
  "Here is a first example. We work out the ten percent commission of each policy. On the first pass, i equals two. "
  "Line four of the code writes in D2 one thousand two hundred times zero point one, which is one hundred twenty. On "
  "the second pass, i equals three, and D3 receives two hundred forty. Then i takes four, five and six, for eighty, "
  "one hundred sixty and one hundred. After the last pass, the loop stops. The five commissions come to seven "
  "hundred euros.",
  {"deux": "two", "trois": "three", "quatre#2": "four#2", "sept": "seven"}),
 "l5-exemple-2": (
  "Here is the second example. The commission becomes twelve percent when the premium reaches one thousand five "
  "hundred euros, and stays at ten percent otherwise. For P-401, one thousand two hundred is less than one thousand "
  "five hundred, the condition is false, and Excel goes through Else, for one hundred twenty. For P-402, two thousand "
  "four hundred is above the threshold, and the Then part gives two hundred eighty-eight. P-403 receives eighty, and "
  "P-404 receives one hundred ninety-two. Finally, P-405 receives one hundred. The total is seven hundred eighty euros.",
  {"mille": "thousand", "fausse": "false", "seuil": "threshold", "quatre-vingts": "eighty", "enfin": "finally"}),
 "l5-exemple-3": (
  "Here is the third example. A sixth policy arrives, P-406, on row seven. With a loop from two to six, it would be "
  "left out. The third line of the code starts at the very bottom of column A, with Rows.Count, then it climbs up to "
  "the last filled cell. So the variable lastRow equals seven. The loop goes from two to lastRow, and P-406 receives "
  "two thousand times zero point twelve, which is two hundred forty. The total goes up to one thousand twenty euros, "
  "and there is nothing to change in the code next month.",
  {"rows.count": "rows.count", "remonte": "climbs", "jusqu'à": "last", "rien": "nothing"}),
 "l5-erreur": (
  "Watch out for a common mistake. We start the loop at one. On the first pass, i equals one, and the macro "
  "multiplies cell C1, the header Premium, by zero point one. A text cannot be multiplied, and Excel shows a type "
  "mismatch error. The loop must start at two, the first row of data.",
  {"un": "one", "l'en-tête": "header", "deux": "two"}),
 "l5-retenir": (
  "Here is what to remember. A For loop goes from row two to the last row, then Next. An If, Then, Else, End If "
  "condition chooses for each row. With Cells i, the cell changes on every pass. And the last filled row is worked "
  "out, so that the macro serves every month.",
  {"ligne": "row", "choisit": "chooses", "tour": "pass", "dernière": "last"}),
 "l6-definition": (
  "First, here is the definition. To run a macro in one click, you draw a shape with Insert, then Shapes, and you "
  "right-click the shape, then Assign Macro. When you open an .xlsm workbook, a yellow bar says that macros are "
  "disabled, with the Enable Content button. For a file that came from the internet, a red bar says that macros are "
  "blocked. Finally, Control and Z does not undo a macro, so you must save the workbook before running it.",
  {"affecter": "assign", "jaune": "yellow", "rouge": "red", "n'annule": "undo"}),
 "l6-intuition": (
  "In plain words, the button is a light switch that turns the macro on. But a macro can do anything in the "
  "workbook, and even on the computer. Enabling a stranger's macro is like handing them the keys to your house.",
  {"interrupteur": "switch", "clés": "keys"}),
 "l6-exemple-1": (
  "Here is a first example. Next to the table, you draw a rectangle with Insert, then Shapes. You type the text "
  "Calculate the commissions in the shape. Then you right-click the shape, you choose Assign Macro, and you select "
  "the macro Commissions3. From now on, one click on the button works out all the commissions.",
  {"texte": "text", "droit": "right-click", "clic#2": "click"}),
 "l6-exemple-2": (
  "Here is the second example. This macro clears the contents of cells D2 to D7. You run it, and the commissions "
  "disappear. You press Control and Z, but nothing comes back, because Excel cannot undo a macro. The rule is simple. "
  "You save the workbook before running a macro, or you test it on a copy.",
  {"efface": "clears", "lance": "run", "revient": "back", "enregistre": "save"}),
 "l6-exemple-3": (
  "Here is the third example. Three workbooks with macros open with the yellow bar. The first comes from the network "
  "drive of the actuarial team, from colleagues you know. You can enable the content. The second arrives by email "
  "from a stranger, with an urgent name. You never enable it. The third is your own report, on your computer, and you "
  "can enable it.",
  {"service": "team", "inconnu": "stranger", "propre": "own"}),
 "l6-erreur": (
  "Watch out for a serious mistake. An unknown email holds an urgent invoice in .xlsm format, and the file asks you "
  "to enable the content to see the invoice. If you enable the content, the macro can do anything on the computer. "
  "You close the file without enabling it, and you report it.",
  {"active": "enable#2", "ferme": "close"}),
 "l6-retenir": (
  "Here is what to remember. For a button, you draw a shape, then right-click and Assign Macro. You enable the content "
  "only for a trusted source. A red bar points to blocked macros in a file that came from the internet. And remember "
  "to save before running a macro.",
  {"forme": "shape", "confiance": "trusted", "rouge": "red", "enregistrer": "save"}),
}
