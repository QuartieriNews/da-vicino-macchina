"""taglia.py <nome> <vel> <pausa> < righe.json: [[inizio,fine,"testo della riga"],...] in secondi della voce intera.
Taglia dalle pause vere, accorcia le pause interne, e distribuisce le parole sui tempi di Whisper (o in proporzione)."""
import sys,json,os,shutil,subprocess,re,unicodedata,difflib,numpy as np,soundfile as sf
V="/home/claude/lab/voci"; nome,vel,PM=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); R=json.load(sys.stdin)
x,sr=sf.read(f"{V}/{nome}.wav"); WW=json.load(open(f"{V}/{nome}.w.json"))
n_=lambda s:re.sub(r"[^a-z0-9]","","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn"))
h=int(sr*.01)
D=f"{V}/{nome}"; shutil.rmtree(D,ignore_errors=True); os.makedirs(D); out=[]
for k,(a,b,txt) in enumerate(R):
    y=x[int(a*sr):int(b*sr)]; n=len(y)//h; e=20*np.log10(np.sqrt(np.mean(y[:n*h].reshape(n,h)**2,axis=1)+1e-12)+1e-9); q=e<-40
    i0=next((i for i in range(n) if not q[i]),0); i1=n-next((i for i in range(n) if not q[n-1-i]),0)
    keep=[];c=max(0,i0*.01-.03);i=i0;fine=min(n*.01,i1*.01+.08)
    while i<i1:
        if q[i]:
            j=i
            while j<i1 and q[j]: j+=1
            if (j-i)*.01>PM*vel: m=PM*vel/2; keep.append((c,i*.01+m)); c=j*.01-m
            i=j
        else: i+=1
    keep.append((c,fine))
    def mp(t):
        acc=0
        for u,v in keep:
            if t<u: return acc
            if t<=v: return acc+t-u
            acc+=v-u
        return acc
    z=np.concatenate([y[int(u*sr):int(v*sr)] for u,v in keep]).copy(); f=int(.008*sr); z[:f]*=np.linspace(0,1,f); z[-f:]*=np.linspace(1,0,f)
    t=f"{D}/tmp.wav"; o=f"{D}/{k:02d}.wav"; sf.write(t,z,sr); subprocess.run(["ffmpeg","-v","error","-y","-i",t,"-af",f"atempo={vel}",o],check=True); os.remove(t); dur=sf.info(o).duration
    P=txt.split(); W=[w for w in WW if w[1]<b-.02 and w[2]>a+.02]; A=[n_(p) for p in P]; B=[n_(w[0]) for w in W]; T=[None]*len(P)
    for tag,i1_,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if tag=="equal":
            for d in range(i2-i1_): T[i1_+d]=(mp(max(a,W[j1+d][1])-a)/vel,mp(min(b,W[j1+d][2])-a)/vel)
    # parole senza tempo: in proporzione tra le vicine
    i=0
    while i<len(P):
        if T[i] is None:
            j=i
            while j<len(P) and T[j] is None: j+=1
            s=T[i-1][1] if i else 0.0; e2=T[j][0] if j<len(P) else dur-.05; e2=max(e2,s+.05*(j-i)); L=[len(p)+1 for p in P[i:j]]; tot=sum(L); c=s
            for d in range(i,j): w=(e2-s)*L[d-i]/tot; T[d]=(c,c+w); c+=w
            i=j
        else: i+=1
    out.append({"testo":txt,"dur":round(dur,3),"parole":[[p,round(t[0],3),round(t[1],3)] for p,t in zip(P,T)]})
    print(f"{k:2d} {dur:5.2f}  {txt[:80]}")
json.dump(out,open(f"{D}/righe.json","w"),ensure_ascii=False,indent=0); print("totale",round(sum(r["dur"] for r in out),1))
