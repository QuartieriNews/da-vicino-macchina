"""ritaglio.py : immagini d'archivio per «Via Francesco Daverio» (Teatrino, Monteverde), dal magazzino: il busto di Daverio al Gianicolo, Garibaldi (cromolitografia), Villa Corsini di Nino Costa, i difensori del Vascello di Matania. Due tinte, bordo di carta."""
import cv2,numpy as np,os,sys
from PIL import Image
G=sys.argv[1] if len(sys.argv)>1 else "/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/mv-daverio/assets/img"; os.makedirs(O,exist_ok=True)
def leggi(f): return cv2.cvtColor(np.array(Image.open(f"{G}/{f}").convert("RGB")),cv2.COLOR_RGB2BGR)
def due(a,scuro,chiaro,c=1.0,cl=1.6):
    g=cv2.createCLAHE(cl,(6,6)).apply(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)).astype(np.float32)/255; lo,hi=np.percentile(g,1),np.percentile(g,99); g=np.clip((g-lo)/(hi-lo),0,1)[...,None]**c
    return np.clip(np.array(scuro[::-1],np.float32)*(1-g)+np.array(chiaro[::-1],np.float32)*g,0,255).astype(np.uint8)
def ritaglia(a,P,er,giri=5,sotto=False):
    m=np.full(a.shape[:2],cv2.GC_BGD,np.uint8); q=np.array(P,np.int32); cv2.fillPoly(m,[q],cv2.GC_PR_FGD); e=np.zeros_like(m); cv2.fillPoly(e,[q],255); e=cv2.erode(e,np.ones((er,er),np.uint8)); m[e>0]=cv2.GC_FGD
    cv2.grabCut(a,m,None,np.zeros((1,65)),np.zeros((1,65)),giri,cv2.GC_INIT_WITH_MASK); f=np.where((m==1)|(m==3),255,0).astype(np.uint8); f=cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)); n,l,st,_=cv2.connectedComponentsWithStats(f); f=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8)
    ff=np.zeros_like(f); cn,_=cv2.findContours(f,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); cv2.drawContours(ff,cn,-1,255,-1); return cv2.GaussianBlur(ff,(5,5),0)
def carta(a,f,nome,bordo=25,taglia_sotto=False):
    pad=34; A=cv2.copyMakeBorder(a,pad,0 if taglia_sotto else pad,pad,pad,cv2.BORDER_CONSTANT); M=cv2.copyMakeBorder(f,pad,0 if taglia_sotto else pad,pad,pad,cv2.BORDER_CONSTANT); D=cv2.GaussianBlur(cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(bordo,bordo))),(3,3),0); k=(M/255.)[...,None]; o=(A*k+np.full_like(A,(230,246,253))*(1-k)).astype(np.uint8); o=np.dstack([o,D]); ys,xs=np.where(D>20); cv2.imwrite(f"{O}/{nome}.png",o[ys.min():ys.max()+1,xs.min():xs.max()+1]); print(nome,o[ys.min():ys.max()+1,xs.min():xs.max()+1].shape)
# il busto
a=leggi("chi-era-monteverde-22-francesco-daverio.jpg"); a=cv2.resize(a,(960,1280),interpolation=cv2.INTER_AREA)
P=[(400,40),(450,18),(520,20),(560,110),(590,130),(605,200),(580,250),(565,330),(600,370),(622,400),(608,520),(560,565),(612,595),(600,650),(560,700),(566,1200),(600,1235),(300,1235),(330,1200),(330,700),(290,650),(284,610),(330,580),(306,500),(292,380),(360,350),(390,320),(380,230),(340,190),(350,140),(385,120)]
f=ritaglia(a,P,45); carta(due(a,(52,40,58),(252,242,222),.95),f,"busto",21)
# Garibaldi
a=leggi("quiz-ov-p4-garibaldi.jpg"); a=cv2.resize(a,None,fx=1.3,fy=1.3,interpolation=cv2.INTER_CUBIC); s=1.3
P=[(x*s,y*s) for x,y in [(330,215),(400,205),(480,230),(525,300),(540,420),(535,525),(560,640),(626,662),(722,715),(722,980),(40,980),(60,800),(110,740),(200,690),(180,640),(195,560),(185,500),(212,430),(205,340),(240,250)]]
f=ritaglia(a,P,41); g=due(a,(58,26,34),(255,226,190),.85); carta(g,f,"garibaldi",23,True)
# Villa Corsini e il Vascello: cartoline
a=leggi("chi-era-monteverde-villa-corsini-a-roma-nel-1849.jpg"); a=a[8:-8,8:-8]; a=cv2.resize(a,None,fx=2.2,fy=2.2,interpolation=cv2.INTER_CUBIC); cv2.imwrite(f"{O}/corsini.jpg",due(a,(50,30,44),(252,232,200),.9,1.2),[1,90]); print("corsini",a.shape)
a=leggi("chi-era-monteverde-giacomo-medici-difende-dal-vascello-la-repubblica-romana.jpg"); a=cv2.resize(a,(1200,873),interpolation=cv2.INTER_AREA); cv2.imwrite(f"{O}/vascello.jpg",due(a,(44,28,46),(250,228,190),.95,1.2),[1,90])
