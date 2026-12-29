"""ritaglio.py : le due foto di Kabul nel 1966 (magazzino, immagini/vip-kabul-1966-*.jpg, wilford peloquin, CC BY 2.0), ritagliate e virate in seppia. Rifatto il 29/12."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/cs-humaira/assets/img"; os.makedirs(O,exist_ok=True)
for f,(x,y,w,h),n in (("vip-kabul-1966-01.jpg",(330,110,860,790),"kab1"),("vip-kabul-1966-02.jpg",(90,190,1090,668),"kab2")):
    a=cv2.imread(f"{G}/{f}")[y:y+h,x:x+w]; g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; g=np.clip((g-.04)/.92,0,1)[...,None]
    cv2.imwrite(f"{O}/{n}.jpg",np.clip(np.array([20,32,44],np.float32)*(1-g)+np.array([200,226,240],np.float32)*g,0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,92])
