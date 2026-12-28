"""belato.py : belato di pecora (due varianti) sintetizzato: voce a dente di sega con tremolo e tre formanti. Scrive kit/sfx/belato-01.wav e -02.wav"""
import numpy as np,soundfile as sf
from scipy.signal import iirpeak,lfilter,butter,sosfilt
SR=48000
def bel(d,f0,tr,seme):
    R=np.random.default_rng(seme); n=int(d*SR); t=np.arange(n)/SR; u=t/d
    f=f0*(1+.10*np.sin(np.pi*u)-.12*u)*(1+.045*np.sin(2*np.pi*tr*t)+.01*R.standard_normal(n).cumsum()/np.sqrt(n)); ph=2*np.pi*np.cumsum(f)/SR
    x=sum(np.sin(k*ph)/k**.8 for k in range(1,22)); x+=.25*R.standard_normal(n); y=0
    for F,Q,A in((620,5,1.0),(1250,7,.8),(2500,9,.45),(3400,9,.25)): b,a=iirpeak(F,Q,fs=SR); y=y+A*lfilter(b,a,x)
    e=np.minimum(1,t/.05)*np.minimum(1,(d-t)/.16)*(1-.55*(.5+.5*np.sin(2*np.pi*tr*t+1))); y=sosfilt(butter(2,[260,6500],'band',fs=SR,output='sos'),y*e); return .5*y/np.abs(y).max()
for i,a in enumerate(((.62,330,8.5,1),(.50,410,9.5,2)),1): sf.write(f"/home/claude/lab/kit/sfx/belato-0{i}.wav",bel(*a),SR)
