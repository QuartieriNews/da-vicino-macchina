import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/chi-era-prati-"; O="/home/claude/lab/pr-valle/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g; c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32)
    return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,a.shape)
def poli(p,h,w,dx=0,dy=0):
    k=np.zeros((h,w),np.uint8); cv2.fillPoly(k,[np.array([(x-dx,y-dy) for x,y in p],int)],255); return k
# Sitti Maani, incisione dal ritratto di Jan van Hasselt, 1627 (pubblico dominio)
a=cv2.imread(M+"sitti-maani-gioerida-della-valle.jpg"); a=cv2.resize(a,(960,1307),interpolation=cv2.INTER_AREA)
p=[(165,1000),(98,912),(98,690),(130,650),(165,605),(200,572),(255,535),(300,500),(345,475),(372,466),(374,440),(368,410),(372,368),(390,345),(398,290),(410,240),(430,190),(455,170),(475,165),(500,146),(520,150),(540,160),(542,100),(552,90),(570,108),(580,118),(600,112),(609,130),(607,165),(626,190),(633,225),(641,275),(644,320),(640,365),(622,400),(650,440),(690,502),(720,520),(760,570),(800,610),(830,660),(880,690),(920,735),(925,920),(850,1000)]
b=a[70:1015,70:950]; scrivi(tinta(b,(52,24,38),(255,236,200),.85),poli(p,945,880,70,70),"maani.png",23)
# Pietro Della Valle, incisione del Seicento (pubblico dominio)
a=cv2.imread(M+"pietro-della-valle.jpg")[100:2200,160:1760]; a=cv2.resize(a,(960,1260),interpolation=cv2.INTER_AREA)
p=[(128,1040),(106,960),(108,900),(120,830),(150,760),(196,718),(178,722),(150,715),(134,692),(180,690),(235,665),(300,628),(380,598),(398,578),(378,574),(374,545),(358,520),(344,490),(342,462),(332,440),(328,390),(332,340),(360,310),(395,300),(410,275),(450,255),(500,252),(545,262),(580,290),(605,330),(625,370),(637,410),(637,450),(624,500),(627,540),(610,575),(590,605),(640,630),(690,690),(735,720),(770,770),(800,830),(830,900),(850,975),(815,1040)]
b=a[230:1060,80:880]; scrivi(tinta(b,(40,22,44),(250,232,204),.78),poli(p,830,800,80,230),"pietro.png",23)
# il libro dei viaggi aperto sui due ritratti (pubblico dominio)
a=cv2.imread(M+"pietro-della-valle-voyages-de-pietro-della-valle.jpg"); k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array([(34,56),(130,50),(132,34),(480,52),(626,66),(700,52),(1140,58),(1180,64),(1236,66),(1244,560),(1240,1060),(1180,1068),(640,1076),(120,1084),(46,1078),(34,560)],int)],255); scrivi(np.clip(a.astype(np.float32)*np.array([.90,1.0,1.06]),0,255),k,"libro.png",19)
# Persepoli, incisione del 1724 (pubblico dominio)
a=cv2.imread(M+"copper-engraving-of-persepolis.jpg")[58:640,50:1218]; b=cv2.resize(a,(1870,932),interpolation=cv2.INTER_CUBIC); cv2.imwrite(O+"persepoli.jpg",tinta(b,(92,44,34),(255,226,170),.85).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,86])
# la carta del 1661 (Daulier Deslandes, pubblico dominio)
a=cv2.imread(M+"carte-du-voyage-du-sieur-daulier-deslandes-en-perse-1661.jpg"); cv2.imwrite(O+"carta.jpg",tinta(a,(70,34,30),(250,226,178),.8).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,86]); print(a.shape)
# Santa Maria in Aracoeli (MatthiasKabel, CC BY-SA 3.0)
a=cv2.imread(M+"santa-maria-in-aracoeli-rome-interior.jpg"); b=a[0:2500]; b=cv2.resize(b,(1160,1510),interpolation=cv2.INTER_AREA); b=.38*b.astype(np.float32)+.62*tinta(b,(46,26,34),(255,228,176),.9); cv2.imwrite(O+"aracoeli.jpg",b.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,86])
# la mappa con la via in oro (dati OpenStreetMap)
b=cv2.imread(M+"mappa-via-pietro-della-valle.jpg"); cv2.imwrite(O+"mappa.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88]); print(b.shape)
