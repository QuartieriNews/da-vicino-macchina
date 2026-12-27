import cv2,numpy as np
O="/home/claude/lab/ac-rigivan/assets/img/"; I="/home/claude/lab/orig/"
def scrivi(a,k,n,b=17):
    h,w=a.shape[:2]; kk=cv2.GaussianBlur(k,(0,0),1.0)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.4)
    c=np.zeros((h,w,4),np.float32); c[...,:3]=a.astype(np.float32)*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,np.clip(c,0,255).astype(np.uint8))
def grande(k): n,l,st,_=cv2.connectedComponentsWithStats(k); return (l==1+np.argmax(st[1:,4])).astype(np.uint8)*255
# discobolo
a=cv2.imread(I+"discobolo.jpg"); H,W=a.shape[:2]; f=1000/H; a=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); H,W=a.shape[:2]; print(W,H)
m=np.full((H,W),cv2.GC_BGD,np.uint8); P=lambda L:(np.array(L)*[W/500.,H/763.]).astype(np.int32)
# contorno largo a mano (coordinate del foglio 500x763)
C=P([[44,14],[60,6],[90,12],[125,48],[200,105],[270,140],[310,165],[330,178],[385,170],[415,190],[416,235],[385,262],[330,262],[318,300],[328,335],[322,372],[312,430],[318,500],[322,560],[312,582],[272,582],[262,640],[262,670],[300,698],[300,722],[320,735],[320,763],[36,763],[50,730],[60,700],[62,640],[110,590],[90,500],[78,430],[82,360],[104,300],[118,240],[160,195],[215,172],[240,170],[180,135],[130,110],[126,130],[100,140],[70,128],[46,90],[42,40]])
cv2.fillPoly(m,[C],cv2.GC_PR_FGD)
D=P([[70,40],[60,70],[90,112],[118,98],[110,60]]); cv2.fillPoly(m,[D],cv2.GC_FGD)
T=P([[250,160],[290,200],[300,260],[240,300],[200,330],[120,360],[110,420],[180,480],[230,520],[250,500],[190,400],[210,350],[290,320],[310,250],[285,180]]); cv2.fillPoly(m,[T],cv2.GC_FGD)
cv2.ellipse(m,tuple(int(v) for v in P([[368,215]])[0]),(int(30*W/500),int(26*H/763)),0,0,360,cv2.GC_FGD,-1)
b=np.zeros((1,65)); fg=np.zeros((1,65)); cv2.grabCut(a,m,None,b,fg,7,cv2.GC_INIT_WITH_MASK); k=((m==1)|(m==3)).astype(np.uint8)*255; k=cv2.morphologyEx(k,cv2.MORPH_OPEN,np.ones((3,3))); k=grande(k); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((5,5)))
a2=cv2.copyMakeBorder(a,16,0,16,16,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,16,0,16,16,cv2.BORDER_CONSTANT,value=0)
g=cv2.cvtColor(a2,cv2.COLOR_BGR2GRAY).astype(np.float32)/255.; g=np.clip((g-.12)*1.2,0,1)[...,None]; c1=np.array([70,40,52.]); c2=np.array([140,176,214.]); c3=np.array([226,244,253.]); t=np.where(g<.55,c1+(c2-c1)*g/.55,c2+(c3-c2)*(g-.55)/.45); scrivi(t,k,"discobolo.png")
# torre
a=cv2.imread(I+"eiffel1.jpg"); H,W=a.shape[:2]; print(W,H); P=lambda L:(np.array(L)*[W/500.,H/744.]).astype(np.int32)
C=P([[244,32],[252,32],[256,60],[268,85],[266,102],[273,200],[290,300],[300,385],[318,430],[330,490],[344,498],[348,520],[356,540],[378,580],[394,604],[374,612],[334,600],[306,560],[276,532],[236,540],[214,570],[212,612],[130,612],[142,582],[160,540],[158,504],[180,490],[190,440],[202,395],[212,385],[218,300],[230,190],[230,100],[238,70]])
k=np.zeros((H,W),np.uint8); cv2.fillPoly(k,[C],255); a=cv2.copyMakeBorder(a,16,0,16,16,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,16,0,16,16,cv2.BORDER_CONSTANT,value=0)
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255.; g=np.clip((g-.06)*1.12,0,1)[...,None]; c1=np.array([74,36,44.]); c2=np.array([150,176,216.]); c3=np.array([214,236,250.]); t=np.where(g<.6,c1+(c2-c1)*g/.6,c2+(c3-c2)*(g-.6)/.4)
x0,x1,y0,y1=int(110*W/500),int(410*W/500),0,int(628*H/744); scrivi(t[y0:y1,x0:x1],k[y0:y1,x0:x1],"torre.png",15)
for n in("discobolo","torre"):
    x=cv2.imread(O+n+".png",-1); print(n,x.shape); q=x[...,3:]/255.; cv2.imwrite(f"/tmp/{n}.jpg",(x[...,:3]*q+np.array([150,110,60])*(1-q)).astype(np.uint8))
