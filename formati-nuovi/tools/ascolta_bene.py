"""ascolta_bene.py <voce>... : trascrive ogni riga con Whisper medium e mostra solo quelle in cui una parola non torna (tutte le parole, non solo l'ultima). Da guardare a occhio: nomi propri e «Regà» danno falsi allarmi."""
import sys,json,re,subprocess,unicodedata,difflib,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("medium",device="cpu",compute_type="int8",cpu_threads=2); V="/home/claude/lab/voci"
N=lambda s:re.sub(r"[^a-z0-9 ]"," ","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn")).split()
for n in sys.argv[1:]:
    R=json.load(open(f"{V}/{n}/righe.json")); k=0
    for i,r in enumerate(R):
        a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{V}/{n}/{i:02d}.wav","-af","adelay=300,apad=pad_dur=0.6","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
        s,_=m.transcribe(a,language="it",beam_size=5); t=" ".join(q.text.strip() for q in s)
        if N(t)!=N(r["testo"]): print(f"  {i:2d} «{r['testo']}»\n     «{t}»",flush=True); k+=1
    print(n,"righe",len(R),"diverse",k,flush=True)
