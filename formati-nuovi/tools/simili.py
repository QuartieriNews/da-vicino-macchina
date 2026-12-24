"""simili.py <video o cartella montata> ... : quanto si somigliano fra loro dei reel, a coppie. Misura con PDQ, l'algoritmo pubblicato da Meta per trovare immagini quasi uguali
(31 bit di differenza o meno su 256 = «stessa immagine»); non sappiamo se e' quello che usa per i reel, ma e' la misura piu' vicina che abbiamo.
Un fotogramma al secondo. Obiettivo fra pagine diverse: meno del 15% di fotogrammi uguali. Riferimento del 24/12: Il weekend 0-9%; Tutti al campo con un cortile solo 15-68%.
Una cartella montata (con index.html) si misura senza render. Una volta: pip install pdqhash"""
import sys,os,glob,itertools,subprocess,tempfile,re,cv2,numpy as np,pdqhash
def img(fr): h,q=pdqhash.compute(cv2.cvtColor(cv2.resize(fr,(270,480),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)); return h if q>=50 else None
def H(f):
    o=[]
    if os.path.isdir(f):
        d=float(re.search(r'data-duration="([\d.]+)"',open(f"{f}/index.html",encoding="utf8").read())[1]); t=tempfile.mkdtemp(); js=os.path.join(os.path.dirname(os.path.abspath(__file__)),"fotogrammi.mjs")
        subprocess.run(["node",js,f,t,*["%.2f"%x for x in np.arange(.5,d,1)]],check=True); o=[img(cv2.imread(x)) for x in sorted(glob.glob(t+"/*.jpg"))]
    else:
        c=cv2.VideoCapture(f); i=0; st=int(round(c.get(5) or 30))
        while c.grab():
            if i%st==st//2: o.append(img(c.retrieve()[1]))
            i+=1
    return np.array([x for x in o if x is not None],dtype=np.uint8)
if __name__=="__main__":
    F=sys.argv[1:]; X={f:H(f) for f in F}; R=[]
    for a,b in itertools.combinations(F,2):
        D=(X[a][:,None,:]!=X[b][None,:,:]).sum(2); R.append((100*max((D.min(1)<=31).mean(),(D.min(0)<=31).mean()),int(np.median(D.min(1))),a,b))
    R.sort(key=lambda r:(-r[0],r[1])); n=lambda f:re.sub(r"\.mp4$","",os.path.basename(f.rstrip("/")))
    print("coppie",len(R),"| fotogrammi uguali: massimo %.0f%%, media %.0f%%"%(R[0][0],np.mean([r[0] for r in R])),"| sopra il 15%:",sum(r[0]>15 for r in R))
    for p,d,a,b in R[:12]: print(f"{p:4.0f}%  distanza tipica {d:3d}  {n(a)} / {n(b)}")
