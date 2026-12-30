import json,re,sys,collections,os
sys.path.insert(0,'/home/claude/da-vicino-macchina/calcio')
import lnd
from calcio import sq,N
from nomi import bello as _b
src=open('/home/claude/da-vicino-macchina/calcio/quartieri_dati.py').read()
i=src.index("NOMI2 = {"); j=src.index("def bello(n)"); ns={}; exec(src[i:j],ns); NOMI2=ns['NOMI2']
i=src.index("PICC = {"); j=src.index("GIORNI = ["); ns={'re':re}; exec(src[i:j],ns); campo,indirizzo=ns['campo'],ns['indirizzo']
AC={'I':'prati','II':'trieste-salario','III':'montesacro','IV':'pietralata','V':'centocelle','VI':'torre-angela','VII':'cinecitta','VIII':'garbatella','IX':'torrino','X':'ostia','XI':'marconi','XII':'monteverde','XIII':'aurelio','XIV':'primavalle','XV':'cassia'}
MAN={'VIA TENUTA DI TORRENOVA 90':'VI','VIA EVODIA 36':'VIII','VIA PORTUENSE 974':'XI','VIA GIULIO VINCENZO BONA 103':'IV'}
SQ={N(r['Società'])[:14]:r for r in json.load(open('/home/claude/da-vicino-macchina/calcio/dati/societa-quartieri.json'))}
def bello(n): b=_b(n); return NOMI2.get(b,b)
# zone delle pagine (Riccardo, 28/12: NOMI-E-ZONE.md vale anche per le partite): i campi nella zona di un'altra pagina vengono per ultimi
sys.path.insert(0,'/home/claude/da-vicino-macchina/formati-nuovi/ricerca')
import ricerca
LZ={'VALMELAINA':'Val Melaina','TORBELLAMONACA':'Tor Bella Monaca','CASAL BERNOCCHI-ACILIA':'Casal Bernocchi','CASTELVERDE-LUNGHEZZA':'Lunghezza','PONTE MARCONI':'Marconi','LARGO PRENESTE':'Prenestino','OSTIA LIDO':'Ostia','ACQUACETOSA':'Acqua Acetosa'}
def zona(q,citta):
    m=re.search(r'\((.*?)\)',citta); c=m[1] if m else '' if citta=='ROMA' else citta; n=LZ.get(c,c.title())
    if not n: return 1
    p=[x[1].get('id') for x in ricerca.dove(n)]
    return 0 if q in p else 2 if p else 1
P=json.load(open('partite.json')) if os.path.exists('partite.json') else []; D=collections.defaultdict(list); viste=set()
for p in P:
    m=MAN.get(p['ind']) or lnd.mun(p['ind']+', ROMA (RM)')
    if m not in AC or not p['ora']: continue
    k=sq(p['casa'])[0]; r=SQ.get(k[:14]); p['mun']=m; p['club']=k; p['suo']=bool(r and r['Municipio']==m) or k.startswith('ATLETICO TORRENOVA'); p['ig']=(r or {}).get('Instagram',''); p['ig2']=(SQ.get(sq(p['ospite'])[0][:14]) or {}).get('Instagram','')
    g=(p['w'],p['cat'],k,sq(p['casa'])[1],p['ospite'])
    if g in viste: continue
    viste.add(g); D[(AC[m],p['w'])].append(p)
out={}
for a in AC.values():
    for w in range(4):
        L=sorted(D[(a,w)],key=lambda p:(zona(a,p['citta'])==2,not p['suo'] and p['rank']>7, p['rank'],zona(a,p['citta']),p['data'],p['ora'])); S=[]; u=set()
        # prima le società del municipio, poi le altre che giocano qui
        for giro in(1,0):
            for p in L:
                if p['club'][:14] in u or len(S)==3 or p['suo']!=bool(giro): continue
                S.append(p); u.add(p['club'][:14])
        # se una società di fuori municipio ha una categoria da adulti e le nostre solo giovanili, si preferisce comunque la nostra
        S.sort(key=lambda p:(p['data'],p['ora'])); out[f'{a}|{w}']=S
if __name__=='__main__':
    json.dump(out,open('scelte.json','w'),ensure_ascii=False,indent=1)
    for k,S in out.items():
        print('##',k,'candidate',len(D[tuple([k.split('|')[0],int(k.split('|')[1])])]))
        for p in S: print('  ',p['data'][5:],p['ora'],p['cat'],'|',bello(p['casa']),'-',bello(p['ospite']),'|',campo(p['campo']),'·',indirizzo(p['ind']),p['citta'],'' if p['suo'] else '(fuori)',p.get('ore',''))
