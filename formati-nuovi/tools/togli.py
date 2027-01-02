"""togli.py <voce> "<prima parola> ... <ultima parola>" ...: toglie dalla lettura intera una frase, tagliando nel silenzio vero, e poi align+cut. Il testo nuovo deve essere gia' nella scheda."""
import sys,json,shutil,re,numpy as np,soundfile as sf
V="/home/claude/lab/voci"; n=sys.argv[1]; shutil.copy(f"{V}/{n}.wav",f"{V}/{n}-intera.wav"); x,sr=sf.read(f"{V}/{n}.wav"); W=json.load(open(f"{V}/{n}.json")); k=lambda s:re.sub(r"\W","",s.lower())
h=int(sr*.01); N=len(x)//h; m=x if x.ndim==1 else x.mean(1); e=20*np.log10(np.sqrt(np.mean(m[:N*h].reshape(N,h)**2,axis=1))+1e-9)
def buio(a,b):  # il punto piu' silenzioso tra due parole (finestra di 120 ms)
    i,j=int(a*100),int(b*100); c=[(e[t-6:t+6].mean(),t) for t in range(i+6,max(i+7,j-6))]; return min(c)[1]/100
T=[]
for f in sys.argv[2:]:
    F=[k(w) for w in f.split()]; i=next(i for i in range(len(W)) if [k(w["w"]) for w in W[i:i+len(F)]]==F); j=i+len(F)
    a=buio(W[i-1]["e"],W[i]["s"]); b=buio(W[j-1]["e"],W[j]["s"]); T.append((a,b)); print(f,"->",a,b)
y=[];t=0
for a,b in sorted(T)+[(len(x)/sr,None)]:
    s=x[int(t*sr):int(a*sr)].copy(); r=int(.006*sr)
    if y: s[:r]=(s[:r].T*np.linspace(0,1,r)).T
    if b is not None: s[-r:]=(s[-r:].T*np.linspace(1,0,r)).T
    y.append(s); t=b
sf.write(f"{V}/{n}.wav",np.concatenate(y),sr); print("durata",len(x)/sr,"->",sum(map(len,y))/sr)
