"""voci.py: taglia le letture della Bocca e delle tre mani in clip (voci/bocca/NN.wav + righe.json), calcola la scaletta, scrive mix.json e assets/tempi.js"""
import subprocess, json, os, soundfile as sf, numpy as np
V="/home/claude/lab/voci"; D=f"{V}/bocca"; R6="/home/claude/lab/r6"; os.makedirs(D,exist_ok=True)
al={n:json.load(open(f"{V}/bocca-{n}.json")) for n in("b","h1","h2","h3")}
# (nome, sorgente, [(da,a)...], testo, tempo, tono)
C=[("centocelle","b",[(0,1.40)],"Centocelle!",1.16,.94),("giurano","b",[(2.30,3.78)],"In tre giurano.",1.28,.94),("mente","b",[(4.70,6.02)],"Uno mente.",1.22,.94),
 ("mordo","b",[(6.86,8.05),(8.40,10.10)],"E al bugiardo, mordo la mano.",1.32,.94),("mmh","b",[(11.10,11.86)],"Mmh.",1.1,.92),("mmmh","b",[(12.98,13.74)],"Mmmh…",.95,.90),
 ("chi","b",[(14.75,16.36)],"Chi perde la mano?",1.24,.94),("tre","b",[(17.25,17.92)],"Tre.",1.1,.94),("due","b",[(18.70,19.42)],"Due.",1.1,.94),("uno","b",[(20.26,20.88)],"Uno.",1.1,.94),
 ("cento","b",[(23.18,24.14)],"Cento stanze?",1.2,.94),("vero1","b",[(24.68,25.14)],"Vero.",1.0,.94),("cellae","b",[(25.68,29.86)],"Centum Cellae: forse, una villa romana enorme.",1.36,.94),
 ("fellini","b",[(30.65,31.28)],"Fellini?",1.1,.94),("vero2","b",[(31.88,32.35)],"Vero.",1.0,.94),("esterno","b",[(33.14,35.33)],"L'esterno di una casa del film, è qui.",1.28,.94),
 ("papi","b",[(36.15,37.98)],"I papi, contro i Saraceni?",1.12,.94),("forte","b",[(38.50,41.86)],"Il forte è del 1884!",1.28,.94),("mille","b",[(42.22,45.06)],"I Saraceni erano passati mille anni prima!",1.28,.94),
 ("sapevo","b",[(45.80,46.76)],"Io lo sapevo già.",1.12,.94),("occhi","b",[(47.36,48.93)],"Riguarda i miei occhi.",1.12,.94),
 ("h1","h1",[(0,3.50)],"Centocelle, in latino, vuol dire: cento stanze. Giuro!",1.10,1),("h2","h2",[(0,2.80),(3.08,4.94),(5.40,5.92)],"Il Forte Prenestino l'hanno costruito i papi. Per difendersi dai Saraceni. Lo giuro.",1.15,1),
 ("ahi","h2",[(7.18,10.18)],"Aaaah! La mano! La mano!",1.12,1.04),("h3","h3",[(1.62 if 0 else .96,6.12),(6.44,7.39)],"Fellini, a Tor de' Schiavi, ci ha girato una scena de La dolce vita. Lo giuro!",1.20,1)]
righe=[]; du={}; pa={}
for k,(n,s,tr,txt,tp,to) in enumerate(C):
    x,sr=sf.read(f"{V}/bocca-{s}.wav"); y=[]
    for a,b in tr:
        q=x[int(a*sr):int(b*sr)].copy(); f=int(.008*sr); q[:f]*=np.linspace(0,1,f); q[-f*3:]*=np.linspace(1,0,f*3); y+=[q,np.zeros(int(.09*sr))]
    y=np.concatenate(y[:-1]); sf.write("/tmp/q.wav",y,sr); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/q.wav","-af",f"rubberband=tempo={tp}:pitch={to}:formant=shifted","-ar","48000",f"{D}/{k:02d}.wav"],check=True)
    d=sf.info(f"{D}/{k:02d}.wav").duration
    def mp(t):
        acc=0
        for a,b in tr:
            if t<=a: return acc/tp
            if t<=b: return (acc+t-a)/tp
            acc+=b-a+.09
        return (acc-.09)/tp
    ws=txt.split(); P=[]
    if n in("cellae","forte","mille","esterno","papi","h1","h2","h3","occhi","sapevo","mordo","chi"):
        S=[w for w in al[s] if any(a-.3<=(w["s"]+w["e"])/2<=b+.3 for a,b in tr)]
        if n=="cellae": S=[dict(w="Centum",s=25.71,e=26.35),dict(w="Cellae:",s=26.35,e=27.05)]+[w for w in S if w["s"]>27.3]
        if n=="mordo": S=S[:6]
        if n=="chi":
            c=[14.79,15.05,15.55,15.72,16.33]; S=[dict(s=c[i],e=c[i+1]) for i in range(4)]
        if len(S)!=len(ws): print("!!",n,len(S),len(ws),[w.get('w') for w in S])
        P=[[w,round(mp(S[i]["s"]),3),round(mp(S[i]["e"]),3)] for i,w in enumerate(ws)] if len(S)==len(ws) else []
    if not P:
        L=[len(w)+1 for w in ws]; c=0
        for w,l in zip(ws,L): P.append([w,round(c/sum(L)*d,3),round((c+l)/sum(L)*d,3)]); c+=l
    righe.append(dict(testo=txt,dur=round(d,3),parole=P)); du[n]=d; pa[n]=P
