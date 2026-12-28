"""sb-ritaglio.py : ritagli per «San Basilio per due monete d'oro» (Teatrino, San Basilio Ponte Mammolo). Immagini dal magazzino, cartella immagini."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/sb-casale/assets/img"; os.makedirs(O,exist_ok=True); N="chi-era-san-basilio-ponte-mammolo-"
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
# il fiorino del 1323
f=cv2.imread(f"{G}/chi-era-pietralata-firenze-fiorino-d-oro-1323.jpg"); s=1200/f.shape[1]; f=cv2.resize(f,(1200,int(f.shape[0]*s)),interpolation=cv2.INTER_AREA)
m=np.zeros(f.shape[:2],np.uint8); cv2.fillPoly(m,[cv2.ellipse2Poly((602,601),(478,474),0,0,360,2)],255)
f=vivo(f,1.12,1.35,8); fl=f.astype(np.float32); fl[...,0]*=.72; fl[...,1]*=.98; fl[...,2]*=1.08; f=np.clip(fl,0,255).astype(np.uint8)
cv2.imwrite(f"{O}/fiorino.png",carta(f,m,b=33,w=720))
# il Foro di Augusto con la casa dei Cavalieri
p=f"{G}/{N}casa-cavalieri-rodi.jpg"
if os.path.exists(p):
    a=cv2.imread(p); a=a[:903]; m=np.zeros(a.shape[:2],np.uint8)
    cv2.fillPoly(m,[np.array([(232,903),(232,522),(300,476),(324,436),(316,288),(440,251),(596,298),(872,275),(985,262),(1000,240),(1027,234),(1028,214),(1050,208),(1051,94),(1074,86),(1113,63),(1130,78),(1155,70),(1178,92),(1181,128),(1203,148),(1280,126),(1280,903)],np.int32)],255)
    cv2.imwrite(f"{O}/foro.png",carta(vivo(a,1.10,1.18,12)[:,225:],m[:,225:],b=25,piede=True))
# lo scavo del 1930, con il casale e la torre (miniatura di 330 px, senza la riga stampata sotto)
p=f"{G}/{N}scavo-1930.jpg"
if os.path.exists(p):
    a=cv2.imread(p)[4:208,3:327]; a=cv2.resize(a,None,fx=3.2,fy=3.2,interpolation=cv2.INTER_LANCZOS4); a=cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),3.5),-.5,0).astype(np.float32)
    R=np.random.default_rng(3); a=np.clip((a-128)*1.08+134+cv2.GaussianBlur(R.normal(0,26,a.shape[:2]).astype(np.float32),(0,0),1.1)[...,None],0,255)/255; a=a*np.array([205,232,250],np.float32)+np.array([18,14,16],np.float32)*(1-a)
    cv2.imwrite(f"{O}/scavo.jpg",np.clip(a,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
