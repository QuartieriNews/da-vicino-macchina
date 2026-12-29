from pezzi import *
r=random.Random(5); s=''
ycan=lambda x:668+26*math.sin((x-120)/240)+ (x-540)*-.03
# cielo, case, muro
s+='<defs>'+f'<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c("lilac")}"/><stop offset="1" stop-color="{c("pink2")}"/></linearGradient>'
s+=f'<linearGradient id="sottopens" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{m("V",.92)}"/><stop offset=".55" stop-color="{m("V",.62)}"/><stop offset="1" stop-color="{m("V",.25)}"/></linearGradient>'
s+=f'<linearGradient id="sottopens2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{m("V",.8)}"/><stop offset=".6" stop-color="{m("V",.2)}"/><stop offset="1" stop-color="{m("V",.05)}"/></linearGradient>'
s+=f'<linearGradient id="murom" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{m("V",.0)}"/><stop offset=".62" stop-color="{m("V",.02)}"/><stop offset="1" stop-color="{m("V",.24)}"/></linearGradient>'
s+=f'<linearGradient id="giu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{m("V",0)}"/><stop offset="1" stop-color="{m("V",.55)}"/></linearGradient>'
s+=f'<linearGradient id="lato" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{m("V",.6)}"/><stop offset=".55" stop-color="{m("V",.1)}"/><stop offset="1" stop-color="{m("V",0)}"/></linearGradient>'
s+=f'<pattern id="scozzese" width="74" height="74" patternUnits="userSpaceOnUse" patternTransform="rotate(8)"><rect width="74" height="74" fill="{c("vio2")}"/><rect x="0" width="26" height="74" fill="{c("violet")}"/><rect y="0" width="74" height="26" fill="{c("violet")}" opacity=".75"/><rect x="48" width="5" height="74" fill="{c("coral")}"/><rect y="48" width="74" height="5" fill="{c("coral")}"/></pattern>'
s+=f'<pattern id="scozzese2" width="74" height="74" patternUnits="userSpaceOnUse" patternTransform="rotate(-24)"><rect width="74" height="74" fill="{c("vio2")}"/><rect x="0" width="26" height="74" fill="{c("violet")}"/><rect y="0" width="74" height="26" fill="{c("violet")}" opacity=".75"/><rect x="48" width="5" height="74" fill="{c("coral")}"/><rect y="48" width="74" height="5" fill="{c("coral")}"/></pattern>'
s+='<filter id="mano" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency=".018" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter></defs>'
s+=R(0,0,1080,1920,'url(#cielo)')
sc=''
# palazzina popolare a sinistra
sc+=P('M-20 60H215V760H-20Z','brick')+R(-20,44,250,22,'brick2')
for yy in (110,270,430):
    for xx in (20,128): sc+=R(xx,yy,58,96,'vio3',2)+L(f'M{xx+29} {yy+4}V{yy+92}','violet',4)+''.join(L(f'M{xx+6} {yy+14+q*13}H{xx+23}M{xx+35} {yy+14+q*13}H{xx+52}','violet',2.4) for q in range(6))+R(xx-6,yy+98,70,9,'crema')
sc+=velo('M-20 60H215V760H-20Z','V',.14)
# muro della biblioteca, con il bordo a onda
mu='M-20 300C120 190 330 150 520 128C720 104 860 84 940 60V1000H-20Z'
sc+=P(mu,'muro')+f'<path class="mx" d="{mu}" fill="url(#murom)"/>'+L('M-20 300C120 190 330 150 520 128C720 104 860 84 940 60','ink',9)
# torre di vetro blu
sc+=R(940,20,180,980,'vio2')
for i in range(8): sc+=R(956,44+i*92,70,76,'lil2' if i%3 else 'yel2',2)+R(1036,44+i*92,70,76,'lilac',2)+P(f'M956 {120+i*92}L1000 {44+i*92}H1026L982 {120+i*92}Z','paper','opacity=".55"')
# ombra di un platano sul muro
r=random.Random(11); o=''
for i in range(120):
    a=r.random()*6.28; q=r.random()**.6; x=700+math.cos(a)*330*q; y=190+math.sin(a)*150*q; o+=f'M{x:.0f} {y:.0f}l{r.uniform(8,22):.0f} {r.uniform(-14,8):.0f}l{r.uniform(4,20):.0f} {r.uniform(10,22):.0f}l{r.uniform(-24,-10):.0f} {r.uniform(6,16):.0f}Z'