json.dump(righe,open(f"{D}/righe.json","w"),ensure_ascii=False,indent=1); I={c[0]:k for k,c in enumerate(C)}
# ---- scaletta
T={}; t=.36
def m(n,g=.06):
    global t
    T[n]=round(t,3); t+=du[n]+g
m("centocelle",.07); m("giurano",.06); m("mente",.10); m("mordo",.10)
T["e1"]=round(t,3); t+=.32; m("h1",.04); m("mmh",-.22)
T["e2"]=round(t,3); t+=.36; m("h2",.04); m("mmmh",-.25)
T["e3"]=round(t,3); t+=.36; m("h3",.04); T["mmh3"]=round(t,3); t+=du["mmh"]-.15
T["dom"]=round(t,3); t+=.10; m("chi",.10); T["tre"]=round(t,3); t+=.70; T["due"]=round(t,3); t+=.70; T["uno"]=round(t,3); t+=.74
T["r1"]=round(t,3); t+=.16; m("cento",.18); m("vero1",.12); m("cellae",.10)
T["r3"]=round(t,3); t+=.16; m("fellini",.18); m("vero2",.12); m("esterno",.12)
T["r2"]=round(t,3); t+=.20; m("papi",.36); T["morso"]=round(t,3); T["ahi"]=round(t+.10,3); t+=.10+du["ahi"]*.66; T["fuori"]=round(T["morso"]+1.25,3)
m("forte",.06); m("mille",.14); T["fin"]=round(t-.12,3); m("sapevo",.10); m("occhi",.10); T["zoom"]=round(t,3); dur=round((t+.42)*30)/30; T["dur"]=round(dur,4)
W=lambda n,p:next(w[1] for w in pa[n] if w[0].lower().startswith(p)); T["bugia"]=round(T["h2"]+W("h2","papi")-.05,3); T["bugia2"]=round(T["h2"]+W("h2","saraceni")+.05,3)
seq=[n for n in T if n in I]; vo=[dict(n="bocca",r=I[n],t=T[n]) for n in seq]+[dict(n="bocca",r=I["mmh"],t=T["mmh3"],muta=0)]
for v in vo:
    if C[v["r"]][1]=="b": v["fx"]="caverna"
    v["g"]=1.0 if C[v["r"]][1]=="b" else 0
    if C[v["r"]][0]=="ahi": v["g"]=-1.5
    if C[v["r"]][0] in("mmh","mmmh"): v["g"]=-1
