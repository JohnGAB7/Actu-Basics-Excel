export function getWorkbookCopy(language = 'fr') {
  if (language === 'en') {
    return {
      workbook: 'Actu-Basics — Practice workbook',
      sales: 'Sales',
      exercises: 'Practice',
      headers: ['Product', 'Quantity', 'Unit price', 'Total', 'Note'],
      products: [
        ['Notebook', 3, 4.5, null, 'Try a formula'],
        ['Pen', 10, 1.2, null, 'Change the quantity'],
        ['Exercise book', 5, 2.8, null, 'Change the price'],
        ['TOTAL', null, null, null, ''],
      ],
      vat: 'VAT (20 %)',
      totalVat: 'TOTAL incl. VAT',
      task: 'Your turn',
      task1: '1. In D6, enter =B6*C6, then fill the formula down to D8.',
      task2: '2. In D9, enter =SUM(D6:D8) to calculate the grand total.',
      exerciseHeaders: ['Product', 'Quantity', 'Price', 'Total to calculate'],
      exerciseRows: [['Notebook', 4, 3.25, null], ['Pencil', 12, 0.8, null], ['Planner', 2, 8.9, null]],
      exerciseTotalLabel: 'TOTAL',
      hint: 'Hint: enter =B6*C6 in D6, then fill down to D8.',
    };
  }

  return {
    workbook: 'Actu-Basics — Classeur de pratique',
    sales: 'Ventes',
    exercises: 'Exercices',
    headers: ['Produit', 'Quantité', 'Prix unitaire', 'Total', 'Observation'],
    products: [
      ['Classeur', 3, 4.5, null, 'Formule à tester'],
      ['Stylo', 10, 1.2, null, 'Modifiez la quantité'],
      ['Cahier', 5, 2.8, null, 'Modifiez le prix'],
      ['TOTAL', null, null, null, ''],
    ],
    vat: 'TVA (20 %)',
    totalVat: 'TOTAL TTC',
    task: 'À vous de jouer',
    task1: '1. En D6, saisissez =B6*C6, puis recopiez la formule jusqu’en D8.',
    task2: '2. En D9, saisissez =SUM(D6:D8) pour calculer le total général.',
    exerciseHeaders: ['Produit', 'Quantité', 'Prix', 'Total à calculer'],
    exerciseRows: [['Carnet', 4, 3.25, null], ['Crayon', 12, 0.8, null], ['Agenda', 2, 8.9, null]],
    exerciseTotalLabel: 'TOTAL',
    hint: 'Indice : saisissez =B6*C6 en D6, puis recopiez jusqu’en D8.',
  };
}
