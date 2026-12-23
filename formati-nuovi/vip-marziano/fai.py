"""fai.py : «I VIP del quartiere» nel formato «Il rapporto del marziano», guidato da una scheda.
  python3 fai.py fisse                          frasi che non cambiano mai (una volta sola: marziano-fisse)
  python3 fai.py testo <lotto> <scheda.json>…   testo di una o piu' puntate insieme, da leggere con tts.py
  python3 fai.py monta <scheda.json>            cartella /home/claude/lab/<nome>  (PROVA=1: voce muta con tempi stimati)
  python3 fai.py didascalia <scheda.json>
Nella voce {1912|millenovecentododici} vuol dire: si scrive 1912, si dice «millenovecentododici». Scheda: vedi schede/prova-ostia-guido-calza.json e LEGGIMI.md."""
import json,re,sys,os,shutil,glob,subprocess
import numpy as np
Q=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,f"{Q}/../weekend"); import fai as W
L=W.L; V=W.V; QU=W.A["quartieri"]; MA="/home/claude/da-vicino-materiali"; maiu=lambda x:x[0].upper()+x[1:]
RAP=lambda q:f"Rapporto dalla Terra. {maiu(QU[q][2])}, Roma."; PRO="Prossimo rapporto: un altro umano di qui. Restate in ascolto."
VOCE="Charon"; TIPI="numero foto foglio insegne folla arrivo viavai rialza oggetti".split()
STILE="""# AUDIO PROFILE: a polite visitor from Mars who learned perfect Italian from old films. Deadpan, slightly melancholic, dry humour.
## DIRECTOR'S NOTES
Style: calm, precise, understated, dry irony, like a field notebook read aloud; secretly moved. Not a robot, not a cartoon.
Accent: clean standard Italian.
Pace: measured but not slow; short pauses between lines."""
def righe(S): return [S["cerca"],S["luogo"]["voce"],S["persona"]["voce"]]+[s["voce"] for s in S["scene"]]+[S["oggi"]["voce"]]
def scrivi(n,R): open(f"{V}/{n}.txt","w").write("\n\n".join(R)+"\n"); open(f"{V}/{n}.stile","w").write(STILE); print("\n".join(R)); print(f"## {len(R)} righe, {sum(len(r.split()) for r in R)} parole\n-> tts.py {n} {VOCE}; align.py {n}; cut.py {n} 1.08 0.24; verifica_voce.py {n}")
def controlla(S):
    q=QU[S["quartiere"]]; tit=" ".join(S["titolo"]); e=[]
    if len(S["titolo"])!=3: e.append("il titolo ha tre righe")
    if W.norm(q[2]).split()[-1] not in W.norm(tit): e.append(f"nel titolo manca il nome del quartiere ({q[2]})")
    if W.norm(q[2]).split()[-1] not in W.norm(S["cerca"]): e.append("nella prima frase manca il nome del quartiere")
    if W.norm(W.detto(S["luogo"]["voce"])).split()[-2:]!=["e","qui"]: e.append("la frase del luogo finisce con «È qui.»")
    for s in S["scene"]:
        if s["tipo"] not in TIPI: e.append(f"scena «{s['tipo']}» sconosciuta: {', '.join(TIPI)}")
    if not 3<=len(S["scene"])<=6: e.append("le scene vanno da 3 a 6")
    if not os.path.exists(f"{Q}/citta/{S['citta']}.js"): e.append(f"manca citta/{S['citta']}.js: lanciare citta.py")
    if e: raise SystemExit("SCHEDA DA SISTEMARE: "+"; ".join(e))

