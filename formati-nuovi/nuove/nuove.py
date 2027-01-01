"""nuove.py : la macchina delle pagine nuove (PIANO.md). Un reel ogni 30 minuti, ogni volta un'altra pagina e un'altra rubrica.
  prossima P                                        i prossimi 3 reel da fare per le prossime pagine da aprire (piano/scorte.json: 10 reel ciascuna), dal primo, con la scheda della storia
  scheda <pagina> <id scheda>                       la scheda intera (storia, legame, fonti)
  prenota <pagina> <rubrica> <id reel> "<titolo>" <id scheda>     la blocca per questo turno (push su main); poi «../produzione/turno.py voce|fatto|lascia» come sempre
  scarta <pagina> <id scheda> "<motivo>"            la scheda non va (posto fuori zona, fatto non confermato): non si propone piu'
  ricerca                                           le 2 pagine da studiare adesso e che cosa manca a ognuna (le prenota per 2 ore)
  unisci <pagina> <rubrica> <nuove.jsonl> <verifiche.jsonl>       mette le schede verificate in schede/<pagina>.json (push su main)
  dove <lat> <lon>                                  in quale quartiere ufficiale cade un punto, e di quale pagina e'
  rifai <id reel> "<che cosa non va>"               il controllo del laboratorio lo boccia: torna in cima a «prossima» con le note
  stato                                             a che punto siamo: reel per pagina e rubrica, ultimo reel, voci, schede"""
import csv,datetime as dt,glob,json,os,re,sys,urllib.request
Q=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(Q); sys.path[:0]=[f"{F}/produzione",f"{F}/ricerca"]
import ricerca,turno
RUB=["perche","vip-del-quartiere","chi-era","il-quizzone","scritto-qui"]; CORTA={"perche":"perche","vip-del-quartiere":"vip","chi-era":"chi-era","il-quizzone":"quizzone","scritto-qui":"scritto-qui"}; LUNGA={v:k for k,v in CORTA.items()}
PESO={"perche":1.12,"vip-del-quartiere":1.0,"chi-era":1.0,"il-quizzone":1.05,"scritto-qui":.95}; MINIME={"perche":2,"quizzone":2,"scritto-qui":1}
FINE=dt.datetime(2026,12,29,17,0,tzinfo=dt.timezone(dt.timedelta(hours=1)))
PAG=[p for p in ricerca.PAG["pagine"] if p.get("campagna")=="nuove"]; ID=[p["id"] for p in PAG]; NOME={p["id"]:p["nome"] for p in PAG}
def schede(q):
    f=f"{Q}/schede/{q}.json"; return json.load(open(f,encoding="utf8")) if os.path.exists(f) else []
