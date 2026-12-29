"""notizie.py : la fila delle notizie di quartiere (regole in LEGGIMI.md)
  prossime [2]        le pagine da fare in questo giro (la più indietro per prima), con zone e notizie già raccontate
  prenota <pagina>    la blocca per 3 ore (push su main)
  controlla <file>    controlla una scheda
  salva <file>        controlla, copia in schede/ e manda su main
  stato               a che punto è ogni pagina"""
import datetime as dt,glob,json,os,re,shutil,subprocess,sys
Q=os.path.dirname(os.path.abspath(__file__)); OGGI=dt.date.today(); ORA=dt.datetime.now(dt.timezone.utc)
g=lambda *a:subprocess.run(["git","-C",Q,*a],capture_output=True,text=True)
PAG={p["id"]:p for p in json.load(open(f"{Q}/../ricerca/pagine.json",encoding="utf8"))["pagine"]}; STATI={"testo pronto","nessuna notizia","prodotta","scaduta"}
def live():
    """le pagine che escono davvero. Eur Torrino (torrino) esce anche se i suoi vecchi reel sono sospesi; Aurelio no, finché Riccardo non lo riapre"""
    g("fetch","-q","--depth","1","origin","+refs/heads/uscite:refs/remotes/origin/uscite"); P=json.loads(g("show","origin/uscite:pagine.json").stdout)["pagine"]
    return [q for q,p in P.items() if p.get("asset_id") and (not p.get("sospesa") or q=="torrino")]
def schede(q): return [json.load(open(f,encoding="utf8")) for f in sorted(glob.glob(f"{Q}/schede/2*-{q}.json"))]
def prese():
    f=f"{Q}/prenotate.json"; return json.load(open(f,encoding="utf8")) if os.path.exists(f) else {}
def libera(q): t=prese().get(q); return not t or (ORA-dt.datetime.fromisoformat(t)).total_seconds()>3*3600
def ultima(q): return max([s["scritta"] for s in schede(q)] or ["0"])
def spingi(msg,*f):
    g("add",*f); g("-c","user.name=Notizie","-c","user.email=noreply@anthropic.com","commit","-q","-m",msg)
    for _ in range(6):
        if g("push","-q","origin","HEAD:main").returncode==0: return print("salvato su main")
        if g("pull","-q","--rebase","--autostash","origin","main").returncode: g("rebase","--abort"); break
    sys.exit("PUSH NON RIUSCITO: guardare git status, mai --force")
def difetti(s):
    D=[]; q=s.get("quartiere")
    if q not in PAG: D.append("quartiere sconosciuto")
    if s.get("stato") not in STATI: D.append("stato non valido")
    if s.get("id")!=f"notizie-{q}-{s.get('scritta')}": D.append("id: notizie-<pagina>-<scritta>")
    if s.get("stato")=="nessuna notizia": return D+([] if s.get("cercato") else ["manca «cercato»: che cosa si è cercato"])
    t=s.get("testo",""); n=len(t.split())
    if not 90<=n<=140: D.append(f"testo di {n} parole (100-135)")
    if "segui la nostra pagina" not in t: D.append("nel testo manca «ma prima segui la nostra pagina»")
    if not s.get("gancio") or not t.startswith(s["gancio"][:15]): D.append("il testo deve cominciare con il gancio")
    if len(s.get("gancio","").split())>16: D.append("gancio troppo lungo: massimo 16 parole")
    if re.match(r"(Nel|Il \d|Il Comune|Il Municipio|La giunta)",s.get("gancio","")): D.append("il gancio comincia con una data o con un ente")
    if any(len(x)>19 for x in s.get("gancio_schermo",["x"*20])): D.append("gancio_schermo: righe di massimo 19 caratteri")
    if not s.get("domanda","").endswith("?"): D.append("domanda")
    d=s.get("didascalia","")
    for k in("Scrivilo nei commenti.","Fonti:","Disegni: Quartieri News"): D+=[] if k in d else [f"didascalia senza «{k}»"]
    if re.search(r"intelligenza artificiale|\bIA\b|\bAI\b",t+d): D.append("non si dice come è fatto il contenuto")
    if not str(s.get("verifica","")).startswith("confermato"): D.append("manca la verifica separata")
    if not s.get("vale_fino","")>s.get("scritta",""): D.append("vale_fino")
    N=s.get("notizie",[])
    if not 1<=len(N)<=2: D.append("una o due notizie")
    for k,x in enumerate(N,1):
        for c in("titolo","fatto","quartiere","luogo","quando","che_cambia"): D+=[] if x.get(c) else [f"notizia {k}: manca {c}"]
        F=[f for f in x.get("fonti",[]) if str(f.get("url","")).startswith("http")]
        if len({re.sub(r"^www\.","",f["url"].split("/")[2]) for f in F})<2: D.append(f"notizia {k}: servono due fonti di siti diversi")
        if not 2<=len(x.get("numeri",[]))<=4: D.append(f"notizia {k}: da 2 a 4 «numeri»")
        if any(len(y.get("grande",""))>13 or len(y.get("piccolo",""))>42 for y in x.get("numeri",[])): D.append(f"notizia {k}: scritte troppo lunghe (grande 13, piccolo 42)")
        if x.get("lat") and not(41.6<x["lat"]<42.2 and 12.1<x["lon"]<12.9): D.append(f"notizia {k}: coordinate fuori Roma")
    return D
if __name__=="__main__":
    a=sys.argv[1:] or ["stato"]
    if a[0] in("prossime","stato"):
        g("pull","-q","--rebase","--autostash","origin","main"); L=sorted(live(),key=lambda q:ultima(q))
        if a[0]=="stato":
            for q in L: print(f"{q:16}",ultima(q) if ultima(q)!="0" else "mai","·","; ".join(f"{s['stato']}: {', '.join(x['titolo'] for x in s.get('notizie',[]))}" for s in schede(q)[-2:]))
        else:
            L=[q for q in L if libera(q) and ultima(q)<=(OGGI-dt.timedelta(5)).isoformat()][:int(a[1]) if len(a)>1 else 2]
            for q in L: print(f"## {q} · {PAG[q]['nome']} (si dice «{PAG[q]['a_voce']}»; Municipio {PAG[q].get('municipio')})\n   zone: {', '.join(PAG[q]['zone'])}\n   già raccontate: {'; '.join(x['titolo'] for s in schede(q) for x in s.get('notizie',[])) or 'niente'}")
            if not L: print("niente da fare: tutte le pagine hanno notizie degli ultimi 5 giorni")
    elif a[0]=="prenota": P=prese(); P[a[1]]=ORA.isoformat(timespec="seconds"); json.dump(P,open(f"{Q}/prenotate.json","w"),indent=1); spingi("Notizie: prenotata "+a[1],"prenotate.json")
    else:
        s=json.load(open(a[1],encoding="utf8")); D=difetti(s); print("\n".join("NON VA: "+x for x in D) or "a posto")
        if a[0]=="salva":
            if D: sys.exit(1)
            f=f"{Q}/schede/{s['scritta']}-{s['quartiere']}.json"
            if os.path.abspath(a[1])!=f: shutil.copy(a[1],f)
            spingi(f"Notizie: {s['id']} ({s['stato']})",f,"FONTI.md")
