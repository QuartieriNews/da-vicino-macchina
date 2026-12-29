from pezzi import *
def persona(x,y,s,pelle='p1',cap='corto',cc='ink',ab='coral',prop='libro',pc='yellow',occ=0,barba=0,extra='',sedia='coral',tilt=0,rx=24,ry=28,r=None):
    r=r or random.Random(int(x*7+y)); o=''
    gr='brick' if pelle in('p1','p2') else 'ink'
    # sedia
    o+=P('M-40 0V-46C-40 -60 -30 -64 0 -64C30 -64 40 -60 40 -46V0Z',sedia)+P('M-29 0V-42C-29 -50 -22 -53 0 -53C22 -53 29 -50 29 -42V0Z',m('V',.3),'class="mx"')
    # corpo
    dorme=prop=='dorme'
    corpo='M-45 4C-46 -28 -34 -42 -12 -47H12C34 -42 46 -28 45 4Z'
    o+=P(corpo,ab)+velo('M45 4C46 -28 34 -42 12 -47H4C20 -36 26 -18 25 4Z','V',.22)
    if extra=='righe': o+=''.join(L(f'M{-44+a} {-6-i*11}H{44-a}','paper',4) for i,a in enumerate((1,3,8)))
    if extra=='scozzese': o+=''.join(L(f'M{q} 2V-38','coral',2.4) for q in(-28,-6,18,34))+''.join(L(f'M-42 {q}H42','coral',2.4) for q in(-10,-26))
    if extra=='sciarpa' or extra=='scozzese': sc=P('M-22 -50C-10 -40 10 -40 22 -50L24 -34C10 -26 -10 -26 -24 -34Z','coral' if ab!='coral' else 'yellow')
    else: sc=P('M-12 -48C-6 -40 6 -40 12 -48Z',pelle)
    hy=-80 if not dorme else -34; ang=tilt if not dorme else 68
    o+=P('M-9 -62H9V-44C4 -39 -4 -39 -9 -44Z',pelle)+velo('M-9 -62H9V-54C2 -48 -4 -50 -9 -56Z','V',.25)+sc
    # testa
    h='';hh=''
    back={'lungo':P(f'M{-rx-7} -6C{-rx-9} -40 {rx+9} -40 {rx+7} -6L{rx+9} 38C{rx} 44 {-rx} 44 {-rx-9} 38Z',cc),
          'caschetto':P(f'M{-rx-8} 0C{-rx-10} -42 {rx+10} -42 {rx+8} 0L{rx+9} 18C{rx} 24 {-rx} 24 {-rx-9} 18Z',cc),
          'ricci':''.join(E(math.cos(a)*(rx+7),-9+math.sin(a)*(ry+3),13,13,cc) for a in [3.0+i*.42 for i in range(9)])+E(0,-10,rx+9,ry+3,cc),
          'nonna':''.join(E(math.cos(a)*(rx+5),-8+math.sin(a)*(ry+3),12,12,cc) for a in [2.7+i*.42 for i in range(10)])+E(0,-10,rx+8,ry+2,cc),
          'chignon':E(0,-ry-13,13,12,cc),'codini':E(-rx-11,2,10,14,cc)+E(rx+11,2,10,14,cc),'velo':P(f'M{-rx-9} 0C{-rx-11} -46 {rx+11} -46 {rx+9} 0C{rx+12} 26 {rx+16} 40 24 46H-24C{-rx-16} 40 {-rx-12} 26 {-rx-9} 0Z',cc)}.get(cap,'')
    h+=back
    if cap!='velo': h+=E(-rx,2,5,7,pelle)+E(rx,2,5,7,pelle)
    h+=E(0,0,rx,ry,pelle)+f'<path class="mx" d="M{rx} 0A{rx} {ry} 0 0 1 0 {ry}C14 {ry-8} 16 -8 10 {-ry*.9:.0f}A{rx} {ry} 0 0 1 {rx} 0Z" fill="{m("V",.13)}"/>'
    top=f'M{-rx-2} -4C{-rx-5} {-ry-10} {rx+5} {-ry-10} {rx+2} -4'
    h+={'corto':P(top+f'C{rx-3} -14 10 -20 -4 -17C-14 -16 -20 -12 {-rx-2} -4Z',cc),'riga':P(top+f'C{rx-4} -18 0 -22 -10 -26C-14 -16 -20 -10 {-rx-2} -4Z',cc),
         'lungo':P(top+'C16 -16 4 -24 0 -26C-4 -20 -18 -14 '+f'{-rx-2} -4Z',cc),'caschetto':P(top+f'L{rx-2} -9H{-rx+2}Z',cc),'ricci':''.join(E(q,-ry+5+abs(q)*.22,9,9,cc) for q in(-18,-7,5,16)),
         'nonna':''.join(E(q,-ry+5+abs(q)*.22,9,9,cc)+L(f'M{q-5} {-ry+5}A5 5 0 0 1 {q+4} {-ry+6}','vio3',1.6) for q in(-18,-7,5,16)),'chignon':P(top+f'C{rx-3} -20 {-rx+3} -20 {-rx-2} -4Z',cc),
         'codini':P(top+'C14 -20 2 -24 0 -26C-2 -24 -14 -20 '+f'{-rx-2} -4Z',cc),'calvo':E(-rx-1,-4,6,9,cc)+E(rx+1,-4,6,9,cc)+L('M-9 -20C-4 -23 2 -23 6 -21','paper',2.4),
         'velo':P(f'M{-rx-3} 4C{-rx-6} {-ry-12} {rx+6} {-ry-12} {rx+3} 4C{rx} -18 12 -20 0 -20C-12 -20 {-rx} -18 {-rx-3} 4Z',cc),
         'berretto':P(f'M{-rx-4} -9C{-rx-6} {-ry-18} {rx+6} {-ry-18} {rx+4} -9Z',cc)+R(-rx-6,-15,2*rx+12,10,'paper' if cc!='paper' else 'coral',4)+E(0,-ry-12,7,7,'paper' if cc!='paper' else 'coral'),
         'coppola':P(f'M{-rx-5} -10C{-rx-8} {-ry-12} {rx+2} {-ry-14} {rx+7} -14L{rx+15} -7C{rx} -4 {-rx} -4 {-rx-5} -10Z',cc),'cresta':P('M-9 -20C-14 -44 -4 -50 2 -50C10 -46 12 -34 9 -20Z',cc)}.get(cap,'')
    sgu=2.5
    if dorme: h+=L('M-13 2C-10 5 -6 5 -3 2M5 2C8 5 12 5 15 2','ink',2.4)+E(2,15,4,3.4,'brick2')
    else:
        h+=L('M-14 1C-11 4.5 -6 4.5 -4 1M5 1C7 4.5 12 4.5 14 1','ink',2.5)+L('M-15 -8C-12 -11 -7 -11 -4 -9M5 -9C8 -11 13 -11 15 -8','ink' if cc in('lilac','paper','yel2') else cc,2.4)
        h+=L('M1 3C3 8 5 10 0 11',gr,2.2)
        if not barba: h+=L(r.choice(['M-7 15C-3 21 4 21 8 15','M-5 16C-1 20 3 20 7 16','M-4 17C1 21 6 19 9 14']),'ink',2.4)
    h+=E(-14,9,5.5,4,m('R',.3),'class="mx"')+E(15,9,5.5,4,m('R',.3),'class="mx"')
    if barba==1: h+=P(f'M{-rx+1} 6C{-rx+2} 34 {rx-2} 34 {rx-1} 6C16 14 10 13 1 13C-8 13 -16 14 {-rx+1} 6Z',cc)+L('M-5 19H6','brick2',2.6)
    if barba==2: h+=P('M1 12C-6 10 -14 13 -17 20C-8 21 -2 19 1 16C4 19 10 21 19 20C16 13 8 10 1 12Z',cc)
    if occ: co='coral' if occ==1 else 'ink'; h+=''.join(E(q,1,9.5,8.5,'none',f'stroke="{c(co)}" stroke-width="2.8"') for q in(-10,11))+L('M-1 0H2',co,2.8)
    if extra=='cuffie': h+=L(f'M{-rx-4} 0C{-rx-6} {-ry-14} {rx+6} {-ry-14} {rx+4} 0','yellow',5)+R(-rx-9,-7,11,19,'yellow',5)+R(rx-2,-7,11,19,'yellow',5)
    hd=G(h,f'translate(0,{hy}) rotate({ang})')
    # oggetti
    q='';pre=''
    def mani(a,b,yy): return E(a,yy,8,9,pelle)+E(b,yy,8,9,pelle)
    if prop=='libro':
        q=P('M-37 -46L0 -37L37 -46V-3L0 7L-37 -3Z','paper')+P('M-40 -44L-2 -34V10L-40 0Z',pc)+P('M40 -44L2 -34V10L40 0Z',pc)+velo('M40 -44L2 -34V10L40 0Z','V',.2)+R(-2.6,-35,5.2,45,'ink' if pc in('violet','plum') else 'violet',2)
        q+=R(9,-28,20,3.4,'paper' if pc in('violet','plum','coral') else 'violet',1,'transform="skewY(-14)"')+R(11,-20,14,3,'paper' if pc in('violet','plum','coral') else 'violet',1,'transform="skewY(-14)"')+mani(-41,41,-16)
    if prop=='pc': q=P('M-31 -42H31L34 4H-34Z','lilac')+P('M31 -42L34 4H14L16 -42Z',m('V',.2),'class="mx"')+icona(r.choice(['stella','cuore','luna','pesce']),0,-20,.5,'coral')+R(-38,1,76,6,'vio3',3)
    if prop=='scrive': q=P('M-30 6L-20 -8H26L36 6Z','paper')+L('M-14 -3H16M-17 2H12','lilac',2)+E(20,-9,8,8,pelle)+L('M22 -12L32 -36','coral',4)+E(-24,-3,8,7,pelle)
    if prop=='guancia':
        pre=''; q=P('M-46 6C-52 -20 -44 -46 -30 -62L-14 -56C-24 -40 -26 -20 -22 6Z',ab)+E(-22,-64,10,11,pelle)+P('M-8 6L-2 -8H34L44 6Z','paper')+P('M-10 8L-2 6H44L46 10H-10Z',pc)+L('M6 -3H28M4 1H30','lilac',2)
    if dorme: q=P('M-50 6C-48 -18 -20 -18 4 -14C28 -18 50 -14 50 6Z',ab)+T(40,-62,'z','violet',30,'Pen')+T(56,-84,'z','violet',22,'Pen')
    if prop=='alto': q=P('M-32 -78L0 -70L32 -78V-20L0 -10L-32 -20Z','paper')+P('M-34 -76L-2 -67V-7L-34 -17Z',pc)+P('M34 -76L2 -67V-7L34 -17Z',pc)+velo('M34 -76L2 -67V-7L34 -17Z','V',.2)+icona(r.choice(['corona','stella','pesce','luna']),18,-42,.62,'violet' if pc not in('violet','plum') else 'yellow')+mani(-36,36,-36)
    return G(o+(hd if not dorme else '')+(q if not dorme else q+G(h,'translate(-4,-30) rotate(64)')),f'translate({x:.1f},{y:.1f}) scale({s})')
