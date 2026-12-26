"""mix.py <cartella reel>: legge mix.json e scrive assets/mix.wav + assets/parole.js (tempi delle parole nel video).
mix.json: {"dur":s,"voce":[{"n":nome,"r":riga,"t":inizio,"w":[da,a] facolt.,"g":dB,"fx":"marziano"|...}],"musica":[{"f":file,"da":s,"t":inizio,"a":fine,"g":dB,"fin":s,"fout":s}],"sfx":[{"f":file,"t":s,"g":dB,"rate":1,"dur":s}],"duck":dB,"target":-15}"""
import sys, json, os, subprocess, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve
SR=48000; V="/home/claude/lab/voci"; MAG="/home/claude/da-vicino-materiali"; D=sys.argv[1]; S=json.load(open(f"{D}/mix.json")); N=int(S["dur"]*SR)
def magazzino(f):
    """musica o effetto: dal clone, oppure (chat nuova con il clone leggero) scaricato una volta sola in lab/magazzino"""
    for k in("effetti","musica"):
        if os.path.exists(f"{MAG}/{k}/{f}"): return f"{MAG}/{k}/{f}"
    for k in("effetti","musica"):
        p=f"/home/claude/lab/magazzino/{k}/{f}"
        if os.path.exists(p): return p
        for ref in("origin/main","HEAD"):
            b=subprocess.run(["git","-C",MAG,"show",f"{ref}:{k}/{f}"],capture_output=True).stdout
            if b: os.makedirs(os.path.dirname(p),exist_ok=True); open(p,"wb").write(b); return p
    sys.exit(f"MANCA nel magazzino il suono {f}")
def load(f,rate=1.0,ch=2):
    f=f if os.path.isabs(f) else (f"{D}/sfx/{f}" if os.path.exists(f"{D}/sfx/{f}") else f"/home/claude/lab/kit/sfx/{f}" if os.path.exists(f"/home/claude/lab/kit/sfx/{f}") else magazzino(f))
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
    if v.get("fx")=="radiolina":   # radiocronaca da una radio a transistor: solo medie, un po' di saturazione, un filo di fruscio
        q=np.random.default_rng(3); m=x.mean(axis=1); m=sosfilt(butter(4,[430,3300],btype="band",fs=SR,output="sos"),m); m=m/(np.abs(m).max()+1e-6); m=np.tanh(m*2.6)*.62; m=m+.55*sosfilt(butter(2,[1300,2100],btype="band",fs=SR,output="sos"),m)
        n=q.normal(size=len(m)); n=sosfilt(butter(2,[900,5200],btype="band",fs=SR,output="sos"),n)*.010; pk=np.abs(x).max(); y=(m+n); y=y/np.abs(y).max()*pk*.92; x=np.stack([y,y],1).astype(np.float32)
    if v.get("fx")=="vocale":
        s=butter(2,[180,6500],btype="band",fs=SR,output="sos"); x=sosfilt(s,x,axis=0)
    if not v.get("muta"): add(voce,x.astype(np.float32),v["t"])
    for w in P: par.append([w[0],round(v["t"]+w[1]-off,3),round(v["t"]+w[2]-off,3),v["n"]])
import re,tempfile
def lufs(p):
    e=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i",p,"-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr; e=e[e.rfind("Summary:"):]
    a,b=re.search(r"I:\s+(-?[\d.]+)",e),re.search(r"Peak:\s+(-?[\d.]+)",e); return (float(a.group(1)) if a else -70.0),(float(b.group(1)) if b else -90.0)
def lu(x,m=None):
    x=x if m is None else x[m]; f=tempfile.mktemp(suffix=".wav"); sf.write(f,x*4,SR,subtype="FLOAT"); r=lufs(f)[0]; os.remove(f); return r-12.04
