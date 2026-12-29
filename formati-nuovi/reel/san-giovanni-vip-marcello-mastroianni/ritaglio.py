"""ritaglio.py : foto per «Mastroianni» (Teatrino, San Giovanni). Immagini dal magazzino, cartella immagini: ritaglio 408x440 e due tinte. Rifatto il 29/12 (la prima volta non era stato salvato)."""
import cv2,numpy as np,os,shutil
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/sg-mastroianni/assets/img"; os.makedirs(O,exist_ok=True); N="vip-san-giovanni-"
def tinta(f,box,scuro,nome,c=1.0):
    a=cv2.imread(f"{G}/{N}{f}.jpg"); x0,y0,w=box; h=int(w*440/408); a=a[max(0,y0):y0+h,x0:x0+w]; g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    lo,hi=np.percentile(g,1),np.percentile(g,99); g=np.clip((g-lo)/(hi-lo),0,1)**c; g=g[...,None]; d=np.array(scuro[::-1],np.float32); k=np.array([222,240,250],np.float32)
    cv2.imwrite(f"{O}/{nome}.jpg",cv2.resize(np.clip(d*(1-g)+k*g,0,255).astype(np.uint8),(816,880),interpolation=cv2.INTER_AREA if w>816 else cv2.INTER_CUBIC),[cv2.IMWRITE_JPEG_QUALITY,92])
tinta("marcello-mastroianni-1961",(190,370,650),(46,24,36),"mastro",.95); tinta("silvana-mangano-1953",(112,2,304),(22,52,48),"mangano"); tinta("paul-newman-1958",(60,0,410),(28,40,52),"newman"); tinta("federico-fellini-1965",(180,0,560),(44,30,20),"fellini")
shutil.copy(f"{G}/{N}marcello-mastroianni-1961-ritaglio.png",f"{O}/uomo.png")
