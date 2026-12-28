"""ritaglio.py : due foto del magazzino per «La scuola tra le pecore» (immagini/quiz-marconi-pecore.jpg, solo le pecore, senza le persone; immagini/quiz-trieste-salario-nemi.jpg)."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/st-pecore/assets/img"; os.makedirs(O,exist_ok=True)
def vivo(im,c=1.12,s=1.22,l=6):
    x=np.clip((im.astype(np.float32)-128)*c+128+l,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
a=cv2.imread(f"{G}/quiz-marconi-pecore.jpg"); H,W=a.shape[:2]; print(W,H); c=a[int(H*.245):int(H*.60),int(W*.468):W]; cv2.imwrite(f"{O}/gregge.jpg",cv2.resize(vivo(c),(1100,int(1100*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_JPEG_QUALITY,90])
b=cv2.imread(f"{G}/quiz-trieste-salario-nemi.jpg"); H,W=b.shape[:2]; print(W,H); c=b[int(H*.05):int(H*.80),:]; cv2.imwrite(f"{O}/nemi.jpg",cv2.resize(vivo(c,1.1,1.25,4),(1400,int(1400*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_JPEG_QUALITY,90])
