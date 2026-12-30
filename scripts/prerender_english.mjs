#!/usr/bin/env node
import fs from "node:fs";
import path from "node:path";
import vm from "node:vm";
import { parse, parseFragment, serialize } from "parse5";

const args = process.argv.slice(2);
const checkOnly = args.includes("--check");
const rootIndex = args.indexOf("--root");
const root = path.resolve(rootIndex >= 0 ? args[rootIndex + 1] : ".");
const pageNames = [
  "index-en.html",
  "parcours-en.html",
  "fondations-en.html",
  "bibliotheque-en.html",
  "laboratoires-en.html",
  "formules-en.html",
  "analyse-en.html",
  "fonctions-en.html",
  "tableaux-croises-en.html",
  "power-query-en.html",
  "macros-en.html",
  "formules-modernes-en.html",
  "simulation-en.html",
];
const routeNames = new Set([
  "index.html",
  "parcours.html",
  "fondations.html",
  "bibliotheque.html",
  "laboratoires.html",
  "formules.html",
  "analyse.html",
  "fonctions.html",
  "tableaux-croises.html",
  "power-query.html",
  "macros.html",
  "formules-modernes.html",
  "simulation.html",
]);

function extractTranslations(source) {
  const marker = "var tr=";
  const markerIndex = source.indexOf(marker);
  if (markerIndex < 0) throw new Error("Translation dictionary (var tr) not found in assets/site.js.");
  const start = markerIndex + marker.length;
  let depth = 0;
  let quote = null;
  let escaped = false;
  let end = -1;
  for (let index = start; index < source.length; index += 1) {
    const char = source[index];
    if (quote) {
      if (escaped) escaped = false;
      else if (char === "\\") escaped = true;
      else if (char === quote) quote = null;
      continue;
    }
    if (char === "'" || char === '"' || char === String.fromCharCode(96)) {
      quote = char;
      continue;
    }
    if (char === "{") depth += 1;
    if (char === "}") {
      depth -= 1;
      if (depth === 0) {
        end = index + 1;
        break;
      }
    }
  }
  if (end < 0) throw new Error("Translation dictionary could not be parsed.");
  const dictionary = vm.runInNewContext("(" + source.slice(start, end) + ")", Object.create(null), { timeout: 1000 });
  if (!dictionary.en || typeof dictionary.en !== "object") throw new Error("English translation dictionary is missing.");
  return dictionary.en;
}

