"""Finestra iniziale (o [t0,t1]) di un reel: separazione con Demucs e parole con tempi della voce."""
import json, os, subprocess, sys, numpy as np
sys.path.insert(0, "/home/claude/ritocchi")
from ritocco import load, save, tratti, SR
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
S = json.load(open("/home/claude/ritocchi/src.json"))
fine = float(sys.argv[1])
for i in sys.argv[2:]:
    d = f"/home/claude/ritocchi/{i}"; os.makedirs(d, exist_ok=True)
    if not os.path.exists(f"{d}/sepw/htdemucs/finestra/vocals.wav"):
        A = load(S[i]); save(f"{d}/finestra.wav", A[:int(fine * SR)])
        subprocess.run(["python3", "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", f"{d}/sepw", f"{d}/finestra.wav"], check=True, capture_output=True)
    V = load(f"{d}/sepw/htdemucs/finestra/vocals.wav")
    segs, _ = m.transcribe(V.mean(1)[::3].astype(np.float32), language="it", beam_size=5, word_timestamps=True)
    P = [(round(w.start, 2), round(w.end, 2), w.word.strip()) for s in segs for w in s.words]
    print("==", i, "| tratti:", [(round(a, 2), round(b, 2)) for a, b in tratti(V)][:8])
    print("   ", " ".join(f"{w}[{a}-{b}]" for a, b, w in P[:22]), flush=True)
