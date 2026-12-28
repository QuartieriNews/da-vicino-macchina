import cv2,numpy as np,os
M="/home/claude/da-vicino-materiali/immagini/vip-"; O="/home/claude/lab/ts-demauro/assets/img/"; os.makedirs(O,exist_ok=True)
def due(f,c1,c2,n,box=None,z=1.,g=.85,q=88):
    a=cv2.imread(f); a=a if box is None else a[box[1]:box[3],box[0]:box[2]]; y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; lo,hi=np.percentile(y,2),np.percentile(y,97); y=np.clip((y-lo)/(hi-lo),0,1)**g
    c1,c2=np.array(c1[::-1],np.float32),np.array(c2[::-1],np.float32); b=c1*(1-y[...,None])+c2*y[...,None]; b=cv2.resize(b,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_CUBIC); cv2.imwrite(O+n,np.clip(b,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,q]); print(n,b.shape)
# Tullio De Mauro a Trento, 2007 (Andrea Caranti, CC BY-SA 3.0)
due(M+"trieste-salario-tullio-de-mauro-trento-2007.jpg",(34,46,84),(255,236,204),"demauro.jpg",(60,0,1220,1280),.62,.80)
# il liceo Giulio Cesare (Blackcat, CC BY-SA 4.0): facciata senza le auto
due(M+"liceo-giulio-cesare-01.jpg",(58,54,92),(255,238,206),"liceo.jpg",(30,60,1180,735),1.15,.9)
# la Sapienza (Gongora, CC BY-SA 4.0)
due(M+"la-sapienza-02.jpg",(60,40,70),(255,226,170),"sapienza.jpg",(0,120,1040,760),1.2,.9)
