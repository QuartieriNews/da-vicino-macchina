"""voci.py: taglia le letture della Bocca e delle tre mani in clip (voci/bocca/NN.wav + righe.json), calcola la scaletta, scrive mix.json e assets/tempi.js"""
import subprocess, json, os, soundfile as sf, numpy as np
V="/home/claude/lab/voci"; D=f"{V}/bocca"; R6="/home/claude/lab/r6"; os.makedirs(D,exist_ok=True)
# (nome, sorgente, [(da,a)...] = suoni veri misurati sui silenzi della lettura 3.1 del 24/12, testo, durata voluta in s, tono)
C=[("centocelle","b",[(.17,1.86)],"Centocelle!",1.32,.94),("giurano","b",[(2.78,4.36)],"In tre giurano.",1.26,.94),("mente","b",[(5.24,6.75)],"Uno mente.",1.18,.94),
 ("mordo","b",[(7.77,9.15),(9.77,11.14)],"E al bugiardo, mordo la mano.",2.35,.94),("mmh","b",[(12.01,12.57)],"Mmh.",.62,.92),("mmmh","b",[(13.98,15.48)],"Mmmh…",.95,.90),
 ("chi","b",[(16.65,17.94)],"Chi perde la mano?",1.22,.94),("tre","b",[(19.11,19.47)],"Tre.",.46,.94),("due","b",[(20.76,21.46)],"Due.",.62,.94),("uno","b",[(22.63,23.30)],"Uno.",.60,.94),
 ("cento","b",[(24.11,25.27)],"Cento stanze?",1.02,.94),("vero1","b",[(26.25,27.06)],"Vero.",.70,.94),("cellae","b",[(27.74,28.98),(29.64,30.28),(30.54,32.55)],"Centum Cellae: forse, una villa romana enorme.",3.30,.94),
 ("fellini","b",[(33.29,33.91)],"Fellini?",.62,.94),("vero2","b",[(34.90,35.59)],"Vero.",.62,.94),("esterno","b",[(36.23,38.20),(38.49,38.96)],"L'esterno di una casa del film, è qui.",2.10,.94),
 ("papi","b",[(39.75,40.32),(40.79,41.91)],"I papi, contro i Saraceni?",1.62,.94),("forte","b",[(43.05,46.28)],"Il forte è del 1884!",2.70,.94),("mille","b",[(46.70,49.53)],"I Saraceni erano passati mille anni prima!",2.35,.94),
 ("sapevo","b",[(50.21,50.76),(51.19,52.31)],"Io lo sapevo già.",1.45,.94),("occhi","b",[(53.29,55.19)],"Riguarda i miei occhi.",1.62,.94),
 ("h1","h1",[(.38,2.88),(3.16,4.07),(4.53,4.92)],"Centocelle, in latino, vuol dire: cento stanze. Giuro!",3.45,1),("h2","h2",[(.26,3.60),(3.90,6.11),(6.51,7.05)],"Il Forte Prenestino l'hanno costruito i papi. Per difendersi dai Saraceni. Lo giuro.",5.05,1),
 ("ahi","h2",[(7.85,10.34)],"Aaaah! La mano! La mano!",2.35,1.04),("h3","h3",[(.26,4.87),(5.03,5.89)],"Fellini, a Tor de' Schiavi, ci ha girato una scena de La dolce vita. Lo giuro!",4.75,1)]
PRE,POST,GIU=.035,.075,.11   # aria prima e dopo ogni suono, pausa tra i pezzi: mai tagliare dentro una parola
from faster_whisper import WhisperModel
import difflib,re,unicodedata
WM=WhisperModel("medium",device="cpu",compute_type="int8",cpu_threads=2)
NO=lambda s:re.sub(r"[^a-z0-9]","","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn"))
def parole(f,txt,d):
    """tempi parola per parola della clip finita; dove la trascrizione non coincide si divide lo spazio in proporzione alle lettere"""
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-af","adelay=250,apad=pad_dur=0.6","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
    g,_=WM.transcribe(x,language="it",word_timestamps=True,beam_size=5,condition_on_previous_text=False,initial_prompt=txt); H=[(NO(w.word),w.start-.25,w.end-.25) for q in g for w in q.words]; ws=txt.split(); A=[NO(w) for w in ws]; T=[None]*len(ws)
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,[h[0] for h in H],autojunk=False).get_opcodes():
        if tag=="equal":
            for k in range(i2-i1): T[i1+k]=(H[j1+k][1],H[j1+k][2])
    i=0
    while i<len(T):
        if T[i] is None:
            j=i
            while j<len(T) and T[j] is None: j+=1
            a=T[i-1][1] if i else .03; b=T[j][0] if j<len(T) else d-.05; L=[max(1,len(A[k])) for k in range(i,j)]; c=a; b=max(b,a+.05*(j-i))
            for k in range(i,j): e=c+(b-a)*L[k-i]/sum(L); T[k]=(c,e); c=e
            i=j
        else: i+=1
    ok=sum(t is not None for t in T); return [[w,round(max(0,min(d,a)),3),round(max(.02,min(d,b)),3)] for w,(a,b) in zip(ws,T)]," ".join(h[0] for h in H)
righe=[]; du={}; pa={}
for k,(n,s,tr,txt,vd,to) in enumerate(C):
    x,sr=sf.read(f"{V}/bocca-{s}.wav"); y=[]
    for a,b in tr:
        q=x[int(max(0,a-PRE)*sr):int((b+POST)*sr)].copy(); f=int(.008*sr); q[:f]*=np.linspace(0,1,f); q[-f*6:]*=np.linspace(1,0,f*6); y+=[q,np.zeros(int((GIU-.05)*sr))]
    y=np.concatenate(y[:-1]); tp=min(1.36,max(1.0,len(y)/sr/vd)); sf.write("/tmp/q.wav",y,sr); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/q.wav","-af",f"rubberband=tempo={tp}:pitch={to}:formant=shifted","-ar","48000",f"{D}/{k:02d}.wav"],check=True)
    d=sf.info(f"{D}/{k:02d}.wav").duration; P,sent=parole(f"{D}/{k:02d}.wav",txt,d); print(f"{k:2d} {n:10s} {d:.2f}s x{tp:.2f} | {sent}")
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
