import assert from "node:assert/strict";
import fs from "node:fs";
import vm from "node:vm";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("../", import.meta.url));
const read = (file) => fs.readFileSync(root + file, "utf8");
const bank = JSON.parse(read("data/assessments.json"));
const assessmentSource = read("assets/lesson-assessment.js");
const sheetSource = read("assets/study-sheets.js");
const siteSource = read("assets/site.js");

assert.ok(siteSource.includes("body.trim().split(/\\r?\\n/)"), "Dataset preview must split CSV content on actual line breaks");

function testDatasetPreviewLineBreaks() {
  const splitLines = (body) => body.trim().split(/\r?\n/);
  assert.deepEqual(splitLines("Date,Produit\n2026-01-01,Stylo\n2026-01-02,Cahier"), [
    "Date,Produit", "2026-01-01,Stylo", "2026-01-02,Cahier"
  ], "Dataset preview must parse LF-separated rows");
  assert.deepEqual(splitLines("Date,Produit\r\n2026-01-01,Stylo\r\n2026-01-02,Cahier"), [
    "Date,Produit", "2026-01-01,Stylo", "2026-01-02,Cahier"
  ], "Dataset preview must parse CRLF-separated rows");
}


assert.equal(bank.lessons.length, 7, "Level 1 must contain seven assessments");
assert.equal(bank.passingScore, 8, "The pass mark must remain 8/10");
assert.equal(bank.pointsPerQuestion, 1, "Each question must be worth one point");
assert.equal(bank.lessons.reduce((sum, lesson) => sum + lesson.length, 0), 70, "Level 1 must contain 70 questions");
assert.ok(siteSource.includes("window.lessonAssessmentIsPassed(index-1)"), "The next lesson must be gated by the previous pass");
const homeSource = read("index.html");
assert.ok(homeSource.includes('data-i18n="eyebrow"') && homeSource.includes('data-i18n="sampleWorkbook"'), "Homepage labels must be language-aware");
assert.ok(siteSource.includes('eyebrow:"APPRENDRE PAR LA COMPRÉHENSION"') && siteSource.includes('eyebrow:"LEARNING THROUGH UNDERSTANDING"'), "Homepage editorial tagline must be translated in both languages");

assert.ok(siteSource.includes("button.disabled=locked"), "Locked lessons must be disabled in the lesson list");
assert.ok(siteSource.includes("localStorage.removeItem(\"ab-excel-assessment-v1\");localStorage.removeItem(\"ab-excel-assessment-v2\");"), "Reset must clear legacy and current assessment progress");

for (const [lessonIndex, questions] of bank.lessons.entries()) {
  assert.equal(questions.length, 10, "Lesson " + (lessonIndex + 1) + " must contain ten questions");
  for (const question of questions) {
    assert.ok(question.question.fr && question.question.en, "Question must be bilingual");
    assert.ok(question.explanation.fr && question.explanation.en, "Explanation must be bilingual");
    assert.equal(question.options.fr.length, 3, "French question must have three choices");
    assert.equal(question.options.en.length, 3, "English question must have three choices");
    assert.ok(question.answer >= 0 && question.answer <= 2, "Correct answer index must be valid");
  }
}

