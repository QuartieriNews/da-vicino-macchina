"""rio.py <id> [prova]: cambia una o piu' frasi di un reel gia' fatto (stesso tempo) e ridisegna solo quei secondi"""
import sys,json,os,re,shutil,subprocess,numpy as np,soundfile as sf
L='/home/claude/lab'; F='/home/claude/da-vicino-macchina/formati-nuovi'; sys.path.insert(0,'/tmp/pr'); from cfg import CFG
i=sys.argv[1]; c=CFG[i]; n=c['n']; D=f'{L}/{n}'; S=f"{F}/reel/{c['reel']}"; V=f'{L}/voci'; os.chdir(L); run=lambda *a,**k:subprocess.run([str(x) for x in a],check=True,**k)
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def audio(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
os.makedirs(D,exist_ok=True)
for f in('scena.js','mix.json','stile.css'):
    if os.path.exists(f'{S}/{f}'): shutil.copy(f'{S}/{f}',D)
if c.get('ritagli'): c['ritagli'](D,S)
m=json.load(open(f'{D}/mix.json'))
if c.get('mp3'):   # voce salvata in un solo mp3
    run('python3','tools/riprendi_voce.py',c['reel'],n,c['mp3'],stdout=subprocess.DEVNULL); m=json.load(open(f'{D}/mix.json'))
de=0
if c.get('allunga'):   # tutto quello che viene dalla riga k in poi parte de secondi dopo
    k,de=c['allunga']; t0=m['voce'][k]['t']-.02
    for v in m['voce']+m['sfx']: v['t']=round(v['t']+(de if v['t']>=t0 else 0),3)
    m['dur']=round(m['dur']+de,2); json.dump(m,open(f'{D}/mix.json','w'),ensure_ascii=False)
if c.get('sposta'):
    for k,t in c['sposta'].items(): m['voce'][k]['t']=t
    json.dump(m,open(f'{D}/mix.json','w'),ensure_ascii=False)
# le frasi nuove (sempre a partire dalle righe di prima)
for w in {v['n'] for v in m['voce']}:
    if c.get('mp3'): break
    if not os.path.exists(f'{V}/{w}.prima'): shutil.copytree(f'{V}/{w}',f'{V}/{w}.prima')
    else: shutil.rmtree(f'{V}/{w}'); shutil.copytree(f'{V}/{w}.prima',f'{V}/{w}')
for k,(fonte,riga,*x) in c['frasi'].items():
    v=m['voce'][k]; R=json.load(open(f"{V}/{v['n']}/righe.json")); r=R[v['r']]; W=json.load(open(f'{V}/{fonte}.json')); P=[w for w in W if w['r']==riga]
    if x: P=P[x[0]:x[1]]
    a,b=P[0]['s'],P[-1]['e']; tx=' '.join(w['w'] for w in P); q=f'{n}f{k}'; shutil.copy(f'{V}/{fonte}.wav',f'{V}/{q}.wav'); json.dump([[w['w'],w['s'],w['e']] for w in W],open(f'{V}/{q}.w.json','w'),ensure_ascii=False)
    pr=[w['e'] for w in W if w['e']<=a+.01]; su=[w['s'] for w in W if w['s']>=b-.01]; A=max(a-.10,((pr[-1]+a)/2 if pr else 0)); B=min(b+.22,((su[0]+b)/2 if su else b+.22))
    vecchia=r['parole'][(c['tieni'][k]-1) if k in c.get('tieni',{}) else -1][2]-r['parole'][0][1]; dopo=m['voce'][k+1]['t'] if k+1<len(m['voce']) else m['dur']; vel=1.0
    for g in range(14):
        run('python3','tools/taglia.py',q,vel,c.get('pausa',.26),input=json.dumps([[A,B,tx]]).encode(),stdout=subprocess.DEVNULL); z=json.load(open(f'{V}/{q}/righe.json'))[0]; nuova=z['parole'][-1][2]-z['parole'][0][1]
        if nuova<=vecchia*1.02+.03+c.get('margine',0)+(de if c.get('allunga',(0,))[0]==k+1 else 0) and v['t']+z['dur']<=dopo+.10: break
        vel=round(vel+.02,2)
    print(f"riga {k}: «{r['testo']}» {vecchia:.2f}s -> «{tx}» {nuova:.2f}s vel {vel}")
    # volume come la frase vecchia
    e=lambda f:(lambda y:np.sqrt(np.mean(y[np.abs(y)>.02]**2)))(audio(f)[:,0]); g0=e(f"{V}/{v['n']}/{v['r']:02d}.wav"); g1=e(f'{V}/{q}/00.wav')
    y,sr=sf.read(f'{V}/{q}/00.wav'); y=y*(g0/g1); y=y/max(1,np.abs(y).max()/.98); o=r['parole'][0][1]-z['parole'][0][1]
    if o>0.005: y=np.concatenate([np.zeros(int(o*sr)),y])
    else: o=0
    N1=[[c.get('scrivi',{}).get(w,w),round(s+o,3),round(t+o,3)] for w,s,t in z['parole']]
    if k in c.get('tieni',{}): N1+=r['parole'][c['tieni'][k]:]
    sf.write(f"{V}/{v['n']}/{v['r']:02d}.wav",y,sr); r.update(testo=' '.join(w[0] for w in N1),dur=round(len(y)/sr,3),parole=N1); json.dump(R,open(f"{V}/{v['n']}/righe.json",'w'),ensure_ascii=False,indent=0)
s=open(f'{D}/scena.js').read()
for a,b in c.get('scena',[]):
    assert a in s,f'non trovo {a}'; s=s.replace(a,b)
if de: s,z=re.subn(r'\bDUR=[\d.]+',f"DUR={m['dur']}",s); assert z>=1
open(f'{D}/scena.js','w').write(s)
run('python3','tools/materiali.py',n); print(subprocess.run(['python3','tools/mix.py',n],capture_output=True,text=True,check=True).stdout.strip().split('\n')[-1])
run('bash',f"tools/{c['crea']}.sh",n,*c.get('pag',('PRATI','pratidavicino','Prati da vicino')))
q=f'{D}/assets/carta.js'; z=open(q).read()+'\n'+open(f'{L}/kit/pezzi.js').read(); open(q,'w').write(z+"""
;(function(){var v=CARTA.ancora,N=function(s){return s.toLowerCase().replace(/[.,:;?!«»]/g,'')};CARTA.ancora=function(w,n){try{return v(w,n)}catch(e){n=n||0;for(var i=0;i<PAROLE.length;i++)if(N(PAROLE[i][0]).indexOf(N(w))===0&&n--===0)return PAROLE[i][1];throw new Error('ancora '+w)}}})();
""")
if len(sys.argv)>2 and sys.argv[2]=='prova':
    T=[str(round(a+(b-a)*q,2)) for a,b in c['pezzi'] for q in(.08,.3,.5,.7,.97)]; run('node','tools/scatti.mjs',n,f'/tmp/pr/{n}.jpg',*T); sys.exit()
o=c['orig']; o=o if o.startswith('/') else f'{L}/{o}'; X=audio(o); N=audio(f'{D}/assets/mix.wav'); fine=dur(o)
import cv2
def quadro(f,t):
    z=subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,t):.4f}','-i',f,'-frames:v','1','-vf','scale=270:480','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout; return np.frombuffer(z[:270*480],np.uint8).astype(float)
