# F01-06 — Cell references and your first calculation

- **Time:** 25 minutes

## 1. A formula starts with an equals sign

In Excel, a formula starts with `=`. It can use numbers, operators and cell references. Example: `=B2*C2`.

## 2. Relative reference

A reference such as `B2` is relative. When you copy a formula down, Excel normally adjusts the reference to the new row.

For example, `=B2*C2` in D2 becomes `=B3*C3` when copied to D3.

## 3. Absolute reference

A reference such as `$F$1` is absolute: both the column and row remain fixed when the formula is copied. This is useful when a formula must always use an assumption stored in one specific cell, such as a tax rate.

## 4. Guided walkthrough

On a blank worksheet:
- B1: Quantity; C1: Unit price; D1: Total.
- B2: 3; C2: 4.50.
- In D2, type `=B2*C2`.

The expected result is 13.50. Change B2 from 3 to 4: the result should become 18.00.

## 5. Understanding the dollar sign

The $ symbol locks the part before it. `$F$1` locks both column and row; `F$1` locks only the row; `$F1` locks only the column. On Windows, F4 often cycles through these reference types while editing a formula.

## 6. Guided practice

Enter a fictional 10% rate in F1. In D2, calculate B2*C2 increased by the rate in F1: `=B2*C2*(1+$F$1)`. Copy the formula down and check that the rate reference remains F1.

## 7. Apply this to the Level 1 workbook

On the `Calculations` worksheet of the exercise workbook:
- C: Quantity; D: Unit price; E: Gross amount; F: Amount with rate.
- I2 contains a fictional 10% adjustment rate.
- In E2, enter `=C2*D2`, then copy the formula down.
- In F2, enter `=E2*(1+$I$2)`, then copy the formula down.

Here, `C2`, `D2` and `E2` are relative references; `$I$2` is an absolute reference. The workbook layout differs from the standalone walkthrough above: always check the column headers before using a cell address.

## 8. Scope

This lesson introduces reference logic. Functions, conditions, formula errors and more advanced calculations are covered in Level 2.

## 9. In brief

A formula starts with `=`. Relative references adjust when copied; absolute references such as `$I$2` stay fixed. Use cell references to make assumptions easier to update.
