"""Rallenta appena una voce già generata (atempo < 1) perché il reel arrivi almeno a 50 s senza allungare la coda oltre i 3 s.

  python3 tempo_min.py <slug> [durata_minima=50.3]
Legge la durata del video consegnato; poi va rifatto il montaggio (touch della scheda).
"""
import json, subprocess, sys

V2 = "/home/claude/vip/v2"
slug = sys.argv[1]
target = float(sys.argv[2]) if len(sys.argv) > 2 else 50.3
mf = f"{V2}/material/{slug}.json"
m = json.load(open(mf))
reel = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{V2}/deliver/{slug}.mp4"],
                            capture_output=True, text=True, check=True).stdout)
if reel >= target:
    print(f"{slug}: {reel:.1f}s, niente da fare"); sys.exit(0)
wf = m["words_file"]; wj = json.load(open(wf))
last = max(x["end"] for x in wj["words"] if "end" in x)
f = round(last / (last + (target - reel) + 0.05), 3)
assert f >= 0.94, f"servirebbe x{f}: troppo lento, meglio allungare il testo"
src = m["voice_file"]; tmp = f"{V2}/work/{slug}_voice_slow.mp3"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"atempo={f}", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "192k", tmp], check=True)
subprocess.run(["mv", tmp, src], check=True)
for x in wj["words"]:
    for k in ("start", "end"):
        if k in x:
            x[k] = round(x[k] / f, 3)
json.dump(wj, open(wf, "w"), ensure_ascii=False)
vc = m.get("voice_check", {}); vc["seconds"] = round(last / f, 1); vc["tempo"] = round(vc.get("tempo", 1.0) * f, 3)
m["voice_check"] = vc
json.dump(m, open(mf, "w"), ensure_ascii=False, indent=1)
subprocess.run(["touch", f"{V2}/specs/{slug}.json"], check=True)
print(f"{slug}: reel {reel:.1f}s, voce x{f} ({last:.1f}s -> {last / f:.1f}s)")
