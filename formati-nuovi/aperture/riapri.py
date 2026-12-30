"""riapri.py <id>... : inizio forte per un reel gia' finito, senza voce nuova. Riordina pezzi del video (aperture.py + tagli.json), titolo grande dal primo fotogramma, foglio di carta sui tagli.
Uscita /home/claude/lab/out5/<id>.mp4 e foglio .jpg"""
import sys,json,os,subprocess,numpy as np,cv2,math,time
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'/home/claude/lab'); from aperture import S
L='/home/claude/lab'; FE=json.load(open(L+'/fermi.json')); R=json.load(open(L+'/rifare.json')); P=json.load(open(L+'/tagli.json')); D=json.load(open(L+'/ritardi.json')) if os.path.exists(L+'/ritardi.json') else {}
W,H,FPS,SR=1080,1920,30,48000; OUT=L+'/out5'; os.makedirs(OUT,exist_ok=True)
NOMI={'prati':'RIONE PRATI','aurelio':'QUARTIERE AURELIO','marconi':'QUARTIERE MARCONI','cassia':'LUNGO LA CASSIA','trieste-salario':'QUARTIERI TRIESTE E SALARIO','torre-angela':'TORRE ANGELA'}
LUOGO={'chi-era-montesacro-8':'VICINO A MONTESACRO','quiz-quizzone-trieste-salario-4':'ACCANTO AL QUARTIERE TRIESTE','scritto-qui-torre-angela-03-tanto-poco-il-primo-giorno':'TORRE MAURA','scritto-qui-torre-angela-01-a-tor-bella-monaca-non-piove-mai':'TOR BELLA MONACA','scritto-qui-torre-angela-04-leggere-dante-a-tor-bella-monaca':'TOR BELLA MONACA','vip-torre-angela-damiano-e-fabio-d-innocenzo':'TOR BELLA MONACA','vip-torre-angela-lamberto-maggiorani':'TORRE GAIA','vip-torre-angela-michael-folorunsho':'TORRENOVA','scritto-qui-ostia-05-la-meta-di-sophia':'ACILIA','scritto-qui-marconi-02-corviale-una-favola-romana':'CORVIALE'}
CRM,NE,RO,GI=(247,236,210),(20,16,20),(212,42,30),(245,184,46)
rng=np.random.default_rng(5)
def rum(n,s): x=np.interp(np.arange(n),np.arange(0,n+s,s),rng.normal(size=len(np.arange(0,n+s,s)))); return x
def striscia(txt,font,sz,bg,fg,maxw,rot):
    f=ImageFont.truetype(font,sz); w=f.getbbox(txt)[2]; pad=int(sz*.32); h=int(sz*1.22); im=Image.new('RGBA',(w+2*pad+40,h+40),(0,0,0,0)); d=ImageDraw.Draw(im); x0,x1,y0,y1=20,20+w+2*pad,20,20+h
    up=[(x,y0+rum(1,1)[0]*0+3*math.sin(x*.05)+rng.uniform(-3,3)) for x in range(x0,x1,14)]; dn=[(x,y1+3*math.sin(x*.043+1)+rng.uniform(-3,3)) for x in range(x1,x0,-14)]
    ri=[(x1+rng.uniform(-7,7),y) for y in range(y0,y1,11)]; le=[(x0+rng.uniform(-7,7),y) for y in range(y1,y0,-11)]
    d.polygon(up+ri+dn+le,fill=bg+(255,)); bb=f.getbbox(txt); d.text((x0+pad,(y0+y1)//2-(bb[1]+bb[3])//2),txt,font=f,fill=fg+(255,))
    k=min(1,maxw/im.width); ky=max(k,min(1,k**.45)) if 'bowlby' in font else k; im=im.resize((int(im.width*k),int(im.height*ky)),Image.LANCZOS).rotate(rot,expand=True,resample=Image.BICUBIC); a=np.array(im).astype(np.float32); s=np.zeros((a.shape[0]+16,a.shape[1]+16,4),np.float32)
    s[12:12+a.shape[0],9:9+a.shape[1],3]=a[...,3]*.38; al=a[...,3:]/255; z=s[:a.shape[0],:a.shape[1]]; z[...,:3]=a[...,:3]*al+z[...,:3]*(1-al); z[...,3:]=a[...,3:]+z[...,3:]*(1-al); return s
def metti(fr,s,cx,cy,k=1.,op=1.):
    if k!=1: s=cv2.resize(s,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR)
    h,w=s.shape[:2]; x,y=int(cx-w/2),int(cy-h/2); x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return
    q=s[y0-y:y1-y,x0-x:x1-x]; a=q[...,3:]/255*op; z=fr[y0:y1,x0:x1].astype(np.float32); fr[y0:y1,x0:x1]=np.clip(z*(1-a)+q[...,:3]*a,0,255).astype(np.uint8)
def foglio():
    w=1500; g=np.full((H,w,3),(243,230,204),np.float32); n=cv2.resize(rng.normal(size=(H//3,w//3)).astype(np.float32),(w,H))*5; m=cv2.resize(rng.normal(size=(12,9)).astype(np.float32),(w,H),interpolation=cv2.INTER_CUBIC)*7; g+=(n+m)[...,None]
    y=np.arange(H); e0=60+26*np.interp(y,np.arange(0,H+90,90),rng.normal(size=len(np.arange(0,H+90,90))))+7*np.interp(y,np.arange(0,H+14,14),rng.normal(size=len(np.arange(0,H+14,14)))); e1=w-60+26*np.interp(y,np.arange(0,H+90,90),rng.normal(size=len(np.arange(0,H+90,90))))+7*np.interp(y,np.arange(0,H+14,14),rng.normal(size=len(np.arange(0,H+14,14))))
    X=np.arange(w)[None]; a=((X>e0[:,None])&(X<e1[:,None])).astype(np.float32); bordo=(((X-e0[:,None])<16)|((e1[:,None]-X)<16)); g[bordo]=(255,252,244); sh=cv2.GaussianBlur(a,(0,0),16)*.4; al=np.maximum(a,sh); col=np.where(a[...,None]>0,g,0); return np.dstack([np.clip(col,0,255),al*255]).astype(np.float32)
FG=foglio()
def cartello(nome,G,quiz):
    f=lambda n,z:ImageFont.truetype(L+'/ttf/'+n,z); w=1000 if quiz else 980; hb=104; hr=124; h=hb+hr*len(G)+34; im=Image.new('RGBA',(w+60,h+60),(0,0,0,0)); d=ImageDraw.Draw(im); ox,oy=30,30
    def torn(x0,y0,x1,y1,c,j=4,passo=12):
        up=[(x,y0+rng.uniform(-j,j)) for x in range(x0,x1,passo)]; dn=[(x,y1+rng.uniform(-j,j)) for x in range(x1,x0,-passo)]; ri=[(x1+rng.uniform(-j,j),y) for y in range(y0,y1,passo)]; le=[(x0+rng.uniform(-j,j),y) for y in range(y1,y0,-passo)]; d.polygon(up+ri+dn+le,fill=c+(255,))
    torn(ox-6,oy-6,ox+w+6,oy+h+6,(255,252,244),6); torn(ox+4,oy+4,ox+w-4,oy+h-4,(36,80,138) if quiz else CRM,3)
    d.rectangle((ox+4,oy+4,ox+w-4,oy+hb),fill=NE+(255,))
    def testo(t,fn,z,cx,cy,mw,c,al='m',sy=1.):
        q=f(fn,z); bb=q.getbbox(t); tw,th=bb[2]-bb[0],bb[3]-bb[1]; T=Image.new('RGBA',(tw+8,th+8),(0,0,0,0)); ImageDraw.Draw(T).text((4-bb[0],4-bb[1]),t,font=q,fill=c+(255,)); k=min(1,mw/T.width); T=T.resize((max(1,int(T.width*k)),int(T.height*(k if k>.72 and not quiz else max(k,k**.4)))),Image.LANCZOS); x={'m':cx-T.width/2,'l':cx,'r':cx-T.width}[al]; im.alpha_composite(T,(int(x),int(cy-T.height/2)))
    if quiz: testo(nome,FB,62,ox+34,oy+hb/2+3,480,GI,'l'); testo('IL QUIZZONE',FB,62,ox+w-34,oy+hb/2+3,420,CRM,'r')
    else: testo(nome,FO,62,ox+w/2,oy+hb/2+3,w-80,CRM)
    cols=[(CRM,NE),(RO,CRM),(GI,NE)]
    for n,g in enumerate(G):
        y=oy+hb+16+hr*n
        if quiz: torn(ox+16+(n%2)*8,y+1,ox+w-16-((n+1)%2)*8,y+hr-3,cols[n][0],3); testo(g,FB,96,ox+w/2,y+hr/2,w-86,cols[n][1])
        else: testo(g,FA,104,ox+w/2,y+hr/2+4,w-70,NE if (n==0 and len(G)>1) else RO)
    im=im.rotate(-.7 if quiz else .6,expand=True,resample=Image.BICUBIC); a=np.array(im).astype(np.float32); al=a[...,3:]/255; sh=np.zeros((a.shape[0]+30,a.shape[1]+30),np.float32); sh[20:20+a.shape[0],16:16+a.shape[1]]=a[...,3]; sh=cv2.GaussianBlur(sh,(0,0),9)*.45; z=np.zeros((sh.shape[0],sh.shape[1],4),np.float32); z[...,3]=sh; r=z[:a.shape[0],:a.shape[1]]; r[...,:3]=a[...,:3]*al; r[...,3:]=a[...,3:]+r[...,3:]*(1-al); m=r[...,3:]/255; r[...,:3]=np.where(m>0,r[...,:3]/np.maximum(m,1e-3),0); return np.clip(z,0,255)
T5=json.load(open(L+'/trascritti.json'))
def leggi_a(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
SFX={}
def sfx(n):
    if n not in SFX:
        for c in (f'{L}/kit/sfx/{n}',f'{L}/magazzino/effetti/{n}',f'/home/claude/da-vicino-materiali/effetti/{n}'):
            if os.path.exists(c): SFX[n]=leggi_a(c); break
    return SFX[n]
def fai(i):
    t0=time.time(); u=R[i]; src=L+'/orig/'+i+'.mp4'; seg=[list(x) for x in P[i]]; G=S[i][1]; quiz=u['rubrica']=='Il Quizzone'; dl=D.get(i,0.)
    x=leggi_a(src); nT=[]; A=[]; tot=0; giunti=[]; dv=int(float(subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',src],capture_output=True,text=True).stdout.strip().strip(',')))
    f=int(.022*SR); mono=np.abs(x).mean(1); env=np.convolve(mono,np.ones(480)/480,'same')
    for j,(a,b) in enumerate(seg):
        b=min(b,dv/FPS); fa,fb=round(a*FPS),round(b*FPS); y=x[int(fa/FPS*SR):int(fb/FPS*SR)].copy()
        ext=0
        if j<len(seg)-1:   # pausa vera prima del pezzo dopo: almeno .34 s tra le parole
            sg=.18*np.percentile(env,90); e=env[int(fa/FPS*SR):int(fb/FPS*SR)]; k=np.nonzero(e>sg)[0]; coda=(len(e)-k[-1])/SR if len(k) else 0; na=round(seg[j+1][0]*FPS)/FPS; e2=env[int(na*SR):int((na+1)*SR)]; k2=np.nonzero(e2>sg)[0]; testa=k2[0]/SR if len(k2) else 0
            ext=max(0,math.ceil((.34-coda-testa)*FPS))
            if ext:
                m=int(ext/FPS*SR); q=x[int(fb/FPS*SR)-int(.05*SR):int(fb/FPS*SR)][:, :]; r=np.tile(np.concatenate([q,q[::-1]]),(math.ceil(m/len(q)/2)+1,1))[:m]; y=np.concatenate([y,r])
        if len(y)>2*f:
            if j: y[:f]*=np.linspace(0,1,f)[:,None]
            if j<len(seg)-1: y[-f:]*=np.linspace(1,0,f)[:,None]
        A.append(y); nT.append((fa,fb,ext)); tot+=fb-fa+ext; giunti.append(tot)
    y=np.concatenate(A); y=np.concatenate([y,np.zeros((max(0,int(tot/FPS*SR)-len(y)),2),np.float32)])[:int(tot/FPS*SR)]
    def suona(n,t,db,mx=1.2):
        z=sfx(n)[:int(mx*SR)]*10**(db/20); k=int(t*SR); m=min(len(z),len(y)-k); y[k:k+m]+=z[:m]
    for g in giunti[:-1]: suona('strappo-0%d.wav'%(1+g%3) if quiz else 'esperimento-carta-01.mp3',max(0,g/FPS-.22),-11 if quiz else -13)
    if G: suona('botto-01.wav',0,-14)
    pk=np.abs(y).max(); y*=min(1,.80/pk) if pk>.80 else 1
    aw=f'/tmp/r5-{os.getpid()}.wav'; import soundfile as sf; sf.write(aw,y,SR); import re; lu0=float(re.findall(r'I:\s+(-?[\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',aw,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[-1])[0]); vol=max(-3,min(3,-14.5-lu0))
    # titolo: un cartello pieno, copre le scritte della scena
    nome=LUOGO.get(i) or NOMI.get(u['account']) or u['account'].upper().replace('-',' '); CA=cartello(nome,G,quiz) if G else None
    h1=(giunti[0]/FPS); via=min(h1-.25,2.3 if quiz else 1.9)
    MB=int(min(2600,10.0e6*8/(tot/FPS)/1000-210))
    enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',aw,'-af',f'volume={vol:.2f}dB,alimiter=limit=0.82:level=0','-c:v','libx264','-preset','medium','-crf','21','-maxrate',f'{MB}k','-bufsize',f'{MB*2}k','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',f'{OUT}/{i}.mp4'],stdin=subprocess.PIPE)
    n=0; nb=W*H*3; mz=5
    for j,(fa,fb,ext) in enumerate(nT):
        sal=round(dl*FPS) if j==0 else 0; f0=fa+sal
        dec=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{max(0,f0/FPS-.002):.4f}','-i',src,'-frames:v',str(fb-f0),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=nb*2); ult=None; coda=[]; first=True; k=0
        def scrivi(fr):
            nonlocal n
            t=n/FPS; dire=[(g,q) for q,g in enumerate(giunti[:-1]) if g-mz<=n<g+mz]; tit=G and t<via+.2
            if tit or dire:
                fr=fr.copy()
                if tit:
                    o=(t-via)/.2; kk=1+.045*math.exp(-t*9)*math.cos(t*26); d=t-.45; kk*=1+(.03*math.exp(-d*9) if 0<d<.6 else 0)
                    metti(fr,CA,W/2,282-20+CA.shape[0]/2-(1100*max(0,o)**2),kk)
                for g,q in dire:
                    v=(n-(g-mz))/(2*mz-1); xl=1080-v*(1080+1500) if q%2==0 else -1500+v*(1080+1500); metti(fr,FG,xl+750,H/2)
            enc.stdin.write(fr.tobytes()); n+=1
        nx=[q[1] for q in T5[i] if q[1]>=fb/FPS-.12]; fermo=round((nx[0]-.55)*FPS) if j==0 and nx else round(FE[i]*FPS) if fa==0 and i in FE else 10**9
        while k<fb-f0:
            b=dec.stdout.read(nb)
            if len(b)<nb: break
            fr=np.frombuffer(b,np.uint8).reshape(H,W,3) if (f0+k<fermo or ult is None) else ult; k+=1
            if first:
                for _ in range(sal): scrivi(fr)
                first=False
            scrivi(fr); ult=fr
        while k<fb-f0: scrivi(ult); k+=1
        for _ in range(ext): scrivi(ult)
        dec.stdout.close(); dec.wait()
    enc.stdin.close(); enc.wait(); os.remove(aw)
    lu=subprocess.run(['ffmpeg','-hide_banner','-i',f'{OUT}/{i}.mp4','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary')[-1]; import re
    print(i[:46],'durata %.1f -> %.1f'%(dv/FPS,n/FPS),'apertura %.1f s'%h1,'giunti',[round(g/FPS,1) for g in giunti[:-1]],'pause',[q[2] for q in nT],'LUFS',re.findall(r'I:\s+(-?[\d.]+)',lu)[0],'picco',re.findall(r'Peak:\s+(-?[\d.]+)',lu)[-1],'%d s'%(time.time()-t0),flush=True)
FA=FB=FO=None
def fonti():
    global FA,FB,FO
    F=os.listdir(L+'/ttf'); print(F)
if __name__=='__main__':
    c=json.load(open(L+'/caratteri.json')); FA,FB,FO=c['paper'],c['quiz'],c['nome']
    for i in sys.argv[1:]: fai(i)
