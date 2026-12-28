import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/"; O="/home/claude/lab/pr-cola/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g; c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32)
    return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,a.shape)
# cartolina d'epoca (pubblico dominio)
a=cv2.imread(M+"vip-via-cola-di-rienzo-cartolina-d-01.jpg"); cv2.imwrite(O+"cartolina.jpg",a[4:810,4:1272],[cv2.IMWRITE_JPEG_QUALITY,90])
# folla e tribuno, incisione di Hermann Vogel (pubblico dominio)
a=cv2.imread(M+"chi-era-prati-cola-di-rienzo-brings-the-new-constitution-to-the-romans.jpg"); b=a[20:2070,20:1260]; b=cv2.resize(b,None,fx=.95,fy=.95,interpolation=cv2.INTER_AREA); cv2.imwrite(O+"vogel.jpg",tinta(b,(74,30,36),(255,232,184),.9).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88]); print(b.shape)
# ritratto: figura ritagliata dal fondo con GrabCut
a=cv2.imread(M+"chi-era-prati-cola-di-rienzo-tribuno-di-roma.jpg"); a=a[40:1130,20:950]; cv2.imwrite("/tmp/rit.jpg",a); print(a.shape)
# bronzo di Vespasiano
b=cv2.imread(M+"chi-era-prati-bronce-de-vespasiano.jpg"); b=b[300:2330,330:1690]; b=cv2.resize(b,(680,1015),interpolation=cv2.INTER_AREA); b=np.clip(b.astype(np.float32)*1.25+14,0,255).astype(np.uint8); cv2.imwrite(O+"bronzo.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88])
# statua
s=cv2.imread(M+"chi-era-prati-roma-monumento-a-cola-di-rienzo.jpg"); cv2.imwrite("/tmp/sta.jpg",s[420:2330,500:1520]); print(s[420:2330,500:1520].shape)
# ritratto ritagliato (stampa antica, pubblico dominio)
a=cv2.imread("/tmp/rit.jpg"); p=[(12,1088),(10,620),(30,555),(70,528),(112,520),(200,462),(300,420),(303,372),(330,335),(262,340),(270,250),(288,205),(286,150),(300,105),(330,70),(380,45),(440,35),(500,45),(555,80),(590,130),(607,200),(612,290),(605,330),(588,326),(572,385),(575,432),(640,462),(700,508),(745,508),(790,520),(850,560),(890,610),(912,660),(920,1088)]
k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); t=tinta(a,(44,20,30),(255,232,186),.82); scrivi(t,k,"tribuno.png",23)
# statua in Campidoglio (Piroetta, CC BY-SA 4.0)
s=cv2.imread("/tmp/sta.jpg"); s=cv2.resize(s,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA); f=.8/.57
p=[(186,42),(200,62),(212,56),(214,80),(206,100),(222,130),(240,150),(246,110),(262,82),(284,76),(302,92),(306,130),(304,158),(330,168),(350,220),(364,250),(368,278),(384,262),(394,232),(406,228),(408,242),(392,280),(376,300),(362,304),(340,345),(346,392),(368,388),(382,402),(386,440),(394,490),(400,492),(402,526),(434,526),(440,552),(450,560),(448,606),(424,612),(424,800),(420,912),(432,930),(440,978),(482,984),(482,1026),(546,1026),(546,1066),(10,1076),(8,1040),(82,1030),(82,990),(108,986),(112,950),(160,912),(160,700),(150,660),(146,592),(116,578),(114,532),(156,526),(158,496),(192,494),(194,474),(240,468),(232,420),(214,408),(220,240),(210,238),(212,170),(196,120),(188,110),(184,88),(190,76)]
k=np.zeros(s.shape[:2],np.uint8); cv2.fillPoly(k,[(np.array(p)*f).astype(int)],255); scrivi(np.clip(s.astype(np.float32)*1.12+8,0,255),k,"statua.png",19)
# Colosseo, stampa del 1778 (Piranesi, pubblico dominio)
a=cv2.imread(M+"esperimento-colosseo-facciata-1778.jpg"); b=a[190:1610,360:2790]; b=cv2.resize(b,(1900,1110),interpolation=cv2.INTER_AREA); cv2.imwrite(O+"colosseo.jpg",tinta(b,(120,58,40),(255,222,160),.8).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,86])
