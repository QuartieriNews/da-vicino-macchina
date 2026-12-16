"""Garbatella · Scritto qui 3: monta la scena del condominio (19,9–32,3 s) e la nuova domanda sulla scheda finale."""
import subprocess, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 1080, 1920, 30
BASE = "g3/audio-cta.mp4"; FIN = "g3/finestre.mp4"; OUT = "out/scritto-qui-garbatella-03-le-luci-nelle-case-degli-altri.mp4"
T0, T1, XF = 19.9, 32.3, 0.3
def frames(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
# --- scheda: nuova domanda e nuovo bottone ---
Y0, Y1, X0, X1 = 1080, 1420, 60, 1020
fin = np.asarray(Image.open("fr/g3fin.png").convert("RGB"))
P_old = fin[Y0:Y1, X0:X1].copy()
r = P_old.astype(int)
mask = np.zeros(P_old.shape[:2], np.uint8)
q = r[1165 - Y0:1316 - Y0, 110 - X0:980 - X0]
mask[1165 - Y0:1316 - Y0, 110 - X0:980 - X0] = (q.sum(2) < 600).astype(np.uint8) * 255
mask = cv2.dilate(mask, np.ones((5, 5), np.uint8))
mask[1315 - Y0:1388 - Y0, 114 - X0:566 - X0] = 255
bgr = cv2.cvtColor(P_old, cv2.COLOR_RGB2BGR)
inp = cv2.cvtColor(cv2.inpaint(bgr, mask, 6, cv2.INPAINT_TELEA), cv2.COLOR_BGR2RGB)
# grana della carta (misurata su una zona pulita) sopra la parte ricostruita
pulito = r[1395 - Y0:1410 - Y0, 600 - X0:900 - X0]
sd = float(pulito.std(axis=(0, 1)).mean())
rng = np.random.default_rng(3)
gr = cv2.GaussianBlur(rng.normal(0, sd, mask.shape).astype(np.float32), (0, 0), 0.6)
inp = np.where(mask[..., None] > 0, np.clip(inp.astype(np.float32) + gr[..., None], 0, 255), inp).astype(np.uint8)
P_inp = inp.copy()
im = Image.fromarray(inp); d = ImageDraw.Draw(im)
FS = ImageFont.truetype("/tmp/fonti/fontsource-dm-serif-display-5.3.1/package/files/dm-serif-display-latin-400-normal.woff", 64)
FB = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 34)
d.text((120 - X0, 1155 - Y0), "E tu, alla Montagnola, hai un", font=FS, fill=(30, 26, 24))
d.text((120 - X0, 1226 - Y0), "vicino che è come di famiglia?", font=FS, fill=(30, 26, 24))
t = "Taggalo nei commenti ↓"; tw = FB.getbbox(t)[2]
d.rounded_rectangle((120 - X0, 1320 - Y0, 120 + 23 + tw + 25 - X0, 1381 - Y0), radius=10, fill=(244, 197, 57))
d.text((143 - X0, 1330 - Y0), t, font=FB, fill=(31, 22, 10))
P_new = np.asarray(im)
Image.fromarray(np.concatenate([P_old, P_new], 0)).save("fr/g3scheda.png")
delta = P_new.astype(np.int16) - P_old.astype(np.int16)
D0 = None; stime = []
TY = 1170 - Y0; TPL = cv2.cvtColor(fin, cv2.COLOR_RGB2GRAY)[1170:1312, 115:950]
MQ = np.zeros(mask.shape, np.uint8); MQ[1165 - Y0:1316 - Y0, 110 - X0:980 - X0] = mask[1165 - Y0:1316 - Y0, 110 - X0:980 - X0]
DD = (P_old.astype(np.float32) - P_inp.astype(np.float32))
MQ[np.abs(DD).max(2) < 60] = 0
DELTA = delta.astype(np.float32)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", BASE,
                        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy",
                        "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
fg = frames(FIN)
for i, f in enumerate(frames(BASE)):
    t = i / FPS
    if T0 - 1e-6 <= t < T1 - 1e-6:
        g = next(fg, None)
        if g is not None:
            a = min(1.0, (t - T0) / XF, (T1 - t) / XF)
            a = max(0.0, a); a = a * a * (3 - 2 * a)
            f = cv2.addWeighted(g, a, f, 1 - a, 0) if a < 1 else g
    if 37.95 <= t < 38.05 and D0 is None:
        D0 = float(np.abs(f[Y0:Y1, X0:X1].astype(int) - P_old.astype(int)).mean())
    if t >= 38.1:
        f = f.copy()
        if t < 38.6:
            g = cv2.cvtColor(f, cv2.COLOR_RGB2GRAY)
            rr = cv2.matchTemplate(g[Y0:Y0 + 400, X0:X1], TPL, cv2.TM_CCOEFF_NORMED)
            _, mx, _, loc = cv2.minMaxLoc(rr)
            if mx < 0.25:
                a, dy = 0.0, 0.0
            else:
                y = loc[1]; dy = float(y)
                if 0 < y < rr.shape[0] - 1:
                    c0, c1, c2 = rr[y - 1, loc[0]], rr[y, loc[0]], rr[y + 1, loc[0]]
                    den = c0 - 2 * c1 + c2
                    if den != 0: dy = y + 0.5 * (c0 - c2) / den
                dy -= TY
                M = np.float32([[1, 0, 0], [0, 1, dy]])
                sh = lambda z: cv2.warpAffine(z, M, (X1 - X0, Y1 - Y0 + 40), flags=cv2.INTER_LINEAR, borderValue=0)
                reg = f[Y0:Y1 + 40, X0:X1]
                mq = sh(MQ) > 127
                mk = sh(mask)
                fi = cv2.inpaint(np.ascontiguousarray(reg), mk, 6, cv2.INPAINT_TELEA).astype(np.float32)
                dd = sh(DD)[mq]
                a = float(((reg.astype(np.float32)[mq] - fi[mq]) * dd).sum() / max(1.0, (dd * dd).sum()))
                a = max(0.0, min(1.0, a))
                if a > 0:
                    dl = sh(DELTA)
                    f[Y0:Y1 + 40, X0:X1] = np.clip(reg.astype(np.float32) + a * dl, 0, 255).astype(np.uint8)
            stime.append((round(t, 3), round(a, 3), round(dy, 1)))
        else:
            reg = f[Y0:Y1, X0:X1]
            f[Y0:Y1, X0:X1] = np.clip(reg.astype(np.int16) + delta, 0, 255).astype(np.uint8)
    enc.stdin.write(np.ascontiguousarray(f).tobytes())
enc.stdin.close(); enc.wait(); print("ok", i + 1, "fotogrammi", stime)
