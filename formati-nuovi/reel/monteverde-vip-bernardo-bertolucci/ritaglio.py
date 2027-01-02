"""ritaglio.py : foto per «Bernardo Bertolucci» (Teatrino, Monteverde). Originali nel magazzino, cartella immagini: vip-bernardo-bertolucci-02.jpg, vip-bernardo-bertolucci-1981-01.jpg, quiz-garbatella-pasolini-1962.jpg. Figura staccata dal fondo con grabCut, due tinte leggere, bordo di carta."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/mv-vip-bertolucci/assets/img"; os.makedirs(O,exist_ok=True)
def tinta(a,scuro,chiaro=(250,240,222),c=1.0,mix=.0,m=None):
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; z=g[m>0] if m is not None else g; lo,hi=np.percentile(z,1),np.percentile(z,99); g=(np.clip((g-lo)/(hi-lo),0,1)**c)[...,None]
    t=np.array(scuro[::-1],np.float32)*(1-g)+np.array(chiaro[::-1],np.float32)*g; return np.clip(t*(1-mix)+a.astype(np.float32)*mix,0,255).astype(np.uint8)
def stacca(a,rect,si=(),no=(),it=7):
    m=np.full(a.shape[:2],cv2.GC_BGD,np.uint8); x,y,w,h=rect; m[y:y+h,x:x+w]=cv2.GC_PR_FGD
    for p in no: cv2.fillPoly(m,[np.array(p,np.int32).reshape(-1,2)],cv2.GC_BGD)
    for p in si: cv2.fillPoly(m,[np.array(p,np.int32).reshape(-1,2)],cv2.GC_FGD)
    b,f=np.zeros((1,65)),np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,it,cv2.GC_INIT_WITH_MASK); q=((m==1)|(m==3)).astype(np.uint8)*255
    q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(q); k=1+np.argmax(s[1:,4]); q=((l==k)*255).astype(np.uint8)
    c,_=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q[:]=0; cv2.drawContours(q,c,-1,255,-1); return q
def carta(a,q,nome,sc,bordo=13):
    a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC); q=cv2.resize(q,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC); q=cv2.GaussianBlur(q,(0,0),2.2); q=((q>128)*255).astype(np.uint8); p=bordo+6
    a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_REPLICATE); q=cv2.copyMakeBorder(q,p,p,p,p,cv2.BORDER_CONSTANT,value=0); e=cv2.dilate(q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*bordo+1,)*2)); e=cv2.GaussianBlur(e,(0,0),1.2); i=cv2.GaussianBlur(q,(0,0),1.0)[...,None]/255.
    r=(a*i+np.array([230,246,253])*(1-i)).astype(np.uint8); o=np.dstack([r,e]); ys,xs=np.where(e>10); o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite(f"{O}/{nome}.png",o); print(nome,o.shape)
# 1 Bertolucci adulto (Gotfryd)
a=cv2.imread(f"{G}/vip-bernardo-bertolucci-02.jpg"); a=cv2.resize(a,None,fx=.45,fy=.45,interpolation=cv2.INTER_AREA); H,W=a.shape[:2]; print(W,H)
s=W/430  # coordinate prese dal foglio (430 x 580)
def S(*p): return [v*s for v in p]
q=stacca(a,(0,int(30*s),W-1,int(H-30*s)-1),si=[S(120,60,240,50,290,120,270,290,200,330,140,250,100,170),S(60,330,160,300,240,360,320,290,420,360,420,560,20,560)],no=[S(0,0,430,0,430,28,0,28),S(0,0,60,0,60,240,0,260),S(330,0,430,0,430,240,330,230)])
carta(tinta(a,(30,26,60),c=.9,mix=.45,m=q),q,"bernardo",.95)
# 2 Pasolini (Saderman, 1962): il ritratto com'e', virato
b=cv2.imread(f"{G}/quiz-garbatella-pasolini-1962.jpg"); b=b[6:-6,6:-6]; b=cv2.resize(b,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC); cv2.imwrite(f"{O}/pasolini.jpg",tinta(b,(26,18,34),(252,240,216),c=.85),[cv2.IMWRITE_JPEG_QUALITY,92]); print('pasolini',b.shape)
