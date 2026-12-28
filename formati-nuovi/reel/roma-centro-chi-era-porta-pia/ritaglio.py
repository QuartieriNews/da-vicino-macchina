"""rc-ritaglio.py : ritagli di carta per «Chi era la Pia di Porta Pia?» (Teatrino, Roma Centro). Immagini dal magazzino, cartella immagini."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/rc-porta-pia/assets/img"; os.makedirs(O,exist_ok=True)
def carta(im,m,pad=26,b=25,piede=False,w=None):
    """figura ritagliata con il bordo di carta; piede: il bordo in basso resta tagliato dritto"""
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
    """GrabCut: poli = contorno largo, sic = zone sicure"""
    m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8); cv2.fillPoly(m,[np.array(poli,np.int32)],cv2.GC_PR_FGD)
    for s in sic: cv2.fillPoly(m,[np.array(s,np.int32)],cv2.GC_FGD)
    cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); r=np.where((m==1)|(m==3),255,0).astype(np.uint8)
    r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(r); r=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8); return cv2.medianBlur(cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),9)
F=1280/600
# Pio IV
p=cv2.imread(f"{G}/chi-era-roma-centro-papa-pio-iv-1600.jpg"); q=lambda L:[((x-615)*F,(y-124)*F) for x,y in L]
m=grab(p,q([(618,886),(640,760),(700,680),(790,625),(785,470),(792,360),(840,262),(900,245),(990,275),(1042,340),(1045,440),(1120,490),(1155,600),(1216,700),(1216,886)]),[q([(650,884),(720,700),(860,650),(1000,640),(1140,620),(1205,740),(1210,884)]),q([(812,350),(880,262),(960,275),(1020,340),(1020,450),(1000,560),(880,640),(815,600),(806,480)])])
cv2.imwrite(f"{O}/pio.png",carta(vivo(p),m,piede=True,w=860))
# Michelangelo
a=cv2.imread(f"{G}/chi-era-roma-centro-michelangelo-daniele-da-volterra.jpg"); q=lambda L:[((x-5)*F,(y-90)*F) for x,y in L]
B=[(75,860),(60,760),(70,660),(42,545),(62,470),(140,370),(205,315),(222,292),(186,255),(178,190),(196,140),(250,118),(310,126),(342,160),(352,215),(358,290),(362,350),(350,392),(400,470),(470,550),(500,620),(552,684),(556,730),(545,800),(520,845),(470,862)]
H0=[(222,292),(186,255),(178,190),(196,140),(250,118),(310,126),(342,160),(352,215),(358,290),(362,350),(350,392),(290,372),(240,322)]
m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(q(B),np.int32)],255); hh=grab(a,q([(x+(8 if x>270 else -8),y-4) for x,y in H0]),[q([(205,170),(250,135),(320,150),(340,220),(346,330),(330,380),(280,350),(222,270)])]); kk=np.zeros_like(m); cv2.fillPoly(kk,[np.array(q([(150,90),(400,90),(400,330),(230,330),(205,300),(150,300)]),np.int32)],255); m=np.where(kk>0,hh,m).astype(np.uint8); m=cv2.medianBlur(m,11); m=m[:int((862-90)*F)]; a2=vivo(a,1.16,1.25,10)[:m.shape[0]]
cv2.imwrite(f"{O}/mich.png",carta(a2,m,piede=True,w=900))
# la testa sola
y1=int((400-90)*F); x0,x1=int((165-5)*F),int((375-5)*F); mt=hh.copy(); mt[int((396-90)*F):]=0; cv2.imwrite(f"{O}/testa.png",carta(vivo(a,1.16,1.2,10)[:y1,x0:x1],mt[:y1,x0:x1],w=520))
# il quadro di Passignano: il papa e Michelangelo con il modello
z=cv2.imread(f"{G}/chi-era-roma-centro-passignano-michelangelo-e-pio-iv.jpg"); q0=lambda x,y:(int((x-1225)*F),int((y-5)*F)); (x0,y0),(x1,y1)=q0(1395,225),q0(1822,640); cv2.imwrite(f"{O}/quadro.jpg",cv2.convertScaleAbs(vivo(z,1.12,1.1,14)[y0:y1,x0:x1],alpha=1.12,beta=8),[cv2.IMWRITE_JPEG_QUALITY,88])
# la porta, lato della citta'
f=cv2.imread(f"{G}/scritto-qui-trieste-salario-via-nomentana-porta-pia-rome-italy.jpg"); K=1920/700
Q=[(101,584),(103,300),(96,268),(142,264),(148,262),(160,256),(172,262),(186,260),(196,254),(210,260),(224,258),(236,252),(250,256),(256,250),(256,140),(249,104),(300,66),(300,40),(340,28),(390,36),(392,55),(438,78),(440,118),(428,132),(428,245),(443,244),(455,234),(470,240),(487,240),(500,232),(514,238),(532,236),(543,228),(556,234),(570,234),(618,230),(618,250),(612,264),(614,588),(103,588)]
m=np.zeros(f.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([((x-5)*K,(y-5)*K) for x,y in Q],np.int32)],255); b_,g_,r_=[f[...,i].astype(int) for i in(0,1,2)]; sky=((b_-r_)>38); m[sky]=0; m=cv2.morphologyEx(cv2.medianBlur(m,7),cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); m[int(583*K):]=0
v=vivo(f,1.08,1.18,8); yT=int((286-5)*K); xa,xb=int((222-5)*K),int((460-5)*K)
su=m.copy(); su[yT:]=0; su[:, :int((249-5)*K)]=0; su[:, int((440-5)*K):]=0; n,l,st,_=cv2.connectedComponentsWithStats(su); su=np.where(l==1+np.argmax(st[1:,4]),su,0).astype(np.uint8); su=cv2.morphologyEx(su,cv2.MORPH_OPEN,np.ones((41,3),np.uint8)); giu=m.copy(); s2=su.copy(); giu[(s2>0)]=0; n,l,st,_=cv2.connectedComponentsWithStats(giu); giu=np.where(l==1+np.argmax(st[1:,4]),giu,0).astype(np.uint8)
def pezzo(mm,n): 
    o=carta(v,mm,b=19); return o
A=np.zeros_like(m); cv2.imwrite(f"{O}/porta.png",cv2.resize(carta(v,m,b=19),None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA))
# attico e corpo separati, stessa scala: scrivo anche gli scostamenti
def bb(mm): ys,xs=np.where(mm>0); return xs.min(),ys.min(),xs.max(),ys.max()
print("porta",bb(m),"attico",bb(su),"corpo",bb(giu)); cv2.imwrite(f"{O}/attico.png",cv2.resize(carta(v,su,b=19),None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA)); cv2.imwrite(f"{O}/corpo.png",cv2.resize(carta(v,giu,b=19),None,fx=.72,fy=.72,interpolation=cv2.INTER_AREA))
# il bacile vero, in alto a sinistra sulla facciata
x,y=int((193-5)*K),int((339-5)*K); c=f[y-92:y+92,x-92:x+92]; c=cv2.resize(vivo(c,1.15,1.1,8),(640,640),interpolation=cv2.INTER_CUBIC); cv2.imwrite(f"{O}/bacile.jpg",c,[cv2.IMWRITE_JPEG_QUALITY,90])
# l'iscrizione vera sulla cima: «fulmine tactam», colpita dal fulmine
c=f[304:370,812:1046]; c=cv2.resize(vivo(c,1.12,1.05,2),None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); c=cv2.addWeighted(c,1.35,cv2.GaussianBlur(c,(0,0),4),-.35,0); cv2.imwrite(f"{O}/iscrizione.jpg",c,[cv2.IMWRITE_JPEG_QUALITY,90])
import glob
for n in sorted(glob.glob(O+"/*")): print(os.path.basename(n),cv2.imread(n,-1).shape,os.path.getsize(n)//1000,"kB")
