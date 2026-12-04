import { UniverSheetsCorePreset } from '@univerjs/preset-sheets-core';
import UniverPresetSheetsCoreFrFR from '@univerjs/preset-sheets-core/locales/fr-FR';
import { createUniver, LocaleType, mergeLocales } from '@univerjs/presets';
import '@univerjs/preset-sheets-core/lib/index.css';
import './studio.css';

const STORAGE_KEY = 'actu-basics-excel-studio-v1';
const labels = {
  fr: { saved: 'Classeur sauvegardé sur cet appareil.', failed: 'La sauvegarde locale a échoué. Vérifiez le stockage de votre navigateur.', reset: 'Exemple réinitialisé.', ready: 'Classeur prêt. Modifiez une cellule pour commencer.', loadingError: 'Le tableur n’a pas pu être initialisé. Rechargez la page ou essayez un navigateur récent.' },
  en: { saved: 'Workbook saved on this device.', failed: 'Local save failed. Check your browser storage settings.', reset: 'Example reset.', ready: 'Workbook ready. Edit a cell to begin.', loadingError: 'The spreadsheet could not be initialized. Reload the page or try a recent browser.' },
};
let language = 'fr';
let workbook;
let univer;
let univerAPI;

function createSampleWorkbook() {
  const book = univerAPI.createWorkbook({ id: 'actu-basics-practice', name: 'Actu-Basics — Classeur de pratique' });
  const sales = book.getActiveSheet();
  sales.setName('Ventes');
  sales.setRowCount(100);
  sales.setColumnCount(20);
  sales.getRange('A1:E5').setValues([
    ['Produit', 'Quantité', 'Prix unitaire', 'Total', 'Observation'],
    ['Classeur', 3, 4.5, null, 'Formule à tester'],
    ['Stylo', 10, 1.2, null, 'Modifiez la quantité'],
    ['Cahier', 5, 2.8, null, 'Modifiez le prix'],
    ['TOTAL', null, null, null, ''],
  ]);
  sales.getRange('D2').setValue('=B2*C2');
  sales.getRange('D3').setValue('=B3*C3');
  sales.getRange('D4').setValue('=B4*C4');
  sales.getRange('D5').setValue('=SUM(D2:D4)');
  sales.getRange('A7').setValue('TVA (20 %)');
  sales.getRange('D7').setValue('=D5*20%');
  sales.getRange('A8').setValue('TOTAL TTC');
  sales.getRange('D8').setValue('=D5+D7');

  const exercises = book.create('Exercices', 100, 20, { index: 1 });
  exercises.getRange('A1:A3').setValues([
    ['À vous de jouer'],
    ['1. Saisissez une formule en D6 pour calculer le total de chaque ligne.'],
    ['2. Utilisez SUM pour calculer le total général.'],
  ]);
  exercises.getRange('A5:D8').setValues([
    ['Produit', 'Quantité', 'Prix', 'Total à calculer'],
    ['Carnet', 4, 3.25, null],
    ['Crayon', 12, 0.8, null],
    ['Agenda', 2, 8.9, null],
  ]);
  exercises.getRange('A10').setValue('Indice : commencez par =B6*C6');
  return book;
}

function status(message) {
  const node = document.getElementById('saveStatus');
  if (node) node.textContent = message;
}

function setLanguage(next) {
  language = next;
  document.documentElement.lang = next;
  document.querySelectorAll('[data-fr][data-en]').forEach((node) => {
    node.innerHTML = node.dataset[next];
  });
  const button = document.getElementById('languageToggle');
  if (button) button.textContent = next === 'fr' ? 'EN' : 'FR';
}

function initializeWorkbook(snapshot) {
  workbook = snapshot ? univerAPI.createWorkbook(snapshot) : createSampleWorkbook();
  status(labels[language].ready);
}

function initialize() {
  document.getElementById('univer-container')?.replaceChildren();
  const instance = createUniver({
    locale: LocaleType.FR_FR,
    region: LocaleType.FR_FR,
    locales: { [LocaleType.FR_FR]: mergeLocales(UniverPresetSheetsCoreFrFR) },
    presets: [UniverSheetsCorePreset({ container: 'univer-container' })],
  });
  univer = instance.univer;
  univerAPI = instance.univerAPI;

  let snapshot = null;
  try {
    const stored = localStorage.getItem(STORAGE_KEY);
    if (stored) snapshot = JSON.parse(stored);
  } catch (error) {
    console.warn('Unable to read local workbook snapshot', error);
  }
  try {
    initializeWorkbook(snapshot);
  } catch (error) {
    console.warn('Saved workbook snapshot was not compatible; loading the starter workbook instead.', error);
    try { localStorage.removeItem(STORAGE_KEY); } catch (storageError) { console.warn('Unable to clear the invalid local snapshot.', storageError); }
    initializeWorkbook(null);
  }

  document.getElementById('saveWorkbook').addEventListener('click', () => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(workbook.save()));
      status(labels[language].saved);
    } catch (error) {
      console.error(error);
      status(labels[language].failed);
    }
  });

  document.getElementById('resetWorkbook').addEventListener('click', () => {
    const activeId = workbook?.getId();
    if (activeId) univerAPI.disposeUnit(activeId);
    localStorage.removeItem(STORAGE_KEY);
    initializeWorkbook(null);
    status(labels[language].reset);
  });

  document.getElementById('languageToggle').addEventListener('click', () => {
    setLanguage(language === 'fr' ? 'en' : 'fr');
  });
  setLanguage('fr');
}

try {
  initialize();
} catch (error) {
  console.error('Excel Studio initialization failed', error);
  const target = document.getElementById('univer-container');
  if (target) target.innerHTML = '<div class="studio-error">Excel Studio could not be loaded. Please reload the page.</div>';
  status(labels[language].loadingError);
}
window.addEventListener('beforeunload', () => univer?.dispose());
