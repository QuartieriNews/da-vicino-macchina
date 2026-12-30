import json,re,collections,datetime as dt,os,sys
from calcio import sq
import lnd
from nomi import bello as _b
sys.argv=['x']
Q=json.load(open('programmi.json')); C=json.load(open('calendari.json')) if os.path.exists('calendari.json') else {}   # a controlla.py bastano i programmi
def cat(s):
    s=re.sub(r'\s+',' ',s.upper()); c5=bool(re.search(r'\bC5\b|CALCIO A 5|CALCIO 5',s)) or bool(re.search(r'SERIE C[12]|SERIE C FEMM|UNDER 21|UNDER 19 (FASCIA B|ECCELLENZA|FEMMINILE)$|UNDER 1[57] (REGIONALI|ECCELLENZA)$',re.sub(r'\s+[–-]\s+\d+°.*$','',s)))
    s=re.sub(r'\s+[–-]\s+\d+°.*$','',s); f='FEMM' in s; m=re.search(r'UNDER (\d\d)',s)
    if 'ESORDIENTI' in s or 'PULCINI' in s or 'COPPA' in s or 'FINAL' in s or 'PRIMI' in s: return None
    if not m and 'JUNIORES' in s: eta=19
    else: eta=int(m[1]) if m else 0
    if not eta:
        if c5:
            if f: return ('Calcio a 5 femminile, Serie C',10) if 'SERIE "C"' in s or 'SERIE C' in s else ('Calcio a 5 femminile, Serie D',11)
            return ('Calcio a 5, Serie C1',5) if 'C1' in s else ('Calcio a 5, Serie C2',6) if 'C2' in s else ('Calcio a 5, Serie D',7)
        if 'PRIMA' in s: return('Prima categoria',2)
        if 'SECONDA' in s: return('Seconda categoria',3)
        if 'TERZA' in s or not s.strip(): return('Terza categoria',4)
        if 'PROMOZIONE' in s: return('Promozione femminile',9) if f else('Promozione',1)
        if 'ECCELLENZA' in s: return('Eccellenza femminile',8) if f else('Eccellenza',0)
        return None
    liv=('Eccellenza',0) if 'ECCELLENZA' in s else ('provinciale',2) if 'PROV' in s else ('regionale',1)
    b=.5 if re.search(r'FASCIA B|UNDER 19 B|REGIONALE B$',s) else 0
    lab=(f"Calcio a 5{' femminile' if f else ''}, Under {eta}" if c5 else f"Under {eta}{' femminile' if f else ' '+liv[0]}")
    return lab,20+(21-eta)*10+(5 if c5 else 0)+(7 if f else 0)+liv[1]+b
W=[('2027-02-05','2027-02-08'),('2027-02-12','2027-02-15'),('2027-02-19','2027-02-22'),('2027-02-26','2027-03-01')]   # da venerdì a lunedì; allungato il 30/12/2026 (prima: 8, 15, 22 e 29 gennaio)
UFF={i for i,(x,y) in enumerate(W) if sum(x<=r['data']<=y for r in Q)>300}   # weekend con il programma gare già uscito: lì valgono solo le partite ufficiali
RM={'OSTIA','MAGLIANA','PORTUENSE','PISANA','PAVONA','TOR DI QUINTO','TRASTEVERE','TIBURTINA','LAURENTINO','EUR MAGLIANA','CASALOTTI','TORRENOVA','OSTIANTICA','VILLAGGIO OLIMPICO','APPIO','COLLI ANIENE'}-{'PAVONA'}
roma=lambda c:c.startswith('ROMA') or c in RM or c.startswith('XXX')
K=lambda n:(sq(n)[0][:14],sq(n)[1])
# abitudini di casa: ultima riga di programma per squadra e categoria
CASA={}; VISTE=collections.defaultdict(set)
for r in sorted(Q,key=lambda r:r['data']):
    c=cat(r['sezione'])
    if not c: continue
    for t in('home','away'): VISTE[c[0]].add(K(r[t]))
    CASA.setdefault((c[0],K(r['home'])),[]).append(r)
def partite():
    out=[]
    for r in Q:
        c=cat(r['sezione'])
        w=next((i for i in UFF if W[i][0]<=r['data']<=W[i][1]),None)
        if c and w is not None and roma(r['citta']): out.append(dict(w=w,cat=c[0],rank=c[1],data=r['data'],ora=(r['ora']or'')[:5],casa=r['home'],ospite=r['away'],campo=r['campo'],ind=r['indirizzo'],citta=r['citta'],fonte=r['f'],stato='ufficiale'))
    for k,v in C.items():
        c=cat(k.split('|')[0])
        if not c: continue
        for D,h,a in v['gare']:
            for i,(x,y) in enumerate(W):
                if i in UFF or not x<=D<=y: continue
                L=CASA.get((c[0],K(h)))
                if not L or K(a) not in VISTE[c[0]]: continue
                L=[z for z in L if not z['citta'].startswith('XXX')] or L
                u=L[-1]; z=dt.date.fromisoformat(u['data']).weekday(); off=z-7 if z>=4 else z   # ven -3 sab -2 dom -1 lun 0 rispetto a lunedi
                lun=dt.date.fromisoformat(y); g=(lun+dt.timedelta(off)) if off in(-3,-2,-1,0) else None
                if not g or not roma(u['citta']): continue
                ore=collections.Counter(z['ora'] for z in L[-5:]); 
                out.append(dict(w=i,cat=c[0],rank=c[1],data=g.isoformat(),ora=(u['ora'] or '')[:5],casa=h,ospite=a,campo=u['campo'],ind=u['indirizzo'],citta=u['citta'],fonte=v['fonte'],stato='calendario',ore=dict((str(k)[:5],n) for k,n in ore.items())))
    return out
if __name__=='__main__':
    P=partite(); print(len(P),collections.Counter((p['w'],p['stato']) for p in P)); json.dump(P,open('partite.json','w'),ensure_ascii=False,indent=0)
    ind=collections.Counter((p['ind'],p['citta']) for p in P); print(len(ind)); 
    G=json.load(open('/home/claude/da-vicino-macchina/calcio/dati/geocache.json')); n=0
    for (i,c),k in ind.items(): n+= f'{i}, ROMA (RM)' in G
    print('già geocodificati',n); print(list(ind)[:12])
