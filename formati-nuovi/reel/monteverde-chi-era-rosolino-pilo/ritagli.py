import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/"; O="/home/claude/lab/mv-pilo/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g; c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32)
    return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    p=b+4; a=cv2.copyMakeBorder(np.asarray(a,np.float32),p,p,p,p,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,a.shape[1],a.shape[0])
def figura(a,rett,semi=(),via=(),it=6):
    m=np.full(a.shape[:2],cv2.GC_BGD,np.uint8); x0,y0,x1,y1=rett; m[y0:y1,x0:x1]=cv2.GC_PR_FGD
    for q in semi: cv2.fillPoly(m,[np.array(q,int)],int(cv2.GC_FGD))
    for q in via: cv2.fillPoly(m,[np.array(q,int)],int(cv2.GC_BGD))
    cv2.grabCut(cv2.GaussianBlur(a,(0,0),2.2),m,None,np.zeros((1,65)),np.zeros((1,65)),it,cv2.GC_INIT_WITH_MASK)
    k=((m==1)|(m==3)).astype(np.uint8)*255; k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(k); j=1+np.argmax(s[1:,4]); k=(l==j).astype(np.uint8)*255
    c,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); k[:]=0; cv2.drawContours(k,c,-1,255,-1); return cv2.threshold(cv2.GaussianBlur(k,(0,0),4),127,255,cv2.THRESH_BINARY)[1]
