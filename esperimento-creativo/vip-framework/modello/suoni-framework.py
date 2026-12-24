"""suoni-framework.py: ciak e fischietto, sintetizzati (gratis). Scrive in lab/kit/sfx/."""
import numpy as np, wave
SR=48000; r=np.random.default_rng(7)
def salva(n,x):
    x=x/np.abs(x).max()*.89; w=wave.open(f"/home/claude/lab/kit/sfx/{n}.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
def legno(d,f):
    t=np.arange(int(SR*d))/SR; e=np.exp(-t/.018); return e*(sum(a*np.sin(2*np.pi*f*k*t+p) for k,a,p in((1,.9,0),(1.71,.6,1),(2.63,.4,2),(3.9,.3,.5))))+np.exp(-t/.004)*r.standard_normal(len(t))*.9
x=np.zeros(int(SR*.42)); a=legno(.30,820); x[:len(a)]+=a; b=legno(.2,560)*.35; x[int(.011*SR):int(.011*SR)+len(b)]+=b
x+=np.convolve(x,np.exp(-np.arange(int(.12*SR))/SR/.03)*r.standard_normal(int(.12*SR))*.012)[:len(x)]; salva("ciak",x)
t=np.arange(int(SR*.46))/SR; tr=.62+.38*np.sin(2*np.pi*34*t); e=np.minimum(t/.012,1)*np.clip((.46-t)/.07,0,1); salva("fischio",e*tr*(np.sin(2*np.pi*2870*t+1.5*np.sin(2*np.pi*34*t))+.7*np.sin(2*np.pi*3120*t))+e*r.standard_normal(len(t))*.10)