function attr(node, name) {
  return node.attrs?.find((item) => item.name === name)?.value;
}
function setAttr(node, name, value) {
  if (!node.attrs) node.attrs = [];
  const existing = node.attrs.find((item) => item.name === name);
  if (existing) existing.value = String(value);
  else node.attrs.push({ name, value: String(value) });
}
function setClass(node, name, enabled) {
  const classes = new Set((attr(node, "class") || "").split(/\s+/).filter(Boolean));
  if (enabled) classes.add(name);
  else classes.delete(name);
  setAttr(node, "class", [...classes].join(" "));
}
function replaceChildren(node, html) {
  const fragment = parseFragment(html);
  node.childNodes = fragment.childNodes;
  for (const child of node.childNodes) child.parentNode = node;
}
function updateRoute(href) {
  if (!href || /^(?:[a-z]+:|\/\/|#)/i.test(href)) return href;
  const match = href.match(/^([^?#]*)([?#].*)?$/);
  if (!match) return href;
  const file = path.posix.basename(match[1]);
  if (!routeNames.has(file)) return href;
  const englishFile = file.replace(/\.html$/, "-en.html");
  return match[1].slice(0, match[1].length - file.length) + englishFile + (match[2] || "");
}

function prerender(html, english, fileName) {
  const document = parse(html);
  const counts = { translated: 0, placeholders: 0, aria: 0, routes: 0 };
  let body = null;
  let htmlNode = null;
  function visit(node) {
    if (node.tagName === "html") htmlNode = node;
    if (node.tagName === "body") body = node;
    if (node.tagName) {
      const key = attr(node, "data-i18n");
      if (key) {
        if (typeof english[key] !== "string") throw new Error(fileName + ": missing English translation for key " + key);
        replaceChildren(node, english[key]);
        counts.translated += 1;
      }
      const englishCopy = attr(node, "data-en");
      if (englishCopy !== undefined) {
        replaceChildren(node, englishCopy);
        counts.translated += 1;
      }
      const placeholderKey = attr(node, "data-i18n-placeholder");
      if (placeholderKey) {
        if (typeof english[placeholderKey] !== "string") throw new Error(fileName + ": missing placeholder translation for " + placeholderKey);
        setAttr(node, "placeholder", english[placeholderKey]);
        counts.placeholders += 1;
      }
      const ariaKey = attr(node, "data-i18n-aria-label");
      if (ariaKey) {
        if (typeof english[ariaKey] !== "string") throw new Error(fileName + ": missing aria translation for " + ariaKey);
        setAttr(node, "aria-label", english[ariaKey]);
        counts.aria += 1;
      }
      const englishAria = attr(node, "data-aria-en");
      if (englishAria) {
        setAttr(node, "aria-label", englishAria);
        counts.aria += 1;
      }
      if (node.tagName === "img" && attr(node, "data-src-en")) setAttr(node, "src", attr(node, "data-src-en"));
      if (node.tagName === "a") {
        const oldHref = attr(node, "href");
        const newHref = updateRoute(oldHref);
        if (newHref !== oldHref) {
          setAttr(node, "href", newHref);
          counts.routes += 1;
        }
      }
      if (node.tagName === "button" && attr(node, "data-lang")) {
        setClass(node, "selected", attr(node, "data-lang") === "en");
      }
      if (node.tagName === "button" && attr(node, "id") === "languageToggle") {
        replaceChildren(node, "FR");
      }
    }
    for (const child of node.childNodes || []) visit(child);
  }
  visit(document);
  if (!htmlNode || attr(htmlNode, "lang") !== "en") throw new Error(fileName + ": root HTML lang must be en.");
  setAttr(htmlNode, "data-prerendered-language", "en");
  if (body) {
    const title = attr(body, "data-title-en");
    if (title) {
      const findTitle = (node) => {
        if (node.tagName === "title") {
          replaceChildren(node, title);
          return true;
        }
        return (node.childNodes || []).some(findTitle);
      };
      findTitle(document);
    }
  }
  return { html: serialize(document), counts };
}

const scriptPath = path.join(root, "assets/site.js");
if (!fs.existsSync(scriptPath)) throw new Error("Missing " + scriptPath);
const english = extractTranslations(fs.readFileSync(scriptPath, "utf8"));
let total = 0;
for (const pageName of pageNames) {
  const filePath = path.join(root, pageName);
  if (!fs.existsSync(filePath)) throw new Error("Missing English route: " + filePath);
  const source = fs.readFileSync(filePath, "utf8");
  const result = prerender(source, english, pageName);
  if (result.counts.translated === 0) {
    throw new Error(pageName + ": no static English text was prerendered.");
  }
  if (checkOnly) {
    const verify = parse(result.html);
    const rootNode = verify.childNodes.find((node) => node.tagName === "html");
    if (attr(rootNode, "data-prerendered-language") !== "en") throw new Error(pageName + ": prerender marker missing.");
    const bodyText = result.html;
    if (/data-i18n="(?:overview|path|resources|learning|atYourPace|eyebrow|heroTitle)">(?:Vue d’ensemble|Mon parcours|Bibliothèque|Apprentissage|À votre rythme|APPRENDRE PAR LA COMPRÉHENSION|Maîtrisez Excel)/.test(bodyText) || /data-en="[^"]+">(?:Accueil|Quitter le Studio|ESPACE DE PRATIQUE INTERACTIF|Essayez maintenant)/.test(bodyText)) {
      throw new Error(pageName + ": French fallback text remains in a core English navigation or hero label.");
    }
  } else {
    fs.writeFileSync(filePath, result.html, "utf8");
  }
  total += result.counts.translated;
  process.stdout.write(pageName + ": " + result.counts.translated + " labels translated, " + result.counts.routes + " internal routes localized.\n");
}
process.stdout.write((checkOnly ? "CHECK" : "PRERENDER") + " OK — " + total + " static English labels across " + pageNames.length + " routes.\n");
