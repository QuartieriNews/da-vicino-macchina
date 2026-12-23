"""Giorno e ora dei reel con il loro giorno: Il weekend (giovedi') e Tutti al campo (venerdi'). Scrive formati-nuovi/piano/datati.csv.
Weekend: a pranzo (ora della pagina meno 5:30), secondo reel del giorno. Partite: le sei pagine di prima alla sera, come deciso da Riccardo il 4/12
(18:30-18:55), se il posto e' libero e nessuna partita del venerdi' e' gia' cominciata; altrimenti a pranzo, altrimenti la mattina. Pagine nuove: a pranzo."""
import json,csv,glob,os
os.chdir('/home/claude/da-vicino-macchina/formati-nuovi')
P=json.load(open('/tmp/pagine.json'))['pagine']; U=json.load(open('/home/claude/uscite/uscite.json')); DAT=('weekend-','tutti-al-campo-')
occ={(r['data'],r.get('ora'),r['account']) for r in U if not r['id'].startswith(DAT)}
mm=lambda o:int(o[:2])*60+int(o[3:5]); hh=lambda t:f'{t//60:02d}:{t%60:02d}'
def libero(d,o,q): return not any(x[0]==d and x[2]==q and x[1] and abs(mm(x[1])-mm(o))<60 for x in occ)
R=[]
for f in sorted(glob.glob('weekend/schede/202*.json'))+sorted(glob.glob('calcio-campo/schede/2027-*.json')):
    S=json.load(open(f)); q=S['quartiere']; d=S['esce']; w='weekend' in f; sera=P[q]['ora']; pr=hh(mm(sera)-330); mat=hh(mm(sera)-450)
    if w: O=[pr,sera]
    else:
        ven=[mm(p['ore']) for p in S['partite'] if p['giorno'].startswith('venerd')]; ok=not ven or min(ven)>=mm(sera)+30
        O=([sera] if ok and not P[q]['nuova'] else [])+[pr,mat]
    o=next(x for x in O if libero(d,x,q))
    ti=('Il weekend, '+S['date']+': '+' · '.join(e['titolo'].capitalize() for e in S['eventi'])) if w else 'Tutti al campo, '+S['data']+': '+' · '.join(f"{p['casa']}-{p['ospite']}" for p in S['partite'])
    R.append(dict(data=d,ora=o,quartiere=q,rubrica='il-weekend' if w else 'tutti-al-campo',id=S['id'],titolo=ti,scheda=f,pagina='sì' if P[q].get('asset_id') else 'manca'))
R.sort(key=lambda r:(r['data'],r['ora']))
with open('piano/datati.csv','w',newline='',encoding='utf8') as h: w=csv.DictWriter(h,R[0].keys()); w.writeheader(); w.writerows(R)
print(len(R),'righe')
