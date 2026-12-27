"""Voix anglaise : ouverture, chapitres, leçons 1 et 2 (repères FR → EN)."""
VOIX = {
 "n8-00-titre": ("", {}),
 "n8-01-accueil": (
  "Hello and welcome to Actu-Basics! In this video, you follow all of Excel Level 8, modern formulas. There are six "
  "lessons, then six fully worked exercises, and finally a project, an insurer's rate table in a single function.",
  {"leçons": "lessons", "exercices": "exercises", "projet": "project"}),
 "n8-02-accroche": (
  "Let's start with an exam question. At Actu-Basics Insurance, a fictional company, the premium of a policy is the "
  "base, multiplied by an age factor and by a regional factor. How can you write this rule only once, without nested "
  "IFs, so that the whole workbook uses it, and you only need to edit one place when a factor changes? Keep your "
  "method in mind. By the end of the video, you will be able to write this function.",
  {"coefficient": "factor", "change": "changes"}),
 "ch-01": ("Let's begin with the first chapter, IFS and SWITCH, to choose between several cases without nested IFs.", {}),
 "ch-02": ("You can choose between several cases. Second chapter, IFERROR and IFNA, to replace expected errors.", {}),
 "ch-03": ("The errors are under control. Third chapter, the LET function, to give a name to the steps of a calculation.", {}),
 "ch-04": ("Your formulas are easier to read. Fourth chapter, dynamic arrays, which return whole tables.", {}),
 "ch-05": ("You can return tables. Fifth chapter, SUMPRODUCT, to multiply and then add, with conditions.", {}),
 "ch-06": ("One step is left. Sixth chapter, LAMBDA, to create your own function and use it across the whole workbook.", {}),
 # ---------------------------------------------------------------- leçon 1
 "l1-definition": (
  "Here is the definition first. The IFS function takes pairs, a test and then the value to return if that test is true. "
  "Excel checks the pairs in order, and the first true test wins. You often finish with the test TRUE, which is always "
  "true, to give a default value. The SWITCH function takes an expression and compares it with a list of values, each "
  "with its result, then a default result. In both cases, there is only one set of brackets, instead of several "
  "nested IFs.",
  {"premier": "first", "défaut": "default", "compare": "compares", "parenthèses": "brackets"}),
 "l1-intuition": (
  "In plain words, IFS is a railway switch. You go down the list of questions, and you stop at the first yes. SWITCH "
  "is more like a cloakroom. You look for the tag that matches, and you take what is stored behind it.",
  {"descend": "down", "l'étiquette": "tag"}),
 "l1-exemple-1": (
  "Here is a first example. At Actu-Basics Insurance, a fictional company, the age of the insured gives a band. Under "
  "twenty-five, that's Young, under sixty, that's Adult, and otherwise it's Senior. In C2, you write "
  "=IFS(B2<25,\"Young\",B2<60,\"Adult\",TRUE,\"Senior\"). For P-501, twenty-two is less than twenty-five, the first "
  "test is true, and Excel returns Young. You copy the formula down to C6. Let's look at P-504, who is exactly "
  "twenty-five. The test twenty-five less than twenty-five is false. The next test is true, so P-504 is Adult.",
  {"écrit": "write", "vingt-deux": "twenty-two", "recopie": "copy", "vingt-cinq#3": "twenty-five#3"}),
 "l1-exemple-2": (
  "Let's move on to the second example. Each region has a factor, one point one for the North, zero point nine for "
  "the South, and one everywhere else. In C2, you write =SWITCH(B2,\"North\",1.1,\"South\",0.9,1). Excel compares B2 "
  "with the list. B2 is North, so the result is one point one. You copy the formula. The South gets zero point nine. "
  "For the East, no value in the list matches, and Excel takes the last argument, the default value, one.",
  {"écrit": "write", "nord#3": "north#3", "recopie": "copy", "défaut": "default"}),
 "l1-exemple-3": (
  "Here is the third example. Before, you wrote the band with two nested IFs. The second IF hides in the third "
  "argument of the first one, and you have to close two brackets at the end. With more cases, the formula becomes "
  "unreadable. So you replace the nested IFs with IFS. The five bands stay the same, and each case reads as a pair, a "
  "test and then its value.",
  {"remplace": "replace", "mêmes": "same"}),
 "l1-erreur": (
  "Watch out for a common mistake. Here, the test under sixty was written before the test under twenty-five. For "
  "P-501, twenty-two is less than sixty, this first test is true, and Excel returns Adult. The test for under "
  "twenty-five is never reached. You must write the tests from the strictest to the widest, first under twenty-five, "
  "then under sixty.",
  {"adulte": "adult", "jamais": "never", "strict": "strictest"}),
 "l1-retenir": (
  "Here are the key points. IFS takes pairs, a test and then a value, and the first true test wins. You write the tests from the "
  "strictest to the widest, and you finish with TRUE for the default value. SWITCH compares an expression with a "
  "list, with a default result. And you no longer need nested IFs.",
  {"paires": "pairs", "strict": "strictest", "liste": "list", "imbriqués": "nested"}),
 # ---------------------------------------------------------------- leçon 2
 "l2-definition": (
  "Here is the definition first. The IFERROR function calculates a value, and if that value is an error, whatever it may "
  "be, it replaces it with what you give it. The IFNA function is more precise. It replaces only the #N/A error, "
  "which lookup functions return when the value you look for is not found. With IFNA, other errors stay visible, and "
  "a badly written formula shows straight away.",
  {"soit": "be", "seulement": "only", "trouvée": "found", "visibles": "visible"}),
 "l2-intuition": (
  "In plain words, IFERROR is a big net that catches everything that falls, even what you would have wanted to see. "
  "IFNA is a targeted net, which only catches the expected case, the value that cannot be found.",
  {"attrape": "catches", "prévu": "expected"}),
 "l2-exemple-1": (
  "Here is a first example. The claims ratio divides the claims by the premium. For P-501, four hundred divided by "
  "one thousand gives forty percent, and for P-502, nine hundred divided by one thousand five hundred gives sixty "
  "percent. But P-503 is cancelled, its premium is zero, and the division by zero returns #DIV/0! You wrap the "
  "calculation in IFERROR, and you write =IFERROR(C2/B2,\"No premium\"). P-503 now shows No premium, instead of the "
  "error.",
  {"division": "division", "entoure": "wrap", "affiche": "shows"}),
 "l2-exemple-2": (
  "Let's move on to the second example. In C2, XLOOKUP looks for the product code in the Products table. It finds Car "
  "for P-501 and Health for P-502. But the life insurance code of P-503 is not in the table, and XLOOKUP returns #N/A. You wrap "
  "the lookup in IFNA, and you write =IFNA(XLOOKUP(B2,Products[Code],Products[Label]),\"Unknown\"). The missing code "
  "now shows Unknown.",
  {"trouve": "finds", "entoure": "wrap", "inconnu#2": "unknown#2"}),
 "l2-exemple-3": (
  "Here is the third example, to choose between the two. Here, there is a typo in the name of the function, XLOOKP "
  "without the U. Excel returns the error #NAME?, but IFERROR hides it, and all three policies show Unknown, even Car "
  "and Health. With IFNA, the name error stays visible, because only the #N/A error is replaced. So you see the typo, "
  "you fix the name of the function, and only the truly missing code shows Unknown.",
  {"faute": "typo", "si.non.disp": "ifna", "corrige": "fix"}),
 "l2-erreur": (
  "Watch out for a common mistake. Here the error was replaced with zero, with IFERROR, C2 divided by B2, comma, "
  "zero. P-503 shows zero percent, as if this policy had no claims. And the average of the ratios drops to thirty-three "
  "point three percent, instead of fifty. With the text No premium, AVERAGE ignores the cell, and the average of forty "
  "and sixty does give fifty percent.",
  {"zéro#2": "zero#2", "moyenne": "average", "ignore": "ignores"}),
 "l2-retenir": (
  "Here are the key points. IFERROR replaces every error, and IFNA only the #N/A error. For a lookup, you prefer IFNA, because a "
  "formula typo must stay visible. And you replace an error with a clear text, never with a fake zero that skews the "
  "calculations.",
  {"toutes": "every", "recherche": "lookup", "visible": "visible", "texte": "text"}),
}
