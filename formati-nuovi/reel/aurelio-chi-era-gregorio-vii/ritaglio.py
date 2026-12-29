"""au-gregorio-ritaglio.py : ritagli per «Chi era Gregorio VII?» (Teatrino, Aurelio). Immagini dal magazzino, cartella immagini."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini/chi-era-aurelio-"; O="/home/claude/lab/au-gregorio/assets/img"; os.makedirs(O,exist_ok=True)
def carta(im,m,pad=30,b=29,piede=False,w=None):
    H,W=im.shape[:2]; I=np.zeros((H+2*pad,W+2*pad,3),np.float32); I[pad:pad+H,pad:pad+W]=im; M=np.zeros((H+2*pad,W+2*pad),np.uint8); M[pad:pad+H,pad:pad+W]=m
    k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(b,b)); D=cv2.GaussianBlur(cv2.dilate(M,k),(5,5),0).astype(np.float32)/255; m2=cv2.GaussianBlur(M,(5,5),0).astype(np.float32)[...,None]/255
    out=np.dstack([I*m2+np.array([230,246,253],np.float32)*(1-m2),D*255]).astype(np.uint8)
    if piede: out=out[:np.where(M>0)[0].max()+1]
    ys,xs=np.where(out[...,3]>20); out=out[ys.min():ys.max()+1,xs.min():xs.max()+1]
    return cv2.resize(out,(w,int(out.shape[0]*w/out.shape[1])),interpolation=cv2.INTER_AREA) if w else out
def poli(sh,L):
    m=np.zeros(sh[:2],np.uint8); cv2.fillPoly(m,[np.array(L,np.int32)],255); return cv2.GaussianBlur(m,(0,0),4)
def tinta(im,zone,base,scuro=(44,26,42)):
    """incisione a due tinte: il bianco prende il colore della zona, il nero resta inchiostro"""
    y=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32); y=np.clip((y-70)/(205-70),0,1)[...,None]; c=np.zeros(im.shape,np.float32)+np.array(base[::-1],np.float32)
    for m,col in zone: a=m.astype(np.float32)[...,None]/255; c=c*(1-a)+np.array(col[::-1],np.float32)*a
    return (np.array(scuro,np.float32)*(1-y)+c*y).astype(np.uint8)
def liscia(m): return (cv2.GaussianBlur(m,(0,0),5)>127).astype(np.uint8)*255
# il papa: incisione di Cavalieri
a=cv2.imread(G+"gregorius-vii-gregorio-vii.jpg"); s=1160/357; q=lambda L:[((x-154)*s+200,(y-3)*s+330) for x,y in L]
F=q([(393,13),(400,22),(410,42),(419,90),(414,135),(410,160),(405,168),(404,182),(427,225),(470,268),(494,294),(505,330),(505,463),(167,463),(167,400),(190,363),(215,318),(250,278),(290,250),(318,238),(329,215),(308,208),(298,188),(285,166),(290,142),(291,100),(309,64),(343,30)])
m=liscia(poli(a.shape,F)); robe=q([(322,236),(400,226),(427,225),(470,268),(505,330),(505,463),(167,463),(167,400),(215,318),(290,250)]); mani=q([(262,350),(290,350),(335,415),(330,455),(245,455),(240,420),(250,385)]); viso=q([(292,140),(300,132),(372,138),(385,190),(385,236),(326,240),(328,215),(300,195),(285,166)]); corona=q([(291,102),(345,98),(418,150),(410,160),(350,130),(291,138)])
z=[(poli(a.shape,robe),(214,72,52)),(poli(a.shape,mani),(243,205,170)),(poli(a.shape,viso),(243,205,170)),(poli(a.shape,corona),(243,183,59))]
cv2.imwrite(O+"/papa.png",carta(tinta(a,z,(253,242,214)),m,piede=True,w=900))
# il re che aspetta: silografia del libro di Foxe
b=cv2.imread(G+"henry-iv-the-holy-roman-emperor-waiting-for-3-days-in-canossa.jpg"); b=cv2.resize(b,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); s=500/233*2; q=lambda L:[((x-882)*s+1120,(y-3)*s+760) for x,y in L]
F=q([(1045,17),(1051,30),(1064,58),(1060,80),(1056,102),(1073,134),(1084,180),(1076,250),(1077,380),(1074,432),(1044,438),(1045,482),(1015,494),(988,487),(1008,470),(1005,442),(974,442),(972,466),(936,480),(908,472),(936,452),(926,430),(933,360),(926,280),(928,235),(938,200),(944,172),(942,146),(963,143),(976,158),(984,115),(991,85),(997,45),(1025,26)])
m=liscia(poli(b.shape,F)); manto=q([(1000,120),(1050,100),(1084,180),(1077,432),(926,430),(928,235),(944,205),(985,190)]); pelle=q([(992,70),(1010,75),(1012,100),(995,110)]); mano=q([(942,144),(965,143),(985,190),(970,195),(945,175)]); piedi=q([(905,442),(1048,438),(1048,496),(905,484)]); cor=q([(995,20),(1066,20),(1062,80),(998,72)])
z=[(poli(b.shape,manto),(74,120,170)),(poli(b.shape,pelle),(243,205,170)),(poli(b.shape,mano),(243,205,170)),(poli(b.shape,piedi),(243,205,170)),(poli(b.shape,cor),(243,183,59))]
cv2.imwrite(O+"/re.png",carta(tinta(b,z,(250,236,210)),m,b=37,w=560))
# la via oggi, senza le targhe delle auto
c=cv2.imread(G+"via-san-gregorio-vii-roma.jpg")[620:1560]; x=np.clip((c.astype(np.float32)-128)*1.08+140,0,255).astype(np.uint8); cv2.imwrite(O+"/via.jpg",cv2.resize(x,(1100,int(1100*x.shape[0]/x.shape[1])),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,88])
