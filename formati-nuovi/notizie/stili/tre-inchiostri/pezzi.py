from ink import *
def icona(k,x,y,s,f):
    """disegnini delle copertine, 40x40 circa"""
    g={'lente':E(-4,-6,13,13,'none',f'stroke="{c(f)}" stroke-width="5"')+L('M6 4L17 17',f,7),
     'coltello':P('M-16 14L-10 18L18 -14C10 -20 0 -10 -16 14Z',f)+L('M-13 16L-21 23',f,8),
     'chiave':E(-9,-9,9,9,'none',f'stroke="{c(f)}" stroke-width="5"')+L('M-2 -2L16 16M10 10L16 4',f,5),
     'occhio':P('M-20 0C-10 -14 10 -14 20 0C10 14 -10 14 -20 0Z',f)+E(0,0,6,6,'paper'),
     'impronta':E(-6,-8,8,13,f,'transform="rotate(-12)"')+E(-4,13,6,6,f)+E(9,2,5,8,f,'transform="rotate(10)"'),
     'pipa':L('M-18 -10C-4 -10 0 4 8 4',f,5)+P('M4 -8H20V8C20 18 4 18 4 8Z',f),
     'stella':P('M0 -18L5 -6L18 -5L8 4L11 17L0 10L-11 17L-8 4L-18 -5L-5 -6Z',f),
     'luna':P('M6 -18A18 18 0 1 0 6 18A14 14 0 1 1 6 -18Z',f),
     'corona':P('M-18 12V-10L-8 0L0 -14L8 0L18 -10V12Z',f),
     'pesce':P('M-18 0C-8 -14 8 -12 12 0C8 12 -8 14 -18 0ZM10 0L22 -9V9Z',f),
     'maschera':P('M-16 -14C-6 -9 6 -9 16 -14C18 4 12 18 0 18C-12 18 -18 4 -16 -14Z',f)+L('M-9 -3H-4M4 -3H9M-7 6C-3 11 3 11 7 6','paper',3),
     'triste':P('M-16 -14C-6 -9 6 -9 16 -14C18 4 12 18 0 18C-12 18 -18 4 -16 -14Z',f)+L('M-9 -3H-4M4 -3H9M-7 11C-3 5 3 5 7 11','paper',3),
     'sipario':P('M-18 -16H-2C-4 0 -10 10 -18 14ZM18 -16H2C4 0 10 10 18 14Z',f),
     'cuore':P('M0 16C-26 -2 -14 -20 0 -8C14 -20 26 -2 0 16Z',f)}[k]
    return G(g,f'translate({x},{y}) scale({s})')
def libro(x,y,w,h,rot,col,ico,icol='violet',tit='violet'):
    """libro in piedi, si vede la copertina; x,y = base al centro"""
    s=P(f'M{-w/2+3} {-h}L{-w/2+11} {-h-11}H{w/2+7}L{w/2} {-h}Z','paper')+L(f'M{-w/2+9} {-h-4}H{w/2+2}M{-w/2+12} {-h-8}H{w/2+5}','lilac',1.6)
    s+=P(f'M{w/2} {-h}L{w/2+7} {-h-11}V-8L{w/2} 0Z','crema')
    s+=R(-w/2,-h,w,h,col,3)+R(-w/2,-h,w*.13,h,m('V',.32),3,'class="mx"')
    s+=R(-w*.24,-h+11,w*.62,5,tit,2)+R(-w*.16,-h+20,w*.44,4,tit,2)
    if ico: s+=icona(ico,w*.07,-h+20+min(h*.36,46),w/62,icol)
    return G(s,f'translate({x:.1f},{y:.1f}) rotate({rot:.1f})')
def dorso(x,y,w,h,rot,col,tit='paper'):
    s=R(-w/2,-h,w,h,col,3)+R(-w/2,-h+10,w,4,tit)+R(-w/2,-h+18,w,2.5,tit)+R(-w*.13,-h+32,w*.26,h*.38,tit,2)+R(w/2-w*.24,-h,w*.24,h,m('V',.28),2,'class="mx"')
    return G(s,f'translate({x:.1f},{y:.1f}) rotate({rot:.1f})')
def cassetta(x,y,w,h,seme=1):
    r=random.Random(seme); s=''
    n=2; k=(h-8)/n
    for i in range(n):
        yy=y+i*(k+8); s+=R(x,yy,w,k,'wood',3)
        for j in range(3): 
            a=yy+k*(.2+.28*j); s+=L(f'M{x+10+r.random()*40:.0f} {a:.0f}C{x+w*.3:.0f} {a-3+r.random()*6:.0f} {x+w*.6:.0f} {a-4+r.random()*8:.0f} {x+w-10-r.random()*60:.0f} {a:.0f}','wood2',1.8)
        s+=R(x,yy+k-6,w,6,m('V',.22),2,'class="mx"')
    for q in (x+3,x+w-29): s+=R(q,y-10,26,h+14,'wood2',3)+E(q+13,y+k*.45,3,3,'violet')+E(q+13,y+k*1.5+8,3,3,'violet')
    return s
def cartello(x,y,a,b,rot,col='paper',w=190,px=54,stelo=80,f='violet'):
    s=R(-5,30,10,stelo,'wood2',2)+R(-w/2+5,-41+6,w,82,m('V',.4),4,'class="mx"')+R(-w/2,-41,w,82,col,4)+T(0,4,a,f,px,'Pen')+T(0,31,b,'coral' if col!='coral' else 'paper',29,'Pen')
    return G(s,f'translate({x},{y}) rotate({rot})')
def pillola(nome,W=1080,y=240,fondo='ink',testo='paper'):
    # stessa targhetta delle altre rubriche
    w=66+len(nome)*22+150; x=W/2-w/2
    return R(x,y-31,w,62,fondo,31)+f'<text x="{W/2}" y="{y+12}" text-anchor="middle" fill="{c(testo)}"><tspan font-family="Int" font-weight="800" font-size="32" letter-spacing="1">{nome}</tspan><tspan font-family="Ser" font-style="italic" font-size="39" dx="10">da vicino</tspan></text>'

def didasc(x,y,pre,key,post,px=42):
    """sottotitolo: striscia di carta, la parola che si sta dicendo e' evidenziata"""
    from PIL import ImageFont
    import os
    f=ImageFont.truetype('f/int800.ttf',px); w=lambda t:f.getlength(t)
    sp=w(' '); a,b,d=w(pre),w(key),w(post); tot=a+b+d+(sp*1.9 if pre else 0)+(sp if post and post[0] not in '.,!?' else 0)
    x0=x-tot/2; s=R(x0-22,y-px*.98,tot+44,px*1.52,'violet',8)
    xx=x0+a+(sp*1.9 if pre else 0); s+=R(xx-9,y-px*.86,b+18,px*1.22,'yellow',6)
    t=lambda q,u,co:f'<text x="{q:.1f}" y="{y}" font-family="Int" font-weight="800" font-size="{px}" fill="{c(co)}">{u}</text>'
    s+=t(x0,pre,'paper')+t(xx,key,'violet')+t(xx+b+(sp*1.9 if post and post[0] not in '.,!?' else 0),post,'paper')
    return s