def monta(S):
    controlla(S); PR=bool(os.environ.get("PROVA")); pr="prova-" if PR else ""; n=S["nome"]; lo=S["lotto"]; q=QU[S["quartiere"]]; D=f"{L}/{n}"; os.makedirs(f"{D}/assets/font",exist_ok=True); os.makedirs(f"{D}/assets/img",exist_ok=True)
    X=W.Voci(); T={}; PA={}; mix=[]; did=[]; t=.1; im={}
    def m(k,testo,g,nv=lo):
        nonlocal t; r,z=X.trova(nv,W.detto(testo)); w0=z["parole"][0][1]; ini=max(0,t-w0+.02); mix.append(dict(n=pr+nv,r=r,t=round(ini,3),fx="marziano")); T[k]=round(t,3); P=[]; j=0
        for x in re.findall(r"\{[^{}]*\}[,.;:!?]*|\S+",testo):
            y=re.match(r"\{([^|{}]*)\|([^{}]*)\}([,.;:!?]*)",x); c=len(y[2].split()) if y else 1; A=z["parole"][j:j+c] or z["parole"][-1:]; P.append([(y[1]+y[3]) if y else x,round(ini+A[0][1],3),round(ini+A[-1][2],3)]); j+=c
        PA[k]=P; did.extend(P); t=P[-1][2]+g
    def su(k,parola,alt=0,n_=0):
        if not parola: return round(alt,3)
        w=[x[1] for x in PA[k] if W.norm(x[0])==W.norm(parola)]
        if not w: raise SystemExit(f"la parola «{parola}» non c'e' in: {' '.join(x[0] for x in PA[k])}")
        return w[min(n_,len(w)-1)]
    def foto(chiave,f):
        o=next((p for p in(f"{MA}/immagini/{f}",f) if os.path.exists(p)),None)
        if not o: raise SystemExit(f"immagine «{f}» non trovata: nel magazzino? (git sparse-checkout add --skip-checks /immagini/{f})")
        d=f"{chiave}{os.path.splitext(f)[1].lower()}"; subprocess.run(["convert",o,"-auto-orient","-resize","1300x1300>","-quality","88",f"{D}/assets/img/{d}"],check=True); im[chiave]=d
    m("cerca",S["cerca"],.22); T["rapporto"]=0; m("rapporto",RAP(S["quartiere"]),.30,"marziano-fisse"); T["pianeta"]=PA["rapporto"][3][1]
    m("luogo",S["luogo"]["voce"],.42); T["qui"]=PA["luogo"][-1][1]
    m("persona",S["persona"]["voce"],.45); i=next(i for i,w in enumerate(PA["persona"]) if W.norm(w[0])=="mestiere"); T["nome"]=PA["persona"][1][1]; T["mestiere"]=PA["persona"][i][1]
    if S["persona"].get("foto"): foto("persona",S["persona"]["foto"])
    SC=[]
    for i,s in enumerate(S["scene"]):
        k=f"s{i}"; m(k,s["voce"],s.get("pausa",.38)); w=PA[k]; o={x:s[x] for x in("tipo","righe","numero","data","testo","insegne","modo","poi","mezzo","chi","cose","fuoco","rosso","intero","verticale") if x in s}; o["t"]=T[k]
        cifra=next((x[0] for x in w if re.search(r"\d",x[0])),None); o["tk"]=su(k,s.get("chiave") or (cifra if s["tipo"] in("numero","foglio") else None),w[min(2,len(w)-1)][1]); o["tr"]=su(k,s.get("righe_su"),max(o["tk"]+.35 if s["tipo"]=="numero" else o["t"]+.35,w[len(w)//2][1]-.2 if len(w)>6 else 0))
        if s["tipo"]=="insegne": o["tt"]=[su(k,p) for p in s["su"]] if s.get("su") else [round(w[0][1]+(w[-1][2]-w[0][1])*(j+.35)/len(s["insegne"]),3) for j in range(len(s["insegne"]))]
        if s.get("poi"): o["tpoi"]=su(k,s["poi"])
        if s["tipo"]=="foglio": o["scritto"]=round(max(.8,min(1.6,w[-1][2]-o["tk"])),2)
        if s["tipo"]=="foto": foto(k,s["foto"]); o["foto"]=k
        SC.append(o)
    m("oggi",S["oggi"]["voce"],.62); foto("oggi",S["oggi"]["foto"]); T["foto"]=su("oggi",S["oggi"].get("foto_su"),T["oggi"]+1.0); T["domanda"]=su("oggi",S["oggi"]["domanda_su"],0,9); T["d0"]=T["domanda"]; T["d1"]=PA["oggi"][-1][1]
    m("prossimo",PRO,0,"marziano-fisse"); DUR=round(round((t+.75)*30)/30,4)
    b=[s for s in SC if s["tipo"] not in("insegne",)]; sg=(b[len(b)//2]["t"]+.6) if b else SC[0]["t"]; ha=S.get("handle") or q[3]
    piano=dict(dur=DUR,T=T,q=q[2].upper(),titolo=[r.upper() for r in S["titolo"]],luogo={k:v.upper() for k,v in S["luogo"].items() if k in("sopra","nome","sotto")},persona=dict(nome=S["persona"]["nome"].upper(),mestiere=S["persona"]["mestiere"].upper(),fuoco=S["persona"].get("fuoco",[.5,.25])),scene=SC,oggi=dict(foto="oggi",fuoco=S["oggi"].get("fuoco"),verticale=S["oggi"].get("verticale",False)),domanda=[r.upper() for r in S["oggi"]["domanda"]],did=did,segui=[round(sg,3),round(sg+3.0,3)] if ha else None)
    open(f"{D}/assets/piano.js","w").write("window.PIANO="+json.dumps(piano,ensure_ascii=False)+";")
    # --- suoni
    x_=lambda f,t,g,**k:dict(f=f if f.endswith(("wav","mp3")) else f"esperimento-{f}-01.mp3",t=round(max(0,t),3),g=g,**k); de="decodifica-01.wav"; bi="bip-01.wav"; to="tonfo-01.wav"; bo="botto-01.wav"; v="vento-01.wav"; tr,tl,tq,tn=T["rapporto"],T["luogo"],T["qui"],T["persona"]
    fx=[x_("ufo-01.wav",0,-12,dur=3.2,fout=.8),x_(de,tr-.45,-9),x_(de,T["pianeta"]-.2,-11),x_(bi,tr+.6,-14),x_(bi,tr+1.9,-14),x_("tuffo-01.wav",tl-.12,-10),x_("raggio-01.wav",tl+.15,-11)]+[x_(bi,tl+(tq-tl)*k,-13) for k in(.35,.55,.7,.82)]+[x_("blocco-01.wav",tq,-7),x_("raggio-01.wav",tn-.1,-8),x_(de,T["nome"]-.1,-11),x_(de,T["mestiere"]+.1,-11)]
    for s in SC:
        a,k,y=s["t"],s["tk"],s["tipo"]; fx.append(x_(v,a-.18,-13,dur=.6))
        if s.get("righe"): fx.append(x_(de,s["tr"]-.05,-12))
        if y=="numero": fx+=[x_(bo,k,-7),x_("nota-03.wav",k+.05,-11)]
        elif y=="foto": fx.append(x_("raggio-01.wav",a+.2,-10))
        elif y=="foglio": fx+=[x_("carta-01.wav",a-.05,-8)]+[x_("tic-01.wav",k-.15+j*.085,-11,rate=1.1+.05*(j%3)) for j in range(min(18,int(s["scritto"]/.085)))]
        elif y=="insegne": fx+=[x_(bo,z-.05,-8) for z in s["tt"]]
        elif y=="folla": fx+=[x_("boato",a+.1,-13)] if s.get("modo","festa")=="festa" else [x_(to,a+.3*j,-11) for j in range(6)]
        elif y=="arrivo": fx.append(x_("motore-01.wav",a-.05,-11,dur=2.2,fout=.5))
        elif y=="viavai": fx+=[x_("motore-01.wav",a+j*1.15,-14,dur=1.1,rate=1.5+.1*j) for j in range(3)]
        elif y=="rialza": fx+=[x_(to,a+.45+j*.19,-13,rate=1.7-.05*j) for j in range(12)]
        elif y=="oggetti": fx+=[x_(f"blob-0{j%4+1}.wav",a+.15+j*.24,-13) for j in range(7)]
    fx+=[x_("raggio-01.wav",T["foto"]-.15,-9),x_(de,T["domanda"]-.05,-10),x_(bo,T["d1"]-.03,-7),x_("ufo-01.wav",T["prossimo"]-.2,-11,dur=2.4,fout=.8),x_(de,T["prossimo"]+.05,-13),x_(de,DUR-.8,-10,dur=.75)]
    json.dump(dict(dur=DUR,target=-14.5,duck=-6,fine=.1,voce=mix,musica=[dict(f=S.get("musica","vip-noir-misterioso-01.mp3"),t=0,g=-4,da=S.get("musica_da",0),fin=.02,fout=.5)],sfx=sorted(fx,key=lambda s:s["t"])),open(f"{D}/mix.json","w"),ensure_ascii=False,indent=1)
    for f in glob.glob(f"{L}/kit/font/*.woff2"):
        if re.search("rubik|space-mono|special-elite|limelight|shrikhand|abril|oswald|instrument",f): shutil.copy(f,f"{D}/assets/font/")
    if not glob.glob(f"{D}/assets/font/rubik*"): raise SystemExit("manca il carattere Rubik Mono One: rilanciare ambiente.sh")
    shutil.copy("/home/claude/da-vicino-macchina/perche/kit/gsap.min.js",f"{D}/assets/"); shutil.copy(f"{L}/kit/lab.js",f"{D}/assets/"); shutil.copy(f"{Q}/../weekend/modello/oggetti.js",f"{D}/assets/"); shutil.copy(f"{Q}/citta/{S['citta']}.js",f"{D}/assets/citta.js"); shutil.copy(f"{Q}/modello/scena.js",f"{D}/scena.js"); shutil.copy(sys.argv[2],f"{D}/scheda.json")
    if not os.path.exists(f"{D}/assets/grana.png"):
        from PIL import Image
        Image.fromarray(np.clip(np.random.default_rng(3).normal(200,34,(960,540)),0,255).astype("uint8")).resize((1080,1920)).convert("RGB").save(f"{D}/assets/grana.png")
    h=open(f"{Q}/modello/index.html",encoding="utf8").read()
    for k,w in dict(DUR=DUR,QUARTIERE=q[0],INVITO=f"Segui @{ha}" if ha else "",TITOLO=f"Il rapporto del marziano · {S['persona']['nome']}",IMMAGINI="".join(f'<img data-n="{k}" src="assets/img/{f}">' for k,f in im.items())).items(): h=h.replace("%"+k+"%",str(w))
    open(f"{D}/index.html","w",encoding="utf8").write(h); subprocess.run([sys.executable,f"{L}/tools/mix.py",D],check=True)
    print(f"{n}: {DUR} s; "+", ".join(f"{k} {T[k]:.1f}" for k in("rapporto","luogo","qui","persona"))+"; "+", ".join(f"{s['tipo']} {s['t']:.1f}" for s in SC)+f"; oggi {T['oggi']:.1f}, domanda {T['domanda']:.1f}, prossimo {T['prossimo']:.1f}; copertina {T['mestiere']+1.2:.1f}")
    if DUR>55: print("!! piu' di 55 secondi: togliere una scena o accorciare le frasi")

def didascalia(S):
    q=QU[S["quartiere"]]; cr=[S["persona"].get("credito"),S["oggi"].get("credito")]+[s.get("credito") for s in S["scene"]]; cr=[c for i,c in enumerate(cr) if c and c not in cr[:i]]
    return "\n".join([S["didascalia"],"",S.get("domanda_finale","Lo conoscevi? Scrivilo nei commenti."),"",f"Fonti: {S['fonti']}. Mappa: © OpenStreetMap."]+([f"Foto: {'; '.join(cr)}."] if cr else [])+["Disegni: Quartieri News.","","#"+re.sub(r"[^a-z]","",W.norm(q[0]))+"davicino #"+re.sub(r"[^a-z]","",W.norm(S["persona"]["nome"]))+" #roma"])

if __name__=="__main__":
    az=sys.argv[1]
    if az=="fisse": scrivi("marziano-fisse",[RAP(k) for k in QU]+[PRO])
    elif az=="testo":
        SS=[json.load(open(f,encoding="utf8")) for f in sys.argv[3:]]; [controlla(S) for S in SS]; assert all(S["lotto"]==sys.argv[2] for S in SS),"«lotto» diverso nella scheda"; scrivi(sys.argv[2],[W.detto(r) for S in SS for r in righe(S)])
    else:
        S=json.load(open(sys.argv[2],encoding="utf8")); monta(S) if az=="monta" else print(didascalia(S))
