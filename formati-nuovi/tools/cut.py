"""cut.py <nome> <velocita|calma> [pausa_max=0.28] [tono=1]: una clip per riga del copione, pause interne sistemate, velocita' cambiata.
«calma» (Riccardo, 29/12, 0:40: «scorre un po' troppo veloce, sembra aver fretta di finire»; e' il modo normale) = la voce va a CALMA lettere al secondo e dentro la riga respira: 0,45-0,60 s dopo un punto, 0,20-0,40 dopo una virgola.
Scrive voci/<nome>/NN.wav e voci/<nome>/righe.json = [{testo,dur,parole:[[w,s,e]...]}]"""
import sys, json, os, re, subprocess, shutil, numpy as np, soundfile as sf
V="/home/claude/lab/voci"; nome=sys.argv[1]; cal=sys.argv[2]=="calma"; vel=1.0 if cal else float(sys.argv[2]); CALMA=14.2; PM=float(sys.argv[3]) if len(sys.argv)>3 else 0.28; TO=float(sys.argv[4]) if len(sys.argv)>4 else 1
x,sr=sf.read(f"{V}/{nome}.wav"); W=json.load(open(f"{V}/{nome}.json"))
h=int(sr*0.01); n=len(x)//h; e=np.sqrt(np.mean(x[:n*h].reshape(n,h)**2,axis=1)+1e-12); db=20*np.log10(e+1e-9)
thr=max(-48,np.percentile(db,95)-34); q=db<thr
sil=[];i=0
while i<n:
    if q[i]:
        j=i
        while j<n and q[j]: j+=1
        if (j-i)>=8: sil.append((i*0.01,j*0.01))
        i=j
    else: i+=1
R=sorted({w["r"] for w in W}); L=[[w for w in W if w["r"]==r] for r in R]
bound=[0.0]
for a,b in zip(L,L[1:]):
    t0,t1=a[-1]["e"]-0.25,b[0]["s"]+0.25
    c=[s for s in sil if s[1]>t0 and s[0]<t1 and s[0]>bound[-1]+.05]   # mai la stessa pausa per due righe (righe di una parola sola: «Uno.»)
    s=max(c,key=lambda s:min(s[1],t1+.6)-max(s[0],t0-.6)) if c else (a[-1]["e"],b[0]["s"])
    bound.append((s[0]+s[1])/2)
bound.append(len(x)/sr)
testo=[r for r in open(f"{V}/{nome}.txt",encoding="utf-8").read().split("\n") if r.strip()]
def attivo(k):
    b0,b1=bound[k],bound[k+1]; ins=[s for s in sil if s[1]>b0 and s[0]<b1]
    a0=next((s[1] for s in ins if s[0]<=b0+0.02),b0); a1=next((s[0] for s in reversed(ins) if s[1]>=b1-0.02),b1)
    return a0,a1,ins
if cal:   # quante lettere al secondo dice la voce, senza contare le pause e le righe con le cifre
    q1=q2=0
    for k in range(len(L)):
        if re.search(r"\d",testo[k]): continue
        a0,a1,ins=attivo(k); q1+=len(re.sub(r"[\W_]","",testo[k])); q2+=a1-a0-sum(s[1]-s[0] for s in ins if s[0]>a0 and s[1]<a1 and s[1]-s[0]>=.12)
    vel=round(min(1.06,max(.88,CALMA/(q1/q2))),3) if q2>4 else .97; print(f"voce {q1/max(q2,.1):.1f} lettere al secondo -> velocita' {vel}")
def bersaglio(s,ws):
    """quanto deve durare nel video una pausa dentro la riga"""
    d=(s[1]-s[0])/vel
    if not cal: return min(d,PM)
    for a,b in zip(ws,ws[1:]):
        if s[1]>a["e"]-.12 and s[0]<b["s"]+.12:
            c=a["w"].rstrip("»\"')")[-1:]
            if d>=.10 and c in ".!?:…": return min(.60,max(.45,d))
            if d>=.10 and c in ",;–": return min(.40,max(.20,d))
    return min(d,.25)
D=f"{V}/{nome}"; shutil.rmtree(D,ignore_errors=True); os.makedirs(D); out=[]
for k,ws in enumerate(L):
    b0,b1=bound[k],bound[k+1]; a0,a1,ins=attivo(k)   # attivo: dal primo all'ultimo suono
    a0=max(b0,a0-0.03); a1=min(b1,a1+0.10)
    keep=[];c=a0   # (da, a, silenzio aggiunto dopo)
    for s in ins:
        if s[0]>a0 and s[1]<a1:
            m=bersaglio(s,ws)*vel; d=s[1]-s[0]
            if m<d-.005: keep.append((c,s[0]+m/2,0)); c=s[1]-m/2
            elif m>d+.02: keep.append((c,(s[0]+s[1])/2,m-d)); c=(s[0]+s[1])/2
    keep.append((c,a1,0))
    def mp(t):
        acc=0
        for u,v,z in keep:
            if t<u: return acc
            if t<=v: return acc+t-u
            acc+=v-u+z
        return acc
    y=np.concatenate([q for u,v,z in keep for q in (x[int(u*sr):int(v*sr)],np.zeros(int(z*sr),x.dtype))]); f=int(0.008*sr); y=y.copy(); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
    t=f"{D}/tmp.wav"; sf.write(t,y,sr); o=f"{D}/{k:02d}.wav"
    subprocess.run(["ffmpeg","-v","error","-y","-i",t,"-af",f"atempo={vel}" if TO==1 else f"rubberband=tempo={vel}:pitch={TO}:formant=shifted","-ar","48000",o],check=True); os.remove(t)
    out.append({"testo":testo[k],"dur":round(sf.info(o).duration,3),"parole":[[w["w"],round(mp(w["s"])/vel,3),round(mp(w["e"])/vel,3)] for w in ws]})
json.dump(out,open(f"{D}/righe.json","w"),ensure_ascii=False,indent=0)
print("##",nome,"totale",round(sum(r["dur"] for r in out),1))
for k,r in enumerate(out): print(f"{k:2d} {r['dur']:5.2f}  {r['testo'][:90]}")
