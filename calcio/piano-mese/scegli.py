import json,re,sys,collections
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
P=json.load(open('partite.json')); D=collections.defaultdict(list); viste=set()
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
        L=sorted(D[(a,w)],key=lambda p:(not p['suo'] and p['rank']>7, p['rank'],p['data'],p['ora'])); S=[]; u=set()
        # prima le società del municipio, poi le altre che giocano qui
        for giro in(1,0):
            for p in L:
                if p['club'] in u or len(S)==3 or p['suo']!=bool(giro): continue
                S.append(p); u.add(p['club'])
        # se una società di fuori municipio ha una categoria da adulti e le nostre solo giovanili, si preferisce comunque la nostra
        S.sort(key=lambda p:(p['data'],p['ora'])); out[f'{a}|{w}']=S
if __name__=='__main__':
    json.dump(out,open('scelte.json','w'),ensure_ascii=False,indent=1)
    for k,S in out.items():
        print('##',k,'candidate',len(D[tuple([k.split('|')[0],int(k.split('|')[1])])]))
        for p in S: print('  ',p['data'][5:],p['ora'],p['cat'],'|',bello(p['casa']),'-',bello(p['ospite']),'|',campo(p['campo']),'·',indirizzo(p['ind']),p['citta'],'' if p['suo'] else '(fuori)',p.get('ore',''))
