"""kit_scheda.py : i passi in comune dei reel fatti da una scheda (Il weekend, Tutti al campo). Dal lab: cd /home/claude/lab
  Per le chat di quartiere
  python3 tools/kit_scheda.py lista  <quartiere>        le schede del quartiere, in ordine di uscita, e a che punto sono
  python3 tools/kit_scheda.py prova  <scheda.json>      monta senza voce e fa il foglio out/<nome>-prova.jpg, da guardare accanto a quello del reel di prova
  python3 tools/kit_scheda.py pronta <scheda.json>      controlla la scheda, la segna «pronta» per la voce e la manda su main (solo quella)
  python3 tools/kit_scheda.py prendi <scheda.json>      porta nel lab tutte le voci che servono; se ne manca una lo dice e si ferma
  python3 tools/kit_scheda.py video  <scheda.json>      voce vera: monta, foglio di prova, render, controlli; dice se si puo' consegnare
  Solo per il laboratorio
  python3 tools/kit_scheda.py lotto  weekend|campo [quando, es. 2026-12-31] [quartiere …]   registra le voci delle schede pronte
  python3 tools/kit_scheda.py carica <voce> …           mette le voci controllate nel magazzino e i loro tempi su main"""
import csv,glob,hashlib,json,os,re,subprocess,sys,time
R="/home/claude/da-vicino-macchina"; Q=f"{R}/formati-nuovi"; M="/home/claude/da-vicino-materiali"; L="/home/claude/lab"; V=f"{L}/voci"; py=sys.executable
KIT={"weekend":dict(dir="weekend",fisse=["wk-marta","wk-dario","wk-ilaria"],taglio=["1.0","0.28"],var="nuovo-boh",foglio="riferimento-weekend-foglio.jpg"),"campo":dict(dir="calcio-campo",fisse=["cm-ragazzino"],taglio=["1.15","0.22"],var="nuovo-buco",foglio="riferimento-campo-foglio.jpg")}
def run(*a,**k): return subprocess.run([str(x) for x in a],**k)
def testo(*a): return run(*a,capture_output=True,text=True).stdout
def kit(p): return "campo" if "calcio-campo" in os.path.abspath(p) else "weekend"
def leggi(p): return json.load(open(p,encoding="utf8"))
def scrivi(p,S): open(p,"w",encoding="utf8").write(json.dumps(S,ensure_ascii=False,indent=1))
def schede(q=None): return sorted(p for k in KIT.values() for p in glob.glob(f"{Q}/{k['dir']}/schede/20*.json") if not q or leggi(p)["quartiere"]==q)
def fai(p,az,**env): return run(py,f"{Q}/{KIT[kit(p)]['dir']}/fai.py",az,p,cwd=L,env={**os.environ,**env},capture_output=True,text=True)
def voce_c_e(v): return os.path.exists(f"{Q}/voci/{v}.json")
EL="formati-nuovi/piano/voci-provvisorie.txt"   # voci di prova (programma gratuito) in attesa di quella vera: i loro reel non entrano mai nel pacco
def fisse_di(p,S):   # gli amici del weekend hanno letture apposta per alcune pagine (weekend/amici.json, «voci_amici»)
    F=KIT[kit(p)]["fisse"]
    if kit(p)!="weekend": return F
    x=S.get("voci_amici") or json.load(open(f"{Q}/weekend/amici.json",encoding="utf8")).get("voci_amici",{}).get(S["quartiere"],"wk-"); return [f.replace("wk-",x,1) for f in F]
def voci_di(p,S): return fisse_di(p,S)+[b for b in(["cm-nonna","cm-nonna-stadio"] if kit(p)=="campo" else []) if voce_c_e(b)]+[S["voce"]]   # le battute fisse di Nannina, quando ci sono
def provvisorie(): f=f"{R}/{EL}"; return set(open(f,encoding="utf8").read().split()) if os.path.exists(f) else set()

