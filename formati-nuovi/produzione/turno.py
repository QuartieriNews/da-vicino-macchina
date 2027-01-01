"""turno.py : attrezzi del turno di produzione (ISTRUZIONI.md). Una storia presa da un turno non la prende un altro.
  scegli [giri.json giri2.json]                             i buchi, dal piu' urgente, con la prima storia pronta di ognuno
  scheda <schede.json> <quartiere> <rubrica>       le prime 3 schede della ricerca non ancora usate
  prenota <quartiere> <rubrica> <id> "<titolo>" [n della riga di storie.csv]     la blocca per questo turno (push su main)
  voce <id> <token> [eleven]                       registra UNA richiesta di voce (con «eleven»: i crediti ElevenLabs, fuori dal conto di Gemini)
  fatto <id> | lascia <id> "<motivo>"              chiude la prenotazione
  settimane                                        quanti reel e quanti Perché…? ha ogni pagina nelle prossime 4 settimane (servono 10 e 3)
  oggi                                             riepilogo delle ultime 24 ore
  spese                                            una riga al giorno per claude/spese-turni.md"""
import csv,datetime as dt,glob,json,os,re,subprocess,sys,unicodedata,urllib.request
P=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(P); R=os.path.dirname(F); sys.path.insert(0,f"{F}/ricerca")
import ricerca
TETTO_NUOVE=65  # richieste di voce al giorno del turno delle pagine nuove (nuove/PIANO.md, 28-29/12)
TETTO=70        # (era 40; dal 29/12 sera i Perché…? hanno la precedenza e le pagine nuove non registrano piu')
# richieste di voce al giorno per tutti i turni (la chiave ne ha 100, divise con le altre chat)
def scorte():
    """i numeri di piano/scorte.json; durante una «spinta» (da-a, ora di Roma) valgono quelli della spinta. QN_ORA=AAAA-MM-GGTHH:MM per provare"""
    S=json.load(open(os.path.join(F,'piano','scorte.json'),encoding='utf8')); t=os.environ.get("QN_ORA") or dt.datetime.now(dt.timezone(dt.timedelta(hours=1))).strftime("%Y-%m-%dT%H:%M")
    for s in S.get("spinte",[]):
        if s["da"]<=t<s["a"]: S.update({k:s[k] for k in("live","da_aprire","prossime") if k in s}); S["spinta"]=s["a"]
    return S
SCORTE=scorte(); META=SCORTE['live']   # quanti reel tenere per ogni pagina che esce, programmati + pronti (Riccardo, 29/12: 10 + 10; prima erano 36 in 28 giorni)
SCADE=3         # ore: una prenotazione piu' vecchia e mai chiusa torna libera
PESO={"perche":1.6,"il-quizzone":1.2,"chi-era":1.2,"vip-del-quartiere":1.0,"scritto-qui":.7,"una-e-falsa":.5}
SCHEDE={"perche":"perche","il-quizzone":"quizzone","scritto-qui":"scritto-qui","chi-era":"chi-era","vip-del-quartiere":"vip"}
NOMI={"chi-era":"Chi era?","vip-del-quartiere":"I VIP del quartiere","perche":"Perché…?","il-quizzone":"Il Quizzone","scritto-qui":"Scritto qui","una-e-falsa":"Una è falsa","il-weekend":"Il weekend","tutti-al-campo":"Tutti al campo"}
RUB={v:k for k,v in NOMI.items()}; ora=lambda: dt.datetime.now(dt.timezone.utc)
def git(*a,ok=False): return subprocess.run(["git","-C",R,*a],capture_output=True,text=True,check=ok)
def raw(f): return json.load(urllib.request.urlopen("https://raw.githubusercontent.com/QuartieriNews/da-vicino-macchina/uscite/"+f,timeout=60))
def prese(): return [json.load(open(f,encoding="utf8")) for f in glob.glob(f"{P}/prese/*.json")]
def eta(r): return (ora()-dt.datetime.fromisoformat(r["quando"])).total_seconds()/3600
def viva(r): return r["stato"]=="fatto" or r["stato"]=="presa" and eta(r)<SCADE
def salva(r,msg):
    f=f"{P}/prese/{r['id']}.json"; json.dump(r,open(f,"w",encoding="utf8"),ensure_ascii=False,indent=1); git("add",f); git("-c","user.name=Turno produzione","-c","user.email=noreply@anthropic.com","commit","-q","-m",msg)
    for _ in range(5):
        p=git("push","-q","origin","HEAD:main")
        if p.returncode==0: return True
        q=git("pull","-q","--rebase","origin","main")
        if q.returncode: git("rebase","--abort"); git("fetch","-q","origin","main"); git("reset","-q","--hard","origin/main"); return False
    sys.exit("push non riuscito: "+p.stderr[-300:])
