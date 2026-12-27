"""Voix anglaise : exercices, projet et clôture (repères FR → EN)."""
VOIX = {
 "ex-00-titre": ("", {}),
 "ex-00-methode": (
  "Now it's time for the exercises. There are six, from simple to exam style, then a project that simulates a "
  "thousand years of claims. For each one, read the question, pause the video and work it out, before you watch "
  "the solution.", {}),
 "ex-01-enonce": (
  "Let's start with the first exercise. A policyholder invests five thousand euros at two percent a year for eight "
  "years. How much will they have at the end? They also borrow fifteen thousand euros at four point eight percent a "
  "year, repaid over thirty-six months. What is the monthly payment? Pause the video and work it out.",
  {"pause": "pause"}),
 "ex-01-correction": (
  "Here is the solution. For the investment, we accumulate with the FV function, at a rate of two percent, over "
  "eight periods, with minus five thousand as the present value. We get five thousand eight hundred and fifty-eight "
  "euros and thirty cents, which is five thousand times one point zero two to the power of eight. For the loan, we "
  "divide the rate by twelve, so zero point four percent a month, over thirty-six months. The monthly payment is "
  "four hundred and forty-eight euros and twenty-two cents.",
  {"capitalise": "accumulate", "douze": "twelve", "mensualité": "payment"}),
 "ex-02-enonce": (
  "Here is the second exercise, in exam style. A project costs thirty thousand euros, then brings in twelve "
  "thousand euros a year for three years. The company requires ten percent. Compute the NPV and the IRR. Should the "
  "project be accepted? Pause the video and work it out.", {"pause": "pause"}),
 "ex-02-correction": (
  "Here is the solution. In B7, we type =NPV(10%,B3:B5)+B2. The three discounted flows are worth twenty-nine "
  "thousand eight hundred and forty-two euros together, a little less than the thirty thousand invested. The NPV is "
  "negative, about minus one hundred and fifty-eight euros. The IRR confirms this verdict. It is nine point seven "
  "percent, below the ten percent required. So we reject the project, by a narrow margin.",
  {"écrit": "type", "tri": "irr", "refuse": "reject"}),
 "ex-03-enonce": (
  "Here is the third exercise. We take the loan from exercise one again. The policyholder can only pay four hundred "
  "euros a month. With Goal Seek, how much can they borrow? Give the three boxes of the dialog, then the amount. "
  "Pause the video and work it out.", {"pause": "pause"}),
 "ex-03-correction": (
  "Here is the solution. In the dialog box, the set cell is the monthly payment in B4, the to value is minus four "
  "hundred, because it is a payment, and the by changing cell is the amount in B1. Excel finds thirteen thousand "
  "three hundred and eighty-six euros and thirty-five cents. A quick check with the PV function gives the same "
  "amount.", {"boîte": "box", "trouve": "finds", "contrôle": "check"}),
 "ex-04-enonce": (
  "Here is the fourth exercise. We take the investment of five thousand euros over eight years again. We want the "
  "final value for three rates, one, two and three percent, with a data table. Which input cell should you give, "
  "and in a row or a column? Which values do you get? Pause the video and work it out.", {"pause": "pause"}),
 "ex-04-correction": (
  "Here is the solution. The rates are written in a column, so we fill in the column input cell, with the model's "
  "rate, B2. Then we click OK. One percent gives five thousand four hundred and fourteen euros, two percent five thousand "
  "eight hundred and fifty-eight, and three percent six thousand three hundred and thirty-four. Two rate points add "
  "more than nine hundred euros over eight years.", {"colonne#2": "column#2", "ok": "ok", "points": "points"}),
 "ex-05-enonce": (
  "Here is the fifth exercise. We invest five hundred thousand euros. Stocks return six percent, bonds three "
  "percent. The rule requires at least forty percent in bonds. Write the Solver parameters, then give the best split "
  "and its return. Pause the video and work it out.", {"pause": "pause"}),
 "ex-05-correction": (
  "Here is the solution. In the Solver parameters, the objective is the return in C4, to maximize, the changing "
  "cells are the two amounts, and the constraints are a total of five hundred thousand, and bonds of at least forty "
  "percent of the total. Then we click Solve. Stocks return more, so Solver pushes them up to the allowed ceiling, three "
  "hundred thousand euros, and leaves two hundred thousand in bonds. The return is twenty-four thousand euros.",
  {"paramètres": "parameters", "résoudre": "solve", "plafond": "ceiling"}),
 "ex-06-enonce": (
  "Here is the sixth exercise, in exam style. The cost of a claim follows a normal distribution with a mean of two "
  "hundred euros and a standard deviation of thirty. What do these three formulas return? For the last one, give "
  "the possible values. A hint, the ninety percent quantile of the standard normal distribution is one point two "
  "eight one six. Pause the video and work it out.", {"pause": "pause"}),
 "ex-06-correction": (
  "Here is the solution. With a probability of zero point five, we get the median, which equals the mean for a "
  "normal distribution, two hundred euros. With zero point nine, we add one point two eight one six standard "
  "deviations, two hundred plus one point two eight one six times thirty, two hundred and thirty-eight euros and "
  "forty-five cents. Nine claims out of ten cost less. The last formula returns a random integer, one, two, three or "
  "four, each with the same chance.", {"médiane": "median", "ajoute": "add", "entier": "integer"}),
 "ex-07-projet-enonce": (
  "Here, finally, is the Level 9 project. At Actu-Basics Insurance, a fictional company, the claims of one year "
  "follow a normal distribution with a mean of five hundred thousand euros and a standard deviation of eighty "
  "thousand. Then simulate a thousand years. Compute the mean of the simulated claims, the reserve that is enough "
  "for ninety-nine point five percent of the years, and the safety margin, the gap between the two. Finally, with "
  "Goal Seek, find the premiums that cover the mean claims and expenses of twenty percent of the premiums. Pause "
  "the video, and build the workbook.",
  {"normale": "normal", "réserve": "reserve", "frais": "expenses"}),
 "ex-07-projet-simulation": (
  "Here is the solution. In B2, we type the formula from lesson six, the inverse normal applied to RAND. We copy the "
  "formula down to row one thousand and one, then we freeze the draw by pasting the values. In E2, the mean of the "
  "thousand years is five hundred thousand four hundred and fifteen euros. In E3, PERCENTILE.INC at zero point nine "
  "nine five gives the reserve, seven hundred and six thousand one hundred and seventy-five euros. In E4, the gap "
  "between the two, the safety margin, is two hundred and five thousand seven hundred and sixty euros.",
  {"écrit": "type", "recopie": "copy", "moyenne": "mean", "centile.inclure": "percentile.inc", "l'écart": "gap"}),
 "ex-07-projet-primes": (
  "For the premiums, the mean result is the premiums, minus the expenses, minus the mean claims. We open Goal Seek. "
  "Cell B4 must equal zero, by changing the premiums in B1. Then we click OK. Excel finds six hundred and twenty-five "
  "thousand five hundred and nineteen euros. We check by hand. After expenses, zero point eight times the premiums "
  "remain, and they must cover five hundred thousand four hundred and fifteen euros. And the reserve protects the "
  "insurer against the bad years.",
  {"ouvre": "open", "ok": "ok", "vérifie": "check"}),
 "ex-90-resume": (
  "Let's sum up Level 9. The PV, FV, PMT and RATE functions compute flows of money over time, with a rate and "
  "periods in the same unit. The NPV takes the flows from year one to the last, plus the investment, and the IRR "
  "takes the whole range. Goal Seek runs a formula in reverse. Data tables and scenarios vary the assumptions, and "
  "Solver optimizes under constraints. Finally, the RAND and NORM.INV functions make the Monte Carlo method "
  "possible.",
  {"unité": "unit", "plage": "range", "l'envers": "reverse", "contraintes": "constraints", "monte-carlo": "monte"}),
 "ex-91-action": (
  "If this video helped you, like it, share it and subscribe. And tell me in the comments how many exercises you "
  "solved out of six, and what you would like to simulate with Excel!", {}),
 "ex-92-suite": (
  "Next comes Level 10, statistics with Excel. You will work with descriptive statistics, histograms, probability "
  "distributions and regressions, on the claims of a portfolio.", {}),
 "ex-93-merci": ("Thank you for following all of Level 9. Well done for your work, and see you very soon on Actu-Basics!", {}),
 "ex-99-fin": ("", {}),
}