X=lambda f,t,g,**k:dict(f=f,t=round(t,3),g=g,**k); fx=[X("morso.wav",.20,-1),X("sassi.wav",.28,-10),X("tuffo.wav",0,-14)]
fx+=[X("vento.wav",T["giurano"]-.1,-10,dur=.6),X("tonfo.wav",T["giurano"]+.12,-9,rate=1.5),X("tonfo.wav",T["giurano"]+.24,-9,rate=1.35),X("tonfo.wav",T["giurano"]+.36,-9,rate=1.2),X("brace.wav",T["mente"]-.02,-7),X("morso.wav",T["mordo"]+du["mordo"]-.30,-3),X("sassi.wav",T["mordo"]+du["mordo"]-.2,-12)]
for k in(1,2,3): fx+=[X("vento.wav",T[f"e{k}"],-11,dur=.5,rate=1.2),X("sfrega.wav",T[f"e{k}"]-.02,-9,dur=.6),X("botto.wav",T[f"e{k}"]+.30,-12)]
for n in("h1","h2","h3"): fx+=[X("tic.wav",T[n]+w[1],-17,rate=.7+.05*(i%4)) for i,w in enumerate(pa[n]) if len(w[0])>2]
fx+=[X("brace.wav",T["bugia"],-15,dur=.6),X("sfrega.wav",T["mmh"],-12,dur=.5),X("sfrega.wav",T["mmmh"],-10,dur=.8,rate=.8),X("sfrega.wav",T["mmh3"],-12,dur=.5)]
fx+=[X("vento.wav",T["dom"],-10,dur=.6),X("rullo.wav",T["tre"]-.05,-11,dur=2.5,fout=.1)]+[X("battito.wav",T[n],-2) for n in("tre","due","uno")]+[X("botto.wav",T[n],-7,rate=r) for n,r in(("tre",.8),("due",.9),("uno",1))]
for r,v in(("r1","vero1"),("r3","vero2")): fx+=[X("vento.wav",T[r],-11,dur=.5,rate=1.2),X("sfrega.wav",T[r],-11,dur=.5),X("tonfo.wav",T[v]+.02,-3),X("botto.wav",T[v]+.02,-6),X("nota3.wav",T[v]+.06,-11),X("vento.wav",T[v]+.35,-13,dur=.5)]
fx+=[X("vento.wav",T["r2"],-11,dur=.5,rate=1.2),X("sfrega.wav",T["r2"],-10,dur=.6),X("riser.wav",T["morso"]-1.6,-9,dur=1.6),X("morso.wav",T["morso"]-.03,3),X("tonfo.wav",T["morso"],0),X("sassi.wav",T["morso"]+.06,-5),X("morso.wav",T["morso"]+.52,-7,rate=1.2),X("tuffo.wav",T["fuori"]-.05,-6),X("blob1.wav",T["fuori"],-3),X("vibra.wav",T["fuori"]+.15,-14,dur=.8)]
fx+=[X("tonfo.wav",T["forte"]+.15,-6),X("blob2.wav",T["forte"]+.5,-10),X("brace.wav",T["sapevo"]-.05,-8),X("brace.wav",T["occhi"]+.6,-3),X("tuffo.wav",T["zoom"]-.25,-6),X("sfrega.wav",T["zoom"]-.1,-6,dur=.5)]
M=dict(dur=T["dur"],target=-14.5,duck=-6,fine=.06,voce=vo,musica=[dict(f="vip-noir-suspense-01.mp3",t=0,a=T["morso"],g=-4,da=1.0,fin=.02,fout=.05),dict(f="vip-basso-giocoso-02.mp3",t=T["fuori"]-.02,g=-4,da=.3,fin=.02,fout=.2)],musica_buchi=[[T["tre"]-.1,T["uno"]+.75,-9],[T["papi"]+du["papi"],T["morso"],-30]],sfx=fx)
json.dump(M,open(f"{R6}/mix.json","w"),ensure_ascii=False,indent=1)
T["du"]={k:round(v,3) for k,v in du.items()}; T["pa"]=pa; open(f"{R6}/assets/tempi.js","w").write("window.TT="+json.dumps(T,ensure_ascii=False)+";")
print("durata",T["dur"]); print({k:v for k,v in T.items() if k not in("du","pa")})
# ---- apertura della bocca: volume della sola voce della Bocca, fotogramma per fotogramma
N=int(T["dur"]*30)+2; env=np.zeros(N)
for v in vo:
    if C[v["r"]][1]!="b": continue
    x,sr=sf.read(f"{D}/{v['r']:02d}.wav"); x=x if x.ndim==1 else x[:,0]
    for i in range(int(len(x)/sr*30)+1):
        q=x[int(i/30*sr):int((i+1)/30*sr)]
        if len(q): env[min(N-1,int(round(v["t"]*30))+i)]=max(env[min(N-1,int(round(v["t"]*30))+i)],float(np.sqrt((q**2).mean())))
env=np.clip(env/np.percentile(env[env>1e-3],88),0,1)**.75; env=np.maximum(env,np.convolve(env,[.25,.5,.25],"same")*.9)
open(f"{R6}/assets/voce.js","w").write("window.VOCE="+json.dumps([round(float(e),2) for e in env])+";")
