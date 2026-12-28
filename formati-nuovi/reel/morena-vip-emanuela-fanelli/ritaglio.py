"""ritaglio.py : due foto del magazzino per «La maestra con due David» (immagini/quiz-marconi-telefono.jpg, il telefono; immagini/vip-una-sala-teatrale-01.jpg, la sala con il sipario)."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/morena-vip-emanuela-fanelli/assets/img"; os.makedirs(O,exist_ok=True)
def vivo(im,c=1.12,s=1.22,l=6):
    x=np.clip((im.astype(np.float32)-128)*c+128+l,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
a=cv2.imread(f"{G}/quiz-marconi-telefono.jpg"); H,W=a.shape[:2]; c=a[int(H*.055):int(H*.785),int(W*.06):int(W*.935)]; cv2.imwrite(f"{O}/telefono.jpg",cv2.resize(vivo(c,1.5,1.25,70),(1000,int(1000*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_JPEG_QUALITY,90])
b=cv2.imread(f"{G}/vip-una-sala-teatrale-01.jpg"); H,W=b.shape[:2]; c=b[0:int(H*.80),int(W*.10):int(W*.98)]; cv2.imwrite(f"{O}/sala.jpg",cv2.resize(vivo(c,1.08,1.15,4),(1500,int(1500*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_JPEG_QUALITY,90])
