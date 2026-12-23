import cv2, numpy as np
S="/home/claude/lab/src/com/"; O="assets/img/"; M="/home/claude/da-vicino-materiali/immagini/"
def tinta(im,lo,hi,ct=1.12):
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); a,b=np.percentile(g,2),np.percentile(g,97); g=np.clip((g-a)/(b-a),0,1); g=np.clip((g-.5)*ct+.5,0,1)[...,None]
    return (np.array(lo,np.float32)*(1-g)+np.array(hi,np.float32)*g).astype(np.uint8)
def carta(rgb,mask,b=15,col=(224,240,248)):
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); d=cv2.GaussianBlur(cv2.dilate(mask,k),(5,5),0); m=cv2.GaussianBlur(mask,(3,3),0).astype(np.float32)[...,None]/255
    return np.dstack([(rgb*m+np.array(col)*(1-m)).astype(np.uint8),d])
f=cv2.imread(S+"facciata-3840.jpg"); k=f.shape[1]/1920
sx0,sy0,sx1,sy1=[int(v*k) for v in (232,100,1772,1031)]
poly=np.array([[232,1031],[232,905],[283,880],[283,600],[330,503],[400,423],[478,343],[558,268],[600,222],[640,208],[718,163],[798,130],[868,114],[930,117],[972,117],[990,156],[1050,150],[1110,162],[1127,127],[1200,131],[1290,158],[1400,193],[1446,216],[1446,418],[1458,436],[1458,606],[1481,608],[1483,521],[1560,538],[1636,570],[1674,592],[1676,760],[1700,785],[1735,780],[1772,800],[1772,1031]],np.float32)*k
m=np.zeros(f.shape[:2],np.uint8); cv2.fillPoly(m,[poly.astype(np.int32)],255)
c=tinta(f,(44,28,34),(196,226,240)); im=carta(c,m,19)[sy0:sy1,sx0:sx1]; im=im[int(8):]; print(im.shape); cv2.imwrite(O+"facciata.png",im)
json=[(int((x*k-sx0)),int((y*k-sy0-8))) for x,y in [(945,470),(1052,470),(1140,470),(848,480),(1215,480),(945,690),(1048,690),(1145,690),(855,700),(755,700),(945,900),(1048,900),(845,900),(1145,890),(745,900),(1222,890)]]; print("archi",json)
i=cv2.imread(S+"interno-3840.jpg"); h,w=i.shape[:2]; print(i.shape); i=i[int(.035*h):int(.90*h),int(.03*w):int(.975*w)]; i=tinta(i,(38,20,24),(150,190,214),1.2); i=cv2.resize(i,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA); cv2.imwrite(O+"interno.jpg",i,[1,90]); print(i.shape)
