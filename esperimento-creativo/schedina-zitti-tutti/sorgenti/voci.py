"""voci.py: taglia le voci di «Zitti tutti!» (nonno, nonna, radio), calcola la scaletta, scrive mix.json e assets/tempi.js"""
import subprocess, json, os, soundfile as sf, numpy as np
V="/home/claude/lab/voci"; D=f"{V}/sched"; R8="/home/claude/lab/r8"; os.makedirs(D,exist_ok=True); al={n:json.load(open(f"{V}/sched-{n}.json")) for n in "onrd"}
RA=1.38
C=[("zitti","o",[(0,1.36)],"Zitti tutti!",1.10),("parla","o",[(1.82,3.60)],"Parla Montesacro!",1.22),("fredda","n",[(0,1.49)],"Ma se fredda 'a pasta!",1.16),
 ("r1","r",[(.05,1.30),(1.48,2.14)],"Futbol Montesacro: due a uno!",RA-.10),("daje","o",[(4.30,5.28)],"Daje!",1.05),
 ("r2","r",[(3.92,4.57),(4.74,5.50),(5.77,6.52),(6.68,7.40),(7.76,8.35),(8.51,9.25)],"Bertoni, uno a zero. Nomentano, due a uno. Talenti, tre a zero!",RA),("quattro","o",[(5.91,8.31)],"Quattro vittorie fori casa!",1.28),
 ("r3","d",[(0,.70),(.88,1.99),(2.20,4.20)],"Derby! Gorilla due, Cinquestellesport due!",RA),("gorilla","n",[(1.99,2.81),(3.17,3.81)],"Er Gorilla? E 'ndo sta?",1.16),
 ("r4","r",[(15.07,16.40),(17.28,17.76)],"La Sbofarda, tre, zero!",RA-.06),("dorce","n",[(4.46,5.39),(5.76,6.25),(6.62,7.31)],"'A Sbofarda? E ch'è, 'n dorce?",1.18),
 ("r5","r",[(18.36,19.20),(19.38,20.80),(20.98,22.10)],"Calcio a cinque: Eventi Futsal cinque, Santa Severa sei!",RA),("undici","o",[(9.05,10.50)],"Undici gol!",1.16),
 ("r6","r",[(22.73,23.90),(24.06,25.45)],"Promozione femminile: Ledesma, due a due!",RA),("brave","n",[(8.02,8.57),(8.90,9.76)],"Brave, 'e regazze!",1.14),
 ("r7","r",[(26.16,27.05),(27.21,27.88),(28.14,31.03),(31.20,32.21)],"Pari il Fidene, uno a uno. Perdono Salaria, Tirreno Sansa, T-Calcio e Gesù Operaio.",RA+.03),("rifanno","o",[(11.21,13.11)],"'A prossima se rifanno!",1.24),
 ("squadra","o",[(13.85,15.56),(15.86,16.87)],"E 'a squadra tua, ch'ha fatto?",1.22),("magna","n",[(10.37,10.95),(11.31,12.0)],"Allora, se magna?",1.10),("att","r",[(32.79,33.55)],"Attenzione!",1.15)]
righe=[];du={};pa={}; rms=lambda x: np.sqrt((x[np.abs(x)>.01]**2).mean())
LIV={n:rms(sf.read(f"{V}/sched-{n}.wav")[0]) for n in "onrd"}
for k,(n,s,tr,txt,tp) in enumerate(C):
    x,sr=sf.read(f"{V}/sched-{s}.wav"); x=x*(.09/LIV[s]); y=[]; pz=.045 if s in "rd" else .07
    for a,b in tr:
        q=x[int(a*sr):int(b*sr)].copy(); f=int(.008*sr); q[:f]*=np.linspace(0,1,f); q[-f*3:]*=np.linspace(1,0,f*3); y+=[q,np.zeros(int(pz*sr))]
    y=np.concatenate(y[:-1]); sf.write("/tmp/q.wav",y,sr,subtype="FLOAT"); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/q.wav","-af",f"rubberband=tempo={tp}:formant=preserved","-ar","48000",f"{D}/{k:02d}.wav"],check=True); d=sf.info(f"{D}/{k:02d}.wav").duration
    def mp(t):
        acc=0
        for a,b in tr:
            if t<=a: return acc/tp
            if t<=b: return (acc+t-a)/tp
            acc+=b-a+pz
        return (acc-pz)/tp
    ws=txt.split(); S=[w for w in al[s] if any(a-.1<=(w["s"]+w["e"])/2<=b+.1 for a,b in tr)]
    if len(S)==len(ws): P=[[w,round(mp(S[i]["s"]),3),round(mp(S[i]["e"]),3)] for i,w in enumerate(ws)]
    else:
        print("!!",n,len(S),len(ws),[w["w"] for w in S]); L=[len(w)+1 for w in ws]; c=0; P=[]
        for w,l in zip(ws,L): P.append([w,round(c/sum(L)*d,3),round((c+l)/sum(L)*d,3)]); c+=l
    righe.append(dict(testo=txt,dur=round(d,3),parole=P)); du[n]=d; pa[n]=P