def controlla(p):
    """errori della scheda che si vedono prima della voce"""
    import importlib.util
    S=leggi(p); E=[]; sp=importlib.util.spec_from_file_location("wfai",f"{Q}/weekend/fai.py"); F=importlib.util.module_from_spec(sp); sp.loader.exec_module(F)
    if kit(p)=="weekend":
        for e in S["eventi"]:
            if re.search(r"DI RISERVA|ORARI",e.get("_nota") or ""): E.append(f"{e['titolo']}: resta da risolvere «{e['_nota']}» (poi svuotare _nota, o togliere l'evento)")
        S["eventi"]=[e for e in S["eventi"] if not e.get("solo_didascalia")]
        if len(S["eventi"])!=2: E.append(f"nel video vanno 2 eventi, come nella prova (qui {len(S['eventi'])}): il terzo si segna con solo_didascalia")
        ints=[e["intermezzo"] for e in S["eventi"] if e.get("intermezzo")]
        if len(ints)>len(set(ints)): E.append("intermezzo ripetuto")
        if not any(e.get("foto") for e in S["eventi"]): print("nota: nessuna foto del luogo (nel reel di prova c'era): cercarla nei cataloghi del magazzino")
        for i,e in enumerate(S["eventi"]):
            v=" "+F.norm(F.detto(e["voce"]))+" "; t=e["titolo"]
            for k in("ancora","luogo_detto"):
                if e.get(k) and " "+F.norm(e[k])+" " not in v: E.append(f"{t}: {k} «{e[k]}» non è nella voce")
            for r in e.get("righe",[]):
                if len(r)>3 and isinstance(r[3],str) and " "+F.norm(r[3])+" " not in v: E.append(f"{t}: riga «{r[3]}» non è nella voce")
            if re.search(r"\d",re.sub(r"\{[^}]*\}","",e["voce"]+e.get("risposta",""))): E.append(f"{t}: numero senza pronuncia, scriverlo {{19:30|sette e mezza}}")
            if len(t)>34: E.append(f"titolo troppo lungo: {t}")
            if len(e.get("frase",""))>38: E.append(f"frase oltre 38 caratteri: {e['frase']}")
            if len(v.split())>34: E.append(f"{t}: voce di {len(v.split())} parole, massimo 34")
            if e.get("prima") and i==0: E.append("«prima» non va sul primo evento")
            if e.get("foto"): F.credito(e["foto"])
    else:
        if not 1<=len(S["partite"])<=3: E.append("servono da 1 a 3 partite")
        for x in S["partite"]:
            if not re.fullmatch(r"\d\d?:\d\d",x["ore"]): E.append(f"ora scritta male: {x['ore']}")
            if re.search(r"\d",x.get("via_detta",x["via"])): E.append(f"via con un numero: serve via_detta ({x['via']})")
        if any((x.get("_") or {}).get("stato") not in("ufficiale","confermata") for x in S["partite"]) and not os.environ.get("CALENDARIO"): E.append("partite non ancora ufficiali: la voce si registra quando esce il programma (martedì)")
    return E

def prova(p):
    r=fai(p,"monta",PROVA="1"); u=r.stdout.strip().splitlines()
    if r.returncode: sys.exit(r.stderr[-1500:])
    print(u[-1]); S=leggi(p); d=float(re.search(r": ([\d.]+) s",u[-1])[1]); foglio(S["nome"],d,f"out/{S['nome']}-prova.jpg"); print("durata stimata con la voce: circa %.0f s"%(d*.885)); riferimento(p)
def foglio(n,d,out):
    T=["%.2f"%(d*x) for x in(.01,.06,.13,.2,.27,.35,.43,.52,.61,.7,.82,.94)]; r=run("node","tools/scatti.mjs",n,out,*T,cwd=L,capture_output=True,text=True)
    if "ERRORE" in r.stdout or r.returncode: sys.exit(r.stdout[-800:]+r.stderr[-800:])
    print("guardare con Read:",f"{L}/{out}")
