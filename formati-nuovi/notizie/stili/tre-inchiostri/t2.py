from gente import *
from PIL import ImageFont
r=random.Random(9)
onda=lambda x,y0:y0+13*math.sin((x-90)/190)
s='<defs>'+f'<linearGradient id="notte" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c("violet")}"/><stop offset=".22" stop-color="{c("violet")}"/><stop offset=".40" stop-color="{c("plum")}"/></linearGradient>'
s+=f'<linearGradient id="giu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{m("V",.55)}"/><stop offset="1" stop-color="{m("V",0)}"/></linearGradient>'
s+=f'<radialGradient id="alone"><stop offset="0" stop-color="{m("G",.5)}"/><stop offset="1" stop-color="{m("G",0)}"/></radialGradient>'
s+=f'<linearGradient id="luce" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c("yellow")}"/><stop offset="1" stop-color="{c("vio2")}"/></linearGradient>'
s+='<filter id="mano" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency=".022" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="5" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
s+=R(0,0,1080,1920,'url(#notte)'); sc=''
for i in range(46): sc+=E(r.uniform(0,1080),r.choice([r.uniform(0,195),r.uniform(0,195),r.uniform(285,315)]),*(2*[r.choice([1.6,2.2,3.2])]),'yel2')
# case del Quarticciolo intorno, con le finestre accese
for x,y,w in ((-60,540,96),(1046,520,120)):
    sc+=R(x,y,w,900,'ink')+R(x-8,y-12,w+16,14,'plum')
    for j in range(3):
        for i in range(int(w//46)): sc+=R(x+16+i*46,y+24+j*56,22,32,'yellow' if r.random()<.45 else 'violet',2)
# --- edificio in spaccato
X0,X1=34,1046
tetto=lambda x:632-46*((x-X0)/(X1-X0))**1.4-10*math.sin((x-X0)/170)
XS=[X0+i*(X1-X0)/50 for i in range(51)]
sag='M'+'L'.join(f'{x:.0f} {tetto(x):.1f}' for x in XS)
sc+=P(sag+f'L{X1+18} 1540H{X0-18}Z','ink')
int_='M'+'L'.join(f'{x:.0f} {tetto(x)+26:.1f}' for x in XS)+f'L{X1-6} 1520H{X0+6}Z'
sc+=P(int_,'yel2'); s=s.replace('</defs>',f'<clipPath id="ci"><path d="{int_}"/></clipPath></defs>')
Y1,Y2,Y3=872,1186,1440         # i tre piani dei tavoli
g=''
g+=P(int_,'yel2')+scaffale(64,672,300,190,2,1)+scaffale(392,662,300,200,2,2)+scaffale(720,644,300,218,2,3)
g+=R(30,960,1030,600,'crema')+scaffale(56,1012,480,176,2,4)+scaffale(560,1012,470,176,2,5)+R(30,1188,1030,360,'peachy' if 'peachy' in C else 'pink2')
g+=f'<path class="mx" d="{sag}L{X1} 720H{X0}Z" fill="url(#giu)"/>'+R(30,960,1030,110,'url(#giu)',0,'class="mx"')
lampade=[(150,1),(335,1),(520,1),(705,1),(890,1)]
for x,_ in lampade: g+=L(f'M{x} {tetto(x)+20:.0f}V706','ink',4)+f'<ellipse class="mx" cx="{x}" cy="770" rx="150" ry="120" fill="url(#alone)"/>'+P(f'M{x-34} 726C{x-30} 698 {x+30} 698 {x+34} 726Z','coral')+E(x,727,15,7,'paper')
for x in (110,300,490,680,870,1000): g+=L(f'M{x} 980V1022','ink',4)+f'<ellipse class="mx" cx="{x}" cy="1090" rx="150" ry="120" fill="url(#alone)"/>'+P(f'M{x-32} 1042C{x-28} 1016 {x+28} 1016 {x+32} 1042Z','violet')+E(x,1043,14,6.5,'paper')
def tavolo(y,col,alt,gambe='wood3'): return R(40,y+4,1000,14,'wood',5)+R(40,y+4,1000,4,'yel2',3)+R(52,y+18,976,alt,col)+R(52,y+18,976,12,m('V',.45),0,'class="mx"')
def riga(y,sz,L_,x0=86,passo=82.4):
    o=''; k=0
    for i,q in enumerate(L_):
        x=x0+i*passo
        if q is None: o+=vuoto(x,y,sz,'coral')
        else: o+=persona(x,y+r.uniform(-3,2),sz,tilt=r.uniform(-7,7),rx=r.choice([22,23,24,25]),ry=r.choice([26,28,30]),**q); 
        k+=1
    return o,k
d=lambda *a,**k:dict(zip(('pelle','cap','cc','ab','prop','pc'),a))|k
A=[d('p1','calvo','lilac','violet','libro','coral',occ=2,barba=2),d('p2','ricci','ink','yellow','pc'),d('p1','lungo','orange','vio2','libro','yellow'),d('p3','corto','ink','coral','scrive',extra='righe'),
   d('p1','chignon','brick2','lilac','guancia','plum',occ=1),d('p4','ricci','ink','orange','libro','violet'),d('p1','corto','yel2','violet','dorme'),d('p2','velo','coral','vio3','libro','yellow'),
   d('p1','riga','wood3','paper','pc',occ=2,extra='righe'),None,d('p1','coppola','vio3','brick2','libro','paper',barba=2),d('p2','caschetto','ink','coral','libro','lilac',extra='cuffie')]
B=[d('p1','caschetto','brick','violet','guancia','yellow'),d('p4','corto','ink','yel2','pc',barba=1),d('p2','riga','ink','coral','libro','violet',occ=2),d('p1','berretto','coral','vio2','scrive'),
   d('p1','nonna','paper','plum','libro','coral',occ=2),d('p3','chignon','ink','yellow','libro','paper'),d('p1','corto','orange','lilac','pc',barba=1,extra='sciarpa'),d('p3','lungo','ink','pink','scrive'),
   d('p2','lungo','wood3','violet','scrive',extra='cuffie'),d('p1','calvo','wood3','orange','libro','yellow',barba=1),d('p4','velo','yellow','vio3','libro','coral'),d('p1','cresta','coral','ink','guancia','lilac')]
D=[d('p2','berretto','violet','orange','pc',occ=2),d('p1','lungo','yel2','coral','libro','violet'),d('p1','nonna','lilac','violet','libro','yellow',occ=1,extra='scozzese'),d('p3','corto','ink','lilac','dorme'),
   d('p1','riga','ink','yellow','scrive',occ=2),d('p4','chignon','ink','coral','libro','yel2'),d('p2','calvo','ink','vio2','libro','paper',barba=1),d('p1','caschetto','orange','plum','pc'),
   d('p3','lungo','ink','yellow','guancia','coral'),d('p1','codini','brick','coral','alto','yellow'),d('p2','ricci','ink','violet','alto','coral'),d('p1','corto','yel2','orange','alto','violet')]
a,n1=riga(Y1,.90,A); g+=a+tavolo(Y1,'coral',70)
# solaio a onda, come la pensilina
g+=P('M'+'L'.join(f'{x:.0f} {onda(x,938):.1f}' for x in range(20,1070,20))+'L'+'L'.join(f'{x:.0f} {onda(x,992):.1f}' for x in range(1060,19,-20))+'Z','violet')
s=s.replace('</defs>',f'<path id="sol" d="M'+'L'.join(f'{x:.0f} {onda(x,975):.1f}' for x in range(20,1070,20))+'"/></defs>')
g+=f'<text font-family="Int" font-weight="700" font-size="32" letter-spacing="3" fill="{c("paper")}"><textPath href="#sol" startOffset="50%" text-anchor="middle">biblioteca Quarticciolo</textPath></text>'
b,n2=riga(Y2,.92,B); g+=b+tavolo(Y2,'orange',60)
g+=R(30,1264,1030,30,m('V',.22),0,'class="mx"')
e,n3=riga(Y3,.97,D); g+=e+tavolo(Y3,'coral',66)
assert n1+n2+n3==36 and sum(q is None for q in A+B+D)==1; print('posti',n1+n2+n3)
sc+=f'<g clip-path="url(#ci)" style="isolation:auto">{g}</g>' if False else g
# bordo della sezione sopra a tutto
sc+=P(sag+'L'+'L'.join(f'{x:.0f} {tetto(x)+28:.1f}' for x in reversed(XS))+'Z','ink')+R(X0-20,600,32,950,'ink')+R(X1-12,560,32,990,'ink')+R(0,1522,1080,24,'ink')
sc+=L('M'+'L'.join(f'{x:.0f} {tetto(x)+3:.1f}' for x in XS),'coral',6)
# strada: luce che esce, sanpietrini, lampione, gatto
sc+=R(-20,1546,1120,400,'vio2')
yy=1552; hh=13; j=0
while yy<1930:
    k=hh/13; wv=40*k; n=int(700/wv)+2
    for i in range(-n,n):
        x=540+i*wv+(j%2)*wv/2; q=abs(x+wv/2-540)/(330+j*34)
        co='yellow' if q<.62 and (i*7+j*5)%4 else('yel2' if q<1 else('lilac' if (i*7+j*5)%4 else 'vio3'))
        if j>8 and q<1: co='yel2' if (i+j)%3 else 'lilac'
        sc+=R(x+1.5*k,yy,wv-3*k,hh-2.4*k,co,4*k)
    yy+=hh; hh*=1.155; j+=1
sc+=R(-20,1540,1120,34,m('V',.5),0,'class="mx"')
def gatto():
    o=velo('M-70 8C-30 -8 50 -8 90 8C60 26 -40 26 -70 8Z','V',.6)
    o+=P(liscia([(-62,4),(-70,-60),(-40,-130),(0,-150),(40,-130),(70,-60),(62,4)]),'orange')+P(liscia([(-50,-160),(-46,-196),(0,-212),(46,-196),(50,-160),(36,-132),(0,-122),(-36,-132)]),'orange')+velo('M-36 -132C-16 -118 16 -118 36 -132L46 -118C20 -104 -20 -104 -46 -118Z','V',.22)+L('M-54 -158L-86 -164M-54 -148L-84 -144M54 -158L86 -164M54 -148L84 -144','ink',2.6)+P('M-50 -176L-48 -232L-10 -208ZM50 -176L48 -232L10 -208Z','orange')+P('M-42 -196L-40 -218L-22 -206ZM42 -196L40 -218L22 -206Z','brick2')
    o+=L('M-14 -206V-186M0 -210V-184M14 -206V-186M-60 -70L-38 -64M-64 -44L-40 -40M60 -70L38 -64M64 -44L40 -40M-30 -104L-14 -100M30 -104L14 -100','brick2',7)+L('M56 -4C110 6 132 -26 118 -66C112 -84 126 -96 138 -86','orange',24)+L('M112 -34L128 -28M108 -62L126 -64','brick2',6)
    return o
sc+=G(gatto(),'translate(800,1790) scale(1.05)')
s+=G(sc,'','filter="url(#mano)"')
F=ImageFont.truetype('f/gas.ttf',290); w=F.getlength('36')
s+=T(50,556,'36','yellow',290,an='start')+T(50+w+26,436,'POSTI','paper',134,an='start')+T(50+w+30,506,'dal 21 dicembre,','yellow',62,'Pen',an='start')+T(50+w+30,560,'in via Castellaneta 10','yellow',62,'Pen',an='start')
s+=didasc(540,1246,'Trova quello','libero.','',44)
s+=pillola('CENTOCELLE',y=240,fondo='paper',testo='violet')
stampa('t2',s,seme=5)
