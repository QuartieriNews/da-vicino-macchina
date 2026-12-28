import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/chi-era-pietralata-"; O="/home/claude/lab/pt-rebibbia/assets/img/"; os.makedirs(O,exist_ok=True)
def scrivi(a,k,n,b=21):
    p=b+4; a=cv2.copyMakeBorder(np.asarray(a,np.float32),p,p,p,p,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,a.shape[1],a.shape[0])
# il sigillo del cardinale Rebiba, 1556 (Sailko, CC BY-SA 3.0): la scritta dice SCIP REBIBA ... CARD ... PISIS ... LEGATVS
a=cv2.imread(M+"artista-romano-sigillo-del-cardinale-scipione-rebibbia-1556.jpg"); h,w=a.shape[:2]; k=np.zeros((h,w),np.uint8); cv2.ellipse(k,((w*.497,h*.489),(w*.945,h*.948),1.5),255,-1)
b=a.astype(np.float32); y=b.mean(2,keepdims=True); b=np.clip((b-60)*1.25+70+(np.array([[[-18,6,22]]])),0,255); z=.62; scrivi(cv2.resize(b,None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.resize(k,None,fx=z,fy=z),"sigillo.png",19)
# Paolo IV, maniera di Jacopino del Conte, 1560 circa (pubblico dominio)
a=cv2.imread(M+"pope-paul-iv-jacopino-conte-manner-ca-1560.jpg"); h,w=a.shape[:2]; m=np.full((h,w),cv2.GC_BGD,np.uint8); e=1280/448.
P=lambda L:np.array([((x-92)*e,(y-578)*e) for x,y in L],int)
fuori=P([(272,622),(285,612),(330,610),(362,626),(364,676),(392,676),(422,712),(424,746),(470,772),(500,820),(540,826),(540,1136),(92,1136),(112,1040),(108,960),(118,938),(140,920),(142,870),(180,800),(236,762),(284,740),(270,690)])
dentro=P([(290,630),(345,626),(352,680),(398,700),(406,746),(470,800),(490,850),(505,900),(500,1000),(520,1130),(130,1130),(150,1030),(150,960),(170,880),(205,810),(300,765),(296,700)])
cv2.fillPoly(m,[fuori],cv2.GC_PR_FGD); cv2.fillPoly(m,[dentro],cv2.GC_FGD); cv2.grabCut(cv2.convertScaleAbs(a,alpha=1.5,beta=10),m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
k=np.where((m==1)|(m==3),255,0).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((15,15),np.uint8)); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(k); k=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8); k=cv2.threshold(cv2.GaussianBlur(k,(0,0),9),127,255,cv2.THRESH_BINARY)[1]
b=np.clip(a.astype(np.float32)*1.22+8,0,255); z=.66; scrivi(cv2.resize(b,None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.resize(k,None,fx=z,fy=z),"papa.png",21)
def due(f,c1,c2,n,box=None,z=1.,g=.85,q=88):
    a=cv2.imread(f); a=a if box is None else a[box[1]:box[3],box[0]:box[2]]; y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g
    c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32); b=c1*(1-y[...,None])+c2*y[...,None]; b=cv2.resize(b,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC); cv2.imwrite(O+n,np.clip(b,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,q]); print(n,b.shape)
# Ponte Mammolo, Giuseppe Vasi, 1754 (pubblico dominio)
due(M+"ponte-mammolo-77564098.jpg",(58,38,48),(250,228,186),"ponte.jpg",(26,24,1896,1190))
# la consacrazione di san Nicola, Paolo Veronese, 1562 (pubblico dominio)
a=cv2.imread(M+"paolo-veronese-la-consacrazione-di-san-nicola-national-galle.jpg"); b=a[330:3000,60:1860]; b=np.clip(cv2.resize(b,None,fx=.62,fy=.62,interpolation=cv2.INTER_AREA).astype(np.float32)*1.55+10,0,255); cv2.imwrite(O+"veronese.jpg",b.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,86]); print("veronese",b.shape)
# San Pietro (Jebulon, CC0)
due(M+"saint-peter-s-basilica-facade-rome-italy.jpg",(64,46,82),(255,232,190),"sanpietro.jpg",(180,60,1700,1278),.9)
# la stazione di Rebibbia (Croberto68, CC BY-SA 3.0)
a=cv2.imread(M+"roma-metropolitana-b-stazione-rebibbia-01.jpg"); print("stazione",a.shape); h,w=a.shape[:2]; b=a[int(h*.06):int(h*.80),int(w*.10):int(w*.90)]; b=cv2.resize(b,(1120,int(1120*b.shape[0]/b.shape[1])),interpolation=cv2.INTER_AREA); cv2.imwrite(O+"stazione.jpg",np.clip(b.astype(np.float32)*np.array([.96,1.02,1.06])+6,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,87]); print(b.shape)
b=cv2.imread(M+"mappa-via-di-rebibbia.jpg"); cv2.imwrite(O+"mappa.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88])
