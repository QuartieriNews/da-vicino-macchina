"""ritaglio.py : ritagli di carta per «Chi era Galeria?» (Teatrino, Ottavia Palmarola). Foto da Wikimedia Commons, nel magazzino: immagini/chi-era-ottavia-palmarola-galeria-*.jpg"""
import cv2,numpy as np,os,sys
G=sys.argv[1] if len(sys.argv)>1 else "/home/claude/lab/wm"; O="/home/claude/lab/ot-galeria/assets/img"; K=1280/900
def carta(im,m,pad=26,b=21,w=None,crop=True):
    H,W=im.shape[:2]; I=np.zeros((H+2*pad,W+2*pad,3),np.float32); I[pad:pad+H,pad:pad+W]=im; M=np.zeros((H+2*pad,W+2*pad),np.uint8); M[pad:pad+H,pad:pad+W]=m
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); D=cv2.GaussianBlur(cv2.dilate(M,k),(5,5),0).astype(np.float32)/255; m2=cv2.GaussianBlur(M,(3,3),0).astype(np.float32)[...,None]/255
    col=I*m2+np.array([230,246,253],np.float32)*(1-m2); out=np.dstack([col,D*255]).astype(np.uint8)
    if crop: ys,xs=np.where(out[...,3]>20); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    if w: out=cv2.resize(out,(w,int(out.shape[0]*w/out.shape[1])),interpolation=cv2.INTER_AREA)
    return out
def tono(im,c=1.12,l=4,s=1.05,t=(1,1,1)):
    x=np.clip((im.astype(np.float32)-128)*c+128+l,0,255)*np.array(t,np.float32); x=np.clip(x,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
# la porta della citta': muro intero con l'arco vuoto
p=cv2.imread(f"{G}/galeria-antica-porta-della-citt.jpg"); m=np.full(p.shape[:2],255,np.uint8)
A=[(332,572),(380,563),(430,560),(500,575),(555,602),(578,640),(582,860),(602,872),(606,940),(640,968),(690,990),(690,1300),(290,1300),(314,990),(330,960),(345,880),(343,800),(330,765),(328,700),(330,640)]
cv2.fillPoly(m,[np.array(A,np.float32).__mul__(K).astype(np.int32)],0); y1=int(985*K); q=tono(p,1.15,8,1.12,(1.06,.97,.92)); cv2.imwrite(f"{O}/porta.png",carta(q[:y1],m[:y1],pad=0,b=17,crop=False))
# la stessa porta con il contorno del muro vero (per le scene viste da fuori)
Z=[(24,1000),(8,860),(14,700),(4,560),(20,430),(14,330),(90,262),(180,232),(262,226),(286,60),(340,44),(420,58),(520,72),(600,120),(680,190),(700,300),(742,352),(806,420),(822,560),(834,760),(826,1000)]
m2=np.zeros_like(m); cv2.fillPoly(m2,[np.array([(x*K,y*K) for x,y in Z],np.int32)],255); m2[m==0]=0; cv2.imwrite(f"{O}/porta2.png",carta(tono(p,1.12,16,1.12,(1.0,.98,.97))[:y1],m2[:y1],b=19,w=1100))
# il campanile
c=cv2.imread(f"{G}/galeria-antica-campanile-della-chiesa-di-s-nicola.jpg"); T=[(336,378),(352,335),(445,317),(478,350),(486,378),(489,460),(493,560),(502,690),(470,745),(440,640),(362,622),(350,480),(340,420)]
m=np.zeros(c.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([(x*K,y*K) for x,y in T],np.int32)],255); hs=cv2.cvtColor(c,cv2.COLOR_BGR2HSV); m[(hs[...,2]>225)&(hs[...,1]<25)]=0; m=cv2.medianBlur(m,9); cv2.imwrite(f"{O}/campanile.png",carta(tono(c,1.2,18,1.15),m,b=17,w=420))
# l'orologio con sei ore: tondo, senza lancetta (la lancetta la disegna la scena)
o=cv2.imread(f"{G}/pgr-santa-maria-di-galeria-2-o6o.jpg"); cx,cy=633,609; col=np.median(o[cy-400:cy+400,cx-420:cx-330].reshape(-1,3),axis=0); m0=np.zeros(o.shape[:2],np.uint8); cv2.circle(m0,(cx,cy),236,255,-1); z=o.astype(np.float32); a=(cv2.GaussianBlur(m0,(5,5),0)/255.)[...,None]; z=(z*(1-a)+np.array([222,222,226],np.float32)*a).astype(np.uint8)
m=np.zeros(o.shape[:2],np.uint8); cv2.circle(m,(cx,cy),588,255,-1); cv2.imwrite(f"{O}/orologio.png",carta(tono(z,1.12,34,1.1),m,b=23,w=820))
a=cv2.imread(f"{G}/santa-maria-di-galeria.jpg"); cv2.imwrite(f"{O}/antenne.jpg",cv2.resize(tono(a,1.45,-8,1.35)[330:770,200:1181],None,fx=1.1,fy=1.1),[cv2.IMWRITE_JPEG_QUALITY,90])
import glob
for n in sorted(glob.glob(O+"/*")): print(os.path.basename(n),cv2.imread(n,-1).shape,os.path.getsize(n)//1000,"kB")
