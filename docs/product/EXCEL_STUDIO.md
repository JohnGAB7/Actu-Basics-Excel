# Excel Studio — MVP

## Product intent
Excel Studio is an embedded, browser-based spreadsheet for learning by doing. It is not a screenshot simulation: learners can edit cells, enter formulas, and see calculated results.

## Technical baseline
- Univer Sheets Core 1.6.0, installed through npm.
- `@univerjs/preset-sheets-core` and `@univerjs/presets` are pinned to the same version.
- Vite builds the standalone `studio.html` entry point.
- GitHub Pages publishes the generated `dist/` assets alongside the existing static site.
- Core package licensing: Apache-2.0. Commercial Univer modules are not used in this MVP.

## Included in this first increment
- Real editable spreadsheet grid and formula bar supplied by Univer.
- Formula calculation engine and standard spreadsheet interactions from the core preset.
- Two starter worksheets: `Ventes` and `Exercices`.
- Sample formulas such as `=B2*C2` and `=SUM(D2:D4)`.
- Local snapshot save to browser storage; reset to the sample workbook.
- French Univer interface and bilingual Actu-Basics framing.
- Compact navigation with a dropdown for secondary sections.

## Not included yet
- XLSX import/export (commercial Univer exchange module).
- Cloud accounts, cross-device synchronization, collaboration, server storage.
- Charts, PivotTables and other commercial/advanced plugins.
- Guarantee of full Microsoft Excel compatibility.

## Release checks
1. `npm install && npm run build` completes.
2. `python scripts/validate_site.py` passes.
3. Manual browser review verifies cell editing, formula entry, recalculation, formula bar, sheet switching, save/restore and reset.
4. Keyboard navigation and tablet layout are reviewed.
5. The existing two labs and main learning page are checked for regressions.

A successful build is not a substitute for the manual browser checks.
