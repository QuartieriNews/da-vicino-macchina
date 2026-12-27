"""align.py <nome> [glossario]: tempi parola per parola di voci/<nome>.wav allineati al copione voci/<nome>.txt -> voci/<nome>.json"""
import sys, json, re, difflib, subprocess, os, numpy as np, unicodedata
from faster_whisper import WhisperModel
V="/home/claude/lab/voci"
def norm(s):
    s=unicodedata.normalize("NFD",s.lower()); s="".join(c for c in s if unicodedata.category(c)!="Mn"); return re.sub(r"[^a-z0-9]","",s)
m=None
for a in sys.argv[1:]:
    nome,_,glo=a.partition("::")
    raw=subprocess.run(["ffmpeg","-v","error","-i",f"{V}/{nome}.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True,check=True).stdout
    x=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    m=m or WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
    righe=[r for r in open(f"{V}/{nome}.txt",encoding="utf-8").read().split("\n") if r.strip()]
    segs,_=m.transcribe(x,language="it",word_timestamps=True,beam_size=5,initial_prompt=(glo or None),condition_on_previous_text=False)
    ww=[(w.word.strip(),w.start,w.end) for s in segs for w in s.words]
    if difflib.SequenceMatcher(None,[norm(w) for r in righe for w in r.split()],[norm(w[0]) for w in ww],autojunk=False).ratio()<.88:   # Whisper si e' perso (27/12, pt-fisichella): si rifa' a pezzi di 8-18 secondi, tagliati nei silenzi
        h=160; k=len(x)//h; db=20*np.log10(np.sqrt(np.mean(x[:k*h].reshape(k,h)**2,axis=1))+1e-9); q=db<max(-48,np.percentile(db,95)-34); S=[]; i=0
        while i<k:
            j=i
            while j<k and q[j]: j+=1
            if j-i>=30: S.append((i+j)/200)
            i=max(j,i+1)
        T0=[0.0]
        for s,z in zip(S,S[1:]+[len(x)/16000]):
            if s-T0[-1]>=8 or (s-T0[-1]>=4 and z-T0[-1]>18): T0.append(s)
        T0.append(len(x)/16000); ww=[]; print("riascolto a pezzi:",[round(t,1) for t in T0])
        for a0,b0 in zip(T0,T0[1:]):
            segs,_=m.transcribe(x[int(a0*16000):int(b0*16000)],language="it",word_timestamps=True,beam_size=5,initial_prompt=(glo or None),condition_on_previous_text=False)
            ww+=[(w.word.strip(),w.start+a0,min(w.end+a0,b0)) for s in segs for w in s.words]
    print("##",nome,round(len(x)/16000,1),"s\n",re.sub(r"\s+"," "," ".join(w[0] for w in ww)))
    P=[(i,w) for i,r in enumerate(righe) for w in r.split()]
    A=[norm(w) for _,w in P]; B=[norm(w[0]) for w in ww]
    T=[None]*len(P)
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if tag=="equal":
            for k in range(i2-i1): T[i1+k]=(ww[j1+k][1],ww[j1+k][2])
        elif tag=="replace":
            s,e=ww[j1][1],ww[j2-1][2]; n=i2-i1; L=[max(1,len(A[k])) for k in range(i1,i2)]; tot=sum(L); c=s
            for k in range(n): d=(e-s)*L[k]/tot; T[i1+k]=(c,c+d); c+=d
    for k in range(len(T)):
        if T[k] is None:
            p=T[k-1][1] if k else 0.0; q=next((t[0] for t in T[k+1:] if t),p+0.3); T[k]=(p,max(p+0.05,min(q,p+0.35)))
    out=[{"r":P[k][0],"w":P[k][1],"s":round(float(T[k][0]),3),"e":round(float(T[k][1]),3)} for k in range(len(P))]
    json.dump(out,open(f"{V}/{nome}.json","w"),ensure_ascii=False)
