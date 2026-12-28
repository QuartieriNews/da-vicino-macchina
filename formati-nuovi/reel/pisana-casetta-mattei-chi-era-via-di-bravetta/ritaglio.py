"""ritaglio.py : ritratto di Corrado Tommasi-Crudeli (xilografia, CC0) ritagliato come carta e foto del tufo (Roll-Stone, pubblico dominio) scaldata, per «Il segreto sotto la collina» (Bravetta)."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/pc-bravetta/assets/img"; os.makedirs(O,exist_ok=True)
a=cv2.imread(f"{G}/chi-era-pisana-casetta-mattei-corrado-tommasi-crudeli.jpg"); H,W=a.shape[:2]
m=np.full((H,W),cv2.GC_PR_BGD,np.uint8); m[:int(.05*H)]=0; m[:int(.55*H),:int(.20*W)]=0; m[:int(.45*H),int(.86*W):]=0
cv2.ellipse(m,(int(.52*W),int(.32*H)),(int(.22*W),int(.24*H)),0,0,360,cv2.GC_PR_FGD,-1); cv2.ellipse(m,(int(.52*W),int(.32*H)),(int(.17*W),int(.19*H)),0,0,360,cv2.GC_FGD,-1)
cv2.ellipse(m,(int(.505*W),int(.205*H)),(int(.222*W),int(.122*H)),0,0,360,cv2.GC_FGD,-1)
P=np.array([[.36,.55],[.10,.68],[.02,.76],[.02,.93],[.98,.93],[.98,.72],[.72,.60],[.66,.55]])*[W,H]; cv2.fillPoly(m,[P.astype(np.int32)],cv2.GC_FGD)
cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK); k=((m==1)|(m==3)).astype(np.uint8); k[int(.93*H):]=0
n,l,s,_=cv2.connectedComponentsWithStats(k); k=(l==1+np.argmax(s[1:,4])).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)); C,_=cv2.findContours(k,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); k=np.zeros_like(k); cv2.drawContours(k,C,-1,1,-1); k=(cv2.GaussianBlur(k.astype(np.float32),(0,0),5)>.5).astype(np.uint8)
B=34; k=cv2.copyMakeBorder(k,B,B,B,B,cv2.BORDER_CONSTANT,value=0); a=cv2.copyMakeBorder(a,B,B,B,B,cv2.BORDER_REPLICATE)
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32); lo,hi=np.percentile(g,3),np.percentile(g,80); u=np.clip((g-lo)/(hi-lo),0,1)[...,None]
yy=np.linspace(0,1,g.shape[0])[:,None,None]; pel=np.array([164,204,242],np.float32); giac=np.array([196,168,120],np.float32); mi=np.clip((yy-.52)/.05,0,1); chi=pel*(1-mi)+giac*mi; scu=np.array([52,30,34],np.float32); c=scu*(1-u)+chi*u
bd=cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(27,27))); K=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.1)[...,None]; out=c*K+np.array([230,246,253],np.float32)*(1-K); al=cv2.GaussianBlur(bd.astype(np.float32),(0,0),1.1)*255
im=np.dstack([out,al]).clip(0,255).astype(np.uint8); ys,xs=np.where(bd>0); im=im[ys.min():ys.max()+1,xs.min():xs.max()+1]; cv2.imwrite(f"{O}/crudeli.png",im); print(im.shape)
t=cv2.imread(f"{G}/chi-era-monteverde-tufo-giallo-aus-viterbo.jpg").astype(np.float32); t=np.clip((t-120)*.92+118,0,255); t*=np.array([.62,.80,1.04]); cv2.imwrite(f"{O}/tufo.jpg",t.clip(0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88])
