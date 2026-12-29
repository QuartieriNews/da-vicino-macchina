"""ritaglio.py : ritagli di carta per «Garibaldi beffa i cannoni del papa: Castel Giubileo» (Teatrino, Fidene Serpentara). Immagini dal magazzino, cartella immagini."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini/chi-era-fidene-serpentara-"; O="/home/claude/lab/fs-castel/assets/img"; os.makedirs(O,exist_ok=True)
def carta(im,m,pad=26,b=25,piede=False,w=None):
    H,W=im.shape[:2]; I=np.zeros((H+2*pad,W+2*pad,3),np.float32); I[pad:pad+H,pad:pad+W]=im; M=np.zeros((H+2*pad,W+2*pad),np.uint8); M[pad:pad+H,pad:pad+W]=m
    if piede: M[pad+H-2:]=M[pad+H-3]
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); D=cv2.GaussianBlur(cv2.dilate(M,k),(5,5),0).astype(np.float32)/255; m2=cv2.GaussianBlur(M,(3,3),0).astype(np.float32)[...,None]/255
    col=I*m2+np.array([230,246,253],np.float32)*(1-m2); out=np.dstack([col,D*255]).astype(np.uint8)
    if piede: out=out[:pad+H]
    ys,xs=np.where(out[...,3]>20); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    if w: out=cv2.resize(out,(w,int(out.shape[0]*w/out.shape[1])),interpolation=cv2.INTER_AREA)
    return out
def grab(im,pf,sic,it=6):
    s=600/im.shape[1]; q=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); m=np.full(q.shape[:2],cv2.GC_BGD,np.uint8); cv2.fillPoly(m,[np.array(pf,np.float32).astype(np.int32)],cv2.GC_PR_FGD)
    for z in sic: cv2.fillPoly(m,[np.array(z,np.int32)],cv2.GC_FGD)
    cv2.grabCut(q,m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK); r=np.where((m==1)|(m==3),255,0).astype(np.uint8); r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(r); r=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8); r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    r=cv2.resize(r,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC); return np.where(cv2.GaussianBlur(r,(15,15),0)>127,255,0).astype(np.uint8)
a=cv2.imread(G+"garibaldi-alinari-1866.jpg"); H,W=a.shape[:2]
# coordinate su una copia larga 600 (alta 710)
PF=[(0,709),(0,470),(60,440),(120,380),(190,310),(245,285),(222,250),(205,190),(210,60),(290,15),(385,15),(420,100),(425,230),(390,260),(480,330),(540,400),(599,560),(599,709)]
SI=[[(60,700),(120,460),(240,340),(330,300),(440,360),(520,500),(560,700)],[(240,130),(330,120),(390,140),(380,220),(330,270),(250,280),(232,220)],[(225,75),(370,35),(385,100),(235,130)]]
m=grab(a,PF,SI); x=np.clip((a.astype(np.float32)-128)*1.18+136,0,255).astype(np.uint8); cv2.imwrite(f"{O}/garibaldi.png",carta(x,m,piede=True,w=1000,b=33))
p=cv2.imread(G+"garibaldi-a-mentana.jpg"); cv2.imwrite(f"{O}/quadro.jpg",cv2.convertScaleAbs(p,alpha=1.15,beta=10)[60:640,40:1180],[cv2.IMWRITE_JPEG_QUALITY,90])
f=cv2.imread(G+"garibaldini-a-passo-corese-ferat-1867.jpg"); h=f.shape[0]; cv2.imwrite(f"{O}/stampa.jpg",cv2.convertScaleAbs(f[int(h*.03):int(h*.87),30:-40],alpha=1.2,beta=-14),[cv2.IMWRITE_JPEG_QUALITY,88])
for n in sorted(os.listdir(O)): print(n,cv2.imread(f"{O}/{n}",-1).shape,os.path.getsize(f"{O}/{n}")//1000,"kB")
