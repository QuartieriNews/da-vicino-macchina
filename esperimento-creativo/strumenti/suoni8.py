"""suoni8.py: suoni nuovi per «Zitti tutti!» (La schedina), sintetizzati, gratuiti -> kit/sfx/*.wav"""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt
SR=48000; O="/home/claude/lab/kit/sfx/"; R=np.random.default_rng(21)
bp=lambda x,a,b,o=2: sosfilt(butter(o,[a,b],btype="band",fs=SR,output="sos"),x); lp=lambda x,a,o=2: sosfilt(butter(o,a,fs=SR,output="sos"),x)
T=lambda d: np.arange(int(d*SR))/SR
def out(n,y,pk=.85,pan=0):
    y=y/np.abs(y).max()*pk; f=int(.004*SR); y[:f]*=np.linspace(0,1,f); y[-f*4:]*=np.linspace(1,0,f*4); s=np.stack([y*(1-max(0,pan)),y*(1+min(0,pan))],1); sf.write(O+n+".wav",s.astype(np.float32),SR)
def tin(t,f,d,parz=(1,2.76,5.4,8.93)): return sum(np.sin(2*np.pi*f*p*t+k)*np.exp(-t*(d*(1+.7*k)))/(1+k*.9) for k,p in enumerate(parz))
def metti(y,x,t):
    i=int(t*SR); n=min(len(x),len(y)-i); y[i:i+n]+=x[:n]
# pugno sul tavolo: colpo di legno + posate e bicchieri che saltano e ricadono
t=T(1.3); y=np.sin(2*np.pi*(62+70*np.exp(-t*38))*t)*np.exp(-t*13)*1.5+lp(R.normal(size=len(t)),900)*np.exp(-t*42)*1.6+bp(R.normal(size=len(t)),180,420)*np.exp(-t*17)*1.1
for k in range(17): u=T(.5); metti(y,tin(u,R.uniform(1900,5200),R.uniform(14,30))*R.uniform(.05,.17)*np.exp(-k*.05),.02+.03*k+R.uniform(0,.03))
out("sbam",y,.95)
# piatto posato
t=T(.7); y=np.sin(2*np.pi*170*t)*np.exp(-t*40)*.8+lp(R.normal(size=len(t)),1500)*np.exp(-t*70)*.6; metti(y,tin(T(.6),1180,11,(1,1.58,2.63,4.1))*.45,.004); metti(y,tin(T(.4),1240,15,(1,1.58,2.63))*.18,.09); out("piatto",y,.75)
# penna sulla carta: tre tratti diversi
for j in range(3):
    d=.95; t=T(d); q=R.normal(size=len(t)); e=np.zeros(len(t)); p=0
    while p<d-.05:
        l=R.uniform(.035,.085); i=int(p*SR); n=min(int(l*SR),len(t)-i); e[i:i+n]=np.sin(np.linspace(0,np.pi,n))**.6*R.uniform(.5,1); p+=l+R.uniform(.004,.028)
    out(f"penna{j}",bp(q,1700+j*200,6800)*e+.35*bp(q,500,1100)*e,.6)
# gelo: scricchiolio di ghiaccio che cresce, con un velo di cristallo
t=T(1.5); y=np.zeros(len(t))
for k in range(70):
    p=1.4*(k/70)**.8; u=T(.05); metti(y,bp(R.normal(size=len(u)),R.uniform(1500,3500),R.uniform(5200,9000))*np.exp(-u*R.uniform(90,260))*R.uniform(.3,1),min(1.44,p+R.uniform(0,.02)))
for k in range(9): metti(y,tin(T(.6),R.uniform(2600,6200),9,(1,2.1))*.10,.1+k*.13)
out("gelo",y,.7)
# sintonia: la radio cerca la stazione
t=T(.55); f=700+900*np.sin(2*np.pi*2.1*t)+1300*t; y=.35*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-((t-.25)/.16)**2)+bp(R.normal(size=len(t)),700,4200)*(.25+.5*np.abs(np.sin(2*np.pi*7*t)))*np.exp(-((t-.24)/.2)**2); out("sintonia",y,.6)
# forchetta sul ghiaccio
t=T(.6); y=np.sin(2*np.pi*430*t)*np.exp(-t*60)+bp(R.normal(size=len(t)),900,3000)*np.exp(-t*120); metti(y,tin(T(.55),2350,10)*.5,.002); out("toc",y,.85)
# zampata: struscio svelto
t=T(.4); out("zampa",bp(R.normal(size=len(t)),500,2600)*np.exp(-((t-.14)/.08)**2)+.6*np.sin(2*np.pi*120*t)*np.exp(-t*30),.6)
print("ok")
