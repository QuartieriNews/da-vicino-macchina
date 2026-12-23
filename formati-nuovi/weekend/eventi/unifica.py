"""Un elenco unico degli eventi di Roma a gennaio 2027: Facebook (file di Riccardo), Comune di Roma, RomaToday, Turismo Roma (060608).
Unisce i doppioni, assegna quartiere e categoria, dà un voto di rilevanza da 0 a 100 per chi abita nel quartiere."""
import json,re,os,math,unicodedata,collections,datetime as dt
import sys; sys.path.insert(0,'we')
Z=[z for z in json.load(open('we/zone-geo.json')).values() if z['lat']]
Z=[z for z in Z if not(z['acc']=='monteverde' and z['zona']=='Gianicolense')]+[dict(acc=a,zona=n,lat=x,lon=y) for a,n,x,y in [
 ('garbatella','Ostiense',41.866,12.478),('garbatella','Appia Antica',41.852,12.516),('garbatella','Tor Marancia',41.855,12.497),('cinecitta','Appio Latino',41.876,12.515),('cinecitta','San Giovanni',41.884,12.510),('cinecitta','Morena',41.823,12.613),('cinecitta','Capannelle',41.823,12.563),('pietralata','San Lorenzo',41.898,12.517),('trieste-salario','Bologna',41.913,12.521),('trieste-salario','Parioli',41.924,12.489),('trieste-salario','Flaminio',41.928,12.470),
 ('prati','Borgo',41.903,12.460),('monteverde','Trastevere',41.887,12.469),('centocelle','La Rustica',41.905,12.606),('centocelle','Torrenova confine',41.875,12.590),('aurelio','Bravetta',41.872,12.420),('monteverde','Bravetta',41.870,12.428),('marconi','San Paolo riva',41.856,12.466),('torrino','Trigoria',41.765,12.470),('torrino','Vigna Murata',41.825,12.490),('cassia','Olgiata',42.030,12.370),('cassia','Isola Farnese',42.025,12.388),('primavalle','Belsito',41.923,12.445),('torre-angela','Castelverde',41.912,12.700)]]
CENTRO=[('Centro storico',41.899,12.475,1.0),('Monti e Termini',41.897,12.494,.9),('Testaccio',41.877,12.476,.75),('Esquilino',41.893,12.505,.7),('Celio e Colosseo',41.888,12.493,.8),('Villa Borghese',41.913,12.485,.6)]
def km(a,b,c,d): p=math.pi/180; return 6371*math.hypot((d-b)*p*math.cos((a+c)/2*p),(c-a)*p)
def dove(lat,lon):
    if not lat: return '','',None
    if not(41.62<lat<42.13 and 12.2<lon<12.87): return 'fuori Roma','',None
    b=min(Z,key=lambda z:km(lat,lon,z['lat'],z['lon'])); d=km(lat,lon,b['lat'],b['lon'])
    c=min(CENTRO,key=lambda z:km(lat,lon,z[1],z[2])/z[3]); dc=km(lat,lon,c[1],c[2])
    if dc<c[3] and dc<d+.25: return 'centro',c[0],round(dc,2)
    return (b['acc'],b['zona'],round(d,2)) if d<=2.2 else ('altro',b['zona'],round(d,2))
nm=lambda s:re.sub(r'[^a-z0-9 ]+',' ',unicodedata.normalize('NFKD',(s or '').lower()).encode('ascii','ignore').decode())
T=lambda s:{w for w in nm(s).split() if len(w)>3 and w not in('roma','rome','gennaio','teatro','concerto','mostra','visita','guidata','live','della','delle','degli','2027','2026','dicembre','domenica','sabato','with','ingresso','gratuito')}
CAT=[('esoterico',r'tarocch|astrolog|reiki|karma|akashic|vite precedenti|costellazion|sciaman|pranic|kybalion|luna nera|imbolc|sound healing|esoteric|radiestes|meditat|mindful|yoga|pnei|subconscio|mandala festival|streghe'),
 ('torneo',r'yu-gi|pokemon|pokèmon|magic -|lorcana|one piece|commander|pauper|burraco|riftbound|warhammer|mesbg|scacchi|badminton|beach|bvz|tcg'),
 ('corso',r'\bcorso\b|corsi\b|masterclass|workshop|seminario|\blab day\b|formazione|trainer|master\b|lezione|blsd|open day|allievo|insegnanti|milonga|tango|laboratorio di|per gli amanti della pasta'),
 ('bambini',r'bambin|famigli|pimpa|favole|burattin|marionett|0-6|teatro ragazzi|per ragazz|befana|circo\b|kids|cartoon|fiaba|clown'),
 ('mercatino',r'mercatin|mercato|baratto|vintage|market|fiera|swap|usato|artigian'),
 ('visita',r'visita guidat|visite guidat|passeggiat|trekking|tour\b|itinerari|apertura straordinaria|sotterrane|walk|traversata|ingresso straordinario|accesso gratuito|apertura'),
 ('mostra',r'mostra|exhibition|esposizion|vernissage|installazion|museo|galleria|fotografi'),
 ('musica',r'concerto|live|tribut|musica|band|jazz|blues|orchestra|coro|dj|rock|opera|quartet|trio|candlelight|swing'),
 ('teatro',r'teatro|spettacolo|commedia|musical|monologo|danza|balletto|cabaret|comic'),
 ('libri',r'libro|libri|presenta|lettura|poesia|scrittor|bibliotec|incontro|conferenza'),
 ('sport',r'corsa|maratona|gara|bici|pedalata|pattinaggio|sport|half marathon|moto'),('cibo',r'degustaz|cena|street food|vino|birra|pizza|aperitiv|pranzo|gusto')]
