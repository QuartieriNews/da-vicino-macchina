"""Per ogni reel: audio 48 kHz, separazione voce/base con Demucs, parole con tempi (faster-whisper small)."""
import json, os, subprocess, sys, numpy as np
from faster_whisper import WhisperModel
S = json.load(open(sys.argv[1]))
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
for i, f in S.items():
    d = f"/home/claude/ritocchi/{i}"; os.makedirs(d, exist_ok=True)
    if not os.path.exists(f"{d}/parole.json"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-ac", "2", "-ar", "48000", f"{d}/audio.wav"], check=True)
        if not os.path.exists(f"{d}/sep/htdemucs/audio/vocals.wav"):
            subprocess.run(["python3", "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", f"{d}/sep", f"{d}/audio.wav"], check=True, capture_output=True)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{d}/sep/htdemucs/audio/vocals.wav", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
        segs, _ = m.transcribe(np.frombuffer(raw, np.float32), language="it", beam_size=5, word_timestamps=True)
        P = [{"t0": round(w.start, 2), "t1": round(w.end, 2), "w": w.word.strip()} for s in segs for w in s.words]
        json.dump(P, open(f"{d}/parole.json", "w"), ensure_ascii=False)
    print("fatto", i, flush=True)
