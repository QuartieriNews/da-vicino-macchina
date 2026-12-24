"""fai.py : «Una è falsa» nel formato «La Bocca della Verità», guidato da una scheda.
  python3 fai.py fisse                          battute che non cambiano mai (una volta sola: bocca-fisse, bocca-ahi-1/2/3)
  python3 fai.py testo <lotto> <scheda.json>…   testi di una o piu' puntate insieme: <lotto>-b (la Bocca) e <lotto>-m1/2/3 (le mani)
  python3 fai.py monta <scheda.json>            cartella /home/claude/lab/<nome>  (PROVA=1: voci mute con tempi stimati)
  python3 fai.py didascalia <scheda.json>
Scheda: vedi schede/prova-ostia.json. Mani: 1 ragazzo, 2 professore, 3 nonna. Nelle lapidi «TESTO|parola» = la riga compare su quella parola."""
import json,re,sys,os,shutil,glob,subprocess
import numpy as np, soundfile as sf
Q=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,f"{Q}/../weekend"); import fai as W
L=W.L; V=W.V; QU=W.A["quartieri"]; MA="/home/claude/da-vicino-materiali"; maiu=lambda x:x[0].upper()+x[1:]
FI=dict(giurano="In tre giurano.",mente="Uno mente.",mordo="E al bugiardo, mordo la mano.",mmh="Mmh.",mmmh="Mmmh…",chi="Chi perde la mano?",tre="Tre.",due="Due.",uno="Uno.",vero="Vero.",sapevo="Io lo sapevo già.",occhi="Riguarda i miei occhi.")
AHI="Aaaah! La mano! La mano!"; VOCI={"b":"Algenib",1:"Zubenelgenubi",2:"Rasalgethi",3:"Gacrux"}
STILE={"b":"""# AUDIO PROFILE: the Bocca della Verità, an ancient Roman stone mask, two thousand years old, that bites the hand of liars. Very deep, gravelly, slow male voice from a cave.
## DIRECTOR'S NOTES
Pace: brisk and punchy, short sentences, no long pauses inside a line.
Style: theatrical, dark, amused, dangerous and funny at the same time. Never a commercial. He enjoys scaring people. Leave a clear one-second silence between one line and the next.
""",
1:"# AUDIO PROFILE: a twenty-year-old boy from Rome, cheeky and fast, with his hand inside the Bocca della Verità.\n## DIRECTOR'S NOTES\nStyle: quick, sure of himself, natural; the oath at the end is proud. Accent: native Italian, light Roman cadence.",
2:"# AUDIO PROFILE: a pompous gentleman, about sixty, who loves to give history lessons at dinner. His hand is inside the Bocca della Verità.\n## DIRECTOR'S NOTES\nStyle: self-important, precise, professorial, a little too sure. Accent: native Italian.",
3:"# AUDIO PROFILE: a lively Roman grandmother, about seventy-five, with her hand inside the Bocca della Verità.\n## DIRECTOR'S NOTES\nStyle: warm, delighted, gossipy, proud of her neighbourhood; the oath at the end is firm. Accent: native Italian, Roman cadence."}
SFIN="""The first lines are names of neighbourhoods: each one is a loud, commanding summons. "Uno mente." is low and suspicious. "E al bugiardo, mordo la mano." is threatening, relishing "mordo". "Mmh." and "Mmmh…" are doubtful low hums, the second longer. "Tre." "Due." "Uno." slow countdown. "Vero." is dry and a bit disappointed, because he cannot bite. "Io lo sapevo già." sly; "Riguarda i miei occhi." almost whispered.
Accent: native Italian, slight Roman warmth."""
SB="""Lines ending with a question mark are slow, rising, ironic, as if about to bite. The explanations are proud and quick; the lines that unmask the lie are exasperated and triumphant.
Accent: native Italian, slight Roman warmth."""
SAHI="Suddenly the hand is bitten: a loud, high, comic cartoon scream, then panic. Funny, not dramatic."
nomeq=lambda q:maiu(QU[q][2])+"!"
def scrivi(n,righe,stile,voce): open(f"{V}/{n}.txt","w").write("\n\n".join(righe)+"\n"); open(f"{V}/{n}.stile","w").write(stile); print(f"## {n} ({voce}), {len(righe)} righe, {sum(len(r.split()) for r in righe)} parole"); print("\n".join(righe))
def righe_b(S):
    R=[]
    for i,g in enumerate(S["giuramenti"],1): R.append(W.detto(g["domanda"])); R+=[W.detto(g["perche"])] if i!=S["falsa"] else []
    return R+[W.detto(s["voce"]) for s in S["smentita"]]

