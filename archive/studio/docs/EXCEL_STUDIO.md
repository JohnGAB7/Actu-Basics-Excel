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

## Release status — 4 December 2026

- Merged into `master` by PR #10; merge commit: `252498fb9804305224470d8f9b65ddc1370c38dc`.
- GitHub Actions quality run `47404958649`: successful, including dependency installation, Vite build, content/workbook validation and JavaScript syntax checks.
- GitHub Pages deployment run `47404958559`: successful.
- Published URL: https://johngab7.github.io/Actu-Basics-Excel/studio.html

## Remaining verification

- The Pages deployment is confirmed by GitHub Actions, but a real browser rendering/interaction review could not be completed from the current environment.
- Still to verify manually: cell editing, formula entry and recalculation, formula bar, sheet switching, save/restore, reset, keyboard navigation and tablet layout.
- The existing two labs and main learning page should be visually checked for regressions.

A successful build and deployment do not replace these manual browser checks.


## GitHub Pages operational note

If a Pages deployment run fails and is rerun, the same workflow run may accumulate multiple artifacts named `github-pages`. The `deploy-pages` action requires exactly one artifact and will fail when more than one exists. Prefer a fresh workflow run triggered by a new commit on `master` (or a new manual dispatch) rather than repeatedly rerunning a run that already uploaded an artifact.


## Bilingual Studio localization — implementation proposal (5 December 2026)

- The FR and EN Univer Sheets Core 1.6.0 locale packs are registered together. The language switch now updates the Univer UI at runtime through the Facade API, and updates the regional locale together with the UI locale.
- The preferred interface language is stored separately from the workbook snapshot. Existing legacy snapshots (the original raw workbook JSON) remain readable; newly saved snapshots use a wrapper containing the language and workbook data.
- The starter workbook is created with localized worksheet names, headers, instructions and sample product labels. Switching the interface does not silently translate or overwrite an already edited workbook: workbook content remains user data.
- The reset action now asks for confirmation before discarding the active workbook. Save/reset errors are surfaced in the status area.
- Scope remains unchanged: this does not add XLSX import/export, charts, PivotTables, cloud sync or full Microsoft Excel compatibility.
- Validation still required: run the pinned 1.6.0 Vite build and the repository checks; then perform browser QA for both locales, saved legacy snapshots, language persistence and reset confirmation.


## Guided exercise clarification — 6 December 2026

- The Practice worksheet contains three learner rows (6–8) beneath the header in row 5.
- The instructions now specify the exact formula `=B6*C6` in D6 and copying it down through D8.
- The grand total is explicitly assigned to D9 with `=SUM(D6:D8)`; a TOTAL label is placed in A9.
- French and English exercise copy is centralized in `src/studio/workbook-content.js` and checked by `scripts/test_studio.mjs`.
- This is a content/layout consistency improvement. It does not replace browser QA of formula recalculation, save/restore, reset, keyboard navigation or responsive behavior.


## Bilingual route synchronization — 6 December 2026

- Switching FR/EN now updates the current page URL to its matching localized route without a full reload, including the home-page root route.
- The same behavior is applied in Excel Studio, so reloading or sharing the page keeps the selected language.
- Regression assertions are included in the learning and Studio test scripts.


## Level 1 formula scope — 6 December 2026

- The guided Practice worksheet now uses the arithmetic addition formula `=D6+D7+D8` for its grand total instead of `SUM`.
- This keeps the first exercise within Level 1's scope: cell references, multiplication, copying formulas and basic arithmetic. Functions such as SUM and AVERAGE remain Level 2 topics.