def categoria(e):
    t=nm(e['t']); x=nm(e['x'][:700]); c=e.get('tipo','')
    for k,p in CAT:
        if re.search(p,t): return k
    m={'musica':'musica','teatro':'teatro','mostre':'mostra','sport':'sport','danza':'teatro'}.get(c)
    if m: return m
    for k,p in CAT[3:]:
        if re.search(p,x): return k
    return 'altro'
def prezzo(x):
    s=x.lower(); s=re.sub(r'(?:gratis|gratuit[oaie])[^.\n]{0,40}(?:anni|under|bambini|minori|disabil|mic\b|possessori|accompagnat|prima domenica)|(?:under|fino a|minori|bambini|mic card)[^.\n]{0,40}(?:gratis|gratuit[oaie])|(?:parcheggio|prenotazione|degustazione|cancellazione)[^.\n]{0,12}gratuit[oaie]','',s); g=bool(re.search(r'ingresso (?:è |e |sar[aà] )?(?:libero|gratuito|free)|gratuit[oa]|entrata libera|free entry|gratis|ingresso up to you|offerta libera',s)); p=[float(a.replace(',','.')) for a in re.findall(r'(?:€|euro)\s?(\d{1,3}(?:[.,]\d{1,2})?)|',s) if a]+[float(a.replace(',','.')) for a in re.findall(r'(\d{1,3}(?:[.,]\d{1,2})?)\s?(?:€|euro)',s)]
    p=[a for a in p if 1<=a<=250]
    if p and re.search(r'prezzo: (?:biglietto )?(?:intero|\d)|costo|quota|contributo|biglietti?:? |a pagamento|auricolari',s): g=False
    return g,(min(p) if p else None),(max(p) if p else None)
def orario(x):
    return list(dict.fromkeys(re.findall(r'(?:ore|h\.?|alle|dalle)\s*(\d{1,2}(?:[:.,]\d{2})?)',x.lower())))[:4]
PULISCI=lambda t: re.sub(r'\s*Altre informazioni\s*',' ',re.sub(r'!\[[^\]]*\]\([^)]*\)[^¶]{0,60}?\d{1,2} \w+ 202\d \d\d:\d\d','',re.sub(r'\]\([^)]*\)',']',t) if False else t))
GEO=json.load(open('geo-eventi.json')) if os.path.exists('geo-eventi.json') else {}
VIA=re.compile(r"\b((?:Via|Viale|Piazza|Piazzale|Largo|Corso|Lungotevere|Vicolo|Circonvallazione|V\.le|P\.zza) (?:[A-Za-zÀ-ú'’.]+ ){0,5}?[A-Za-zÀ-ú'’]+(?:,? (?:n\.? ?)?\d{1,4}[a-zA-Z]?\b)?)")
LUOGHI=[(r'ara pacis',41.9061,12.4754),(r'villa torlonia|casina delle civette|casino nobile',41.9140,12.5115),(r'palazzo braschi|museo di roma\b',41.8976,12.4725),(r'musei capitolini',41.8930,12.4826),(r'galleria borghese',41.9142,12.4922),(r'palazzo bonaparte',41.8965,12.4815),(r'terme di diocleziano',41.9030,12.4975),(r'villa giulia|museo etrusco',41.9183,12.4777),(r'castel sant.angelo',41.9031,12.4663),(r'san pietro e grotte|san pietro in vaticano|musei vaticani',41.9022,12.4539),(r'terme di caracalla',41.8790,12.4924),(r'domus aurea|colosseo|ludus magnus|foro romano|palatino',41.8902,12.4940),(r'ostia antica',41.7555,12.2917),(r'quirinale',41.8997,12.4870),(r'bioparco',41.9180,12.4860),(r'san clemente',41.8893,12.4976),(r'palazzo colonna|palazzo barberini',41.9030,12.4900)]
def generico(e): return e['f']=='Facebook' and (not e['lat'] or not re.search(r'\d',e['ind'] or '') and (abs(e['lat']-41.8967)<.02 and abs(e['lon']-12.4822)<.02 or re.fullmatch(r'\W*(roma|rome)?\W*(rm|italia|italy|lazio)?\W*',(e['ind'] or '').lower() or ' ')) or 'Hatvanpuszta' in (e['ind'] or ''))
def via_nel_testo(e):
    for m in VIA.finditer((e['x'] or '')[:3000]):
        if re.search(r'\d',m.group(1)): return m.group(1).strip()
    return ''