def riferimento(p):
    f=KIT[kit(p)]["foglio"]; d=f"{L}/{f}"
    if not os.path.exists(d): run("git","-C",M,"fetch","-q","origin","main"); open(d,"wb").write(run("git","-C",M,"show",f"origin/main:riferimenti/{f}",capture_output=True).stdout)
    print("accanto a quello del reel di prova:",d)

def pronta(p):
    E=controlla(p)
    if E: sys.exit("NON pronta:\n- "+"\n- ".join(E))
    S=leggi(p); S["pronta"]=time.strftime("%Y-%m-%d %H:%M"); scrivi(p,S); f=os.path.relpath(os.path.abspath(p),R)
    run("git","-C",R,"add",f,check=True); run("git","-C",R,"commit","-q","-m",f"scheda pronta: {S['id']}","--",f)
    for _ in range(4):
        run("git","-C",R,"pull","-q","--rebase","--autostash")
        if run("git","-C",R,"push","-q").returncode==0: print("PRONTA per la voce:",S["id"]); return
        time.sleep(3)
    sys.exit("push non riuscito: riprovare")

def prendi(p):
    S=leggi(p); run("git","-C",R,"pull","-q","--rebase","--autostash"); run("git","-C",M,"fetch","-q","origin","main"); man=[]
    for v in voci_di(p,S):
        if not voce_c_e(v): man.append(v); continue
        if os.path.exists(f"{V}/{v}/righe.json") and os.path.getmtime(f"{V}/{v}/righe.json")>=os.path.getmtime(f"{Q}/voci/{v}.json"): continue
        b=run("git","-C",M,"show",f"origin/main:voci/kit-{v}.mp3",capture_output=True).stdout
        if not b: man.append(v); continue
        t=f"/tmp/kit-{v}.mp3"; open(t,"wb").write(b); run(py,f"{Q}/tools/voci_unite.py","dividi",t,v,check=True)
    if man and kit(p)=="campo": sys.exit("La voce di questa partita non c'e' ancora (il laboratorio la sta mettendo, anche provvisoria): passare alla scheda dopo e riprovare tra un'ora. "+", ".join(man))
    if man: sys.exit("MANCANO ancora queste voci (le registra il laboratorio dalle 9): "+", ".join(man))
    print("voci pronte:",S["voce"])

def video(p):
    if leggi(p).get("consegnato"): sys.exit("GIA' CONSEGNATO "+leggi(p)["consegnato"])
    if kit(p)=="campo" and leggi(p)["voce"] in provvisorie(): sys.exit("La voce di questa partita e' ancora quella provvisoria, con le scenette vecchie: si aspetta la voce vera del laboratorio")
    prendi(p); S=leggi(p); n=S["nome"]; r=fai(p,"monta"); 
    if r.returncode: sys.exit(r.stdout[-600:]+r.stderr[-1500:])
    u=r.stdout.strip().splitlines()[-1]; print(u); d=float(re.search(r": ([\d.]+) s",u)[1]); cop=re.search(r"copertina(?: consigliata)? ([\d.]+)",u)[1]; foglio(n,d,f"out/{n}-prova.jpg"); riferimento(p)
    t0=time.time(); run("bash","tools/coda.sh",n,cop,cwd=L); o=f"{L}/out/{n}.mp4"
    if not os.path.exists(o) or os.path.getmtime(o)<t0: sys.exit(f"render non riuscito: leggere out/{n}.log (il render si aspetta dentro il turno, fino a 10 minuti: non lasciarlo in fondo)")
    E=qualita(n,KIT[kit(p)]["var"]); print("QUALITA': si puo' consegnare" if not E else "DA CORREGGERE:\n- "+"\n- ".join(E))
    pv=f"{L}/{n}/voce-provvisoria"; prov=set(voci_di(p,S))&provvisorie()
    if prov: open(pv,"w").write(" ".join(prov)); print("VOCE PROVVISORIA: si consegna con «attesa»; non entra nel pacco finche' non arriva la voce vera e si rifa' «video»")
    elif os.path.exists(pv): os.remove(pv)

