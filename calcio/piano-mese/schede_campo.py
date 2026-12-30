import json,re,datetime as dt,os,collections,sys
sys.argv=['x']
from nomi_belli import B,C,I
from scegli import bello,campo,indirizzo,AC
S=json.load(open('scelte.json')) if os.path.exists('scelte.json') else {}; OUT='/home/claude/da-vicino-macchina/formati-nuovi/calcio-campo/schede'
QN=json.load(open('/home/claude/da-vicino-macchina/formati-nuovi/weekend/amici.json'))['quartieri']
G=['lunedì','martedì','mercoledì','giovedì','venerdì','sabato','domenica']; VEN=['2027-02-05','2027-02-12','2027-02-19','2027-02-26']; MESI={1:'gennaio',2:'febbraio',3:'marzo',4:'aprile',5:'maggio'}
AP=['stadio','buco']; ORD=['prati','ostia','monteverde','garbatella','centocelle','montesacro','primavalle','marconi','pietralata','cinecitta','torre-angela','aurelio','trieste-salario','cassia','torrino']
LOC={'ROMA':'','ROMA - TOR MARANCIA':'Tor Marancia'}
def loc(c):
    m=re.search(r'\((.*?)\)',c); c=m[1] if m else LOC.get(c,c); s=c.title().replace(' Di ',' di ').replace(' Del ',' del ').replace(' Lido','')
    return {'Valmelaina':'Val Melaina','Cinecitta':'Cinecittà','Eur Magliana':'Eur Magliana','Torbellamonaca':'Tor Bella Monaca','Casal Bernocchi-Acilia':'Casal Bernocchi','Ponte di Nona':'Ponte di Nona','Case Rosse':'Case Rosse','Eur':'Eur','Largo Preneste':'Prenestino'}.get(s,s)
def nome(n): 
    x=B.get(n); return x if x else (bello(n),None)
def via(p): v=indirizzo(p['ind']); return I.get(v,v)
def viadetta(v):
    v=re.sub(r'\s+snc$','',v); m=re.match(r"^(.*?)\s+(\d+)\s*(?:/?\s*[a-z]|/\d+)?$",v); return (m[1] if m else v)
def quando(d): x=dt.date.fromisoformat(d); return G[x.weekday()],x.day,MESI[x.month]
def elenco(ds):
    z=sorted({d for d in ds}); q=[quando(d) for d in z]; mesi=[x[2] for x in q]
    if len(q)==1: return f'{q[0][0]} {q[0][1]} {q[0][2]}'
    uno=len(set(mesi))==1; t=[f'{x[0]} {x[1]}'+('' if uno else ' '+x[2]) for x in q]; return ', '.join(t[:-1])+' e '+t[-1]+(' '+mesi[0] if uno else '')
R=[]
def famiglia(c):
    if c.startswith('Calcio a 5'): return 'di calcio a 5'
    return {'Eccellenza':'di Eccellenza','Promozione':'di Promozione','Prima categoria':'di Prima categoria','Seconda categoria':'di Seconda categoria','Terza categoria':'di Terza categoria'}.get(c)
def didascalia(S):
    q=S['quartiere']; P=S['partite']; n=len(P); rig=[]
    for p in P:
        g,k,m=quando(p['_']['data']); z=p['_']['zona']; rig.append(f"⚽ {g} {k} {m}, ore {p['ore'].replace(':00','')} · {p['_']['categoria']}\n{p['casa']} - {p['ospite']}\n{p['_']['campo']}, {p['via']}"+(f' ({z})' if z else ''))
    return f"Dove si gioca questo fine settimana {QN[q][1]}? "+('Una partita in casa, sotto casa tua.' if n==1 else f"{['','','Due','Tre'][n]} partite in casa, sotto casa tua.")+'\n\n'+'\n\n'.join(rig)+'\n\n'+('Ci vai?' if n==1 else 'A quale vai?')+" Scrivilo nei commenti.\n\nFonte: comunicati ufficiali del Comitato Regionale Lazio (LND). Orari e campi possono cambiare: controlla prima di andare.\nDisegni: Quartieri News."+('\n\n'+' '.join(S['tag']) if S.get('tag') else '')+f"\n\n#TuttiAlCampo #CalcioDilettanti #Roma #{QN[q][3].replace('.','')}"
if __name__=='__main__':
    # si scrivono solo le schede che mancano: quelle che ci sono già (altre settimane, partite ufficiali, voci fatte) non si toccano mai
    def scenetta(q,ven,i,w):   # una settimana l'una e una settimana l'altra: il contrario dell'ultima uscita della pagina
        u=sorted(f for f in os.listdir(OUT) if re.fullmatch(r'20\d\d-\d\d-\d\d-'+q+r'\.json',f) and f[:10]<ven)
        return AP[1-AP.index(json.load(open(f'{OUT}/{u[-1]}',encoding='utf8'))['apertura'])] if u else AP[(i+w)%2]
    for w,ven in enumerate(VEN):
        for i,q in enumerate(ORD):
            P=S[f'{q}|{w}']
            if not P or os.path.exists(f'{OUT}/{ven}-{q}.json'): continue
            fam={famiglia(p['cat']) for p in P}; part=[]; ig=[]
            for p in P:
                g,n,m=quando(p['data']); a,ad=nome(p['casa']); b,bd=nome(p['ospite']); v=via(p); vd=viadetta(v); vd=vd[0].upper()+vd[1:]
                z=dict(giorno=f'{g} {n}',ore=p['ora'],casa=a,ospite=b,via=re.sub(r' snc$','',v),via_detta=vd)
                if ad: z['casa_detta']=ad
                if bd: z['ospite_detto']=bd
                z['_']=dict(categoria=p['cat'],campo=C.get(p['campo']) or campo(p['campo']),zona=loc(p['citta']),stato=p['stato'],fonte=p['fonte'],data=p['data'])
                part.append(z); ig+=[x for x in(p.get('ig'),p.get('ig2')) if x]
            ig=[x if x.startswith('@') else '@'+x for x in dict.fromkeys(ig)][:20]
            sc=dict(nome=f'cm-{q}-{ven[5:]}',id=f'tutti-al-campo-{q}-{ven}',quartiere=q,esce=ven,apertura=scenetta(q,ven,i,w),voce=f'cm-{q}-{ven[5:]}',data=elenco([p['data'] for p in P]),**({'categoria':fam.pop()} if len(fam)==1 and None not in fam else {}),partite=part,tag=ig); sc['didascalia']=didascalia(sc)
            json.dump(sc,open(f'{OUT}/{ven}-{q}.json','w',encoding='utf8'),ensure_ascii=False,indent=1); R.append(sc)
    json.dump(R,open('schede.json','w'),ensure_ascii=False)
    print(len(R)); print(R[1]['didascalia']); print(json.dumps(R[16],ensure_ascii=False,indent=1)[:1500])
    print(sorted({p['_']['zona'] for s in R for p in s['partite']})); print(sorted({p['_']['campo'] for s in R for p in s['partite']})); print(sorted({(p['via'],p['via_detta']) for s in R for p in s['partite']}))
    print([ (s['id'],p['ore']) for s in R for p in s['partite'] if p['ore'][-2:] not in('00','15','30','45','10','05','20','35','40','50')])
    print(sorted({x for s in R for p in s['partite'] for x in(p['casa'],p['ospite'])}))
