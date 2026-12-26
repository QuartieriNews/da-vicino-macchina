"""rileggi.py <cartella di reel/> <nome lab> : rifa' la voce di un reel gia' fatto con UNA SOLA lettura intera (Riccardo, 26/12: «due voci diverse» quando l'apertura viene da un'altra lettura) senza toccare le scene.
Le scene continuano a seguire i tempi vecchi: assets/parole.js porta le parole nuove (sottotitoli) e la tabella «tempo nuovo -> tempo vecchio» (window.APRE) che CARTA.avvia usa per disegnare.
Testi, voce e stile: piano/riletture.json {cartella:{voce,stile,quartiere,handle,titolo,righe:{"0":"testo nuovo"},scena:[[da,a]...]}}
Passi: python3 rileggi.py <cartella> <nome> [prepara|registra|monta]   (senza passo: tutti)   RIUSA=1 non richiama Gemini"""
import sys,os,json,re,subprocess,shutil,difflib,unicodedata,bisect
import numpy as np, soundfile as sf
F=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L="/home/claude/lab"; V=f"{L}/voci"; G="/home/claude/da-vicino-materiali"
cart,n=sys.argv[1:3]; passo=sys.argv[3] if len(sys.argv)>3 else "tutti"; P=json.load(open(f"{F}/piano/riletture.json",encoding="utf8"))[cart]
R0=f"{F}/reel/{cart}"; D=f"{L}/{n}"; vn=f"v-{n}"
ST={"racconto":"""# AUDIO PROFILE: A Roman storyteller telling a true local story to friends.
## THE SCENE: An evening chat at a café table in Rome. Relaxed, intimate, the listeners are curious.
## DIRECTOR'S NOTES
Style: completely natural and conversational, like a real person talking, not an announcer, not an audiobook, not a commercial. Warm and curious, with a slight smile in the voice. Varied rhythm, gentle emphasis on the surprising details. Same voice, same mood and same distance from the microphone from the first line to the last.
Accent: native Italian from Rome, light and natural, never exaggerated.
Pace: relaxed but lively. Leave a short, clear pause between one line and the next.""",
"falsa":"""# AUDIO PROFILE: A sly, witty Roman woman challenging her friends to spot the lie.
## THE SCENE: An evening chat at a café table in Rome. She has just dealt three cards on the table and she is enjoying the game.
## DIRECTOR'S NOTES
Style: playful, teasing and conspiratorial, warm, completely natural and conversational, like a real person talking, not an announcer, not a commercial. Deliver each statement with the same confidence, so the lie does not stand out. On the reveal, enjoy it.
Accent: native Italian from Rome, light and natural.
Pace: relaxed but lively. Leave a short, clear pause between one line and the next.""",
"quizzone":"""# AUDIO PROFILE: The host of a vintage Italian TV quiz show, live in the studio.
## THE SCENE: A black-and-white TV studio in Rome, 1960s style. The audience is excited and the host loves this game.
## DIRECTOR'S NOTES
Style: warm, charismatic, playful game-show host with a smile in the voice. Natural and human, never shouty, never cartoonish, not a commercial. Build a little suspense on questions, celebrate the right answer with real joy.
Accent: native Italian from Rome, light and natural.
Pace: lively, with clear diction. Leave a short, clear pause between one line and the next."""}
def run(*a): subprocess.run([sys.executable,*a],cwd=L,check=True)
nz=lambda s:re.sub(r"[^a-z0-9]","","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn"))
f0=[f"{R0}/voce.json",f"{R0}/righe.json"]; VE=json.load(open(next(f for f in f0 if os.path.exists(f)),encoding="utf8")); M0=json.load(open(f"{R0}/mix.json"))
assert len(VE)==len(M0["voce"]),(len(VE),len(M0["voce"]))
righe=[P["righe"].get(str(i),r["testo"]) for i,r in enumerate(VE)]; unite=set(P.get("togli",[])); righe=[x for i,x in enumerate(righe) if i not in unite]; vecchie=[i for i in range(len(VE)) if i not in unite]
detto=[x for x in righe]
for a,b in P.get("detto",[]): detto=[x.replace(a,b) for x in detto]
if passo in("tutti","prepara"):
    os.makedirs(D,exist_ok=True)
    for f in("scena.js","stile.css"):
        if os.path.exists(f"{R0}/{f}"): shutil.copy(f"{R0}/{f}",D)
    s=open(f"{D}/scena.js",encoding="utf8").read()
    for a,b in P.get("scena",[]):
        assert a in s,("non c'e' in scena.js:",a); s=s.replace(a,b)
    open(f"{D}/scena.js","w",encoding="utf8").write(s); print("scena pronta",cart)
