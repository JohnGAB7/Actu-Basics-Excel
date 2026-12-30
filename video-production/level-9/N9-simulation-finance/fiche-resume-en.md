# Summary sheet — Excel Level 9: simulation and financial calculations

## 1. PV, FV, PMT and RATE

**Definition.** Excel's financial functions describe flows of money over time. You give them a rate per period and a number of periods, always in the same unit, years with an annual rate, months with a monthly rate. The PV function gives the value today. The FV function gives the value at the end, interest included. The PMT function gives the constant amount paid in each period. And Excel follows a sign convention. Money that leaves your pocket is negative, money you receive is positive.

**Formulas.** FV = PV × (1 + i)ⁿ · PV of an annuity = R × (1 − (1 + i)⁻ⁿ) ÷ i · PMT = PV × i ÷ (1 − (1 + i)⁻ⁿ). Examples from the video: =FV(3%,5,0,-10000) = 11,592.74; =PV(4%,10,-2000) = 16,221.79; =PMT(6%/12,48,20000) = −469.70; =RATE(48,-480,20000) = 0.59% a month, 7.12% a year.

**Common mistake.** Annual rate with monthly periods: 1,277.95 instead of 469.70. The rate and the number of periods are always in the same unit.

**Key points.** The FV function is used to accumulate, and the PV function to discount. The PMT function gives the constant payment, and the RATE function the rate that balances the flows. The rate and the number of periods are always in the same unit. And money paid is negative, money received positive.

## 2. NPV, IRR and amortization table

**Definition.** The net present value brings every flow of a project back to today, then adds them up. In Excel, the NPV function discounts the first flow in its list by one period, the second by two periods, and so on. The year zero investment, already today, is therefore added separately. The IRR function returns the rate that makes the NPV equal to zero. If the NPV is positive, the project earns more than the required rate.

**Formulas.** NPV = Σ Fₜ ÷ (1 + i)ᵗ, with the year 0 flow added outside the function: =NPV(8%,B3:B6)+B2 = 4,017.99. IRR is the rate that makes NPV zero: =IRR(B2:B6) = 11.62%. Amortization: interest = balance × rate, principal repaid = payment − interest (payment 2,820.12; first row 500 / 2,320.12 / 7,679.88).

**Common mistake.** Putting year 0 inside the NPV function, =NPV(8%,B2:B6): 3,720.36 instead of 4,017.99. NPV discounts from the first value.

**Key points.** In NPV, you put the flows from year one to the last, then you add the investment. In IRR, you put the whole range, year zero included. In an amortization schedule, the interest is the balance times the rate, and the principal is the payment minus the interest. With a positive NPV, or an IRR above the required rate, you accept the project.

## 3. Goal Seek

**Definition.** Goal Seek is on the Data tab, in the What-If Analysis menu. You give it three things. The set cell is the one that holds the formula. The to value is the result you want. The by changing cell is an input of the model, a typed value, never a formula. Excel tries values, closer and closer, until it gets the result you want.

**Formulas.** Data, What-If Analysis, Goal Seek: set cell (holds a formula), to value, by changing cell (a value). Break-even 90,000; amount you can borrow for €400 a month: 17,032.13; rate: 3.71%. Intended circular reference (fees of 2% of the amount borrowed): File, Options, Formulas, Enable iterative calculation; 20,000 → 20,400 → 20,408 → 20,408.16 = 20,000 ÷ 0.98.

**Common mistake.** A formula in the by changing cell: “Cell must contain a value.”

**Key points.** Goal Seek is under Data, then What-If Analysis. The set cell holds the formula, and the by changing cell is a typed input. Goal Seek changes only one cell. And you check the result with an inverse formula when one exists. And for an intended circular reference, you turn on iterative calculation.

## 4. Data tables and scenarios

**Definition.** A data table, in What-If Analysis, computes a result for each value of an input. You type the values to test in a column, the result formula at the top, on the right, and you give the input cell that Excel must replace. With two inputs, you get a grid, with the formula in the corner. The Scenario Manager stores named sets of values, and its summary shows them side by side.

