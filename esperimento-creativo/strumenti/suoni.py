"""Effetti sintetizzati dal codice, gratuiti -> kit/sfx/*.wav"""
import numpy as np, soundfile as sf, os
from scipy.signal import butter, sosfilt, sawtooth
SR=48000; O="/home/claude/lab/kit/sfx"; os.makedirs(O,exist_ok=True); R=np.random.default_rng(11)
def t(d): return np.arange(int(d*SR))/SR
def bp(x,a,b,o=2): return sosfilt(butter(o,[a,b],btype="band",fs=SR,output="sos"),x)
def lp(x,a,o=2): return sosfilt(butter(o,a,btype="low",fs=SR,output="sos"),x)
def hp(x,a,o=2): return sosfilt(butter(o,a,btype="high",fs=SR,output="sos"),x)
def put(x,s,y):
    m=min(len(y),len(x)-s)
    if m>0: x[s:s+m]+=y[:m]
def W(n,x): x=x/np.abs(x).max()*.9; sf.write(f"{O}/{n}.wav",np.stack([x,x],1) if x.ndim==1 else x,SR)
def rev(x,d=1.2,k=5,mix=.35):
    n=int(d*SR); out=[]
    for s in (1,2):
        ir=np.random.default_rng(s).normal(size=n)*np.exp(-np.arange(n)/SR*k); ir/=np.sqrt((ir**2).sum())
        y=np.convolve(x,ir) if len(x)<20000 else __import__('scipy.signal',fromlist=['x']).fftconvolve(x,ir); z=np.zeros(len(y)); z[:len(x)]=x; out.append(z+mix*y)
    return np.stack(out,1)
# bomboletta spray
d=t(.75); x=bp(R.normal(size=len(d)),2500,9500)*np.minimum(1,d/.02)*np.where(d<.33,1,0)+0
e=np.minimum(1,d/.03)*(1-np.clip((d-.55)/.15,0,1))*(0.75+.25*np.sin(2*np.pi*3*d)); x=bp(R.normal(size=len(d)),2200,11000)*e; W("spray",x)
# tuffo: sub che scende + vento
d=t(1.5); f=180*np.exp(-d*2.2)+34; x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.minimum(1,d/.05)*np.exp(-d*1.4); w=bp(R.normal(size=len(d)),200,2600)*np.exp(-((d-.35)/.28)**2)*1.2; W("tuffo",rev(x+w,1.4,4,.25))
# riser
d=t(1.6); f=120*2**(d/1.6*2.4); x=(lp(sawtooth(2*np.pi*np.cumsum(f)/SR),1800)+.5*bp(R.normal(size=len(d)),800,6000))*(d/1.6)**2.2; W("riser",x)
# battito
d=t(.9); b=lambda s,g:g*np.sin(2*np.pi*np.cumsum(58*np.exp(-np.clip(d-s,0,9)*7)+38)/SR)*np.exp(-np.clip(d-s,0,9)*13)*(d>=s); W("battito",b(0,1)+b(.24,.7))
# colpo grave (albero che cade)
d=t(1.2); x=np.sin(2*np.pi*np.cumsum(70*np.exp(-d*6)+30)/SR)*np.exp(-d*5)+.5*lp(R.normal(size=len(d)),700)*np.exp(-d*9)+.25*bp(R.normal(size=len(d)),1200,5000)*np.exp(-d*5); W("tonfo",rev(x,1,6,.25))
# scricchiolio di legno
d=t(.5); x=np.zeros(len(d)); 
for k in range(26):
    s=int(R.uniform(0,.42)**.8*SR); n=int(R.uniform(.004,.018)*SR); g=R.uniform(.2,1); put(x,s,g*bp(R.normal(size=n+200),500,4500)[:n]*np.hanning(n))
W("scricchio",x)
# impulso radice (tintinnio grave), gocce luminose
for i,f0 in enumerate((392,523,659,784)):
    d=t(.9); x=sum(np.sin(2*np.pi*f0*m*d)*g*np.exp(-d*(4+3*m)) for m,g in ((1,1),(2.01,.45),(3.02,.2))); W(f"nota{i}",rev(x,1.6,4,.5))
# contagio: sciame scuro
d=t(2.4); f=70+18*np.sin(2*np.pi*.9*d); x=lp(sawtooth(2*np.pi*np.cumsum(f)/SR)+sawtooth(2*np.pi*np.cumsum(f*1.013)/SR),420)*np.sin(np.pi*d/2.4)**.8; g=np.zeros(len(d))
for k in range(170):
    s=int(R.uniform(0,2.3)*SR); n=int(R.uniform(.002,.008)*SR); put(g,s,R.uniform(.1,.6)*np.hanning(n)*np.sin(2*np.pi*R.uniform(1800,5200)*np.arange(n)/SR))