# misure del reel di prova del 23/12: weekend movimento 5,7, cambi 36, fermo 11; campo 1,1, 19, 21
SOGLIE={"nuovo-boh":dict(mov=4.5,cambi=27,fermo=12,da=28,a=52,dir="weekend"),"nuovo-buco":dict(mov=.9,cambi=14,fermo=25,da=18,a=42,dir="calcio-campo")}
def qualita(n,var):
    """elenco dei difetti di un reel finito; vuoto = uguale alla prova. La chiama anche consegna.py"""
    if var not in SOGLIE: return []
    sys.path.insert(0,f"{Q}/tools"); import misura_stile as MS; import cv2
    s=SOGLIE[var]; f=f"{L}/out/{n}.mp4"; m=MS.movimento(f); v=MS.volume(f)["lufs"]; c=cv2.VideoCapture(f); d=c.get(7)/(c.get(5) or 30); w=(int(c.get(3)),int(c.get(4))); E=[]; h=lambda x:hashlib.md5(open(x,"rb").read()).hexdigest()
    print(f"movimento {m['movimento']} (min {s['mov']}), cambi {m['cambi']}% (min {s['cambi']}), fermo {m['fermo']}% (max {s['fermo']}), durata {d:.1f} s, volume {v}")
    if h(f"{L}/{n}/scena.js")!=h(f"{Q}/{s['dir']}/modello/scena.js"): E.append("la scena non è quella del modello: rilanciare «monta», non si tocca a mano")
    if w!=(1080,1920): E.append(f"misura {w}, deve essere 1080x1920")
    if m["movimento"]<s["mov"]: E.append(f"si muove meno della prova: {m['movimento']}")
    if m["cambi"]<s["cambi"]: E.append(f"cambi di scena {m['cambi']}%")
    if m["fermo"]>s["fermo"]: E.append(f"fermo per il {m['fermo']}%")
    if not s["da"]<=d<=s["a"]: E.append(f"dura {d:.0f} s, deve stare tra {s['da']} e {s['a']}")
    if abs(v+14.5)>.6: E.append(f"volume {v}, deve essere -14,5")
    if '"prova-' in open(f"{L}/{n}/mix.json").read(): E.append("la voce è quella muta di prova")
    return E

def lotto(k,quando="",*qq):
    if k=="campo": run(py,f"{Q}/tools/campo_voci.py","partite",quando,*qq,check=True); print("controllare con verifica_voce.py e ascolta_bene.py, poi: kit_scheda.py carica …; il costo va in claude/spese-strumenti.md"); return
    K=KIT[k]; F=[p for p in schede() if kit(p)==k and quando in os.path.basename(p) and (not qq or leggi(p)["quartiere"] in qq)]; fatte=[]
    for p in F:
        S=leggi(p); v=S["voce"]
        vera=voce_c_e(v) and v not in provvisorie()
        if vera or not S.get("pronta"): print("salto",S["id"],"(già registrata)" if vera else "(non pronta)"); continue
        if os.environ.get("SECCO"): print("da registrare:",S["id"]); continue
        r=fai(p,"testo"); assert r.returncode==0,r.stderr[-800:]
        c=[py,"tools/tts.py",v,"Vindemiatrix" if k=="weekend" else "Sulafat"]
        x=run(*c,cwd=L,capture_output=True,text=True); print(x.stdout[-400:].strip())
        if x.returncode or not os.path.exists(f"{V}/{v}.wav"): sys.exit(f"voce non riuscita, mi fermo: {S['id']}\n{x.stdout[-600:]}{x.stderr[-400:]}")
        run(py,"tools/align.py",v,cwd=L,check=True,stdout=subprocess.DEVNULL); run(py,"tools/cut.py",v,*K["taglio"],cwd=L,check=True,stdout=subprocess.DEVNULL); fatte.append(v)
    if fatte: run(py,"tools/verifica_voce.py",*fatte,cwd=L); run(py,"tools/ascolta.py",*fatte,cwd=L); print("controllare, poi: kit_scheda.py carica",*fatte); print("e scrivere il costo in claude/spese-strumenti.md (token in voci/spesa.tsv o stampati qui sopra)")

