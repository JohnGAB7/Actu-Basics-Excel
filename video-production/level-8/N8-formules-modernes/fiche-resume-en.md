# Summary sheet — Excel Level 8: modern formulas

## 1. IFS and SWITCH

**Definition.** The IFS function takes pairs, a test and then the value to return if that test is true. Excel checks the pairs in order, and the first true test wins. You often finish with the test TRUE, which is always true, to give a default value. The SWITCH function takes an expression and compares it with a list of values, each with its result, then a default result. In both cases, there is only one set of brackets, instead of several nested IFs.

**Key points.** IFS takes pairs, a test and then a value, and the first true test wins. You write the tests from the strictest to the widest, and you finish with TRUE for the default value. SWITCH compares an expression with a list, with a default result. And you no longer need nested IFs.

## 2. IFERROR and IFNA

**Definition.** The IFERROR function calculates a value, and if that value is an error, whatever it may be, it replaces it with what you give it. The IFNA function is more precise. It replaces only the #N/A error, which lookup functions return when the value you look for is not found. With IFNA, other errors stay visible, and a badly written formula shows straight away.

**Key points.** IFERROR replaces every error, and IFNA only the #N/A error. For a lookup, you prefer IFNA, because a formula typo must stay visible. And you replace an error with a clear text, never with a fake zero that skews the calculations.

## 3. LET

**Definition.** The LET function takes pairs, a name and then its value, and finally a calculation that uses these names. Each value is calculated only once, even if its name comes back several times. A name can be used in the following values. And the last argument is always the calculation that the formula returns.

**Key points.** LET takes pairs, a name and its value, then the final calculation. Each name is calculated once and reused everywhere. To check a step, you briefly replace the final calculation with a name. And you never forget the last argument.

## 4. Advanced dynamic arrays

**Definition.** These functions return a whole table, which spills over several cells, like FILTER and SORT in Level 4. SEQUENCE creates a series of numbers, with a number of rows, of columns, a start and a step. CHOOSECOLS keeps only some columns of a table. TAKE keeps the first rows. And VSTACK stacks several tables one under the other.

**Key points.** SEQUENCE creates a series of numbers. CHOOSECOLS keeps columns, and TAKE keeps the first rows. VSTACK stacks several tables. You read nested formulas from the inside, and you keep the spill range empty.

## 5. SUMPRODUCT

**Definition.** SUMPRODUCT takes several ranges of the same size. It multiplies the values row by row, then adds up all the products. A test on a range, for example regions equal to North, gives true or false for each row, which the calculation treats as one or zero. By multiplying tests, you apply several conditions at once.

**Key points.** SUMPRODUCT multiplies row by row, then adds up. A test on a range equals one or zero, and works as a condition. You multiply the tests to combine the conditions. And all the ranges have the same size.

## 6. LAMBDA and named functions

**Definition.** The LAMBDA function creates a custom function. It takes parameter names, then a calculation that uses them. To test it, you write the values of the parameters in brackets, at the very end. Then you give it a name in the Formulas tab, with the Name Manager. After that, you use it across the whole workbook, like an Excel function.

**Key points.** LAMBDA creates your own function, with parameters then a calculation. You test it with values in brackets, then you name it in the Name Manager. On its own in a cell, without a value, it returns #CALC!

## Exercises and project

1. Bands and factors: 19 Young, 30 Adult, 60 Senior (60 < 60 is false), 75 Senior; factors East 1, North 1.1, South 0.9, West 1.
2. Ratio 300 / 0: #DIV/0!, IFERROR; code LIF missing: #N/A, IFNA; XLOOKP: #NAME?, fix the formula.
3. =LET(t,C2*1.5,f,t*0.1,t+f) with C2 = 1,200: t = 1,800, f = 180, result 1,980.
4. =TAKE(SORT(CHOOSECOLS(Policies,1,3),2,1),2): P-505 €900, P-503 €960.
5. =SUMPRODUCT((D2:D6="Health")*C2:C6) = 2,670; =SUMPRODUCT((B2:B6="North")*(D2:D6="Health")*C2:C6) = 1,320.
6. MARGIN = LAMBDA(premium,claims,premium-claims): 600, 600, −200; the LAMBDA alone returns #CALC!.
Project: PREMIUM = LAMBDA(age,region,base,LET(af,IFS(age<25,1.3,age<60,1,TRUE,1.2),rf,SWITCH(region,"North",1.1,"South",0.9,1),base*af*rf)). Premiums 1,430, 1,350, 960, 1,320, 900; North €2,750; total €5,960.

Fictional data · Actu-Basics Insurance is a fictional company. Functions from Microsoft 365 or Excel 2021 and later.
