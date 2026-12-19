"""Dipinto qui · provino pittori: strumenti comuni (foto, cielo, campo di direzioni, pennellate, rilievo).

Tutto lavora su immagini 1080x1920 (verticale del reel). Le immagini a colori sono RGB.
Copiato il 19/12 dal documento di progetto claude/dipinto-qui-codice-pittori.md (versione del 16 novembre).
"""
import os
import numpy as np
import cv2

W, H = 1080, 1920
HERE = os.path.dirname(os.path.abspath(__file__))
SWEEP = False


def crop916(img, cx=0.5, cy=0.5, zoom=1.0):
    h, w = img.shape[:2]
    ch = h / zoom
    cw = ch * W / H
    if cw > w:
        cw, ch = w, w * H / W
    x0 = int(np.clip(cx * w - cw / 2, 0, w - cw))
    y0 = int(np.clip(cy * h - ch / 2, 0, h - ch))
    return cv2.resize(img[y0:y0 + int(ch), x0:x0 + int(cw)], (W, H), interpolation=cv2.INTER_CUBIC)


def blur(a, s):
    return cv2.GaussianBlur(a, (0, 0), s)


def gradmap(t, stops):
    """t in [0,1] -> colore RGB float32 interpolando i punti (pos, (r,g,b))."""
    pos = np.array([s[0] for s in stops], np.float32)
    cols = np.array([s[1] for s in stops], np.float32)
    return np.stack([np.interp(t, pos, cols[:, i]) for i in range(3)], -1).astype(np.float32)


def smooth(bgr, sp=14, sr=24):
    sm = bgr.copy()
    for _ in range(2):
        sm = cv2.bilateralFilter(sm, 11, 50, 11)
    return cv2.pyrMeanShiftFiltering(sm, sp, sr)


def sky_mask(bgr, deep=False):
    """Cielo: zone chiare o azzurre, lisce, collegate al bordo alto (le nuvole interne restano cielo).
    deep=True (scelta per foto): vale come cielo anche l'azzurro molto saturo e scuro (cielo blu intenso)."""
    sm = cv2.bilateralFilter(bgr, 9, 40, 9)
    hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV).astype(np.int32)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    cand = ((v > 150) & (s < 70)) | ((h >= 88) & (h <= 132) & (v > 115) & (s < 150))
    if deep:
        cand |= (h >= 95) & (h <= 128) & (v > 70) & (s >= 150)
    g = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY).astype(np.float32)
    tex = cv2.blur(np.abs(cv2.Laplacian(blur(g, 1.5), cv2.CV_32F)), (21, 21))
    cand &= tex < 4.0
    edges = cv2.Canny(cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY), 25, 75)
    cand &= cv2.dilate(edges, np.ones((3, 3), np.uint8)) == 0
    m = cand.astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    n, lab = cv2.connectedComponents(m)
    keep = np.unique(lab[:12])
    keep = keep[keep != 0]
    sky = np.isin(lab, keep).astype(np.uint8)
    # riempie i buchi chiusi (nuvole, uccelli) e ammorbidisce il bordo
    inv = 1 - sky
    n, lab = cv2.connectedComponents(inv)
    for i in range(1, n):
        comp = lab == i
        if comp[-1].any() or comp[:, 0].any() and comp[:, -1].any():
            continue
        if comp.sum() < 6000:
            sky[comp] = 1
    sky = cv2.morphologyEx(sky, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    return sky.astype(bool)


def orientation(gray, sigma=2.0, rho=9.0):
    """Tangente ai contorni (struttura locale): cos, sin, coerenza 0-1, forza."""
    g = blur(gray, sigma)
    ix = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3)
    iy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
    j11, j22, j12 = blur(ix * ix, rho), blur(iy * iy, rho), blur(ix * iy, rho)
    ang = 0.5 * np.arctan2(2 * j12, j11 - j22) + np.pi / 2
    lam = np.sqrt((j11 - j22) ** 2 + 4 * j12 ** 2)
    coh = lam / (j11 + j22 + 1e-9)
    return np.cos(ang).astype(np.float32), np.sin(ang).astype(np.float32), coh.astype(np.float32), (j11 + j22).astype(np.float32)