def consegne(q):
    git("fetch","-q","--depth","1","origin",f"+refs/heads/nuovo-{q}:refs/remotes/origin/nuovo-{q}"); o=[]
    for f in git("ls-tree","--name-only",f"origin/nuovo-{q}").stdout.split("\n"):
        if f.endswith(".json"):
            try: o.append(json.loads(git("show",f"origin/nuovo-{q}:{f}").stdout))
            except Exception: pass
    return o
SETT=SCORTE.get("settimana",{}); PERCHE=SETT.get("perche",3)
def finestre(oggi,n=3):
    """le prossime n settimane (da venerdi' a giovedi', dall'1/1/2027) con quanti Perché…? servono: 2 nella prima, 3 nelle altre (tassativi, Riccardo 29/12). Quella in corso conta se mancano almeno 3 giorni"""
    d=dt.date.fromisoformat(SETT.get("dal","2027-01-01")); O=[]; i=0
    while len(O)<n:
        a=d+dt.timedelta(7*i); z=a+dt.timedelta(6)
        if z>=oggi+dt.timedelta(3): O.append((a,z,SETT.get("perche_prima",2) if i==0 else PERCHE))
        i+=1
    return O
def perche_mancanti(oggi,mie,attesa,mp):
    """quanti Perché…? mancano nelle prossime 3 settimane: contano quelli in calendario, consegnati e in lavoro"""
    manca=sum(max(0,k-sum(1 for u in mie if u["rubrica"]=="Perché…?" and a.isoformat()<=u["data"]<=z.isoformat())) for a,z,k in finestre(oggi))
    return max(0,manca-sum(1 for c in attesa if c.get("rubrica")=="perche")-sum(1 for r in mp if r["rubrica"]=="perche"))
def urgenza(oggi,mie,attesa,mp):
    """1 se manca gia' nella prima settimana, 2 nella seconda, 3 nella terza, 9 se non manca"""
    c=sum(1 for c in attesa if c.get("rubrica")=="perche")+sum(1 for r in mp if r["rubrica"]=="perche")
    for i,(a,z,k) in enumerate(finestre(oggi),1):
        c-=max(0,k-sum(1 for u in mie if u["rubrica"]=="Perché…?" and a.isoformat()<=u["data"]<=z.isoformat()))
        if c<0: return i
    return 9