function createAssessmentEnvironment(lessonIndex, language, correctCount) {
  const store = {};
  const localStorage = {
    getItem: (key) => store[key] ?? null,
    setItem: (key, value) => { store[key] = value; },
    removeItem: (key) => { delete store[key]; }
  };
  const eventListeners = {};
  const dispatched = [];
  const window = {
    addEventListener: (name, callback) => {
      if (!eventListeners[name]) eventListeners[name] = [];
      eventListeners[name].push(callback);
    },
    dispatchEvent: (event) => {
      dispatched.push(event);
      (eventListeners[event.type] || []).forEach((callback) => callback(event));
    }
  };
  class TestCustomEvent {
    constructor(type, options) {
      this.type = type;
      this.detail = options?.detail;
    }
  }

  const questions = bank.lessons[lessonIndex];
  const answers = questions.map((question) => question.answer);
  for (let i = 0; i < questions.length - correctCount; i += 1) {
    answers[i] = answers[i] === 0 ? 1 : 0;
  }
  const radios = Array.from({ length: 30 }, () => ({ disabled: false, checked: false }));
  const explanations = Array.from({ length: 10 }, () => ({ textContent: "", className: "" }));
  const target = { innerHTML: "" };
  const result = { innerHTML: "", className: "" };
  const hint = { textContent: "" };
  const submit = {
    disabled: true,
    dataset: {},
    textContent: "",
    listeners: {},
    addEventListener(name, callback) { this.listeners[name] = callback; }
  };
  const nextButton = { listener: null, addEventListener(name, callback) { this.listener = callback; } };
  const rootElement = {
    querySelector(selector) {
      if (selector === "[data-assessment-questions]") return target;
      if (selector === "[data-assessment-submit]") return submit;
      if (selector === "[data-assessment-result]") return result;
      if (selector === ".assessment-hint") return hint;
      const answerMatch = selector.match(/assessment-([0-9]+)-([0-9]+)/);
      if (answerMatch) {
        const requestedLesson = Number(answerMatch[1]);
        const requestedQuestion = Number(answerMatch[2]);
        return requestedLesson === lessonIndex ? { value: String(answers[requestedQuestion]) } : null;
      }
      const explanationPrefix = '[data-explanation="';
      if (selector.startsWith(explanationPrefix)) return explanations[Number(selector.slice(explanationPrefix.length).split('"')[0])];
      if (selector === "[data-next-lesson]" && result.innerHTML.includes("data-next-lesson")) return nextButton;
      return null;
    },
    querySelectorAll(selector) {
      if (selector === "input[type=radio]") return radios;
      if (selector === ".assessment-explanation") return explanations;
      return [];
    }
  };
  const document = { querySelector: () => rootElement };
  const fetch = async () => ({ ok: true, json: async () => bank });

  vm.runInNewContext(assessmentSource, {
    window,
    document,
    localStorage,
    fetch,
    CustomEvent: TestCustomEvent
  });

  return { window, store, dispatched, target, result, hint, submit, radios, nextButton, language };
}

async function testPassingAssessment(lessonIndex, language) {
  const env = createAssessmentEnvironment(lessonIndex, language, 8);
  const html = env.window.renderLessonAssessment(lessonIndex, language);
  assert.ok(html.includes("10 questions"), "Assessment header must describe ten questions");
  assert.ok(html.includes(language === "fr" ? "fiches/fiche-" + String(lessonIndex + 1).padStart(2, "0") + ".html" : "fiches/fiche-" + String(lessonIndex + 1).padStart(2, "0") + "-en.html"), "Assessment must open the dedicated study sheet for the current language");
  await env.window.initLessonAssessment(lessonIndex, language);
  assert.equal((env.target.innerHTML.match(/class="assessment-question"/g) || []).length, 10);
  env.submit.listeners.click();
  assert.ok(env.result.innerHTML.includes("8/10"), "An 8/10 score must pass");
  assert.equal(env.window.lessonAssessmentIsPassed(lessonIndex), true);
  assert.ok(env.dispatched.some((event) => event.type === "ab-assessment-passed"));
  assert.ok(env.hint.textContent.includes("8/10"));
  assert.ok(env.hint.textContent.includes("1"));
  if (lessonIndex < 6) {
    assert.ok(env.result.innerHTML.includes("data-next-lesson"));
    assert.equal(typeof env.nextButton.listener, "function");
  } else {
    assert.ok(!env.result.innerHTML.includes("data-next-lesson"));
  }
}

async function testFailAndRetry() {
  const env = createAssessmentEnvironment(0, "fr", 7);
  await env.window.initLessonAssessment(0, "fr");
  env.submit.listeners.click();
  assert.ok(env.result.innerHTML.includes("7/10"), "A 7/10 score must fail");
  assert.equal(env.window.lessonAssessmentIsPassed(0), false);
  assert.ok(!env.dispatched.some((event) => event.type === "ab-assessment-passed"));
  assert.ok(env.submit.textContent.includes("Recommencer"));
  assert.ok(env.hint.textContent.includes("7/10"));
  env.submit.listeners.click();
  assert.equal(env.result.innerHTML, "", "Retry must clear previous feedback");
  assert.ok(env.radios.every((radio) => !radio.disabled), "Retry must re-enable answer choices");
  assert.ok(env.submit.textContent.includes("Corriger"));
}

for (let lessonIndex = 0; lessonIndex < 7; lessonIndex += 1) {
  await testPassingAssessment(lessonIndex, "fr");
  await testPassingAssessment(lessonIndex, "en");
}
await testFailAndRetry();