def blend_field(tx, ty, w, dx, dy):
    """Mescola la tangente (segno ambiguo) con un campo di riserva dx,dy con peso w."""
    s = np.where(tx * dx + ty * dy < 0, -1.0, 1.0).astype(np.float32)
    fx = w * tx * s + (1 - w) * dx
    fy = w * ty * s + (1 - w) * dy
    n = np.hypot(fx, fy) + 1e-6
    return (fx / n).astype(np.float32), (fy / n).astype(np.float32)


def trace(fx, fy, x, y, n, step, curv=1.0, sign=1.0):
    pts = [(x, y)]
    pdx = pdy = None
    for _ in range(n):
        xi, yi = int(x), int(y)
        if xi < 0 or yi < 0 or xi >= W or yi >= H:
            break
        dx, dy = float(fx[yi, xi]) * sign, float(fy[yi, xi]) * sign
        if pdx is not None:
            if dx * pdx + dy * pdy < 0:
                dx, dy = -dx, -dy
            dx, dy = pdx * (1 - curv) + dx * curv, pdy * (1 - curv) + dy * curv
            nn = (dx * dx + dy * dy) ** 0.5 + 1e-6
            dx, dy = dx / nn, dy / nn
        x += dx * step
        y += dy * step
        pts.append((x, y))
        pdx, pdy = dx, dy
    return pts


class Canvas:
    """Tela RGB uint8 con mappa delle altezze per il rilievo della pittura."""

    def __init__(self, ground, rng):
        self.img = np.clip(ground, 0, 255).astype(np.uint8).copy()
        self.hgt = np.zeros((H, W), np.uint8)
        self.rng = rng
        self.count = 0

    def stroke(self, pts, color, width, h=None):
        p = np.round(np.asarray(pts, np.float32) * 4).astype(np.int32)
        col = tuple(int(np.clip(v, 0, 255)) for v in color)
        width = max(1, int(width))
        if len(p) == 1:
            cv2.circle(self.img, tuple(p[0]), width * 2, col, -1, cv2.LINE_AA, shift=2)
            cv2.circle(self.hgt, tuple(p[0]), width * 2, int(h if h is not None else self.rng.integers(140, 256)), -1, cv2.LINE_8, shift=2)
        else:
            cv2.polylines(self.img, [p], False, col, width, cv2.LINE_AA, shift=2)
            cv2.polylines(self.hgt, [p], False, int(h if h is not None else self.rng.integers(140, 256)), width, cv2.LINE_8, shift=2)
        self.count += 1


