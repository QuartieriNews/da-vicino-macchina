"""mix.py <cartella reel>: legge mix.json e scrive assets/mix.wav + assets/parole.js (tempi delle parole nel video).
mix.json: {"dur":s,"voce":[{"n":nome,"r":riga,"t":inizio,"w":[da,a] facolt.,"g":dB,"fx":"marziano"|...}],"musica":[{"f":file,"da":s,"t":inizio,"a":fine,"g":dB,"fin":s,"fout":s}],"sfx":[{"f":file,"t":s,"g":dB,"rate":1,"dur":s}],"duck":dB,"target":-15}"""
import sys, json, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR=48000; V="/home/claude/lab/voci"; MAG="/home/claude/da-vicino-materiali"; D=sys.argv[1]; S=json.load(open(f"{D}/mix.json")); N=int(S["dur"]*SR)
def load(f,rate=1.0,ch=2):
    f=f if os.path.isabs(f) else (f"{D}/sfx/{f}" if os.path.exists(f"{D}/sfx/{f}") else f"/home/claude/lab/kit/sfx/{f}" if os.path.exists(f"/home/claude/lab/kit/sfx/{f}") else next(p for p in (f"{MAG}/effetti/{f}",f"{MAG}/musica/{f}") if os.path.exists(p)))
    af=["-af",f"asetrate={int(SR*rate)},aresample={SR}"] if rate!=1 else []
    r=subprocess.run(["ffmpeg","-v","error","-i",f,"-ar",str(SR)]+(["-af",f"aresample={SR},asetrate={int(SR*rate)},aresample={SR}"] if rate!=1 else [])+["-ac","2","-f","f32le","-"],capture_output=True,check=True).stdout
    return np.frombuffer(r,np.float32).reshape(-1,2).copy()
db=lambda g:10**(g/20)
def add(b,x,t):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),N-i)
    if n>0: b[i:i+n]+=x[:n]
def fade(x,a,b):
    a=int(a*SR); b=int(b*SR)
    if a: x[:a]*=np.linspace(0,1,a)[:,None]
    if b: x[-b:]*=np.linspace(1,0,b)[:,None]
    return x
def rms(x): 
    a=np.abs(x).max(axis=1); a=x[a>0.02] if (a>0.02).any() else x
    return 20*np.log10(np.sqrt((a**2).mean())+1e-9)
voce=np.zeros((N,2),np.float32); par=[]
cache={}
for v in S["voce"]:
    R=json.load(open(f"{V}/{v['n']}/righe.json"))[v["r"]]; x=load(f"{V}/{v['n']}/{v['r']:02d}.wav")
    P=R["parole"]; off=0
    if "w" in v:
        a,b=v["w"]; t0=max(0,P[a][1]-0.06) if a else 0; t1=(P[b-1][2]+0.02+P[b][1])/2 if b<len(P) else len(x)/SR
        if a: t0=max(t0,(P[a-1][2]+P[a][1])/2)
        x=x[int(t0*SR):int(t1*SR)]; x=fade(x.copy(),0.01,0.03); P=P[a:b]; off=t0
    if v["n"] not in cache: cache[v["n"]]=rms(np.concatenate([load(f"{V}/{v['n']}/{i:02d}.wav") for i in range(len(json.load(open(f"{V}/{v['n']}/righe.json"))))]))
    x=x*db(-20-cache[v["n"]]+v.get("g",0))
    if v.get("fx")=="marziano":
        n=np.arange(len(x))/SR; ring=x*(0.5+0.5*np.sin(2*np.pi*38*n))[:,None]
        d=np.zeros_like(x); k=int(0.011*SR); d[k:]=x[:-k]
        s=butter(2,[250,3600],btype="band",fs=SR,output="sos"); x=0.62*x+0.30*sosfilt(s,ring,axis=0)+0.28*d
        ir=np.random.default_rng(3).normal(size=int(0.5*SR))*np.exp(-np.arange(int(0.5*SR))/SR*9); ir/=np.sqrt((ir**2).sum())
        wet=np.stack([fftconvolve(x[:,0],ir)[:len(x)+int(.4*SR)],fftconvolve(x[:,1],np.roll(ir,211))[:len(x)+int(.4*SR)]],1); y=np.zeros_like(wet); y[:len(x)]=x; x=(y+0.12*wet).astype(np.float32)
    if v.get("fx")=="caverna":   # voce dentro una grotta di pietra: ottava sotto appena percepita, coda corta
        n=int(1.1*SR); q=np.random.default_rng(9); wet=[]
        for c in (0,1):
            ir=q.normal(size=n)*np.exp(-np.arange(n)/SR*6.5); ir=sosfilt(butter(2,2600,fs=SR,output="sos"),ir); ir/=np.sqrt((ir**2).sum()); wet.append(fftconvolve(x[:,c],ir)[:len(x)+int(.7*SR)])
        lo=sosfilt(butter(2,[70,190],btype="band",fs=SR,output="sos"),x,axis=0); y=np.zeros((len(x)+int(.7*SR),2)); y[:len(x)]=x+.55*lo; k=int(.019*SR); y[k:k+len(x)]+=.16*x; x=(y+.17*np.stack(wet,1)).astype(np.float32)
    if v.get("fx")=="cortile":   # voce che sale da un cortile: un rimbalzo sui muri e una coda corta
        n=int(.7*SR); q=np.random.default_rng(5); ir=q.normal(size=n)*np.exp(-np.arange(n)/SR*8); ir=sosfilt(butter(2,[300,4200],btype="band",fs=SR,output="sos"),ir); ir/=np.sqrt((ir**2).sum()); L0=len(x)+int(.5*SR)
        y=np.zeros((L0,2)); y[:len(x)]=.86*x; k=int(.085*SR); y[k:k+len(x)]+=.18*x[:,::-1]; x=(y+.20*np.stack([fftconvolve(x[:,c],np.roll(ir,c*173))[:L0] for c in (0,1)],1)).astype(np.float32)
    if v.get("fx")=="vocale":
        s=butter(2,[180,6500],btype="band",fs=SR,output="sos"); x=sosfilt(s,x,axis=0)
    if not v.get("muta"): add(voce,x.astype(np.float32),v["t"])
    for w in P: par.append([w[0],round(v["t"]+w[1]-off,3),round(v["t"]+w[2]-off,3),v["n"]])
