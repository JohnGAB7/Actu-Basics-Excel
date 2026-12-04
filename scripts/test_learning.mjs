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

assert.equal(bank.lessons.length, 7, "Level 1 must contain seven assessments");
assert.equal(bank.passingScore, 8, "The pass mark must remain 8/10");
assert.equal(bank.pointsPerQuestion, 1, "Each question must be worth one point");
assert.equal(bank.lessons.reduce((sum, lesson) => sum + lesson.length, 0), 70, "Level 1 must contain 70 questions");
assert.ok(siteSource.includes("window.lessonAssessmentIsPassed(index-1)"), "The next lesson must be gated by the previous pass");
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
  assert.ok(html.includes("?lang=" + language), "Study sheet must open in the current language");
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

function testStudySheetLanguageSwitch() {
  let domReady;
  let languageClick;
  const caption = {
    tagName: "FIGCAPTION",
    attrs: { "data-fr": "Légende française", "data-en": "English caption" },
    innerHTML: "",
    getAttribute(key) { return this.attrs[key]; }
  };
  const span = {
    tagName: "SPAN",
    attrs: { "data-fr": "En français", "data-en": "In English" },
    textContent: "",
    getAttribute(key) { return this.attrs[key]; }
  };
  const image = {
    tagName: "IMG",
    attrs: { "data-alt-fr": "Capture Excel en français", "data-alt-en": "Excel screenshot in French" },
    alt: "",
    getAttribute(key) { return this.attrs[key]; }
  };
  const heading = { textContent: "Interface" };
  const button = {
    textContent: "",
    addEventListener(name, callback) { languageClick = callback; }
  };
  const document = {
    documentElement: { lang: "fr" },
    title: "",
    addEventListener(name, callback) { domReady = callback; },
    querySelectorAll(selector) {
      if (selector === "[data-fr][data-en]") return [caption, span];
      if (selector === "[data-alt-fr][data-alt-en]") return [image];
      return [];
    },
    querySelector(selector) {
      if (selector === "[data-language]") return button;
      if (selector === "h1") return heading;
      return null;
    }
  };
  const location = { search: "?lang=en" };
  class TestURLSearchParams {
    constructor(search) { this.search = search; }
    get(key) {
      const match = this.search.match(new RegExp("[?&]" + key + "=([^&]+)"));
      return match ? decodeURIComponent(match[1]) : null;
    }
  };
  vm.runInNewContext(sheetSource, { document, location, URLSearchParams: TestURLSearchParams });
  domReady();
  assert.equal(document.documentElement.lang, "en");
  assert.equal(caption.innerHTML, "English caption");
  assert.equal(image.alt, "Excel screenshot in French");
  assert.equal(button.textContent, "FR");
  languageClick();
  assert.equal(document.documentElement.lang, "fr");
  assert.equal(caption.innerHTML, "Légende française");
  assert.equal(image.alt, "Capture Excel en français");
  assert.equal(button.textContent, "EN");
}

testStudySheetLanguageSwitch();
console.log("PASS — 70 bilingual questions, 8/10 progression gate, fail/retry, best score and FR/EN study sheet switch.");
