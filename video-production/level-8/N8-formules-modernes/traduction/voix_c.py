"""Voix anglaise : leçons 5 et 6 (repères FR → EN)."""
VOIX = {
 # ---------------------------------------------------------------- leçon 5
 "l5-definition": (
  "Here is the definition first. SUMPRODUCT takes several ranges of the same size. It multiplies the values row by row, then "
  "adds up all the products. A test on a range, for example regions equal to North, gives true or false for each "
  "row, which the calculation treats as one or zero. By multiplying tests, you apply several conditions at once.",
  {"taille": "size", "ligne": "row", "test": "test", "conditions": "conditions"}),
 "l5-intuition": (
  "In plain words, SUMPRODUCT makes a till receipt. On each line, the quantity times the price, then the total at the "
  "bottom. And a test that equals zero simply removes the line from the total.",
  {"total": "total", "efface": "removes"}),
 "l5-exemple-1": (
  "Here is a first example. For each product, you know the number of policies and the average premium. In C5, you "
  "write =SUMPRODUCT(B2:B4,C2:C4). Excel multiplies row by row. One hundred and twenty times one thousand, eighty "
  "times one thousand four hundred, and fifty times nine hundred. Then it adds them up, one hundred and twenty "
  "thousand plus one hundred and twelve thousand plus forty-five thousand, that is two hundred and seventy-seven "
  "thousand euros of premiums.",
  {"écrit": "write", "multiplie": "multiplies", "additionne": "adds"}),
 "l5-exemple-2": (
  "Let's move on to the second example. You want the total of the North premiums. In C7, you write "
  "=SUMPRODUCT((B2:B6=\"North\")*C2:C6). Excel tests each region, and gets one, zero, zero, one, zero. It multiplies "
  "these figures by the premiums, and only one thousand four hundred and thirty and one thousand three hundred and "
  "twenty are left. The North total is two thousand seven hundred and fifty euros.",
  {"écrit": "write", "teste": "tests", "multiplie": "multiplies", "deux": "two"}),
 "l5-exemple-3": (
  "Here is the third example, with two conditions. You want the Car premiums of the South. In C7, you write "
  "=SUMPRODUCT((B2:B6=\"South\")*(D2:D6=\"Car\")*C2:C6). The first test equals one for the South policies, and the "
  "second for the Car policies. Their product equals one only when both are true, here for the single policy P-505. "
  "The total is nine hundred euros.",
  {"écrit": "write", "produit": "product", "seul": "single", "neuf": "nine"}),
 "l5-erreur": (
  "Watch out for a common mistake. Here SUMPRODUCT was written with the range B2 to B4, three rows, and the range C2 "
  "to C5, four rows. Excel cannot match the rows, and it returns the error #VALUE! The ranges must have the same "
  "size, here B2 to B4 and C2 to C4.",
  {"valeur": "value", "même": "same"}),
 "l5-retenir": (
  "Here are the key points. SUMPRODUCT multiplies row by row, then adds up. A test on a range equals one or zero, and works as a "
  "condition. You multiply the tests to combine the conditions. And all the ranges have the same size.",
  {"additionne": "adds", "condition": "condition", "cumuler": "combine", "taille": "size"}),
 # ---------------------------------------------------------------- leçon 6
 "l6-definition": (
  "Here is the definition first. The LAMBDA function creates a custom function. It takes parameter names, then a calculation "
  "that uses them. To test it, you write the values of the parameters in brackets, at the very end. Then you give it "
  "a name in the Formulas tab, with the Name Manager. After that, you use it across the whole workbook, like an Excel "
  "function.",
  {"paramètres": "parameter", "tester": "test", "gestionnaire": "manager", "ensuite": "after"}),
 "l6-intuition": (
  "In plain words, a LAMBDA function is a recipe in your name. The parameters are the ingredients, the calculation is "
  "the recipe. You write it only once, and everyone can cook it with their own ingredients.",
  {"recette": "recipe", "ingrédients": "ingredients"}),
 "l6-exemple-1": (
  "Here is a first example. At Actu-Basics Insurance, a fictional tax of nine percent is added to the premium. You "
  "write the function and test it straight away, with =LAMBDA(p,p*1.09)(1000). The parameter p receives the value one "
  "thousand, written in the last brackets. The calculation gives one thousand times one point zero nine, that is one "
  "thousand and ninety.",
  {"écrit": "write", "p#3": "p#3", "mille#3": "thousand#3"}),
 "l6-exemple-2": (
  "Let's move on to the second example. In the Formulas tab, you open the Name Manager, then New. You type the name "
  "ADDTAX, and in Refers to, you write the LAMBDA function, without the test values. Then you click OK. In C2, you write "
  "=ADDTAX(B2), and you copy the formula. For P-502, one thousand five hundred times one point zero nine gives one "
  "thousand six hundred and thirty-five. If the tax changes, you edit the name only once.",
  {"ok": "ok", "écrit#2": "write#2", "recopie": "copy", "change": "changes"}),
 "l6-exemple-3": (
  "Here is the third example, with two parameters. You name PRICING the function "
  "=LAMBDA(age,base,base*IFS(age<25,1.3,age<60,1,TRUE,1.2)). It multiplies the base by an age factor. In D2, you write "
  "=PRICING(B2,C2). P-501 is twenty-two, a young driver, and the base of one thousand euros becomes one thousand three "
  "hundred. You copy the formula. P-503, at sixty-seven, goes from eight hundred to nine hundred and sixty.",
  {"écrit": "write", "jeune": "young", "recopie": "copy"}),
 "l6-erreur": (
  "Watch out for a common mistake. You write the LAMBDA function in a cell, with no value for the parameter. Excel "
  "shows the error #CALC!, because it doesn't know what value to give to p. A LAMBDA on its own calculates nothing. "
  "You call it with a value in brackets, here A2, or you name it in the Name Manager.",
  {"calc": "calc", "l'appelle": "call"}),
 "l6-retenir": (
  "Here are the key points. LAMBDA creates your own function, with parameters then a calculation. You test it with values in "
  "brackets, then you name it in the Name Manager. On its own in a cell, without a value, it returns #CALC!",
  {"propre": "own", "teste": "test", "nommer": "name", "seule": "its"}),
}
