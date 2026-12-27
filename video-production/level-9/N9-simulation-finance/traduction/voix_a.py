"""Voix anglaise : ouverture, chapitres, leçons 1 et 2 (repères FR → EN)."""
VOIX = {
 "n9-00-titre": ("", {}),
 "n9-01-accueil": (
  "Hello and welcome to Actu-Basics! In this video, you follow all of Excel Level 9, simulation and financial "
  "calculations. There are six lessons, then six fully worked exercises, and finally a project, a thousand "
  "simulated years of claims to estimate a reserve.",
  {"leçons": "lessons", "exercices": "exercises", "projet": "project"}),
 "n9-02-accroche": (
  "Let's start with an exam question. A loan of twenty thousand euros, over forty-eight months, at six percent a "
  "year. What is the monthly payment? And if you can only pay four hundred euros a month, how much can you borrow? "
  "Keep your method in mind. You will be able to answer both questions by lesson three.",
  {"mensualité": "payment", "emprunter": "borrow"}),
 "ch-01": ("Let's begin with the first chapter, the PV, FV, PMT and RATE functions, to work with the time value of money.", {}),
 "ch-02": ("You can accumulate and discount. Second chapter, the NPV, the IRR and a loan amortization schedule.", {}),
 "ch-03": ("You can judge a project. Third chapter, Goal Seek, to find the input that leads to the result you want.", {}),
 "ch-04": ("You can aim at a result. Fourth chapter, data tables and scenarios, to compare assumptions.", {}),
 "ch-05": ("You can compare assumptions. Fifth chapter, Solver, to find the best solution under constraints.", {}),
 "ch-06": ("One step is left. Sixth chapter, the RAND function and the Monte Carlo method, to simulate a thousand years of claims.", {}),
 # ---------------------------------------------------------------- leçon 1
 "l1-definition": (
  "Here is the definition first. Excel's financial functions describe flows of money over time. You give them a "
  "rate per period and a number of periods, always in the same unit, years with an annual rate, months with a "
  "monthly rate. The PV function gives the value today. The FV function gives the value at the end, interest "
  "included. The PMT function gives the constant amount paid in each period. And Excel follows a sign convention. "
  "Money that leaves your pocket is negative, money you receive is positive.",
  {"unité": "unit", "fin": "end", "constant": "constant", "négatif": "negative"}),
 "l1-intuition": (
  "In plain words, a euro today is worth more than a euro in a year. Invested, it earns interest. To compare sums "
  "paid on different dates, you bring them to the same date. Accumulating means moving forward in time and adding "
  "the interest. Discounting means moving back and removing it.",
  {"rapporte": "earns", "reculer": "back"}),
 "l1-exemple-1": (
  "Here is a first example. Actu-Basics Insurance, a fictional company, invests ten thousand euros at three percent "
  "a year, for five years. Each year, the balance is multiplied by one point zero three. After one year, you have "
  "ten thousand three hundred euros. We copy the formula down. Each row multiplies by one point zero three again, "
  "and after five years, ten thousand has been multiplied by one point zero three to the power of five. The FV "
  "function does this calculation directly. In B8, we type =FV(3%,5,0,-10000). The rate is three percent, there are "
  "five periods, no regular payment, and the present value is minus ten thousand, because the money leaves your "
  "pocket. We get the same result, eleven thousand five hundred and ninety-two euros and seventy-four cents.",
  {"multiplié": "multiplied", "recopie": "copy", "directement": "directly", "même": "same"}),
 "l1-exemple-2": (
  "Let's move on to the second example. A policyholder is due to receive two thousand euros a year, for ten years. "
  "What is this annuity worth today, at four percent? We discount each payment. We divide the first by one point "
  "zero four, the second by one point zero four squared, and so on. We copy the formula down to year ten. Then we "
  "add up the ten present values, and we get sixteen thousand two hundred and twenty-one euros and seventy-nine "
  "cents. The sum simplifies into an annuity formula, two thousand times one minus one point zero four to the power "
  "of minus ten, divided by zero point zero four. In Excel, we simply type =PV(4%,10,-2000). The result is "
  "identical.",
  {"divise": "divide", "recopie": "copy", "additionne": "add", "écrit": "type", "identique": "identical"}),
 "l1-exemple-3": (
  "Here is the third example. We borrow twenty thousand euros at six percent a year, repaid in forty-eight monthly "
  "payments. In B4, we type =PMT(B2/12,B3,B1). The rate is divided by twelve, because the payments are monthly. "
  "Excel returns minus four hundred and sixty-nine euros and seventy cents. The payment is negative, because it "
  "leaves your pocket. The RATE function does the reverse. If the bank asks for four hundred and eighty euros a "
  "month, what is the rate? We then type the formula =RATE(48,-480,20000). Excel finds zero point five nine percent "
  "a month, or about seven point one two percent a year.",
  {"écrit": "type", "négative": "negative", "l'inverse": "reverse", "mois#2": "month#2"}),
 "l1-erreur": (
  "Watch out for a common mistake. Here, we used the annual rate, six percent, with forty-eight monthly periods. "
  "Excel calculates as if each month cost six percent, and the payment jumps to one thousand two hundred and "
  "seventy-eight euros. You must divide the annual rate by twelve, so that the rate and the periods are in the same "
  "unit.",
  {"annuel": "annual", "douze": "twelve"}),
 "l1-retenir": (
  "Here are the key points. The FV function is used to accumulate, and the PV function to discount. The PMT function "
  "gives the constant payment, and the RATE function the rate that balances the flows. The rate and the number of "
  "periods are always in the same unit. And money paid is negative, money received positive.",
  {"capitaliser": "accumulate", "équilibre": "balances", "unité": "unit", "positif": "positive"}),
 # ---------------------------------------------------------------- leçon 2
 "l2-definition": (
  "Here is the definition first. The net present value brings every flow of a project back to today, then adds them "
  "up. In Excel, the NPV function discounts the first flow in its list by one period, the second by two periods, "
  "and so on. The year zero investment, already today, is therefore added separately. The IRR function returns the "
  "rate that makes the NPV equal to zero. If the NPV is positive, the project earns more than the required rate.",
  {"période": "period", "part": "separately", "zéro": "zero", "exigé": "required"}),
 "l2-intuition": (
  "In plain words, the NPV tells you how much the project adds, in today's euros. The IRR tells you its own return. "
  "You accept the project if its return beats the rate you require.",
  {"ajoute": "adds", "propre": "own"}),
 "l2-exemple-1": (
  "Here is a first example. Actu-Basics Insurance is considering a project. It invests fifty thousand euros, then "
  "receives fifteen thousand, eighteen thousand, twenty thousand and twelve thousand euros over four years. It "
  "requires eight percent. We discount each flow, fifteen thousand divided by one point zero eight, then the next "
  "ones. We copy the formula down, and the discounted flows add up to fifty-four thousand and seventeen euros. We "
  "take away the fifty thousand euros invested, minus fifty thousand, and four thousand and seventeen euros remain. "
  "In Excel, we type =NPV(8%,B3:B6)+B2. The range starts at year one, and the investment is added separately. The "
  "NPV is positive, so the project pays off at a rate of eight percent.",
  {"actualise": "discount", "recopie": "copy", "moins": "minus", "écrit": "type", "positive": "positive"}),
 "l2-exemple-2": (
  "Let's move on to the second example, with the same flows. What is the project's own return? In C8, we type "
  "=IRR(B2:B6). This time, the range starts at year zero, because the IRR does not depend on a starting date. Excel "
  "finds eleven point six two percent. We check this result. In C7, we compute the NPV at the IRR, and we do get "
  "zero. The IRR beats the eight percent required, which confirms the positive NPV.",
  {"écrit": "type", "onze": "eleven", "vérifie": "check", "dépasse": "beats"}),
 "l2-exemple-3": (
  "Here is the third example, the amortization schedule. We borrow ten thousand euros at five percent, repaid in "
  "four yearly payments of two thousand eight hundred and twenty euros and twelve cents, given by the PMT function. "
  "In the first year, the interest is the balance times five percent, five hundred euros. The rest of the payment "
  "repays the principal, two thousand three hundred and twenty euros. The closing balance is the opening balance "
  "minus this principal. We copy the row down. Each year, the interest falls and the principal repaid rises. At the "
  "end, the balance falls exactly to zero.",
  {"l'intérêt": "interest", "reste": "rest", "solde#3": "balance#2", "recopie": "copy", "zéro": "zero"}),
 "l2-erreur": (
  "Watch out for a common mistake. Here, the NPV range starts at year zero, and the investment is discounted as "
  "well. Excel treats it as if it arrived in one year. The whole NPV is divided by one point zero eight, and you get "
  "three thousand seven hundred and twenty euros instead of four thousand and seventeen. The NPV range starts at "
  "year one, and the investment is added separately.",
  {"aussi": "well", "divisée": "divided", "part": "separately"}),
 "l2-retenir": (
  "Here are the key points. In NPV, you put the flows from year one to the last, then you add the investment. In "
  "IRR, you put the whole range, year zero included. In an amortization schedule, the interest is the balance times "
  "the rate, and the principal is the payment minus the interest. With a positive NPV, or an IRR above the required "
  "rate, you accept the project.",
  {"l'investissement": "investment", "comprise": "included", "l'annuité": "payment", "accepte": "accept"}),
}
