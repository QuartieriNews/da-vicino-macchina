import sys, json, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
S = json.load(open("/home/claude/ritocchi/src.json"))
for i in sys.argv[1:]:
    raw = subprocess.run(["ffmpeg","-v","error","-i",S[i],"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    segs,_ = m.transcribe(np.frombuffer(raw,np.float32), language="it", beam_size=5, word_timestamps=True)
    P=[(round(w.start,2),round(w.end,2),w.word.strip()) for s in segs for w in s.words]
    json.dump(P,open(f"/home/claude/ritocchi/testo-{i}.json","w"),ensure_ascii=False)
    print("==", i, "|", " ".join(f"{w}[{a}]" for a,b,w in P), flush=True)