json.dump(righe,open(f"{D}/righe.json","w"),ensure_ascii=False,indent=1); I={c[0]:k for k,c in enumerate(C)}; T={}; t=.10
def m(n,g=.06):
    global t
    T[n]=round(t,3); t+=du[n]+g
m("zitti",.0); m("parla",.0); m("fredda",.06); m("r1",-.06); m("daje",-.14); m("r2",-.02); m("quattro",.04); m("r3",.0); m("gorilla",.06); m("r4",.0); m("dorce",.08); m("r5",-.04); m("undici",.02); m("r6",.0); m("brave",.04); m("r7",.02); m("rifanno",.06); m("squadra",.34); m("magna",.12); T["toc"]=round(t-.10,3); t+=.52; m("att",.0); T["dur"]=round(round(t*30)/30,4)
seq=[n for n in T if n in I]; vo=[dict(n="sched",r=I[n],t=T[n],g=(0 if C[I[n]][1] in "rd" else 1.5 if n in("zitti","daje") else .8),**(dict(fx="radiolina") if C[I[n]][1] in "rd" else {})) for n in seq]
X=lambda f,t,g,**k:dict(f=f,t=round(t,3),g=g,**k); W=lambda n,i:T[n]+pa[n][i][1]
RIGHE=[("r1",0,1.30),("r2",0,.62),("r2",4,.62),("r2",8,.62),("r3",1,1.15),("r4",0,1.0),("r5",3,1.5),("r6",2,.95),("r7",2,.62),("r7",7,.40),("r7",8,.46),("r7",10,.40),("r7",12,.55)]
T["righe"]=[[round(W(n,i),3),d] for n,i,d in RIGHE]
fx=[X("sbam.wav",0,2),X("piatto.wav",W("fredda",0)+.02,-7),X("piatto.wav",W("dorce",2)+.12,-9),X("zampa.wav",T["r5"]+.95,-7),X("vento.wav",T["r5"]+.9,-14,dur=.5),X("sintonia.wav",T["r1"]-.34,-8),X("sintonia.wav",T["r3"]-.16,-14),X("sintonia.wav",T["r5"]-.2,-14),X("sintonia.wav",T["att"]-.28,-9),
 X("tonfo.wav",T["r3"]+.10,-8,rate=1.3),X("gelo.wav",T["r4"]+.2,-12),X("gelo.wav",T["r6"]+.1,-9),X("gelo.wav",T["rifanno"]+.5,-7),X("blob1.wav",T["squadra"]+.35,-8),X("toc.wav",T["toc"],1),X("boato.wav",T["daje"]-.1,-13),X("riser.wav",T["att"]-.25,-12,dur=.9)]
for k,(a,d) in enumerate(T["righe"]): fx.append(X(f"penna{k%3}.wav",a+.02,-9,dur=min(.95,d)))
for n in("daje","quattro","undici"): fx.append(X("botto.wav",T[n]+.03,-10))
for k in range(5): fx.append(X("carta.wav",W("r7",7)+.1+k*.3,-22)) if k==0 else None
M=dict(dur=T["dur"],target=-14.5,fine=.03,voce=vo,musica=[dict(f="vip-swing-giocoso-01.mp3",t=T["parla"]+du["parla"]*.4,g=0,da=.2,fin=.05,fout=.08)],sfx=fx)
json.dump(M,open(f"{R8}/mix.json","w"),ensure_ascii=False,indent=1); T["du"]={k:round(v,3) for k,v in du.items()}; T["pa"]=pa; open(f"{R8}/assets/tempi.js","w").write("window.TT="+json.dumps(T,ensure_ascii=False)+";"); print({k:v for k,v in T.items() if k not in("du","pa")})