W("contagio",x+.5*g)
# strappo di carta
for i in range(4):
    D_=.42+.08*i; d=t(D_); x=np.zeros(len(d))
    for k in range(420):
        s=int(R.beta(1.4,1.2)*(D_-.02)*SR); n=int(R.uniform(.0006,.005)*SR)+8; put(x,s,R.uniform(.1,1)**2*R.normal(size=n)*np.hanning(n))
    x=bp(x,700,9000)+.25*bp(R.normal(size=len(d)),1500,7000)*np.sin(np.pi*d/D_)**.5; x*=np.minimum(1,d/.01); W(f"strappo{i}",x)
# carta che sbatte
d=t(.22); x=bp(R.normal(size=len(d)),300,3800)*np.exp(-d*26)+.9*np.sin(2*np.pi*110*d)*np.exp(-d*40); W("carta",x)
# pop germoglio x4 (salgono di nota)
for i,f0 in enumerate((330,392,440,523,587,659,784,880)):
    d=t(.16); x=np.sin(2*np.pi*np.cumsum(f0*(1+.9*np.exp(-d*60)))/SR)*np.exp(-d*30)+.15*bp(R.normal(size=len(d)),1500,6000)*np.exp(-d*60); W(f"germoglio{i}",x)
# ding contatore
d=t(.5); W("tic",(np.sin(2*np.pi*2100*d)+.6*np.sin(2*np.pi*3170*d))*np.exp(-d*70)+.3*hp(R.normal(size=len(d)),3000)*np.exp(-d*200))
# disco volante: theremin + pulsazione
d=t(5); f=330+90*np.sin(2*np.pi*.23*d)+14*np.sin(2*np.pi*5.6*d); x=(np.sin(2*np.pi*np.cumsum(f)/SR)+.25*np.sin(4*np.pi*np.cumsum(f)/SR))*(.6+.4*np.sin(2*np.pi*2.2*d)**2)*np.minimum(1,d/.6)*np.minimum(1,(5-d)/1); W("ufo",rev(x,1.8,3,.5))
d=t(3.2); x=(np.sin(2*np.pi*52*d)+.5*np.sin(2*np.pi*78.4*d+.4*np.sin(2*np.pi*3*d))+.2*np.sin(2*np.pi*156*d))*(.7+.3*np.sin(2*np.pi*3*d))*np.sin(np.pi*d/3.2)**.6; W("motore",x)
# bip di scansione, blocco bersaglio, decodifica
d=t(.09); W("bip",np.sin(2*np.pi*1480*d)*np.exp(-d*30)); d=t(.5); x=np.concatenate([np.sin(2*np.pi*880*t(.08)),np.zeros(int(.03*SR)),np.sin(2*np.pi*1318*t(.22))*np.exp(-t(.22)*8)]); W("blocco",rev(x,.8,6,.3))
x=np.concatenate([np.sin(2*np.pi*R.choice([900,1200,1500,1900,2400])*t(.028))*np.hanning(len(t(.028))) for _ in range(16)]); W("decodifica",x)
# raggio
d=t(1.3); f=90*2**(d*1.6); x=lp(sawtooth(2*np.pi*np.cumsum(f)/SR)+sawtooth(2*np.pi*np.cumsum(f*1.007)/SR),2400)*np.sin(np.pi*d/1.3)**.7; W("raggio",rev(x,1,5,.3))
# messaggi: arrivo, invio, fumetto pesante che cade
d=t(.35); W("msg",(np.sin(2*np.pi*np.cumsum(520+260*(d>.07))/SR))*np.exp(-d*13)*np.minimum(1,d/.004))
for i,(f0,k) in enumerate(((150,24),(120,20),(95,15),(62,9))):
    d=t(.5); W(f"blob{i}",np.sin(2*np.pi*np.cumsum(f0*(1+1.2*np.exp(-d*45)))/SR)*np.exp(-d*k)+.12*lp(R.normal(size=len(d)),1800)*np.exp(-d*60))
