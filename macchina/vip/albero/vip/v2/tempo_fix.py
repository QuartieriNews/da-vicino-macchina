"""Accelera leggermente una voce già generata (atempo) e riallinea i tempi delle parole.

  python3 tempo_fix.py <slug> [voce_max_secondi=54.0]
Poi va rifatto il montaggio (touch della scheda).
"""
import json
import subprocess
import sys

V2 = "/home/claude/vip/v2"
WORK = f"{V2}/work"

slug = sys.argv[1]
vmax = float(sys.argv[2]) if len(sys.argv) > 2 else 54.0
mf = f"{V2}/material/{slug}.json"
m = json.load(open(mf))
wf = m["words_file"]
wj = json.load(open(wf))
dur = max(x["end"] for x in wj["words"] if "end" in x)
if dur <= vmax:
    print(f"{slug}: {dur:.1f}s, niente da fare")
    sys.exit(0)
f = round(min(1.12, dur / vmax), 3)
src = m["voice_file"]
tmp = f"{WORK}/{slug}_voice_fast.mp3"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"atempo={f}", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "192k", tmp],
               check=True)
subprocess.run(["mv", tmp, src], check=True)
for x in wj["words"]:
    for k in ("start", "end"):
        if k in x:
            x[k] = round(x[k] / f, 3)
json.dump(wj, open(wf, "w"), ensure_ascii=False)
vc = m.get("voice_check", {})
vc["seconds"] = round(dur / f, 1)
vc["tempo"] = f
m["voice_check"] = vc
json.dump(m, open(mf, "w"), ensure_ascii=False, indent=1)
print(f"{slug}: x{f} {dur:.1f}s -> {dur / f:.1f}s")