def carica(*vv):
    """carica <voce> … = voci vere (escono dall'elenco delle provvisorie); carica provvisorie <voce> … = voci di prova"""
    pr=vv[0]=="provvisorie"; vv=[v for v in vv if v!="provvisorie"]
    run("git","-C",M,"sparse-checkout","add","--skip-checks","voci/catalogo-kit.csv"); os.makedirs(f"{M}/voci",exist_ok=True); run("git","-C",M,"pull","-q","--rebase","--autostash"); cat=f"{M}/voci/catalogo-kit.csv"; new=not os.path.exists(cat)
    righe=[] if new else list(csv.DictReader(open(cat,encoding="utf8"))); add=["voci/catalogo-kit.csv"]
    for v in vv:
        f=f"kit-{v}.mp3"; run(py,f"{Q}/tools/voci_unite.py","unisci",f"{M}/voci/{f}",v,check=True); righe=[r for r in righe if r["file"]!=f]; w=v.startswith("wk"); righe.append(dict(file=f,rubrica="Il weekend" if w else "Tutti al campo",puntata=v,voce={"marta":"Leda","dario":"Fenrir","ilaria":"Aoede","ragazzino":"Zephyr"}.get(v.split("-",1)[1],"Vindemiatrix" if w else "Sulafat"),modello="kokoro if_sara, PROVVISORIA" if pr else os.environ.get("MODELLO","gemini-3.1-flash-tts-preview"),data=time.strftime("%Y-%m-%d"))); add.append(f"voci/{f}")
    with open(cat,"w",encoding="utf8",newline="") as h: x=csv.DictWriter(h,["file","rubrica","puntata","voce","modello","data"]); x.writeheader(); x.writerows(righe)
    e=provvisorie(); e=e|set(vv) if pr else e-set(vv); open(f"{R}/{EL}","w",encoding="utf8").write("".join(x+"\n" for x in sorted(e)))
    for D,files,msg in((M,add,"voci dei kit: "),(R,[f"formati-nuovi/voci/{v}.json" for v in vv]+[EL],"tempi delle voci: ")):
        run("git","-C",D,"add","--sparse",*files,check=True); run("git","-C",D,"commit","-q","-m",msg+", ".join(vv)[:150]); run("git","-C",D,"pull","-q","--rebase","--autostash"); assert run("git","-C",D,"push","-q").returncode==0,"push non riuscito in "+D
    print("CARICATE",len(vv),"voci")

def lista(q):
    for p in schede(q):
        S=leggi(p); fatto=os.path.exists(f"{L}/out/{S['nome']}.mp4"); print(S["esce"],"|",S["id"],"|","GIA' CONSEGNATO "+S["consegnato"] if S.get("consegnato") else "aspetta la voce vera (la registra il laboratorio quando esce il programma ufficiale)" if S["voce"] in provvisorie() else "voce pronta" if voce_c_e(S["voce"]) else "aspetta la voce" if S.get("pronta") else "scheda da controllare","| video fatto" if fatto else "|",os.path.relpath(p,R))

if __name__=="__main__":
    a=sys.argv[1:]
    if not a or a[0] not in("lista","prova","pronta","prendi","video","lotto","carica","controlla"): sys.exit(__doc__)
    a=[os.path.abspath(x) if x.endswith('.json') else x for x in a]
    r=globals()[a[0]](*a[1:]); 
    if a[0]=="controlla": print("a posto" if not r else "- "+"\n- ".join(r))
