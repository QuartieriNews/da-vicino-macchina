"""La foto vera di Nobile con Titina (Seattle, 27 giugno 1926, MOHAI, pubblico dominio) stampata a due tinte calde."""
import cv2,numpy as np,os
O="/home/claude/lab/pr-nobile/assets/img/"; os.makedirs(O,exist_ok=True)
a=cv2.imread("/tmp/k/vip-prati-umberto-nobile-titina-1926.jpg")
a=a[8:,8:-12]; a=cv2.resize(a,None,fx=2.2,fy=2.2,interpolation=cv2.INTER_CUBIC); a=cv2.addWeighted(a,1.5,cv2.GaussianBlur(a,(0,0),3),-.5,0)
h=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; h=np.clip((h-.05)/.80,0,1)**.86
P=np.array([(34,20,40),(92,58,56),(176,128,92),(236,204,150),(253,242,214)],np.float32)[:,::-1]; x=np.linspace(0,1,5)
s=np.dstack([np.interp(h,x,P[:,i]) for i in range(3)]); cv2.imwrite(O+"foto.jpg",np.clip(s,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,90]); print(s.shape)
