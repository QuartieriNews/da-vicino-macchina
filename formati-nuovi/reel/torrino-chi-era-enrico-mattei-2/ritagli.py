# ritagli del reel et-mattei: Palazzo Eni di fronte (Blackcat, pubblico dominio), di tre quarti (Marek Mroz, CC BY 4.0, insegna tolta), mappa del piazzale (OpenStreetMap)
import cv2,numpy as np,os,sys
M=sys.argv[1]+"/chi-era-"; O="/home/claude/lab/et-mattei/assets/img/"; os.makedirs(O,exist_ok=True)
def scrivi(a,k,n,b=17):
    p=b+4; a=cv2.copyMakeBorder(np.asarray(a,np.float32),p,p,p,p,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    kk=cv2.GaussianBlur(k,(0,0),1.1)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.4)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,np.clip(c,0,255).astype(np.uint8)); print(n,c.shape[1],c.shape[0])
def vivo(a,s=1.25,v=1.08):
    h=cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); h[...,2]=np.clip(h[...,2]*v,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
def maschera(sh,pts): k=np.zeros(sh,np.uint8); cv2.fillPoly(k,[np.array(pts,np.int32)],255); return k
# di fronte
a=cv2.imread(M+"torrino-roma-eur-palazzo-uffici-eni.jpg"); Z=2.0
p=[(65,142),(83,140),(83,119),(391,119),(391,86),(480,86),(480,119),(629,119),(629,142),(646,142),(646,487),(65,487)]; p=[((x+620),(y+400)) for x,y in p]
x0,y0,x1,y1=620+60,400+80,620+651,400+488; c=cv2.resize(a[y0:y1,x0:x1],None,fx=Z,fy=Z,interpolation=cv2.INTER_CUBIC); k=maschera(c.shape[:2],[((x-x0)*Z,(y-y0)*Z) for x,y in p])
c=vivo(cv2.addWeighted(c,1.5,cv2.GaussianBlur(c,(0,0),2),-.5,0),1.3,1.05); scrivi(c,k,"fronte.png")
# di tre quarti
a=cv2.imread(M+"torrino-2019-06-roma-107.jpg"); s=1160/760.
def q(X,Y): return ((X-784)*s+440,(Y-8)*s+30)
X0,Y0=[int(v) for v in q(842,70)]; X1,Y1=[int(v) for v in q(890,157)]; h=Y1-Y0; a[Y0:Y1,X0:X1]=a[Y1+4:Y1+4+h,X0-3:X1-3]
p=[q(*v) for v in [(790,712),(826,700),(846,80),(905,62),(973,28),(1228,120),(1276,112),(1335,148),(1335,174),(1460,230),(1475,632),(1542,640),(1542,816),(786,816)]]
x0,y0,x1,y1=440,30+25,1599,int(q(0,816)[1]); c=a[y0:y1,x0:x1]; k=maschera(c.shape[:2],[(x-x0,y-y0) for x,y in p]); scrivi(vivo(c,1.15,1.1),k,"trequarti.png",21)
cv2.imwrite(O+"mappa.jpg",cv2.imread(M+"mappa-torrino_4.png"),[cv2.IMWRITE_JPEG_QUALITY,88])
