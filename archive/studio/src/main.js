import { UniverSheetsCorePreset } from '@univerjs/preset-sheets-core';
import UniverPresetSheetsCoreFrFR from '@univerjs/preset-sheets-core/locales/fr-FR';
import UniverPresetSheetsCoreEnUS from '@univerjs/preset-sheets-core/locales/en-US';
import { createUniver, LocaleType, mergeLocales } from '@univerjs/presets';
import '@univerjs/preset-sheets-core/lib/index.css';
import './studio.css';
import { getWorkbookCopy } from './workbook-content.js';

const STORAGE_KEY = 'actu-basics-excel-studio-v1';
const LANGUAGE_KEY = 'actu-basics-excel-studio-language';
const labels = {
  fr: {
    saved: 'Classeur sauvegardé sur cet appareil.',
    failed: 'La sauvegarde locale a échoué. Vérifiez le stockage de votre navigateur.',
    reset: 'Exemple réinitialisé.',
    ready: 'Classeur prêt. Modifiez une cellule pour commencer.',
    loadingError: 'Le tableur n’a pas pu être initialisé. Rechargez la page ou essayez un navigateur récent.',
    confirmReset: 'Réinitialiser le classeur ? Toutes les modifications non sauvegardées seront perdues.',
    resetFailed: 'Le classeur a été réinitialisé, mais le stockage local n’a pas pu être effacé.',
    title: 'Actu-Basics — Classeur de pratique',
    pageTitle: 'Excel Studio — Actu-Basics',
    languageButton: 'EN',
    languageLabel: 'Switch language',
  },
  en: {
    saved: 'Workbook saved on this device.',
    failed: 'Local save failed. Check your browser storage settings.',
    reset: 'Example reset.',
    ready: 'Workbook ready. Edit a cell to begin.',
    loadingError: 'The spreadsheet could not be initialized. Reload the page or try a recent browser.',
    confirmReset: 'Reset the workbook? All unsaved changes will be lost.',
    resetFailed: 'The workbook was reset, but local storage could not be cleared.',
    title: 'Actu-Basics — Practice workbook',
    pageTitle: 'Excel Studio — Actu-Basics',
    languageButton: 'FR',
    languageLabel: 'Changer de langue',
  },
};

let language = readPreferredLanguage();
let workbook;
let univer;
let univerAPI;

function readPreferredLanguage() {
  const routeLanguage = new URLSearchParams(location.search).get('lang') || document.body.dataset.langDefault;
  if (routeLanguage === 'en' || routeLanguage === 'fr') return routeLanguage;
  try {
    const preference = localStorage.getItem(LANGUAGE_KEY);
    if (preference === 'en' || preference === 'fr') return preference;
    const saved = localStorage.getItem(STORAGE_KEY);
    if (saved) {
      const parsed = JSON.parse(saved);
      if (parsed?.language === 'en' || parsed?.language === 'fr') return parsed.language;
    }
  } catch (error) {
    console.warn('Unable to read the Studio language preference.', error);
  }
  return 'fr';
}

function createSampleWorkbook() {
  const copy = getWorkbookCopy(language);
  const book = univerAPI.createWorkbook({ id: 'actu-basics-practice', name: copy.workbook });
  const sales = book.getActiveSheet();
  sales.setName(copy.sales);
  sales.setRowCount(100);
  sales.setColumnCount(20);
  sales.getRange('A1:E5').setValues([
    copy.headers,
    ...copy.products,
  ]);
  sales.getRange('D2').setValue('=B2*C2');
  sales.getRange('D3').setValue('=B3*C3');
  sales.getRange('D4').setValue('=B4*C4');
  sales.getRange('D5').setValue('=SUM(D2:D4)');
  sales.getRange('A7').setValue(copy.vat);
  sales.getRange('D7').setValue('=D5*20%');
  sales.getRange('A8').setValue(copy.totalVat);
  sales.getRange('D8').setValue('=D5+D7');

  const exercises = book.create(copy.exercises, 100, 20, { index: 1 });
  exercises.getRange('A1:A3').setValues([
    [copy.task],
    [copy.task1],
    [copy.task2],
  ]);
  exercises.getRange('A5:D8').setValues([
    copy.exerciseHeaders,
    ...copy.exerciseRows,
  ]);
  exercises.getRange('A9').setValue(copy.exerciseTotalLabel);
  exercises.getRange('A10').setValue(copy.hint);
  return book;
}

function status(message) {
  const node = document.getElementById('saveStatus');
  if (node) node.textContent = message;
}

