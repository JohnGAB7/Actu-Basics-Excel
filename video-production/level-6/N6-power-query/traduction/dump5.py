import yaml,sys,re
from pathlib import Path
f=sys.argv[1]
tl=yaml.safe_load(open(f))
cells=set(); free=set()
for s in tl['sequences']:
    print(f"=== {s['id']} ({s['type']})")
    for k in ('surtitre','titre','soustitre','texte','detail','titre_graphique','lien'):
        if s.get(k): print(f"  {k}: {s[k]}")
    if 'points' in s:
        for p in s['points']: print(f"  pt: {p['texte']} | {p['a']}")
    if 'categories' in s: print('  cats:',s['categories'])
    for n in s.get('notes',[]): print(f"  note: {n['texte']} | {n['a']}")
    if isinstance(s.get('resultat'),dict): print(f"  res: {s['resultat']['texte']} | {s['resultat']['a']}")
    for k in ('trace_a','faux_a','corrige_a'):
        if k in s: print(f"  {k}: {s[k]}")
    for h in s.get('surligne',[]): print('  surl:',h['a'])
    if s.get('bandeau'): print('  bandeau:',s['bandeau']['etiquette'],'|',s['bandeau']['titre'])
    p=s.get('perso') or {}
    if p.get('bulle'): print('  bulle:',p['bulle'],'|',p.get('a_bulle'))
    for po in p.get('poses',[]): print('  pose:',po['a'])
    for e in s.get('etats',[]):
        bits=[]
        if 'a' in e: bits.append('a='+str(e['a']))
        for k in ('note','calcul','resultat','formule','taper'):
            if e.get(k): bits.append(f"{k}={e[k]}")
        if isinstance(e.get('alerte'),dict): bits.append('alerte='+str(e['alerte']))
        t=e.get('tableau')
        if t: bits.append('tableau='+str(t))
        if bits: print('   st:',' || '.join(bits))
        for v in (e.get('valeurs') or {}).values():
            if isinstance(v,str): cells.add(v)
    if s.get('voix'): print('  VOIX:',s['voix'])
print('CELLS:',sorted(cells))