def scrivi(q,S): json.dump(S,open(f"{Q}/schede/{q}.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
def spingi(files,msg):
    turno.git("add",*files); turno.git("-c","user.name=Pagine nuove","-c","user.email=noreply@anthropic.com","commit","-q","-m",msg)
    for _ in range(6):
        if turno.git("push","-q","origin","HEAD:main").returncode==0: return True
        if turno.git("pull","-q","--rebase","origin","main").returncode: turno.git("rebase","--abort"); return False
    return False
def aggiorna(): turno.git("pull","-q","--rebase","origin","main")
def mie(): return sorted([r for r in turno.prese() if r.get("campagna")=="nuove" and turno.viva(r)],key=lambda r:r["quando"])
def usate(): return {r.get("scheda") for r in turno.prese() if r.get("campagna")=="nuove" and (turno.viva(r) or r["stato"] in("lasciata","rifare"))}
def buone(q,rub,U): return sorted([x for x in schede(q) if x["rubrica"]==CORTA[rub] and str(x.get("verifica","")).startswith("confermato") and not x.get("scartata") and x["id"] not in U],key=lambda x:(ricerca.fascia(x),-x.get("punteggio",0)))
def gruppo(g):
    """le pagine del turno A (posti dispari di coda.csv) o B (posti pari)"""
    C=[c["pagina"] for c in csv.DictReader(open(f"{Q}/coda.csv",encoding="utf8"))]
    if g=="P": return [q for q in turno.SCORTE["prossime"] if sum(r["quartiere"]==q for r in mie())<turno.SCORTE["da_aprire"]]   # le prossime pagine da aprire, finche' non hanno la loro scorta (piano/scorte.json, 29/12)
    return C if g not in("A","B") else C[0::2] if g=="A" else C[1::2]
def scelte(n=3,g=""):
    ID=gruppo(g); M=[r for r in mie() if r["quartiere"] in ID]; U=usate(); fatte={q:[r["rubrica"] for r in M if r["quartiere"]==q] for q in ID}; ult=[r["rubrica"] for r in M][-1:]; O=[]
    coda=[c for c in csv.DictReader(open(f"{Q}/coda.csv",encoding="utf8")) if c["pagina"] in ID]; pos={c["pagina"]:i for i,c in enumerate(coda)}; giro=min(len(v) for v in fatte.values())
    if giro==0:
        for c in coda:
            if fatte[c["pagina"]]: continue
            B=buone(c["pagina"],c["rubrica"],U); s=next((x for x in B if x["id"]==c["scheda"]),B[0] if B else None)
            if s: O.append((c["rubrica"] in ult,pos[c["pagina"]],c["pagina"],c["rubrica"],s,c["nota"]))
        for c in coda:   # la scheda prevista non c'e' ancora: la pagina non resta indietro, si prende la migliore di un'altra rubrica (dopo le altre)
            if fatte[c["pagina"]] or any(o[2]==c["pagina"] for o in O): continue
            A=sorted([(-(x.get("punteggio",0)*PESO[r]),r,x) for r in RUB for x in buone(c["pagina"],r,U)[:1] if r not in ult],key=lambda z:z[:2])
            if A: O.append((True,pos[c["pagina"]]+100,c["pagina"],A[0][1],A[0][2],"la rubrica prevista era "+c["rubrica"]+": scheda non ancora pronta"))
        O.sort(key=lambda o:o[:2])
    if len(O)<n:
        for q in sorted(ID,key=lambda q:(len(fatte[q]),pos.get(q,99))):
            if any(o[2]==q for o in O): continue
            A=[(-(x.get("punteggio",0)*PESO[r]),r,x) for r in RUB for x in buone(q,r,U)[:1] if r not in fatte[q] and r not in ult] or [(-(x.get("punteggio",0)*PESO[r]),r,x) for r in RUB for x in buone(q,r,U)[:1] if r not in ult and fatte[q].count(r)<2]
            if A: a=min(A,key=lambda z:z[:2]); O.append((False,0,q,a[1],a[2],""))
            if len(O)>=n+4: break
    return O[:n],giro+1
def riassunto(q,r,s,nota): return f"{NOME[q]} (`{q}`) · {turno.NOMI[r]} (`{r}`) · scheda {s['id']} · punti {s.get('punteggio')}\n   gancio: {s.get('gancio','')}\n   posto: {(s.get('luogo') or s.get('via') or '')} | {s.get('legame','')[:220]}\n   controllo: {s.get('verifica','')}"+(f"\n   nota: {nota}" if nota else "")
def quartiere(lat,lon):
    f="/tmp/quartieri-2026.geojson"
    if not os.path.exists(f): urllib.request.urlretrieve("https://raw.githubusercontent.com/urbe-hub/quartieri-roma-2026/main/data/quartieri-2026.simplified.geojson",f)
    def dentro(P):
        k=False
        for (x1,y1),(x2,y2) in zip(P,P[1:]+P[:1]):
            if (y1>lat)!=(y2>lat) and lon<(x2-x1)*(lat-y1)/(y2-y1)+x1: k=not k
        return k
    for a in json.load(open(f))["features"]:
        g=a["geometry"]; G=[g["coordinates"]] if g["type"]=="Polygon" else g["coordinates"]
        for p in G:
            if dentro([c[:2] for c in p[0]]) and not any(dentro([c[:2] for c in b]) for b in p[1:]): return a["properties"]["denominazione"],a["properties"]["municipio"]
    return None,None
if __name__=="__main__":
    a=sys.argv[1:] or ["stato"]
    if a[0]=="prossima":
        aggiorna()
        if (a+[""])[1]!="P": sys.exit("La campagna e' chiusa (29/12, 17:00). Adesso si usa «prossima P»: solo le prossime pagine da aprire (piano/scorte.json).")
        if not gruppo("P"): sys.exit(f"NIENTE DA FARE: le prossime pagine da aprire hanno gia' {turno.SCORTE['da_aprire']} reel ciascuna.")
        O,g=scelte(3,(a+[""])[1]); print(f"giro {g} · voci di oggi {turno.voci_oggi('nuove')} su {turno.TETTO_NUOVE}\n")
        for x in [x for x in turno.prese() if x["stato"]=="rifare" and x["quartiere"] in gruppo((a+[""])[1])]: print(f"PRIMA DI TUTTO, DA RIFARE (bocciato dal laboratorio): {x['id']} · {NOME[x['quartiere']]} · {turno.NOMI[x['rubrica']]} · scheda {x['scheda']}\n   che cosa non va: {x['motivo']}\n   scena di prima: ../reel/ (cartella con questo titolo); la voce e' nel magazzino: se il testo va bene non si registra di nuovo. Prenotare con lo stesso id e la stessa scheda.\n")
        for i,o in enumerate(O): print(f"{i+1}. "+riassunto(*o[2:])+"\n")
        if not O: print("NIENTE SCHEDE LIBERE: fare la ricerca (sezione 2 di PIANO.md) per una pagina sola e una rubrica, poi il reel")
    elif a[0]=="scheda": print(json.dumps(next(x for x in schede(a[1]) if x["id"]==a[2]),ensure_ascii=False,indent=1))
    elif a[0]=="prenota":
        q,k,i,t,s=a[1:6]; assert q in ID and k in RUB and re.fullmatch(r"[a-z0-9-]+",i); turno.git("fetch","-q","origin","main"); turno.git("reset","-q","--hard","origin/main")
        vecchia=next((r for r in turno.prese() if r["id"]==i and r["stato"]=="rifare"),None)
        if not vecchia and (s in usate() or any(r["id"]==i and turno.viva(r) for r in turno.prese())): sys.exit("GIA' PRESA: prendere la seconda di «prossima»")
        r=dict(id=i,quartiere=q,rubrica=k,titolo=t,riga="",scheda=s,campagna="nuove",stato="presa",quando=turno.ora().isoformat(timespec="seconds"),voci=(vecchia or {}).get("voci",[]),rifatto=(vecchia or {}).get("rifatto",0)+bool(vecchia))
        print("PRENOTATA",i) if turno.salva(r,f"pagine nuove: prende {i}") else sys.exit("GIA' PRESA mentre prenotavi: rifare «prossima»")
    elif a[0]=="rifai":
        aggiorna(); r=next(x for x in turno.prese() if x["id"]==a[1] and x.get("campagna")=="nuove"); r["stato"]="rifare"; r["motivo"]=a[2]; print("torna in cima all'elenco" if turno.salva(r,f"pagine nuove: da rifare {a[1]}") else "push non riuscito")
    elif a[0]=="scarta":
        aggiorna(); S=schede(a[1]); x=next(x for x in S if x["id"]==a[2]); x["scartata"]=a[3]; scrivi(a[1],S); print("scartata" if spingi([f"{Q}/schede/{a[1]}.json"],f"pagine nuove: scarta {a[2]}") else "push non riuscito")
    elif a[0]=="ricerca":
        aggiorna(); ora=turno.ora(); C={}
        for f in glob.glob(f"{Q}/ricerche/*.json"): C[os.path.basename(f)[:-5]]=json.load(open(f))
        coda=[c["pagina"] for c in csv.DictReader(open(f"{Q}/coda.csv",encoding="utf8"))]; attese=[c["pagina"] for c in csv.DictReader(open(f"{Q}/coda.csv",encoding="utf8")) if not c["scheda"]]; V=[]
        for q in ID:
            n={r:len(buone(q,LUNGA[r],usate())) for r in CORTA.values()}; m={r:k-n[r] for r,k in MINIME.items() if n[r]<k}; c=C.get(q)
            if c and (ora-dt.datetime.fromisoformat(c["quando"])).total_seconds()<7200: continue
            V.append(((c or {}).get("giri",0),-(q in attese),-sum(m.values()),coda.index(q) if q in coda else 99,q,n,m))
        V.sort(key=lambda v:v[:5]); P=[]
        for g,_,_,_,q,n,m in V[:2]:
            f=f"{Q}/ricerche/{q}.json"; json.dump(dict(quando=ora.isoformat(timespec="seconds"),giri=g+1),open(f,"w")); P.append(f); print(f"{NOME[q]} (`{q}`) · giro {g+1} · schede libere {n} · da trovare almeno: "+(", ".join(f"{k} {v}" for k,v in m.items()) or "una in piu' per rubrica, piu' forte di quelle che ci sono")+f"\n   quartieri: {', '.join(next(p for p in PAG if p['id']==q)['zone'])}")
        print("prenotate" if P and spingi(P,"pagine nuove: ricerca "+", ".join(v[4] for v in V[:2])) else "push non riuscito")
    elif a[0]=="unisci":
        q,rub,nuo,ver=a[1:5]; assert q in ID and rub in ricerca.OBBL; aggiorna(); S=schede(q); te={ricerca.slug(x.get("titolo") or x.get("persona") or x.get("gancio","")) for x in S}; W={ricerca.slug(x["titolo"]):x for x in ricerca.leggi(ver)}; ok=[]; no=[]
        for x in ricerca.leggi(nuo):
            t=x.get("titolo") or x.get("domanda") or x.get("persona") or ""; w=W.get(ricerca.slug(t),{}); x.update(w.get("correzioni") or {}); x["rubrica"]=rub; x["verifica"]=w.get("verifica") or "da rivedere: non verificata"
            e=[k for k in ricerca.OBBL[rub]+["gancio","storia","legame"] if not str(x.get(k,"")).strip()]; f=[y for y in x.get("fonti",[]) if str(y.get("url","")).startswith("http")]; x["punteggio"]=round(.4*float(x.get("S",0))+.35*float(x.get("L",0))+.25*float(x.get("E",0)),2)
            if e: no.append((t,"mancano "+", ".join(e)))
            elif len(f)<2: no.append((t,"meno di due fonti"))
            elif not x["verifica"].startswith("confermato"): no.append((t,x["verifica"]))
            elif x["punteggio"]<7: no.append((t,f"punti {x['punteggio']}: sotto 7"))
            elif ricerca.slug(t) in te: no.append((t,"doppione"))
            else: x.update(id=f"{q}--{rub}--{ricerca.slug(t)[:50]}",account=q); te.add(ricerca.slug(t)); ok.append(x)
        scrivi(q,S+ok); print("entrate",len(ok),[x["id"] for x in ok],"\nfuori",no,"\n","SALVATE" if ok and spingi([f"{Q}/schede/{q}.json"],f"pagine nuove: {len(ok)} schede {rub} per {NOME[q]}") else "niente da salvare o push non riuscito")
    elif a[0]=="dove":
        z,m=quartiere(float(a[1]),float(a[2])); print(z,"· Municipio",m); [print("  ",x,"→",p["nome"],p.get("id","(senza pagina)")) for x,p in (ricerca.dove(z.title()) if z else [])]
    elif a[0]=="stato":
        aggiorna(); T=[r for r in turno.prese() if r.get("campagna")=="nuove"]; T.sort(key=lambda r:r["quando"]); H=lambda s:(dt.datetime.fromisoformat(s)+dt.timedelta(hours=1)).strftime("%d/%m %H:%M")
        for q in ID: L=[r for r in T if r["quartiere"]==q]; n={r:len(buone(q,LUNGA[r],usate())) for r in CORTA.values()}; print(f"{NOME[q]:26} fatti {sum(r['stato']=='fatto' for r in L)} "+", ".join(turno.NOMI[r['rubrica']] for r in L if r['stato']=='fatto')+f"  | schede {n}")
        F_=[r for r in T if r["stato"]=="fatto"]; print(f"\nreel finiti {len(F_)}, in lavoro {sum(r['stato']=='presa' and turno.viva(r) for r in T)}, lasciati {[(r['id'],r.get('motivo')) for r in T if r['stato']=='lasciata']}"); print("ultimo finito:",H(max(r["chiusa"] for r in F_)) if F_ else "nessuno","· adesso",H(turno.ora().isoformat()),"· voci di oggi",turno.voci_oggi("nuove"),"su",turno.TETTO_NUOVE)
    else: print(__doc__)
