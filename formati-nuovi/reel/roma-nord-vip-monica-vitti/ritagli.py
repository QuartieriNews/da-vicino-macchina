import cv2,numpy as np
O="/home/claude/lab/rn-vitti/assets/img/"
a=cv2.imread("/home/claude/lab/orig/molle.jpg"); H,W=a.shape[:2]; f=W/1000.
C=(np.array([[28,112],[50,128],[80,122],[86,96],[104,90],[108,40],[116,18],[132,34],[140,92],[180,100],[196,92],[222,92],[226,66],[240,64],[246,90],[262,84],[290,116],[340,120],[366,116],[432,132],[438,66],[456,40],[466,18],[482,44],[488,72],[486,140],[540,176],[600,212],[650,240],[700,268],[770,306],[804,320],[806,270],[838,250],[868,262],[886,340],[898,400],[930,382],[950,404],[976,398],[976,574],[620,582],[600,632],[28,632]])*f).astype(np.int32)
k=np.zeros((H,W),np.uint8); cv2.fillPoly(k,[C],255)
a=cv2.copyMakeBorder(a,20,0,0,0,cv2.BORDER_REPLICATE); k=cv2.copyMakeBorder(k,20,0,0,0,cv2.BORDER_CONSTANT,value=0)
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255.; g=np.clip((g-.12)*1.22,0,1)[...,None]
c1=np.array([72,44,38.]); c2=np.array([150,170,196.]); c3=np.array([206,232,248.]); t=np.where(g<.55,c1+(c2-c1)*g/.55,c2+(c3-c2)*(g-.55)/.45)
kk=cv2.GaussianBlur(k,(0,0),1.1)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(21,21))),(0,0),1.5)
c=np.zeros((*k.shape,4),np.float32); c[...,:3]=t*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+"molle.png",np.clip(c,0,255).astype(np.uint8)); print(c.shape)
