"""Add short pauses to a finished reading (for reels shorter than the 40 s of the rubric), without new voices.
  python3 -I voicepad.py <voice> <out> <word>[:nth]=<seconds> ...
  e.g. voicepad.py cs1c cs1p York.=0.5 bellissima.=0.5
The silence goes in the middle of the gap after that word (the nth occurrence, from 0); the word timings
in <voice>.json are shifted so the captions stay in sync. Writes dl/voce/<out>.mp3/.json/.txt."""
import json
import re
import shutil
import subprocess
import sys
import unicodedata

V = "/home/claude/scritto-qui/dl/voce"


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


src, out = sys.argv[1], sys.argv[2]
words = json.load(open(f"{V}/{src}.json"))
cuts = []
for spec in sys.argv[3:]:
    w, sec = spec.rsplit("=", 1)
    w, nth = (w.split(":") + ["0"])[:2]
    idx = [i for i, x in enumerate(words) if norm(x["w"]) == norm(w)][int(nth)]
    gap_mid = (words[idx]["e"] + words[idx + 1]["s"]) / 2 if idx + 1 < len(words) else words[idx]["e"] + 0.1
    cuts.append((gap_mid, float(sec), idx))
cuts.sort()
# audio: segments between cut points; a positive value inserts silence, a negative one removes that much of the pause
parts, fc, t0 = [], [], 0.0
for n, (t, sec, _) in enumerate(cuts):
    a = t - (-sec / 2 if sec < 0 else 0)
    fc.append(f"[0:a]atrim={t0}:{a},asetpts=PTS-STARTPTS[a{n}]")
    parts.append(f"[a{n}]")
    if sec > 0:
        fc.append(f"anullsrc=r=48000:cl=mono,atrim=0:{sec}[s{n}]")
        parts.append(f"[s{n}]")
    t0 = t + (-sec / 2 if sec < 0 else 0)
fc.append(f"[0:a]atrim={t0},asetpts=PTS-STARTPTS[a{len(cuts)}]")
parts.append(f"[a{len(cuts)}]")
fc.append("".join(parts) + f"concat=n={len(parts)}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{V}/{src}.mp3", "-filter_complex", ";".join(fc), "-map", "[o]",
                "-ar", "48000", "-ac", "1", "-b:a", "192k", f"{V}/{out}.mp3"], check=True)
# timings
for x in words:
    shift = sum(sec for t, sec, idx in cuts if x["s"] >= t)  # removed pauses give negative shifts
    x["s"] = round(x["s"] + shift, 3)
    x["e"] = round(x["e"] + shift, 3)
json.dump(words, open(f"{V}/{out}.json", "w"), ensure_ascii=False)
try:
    shutil.copy(f"{V}/{src}.txt", f"{V}/{out}.txt")
except FileNotFoundError:
    pass
d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{V}/{out}.mp3"],
                   capture_output=True, text=True).stdout.strip()
print(out, "pause aggiunte:", len(cuts), "durata", d)