d=t(1.6); x=np.sin(2*np.pi*np.cumsum(95*np.exp(-d*5)+36)/SR)*np.exp(-d*3.2)+.5*bp(R.normal(size=len(d)),90,2500)*np.exp(-d*8); W("botto",rev(x,1.6,4,.35))
d=t(.5); W("vibra",(sawtooth(2*np.pi*155*d)*((np.sin(2*np.pi*2*d*2)>-.2)*1.0))*.5*np.minimum(1,(0.5-d)/.05)*np.minimum(1,d/.01)); 
d=t(.5); x=bp(R.normal(size=len(d)),300,5200)*np.exp(-((d-.2)/.09)**2); W("vento",x)
print(sorted(os.listdir(O)))
# --- la Bocca della Verita'
# morso di pietra: colpo grave + schiocco di pietra + polvere
d=t(1.3); x=1.0*np.sin(2*np.pi*np.cumsum(95*np.exp(-d*16)+36)/SR)*np.exp(-d*6.5)+.9*bp(R.normal(size=len(d)),900,3200)*np.exp(-d*55)+.55*bp(R.normal(size=len(d)),2600,8000)*np.exp(-d*90)+.35*lp(R.normal(size=len(d)),420)*np.exp(-d*10)
for f,k,g in((412,24,.30),(655,30,.22),(1130,42,.16)): x+=g*np.sin(2*np.pi*f*d)*np.exp(-d*k)
W("morso",rev(np.tanh(x*1.6),1.3,5,.22))
# pietra che sfrega
d=t(1.2); g=np.clip(np.interp(d,np.arange(0,1.3,.018),R.uniform(0,1,73)),0,1)**2; x=(lp(R.normal(size=len(d)),900)*1.2+.5*bp(R.normal(size=len(d)),900,2800))*(.25+g)*np.minimum(1,d/.05)*np.exp(-np.clip(d-.7,0,9)*5); W("sfrega",rev(x,1.0,6,.18))
# sassolini
x=np.zeros(int(1.6*SR))
for i in range(46):
    s=int((R.uniform(0,1)**1.6)*1.25*SR); q=t(.05); put(x,s,R.uniform(.2,1)*np.sin(2*np.pi*R.uniform(1400,4200)*q)*np.exp(-q*R.uniform(90,190)))
W("sassi",rev(x,1.0,6,.25))
# brace: gli occhi che si accendono
d=t(1.1); x=(np.sin(2*np.pi*(58+6*np.sin(2*np.pi*5*d))*d)+.4*np.sin(2*np.pi*174*d)*(.6+.4*np.sin(2*np.pi*11*d))+.35*bp(R.normal(size=len(d)),500,2500))*np.minimum(1,d/.06)*np.exp(-d*3.2); W("brace",rev(x,1.0,5,.3))
# rullo di tamburo
d=t(3.0); x=np.zeros(len(d)); s=0
while s<2.9:
    q=t(.18); put(x,int(s*SR),(.35+.65*s/2.9)*R.uniform(.8,1)*(np.sin(2*np.pi*np.cumsum(120*np.exp(-q*22)+72)/SR)*np.exp(-q*24)+.5*bp(R.normal(size=len(q)),900,5200)*np.exp(-q*48))); s+=.062
W("rullo",rev(x,.8,7,.15))
# --- il vetro della nonna
d=t(1.9); x=.9*np.sin(2*np.pi*np.cumsum(150*np.exp(-d*26)+48)/SR)*np.exp(-d*13)+.9*bp(R.normal(size=len(d)),1800,9000)*np.exp(-d*30)
for i in range(120):
    s=int((R.uniform(0,1)**2.4)*1.1*SR); q=t(R.uniform(.05,.34)); f=R.uniform(2100,9800); put(x,s,R.uniform(.05,.30)*np.exp(-s/SR*1.8)*np.sin(2*np.pi*f*q+R.uniform(0,6))*np.exp(-q*R.uniform(14,46)))
W("vetro",rev(x,.9,7,.18))
# pallonata
d=t(.5); W("pallonata",rev(np.sin(2*np.pi*np.cumsum(170*np.exp(-d*30)+82)/SR)*np.exp(-d*15)+.5*bp(R.normal(size=len(d)),500,2600)*np.exp(-d*60),.6,9,.15))
# gomma che scivola sul vetro
d=t(.8); f=620+260*np.sin(2*np.pi*2.1*d)-240*d; x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*(np.sin(2*np.pi*31*d)>.1)); W("gomma",bp(x,700,3600)*np.sin(np.pi*d/.8)**.6)
# manata sul vetro e scotch
d=t(.4); W("manata",rev(.8*lp(R.normal(size=len(d)),1500)*np.exp(-d*46)+.5*bp(R.normal(size=len(d)),1500,5000)*np.exp(-d*80)+.5*np.sin(2*np.pi*120*d)*np.exp(-d*26),.5,10,.12))
d=t(.42); g=np.interp(d,np.arange(0,.45,.006),R.uniform(.2,1,75)); W("scotch",bp(R.normal(size=len(d)),2400,9500)*g*np.minimum(1,d/.02)*np.where(d<.32,1,np.exp(-(d-.32)*60)))
# boato di tribuna
d=t(2.6); e=np.minimum(1,d/.35)*np.exp(-np.clip(d-.9,0,9)*1.7); x=(bp(R.normal(size=len(d)),380,1500)+.5*bp(R.normal(size=len(d)),1500,3800))*(.8+.2*np.sin(2*np.pi*4.2*d)); W("boato",rev(x*e,1.4,4,.3))
# rondini
x=np.zeros(int(3.2*SR))
for i in range(9):
    q=t(R.uniform(.08,.2)); f0=R.uniform(4200,6400); put(x,int(R.uniform(0,2.9)*SR),R.uniform(.3,1)*np.sin(2*np.pi*np.cumsum(f0+900*np.sin(2*np.pi*R.uniform(14,26)*q))/SR)*np.sin(np.pi*q/q[-1]))
W("rondini",rev(x,1.4,4,.5))