# Pilo a mezza figura (Storia dei Mille, pubblico dominio)
a=cv2.imread(M+"chi-era-monteverde-rosolino-pilo-storia-dei-mille-p024.jpg"); a=cv2.resize(a,None,fx=1.8,fy=1.8,interpolation=cv2.INTER_CUBIC); s=1.8*748/700/ (2000/2669.)/1.0
f=lambda P:[(x*1.8*748/524.5,y*1.8*748/524.5) for x,y in P]   # coordinate prese dal foglio
p=f([(142,45),(172,37),(208,44),(222,75),(228,110),(212,130),(208,150),(250,178),(285,205),(318,275),(322,325),(300,360),(282,382),(278,405),(262,430),(258,470),(230,500),(118,500),(108,440),(92,400),(82,420),(88,470),(60,472),(34,455),(24,430),(30,380),(40,330),(48,280),(70,230),(96,190),(140,168),(142,150),(148,140),(138,100)])
k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); k=cv2.threshold(cv2.GaussianBlur(k,(0,0),5),127,255,cv2.THRESH_BINARY)[1]
t=tinta(a,(44,26,40),(250,226,184),.95); y1=int(500*1.8*748/524.5); scrivi(t[60:y1,30:860],k[60:y1,30:860],"pilo.png",25)
# Pilo col cappello (Matania, pubblico dominio)
a=cv2.imread(M+"chi-era-monteverde-rosolino-pilo-autore-delle-memorie-sulla-spedizione-di-sapri.jpg"); e=1735/524.5; f=lambda P:[((x-350)*e,y*e) for x,y in P]
p=f([(505,100),(505,70),(520,54),(560,50),(600,50),(622,62),(632,90),(636,122),(660,118),(664,130),(640,150),(628,164),(630,200),(632,240),(626,268),(640,286),(680,305),(715,335),(730,380),(728,430),(690,452),(640,455),(560,450),(470,440),(400,420),(378,380),(385,330),(410,300),(450,284),(505,268),(500,240),(486,225),(480,195),(488,182),(458,180),(454,160),(480,152),(504,150)])
k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); k=cv2.threshold(cv2.GaussianBlur(k,(0,0),7),127,255,cv2.THRESH_BINARY)[1]
t=tinta(a,(40,26,44),(252,228,186),.9); z=.72; X0,Y0,X1,Y1=60,130,1280,1530; scrivi(cv2.resize(t[Y0:Y1,X0:X1],None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.resize(k[Y0:Y1,X0:X1],None,fx=z,fy=z),"cappello.png",23)
# Garibaldi, cromolitografia (pubblico dominio)
a=cv2.imread(M+"quiz-ov-p4-garibaldi.jpg"); e=1024/654.; f=lambda P:[(x*e,y*e) for x,y in P]
p=f([(168,165),(195,148),(235,140),(275,146),(308,166),(325,195),(332,240),(345,290),(338,325),(322,345),(345,362),(400,392),(440,410),(462,440),(462,628),(14,628),(14,478),(60,450),(100,425),(120,418),(112,390),(108,350),(120,330),(126,302),(118,296),(134,262),(140,235),(140,200)])
k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); k=cv2.threshold(cv2.GaussianBlur(k,(0,0),5),127,255,cv2.THRESH_BINARY)[1]; q=k.copy(); q[:int(20*e)]=0
b=np.clip(a.astype(np.float32)*1.12+8,0,255); X0,Y0,X1,Y1=22,200,722,983; scrivi(b[Y0:Y1,X0:X1],k[Y0:Y1,X0:X1],"garibaldi.png",23)
# l'abbazia di San Martino delle Scale (xilografia, pubblico dominio), senza cielo
a=cv2.imread(M+"chi-era-monteverde-abbazia-di-san-martino-delle-scale-xilografia.jpg"); e=1920/1331.; f=lambda P:[((x-374)*e,(y-525)*e) for x,y in P]
p=f([(374,612),(450,600),(458,575),(485,560),(492,540),(500,538),(506,560),(535,575),(546,602),(566,598),(568,586),(634,586),(636,640),(690,650),(760,628),(860,640),(896,690),(930,700),(968,690),(1030,668),(1160,680),(1290,682),(1430,700),(1520,722),(1528,790),(1600,770),(1706,745),(1706,1049),(374,1049)])
k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); t=tinta(a,(58,38,58),(248,220,170),.9); z=.9; scrivi(cv2.resize(t,None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.resize(k,None,fx=z,fy=z),"abbazia.png",17)
# la partenza dei Mille (Tetar van Elven, CC0)
a=cv2.imread(M+"chi-era-monteverde-la-partenza-dei-mille-tetar-van-elven.jpg"); e=1087/654.; q=np.float32([((x-477)*e,y*e) for x,y in [(507,30),(1610,34),(1604,618),(505,603)]]); W,H=1700,900; b=cv2.warpPerspective(a,cv2.getPerspectiveTransform(q,np.float32([(0,0),(W,0),(W,H),(0,H)])),(W,H)); b=np.clip(b.astype(np.float32)*1.35+10,0,255); cv2.imwrite(O+"partenza.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,86])
# il cippo «Precorse i Mille» a Palermo (HaguardDuNord, CC BY 4.0)
a=cv2.imread(M+"chi-era-monteverde-palermo-giardino-garibaldi-rosolino-pilo.jpg"); e=2560/524.5; f=lambda P:[((x-737)*e,y*e) for x,y in P]
p=f([(778,52),(800,54),(802,40),(1050,42),(1052,56),(1084,58),(1080,72),(1064,80),(1060,100),(1048,115),(1040,160),(1036,172),(1032,360),(1036,372),(1050,392),(1052,415),(1058,430),(1056,514),(784,514),(786,425),(794,405),(812,385),(828,368),(828,170),(818,160),(814,110),(796,95),(790,78),(778,72)])
k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); X0,Y0,X1,Y1=170,150,1720,2540; z=.42; y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); bh=cv2.GaussianBlur(cv2.morphologyEx(y,cv2.MORPH_BLACKHAT,np.ones((29,29),np.uint8)),(0,0),2).astype(np.float32); w=np.zeros_like(bh); w[520:680,600:1300]=1; w[1200:1450,720:1140]=1; w=cv2.GaussianBlur(w,(0,0),14); b=np.clip(a.astype(np.float32)*1.06+4-(np.clip(bh-9,0,40)*1.25*w)[...,None],0,255); scrivi(cv2.resize(b[Y0:Y1,X0:X1],None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.resize(k[Y0:Y1,X0:X1],None,fx=z,fy=z),"cippo.png",19)
# la mappa con la piazza in oro (dati OpenStreetMap)
b=cv2.imread(M+"chi-era-mappa-monteverde_6.png"); cv2.imwrite(O+"mappa.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88]); print(b.shape)
