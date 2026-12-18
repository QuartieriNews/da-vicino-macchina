"""Allinea il testo scritto all'audio: tempi da faster-whisper, parole dal copione (così i sottotitoli restano corretti)."""
import json, re, sys, subprocess, unicodedata, difflib
import numpy as np
from faster_whisper import WhisperModel
wav, text_file, out = sys.argv[1], sys.argv[2], sys.argv[3]
script = open(text_file).read().split()
def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", t)
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
m = WhisperModel("small", device="cpu", compute_type="int8")
segs, _ = m.transcribe(np.frombuffer(raw, dtype=np.float32), language="it", beam_size=5, word_timestamps=True, condition_on_previous_text=False)
ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
print("whisper:", " ".join(w[0] for w in ww))
a, b = [norm(t) for t in script], [norm(w[0]) for w in ww]
times = [None] * len(script)
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
        for k in range(i2 - i1):
            times[i1 + k] = (ww[j1 + k][1], ww[j1 + k][2])
    elif op == "replace":
        t0, t1 = ww[j1][1], ww[j2 - 1][2]
        lens = [max(len(a[i]), 1) for i in range(i1, i2)]; tot = sum(lens); acc = t0
        for k, L in enumerate(lens):
            dur = (t1 - t0) * L / tot; times[i1 + k] = (acc, acc + dur); acc += dur
# interpolate gaps (script words whisper did not hear)
i = 0
while i < len(times):
    if times[i] is None:
        j = i
        while j < len(times) and times[j] is None: j += 1
        t0 = times[i - 1][1] if i > 0 else 0.0
        t1 = times[j][0] if j < len(times) else t0 + 0.4 * (j - i)
        step = (t1 - t0) / (j - i)
        for k in range(i, j): times[k] = (t0 + step * (k - i), t0 + step * (k - i + 1))
        i = j
    else:
        i += 1
words = [{"text": t, "type": "word", "start": round(s, 3), "end": round(max(e, s + 0.05), 3)} for t, (s, e) in zip(script, times)]
json.dump({"words": words}, open(out, "w"), ensure_ascii=False, indent=1)
missing = sum(1 for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op[0] != "equal")
print(f"{len(words)} parole, ultimo tempo {words[-1]['end']}s, blocchi non identici: {missing}")
