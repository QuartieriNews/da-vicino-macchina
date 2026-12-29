"""ritaglio.py : immagini per «Via Suor Celestina Donati» (Teatrino, Primavalle), dal magazzino: Firenze dall'alto (Brogi), le navi di Livorno (Gambogi), l'incisione di Porta Furba (Mancastroppa). Cielo tolto, due tinte, bordo di carta."""
import cv2,numpy as np,os
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/pr-donati/assets/img"; os.makedirs(O,exist_ok=True)
def due(a,scuro,chiaro,c=1.0):
    g=cv2.createCLAHE(2.0,(8,8)).apply(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)).astype(np.float32)/255; lo,hi=np.percentile(g,1),np.percentile(g,99); g=np.clip((g-lo)/(hi-lo),0,1)[...,None]**c
    return np.clip(np.array(scuro[::-1],np.float32)*(1-g)+np.array(chiaro[::-1],np.float32)*g,0,255).astype(np.uint8)
def bordo(rgb,m,f,b=12):
    m=cv2.GaussianBlur(m,(5,5),0); d=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*b+1,2*b+1))),(3,3),0); k=(m/255.)[...,None]; o=(rgb*k+np.full_like(rgb,(230,246,253))*(1-k)).astype(np.uint8); cv2.imwrite(f,np.dstack([o,d]))
def piena(m):
    n,l,s,_=cv2.connectedComponentsWithStats(m); q=np.zeros_like(m); q[l==1+np.argmax(s[1:,4])]=255; return q
# Firenze: si taglia il cartoncino, poi il cielo sopra il profilo della citta' (tetti, cupola, torre)
a=cv2.imread(f"{G}/chi-era-primavalle-firenze-brogi-duomo-palazzo-vecchio.jpg"); a=a[70:1130,95:1820]; H,W=a.shape[:2]; g=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(5,5),0)
P=[[0,.52],[.055,.52],[.062,.27],[.075,.262],[.095,.27],[.103,.45],[.118,.45],[.128,.33],[.150,.27],[.163,.255],[.168,.205],[.174,.205],[.180,.255],[.200,.28],[.222,.34],[.232,.44],[.30,.46],[.40,.45],[.41,.435],[.50,.435],[.515,.46],[.70,.46],[.704,.36],[.710,.33],[.716,.36],[.722,.46],[.735,.46],[.737,.39],[.753,.39],[.756,.46],[.865,.46],[.868,.43],[.914,.42],[.914,.27],[.924,.26],[.924,.19],[.934,.165],[.944,.19],[.945,.26],[.955,.27],[.952,.42],[1,.42],[1,1],[0,1]]
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[(np.array(P)*[W,H]).astype(np.int32)],255); bordo(due(a,(92,40,34),(255,232,186),.9),m,f"{O}/firenze.png",9)
# Livorno: le navi e il mare, colori del quadro un po' piu' caldi
a=cv2.imread(f"{G}/chi-era-primavalle-livorno-navi-gambogi-1894.jpg"); H,W=a.shape[:2]; a=a[:int(H*.95),int(W*.02):int(W*.98)]; H,W=a.shape[:2]; cv2.imwrite(f"{O}/livorno.jpg",cv2.convertScaleAbs(a,alpha=1.06,beta=6),[1,88])
# Porta Furba: via il cielo (chiaro) dall'incisione, anche dentro gli archi
a=cv2.imread(f"{G}/chi-era-primavalle-porta-furba-mancastroppa.jpg"); H,W=a.shape[:2]; a=a[int(H*.005):int(H*.985),int(W*.01):int(W*.99)]; H,W=a.shape[:2]
P=[[0,.66],[.10,.655],[.10,.26],[.14,.16],[.14,.0],[.225,.0],[.24,.02],[.31,.03],[.32,.24],[.36,.265],[.40,.235],[.52,.255],[.55,.30],[.59,.33],[.62,.30],[.66,.295],[.72,.33],[.765,.375],[.765,.445],[1,.445],[1,1],[0,1]]
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[(np.array(P)*[W,H]).astype(np.int32)],255); bordo(due(a,(38,34,58),(226,214,190),.85),m,f"{O}/furba.png",9)
for n in("firenze.png","furba.png"): 
    q=cv2.imread(f"{O}/{n}",-1); h,w=q.shape[:2]; k=min(1,1700/w); q=cv2.resize(q,(int(w*k),int(h*k)),interpolation=cv2.INTER_AREA); cv2.imwrite(f"{O}/{n}",q); print(n,q.shape)
