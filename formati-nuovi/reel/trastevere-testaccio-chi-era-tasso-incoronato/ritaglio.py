"""ritaglio.py : ritagli di carta per «Incoronato da morto» (Teatrino, Trastevere Testaccio). Immagini dal magazzino, cartella immagini (chi-era-trastevere-testaccio-*.jpg)."""
import cv2,numpy as np,os,sys
G=sys.argv[1] if len(sys.argv)>1 else "/home/claude/da-vicino-materiali/immagini"; N="chi-era-trastevere-testaccio-"; O="/home/claude/lab/tt-tasso/assets/img"; os.makedirs(O,exist_ok=True)
def carta(im,m,pad=26,b=25,piede=False,w=None):
    H,W=im.shape[:2]; I=np.zeros((H+2*pad,W+2*pad,3),np.float32); I[pad:pad+H,pad:pad+W]=im; M=np.zeros((H+2*pad,W+2*pad),np.uint8); M[pad:pad+H,pad:pad+W]=m
    if piede: M[pad+H-2:]=M[pad+H-3]
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); D=cv2.GaussianBlur(cv2.dilate(M,k),(5,5),0).astype(np.float32)/255; m2=cv2.GaussianBlur(M,(3,3),0).astype(np.float32)[...,None]/255
    col=I*m2+np.array([230,246,253],np.float32)*(1-m2); out=np.dstack([col,D*255]).astype(np.uint8)
    if piede: out=out[:pad+H]
    ys,xs=np.where(out[...,3]>20); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    if w: out=cv2.resize(out,(w,int(out.shape[0]*w/out.shape[1])),interpolation=cv2.INTER_AREA)
    return out
def vivo(im,c=1.10,s=1.12,l=6):
    x=np.clip((im.astype(np.float32)-128)*c+128+l,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
def grab(im,poli,sic,it=5):
    m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8); cv2.fillPoly(m,[np.array(poli,np.int32)],cv2.GC_PR_FGD)
    for s in sic: cv2.fillPoly(m,[np.array(s,np.int32)],cv2.GC_FGD)
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); r=np.where((m==1)|(m==3),255,0).astype(np.uint8)
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(r); r=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8); return cv2.medianBlur(cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),9)
def gamma(im,g): return (255*(im/255.0)**g).astype(np.uint8)
# Tasso, il quadro: solo schiarito
a=cv2.imread(f"{G}/{N}tasso.jpg"); a=vivo(gamma(a,.62),1.08,1.05,6)[18:606,6:494]; a=cv2.resize(a,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_LANCZOS4); cv2.imwrite(f"{O}/tasso.jpg",a,[cv2.IMWRITE_JPEG_QUALITY,90])
# Leopardi: 500x521, ingrandito due volte e ritagliato
b=cv2.imread(f"{G}/{N}leopardi.jpg"); b=cv2.resize(b,None,fx=2,fy=2,interpolation=cv2.INTER_LANCZOS4); K=2*500/390; q=lambda L:[((x-405)*K,(y-54)*K) for x,y in L]
m=grab(b,q([(405,460),(405,425),(440,345),(520,285),(505,262),(490,190),(470,120),(490,75),(560,52),(640,62),(680,120),(676,170),(660,215),(655,255),(720,310),(770,350),(790,420),(792,460)]),[q([(412,456),(450,350),(530,300),(515,250),(505,180),(520,120),(570,75),(630,90),(660,130),(650,220),(640,265),(710,325),(755,370),(770,456)])])
z=vivo(gamma(b,.80),1.06,1.08,4); z=cv2.addWeighted(z,1.3,cv2.GaussianBlur(z,(0,0),3),-.3,0); cv2.imwrite(f"{O}/leo.png",carta(z,m,piede=True,w=980))
# la chiesa di Sant'Onofrio, dal quadro di Albert Eichhorn
c=cv2.imread(f"{G}/{N}terrazza.jpg"); K=1280/900; q=lambda L:[((x-918)*K,(y-8)*K) for x,y in L]
m=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(q([(1290,515),(1262,498),(1300,440),(1306,290),(1290,272),(1300,258),(1378,252),(1376,238),(1390,226),(1392,204),(1396,226),(1408,240),(1406,250),(1424,252),(1424,122),(1444,104),(1452,82),(1458,42),(1464,42),(1470,82),(1482,104),(1502,124),(1498,232),(1605,240),(1582,262),(1650,205),(1660,188),(1690,186),(1816,92),(1816,520),(1700,520),(1600,522)]),np.int32)],255)
cv2.imwrite(f"{O}/chiesa.png",carta(vivo(gamma(c,.78),1.06,1.05,6)[:int(512*K)],m[:int(512*K)],piede=True,b=19,w=800))
# la quercia com'e' oggi
d=cv2.imread(f"{G}/{N}quercia.jpg"); K=1280/900; x0,y0,x1,y1=[int(v*K) for v in(345,2,875,560)]; d=vivo(gamma(d,.62),1.12,1.15,4)[y0:y1,x0:x1]; cv2.imwrite(f"{O}/quercia.jpg",d,[cv2.IMWRITE_JPEG_QUALITY,90])
for n in sorted(os.listdir(O)): print(n,cv2.imread(f"{O}/{n}",-1).shape,os.path.getsize(f"{O}/{n}")//1000,"kB")
