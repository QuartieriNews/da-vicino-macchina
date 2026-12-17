"""Rifà l'audio delle anteprime della coda (erano a 96 kHz con 64 kbit/s: audio rovinato).
Video copiato dall'anteprima, audio preso dall'originale con le stesse correzioni (-14 LUFS, stessa durata)."""
import json, os, subprocess, sys
R = json.load(open("registro/registro.json"))
os.makedirs("coda/vs2", exist_ok=True)
fatti = 0
for f in sorted(os.listdir("coda/vs")):
    id_ = f[:-4]
    src = R.get(id_, {}).get("file", {}).get("originale")
    out = f"coda/vs2/{f}"
    if os.path.exists(out) or not src or not os.path.exists(src):
        if not src: print("manca originale", id_, flush=True)
        continue
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"coda/vs/{f}"],
                         capture_output=True, text=True).stdout.strip()
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"coda/vs/{f}", "-i", src, "-map", "0:v:0", "-map", "1:a:0",
                        "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "80k",
                        "-t", dur, "-movflags", "+faststart", out], capture_output=True, text=True)
    if r.returncode: print("errore", id_, r.stderr[-300:], flush=True)
    else: fatti += 1
print("fatti", fatti, flush=True)