def scegli(G):
    U=raw("uscite.json"); PM=raw("programmazioni.json"); PG=raw("pagine.json")["pagine"]; oggi=dt.datetime.now(dt.timezone(dt.timedelta(hours=1))).date(); PR=[r for r in prese() if viva(r)]; giri={}; [giri.setdefault(d["id"],{}).update(d.get("data",d)) for d in G]; ST=list(csv.DictReader(open(f"{P}/storie.csv",encoding="utf8"))); usate={str(r.get("riga")) for r in PR}; out=[]
    datate=("Il weekend","Tutti al campo","La schedina del quartiere"); giorni=[(oggi+dt.timedelta(i)).isoformat() for i in range(1,29)]
    for q,p in PG.items():
        if q=="aurelio" and p.get("sospesa") or not (p.get("asset_id") or p.get("creata")): continue   # pagina ferma o ancora da aprire (vedi «PAGINE DA APRIRE» in fondo)
        mie=[u for u in U if u["account"]==q]; su={k.split("|")[0]:k.split("|")[1] for k in PM if k.endswith("|"+q)}; C=consegne(q); ids={u["id"] for u in mie}|set(su); attesa=[c for c in C if c["id"] not in ids and c.get("rubrica") not in("il-weekend","tutti-al-campo") and c.get("esito")!="no"]; mp=[r for r in PR if r["quartiere"]==q and r["id"] not in ids and r["id"] not in{c["id"] for c in attesa}]
        pieni={u["data"] for u in mie if u["rubrica"] not in datate}|{d for x,d in su.items() if not x.startswith(("weekend","tutti-al-campo"))}; vuoto=next((g for g in giorni if g not in pieni),"")
        futuri={u["id"] for u in mie if u["data"]>oggi.isoformat()}|{x for x,d in su.items() if d>oggi.isoformat()}; cop=len(futuri)+len(attesa)+len(mp)   # programmati + nel pacco + consegnati + in lavoro, weekend e partite compresi
        n={k:0 for k in PESO}
        for x in [RUB.get(u["rubrica"]) for u in mie]+[c.get("rubrica") for c in attesa]+[r["rubrica"] for r in mp]:
            if x in n: n[x]+=1
        manca=META-cop
        on=bool(p.get("asset_id") or p.get("creata"));   # «creata»: la pagina c'e', manca solo il collegamento
        vv=[(dt.date.fromisoformat(g)-oggi).days for g in giorni[:14] if g not in pieni][len(attesa)+len(mp):]   # giorni vuoti vicini, tolti quelli gia' coperti da reel in arrivo
        pm=perche_mancanti(oggi,mie,attesa,mp) if on else 0
        if manca<=0 and not (vv and vv[0]<=9) and not pm: continue   # scorta piena, nessun giorno vuoto vicino e i Perché…? ci sono
        pieno=manca<=0; manca=max(manca,1); urg=(8+(60 if vv and vv[0]<=7 else 25 if vv and vv[0]<=9 else 12 if vv else 0)) if on else 0
        solo_perche=pieno and not (vv and vv[0]<=9)
        for k,w in PESO.items():
            if solo_perche and k!="perche": continue   # scorta piena: si fanno solo i Perché…? che mancano
            s=[r for r in ST if r["quartiere"]==q and r["rubrica"]==k and r["n"] not in usate and not r["stato"].startswith(("laboratorio","altra pagina"))]; s.sort(key=lambda r:(ricerca.fascia(r)>1,("pronta","manca","testo da c","testo da s").index(next(z for z in("pronta","manca","testo da c","testo da s") if r["stato"].startswith(z))),ricerca.fascia(r)))   # le storie quasi sconosciute in fondo (1/1/2027)
            c=ricerca.CAMPO.get(SCHEDE.get(k,""),""); sch=giri.get(q,{}).get(c,0) if c else 0
            if k=="una-e-falsa": s=[r for r in s if r["stato"].startswith("pronta")]
            if not s and not sch: continue
            bonus=(2.5 if s and s[0]["stato"].startswith("pronta") else 1.0)*(1 if on else .4)   # prima le pagine che escono gia'; quelle da aprire intanto si riempiono piu' piano
            out.append((round((manca+urg)*w*bonus/(n[k]+1.5),2)+(1000*(4-urgenza(oggi,mie,attesa,mp))+10*pm if k=="perche" and pm else 0),q,k,n[k],cop,vuoto,s[0] if s else None,sch))
    out.sort(key=lambda x:-x[0]); print("voci registrate oggi dai turni:",voci_oggi(),"su",TETTO)
    if any(x[0]>=1000 for x in out): print("PRIMA I PERCHÉ (2 a settimana dall'1 al 7/1, poi 3, tassativi): le righe da 3000 mancano gia' alla prima settimana, da 2000 alla seconda, da 1000 alla terza")
    for x in out[:12]:
        st=x[6]; print(f"{x[0]:6} {x[1]:16} {x[2]:18} gia' {x[3]:2} · scorta {x[4]:2}/{META} · primo giorno vuoto {x[5] or '-'} · "+(f"riga {st['n']}: {st['storia']} ({st['stato']}; {st['serve']}){' id '+st['id_vecchio'] if st['id_vecchio'] else ''}" if st else f"{x[7]} schede: dati/{x[1]}-{SCHEDE[x[2]]}.json"))
    D=datati(PG,U,PR,oggi); vic=[x for x in D if (dt.date.fromisoformat(x[0]["data"])-oggi).days<=10]; lon=[x for x in D if x not in vic]
    for T_,L_ in(("\nCON IL LORO GIORNO, entro 10 giorni: da fare PRIMA degli altri (kit gia' pronto, DATATI.md):",vic),("\nCON IL LORO GIORNO, piu' avanti: UNO per turno, dopo il primo reel dell'elenco qui sopra:",lon)):
        if L_: print(T_); [print("  ",d["data"],d["ora"],d["quartiere"],d["rubrica"],d["id"],"·",d["scheda"],"·",m) for d,m in L_[:12]]
    if not out: print(f"PAGINE CHE ESCONO: scorta piena ({META} reel ciascuna) o storie finite.")
    print("\nPAGINE DA APRIRE (solo quando qui sopra non c'e' piu' niente da fare): cd ../nuove && python3 nuove.py prossima P")
