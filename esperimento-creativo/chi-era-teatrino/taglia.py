import cv2, numpy as np, os
S="/home/claude/lab/src/com/"; O="assets/img/"
# nome: (file, crop x0,y0,x1,y1 in frazioni, dilatazione per unire, soglia)
P={"papavero":("papavero",.30,.08,.92,.80,9,26),"edera":("edera",.05,.03,.97,.885,9,34),"cimbalaria":("cimbalaria",.30,.18,.78,.375,9,26),"cimbalaria2":("cimbalaria",.22,.40,.76,.64,9,26),"parietaria":("parietaria",.0,.0,.93,.93,9,34),
"verbasco":("verbasco",.545,.11,.80,.655,9,26),"vilucchio":("vilucchio",.18,.12,.84,.80,9,24),"rosa":("rosa",.28,.18,.90,.755,9,22),"celidonia":("celidonia",.20,.12,.76,.835,9,26),"cardo":("cardo",.18,.14,.80,.825,9,24),"malva":("malva",.28,.13,.76,.80,9,24),
"violacciocca":("violacciocca",.32,.18,.90,.815,9,24),"capelvenere":("capelvenere",.02,.02,.98,.90,9,30),"rovo":("rovo",.38,.0,1.0,.665,7,62),"clematide":("clematide",.08,.0,.84,.895,11,26)}
for n,(f,x0,y0,x1,y1,d,th) in P.items():
    im=cv2.imread(S+f+"-1280.jpg"); h,w=im.shape[:2]; im=im[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]; h,w=im.shape[:2]
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB).astype(np.int16)
    # carta: mediana locale dei punti chiari (la luce cambia lungo il foglio)
    L=cv2.cvtColor(im,cv2.COLOR_BGR2LAB); sm=cv2.resize(L,(w//8,h//8),interpolation=cv2.INTER_AREA); bg=cv2.medianBlur(cv2.dilate(sm,np.ones((41,41),np.uint8)),31) if False else None
    q=lab.reshape(-1,3); br=q[q[:,0]>np.percentile(q[:,0],60)]; c=np.median(br,axis=0)
    D=np.sqrt(((lab-c)**2*np.array([.55,2.2,2.2])).sum(axis=2)); m=(D>th).astype(np.uint8)*255
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8)); u=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(d*2+1,d*2+1)))
    k,lb,st,_=cv2.connectedComponentsWithStats(u); a=st[1:,cv2.CC_STAT_AREA]; big=1+int(np.argmax(a)); keep=(lb==big); m=np.where(keep,m,0).astype(np.uint8)
    k,lb,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((3,3),np.uint8)))
    for i in range(1,k):
        if st[i,4]<420: m[lb==i]=0
    # riempi i buchi piccoli (petali chiari)
    cl=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); inv=255-cl; k,lb,st,_=cv2.connectedComponentsWithStats(inv)
    for i in range(1,k):
        if st[i,4]<9000*(3 if n in("vilucchio","rovo","rosa","clematide") else 1) and st[i,0]>2 and st[i,1]>2 and st[i,0]+st[i,2]<w-2 and st[i,1]+st[i,3]<h-2: cl[lb==i]=255
    pad=26; cl=cv2.copyMakeBorder(cl,pad,pad,pad,pad,cv2.BORDER_CONSTANT); im=cv2.copyMakeBorder(im,pad,pad,pad,pad,cv2.BORDER_CONSTANT,value=(226,240,247))
    bordo=cv2.dilate(cl,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); bordo=cv2.GaussianBlur(bordo,(5,5),0); al=cv2.GaussianBlur(cl,(3,3),0).astype(np.float32)/255
    pap=np.full_like(im,(224,240,248)); g=cv2.convertScaleAbs(im,alpha=1.06,beta=-6); hsv=cv2.cvtColor(g,cv2.COLOR_BGR2HSV); hsv[...,1]=cv2.multiply(hsv[...,1],1.35); g=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    rgb=(g*al[...,None]+pap*(1-al[...,None])).astype(np.uint8); out=np.dstack([rgb,bordo]); ys,xs=np.where(bordo>10); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    s=min(1,900/max(out.shape[:2])); out=cv2.resize(out,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); cv2.imwrite(O+n+".png",out); print(n,out.shape)
