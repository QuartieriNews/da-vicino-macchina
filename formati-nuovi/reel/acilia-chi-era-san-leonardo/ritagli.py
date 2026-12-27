import cv2,numpy as np
M="/home/claude/da-vicino-materiali/immagini/"; O="/home/claude/lab/ac-casanova/assets/img/"
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g; c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32)
    return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=23):
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8))
# Colosseo da fuori
a=cv2.imread(M+"esperimento-colosseo-facciata-1778.jpg"); s=a.shape[1]/2000
p=np.array([(288,1002),(288,640),(330,548),(400,452),(480,368),(560,292),(640,232),(720,186),(800,152),(880,132),(960,117),(1018,117),(1022,160),(1090,172),(1158,184),(1168,130),(1230,134),(1300,145),(1370,160),(1440,185),(1512,224),(1512,440),(1532,500),(1546,540),(1610,545),(1680,570),(1750,612),(1754,740),(1748,905),(1700,965),(1560,1002),(1000,1012),(600,1004)])
x0,y0,x1,y1=255,85,1785,1040; k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[(p*s).astype(int)],255)
f=(int(y0*s),int(y1*s),int(x0*s),int(x1*s)); b=a[f[0]:f[1],f[2]:f[3]]; k=k[f[0]:f[1],f[2]:f[3]]; z=1500/b.shape[1]; b=cv2.resize(b,None,fx=z,fy=z,interpolation=cv2.INTER_AREA); k=cv2.resize(k,(b.shape[1],b.shape[0]))
scrivi(tinta(b,(74,38,42),(247,214,160),.85),k,"fuori.png"); print("fuori",b.shape)
# interno intero, due tinte
a=cv2.imread(M+"esperimento-colosseo-interno.jpg"); s=a.shape[1]/2000; b=a[int(44*s):int(1282*s),int(62*s):int(1950*s)]; z=1500/b.shape[0]; b=cv2.resize(b,None,fx=z,fy=z,interpolation=cv2.INTER_AREA)
cv2.imwrite(O+"dentro.jpg",tinta(b,(58,34,50),(248,222,176),.9).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88]); print("dentro",b.shape)
# le cappelline nella stampa
b=a[int(862*s):int(1112*s),int(690*s):int(880*s)]; b=cv2.resize(b,None,fx=1.9,fy=1.9,interpolation=cv2.INTER_CUBIC); cv2.imwrite(O+"cappelle.jpg",tinta(b,(58,34,50),(252,234,196),.9).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90]); print("cappelle",b.shape)
def poligono(a,p,n,z=1.0,l=1.05,b=19):
    k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); p=np.array(p); x0,y0=np.maximum(p.min(0)-22,0).astype(int); x1,y1=(p.max(0)+22).astype(int); c=a[y0:y1,x0:x1]; k=k[y0:y1,x0:x1]
    c=cv2.resize(c,None,fx=z,fy=z,interpolation=cv2.INTER_AREA); k=cv2.resize(k,(c.shape[1],c.shape[0])); scrivi(np.clip(c.astype(np.float32)*l+4,0,255),k,n,b); print(n,c.shape)
a=cv2.imread(M+"chi-era-acilia-chiesa-di-san-leonardo-facciata.jpg")
poligono(a,[(938,104),(964,104),(964,132),(994,132),(994,160),(964,160),(966,184),(985,204),(1120,256),(1240,302),(1702,502),(1624,606),(1626,1560),(1530,1584),(350,1584),(262,1545),(244,1300),(244,1000),(266,990),(268,596),(188,492),(310,444),(936,200),(938,160),(908,160),(908,132),(938,132)],"chiesa.png",.8)
c=a[768:884,655:1238]; cv2.imwrite(O+"lapide.jpg",np.clip(cv2.resize(c,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC).astype(np.float32)*1.06+4,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
a=cv2.imread(M+"chi-era-acilia-chiesa-di-san-leonardo-campanile.jpg"); s=1280/1173
poligono(a,[(x*s,y*s) for x,y in [(543,362),(558,362),(558,420),(742,456),(740,488),(714,500),(716,610),(734,640),(720,706),(714,972),(772,944),(1040,768),(1172,668),(1172,1640),(395,1640),(393,1450),(395,780),(388,768),(398,560),(372,540),(440,420),(543,424)]],"campanile.png",.95,1.08)
a=cv2.imread(M+"chi-era-acilia-san-leonardo-da-porto-maurizio-vasini-1763.jpg"); c=a[120:840,190:910]; cv2.imwrite(O+"ritratto.jpg",np.clip(cv2.resize(c,(640,640),interpolation=cv2.INTER_AREA).astype(np.float32)*1.22+8,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