def settimane():
    U=raw("uscite.json"); PG=raw("pagine.json")["pagine"]; oggi=dt.datetime.now(dt.timezone(dt.timedelta(hours=1))).date(); L=finestre(oggi,4)
    print(f"{'':16}"+"".join(f"{a.strftime('%d/%m')+'-'+z.strftime('%d/%m'):>18}" for a,z,k in L)+"     (reel in tutto · Perché…?)")
    for q,p in PG.items():
        if not p.get("asset_id") or q=="aurelio" and p.get("sospesa"): continue
        r=[]
        for a,z,k in L: S=[u for u in U if u["account"]==q and a.isoformat()<=u["data"]<=z.isoformat()]; n=sum(u["rubrica"]=="Perché…?" for u in S); r.append(f"{len(S)} · {n}/{k}"+(" ok" if n>=k else "  !"))
        print(f"{q:16}"+"".join(f"{x:>18}" for x in r))
def datati(PG,U,PR,oggi):
    """reel del weekend e delle partite con la scheda pronta e il video che manca, prossimi 21 giorni"""
    o=[]; ids={u["id"] for u in U}; vive={r["id"] for r in PR}; C={}
    f=f"{P}/laboratorio.txt"; vive|=set(open(f,encoding="utf8").read().split()) if os.path.exists(f) else set()   # quelli che sta facendo il laboratorio
    for d in csv.DictReader(open(f"{F}/piano/datati.csv",encoding="utf8")):
        q=d["quartiere"]; g=(dt.date.fromisoformat(d["data"])-oggi).days
        if not 1<=g<=21 or d["id"] in ids or d["id"] in vive or not (PG.get(q,{}).get("asset_id") or PG.get(q,{}).get("creata")): continue
        if q not in C: C[q]={c["id"]:c for c in consegne(q)}
        c=C[q].get(d["id"])
        if c and not c.get("voce_provvisoria") and c.get("esito")!="no": continue
        try: S=json.load(open(f"{F}/{d['scheda']}",encoding="utf8"))
        except Exception: continue
        if not S.get("pronta"): continue
        o.append((d,"voce gia' nel magazzino" if os.path.exists(f"{F}/voci/{S['voce']}.json") and S["voce"] not in open(f"{F}/piano/voci-provvisorie.txt",encoding="utf8").read().split() else "voce da registrare"))
    return o
def voci_oggi(camp=None):   # camp: «nuove» per il turno delle pagine nuove
    z=ora()-dt.timedelta(hours=8); g=z.date().isoformat()   # il contatore di Google riparte alle 9 di Roma
    return sum(1 for r in prese() if r.get("campagna")==camp for v in r.get("voci",[]) if (dt.datetime.fromisoformat(v["quando"])-dt.timedelta(hours=8)).date().isoformat()==g)
