"""ricerca.py : attrezzi della ricerca dei soggetti (METODO.md). Niente rete a parte due file pubblici del pacco.
  gia <account>                                    tutto quello che la pagina ha gia' raccontato o ha in lista
  prossimo <giri.json> <rubrica>                   il prossimo quartiere (giri.json = i documenti della collezione «giri2»)
  dove "<quartiere>"                               di quale pagina e' un quartiere e come lo dice la voce (regole in ../NOMI-E-ZONE.md)
  tabella                                          riscrive ../NOMI-E-ZONE.md con i dati di pagine.json
  unisci <account> <rubrica> <vecchio.json|-> <nuove.jsonl> <verifiche.jsonl|-> <uscita.json>"""
import csv,glob,json,os,re,sys,unicodedata,urllib.request
Q=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(Q); R=os.path.dirname(F)
PAG=json.load(open(f"{Q}/pagine.json",encoding="utf8")); ID=[p["id"] for p in PAG["pagine"]]
CAMPO={"perche":"perche","quizzone":"quizzone","scritto-qui":"scritto","chi-era":"chi_era","vip":"vip"}
OBBL={"perche":["domanda","risposta","dettaglio","sotto"],"quizzone":["domanda","a","b","c","giusta","spiegazione","raddoppio","raddoppio_risposta"],"scritto-qui":["libro","autore","anno","scena","luogo","cosa_strana","pagina"],"chi-era":["via","persona"],"vip":["persona","luogo"]}
TUTTE=[dict(p,si=True) for p in PAG["pagine"]]+[dict(p,si=False) for p in PAG["pagine_da_creare"]]+[dict(p,si=False,stato="senza pagina") for p in PAG["zone_senza_pagina"]]
def dove(n):
    """pagine e zone che hanno quel quartiere: prima il nome uguale, poi quelli che lo contengono"""
    k=slug(n); u=[(z,p) for p in TUTTE for z in p["zone"]+p.get("luoghi",[])+p.get("alias",[]) if slug(re.sub(r"\(.*?\)","",z))==k]
    return u or [(z,p) for p in TUTTE for z in p["zone"]+p.get("luoghi",[])+p.get("alias",[])+[p["nome"]] if len(k)>3 and (k in slug(z) or slug(z) in k and len(slug(z))>5)]
COMUNI=set("Ponte Monti Regola Pigna Colonna Trevi Celio Italia Sapienza Pretorio Verano Belvedere Statuario Fotografia Longoni Miani Ludovisi Prati Castelluccia Decima Pineto Igea".split())   # nomi di quartiere che sono anche parole o cognomi
def altrove(q,testo):
    """quartieri di ALTRE pagine nominati in un testo che della pagina q nomina al massimo il nome (un aiuto, non una sentenza)"""
    c=lambda n: re.search(r"(?<![\w])"+re.escape(n.replace("’","'"))+r"(?![\w])",testo.replace("’","'"))
    N=lambda p:[re.sub(r" \(.*?\)","",z) for z in p["zone"]+p.get("luoghi",[])+p.get("alias",[])]+[p["nome"]]
    if any(c(n) for p in TUTTE if p.get("id")==q for n in N(p) if n!=p["nome"]): return []
    return [(n,p["nome"],p.get("id") if p["si"] else None) for p in TUTTE if p.get("id")!=q for n in N(p) if len(n)>3 and n not in COMUNI and c(n)]
def slug(s): return re.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode()).strip("-")[:60]
def leggi(p):
    T=open(p,encoding="utf8").read().strip()
    if T.startswith("["): return json.loads(T)
    return [json.loads(l) for l in T.splitlines() if l.strip().startswith("{")]