if passo in("tutti","registra"):
    if not(os.environ.get("RIUSA") and os.path.exists(f"{V}/{vn}.wav")):
        open(f"{V}/{vn}.txt","w").write("\n".join(detto)+"\n"); open(f"{V}/{vn}.stile","w").write(ST[P["stile"]]); run("tools/tts.py",vn,P["voce"])
    open(f"{V}/{vn}.txt","w").write("\n".join(righe)+"\n" if not P.get("detto") else "\n".join(detto)+"\n")
    def storti():   # righe dove l'allineamento ha perso parole (Whisper ne salta qualcuna): buchi dentro la riga o parole schiacciate
        T=json.load(open(f"{V}/{vn}.json")); q=set()
        for u,w in zip(T,T[1:]):
            if u["r"]==w["r"] and w["s"]-u["e"]>.9: q.add(u["r"])
        for i in range(len(T)-2):
            if all(x["e"]-x["s"]<.08 for x in T[i:i+3]): q.add(T[i]["r"])
        return sorted(q)
    ok=False; m=len(detto)//2
    for glo in("",None," ".join(detto)," ".join(detto[m:])," ".join(detto[:m+1])):
        if glo is None: glo=" ".join(detto[max(0,q[0]-1):q[-1]+2]) if q else " ".join(detto[-8:])
        run("tools/align.py",vn+("::"+glo if glo else "")); q=storti()
        try: subprocess.run([sys.executable,"tools/cut.py",vn,"1.0","0.30"],cwd=L,check=True,capture_output=True); ok=True
        except subprocess.CalledProcessError: ok=False
        if ok and not q: break
        print("allineamento da rifare: righe",q,"" if ok else "(taglio non riuscito)")
    assert ok,"il taglio delle righe non riesce"
    if q: print("ATTENZIONE: allineamento ancora storto alle righe",q)
    N=json.load(open(f"{V}/{vn}/righe.json")); assert len(N)==len(righe),(len(N),len(righe))
    k=[(sum(w[2]-w[1] for w in []),0)]; ov=sum(VE[o]["parole"][-1][2]-VE[o]["parole"][0][1] for j,o in enumerate(vecchie) if righe[j]==VE[o]["testo"]); nv=sum(N[j]["parole"][-1][2]-N[j]["parole"][0][1] for j,o in enumerate(vecchie) if righe[j]==VE[o]["testo"])
    vel=min(1.22,max(.92,nv/ov)); print("velocita' %.3f (prima %.1f s, lettura nuova %.1f s)"%(vel,ov,nv)); run("tools/cut.py",vn,f"{vel:.3f}","0.30")
