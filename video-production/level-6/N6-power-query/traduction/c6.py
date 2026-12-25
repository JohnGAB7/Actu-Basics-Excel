import sys; sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parent))
from base6 import *
import base6
MOTS.update({'Tranche': 'Band', 'Gros': 'Large', 'Moyen': 'Medium', 'Petit': 'Small', 'Attribut': 'Attribute', 'Valeur': 'Value',
             'Conseillers': 'Advisors', 'Taux': 'Rate', 'Montant': 'Amount'})
CELLS.update({'Janv': 'Jan', 'Févr': 'Feb', 'Mars': 'Mar', 'Avr': 'Apr', 'Code-Produit': 'Code-Product', 'SANTE': 'HELTH', 'Sante': 'Helth',
  'C03-SANTE': 'C03-HELTH', 'AUTO': 'AUTO', 'C04-HABITATION': 'C04-HOME', 'C02-HABITATION': 'C02-HOME', 'C01-AUTO': 'C01-AUTO',
  'Export du 31/01/2026': 'Export of 1/31/2026', 'Export 28/02': 'Export 2/28', 'Lignes restantes': 'Rows left',
  'Total des primes': 'Total premium', 'Étape': 'Step', 'Action': 'Action', 'Supprimer 1re ligne': 'Remove top row',
  'En-têtes promus': 'Promoted headers', 'Prime en nombre': 'Premium as number', 'Lignes après': 'Rows after', 'Somme': 'Sum',
  'Total Est': 'East total', 'Fichier': 'File', 'Lignes': 'Rows', 'Primes': 'Premiums', 'Ordre': 'Order', 'Si Prime ≥': 'Premium ≥',
  'Alors': 'Then', 'Sinon': 'Else', 'Nom du fichier': 'File name', 'Taille': 'Size', '1 ko': '1 KB', 'Région incluse ?': 'Region included?',
  'Non': 'No', 'Oui': 'Yes', 'conseillers.xlsx': 'advisors.xlsx', 'Table': 'Table', 'Error': 'Error', 'null': 'null',
  'Source.Name': 'Source.Name', 'c04 ': 'c04 ', 'Commission': 'Commission', 'Contrats': 'Policies'})
for k in range(1, 6): CELLS[f'Column{k}'] = f'Column{k}'
_cel = base6.cellule
def cellule(v):
    if isinstance(v, str) and re.fullmatch(r'2026-0\d\.csv', v): return v
    return _cel(v)
base6.cellule = cellule
B = {'Bienvenue !': 'Welcome!', 'Ta méthode ?': 'Your method?', 'À ton rythme !': 'At your own pace!', 'Pause !': 'Pause!',
     'À toi !': 'Your turn!', 'Projet réussi !': 'Project done!', 'Ton score ?': 'Your score?', 'À bientôt !': 'See you soon!',
     "Pas d'en-tête !": 'No header!', 'Error !': 'Error!', 'Avr oublié !': 'Apr left out!', 'null ?': 'null?',
     'Prime vide !': 'No premium!', 'Zéro gros ?': 'Zero large?'}
def tr(nom, nom_en, D, S):
    S = dict(B, **S)
    for sid, d in D.items():
        d.setdefault('surtitre_auto', True)
    traduire(nom, nom_en, D, S)
def fin():
    for m in manquants: print('MANQUE', m)
