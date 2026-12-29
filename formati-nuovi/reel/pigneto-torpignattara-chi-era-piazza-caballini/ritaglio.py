"""pt-ritaglio.py : ritagli di carta per «Piazza Caballini» (Teatrino, Pigneto Torpignattara). Immagini dal magazzino, cartella immagini."""
import cv2,numpy as np,os,sys,glob
G=sys.argv[1] if len(sys.argv)>1 else "/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/pt-caballini/assets/img"; os.makedirs(O,exist_ok=True)
def tinta(im,scuro,chiaro):
    k=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; k=np.clip((k-.06)/.86,0,1)[...,None]; return (np.array(scuro[::-1],np.float32)*(1-k)+np.array(chiaro[::-1],np.float32)*k).astype(np.uint8)
def carta(im,m,pad=26,b=25,w=None,piede=False):
    H,W=im.shape[:2]; I=np.zeros((H+2*pad,W+2*pad,3),np.float32); I[pad:pad+H,pad:pad+W]=im; M=np.zeros((H+2*pad,W+2*pad),np.uint8); M[pad:pad+H,pad:pad+W]=m
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); D=cv2.GaussianBlur(cv2.dilate(M,k),(5,5),0).astype(np.float32)/255; m2=cv2.GaussianBlur(M,(3,3),0).astype(np.float32)[...,None]/255
    out=np.dstack([I*m2+np.array([230,246,253],np.float32)*(1-m2),D*255]).astype(np.uint8)
    if piede: out=out[:pad+H]
    ys,xs=np.where(out[...,3]>20); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    return cv2.resize(out,(w,int(out.shape[0]*w/out.shape[1])),interpolation=cv2.INTER_AREA) if w else out
# Porta Maggiore (Du Perac): via il cielo e la didascalia
p=cv2.imread(f"{G}/chi-era-centocelle-roma-porta-maggiore-incisione-etienne-du-prac.jpg"); m=np.zeros(p.shape[:2],np.uint8)
cv2.fillPoly(m,[np.array([(30,288),(284,288),(284,212),(290,200),(288,142),(298,46),(992,58),(992,140),(998,200),(1002,262),(1016,290),(1140,280),(1250,290),(1250,624),(30,624)],np.int32)],255)
cv2.imwrite(f"{O}/porta.png",carta(tinta(p,(96,44,34),(250,226,178)),m,b=17,piede=True))
# Biblioteca Vaticana (Anderson), solo la foto, seppia calda
v=cv2.imread(f"{G}/chi-era-primavalle-roma-biblioteca-vaticana-anderson-lccn91783868.jpg"); v=v[95:1370,75:1790]; cv2.imwrite(f"{O}/vaticana.jpg",tinta(v,(58,26,30),(255,230,184)),[cv2.IMWRITE_JPEG_QUALITY,90])
# ritratto di Clemente XI e Galleria Lapidaria di oggi
for f,n in (("chi-era-pigneto-torpignattara-clemente-xi.jpg","clemente"),("chi-era-pigneto-torpignattara-galleria-lapidaria.jpg","lapidaria")):
    if os.path.exists(f"{G}/{f}"):
        i=cv2.imread(f"{G}/{f}"); i=np.clip((i.astype(np.float32)-128)*1.08+134,0,255).astype(np.uint8); cv2.imwrite(f"{O}/{n}.jpg",i,[cv2.IMWRITE_JPEG_QUALITY,90])
for z in sorted(glob.glob(O+"/*")): print(os.path.basename(z),cv2.imread(z,-1).shape)