def gia(q):
    """lista di (rubrica, titolo) senza doppioni"""
    V=[]
    try:
        for x in json.load(urllib.request.urlopen("https://raw.githubusercontent.com/QuartieriNews/da-vicino-macchina/uscite/uscite.json",timeout=60)):
            if x["account"]==q: V.append((x["rubrica"],re.sub(r"\s+"," ",x["didascalia"].split("\n")[0])[:150]+"  ["+x["id"]+"]"))
    except Exception as e: print("(pacco non letto:",e,")",file=sys.stderr)
    p=f"{F}/piano/{q}.csv"
    if os.path.exists(p): V+=[(r["rubrica"],r["titolo"]+"  ["+r["id"]+"]") for r in csv.DictReader(open(p,encoding="utf8"))]
    V+=[(r["rubrica"],r["storia"]+"  (in lista)") for r in csv.DictReader(open(f"{F}/produzione/storie.csv",encoding="utf8")) if r["quartiere"]==q]
    for f in glob.glob(f"{F}/produzione/prese/*.json"):
        r=json.load(open(f,encoding="utf8"))
        if r["quartiere"]==q and r["stato"]!="lasciata": V.append((r["rubrica"],r["titolo"]+"  ["+r["id"]+"]"))
    p=f"{R}/macchina/registro/registro.json"
    if os.path.exists(p): V+=[(v["rubrica"],(v.get("titolo") or k)+"  ["+k+"]") for k,v in json.load(open(p,encoding="utf8")).items() if v.get("account")==q and v.get("stato")!="cestino"]
    o=[]; visti=set()
    for r,t in V:
        k=re.findall(r"\[(.*?)\]$",t); k=k[0] if k else t
        if k not in visti: visti.add(k); o.append((r,t))
    return sorted(o)
def fascia(x):
    """il filtro dei temi (METODO.md, 1/1/2027): 0 = lo vedono o lo nominano tutti, 1 = in mezzo, 2 = quasi sconosciuto, va in fondo. Le schede vecchie senza Q hanno il voto in quotidiano.json"""
    global QT
    if QT is None:
        f=f"{Q}/quotidiano.json"; QT=json.load(open(f,encoding="utf8")) if os.path.exists(f) else {}
    try: v=float(x.get("Q") or QT.get(str(x.get("id") or "")) or QT.get("riga:"+str(x.get("n") or "")) or 6)
    except ValueError: v=6
    return 0 if v>=8 else 1 if v>=5 else 2
QT=None
VUOTE=set("viale piazza largo quartiere perche nella nelle della dello delle degli dalla dalle roma sotto sopra sono quale quali dove quando come cosa casa case strada strade nome anni anno ancora oggi tutti tutte solo dentro dietro davanti vicino hanno aveva erano stata stato state questa questo quel quella chiesa parco villa palazzo metro".split())
parole=lambda s:{w for w in re.findall(r"[a-z]{4,}",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())}-VUOTE
ZONE_P=set().union(*(parole(z) for p in TUTTE for z in p["zone"]+p.get("luoghi",[])+p.get("alias",[])+[p["nome"]]))
def usata(rub,x,G):
    """il racconto gia' uscito, preso o in lista che somiglia a questa scheda, oppure «». G = titoli di gia(). I nomi dei quartieri non contano: «Tor Bella Monaca» non e' un doppione"""
    if rub in("chi-era","vip","vip-del-quartiere"): k=parole((x.get("via") or "")+" "+re.sub(r"\(.*?\)","",x.get("persona") or "")); serve=max(1,min(2,len(k)))
    else: k=parole((x.get("titolo") or "")+" "+(x.get("libro") or ""))-ZONE_P; serve=1 if len(k)<2 else max(2,round(.4*len(k)))
    return next((t for t in G if k and len(k&parole(t))>=serve),"")
