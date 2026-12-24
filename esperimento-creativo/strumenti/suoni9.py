"""suoni9.py: treno a vapore, pellicola nel proiettore, luccichio della figurina lucida, schiaffo dell'adesivo (tutti sintetizzati)"""
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
SR=48000; O="/home/claude/lab/kit/sfx/"; R=np.random.default_rng(9)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],btype="band",fs=SR,output="sos"),x)
def sc(n,x,p=.8): x=x/np.abs(x).max()*p; f=int(.004*SR); x[:f]*=np.linspace(0,1,f); x[-f*8:]*=np.linspace(1,0,f*8); sf.write(O+n+".wav",np.stack([x,x],1),SR)
D=4.6; N=int(D*SR); x=np.zeros(N); t0=0; k=0; d=.21
while t0<D-.25:
    n=int(.19*SR); e=np.exp(-np.arange(n)/SR*(17 if k%4 else 11))*np.minimum(1,np.arange(n)/SR/.008); q=bp(R.normal(size=n),260,2600)*e*(1 if k%4==0 else .55); i=int(t0*SR); x[i:i+n]+=q[:N-i]
    if k%4 in(1,2):
        m=int(.05*SR); c=np.sin(2*np.pi*190*np.arange(m)/SR)*np.exp(-np.arange(m)/SR*70)*.35; x[i:i+m]+=c
    t0+=d; k+=1
t=np.arange(int(.85*SR))/SR; w=sum(np.sin(2*np.pi*f*t*(1+.004*np.sin(2*np.pi*5*t))) for f in(622,740,932))*np.minimum(1,t/.05)*np.minimum(1,(.85-t)/.25)*.16+bp(R.normal(size=len(t)),900,4000)*.05*np.minimum(1,(.85-t)/.3); x[int(.12*SR):int(.12*SR)+len(w)]+=w
sc("treno",x)
D=3.6; N=int(D*SR); x=bp(R.normal(size=N),200,900)*.05
for k in range(int(D*22)):
    i=int(k/22*SR); n=int(.018*SR); x[i:i+n]+=(bp(R.normal(size=n),1500,6500)*np.exp(-np.arange(n)/SR*260))[:N-i]*(.9+.2*(k%2))
sc("pellicola",x,.6)
D=1.5; N=int(D*SR); x=np.zeros(N)
for k,f in enumerate([1568,1976,2349,2637,3136,3951,4699,5274]):
    i=int((.03+k*.055)*SR); n=N-i; tt=np.arange(n)/SR; x[i:]+=np.sin(2*np.pi*f*tt)*np.exp(-tt*(5+k*.4))*(.5-.03*k)
sc("luccichio",x,.6)
n=int(.32*SR); tt=np.arange(n)/SR; x=bp(R.normal(size=n),500,5200)*np.exp(-tt*48)+.9*np.sin(2*np.pi*(150*tt-90*tt*tt))*np.exp(-tt*22); sc("adesivo",x,.85)