sc+=f'<path class="mx" d="{o}" fill="{m("V",.16)}" clip-path="url(#cm)"/>'; s=s.replace('</defs>',f'<clipPath id="cm"><path d="{mu}"/></clipPath></defs>')
# fascia arancione e sottopensilina
sc+=R(-20,700,1120,390,'orange')+R(-20,1085,1120,700,'crema')+R(-20,1080,1120,12,'violet')+R(-20,700,500,390,'url(#sottopens2)',0,'class="mx"')+R(440,700,700,1000,'violet')
# --- banco: tre file
def fila(y,top,xs):
    return ''
b=''
b+=R(300,1000,900,120,'wood3')+R(300,1190,900,200,'wood3')
# fila A (dietro): teatro, fiabe
def gialli(x0,x1,y,h,seme,cols=('yellow',),icons=None,w=66):
    q=random.Random(seme); o=''; ic=icons or ['lente','coltello','chiave','occhio','impronta','pipa']
    for fil in (0,1):
        x=x0+w*.45+(18 if fil==0 else 0); i=fil*2
        while x<x1-w*.35:
            co=cols[(i+q.randrange(len(cols)))%len(cols)]; hh=h*(q.uniform(.92,1.1))+(34 if fil==0 else 0)
            scura=co in('violet','vio2','plum','vio3')
            o+=libro(x,y+22,w*q.uniform(.92,1.06),hh,q.uniform(-7,7),co,ic[(i*5+seme)%len(ic)],'yellow' if scura else('paper' if co=='coral' else 'violet'),'paper' if scura or co=='coral' else 'violet')
            x+=w*q.uniform(.86,1.02); i+=1
        if fil==0: o+=R(x0,y-h-60,x1-x0,h+70,m('V',.20),0,'class="mx"')
    return o
b+=gialli(470,776,1016,84,3,('coral','plum','coral','paper'),['maschera','sipario','triste'],62)+cassetta(462,1012,322,82,1)
b+=gialli(806,1120,1016,80,8,('lilac','yel2','pink','violet','paper'),['stella','corona','luna','pesce','cuore'],54)+cassetta(798,1012,330,82,2)
b+=R(300,1092,900,16,m('V',.5),0,'class="mx"')
b+=cartello(766,902,'TEATRO','di stagione',-4,'paper',206)+cartello(982,914,'FIABE','dolcissime',5,'paper',184)
b+=gialli(400,772,1206,92,21)+cassetta(392,1202,388,92,3)
b+=gialli(806,1130,1206,88,34)+cassetta(798,1202,340,92,4)
b+=R(300,1294,900,18,m('V',.5),0,'class="mx"')+cartello(736,1092,'GIALLI','nostrani',3,'paper',214,60,110)
sc+=b
# fila C: gialli a sinistra, il gatto a destra
d=R(300,1400,900,30,'wood3')+gialli(470,790,1420,96,55)+cassetta(462,1416,336,104,5)
g=''  # gatto nella cassetta
g+=R(822,1330,300,100,'wood3')
g+=P(liscia([(836,1440),(832,1372),(872,1326),(940,1308),(1016,1318),(1062,1356),(1076,1440)]),'orange')
for a,bx in ((905,1318),(945,1308),(985,1312),(1022,1326)): g+=L(f'M{a} {bx}C{a+12} {bx+22} {a+12} {bx+40} {a+4} {bx+58}','brick2',9)
g+=P(liscia([(846,1388),(852,1346),(886,1336),(926,1346),(940,1384),(926,1418),(888,1428),(856,1416)]),'orange')+P('M850 1358L846 1312L882 1338ZM900 1338L932 1310L938 1360Z','orange')+P('M856 1346L854 1326L872 1338ZM912 1338L928 1324L930 1346Z','pink')
g+=L('M862 1380C868 1388 878 1388 884 1380M902 1380C908 1388 918 1388 924 1380','ink',4)+P('M888 1392H898L893 1399Z','coral')+L('M893 1399C890 1408 882 1408 879 1404M893 1399C896 1408 904 1408 907 1404M846 1396L822 1390M846 1404L824 1408M938 1396L962 1390M938 1404L960 1408','ink',2.4)+L('M880 1348V1358M892 1346V1358M904 1348V1358','brick2',5)
d+=g+cassetta(810,1416,330,104,6)+L('M1066 1420C1072 1470 1056 1500 1070 1530C1080 1552 1092 1546 1090 1530','orange',24)+L('M1056 1452H1078M1052 1482H1072','brick2',7)
d+=G(R(-112,-33,224,66,m('V',.4),4,'class="mx" transform="translate(4,6)"')+R(-112,-33,224,66,'yellow',4)+T(0,17,'IL GATTO NO','violet',47,'Pen'),'translate(944,1474) rotate(-3)')
sc+=d
# telo del banco
sc+=R(300,1520,900,230,'coral')
for i in range(13): sc+=R(300+i*70,1520,35,230,'paper')
sc+=''.join(P(f'M{300+i*70} 1744A17.5 17.5 0 0 0 {335+i*70} 1744Z','paper')+P(f'M{335+i*70} 1744A17.5 17.5 0 0 0 {370+i*70} 1744Z','coral') for i in range(13))
sc+=R(300,1520,900,230,'url(#giu)',0,'class="mx"')+R(300,1520,900,26,m('V',.45),0,'class="mx"')
# sanpietrini
t=R(-20,1762,1120,180,'lilac')
for j in range(6):
    for i in range(24):
        x=-30+i*50+(j%2)*25; y=1772+j*30-abs(((i+j*.5)%6)-3)*4; t+=R(x,y,43,24,['paper','lil2','crema','pink2'][(i*7+j*5)%4],7)
