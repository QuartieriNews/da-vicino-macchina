import cv2,numpy as np
M="/home/claude/da-vicino-materiali/immagini/"; O="/home/claude/lab/au-baldo/assets/img/"
def scrivi(a,k,n,b=23,l=1.12):
    h,w=a.shape[:2]; kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    a2=np.clip(a.astype(np.float32)*l+6,0,255); c=np.zeros((h,w,4),np.float32); c[...,:3]=a2*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8))
# ritratto di Cristofano dell'Altissimo: figura ritagliata
a=cv2.imread(M+"chi-era-aurelio-baldo-degli-ubaldi-di-cristofano-dell-altissimo-1552-68-fg.jpg"); a=a[30:1535,28:1235]; a=cv2.copyMakeBorder(a,0,0,30,30,cv2.BORDER_REPLICATE); s=.72; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,w=a.shape[:2]
m=np.full((h,w),cv2.GC_PR_BGD,np.uint8)
hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); ros=((hsv[...,0]<14)|(hsv[...,0]>170))&(hsv[...,1]>120)&(hsv[...,2]>110); m[ros]=cv2.GC_FGD
def E(cx,cy,rx,ry,v): cv2.ellipse(m,(int(cx*w),int(cy*h)),(int(rx*w),int(ry*h)),0,0,360,int(v),-1)
E(.42,.40,.13,.13,cv2.GC_PR_FGD); E(.43,.42,.08,.10,cv2.GC_FGD); m[:int(.095*h),:]=cv2.GC_BGD; m[:int(.55*h),:int(.24*w)]=cv2.GC_BGD; m[:int(.30*h),int(.83*w):]=cv2.GC_BGD
a=a
b=np.zeros((1,65)); f=np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,6,cv2.GC_INIT_WITH_MASK)
k=((m==1)|(m==3)).astype(np.uint8)*255; k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((21,21))); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((9,9)))
n,l,st,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(st[1:,4])).astype(np.uint8)*255
inv=255-k; n,l,st,_=cv2.connectedComponentsWithStats(inv)
for i in range(1,n):
    if st[i,4]<9000: k[l==i]=255
scrivi(a,k,"baldo.png",l=1.06)
# incisione (Rijksmuseum): ovale con cornice
a=cv2.imread(M+"quiz-q2-aurelio-baldo-ritratto.jpg"); a=a[205:1420,140:1100]; a=cv2.resize(a,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA); cv2.imwrite(O+"incisione.jpg",a)
# lapide e metro
a=cv2.imread(M+"chi-era-aurelio-5880-pavia-universit-lapide-di-baldo-degli-ubaldi-1327-1400-foto-giovanni-dall-o.jpg"); cv2.imwrite(O+"lapide.jpg",a[40:,:],[cv2.IMWRITE_JPEG_QUALITY,90])
a=cv2.imread(M+"chi-era-aurelio-roma-metro-a-baldo-degli-ubaldi.jpg"); h,w=a.shape[:2]
# metro: via il cielo (quasi bianco in alto) e targhe delle auto sfocate
g=a.min(axis=2); c=(g>205).astype(np.uint8)*255; c[int(.56*h):]=0
n,l,st,_=cv2.connectedComponentsWithStats(c); j=[i for i in range(1,n) if st[i,1]<8 and st[i,4]>4000]; k=np.where(np.isin(l,j),0,255).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((5,5)))
x0,y0,x1,y1=int(.905*w),int(.785*h),int(.975*w),int(.835*h); a[y0:y1,x0:x1]=cv2.GaussianBlur(a[y0:y1,x0:x1],(0,0),14)
n,l,st,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(st[1:,4])).astype(np.uint8)*255
scrivi(a,k,"metro.png",b=15,l=1.05)

x=cv2.imread(O+'baldo.png',-1); cv2.imwrite(O+'baldo.png',x[:-12,:int(x.shape[1]*.965)])
