"""trova i punti di taglio (in secondi del video finito) di ogni pezzo di aperture.py e li mette nel silenzio vero"""
import json,re,sys,subprocess,unicodedata,difflib,numpy as np
sys.path.insert(0,'/home/claude/lab'); from aperture import S
T=json.load(open('/home/claude/lab/trascritti.json')); R=json.load(open('/home/claude/lab/rifare.json')); SR=16000
nz=lambda s:re.sub(r'[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn'))
def cerca(w,f,da,fine=False,dopo=None):
    q=f.split(); qq=''.join(q); best=(0,None)
    for i in range(len(w)):
        if w[i][1]<da-1.2: continue
        for L in range(max(1,len(q)-2),len(q)+3):
            if i+L>len(w): break
            s=''.join(nz(x[0]) for x in w[i:i+L]); r=difflib.SequenceMatcher(None,qq,s,autojunk=False).ratio()-.002*abs(L-len(q))-(0 if dopo is None or i>=dopo else 1)
            if r>best[0]+1e-9: best=(r,(i,i+L-1))
    return best
def energia(x):
    h=int(.01*SR); n=len(x)//h; e=np.sqrt(np.maximum(1e-9,(x[:n*h].reshape(n,h)**2).mean(1))); return np.convolve(e,np.ones(5)/5,'same')
from faster_whisper.vad import get_vad_model
VM=get_vad_model()
def parlato(x):
    n=len(x)//512*512; p=np.asarray(VM(x[:n].copy())).reshape(-1); return p
def tutto(i):
    w=[x for x in T[i] if nz(x[0])]; x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/home/claude/uscite/'+R[i]['file'],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32); dur=len(x)/SR; p=parlato(x); F=512/SR
    def pausa(k):   # taglio tra la parola k-1 e la k: centro del tratto piu' lungo senza parlato vicino al confine
        t0,t1=w[k-1][2],w[k][1]; a,b=max(w[k-1][1]+.08,min(t0,t1)-.30),min(w[k][2]-.02 if w[k][2]-w[k][1]>.25 else w[k][2]+.1,max(t0,t1)+.30); ia,ib=int(a/F),max(int(a/F)+1,int(b/F)); q=p[ia:ib]; best=(-9,None)
        for so in(.25,.5):
            z=q<so; j=0
            while j<len(z):
                if z[j]:
                    e=j
                    while e<len(z) and z[e]: e+=1
                    c=(ia+(j+e)/2)*F; m=(e-j)*F-.6*max(0,abs(c-(t0+t1)/2)-.12); 
                    if m>best[0]: best=(m,(c,(e-j)*F))
                    j=e
                else: j+=1
            if best[1] and best[1][1]>=.09: break
        if best[1]: return best[1]
        k0=ia+int(np.argmin(q)); return ((k0+.5)*F,0.)
    out=[]; note=[]
    for (da,al,s0) in S[i][0]:
        if da=='^': a=0.; ia=0
        else:
            r,(ia,ib)=cerca(w,da,s0)
            if r<.8: note.append((da,round(r,2),' '.join(z[0] for z in w[ia:ib+1])))
            a,g=pausa(ia)
            if g<.1: note.append(('poca pausa prima di',da,round(g,2)))
        if al=='$': b=dur
        else:
            r,(ja,jb)=cerca(w,al,w[ia][1],dopo=ia)
            if r<.8: note.append((al,round(r,2),' '.join(z[0] for z in w[ja:jb+1])))
            if jb+1<len(w):
                b,g=pausa(jb+1)
                if g<.1: note.append(('poca pausa dopo',al,round(g,2)))
            else: b=min(dur,w[jb][2]+.45)
        out.append([round(round(a*30)/30,4),round(round(b*30)/30,4)])
    return out,note
if __name__=='__main__':
    P={}
    for i in (sys.argv[1:] or S):
        o,n=tutto(i); P[i]=o; print(i[:44],' '.join(f'{a:.2f}-{b:.2f}' for a,b in o),'|',n if n else '')
    f='/home/claude/lab/tagli.json'; import os; Q=json.load(open(f)) if os.path.exists(f) else {}; Q.update(P); json.dump(Q,open(f,'w'))
