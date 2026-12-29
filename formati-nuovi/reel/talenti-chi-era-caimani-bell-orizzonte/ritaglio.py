"""ritaglio.py : foto per «Largo Caimani del Bell'Orizzonte» (Teatrino, Talenti). Dal magazzino, cartella immagini: l'Aniene da Ponte Nomentano (due tinte, giorno e sera) e il ponte ritagliato con il bordo di carta."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/ta-caimani/assets/img"; os.makedirs(O,exist_ok=True)
def due(a,scuro,chiaro,c=1.0):
    g=cv2.createCLAHE(2.0,(8,8)).apply(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)).astype(np.float32)/255; lo,hi=np.percentile(g,1),np.percentile(g,99); g=np.clip((g-lo)/(hi-lo),0,1)[...,None]**c
    return np.clip(np.array(scuro[::-1],np.float32)*(1-g)+np.array(chiaro[::-1],np.float32)*g,0,255).astype(np.uint8)
def bordo(rgb,m,f,b=12):
    m=cv2.GaussianBlur(m,(5,5),0); d=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*b+1,2*b+1))),(3,3),0); k=(m/255.)[...,None]; o=(rgb*k+np.full_like(rgb,(230,246,253))*(1-k)).astype(np.uint8); cv2.imwrite(f,np.dstack([o,d]))
a=cv2.imread(f"{G}/chi-era-montesacro-aniene-da-ponte-nomentano.jpg"); h,w=a.shape[:2]; print("aniene",w,h); k=1500/w; a=cv2.resize(a,(1500,int(h*k)),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); H,W=a.shape[:2]
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); cielo=(g>205).astype(np.uint8)*255; cielo[int(H*.36):]=0; cielo=cv2.morphologyEx(cielo,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); m=255-cielo; n,l,s,_=cv2.connectedComponentsWithStats(m); q=np.zeros_like(m); q[l==1+np.argmax(s[1:,4])]=255
bordo(due(a,(20,74,66),(236,238,170),.85),q,f"{O}/aniene.png",8); bordo(due(a,(26,30,48),(150,158,170),1.1),q,f"{O}/aniene-sera.png",8)
a=cv2.imread(f"{G}/scritto-qui-montesacro-ponte-nomentano-stadteinwarts-richtung-westnordwest-die-bruck.jpg"); h,w=a.shape[:2]; print("ponte",w,h); k=1500/w; a=cv2.resize(a,(1500,int(h*k)),interpolation=cv2.INTER_AREA); H,W=a.shape[:2]
P=np.array([[0,.70],[.10,.62],[.30,.60],[.303,.33],[.36,.315],[.385,.37],[.392,.295],[.5625,.125],[.785,.215],[.778,.30],[.80,.285],[.81,.66],[.90,.70],[1,.76],[1,1],[0,1]]); m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[(P*[W,H]).astype(np.int32)],255); bordo(due(a,(30,28,46),(206,196,176),.9),m,f"{O}/ponte.png",11)
