"""ascolta.py <nome>...: riascolta con Whisper l'ultima parola di ogni riga di voce (e tutte le cifre) e segnala quelle che non tornano"""
import sys,json,re,unicodedata,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",compute_type="int8"); V="/home/claude/lab/voci"
N=lambda s:re.sub(r"[^a-z0-9]","","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn"))
for n in sys.argv[1:]:
    R=json.load(open(f"{V}/{n}/righe.json")); k=0
    for i,r in enumerate(R):
        a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{V}/{n}/{i:02d}.wav","-af","apad=pad_dur=0.6","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
        s,_=m.transcribe(a,language="it",beam_size=3,initial_prompt=None); t=" ".join(q.text.strip() for q in s); u=N(t.split()[-1]) if t.split() else ""; g=N(r["testo"].split()[-1]); cifre=[N(w) for w in r["testo"].split() if re.search(r"\d",w)]
        if u!=g or any(c not in N(t) for c in cifre): print(f"  {n} {i}: atteso «{r['testo'][-45:]}» sentito «{t[-45:]}»"); k+=1
    print(n,"righe",len(R),"da guardare",k)
