"""Il panorama vero da Monte Mario (Fabio Poggi, CC BY 3.0, magazzino) stampato a due tinte: sera d'inverno e giorno."""
import cv2,numpy as np
a=cv2.imread("/tmp/k/scritto-qui-primavalle-monte-mario-panorama-di-roma-da-monte-mario.jpg"); O="/home/claude/lab/balduina/assets/img/"
a=cv2.convertScaleAbs(a,alpha=1.12,beta=-6); h=cv2.cvtColor(cv2.bilateralFilter(a,9,40,9),cv2.COLOR_BGR2GRAY).astype(np.float32)/255; h=np.clip((h-.08)/.84,0,1)
def tinta(P): P=np.array(P,np.float32)[:,::-1]; x=np.linspace(0,1,len(P)); return np.dstack([np.interp(h,x,P[:,i]) for i in range(3)])
s=tinta([(24,26,58),(58,70,124),(150,130,160),(246,190,140),(255,232,196)]); s=.82*s+.18*a
cv2.imwrite(O+"roma.jpg",cv2.resize(np.clip(s,0,255).astype(np.uint8),(1500,1000),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
