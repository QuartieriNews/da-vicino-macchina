"""voce_provvisoria.py [data] [quartieri...] : (solo laboratorio) voci di Tutti al campo con un programma gratuito che gira in locale (Kokoro, voce if_sara, licenza Apache 2.0).
Serve a montare i reel finche' la voce romana (Gemini 3.8 Live) non si raggiunge. Scrive voci/<voce>/NN.wav + righe.json nel lab e segna la voce in piano/voci-provvisorie.txt.
Un reel con una voce di quell'elenco non entra mai nel pacco (datati.py) e la voce vera la sostituisce (kit_scheda.py lotto campo, poi carica).
Una volta: pip install kokoro-onnx; modello in /home/claude/ttslib (github.com/thewh1teagle/kokoro-onnx, model-files-v1.0)."""
import glob,json,os,re,shutil,subprocess,sys,numpy as np,soundfile as sf
Q="/home/claude/da-vicino-macchina/formati-nuovi"; V="/home/claude/lab/voci"; T="/home/claude/ttslib"; EL=f"{Q}/piano/voci-provvisorie.txt"
sys.path.insert(0,f"{Q}/calcio-campo"); os.environ.setdefault("PROVA",""); import importlib.util
sp=importlib.util.spec_from_file_location("campo",f"{Q}/calcio-campo/fai.py"); C=importlib.util.module_from_spec(sp); sp.loader.exec_module(C); W=C.W
from kokoro_onnx import Kokoro
K=Kokoro(f"{T}/kokoro-v1.0.onnx",f"{T}/voices-v1.0.bin"); MEM={}
def pezzo(t,vel):
    if (t,vel) not in MEM:
        x,sr=K.create(t,voice="if_sara",speed=vel,lang="it"); a=np.abs(x)>.012*max(1e-6,np.abs(x).max()/.5); i=np.flatnonzero(a); x=x[max(0,i[0]-int(.03*sr)):i[-1]+int(.07*sr)]; MEM[t,vel]=(x,sr)
    return MEM[t,vel]
def riga(t,vel,tono,out):
    """una frase alla volta (si taglia ai punti), poi il tono; i tempi delle parole sono in proporzione alle lettere"""
    P=[]; Y=[]; c=0
    for fr in re.findall(r"[^.!?]+[.!?]*",t):
        fr=fr.strip()
        if not fr: continue
        x,sr=pezzo(fr,vel); d=len(x)/sr; w=fr.split(); L=[len(re.sub(r"\W","",z))+1.2+(2.2 if z[-1]=="," else 0) for z in w]; s=c+.03; u=(d-.10)/sum(L)
        for z,l in zip(w,L): P.append([z,round(s,3),round(s+u*(l-(2 if z[-1]=="," else 0)),3)]); s+=u*l
        Y+=[x,np.zeros(int(.16*sr))]; c+=d+.16
    y=np.concatenate(Y[:-1]); sf.write("/tmp/vp.wav",y,sr); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/vp.wav","-af",f"rubberband=pitch={tono},loudnorm=I=-17:TP=-2,aresample=48000",out],check=True)
    assert [p[0] for p in P]==t.split(),(t,P); return dict(testo=t,dur=round(sf.info(out).duration,3),parole=P)
def voce(n,righe,vel,tono):
    D=f"{V}/{n}"; shutil.rmtree(D,ignore_errors=True); os.makedirs(D); R=[riga(t,vel,tono,f"{D}/{i:02d}.wav") for i,t in enumerate(righe)]; json.dump(R,open(f"{D}/righe.json","w"),ensure_ascii=False,indent=0); print(n,len(R),"righe",round(sum(r["dur"] for r in R),1),"s",flush=True)
def segna(nn):
    s=set(open(EL,encoding="utf8").read().split()) if os.path.exists(EL) else set(); open(EL,"w",encoding="utf8").write("\n".join(sorted(s|set(nn)))+"\n")
if __name__=="__main__":
    data=sys.argv[1] if len(sys.argv)>1 else ""; qq=sys.argv[2:]; nn=[]
    if not os.path.exists(f"{Q}/voci/{C.VK}.json"): voce(C.VK,C.frasi_k(),1.05,1.28); nn.append(C.VK)
    for p in sorted(glob.glob(f"{Q}/calcio-campo/schede/20*.json")):
        S=json.load(open(p,encoding="utf8"))
        if data not in os.path.basename(p) or qq and S["quartiere"] not in qq or os.path.exists(f"{Q}/voci/{S['voce']}.json"): continue
        voce(S["voce"],[W.piatto(W.detto(x)) for _,x in C.battute(S)[1]],1.12,.86); nn.append(S["voce"])
    segna(nn); print("poi: kit_scheda.py carica",*nn)
