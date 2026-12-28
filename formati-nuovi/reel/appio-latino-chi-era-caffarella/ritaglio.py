"""Ritagli per «La Caffarella» (Teatrino, Appio Latino): immagini dal magazzino, cartella immagini, chi-era-appio-latino-*.jpg"""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/al-chi-era-caffarella/assets/img"; os.makedirs(O,exist_ok=True)
def carta(im,m,pad=26,b=25,w=None,piede=False):
    H,W=im.shape[:2]; I=np.zeros((H+2*pad,W+2*pad,3),np.float32); I[pad:pad+H,pad:pad+W]=im; M=np.zeros((H+2*pad,W+2*pad),np.uint8); M[pad:pad+H,pad:pad+W]=m
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); D=cv2.GaussianBlur(cv2.dilate(M,k),(5,5),0).astype(np.float32)/255; m2=cv2.GaussianBlur(M,(3,3),0).astype(np.float32)[...,None]/255
    col=I*m2+np.array([230,246,253],np.float32)*(1-m2); out=np.dstack([col,D*255]).astype(np.uint8)
    if piede: out=out[:pad+H]
    ys,xs=np.where(out[...,3]>20); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    return cv2.resize(out,(w,int(out.shape[0]*w/out.shape[1])),interpolation=cv2.INTER_AREA) if w else out
def vivo(im,c=1.10,s=1.12,l=6):
    x=np.clip((im.astype(np.float32)-128)*c+128+l,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
def grab(im,poli,sic,it=6):
    s=.5; a=cv2.resize(im,None,fx=s,fy=s); m=np.full(a.shape[:2],cv2.GC_BGD,np.uint8); cv2.fillPoly(m,[(np.array(poli)*s).astype(np.int32)],cv2.GC_PR_FGD)
    for q in sic: cv2.fillPoly(m,[(np.array(q)*s).astype(np.int32)],cv2.GC_FGD)
    cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); r=np.where((m==1)|(m==3),255,0).astype(np.uint8); r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(r); r=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8); r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8)); r=cv2.resize(r,(im.shape[1],im.shape[0])); return cv2.medianBlur((r>127).astype(np.uint8)*255,11)
L=lambda n:cv2.imread(f"{G}/chi-era-appio-latino-{n}.jpg")
e=L("erode-attico"); m=grab(e,[(90,480),(100,200),(330,140),(700,150),(780,300),(800,820),(1000,930),(1275,1100),(1275,1400),(1080,1690),(880,1800),(360,1800),(270,1500),(90,900)],[[(200,420),(420,230),(640,280),(690,560),(560,900),(340,860)],[(420,1100),(760,980),(1120,1160),(900,1550),(480,1650)]])
cv2.imwrite(f"{O}/erode.png",carta(vivo(e,1.12,1.1,4),m,w=820,piede=True))
r=L("statua-di-regilla"); m=grab(r,[(250,480),(330,120),(520,0),(740,0),(860,200),(980,700),(960,1100),(960,1760),(1000,1900),(300,1900),(330,1500),(260,800)],[[(420,300),(620,120),(760,400),(840,900),(780,1500),(520,1500),(440,900)]])
cv2.imwrite(f"{O}/regilla.png",carta(vivo(r,1.2,1.0,22),m,w=620))
s=L("sepolcro-stampa"); cv2.imwrite(f"{O}/_s.jpg",s)
p=L("epigrafe"); cv2.imwrite(f"{O}/_p.jpg",p)
# il sepolcro nella tavola di fine Ottocento (libro digitalizzato dal Rijksmuseum)
for f in ("_s.jpg","_p.jpg"): os.path.exists(f"{O}/{f}") and os.remove(f"{O}/{f}")
k=s.shape[1]/480; c=s[int(62*k):int(163*k),int(276*k):int(392.5*k)]; c=cv2.resize(c,(940,int(940*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_CUBIC); c=cv2.convertScaleAbs(c,alpha=1.18,beta=2); c=(c.astype(np.float32)*np.array([.86,.96,1.04],np.float32)).clip(0,255).astype(np.uint8); cv2.imwrite(f"{O}/sepolcro.jpg",c,[cv2.IMWRITE_JPEG_QUALITY,90])
mk=np.zeros(p.shape[:2],np.uint8); [cv2.line(mk,u,v,255,34) for u,v in (((0,88),(1280,212)),((0,800),(1280,872)))]; mk=np.where((mk>0)&(cv2.dilate((cv2.cvtColor(p,cv2.COLOR_BGR2GRAY)<118).astype(np.uint8),np.ones((9,9),np.uint8))>0),255,0).astype(np.uint8); p=cv2.inpaint(p,mk,7,cv2.INPAINT_TELEA)
q=np.array([(1497,114),(1504,91),(1940,91),(1948,126),(1926,140),(1921,164),(1900,180),(1888,556),(1565,556),(1552,190),(1530,165),(1500,132)],np.float32); q=((q-np.array([1482,65]))*1280/480).astype(np.int32); m=np.zeros(p.shape[:2],np.uint8); cv2.fillPoly(m,[q],255); cv2.imwrite(f"{O}/epigrafe.png",carta(vivo(p,1.1,1.0,4),m,w=560))
u=L("sant-urbano"); cv2.imwrite(f"{O}/urbano.jpg",cv2.resize(vivo(u,1.05,1.08,4),(900,int(900*u.shape[0]/u.shape[1])),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
a=L("sant-urbano-affreschi"); a=a[:int(a.shape[0]*.86)]; cv2.imwrite(f"{O}/affresco.jpg",cv2.resize(vivo(a,1.06,1.1,2),(960,int(960*a.shape[0]/a.shape[1])),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
z=cv2.imread(f"{G}/chi-era-cassia-cicero-denounces-catiline-in-the-roman-senate-by-cesare-maccari-4.jpg"); h,w=z.shape[:2]; z=z[int(h*.26):int(h*.80),int(w*.0):int(w*.62)]; cv2.imwrite(f"{O}/senato.jpg",cv2.resize(vivo(z,1.05,1.08,4),(1080,int(1080*z.shape[0]/z.shape[1])),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
import glob
for n in sorted(glob.glob(O+"/*")): print(os.path.basename(n),cv2.imread(n,-1).shape,os.path.getsize(n)//1000,"kB")