def parole(s): return {w for w in re.findall(r"[a-z]{4,}",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode())}-{"viale","piazza","largo","quartiere","perche","nella","della","dello","delle","degli","roma","sotto","sono","quale"}
if __name__=="__main__":
    a=sys.argv[1:] or ["oggi"]
    if a[0]=="scegli": scegli([d for f in a[1:] for d in ricerca.leggi(f)])
    elif a[0]=="scheda":
        S=json.load(open(a[1],encoding="utf8")); G=[t for _,t in ricerca.gia(a[2])]; n=0
        zona=lambda x: ricerca.altrove(a[2]," · ".join(str(x.get(k) or "") for k in("legame","luogo","via","titolo")))   # le schede sono state scelte con le zone vecchie (NOMI-E-ZONE.md, 28/12)
        for x in sorted(S,key=lambda x:(bool(zona(x)),bool(x.get("secondaria")),ricerca.fascia(x),x.get("rank",999))):
            if not str(x.get("verifica","")).startswith("confermato") or x.get("nel_quartiere") is False or x.get("politico_in_carica") or "SENZA FOTO" in str(x.get("dubbi","")): continue
            if ricerca.usata(a[3],x,G): continue
            if zona(x): print("ATTENZIONE, FORSE FUORI ZONA:",", ".join(f"{z} e' di {p}" for z,p,_ in zona(x)),"(controllare con «ricerca.py dove»)")
            print(json.dumps(x,ensure_ascii=False,indent=1)); n+=1
            if n==3: break
        print(n,"schede libere mostrate")
    elif a[0]=="prenota":
        q,k,i,t=a[1:5]; assert q in ricerca.ID and (k in PESO or k in("il-weekend","tutti-al-campo")) and re.fullmatch(r"[a-z0-9-]+",i); git("fetch","-q","origin","main"); git("reset","-q","--hard","origin/main")
        v=[r for r in prese() if viva(r) and (r["id"]==i or len(a)>5 and str(r.get("riga"))==a[5])]
        if v: sys.exit(f"GIA' PRESA da un altro turno: {v[0]['id']} ({v[0]['stato']}). Scegline un'altra.")
        r=dict(id=i,quartiere=q,rubrica=k,titolo=t,riga=a[5] if len(a)>5 else "",stato="presa",quando=ora().isoformat(timespec="seconds"),voci=[])
        print("PRENOTATA",i) if salva(r,f"turno: prende {i}") else sys.exit("GIA' PRESA mentre prenotavi: scegline un'altra.")
    elif a[0] in("voce","fatto","lascia"):
        git("pull","-q","--rebase","origin","main"); r=next(x for x in prese() if x["id"]==a[1])
        if a[0]=="voce":
            if a[3:]==["eleven"]: r.setdefault("voci_eleven",[]).append(dict(quando=ora().isoformat(timespec="seconds"),crediti=int(float(a[2])))); salva(r,f"turno: voce ElevenLabs {a[1]}"); print("ElevenLabs:",a[2],"crediti del piano Pro, nessuna spesa in piu'"); sys.exit()
            r.setdefault("voci",[]).append(dict(quando=ora().isoformat(timespec="seconds"),token=int(a[2]))); salva(r,f"turno: voce {a[1]}"); n=voci_oggi(r.get("campagna")); print("voci di oggi:",n,"su",TETTO_NUOVE if r.get("campagna")=="nuove" else TETTO,"· costo di questa circa",round(int(a[2])*20/1e6*.93,3),"euro")
        else: r["stato"]="fatto" if a[0]=="fatto" else "lasciata"; r["chiusa"]=ora().isoformat(timespec="seconds"); r["motivo"]=a[2] if len(a)>2 else ""; salva(r,f"turno: {r['stato']} {a[1]}"); print(r["stato"],a[1])
    elif a[0]=="settimane": settimane()
    elif a[0]=="spese":
        G={}; T=dt.timedelta(hours=1)
        for r in prese():
            for v in r.get("voci",[]): g=(dt.datetime.fromisoformat(v["quando"])+T).date().isoformat(); x=G.setdefault(g,[0,0]); x[0]+=1; x[1]+=v["token"]
        fatti=lambda g:sum(1 for r in prese() if r["stato"]=="fatto" and r.get("chiusa") and (dt.datetime.fromisoformat(r["chiusa"])+T).date().isoformat()==g)
        [print(f"| {g} | {n} | {t} | {t*20/1e6*.93:.2f} | {fatti(g)} |") for g,(n,t) in sorted(G.items())]
    elif a[0]=="oggi":
        L=sorted([r for r in prese() if eta(r)<24],key=lambda r:r["quando"]); [print(r["stato"],r["quartiere"],NOMI[r["rubrica"]],"·",r["titolo"],r.get("motivo","")) for r in L]; print(len(L),"prese,",sum(r["stato"]=="fatto" for r in L),"fatte, voci",voci_oggi(),"su",TETTO)
