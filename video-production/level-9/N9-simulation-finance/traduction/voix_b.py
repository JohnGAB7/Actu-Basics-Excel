"""Voix anglaise : leçons 3 et 4 (repères FR → EN)."""
VOIX = {
 # ---------------------------------------------------------------- leçon 3
 "l3-definition": (
  "Here is the definition first. Goal Seek is on the Data tab, in the What-If Analysis menu. You give it three "
  "things. The set cell is the one that holds the formula. The to value is the result you want. The by changing cell "
  "is an input of the model, a typed value, never a formula. Excel tries values, closer and closer, until it gets "
  "the result you want.",
  {"scénarios": "what-if", "formule": "formula", "voulu": "want", "jamais": "never"}),
 "l3-intuition": (
  "In plain words, usually, you start from the inputs to find the result. With Goal Seek, you start from the result "
  "you want, then Excel finds the input that leads to it.",
  {"d'habitude": "usually", "puis": "then"}),
 "l3-exemple-1": (
  "Here is a first example. Actu-Basics Insurance collects one hundred thousand euros of premiums, pays seventy-two "
  "thousand euros of claims, and its expenses are twenty percent of the premiums. The result is eight thousand "
  "euros. What level of premiums gives a zero result? We open Goal Seek. The set cell is B4, the to value is zero, "
  "and the by changing cell is B1. Then we click OK. Excel finds ninety thousand euros of premiums. We check by hand. "
  "Zero point eight times the premiums remain after expenses, and this must equal seventy-two thousand. So the "
  "premiums are seventy-two thousand divided by zero point eight, ninety thousand.",
  {"ouvre": "open", "ok": "ok", "vérifie": "check"}),
 "l3-exemple-2": (
  "Let's move on to the second example, the exam question from the start. We take the loan of twenty thousand euros "
  "again. You can only pay four hundred euros a month. So how much can you borrow? We open Goal Seek. We want B4 to "
  "reach minus four hundred, by changing the amount in B1. Then we click OK. Excel finds seventeen thousand and "
  "thirty-two euros and thirteen cents. A quick check with the PV function, which does this calculation in reverse "
  "directly. We get the same amount.",
  {"ouvre": "open", "ok": "ok", "contrôle": "check"}),
 "l3-exemple-3": (
  "Here is the third example. The investment of ten thousand euros at three percent gives eleven thousand five "
  "hundred and ninety-two euros in five years. What rate would reach twelve thousand euros? We open Goal Seek, B4 "
  "must equal twelve thousand, by changing the rate in B2. Then we click OK. Excel finds three point seven one percent. "
  "Here, a formula also exists. One point two to the power of one fifth, minus one, gives the same rate.",
  {"ouvre": "open", "ok": "ok", "formule": "formula"}),
 "l3-exemple-4": (
  "Here is a fourth example, an intended circular reference. A circular reference is a formula that depends on its "
  "own cell, directly or through other cells. Actu-Basics Insurance, a fictional company, needs twenty thousand euros "
  "net. The bank charges fees of two percent of the amount borrowed. So the fees depend on the amount, and the amount "
  "depends on the fees. In B2, we write the fees, two percent of B3. In B3, the amount borrowed equals B1 plus B2. "
  "Excel shows a circular reference warning. To solve it on purpose, we turn on iterative calculation, in File, "
  "Options, Formulas. Excel then recalculates in a loop. Twenty thousand, then twenty thousand four hundred, then "
  "twenty thousand four hundred and eight, and the value settles. As a check, twenty thousand divided by zero point "
  "nine eight gives twenty thousand four hundred and eight euros and sixteen cents. So we must borrow this amount to "
  "keep twenty thousand euros.",
  {"écrit": "write", "b3#2": "b3#2", "avertissement": "warning", "itératif": "iterative", "boucle": "loop",
   "vérification": "check"}),
 "l3-erreur": (
  "Watch out for a common mistake. We want a zero result, and we choose to change the expenses, cell B3. Excel shows "
  "a message. Cell must contain a value. Cell B3 holds a formula, twenty percent of the premiums, and Excel cannot "
  "overwrite it. The by changing cell must be a typed input, here the premiums in B1.",
  {"frais": "expenses", "message": "message", "saisie": "typed"}),
 "l3-retenir": (
  "Here are the key points. Goal Seek is under Data, then What-If Analysis. The set cell holds the formula, and the "
  "by changing cell is a typed input. Goal Seek changes only one cell. And you check the result with an inverse "
  "formula when one exists. And for an intended circular reference, you turn on iterative calculation.",
  {"scénarios": "what-if", "entrée": "input", "seule": "only", "inverse": "inverse", "circulaire": "circular"}),
 # ---------------------------------------------------------------- leçon 4
 "l4-definition": (
  "Here is the definition first. A data table, in What-If Analysis, computes a result for each value of an input. "
  "You type the values to test in a column, the result formula at the top, on the right, and you give the input cell "
  "that Excel must replace. With two inputs, you get a grid, with the formula in the corner. The Scenario Manager "
  "stores named sets of values, and its summary shows them side by side.",
  {"chaque": "each", "coin": "corner", "nommés": "named", "côte": "side"}),
 "l4-intuition": (
  "In plain words, instead of retyping each value to see what changes, you see every assumption at a glance, and you "
  "understand how the result reacts.",
  {"retaper": "retyping", "réagit": "reacts"}),
 "l4-exemple-1": (
  "Here is a first example. We take the loan of twenty thousand euros over forty-eight months again. In D2 to D5, we "
  "type four rates, from four to seven percent. In E1, the formula =B4 returns the model's monthly payment. We select "
  "D1 to E5 and open the data table. The rates are in a column, so the column input cell is B2. Then we click OK. Each row "
  "replaces B2 with its rate and recalculates the payment. One rate point costs about nine euros a month.",
  {"renvoie": "returns", "ouvre": "open", "ok": "ok", "point": "point"}),
 "l4-exemple-2": (
  "Let's move on to the second example, a two-variable table. In the corner, A1, the formula =B4. The terms, "
  "thirty-six, forty-eight and sixty months, are in a row. The rates are in a column. We select the whole grid and "
  "open the data table. The row input cell is the term, B3, and the column input cell is the rate, B2. We click OK, "
  "and the twelve monthly payments appear. A longer term lowers the payment, but you pay for longer.",
  {"ouvre": "open", "ok": "ok", "allonger": "longer"}),
 "l4-exemple-3": (
  "Here is the third example, the Scenario Manager. For one hundred thousand euros of premiums, Actu-Basics "
  "Insurance imagines three scenarios for claims and expenses. In the manager, we add the Optimistic scenario, with "
  "its changing cells, then the Central and the Pessimistic ones. The Summary button creates a table that shows all "
  "three side by side. Optimistic, the result is seventeen thousand euros. Central, eight thousand remain. In the "
  "pessimistic scenario, one hundred thousand minus eighty-five thousand minus twenty-two thousand gives a loss of "
  "seven thousand euros.",
  {"ajoute": "add", "synthèse": "summary", "pessimiste#2": "pessimistic#2"}),
 "l4-erreur": (
  "Watch out for a common mistake. The table is on one sheet, and we choose an input cell on another sheet, the "
  "assumptions sheet. Excel shows a message. Input cell reference is not valid. The input cell must be on the same "
  "sheet as the table. Place the table next to the model, or link a cell of this sheet to the assumptions.",
  {"feuille": "sheet", "message": "message", "même": "same"}),
 "l4-retenir": (
  "Here are the key points. For a one-variable table, the values go in a column and the formula at the top right. "
  "With two inputs, the formula goes in the corner, with one input in a row and one in a column. The input cell is "
  "on the same sheet as the table. And scenarios are named sets, compared by the summary.",
  {"droite": "right", "coin": "corner", "feuille": "sheet", "synthèse": "summary"}),
}