sc=t+R(-20,1740,1120,70,m('V',.4),0,'class="mx"')+sc if False else sc+t+R(-20,1740,1120,46,m('V',.45),0,'class="mx"')
# pensilina a onda e tenda a righe
N=60; X=[-20+i*1120/N for i in range(N+1)]
top=''.join(f'{"M" if i==0 else "L"}{x:.0f} {ycan(x)-52:.1f}' for i,x in enumerate(X)); bot=''.join(f'L{x:.0f} {ycan(x)+40:.1f}' for x in reversed(X))
ten=''; n=14; w=1120/n
for i in range(n):
    x=-20+i*w; ya,yb=ycan(x)+30,ycan(x+w)+30; h=112
    ten+=P(f'M{x:.1f} {ya:.1f}L{x+w:.1f} {yb:.1f}V{yb+h:.1f}A{w/2:.1f} {w/2.1:.1f} 0 0 1 {x:.1f} {ya+h:.1f}Z','coral' if i%2 else 'paper')
sc+=G(ten,'translate(0,16)','class="mx" opacity="0"')+ten+''.join(velo(f'M{-20+i*w:.1f} {ycan(-20+i*w)+30:.1f}L{-20+i*w+w:.1f} {ycan(-20+i*w+w)+30:.1f}V{ycan(-20+i*w+w)+62:.1f}L{-20+i*w:.1f} {ycan(-20+i*w)+62:.1f}Z','V',.45) for i in range(n))
sc+=P(top+bot+'Z','violet')+L(''.join(f'{"M" if i==0 else "L"}{x:.0f} {ycan(x)-44:.1f}' for i,x in enumerate(X)),'lilac',4)
pt=''.join(f'{"M" if i==0 else "L"}{x:.0f} {ycan(x)+10:.1f}' for i,x in enumerate(X))
s=s.replace('</defs>',f'<path id="scritta" d="{pt}"/></defs>')
sc+=f'<text font-family="Int" font-weight="700" font-size="42" letter-spacing="3" fill="{c("paper")}"><textPath href="#scritta" startOffset="52%" text-anchor="middle">biblioteca Quarticciolo</textPath></text>'
# ---------- la signora
def signora():
    o=''
    # cappotto
    cap='M214 1078C150 1100 92 1150 66 1240C24 1390 -20 1640 -40 1960H640C622 1780 592 1560 548 1400C520 1300 474 1170 420 1098Z'
    o+=P(cap,'url(#scozzese)')+f'<path class="mx" d="{cap}" fill="url(#lato)"/>'
    o+=L('M452 1160C500 1330 540 1600 552 1930','ink',6)+E(498,1300,13,13,'yellow')+E(528,1450,13,13,'yellow')+E(545,1610,13,13,'yellow')
    # collo
    o+=P('M262 1010L250 1110C300 1150 380 1140 408 1100L396 1020Z','p1')+velo('M262 1010L256 1080C310 1100 372 1080 400 1046L396 1020Z','V',.3)
    # sciarpa
    o+=P(liscia([(206,1080),(250,1058),(330,1092),(410,1080),(440,1110),(420,1156),(330,1168),(232,1148)]),'coral')+L('M232 1098C290 1130 350 1134 420 1112M240 1126C300 1152 360 1154 416 1138','plum',5)
    o+=P('M250 1130C236 1190 244 1250 226 1310L292 1322C304 1250 306 1200 312 1150Z','coral')+L('M262 1160C256 1210 262 1260 250 1304M286 1160C282 1210 284 1260 274 1310','plum',5)+L('M230 1310L224 1340M246 1314L242 1344M262 1318L260 1348M278 1320L278 1350','coral',8)
    # testa
    h=''
    h+=''.join(E(a,b_,q,q,'lilac') for a,b_,q in ((-50,-46,70),(28,-112,34),(-12,-126,38),(-56,-112,42),(-90,-76,42),(-106,-30,40),(-102,16,38),(-82,56,34),(-52,80,26)))
    h+=P('M20 -105C60 -100 74 -80 74 -58C74 -48 70 -42 72 -36C92 -18 122 -8 132 7C138 18 127 29 112 28C98 28 86 25 81 31C79 37 93 38 93 46C93 52 81 52 77 54C85 56 91 60 89 68C87 74 79 74 79 80C86 94 79 114 56 118C16 124 -24 108 -44 72L-60 -40C-50 -90 -10 -108 20 -105Z','p1')
    h+=velo('M-44 72C-24 108 16 124 56 118C64 116 70 113 74 108C40 108 8 92 -10 50C-20 20 -30 -10 -46 -20L-56 0Z','V',.18)
    h+=E(30,24,24,17,m('R',.42),'class="mx"')+E(112,10,16,12,m('R',.3),'class="mx"')
    h+=L('M22 -20C32 -8 50 -8 60 -20','ink',6)+L('M26 -14L19 -6M36 -10L32 -1M47 -10L48 -1','ink',3.4)+L('M16 -48C30 -62 50 -62 63 -52','vio3',7)+L('M77 54C66 58 54 52 49 42','ink',5)+L('M102 27C98 20 100 14 106 12','ink',3.6)+L('M8 -12L-4 -18M7 -4L-6 -4M9 4L-2 9','brick',3)
    h+=P('M-30 -14C-46 -22 -56 -4 -50 14C-46 28 -30 30 -26 16Z','p1')+L('M-34 -4C-44 -6 -46 6 -40 12','brick',3.4)+E(-38,36,8,8,'yellow')
    h+=''.join(E(a,b_,q,q,'lilac') for a,b_,q in ((36,-104,26),(4,-108,30),(-28,-92,34),(-48,-58,32),(-66,-22,30),(-72,18,28),(-64,52,24)))
    for a,b_,q in ((36,-108,15),(2,-112,18),(-30,-96,20),(-52,-62,19),(-70,-26,18),(-76,16,17),(-66,52,14),(-62,-114,20),(-96,-74,20),(-108,-28,19),(-106,20,18),(-16,-134,16),(-86,60,15)): h+=L(f'M{a-q} {b_}A{q} {q} 0 1 1 {a+q*.5:.0f} {b_+q*.7:.0f}A{q*.6:.0f} {q*.6:.0f} 0 1 1 {a+q*.2:.0f} {b_-q*.2:.0f}','vio3',3.6)
    # occhiali tirati su
    h+=G(E(-20,0,23,19,'paper',f'stroke="{c("coral")}" stroke-width="7" fill-opacity=".85"')+E(30,0,23,19,'paper',f'stroke="{c("coral")}" stroke-width="7" fill-opacity=".85"')+L('M3 0H7M-43 -2L-70 14','coral',7),'translate(26,-100) rotate(12)')
    o+=G(h,'translate(312,938) rotate(-7) scale(1.16)')
    # libro annusato
    lb=P('M-84 -118L-70 -134H92L80 -118Z','paper')+P('M80 -118L92 -134V96L80 112Z','crema')+L('M-76 -124H84M-72 -129H88M84 -116V104M88 -122V100','lilac',2)+R(-84,-118,164,230,'yellow',5)+R(-84,-118,22,230,m('V',.3),5,'class="mx"')+R(-44,-96,106,12,'violet',3)+R(-30,-76,78,9,'violet',3)+icona('lente',10,4,2.3,'violet')+R(-20,78,60,7,'violet',2)
    mano=P(liscia([(-62,150),(-70,96),(-44,70),(10,74),(48,84),(62,120),(44,168),(-10,190)]),'p1')
    dita=P(liscia([(-40,150),(-46,104),(-30,58),(-10,40),(6,50),(2,84),(-4,118),(-6,150)]),'p1')+L('M-28 66C-22 58 -12 54 -4 58','brick',3)+velo(liscia([(-40,150),(-46,104),(-38,80),(-26,110),(-20,150)]),'V',.18)
    # braccio
    br='M170 1190C190 1330 300 1470 400 1452C480 1436 548 1300 572 1196L470 1150C452 1230 420 1290 386 1296C352 1290 320 1230 306 1160C270 1110 176 1120 170 1190Z'
    o+=velo('M176 1240C196 1380 306 1510 410 1484C500 1460 566 1330 592 1220L560 1190Z','V',.55)
    o+=G(mano,'translate(530,985) rotate(9)')+G(lb,'translate(548,962) rotate(9)')
    o+=P(br,'url(#scozzese2)')+velo('M170 1190C190 1330 300 1470 400 1452C480 1436 548 1300 572 1196L556 1190C520 1300 470 1390 400 1396C310 1400 222 1310 170 1190Z','V',.4)+L('M306 1160C320 1230 352 1290 386 1296C420 1290 452 1230 470 1150','ink',4)
    o+=G(R(-66,-26,132,54,'lilac',26)+''.join(L(f'M{-50+i*20} -18V20','vio3',3) for i in range(6)),'translate(522,1170) rotate(22)')
    o+=G(dita,'translate(538,980) rotate(9)')
    return o
