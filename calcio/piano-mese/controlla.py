"""Confronta le schede di «Tutti al campo» con i programmi gare ufficiali appena usciti (martedì per il weekend dopo, variazioni giovedì-venerdì).
Uso, nella cartella di lavoro dopo scarica.py e calcio.py:  python3 <qui>/controlla.py 2027-01-15 [correggi]
Con «correggi» aggiorna giorno, ora, campo e indirizzo nelle schede e stampa quali reel vanno rifatti."""
import json,glob,sys,re,os,datetime as dt
VEN=sys.argv[1]; FIX='correggi' in sys.argv; sys.argv=['x']
from scelte import Q,cat
from schede_campo import OUT,didascalia,elenco,nome,via,viadetta,quando,loc
from scegli import campo
from nomi_belli import C
from calcio import sq
al=(dt.date.fromisoformat(VEN)+dt.timedelta(4)).isoformat(); R={}
for r in sorted(Q,key=lambda r:r['f']):
    c=cat(r['sezione'])
    if c and VEN<=r['data']<=al and r['ora']: R[(c[0],nome(r['home'])[0],nome(r['away'])[0])]=r
print(len(R),'partite ufficiali tra',VEN,'e',al); rifare=[]
for f in sorted(glob.glob(f'{OUT}/{VEN}-*.json')):
    S=json.load(open(f,encoding='utf8')); d=[]
    for p in S['partite']:
        r=R.get((p['_']['categoria'],p['casa'],p['ospite']))
        if not r: d.append(f"{p['casa']} - {p['ospite']}: NON TROVATA nel programma ufficiale"); continue
        v=re.sub(r' snc$','',via(dict(ind=r['indirizzo']))); g,n,m=quando(r['data']); nuovo=(f'{g} {n}',r['ora'][:5],v)
        if nuovo!=(p['giorno'],p['ore'],p['via']):
            d.append(f"{p['casa']} - {p['ospite']}: {p['giorno']} {p['ore']} {p['via']} -> {' '.join(nuovo)}")
            if FIX:
                vd=viadetta(v); p.update(giorno=nuovo[0],ore=nuovo[1],via=v,via_detta=vd[0].upper()+vd[1:]); p['_'].update(campo=C.get(r['campo']) or campo(r['campo']),zona=loc(r['citta']),data=r['data'])
        if FIX: p['_'].update(stato='ufficiale',fonte=r['f'])
    print(os.path.basename(f)[11:-5],'ok' if not d else ''); [print('   ',x) for x in d]
    if d: rifare.append(S['quartiere'])
    if FIX: S['data']=elenco([p['_']['data'] for p in S['partite']]); S['didascalia']=didascalia(S); json.dump(S,open(f,'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('da rifare:',', '.join(rifare) or 'nessuno')
