"""ritaglio.py : ritagli di carta per «5 lettere in una tomba» (Teatrino, Ponte di Nona Lunghezza). Foto dal magazzino, cartella immagini."""
import cv2,numpy as np,os,sys
G="/home/claude/da-vicino-materiali/immagini"; O=sys.argv[1] if len(sys.argv)>1 else "/home/claude/lab/ponte-di-nona-lunghezza-chi-era-cinque-lettere/assets/img"; os.makedirs(O,exist_ok=True)
def carta(im,m,pad=26,b=21,w=None):
    H,W=im.shape[:2]; I=np.zeros((H+2*pad,W+2*pad,3),np.float32); I[pad:pad+H,pad:pad+W]=im; M=np.zeros((H+2*pad,W+2*pad),np.uint8); M[pad:pad+H,pad:pad+W]=m
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); D=cv2.GaussianBlur(cv2.dilate(M,k),(5,5),0).astype(np.float32)/255; m2=cv2.GaussianBlur(M,(3,3),0).astype(np.float32)[...,None]/255
    out=np.dstack([I*m2+np.array([230,246,253],np.float32)*(1-m2),D*255]).astype(np.uint8); ys,xs=np.where(out[...,3]>20); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    return cv2.resize(out,(w,int(out.shape[0]*w/out.shape[1])),interpolation=cv2.INTER_AREA if w<out.shape[1] else cv2.INTER_LANCZOS4) if w else out
def vivo(im,c=1.10,s=1.15,l=8):
    x=np.clip((im.astype(np.float32)-128)*c+128+l,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
def grab(im,pro,sic,no=(),it=6,ch=9):
    m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8)
    for p in pro: cv2.fillPoly(m,[np.array(p,np.int32)],cv2.GC_PR_FGD)
    for s in sic: cv2.fillPoly(m,[np.array(s,np.int32)],cv2.GC_FGD)
    for s in no: cv2.fillPoly(m,[np.array(s,np.int32)],cv2.GC_BGD)
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); r=np.where((m==1)|(m==3),255,0).astype(np.uint8)
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); r=cv2.medianBlur(cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((ch,ch),np.uint8)),7)
    n,lb,st,_=cv2.connectedComponentsWithStats(r); k=1+np.argmax(st[1:,4]); return np.where(lb==k,255,0).astype(np.uint8)
S=lambda P,k:[(int(x*k),int(y*k)) for x,y in P]
# Bacco: la figura sopra il tavolo (miniatura 480x642)
a=cv2.imread(f"{G}/chi-era-trieste-salario-caravaggio-bacchino-malato.jpg"); k=a.shape[1]/480
m=grab(a,[S([(60,60),(110,0),(250,0),(268,60),(260,130),(270,200),(318,170),(340,190),(344,300),(300,390),(330,380),(400,430),(430,498),(20,498),(5,440),(30,280),(100,200),(60,130)],k)],
 [S([(130,60),(200,40),(235,80),(240,180),(190,200),(130,180)],k),S([(130,210),(230,230),(250,380),(200,470),(50,470),(40,380),(90,250)],k),S([(280,200),(310,195),(330,280),(270,390),(230,360),(290,280)],k)])
cv2.fillPoly(m,[np.array(S([(66,58),(98,38),(132,46),(140,8),(176,2),(216,4),(256,14),(262,62),(240,96),(130,96),(118,190),(106,216),(86,216),(72,178),(80,150),(58,120)],k),np.int32)],255,cv2.LINE_AA)   # la corona di foglie
cv2.imwrite(f"{O}/bacco.png",carta(vivo(a,1.18,1.2,26),m,b=25,w=860))
# la Lupa
l=cv2.imread(f"{G}/quiz-garbatella-lupa-capitolina.jpg"); k=l.shape[1]/480
m=grab(l,[S([(25,30),(100,25),(120,65),(300,70),(400,85),(440,120),(475,250),(478,345),(110,350),(125,200),(60,160),(25,110)],k)],
 [S([(40,60),(105,60),(110,120),(70,140),(38,110)],k),S([(130,85),(300,85),(410,110),(415,190),(300,200),(140,190)],k),S([(145,190),(165,190),(170,320),(150,325)],k),S([(180,190),(205,190),(185,330),(165,335)],k),S([(255,240),(280,240),(330,330),(260,335)],k),S([(335,220),(370,220),(365,320),(315,320)],k),S([(425,170),(445,240),(455,330),(445,330),(425,250),(405,200)],k)],[S([(398,268),(412,268),(434,322),(434,336),(388,336),(388,300)],k)])
cv2.imwrite(f"{O}/lupa.png",carta(vivo(l,1.15,1.1,26),m,b=27,w=900))
# la menade che balla, col tamburello (vaso di Taranto): solo lei, senza il satiro
v=cv2.imread(f"{G}/chi-era-ponte-di-nona-lunghezza-menade-taranto.jpg"); k=v.shape[1]/480
m=np.zeros(v.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(S([(128,212),(170,196),(215,196),(262,206),(276,250),(280,300),(268,362),(262,420),(268,470),(286,528),(230,540),(160,534),(120,500),(108,440),(118,380),(112,330),(140,270)],k),np.int32)],255,cv2.LINE_AA)
cv2.imwrite(f"{O}/menade.png",carta(vivo(v,1.12,1.2,10),m,b=27,w=560))
# l'ingresso del museo
t=cv2.imread(f"{G}/chi-era-ponte-di-nona-lunghezza-terme-diocleziano-ingresso.jpg"); h,w=t.shape[:2]; t=t[int(h*.03):int(h*.97),int(w*.16):int(w*.99)]; cv2.imwrite(f"{O}/terme.jpg",vivo(t,1.06,1.12,8),[cv2.IMWRITE_JPEG_QUALITY,90])
for n in sorted(os.listdir(O)): print(n,cv2.imread(f"{O}/{n}",-1).shape,os.path.getsize(f"{O}/{n}")//1000,"kB")