def carica():
    E=[]
    f='fb/dettagli.json'
    if os.path.exists(f):
        for r in json.load(open(f)).values():
            E.append(dict(f='Facebook',t=r['titolo'],dal=r['dal'],al=r['al'],ora=r['ora'],l=r['luogo'] or r['dove'],ind=r['indirizzo'],lat=r['lat'],lon=r['lon'],x=r['desc'],u=r['url'],chi=r['chi'],int=r['interessati']+2*r['vanno'],ann=r.get('annullato')))
    for e in json.load(open('we/tr-dettagli.json')).values(): E.append(dict(f='Turismo Roma',t=e['titolo'],dal=e['dal'],al=e['al'],ora='',l=e['luogo'],ind='',lat=e.get('lat'),lon=e.get('lon'),x=e['testo'],u=e['url'],tipo=e['tipo'],int=0))
    for g in('we/rt-dettagli.json','we/rt-dettagli2.json'):
        if not os.path.exists(g): continue
        for e in json.load(open(g)).values():
            ds=[f'{y}-{m}-{a}' for a,m,y in re.findall(r'(\d\d)/(\d\d)/(\d{4})',e.get('quando') or '')]
            if ds: E.append(dict(f='RomaToday',t=e['titolo'],dal=ds[0],al=ds[-1],ora='',l=e['luogo'],ind=e['indirizzo'],lat=e.get('lat'),lon=e.get('lon'),x=f"{e['quando']} · Prezzo: {e['prezzo']} · {e['testo']}",u=e['url'],int=0))
    if os.path.exists('teatri.json'):
        for e in json.load(open('teatri.json')): E.append(dict(e,f='Sito del teatro',int=0))
    if os.path.exists('capodarte.json'):
        for e in json.load(open('capodarte.json')): E.append(dict(f='Roma Capodarte',t=e['t'],dal=e['dal'],al=e['al'],ora=e['ora'],l=e['l'],ind=e['ind'],lat=None,lon=None,x='Roma Capodarte 2027, ingresso libero salvo diversa indicazione. '+e['x'],u=e['u'],qf=e['q'],int=0,sempre=1))
    if os.path.exists('comune.json'):
        for e in json.load(open('comune.json')): E.append(dict(f='Comune di Roma',t=e['t'],dal=e['dal'],al=e['al'],ora='',l=e.get('l',''),ind=e.get('ind',''),lat=e.get('lat'),lon=e.get('lon'),x=e['x'],u='https://www.comune.roma.it'+e['u'],int=0))
    for e in E:
        e['x']=PULISCI(e['x'] or '')
        if e.get('sempre'): continue
        if e['f']=='Facebook' and re.search(r'bellezze di roma|roma caput tour|via della giuliana, 34',((e['l'] or '')+' '+(e['ind'] or '')).lower()) and not any(re.search(p,e['t'].lower()) for p,_,_ in LUOGHI): e['lat']=e['lon']=None; e['ricerca']='-'; e['agenzia']=1; continue
        if generico(e): e['lat']=e['lon']=None; e['ind']='' if 'Hatvan' in (e['ind'] or '') else e['ind']
        if e['f']=='Facebook':
            for p,a,b in LUOGHI:
                if re.search(p,e['t'].lower()): e['lat'],e['lon']=a,b; break
        if not e['lat']:
            v=(e['ind'] if re.search(r'\d',e['ind'] or '') else '') or via_nel_testo(e) or e['ind'] or e['l']; e['ricerca']=v; g=GEO.get(v)
            if g: e['lat'],e['lon']=g; e['ind']=e['ind'] or (v if re.match(r'(?i)via|p|v|largo|corso|lung|circ',v) else '')
    return [e for e in E if e['dal'] and e['al'] and e['al']>='2027-01-01' and e['dal']<='2027-01-31']
