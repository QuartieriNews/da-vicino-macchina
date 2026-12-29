"""Ritaglio del ritratto di Garibaldi (cromolitografia verso il 1880, CC0, magazzino: immagini/quiz-ov-p4-garibaldi.jpg), con il bordo di carta."""
import cv2,numpy as np,subprocess
subprocess.run(["convert","/home/claude/da-vicino-materiali/immagini/quiz-ov-p4-garibaldi.jpg","/tmp/k/g1.png"],check=True)
im=cv2.imread("/tmp/k/g1.png"); H,W=im.shape[:2]; S=2.048
P=[(190,100),(228,108),(258,150),(266,200),(270,256),(292,296),(345,345),(348,476),(14,476),(16,396),(76,346),(98,318),(86,292),(94,240),(100,205),(106,150),(140,112)]
F=[[(150,140),(190,115),(235,150),(250,230),(230,280),(180,310),(120,300),(112,250),(118,180)],[(110,345),(270,310),(330,360),(335,460),(40,460),(50,400)]]
q=lambda L:np.array([(int(x*S),int(y*S)) for x,y in L],np.int32)
m=np.full((H,W),cv2.GC_BGD,np.uint8); cv2.fillPoly(m,[q(P)],cv2.GC_PR_FGD)
for f in F: cv2.fillPoly(m,[q(f)],cv2.GC_FGD)
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK); r=np.where((m==1)|(m==3),255,0).astype(np.uint8)
r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(r); r=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8); r=cv2.medianBlur(cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),9)
x=np.clip((im.astype(np.float32)-110)*1.18+128+14,0,255).astype(np.uint8)
B=40; x=cv2.copyMakeBorder(x,B,B,B,B,cv2.BORDER_REPLICATE); r=cv2.copyMakeBorder(r,B,B,B,B,cv2.BORDER_CONSTANT,value=0)
D=cv2.GaussianBlur(cv2.dilate(r,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(31,31))),(5,5),0); a=cv2.GaussianBlur(r,(3,3),0).astype(np.float32)[...,None]/255
o=np.dstack([x*a+np.array([230,246,253],np.float32)*(1-a),D]).astype(np.uint8); cv2.imwrite("/home/claude/lab/sg-cavallo/assets/img/garibaldi.png",o); print(o.shape)