Y=X.copy(); pz=[]
if de: Y=N.copy()
for j,(a,b) in enumerate(c['pezzi']):
    b=min(b,fine+de); run('node','/tmp/pr/pezzo.mjs',n,a,b,f'/tmp/pr/{n}-{j}.mp4'); pz.append((round(a*30),round(b*30)))
    u=quadro(f'/tmp/pr/{n}-{j}.mp4',b-a-.034); w=quadro(o,b-.034-de); print(f'pezzo {a}-{b}: differenza sull\'ultimo fotogramma {np.abs(u-w).mean():.2f}')
    if a>0: u=quadro(f'/tmp/pr/{n}-{j}.mp4',0); w=quadro(o,a-de); print(f'   sul primo {np.abs(u-w).mean():.2f}')
    # volume e passo dell'audio nuovo rispetto al vecchio, misurati dove sono uguali (dopo il pezzo)
    SR=48000; i0,i1=int(b*SR),int(min(fine,b+4)*SR); dd=int(de*SR); p,q=X[i0-dd:i1-dd].mean(1),N[i0:i1].mean(1); k=min(len(p),len(q)); p,q=p[:k],q[:k]
    best=max(((np.dot(p[2400+d:k-2400+d],q[2400:k-2400])/(np.linalg.norm(p[2400+d:k-2400+d])*np.linalg.norm(q[2400:k-2400])+1e-9)),d) for d in range(-2400,2401,24)); gv=np.dot(p,q)/(np.dot(q,q)+1e-9); print(f'   audio: somiglianza {best[0]:.3f}, passo {best[1]/48:.1f} ms, volume x{gv:.2f}')
    if len(q)<48000: print('   (in fondo: volume come sopra)'); gv=gv0; best=(1,0)
    ia,ib=int(a*SR),int(b*SR); rr=lambda y:np.sqrt((y**2).mean()+1e-12)
    if not de and a==0: gv=rr(X[ia:ib])/rr(N[ia:ib]) if not(best[0]>.95 and .8<gv<1.25) else gv; print(f'   volume usato x{gv:.2f}')
    gv0=gv
    if de: continue   # l'audio nuovo e' gia' al volume giusto
    gv=c.get('volume',gv if best[0]>.6 or a==0 else gv0); ia,ib=int(a*SR),int(b*SR); z=N[ia:ib]*gv; f=int(.03*SR); h=np.ones(len(z)); 
    if a>0: h[:f]=np.linspace(0,1,f)
    if b<fine-.05: h[-f:]=np.linspace(1,0,f)
    Y[ia:ia+len(z)]=Y[ia:ia+len(z)]*(1-h)[:,None]+z*h[:,None]
