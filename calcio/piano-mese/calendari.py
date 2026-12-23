import re,glob,json,os,datetime as dt,collections,sys
from calcio import N,sq
A=json.load(open('comunicati.json'))
pub={}
for x in A: pub[(x['department']['name'],x['sub_department']['name'].replace(' ','_'),x['number'])]=x['publication_date']
def quando(f):
    b=os.path.basename(f); m=re.match(r'(Regionali|Roma)-(Dilettanti|SGS|Calcio_a_5|Provinciali)-(\d+)',b); return pub[(m[1],m[2],int(m[3]))]
def d(s): g,m,a=map(int,s.split('/')); return dt.date(2000+a,m,g).isoformat()
CAL={}; FONTE={}
files=sorted(set(glob.glob('all/*.txt')+glob.glob('cu/*.txt')),key=quando)
for f in files:
    comp=gir=None; H=None; tmp=collections.defaultdict(list)
    for l in open(f):
        m=re.match(r'^\s*\*\s+(.+?)\s+GIRONE:\s+(.+?)\s+\*\s*$',l)
        if m: comp,gir=re.sub(r'\s+',' ',m[1]),re.sub(r'\s+',' ',m[2]); H=None; continue
        if re.search(r'E L E N C O|SOCIETA.\s+\| CAMPO',l): H=None
        if not comp or not l.lstrip()[:1] in ('I','|') or not l.strip(): continue
        if l.lstrip()[0]=='|': b=re.split(r'\|\s{2,9}\|',l.strip().strip('|'))
        else:
            b=re.split(r'(?<=[\s\d])I\s{2,7}I(?=[\s\-])',l.strip()); b=[re.sub(r'^I(?=\s)|(?<=\s)I$|(?<=\d)I$','',x) for x in b]
        if 'ANDATA:' in l:
            H=[]
            for x in b:
                a=re.search(r'ANDATA:\s*(\d+/\s*\d+/\d+)',x); r=re.search(r'RITORNO:\s*(\d+/\s*\d+/\d+)',x)
                H.append((d(a[1].replace(' ','')) if a else None, d(r[1].replace(' ','')) if r else None))
            continue
        if 'ORE..' in l or '-----' in l or H is None: continue
        for i,x in enumerate(b):
            if i>=len(H): continue
            p=re.split(r'\s+- ',x.strip(),maxsplit=1)
            if len(p)!=2: continue
            h,a=p[0].strip(),p[1].strip()
            if 'RIPOS' in h.upper() or 'RIPOS' in a.upper() or not h or not a: continue
            if H[i][0]: tmp[(comp,gir)].append((H[i][0],h,a))
            if H[i][1]: tmp[(comp,gir)].append((H[i][1],a,h))
    for k,v in tmp.items(): CAL[k]=v; FONTE[k]=os.path.basename(f)[:-4]
if __name__=='__main__':
    print(len(CAL)); c=collections.Counter(k[0] for k in CAL); print(c)
    for w in [('2027-01-08','2027-01-11'),('2027-01-15','2027-01-18'),('2027-01-22','2027-01-25'),('2027-01-29','2027-02-01')]:
        z=collections.Counter(k[0] for k,v in CAL.items() for x in v if w[0]<=x[0]<=w[1]); print(w,sum(z.values()),dict(z))
    json.dump({f'{k[0]}|{k[1]}':dict(fonte=FONTE[k],gare=v) for k,v in CAL.items()},open('calendari.json','w'),ensure_ascii=False)
    # verifica: programma ufficiale 9-10/1 contro calendario
    Q=json.load(open('programmi.json')); cal=set()
    for k,v in CAL.items():
        for D,h,a in v: cal.add((D,sq(h)[0][:14],sq(a)[0][:14]))
    ok=no=0; miss=collections.Counter(); ex=[]
    for r in Q:
        if not '2027-01-08'<=r['data']<='2027-01-11': continue
        g=(sq(r['home'])[0][:14],sq(r['away'])[0][:14])
        if any((D,)+g in cal for D in [f'2027-01-{x:02d}' for x in range(7,14)]): ok+=1
        else: no+=1; miss[r['sezione']]+=1; ex.append((r['sezione'][:40],r['girone'],r['home'],r['away']))
    print('ok',ok,'no',no,miss); print(ex[:15])
    print([ (r['f'],r['home'],r['data']) for r in Q if r['sezione']==''][:6])
