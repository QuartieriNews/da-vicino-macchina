"""voce_da_mp3.py <cartella di reel/> … : ricostruisce voce.json (righe, parole e tempi) di un reel salvato senza, dalla voce tagliata del magazzino (voci/formati-nuovi-<cartella>.mp3: righe separate da 0,5 s di silenzio).
I testi escono da Whisper: i nomi si correggono con piano/testi-corretti.json {cartella:{"riga":"testo giusto"}}, poi rileggi.py come per gli altri."""
import sys,json,os,re,subprocess,difflib,unicodedata,numpy as np
from faster_whisper import WhisperModel
F=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G="/home/claude/da-vicino-materiali"; SR=16000; m=None
nz=lambda s:re.sub(r"[^a-z0-9]","","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn"))
TC=f"{F}/piano/testi-corretti.json"; T=json.load(open(TC,encoding="utf8")) if os.path.exists(TC) else {}
for c in sys.argv[1:]:
    mp=f"voci/formati-nuovi-{c}.mp3"; b=subprocess.run(["git","-C",G,"show",f"origin/main:{mp}"],capture_output=True,check=True).stdout
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i","-","-ac","1","-ar",str(SR),"-f","f32le","-"],input=b,capture_output=True,check=True).stdout,np.float32)
    M=json.load(open(f"{F}/reel/{c}/mix.json"))["voce"]; q=np.abs(x)<2e-3; h=SR//100; k=len(x)//h; z=np.array([q[i*h:(i+1)*h].all() for i in range(k)]); R=[]; i=0
    while i<k:
        j=i
        while j<k and z[j]: j+=1
        if j-i>=44: R.append((i,j))
        i=max(j,i+1)
    R=sorted(sorted(R,key=lambda r:r[0]-r[1])[:len(M)]); a=0; out=[]
    if len(R)!=len(M): print("##",c,"PAUSE",len(R),"righe",len(M))
    m=m or WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2); tc=T.get(c,{})
    print("##",c)
    for n,(s,e) in enumerate(R):
        fine=s*h/SR if n<len(R)-1 else s*h/SR; y=x[int(a*SR):int(fine*SR)+int(.05*SR)]
        S,_=m.transcribe(y,language="it",word_timestamps=True,beam_size=5,initial_prompt=tc.get(str(n)),condition_on_previous_text=False); W=[[w.word.strip(),round(float(w.start),3),round(float(w.end),3)] for g in S for w in g.words]
        t=tc.get(str(n)) or " ".join(w[0] for w in W)
        if tc.get(str(n)):
            P=t.split(); A=[nz(w) for w in P]; B=[nz(w[0]) for w in W]; K=[None]*len(P)
            for g,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
                if g=="equal":
                    for u in range(i2-i1): K[i1+u]=(W[j1+u][1],W[j1+u][2])
                elif g=="replace":
                    s0,e0=W[j1][1],W[j2-1][2]; L=[max(1,len(v)) for v in A[i1:i2]]; cc=s0
                    for u,l in enumerate(L): d=(e0-s0)*l/sum(L); K[i1+u]=(cc,cc+d); cc+=d
            for u in range(len(K)):
                if K[u] is None: p=K[u-1][1] if u else 0.; f=next((v[0] for v in K[u+1:] if v),p+.3); K[u]=(p,max(p+.05,min(f,p+.35)))
            W=[[w,round(s,3),round(e,3)] for w,(s,e) in zip(P,K)]
        v=M[n] if n<len(M) else {}; out.append(dict(testo=t,dur=round(fine-a,3),parole=W,n=v.get("n"),r=v.get("r"),da=round(a,4),a=round(fine,4))); print("  ",n,"%.2f"%(fine-a),t); a=e*h/SR
    json.dump(out,open(f"{F}/reel/{c}/voce.json","w",encoding="utf8"),ensure_ascii=False)
