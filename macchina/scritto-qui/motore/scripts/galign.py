"""Word timings for the SCRIPT tokens: whisper gives timed words, a character alignment maps them onto the script."""
import difflib, json, re, subprocess, sys, unicodedata, numpy as np
from faster_whisper import WhisperModel
ROOT = "/home/claude/scritto-qui"
def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)
m = WhisperModel("small", device="cpu", compute_type="int8")
name, text = sys.argv[1], sys.argv[2]
mp3 = f"{ROOT}/dl/voce/{name}.mp3"
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.float32)
segs, _ = m.transcribe(a, language="it", word_timestamps=True)
hc, ht = "", []                      # whisper chars and their times
for s in segs:
    for w in s.words:
        n = norm(w.word)
        for i, ch in enumerate(n):
            hc += ch; ht.append(float(w.start) + (float(w.end) - float(w.start)) * (i + 0.5) / len(n))
toks = text.split()
sc, owner = "", []
for i, t in enumerate(toks):
    for ch in norm(t):
        sc += ch; owner.append(i)
tm = [None] * len(sc)
for blk in difflib.SequenceMatcher(None, sc, hc, autojunk=False).get_matching_blocks():
    for k in range(blk.size):
        tm[blk.a + k] = ht[blk.b + k]
# fill gaps by interpolation
idx = [i for i, v in enumerate(tm) if v is not None]
full = np.interp(range(len(sc)), idx, [tm[i] for i in idx])
out = []
for i, t in enumerate(toks):
    cs = [full[k] for k in range(len(sc)) if owner[k] == i]
    out.append({"w": t, "s": round(max(0.0, min(cs) - 0.04), 2), "e": round(max(cs) + 0.06, 2)})
for x, y in zip(out, out[1:]):
    x["e"] = min(x["e"], y["s"]) if y["s"] > x["s"] else x["e"]
json.dump(out, open(f"{ROOT}/dl/voce/{name}.json", "w"), ensure_ascii=False)
match = sum(v is not None for v in tm) / len(sc)
print(name, f"{len(a)/16000:.1f} s, allineamento {match:.0%}")
print(" ".join(f"{o['w']}@{o['s']}" for o in out))
