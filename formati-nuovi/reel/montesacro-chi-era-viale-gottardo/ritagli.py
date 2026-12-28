import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/chi-era-"; O="/home/claude/lab/ms-gottardo/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g; c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32)
    return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    p=b+4; a=cv2.copyMakeBorder(np.asarray(a,np.float32),p,p,p,p,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,c.shape[1],c.shape[0])
def poli(sh,p,e,s=5):
    k=np.zeros(sh,np.uint8); cv2.fillPoly(k,[np.array([(x*e,y*e) for x,y in p],int)],255); return cv2.threshold(cv2.GaussianBlur(k,(0,0),s),127,255,cv2.THRESH_BINARY)[1]
# il busto di bronzo di Favre a Ginevra (foto di Sarang, pubblico dominio): solo testa e spalle
a=cv2.imread(M+"montesacro-buste-de-louis-favre-place-des-alpes.jpg"); a=cv2.resize(a,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); e=a.shape[0]/1000.
p=[(200,80),(206,60),(222,46),(240,41),(258,44),(276,54),(288,74),(292,96),(289,118),(280,136),(276,152),(284,162),(302,172),(314,184),(312,200),(306,226),(300,248),(276,250),(240,252),(206,248),(184,240),(172,218),(160,190),(176,180),(198,170),(206,158),(208,140),(198,124),(190,108),(192,90)]
k=poli(a.shape[:2],p,e,7); y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); cl=cv2.createCLAHE(2.2,(6,6)).apply(y); b=cv2.cvtColor(cl,cv2.COLOR_GRAY2BGR); X0,Y0,X1,Y1=[int(v*e) for v in (152,34,322,256)]
c=b[Y0:Y1,X0:X1]; kk=k[Y0:Y1,X0:X1]; q=c[kk>0]; lo,hi=np.percentile(q,1),np.percentile(q,97); c=np.clip((c.astype(np.float32)-lo)/(hi-lo),0,1); c1,c2=np.array([62,34,30],np.float32),np.array([196,232,250],np.float32); t=c1*(1-c**.72)+c2*c**.72; z=1.15; scrivi(cv2.resize(t,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC),cv2.threshold(cv2.resize(kk,None,fx=z,fy=z),127,255,cv2.THRESH_BINARY)[1],"favre.png",23)
# la morte di Favre nel tunnel (stampa d'epoca, pubblico dominio), due tinte
a=cv2.imread(M+"montesacro-favres-tod.jpg"); a=cv2.resize(a,None,fx=1.9,fy=1.9,interpolation=cv2.INTER_CUBIC); t=tinta(a,(38,28,46),(250,226,184),.92); cv2.imwrite(O+"stampa.jpg",t.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88]); print("stampa",t.shape)
# il portale nord a Goschenen (Kecko, CC BY 2.0): solo il muro coi due archi
a=cv2.imread(M+"montesacro-gschenen-traforo-gottardo-portale-nord.jpg"); e=1.92; k=poli(a.shape[:2],[(150,100),(245,96),(262,122),(735,178),(738,158),(846,156),(850,190),(842,300),(840,505),(735,520),(728,452),(515,452),(505,440),(420,446),(235,398),(135,400)],e,3)
Y0,Y1,X0,X1=int(80*e),int(530*e),int(125*e),int(860*e); b=np.clip(a.astype(np.float32)*1.12+6,0,255); scrivi(b[Y0:Y1,X0:X1],k[Y0:Y1,X0:X1],"portale.png",19)
b=cv2.imread(M+"mappa-montesacro_5.png"); cv2.imwrite(O+"mappa.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88])
