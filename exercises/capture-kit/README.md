# Actu-Basics Excel — Level 1 capture kit

This folder prepares authentic Microsoft Excel interface captures for the 7 Level 1 study sheets.

## Source of truth

The HTML study sheets are in `fiches/fiche-01.html` … `fiche-07.html` and their `-en.html` counterparts. Their current SVGs are original teaching diagrams, not Microsoft Excel screenshots. Do not describe them as authentic interface captures.

## Demo workbook

Use the companion workbook `Actu-Basics-Excel-Capture-Kit.xlsx` supplied with this work session. It contains seven sheets:
1. `01_Interface` — name box B3 and formula bar demonstration
2. `02_Structure` — workbook, worksheet, cell and A1:C4 range
3. `03_Saisie` — fictional sales table and calculated totals
4. `04_Formats` — stored values 0.05 and 5, date and currency examples
5. `05_Organisation` — AutoFit, Freeze Panes and fill-handle exercises
6. `06_Formules` — relative references and absolute reference $E$2
7. `07_Export_Print` — save/export and print preparation checklist

The workbook uses fictional examples only. Excel must recalculate formulas when opened. Check formula results in the actual target Excel version before taking screenshots.

## Capture protocol

- Capture the real desktop application, not recreated dialogs or mockups.
- Produce separate French and English captures from the corresponding Excel UI language.
- Use the same workbook data, zoom, window size, selected cells and crop for both languages.
- Hide or remove account names, email addresses, profile avatars, recent-file names and notifications.
- Keep the formula bar, relevant ribbon tab, selected cell/range and status bar visible when they teach the concept.
- Avoid browser/Excel UI overlays, tooltips, selection handles covering labels, and transient menus unless the menu itself is the lesson.
- Do not use the same French screenshot in the English sheet or vice versa.
- Keep a source copy of every unedited capture. Make annotations on a separate derivative only.

## Capture matrix

| Lesson | FR and EN states | Required visible evidence |
|---|---:|---|
| 01 Interface | 1 | Full Excel window, selected B3, Name Box and Formula Bar |
| 02 Structure | 1 | Sheet tabs, row/column headings, selected A1:C4 range |
| 03 Data entry | 1 | Fictional sales table, active cell and formula bar |
| 04 Formats | 1 | Real Format Cells dialog; 0.05 shown as 5% and 5 shown as 500% |
| 05 Organize | 3 | AutoFit Column Width; Freeze Panes; fill handle copying a formula |
| 06 Formulas | 1 | B2*C2 copied down and absolute reference $E$2 |
| 07 Save and print | 2 | Save As file types; Print settings and preview |

Total: 10 states × 2 UI languages = 20 master screenshots.

## Output naming

Store originals under:
- `assets/screenshots/excel-fr/`
- `assets/screenshots/excel-en/`

Use these basenames in both folders:
`01-interface.png`, `02-structure.png`, `03-data-entry.png`, `04-number-formats.png`, `05-autofit.png`, `05-freeze-panes.png`, `05-fill-handle.png`, `06-formulas.png`, `07-save-as.png`, `07-print.png`.

## Integration rules

Do not replace the SVGs until the 20 captures have been reviewed. Keep a separate image for each language. Update each HTML image path and alt text in a dedicated pull request. Preserve the current diagrams as optional conceptual illustrations until the authentic captures are approved.

## Compatibility note

Ribbon labels and dialogs can vary by Microsoft 365 build, Windows/Mac/Web and regional settings. Record the Excel version, operating system, UI language, locale, zoom and capture date in the capture manifest. Never imply that one screenshot represents every Excel platform.