if passo in("tutti","monta"):
    N=json.load(open(f"{V}/{vn}/righe.json")); 
    if P.get("detto"):   # nei sottotitoli resta il testo scritto
        for r,x in zip(N,righe):
            if r["testo"]!=x and len(x.split())==len(r["parole"]): r["parole"]=[[w,a,b] for w,(_,a,b) in zip(x.split(),r["parole"])]; r["testo"]=x
        json.dump(N,open(f"{V}/{vn}/righe.json","w"),ensure_ascii=False,indent=0)
    old=[[ [w[0],v["t"]+w[1],v["t"]+w[2]] for w in r["parole"]] for r,v in zip(VE,M0["voce"])]
    voce=[]; t=None; new=[]
    for j,(o,r) in enumerate(zip(vecchie,N)):
        a,b=r["parole"][0][1],r["parole"][-1][2]
        if j==0: s=old[0][0][1]
        else:
            s=t+max(.17,old[o][0][1]-old[o-1][-1][2])
        x=dict(M0["voce"][o]); x.update(n=vn,r=j,t=round(s-a,3)); x.pop("w",None); voce.append(x); new.append([[w,round(s-a+p,3),round(s-a+q,3)] for w,p,q in r["parole"]]); t=s-a+b
    coda=M0["dur"]-old[-1][-1][2]; dur=round(t+coda,1)
    # ancore: inizio e fine di ogni riga, poi le parole che si scostano piu' di 0,10 s
    A=[(0.,0.)]; C=[]
    for j,o in enumerate(vecchie):
        ow=old[o] if j or not unite else [w for i in range(0,max(unite)+1) for w in old[i]]; nw=new[j]
        if j==0: A.append((nw[-1][2],ow[-1][2]))
        else: A+=[(nw[0][1],ow[0][1]),(nw[-1][2],ow[-1][2])]
        for g,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[nz(w[0]) for w in ow],[nz(w[0]) for w in nw],autojunk=False).get_opcodes():
            if g=="equal": C+=[(nw[j1+u][1],ow[i1+u][1],nw[j1+u][0]) for u in range(i2-i1)]
    A.append((dur,M0["dur"])); A=sorted(set(A)); C0=list(C)
    def f(x,A,k=0):
        q=[p[k] for p in A]; i=max(1,min(len(A)-1,bisect.bisect_right(q,x))); (a0,b0),(a1,b1)=A[i-1],A[i]
        if k: a0,b0,a1,b1=b0,a0,b1,a1
        return b1 if a1-a0<1e-6 else b0+(b1-b0)*(x-a0)/(a1-a0)
    for _ in range(200):
        e=[(abs(f(c[0],A)-c[1]),c) for c in C]; e=[z for z in e if z[0]>.13]
        e=[z for z in e if min(abs(z[1][0]-p[0]) for p in A)>.12 and min(abs(z[1][1]-p[1]) for p in A)>.08]
        if not e: break
        z=max(e)[1]; B=sorted(A+[(z[0],z[1])])
        if any(b[0]-a[0]>1e-6 and not .5<=(b[1]-a[1])/(b[0]-a[0])<=1.9 for a,b in zip(B,B[1:]) if z[0] in(a[0],b[0])): C.remove(z); continue   # le scene non devono ne' correre ne' fermarsi
        A=B
    A=[p for i,p in enumerate(A) if i==0 or p[0]>A[i-1][0]]
    pend=[(b[1]-a[1])/max(1e-6,b[0]-a[0]) for a,b in zip(A,A[1:])]; print("ancore",len(A),"passo delle scene da x%.2f a x%.2f"%(min(pend),max(pend)),"scarto massimo %.2f s"%max(abs(f(c[0],A)-c[1]) for c in C0))
    M=json.loads(json.dumps(M0)); M["voce"]=voce; M["dur"]=dur
    for s in M.get("sfx",[]): s["t"]=round(f(s["t"],A,1),3)
    for m in M.get("musica",[]):
        if m["t"]: m["t"]=round(f(m["t"],A,1),3)
        if "a" in m: m["a"]=round(f(m["a"],A,1),3)
    for b in M.get("musica_buchi",[]): b[0],b[1]=round(f(b[0],A,1),3),round(f(b[1],A,1),3)
    M["apre"]={"vecchie":[w for r in old for w in r],"tabella":[[round(a,3),round(b,3)] for a,b in A],"dur":dur}; json.dump(M,open(f"{D}/mix.json","w"),ensure_ascii=False)
    sh="crea_quizzone.sh" if P["stile"]!="racconto" else ("crea_viaggio.sh" if "VIAGGIO" in open(f"{D}/scena.js").read() else "crea_carta.sh")
    subprocess.run([f"{L}/tools/{sh}",n,P["quartiere"],P["handle"],P["titolo"]],cwd=L,check=True)
    if P["quartiere"] in("CASSIA","EUR TORRINO","ROMA NORD","ACILIA"):   # piu' quartieri insieme (Riccardo, 26/12)
        h=open(f"{D}/index.html",encoding="utf8").read(); h=h.replace("le storie del quartiere, ogni giorno","le storie dei quartieri, ogni giorno"); open(f"{D}/index.html","w",encoding="utf8").write(h)
    run("tools/mix.py",n); print("montato",n,M0["dur"],"->",dur)