**Formulas.** One-variable table: the formula at the top of the result column, the values to test below, Data, What-If Analysis, Data Table, column input cell. Two-variable table: the formula in the corner, one input in a row, one in a column. Scenario Manager: 17,000, 8,000 and −7,000.

**Common mistake.** An input cell outside the table's sheet: “Input cell reference is not valid.”

**Key points.** For a one-variable table, the values go in a column and the formula at the top right. With two inputs, the formula goes in the corner, with one input in a row and one in a column. The input cell is on the same sheet as the table. And scenarios are named sets, compared by the summary.

## 5. Solver

**Definition.** Solver is an Excel add-in, which you enable once, in File, Options, Add-ins. It then appears on the Data tab. You give it an objective, a cell to make as large as possible, as small as possible, or equal to a value. You give it the changing cells, which are the levers, and constraints, which are the rules to respect. Finally, you choose a method, the simplex method when the model is linear, and the nonlinear method otherwise.

**Formulas.** Objective cell, Max or Min, variable cells, constraints, Simplex method for a linear model. Investment: 300,000 in stocks, return 42,000. Integer mix: 26 Car and 41 Home, margin 6,810 (continuous solution 26.43 / 40.71 = 6,835.71).

**Common mistake.** Forgetting the integer constraint: 26.43 policies do not exist.

**Key points.** Solver has an objective, maximize, minimize or reach a value. You give it the changing cells, then the constraints, one by one. You choose the simplex method if the model is linear, and the nonlinear method otherwise. And you add the integer constraint for whole quantities.

## 6. RAND and Monte Carlo

**Definition.** The RAND function, with no argument, returns a random number between zero and one, each value with the same chance, this is the uniform distribution. The RANDBETWEEN function returns a random integer between two bounds. The NORM.INV function takes a probability p, a mean and a standard deviation, and returns the value x such that the probability of being below x is p. The PERCENTILE.INC function returns the value below which a given share of the data falls. And every press of F9 makes a new draw.

**Formulas.** =RAND() uniform on [0, 1) · =RANDBETWEEN(1,6) · =NORM.INV(RAND(),500000,80000) a normal draw. A thousand simulated years: mean 500,415, reserve =PERCENTILE.INC(B2:B1001,0.995) = 706,175 (theory 706,066).

**Common mistake.** The draws change at every calculation: freeze them with Copy, Paste Special, Values.

**Key points.** The RAND function draws a uniform number between zero and one, and RANDBETWEEN an integer. The inverse normal applied to RAND gives a normal draw. We make a thousand draws, then compute the mean and the percentile we want. And remember to freeze the draw by pasting the values.

## Exercises and project

1. =FV(2%,8,0,-5000) = 5,858.30; =PMT(4.8%/12,36,15000) = −448.22.
2. =NPV(10%,B3:B5)+B2 = −157.78; IRR = 9.70%: project rejected (IRR below 10%).
3. Goal Seek: amount you can borrow for €400 a month over 36 months at 4.8% = 13,386.35 (check =PV(0.4%,36,-400)).
4. One-variable table on the rate: 1% → 5,414.28; 2% → 5,858.30; 3% → 6,333.85.
5. Solver, at least 40% in bonds: 300,000 in stocks, 200,000 in bonds, return 24,000.
6. =NORM.INV(0.5,200,30) = 200.00; (0.9, 200, 30) = 238.45; =RANDBETWEEN(1,4) gives 1, 2, 3 or 4.
Project: a thousand years of claims =NORM.INV(RAND(),500000,80000), frozen with Paste Special Values; mean, 99.5% reserve and safety margin 205,760; then Goal Seek on premiums for a zero average result: 625,519.

Fictional data · Actu-Basics Insurance is a fictional company. Solver is an Excel add-in to turn on (File, Options, Add-ins).
