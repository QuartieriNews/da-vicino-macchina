"""Partite in casa dei 15 quartieri, 8-31 gennaio 2027, dai comunicati ufficiali del CR Lazio (comunicatilazio.it).
1) programmi gara già usciti (campo, giorno e ora sicuri); 2) calendari di stagione per i weekend dopo, con campo e ora abituali."""
import sys,re,glob,json,os,datetime as dt,collections
sys.path.insert(0,'/home/claude/da-vicino-macchina/calcio')
import lnd
from nomi import categoria,bello
import importlib.util,types
src=open('/home/claude/da-vicino-macchina/calcio/cu_programma.py').read()
ns={'__name__':'cu'}; exec(compile(src,'cu','exec'),ns); righe_programma=ns['righe_programma']; righe_variazioni=ns['righe_variazioni']
N=lambda x:re.sub(r'[^A-Z0-9]','',x.upper())
def sq(n): k,s=lnd.squadra(n); return N(lnd.pulisci(k)),s
# ---------------- programmi
P=[]
def sezione(L,i):
    # ultima intestazione di campionato sopra la riga
    for j in range(i,max(-1,i-200),-1):
        s=L[j].strip()
        m=re.match(r'^CAMPIONATO\s+(.*)$|^(COPPA .*|TORNEO .*|UNDER \d\d.*|ALLIEVI.*|GIOVANISSIMI.*|JUNIORES.*)$',s)
        if m and not re.search(r'\d\d/\d\d/\d\d',s): return s
    return ''
def programma(f):
    t=open(f).read(); L=t.split('\n'); sez=g=''
    for r in righe_programma(t): yield r
if __name__=='__main__':
    Q=[]
    for f in sorted(glob.glob('prog/*.txt')):
        n=0
        for r in programma(f): r['f']=os.path.basename(f)[:-4]; Q.append(r); n+=1
    json.dump(Q,open('programmi.json','w'),ensure_ascii=False)
    print(len(Q)); print(collections.Counter(r['sezione'] for r in Q).most_common(90))
    J=[r for r in Q if '2027-01-07'<=r['data']<='2027-01-12']; print(len(J),collections.Counter(r['data'] for r in J))
