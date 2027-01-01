"""ritaglio.py : due immagini del magazzino per «Ciccio Ingrassia»: la foto della coppia (tinta calda) e la targa vera (raddrizzata e ritagliata)."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/piet-ciccio/assets/img"; os.makedirs(O,exist_ok=True)
a=cv2.imread(f"{G}/vip-franco-franchi-e-ciccio-ingrassia-01.jpg",0); H,W=a.shape; a=a[int(H*.07):int(H*.97),int(W*.02):int(W*.98)]; a=cv2.resize(a,None,fx=2.0,fy=2.0,interpolation=cv2.INTER_CUBIC); a=cv2.GaussianBlur(a,(0,0),1.1)
v=a.astype(np.float32)[...,None]/255; c0=np.array([44,24,34],np.float32); c1=np.array([206,236,253],np.float32); cv2.imwrite(f"{O}/coppia.jpg",(c0+(c1-c0)*v).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,91])
b=cv2.imread(f"{G}/vip-targa-ciccio-ingrassia-monti-tiburtini-01.jpg"); H,W=b.shape[:2]; print(W,H); k=W/600
p=np.float32([[40,40],[578,51],[535,412],[57,411]])*k; w,h=1080,760; M=cv2.getPerspectiveTransform(p,np.float32([[0,0],[w,0],[w,h],[0,h]])); t=cv2.warpPerspective(b,M,(w,h),flags=cv2.INTER_CUBIC); cv2.imwrite(f"{O}/targa.jpg",t,[cv2.IMWRITE_JPEG_QUALITY,92])