# la voce davanti a tutto: pulita dai bassi inutili e resa regolare
_a,_b=tempfile.mktemp(suffix=".wav"),tempfile.mktemp(suffix=".wav"); sf.write(_a,voce,SR,subtype="FLOAT")
subprocess.run(["ffmpeg","-v","error","-y","-i",_a,"-af","highpass=f=75,acompressor=threshold=-26dB:ratio=2.6:attack=6:release=140:makeup=2,equalizer=f=3000:t=q:w=1.1:g=1.5","-c:a","pcm_f32le",_b],check=True); voce=sf.read(_b,dtype="float32")[0][:N]; os.remove(_a); os.remove(_b)
if len(voce)<N: voce=np.concatenate([voce,np.zeros((N-len(voce),2),np.float32)])
env=np.abs(voce).max(axis=1); k=int(0.03*SR); env=np.convolve(env,np.ones(k)/k,"same"); on=env>0.012
from scipy.ndimage import binary_closing
parla=binary_closing(np.pad(on[::480],60),np.ones(56))[60:-60]            # le pause corte (<0,55 s) contano come voce
parla=np.repeat(parla,480)[:N]; parla=np.pad(parla,(0,N-len(parla)))
a=int(0.30*SR); w=np.hanning(a); w/=w.sum(); duck=np.clip(fftconvolve(parla.astype(np.float32),w,"same")*1.7,0,1); LV=lu(voce,on)
mus=np.zeros((N,2),np.float32)
for m in S.get("musica",[]):
    x=load(m["f"],m.get("rate",1)); x=x[int(m.get("da",0)*SR):]; x=x[:int((m.get("a",S["dur"])-m["t"])*SR)].copy(); x*=db(-20-rms(x)+m["g"]); add(mus,fade(x,m.get("fin",0.02),m.get("fout",0.6)),m["t"])
for c in S.get("musica_buchi",[]):   # silenzi voluti: [da,a,dB]
    i,j=int(c[0]*SR),int(c[1]*SR); g=np.ones(N); f=int(.06*SR); g[i:j]=db(c[2]); g=np.convolve(g,np.ones(f)/f,"same"); mus*=g[:,None]
# sotto la voce la musica sta a -21 LU dalla voce, nelle pause vere a -13 LU; in piu' le si toglie la zona della voce
SOT,PAU=S.get("musica_sotto",-21),S.get("musica_pause",-13)
if np.abs(mus).max()>0:
    mus*=db(LV-lu(mus)); vz=sosfilt(butter(1,[900,4200],btype="band",fs=SR,output="sos"),mus,axis=0).astype(np.float32); mus=mus-vz*(0.5*duck)[:,None]
    mus*=(10**((PAU+(SOT-PAU)*duck)/20))[:,None]
fx=np.zeros((N,2),np.float32)
for s in S.get("sfx",[]):
    x=load(s["f"],s.get("rate",1))
    if "da" in s: x=x[int(s["da"]*SR):]
    if "dur" in s: x=x[:int(s["dur"]*SR)]
    x=x.copy(); x*=db(s.get("g",0))*(0.5/max(1e-4,np.abs(x).max()))
    add(fx,fade(x,s.get("fin",0.0),s.get("fout",min(0.08,len(x)/SR/3))),s["t"])
# effetti: mai sopra la voce
if np.abs(fx).max()>0:
    fx*=(db(S.get("effetti_sotto",-15))**duck)[:,None]
    pk=np.percentile(np.abs(voce[on]).max(axis=1),97); lim=np.where(duck>.5,pk*.20,pk*.80)[:,None]; fx=np.tanh(fx/lim)*lim; fx=fx.astype(np.float32)
y=voce+mus+fx
m_=duck>.98
print("voce %.1f LUFS | musica sotto la voce %.1f LU | musica nelle pause %.1f LU | effetti sotto la voce %.1f LU | tutto il sottofondo %.1f LU"%(LV,lu(mus,m_)-LV,(lu(mus,duck<.02)-LV) if (duck<.02).sum()>SR else 0,lu(fx,m_)-LV,lu(mus+fx,m_)-LV))
f=int(S.get("fine",0.25)*SR); y[-f:]*=np.linspace(1,0,f)[:,None]**.7
os.makedirs(f"{D}/assets",exist_ok=True); sf.write(f"{D}/assets/pre.wav",y,SR)
i,p=lufs(f"{D}/assets/pre.wav"); T=S.get("target",-14.5)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"{D}/assets/pre.wav","-af",f"volume={T-i}dB,alimiter=limit={S.get("limite",0.83)}:level=false:attack=3:release=60","-ar","48000",f"{D}/assets/mix.wav"],check=True); os.remove(f"{D}/assets/pre.wav")
print("mix",lufs(f"{D}/assets/mix.wav"),"durata",S["dur"])
par.sort(key=lambda w:w[1]); open(f"{D}/assets/parole.js","w").write("window.PAROLE="+json.dumps(par,ensure_ascii=False)+";" if "apre" not in S else "window.PAROLE="+json.dumps(S["apre"]["vecchie"],ensure_ascii=False)+";window.APRE="+json.dumps({"dur":S["dur"],"tabella":S["apre"]["tabella"],"nuove":par},ensure_ascii=False)+";")
for k,v in enumerate(S["voce"]): 
    ws=[w for w in par if w[3]==v["n"]]
print(" ".join(f"{w[0]}@{w[1]:.2f}" for w in par)) if "-v" in sys.argv else None