sc+=velo('M560 1770L1080 1800V1860L600 1880Z','V',.3)
# carrello della spesa
def carrello():
    k=''
    k+=L('M96 -200C100 -262 112 -286 150 -290','violet',13)+L('M150 -290H178','ink',22)
    # porri, libri, filone
    for a,rot,h in ((-64,-15,196),(-34,-5,226)): k+=G(P(liscia([(-24,10),(-25,-h*.5),(-20,-h*.86),(-4,-h),(14,-h*.92),(23,-h*.6),(24,10)]),'wood')+P(f'M23 {-h*.6}L24 10H4C10 {-h*.3} 10 {-h*.7} 6 {-h*.96}L14 {-h*.92}Z',m('V',.22),'class="mx"')+''.join(L(f'M-15 {-h*.84+q*36:.0f}C-6 {-h*.84+q*36-18:.0f} 6 {-h*.84+q*36-20:.0f} 14 {-h*.84+q*36-20:.0f}','crema',7) for q in range(4)),f'translate({a},-176) rotate({rot})')
    k+=libro(26,-150,78,120,8,'yellow','chiave')+dorso(-8,-150,26,136,-3,'plum')+libro(86,-146,60,104,16,'coral','maschera','paper','paper')
    co='M-104 -196H118L104 34H-88Z'
    k+=P(co,'coral')+''.join(L(f'M{-96+i*36} -196L{-82+i*31.5} 34','paper',7)+L(f'M{-84+i*36} -196L{-71+i*31.5} 34','plum',3) for i in range(6))+''.join(L(f'M{-102+i*3.4} {-150+i*56}H{115-i*3.4}','paper',7)+L(f'M{-102+i*3.4} {-140+i*56}H{115-i*3.4}','plum',3) for i in range(4))
    k+=velo('M118 -196L104 34H34L50 -196Z','V',.35)+R(-114,-206,242,22,'violet',10)
    k+=L('M-88 34L-96 74M96 34L92 74','violet',12)+''.join(E(a,82,34,34,'ink')+E(a,82,19,19,'lilac')+E(a,82,6,6,'ink') for a in(-84,86))
    return k
sc+=velo('M650 1880C760 1852 940 1858 990 1882C940 1906 760 1912 650 1900Z','V',.55)+G(carrello(),'translate(792,1800) scale(.98) rotate(2)')
sc+=signora()
# profumo: lettere che salgono dal libro
for (x,y,l,px,ro) in ((600,800,'a',58,-14),(520,786,'S',46,10),(664,846,'g',50,18)): pass
s+=G(sc,'','filter="url(#mano)"')
# titolo
s+=T(56,444,"QUI C’ERA",'violet',124,an='start')+T(56,570,'IL MERCATO.','violet',124,an='start')
s+=didasc(800,1262,'Adesso ci trovi i','gialli.','',40)
s+=pillola('CENTOCELLE')
stampa('t1',s)
