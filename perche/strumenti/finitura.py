#!/usr/bin/env python3
"""Finitura dopo il render: volume a circa -15,5 LUFS (picco sotto -1 dB), faststart,
copertina dal fotogramma della domanda completa, reel.mp4 nella cartella-post.
Uso: finitura.py ep1 ep2 ...  (la cartella viene da elenco-perche.csv, il tempo della copertina da parole.json)"""
import json, re, subprocess, sys, os

BASE = "/home/claude/Perche/puntate"
POST = "/home/claude/consegna/perche-post"
TARGET = -15.5


def cartella(ep):
    """Cartella-post della puntata: la riga di elenco-perche.csv con lo stesso titolo."""
    import csv
    titolo = json.load(open(f"{BASE}/{ep}/puntata.json"))["titolo"]
    for r in csv.DictReader(open(f"{POST}/elenco-perche.csv")):
        if r["titolo"] == titolo:
            return r["cartella"]
    sys.exit(f"{ep}: nessuna riga con questo titolo in elenco-perche.csv")


def tempo_copertina(ep):
    """Fotogramma della domanda completa: 0,15 s prima della fine della parola col «?»."""
    parole = json.load(open(f"{BASE}/{ep}/parole.json"))["parole"]
    q = next(x for x in parole if x["w"].rstrip('»"').endswith("?"))
    return round(q["e"] - 0.15, 2)


def misura(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f, "-map", "0:a", "-af",
                        "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    s = r.stderr[r.stderr.rfind("Summary:"):]
    i = float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1))
    p = float(re.search(r"Peak:\s+(-?[\d.]+) dBFS", s).group(1))
    return i, p


def durata(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                 "csv=p=0", f], capture_output=True, text=True).stdout.strip())


for ep in sys.argv[1:]:
    src = f"{BASE}/{ep}/video.mp4"
    dst_dir = f"{POST}/{cartella(ep)}"
    os.makedirs(dst_dir, exist_ok=True)
    i0, p0 = misura(src)
    gain = round(TARGET - i0, 2)
    tmp = f"/tmp/fin-{ep}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-c:v", "copy", "-af",
                    f"volume={gain}dB,alimiter=limit=0.84:level=false:attack=2:release=50",
                    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", tmp], check=True)
    i1, p1 = misura(tmp)
    os.replace(tmp, f"{dst_dir}/reel.mp4")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(tempo_copertina(ep)), "-i", src, "-frames:v", "1",
                    "-q:v", "2", f"{dst_dir}/copertina.jpg"], check=True)
    print(json.dumps({"ep": ep, "prima": [i0, p0], "dopo": [i1, p1], "durata": round(durata(f"{dst_dir}/reel.mp4"), 1)}),
          flush=True)
