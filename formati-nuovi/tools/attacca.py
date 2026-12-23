"""attacca.py <uscita nome> <nome:da-a> [nome:da-a] ... [vuoto:secondi]: unisce pezzi di voci gia' nel laboratorio (voci/<nome>.wav), pareggia il volume e scrive voci/<uscita>.wav
Serve per l'apertura «Nel quartiere X» davanti alle letture vecchie. Tra due pezzi una sfumatura di 12 ms."""
import sys,re,numpy as np,soundfile as sf
V="/home/claude/lab/voci/"; SR=48000; P=[]
import subprocess
def leggi(n): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",V+n+".wav","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
def liv(x):
    h=960; e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x)-h,h)]); e=e[e>e.max()*.12]; return np.sqrt(np.mean(e**2))
for a in sys.argv[2:]:
    n,s=a.split(":")
    if n=="vuoto": P.append(np.zeros(int(float(s)*SR),np.float32)); continue
    m=re.match(r"([\d.]+)-([\d.]+)",s); x=leggi(n)[int(float(m[1])*SR):int(float(m[2])*SR)].copy(); P.append(x)
rif=liv(P[-1]); f=int(.012*SR); out=None
for x in P:
    if x.any(): x*=rif/liv(x)
    if out is None: out=x; continue
    r=np.linspace(0,1,f,dtype=np.float32); out[-f:]=out[-f:]*(1-r)+x[:f]*r; out=np.concatenate([out,x[f:]])
sf.write(V+sys.argv[1]+".wav",out,SR); print(sys.argv[1],round(len(out)/SR,2),"s")
