"""stampa a tre inchiostri: ogni colore e' una ricetta di densita' (V viola, G giallo, R corallo)"""
import re,subprocess,json,os,math,random
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
INK={'V':(52,30,108),'G':(255,202,28),'R':(255,72,50)}; CARTA=(255,247,230)
C=dict(paper=(0,0,0),crema=(0,.13,.04),muro=(0,.20,.05),yellow=(0,1,0),yel2=(0,.55,.04),orange=(0,1,.52),coral=(0,.2,1),pink=(0,.05,.42),pink2=(0,.03,.2),
 p1=(0,.28,.24),p2=(.10,.46,.40),p3=(.36,.62,.55),p4=(.62,.6,.5),violet=(1,0,0),vio2=(.72,0,0),vio3=(.52,0,.04),lilac=(.32,0,.07),lil2=(.16,0,.03),plum=(.8,0,.75),olive=(.42,1,0),oliv2=(.2,.95,0),
 ink=(1,.4,.35),wood=(.06,.5,.27),wood2=(.22,.66,.42),wood3=(.5,.7,.5),brick=(.1,.62,.7),brick2=(.22,.68,.8),grey=(.22,.12,.05),grey2=(.4,.15,.08))
def c(n): return '{{%s}}'%n
def m(k,d): return '{{*%s:%.3f}}'%(k,d)   # velo: aggiunge densita' solo su un inchiostro (da usare con class=mx)
def piastra(svg,k):
    i='VGR'.index(k)
    def f(q):
        s=q.group(1)
        if s[0]=='*': kk,d=s[1:].split(':'); d=float(d) if kk==k else 0
        else: d=C[s][i]
        v=round(255*(1-d)); return f'#{v:02x}{v:02x}{v:02x}'
    return re.sub(r'\{\{(.*?)\}\}',f,svg)
HEAD='''<!doctype html><meta charset=utf8><style>@font-face{font-family:Gas;src:url(f/gas.woff2)}@font-face{font-family:Pen;src:url(f/pen.woff2)}@font-face{font-family:Ser;src:url(f/ser.woff2);font-style:italic}@font-face{font-family:Int;src:url(f/inter.woff2);font-weight:100 900}
body{margin:0;background:#fff}svg{display:block}.mx{mix-blend-mode:multiply}text{text-rendering:geometricPrecision}</style>'''
def stampa(nome,svg,W=1080,H=1920,scala=2,grana=1.0,seme=3):
    for k in 'VGR':
        s=piastra(svg,k); open(f'_{nome}_{k}.html','w').write(HEAD+f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'+s+'</svg>')
    js=f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:{W},height:{H}}},deviceScaleFactor:{scala}}});p.on('console',m=>console.log(m.text()));
for(const k of 'VGR'){{await p.goto('file://'+process.cwd()+'/_{nome}_'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({{path:'_{nome}_'+k+'.png'}})}}await b.close()}})()"""
    open('_r.js','w').write(js); subprocess.run(['node','_r.js'],check=True)
    r=np.random.default_rng(seme); h,w=H*scala,W*scala
    out=np.ones((h,w,3),np.float32)*np.array(CARTA,np.float32)/255
    fibra=gaussian_filter(r.standard_normal((h,w)).astype(np.float32),2.2*scala/2); fibra/=fibra.std(); out*=(1+.008*fibra)[...,None]
    reg={'G':(1,-1),'R':(-1,1.5),'V':(0,0)}
    for k in 'GRV':
        D=1-np.asarray(Image.open(f'_{nome}_{k}.png').convert('L'),np.float32)/255
        dx,dy=reg[k]; a_,b_=round(dy*scala),round(dx*scala); Q_=np.pad(D,8,mode='edge'); D=Q_[8-a_:8-a_+h,8-b_:8-b_+w]
        n=gaussian_filter(r.standard_normal((h,w)).astype(np.float32),.40*scala); n=(n-n.mean())/n.std()
        from scipy.special import ndtr
        u=ndtr(n)                                  # rumore uniforme 0-1
        dit=np.clip((D-u)*3.2+.5,0,1)                # puntinato
        cop=np.where(D>.985,1,D*(1-.5*grana)+dit*.5*grana); cop=np.where(D<.01,0,cop)
        n2=gaussian_filter(r.standard_normal((h,w)).astype(np.float32),.8*scala); n2/=n2.std()
        cop=cop*(1-.05*np.clip(n2-1.2,0,2))         # pieni non perfetti
        ink=np.array(INK[k],np.float32)/255
        out*=1-cop[...,None]*(1-ink)
    Image.fromarray((np.clip(out,0,1)*255).astype(np.uint8)).save(f'{nome}.png')
# ---------- attrezzi di disegno
def liscia(P,chiusa=True,t=.5):
    n=len(P);s=f'M{P[0][0]:.1f} {P[0][1]:.1f}'
    for i in range(n if chiusa else n-1):
        g=lambda j:P[j%n] if chiusa else P[max(0,min(n-1,j))]
        a,b,d,e=g(i-1),g(i),g(i+1),g(i+2)
        s+=f'C{b[0]+(d[0]-a[0])*t/3:.1f} {b[1]+(d[1]-a[1])*t/3:.1f} {d[0]-(e[0]-b[0])*t/3:.1f} {d[1]-(e[1]-b[1])*t/3:.1f} {d[0]:.1f} {d[1]:.1f}'
    return s+('Z' if chiusa else '')
def P(d,f,x=''): return f'<path d="{d}" fill="{c(f) if f in C else f}" {x}/>'
def L(d,f='ink',w=4,x=''): return f'<path d="{d}" fill="none" stroke="{c(f)}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>'
def R(x,y,w,h,f,r=0,e=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{c(f) if f in C else f}" {e}/>'
def E(x,y,a,b,f,e=''): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" fill="{c(f) if f in C else f}" {e}/>'
def G(s,tr='',e=''): return f'<g transform="{tr}" {e}>{s}</g>'
def T(x,y,s,f,px,fam='Gas',e='',an='middle'): return f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{px}" text-anchor="{an}" fill="{c(f)}" {e}>{s}</text>'
def velo(d,k='V',v=.3): return f'<path class="mx" d="{d}" fill="{m(k,v)}"/>'