env=np.abs(voce).max(axis=1); k=int(0.03*SR); env=np.convolve(env,np.ones(k)/k,"same"); on=(env>0.012).astype(np.float32)
a=int(0.35*SR); w=np.hanning(a); w/=w.sum(); duck=np.clip(np.convolve(on,w,"same")*1.6,0,1)
mus=np.zeros((N,2),np.float32)
for m in S.get("musica",[]):
    x=load(m["f"],m.get("rate",1)); x=x[int(m.get("da",0)*SR):]; x=x[:int((m.get("a",S["dur"])-m["t"])*SR)].copy(); x*=db(-20-rms(x)+m["g"]); add(mus,fade(x,m.get("fin",0.02),m.get("fout",0.6)),m["t"])
for c in S.get("musica_buchi",[]):   # silenzi voluti: [da,a,dB]
    i,j=int(c[0]*SR),int(c[1]*SR); g=np.ones(N); f=int(.06*SR); g[i:j]=db(c[2]); g=np.convolve(g,np.ones(f)/f,"same"); mus*=g[:,None]
mus*=(db(S.get("duck",-7))**duck)[:,None]
fx=np.zeros((N,2),np.float32)
for s in S.get("sfx",[]):
    x=load(s["f"],s.get("rate",1))
    if "da" in s: x=x[int(s["da"]*SR):]
    if "dur" in s: x=x[:int(s["dur"]*SR)]
    x=x.copy(); x*=db(s.get("g",0))*(0.5/max(1e-4,np.abs(x).max()))
    add(fx,fade(x,s.get("fin",0.0),s.get("fout",min(0.08,len(x)/SR/3))),s["t"])
y=voce+mus+fx
f=int(S.get("fine",0.25)*SR); y[-f:]*=np.linspace(1,0,f)[:,None]**.7
os.makedirs(f"{D}/assets",exist_ok=True); sf.write(f"{D}/assets/pre.wav",y,SR)
import re
def lufs(p):
    e=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr; e=e[e.rfind("Summary:"):]
    return float(re.search(r"I:\s+(-?[\d.]+)",e).group(1)),float(re.search(r"Peak:\s+(-?[\d.]+)",e).group(1))
i,p=lufs(f"{D}/assets/pre.wav"); T=S.get("target",-14.5)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{D}/assets/pre.wav","-af",f"volume={T-i}dB,aresample=192000,alimiter=limit=0.82:level=false:attack=3:release=60,aresample=48000","-ar","48000",f"{D}/assets/mix.wav"],check=True); os.remove(f"{D}/assets/pre.wav")
print("mix",lufs(f"{D}/assets/mix.wav"),"durata",S["dur"])
par.sort(key=lambda w:w[1]); open(f"{D}/assets/parole.js","w").write("window.PAROLE="+json.dumps(par,ensure_ascii=False)+";")
for k,v in enumerate(S["voce"]): 
    ws=[w for w in par if w[3]==v["n"]]
print(" ".join(f"{w[0]}@{w[1]:.2f}" for w in par)) if "-v" in sys.argv else None
