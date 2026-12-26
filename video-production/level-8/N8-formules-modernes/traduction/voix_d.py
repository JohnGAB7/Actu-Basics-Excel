"""Voix anglaise : exercices, projet, résumé et clôture (repères FR → EN)."""
VOIX = {
 "ex-00-titre": ("", {}),
 "ex-00-methode": (
  "Now it's time for the exercises. There are six, from simple to exam style, then a project that answers the "
  "question from the start. For each one, read the task, pause the video and work it out, before you look at the "
  "answer.", {}),
 "ex-01-enonce": (
  "Let's start with the first exercise. You reuse the age band formula, and the regional factor from the lesson, one "
  "point one for the North, zero point nine for the South, and one elsewhere. Find the band and the factor of these "
  "four insured people. Watch out for the insured who is exactly sixty. Pause the video and work it out.",
  {"pause": "pause"}),
 "ex-01-correction": (
  "Here is the answer. Nineteen is under twenty-five, so Young. Thirty is under sixty, so Adult. Exactly sixty is not "
  "less than sixty, this test is false, and the insured is Senior, like the one aged seventy-five. Now let's look at "
  "the factors. The East and the West are not in the list, they get the default value, one. The North gives one point "
  "one, and the South zero point nine.",
  {"dix-neuf": "nineteen", "pile": "exactly", "coefficients": "factors", "sud": "south"}),
 "ex-02-enonce": (
  "Here is the second exercise. For each situation, which error does Excel show? And what should you do, replace the "
  "error with IFERROR, replace it with IFNA, or fix the formula? Pause the video and work it out.",
  {"pause": "pause"}),
 "ex-02-correction": (
  "Here is the answer. A division by zero gives the error #DIV/0! It is expected, for a policy with no premium, and "
  "IFERROR replaces it with a text. A code missing from the table gives the error #N/A. You choose IFNA, which only "
  "replaces that error. Finally, a typo in the name of the function gives the error #NAME? You must not hide it, you "
  "must fix the formula.",
  {"division": "division", "absent": "missing", "cacher": "hide", "corriger": "fix"}),
 "ex-03-enonce": (
  "Here is the third exercise. The base is one thousand two hundred euros, in C2. You write the formula "
  "=LET(t,C2*1.5,f,t*0.1,t+f). What are the names t and f worth, and what result does the formula return? Pause the "
  "video and work it out.",
  {"pause": "pause"}),
 "ex-03-correction": (
  "Here is the answer. The name t receives the base multiplied by one point five, that is one thousand eight hundred. "
  "The name f receives a tenth of t, that is one hundred and eighty. The last argument is the final calculation, t "
  "plus f. So the formula gives one thousand eight hundred plus one hundred and eighty, that is one thousand nine "
  "hundred and eighty euros.",
  {"multipliée": "multiplied", "dixième": "tenth", "renvoie": "gives"}),
 "ex-04-enonce": (
  "Here is the fourth exercise. The Policies table holds the rated premiums of the five policies. In E2, write a "
  "single formula that shows the policy and the premium of the two smallest premiums, from the smallest to the "
  "largest. Pause the video and work it out.",
  {"pause": "pause"}),
 "ex-04-correction": (
  "Here is the answer. In E2, you write =TAKE(SORT(CHOOSECOLS(Policies,1,3),2,1),2). CHOOSECOLS keeps the policy and "
  "the premium. SORT orders the rows by the second column, and the one asks for ascending order. Finally, TAKE keeps "
  "the first two rows. The result then spills. P-505, nine hundred euros, then P-503, nine hundred and sixty euros.",
  {"choisircols": "choosecols", "croissant": "ascending", "premières": "first", "déverse": "spills"}),
 "ex-05-enonce": (
  "Here is the fifth exercise. With SUMPRODUCT, work out in C7 the total of the Health premiums, then in C8 the total "
  "of the premiums that are both North and Health. Write the formulas and the results. Pause the video and work it "
  "out.",
  {"pause": "pause"}),
 "ex-05-correction": (
  "Here is the answer. In C7, you write =SUMPRODUCT((D2:D6=\"Health\")*C2:C6). The test equals one for P-502 and P-504, "
  "the two Health policies. The total is one thousand three hundred and fifty plus one thousand three hundred and "
  "twenty, that is two thousand six hundred and seventy. In C8, you multiply the two tests, and you write "
  "=SUMPRODUCT((B2:B6=\"North\")*(D2:D6=\"Health\")*C2:C6). Only P-504 passes both tests, and the total is one "
  "thousand three hundred and twenty.",
  {"sommeprod": "sumproduct", "soit": "is#2", "multiplie": "multiply", "passe": "passes", "trois#3": "three#3"}),
 "ex-06-enonce": (
  "Here is the sixth exercise, exam style. The LAMBDA function was named MARGIN, with two parameters, the premium and "
  "the claims, and the calculation premium minus claims. What does =MARGIN(B2,C2) return for each policy? And what "
  "does the LAMBDA function return on its own, written in a cell without a value? Pause the video and work it out.",
  {"pause": "pause", "renvoie": "return"}),
 "ex-06-correction": (
  "Here is the answer. For P-501, one thousand minus four hundred gives six hundred. For P-502, one thousand five "
  "hundred minus nine hundred also gives six hundred. For P-503, eight hundred minus one thousand gives minus two "
  "hundred. The margin is negative, because the claims are higher than the premium. Finally, the LAMBDA function on "
  "its own, without values, returns the error #CALC!",
  {"aussi": "also", "négative": "negative", "calc": "calc"}),
 "ex-07-projet-enonce": (
  "Here, finally, is the Level 8 project, the question from the start. The premium of a policy is the base, multiplied "
  "by an age factor and by a regional factor. The age factor is one point three under twenty-five, one under sixty, "
  "and otherwise one point two. The regional factor is one point one for the North, zero point nine for the South, "
  "and one elsewhere. Create a PREMIUM function, with LET and LAMBDA. Then work out the five premiums, the North "
  "total with SUMPRODUCT, and the grand total. Pause the video, and write it all.",
  {"d'âge": "age", "régional": "regional", "fonction": "function", "total": "total"}),
 "ex-07-projet-fonction": (
  "Here is the answer. In the Name Manager, you create the name PREMIUM. The LAMBDA function takes three parameters, "
  "the age, the region and the base. Inside a LET, the name af receives the age factor, calculated with IFS. The name "
  "rf receives the regional factor, calculated with SWITCH. The final calculation is the product of the base by af "
  "and by rf.",
  {"paramètres": "parameters", "ca": "af", "cr": "rf", "produit": "product"}),
 "ex-07-projet-correction": (
  "In E2, you write =PREMIUM(B2,C2,D2). For P-501, twenty-two years old in the North, one thousand times one point "
  "three times one point one gives one thousand four hundred and thirty. You copy the formula. P-502 gives one "
  "thousand three hundred and fifty, P-503 nine hundred and sixty, P-504 one thousand three hundred and twenty, and "
  "P-505 nine hundred. In E7, the sum of the North premiums is two thousand seven hundred and fifty. In E8, the grand "
  "total is five thousand nine hundred and sixty euros. If a factor changes, you edit the PREMIUM function only once.",
  {"écrit": "write", "quatre": "four", "recopie": "copy", "e7": "e7", "général": "grand"}),
 "ex-90-resume": (
  "Let's sum up Level 8. IFS and SWITCH replace nested IFs. IFERROR replaces an expected error, and IFNA only replaces "
  "the #N/A error. LET gives a name to the steps of a calculation. SEQUENCE, CHOOSECOLS, TAKE and VSTACK return whole "
  "tables, as long as the spill range is empty. SUMPRODUCT makes totals with conditions, and LAMBDA creates your own "
  "function.",
  {"imbriqués": "nested", "prévue": "expected", "étapes": "steps", "déversement": "spill", "lambda": "lambda"}),
 "ex-91-action": (
  "If this video helped you, like it, share it and subscribe. And tell me in the comments how many exercises you got "
  "right out of six, and which old formula you will replace with a modern one!", {}),
 "ex-92-suite": (
  "Coming next is Level 9, simulation and financial calculations. You will build scenario tables, goal seeks, loans "
  "and investments, with the formulas from this level.", {}),
 "ex-93-merci": (
  "Thank you for following all of Level 8. Well done for your work, and see you very soon on Actu-Basics!", {}),
 "ex-99-fin": ("", {}),
}
