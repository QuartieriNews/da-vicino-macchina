# ritagli del reel et-corsini: ritratto di Guido Reni (pubblico dominio), stampa del duomo di Fiesole (pubblico dominio), Due Torri di Bologna (Vanni Lazzari, CC BY-SA 4.0, resa come stampa a due tinte), mappa della via (OpenStreetMap)
import cv2,numpy as np,os,sys
M=sys.argv[1]+"/chi-era-torrino-"; O="/home/claude/lab/et-corsini/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255.; lo,hi=np.percentile(y,2),np.percentile(y,98); y=np.clip((y-lo)/(hi-lo),0,1)**g
    c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32); return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    p=b+4; a=cv2.copyMakeBorder(np.asarray(a,np.float32),p,p,p,p,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    kk=cv2.GaussianBlur(k,(0,0),1.1)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.4)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,np.clip(c,0,255).astype(np.uint8)); print(n,c.shape[1],c.shape[0])
# il ritratto, ritagliato dal fondo scuro
a=cv2.imread(M+"guido-reni-1575-1642-sint-andreas-corsini-1639-bologna-pinacoteca-nazi.jpg"); a=cv2.resize(a,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA); H,W=a.shape[:2]
g=cv2.convertScaleAbs(a,alpha=1.5,beta=20); k=np.full((H,W),cv2.GC_PR_BGD,np.uint8)
def P(L): return np.array([[int(x/325*W),int(y/552*H)] for x,y in L],np.int32)
cv2.fillPoly(k,[P([(118,60),(150,12),(186,60),(190,100),(235,150),(270,240),(268,300),(262,515),(70,530),(62,300),(45,240),(40,200),(80,170),(110,130),(135,105)])],cv2.GC_PR_FGD)
cv2.fillPoly(k,[P([(130,66),(152,24),(176,62),(178,98),(220,160),(240,240),(215,320),(160,500),(90,500),(80,330),(100,200),(140,120)])],cv2.GC_FGD)
cv2.polylines(k,[P([(20,12),(28,60),(34,200),(42,330),(48,520)])],False,cv2.GC_FGD,9); k[:, :int(4/325*W)]=cv2.GC_BGD; k[int(540/552*H):]=cv2.GC_BGD; k[:, int(290/325*W):]=cv2.GC_BGD
cv2.grabCut(g,k,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); m=np.where((k==1)|(k==3),255,0).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
n,l,s,_=cv2.connectedComponentsWithStats(m); m=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8); m=cv2.GaussianBlur(m,(0,0),3); m=np.where(m>120,255,0).astype(np.uint8)
v=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(np.float32); v[...,2]=np.clip(v[...,2]*1.28+10,0,255); v[...,1]=np.clip(v[...,1]*1.05,0,255); scrivi(cv2.cvtColor(v.astype(np.uint8),cv2.COLOR_HSV2BGR),m,"ritratto.png")
b=cv2.imread(M+"fiesole-cattedrale-di-san-romolo.jpg"); b=cv2.resize(b,(1400,int(1400*b.shape[0]/b.shape[1])),interpolation=cv2.INTER_AREA); cv2.imwrite(O+"fiesole.jpg",tinta(b,(62,40,62),(250,222,168),.8).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88]); print("fiesole",b.shape)
b=cv2.imread(M+"due-torri-bologna.jpg"); b=cv2.resize(b,(1200,int(1200*b.shape[0]/b.shape[1])),interpolation=cv2.INTER_AREA); b=cv2.bilateralFilter(b,7,40,9); cv2.imwrite(O+"torri.jpg",tinta(b,(92,34,40),(250,206,140),.78).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88]); print("torri",b.shape)
b=cv2.imread(M+"mappa-via-sant-andrea-corsini.jpg"); cv2.imwrite(O+"mappa.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88]); print("mappa",b.shape)