aw=f'/tmp/pr/{n}.wav'; sf.write(aw,np.clip(Y,-.99,.99),48000)
I=['-i',o]; FC='';lab='';t=0;x=0
for j,(a,b) in enumerate(pz):
    I+=['-i',f'/tmp/pr/{n}-{j}.mp4']
    if a>t: FC+=f'[0:v]trim=start_frame={t-round(de*30)}:end_frame={a-round(de*30)},setpts=PTS-STARTPTS[v{x}];'; lab+=f'[v{x}]'; x+=1
    FC+=f'[{j+1}:v]trim=start_frame=0:end_frame={b-a},setpts=PTS-STARTPTS,format=yuv420p[v{x}];'; lab+=f'[v{x}]'; x+=1; t=b
if t<int((fine+de)*30)-1: FC+=f'[0:v]trim=start_frame={t-round(de*30)},setpts=PTS-STARTPTS[v{x}];'; lab+=f'[v{x}]'; x+=1
out=f'{L}/out/{n}.mp4'; run('ffmpeg','-v','error','-y',*I,'-i',aw,'-filter_complex',FC+lab+f'concat=n={x}:v=1:a=0[v]','-map','[v]','-map',f'{len(pz)+1}:a','-r','30','-c:v','libx264','-preset','medium','-crf','20','-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p','-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart',out)
print(out,round(dur(o),2),'->',round(dur(out),2),'LUFS',re.findall(r'I:\s+(-[\d.]+)',subprocess.run(['ffmpeg','-hide_banner','-i',out,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
