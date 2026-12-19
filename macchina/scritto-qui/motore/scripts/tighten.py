"""Shorten the long pauses of a reading, without touching the words.
  python3 -I tighten.py <name> <out> [stop=0.55] [comma=0.32] [inner=0.2]
dl/voce/<name>.mp3 + .json  ->  dl/voce/<out>.mp3 + .json (+ .txt copied).
Each silence between two words is cut down to the cap of its kind (after . ? ! : / after , ; / inside a phrase);
the cut is taken from the middle of the silence, with short fades, so breaths and word endings stay."""
import json
import shutil
import subprocess
import sys

import numpy as np

ROOT = "/home/claude/scritto-qui/dl/voce"
name, out = sys.argv[1], sys.argv[2]
caps = [float(x) for x in sys.argv[3:6]] if len(sys.argv) > 3 else [0.55, 0.32, 0.2]
SR = 48000
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{ROOT}/{name}.mp3", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                     capture_output=True, check=True).stdout
a = np.frombuffer(pcm, np.float32).copy()
words = json.load(open(f"{ROOT}/{name}.json"))
cuts = []  # (start_sample, end_sample) removed
for w0, w1 in zip(words, words[1:]):
    gap = w1["s"] - w0["e"]
    end = w0["w"].strip()[-1:]
    cap = caps[0] if end in ".?!:" else caps[1] if end in ",;" else caps[2]
    if gap > cap + 0.04:
        mid = (w0["e"] + w1["s"]) / 2
        rm = gap - cap
        cuts.append((int((mid - rm / 2) * SR), int((mid + rm / 2) * SR)))
fade = int(0.02 * SR)
parts, pos = [], 0
for s, e in cuts:
    seg = a[pos:s].copy()
    if len(seg) > 2 * fade:
        seg[-fade:] *= np.linspace(1, 0, fade, dtype=np.float32)
        if pos > 0:
            seg[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
    parts.append(seg)
    pos = e
seg = a[pos:].copy()
if len(seg) > fade and pos > 0:
    seg[:fade] *= np.linspace(0, 1, fade, dtype=np.float32)
parts.append(seg)
b = np.concatenate(parts)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "192k",
                f"{ROOT}/{out}.mp3"], input=b.tobytes(), check=True)


def shift(t):
    k = sum((e - s) for s, e in cuts if e <= t * SR)
    return round(t - k / SR, 3)


new = [{**w, "s": shift(w["s"]), "e": shift(w["e"])} for w in words]
json.dump(new, open(f"{ROOT}/{out}.json", "w"), ensure_ascii=False)
shutil.copy(f"{ROOT}/{name}.txt", f"{ROOT}/{out}.txt")
print(out, "da", round(len(a) / SR, 2), "a", round(len(b) / SR, 2), "s;", len(cuts), "pause accorciate")
