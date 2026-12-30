# Summary sheet — Excel Level 7: macros

## 1. Record a macro

**Definition.** A macro is a recorded sequence of actions that Excel can replay in a single click. You record it from the Developer tab, with the Record Macro button, then Stop Recording. Meanwhile, Excel writes every action as code, in the Visual Basic for Applications language. To run the macro again, you go to View, then Macros, or you use its shortcut. And to keep it, the workbook must be saved as a macro-enabled workbook.

**Key points.** You show the Developer tab, you click Record Macro, you do the actions, then you click Stop. You give a one-word name that starts with a letter. The code sits in a module of the Visual Basic Editor. And you always save the workbook as .xlsm.

## 2. Relative references

**Definition.** By default, the recorder writes down fixed addresses, for example cell D2. The macro then always acts on the same cells. If you turn on the Use Relative References button, on the Developer tab, the recorder writes down moves from the active cell instead, with Offset, a number of rows then a number of columns. The macro then acts where the cursor is.

**Key points.** As absolute, the macro always goes back to the same cells. As relative, it starts from the active cell. Offset counts the rows first, then the columns, and down and right are positive. You turn on the Use Relative References button before recording the actions.

## 3. Read the code in the editor

**Definition.** The shortcut Alt and F11 opens the Visual Basic Editor, where the code is stored in modules. A macro is a procedure, which starts with Sub followed by its name, and ends with End Sub. In between, every line is a statement, and Excel reads them from top to bottom. A statement often follows the same pattern, an object, a dot, a property, then the equals sign and the new value.

**Key points.** Alt and F11 opens the editor, and the code sits in a module. A macro goes from Sub to End Sub, with one statement per line. A statement gives a value to the property of an object, and the apostrophe starts a comment. F8 steps through the code, and the code is written in English.

## 4. Edit the code

**Definition.** Range, followed by an address in quotes, points to a cell by its address, for example C2. Cells points to the same cell by its row number, then its column number. Cells two, three is row two and column three, so C2. The Value property reads or writes the content of a cell. A variable keeps a value while the macro runs, and you declare it with Dim. Finally, MsgBox shows a message on the screen.

**Key points.** Range with an address, or Cells with the row then the column, point to the same cell. Value reads and writes the content, and decimals are written with a point. You declare a variable with Dim, and the ampersand joins text and a number. Finally, a macro writes values, so you run it again if the data changes.

## 5. Loops and conditions

**Definition.** A For loop repeats statements. With For i equals two to six, then Next i, the variable i takes the values two, three, four, five and six. An If condition chooses between two paths. If the condition is true, Excel runs the Then part, otherwise the Else part, up to End If. Inside a loop, Cells i, three points to a different cell on every pass. And one line of code finds the last filled row, so that the loop adapts to the number of policies.

**Key points.** A For loop goes from row two to the last row, then Next. An If, Then, Else, End If condition chooses for each row. With Cells i, the cell changes on every pass. And the last filled row is worked out, so that the macro serves every month.

## 6. Button and security

**Definition.** To run a macro in one click, you draw a shape with Insert, then Shapes, and you right-click the shape, then Assign Macro. When you open an .xlsm workbook, a yellow bar says that macros are disabled, with the Enable Content button. For a file that came from the internet, a red bar says that macros are blocked. Finally, Control and Z does not undo a macro, so you must save the workbook before running it.

**Key points.** For a button, you draw a shape, then right-click and Assign Macro. You enable the content only for a trusted source. A red bar points to blocked macros in a file that came from the internet. And remember to save before running a macro.
## Exercises and project

1. Macro names: “Format headers” no (space), FormatHeaders yes, 1Total no (digit first), Total_Month yes; .xlsm workbook.
2. Relative macro run three times from D3: Checked in D3, D4 and D5; cursor in D6.
3. Title procedure: 3 statements run (Sub, End Sub and the comment are not statements); A1 = Policies 2026, bold, size 14.
4. Cells(3, 3) = C3 = 2,400 and Cells(6, 3) = C6 = 1,000; C8 = 3,400; message “South premiums: 3400”.
5. lastRow = 7, six passes (i from 2 to 7); Small, Large, Small, Large, Small, Large; three Large (threshold €1,500).
6. ClearAll: save first; team workbook: Enable Content; unknown attachment: do not enable; one click: shape + Assign Macro.

Project: MonthlyReport macro. Headers A1:D1 bold; lastRow = 7; commissions 120, 288, 80, 192, 100 and 240 (12% if the premium reaches €1,500, otherwise 10%); total = 1,020, shown by MsgBox; the macro is assigned to a button.

*Fictional data: Actu-Basics Insurance is a fictional company.*
