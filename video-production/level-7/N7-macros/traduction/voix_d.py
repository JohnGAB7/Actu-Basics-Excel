"""Voix anglaise : exercices, projet, résumé et fin (repères FR → EN)."""
VOIX = {
 "ex-00-titre": ("", {}),
 "ex-00-methode": (
  "Now it is time for the exercises. There are six of them, from simple to exam style, then a project that answers "
  "the question from the start. They use the policies from the lessons. For each one, read the question and the code, "
  "pause the video and work it out before you look at the solution.", {}),
 "ex-01-enonce": (
  "Let's start with the first exercise. Here are four proposed names for a macro. Which ones are valid, and why? And "
  "in which format must you save the workbook to keep the macro? Pause the video and work it out.",
  {"pause": "pause"}),
 "ex-01-correction": (
  "Here is the solution. Format headers is not valid, because a macro name cannot contain a space. FormatHeaders is "
  "valid, as one word. One Total is not valid, because a name cannot start with a digit. Total, underscore, Month is "
  "valid, the underscore is allowed. Finally, you save the workbook in the .xlsm format.",
  {"d'espace": "space", "chiffre": "digit", "xlsm": "xlsm"}),
 "ex-02-enonce": (
  "On to the second exercise. This macro was recorded with relative references. You place the cursor in D3, then you "
  "run the macro three times in a row. Which cells hold the word Checked, and where is the cursor at the end? Pause "
  "the video and work it out.", {}),
 "ex-02-correction": (
  "Here is the solution. On the first run, the macro writes Checked in D3, then it goes down one row, to D4. The "
  "second run marks D4 and goes down to D5. The third run marks D5 and goes down to D6. So the word Checked is in D3, "
  "D4 and D5, and the cursor ends in D6.",
  {"premier": "first", "descend": "down", "deuxième": "second", "troisième": "third", "finit": "ends"}),
 "ex-03-enonce": (
  "Here is the third exercise. Read this procedure line by line. How many statements does Excel really run, and what "
  "happens to cell A1 of the Summary sheet? Pause the video and work it out.", {}),
 "ex-03-correction": (
  "Here is the solution. Sub and End Sub mark the procedure, they are not actions on the sheet. The second line is a "
  "comment, which does not run. That leaves the line that writes the text Policies 2026 in A1, then the two lines "
  "that make A1 bold and size fourteen. So Excel runs three statements.",
  {"délimitent": "mark", "commentaire": "comment", "texte": "text", "gras": "bold", "trois": "three"}),
 "ex-04-enonce": (
  "Here is the fourth exercise. Which cells do Cells three, three and Cells six, three point to? What will cell C8 "
  "hold, and which message will appear? Pause the video and work it out.", {}),
 "ex-04-correction": (
  "Here is the solution. Cells three, three is row three and column three, so cell C3, two thousand four hundred. "
  "Cells six, three is cell C6, one thousand. So the total is three thousand four hundred, and the macro writes it in "
  "C8. Finally, the message shows South premiums, followed by three thousand four hundred.",
  {"c3": "c3", "c6": "c6", "total": "total", "message": "message", "sud": "south"}),
 "ex-05-enonce": (
  "Here is the fifth exercise, exam style. What is the value of the variable lastRow, and how many passes does the "
  "loop make? What does the macro write in column D, and how many policies are classified Large? Pause the video and "
  "work it out.", {}),
 "ex-05-correction": (
  "Here is the solution. The last filled cell of column A is on row seven, so lastRow equals seven, and the loop "
  "makes six passes, from two to seven. For P-401, one thousand two hundred is below the threshold, and the macro "
  "writes Small. For P-402, two thousand four hundred reaches the threshold, and it writes Large. The next policies "
  "give Small, Large, Small and Large. In the end, there are three Large policies and three Small policies.",
  {"sept": "seven", "sous": "below", "atteint": "reaches", "suivants": "next", "donc#2": "end"}),
 "ex-06-enonce": (
  "Here is the sixth exercise. For each of these four situations, what is the good practice? Pause the video and "
  "work it out.", {"pause": "pause"}),
 "ex-06-correction": (
  "Here is the solution. Before running the ClearAll macro, you save the workbook, because it cannot be undone. The "
  "team workbook comes from a trusted source, so you can enable the content. The unknown attachment must never be "
  "enabled. And to run a macro in one click, you draw a shape, then you assign the macro to it.",
  {"effacer": "clearall", "service": "team", "inconnue": "unknown", "forme": "shape"}),
 "ex-07-projet-enonce": (
  "Finally, here is the Level 7 project, the question from the start. Write a MonthlyReport macro in four steps. "
  "One, make the headers bold. Two, find the last filled row. Three, work out the commission of each policy, twelve "
  "percent if the premium reaches one thousand five hundred euros, otherwise ten percent. Four, show the total of the "
  "commissions, and run the macro with a button. Pause the video, and write all the code.",
  {"gras": "bold", "dernière": "last", "commission": "commission", "bouton": "button"}),
 "ex-07-projet-correction": (
  "Here is the solution. We type the procedure MonthlyReport. The first statement makes the headers bold. Then the "
  "variable lastRow finds row seven, the row of P-406. The loop then works out each commission. For P-401, one "
  "hundred twenty euros, and for P-402, two hundred eighty-eight. The other policies give eighty, one hundred "
  "ninety-two, one hundred, and two hundred forty for P-406. The variable total receives the sum of the commissions, "
  "and the message shows one thousand twenty euros. All that is left is to assign the macro to a button, and the "
  "report is redone every month in one click.",
  {"procédure": "procedure", "gras": "bold", "derniere": "lastrow", "calcule": "works", "autres": "other",
   "somme": "sum", "message": "message", "bouton": "button"}),
 "ex-90-resume": (
  "Let's sum up Level 7. You record a macro, then you keep the workbook in the .xlsm format. Relative references make "
  "the macro start from the active cell. You read the code in the editor, one statement per line, and you step "
  "through it with F8. You point to cells with Range or Cells, you store values in variables, and MsgBox shows a "
  "message. Finally, a loop and a condition handle every policy, a button runs the macro, and you only enable "
  "trusted macros.",
  {"enregistre": "record", "relatives": "relative", "lit": "read", "cells": "cells", "boucle": "loop"}),
 "ex-91-action": (
  "If this video helped you, like it, share it and subscribe. And tell me in the comments how many exercises out of "
  "six you got right, and which repetitive task you will automate with a macro!", {}),
 "ex-92-suite": (
  "Coming next is Level 8, modern formulas. You will write shorter and safer formulas, which choose, name their "
  "steps and return whole tables.", {}),
 "ex-93-merci": (
  "Thank you for following all of Level 7. Well done for your work, and see you very soon on Actu-Basics!", {}),
 "ex-99-fin": ("", {}),
}
