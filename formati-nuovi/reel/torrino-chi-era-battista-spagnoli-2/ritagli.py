# ritagli del reel et-spagnoli (immagini del magazzino, catalogo-chi-era.csv): ritratto inciso, Erasmo di Durer, First Folio, medaglia, mosaico di Virgilio
import cv2,numpy as np,sys,os
M=sys.argv[1]+"/chi-era-torrino-"; O="/home/claude/lab/et-spagnoli/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255.; lo,hi=np.percentile(y,2),np.percentile(y,98); y=np.clip((y-lo)/(hi-lo),0,1)**g
    c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32); return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    p=b+4; a=cv2.copyMakeBorder(np.asarray(a,np.float32),p,p,p,p,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    kk=cv2.GaussianBlur(k,(0,0),1.1)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.4)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,np.clip(c,0,255).astype(np.uint8)); print(n,c.shape[1],c.shape[0])
def larg(a,w): return cv2.resize(a,(w,int(w*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_AREA)
pieno=lambda a:np.full(a.shape[:2],255,np.uint8)
a=cv2.imread(M+"baptista-mantuanus-carmelita-pa09162-cropped.jpg"); H,W=a.shape[:2]; print(W,H); a=larg(a[int(.015*H):int(.985*H),int(.02*W):int(.975*W)],1000); scrivi(tinta(a,(74,28,40),(252,232,196),.85),pieno(a),"ritratto.png")
# la figura sola, dentro la cornice
h,w=a.shape[:2]; f=a[int(.245*h):int(.775*h),int(.245*w):int(.77*w)]; f=larg(f,820); k=np.full(f.shape[:2],cv2.GC_PR_BGD,np.uint8); fh,fw=f.shape[:2]
q=lambda L:np.array([[int(x*fw),int(y*fh)] for x,y in L],np.int32)
cv2.imwrite("/tmp/fig.jpg",f)
a=cv2.imread(M+"erasmus-of-rotterdam-met-dp102202.jpg"); H,W=a.shape[:2]; a=larg(a[int(.02*H):int(.97*H),int(.03*W):int(.97*W)],1000); scrivi(tinta(a,(24,42,72),(250,238,208),.9),pieno(a),"erasmo.png")
a=cv2.imread(M+"first-page-first-folio-love-s-labors-lost.jpg"); a=larg(a,1300); g=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); k=np.where((g[...,2]<246)|(g[...,1]>14),255,0).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(k); k=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8); ys,xs=np.where(k>0); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max(); v=a[y0:y1,x0:x1].astype(np.float32)*np.array([.88,.96,1.0]); scrivi(v,k[y0:y1,x0:x1],"folio.png",17)
a=cv2.imread(M+"mea-medaglia-di-battista-spagnoli-beato-teologo-e-poeta-carmelitano-15.jpg"); H,W=a.shape[:2]; a=larg(a,900); H,W=a.shape[:2]; k=np.zeros((H,W),np.uint8); cx,cy,r=int(.505*W),int(.50*H),int(.435*W); cv2.circle(k,(cx,cy),r,255,-1); a=a[cy-r:cy+r,cx-r:cx+r]; k=k[cy-r:cy+r,cx-r:cx+r]; scrivi(tinta(a,(60,26,20),(248,200,104),.55),k,"medaglia.png")
a=cv2.imread(M+"virgil-mosaic-in-the-bardo-national-museum-tunis-12241228546.jpg"); a=larg(a,1000); v=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(np.float32); v[...,1]=np.clip(v[...,1]*1.35,0,255); scrivi(cv2.cvtColor(v.astype(np.uint8),cv2.COLOR_HSV2BGR),pieno(a),"virgilio.png")
