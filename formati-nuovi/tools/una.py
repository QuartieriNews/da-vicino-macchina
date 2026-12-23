"""una.py <nome> "Testo della riga" : trasforma voci/<nome>.wav in una voce di una sola riga (cartella voci/<nome>/, per fila.py)"""
import sys,json,os,re,subprocess,unicodedata,numpy as np,shutil
n,tx=sys.argv[1:3]; V="/home/claude/lab/voci"; os.makedirs(f"{V}/{n}",exist_ok=True); shutil.copy(f"{V}/{n}.wav",f"{V}/{n}/00.wav")
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{V}/{n}.wav","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32); d=len(x)/16000
from faster_whisper import WhisperModel
s,_=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2).transcribe(x,language="it",initial_prompt=tx,word_timestamps=True); W=[(w.word.strip(),w.start,w.end) for a in s for w in a.words]; P=tx.split()
if len(W)==len(P): T=[[p,round(float(w[1]),3),round(float(min(w[2],d)),3)] for p,w in zip(P,W)]
else:
    L=[len(p)+1 for p in P]; c=.02; T=[]
    for p,l in zip(P,L): e=c+(d-.1)*l/sum(L); T.append([p,round(c,3),round(e,3)]); c=e
json.dump([{"testo":tx,"dur":round(d,3),"parole":T}],open(f"{V}/{n}/righe.json","w"),ensure_ascii=False); print(T)
