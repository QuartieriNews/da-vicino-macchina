"""suoni10.py: scatto con lampo, carica del flash, pagine sfogliate, avanzamento della pellicola. Tutti sintetizzati, gratis."""
import numpy as np, soundfile as sf
SR=48000; S="/home/claude/lab/kit/sfx/"; r=np.random.default_rng(10)
def T(d): return np.arange(int(d*SR))/SR
def bp(x,a,b):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR); X*=1/(1+(a/np.maximum(f,1))**4)*1/(1+(f/b)**4); return np.fft.irfft(X,len(x))
def w(n,x,p=.7): x=x/np.abs(x).max()*p; x[-240:]*=np.linspace(1,0,240); sf.write(S+n+".wav",x.astype(np.float32),SR); print(n,round(len(x)/SR,2))
t=T(.75); x=np.zeros(len(t))
for a,g,d,(lo,hi) in ((.0,1.0,.006,(900,9000)),(.012,.7,.010,(300,3500)),(.085,.85,.007,(1200,10000)),(.10,.5,.014,(250,2500))): i=int(a*SR); m=T(.12); x[i:i+len(m)]+=bp(r.standard_normal(len(m)),lo,hi)*np.exp(-m/d)*g*3
m=T(.6); p=bp(r.standard_normal(len(m)),180,5200)*np.exp(-m/.09)*(1-np.exp(-m/.002)); x[int(.006*SR):int(.006*SR)+len(m)]+=p*2.4; x+=.10*np.sin(2*np.pi*(5200*t+900*t*t))*np.exp(-t/.25); w("scatto",x)
t=T(1.3); f=900+6200*(1-np.exp(-t/.5)); x=np.sin(2*np.pi*np.cumsum(f)/SR)*.5*(1-np.exp(-t/.08)); w("carica",x*np.linspace(.3,1,len(t)),.35)
t=T(1.3); x=np.zeros(len(t)); a=0
while a<1.05: i=int(a*SR); m=T(.13); k=bp(r.standard_normal(len(m)),700,7500)*np.sin(np.pi*np.clip(m/.12,0,1))**1.5*(.5+.5*r.random()); x[i:i+len(m)]+=k; a+=.085+.02*r.random()
w("pagine",x,.6)
t=T(.6); x=np.zeros(len(t))
for k in range(9): i=int((.02+k*.055)*SR); m=T(.04); x[i:i+len(m)]+=bp(r.standard_normal(len(m)),1500,9000)*np.exp(-m/.004)*(.7+.3*r.random())
w("avanza",x,.5)
