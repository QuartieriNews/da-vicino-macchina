"""bf-ritaglio.py : ritagli per «Chi era Jacova?» (Teatrino, Borghesiana Finocchio). Immagini dal magazzino, cartella immagini."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/bf-jacova/assets/img"; os.makedirs(O,exist_ok=True); N="chi-era-borghesiana-finocchio-"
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
# la dama: figura di destra della miniatura del Kurenberg
a=cv2.imread(f"{G}/{N}dama-codex-manesse.jpg"); q=lambda L:[((x-917)*2.248,(y-5)*2.234) for x,y in L]
m=grab(a,q([(1198,280),(1222,268),(1258,276),(1268,310),(1276,350),(1284,420),(1306,590),(1296,602),(1230,600),(1165,600),(1164,520),(1182,430),(1176,390),(1170,345),(1178,328),(1192,340),(1210,344)]),[q([(1214,284),(1250,284),(1254,304),(1246,330),(1232,342),(1222,322)]),q([(1216,350),(1262,350),(1274,430),(1296,590),(1240,592),(1174,588),(1180,480),(1200,400)]),q([(1178,340),(1188,350),(1196,382),(1212,386),(1206,398),(1186,390)])],8)
y0,y1,x0,x1=560,1350,530,900; v=vivo(a,1.12,1.15,6); u=lambda z:cv2.resize(z[y0:y1,x0:x1],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC)
mm=(cv2.GaussianBlur(u(m),(0,0),3)>127).astype(np.uint8)*255; cv2.imwrite(f"{O}/dama.png",carta(u(v),mm,pad=40,b=27,w=620))
# la battaglia sotto le mura, senza il margine del foglio
b=cv2.imread(f"{G}/{N}battaglia-codex-manesse.jpg")[129:1288,31:913]; b=cv2.resize(vivo(b,1.08,1.10,4),None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC); cv2.imwrite(f"{O}/battaglia.jpg",cv2.addWeighted(b,1.3,cv2.GaussianBlur(b,(0,0),3),-.3,0),[cv2.IMWRITE_JPEG_QUALITY,88])
# il papa nel tondo
p=cv2.imread(f"{G}/{N}bonifacio-ix.jpg"); p=cv2.resize(p,(640,640),interpolation=cv2.INTER_CUBIC); cv2.imwrite(f"{O}/papa.png",cv2.bilateralFilter(p,9,40,9))
