import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/chi-era-garbatella-"; O="/home/claude/lab/ga-caff/assets/img/"; os.makedirs(O,exist_ok=True)
def scrivi(a,k,n,b=21):
    p=b+4; a=cv2.copyMakeBorder(np.asarray(a,np.float32),p,p,p,p,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,a.shape[1],a.shape[0])
# il busto di Caffaro a Genova (Daderot, CC0)
a=cv2.imread(M+"caffaro-di-rustico-da-caschifellone-villetta-di-negro-genoa-dsc02421.jpg"); e=2708/460.; f=lambda P:[((x-873)*e,y*e) for x,y in P]
p=f([(975,68),(976,60),(990,55),(1006,44),(1026,38),(1034,30),(1041,38),(1064,46),(1082,58),(1090,64),(1088,72),(1078,84),(1076,105),(1080,112),(1076,126),(1073,150),(1064,166),(1080,176),(1110,184),(1138,198),(1150,222),(1155,248),(1154,276),(1136,280),(1130,296),(1106,316),(1070,326),(1068,340),(1078,348),(1082,358),(1096,364),(1102,374),(1098,414),(1116,424),(1118,459),(972,459),(974,424),(994,414),(994,372),(1000,358),(1014,350),(1018,340),(1008,326),(972,318),(944,298),(934,282),(914,276),(912,244),(918,214),(934,194),(966,180),(998,172),(996,150),(990,118),(992,92),(980,78)])
k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); k=cv2.threshold(cv2.GaussianBlur(k,(0,0),7),127,255,cv2.THRESH_BINARY)[1]
b=np.clip(a.astype(np.float32)*np.array([.97,1.05,1.1])+4,0,255); X0,Y0,X1,Y1=200,150,1690,2700; z=.42; scrivi(cv2.resize(b[Y0:Y1,X0:X1],None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.resize(k[Y0:Y1,X0:X1],None,fx=z,fy=z),"busto.png",19)
# il porto di Genova in una vecchia stampa (Carlo1213, CC BY-SA 4.0)
a=cv2.imread(M+"porto-di-genova-medievale.jpg"); y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**.8; c1,c2=np.array((58,38,60),np.float32),np.array((176,222,248),np.float32)
b=(c1*(1-y[...,None])+c2*y[...,None])[12:-12,12:-12]; b=cv2.resize(b,None,fx=1.35,fy=1.35,interpolation=cv2.INTER_CUBIC); cv2.imwrite(O+"porto.jpg",np.clip(b,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88]); print("porto",b.shape)
# le navi della crociata, miniatura del Quattrocento (Froissart, pubblico dominio)
a=cv2.imread(M+"mahdia-crusade-froissart-chronicles.jpg"); s=960/900.; b=a[int(200*s):int(772*s),int(32*s):int(866*s)]; b=cv2.resize(b,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_CUBIC); cv2.imwrite(O+"navi.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88]); print("navi",b.shape)
b=cv2.imread("/home/claude/da-vicino-materiali/immagini/chi-era-mappa-garbatella_6.png"); cv2.imwrite(O+"mappa.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,88])
