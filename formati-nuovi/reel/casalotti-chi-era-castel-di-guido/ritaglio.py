"""Ritagli per «Troppo formaggio» (Casalotti, Chi era?): il busto di Antonino Pio, intero e solo testa, con la mandibola separata. Stessa cornice per il pezzo e la sua mandibola."""
import cv2,numpy as np,os
G="/tmp/k/busto.jpg"; O="/home/claude/lab/casalotti/assets/img"; F=1920/1509
im=cv2.imread(G); q=lambda L:np.array([(x*F,y*F) for x,y in L],np.int32)
P=[(44,1140),(56,1212),(96,1292),(236,1414),(322,1606),(474,1766),(576,1836),(670,1866),(800,1906),(960,1936),(1200,1946),(1314,1926),(1396,1834),(1396,1722),(1440,1640),(1406,1540),(1376,1400),(1336,1286),(1226,1126),(1108,1006),(1084,962),(1166,884),(1206,784),(1232,704),(1268,644),(1306,564),(1346,484),(1338,390),(1310,296),(1206,184),(1094,132),(960,122),(816,172),(712,254),(642,346),(632,440),(632,524),(672,604),(702,694),(718,784),(744,872),(636,884),(574,956),(266,984),(124,1076)]
S=[[(120,1140),(300,1030),(620,980),(720,900),(800,960),(1000,1020),(1090,1080),(1260,1300),(1360,1560),(1330,1840),(1000,1880),(640,1800),(380,1580)],[(700,420),(760,300),(960,170),(1150,200),(1280,360),(1280,520),(1190,680),(1140,860),(980,970),(830,900),(740,700)]]
m=np.full(im.shape[:2],cv2.GC_BGD,np.uint8); cv2.fillPoly(m,[q(P)],cv2.GC_PR_FGD)
for s in S: cv2.fillPoly(m,[q(s)],cv2.GC_FGD)
cv2.grabCut(im,m,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK); r=np.where((m==1)|(m==3),255,0).astype(np.uint8)
r=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(r); r=np.where(l==1+np.argmax(s[1:,4]),255,0).astype(np.uint8); r=cv2.medianBlur(cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((21,21),np.uint8)),11)
x=np.clip((im.astype(np.float32)-128)*1.18+128+10,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*1.35,0,255); V=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
def esci(mask,box,w,nome,b=33):
    x0,y0,x1,y1=[int(v*F) for v in box]; H,W=y1-y0,x1-x0; M=np.zeros((H,W),np.uint8); I=np.zeros((H,W,3),np.float32); a,c=max(0,y0),max(0,x0); M[a-y0:,c-x0:]=mask[a:y1,c:x1][:H,:W-(c-x0)]; I[a-y0:,c-x0:]=V[a:y1,c:x1][:H,:W-(c-x0)]
    D=cv2.GaussianBlur(cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))) if b else M,(5,5),0).astype(np.float32); m2=cv2.GaussianBlur(M,(3,3),0).astype(np.float32)[...,None]/255
    o=np.dstack([I*m2+np.array([230,246,253],np.float32)*(1-m2),D]).astype(np.uint8); cv2.imwrite(f"{O}/{nome}.png",cv2.resize(o,(w,int(H*w/W)),interpolation=cv2.INTER_AREA)); print(nome,w,int(H*w/W))
# la mandibola: dalla linea della bocca al fondo della barba
J=np.zeros_like(r); cv2.fillPoly(J,[q([(726,792),(800,800),(870,792),(905,768),(960,758),(1010,768),(1048,792),(1110,806),(1200,790),(1186,850),(1150,905),(1085,955),(1010,985),(930,1008),(860,985),(790,930),(750,870)])],255); J=cv2.medianBlur(J,21); J=np.where(r>0,J,0).astype(np.uint8)
T=np.zeros_like(r); cv2.fillPoly(T,[q([(600,100),(1380,100),(1380,560),(1250,760),(1210,830),(1180,900),(1110,960),(1090,1030),(1000,1090),(880,1070),(790,990),(745,890),(700,800),(600,600)])],255); T=np.where(r>0,T,0).astype(np.uint8)
B=(10,96,1470,1960); K=(600,96,1380,1110)
esci(r,B,900,"busto"); esci(J,B,900,"busto-m",0); esci(T,K,560,"testa"); esci(J,K,560,"testa-m",0)