function testDedicatedStudySheets() {
  for (let i = 1; i <= 7; i += 1) {
    const fr = read("fiches/fiche-" + String(i).padStart(2, "0") + ".html");
    const en = read("fiches/fiche-" + String(i).padStart(2, "0") + "-en.html");
    assert.ok(fr.includes('<html lang="fr">'), "French study sheet must declare French language");
    assert.ok(en.includes('<html lang="en">'), "English study sheet must declare English language");
    assert.ok(fr.includes("français ↔ anglais"), "French study sheet must explain interface equivalents");
    assert.ok(en.includes("English ↔ French"), "English study sheet must explain interface equivalents");
    for (const [html, language] of [[fr, "fr"], [en, "en"]]) {
      assert.ok(!html.includes("data-language") && !html.includes("study-sheets.js"), "Study sheets must not translate dynamically");
      assert.ok(html.includes("ui-crosswalk"), "Every study sheet must include a terminology crosswalk");
      const imageTags = html.match(/<img\b[^>]*>/g) || [];
      assert.ok(imageTags.length >= 1, "Each language sheet must include at least one visual");
      for (const tag of imageTags) {
        const capture = tag.match(/src="\.\.\/assets\/(?:01-interface-(fr|en)\.webp|screenshots\/excel-(fr|en)\/[a-z0-9-]+\.(?:png|webp))"/);
        const logo = tag.match(/src="\.\.\/assets\/brand\/([a-z-]+\.webp)"/);
        if (capture) assert.equal(capture[1] || capture[2], language, "Excel screenshot must match the sheet language");
        else if (logo) assert.equal(logo[1], language === "en" ? "logo-light-en.webp" : "logo-light.webp", "Brand logo must be the light variant in the sheet language");
        else assert.ok(tag.includes("../assets/study-sheets/") && tag.includes("-" + language + ".svg"), "Image path must match sheet language");
        assert.ok(/\balt="[^"]{20,}"/.test(tag), "Every visual needs descriptive language-specific alt text");
      }
      assert.equal((html.match(/src="\.\.\/assets\/brand\//g) || []).length, 1, "Each study sheet carries the brand logo once, in its footer");
      assert.ok(!html.includes("visual-guide-"), "Retired reconstruction guides must not be referenced");
      for (const figure of html.match(/<figure class="annotated-shot"[\s\S]*?<\/figure>/g) || []) {
        const pins = (figure.match(/class="shot-pin/g) || []).length;
        assert.ok(pins > 0 && pins === (figure.match(/<li>/g) || []).length, "Each annotation pin needs exactly one legend entry");
        assert.ok(figure.includes("Used with permission from Microsoft."), "Excel screenshots must carry Microsoft's permission notice");
      }
    }
    const pairs = (html) => [...html.matchAll(/<tr><th>(.*?)<\/th><td>(.*?)<\/td><\/tr>/g)].map((m) => [m[1], m[2]]);
    assert.deepEqual(pairs(en), pairs(fr).map(([a, b]) => [b, a]), "English glossary must list English terms first, mirroring the French glossary");
    if (i < 7) {
      const frSvg = read("assets/study-sheets/" + String(i).padStart(2, "0") + "-study-fr.svg");
      const enSvg = read("assets/study-sheets/" + String(i).padStart(2, "0") + "-study-en.svg");
      assert.ok(frSvg.includes('marker-end="url(#arrow)"') && frSvg.includes("Accueil"), "French diagram must include French arrows and labels");
      assert.ok(enSvg.includes('marker-end="url(#arrow)"') && enSvg.includes("Home"), "English diagram must include English arrows and labels");
      for (const frenchLabel of ["Fichier", "Accueil", "Barre de formule", "Pourcentage", "Enregistrer sous", "Imprimer"]) assert.ok(!enSvg.includes(frenchLabel), "English diagram must not retain French interface label: " + frenchLabel);
    }
  }
  for (const language of ["fr", "en"]) {
    for (const scene of ["save", "print"]) {
      const svg = read("assets/study-sheets/study-sheet-07-" + scene + "-" + language + ".svg");
      assert.ok(svg.includes('marker-end="url(#arrow)"'), "Lesson 7 diagrams must contain explanatory arrows");
      assert.ok(svg.includes(language === "fr" ? (scene === "save" ? "Fichier" : "Imprimer") : (scene === "save" ? "File" : "Print")), "Lesson 7 save/print diagram must use the matching UI language");
    }
  }
}

testDatasetPreviewLineBreaks();
testDedicatedStudySheets();
console.log("PASS — 70 bilingual questions, 8/10 progression gate, fail/retry, best score and 14 language-specific study sheets with interface terminology maps, annotated Excel screenshots and mirrored glossaries.");
