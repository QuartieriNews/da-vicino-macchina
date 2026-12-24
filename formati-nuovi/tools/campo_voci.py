"""campo_voci.py : le voci vere di «Tutti al campo» (nonna Nannina), con poche richieste Gemini TTS (voce Sulafat).
  python3 campo_voci.py fisse                 frasi col nome dei quartieri e «Domenica, ce so' tre partite» (una volta sola)
  python3 campo_voci.py partite 2027-01-08    solo «chi gioca, a che ora, dove», cinque quartieri per richiesta, poi divise: voci/<voce della scheda>/ (in fondo, se serve, solo i numeri dei gruppi: 2 3)
Le battute fisse gia' registrate il 23/12 (Gemini Live) stanno in voci/cm-n e voci/mirko-prova del laboratorio e finiscono in cm-nonna e cm-ragazzino. SECCO=1: scrive i testi e non registra. RIUSA=1: riusa le registrazioni gia' fatte."""
import sys,os,json,glob,re,difflib,unicodedata,subprocess,importlib.util as iu
import numpy as np, soundfile as sf
Q=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); L="/home/claude/lab"; V=f"{L}/voci"
sp=iu.spec_from_file_location("campo",f"{Q}/calcio-campo/fai.py"); C=iu.module_from_spec(sp); sp.loader.exec_module(C); pia=lambda x:C.W.piatto(C.W.detto(x)); norm=C.W.norm
ST={"urla":"""# AUDIO PROFILE: Nannina, 75, a grandmother born and raised in working-class Rome. Romanesco is her mother tongue, not a costume.
## DIRECTOR'S NOTES
Style: she has just had her window broken by a football and shouts down at the kids in the courtyard. Loud, dry, quick-witted, more amused than angry. Never theatrical, never a cartoon.
Accent: authentic Romanesco, dropped endings, doubled consonants, words run together exactly as written.
Pace: fast bursts. Every line in the same mood and at the same loudness. Leave a one-second silence between one line and the next.""",
"partite":"""# AUDIO PROFILE: Nannina, 75, a Roman grandmother and football fan, calling out from her window to the kids in the courtyard.
## DIRECTOR'S NOTES
Style: loud, quick, proud, she knows the fixture list by heart. Outdoors, projecting her voice. Never a radio announcer, never a commercial.
Accent: native Italian, strong Roman accent and rhythm, working-class Rome.
Pace: brisk; names of teams and streets very clear. Same energy from the first line to the last. Leave a one-second silence between one line and the next."""}
def leggi(n):
    R=json.load(open(f"{V}/{n}/righe.json")); return [(r,sf.read(f"{V}/{n}/{i:02d}.wav",always_2d=True)[0][:,0]) for i,r in enumerate(R)]
