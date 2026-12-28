"""mg-ritaglio.py : ritagli di carta per «Il ponte Morandi della Magliana» (Teatrino, Magliana). Immagini dal magazzino, cartella immagini."""
import cv2,numpy as np,os,sys
G=sys.argv[1] if len(sys.argv)>1 else "/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/mg-morandi/assets/img"; os.makedirs(O,exist_ok=True)
def vivo(im,c=1.08,s=1.14,l=4):
    x=np.clip((im.astype(np.float32)-128)*c+128+l,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
def carta(im,m,pad=26,b=25,w=None,piede=False):
    H,W=im.shape[:2]; I=np.zeros((H+2*pad,W+2*pad,3),np.float32); I[pad:pad+H,pad:pad+W]=im; M=np.zeros((H+2*pad,W+2*pad),np.uint8); M[pad:pad+H,pad:pad+W]=m
    if piede: M[pad+H-2:]=M[pad+H-3]
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); D=cv2.GaussianBlur(cv2.dilate(M,k),(5,5),0).astype(np.float32)/255; m2=cv2.GaussianBlur(M,(3,3),0).astype(np.float32)[...,None]/255
    out=np.dstack([I*m2+np.array([230,246,253],np.float32)*(1-m2),D*255]).astype(np.uint8)
    if piede: out=out[:pad+H]
    ys,xs=np.where(out[...,3]>20); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    return cv2.resize(out,(w,int(out.shape[0]*w/out.shape[1])),interpolation=cv2.INTER_AREA) if w else out
n=lambda s:f"{G}/chi-era-magliana-{s}.jpg"
# il viadotto visto da chi guida: targhe coperte (sfocate)
v=cv2.imread(n("viadotto-morandi")); H,W=v.shape[:2]; k=W/713
def sf(x0,y0,x1,y1):
    a=[int(q*k) for q in (x0-29,y0-6,x1-29,y1-6)]; z=v[a[1]:a[3],a[0]:a[2]]; v[a[1]:a[3],a[0]:a[2]]=cv2.GaussianBlur(cv2.resize(cv2.resize(z,(5,2)),(z.shape[1],z.shape[0])),(0,0),4)
sf(408,414,444,430); sf(597,418,634,430)
cv2.imwrite(f"{O}/viadotto.jpg",vivo(v),[cv2.IMWRITE_JPEG_QUALITY,90])
# Morandi al lavoro: figura ritagliata
p=cv2.imread(n("riccardo-morandi")); H,W=p.shape[:2]; k=W/760; q=lambda L:np.array([((x-778)*k,(y-37)*k) for x,y in L],np.int32)
m=np.full((H,W),cv2.GC_BGD,np.uint8); cv2.fillPoly(m,[q([(1005,180),(1040,130),(1100,120),(1165,140),(1200,185),(1290,205),(1370,270),(1410,380),(1445,540),(1150,540),(1140,350),(1080,345),(1050,320),(1015,260)])],cv2.GC_PR_FGD); cv2.fillPoly(m,[q([(1035,180),(1090,140),(1160,165),(1190,215),(1290,225),(1360,300),(1400,420),(1420,535),(1170,535),(1165,350),(1130,315),(1085,310),(1050,260),(1025,220)])],cv2.GC_FGD)
cv2.grabCut(p,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); r=np.where((m==1)|(m==3),255,0).astype(np.uint8); r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); c,l,s,_=cv2.connectedComponentsWithStats(r); r=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8); r=cv2.medianBlur(cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)),9)
f=p.astype(np.float32); f*=np.array([1.75,1.12,1.02]); f=np.clip(f*1.22+10,0,255).astype(np.uint8); cv2.imwrite(f"{O}/morandi.png",carta(f,r,w=900,piede=True))
# Maracaibo, Maestoso
cv2.imwrite(f"{O}/maracaibo.jpg",vivo(cv2.imread(n("ponte-maracaibo"))),[cv2.IMWRITE_JPEG_QUALITY,90])
c=cv2.imread(n("cinema-maestoso")); H,W=c.shape[:2]; k=W/747; x0,y0,x1,y1=[int(z*k) for z in (818-784,775-578,1330-784,1050-578)]; cv2.imwrite(f"{O}/maestoso.jpg",vivo(c[y0:y1,x0:x1],1.12,1.12,8),[cv2.IMWRITE_JPEG_QUALITY,90])
import glob
for z in sorted(glob.glob(O+"/*")): print(os.path.basename(z),cv2.imread(z,-1).shape)
