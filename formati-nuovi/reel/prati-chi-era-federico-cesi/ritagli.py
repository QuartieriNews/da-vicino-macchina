import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/"; I=M+"chi-era-prati-"; O="/home/claude/lab/pr-cesi/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g; c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32)
    return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,a.shape)
# i cannocchiali di Galileo (foto Zde, CC BY-SA 4.0): il tubo grande, raddrizzato e ritagliato
a=cv2.imread(I+"galilei-telescopes-museo-galileo-florence-inv-242-2428-224088.jpg"); p1,p2=np.array([80,478.]),np.array([1764,146.]); L=np.hypot(*(p2-p1)); an=np.degrees(np.arctan2(*(p2-p1)[::-1])); R=cv2.getRotationMatrix2D((float(p1[0]),float(p1[1])),float(an),1); R[:,2]+=[60-p1[0],120-p1[1]]; b=cv2.warpAffine(a,R,(int(L)+120,240),flags=cv2.INTER_CUBIC); cv2.imwrite("/home/claude/dati/tubo.jpg",b); print(b.shape)
# ritratto di Federico Cesi (pubblico dominio), ovale
a=cv2.imread(I+"federico-cesi.jpg")[0:1300,120:1180]; k=np.zeros(a.shape[:2],np.uint8); cv2.ellipse(k,(530,650),(500,630),0,0,360,255,-1); t=.45*a.astype(np.float32)+.55*tinta(a,(30,16,34),(255,222,176),.9); f=.72; t=cv2.resize(t,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); scrivi(t,cv2.resize(k,(t.shape[1],t.shape[0])),"cesi.png",31)
# frontespizio del Lynceographum (pubblico dominio)
a=cv2.imread(I+"lynceographum-title-page.jpg"); cv2.imwrite(O+"pagina.jpg",a[8:1536,8:952],[cv2.IMWRITE_JPEG_QUALITY,88]); print(a.shape)
# Galileo a Venezia con il cannocchiale, incisione (Wellcome Collection, CC BY 4.0)
a=cv2.imread(I+"astronomy-galileo-with-his-telescope-in-the-piazza-san-marc-wellcome-v0024831.jpg")[112:1212,120:1790]; cv2.imwrite(O+"galileo.jpg",tinta(a,(22,26,62),(255,226,176),.85).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,86]); print(a.shape)
# l'Accademia oggi (foto Carlo Dani, CC BY-SA 4.0)
a=cv2.imread(I+"accademia-lincei-lungotevere.jpg")[40:1060,330:1560]; a=np.clip(a.astype(np.float32)*np.array([.88,1.04,1.12])+8,0,255); cv2.imwrite(O+"accademia.jpg",a.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88]); print(a.shape)
m=cv2.imread(M+"chi-era-mappa-prati_5.png"); cv2.imwrite(O+"mappa.jpg",m,[cv2.IMWRITE_JPEG_QUALITY,88])
# il tubo: via i due sostegni bianchi, poi il ritaglio
b[:, 505:552]=b[:, 556:603]; b[:,1300:1385]=b[:,1212:1297]
p=[(73,106),(180,100),(480,95),(960,90),(1500,82),(1712,84),(1716,73),(1776,70),(1780,158),(1714,155),(1706,148),(1500,148),(979,155),(510,160),(73,162)]
k=np.zeros(b.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); scrivi(np.clip(b.astype(np.float32)*1.35+10,0,255)[40:190,40:1810],k[40:190,40:1810],"tubo.png",15)
