"""gallina.py : versi di gallina sintetizzati (gratis): kit/sfx/gallina-01.wav «co co co», -02 «co co co-cco-dèè», -03 starnazzo corto. Sillabe a dente di sega con soffio e tre formanti (becco: 950, 1900, 3100 Hz)"""
import numpy as np,soundfile as sf
from scipy.signal import iirpeak,lfilter,butter,sosfilt
SR=48000
def sil(d,f0,f1,f2,seme,rasp=.35):
    """una sillaba: altezza f0 -> f1 (a meta') -> f2"""
    R=np.random.default_rng(seme); n=int(d*SR); t=np.arange(n)/SR; u=t/d
    f=np.interp(u,[0,.45,1],[f0,f1,f2])*(1+.02*np.sin(2*np.pi*47*t)); ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(k*ph)/k**.75 for k in range(1,16)); x=x*(1+rasp*np.sin(2*np.pi*62*t))+.5*rasp*R.standard_normal(n); y=.15*x
    for F,Q,A in((950,4,1.0),(1900,5,.75),(3100,7,.35)): b,a=iirpeak(F,Q,fs=SR); y=y+A*lfilter(b,a,x)
    e=np.minimum(1,t/.008)*np.minimum(1,(d-t)/(.45*d))**1.3
    return sosfilt(butter(2,[320,7500],'band',fs=SR,output='sos'),y*e)
def monta(L,d):
    o=np.zeros(int(d*SR))
    for t0,g,*a in L: y=sil(*a); y=g*y/np.abs(y).max(); i=int(t0*SR); o[i:i+len(y)]+=y[:len(o)-i]
    return .5*o/np.abs(o).max()
if __name__=="__main__":
    K="/home/claude/lab/kit/sfx/gallina-0%d.wav"
    sf.write(K%1,monta([(0,.7,.085,430,400,330,1),(.17,.6,.075,420,390,330,2),(.37,.8,.10,450,410,320,3)],.55),SR)
    sf.write(K%2,monta([(0,.55,.08,420,400,330,4),(.15,.6,.08,430,410,330,5),(.30,.7,.09,460,430,350,6),(.47,1,.42,520,860,560,7)],.95),SR)
    sf.write(K%3,monta([(0,.9,.13,620,900,640,8),(.15,1,.20,680,980,600,9)],.42),SR)
