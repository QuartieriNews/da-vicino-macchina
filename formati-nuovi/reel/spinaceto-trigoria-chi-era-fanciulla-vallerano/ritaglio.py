"""ritaglio.py : ritagli di carta per «La ragazza col diamante» (Teatrino, Spinaceto Trigoria). Foto dal magazzino, cartella immagini (vip-*-tomba-*.jpg e vip-palazzo-massimo-il-medagliere-01.jpg)."""
import cv2,numpy as np,os,sys
G=sys.argv[1] if len(sys.argv)>1 else "/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/st-vallerano/assets/img"; os.makedirs(O,exist_ok=True)
def carta(im,m,pad=26,b=21,w=None):
    H,W=im.shape[:2]; I=np.zeros((H+2*pad,W+2*pad,3),np.float32); I[pad:pad+H,pad:pad+W]=im; M=np.zeros((H+2*pad,W+2*pad),np.uint8); M[pad:pad+H,pad:pad+W]=m
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); D=cv2.GaussianBlur(cv2.dilate(M,k),(5,5),0).astype(np.float32)/255; m2=cv2.GaussianBlur(M,(3,3),0).astype(np.float32)[...,None]/255
    out=np.dstack([I*m2+np.array([230,246,253],np.float32)*(1-m2),D*255]).astype(np.uint8); ys,xs=np.where(out[...,3]>20); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    return cv2.resize(out,(w,int(out.shape[0]*w/out.shape[1])),interpolation=cv2.INTER_AREA if w<out.shape[1] else cv2.INTER_LANCZOS4) if w else out
def vivo(im,c=1.10,s=1.15,l=8):
    x=np.clip((im.astype(np.float32)-128)*c+128+l,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
def grab(im,pro,sic,it=6,tieni=1):
    m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8)
    for p in pro: cv2.fillPoly(m,[np.array(p,np.int32)],cv2.GC_PR_FGD)
    for s in sic: cv2.fillPoly(m,[np.array(s,np.int32)],cv2.GC_FGD)
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); r=np.where((m==1)|(m==3),255,0).astype(np.uint8)
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((4,4),np.uint8)); return cv2.medianBlur(cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((11,11),np.uint8)),7)
def ell(sh,cx,cy,rx,ry,a=0): m=np.zeros(sh[:2],np.uint8); cv2.ellipse(m,((cx,cy),(2*rx,2*ry),a),255,-1,cv2.LINE_AA); return m
# la bambola d'avorio: testa, busto, gamba, avambraccio
a=cv2.imread(f"{G}/vip-bambola-d-avorio-tomba-2-di-01.jpg")
m=grab(a,[[(135,40),(230,40),(320,60),(330,170),(300,260),(150,262),(135,170)],[(115,320),(165,290),(290,290),(360,345),(345,420),(330,440),(330,590),(365,640),(372,805),(300,870),(170,866),(65,800),(105,600),(130,440)],[(222,830),(385,815),(345,1085),(330,1200),(325,1300),(315,1422),(270,1422),(250,1090)],[(365,560),(462,560),(445,750),(365,740)]],
 [[(170,90),(290,90),(290,190),(240,235),(170,190)],[(160,330),(310,330),(300,420),(290,640),(340,780),(230,810),(100,770),(150,620),(160,420)],[(250,880),(345,850),(310,1060),(275,1060)],[(275,1100),(310,1100),(305,1380),(285,1380)],[(385,590),(445,590),(420,720),(388,700)]])
cv2.imwrite(f"{O}/bambola.png",carta(vivo(a),m,b=27,w=620))
# lo specchio: disco e manico
c=cv2.imread(f"{G}/vip-specchio-d-argento-tomba-2-di-01.jpg"); m=ell(c.shape,498,468,414,412)
m=cv2.bitwise_or(m,grab(c,[[(130,720),(860,720),(700,880),(560,960),(540,1100),(560,1330),(530,1430),(480,1450),(430,1400),(420,1330),(450,1100),(440,960),(300,880)]],[[(140,735),(200,820),(320,900),(450,950),(540,950),(680,895),(800,810),(855,730),(800,740),(660,850),(500,890),(330,850),(190,730)],[(460,900),(530,900),(515,1050),(530,1330),(490,1410),(445,1330),(470,1100)]])); cv2.imwrite(f"{O}/specchio.png",carta(vivo(c,1.12,1.0,14),m,w=760))
# le due spille
d=cv2.imread(f"{G}/vip-spilla-d-oro-e-granato-tomba-01.jpg"); cv2.imwrite(f"{O}/spilla1.png",carta(vivo(d,1.08,1.1,6),ell(d.shape,254,276,197,239,-4),w=620))
e=cv2.imread(f"{G}/vip-spilla-d-oro-e-granati-tomba-01.jpg"); cv2.imwrite(f"{O}/spilla2.png",carta(vivo(e,1.08,1.1,6),ell(e.shape,264,222,102,174,-1),w=440))
# conchiglia d'argento e spilloni d'ambra
f=cv2.imread(f"{G}/vip-argento-e-bastoncini-d-ambra-tomba-01.jpg")
m=grab(f,[[(355,50),(620,40),(680,170),(640,290),(500,335),(330,320),(255,230),(270,140)],[(20,330),(320,35),(335,50),(60,352),(30,352)],[(612,35),(632,35),(940,325),(925,352),(890,345)]],[[(390,70),(590,70),(650,190),(500,310),(350,290),(290,200)],[(45,335),(310,55),(318,60),(55,342)],[(628,48),(925,325),(915,338),(895,325)]])
cv2.imwrite(f"{O}/ambra.png",carta(vivo(f,1.1,1.2,10),m,b=17,w=900))
# la vetrina di Palazzo Massimo
h=cv2.imread(f"{G}/vip-palazzo-massimo-il-medagliere-01.jpg")[250:1950,60:1860]; cv2.imwrite(f"{O}/vetrina.jpg",cv2.resize(vivo(h,1.05,1.1,10),(900,850),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
for n in sorted(os.listdir(O)): print(n,cv2.imread(f"{O}/{n}",-1).shape,os.path.getsize(f"{O}/{n}")//1000,"kB")
