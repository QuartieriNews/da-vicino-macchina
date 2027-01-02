"""ritaglio.py : foto per «Achille Lauro» (Teatrino, Montesacro). Originali nel magazzino, cartella immagini (vip-montesacro-lauro-*). Figure staccate dal fondo con grabCut, due tinte, bordo di carta."""
import cv2,numpy as np,os,sys
G=sys.argv[1] if len(sys.argv)>1 else "/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/lauro/assets/img"; os.makedirs(O,exist_ok=True)
def leggi(n):
    for p in (f"{G}/{n}",f"{G}/vip-montesacro-lauro-{n.replace(chr(108)+"auro-","")}"):
        if os.path.exists(p): return cv2.imread(p)
    raise SystemExit("manca "+n)
def tinta(a,scuro,chiaro=(250,240,222),c=1.0,mix=.0,m=None):
    g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; z=g[m>0] if m is not None else g; lo,hi=np.percentile(z,2),np.percentile(z,98); g=(np.clip((g-lo)/(hi-lo),0,1)**c)[...,None]
    t=np.array(scuro[::-1],np.float32)*(1-g)+np.array(chiaro[::-1],np.float32)*g; return np.clip(t*(1-mix)+a.astype(np.float32)*mix,0,255).astype(np.uint8)
def stacca(a,rect,si=(),no=(),it=7):
    m=np.full(a.shape[:2],cv2.GC_PR_BGD,np.uint8); x,y,w,h=rect; m[:]=cv2.GC_BGD; m[y:y+h,x:x+w]=cv2.GC_PR_FGD
    for p in no: cv2.fillPoly(m,[np.array(p,np.int32).reshape(-1,2)],cv2.GC_BGD)
    for p in si: cv2.fillPoly(m,[np.array(p,np.int32).reshape(-1,2)],cv2.GC_FGD)
    b,f=np.zeros((1,65)),np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,it,cv2.GC_INIT_WITH_MASK); q=((m==1)|(m==3)).astype(np.uint8)*255
    q=cv2.morphologyEx(q,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(q); k=1+np.argmax(s[1:,4]); q=((l==k)*255).astype(np.uint8)
    c,_=cv2.findContours(q,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); q[:]=0; cv2.drawContours(q,c,-1,255,-1)
    for p in no: cv2.fillPoly(q,[np.array(p,np.int32).reshape(-1,2)],0)   # i buchi chiusi (tra le gambe) restano buchi
    return q
def carta(a,q,nome,sc,bordo=13):
    a=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC); q=cv2.resize(q,None,fx=sc,fy=sc,interpolation=cv2.INTER_CUBIC); q=cv2.GaussianBlur(q,(0,0),2.2); q=((q>128)*255).astype(np.uint8); p=bordo+6
    a=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_REPLICATE); q=cv2.copyMakeBorder(q,p,p,p,p,cv2.BORDER_CONSTANT,value=0); e=cv2.dilate(q,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*bordo+1,)*2)); e=cv2.GaussianBlur(e,(0,0),1.2); i=cv2.GaussianBlur(q,(0,0),1.0)[...,None]/255.
    r=(a*i+np.array([230,246,253])*(1-i)).astype(np.uint8); o=np.dstack([r,e]); ys,xs=np.where(e>10); o=o[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite(f"{O}/{nome}.png",o); print(nome,o.shape)
# 1 ritratto: Venezia 2019
a=leggi("lauro-venezia.jpg"); H,W=a.shape[:2]
q=stacca(a,(150,45,760,1000),si=[(430,140,600,140,600,420,520,480,420,420),(250,520,430,500,560,480,800,520,830,800,600,900,300,900)],no=[(655,60,960,60,960,700,890,640,800,545,700,480,652,400),(700,720,960,700,960,1143,640,1143,660,980),(0,0,150,0,150,1143,0,1143),(0,0,960,0,960,50,0,50)])
q[930:]=0; carta(tinta(a,(40,24,58),c=.85,mix=.18,m=q),q,"ritratto",1.0)
# 2 concerto
a=leggi("lauro-concerto.jpg"); q=stacca(a,(210,110,500,955),si=[(440,150,500,150,500,230,440,240),(420,300,570,300,590,520,420,530),(400,560,600,560,640,800,660,1020,620,1020,520,640,330,1020,290,1020,380,760)],no=[(0,960,230,960,230,1200,0,1200),(200,80,406,80,406,205,414,240,335,262,304,292,314,380,346,462,390,545,370,575,332,700,292,900,200,900),(497,715,612,1070,372,1070,385,1000),(524,100,740,100,740,1000,716,1000,646,600,652,500,606,330,565,278,528,245)])
carta(tinta(a,(58,20,60),(255,232,190),c=.75,mix=.12,m=q),q,"concerto",1.0)
# 3 l'armatore
a=leggi("armatore.jpg"); q=stacca(a,(130,100,135,440),si=[(180,160,215,160,215,190,180,190),(165,215,230,215,240,330,240,500,215,500,200,360,190,480,170,480,165,330),(142,118,158,118,168,200,178,225,160,225)],no=[(0,0,128,0,128,542,0,542),(268,0,330,0,330,542,268,542),(173,100,232,100,236,168,226,161,212,156,200,157,190,163,183,174,176,186,172,150),(236,108,268,108,268,205,246,185,236,170)])
q[418:]=0
carta(tinta(a,(38,48,80),c=.9,m=q),q,"armatore",2.0)
# 4 la nave: dallo scafo in su
a=leggi("nave.jpg"); q=stacca(a,(30,330,1130,290),si=[(60,520,1080,520,1080,585,90,585),(300,470,900,470,900,520,300,520),(536,386,600,386,600,470,536,470),(696,386,750,386,750,470,696,470)],no=[(0,600,1280,600,1280,896,0,896),(1165,0,1280,0,1280,896,1165,896),(0,300,526,300,526,441,120,478,0,478),(608,300,688,300,688,434,608,434),(754,300,1100,300,1100,425,754,434)])
carta(tinta(a,(30,50,86),c=.9,m=q),q,"nave",1.0)
# 5 Giotto: la scena e il santo
a=leggi("giotto.jpg"); cv2.imwrite(f"{O}/giotto.jpg",cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_JPEG_QUALITY,92])
q=stacca(a,(265,275,135,285),si=[(325,295,350,295,355,320,325,320),(320,340,365,340,365,420,355,520,330,520,325,420)],no=[(390,260,500,260,500,572,390,572),(200,330,270,330,262,572,200,572),(262,352,316,352,322,430,318,572,262,572),(296,270,322,270,322,322,312,322),(368,322,400,322,400,572,376,572,372,430)])
carta(cv2.convertScaleAbs(a,alpha=1.12,beta=8),q,"santo",3.0,15)
