import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
for f in sys.argv[2:]:
    raw = subprocess.run(["ffmpeg","-v","error","-t",sys.argv[1],"-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
    segs,_ = m.transcribe(np.frombuffer(raw,np.float32), language="it", beam_size=5, word_timestamps=True)
    print("==", f.split("/")[-1], " ".join(f"{w.word.strip()}[{w.start:.1f}]" for s in segs for w in s.words), flush=True)
