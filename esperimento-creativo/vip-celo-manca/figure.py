"""figure.py: ritaglia i ritratti, li porta a due inchiostri con un velo di retino e li salva per le figurine"""
import cv2,numpy as np,sys
sys.argv=["x"]; exec(open("/home/claude/lab/tools/scontorna.py").read().split("for a,b in zip")[0])
O="/home/claude/lab/r9/assets/img/"
def tinta(g,sc,ch,md=None):
    g=g.astype(np.float32)/255; a=np.array(sc[::-1],np.float32); b=np.array(ch[::-1],np.float32); m=np.array((md or [(x+y)/2 for x,y in zip(sc,ch)])[::-1],np.float32); g=g[...,None]
    return np.where(g<.5,a+(m-a)*g*2,m+(b-m)*(g-.5)*2)
def retino(g,p=7.0,q=np.pi/4,k=.16):
    y,x=np.mgrid[0:g.shape[0],0:g.shape[1]].astype(np.float32); s=(np.cos((x*np.cos(q)+y*np.sin(q))*2*np.pi/p)+np.cos((-x*np.sin(q)+y*np.cos(q))*2*np.pi/p))/4+.5; f=g.astype(np.float32)/255
    return np.clip((f+(s-.5)*k*4*f*(1-f)*1.6)*255,0,255).astype(np.uint8)
def corpo(n,file,box,out,poli=None,gam=1.0,sc=(20,24,66),md=(196,120,98),ch=(255,240,214),lato=900,cl=2.0,rit=.16):
    im=cv2.imread(file); m=np.clip(maschera(im),0,1); h,w=im.shape[:2]
    m=np.clip((m-.12)/.55,0,1)
    if poli is not None:
        P=np.zeros((h,w),np.uint8); cv2.fillPoly(P,[np.array(poli,np.int32)],255,cv2.LINE_AA); P=cv2.GaussianBlur(P,(0,0),1.2).astype(np.float32)/255; m=np.maximum(m,P)
    x0,y0,x1,y1=box; im=im[y0:y1,x0:x1]; m=m[y0:y1,x0:x1]; s=lato/max(im.shape[:2]); I=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA; im=cv2.resize(im,None,fx=s,fy=s,interpolation=I); m=cv2.resize(m,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_LINEAR)
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); g=cv2.createCLAHE(cl,(4,4)).apply(g); a,b=np.percentile(g[m>.6],1),np.percentile(g[m>.6],98.5); g=np.clip((g.astype(np.float32)-a)/(b-a),0,1)**gam*255; g=retino(g.astype(np.uint8),k=rit); c=np.clip(tinta(g,sc,ch,md),0,255)
    m8=(np.clip(m,0,1)*255).astype(np.uint8); cv2.imwrite(O+n+".webp",np.dstack([c.astype(np.uint8),m8]),[cv2.IMWRITE_WEBP_QUALITY,92]); print(n,c.shape)
    return c,m
corpo("flaiano","/tmp/fl3.jpg",(440,270,1300,1055),None,poli=[(700,905),(640,925),(560,950),(470,985),(400,1010),(360,1035),(345,1055),(1540,1055),(1500,1020),(1420,985),(1300,945),(1210,905),(1130,865),(1100,850),(1080,930),(1000,1010),(900,1000),(780,960)],lato=1040,gam=.92)
corpo("pipa","/tmp/fl1.jpg",(0,0,435,581),None,lato=860,gam=1.0,poli=[(0,290),(30,280),(60,262),(100,252),(120,240),(175,205),(300,230),(345,205),(400,260),(434,275),(434,580),(150,580),(120,500),(95,350),(60,360),(20,350),(0,330)])
corpo("peppino","/home/claude/da-vicino-materiali/immagini/vip-peppino-27.jpg",(330,60,1130,900),None,lato=700)
corpo("bassani","/tmp/bas.jpg",(20,30,345,345),None,lato=640,gam=.95)
t=cv2.imread("/home/claude/da-vicino-materiali/immagini/vip-la-targa-per-flaiano-in-via-01.jpg"); print("targa",t.shape); cv2.imwrite("/tmp/targa.jpg",t)
