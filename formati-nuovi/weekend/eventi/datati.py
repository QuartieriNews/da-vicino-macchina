import json,csv,glob,os,datetime as dt
P=json.load(open('/tmp/pagine.json'))['pagine']; U=json.load(open('/home/claude/uscite/uscite.json')); occ={(r['data'],r.get('ora'),r['account']) for r in U}
def meno(o): h,m=map(int,o.split(':')); t=h*60+m-330; return f'{t//60:02d}:{t%60:02d}'
R=[]
for f in sorted(glob.glob('weekend/schede/202*.json'))+sorted(glob.glob('calcio-campo/schede/2027-*.json')):
    S=json.load(open(f)); q=S['quartiere']; o=meno(P[q]['ora']); d=S['esce']; w='weekend' in f
    if any(x[0]==d and x[2]==q and abs(int(x[1][:2])-int(o[:2]))<=1 for x in occ if x[1]): o=P[q]['ora']; assert (d,o,q) not in occ,(d,o,q); o=(lambda t:f'{t//60:02d}:{t%60:02d}')(int(o[:2])*60+int(o[3:])-450) if (not w and 'venerd' in S['data']) else o
    ti=('Il weekend, '+S['date']+': '+' · '.join(e['titolo'].capitalize() for e in S['eventi'])) if w else 'Tutti al campo, '+S['data']+': '+' · '.join(f"{p.get('casa','')}-{p.get('ospite','')}" for p in S['partite'])
    if not w and o!=meno(P[q]['ora']):  print('sera',d,q,S['data'],[ (p.get('quando') or p.get('giorno'),p.get('ora')) for p in S['partite']])
    R.append(dict(data=d,ora=o,quartiere=q,rubrica='il-weekend' if w else 'tutti-al-campo',id=S['id'],titolo=ti,scheda=f,pagina='sì' if P[q].get('asset_id') else 'manca'))
R.sort(key=lambda r:(r['data'],r['ora']))
with open('piano/datati.csv','w',newline='',encoding='utf8') as h: w=csv.DictWriter(h,R[0].keys()); w.writeheader(); w.writerows(R)
print(len(R)); [print(r['data'],r['ora'],r['quartiere'],r['id'],'|',r['titolo'][:110]) for r in R[:4]+R[-3:]]