def seeds(spacing, rng, mask=None):
    ys, xs = np.mgrid[spacing // 2:H:spacing, spacing // 2:W:spacing]
    xs = (xs + rng.uniform(-spacing / 2, spacing / 2, xs.shape)).clip(0, W - 1).astype(int).ravel()
    ys = (ys + rng.uniform(-spacing / 2, spacing / 2, ys.shape)).clip(0, H - 1).astype(int).ravel()
    if mask is not None:
        keep = mask[ys, xs]
        xs, ys = xs[keep], ys[keep]
    order = rng.permutation(len(xs))
    return xs[order], ys[order]


def paint_layer(cv, ref, fx, fy, spacing, width, length, step=3.0, jitter=8.0, mask=None, curv=0.7, hue_jit=None, wjit=1):
    rng = cv.rng
    xs, ys = seeds(spacing, rng, mask)
    if SWEEP:                                           # nel reel: ogni strato scende dall'alto, con un po' di disordine
        o = np.argsort(ys + rng.normal(0, 160, len(ys)))
        xs, ys = xs[o], ys[o]
    n = max(1, int(length / step))
    for x, y in zip(xs, ys):
        col = ref[y, x] + rng.normal(0, jitter, 3)
        if hue_jit is not None:
            col = hue_jit(col, x, y)
        pts = trace(fx, fy, float(x), float(y), int(n * rng.uniform(0.7, 1.15)), step, curv, sign=1.0 if rng.random() < 0.5 else -1.0)
        cv.stroke(pts, col, width + int(rng.integers(-wjit, wjit + 1)))


def lic(fx, fy, rng, steps=9, step=1.3, sigma=0.7):
    """Venatura delle setole: rumore spalmato lungo il campo di direzioni."""
    noise = blur(rng.random((H, W)).astype(np.float32), sigma)
    gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
    acc, cnt = noise.copy(), 1
    for sgn in (1.0, -1.0):
        px, py = gx.copy(), gy.copy()
        pdx, pdy = fx * sgn, fy * sgn
        for _ in range(steps):
            dx = cv2.remap(fx, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            dy = cv2.remap(fy, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            flip = (dx * pdx + dy * pdy) < 0
            dx = np.where(flip, -dx, dx)
            dy = np.where(flip, -dy, dy)
            px += dx * step
            py += dy * step
            acc += cv2.remap(noise, px, py, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
            cnt += 1
            pdx, pdy = dx, dy
    out = acc / cnt
    return ((out - out.mean()) / (out.std() + 1e-6)).astype(np.float32)


def weave(period=4.6, amp=1.0):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    return (amp * (0.5 * np.sin(2 * np.pi * xx / period) + 0.5 * np.sin(2 * np.pi * yy / period))).astype(np.float32)


def shade(img_u8, hgt_u8, st, relief=1.0, streak=0.35, light=(-0.55, -0.83), weave_amp=0.035, spec=0.0, wv=None):
    """Rilievo della pittura su un'immagine e la sua mappa delle altezze (st = venatura delle setole già calcolata)."""
    h = blur(hgt_u8.astype(np.float32) / 255.0, 1.1)
    hh = h * relief + (st * streak * 0.12 if streak > 0 else 0)
    gx = cv2.Sobel(hh, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(hh, cv2.CV_32F, 0, 1, ksize=3)
    shd = -(gx * light[0] + gy * light[1])
    img = img_u8.astype(np.float32)
    img *= (1 + 0.2 * np.clip(shd, -1.5, 1.5))[..., None]
    if streak > 0:
        img *= (1 + 0.035 * st)[..., None]
    if spec > 0:
        img += (spec * 255 * np.clip(shd - 0.35, 0, 1) ** 1.5)[..., None]
    if weave_amp > 0:
        img *= (1 + weave_amp * (weave() if wv is None else wv))[..., None]
    return np.clip(img, 0, 255)


def finish(cv, fx, fy, relief=1.0, streak=0.35, light=(-0.55, -0.83), weave_amp=0.035, spec=0.0, rng=None):
    """Rilievo della pittura: luce radente sulle pennellate e sulle setole, trama della tela."""
    rng = rng or cv.rng
    st = lic(fx, fy, rng) if streak > 0 else 0
    return shade(cv.img, cv.hgt, st, relief, streak, light, weave_amp, spec)


def paper(color, rng, stains=14, fiber=3.0):
    n = rng.normal(0, 1, (H, W)).astype(np.float32)
    g = np.empty((H, W, 3), np.float32)
    g[:] = color
    low = blur(rng.normal(0, 1, (H, W)).astype(np.float32), 60)
    low /= low.std() + 1e-6
    return g + (blur(n, 0.8) * fiber + low * stains)[..., None]


def hsv_of(rgb):
    return cv2.cvtColor(np.clip(rgb, 0, 255).astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)


class Ctx:
    def __init__(self, path=None, cx=0.5, cy=0.5, zoom=1.0, seed=7, img=None, water=None, **extra):
        self.bgr = crop916(cv2.imread(path) if img is None else img, cx, cy, zoom)
        self.water = np.zeros((H, W), bool) if water is None else water
        self.extra = extra
        self.rgb = self.bgr[..., ::-1].astype(np.float32)
        self.gray = cv2.cvtColor(self.bgr, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255.0
        self.seed = seed
        self.sky = sky_mask(self.bgr, deep=bool(extra.get("deep_sky")))
        self._sm = None

    def rng(self, k=0):
        return np.random.default_rng(self.seed * 1000 + k)

    @property
    def sm(self):
        if self._sm is None:
            self._sm = smooth(self.bgr)
        return self._sm
