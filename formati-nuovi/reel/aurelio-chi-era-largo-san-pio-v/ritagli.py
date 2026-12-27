import cv2,numpy as np
M="/home/claude/da-vicino-materiali/immagini/chi-era-aurelio-"; O="/home/claude/lab/au-piov/assets/img/"
# ritratto: figura ritagliata con GrabCut
a=cv2.imread(M+"bartolomeo-passarotti-pope-pius-v.jpg"); h,w=a.shape[:2]; s=.62; a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); h,w=a.shape[:2]
m=np.full((h,w),cv2.GC_PR_BGD,np.uint8)
def E(cx,cy,rx,ry,v): cv2.ellipse(m,(int(cx*w),int(cy*h)),(int(rx*w),int(ry*h)),0,0,360,int(v),-1)
E(.52,.62,.40,.40,cv2.GC_PR_FGD); E(.55,.20,.10,.09,cv2.GC_FGD); E(.53,.42,.22,.12,cv2.GC_FGD); E(.40,.75,.22,.15,cv2.GC_FGD); E(.24,.33,.035,.05,cv2.GC_FGD); E(.24,.44,.03,.06,cv2.GC_PR_FGD)
m[:int(.10*h),:]=cv2.GC_BGD; m[:int(.25*h),:int(.40*w)]=cv2.GC_BGD; m[:int(.33*h),int(.70*w):]=cv2.GC_BGD; m[int(.965*h):,:]=cv2.GC_BGD
b=np.zeros((1,65)); f=np.zeros((1,65)); cv2.grabCut(a,m,None,b,f,6,cv2.GC_INIT_WITH_MASK)
k=((m==1)|(m==3)).astype(np.uint8)*255
k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((15,15))); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((9,9)))
n,l,st,_=cv2.connectedComponentsWithStats(k); j=1+np.argmax(st[1:,4]); k=(l==j).astype(np.uint8)*255
inv=255-k; n,l,st,_=cv2.connectedComponentsWithStats(inv); 
for i in range(1,n):
    if st[i,4]<4000: k[l==i]=255
bordo=cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(23,23))); bordo=cv2.GaussianBlur(bordo,(0,0),1.6); kk=cv2.GaussianBlur(k,(0,0),1.2)/255.
a2=np.clip(a*1.12+8,0,255); c=np.zeros((h,w,4),np.float32); c[...,:3]=a2*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bordo
cv2.imwrite(O+"papa.png",c.astype(np.uint8))
# chiesa: via il cielo
a=cv2.imread(M+"aurelio-san-pio-v-01.jpg"); a=cv2.resize(a,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); hsv=cv2.cvtColor(a,cv2.COLOR_BGR2HSV); k=~((hsv[...,0]>95)&(hsv[...,0]<125)&(hsv[...,1]>70)&(hsv[...,2]>90)); k=k.astype(np.uint8)*255; k[int(.68*k.shape[0]):]=255
k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((13,13))); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((9,9))); n,l,st,_=cv2.connectedComponentsWithStats(k); j=1+np.argmax(st[1:,4]); k=(l==j).astype(np.uint8)*255
bordo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),(0,0),1.3); kk=cv2.GaussianBlur(k,(0,0),1.)/255.
h,w=a.shape[:2]; c=np.zeros((h,w,4),np.float32); c[...,:3]=np.clip(a*1.05+6,0,255)*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bordo; c=c[:int(.86*h)]; cv2.imwrite(O+"chiesa.png",c.astype(np.uint8))
a=cv2.imread(M+"battle-of-lepanto-1571.jpg"); cv2.imwrite(O+"lepanto.jpg",np.clip(a*1.1+6,0,255).astype(np.uint8),[1,86])
a=cv2.imread(M+"the-battle-of-lepanto-by-paolo-veronese.jpg"); h=a.shape[0]; a=a[int(.60*h):int(.985*h)]; cv2.imwrite(O+"veronese.jpg",np.clip(a*1.15+8,0,255).astype(np.uint8),[1,86])