def prossimo(G,rub):
    c=CAMPO[rub]; D={d["id"]:d.get("data",d) for d in G}; O=PAG["ordine_primo_giro"][rub]; f=f"{Q}/magazzino.json"
    if os.path.exists(f):   # comanda il magazzino (magazzino.py): prima la pagina con meno storie libere; None = tutte piene, si chiude il giro
        import magazzino; v=[(k,n,q) for k,(n,q) in enumerate(magazzino.scoperte(rub)) if D.get(q,{}).get(c+"_stato")!="esaurito" and str(D.get(q,{}).get(c+"_data",""))!=magazzino.oggi()]
        return (min(v)[2],f"storie libere: {min(v)[1]}") if v else (None,"magazzino pieno: niente da cercare, chiudere il giro")
    for q in O:
        if D.get(q,{}).get(c+"_stato") not in("fatto","esaurito"): return q,"primo giro"
    v=[(D[q].get(c,0),D[q].get(c+"_data",""),q) for q in O if D.get(q,{}).get(c+"_stato")!="esaurito"]
    return (min(v)[2],"ripasso") if v else (None,"tutti esauriti")
if __name__=="__main__":
    a=sys.argv[1:]
    if a[0]=="gia":
        for r,t in gia(a[1]): print(f"{r} · {t}")
    elif a[0]=="dove":
        D=dove(a[1])
        for z,p in D: print(f"{z}: {p['nome']} (Municipio {p['municipio']}) · "+(f"SI PRODUCE per «{p['id']}» · inizio «{p['a_voce']}» oppure il quartiere preciso, «{p['vicino']}» · dopo «{p['dopo']}»" if p["si"] else "zona senza pagina: la storia non si produce" if p["stato"]=="senza pagina" else "pagina da creare: la storia non si produce ancora"))
        if not D: print("non e' nell'elenco: guardare sulla mappa in quale quartiere cade e riprovare con quel nome")
    elif a[0]=="tabella":
        import tabella_nomi; tabella_nomi.scrivi(PAG)
    elif a[0]=="prossimo": print(*prossimo(leggi(a[1]),a[2]))
    elif a[0]=="unisci":
        q,rub,vec,nuo,ver,out=a[1:7]; assert q in ID and rub in OBBL
        V=[] if vec=="-" else json.load(open(vec,encoding="utf8")); N=leggi(nuo); W={slug(x["titolo"]):x for x in (leggi(ver) if ver!="-" else [])}
        noti={x["id"] for x in V}; te={slug(x.get("titolo") or x.get("gancio","")) for x in V}; ok=[]; no=[]
        for x in N:
            t=x.get("titolo") or x.get("domanda") or x.get("persona") or ""; w=W.get(slug(t),{}); x.update(w.get("correzioni") or {}); x["verifica"]=w.get("verifica") or x.get("verifica") or "da rivedere: non verificata"
            e=[k for k in OBBL[rub] if not str(x.get(k,"")).strip()]+[k for k in("gancio","storia","legame") if not str(x.get(k,"")).strip()]; f=[y for y in x.get("fonti",[]) if str(y.get("url","")).startswith("http")]
            if e: no.append((t,"mancano "+", ".join(e))); continue
            if len(f)<2: no.append((t,"meno di due fonti")); continue
            if re.match(r"sbagliat|fals",x["verifica"],re.I): no.append((t,x["verifica"])); continue
            if rub=="quizzone" and (x["giusta"] not in "abc" or len(x["domanda"])>95): no.append((t,"risposta o domanda fuori misura")); continue
            for k,d in(("S",7),("L",7),("E",7)): x.setdefault(k,d)
            x["punteggio"]=round(.4*x["S"]+.35*x["L"]+.25*x["E"],2)
            if x["punteggio"]<7: no.append((t,f"punteggio {x['punteggio']}")); continue
            i=f"{q}--{rub}--{slug(t)}"
            if i in noti or slug(t) in te: no.append((t,"doppione")); continue
            noti.add(i); x.update(id=i,account=q,rubrica=rub,titolo=t); ok.append(x)
        ok.sort(key=lambda x:(not x["verifica"].startswith("confermato"),fascia(x),-x["punteggio"])); V+=ok
        for i,x in enumerate(V): x["rank"]=i+1
        json.dump(V,open(out,"w",encoding="utf8"),ensure_ascii=False,indent=1)
        print(f"{len(ok)} schede nuove ({sum(x['verifica'].startswith('confermato') for x in ok)} confermate), {len(V)} in tutto -> {out}"); [print("  fuori:",t,"·",m) for t,m in no]