def controlla(S):
    G=S["giuramenti"]; assert len(G)==3 and S["falsa"] in(1,2,3) and len(S["smentita"])==2,"servono 3 giuramenti, «falsa» da 1 a 3 e 2 righe di smentita"
    assert W.norm(S["indizio"]) in [W.norm(w) for w in W.detto(G[S["falsa"]-1]["voce"]).split()],"«indizio» deve essere una parola del giuramento falso"
    for g in G+S["smentita"]:
        for r in g["lapide"]+g.get("lapide_perche",[]): assert len(r.split("|")[0])<=24,f"riga di lapide troppo lunga: {r}"
    n=sum(len(W.detto(g["voce"]).split()) for g in G)
    if n>48: print(f"!! i tre giuramenti fanno {n} parole: meglio stare sotto le 45")

def monta(S):
    controlla(S); PR=bool(os.environ.get("PROVA")); pr="prova-" if PR else ""; n=S["nome"]; lo=S["lotto"]; D=f"{L}/{n}"; os.makedirs(f"{D}/assets/font",exist_ok=True); os.makedirs(f"{D}/assets/img",exist_ok=True)
    X=W.Voci(); q=QU[S["quartiere"]]; G=S["giuramenti"]; F=S["falsa"]; MN=[g["mano"] for g in G]; vere=[k for k in S.get("ordine",[1,2,3]) if k!=F]; ORD=vere+[F]; T={}; P={}; mix=[]; boc=[]; t=.36
    def dico(nv,testo,t,g,bocca=False,fx=None):
        r,z=X.trova(nv,W.detto(testo)); w0=z["parole"][0][1]; ini=max(0,t-w0+.02); mix.append(dict(n=pr+nv,r=r,t=round(ini,3),g=g,**({"fx":fx} if fx else {})))
        if bocca: boc.append((f"{V}/{pr}{nv}/{r:02d}.wav",ini))
        return [[w,round(ini+a,3),round(ini+b,3)] for w,a,b in z["parole"]]
    def m(k,testo,g,nv="bocca-fisse",vol=1.0,b=True):
        nonlocal t; T[k]=round(t,3); P[k]=dico(nv,testo,t,vol,b,"caverna" if b else None); t=P[k][-1][2]+g
    lb,lm=f"{lo}-b",lambda k:f"{lo}-m{MN[k-1]}"; Lp=[]
    def righe(rr,k,fissa=False):
        w=P[k]; N=len(rr); out=[]
        for i,x in enumerate(rr):
            s,_,p=x.partition("|")
            if fissa: out.append([s,0]); continue
            j=next((j for j,z in enumerate(w) if p and W.norm(z[0])==W.norm(p)),None)
            if p and j is None: raise SystemExit(f"nella lapide «{x}» la parola «{p}» non c'e' in: {' '.join(z[0] for z in w)}")
            out.append([s,w[j if j is not None else (0 if i==0 else round(i*len(w)/N))][1]])
        return out
    def lap(a,b,r,**k): Lp.append(dict(a=round(a,3),b=round(b,3),r=r,**{"h":{1:190,2:250,3:300}[len(r)],**k}))
    m("nome",nomeq(S["quartiere"]),.07); m("giurano",FI["giurano"],.06); m("mente",FI["mente"],.10); m("mordo",FI["mordo"],.10); schiocco=P["mordo"][-1][2]-.30
    for k in(1,2,3):
        T[f"e{k}"]=round(t,3); t+=.32; m(f"g{k}",G[k-1]["voce"],.04,lm(k),0,False); m(f"mmh{k}",FI["mmmh" if k==F else "mmh"],.0,vol=-1); t-=.12
    T["dom"]=round(t+.05,3); t+=.15; m("chi",FI["chi"],.10)
    for k in("tre","due","uno"): T[k]=round(t,3); m(k,FI[k],0); t=T[k]+.70
    t+=.04
    for k in vere: T[f"r{k}"]=round(t,3); t+=.16; m(f"q{k}",G[k-1]["domanda"],.18,lb); m(f"vero{k}",FI["vero"],.12); m(f"s{k}_",G[k-1]["perche"],.12,lb)
    T[f"r{F}"]=round(t,3); t+=.20; m("qf",G[F-1]["domanda"],.36,lb); T["morso"]=round(t,3); a=dico(f"bocca-ahi-{MN[F-1]}",AHI,t+.10,-1.5); T["fuori"]=round(T["morso"]+1.25,3); t=max(T["fuori"]+.45,t+.10+(a[-1][2]-t)*.66)
    m("s1",S["smentita"][0]["voce"],.06,lb); m("s2",S["smentita"][1]["voce"],.14,lb); T["fin"]=round(t-.12,3); m("sapevo",FI["sapevo"],.10); m("occhi",FI["occhi"],.10); T["zoom"]=round(t,3); DUR=round(round((t+.42)*30)/30,4); T["dur"]=DUR
    B=[w for w in P[f"g{F}"] if W.norm(w[0])==W.norm(S["indizio"])][0]; T["bugia"]=round(B[1]-.05,3)
    # --- le lapidi
    lap(T["nome"]-.06,T["giurano"]-.06,[[q[2].upper(),T["nome"]]]); lap(T["giurano"]-.06,T["mente"]-.06,[["IN TRE",T["giurano"]],["GIURANO",P["giurano"][-1][1]]]); lap(T["mente"]-.06,T["mordo"]-.06,[["UNO MENTE",T["mente"]]],c="rosso"); lap(T["mordo"]-.06,T["e1"]-.02,[["E AL BUGIARDO",T["mordo"]],["MORDO LA MANO",P["mordo"][3][1]]])
    for k in(1,2,3): lap(T[f"g{k}"]-.18,(T[f"e{k+1}"] if k<3 else T["dom"])-.04,righe(G[k-1]["lapide"],f"g{k}"),n=k)
    lap(T["dom"]-.04,T[f"r{ORD[0]}"]-.04,[["CHI MENTE?",T["chi"]]],h=200,c="rosso")
    for i,k in enumerate(vere): lap(T[f"r{k}"]-.04,T[f"s{k}_"]-.02,righe(G[k-1]["lapide"],"",True) if 0 else [[x.split("|")[0],0] for x in G[k-1]["lapide"]],n=k,v=T[f"vero{k}"]); lap(T[f"s{k}_"]-.02,T[f"r{ORD[i+1]}"]-.04,righe(G[k-1]["lapide_perche"],f"s{k}_"),k=1)
    lap(T[f"r{F}"]-.04,T["s1"]-.02,[[x.split("|")[0],0] for x in G[F-1]["lapide"]],n=F,f=round(T["morso"]+.06,3))
    lap(T["s1"]-.02,T["s2"]-.02,righe(S["smentita"][0]["lapide"],"s1"),y=436); lap(T["s2"]-.02,T["fin"]-.02,righe(S["smentita"][1]["lapide"],"s2"),y=436)
    lap(T["sapevo"]-.06,DUR+1,[["IO LO SAPEVO GIÀ",T["sapevo"]],["RIGUARDA I MIEI OCCHI",T["occhi"]]])
    # --- apertura della bocca: volume della sola voce della Bocca, un valore a fotogramma
    NF=int(DUR*30)+2; env=np.zeros(NF)
    for f,ini in boc:
        x,sr=sf.read(f); x=x if x.ndim==1 else x[:,0]
        for i in range(int(len(x)/sr*30)+1):
            z=x[int(i/30*sr):int((i+1)/30*sr)]; j=min(NF-1,int(round(ini*30))+i)
            if len(z): env[j]=max(env[j],float(np.sqrt((z**2).mean())))
    env=np.clip(env/np.percentile(env[env>1e-3],88),0,1)**.75; env=np.maximum(env,np.convolve(env,[.25,.5,.25],"same")*.9)
    open(f"{D}/assets/piano.js","w").write("window.PIANO="+json.dumps(dict(dur=DUR,T=T,falsa=F,mani=MN,ordine=ORD,schiocco=round(schiocco,3),lapidi=Lp,bocca=[round(float(e),2) for e in env]),ensure_ascii=False)+";")
    # --- suoni
    x_=lambda f,t,g,**k:dict(f=f if f.endswith("wav") else f"esperimento-{f}-01.mp3",t=round(max(0,t),3),g=g,**k); v="vento-01.wav"; to="tonfo-01.wav"; bo="botto-01.wav"; tu="tuffo-01.wav"
    fx=[x_("morso",.20,-1),x_("sassi",.28,-10),x_(tu,0,-14),x_(v,T["giurano"]-.1,-10,dur=.6)]+[x_(to,T["giurano"]+.12*i,-9,rate=1.65-.15*i) for i in(1,2,3)]+[x_("brace",T["mente"]-.02,-7),x_("morso",schiocco,-3),x_("sassi",schiocco+.1,-12)]
    for k in(1,2,3): fx+=[x_(v,T[f"e{k}"],-11,dur=.5,rate=1.2),x_("sfrega",T[f"e{k}"]-.02,-9,dur=.6),x_(bo,T[f"e{k}"]+.30,-12),x_("sfrega",T[f"mmh{k}"],-11,dur=.5)]+[x_("tic-01.wav",r[1],-15,rate=.8) for r in next(l for l in Lp if l.get("n")==k)["r"]]
    fx+=[x_("brace",T["bugia"],-15,dur=.6),x_(v,T["dom"],-10,dur=.6),x_("rullo",T["tre"]-.05,-11,dur=2.5,fout=.1)]+[x_("battito-01.wav",T[k],-2) for k in("tre","due","uno")]+[x_(bo,T[k],-7,rate=r) for k,r in(("tre",.8),("due",.9),("uno",1))]
    for k in vere: z=T[f"vero{k}"]; r=T[f"r{k}"]; fx+=[x_(v,r,-11,dur=.5,rate=1.2),x_("sfrega",r,-11,dur=.5),x_(to,z+.02,-3),x_(bo,z+.02,-6),x_("nota-03.wav",z+.06,-11),x_(v,z+.35,-13,dur=.5)]
    M=T["morso"]; r=T[f"r{F}"]; fx+=[x_(v,r,-11,dur=.5,rate=1.2),x_("sfrega",r,-10,dur=.6),x_("riser-01.wav",M-1.6,-9,dur=1.6),x_("morso",M-.03,3),x_(to,M,0),x_("sassi",M+.06,-5),x_("morso",M+.52,-7,rate=1.2),x_(tu,T["fuori"]-.05,-6),x_("blob-01.wav",T["fuori"],-3),x_("vibra-01.wav",T["fuori"]+.15,-14,dur=.8)]
    fx+=[x_(to,T["s1"]+.15,-6),x_("blob-02.wav",T["s1"]+.5,-10),x_("brace",T["sapevo"]-.05,-8),x_("brace",T["occhi"]+.6,-3),x_(tu,T["zoom"]-.25,-6),x_("sfrega",T["zoom"]-.1,-6,dur=.5)]
    json.dump(dict(dur=DUR,target=-14.5,duck=-6,fine=.06,voce=mix,musica=[dict(f="vip-noir-suspense-01.mp3",t=0,a=M,g=-4,da=1.0,fin=.02,fout=.05),dict(f=S.get("musica","vip-basso-giocoso-02.mp3"),t=round(T["fuori"]-.02,3),g=-4,da=S.get("musica_da",.3),fin=.02,fout=.2)],musica_buchi=[[round(T["tre"]-.1,3),round(T["uno"]+.75,3),-9],[P["qf"][-1][2],M,-30]],sfx=sorted(fx,key=lambda s:s["t"])),open(f"{D}/mix.json","w"),ensure_ascii=False,indent=1)
    # --- file della pagina
    im=""
    W.magazzino("x"); IM_=[x for x in subprocess.run(["git","-C",MA,"ls-tree","-r","--name-only",W._M["ref"],"immagini"],capture_output=True,text=True).stdout.split("\n") if re.search(r"/esperimento-bocca-.*\.webp$",x)]
    for f in sorted(IM_):
        k=os.path.basename(f)[18:-5]; 
        if k[0]=="m" and k not in {f"m{z}" for z in MN}|{f"m{MN[F-1]}g"}: continue
        shutil.copy(W.locale(f),f"{D}/assets/img/{k}.webp"); im+=f'<img data-n="{k.replace("-","_")}" src="assets/img/{k}.webp">'
    for f in glob.glob(f"{L}/kit/font/*.woff2"):
        if re.search("cinzel|bowlby|bricolage|oswald|instrument",f): shutil.copy(f,f"{D}/assets/font/")
    if not glob.glob(f"{D}/assets/font/cinzel*"): raise SystemExit("manca il carattere Cinzel: rilanciare ambiente.sh")
    shutil.copy("/home/claude/da-vicino-macchina/perche/kit/gsap.min.js",f"{D}/assets/"); shutil.copy(f"{L}/kit/lab.js",f"{D}/assets/"); shutil.copy(f"{Q}/modello/scena.js",f"{D}/scena.js"); shutil.copy(sys.argv[2],f"{D}/scheda.json")
    if not os.path.exists(f"{D}/assets/grana.png"):
        from PIL import Image
        Image.fromarray(np.clip(np.random.default_rng(3).normal(200,34,(960,540)),0,255).astype("uint8")).resize((1080,1920)).convert("RGB").save(f"{D}/assets/grana.png")
    h=open(f"{Q}/modello/index.html",encoding="utf8").read(); ha=S.get("handle") or q[3]
    if not ha: h=h.replace("<b>Segui @%HANDLE%</b>",f"<b>{maiu(q[2])} da vicino</b>")
    for k,w in dict(DUR=DUR,QUARTIERE=q[0],HANDLE=ha,TITOLO=f"Una è falsa · {q[2]}",IMMAGINI=im).items(): h=h.replace("%"+k+"%",str(w))
    open(f"{D}/index.html","w",encoding="utf8").write(h); subprocess.run([sys.executable,f"{L}/tools/mix.py",D],check=True)
    print(f"{n}: {DUR} s; "+", ".join(f"{k} {T[k]:.1f}" for k in("e1","e2","e3","dom","morso","s1","fin"))+f"; copertina {T['dom']+.9:.1f}")
    if DUR>50: print("!! piu' di 50 secondi: accorciare giuramenti e spiegazioni")

