import re, sys, yaml
from pathlib import Path
ICI = Path(__file__).resolve().parents[1]
FONCTIONS = {'RECHERCHEX':'XLOOKUP','INDEX':'INDEX','EQUIV':'MATCH','SOMME.SI.ENS':'SUMIFS','NB.SI.ENS':'COUNTIFS',
  'GAUCHE':'LEFT','DROITE':'RIGHT','STXT':'MID','NBCAR':'LEN','CNUM':'VALUE','DATE':'DATE','ANNEE':'YEAR','MOIS':'MONTH',
  'JOUR':'DAY','FIN.MOIS':'EOMONTH','AUJOURDHUI':'TODAY','FILTRE':'FILTER','TRIER':'SORT','UNIQUE':'UNIQUE','SOMME':'SUM',
  'SUPPRESPACE':'TRIM','NB':'COUNT','SI':'IF'}
MOTS = {'Sinistres':'Claims','Ratio':'Ratio','Commission':'Commission','Mois':'Month','Contrats':'Policies','Conseillers':'Advisors','Contrat':'Policy','Produit':'Product','Prime':'Premium','Nom':'Name',
  'Région':'Region','Code':'Code','Santé':'Health','Habitation':'Home','Auto':'Auto','Nord':'North','Sud':'South','Est':'East',
  'Inconnu':'Unknown','Note':'Note','Total':'Total'}
CELLS = {'Total général':'Grand Total','Somme de Prime':'Sum of Premium','Somme de Sinistres':'Sum of Claims','Nombre de Contrat':'Count of Policy','Prime, % du total':'Premium, % of total','janv':'Jan','févr':'Feb','mars':'Mar','Étiquettes de lignes':'Row Labels','Étiquettes de colonnes':'Column Labels','Référence':'Reference','Année':'Year','Numéro':'Number','Longueur':'Length','Prénom':'First name','Étiquette':'Label',
  'Format Standard':'General format','Date':'Date','Date + 30':'Date + 30',"Date d'effet":'Start date','Anniversaire':'Anniversary',
  'Jours':'Days','Fin du mois':'End of month','Fin du mois suivant':'End of next month','Numéro (nombre)':'Number (value)',
  'Primes Auto':'Auto premiums','Nombre Auto':'Auto count','Auto ≥ 1 000 €':'Auto ≥ €1,000','Produits':'Products',
  'Contrats Auto':'Auto policies','Primes Auto triées':'Sorted Auto','Primes Santé':'Health premiums',
  'Résultat de Léo':"Leo's result",'Fin de février':'End of February','Bruno (C02)':'Bruno (C02)','HAB':'HOM','Awa-C01':'Awa-C01','Bruno-C02':'Bruno-C02'}
REFS = {'AUT':'AUT','SAN':'HLT','HAB':'HOM'}

def eur(m):
    n = int(m.group(1).replace(' ', '').replace('\u202f',''))
    return f"€{n:,}"

def date_en(m):
    j, mo, a = int(m.group(1)), int(m.group(2)), m.group(3)
    return f"{mo}/{j}/{a}"

def formule(f):
    def fn(m):
        return FONCTIONS.get(m.group(1), m.group(1)) + '('
    f = re.sub(r'([A-Z][A-Z.]*[A-Z]|[A-Z]{2,})\(', fn, f)
    f = f.replace(';', ',')
    f = re.sub(r'\[(@?)([^\]]+)\]', lambda m: '[' + m.group(1) + MOTS.get(m.group(2), m.group(2)) + ']', f)
    for k in ('Contrats', 'Conseillers'):
        f = re.sub(rf'\b{k}\b', MOTS[k], f)
    f = re.sub(r'"([^"]*)"', lambda m: '"' + MOTS.get(m.group(1), m.group(1)) + '"', f)
    f = re.sub(r'(\d{2})/(\d{2})/(\d{4})', date_en, f)
    return f

def cellule(v):
    if not isinstance(v, str):
        return v
    if v.startswith('='):
        return formule(v)
    if re.match(r'^[A-Z.]+\(', v):
        return formule('=' + v)[1:]
    if v in CELLS: return CELLS[v]
    if v in MOTS: return MOTS[v]
    v2 = {'#VALEUR!': '#VALUE!', '#PROPAGATION!': '#SPILL!'}.get(v, v)
    v2 = re.sub(r'^(\d{1,3}(?: \d{3})*) €$', eur, v2)
    v2 = re.sub(r'^(-?\d+),(\d) ?%$', r'\1.\2%', v2)
    v2 = re.sub(r'^(\d+) ?%$', r'\1%', v2)
    v2 = re.sub(r'^(\d{1,3}) (\d{3})$', r'\1,\2', v2)
    v2 = re.sub(r'^(\d{2})/(\d{2})/(\d{4})$', date_en, v2)
    m = re.match(r'^([A-Z]{3})-(\d{4})-(\d{4})$', v2)
    if m: v2 = f"{REFS[m.group(1)]}-{m.group(2)}-{m.group(3)}"
    if v2 == '15.03.2026': v2 = '3.15.2026'
    return v2

TEXTES = {'schema': "DIAGRAM — illustration, not an Excel screenshot", 'graphique': 'CHART — drawn by Actu-Basics, not an Excel screenshot',
  'zone_nom': 'Name Box', 'barre_formule': 'Formula bar', 'faux': 'WRONG!', 'tableau': 'Table'}

