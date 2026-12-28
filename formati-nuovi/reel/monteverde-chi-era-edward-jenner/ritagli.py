import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/chi-era-monteverde-"; O="/home/claude/lab/mv-jenner/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g; c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32)
    return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    p=b+4; a=cv2.copyMakeBorder(np.asarray(a,np.float32),p,p,p,p,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,c.shape[1],c.shape[0])
# il busto inciso (Fontaine, pubblico dominio): ritaglio a mano, due tinte
a=cv2.imread(M+"edward-jenner-par-fontaine.jpg"); e=2785/1000.; p=[(212,235),(210,200),(216,165),(232,145),(255,128),(290,115),(330,114),(372,120),(400,142),(412,172),(418,200),(430,222),(442,250),(444,290),(440,320),(422,330),(405,330),(412,350),(440,385),(480,412),(530,430),(562,465),(586,510),(597,546),(592,572),(560,606),(510,630),(450,640),(380,652),(300,668),(230,674),(168,672),(150,640),(125,612),(104,575),(102,550),(116,512),(150,470),(188,445),(198,410),(214,374),(244,352),(238,328),(228,300),(216,280),(208,262)]
k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array([(x*e,y*e) for x,y in p],int)],255); k=cv2.threshold(cv2.GaussianBlur(k,(0,0),6),127,255,cv2.THRESH_BINARY)[1]
t=tinta(a,(38,30,48),(252,230,188),.9); X0,Y0,X1,Y1=[int(v*e) for v in (96,106,604,682)]; z=.62; scrivi(cv2.resize(t[Y0:Y1,X0:X1],None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.resize(k[Y0:Y1,X0:X1],None,fx=z,fy=z),"busto.png",23)
def quadro(n,u,w,g=1.0,cr=None):
    a=cv2.imread(M+n+".jpg"); a=a if cr is None else a[cr[1]:cr[3],cr[0]:cr[2]]; z=w/a.shape[1]; b=cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC); b=np.clip(((b/255.)**g)*255,0,255).astype(np.uint8); cv2.imwrite(O+u,b,[cv2.IMWRITE_JPEG_QUALITY,88]); print(u,b.shape[1],b.shape[0])
quadro("edward-jenner-pastel-by-john-raphael-smith-wellcome-l0026138","pastello.jpg",1700,.72,(30,60,1890,2440))
quadro("jenner-cartoon-from-1802","satira.jpg",1900)
quadro("jenner-phipps-01-cropped","prova.jpg",1900,.66)
quadro("mappa-via-edoardo-jenner","mappa.jpg",1350)
