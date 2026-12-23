import json,re,unicodedata,datetime as dt
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter as L
import scelti
R=json.load(open('eventi.json'))
NQ=dict(prati='Prati',ostia='Ostia',montesacro='Montesacro',monteverde='Monteverde',garbatella='Garbatella',centocelle='Centocelle',primavalle='Primavalle',aurelio='Aurelio',marconi='Marconi',pietralata='Pietralata',cinecitta='Cinecittà',torrino='Torrino',cassia='Cassia',centro='Centro (nessuna pagina)',altro='Altra zona'); NQ['torre-angela']='Torre Angela'; NQ['trieste-salario']='Trieste-Salario'; NQ['']='Da capire'; NQ['fuori Roma']='Fuori Roma'
pul=lambda s:re.sub(r'\s+',' ',re.sub(r'[\u200b-\u200f\ufe0f\ufffd]','',unicodedata.normalize('NFKC',s or ''))).strip()
W=[('2-3 gen','2027-01-02','2027-01-03'),('9-10 gen','2027-01-09','2027-01-10'),('16-17 gen','2027-01-16','2027-01-17')]
US={'2026-12-31':'gio 31/12','2027-01-07':'gio 7/1','2027-01-14':'gio 14/1'}
SC={}
for u,d in scelti.X.items():
    for q,l in d['q'].items():
        for e in l: SC.setdefault(e['_fonte'],[]).append(f"{NQ[q]} ({US[u]})"); 
def prezzo(e):
    a,b=e['p']; 
    if e['gratis'] and not a: return 'gratis'
    if not a: return ''
    f=lambda x:('%g'%x).replace('.',',')
    return f"{f(a)} €" if a==b else f"da {f(a)} a {f(b)} €"
wb=Workbook(); H=PatternFill('solid',fgColor='1B1464'); HF=Font(bold=True,color='FFFFFF'); W1=Alignment(vertical='top',wrap_text=True); T1=Alignment(vertical='top')
def foglio(ws,cols,rows,avvolgi=()):
    ws.append([c for c,_ in cols])
    for c in ws[1]: c.fill=H; c.font=HF; c.alignment=Alignment(vertical='center',wrap_text=True)
    for i,(c,w) in enumerate(cols,1): ws.column_dimensions[L(i)].width=w
    for r in rows:
        ws.append([v[0] if isinstance(v,tuple) else v for v in r]); n=ws.max_row
        for i,v in enumerate(r,1):
            c=ws.cell(n,i); c.alignment=W1 if cols[i-1][0] in avvolgi else T1
            if isinstance(v,tuple): c.hyperlink=v[1]; c.font=Font(color='1155CC',underline='single')
            if isinstance(v,dt.date): c.number_format='dd/mm'
            if isinstance(v,str) and v and v[0] in '=+-@': c.value="'"+v if False else ' '+v
    ws.freeze_panes='A2'; ws.auto_filter.ref=f"A1:{L(len(cols))}{ws.max_row}"
# --- 1. scelti
ws=wb.active; ws.title='Scelti per i reel'; rows=[]
for u,d in scelti.X.items():
    for q in scelti.ORD:
        for i,e in enumerate(d['q'][q],1):
            lu=e['luogo']; ti=e['titolo']; 
            if e.get('righe'): ti=e['titolo']+': '+' + '.join(r[2] for r in e['righe'])
            rows.append([US[u],NQ[q],i,ti,e['quando_didascalia'],lu,e['indirizzo'],e.get('prezzo') or '',e['_nota'],('apri',e['_fonte'])])
foglio(ws,[('Esce',10),('Quartiere',16),('N.',5),('Evento',38),('Quando',38),('Luogo',26),('Indirizzo',30),('Prezzo',26),('Da ricontrollare prima di pubblicare',46),('Fonte',8)],rows,('Evento','Quando','Prezzo','Da ricontrollare prima di pubblicare','Luogo','Indirizzo'))
AM=PatternFill('solid',fgColor='FFF2CC'); RS=PatternFill('solid',fgColor='F8D7DA')
for r in range(2,ws.max_row+1):
    c=ws.cell(r,9)
    if c.value: c.fill=RS if re.search('DI RISERVA|ORARI',c.value) else AM