manquants = []

def traduire(nom, nom_en, D, S):
    """D : par séquence, champs EN (voix, texte, points [(texte, cue)], cues {fr: en}, bandeau_titre, bulle…).
    S : chaînes libres (note, calcul, resultat, bulle…) FR -> EN."""
    tl = yaml.safe_load((ICI / f'{nom}-fr.yaml').read_text(encoding='utf-8'))
    tl['langue'] = 'en'
    tl['nom_fichier'] = nom_en
    tl['logo'] = tl['logo'].replace('-fr.', '-en.')
    tl['textes'] = {k: TEXTES[k] for k in tl.get('textes', {})}
    def s_(x, ctx):
        if x is None or not isinstance(x, str): return x
        if x in S: return S[x]
        if x.startswith('='): return formule(x)
        c = cellule(x)
        if c != x or re.fullmatch(r'[A-Z]?\d*[:A-Z\d]*|[\d\s.,€]*', x): return c
        manquants.append((nom, ctx, x)); return x
    for s in tl['sequences']:
        d = D.get(s['id'], {})
        cues = d.get('cues', {})
        def cue(a):
            if isinstance(a, str) and a.startswith('mot:'):
                if a in cues: return cues[a]
                manquants.append((nom, s['id'], 'CUE ' + a)); return a
            return a
        for k in ('voix', 'texte', 'surtitre', 'titre', 'detail', 'soustitre', 'titre_graphique', 'lien'):
            if k in s:
                if k in d: s[k] = d[k]
                elif s[k] and not str(s[k]).isupper() or k in ('voix',):
                    manquants.append((nom, s['id'], k))
        if 'surtitre' in s and 'surtitre' not in d:
            s['surtitre'] = {'DÉFINITION':'DEFINITION','EN CLAIR':'IN PLAIN WORDS','À RETENIR':'KEY POINTS'}.get(s['surtitre'], s['surtitre'])
            if s['surtitre'] and any(ch in s['surtitre'] for ch in 'ÉÈÀ'): manquants.append((nom, s['id'], 'surtitre'))
        if 'points' in s:
            pts = d.get('points')
            if pts is None or len(pts) != len(s['points']): manquants.append((nom, s['id'], 'points'))
            else: s['points'] = [{'texte': t, 'a': c} for t, c in pts]
        if 'categories' in s: s['categories'] = d.get('categories', s['categories'])
        if 'notes' in s: s['notes'] = [{'texte': S.get(n['texte'], n['texte']), 'a': cue(n['a'])} for n in s['notes']]
        if 'mentions' in s: s['mentions'] = ['Fictional data · Actu-Basics Insurance is a fictional company']
        for k in ('trace_a', 'faux_a', 'corrige_a'):
            if k in s: s[k] = cue(s[k])
        if 'surligne' in s: s['surligne'] = [{**h, 'a': cue(h['a'])} for h in s['surligne']]
        if isinstance(s.get('resultat'), dict): s['resultat'] = {'texte': S.get(s['resultat']['texte'], s['resultat']['texte']), 'a': cue(s['resultat']['a'])}
        b = s.get('bandeau')
        if b:
            b['etiquette'] = {'EXEMPLE 1':'EXAMPLE 1','EXEMPLE 2':'EXAMPLE 2','EXEMPLE 3':'EXAMPLE 3','ERREUR FRÉQUENTE':'COMMON MISTAKE',
              "LA QUESTION D'EXAMEN":'THE EXAM QUESTION','PROJET DU NIVEAU 6':'LEVEL 6 PROJECT'}.get(b['etiquette'],
              b['etiquette'].replace('EXERCICE', 'EXERCISE').replace('TYPE EXAMEN', 'EXAM STYLE'))
            if 'bandeau_titre' in d: b['titre'] = d['bandeau_titre']
            else: manquants.append((nom, s['id'], 'bandeau'))
        p = s.get('perso')
        if p:
            if 'bulle' in p: p['bulle'] = S.get(p['bulle'], d.get('bulle', p['bulle']))
            if isinstance(p.get('a_bulle'), str): p['a_bulle'] = cue(p['a_bulle'])
            for po in p.get('poses', []): po['a'] = cue(po['a'])
        for e in s.get('etats', []):
            if 'a' in e: e['a'] = cue(e['a'])
            if e.get('valeurs') is not None: e['valeurs'] = {c: cellule(v) for c, v in e['valeurs'].items()}
            for k in ('formule',):
                if e.get(k): e[k] = formule(e[k]) if e[k].startswith('=') else cellule(e[k])
            for k in ('note', 'calcul', 'resultat'):
                if isinstance(e.get(k), str): e[k] = s_(e[k], s['id'] + ' ' + k)
            t = e.get('tableau')
            if t:
                for tt in (t if isinstance(t, list) else [t]): tt['nom'] = MOTS.get(tt['nom'], tt['nom'])
            if isinstance(e.get('alerte'), dict): e['alerte'] = {'titre': S[e['alerte']['titre']], 'texte': S[e['alerte']['texte']]}
    (ICI / f'{nom}-en.yaml').write_text(f"# Excel Level 6 \"Power Query\" — {nom} (EN), generated from the FR timeline then translated.\n"
        "# Fictional data (Actu-Basics Insurance, a fictional company).\n" + yaml.dump(tl, allow_unicode=True, sort_keys=False, width=120), encoding='utf-8')
