"""voci.py: taglia le voci della nonna e del ragazzino, calcola la scaletta di «Tutti al campo», scrive mix.json e assets/tempi.js"""
import subprocess, json, os, soundfile as sf, numpy as np
V="/home/claude/lab/voci"; D=f"{V}/campo"; R7="/home/claude/lab/r7"; os.makedirs(D,exist_ok=True); al={n:json.load(open(f"{V}/campo-{n}.json")) for n in("n","k")}
C=[("aho","n",[(0,.75)],"Ahó!",1.08,1),("stadio","n",[(.76,3.16)],"Centocelle nun è 'no stadio!",1.12,1),("buco","n",[(3.72,5.86)],"'A prossima vorta, v'a buco!",1.08,1),("arcampo","n",[(6.45,7.50)],"Ar campo!",1.05,1),("domenica","n",[(7.96,10.22)],"Domenica, ce so' tre partite.",1.15,1),
 ("p1","n",[(10.64,14.22),(14.46,16.66)],"Undici e mezza. Casal Barriera, Villa Adriana. Via Felice de Andreis.",1.22,1),("p2","n",[(17.18,19.97),(20.24,22.60)],"Due e mezza. Magnitudo, Villalba. Via di Centocelle, cento.",1.22,1),("p3","n",[(22.97,23.86),(24.18,25.78),(25.95,26.82),(27.04,28.38)],"E alle tre. Spes Mundial, Lanuvio. Via Galatea.",1.19,1),
 ("fila","n",[(28.99,29.56),(29.69,31.06)],"Io? Sto 'n prima fila!",1.10,1),("quale","n",[(31.48,32.08),(32.32,33.32)],"E te, a quale vai?",1.10,1),
 ("scusi","k",[(0,.94)],"Scusi, signo'!",1.0,1.10),("ndo","k",[(1.46,2.42)],"E 'ndo giocamo?",1.0,1.10),("lei","k",[(2.92,3.84)],"E lei ce viene?",1.0,1.10)]
righe=[];du={};pa={}
for k,(n,s,tr,txt,tp,to) in enumerate(C):
    x,sr=sf.read(f"{V}/campo-{s}.wav"); y=[]
    for a,b in tr:
        q=x[int(a*sr):int(b*sr)].copy(); f=int(.008*sr); q[:f]*=np.linspace(0,1,f); q[-f*3:]*=np.linspace(1,0,f*3); y+=[q,np.zeros(int(.07*sr))]
    y=np.concatenate(y[:-1]); sf.write("/tmp/q.wav",y,sr); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/q.wav","-af",f"rubberband=tempo={tp}:pitch={to}:formant=shifted","-ar","48000",f"{D}/{k:02d}.wav"],check=True); d=sf.info(f"{D}/{k:02d}.wav").duration
    def mp(t):
        acc=0
        for a,b in tr:
            if t<=a: return acc/tp
            if t<=b: return (acc+t-a)/tp
            acc+=b-a+.07
        return (acc-.07)/tp
    ws=txt.split(); S=[w for w in al[s] if any(a-.1<=(w["s"]+w["e"])/2<=b+.1 for a,b in tr)]
    if len(S)==len(ws): P=[[w,round(mp(S[i]["s"]),3),round(mp(S[i]["e"]),3)] for i,w in enumerate(ws)]
    else:
        print("!!",n,len(S),len(ws),[w["w"] for w in S]); L=[len(w)+1 for w in ws]; c=0; P=[]
        for w,l in zip(ws,L): P.append([w,round(c/sum(L)*d,3),round((c+l)/sum(L)*d,3)]); c+=l
    righe.append(dict(testo=txt,dur=round(d,3),parole=P)); du[n]=d; pa[n]=P
json.dump(righe,open(f"{D}/righe.json","w"),ensure_ascii=False,indent=1); I={c[0]:k for k,c in enumerate(C)}; T={}; t=.42
def m(n,g=.06):
    global t
    T[n]=round(t,3); t+=du[n]+g
m("aho",.02); m("stadio",.06); m("scusi",.10); m("buco",.10); m("ndo",.16); m("arcampo",.12); m("domenica",.12)
T["f1"]=round(t,3); t+=.10; m("p1",.10); T["f2"]=round(t,3); t+=.10; m("p2",.10); T["f3"]=round(t,3); t+=.10; m("p3",.22); m("lei",.12); m("fila",.10); m("quale",.16); T["palla"]=round(t,3); t+=.42; T["dur"]=round(round(t*30)/30,4)
seq=[n for n in T if n in I]; vo=[dict(n="campo",r=I[n],t=T[n],g=(-2.5 if C[I[n]][1]=="k" else 1),**(dict(fx="cortile") if C[I[n]][1]=="k" else {})) for n in seq]
X=lambda f,t,g,**k:dict(f=f,t=round(t,3),g=g,**k)
fx=[X("vetro.wav",.03,1),X("pallonata.wav",.03,0),X("gomma.wav",.62,-13),X("sassi.wav",.4,-15),X("rondini.wav",1.5,-17),X("blob3.wav",.12,-12),X("vento.wav",T["buco"]-.1,-13,dur=.5),X("nota3.wav",T["buco"]+pa["buco"][3][1],-14,rate=1.5),X("vento.wav",T["arcampo"]-.08,-11,dur=.5),X("botto.wav",T["arcampo"]+.05,-4),X("tonfo.wav",T["arcampo"]+.05,-6),X("boato.wav",T["arcampo"]+.05,-13)]
for k in(1,2,3): fx+=[X("carta.wav",T[f"f{k}"]-.16,-9,rate=1.1),X("manata.wav",T[f"f{k}"],0),X("scotch.wav",T[f"f{k}"]+.22,-12),X("botto.wav",T[f"f{k}"]+.01,-12)]
fx+=[X("boato.wav",T["fila"]+.45,-9),X("blob1.wav",T["fila"]+.35,-8)]+[X("tic.wav",T["quale"]+.15+i*.22,-9,rate=.8+.15*i) for i in range(3)]+[X("vento.wav",T["palla"]-.12,-3,dur=.55,rate=.9),X("riser.wav",T["palla"]-.5,-13,da=.7,dur=.85),X("rondini.wav",T["p2"],-22)]
M=dict(dur=T["dur"],target=-14.5,duck=-6,fine=.03,voce=vo,musica=[dict(f="vip-swing-giocoso-02.mp3",t=T["arcampo"]+.02,g=-3,da=.35,fin=.02,fout=.06)],musica_buchi=[[T["palla"]-.02,T["dur"],-14]],sfx=fx)
json.dump(M,open(f"{R7}/mix.json","w"),ensure_ascii=False,indent=1); T["du"]={k:round(v,3) for k,v in du.items()}; T["pa"]=pa; open(f"{R7}/assets/tempi.js","w").write("window.TT="+json.dumps(T,ensure_ascii=False)+";"); print({k:v for k,v in T.items() if k not in("du","pa")})
