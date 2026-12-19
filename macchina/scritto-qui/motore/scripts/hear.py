"""Transcribe a finished reel (or a voice file) without any hint of the script, to check what is really said.
  python3 -I hear.py <file.mp4|.mp3> [from_s to_s]
Prints the words with their start time, and every pause longer than 1 s."""
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel

src = sys.argv[1]
a = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
b = float(sys.argv[3]) if len(sys.argv) > 3 else 1e9
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                     capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
x = x[int(a * 16000):int(min(b, len(x) / 16000) * 16000)]
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, _ = m.transcribe(x, language="it", word_timestamps=True, condition_on_previous_text=False)
words = [(w.start + a, w.end + a, w.word.strip()) for s in segs for w in s.words]
print(" ".join(f"{w}" for _, _, w in words))
for (s0, e0, w0), (s1, e1, w1) in zip(words, words[1:]):
    if s1 - e0 > 1.0:
        print(f"  pausa {s1 - e0:.1f} s tra «{w0}» ({e0:.1f}) e «{w1}» ({s1:.1f})")
if words:
    print(f"  prima parola {words[0][0]:.1f} s, ultima finisce a {words[-1][1]:.1f} s")