def didascalia(S):
    q=QU[S["quartiere"]]; R=[f"{maiu(q[2])}: tre cose giurate davanti alla Bocca della Verità. Una è falsa.",""]+[f"{i}. {g['didascalia']}" for i,g in enumerate(S["giuramenti"],1)]
    return "\n".join(R+["",S.get("domanda_finale","L'avevi scoperto prima del morso? Scrivilo nei commenti."),"",f"Fonti: {S['fonti']}.","Disegni: Quartieri News.","","#"+re.sub(r"[^a-z]","",W.norm(q[0]))+"davicino #unaefalsa #roma"])

if __name__=="__main__":
    az=sys.argv[1]
    if az=="fisse":
        scrivi("bocca-fisse",[nomeq(k) for k in QU]+list(FI.values()),STILE["b"]+SFIN,VOCI["b"])
        for k in(1,2,3): scrivi(f"bocca-ahi-{k}",[AHI],STILE[k]+"\n"+SAHI,VOCI[k])
        print("-> tts.py, align.py; poi cut.py bocca-fisse 1.2 0.12 0.94 e cut.py bocca-ahi-N 1.12 0.2")
    elif az=="testo":
        lo=sys.argv[2]; SS=[json.load(open(f,encoding="utf8")) for f in sys.argv[3:]]; [controlla(S) for S in SS]; assert all(S["lotto"]==lo for S in SS),"«lotto» diverso nella scheda"
        scrivi(f"{lo}-b",[r for S in SS for r in righe_b(S)],STILE["b"]+SB,VOCI["b"])
        for k in(1,2,3):
            R=[W.detto(g["voce"]) for S in SS for g in S["giuramenti"] if g["mano"]==k]
            if R: scrivi(f"{lo}-m{k}",R,STILE[k],VOCI[k])
        print(f"-> tts.py <nome> <voce> per ognuno; align.py; cut.py {lo}-b 1.28 0.12 0.94; cut.py {lo}-mN 1.15 0.14; verifica_voce.py")
    else:
        S=json.load(open(sys.argv[2],encoding="utf8")); monta(S) if az=="monta" else print(didascalia(S))
