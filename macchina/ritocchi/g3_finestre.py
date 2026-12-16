"""Garbatella · Scritto qui 3: dalle 19,9 alle 32,3 s una facciata di condominio (finestre che si accendono, come la
grafica finale del reel) al posto delle foto di strada, con i sottotitoli a parole come nel resto del reel."""
import json, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, H, FPS = 1080, 1920, 30
T0, T1 = 19.9, 32.3
F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 82)
FL = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 30)
rng = np.random.default_rng(7)
BG = (44, 43, 52); DARK = (30, 31, 42); LIT = (232, 184, 96); SILL = (78, 76, 86)
PX, PY, WW, WH = 242, 254, 146, 164
X0, Y0 = -116, 14
cols = [X0 + k * PX for k in range(6)]; rows = [Y0 + k * PY for k in range(9)]
# quando si accende ogni finestra (alcune già accese all'inizio)
acc = {}
for r in range(len(rows)):
    for c in range(len(cols)):
        u = rng.random()
        acc[(r, c)] = -1 if u < 0.22 else (T0 + 0.6 + rng.random() * 10.5 if u < 0.78 else 99)
base = Image.new("RGB", (W + 200, H + 200), BG)
noise = (rng.normal(0, 6, (H + 200, W + 200, 1))).clip(-14, 14)
base = Image.fromarray((np.asarray(base).astype(float) + noise).clip(0, 255).astype(np.uint8))
# parole con tempi (da whisper sull'originale), raggruppate come nei sottotitoli originali
P = json.load(open("/home/claude/ritocchi/testo-scritto-qui-garbatella-03-le-luci-nelle-case-degli-altri.json"))
testo = [("Gli inquilini", "si riuniscono."), ("Potrebbero fare", "il test del DNA."),
         ("Invece scelgono", "di crescere la bambina", "tutti insieme."), ("Può un condominio", "diventare una famiglia?")]
parole = [p for p in P if 19.8 <= p[0] <= 31.3]
blocchi, k = [], 0
for b in testo:
    righe = []
    for riga in b:
        ws = []
        for w in riga.split():
            t0, t1, _ = parole[k]; k += 1
            ws.append((w, t0, t1))
        righe.append(ws)
    blocchi.append(righe)
inizi = [b[0][0][1] for b in blocchi]
def blocco_at(t):
    for j, s in enumerate(inizi):
        e = inizi[j + 1] - 0.12 if j + 1 < len(inizi) else 32.4
        if s - 0.12 <= t < e:
            return blocchi[j]
    return None
def sottotitoli(img, t):
    b = blocco_at(t)
    if not b: return img
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay); ds = ImageDraw.Draw(sh)
    lh = 101; ytop = 1040 - (len(b) * lh) // 2
    for n, riga in enumerate(b):
        sp = F.getlength(" ")
        tot = sum(F.getlength(w) for w, _, _ in riga) + sp * (len(riga) - 1)
        x = (W - tot) / 2; y = ytop + n * lh
        for w, t0, t1 in riga:
            col = (247, 196, 49, 255) if t0 <= t < t1 + 0.05 else ((255, 255, 255, 255) if t >= t1 else (255, 255, 255, 120))
            ds.text((x, y + 3), w, font=F, fill=(0, 0, 0, 190)); d.text((x, y), w, font=F, fill=col)
            x += F.getlength(w) + sp
    sh = sh.filter(ImageFilter.GaussianBlur(7))
    return Image.alpha_composite(Image.alpha_composite(img.convert("RGBA"), sh), lay)
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "/home/claude/ritocchi/g3/finestre.mp4"], stdin=subprocess.PIPE)
n = int(round((T1 - T0) * FPS))
for i in range(n):
    t = T0 + i / FPS
    z = 1.0 + 0.05 * (i / n)                      # lento avvicinamento
    img = base.copy(); d = ImageDraw.Draw(img)
    for r, y in enumerate(rows):
        for c, x in enumerate(cols):
            a = acc[(r, c)]
            f = 1.0 if a < 0 else max(0.0, min(1.0, (t - a) / 0.35))
            col = tuple(int(DARK[q] + (LIT[q] - DARK[q]) * f) for q in range(3))
            d.rectangle((x + 100, y + 100, x + 100 + WW, y + 100 + WH), fill=col)
            d.rectangle((x + 92, y + 100 + WH + 6, x + 108 + WW, y + 100 + WH + 18), fill=SILL)
    cw, ch = int(W / z), int(H / z)
    img = img.crop((100 + (W - cw) // 2, 100 + (H - ch) // 2, 100 + (W + cw) // 2, 100 + (H + ch) // 2)).resize((W, H), Image.BILINEAR)
    d = ImageDraw.Draw(img)
    d.rectangle((60, 246, 82, 268), fill=(205, 52, 48))
    d.text((98, 240), "SCRITTO QUI", font=FL, fill=(236, 236, 236))
    img = sottotitoli(img, t).convert("RGB")
    proc.stdin.write(img.tobytes())
proc.stdin.close(); proc.wait()
print("ok", n, "fotogrammi")
