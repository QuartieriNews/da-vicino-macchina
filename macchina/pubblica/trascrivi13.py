import json, subprocess, numpy as np
from faster_whisper import WhisperModel
S = json.load(open("/home/claude/pubblica/quiz13-src.json"))
m = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=2)
out = {}
for i, f in S.items():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32)
    segs, _ = m.transcribe(a, language="it", beam_size=5)
    out[i] = " ".join(s.text.strip() for s in segs)
    print("==", i, "\n", out[i], flush=True)
json.dump(out, open("/home/claude/pubblica/quiz13-testi.json", "w"), ensure_ascii=False, indent=1)
