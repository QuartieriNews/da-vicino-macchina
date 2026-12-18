"""Anteprime leggere (720p) di tutti i reel v2 per la pagina unica «tutti».

  python3 preview_all.py            codifica le anteprime mancanti o superate in prod/tutti/media
Le anteprime: 720x1280, H.264 circa 800 kbit/s, AAC 96 kbit/s, faststart; copertina 540x960.
"""
import os
import subprocess
import sys

sys.path.insert(0, "/home/claude/vip/v2")
import gallery2  # noqa: E402
from PIL import Image  # noqa: E402

V2 = "/home/claude/vip/v2"
OUT = "/home/claude/vip/prod/tutti/media"
os.makedirs(OUT, exist_ok=True)


def one(slug):
    src = f"{V2}/deliver/{slug}.mp4"
    if not os.path.exists(src):
        print("manca", slug, flush=True)
        return
    dst = f"{OUT}/{slug}.mp4"
    if not (os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(src)):
        tmp = f"{OUT}/{slug}.tmp.mp4"
        cmd = ["ffmpeg", "-y", "-v", "error", "-i", src, "-vf", "scale=720:1280:flags=lanczos",
               "-c:v", "libx264", "-preset", "veryfast", "-b:v", "800k", "-maxrate", "1000k", "-bufsize", "1600k",
               "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "96k", "-ac", "2", tmp]
        r = subprocess.run(cmd)
        if r.returncode != 0:
            print("ERRORE", slug, flush=True)
            return
        os.replace(tmp, dst)
    pj = f"{OUT}/{slug}.jpg"
    sj = f"{V2}/deliver/{slug}.jpg"
    if os.path.exists(sj) and not (os.path.exists(pj) and os.path.getmtime(pj) > os.path.getmtime(sj)):
        im = Image.open(sj).convert("RGB")
        im.thumbnail((540, 960))
        im.save(pj, quality=82)
    print("ok", slug, round(os.path.getsize(dst) / 1e6, 1), "MB", flush=True)


if __name__ == "__main__":
    slugs = sys.argv[1:] or sorted(gallery2.latest())
    for s in slugs:
        one(s)