def vuoto(x,y,s,sedia='coral'):
    o=P('M-40 0V-46C-40 -60 -30 -64 0 -64C30 -64 40 -60 40 -46V0Z',sedia)+P('M-29 0V-42C-29 -50 -22 -53 0 -53C22 -53 29 -50 29 -42V0Z','violet')+R(-5,-58,10,60,sedia)
    o+=P('M-30 6L-22 -9L0 -5L22 -9L30 6L0 11Z','paper')+L('M0 -5V10','lilac',2)+L('M-20 -3L-5 0M-22 1L-5 4M20 -3L5 0M22 1L5 4','lilac',1.8)
    return G(o,f'translate({x:.1f},{y:.1f}) scale({s})')
def scaffale(x,y,w,h,ripiani,seme,cols=('lilac','pink','crema','yel2','lil2','vio3','pink2','paper')):
    r=random.Random(seme); o=R(x,y,w,h,'vio2'); k=h/ripiani
    for i in range(ripiani):
        xx=x+8
        while xx<x+w-14:
            if r.random()<.05: xx+=r.uniform(10,26); continue
            a=r.uniform(8,17); b_=k*r.uniform(.62,.86); co=r.choice(cols); ro=r.choice([0]*9+[7,-6]); o+=R(xx,y+(i+1)*k-7-b_,a,b_,co,1.5,f'transform="rotate({ro} {xx} {y+(i+1)*k-7:.0f})"')+(R(xx+2,y+(i+1)*k-7-b_+7,a-4,2.6,'violet') if r.random()<.5 else ''); xx+=a+1.6
        o+=R(x,y+(i+1)*k-7,w,7,'ink')
    return o