print('scelti',len(rows))
# --- 2 e 3
def riga(e):
    d=dt.date.fromisoformat; wk=', '.join(n for n,a,b in W if e['dal']<=b and e['al']>=a) or ('1 gen' if e['dal']=='2027-01-01'==e['al'] else 'in settimana o dopo')
    ri='alta' if e['v']>=80 else 'media' if e['v']>=60 else 'bassa'; sc=[]
    for u in {e['u'],*[x[1] for x in e['fonti']]}: sc+=SC.get(u,[])
    ora=e['ora'] if re.fullmatch(r'\d{1,2}:\d\d',e['ora'] or '') else ''
    return [e['v'],ri,NQ.get(e['q'],e['q']),pul(e['t'])[:160],d(e['dal']),d(e['al']),ora,wk,e['cat'],pul(e['l'])[:80],pul(e['ind'])[:90],prezzo(e),e['int'] or None,', '.join(dict.fromkeys(sc)),', '.join(dict.fromkeys(f for f,_ in e['fonti'])),('apri',e['u'])]
C=[('Voto',7),('Rilevanza',11),('Quartiere',18),('Evento',52),('Dal',8),('Al',8),('Ora',8),('Weekend',20),('Categoria',12),('Luogo',30),('Indirizzo',34),('Prezzo letto in automatico',18),('Interessati su Facebook',13),('Nel reel di',26),('Trovato su',26),('Link',7)]
ok=sorted([e for e in R if not e['no']],key=lambda e:(-e['v'],e['dal'])); no=sorted([e for e in R if e['no']],key=lambda e:(e['no'],-e['v']))
w2=wb.create_sheet('Tutti gli eventi'); foglio(w2,C,[riga(e) for e in ok],('Evento','Nel reel di'))
col={'alta':'D5F0DC','media':'FFF2CC','bassa':'EEEEEE'}
for r in range(2,w2.max_row+1): c=w2.cell(r,2); c.fill=PatternFill('solid',fgColor=col[c.value])
w3=wb.create_sheet('Scartati'); foglio(w3,[('Motivo',14)]+C[2:12]+[C[-1]],[[e['no']]+(lambda r:r[2:12]+[r[-1]])(riga(e)) for e in no],('Evento',))
w4=wb.create_sheet('Come si legge')
for a,b in [('Da dove arrivano','Facebook (l’elenco di Riccardo, 468 pagine rilette una per una), Turismo Roma, Comune di Roma con Roma Capodarte, RomaToday, siti dei teatri. I doppioni sono uniti.'),('Voto da 0 a 100','Sale se l’evento è vicino al quartiere, dura poco, è gratis o costa poco, è per famiglie o è un mercatino, ha tanti interessati su Facebook, è su più fonti.'),('Rilevanza','alta: da 80 in su. media: da 60 a 79. bassa: sotto 60.'),('Quartiere','La pagina più vicina al luogo. «Centro» vuol dire che nessuna delle 15 pagine lo copre.'),('Prezzo','Letto in automatico dal testo: serve per scegliere, non per pubblicare.'),('Scelti per i reel','Qui i dati sono stati riletti a mano sulla fonte. Giallo: manca un dettaglio. Rosso: manca l’orario oppure l’evento è di riserva e va sostituito.')]: w4.append([a,b])
w4.column_dimensions['A'].width=24; w4.column_dimensions['B'].width=110
for r in w4.iter_rows():
    r[0].font=Font(bold=True); r[0].alignment=T1; r[1].alignment=W1
wb.save('/home/claude/calendari/eventi-roma-gennaio-2027.xlsx'); print('tutti',len(ok),'scartati',len(no)); print('nel reel',sum(1 for r in range(2,w2.max_row+1) if w2.cell(r,14).value))
json.dump([{k:(pul(str(e[k])) if k in('t','l','ind') else e[k]) for k in('v','q','zona','t','dal','al','ora','cat','l','ind','p','gratis','int','u','fonti')} for e in ok],open('/home/claude/da-vicino-macchina/formati-nuovi/weekend/eventi/2027-01.json','w'),ensure_ascii=False,indent=0)
