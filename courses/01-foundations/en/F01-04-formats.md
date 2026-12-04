# F01-04 — Data types and number formats

- **Time:** 20–25 minutes

## 1. A value and its display are different things

A cell stores a value or a formula. Its number format controls how that value is displayed. For example, the numeric value 0.15 can appear as 0.15 or as 15%.

Formatting does not automatically turn the stored value into a different value.

## 2. Common formats

- **General:** Excel's default display.
- **Number:** numeric values with a chosen number of decimal places.
- **Currency:** an amount displayed with a currency symbol.
- **Percentage:** the value is multiplied by 100 for display and followed by %.
- **Date:** a date value displayed according to a pattern.
- **Text:** content treated as text.

## 3. Percentage example

A 5% discount is usually stored as the numeric value 0.05. If you type 5 and then apply Percentage format, Excel displays 500%. To get 5%, type 5% directly or type 0.05 and apply Percentage format.

## 4. Walkthrough

On the Donnees worksheet:
1. Select column A and apply a date format.
2. Select column E and apply Euro currency format.
3. Select column F and apply Percentage format.
4. Compare the display before and after.

## 5. Regional settings

Depending on regional settings, Excel may use a comma or a dot as the decimal separator and different formula argument separators. Function names may also be localized. A workbook should document the environment used to create it.

## 6. Practice

Explain why a stored value of 0.05 displayed as 5% is different from a stored value of 5 displayed as 500%.

## 7. Key idea

Formatting controls display; the stored value remains distinct. Always check the data type before calculating.

## 8. In brief

Number formats display values as numbers, dates, currency or percentages. A stored value of 0.05 displays as 5% with Percentage format. Regional settings can affect separators and function names.
