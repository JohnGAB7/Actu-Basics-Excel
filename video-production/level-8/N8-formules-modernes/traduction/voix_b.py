"""Voix anglaise : leçons 3 et 4 (repères FR → EN)."""
VOIX = {
 # ---------------------------------------------------------------- leçon 3
 "l3-definition": (
  "Here is the definition first. The LET function takes pairs, a name and then its value, and finally a calculation that "
  "uses these names. Each value is calculated only once, even if its name comes back several times. A name can be "
  "used in the following values. And the last argument is always the calculation that the formula returns.",
  {"paires": "pairs", "fois": "once", "suivantes": "following", "dernier": "last"}),
 "l3-intuition": (
  "In plain words, LET does what you do on a maths paper. Let p equal the base times the factor, then calculate with "
  "p. The formula then reads like a line of reasoning, step by step.",
  {"posons": "equal", "raisonnement": "reasoning"}),
 "l3-exemple-1": (
  "Here is a first example. The premium is the base times the factor, with a five percent discount when it goes over "
  "one thousand five hundred euros. Without LET, you write =IF(B2*C2>1500,B2*C2*0.95,B2*C2). The product B2 times C2 "
  "appears three times. For P-501, one thousand times one point three gives one thousand three hundred, with no "
  "discount. You name this product p, and you write =LET(p,B2*C2,IF(p>1500,p*0.95,p)). You copy the formula. For "
  "P-502, one thousand five hundred times one point two gives one thousand eight hundred, which is over the threshold, "
  "and the discount gives one thousand seven hundred and ten. The result is the same, but p is written only once.",
  {"trois": "three", "nomme": "name", "recopie": "copy", "même": "same"}),
 "l3-exemple-2": (
  "Let's move on to the second example. You can set several names in the same LET. In D2, you now write "
  "=LET(base,B2,factor,C2,p,base*factor,IF(p>1500,p*0.95,p)). The base is in B2, the factor in C2, and p is "
  "calculated with the two previous names, base times factor. The premiums don't change, but the formula reads like "
  "a sentence, without looking up what each cell contains.",
  {"plusieurs": "several", "base#3": "base#3", "lit": "reads"}),
 "l3-exemple-3": (
  "Here is the third example, a trick to check a formula. On the row of P-502, you replace the final calculation with "
  "the name p. The cell shows one thousand eight hundred, the value of this step. You can see that it is indeed over "
  "one thousand five hundred, so the discount must apply. Then you put the final calculation back, and the cell "
  "returns to one thousand seven hundred and ten.",
  {"remplace": "replace", "dépasse": "over", "remet": "back"}),
 "l3-erreur": (
  "Watch out for a common mistake. Here LET was written with the name p and its value, then the bracket was closed. "
  "You confirm, and Excel refuses the formula, with the message too few arguments. The final calculation is missing, "
  "the last argument. You add the calculation after the pairs, and the formula returns one thousand three hundred.",
  {"valide": "confirm", "manque": "missing", "ajoute": "add"}),
 "l3-retenir": (
  "Here are the key points. LET takes pairs, a name and its value, then the final calculation. Each name is calculated once and "
  "reused everywhere. To check a step, you briefly replace the final calculation with a name. And you never forget "
  "the last argument.",
  {"paires": "pairs", "réutilisé": "reused", "vérifier": "check", "n'oublie": "forget"}),
 # ---------------------------------------------------------------- leçon 4
 "l4-definition": (
  "Here is the definition first. These functions return a whole table, which spills over several cells, like FILTER and "
  "SORT in Level 4. SEQUENCE creates a series of numbers, with a number of rows, of columns, a start and a step. "
  "CHOOSECOLS keeps only some columns of a table. TAKE keeps the first rows. And VSTACK stacks several tables one "
  "under the other.",
  {"suite": "series", "garde": "keeps", "premières": "first", "empile": "stacks"}),
 "l4-intuition": (
  "In plain words, these functions are bricks. Each one takes a table and returns another one. You nest them, and you "
  "read the formula from the inside out.",
  {"renvoie": "returns", "l'intérieur": "inside"}),
 "l4-exemple-1": (
  "Here is a first example. You prepare a forecast table over five years. In A2, you write =SEQUENCE(5,1,2026). Five "
  "rows, one column, starting at twenty twenty-six. Excel spills the years from twenty twenty-six to twenty thirty, "
  "from A2 to A6. A fourth argument would give the step, for example five, to move forward five years at a time.",
  {"écrit": "write", "déverse": "spills", "pas": "step"}),
 "l4-exemple-2": (
  "Let's move on to the second example. You want the three largest premiums. In E2, you write "
  "=TAKE(SORT(CHOOSECOLS(Policies,1,3),2,-1),3). You read from the inside. CHOOSECOLS keeps columns one and three, the "
  "policy and the premium. SORT orders this table by its second column, with minus one for descending order. "
  "Finally, TAKE keeps the first three rows. The podium appears, P-501, P-502 and P-504.",
  {"écrit": "write", "choisircols#2": "choosecols#2", "trier#2": "sort#2", "prendre#2": "take#2", "podium": "podium"}),
 "l4-exemple-3": (
  "Here is the third example. The January policies and the February ones are in two structured tables. In D2, you "
  "write =VSTACK(January,February). Excel puts the February rows just below the January ones, and you get four "
  "policies in a single table. If you add a row to one of the two tables, it also appears in the result.",
  {"écrit": "write", "dessous": "below", "ligne": "row"}),
 "l4-erreur": (
  "Watch out for a common mistake. Cell A4 holds a note, to check. You write the same SEQUENCE formula in A2, and "
  "Excel shows #SPILL! The result needs cells A2 to A6, but A4 is not empty. You clear A4, and Excel spills the five "
  "years at once.",
  {"propagation": "spill", "vide": "clear", "déverse": "spills"}),
 "l4-retenir": (
  "Here are the key points. SEQUENCE creates a series of numbers. CHOOSECOLS keeps columns, and TAKE keeps the first rows. VSTACK "
  "stacks several tables. You read nested formulas from the inside, and you keep the spill range empty.",
  {"suite": "series", "colonnes": "columns", "empile": "stacks", "libre": "empty"}),
}
