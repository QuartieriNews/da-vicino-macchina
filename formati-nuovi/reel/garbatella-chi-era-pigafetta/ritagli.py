import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/chi-era-garbatella-"; O="/home/claude/lab/ga-piga/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g; c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32)
    return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,a.shape)
a=cv2.imread(M+"ortelius-maris-pacifici-1589.jpg")
# la carta del Pacifico (Ortelius, 1589, pubblico dominio)
b=a[70:2590,60:3780]; b=cv2.resize(b,(2067,1400),interpolation=cv2.INTER_AREA); cv2.imwrite(O+"carta.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,86])
# le Filippine nella stessa carta, piu' grandi
b=a[700:1500,90:1290]; b=cv2.resize(b,(1500,1000),interpolation=cv2.INTER_CUBIC); cv2.imwrite(O+"filippine.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88])
# la nave Victoria
y0,x0=int(382*3.84),int(548*3.84); b=a[y0-60:y0+530,x0:x0+768]; b=np.clip(b.astype(np.float32)*1.08+6,0,255)
p=[(16,276),(60,294),(100,312),(128,320),(124,262),(92,240),(98,178),(150,200),(172,160),(164,100),(195,90),(224,86),(270,108),(326,100),(284,46),(276,16),(300,-14),(330,-52),(384,-56),(404,20),(424,60),(480,24),(532,44),(652,64),(674,86),(560,120),(512,126),(530,152),(590,146),(694,165),(692,196),(610,194),(640,226),(652,224),(748,250),(750,312),(690,324),(676,350),(632,376),(608,400),(614,472),(560,496),(480,502),(300,506),(212,482),(188,440),(180,378),(60,346),(22,312)]
f=1.6; b=cv2.resize(b,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC); k=np.zeros(b.shape[:2],np.uint8); cv2.fillPoly(k,[((np.array(p,float)+[0,60])*f).astype(int)],255); scrivi(np.clip(b,0,255),k,"victoria.png",25)
# Magellano, incisione (pubblico dominio)
m=cv2.imread(M+"ferdinand-magellanus-pa04551.jpg"); s=3147/900; k=np.zeros(m.shape[:2],np.uint8); cv2.ellipse(k,(int(283*s),int(382*s)),(int(196*s),int(268*s)),0,0,360,255,-1); x0,y0,x1,y1=int(76*s),int(100*s),int(490*s),int(664*s)
t=tinta(m[y0:y1,x0:x1],(40,26,40),(252,230,188),.9); z=.5; scrivi(cv2.resize(t,None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.resize(k[y0:y1,x0:x1],None,fx=z,fy=z),"magellano.png",21)
# la mappa con la via in oro (dati OpenStreetMap)
b=cv2.imread(M+"mappa-via-francesco-antonio-pigafetta.jpg"); cv2.imwrite(O+"mappa.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88]); print(b.shape)
