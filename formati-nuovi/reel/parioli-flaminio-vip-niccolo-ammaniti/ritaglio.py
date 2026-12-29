"""ritaglio.py : foto di Villa Ada per «La strega di Villa Ada» (Teatrino, Parioli Flaminio). Immagini dal magazzino, cartella immagini: due tinte, tempietto e pini ritagliati con il bordo di carta."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/pf-ammaniti/assets/img"; os.makedirs(O,exist_ok=True)
def due(a,scuro,chiaro,c=1.0,cl=True):
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
    if cl: g=cv2.createCLAHE(2.0,(8,8)).apply(g)
    g=g.astype(np.float32)/255; lo,hi=np.percentile(g,1),np.percentile(g,99); g=np.clip((g-lo)/(hi-lo),0,1)[...,None]**c
    return np.clip(np.array(scuro[::-1],np.float32)*(1-g)+np.array(chiaro[::-1],np.float32)*g,0,255).astype(np.uint8)
def bordo(rgb,m,f,b=14):
    m=cv2.GaussianBlur(m,(5,5),0); d=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*b+1,2*b+1))); d=cv2.GaussianBlur(d,(3,3),0); k=(m/255.)[...,None]; crema=np.full_like(rgb,(230,246,253)); o=(rgb*k+crema*(1-k)).astype(np.uint8); cv2.imwrite(f,np.dstack([o,d]))
# il bosco di notte
a=cv2.imread(f"{G}/chi-era-trieste-villa-ada-urban-park-rome-italy.jpg"); h,w=a.shape[:2]; print("bosco",w,h); k=1500/h; a=cv2.resize(a,(int(w*k),1500),interpolation=cv2.INTER_AREA); W=a.shape[1]; a=a[:,int(W*.12):int(W*.12)+1500]
cv2.imwrite(f"{O}/bosco.jpg",due(a,(16,18,48),(150,196,178),1.25),[cv2.IMWRITE_JPEG_QUALITY,88])
# il tempietto (Tempio di Flora)
a=cv2.imread(f"{G}/scritto-qui-trieste-salario-villa-ada-building-in-villa-ada-roma.jpg"); h,w=a.shape[:2]; print("tempietto",w,h); k=1400/w; a=cv2.resize(a,(1400,int(h*k)),interpolation=cv2.INTER_AREA); cv2.imwrite("/tmp/k/tempietto.jpg",a)
# i pini di giorno
a=cv2.imread(f"{G}/vip-villa-ada-01.jpg"); h,w=a.shape[:2]; print("pini",w,h); k=1400/w; a=cv2.resize(a,(1400,int(h*k)),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); cv2.imwrite("/tmp/k/pini.jpg",a)
if os.path.exists("/tmp/k/ok"):
    t=cv2.imread("/tmp/k/tempietto.jpg"); H,W=t.shape[:2]; m=np.zeros((H,W),np.uint8)
    P=(np.array([[.0,.50],[.25,.50],[.25,.22],[.24,.19],[.29,.13],[.40,.075],[.50,.05],[.60,.09],[.635,.17],[.625,.50],[.90,.52],[.90,.78],[.0,.78]])*[W,H]).astype(np.int32)
    cv2.fillPoly(m,[P],255); r=due(t,(38,26,66),(244,232,196),.9); bordo(r,m,f"{O}/tempietto.png",12)
    p=cv2.imread("/tmp/k/pini.jpg"); H,W=p.shape[:2]; b=p[...,0].astype(int); g=cv2.cvtColor(p,cv2.COLOR_BGR2GRAY); cielo=((g>112)&(b>95)).astype(np.uint8)*255; cielo[int(H*.62):]=0; cielo=cv2.morphologyEx(cielo,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); m=255-cielo; m[:int(H*.60),:int(W*.055)]=0; m[:int(H*.42),int(W*.66):]=0; m[:int(H*.36),:int(W*.23)][:, :int(W*.05)]=0
    n,l,s,_=cv2.connectedComponentsWithStats(m); q=np.zeros_like(m); q[l==1+np.argmax(s[1:,4])]=255; q[:int(H*.42),:int(W*.055)]=0
    r=due(p,(22,58,44),(246,226,150),.85); bordo(r,q,f"{O}/pini.png",9)
