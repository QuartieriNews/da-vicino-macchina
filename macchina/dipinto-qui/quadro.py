"""Dipinto qui · il quadro che nasce, senza scritte: la parte del reel che resta disegnata in Python.

  python3 quadro.py <scheda.json> <cartella> [--foto <file>]

La scheda è quella della serie (slug, photo, style, area, gender, place, meta, credit, cx, cy, zoom, seed, p0, notes…);
la foto è `--foto` oppure il file del magazzino `immagini/<photo>`. Scrive nella cartella:
- quadro.mp4: 0–14 s, il quadro che si compone (pennellate, tessere, puntini…) con il lento avvicinamento del vecchio
  dq.py, senza etichette né cartellini (li mette HyperFrames);
- finale.png: il quadro finito; foto.jpg: la foto tagliata 9:16 (per il confronto «dal vero»); parete.jpg: la parete del museo;
- quadro.json: pittore (nome), durata, P0.
I motori dei pittori (motore/) sono quelli del documento claude/dipinto-qui-codice-pittori.md: stesse schede e stesso seme
danno lo stesso quadro.
"""
import json
import os
import subprocess
import sys

import cv2
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, f"{HERE}/motore")
import motori  # noqa: E402
import styles  # noqa: E402

ENGINES = {**styles.ENGINES, **motori.ENGINES}
W, H, FPS = 1080, 1920, 30
T_B0, T_B1, T_MUS = 0.0, 13.4, 14.0
MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")


def crop916(img, cx=0.5, cy=0.5, zoom=1.0):
    h, w = img.shape[:2]
    ch = h / zoom
    cw = ch * W / H
    if cw > w:
        cw, ch = w, w * H / W
    x0 = int(np.clip(cx * w - cw / 2, 0, w - cw))
    y0 = int(np.clip(cy * h - ch / 2, 0, h - ch))
    return cv2.resize(img[y0:y0 + int(ch), x0:x0 + int(cw)], (W, H), interpolation=cv2.INTER_AREA)


def main():
    spec = json.load(open(sys.argv[1]))
    out = os.path.abspath(sys.argv[2])
    os.makedirs(out, exist_ok=True)
    foto = sys.argv[sys.argv.index("--foto") + 1] if "--foto" in sys.argv else f"{MAG}/immagini/{os.path.basename(spec['photo'])}"
    rng = np.random.default_rng(spec.get("seed", 5))
    photo_bgr = crop916(cv2.imread(foto), spec.get("cx", 0.5), spec.get("cy", 0.5), spec.get("zoom", 1.0))
    engine = ENGINES[spec["style"]](photo_bgr, spec, rng)
    cv2.imwrite(f"{out}/foto.jpg", photo_bgr, [cv2.IMWRITE_JPEG_QUALITY, 92])
    final = np.clip(engine.final(), 0, 255).astype(np.uint8)
    cv2.imwrite(f"{out}/finale.png", final[..., ::-1])
    # la parete del museo (come wall_bg del vecchio dq.py)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.10 * ((xx / W - 0.5) ** 2 + (yy / H - 0.45) ** 2) * 2.2
    n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.2) * 2.5
    wall = np.array((224, 219, 210), np.float32)[None, None] * v[..., None] + n[..., None]
    cv2.imwrite(f"{out}/parete.jpg", np.clip(wall, 0, 255).astype(np.uint8)[..., ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
    p0 = spec.get("p0", {"matisse": 0.10, "hokusai": 0.22, "leonardo": 0.30, "seurat": 0.12, "klimt": 0.10}.get(spec["style"], 0.04))
    tmp = f"{out}/quadro.part.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                           "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
    for i in range(int(T_MUS * FPS)):
        t = i / FPS
        fr = engine.frame(p0 + (1 - p0) * min(max((t - T_B0) / (T_B1 - T_B0), 0.0), 1.0))
        z = 1.0 + 0.03 * t / T_MUS
        M = np.array([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * H * 0.55]], np.float32)
        fr = cv2.warpAffine(fr, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        pr.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    pr.stdin.close()
    if pr.wait() != 0:
        raise SystemExit("ffmpeg: quadro non scritto")
    os.replace(tmp, f"{out}/quadro.mp4")
    json.dump({"pittore": engine.name, "durata_quadro": T_MUS, "p0": p0, "foto": foto}, open(f"{out}/quadro.json", "w"), ensure_ascii=False)
    print(json.dumps({"pittore": engine.name, "cartella": out}, ensure_ascii=False))


if __name__ == "__main__":
    main()
