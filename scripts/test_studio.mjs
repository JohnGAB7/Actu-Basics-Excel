import assert from 'node:assert/strict';
import { getWorkbookCopy } from '../src/studio/workbook-content.js';

for (const language of ['fr', 'en']) {
  const copy = getWorkbookCopy(language);
  assert.equal(copy.exerciseRows.length, 3, language + ': the guided exercise must contain three data rows');
  assert.equal(copy.exerciseHeaders.length, 4, language + ': the exercise must have four columns');
  assert.equal(copy.exerciseTotalLabel, 'TOTAL', language + ': a total row label must be present');
  assert.match(copy.task1, /D6/);
  assert.match(copy.task1, /=B6\*C6/);
  assert.match(copy.task1, /D8/);
  assert.match(copy.task2, /D9/);
  assert.match(copy.task2, /=SUM\(D6:D8\)/);
  assert.match(copy.hint, /=B6\*C6/);
  assert.match(copy.hint, /D8/);
  assert.ok(copy.exercises && copy.sales && copy.workbook, language + ': workbook labels must be defined');
}
assert.equal(getWorkbookCopy('fr').task1.startsWith('1. En D6'), true);
assert.equal(getWorkbookCopy('en').task1.startsWith('1. In D6'), true);
const studioSource = await import('node:fs').then(({ readFileSync }) => readFileSync(new URL('../src/studio/main.js', import.meta.url), 'utf8'));
assert.ok(studioSource.includes('window.history?.replaceState'), 'Excel Studio must synchronize its URL when the language changes');
console.log('PASS — bilingual Excel Studio exercise instructions match the worksheet cell layout.');
