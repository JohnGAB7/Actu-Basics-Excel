"""Voix anglaise : leçons 5 et 6 (repères FR → EN)."""
VOIX = {
 # ---------------------------------------------------------------- leçon 5
 "l5-definition": (
  "Here is the definition first. Solver is an Excel add-in, which you enable once, in File, Options, Add-ins. It "
  "then appears on the Data tab. You give it an objective, a cell to make as large as possible, as small as "
  "possible, or equal to a value. You give it the changing cells, which are the levers, and constraints, which are "
  "the rules to respect. Finally, you choose a method, the simplex method when the model is linear, and the "
  "nonlinear method otherwise.",
  {"active": "enable", "égale": "equal", "règles": "rules", "linéaire": "linear"}),
 "l5-intuition": (
  "In plain words, Solver is a more powerful Goal Seek. It moves several cells at once, it respects rules, and it "
  "looks for the best solution, not just a solution.",
  {"fois": "once", "meilleure": "best"}),
 "l5-exemple-1": (
  "Here is a first example. Actu-Basics Insurance invests one million euros. Stocks return seven percent, bonds "
  "three percent, but the prudence rule limits stocks to thirty percent of the total. Now we open Solver. The objective "
  "is the total return in C4, to maximize. The changing cells are the two amounts. The constraints are a total of "
  "one million, and stocks less than or equal to thirty percent of the total. Then we click Solve. Solver puts three "
  "hundred thousand euros in stocks and seven hundred thousand in bonds, for forty-two thousand euros a year. It "
  "makes perfect sense. Each euro in stocks earns four more points, so you put in as much as allowed.",
  {"ouvre": "open", "résoudre": "solve", "points": "points"}),
 "l5-exemple-2": (
  "Let's move on to the second example. An agency sells Car policies, with a margin of one hundred and twenty euros, "
  "and Home policies, with a margin of ninety euros. A Car policy needs two hours of advice and three hours of "
  "checking. A Home policy, three hours of advice and one of checking. The agency has one hundred and seventy-five "
  "hours of advice and one hundred and twenty of checking. The total margin is computed with SUMPRODUCT, seen in "
  "Level 8. We open Solver, objective D3 to maximize, changing cells B2 and C2, constraints on the hours, and whole "
  "numbers of policies. Then we click Solve. Twenty-six Car policies and forty-one Home policies. We check the result. "
  "The margin is six thousand eight hundred and ten euros, and the hours stay within the limits.",
  {"ouvre": "open", "résoudre": "solve", "vérifie": "check"}),
 "l5-exemple-3": (
  "Here is the third example. Solver can also set a cell to a value. We take the project from the previous lesson "
  "again. In B9, we put a trial rate, and in B8, the NPV at this rate. Now we open Solver. The objective B8 must equal "
  "zero, the changing cell is the rate B9, which must stay positive. The model is not linear, so we choose the "
  "nonlinear method. Then we click Solve. Solver finds eleven point six two percent, exactly the IRR.",
  {"ouvre": "open", "résoudre": "solve", "tri": "irr"}),
 "l5-erreur": (
  "Watch out for a common mistake. We forget the whole number constraint. Solver answers twenty-six point four three "
  "Car policies, and forty point seven one Home policies. You cannot sell half a policy. We add the integer "
  "constraint on B2 and C2, and we get twenty-six and forty-one again. Be careful, rounding the first answer is not "
  "always enough, and can break a constraint.",
  {"oublie": "forget", "moitié": "half", "entier": "integer"}),
 "l5-retenir": (
  "Here are the key points. Solver has an objective, maximize, minimize or reach a value. You give it the changing "
  "cells, then the constraints, one by one. You choose the simplex method if the model is linear, and the nonlinear "
  "method otherwise. And you add the integer constraint for whole quantities.",
  {"atteindre": "reach", "une": "one", "sinon": "otherwise", "entières": "whole"}),
 # ---------------------------------------------------------------- leçon 6
 "l6-definition": (
  "Here is the definition first. The RAND function, with no argument, returns a random number between zero and one, "
  "each value with the same chance, this is the uniform distribution. The RANDBETWEEN function returns a random "
  "integer between two bounds. The NORM.INV function takes a probability p, a mean and a standard deviation, and "
  "returns the value x such that the probability of being below x is p. The PERCENTILE.INC function returns the "
  "value below which a given share of the data falls. And every press of F9 makes a new draw.",
  {"uniforme": "uniform", "entier": "integer", "telle": "such", "part": "share", "tirage": "draw"}),
 "l6-intuition": (
  "In plain words, next year's claims are unknown. So we replay the year a thousand times, at random, following a "
  "model, then we count. This is the Monte Carlo method.",
  {"prochain": "next", "compte": "count"}),
 "l6-exemple-1": (
  "Here is a first example, to see chance at work. In A2, we type =RANDBETWEEN(1,6), and we copy the formula down "
  "six hundred rows. We count each face with COUNTIF. In this draw, each face comes up about a hundred times, "
  "between ninety-four and one hundred and eight times. The columns are not perfectly equal. That is normal, it is "
  "chance. The more you roll, the closer the frequencies get to one sixth.",
  {"compte": "count", "égales": "equal", "rapprochent": "closer"}),
 "l6-exemple-2": (
  "Let's move on to the second example. At Actu-Basics Insurance, a fictional company, we model one year of claims "
  "with a normal distribution, with a mean of five hundred thousand euros and a standard deviation of eighty "
  "thousand. The NORM.INV function turns a probability u into an amount. For u equal to zero point five, we get five "
  "hundred thousand, half of the years are lower. For zero point eight four one three, we add one standard "
  "deviation, five hundred and eighty thousand. For zero point nine seven five, we add one point nine six standard "
  "deviations, six hundred and fifty-six thousand eight hundred. If we replace u with RAND, each recalculation draws "
  "a year at random from this model.",
  {"moitié": "half", "écart": "deviation#2", "quatre-vingt-seize": "six", "remplace": "replace"}),
 "l6-exemple-3": (
  "Here is the third example. We copy the formula down a thousand rows, a thousand simulated years. We sort the "
  "amounts into bands of fifty thousand euros, and the histogram builds up. It takes the shape of a bell, centred "
  "around five hundred thousand. The mean of this draw is five hundred thousand four hundred and fifteen euros. How "
  "much do you need in reserve to pay the claims of ninety-nine point five percent of the years? In Excel, we type "
  "=PERCENTILE.INC(B2:B1001,0.995). In this draw, we find seven hundred and six thousand one hundred and "
  "seventy-five euros. The theory gives seven hundred and six thousand and sixty-six euros. With more draws, the "
  "result gets closer to it.",
  {"trouve": "find", "théorie": "theory", "rapproche": "closer", "construit": "builds"}),
 "l6-erreur": (
  "Watch out for a common mistake. The RAND function recalculates every time the workbook changes. You note the "
  "reserve, you type a value somewhere else, and all the draws change. The figures you compare no longer come from "
  "the same draw. To freeze a draw, you copy the column, then you paste special the values.",
  {"changent": "change", "collage": "paste"}),
 "l6-retenir": (
  "Here are the key points. The RAND function draws a uniform number between zero and one, and RANDBETWEEN an "
  "integer. The inverse normal applied to RAND gives a normal draw. We make a thousand draws, then compute the mean "
  "and the percentile we want. And remember to freeze the draw by pasting the values.",
  {"entier": "integer", "normal": "normal#2", "mille": "thousand", "figer": "freeze"}),
}
