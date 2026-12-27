import cv2,numpy as np
M="/home/claude/da-vicino-materiali/immagini/"; O="/home/claude/lab/ca-crocetti/assets/img/"
def scrivi(a,k,n,b=19,l=1.08):
    h,w=a.shape[:2]; kk=cv2.GaussianBlur(k,(0,0),1.1)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.5)
    a2=np.clip(a.astype(np.float32)*l+5,0,255); c=np.zeros((h,w,4),np.float32); c[...,:3]=a2*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8))
def grande(k): n,l,st,_=cv2.connectedComponentsWithStats(k); return (l==1+np.argmax(st[1:,4])).astype(np.uint8)*255
# la porta: tinta calda, piu' contrasto
a=cv2.imread(M+"vip-la-porta-dei-sacramenti-01.jpg"); g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255.; g=np.clip((g-.10)*1.18,0,1)[...,None]
c1=np.array([38,24,46.]); c2=np.array([70,130,196.]); c3=np.array([196,234,252.]); t=np.where(g<.5,c1+(c2-c1)*g*2,c2+(c3-c2)*(g-.5)*2); cv2.imwrite(O+"porta.jpg",t.astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
# cupola vera, senza cielo
a=cv2.imread(M+"vip-la-cupola-di-san-pietro-01.jpg"); H,W=a.shape[:2]; print(W,H); f=W/500.; a=a[int(268*f):int(520*f),int(246*f):int(484*f)]; s=900/a.shape[1]; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); k=~((hsv[...,0]>92)&(hsv[...,0]<125)&(hsv[...,1]>28)&(hsv[...,2]>150)); k=k.astype(np.uint8)*255; k[int(.86*k.shape[0]):]=255; k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9))); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3))); a=cv2.copyMakeBorder(a,20,0,20,20,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(grande(k),20,0,20,20,cv2.BORDER_CONSTANT,value=0); scrivi(a,k,"cupola.png")
# museo di via Cassia 492: via il cielo
a=cv2.imread(M+"vip-il-museo-crocetti-via-cassia-492-01.jpg"); a=a[8:845,6:1274]; h,w=a.shape[:2]; m=np.full((h,w),cv2.GC_PR_FGD,np.uint8); hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); P=np.array([[0,0],[560,0],[560,40],[640,26],[700,10],[735,60],[735,0],[0,0]])
sky=np.zeros((h,w),np.uint8); cv2.fillPoly(sky,[np.array([[0,150],[60,165],[330,120],[560,55],[705,0],[0,0]])],255); m[sky>0]=cv2.GC_PR_BGD; m[:60,:420]=cv2.GC_BGD; m[260:,:]=cv2.GC_FGD; b=np.zeros((1,65)); fg=np.zeros((1,65)); cv2.grabCut(a,m,None,b,fg,5,cv2.GC_INIT_WITH_MASK); k=((m==1)|(m==3)).astype(np.uint8)*255; k=grande(cv2.morphologyEx(cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9))),cv2.MORPH_OPEN,np.ones((5,5)))); scrivi(a,k,"museo.png",15)
# casa natale a Giulianova: sopra i bidoni
a=cv2.imread(M+"vip-la-casa-natale-a-giulianova-01.jpg"); a=a[230:1440,170:]; hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); k=~((hsv[...,2]>150)&(hsv[...,1]<95)&(hsv[...,0]>70)); k=k.astype(np.uint8)*255; k[:int(.0*a.shape[0])]=0; k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((15,15))); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((15,15))); k=grande(k); inv=255-k; n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,4]<20000: k[l==i]=255
scrivi(a,k,"casa.png",l=1.15)
s=open(O+'x').read() if 0 else 0; x=cv2.imread(O+'casa.png',-1); cv2.imwrite(O+'casa.png',x[:,int(.088*x.shape[1]):])