function setLanguage(next, persist = true) {
  language = next === 'en' ? 'en' : 'fr';
  const locale = language === 'en' ? LocaleType.EN_US : LocaleType.FR_FR;
  document.documentElement.lang = language;
  document.title = labels[language].pageTitle;
  const routeNames = { 'index.html': 'index', 'index-en.html': 'index', 'parcours.html': 'parcours', 'parcours-en.html': 'parcours', 'fondations.html': 'fondations', 'fondations-en.html': 'fondations', 'bibliotheque.html': 'bibliotheque', 'bibliotheque-en.html': 'bibliotheque', 'laboratoires.html': 'laboratoires', 'laboratoires-en.html': 'laboratoires', 'studio.html': 'studio', 'studio-en.html': 'studio', 'pratique.html': 'pratique', 'pratique-en.html': 'pratique' };
  const currentFile = location.pathname.split('/').pop() || 'studio.html';
  const currentPage = routeNames[currentFile] || 'studio';
  const nextFile = `${currentPage}${language === 'en' ? '-en' : ''}.html`;
  const nextPath = location.pathname.replace(/[^/]*$/, nextFile);
  if (nextPath !== location.pathname && window.history?.replaceState) {
    window.history.replaceState(null, '', nextPath + location.search + location.hash);
  }
  document.querySelectorAll('.studio-header a[href]').forEach((link) => {
    const raw = link.getAttribute('href');
    if (!raw || /^(https?:|mailto:|tel:|#)/i.test(raw)) return;
    const url = new URL(raw, location.href);
    const page = routeNames[url.pathname.split('/').pop()];
    if (page) {
      url.pathname = url.pathname.replace(/[^/]+$/, `${page}${language === 'en' ? '-en' : ''}.html`);
      link.setAttribute('href', url.pathname + url.search + url.hash);
    }
  });

  document.querySelectorAll('[data-fr][data-en]').forEach((node) => {
    node.innerHTML = node.dataset[language];
  });
  document.querySelectorAll('[data-aria-fr][data-aria-en]').forEach((node) => {
    node.setAttribute('aria-label', node.dataset[`aria${language === 'fr' ? 'Fr' : 'En'}`]);
  });

  const button = document.getElementById('languageToggle');
  if (button) {
    button.textContent = labels[language].languageButton;
    button.setAttribute('aria-label', labels[language].languageLabel);
  }
  const title = document.getElementById('workbookTitle');
  if (title) title.textContent = labels[language].title;

  if (univerAPI) {
    univerAPI.setLocale(locale);
    univerAPI.setRegion(locale);
  }
  if (persist) {
    try {
      localStorage.setItem(LANGUAGE_KEY, language);
    } catch (error) {
      console.warn('Unable to persist the Studio language preference.', error);
    }
  }
}

function initializeWorkbook(snapshot) {
  workbook = snapshot ? univerAPI.createWorkbook(snapshot) : createSampleWorkbook();
  status(labels[language].ready);
}

function initialize() {
  document.getElementById('univer-container')?.replaceChildren();
  const initialLocale = language === 'en' ? LocaleType.EN_US : LocaleType.FR_FR;
  const instance = createUniver({
    locale: initialLocale,
    region: initialLocale,
    locales: {
      [LocaleType.FR_FR]: mergeLocales(UniverPresetSheetsCoreFrFR),
      [LocaleType.EN_US]: mergeLocales(UniverPresetSheetsCoreEnUS),
    },
    presets: [UniverSheetsCorePreset({ container: 'univer-container' })],
  });
  univer = instance.univer;
  univerAPI = instance.univerAPI;
  setLanguage(language, false);

  let snapshot = null;
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored) {
      const parsed = JSON.parse(stored);
      snapshot = parsed && parsed.workbook ? parsed.workbook : parsed;
    }
  } catch (error) {
    console.warn('Unable to read local workbook snapshot', error);
  }
  try {
    initializeWorkbook(snapshot);
  } catch (error) {
    console.warn('Saved workbook snapshot was not compatible; loading the starter workbook instead.', error);
    try {
      localStorage.removeItem(STORAGE_KEY);
    } catch (storageError) {
      console.warn('Unable to clear the invalid local snapshot.', storageError);
    }
    initializeWorkbook(null);
  }

  document.getElementById('saveWorkbook').addEventListener('click', () => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify({
        language,
        workbook: workbook.save(),
      }));
      status(labels[language].saved);
    } catch (error) {
      console.error(error);
      status(labels[language].failed);
    }
  });

  document.getElementById('resetWorkbook').addEventListener('click', () => {
    if (!window.confirm(labels[language].confirmReset)) return;
    let storageCleared = false;
    try {
      localStorage.removeItem(STORAGE_KEY);
      storageCleared = localStorage.getItem(STORAGE_KEY) === null;
    } catch (error) {
      console.error('Unable to clear the local workbook snapshot.', error);
    }
    const activeId = workbook?.getId();
    if (activeId) univerAPI.disposeUnit(activeId);
    initializeWorkbook(null);
    status(storageCleared ? labels[language].reset : labels[language].resetFailed);
  });

  document.getElementById('languageToggle').addEventListener('click', () => {
    setLanguage(language === 'fr' ? 'en' : 'fr');
  });
}

try {
  initialize();
} catch (error) {
  console.error('Excel Studio initialization failed', error);
  const target = document.getElementById('univer-container');
  if (target) {
    target.textContent = labels[language].loadingError;
    target.classList.add('studio-error');
  }
  status(labels[language].loadingError);
}
window.addEventListener('beforeunload', () => univer?.dispose());
