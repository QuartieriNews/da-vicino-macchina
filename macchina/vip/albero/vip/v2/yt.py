"""Spezzoni da YouTube per i reel v2.

  python3 yt.py search "ricerca" [n]          id | durata | canale | titolo (e salva i metadati in yt/<id>.json)
  python3 yt.py fetch <id> <downloadUrl>       scarica il file (link firmato di Apify) in yt/<id>.mp4 e fa il provino
  python3 yt.py sheet <id> [passo_s]           provino: un fotogramma ogni passo secondi, con il tempo
  python3 yt.py get <id> [passo_s] [--sec A-B]  scarica direttamente con yt-dlp (cookie YouTube dell'utente) e fa il provino
Il download diretto usa /home/claude/.yt/cookies.txt (solo cookie youtube.com); Apify resta come riserva.
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

D = "/home/claude/vip/v2/yt"
os.makedirs(D, exist_ok=True)


def search(q, n=6):
    out = ytdlp(["--flat-playlist", "--dump-json", f"ytsearch{n}:{q}"], 120).stdout
    for line in out.splitlines():
        try:
            j = json.loads(line)
        except ValueError:
            continue
        meta = dict(id=j["id"], title=j.get("title", ""), channel=j.get("channel") or j.get("uploader") or "", duration=j.get("duration"))
        json.dump(meta, open(f"{D}/{j['id']}.json", "w"), ensure_ascii=False)
        print(f"{j['id']} | {meta['duration']} | {meta['channel'][:28]} | {meta['title'][:90]}")


def sheet(vid, step=2.0):
    f = f"{D}/{vid}.mp4"
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True,
                               text=True).stdout)
    tmp = f"{D}/_sheet_{vid}"
    os.makedirs(tmp, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", f"fps=1/{step},scale=240:-2", f"{tmp}/%04d.jpg"], check=True)
    files = sorted(os.listdir(tmp))[:60]
    ims = [Image.open(f"{tmp}/{x}") for x in files]
    if not ims:
        return
    w, h = ims[0].size
    cols = 6
    rows = (len(ims) + cols - 1) // cols
    sh = Image.new("RGB", (cols * w, rows * (h + 16)), (20, 20, 20))
    d = ImageDraw.Draw(sh)
    for k, im in enumerate(ims):
        x, y = (k % cols) * w, (k // cols) * (h + 16)
        sh.paste(im, (x, y))
        d.text((x + 4, y + h + 2), f"{k * step:.0f}s", fill=(255, 255, 255), font=ImageFont.load_default())
    sh.save(f"{D}/{vid}_sheet.jpg", quality=82)
    for x in files:
        os.remove(f"{tmp}/{x}")
    print(f"{D}/{vid}_sheet.jpg  durata {dur:.1f}s  {len(ims)} fotogrammi")


def fetch(vid, url):
    f = f"{D}/{vid}.mp4"
    subprocess.run(["curl", "-s", "-m", "300", "-o", f, url], check=True)
    sheet(vid)


COOK = "/home/claude/.yt/cookies.txt"


def ytdlp(args, timeout=900):
    env = dict(os.environ, SSL_CERT_FILE="/root/.ccr/ca-bundle.crt")
    base = ["yt-dlp", "--no-warnings", "--js-runtimes", "node"]
    if os.path.exists(COOK):
        base += ["--cookies", COOK]
    return subprocess.run(base + args, capture_output=True, text=True, timeout=timeout, env=env)


def get(vid, step=2.0, sec=None):
    f = f"{D}/{vid}.mp4"
    meta_f = f"{D}/{vid}.json"
    j = ytdlp(["--skip-download", "--dump-json", f"https://www.youtube.com/watch?v={vid}"], 200)
    try:
        info = json.loads(j.stdout.splitlines()[-1])
    except (ValueError, IndexError):
        print("ERRORE metadati:", j.stderr[-600:])
        return
    old = json.load(open(meta_f)) if os.path.exists(meta_f) else {}
    meta = dict(id=vid, title=info.get("title", ""), channel=info.get("channel") or info.get("uploader") or "", duration=info.get("duration"),
                url=f"https://www.youtube.com/watch?v={vid}", upload_date=info.get("upload_date"))
    if old.get("credit"):
        meta["credit"] = old["credit"]
    args = ["-f", "bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720][ext=mp4]/bv*[height<=720]+ba/b",
            "--merge-output-format", "mp4", "-o", f"{D}/{vid}.%(ext)s", "--force-overwrites"]
    if sec:
        args += ["--download-sections", f"*{sec}", "--force-keyframes-at-cuts"]
        meta["section"] = sec
    r = ytdlp(args + [f"https://www.youtube.com/watch?v={vid}"])
    if r.returncode != 0 or not os.path.exists(f):
        print("ERRORE download:", r.stderr[-800:])
        return
    json.dump(meta, open(meta_f, "w"), ensure_ascii=False)
    print(f"{vid} | {meta['duration']}s | {meta['channel']} | {meta['title'][:90]}")
    sheet(vid, step)


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "search":
        search(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 6)
    elif cmd == "fetch":
        fetch(sys.argv[2], sys.argv[3])
    elif cmd == "get":
        a = sys.argv[2:]
        sec = None
        if "--sec" in a:
            i = a.index("--sec")
            sec = a[i + 1]
            a = a[:i] + a[i + 2:]
        get(a[0], float(a[1]) if len(a) > 1 else 2.0, sec)
    elif cmd == "sheet":
        sheet(sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 2.0)
