"""vocali.py <nome> : cerca le «e» che suonano «i» (e viceversa) nella lettura appena registrata (29/12: «vidova», «scindi», «Spinacito» nelle voci Gemini).
Ascolta voci/<nome>.wav con Whisper small e, solo dove c'e' un dubbio, con medium. Se dice RIFARE: una lettura nuova con tts.py (al massimo una volta in piu'), poi align e stacca di nuovo.
Se la seconda ha un altro difetto dello stesso tipo si cambia voce (Umbriel o Vindemiatrix)."""
import sys,json,re,subprocess,difflib,unicodedata,numpy as np
from faster_whisper import WhisperModel
V="/home/claude/lab/voci"; n=sys.argv[1]; Z=lambda w:"".join(c for c in unicodedata.normalize("NFD",w.lower()) if c.isalpha())
def tr(M,x): s,_=M.transcribe(x,language="it",beam_size=3,word_timestamps=True,condition_on_previous_text=False); return [(Z(w.word),w.start,w.end) for k in s for w in k.words if Z(w.word)]
simile=lambda a,b: a!=b and len(a)>=4 and len(a)==len(b) and a.replace("e","i")==b.replace("e","i")
t=[Z(w) for w in re.split(r"[\s'’]+",open(f"{V}/{n}.txt",encoding="utf8").read()) if Z(w)]
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{V}/{n}.wav","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32)
w=tr(WhisperModel("small",device="cpu",compute_type="int8"),x); c=[]
for op,a,a2,d,d2 in difflib.SequenceMatcher(None,t,[q[0] for q in w],autojunk=False).get_opcodes():
    if op=="replace" and a2-a==d2-d: c+=[(t[a+k],w[d+k]) for k in range(a2-a) if simile(t[a+k],w[d+k][0])]
B=WhisperModel("medium",device="cpu",compute_type="int8") if c else None; male=[]
for g,(s,p,e) in c:
    m=[q[0] for q in tr(B,x[int(max(0,p-2.5)*16000):int((e+2)*16000)].copy())]
    if g not in m and any(simile(g,q) for q in m): male.append(f"{g} -> {next(q for q in m if simile(g,q))} a {p:.1f} s")
print("RIFARE: "+"; ".join(male) if male else "VOCALI A POSTO"+(f" (dubbi risolti: {len(c)})" if c else ""))
