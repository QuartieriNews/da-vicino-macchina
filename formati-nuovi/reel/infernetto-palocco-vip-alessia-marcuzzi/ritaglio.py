"""ritaglio.py : due foto vere di Casal Palocco per «Marcuzzi contro Moretti» (Commons; nel magazzino: immagini/vip-infernetto-palocco-*.jpg). Le persone sono solo burattini."""
import cv2,numpy as np,os,sys
G=sys.argv[1] if len(sys.argv)>1 else "/home/claude/lab/wm"; O="/home/claude/lab/ip-marcuzzi/assets/img"; os.makedirs(O,exist_ok=True)
def vivo(im,c=1.12,s=1.18,l=4):
    x=np.clip((im.astype(np.float32)-128)*c+128+l,0,255).astype(np.uint8); h=cv2.cvtColor(x,cv2.COLOR_BGR2HSV).astype(np.float32); h[...,1]=np.clip(h[...,1]*s,0,255); return cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR)
f=f"{G}/p-metro-drive-in-1920.jpg"; a=cv2.imread(f if os.path.exists(f) else f"{G}/p-metro-drive-in.jpg"); k=a.shape[1]/1280; c=a[int(90*k):int(435*k),int(520*k):int(1080*k)]
cv2.imwrite(f"{O}/drivein.jpg",cv2.resize(vivo(c),(1500,int(1500*c.shape[0]/c.shape[1])),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_JPEG_QUALITY,90])
b=cv2.imread(f"{G}/p-casal-palocco.jpg"); cv2.imwrite(f"{O}/viale.jpg",vivo(b,1.08,1.15,14)[40:600,0:1180],[cv2.IMWRITE_JPEG_QUALITY,90])