def unisci(E):
    out=[]; per=collections.defaultdict(list)
    for e in sorted(E,key=lambda e:-len(e['x'])):
        a=T(e['t']); ok=None
        for o in per[e['dal']]+per[e['al']]:
            b=o['_t']; c=len(a&b)/max(1,min(len(a),len(b)))
            vic=o['lat'] and e['lat'] and km(o['lat'],o['lon'],e['lat'],e['lon'])<.35
            if (c>=.75 and len(a&b)>=2) or (vic and c>=.5 and len(a&b)>=1 and o['dal']==e['dal'] and not(e['f']=='Facebook' and o['f']=='Facebook' and e['ora']!=o['ora'])): ok=o; break
        if ok:
            ok['fonti'].append((e['f'],e['u'])); ok['al']=max(ok['al'],e['al']) if e['dal']<=ok['al'] else ok['al']; ok['dal']=min(ok['dal'],e['dal']) if e['al']>=ok['dal'] else ok['dal']; ok['sempre']=ok.get('sempre') or e.get('sempre'); ok['int']=max(ok['int'],e['int']); ok['lat'],ok['lon']=(ok['lat'],ok['lon']) if ok['lat'] else (e['lat'],e['lon']); ok['ora']=ok['ora'] or e['ora']; ok['ind']=ok['ind'] or e['ind']; ok['x2']=ok.get('x2','')+' ¶ '+e['x'][:900]
        else:
            o=dict(e,_t=a,fonti=[(e['f'],e['u'])]); out.append(o); per[e['dal']].append(o); 
            if e['al']!=e['dal']: per[e['al']].append(o)
    return out
def voto(e):
    x=e['x']+' '+e.get('x2',''); s=40; q,z,d=dove(e['lat'],e['lon']); e.update(q=e.get('qf') or q,zona=z,km=d if not e.get('qf') else .7); c=categoria(e); e['cat']=c; g,p0,p1=prezzo(x); e['gratis']=g; e['p']=(p0,p1); gg=(dt.date.fromisoformat(e['al'])-dt.date.fromisoformat(e['dal'])).days; e['gg']=gg
    d=e['km']; s+=15 if d is not None and d<=.8 else 8 if d is not None and d<=1.6 else 0
    s+=15 if gg<=2 else 8 if gg<=21 else 0 if gg<=60 else -6
    s+=10 if g else 5 if p0 and p0<=10 else -8 if p0 and p0>=30 else 0
    s+={'bambini':10,'mercatino':10,'visita':3,'libri':3,'musica':4,'teatro':4,'mostra':2,'sport':4,'cibo':-4,'corso':-18,'torneo':-18,'esoterico':-25,'altro':0}[c]
    s+=min(15,round(5*math.log10(1+e['int']))); s+=8*(len({f for f,_ in e['fonti']})-1)
    if c=='visita' and re.search(r'a pagamento|quota|€|euro|contributo',x.lower()): s-=6
    if c=='visita' and e['f']=='Facebook' and p0: s-=6
    if c!='bambini' and re.search(r'auricolari|prenota qui: https://bellezze|visita guidata d.autore',x.lower()): s-=8
    if e.get('agenzia'): s-=15
    no=''
    if e.get('ann'): no='annullato'
    elif re.search(r'stagione (?:teatrale|danza|concertistica|musicale)|calendario serie a|champions league|lba 2026|eurocup|mobilit|programmazione del planetario|festivit. natalizie a roma|domeniche ecologiche|abbonament',nm(e['t'])): no='cartellone'
    elif q=='fuori Roma': no='fuori Roma'
    elif c in('corso','torneo','esoterico'): no=c
    elif re.search(r'acca larenzia|manifestazione pacifica|comizio|partito|campagna elettorale',nm(e['t'])): no='politico'
    elif re.search(r'lectio|messa\b|preghiera|jesus|regno|celebrazione liturg|resistenza e fede|testimoni di geova',nm(e['t'])): no='religioso'
    elif not e.get('sempre') and re.search(r'capodanno|cenone|veglione|san silvestro|31 dicembre',nm(e['t'])) and e['al']<='2027-01-02': no='Capodanno'
    e['no']=no; e['v']=max(0,min(100,s)); return e
def tutto(): return sorted([voto(e) for e in unisci(carica())],key=lambda e:-e['v'])
if __name__=='__main__':
    R=tutto(); print(len(R),collections.Counter(e['q'] for e in R)); print(collections.Counter(e['cat'] for e in R)); print(collections.Counter(e['no'] for e in R)); print(collections.Counter(len({f for f,_ in e['fonti']}) for e in R))
    for k in R: k.pop('_t')
    json.dump(R,open('eventi.json','w'),ensure_ascii=False,indent=0)
