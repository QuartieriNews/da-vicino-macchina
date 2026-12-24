"""prepara.py: foto pronte per la scena. Il mondo e ieri in bianco e nero, Montesacro a colori. Nessun volto viene toccato: solo ritaglio, contrasto e grana."""
import cv2,numpy as np
S="/home/claude/lab/r10-src/foto/"; O="/home/claude/lab/r10/assets/img/"; r=np.random.default_rng(4)
def leggi(n): return cv2.imread(S+n+".jpg")
def scrivi(n,a,q=90): cv2.imwrite(O+n+".webp",a,[cv2.IMWRITE_WEBP_QUALITY,q]); print(n,a.shape[1],"x",a.shape[0])
def bn(a,lo=1,hi=99,g=1.0,gr=7):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32); p,q=np.percentile(y,(lo,hi)); y=np.clip((y-p)/(q-p),0,1)**g; y=y*y*(3-2*y)*.55+y*.45
    n=cv2.GaussianBlur(r.standard_normal(y.shape).astype(np.float32),(0,0),.9); y=np.clip(y*255+n*gr*1.6,0,255); return cv2.merge([np.clip(y*.965,0,255),np.clip(y*.99,0,255),y]).astype(np.uint8)
def su(a,k): b=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_LANCZOS4); return cv2.addWeighted(b,1.35,cv2.GaussianBlur(b,(0,0),2.2),-.35,0)
def col(a,s=1.12,c=1.06):
    h=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); b=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32); return np.clip((b-128)*c+130,0,255).astype(np.uint8)
def alto(a,h): k=h/a.shape[0]; return cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4)
scrivi("ny",bn(leggi("fotografi4"),1,98.5)); scrivi("lon",bn(leggi("fotografi6"),1,99,.55)); scrivi("tri",bn(leggi("fotografi1"),1,99))
v=leggi("monti3")[8:992,6:948]; scrivi("veneto",bn(su(v,2.0),1,99.5,1.05,5)); scrivi("notte",bn(alto(leggi("notte"),2300),1,99.6,.85)); scrivi("set59",bn(su(leggi("set59"),1.6),1,99.5,.9,5))
scrivi("costume",bn(alto(leggi("costume"),2300),1,99.3,.95)); scrivi("catanzaro",bn(leggi("catanzaro"),1,99,1.0,3))
scrivi("trio",bn(su(leggi("trio"),2.0),.5,99.6,1.0,6),92); scrivi("pipa",bn(su(leggi("pipa"),3.0),.5,99.6,1.0,7),92)
for n,k in (("aereo",1.25),("sempione",1.2),("menenio",1.15),("chiesa",1.1),("giardino",1.1),("aniene",1.15),("targa",1.05)): scrivi(n,col(leggi(n),k),88)
g=leggi("giornale61")
def carta(a): y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32); y=np.clip((y-40)/185,0,1); return np.stack([24+y*190,30+y*205,34+y*212],-1).clip(0,255).astype(np.uint8)
for n,(x0,y0,x1,y1) in dict(g_mondo=(6,24,1274,116),g_ny=(26,186,372,412),g_paris=(26,508,252,726),g_london=(34,874,392,1100)).items(): scrivi(n,cv2.resize(carta(g[y0:y1,x0:x1]),None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC),92)
scrivi("firma",su(col(leggi("dedica")[826:1072,588:1250],1.0,1.12),1.8),92)
a=leggi("rolleiflex"); y=a.min(2); m=(y>236).astype(np.uint8); ff=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8); cv2.floodFill(m,ff,(2,2),2); al=np.where(m==2,0,255).astype(np.uint8); al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3),np.uint8)),(0,0),1.1); b=bn(a,.5,99,.95,4); ys,xs=np.where(al>40); b=np.dstack([b,al])[ys.min():ys.max()+1,xs.min():xs.max()+1]; scrivi("rollei",b)