def forza(xs):   # volume della sola voce, senza le pause
    x=np.concatenate(xs); h=960; e=np.sqrt(np.mean(x[:len(x)//h*h].reshape(-1,h)**2,axis=1)); return 20*np.log10(np.sqrt(np.mean(e[e>np.percentile(e,95)*.12]**2)))
def scrivi(n,rr):
    os.makedirs(f"{V}/{n}",exist_ok=True); [os.remove(f) for f in glob.glob(f"{V}/{n}/*")]
    for i,(r,x) in enumerate(rr): sf.write(f"{V}/{n}/{i:02d}.wav",np.clip(x,-.99,.99),48000)
    json.dump([r for r,_ in rr],open(f"{V}/{n}/righe.json","w"),ensure_ascii=False,indent=0); print("  ->",n,len(rr),"battute")
_m=None
def allinea(n,righe):
    """Le righe si dividono sulle pause lunghe (una fra riga e riga): Whisper da solo si perde quando le frasi si somigliano tutte. Poi parola per parola dentro ogni riga."""
    global _m; from faster_whisper import WhisperModel
    raw=subprocess.run(["ffmpeg","-v","error","-i",f"{V}/{n}.wav","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True,check=True).stdout; x=np.frombuffer(raw,np.float32); h=160; k=len(x)//h
    db=20*np.log10(np.sqrt(np.mean(x[:k*h].reshape(k,h)**2,axis=1))+1e-9); q=db<np.percentile(db,95)-34; sil=[]; i=0
    while i<k:
        j=i
        while j<k and q[j]: j+=1
        if j-i>=15 and i>0 and j<k: sil.append((j-i,i,j))
        i=max(j,i+1)
    lu=sorted(sil,reverse=True); N=len(righe)-1; assert len(lu)>=N,(n,"pause trovate",len(lu),"righe",N+1)
    if len(lu)>N and lu[N][0]>lu[N-1][0]*.85: print("  pause poco distinte in",n,"-> allineo sul testo"); subprocess.run([sys.executable,"tools/align.py",n],cwd=L,check=True,stdout=subprocess.DEVNULL); return
    T=[0]+[(a+b)//2 for _,a,b in sorted(lu[:N],key=lambda z:z[1])]+[k]; _m=_m or WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2); nz=lambda s:re.sub(r"[^a-z0-9]","","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn")); out=[]
    for r,(a,b) in enumerate(zip(T,T[1:])):
        vo=[i for i in range(a,b) if not q[i]]; t0,t1=vo[0]/100,(vo[-1]+1)/100; S,_=_m.transcribe(x[a*h:b*h],language="it",word_timestamps=True,beam_size=5,initial_prompt=righe[r],condition_on_previous_text=False)
        ww=[(w.word.strip(),min(t1,max(t0,w.start+a/100)),min(t1,max(t0,w.end+a/100))) for s in S for w in s.words]; P=righe[r].split(); A=[nz(w) for w in P]; B=[nz(w[0]) for w in ww]; M=[None]*len(P)
        for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
            if tag=="equal":
                for u in range(i2-i1): M[i1+u]=(ww[j1+u][1],ww[j1+u][2])
            elif tag=="replace":
                s,e=ww[j1][1],ww[j2-1][2]; L_=[max(1,len(z)) for z in A[i1:i2]]; c=s
                for u,l in enumerate(L_): d=(e-s)*l/sum(L_); M[i1+u]=(c,c+d); c+=d
        for u in range(len(M)):
            if M[u] is None: p=M[u-1][1] if u else t0; f=next((z[0] for z in M[u+1:] if z),t1); M[u]=(p,max(p+.03,min(f,t1)))
        M[0]=(t0,max(M[0][1],t0+.05)); M[-1]=(min(M[-1][0],t1-.05),t1)
        out+=[dict(r=r,w=w,s=round(float(s),3),e=round(float(e),3)) for w,(s,e) in zip(P,M)]
    json.dump(out,open(f"{V}/{n}.json","w"),ensure_ascii=False)
RITMO=10.0   # lettere al secondo della prova approvata il 23/12 (9,5): le letture nuove vanno quasi sempre piu' in fretta
def tono(xs):   # altezza media della voce
    out=[]
    for x in xs:
        y=x[::3]
        for i in range(0,len(y)-800,400):
            z=y[i:i+800]
            if np.sqrt(np.mean(z**2))<.04: continue
            z=z-z.mean(); a=np.correlate(z,z,"full")[799:]; k=38+int(np.argmax(a[38:145]))
            if a[k]>.5*a[0]: out.append(16000/k)
    return float(np.median(out))
def al_passo(rr,tn=1):
    let=sum(len(re.sub(r"[^a-zà-ÿ]","",r["testo"].lower())) for r,_ in rr); f=min(1.1,max(.86,RITMO/(let/sum(len(x)/48000 for _,x in rr)))); out=[]
    for r,x in rr:
        sf.write("/tmp/passo.wav",x,48000,subtype="FLOAT"); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/passo.wav","-af",f"rubberband=tempo={f:.4f}:pitch={tn:.4f}:formant=preserved:pitchq=quality","-ar","48000","-c:a","pcm_f32le","/tmp/passo2.wav"],check=True); y=sf.read("/tmp/passo2.wav")[0]
        out.append((dict(testo=r["testo"],dur=round(len(y)/48000,3),parole=[[w,round(a/f,3),round(b/f,3)] for w,a,b in r["parole"]]),y))
    print("  passo x%.2f ->"%f,round(let/sum(r["dur"] for r,_ in out),1),"lettere/s",end=""); return out
def registra(n,righe,stile,vel="1.0",pausa="0.34"):
    if os.environ.get("RIUSA") and os.path.exists(f"{V}/{n}.wav") and open(f"{V}/{n}.txt").read().split("\n")[:-1]==righe: pass
    else:
        open(f"{V}/{n}.txt","w").write("\n".join(righe)+"\n"); open(f"{V}/{n}.stile","w").write(ST[stile])
        if os.environ.get("SECCO"): print("##",n); print("\n".join(righe)); return None
        subprocess.run([sys.executable,"tools/tts.py",n,"Sulafat"],cwd=L,check=True)
    allinea(n,righe); subprocess.run([sys.executable,"tools/cut.py",n,vel,pausa],cwd=L,check=True,stdout=subprocess.DEVNULL)
    R=leggi(n); assert len(R)==len(righe),(n,len(R),len(righe)); g=RIF()-forza([x for _,x in R]); print(n,"volume corretto di",round(g,1),"dB"); return [(r,x*10**(g/20)) for r,x in R]
RIF=lambda:forza([x for r,x in leggi("cm-n")])
if __name__=="__main__":
    if sys.argv[1]=="fisse":
        live={norm(r["testo"]):(r,x) for r,x in leggi("cm-n")}; F=C.frasi_n("cm-nonna"); man=[x for x in F if norm(x) not in live]
        a=registra("cm-tts-giorni",man,"partite","1.08","0.22"); b=registra("cm-tts-stadio",[pia(x) for x in C.frasi_n("cm-nonna-stadio")],"urla","1.0","0.22")
        if a and b:
            nu={norm(r["testo"]):(r,x) for r,x in a}; scrivi("cm-nonna",[live.get(norm(x)) or nu[norm(x)] for x in F]); scrivi("cm-nonna-stadio",b)
        # Mirko: le tre battute del 23/12, un po' piu' acute (ragazzino)
        k={norm(r["testo"]):(i,r) for i,(r,_) in enumerate(leggi("mirko-prova"))}; rr=[]
        for x in C.frasi_k():
            i,r=k[norm(x)]; t="/tmp/mirko.wav"; subprocess.run(["ffmpeg","-v","error","-y","-i",f"{V}/mirko-prova/{i:02d}.wav","-af","rubberband=tempo=1.0:pitch=1.10:formant=shifted","-ar","48000","-ac","1",t],check=True); rr.append((r,sf.read(t)[0]))
        scrivi("cm-ragazzino",rr)
    else:
        P=sorted(glob.glob(f"{Q}/calcio-campo/schede/{sys.argv[2]}-*.json")); S=[s for s in(json.load(open(p)) for p in P) if s.get("pronta") or os.environ.get("SECCO")]; solo=set(sys.argv[3:]); T=[(s["voce"],[pia(x) for k,x in C.battute(s)[1] if k[0]=="p" and k[1:].isdigit()]) for s in S]
        for i in range(0,len(T),5):
            if solo and str(i//5+1) not in solo: continue
            G=T[i:i+5]; r=registra(f"cm-lotto-{sys.argv[2]}-{i//5+1}",[x for _,xx in G for x in xx],"partite")
            if r:
                t=tono([x for _,x in r]); tn=min(1.1,max(.92,(tono([x for _,x in leggi("cm-n")])/t)**.6)); print("  altezza",round(t),"Hz, corretta x%.2f"%tn)   # ogni lettura esce un po' piu' alta o piu' bassa: si riavvicina alla voce delle battute fisse
                for v,xx in G: scrivi(v,al_passo(r[:len(xx)],tn)); r=r[len(xx):]
