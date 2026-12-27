import cv2,numpy as np,os
M="/home/claude/wm/img/"; O="/home/claude/lab/rn-castello/assets/img/"; os.makedirs(O,exist_ok=True)
def tinta(a,c1,c2,g=1.0):
    y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g; c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32)
    return c1*(1-y[...,None])+c2*y[...,None]
def scrivi(a,k,n,b=21):
    kk=cv2.GaussianBlur(k,(0,0),1.2)/255.; bo=cv2.GaussianBlur(cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b))),(0,0),1.6)
    c=np.zeros((*a.shape[:2],4),np.float32); c[...,:3]=a*kk[...,None]+np.array([230,246,253])*(1-kk[...,None]); c[...,3]=bo; cv2.imwrite(O+n,c.astype(np.uint8)); print(n,a.shape)
# il quadro intero, senza bordo nero (Met, CC0)
q4=M+"quadro4k.jpg"; big=os.path.exists(q4) and os.path.getsize(q4)>100000
a=cv2.imread(q4 if big else M+"cr-view-of-la-crescenza-claude-lorrain.jpg"); s=a.shape[1]/1920; print("quadro",a.shape)
b=a[int(22*s):int(1262*s),int(26*s):int(1896*s)]; b=cv2.resize(b,(1500,int(1500*b.shape[0]/b.shape[1])),interpolation=cv2.INTER_AREA); b=np.clip(b.astype(np.float32)*1.12+8,0,255).astype(np.uint8)
cv2.imwrite(O+"quadro.jpg",b,[cv2.IMWRITE_JPEG_QUALITY,90]); print(b.shape)
# il castello dentro il quadro
c=a[int(585*s):int(825*s),int(880*s):int(1260*s)]; c=cv2.resize(c,(1140,720),interpolation=cv2.INTER_LANCZOS4); c=np.clip(c.astype(np.float32)*1.12+8,0,255).astype(np.uint8); cv2.imwrite(O+"dettaglio.jpg",c,[cv2.IMWRITE_JPEG_QUALITY,92])
# il castello oggi (F. Orsini, CC BY-SA 4.0)
a=cv2.imread(M+"cr-castello-di-torcrescenza-edera.jpg"); a=cv2.resize(a,(1920,1300),interpolation=cv2.INTER_LANCZOS4)
p=[(26,488),(180,402),(284,442),(268,466),(418,472),(420,424),(400,410),(500,354),(602,398),(588,424),(700,372),(736,370),(738,356),(766,358),(768,386),(868,420),(920,402),(1160,408),(1168,384),(1284,386),(1288,452),(1330,450),(1420,456),(1478,474),(1502,476),(1514,490),(1512,548),(1504,560),(1494,650),(1482,720),(1466,900),(1452,1000),(1462,1120),(1270,1180),(900,1200),(420,1170),(26,1120)]
k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array(p,int)],255); x0,y0,x1,y1=0,330,1545,1215
scrivi(np.clip(a[y0:y1,x0:x1].astype(np.float32)*1.10+6,0,255),k[y0:y1,x0:x1],"castello.png",23)
# lo stesso, solo le due torri e il corpo, per il confronto
c=a[330:1050,60:1600]; cv2.imwrite(O+"oggi.jpg",np.clip(cv2.resize(c,(1155,540),interpolation=cv2.INTER_AREA).astype(np.float32)*1.08+5,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90])
# Claude Lorrain, incisione del 1777 (Rijksmuseum, CC0)
a=cv2.imread(M+"cr-ritratto-di-claude-lorrain.jpg"); k=np.zeros(a.shape[:2],np.uint8); cv2.ellipse(k,(640,728),(440,570),0,0,360,255,-1); x0,y0,x1,y1=180,138,1100,1318
t=tinta(a[y0:y1,x0:x1],(48,26,34),(252,226,184),.8); z=.62; scrivi(cv2.resize(t,None,fx=z,fy=z,interpolation=cv2.INTER_AREA),cv2.resize(k[y0:y1,x0:x1],None,fx=z,fy=z),"claude.png",19)
# la stampa del 1775 dal suo disegno (Rijksmuseum, CC0)
a=cv2.imread(M+"cr-castello-tor-crescenza-stampa-rijksmuseum.jpg"); b=a[45:1380,70:1850]; b=cv2.resize(b,(1200,900),interpolation=cv2.INTER_AREA); cv2.imwrite(O+"stampa.jpg",tinta(b,(70,38,34),(252,232,192),.95).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,88])
