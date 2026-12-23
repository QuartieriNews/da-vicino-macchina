"""recupera_voce.py <reel del repository> <nome lab> <puntata di Perché…?, es. garbatella-04> <video finito.mp4> [frasi, come in righe.py: "0,2,3<parola,…"]
Prepara la cartella del lab <nome> (scena.js + mix.json) di un reel fatto in un'altra chat e ritaglia la sua voce dal magazzino:
capisce le righe dal video finito (Whisper) o da voce.json, trova la velocità e controlla con l'audio del video che ogni riga coincida."""
import sys,json,os,re,shutil,subprocess,difflib,unicodedata,numpy as np,soundfile as sf
sys.path.insert(0,"/home/claude/lab/tools"); from bordi import bordi
reel,n,pun,mp4=sys.argv[1:5]; FR=sys.argv[5] if len(sys.argv)>5 else None; L="/home/claude/lab"; S=f"/home/claude/da-vicino-macchina/formati-nuovi/reel/{reel}"; D=f"{L}/{n}"; os.makedirs(D,exist_ok=True)
for f in ("scena.js","mix.json"): shutil.copy(f"{S}/{f}",D)
subprocess.run(["bash",f"{L}/tools/voce.sh",f"perche-{pun}.mp3",n,pun],check=True,stdout=subprocess.DEVNULL)
W=json.load(open(f"{L}/voci/{n}.w.json")); x,sr=sf.read(f"{L}/voci/{n}.wav"); m=json.load(open(f"{D}/mix.json")); V=m["voce"]
q=lambda s:re.sub(r"[^a-z0-9]","","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn"))
raw=lambda f,r:np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(r),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
righe=[]
if os.path.exists(f"{S}/voce.json"):
    J=json.load(open(f"{S}/voce.json"))
    for k,v in enumerate(V):
        r=J[v["r"]] if "n" not in J[0] else next(j for j in J if j["n"]==v["n"] and j["r"]==v["r"]); righe.append([[p[0],p[1],p[2]] for p in r["parole"]])
else:
    from faster_whisper import WhisperModel
    s,_=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2).transcribe(raw(mp4,16000),language="it",beam_size=3,word_timestamps=True)
    T=[[w.word.strip(),w.start,w.end] for z in s for w in z.words]
    for k,v in enumerate(V):
        a=v["t"]; b=V[k+1]["t"] if k+1<len(V) else m["dur"]; righe.append([[w[0],w[1]-a,w[2]-a] for w in T if a-.08<=(w[1]+w[2])/2<b-.03])
if FR and len(FR.split(","))!=len(V): sys.exit(f"{len(FR.split(','))} frasi per {len(V)} righe")
A=[];chi=[]
for k,r in enumerate(righe):
    for w in r: A.append(q(w[0])); chi.append((k,w))
B=[q(w[0]) for w in W]; M={}
for a,b,c in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks():
    for d in range(c): M.setdefault(chi[a+d][0],[]).append((b+d,chi[a+d][1]))
F=[];c=0
for i,w in enumerate(W):
    if re.search(r"[.?!:]»?$",w[0]): F.append((c,i)); c=i+1
R=[];vel=[]
for k,r in enumerate(righe):
    if k not in M: print("RIGA NON TROVATA",k," ".join(w[0] for w in r)); R.append(None); continue
    i,j=M[k][0][0],M[k][-1][0]; fi=next(f for f in F if f[0]<=i<=f[1]); fj=next(f for f in F if f[0]<=j<=f[1])
    if fi!=fj and j-fj[0]<=1 and fj[1]-j>1: j=fj[0]-1; fj=next(f for f in F if f[0]<=j<=f[1])   # parole della riga dopo
    if fi!=fj and fi[1]-i<=1 and i-fi[0]>1: i=fi[1]+1; fi=next(f for f in F if f[0]<=i<=f[1])   # parole della riga prima
    if i-fi[0]<=2: i=fi[0]
    if fj[1]-j<=2: j=fj[1]
    k0=next(z for z,w in enumerate(r) if w is M[k][0][1]); k1=len(r)-1-next(z for z,w in enumerate(r) if w is M[k][-1][1])
    if k0>=2 and i!=fi[0] and i-k0<=fi[0]+2: i=fi[0]          # parole capite male da Whisper all'inizio o alla fine della riga
    if k1>=2 and j!=fj[1] and j+k1>=fj[1]-2: j=fj[1]
    if R and R[-1] and i<=R[-1][1]: i=R[-1][1]+1
    p=[(W[b][1],w[1]) for b,w in M[k]]
    if len(p)>3: vel.append((p[-1][0]-p[0][0])/max(.1,p[-1][1]-p[0][1]))
    R.append([i,j])
ve=float(np.median(vel)); ve=round(ve,2); print("velocità stimata",ve,[round(v,2) for v in vel])
def taglia(ve,pa):
    if FR: return subprocess.run([sys.executable,f"{L}/tools/righe.py",n,str(ve),str(pa),FR],text=True,check=True,capture_output=True).stdout
    out=[]
    for i,j in R:
        a,b=W[i][1],W[j][2]; pr=W[i-1][2] if i else 0; su=W[j+1][1] if j+1<len(W) else None; a0,b0=bordi(x,sr,0,0,b,a,pr,su); out.append([a0,b0," ".join(w[0] for w in W[i:j+1])])
    return subprocess.run([sys.executable,f"{L}/tools/taglia.py",n,str(ve),str(pa)],input=json.dumps(out),text=True,check=True,capture_output=True).stdout
# controllo: inviluppo della riga ritagliata contro l'audio del video finito
h=480; Y=raw(mp4,48000); env=lambda y:np.sqrt(np.mean(y[:len(y)//h*h].reshape(-1,h)**2,axis=1)+1e-9); EY=env(Y)
def prova():
    Q=[]
    for k,v in enumerate(V):
        e=env(raw(f"{L}/voci/{n}/{k:02d}.wav",48000)); i=int(round(v["t"]*100)); best=(-1,0)
        for s in range(-12,13):
            y=EY[max(0,i+s):i+s+len(e)]; l=min(len(y),len(e)); 
            if l>20: c=np.corrcoef(y[:l],e[:l])[0,1]; best=max(best,(c,s))
        Q.append(best)
    return Q
mig=None
for vv,pa in [(round(ve+d,2),.26) for d in (-.03,-.02,-.01,0,.01,.02,.03)]+[(None,p) for p in (.22,.24,.28,.3)]:
    if 1:
        if vv is None: vv=mig[1]
        taglia(vv,pa); Q=prova(); s=np.mean([c for c,_ in Q]); 
        if mig is None or s>mig[0]: mig=(s,vv,pa,Q)
s,vv,pa,Q=mig; print(taglia(vv,pa)); print("scelta velocità",vv,"pausa",pa,"somiglianza media %.3f"%s,"minima %.3f"%min(c for c,_ in Q),"spostamenti",[b for _,b in Q])
G=json.load(open(f"{L}/voci/{n}/righe.json"))
for k,v in enumerate(V):
    f=v["t"]+G[k]["dur"]; d=(V[k+1]["t"] if k+1<len(V) else m["dur"])-f
    if d<.05: print("ATTENZIONE riga",k,"si sovrappone alla successiva di %.2f"%-d)
    v["n"]=n; v["r"]=k
json.dump(m,open(f"{D}/mix.json","w"),ensure_ascii=False)
