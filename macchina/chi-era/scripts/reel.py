#!/usr/bin/env python3
"""Chi era? · montaggio del reel del martedì per gli account «<Quartiere> da vicino».

Legge un file di materiale (material/<slug>.json), la voce e i tempi delle parole,
e scrive out/<slug>.mp4 (1080x1920, 30 fps) secondo la scheda della rubrica.

  python3 reel.py render material/<slug>.json            # video completo
  python3 reel.py preview material/<slug>.json 1.0 9.5   # solo fotogrammi PNG in work/
"""
import colorsys
import json
import math
import os
import random
import re
import subprocess
import sys
import unicodedata
import wave
from multiprocessing import Pool

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = "/home/claude/davicino"
FD = f"{ROOT}/fonts"
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
OW, OH, FPS = 1080, 1920, 30
XF = 0.45          # dissolvenza tra le scene
VO = 0.30          # la voce parte qui
TAIL = 0.8         # dopo l'ultima parola, prima del cartello finale
END = 3.0          # durata del cartello finale (correzione 2)
TAIL3, END3 = 0.35, 2.2   # formato 3: dopo l'ultima parola al massimo 3 secondi (linee guida del 12 novembre)

CREAM, INK, GOLD = (251, 246, 236), (29, 37, 48), (242, 193, 78)
MARBLE, PLAQUE_TXT, PLAQUE_LINE = (239, 235, 228), (58, 55, 55), (41, 36, 33)
CARD, CHIP, FRAME, SUBBOX = (247, 241, 232), (244, 240, 230), (249, 245, 237), (10, 14, 22)
GREY_SUB, CHIP_TXT = (91, 90, 97), (32, 33, 38)

F = {"inter_b": INTER.format("Bold"), "inter_sb": INTER.format("SemiBold"), "inter_m": INTER.format("Medium"),
     "serif_i": f"{FD}/InstrumentSerif-Italic.ttf", "crimson_sb": f"{FD}/CrimsonText-SemiBold.ttf", "bebas": f"{FD}/BebasNeue-Regular.ttf"}
_fc = {}


def font(k, s):
    s = int(round(s))
    if (k, s) not in _fc:
        _fc[(k, s)] = ImageFont.truetype(F[k], s)
    return _fc[(k, s)]


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def clamp01(x):
    return max(0.0, min(1.0, x))


def smooth(x):
    x = clamp01(x)
    return x * x * (3 - 2 * x)


def ease_io(x):
    x = clamp01(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out(x, p=3):
    return 1 - (1 - clamp01(x)) ** p


def ease_out_back(x, k=1.7):
    x = clamp01(x)
    return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2


# ------------------------------------------------------------------ testo
def draw_tracked(d, xy, text, f, fill, track=0.0):
    if not track:
        d.text(xy, text, font=f, fill=fill)
        return
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=f, fill=fill)
        x += f.getlength(ch) + track


def text_width(text, f, track=0.0):
    return f.getlength(text) + track * max(0, len(text) - 1)


def sprite(text, k, size, fill, track=0.0, shadow=False, highlight=None):
    """Testo su livello trasparente ritagliato sull'inchiostro.
    Restituisce (img, ox, oy): (ox, oy) è la posizione dell'angolo in alto a sinistra dell'inchiostro dentro l'immagine."""
    f = font(k, size)
    pad = 40
    W = int(text_width(text, f, track) + f.size + 2 * pad)
    H = int(f.size * 1.6 + 2 * pad)
    m = Image.new("L", (W, H), 0)
    draw_tracked(ImageDraw.Draw(m), (pad, pad), text, f, 255, track)
    bb = m.getbbox()
    if bb is None:
        return Image.new("RGBA", (1, 1), (0, 0, 0, 0)), 0, 0
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        sm = m.point(lambda v: v * 120 // 255).filter(ImageFilter.GaussianBlur(7))
        sh.putalpha(ImageOps_offset(sm, 0, 3))
        layer.alpha_composite(sh)
    if highlight is not None:
        hl = Image.new("RGBA", (W, H), highlight[:3] + (0,))
        hl.putalpha(ImageOps_offset(m.point(lambda v: v * highlight[3] // 255), 0, 2))
        layer.alpha_composite(hl)
    col = Image.new("RGBA", (W, H), fill[:3] + (0,))
    a = fill[3] if len(fill) == 4 else 255
    col.putalpha(m.point(lambda v: v * a // 255))
    layer.alpha_composite(col)
    x0, y0, x1, y1 = bb
    c = layer.crop((max(0, x0 - 24), max(0, y0 - 24), min(W, x1 + 24), min(H, y1 + 24)))
    return c, x0 - max(0, x0 - 24), y0 - max(0, y0 - 24)


def ImageOps_offset(img, dx, dy):
    out = Image.new(img.mode, img.size, 0)
    out.paste(img, (dx, dy))
    return out


def ink_size(text, k, size, track=0.0):
    s, ox, oy = sprite(text, k, size, (255, 255, 255, 255), track)
    a = np.asarray(s.getchannel("A")) > 0
    ys, xs = np.nonzero(a)
    return xs.max() - xs.min() + 1, ys.max() - ys.min() + 1


def paste(frame, layer, xy, alpha=1.0):
    """Incolla un livello RGBA su un fotogramma RGB con opacità."""
    if alpha <= 0.003 or layer is None:
        return
    x, y = int(round(xy[0])), int(round(xy[1]))
    if alpha < 0.997:
        layer = layer.copy()
        layer.putalpha(layer.getchannel("A").point(lambda v: int(v * alpha)))
    frame.paste(layer, (x, y), layer)


def put_text(frame, text, k, size, top, fill, cx=None, left=None, right=None, track=0.0, shadow=False, alpha=1.0, highlight=None):
    s, ox, oy = sprite(text, k, size, fill, track, shadow, highlight)
    w = s.width - 2 * ox if ox else s.width
    inkw = ink_size(text, k, size, track)[0]
    x = (cx - inkw / 2 if cx is not None else left if left is not None else right - inkw) - ox
    paste(frame, s, (x, top - oy), alpha)


class Placed:
    """Testo pre-renderizzato e posizionato: si incolla velocemente a ogni fotogramma."""

    def __init__(self, text, k, size, fill, top, cx=None, left=None, right=None, track=0.0, shadow=False, highlight=None):
        self.s, ox, oy = sprite(text, k, size, fill, track, shadow, highlight)
        a = np.asarray(self.s.getchannel("A")) > 8
        ys, xs = np.nonzero(a)
        inkw = xs.max() - xs.min() + 1 if len(xs) else 0
        self.w = inkw
        x = cx - inkw / 2 if cx is not None else left if left is not None else right - inkw
        self.xy = (x - ox, top - oy)

    def draw(self, frame, alpha=1.0, dx=0, dy=0):
        paste(frame, self.s, (self.xy[0] + dx, self.xy[1] + dy), alpha)


def fit_size(text, k, size, maxw, track=0.0, minsize=10):
    while size > minsize and text_width(text, font(k, size), track) > maxw:
        size -= 1
    return size


# ------------------------------------------------------------------ fondi
def dotted_ground(hexcol):
    p = f"{ROOT}/work/ground_{hexcol.lstrip('#')}.png"
    if os.path.exists(p):
        return Image.open(p).convert("RGB")
    rnd = random.Random(hexcol)
    base = hex2rgb(hexcol)
    im = Image.new("RGBA", (OW, OH), base + (255,))
    d = ImageDraw.Draw(im, "RGBA")
    h, l, s = colorsys.rgb_to_hls(*[c / 255 for c in base])
    for _ in range(26000):
        dh, dl, ds, a = rnd.uniform(-0.02, 0.02), rnd.uniform(-0.10, 0.06), rnd.uniform(0.85, 1.12), rnd.randint(110, 190)
        if rnd.random() < 0.03:
            dh, dl, ds, a = rnd.choice((-1, 1)) * rnd.uniform(0.05, 0.08), rnd.uniform(0.05, 0.10), 1.12, 150
        r, g, b = colorsys.hls_to_rgb((h + dh) % 1, min(1, max(0, l + dl)), min(1, s * ds))
        x, y, rad = rnd.uniform(-10, OW + 10), rnd.uniform(-10, OH + 10), rnd.uniform(4, 8.5)
        d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=(int(r * 255), int(g * 255), int(b * 255), a))
    im = im.convert("RGB")
    os.makedirs(f"{ROOT}/work", exist_ok=True)
    im.save(p)
    return im


def marble(w, h, seed=3):
    rng = np.random.default_rng(seed)
    acc = np.zeros((h, w), np.float32)
    for k, amp in ((8, 1.0), (24, 0.5), (64, 0.25)):
        n = rng.random((max(2, h // k), max(2, w // k))).astype(np.float32)
        acc += amp * np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    acc /= 1.75
    veins = np.abs(np.sin((acc * 9.0 + np.linspace(0, 3, w)[None, :]) * math.pi))
    veins = (1 - veins) ** 10                       # sottili
    base = np.empty((h, w, 3), np.float32)
    base[:] = MARBLE
    base -= veins[..., None] * np.array([22, 22, 24], np.float32)
    base -= (acc[..., None] - 0.5) * 6
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ immagini
def load(path):
    return Image.open(path).convert("RGB")


def grade(img, bright=0.95, contrast=1.03, sat=0.95):
    a = np.asarray(img, np.float32)
    m = a.mean(axis=(0, 1), keepdims=True)
    a = (a - m) * contrast + m
    g = a.mean(axis=2, keepdims=True)
    a = g + (a - g) * sat
    a *= bright
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


class KenBurns:
    """Foto a tutto schermo con zoom e spostamento lenti."""

    def __init__(self, path, z0=1.0, z1=1.09, f0=(0.5, 0.5), f1=None, dark=0.0):
        img = grade(load(path))
        k = max(OW / img.width, OH / img.height) * 1.25
        self.src = img.resize((max(int(OW * 1.25) + 1, math.ceil(img.width * k)), max(int(OH * 1.25) + 1, math.ceil(img.height * k))), Image.LANCZOS)
        self.z0, self.z1, self.f0, self.f1 = z0, z1, f0, f1 or f0
        self.shade = vertical_shade(dark)

    def frame(self, p):
        q = ease_io(p)
        z = self.z0 + (self.z1 - self.z0) * q
        fx = self.f0[0] + (self.f1[0] - self.f0[0]) * q
        fy = self.f0[1] + (self.f1[1] - self.f0[1]) * q
        cw, ch = OW * 1.25 / z, OH * 1.25 / z
        W, H = self.src.size
        cx = min(max(fx * W, cw / 2), W - cw / 2)
        cy = min(max(fy * H, ch / 2), H - ch / 2)
        x0, y0 = max(0.0, cx - cw / 2), max(0.0, cy - ch / 2)
        fr = self.src.resize((OW, OH), Image.BILINEAR, box=(x0, y0, min(W, x0 + cw), min(H, y0 + ch)))
        fr.paste(self.shade[0], (0, 0), self.shade[1])
        return fr


def vertical_shade(extra=0.0):
    """Scurisce in alto (etichetta) e in basso (sottotitoli)."""
    y = np.linspace(0, 1, OH)[:, None]
    top = np.clip((0.24 - y) / 0.24, 0, 1) ** 1.4 * 0.55
    bot = np.clip((y - 0.55) / 0.45, 0, 1) ** 1.2 * 0.72
    a = np.clip(top + bot + extra, 0, 0.92)
    mask = Image.fromarray((np.repeat(a, OW, axis=1) * 255).astype(np.uint8))
    return Image.new("RGB", (OW, OH), (8, 10, 14)), mask


# ------------------------------------------------------------------ effetti animati (neve, fuoco)
# Tutto dipende solo dal tempo t: i fotogrammi si calcolano in parallelo, senza stato.
def soft_dot(r, color, blur=0.0, alpha=1.0):
    s = int(2 * r + 4 * blur + 6)
    m = Image.new("L", (s, s), 0)
    ImageDraw.Draw(m).ellipse([s / 2 - r, s / 2 - r, s / 2 + r, s / 2 + r], fill=int(255 * alpha))
    if blur:
        m = m.filter(ImageFilter.GaussianBlur(blur))
    im = Image.new("RGBA", (s, s), color + (0,))
    im.putalpha(m)
    return im


def fade_mask(spr, a):
    return spr.getchannel("A").point(lambda v: int(v * a)) if a < 0.999 else spr.getchannel("A")


def cloud_texture(w, h, seed, scales=((240, 1.0), (90, 0.55), (34, 0.3))):
    """Rumore frattale morbido 0..1 (nebbia, fumo)."""
    rng = np.random.default_rng(seed)
    acc = np.zeros((h, w), np.float32)
    for k, amp in scales:
        n = rng.random((max(2, h // k + 2), max(2, w // k + 2))).astype(np.float32)
        acc += amp * np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    acc /= sum(a for _, a in scales)
    return np.clip((acc - 0.35) / 0.4, 0, 1)


def streak(r, length, angle, color, blur, alpha):
    """Fiocco o scintilla in movimento: un'ellisse allungata nella direzione del moto."""
    s = int(2 * (r + length) + 4 * blur + 8)
    m = Image.new("L", (s, s), 0)
    ImageDraw.Draw(m).ellipse([s / 2 - r, s / 2 - r - length, s / 2 + r, s / 2 + r + length], fill=int(255 * alpha))
    m = m.rotate(angle, resample=Image.BICUBIC)
    if blur:
        m = m.filter(ImageFilter.GaussianBlur(blur))
    bb = m.getbbox() or (0, 0, 1, 1)
    m = m.crop(bb)
    im = Image.new("RGBA", m.size, color + (0,))
    im.putalpha(m)
    return im


class Snow:
    """Bufera di neve: tre piani di fiocchi spinti dal vento (vicino grandi e sfocati), velo di nevischio che scorre, luce fredda."""
    LAYERS = ((380, (1.6, 2.6), (90, 150), 0.5, 0.75, 0.6, 2.0),
              (190, (3.2, 4.8), (180, 260), 0.9, 0.9, 1.0, 4.0),
              (46, (8.0, 12.0), (380, 520), 3.2, 0.6, 1.6, 7.0))

    def __init__(self, seed=5, wind=150.0, amount=1.0):
        rng = random.Random(seed)
        self.wind, self.p = wind, []
        ang = -math.degrees(math.atan2(wind, 260))              # inclinazione dei fiocchi
        for n, rr, vv, blur, op, depth, ln in self.LAYERS:
            sprites = [streak(r, ln, ang, (250, 252, 255), blur, op) for r in (rr[0], (rr[0] + rr[1]) / 2, rr[1])]
            for _ in range(int(n * amount)):
                self.p.append((rng.uniform(0, OW + 160), rng.uniform(0, OH + 160), rng.uniform(*vv), rng.uniform(6, 22),
                               rng.uniform(0.2, 0.7), rng.uniform(0, 6.283), depth, rng.choice(sprites)))
        tex = cloud_texture(OW * 3, OH, seed + 1)
        self.haze = Image.fromarray((tex * 255).astype(np.uint8))
        self.white = Image.new("RGB", (OW, OH), (226, 232, 240))
        self.cold = Image.new("RGB", (OW, OH), (150, 170, 200))

    def draw(self, fr, t, a=1.0):
        if a <= 0.01:
            return fr
        fr = Image.blend(fr, self.cold, 0.10 * a)
        x0 = int(self.wind * 0.8 * t) % (OW * 2)
        hz = self.haze.crop((x0, 0, x0 + OW, OH)).point(lambda v: int(v * 0.22 * a))
        fr.paste(self.white, (0, 0), hz)
        for px, py, v, amp, f, ph, depth, spr in self.p:
            x = (px + self.wind * depth * (t + 0.5 * math.sin(0.8 * t)) + amp * math.sin(6.283 * f * t + ph)) % (OW + 160) - 80
            y = (py + v * t) % (OH + 160) - 80
            fr.paste(spr, (int(x - spr.width / 2), int(y - spr.height / 2)), fade_mask(spr, a))
        return fr


class Embers:
    """Città in fiamme: luce del fuoco dal basso che tremola, fumo che sale in alto, scintille."""

    def __init__(self, seed=9, amount=1.0):
        rng = random.Random(seed)
        y = np.linspace(0, 1, OH)[:, None]
        g = np.clip((y - 0.25) / 0.75, 0, 1) ** 1.3
        self.glow = np.repeat(g, OW, axis=1)[..., None] * np.array([255, 96, 24], np.float32)
        self.levels = {}
        tex = cloud_texture(OW, OH * 3, seed + 2, ((300, 1.0), (110, 0.6), (40, 0.25)))
        top = np.clip((0.62 - y) / 0.62, 0, 1) ** 0.8                 # il fumo sta in alto
        self.smoke = Image.fromarray((tex * 255).astype(np.uint8))
        self.smoke_fade = Image.fromarray((np.repeat(top, OW, axis=1) * 255).astype(np.uint8))
        self.smoke_col = Image.new("RGB", (OW, OH), (34, 26, 22))
        cols = ((255, 236, 170), (255, 176, 70), (236, 90, 30))
        self.spr = [[streak(r, r * 2.2, 0, c, 0.8, 1.0) for c in cols] for r in (1.8, 2.6, 3.8)]
        self.halo = [soft_dot(r * 3.4, (255, 130, 40), r * 1.8, 0.45) for r in (1.8, 2.6, 3.8)]
        self.p = []
        for _ in range(int(110 * amount)):
            self.p.append((rng.uniform(-40, OW + 40), rng.uniform(OH * 0.55, OH + 80), rng.uniform(140, 340), rng.uniform(1.2, 3.0),
                           rng.uniform(0, 10), rng.uniform(10, 50), rng.uniform(0.5, 1.6), rng.randrange(3)))

    def flicker(self, t):
        return 0.80 + 0.10 * math.sin(11.3 * t) + 0.06 * math.sin(17.9 * t + 1.3) + 0.04 * math.sin(4.7 * t + 0.4)

    def draw(self, fr, t, a=1.0):
        if a <= 0.01:
            return fr
        from PIL import ImageChops
        y0 = int(70 * t) % (OH * 2)
        sm = ImageChops.multiply(self.smoke.crop((0, OH * 2 - y0, OW, OH * 3 - y0)), self.smoke_fade).point(lambda v: int(v * 0.55 * a))
        fr.paste(self.smoke_col, (0, 0), sm)
        k = round(a * self.flicker(t) * 24)
        if k not in self.levels:
            self.levels[k] = Image.fromarray(np.clip(self.glow * (k / 24) * 0.66, 0, 255).astype(np.uint8))
        fr = ImageChops.screen(fr, self.levels[k])
        for x0, y0p, v, life, ph, wob, f, si in self.p:
            age = ((t + ph) % life) / life
            yy = y0p - v * age * life
            xx = x0 + wob * math.sin(6.283 * f * t + ph) + 50 * age
            al = a * math.sin(math.pi * age) ** 0.7
            h = self.halo[si]
            fr.paste(h, (int(xx - h.width / 2), int(yy - h.height / 2)), fade_mask(h, al))
            sp = self.spr[si][min(2, int(age * 3))]
            fr.paste(sp, (int(xx - sp.width / 2), int(yy - sp.height / 2)), fade_mask(sp, al))
        return fr


class Twinkle:
    """Luci che brillano: stelle di un mosaico, lampioncini, scintille d'oro. Croce di luce che pulsa."""

    def __init__(self, seed=3, n=60, box=(0.0, 0.0, 1.0, 1.0), color=(255, 236, 190), size=1.0):
        rng = random.Random(seed)
        self.spr = []
        for r in (2.2, 3.2, 4.6):
            r *= size
            s = int(r * 12)
            m = Image.new("L", (s, s), 0)
            d = ImageDraw.Draw(m)
            c = s / 2
            d.ellipse([c - r, c - r, c + r, c + r], fill=255)
            d.line([(c - r * 5, c), (c + r * 5, c)], fill=150, width=max(1, int(r / 2)))
            d.line([(c, c - r * 5), (c, c + r * 5)], fill=150, width=max(1, int(r / 2)))
            m = m.filter(ImageFilter.GaussianBlur(r * 0.45))
            im = Image.new("RGBA", (s, s), color + (0,))
            im.putalpha(m)
            halo = soft_dot(r * 3.0, color, r * 1.6, 0.35)
            self.spr.append((im, halo))
        x0, y0, x1, y1 = box
        self.p = [(rng.uniform(x0, x1) * OW, rng.uniform(y0, y1) * OH, rng.uniform(0.25, 0.9), rng.uniform(0, 6.283), rng.randrange(3))
                  for _ in range(n)]

    def draw(self, fr, t, a=1.0):
        if a <= 0.01:
            return fr
        for x, y, f, ph, si in self.p:
            k = a * max(0.0, math.sin(6.283 * f * t + ph)) ** 3
            if k < 0.03:
                continue
            im, halo = self.spr[si]
            fr.paste(halo, (int(x - halo.width / 2), int(y - halo.height / 2)), fade_mask(halo, k))
            fr.paste(im, (int(x - im.width / 2), int(y - im.height / 2)), fade_mask(im, k))
        return fr


class Dust:
    """Pulviscolo dorato che fluttua in un fascio di luce (chiese, interni)."""

    def __init__(self, seed=4, n=70, beam=True):
        rng = random.Random(seed)
        self.spr = [soft_dot(r, (255, 238, 200), r * 0.6, 0.8) for r in (1.6, 2.4, 3.4)]
        self.p = [(rng.uniform(0, OW), rng.uniform(0, OH), rng.uniform(8, 30), rng.uniform(6, 24), rng.uniform(0.05, 0.18),
                   rng.uniform(0.04, 0.15), rng.uniform(0, 6.283), rng.randrange(3), rng.uniform(0.3, 1.0)) for _ in range(n)]
        self.beam = None
        if beam:
            yy, xx = np.mgrid[0:OH, 0:OW].astype(np.float32)
            d = (xx * 0.55 - yy * 0.83 + 420) / 260.0          # fascio diagonale dall'alto a sinistra
            g = np.exp(-d ** 2) * np.clip(1.2 - yy / OH, 0, 1)
            self.beam = Image.fromarray((np.clip(g, 0, 1) * 255 * 0.22).astype(np.uint8))
            self.warm = Image.new("RGB", (OW, OH), (255, 228, 170))

    def draw(self, fr, t, a=1.0):
        if a <= 0.01:
            return fr
        if self.beam is not None:
            k = a * (0.85 + 0.15 * math.sin(0.7 * t))
            fr.paste(self.warm, (0, 0), self.beam.point(lambda v: int(v * k)))
        for x0, y0, ax, ay, fx, fy, ph, si, al in self.p:
            x = x0 + ax * math.sin(6.283 * fx * t + ph) + 6 * t
            y = y0 + ay * math.sin(6.283 * fy * t + ph * 1.3) - 9 * t
            sp = self.spr[si]
            fr.paste(sp, (int(x % OW), int(y % OH)), fade_mask(sp, a * al * (0.6 + 0.4 * math.sin(2.1 * t + ph))))
        return fr


def make_fx(spec, reel):
    if not spec:
        return None, 0.0
    kind = spec["kind"]
    if kind == "snow":
        fx = Snow(spec.get("seed", 5), spec.get("wind", 150.0), spec.get("amount", 1.0))
    elif kind == "fire":
        fx = Embers(spec.get("seed", 9), spec.get("amount", 1.0))
    elif kind == "twinkle":
        fx = Twinkle(spec.get("seed", 3), spec.get("n", 60), tuple(spec.get("box", (0, 0, 1, 1))), tuple(spec.get("color", (255, 236, 190))), spec.get("size", 1.0))
    elif kind == "dust":
        fx = Dust(spec.get("seed", 4), spec.get("n", 70), spec.get("beam", True))
    else:
        raise SystemExit(f"effetto sconosciuto: {kind}")
    t_fx = reel.tl.at(spec["cue"]) if spec.get("cue") else None
    return fx, t_fx


def framed(path, maxw, maxh, border=18, crop=None):
    img = load(path)
    if crop:
        W, H = img.size
        img = img.crop((int(crop[0] * W), int(crop[1] * H), int(crop[2] * W), int(crop[3] * H)))
    k = min((maxw - 2 * border) / img.width, (maxh - 2 * border) / img.height)
    img = img.resize((int(img.width * k), int(img.height * k)), Image.LANCZOS)
    w, h = img.width + 2 * border, img.height + 2 * border
    pad = 60
    lay = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", lay.size, 0)
    ImageDraw.Draw(sh).rectangle([pad, pad + 16, pad + w, pad + h + 16], fill=140)
    shadow = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    shadow.putalpha(sh.filter(ImageFilter.GaussianBlur(22)))
    lay.alpha_composite(shadow)
    card = Image.new("RGBA", (w, h), FRAME + (255,))
    card.paste(img, (border, border))
    lay.alpha_composite(card, (pad, pad))
    return lay, pad, w, h


def disc(path, cx, cy, r, diam=760, ring=7):
    img = load(path)
    W, H = img.size
    R = r * min(W, H)
    img = img.crop((int(cx * W - R), int(cy * H - R), int(cx * W + R), int(cy * H + R))).resize((diam, diam), Image.LANCZOS)
    pad = 60
    lay = Image.new("RGBA", (diam + 2 * pad, diam + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", lay.size, 0)
    ImageDraw.Draw(sh).ellipse([pad, pad + 16, pad + diam, pad + diam + 16], fill=150)
    s = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    s.putalpha(sh.filter(ImageFilter.GaussianBlur(22)))
    lay.alpha_composite(s)
    m = Image.new("L", (diam, diam), 0)
    ImageDraw.Draw(m).ellipse([0, 0, diam - 1, diam - 1], fill=255)
    c = Image.new("RGBA", (diam, diam), (0, 0, 0, 0))
    c.paste(img, (0, 0), m)
    lay.alpha_composite(c, (pad, pad))
    ImageDraw.Draw(lay).ellipse([pad, pad, pad + diam - 1, pad + diam - 1], outline=GOLD + (255,), width=ring)
    return lay, pad, diam


def scaled(layer, s, angle=0.0):
    if abs(s - 1) < 1e-3 and abs(angle) < 1e-3:
        return layer
    w, h = layer.size
    out = layer.resize((max(1, int(w * s)), max(1, int(h * s))), Image.BILINEAR)
    if abs(angle) > 1e-3:
        out = out.rotate(angle, resample=Image.BICUBIC, expand=False)
    return out


# ------------------------------------------------------------------ elementi grafici
class Label:
    def __init__(self, account):
        self.square = Image.new("RGBA", (24, 24), (0, 0, 0, 0))
        ImageDraw.Draw(self.square).rounded_rectangle([0, 0, 22, 21], 5, fill=GOLD + (255,))
        self.parts = [Placed("CHI ERA?", "inter_b", 28, CREAM + (255,), 262, left=103, track=5, shadow=True),
                      Placed("·", "inter_b", 28, CREAM + (190,), 270, left=285),
                      Placed(f"{account} da vicino", "inter_sb", 28, CREAM + (190,), 261, left=317, track=3, shadow=True)]

    def draw(self, frame, alpha=1.0):
        paste(frame, self.square, (66, 262), alpha)
        for p in self.parts:
            p.draw(frame, alpha)


def plaque_image(kind, name_lines, mun, name_size):
    """La targa stradale romana, larga 920 px. Restituisce RGBA con ombra e l'offset del bordo esterno."""
    W = 920
    lines = [("S·P·Q·R", 40, 20), (kind, round(name_size * 0.6), 8)] + [(n, name_size, 4) for n in name_lines] + [(mun, 36, 5.5)]
    caps = [ink_size(t, "crimson_sb", s, tr)[1] for t, s, tr in lines]
    gaps = [57, 52] + [round(name_size * 0.22)] * (len(name_lines) - 1) + [37]
    H = 77 + sum(caps) + sum(gaps) + 87
    pad = 60
    lay = Image.new("RGBA", (W + 2 * pad, H + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", lay.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 14, pad + W, pad + H + 14], 16, fill=130)
    s = Image.new("RGBA", lay.size, (0, 0, 0, 0))
    s.putalpha(sh.filter(ImageFilter.GaussianBlur(18)))
    lay.alpha_composite(s)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, W - 1, H - 1], 16, fill=255)
    mb = marble(W, H).convert("RGBA")
    mb.putalpha(m)
    lay.alpha_composite(mb, (pad, pad))
    ImageDraw.Draw(lay).rounded_rectangle([pad + 26, pad + 26, pad + W - 27, pad + H - 27], 6, outline=PLAQUE_LINE + (255,), width=3)
    y = pad + 77
    for (t, size, tr), cap, gap in zip(lines, caps, gaps + [0]):
        hl, ox, oy = sprite(t, "crimson_sb", size, (255, 255, 255, 150), tr)
        tx, ox2, oy2 = sprite(t, "crimson_sb", size, PLAQUE_TXT + (255,), tr)
        inkw = ink_size(t, "crimson_sb", size, tr)[0]
        x = pad + W / 2 - inkw / 2
        lay.alpha_composite(hl, (int(x - ox), int(y + 2 - oy)))
        lay.alpha_composite(tx, (int(x - ox2), int(y - oy2)))
        y += cap + gap
    return lay, pad, W, H


def plaque_for(street, mun):
    name = street["name"].upper()
    size = fit_size(name, "crimson_sb", 106, 765, 4)
    if size >= 70:
        return plaque_image(street["kind"].upper(), [name], f"MUNICIPIO {mun}", size)
    words = name.split()
    best = None
    for i in range(1, len(words)):
        a, b = " ".join(words[:i]), " ".join(words[i:])
        s = min(fit_size(a, "crimson_sb", 92, 765, 4), fit_size(b, "crimson_sb", 92, 765, 4))
        if best is None or s > best[0]:
            best = (s, [a, b])
    return plaque_image(street["kind"].upper(), best[1], f"MUNICIPIO {mun}", best[0])


class NameCard:
    def __init__(self, title, sub, accent):
        tsz = fit_size(title.upper(), "bebas", 104, 830)      # i nomi lunghi si rimpiccioliscono invece di uscire dal fotogramma
        ssz = fit_size(sub, "inter_sb", 36, 830)
        nw = ink_size(title.upper(), "bebas", tsz)[0]
        sw = ink_size(sub, "inter_sb", ssz)[0]
        w = int(max(nw, sw) + 42 + 54)
        h = 196
        pad = 50
        self.lay = Image.new("RGBA", (w + 18 + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
        sh = Image.new("L", self.lay.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 12, pad + w + 18, pad + h + 12], 16, fill=120)
        s = Image.new("RGBA", self.lay.size, (0, 0, 0, 0))
        s.putalpha(sh.filter(ImageFilter.GaussianBlur(16)))
        self.lay.alpha_composite(s)
        d = ImageDraw.Draw(self.lay)
        d.rounded_rectangle([pad, pad, pad + 40, pad + h], 12, fill=accent + (255,))
        d.rounded_rectangle([pad + 18, pad, pad + 18 + w, pad + h], 16, fill=CARD + (255,))
        t, ox, oy = sprite(title.upper(), "bebas", tsz, INK + (255,))
        self.lay.alpha_composite(t, (int(pad + 18 + 42 - ox), int(pad + 36 - oy)))
        u, ox, oy = sprite(sub, "inter_sb", ssz, GREY_SUB + (255,))
        self.lay.alpha_composite(u, (int(pad + 18 + 46 - ox), int(pad + 137 - oy)))
        self.xy = (59 - pad, 1060 - pad)

    def draw(self, frame, a):
        paste(frame, self.lay, (self.xy[0] - 30 * (1 - ease_out(a)), self.xy[1]), smooth(a))


class Chip:
    def __init__(self, text, accent, y_top=1135):
        size = fit_size(text, "inter_sb", 34, 900)
        tw = ink_size(text, "inter_sb", size)[0]
        w, h = int(tw + 2 * 30 + 8), 61
        pad = 40
        self.lay = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
        sh = Image.new("L", self.lay.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 8, pad + w, pad + h + 8], h // 2, fill=110)
        s = Image.new("RGBA", self.lay.size, (0, 0, 0, 0))
        s.putalpha(sh.filter(ImageFilter.GaussianBlur(12)))
        self.lay.alpha_composite(s)
        d = ImageDraw.Draw(self.lay)
        d.rounded_rectangle([pad, pad, pad + w, pad + h], h // 2, fill=accent + (255,))
        d.rounded_rectangle([pad + 8, pad, pad + w, pad + h], h // 2, fill=CHIP + (255,))
        d.rectangle([pad + 8, pad, pad + h // 2 + 8, pad + h], fill=CHIP + (255,))
        t, ox, oy = sprite(text, "inter_sb", size, CHIP_TXT + (255,))
        th = ink_size(text, "inter_sb", size)[1]
        self.lay.alpha_composite(t, (int(pad + 8 + 30 - ox), int(pad + (h - th) / 2 - oy - 1)))
        self.xy = (OW / 2 - (w + 2 * pad) / 2, y_top - pad)

    def draw(self, frame, a):
        paste(frame, self.lay, (self.xy[0], self.xy[1] + 16 * (1 - ease_out(a))), smooth(a))


# ------------------------------------------------------------------ sottotitoli
def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


FUNC = set("""il lo la i gli le l un uno una di a da in con su per tra fra e ed o od che del dello della dei degli delle al allo alla ai agli alle
dal dallo dalla dai dagli dalle nel nello nella nei negli nelle sul sullo sulla sui sugli sulle ma se non come è suo sua suoi sue
questo questa questi queste quel quella quei quelle più molto si ci ne mi ti vi lui lei cui dove quando anche poi già ancora tutto tutta""".split())
END_S = re.compile(r"[.?!:][»”\"]?$")
END_C = re.compile(r"[,;][»”\"]?$")


def _line_cost(ws, i, j, n, f, maxw):
    txt = " ".join(x["text"] for x in ws[i:j])
    w = f.getlength(txt)
    if w > maxw and j - i > 1:
        return None
    c = 300 + ((maxw - w) / 40) ** 2
    last = ws[j - 1]["text"]
    if j < n:
        if END_C.search(last):
            c -= 260
        elif norm(last) in FUNC or last.endswith("'"):
            c += 900
        if j - i == 1 and len(txt) < 8:
            c += 500
    return c


def _break_lines(ws, f, maxw):
    """Divide una frase in righe con la programmazione dinamica: righe piene, a capo dopo le virgole, mai dopo un articolo."""
    n = len(ws)
    best = [0.0] + [None] * n
    prev = [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(j - 1, -1, -1):
            if best[i] is None:
                continue
            c = _line_cost(ws, i, j, n, f, maxw)
            if c is None:
                break
            tot = best[i] + c
            if best[j] is None or tot < best[j]:
                best[j], prev[j] = tot, i
    lines, j = [], n
    while j > 0:
        lines.append(ws[prev[j]:j])
        j = prev[j]
    return lines[::-1]


def build_pages(words, maxc=36, maxw=930):
    """Pagine di 1-2 righe che non scavalcano la fine di una frase; righe larghe al massimo maxw px."""
    f = font("inter_sb", 50)
    sents, cur = [], []
    for w in words:
        cur.append(w)
        if END_S.search(w["text"]):
            sents.append(cur)
            cur = []
    if cur:
        sents.append(cur)
    pages = []
    for snt in sents:
        lines = _break_lines(snt, f, maxw)
        k = 0
        while k < len(lines):
            rest = len(lines) - k
            if rest == 3:
                # 2+1 oppure 1+2: si stacca dove c'è una virgola
                take = 1 if END_C.search(lines[k][-1]["text"]) and not END_C.search(lines[k + 1][-1]["text"]) else 2
            else:
                take = min(2, rest)
            pages.append(lines[k:k + take])
            k += take
    # due pagine di una riga brevi e vicine diventano una pagina di due righe
    out = []
    for pg in pages:
        if out and len(out[-1]) == 1 and len(pg) == 1 and pg[0][-1]["end"] - out[-1][0][0]["start"] < 3.2:
            out[-1] = out[-1] + pg
        else:
            out.append(pg)
    return out


class Subtitles:
    Y0 = 1352
    PITCH = 70

    def __init__(self, words, pages_from, pages_to, hide=()):
        self.f = font("inter_sb", 50)
        ws = [w for w in words if pages_from <= w["start"] < pages_to]
        self.pages = []
        for pg in build_pages(ws):
            t0 = pg[0][0]["start"] - 0.12
            t1 = pg[-1][-1]["end"] + 0.10
            self.pages.append([t0, t1, pg])
        for i in range(len(self.pages) - 1):
            self.pages[i][1] = min(max(self.pages[i][1], self.pages[i + 1][0] - 0.02), self.pages[i + 1][0])
        self.hide = hide

    def draw(self, frame, t, alpha=1.0):
        if any(a <= t < b for a, b in self.hide):
            return
        for t0, t1, pg in self.pages:
            if t0 <= t < t1:
                a_in = smooth((t - t0) / 0.12) * alpha
                lay = Image.new("RGBA", (OW, 260), (0, 0, 0, 0))
                d = ImageDraw.Draw(lay)
                base = 50
                for li, ln in enumerate(pg):
                    txt = " ".join(w["text"] for w in ln)
                    tw = self.f.getlength(txt)
                    x = OW / 2 - tw / 2
                    yy = base + li * self.PITCH
                    d.rounded_rectangle([x - 22, yy - 50, x + tw + 22, yy + 18], 16, fill=SUBBOX + (int(176 * a_in),))
                    for w in ln:
                        cur = w["start"] <= t < w["end"] + 0.05
                        col = GOLD if cur else CREAM
                        al = 255 if t >= w["start"] else 120
                        d.text((x, yy), w["text"], font=self.f, fill=col + (int(al * a_in),), anchor="ls")
                        x += self.f.getlength(w["text"] + " ")
                paste(frame, lay, (0, self.Y0 - base))
                return


# ------------------------------------------------------------------ tempi
class Timeline:
    def __init__(self, words):
        self.words = words

    def idx(self, text, nth=1):
        k = 0
        for i, w in enumerate(self.words):
            if norm(w["text"]) == norm(text):
                k += 1
                if k == nth:
                    return i
        raise KeyError(f"parola non trovata: {text} #{nth}")

    def at(self, cue, lead=0.08):
        text, nth = (cue, 1) if isinstance(cue, str) else cue
        return self.words[self.idx(text, nth)]["start"] - lead

    def end_of(self, cue):
        text, nth = (cue, 1) if isinstance(cue, str) else cue
        return self.words[self.idx(text, nth)]["end"]


# ------------------------------------------------------------------ scene
class Scene:
    credit = ""

    def __init__(self, spec, reel):
        self.spec, self.reel = spec, reel
        self.t0 = reel.tl.at(spec["cue"]) if "cue" in spec else 0.0
        self.t1 = None
        self.credit = spec.get("credit", "")
        acc = reel.accent
        self.namecard = NameCard(spec["namecard"]["title"], spec["namecard"]["sub"], acc) if spec.get("namecard") else None
        self.t_name = reel.tl.at(spec["namecard"]["cue"]) if spec.get("namecard") else None
        self.chip = None
        self.fx, self.t_fx = make_fx(spec.get("fx"), reel)

    def apply_fx(self, fr, t):
        if self.fx is None:
            return fr
        a = 1.0 if self.t_fx is None else smooth((t - self.t_fx) / 0.8)
        out = self.fx.draw(fr, t, a)
        return fr if out is None else out

    def make_chip(self, y=1135):
        spec, reel = self.spec, self.reel
        if spec.get("chip"):
            self.chip = Chip(spec["chip"]["text"], reel.accent, spec["chip"].get("y", y))
            self.t_chip = reel.tl.at(spec["chip"]["cue"]) if spec["chip"].get("cue") else self.t0 + 0.5

    def overlays(self, fr, t):
        if self.namecard is not None and t >= self.t_name:
            self.namecard.draw(fr, (t - self.t_name) / 0.35)
        if self.chip is not None and t >= self.t_chip:
            self.chip.draw(fr, (t - self.t_chip) / 0.35)

    def progress(self, t):
        return clamp01((t - (self.t0 - XF)) / max(0.5, (self.t1 - self.t0 + XF)))


class PhotoScene(Scene):
    def __init__(self, spec, reel):
        super().__init__(spec, reel)
        self.kb = KenBurns(spec["file"], *spec.get("zoom", (1.0, 1.09)), tuple(spec.get("from", (0.5, 0.5))),
                           tuple(spec.get("to", spec.get("from", (0.5, 0.5)))), spec.get("dark", 0.0))
        self.quote = None
        if spec.get("quote"):
            q = spec["quote"]
            self.quote = [Placed(line, "serif_i", q.get("size", 112), CREAM + (255,), q.get("top", 597) + i * q.get("pitch", 118), cx=OW / 2, shadow=True)
                          for i, line in enumerate(q["lines"])]
            self.t_quote = reel.tl.at(q["cue"])
        self.make_chip(1135)

    def render(self, t):
        fr = self.apply_fx(self.kb.frame(self.progress(t)), t)
        if self.quote and t >= self.t_quote:
            a = smooth((t - self.t_quote) / 0.4)
            for i, p in enumerate(self.quote):
                p.draw(fr, a, dy=20 * (1 - a))
        self.overlays(fr, t)
        return fr


class PrintScene(Scene):
    def __init__(self, spec, reel):
        super().__init__(spec, reel)
        self.ground = reel.ground
        self.lay, self.pad, self.w, self.h = framed(spec["file"], spec.get("maxw", 790), spec.get("maxh", 800), crop=spec.get("crop"))
        self.top = spec.get("top", 356)
        self.z = spec.get("zoom", (1.0, 1.04))
        self.make_chip(min(1135, self.top + self.h - 24))

    def render(self, t):
        fr = self.ground.copy()
        q = ease_io(self.progress(t))
        s = self.z[0] + (self.z[1] - self.z[0]) * q
        lay = scaled(self.lay, s)
        cx, cy = OW / 2, self.top + self.h / 2
        paste(fr, lay, (cx - lay.width / 2, cy - lay.height / 2))
        fr = self.apply_fx(fr, t)
        self.overlays(fr, t)
        return fr


class CoinScene(Scene):
    def __init__(self, spec, reel):
        super().__init__(spec, reel)
        self.ground = reel.ground
        c = spec["circle"]
        self.lay, self.pad, self.d = disc(spec["file"], c[0], c[1], c[2], spec.get("diam", 760))
        self.cy = spec.get("cy", 720)
        self.make_chip(min(1135, self.cy + self.d // 2 - 10))

    def render(self, t):
        fr = self.ground.copy()
        q = ease_io(self.progress(t))
        lay = scaled(self.lay, 1.0 + 0.04 * q, -6 * q)
        paste(fr, lay, (OW / 2 - lay.width / 2, self.cy - lay.height / 2))
        self.overlays(fr, t)
        return fr


class DateScene(Scene):
    """Cartello tipografico con un anno grande, quando manca un'immagine."""

    def __init__(self, spec, reel):
        super().__init__(spec, reel)
        self.ground = reel.ground
        size = fit_size(spec["big"], "bebas", spec.get("size", 300), 960)
        self.big = Placed(spec["big"], "bebas", size, CREAM + (255,), spec.get("top", 560), cx=OW / 2, shadow=True)
        bh = ink_size(spec["big"], "bebas", size)[1]
        self.small = [Placed(line, "inter_sb", 44, CREAM + (255,), spec.get("top", 560) + bh + 50 + i * 60, cx=OW / 2, shadow=True)
                      for i, line in enumerate(spec.get("small", []))]
        self.make_chip(1135)

    def render(self, t):
        fr = self.ground.copy()
        a = smooth((t - self.t0 + 0.1) / 0.4)
        self.big.draw(fr, a, dy=30 * (1 - ease_out(a)))
        for p in self.small:
            p.draw(fr, smooth((t - self.t0 - 0.15) / 0.4))
        self.overlays(fr, t)
        return fr


class VoiceScene(Scene):
    """«La sua voce»: ritratto, titolo e onda sonora che si colora mentre suona la registrazione d'epoca."""

    def __init__(self, spec, reel):
        super().__init__(spec, reel)
        self.ground = reel.ground
        self.lay, self.pad, self.w, self.h = framed(spec["file"], 524, 640, crop=spec.get("crop"))
        self.title = Placed("LA SUA VOCE", "bebas", 130, CREAM + (255,), 1035, cx=OW / 2, shadow=True)
        self.sub = Placed(spec["sub"], "inter_sb", fit_size(spec["sub"], "inter_sb", 40, 960), CREAM + (255,), 1150, cx=OW / 2)
        self.t_rec = reel.tl.end_of(reel.m["recording"]["after"]) + 0.35
        self.rec_dur = reel.rec_dur
        env = reel.rec_env
        n = 48
        self.bars = [max(0.12, float(v)) for v in np.interp(np.linspace(0, len(env) - 1, n), np.arange(len(env)), env)]

    def render(self, t):
        fr = self.ground.copy()
        paste(fr, self.lay, (OW / 2 - self.lay.width / 2, 372 - self.pad))
        self.title.draw(fr)
        self.sub.draw(fr)
        a = smooth((t - self.t_rec + 0.3) / 0.3)
        if a > 0:
            p = clamp01((t - self.t_rec) / self.rec_dur)
            lay = Image.new("RGBA", (OW, 160), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            n = len(self.bars)
            x0, x1 = 103, 970
            step = (x1 - x0) / n
            for i, v in enumerate(self.bars):
                x = x0 + i * step
                h = 14 + v * 110
                col = GOLD if (i + 0.5) / n <= p else CREAM
                d.rounded_rectangle([x, 80 - h / 2, x + step * 0.55, 80 + h / 2], 5, fill=col + (int(255 * a),))
            paste(fr, lay, (0, 1265 - 80))
        return fr


class MapScene(Scene):
    """Mappa schematica dal centro di Roma al mare (puntata di Ostia)."""

    def __init__(self, spec, reel):
        super().__init__(spec, reel)
        self.reel = reel
        self.bg = reel.ground.copy()
        lon0, lon1, lat0, lat1 = spec["bbox"]
        k = math.cos(math.radians((lat0 + lat1) / 2))
        x0, y0, x1, y1 = spec.get("box", (30, 380, 1050, 1270))
        sx = (x1 - x0) / ((lon1 - lon0) * k)
        sy = (y1 - y0) / (lat1 - lat0)
        s = min(sx, sy)
        cxm, cym = (x0 + x1) / 2, (y0 + y1) / 2
        clon, clat = (lon0 + lon1) / 2, (lat0 + lat1) / 2
        self.P = lambda lon, lat: (cxm + (lon - clon) * k * s, cym - (lat - clat) * s)
        d = ImageDraw.Draw(self.bg, "RGBA")
        sea = [self.P(*p) for p in spec["sea"]]
        d.polygon(sea, fill=hex2rgb(spec.get("sea_color", "#125072")) + (255,))
        d.line([self.P(*p) for p in spec["coast"]], fill=CREAM + (110,), width=4, joint="curve")
        lab = spec.get("sea_label")
        if lab:
            put_text(self.bg, lab["text"], "serif_i", 44, lab["top"], CREAM + (140,), left=lab["left"])
        self.river = [self.P(*p) for p in spec["river"]]
        self.river_label = spec.get("river_label")
        self.places = []
        for pl in spec["places"]:
            x, y = self.P(pl["lon"], pl["lat"])
            item = {"xy": (x, y), "t": reel.tl.at(pl["cue"]) if pl.get("cue") else self.t0 + 0.2, "big": pl.get("big", False)}
            side = pl.get("side", "right")
            if side == "below":
                kw, ny, sy = {"cx": x}, y + 28, y + 80
            else:
                nx = x + 28 if side == "right" else x - 28
                kw, ny, sy = ({"left": nx} if side == "right" else {"right": nx}), y - 34, y + 16
            item["name"] = Placed(pl["name"], "inter_b", 42, CREAM + (255,), ny, shadow=True, **kw)
            if pl.get("sub"):
                item["sub"] = Placed(pl["sub"], "inter_m", 30, CREAM + (220,), sy, shadow=True, **kw)
            self.places.append(item)
        self.routes = []
        for r in spec.get("routes", []):
            pts = [self.P(*p) for p in r["points"]]
            self.routes.append({"pts": pts, "t": reel.tl.at(r["cue"]), "label": Placed(r["label"], "inter_sb", 32, GOLD + (255,), r["label_top"], left=r["label_left"], shadow=True)})
        self.make_chip(1135)

    @staticmethod
    def partial(pts, frac):
        L = [math.dist(a, b) for a, b in zip(pts, pts[1:])]
        tot = sum(L) * frac
        out = [pts[0]]
        for (a, b), l in zip(zip(pts, pts[1:]), L):
            if tot >= l:
                out.append(b)
                tot -= l
            else:
                f = tot / l if l else 0
                out.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f))
                break
        return out

    def dashed(self, d, pts, col, width, on=20, off=14):
        acc, draw = 0.0, True
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            seg = math.dist((x0, y0), (x1, y1))
            pos = 0.0
            while pos < seg:
                left = (on if draw else off) - acc
                step = min(left, seg - pos)
                if draw:
                    u0, u1 = pos / seg, (pos + step) / seg
                    d.line([(x0 + (x1 - x0) * u0, y0 + (y1 - y0) * u0), (x0 + (x1 - x0) * u1, y0 + (y1 - y0) * u1)], fill=col, width=width)
                pos += step
                acc += step
                if acc >= (on if draw else off) - 1e-6:
                    acc, draw = 0.0, not draw

    def render(self, t):
        fr = self.bg.copy()
        d = ImageDraw.Draw(fr, "RGBA")
        lt = t - self.t0
        rp = self.partial(self.river, ease_io(lt / 1.2))
        if len(rp) > 1:
            d.line(rp, fill=(195, 228, 248, 70), width=26, joint="curve")
            d.line(rp, fill=(195, 228, 248, 255), width=11, joint="curve")
        if self.river_label and lt > 1.0:
            put_text(fr, self.river_label["text"], "serif_i", 56, self.river_label["top"], (195, 228, 248, int(255 * smooth((lt - 1.0) / 0.4))), left=self.river_label["left"])
        for r in self.routes:
            if t >= r["t"]:
                p = self.partial(r["pts"], ease_io((t - r["t"]) / 1.4))
                self.dashed(d, p, GOLD + (255,), 6)
                r["label"].draw(fr, smooth((t - r["t"] - 0.6) / 0.4))
        for pl in self.places:
            if t >= pl["t"]:
                k = (t - pl["t"]) / 0.3
                r = (17 if pl["big"] else 13) * ease_out_back(k)
                x, y = pl["xy"]
                d.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill=INK + (255,))
                d.ellipse([x - r, y - r, x + r, y + r], fill=GOLD + (255,))
                a = smooth((t - pl["t"] - 0.1) / 0.35)
                pl["name"].draw(fr, a)
                if "sub" in pl:
                    pl["sub"].draw(fr, smooth((t - pl["t"] - 0.25) / 0.35))
        self.overlays(fr, t)
        return fr


class PlaqueScene(Scene):
    """Formato 3: la targa sopra la mappa della via vera (OpenStreetMap), con la zona scritta sotto."""

    def __init__(self, spec, reel):
        super().__init__(spec, reel)
        self.kb = KenBurns(spec["file"], *spec.get("zoom", (1.12, 1.17)), tuple(spec.get("from", (0.5, 0.5))),
                           tuple(spec.get("to", spec.get("from", (0.5, 0.5)))), spec.get("dark", 0.0))
        self.plaque, self.pad, self.pw, self.ph = reel.plaque
        self.top = spec.get("top", 318)
        self.zone = Chip(spec["zone"], reel.accent, self.top + self.ph + 26)
        self.make_chip(1135)

    def render(self, t):
        fr = self.kb.frame(self.progress(t))
        a = smooth((t - self.t0 + 0.25) / 0.45)
        paste(fr, self.plaque, (80 - self.pad, self.top - self.pad + 26 * (1 - ease_out(a))), a)
        self.zone.draw(fr, (t - self.t0 - 0.15) / 0.35)
        self.overlays(fr, t)
        return fr


class Hook:
    """Formato 3: nei primi due secondi l'immagine più forte, il nome della zona e la frase d'aggancio (anche copertina)."""

    def __init__(self, reel):
        m = reel.m
        h = m["hook3"]
        self.kb = KenBurns(h["file"], *h.get("zoom", (1.0, 1.07)), tuple(h.get("from", (0.5, 0.5))), tuple(h.get("to", h.get("from", (0.5, 0.5)))), h.get("dark", 0.25))
        self.credit = h.get("credit", "")
        zone = h["zone"].upper()
        zs = fit_size(zone, "bebas", h.get("zone_size", 150), 960)
        self.zone = Placed(zone, "bebas", zs, CREAM + (255,), h.get("zone_top", 372), cx=OW / 2, shadow=True)
        zh = ink_size(zone, "bebas", zs)[1]
        self.rule_y = h.get("zone_top", 372) + zh + 30
        self.rule = Image.new("RGBA", (150, 7), GOLD + (255,))
        lines = h["text"]
        size = min(fit_size(l, "serif_i", h.get("size", 116), 980) for l in lines)
        top = self.rule_y + 58
        self.lines = [Placed(l, "serif_i", size, CREAM + (255,), top + i * int(size * 1.06), cx=OW / 2, shadow=True) for i, l in enumerate(lines)]
        self.t1 = None

    def render(self, t):
        fr = self.kb.frame(clamp01(t / max(1.0, self.t1)))
        self.zone.draw(fr)
        paste(fr, self.rule, (OW / 2 - 75, self.rule_y))
        for p in self.lines:
            p.draw(fr)
        return fr


class Closing3:
    """Formato 3: chiusura sul luogo (foto vera o mappa), targa piccola in alto e la domanda finale scritta in grande."""

    def __init__(self, reel):
        c = reel.m["closing"]
        self.t0 = reel.tl.at(c["cue"])
        self.t1 = None
        self.credit = c.get("credit", "")
        self.kb = KenBurns(c["file"], *c.get("zoom", (1.10, 1.0)), tuple(c.get("from", (0.5, 0.5))), tuple(c.get("to", c.get("from", (0.5, 0.5)))), c.get("dark", 0.30))
        pl, pad, pw, ph = reel.plaque
        s = 0.5
        self.small = pl.resize((int(pl.width * s), int(pl.height * s)), Image.LANCZOS)
        self.xy = (OW / 2 - self.small.width / 2, 334 - pad * s)
        self.chip = Chip(c["chip"], reel.accent, c.get("chip_y", 334 + int(ph * s) + 22)) if c.get("chip") else None
        q = c["question"]
        size = min(fit_size(l, "serif_i", c.get("size", 100), 960) for l in q)
        top = c.get("q_top", 820)
        self.q = [Placed(l, "serif_i", size, CREAM + (255,), top + i * int(size * 1.1), cx=OW / 2, shadow=True) for i, l in enumerate(q)]
        self.t_q = reel.tl.at(c["q_cue"])
        self.fx, self.t_fx = make_fx(c.get("fx"), reel)

    def render(self, t):
        fr = self.kb.frame(clamp01((t - self.t0 + XF) / max(1.0, self.t1 - self.t0 + XF)))
        paste(fr, self.small, self.xy)
        if self.chip is not None:
            self.chip.draw(fr, (t - self.t0) / 0.35)
        if t >= self.t_q - 0.1:
            a = smooth((t - self.t_q + 0.1) / 0.4)
            for p in self.q:
                p.draw(fr, a, dy=18 * (1 - a))
        return fr


SCENES = {"photo": PhotoScene, "print": PrintScene, "coin": CoinScene, "date": DateScene, "voice": VoiceScene, "map": MapScene, "plaque": PlaqueScene}


class Opening:
    def __init__(self, reel):
        m = reel.m
        o = m["opening"]
        self.kb = KenBurns(o["file"], *o.get("zoom", (1.0, 1.08)), tuple(o.get("from", (0.5, 0.5))), tuple(o.get("to", o.get("from", (0.5, 0.5)))), o.get("dark", 0.18)) if o.get("file") else None
        self.ground = reel.ground
        self.credit = o.get("credit", "")
        hook = m["hook"]
        size = fit_size(hook, "inter_sb", 50, 980, minsize=42)
        self.hook = Placed(hook, "inter_sb", size, CREAM + (255,), 401, cx=OW / 2, shadow=True)
        self.q = Placed("Ma chi era?", "serif_i", 170, CREAM + (255,), 522, cx=OW / 2, shadow=True)
        self.plaque, self.pad, self.pw, self.ph = reel.plaque
        self.t1 = None

    def render(self, t):
        if self.kb:
            fr = self.kb.frame(clamp01(t / max(1.0, self.t1)))
        else:
            fr = self.ground.copy()
        a = smooth((t + 0.02) / 0.10)
        self.hook.draw(fr, a)
        self.q.draw(fr, a)
        paste(fr, self.plaque, (80 - self.pad, 772 - self.pad))
        return fr


class Closing:
    def __init__(self, reel):
        c = reel.m["closing"]
        self.t0 = reel.tl.at(c["cue"])
        self.t1 = None
        self.credit = c.get("credit", "")
        self.kb = KenBurns(c["file"], *c.get("zoom", (1.11, 1.0)), tuple(c.get("from", (0.5, 0.5))), tuple(c.get("to", c.get("from", (0.5, 0.5)))), c.get("dark", 0.05)) if c.get("file") else None
        self.ground = reel.ground
        pl, pad, pw, ph = reel.plaque
        s = 0.55
        self.small = pl.resize((int(pl.width * s), int(pl.height * s)), Image.LANCZOS)
        self.xy = (OW / 2 - self.small.width / 2, 334 - pad * s)
        self.fx, self.t_fx = make_fx(c.get("fx"), reel)

    def render(self, t):
        if self.kb:
            fr = self.kb.frame(clamp01((t - self.t0 + XF) / max(1.0, self.t1 - self.t0 + XF)))
        else:
            fr = self.ground.copy()
        if self.fx is not None:
            a = 1.0 if self.t_fx is None else smooth((t - self.t_fx) / 0.8)
            out = self.fx.draw(fr, t, a)
            fr = fr if out is None else out
        paste(fr, self.small, self.xy)
        return fr


class EndCard:
    def __init__(self, reel):
        m = reel.m
        self.ground = reel.ground
        name = m["account"].upper()
        size = fit_size(name, "bebas", 190, 960)
        self.items = [Placed(name, "bebas", size, CREAM + (255,), 617, cx=OW / 2, shadow=True),
                      Placed("da vicino", "serif_i", 120, CREAM + (255,), 781, cx=OW / 2),
                      Placed("Due volte a settimana · Chi era?", "inter_sb", 40, CREAM + (255,), 981, cx=OW / 2),
                      Placed("Fonti: " + m.get("sources_short", "Wikipedia, Wikidata, Wikimedia Commons"), "inter_m", 28, CREAM + (215,), 1098, cx=OW / 2)]
        # 18/12: tolta la riga «Voce e video realizzati con l'IA da fonti aperte» (decisione di Riccardo del 26/11)
        f = font("inter_m", 25)
        words, lines, cur = m["image_credits"].split(), [], ""
        for w in words:
            c = (cur + " " + w).strip()
            if f.getlength(c) > 960 and cur:
                lines.append(cur)
                cur = w
            else:
                cur = c
        if cur:
            lines.append(cur)
        for i, ln in enumerate(lines[:5]):
            self.items.append(Placed(ln, "inter_m", 25, CREAM + (190,), 1319 + i * 36, cx=OW / 2))
        self.line = Image.new("RGBA", (240, 3), CREAM + (128,))

    def render(self, t):
        fr = self.ground.copy()
        for p in self.items:
            p.draw(fr)
        paste(fr, self.line, (420, 938))
        return fr


# ------------------------------------------------------------------ il reel
class Reel:
    def __init__(self, mpath):
        self.m = m = json.load(open(mpath))
        self.slug = m["slug"]
        self.accent = hex2rgb(m["color"])
        self.ground = dotted_ground(m["color"])
        self.words = [w for w in json.load(open(m["words"]))["words"]]
        for w in self.words:
            w["start"] += VO
            w["end"] += VO
        self.tl = Timeline(self.words)
        self.voice_dur = wav_dur(m["voice"])
        self.rec_dur, self.rec_env = 0.0, [0.5]
        self.voice_cut = None
        if m.get("recording"):
            self.rec_dur, self.rec_env = rec_info(m["recording"]["file"], m["recording"].get("start", 0), m["recording"].get("dur", 5.0))
            # la voce si ferma dopo la parola indicata, suona la registrazione, poi la voce riprende
            k = self.tl.idx(*((m["recording"]["after"], 1) if isinstance(m["recording"]["after"], str) else m["recording"]["after"]))
            e, s_next = self.words[k]["end"], self.words[k + 1]["start"]
            t_rec = e + 0.35
            shift = (t_rec + self.rec_dur + 0.45) - s_next
            self.voice_cut = ((e + s_next) / 2 - VO, shift)
            for w in self.words[k + 1:]:
                w["start"] += shift
                w["end"] += shift
        # effetti sonori: ognuno parte su una parola (o a un tempo fisso), con uno scarto facoltativo
        self.sfx = []
        for x in m.get("sfx", []):
            t = (self.tl.at(x["cue"], lead=0.0) if x.get("cue") else x["t"]) + x.get("offset", 0.0)
            self.sfx.append(dict(x, at=max(0.0, t)))
        self.plaque = plaque_for(m["street"], m["mun"])
        self.label = Label(m["account"])
        self.f3 = m.get("format") == 3
        self.opening = Hook(self) if self.f3 else Opening(self)
        self.scenes = [SCENES[s["type"]](s, self) for s in m["scenes"]]
        self.closing = Closing3(self) if self.f3 else Closing(self)
        seq = [self.opening] + self.scenes + [self.closing]
        for a, b in zip(seq, seq[1:]):
            a.t1 = b.t0
            a0 = getattr(a, "t0", 0.0)
            if b.t0 < a0 + float(os.environ.get("CHIERA_MIN_SCENA", 1.5)):   # HyperFrames (hf/) usa 1,2: tempi ricalcolati con whisper
                raise SystemExit(f"{m['slug']}: scene in ordine sbagliato o troppo brevi ({type(a).__name__} {a0:.2f} -> {type(b).__name__} {b.t0:.2f})")
        self.t_voice_end = self.words[-1]["end"]
        self.t_end = self.t_voice_end + (TAIL3 if self.f3 else TAIL) + XF
        self.closing.t1 = self.t_end
        self.dur = self.t_end + (END3 if self.f3 else END)
        self.endcard = EndCard(self)
        self.seq = seq
        q_end = self.tl.end_of(m.get("question_cue", ["era", 1]))
        hide = []
        if self.f3:
            # l'aggancio è già scritto in grande: i sottotitoli partono con la frase della targa e si fermano sulla domanda finale
            q_end = self.tl.at(m["subs_from"], lead=0.0) - 0.06
            hide.append((self.closing.t_q - 0.1, 1e9))
        for s in self.scenes:
            if isinstance(s, VoiceScene):
                hide.append((s.t_rec - 0.2, s.t_rec + self.rec_dur + 0.2))
            # citazione lunga già scritta in grande: niente sottotitoli sotto
            if s.spec.get("hide_subs") and getattr(s, "quote", None):
                hide.append((s.t_quote - 0.1, s.t1))
        # nei sottotitoli i numerali si scrivono in cifre romane (la voce li legge in lettere): «Gregorio Settimo» → «Gregorio VII»
        sub_words = [dict(w) for w in self.words]
        for prev, word, shown in m.get("display", []):
            for a, b in zip(sub_words, sub_words[1:]):
                if norm(a["text"]) == norm(prev) and b["text"] == word:
                    b["text"] = shown
        self.subs = Subtitles(sub_words, q_end + 0.05, 1e9, hide)
        self.credits = {}

    def credit_layer(self, text):
        if text not in self.credits:
            self.credits[text] = Placed(text, "inter_m", 24, CREAM + (220,), 308, right=1046, shadow=True) if text else None
        return self.credits[text]

    def frame(self, t):
        if t >= self.t_end - XF:
            a = smooth((t - (self.t_end - XF)) / XF)
            if a >= 1:
                return self.endcard.render(t)
            base = self.closing.render(t)
            self.label.draw(base)
            c = self.credit_layer(self.closing.credit)
            if c: c.draw(base)
            self.subs.draw(base, t, 1 - a)
            return Image.blend(base, self.endcard.render(t), a)
        cur = 0
        for i, s in enumerate(self.seq):
            if s is self.opening or t >= s.t0 - XF:
                cur = i
        s = self.seq[cur]
        fr = s.render(t)
        ca = 1.0
        if cur > 0 and t < s.t0:
            a = smooth((t - (s.t0 - XF)) / XF)
            prev = self.seq[cur - 1]
            fr = Image.blend(prev.render(t), fr, a)
            pc = self.credit_layer(prev.credit)
            if pc: pc.draw(fr, 1 - a)
            ca = a
        c = self.credit_layer(s.credit)
        if c: c.draw(fr, ca)
        self.label.draw(fr)
        self.subs.draw(fr, t)
        return fr


def wav_dur(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout
    return float(out)


def rec_info(path, start, dur):
    a = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", path, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(a, np.int16).astype(np.float32) / 32768
    n = max(1, len(x) // 400)
    env = np.sqrt((x[:n * 400].reshape(n, 400) ** 2).mean(1))
    env = env / (env.max() + 1e-9)
    return len(x) / 8000, env


_R = None


def _init(mpath):
    global _R
    _R = Reel(mpath)


def _render(i):
    return _R.frame(i / FPS).tobytes()


def check(r):
    """Controlli delle linee guida misurabili dal codice: tempi delle scene, coda, durata. Scrive out/check/<slug>.json."""
    seq = r.seq
    rows, issues = [], []
    for i, s in enumerate(seq):
        t0 = getattr(s, "t0", 0.0)
        t1 = r.t_end if s is r.closing else seq[i + 1].t0
        kind = type(s).__name__
        dur = round(t1 - t0, 2)
        rows.append({"scena": kind, "da": round(t0, 2), "a": round(t1, 2), "durata": dur, "immagine": os.path.basename(getattr(s, "spec", {}).get("file", "") if hasattr(s, "spec") else "")})
        if kind == "DateScene" and dur > 3.05:
            issues.append(f"cartello di solo testo di {dur} s (massimo 3)")
        elif kind not in ("DateScene", "Closing", "Opening") and dur > 8.05 and not (kind == "Closing3" and not r.f3):
            issues.append(f"{kind} ferma {dur} s (massimo 8)")
    # stessa immagine in scene consecutive = un'unica inquadratura ferma
    files = [getattr(s, "spec", {}).get("file") if hasattr(s, "spec") else None for s in seq]
    for i in range(1, len(seq)):
        if files[i] and files[i] == files[i - 1]:
            run = rows[i - 1]["durata"] + rows[i]["durata"]
            if run > 8.05:
                issues.append(f"stessa immagine per {run:.1f} s di fila ({files[i].split('/')[-1]})")
    if r.f3:
        cl = r.closing
        pass
    tail = r.dur - r.t_voice_end
    if r.f3 and tail > 3.05:
        issues.append(f"coda di {tail:.2f} s dopo l'ultima parola (massimo 3)")
    if not (55 <= r.dur <= 70):
        issues.append(f"durata {r.dur:.1f} s fuori dai 55-70 s di Chi era?")
    rep = {"slug": r.slug, "durata": round(r.dur, 2), "coda": round(tail, 2), "scene": rows, "problemi": issues}
    os.makedirs(f"{ROOT}/out/check", exist_ok=True)
    json.dump(rep, open(f"{ROOT}/out/check/{r.slug}.json", "w"), ensure_ascii=False, indent=1)
    return rep


def render(mpath, preview=None):
    r = Reel(mpath)
    rep = check(r)
    print(r.slug, "durata", rep["durata"], "coda", rep["coda"], "problemi:", rep["problemi"] or "nessuno", flush=True)
    os.makedirs(f"{ROOT}/work/{r.slug}", exist_ok=True)
    if preview:
        for t in preview:
            r.frame(t).save(f"{ROOT}/work/{r.slug}/f_{t:05.2f}.png")
        print("anteprime in", f"{ROOT}/work/{r.slug}", "durata", round(r.dur, 2))
        return
    n = int(math.ceil(r.dur * FPS))
    video = f"{ROOT}/work/{r.slug}/video.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", video], stdin=subprocess.PIPE)
    with Pool(2, initializer=_init, initargs=(mpath,)) as pool:
        for k, buf in enumerate(pool.imap(_render, range(n), chunksize=8)):
            ff.stdin.write(buf)
            if k % 300 == 0:
                print(f"  {r.slug}: {k}/{n}", flush=True)
    ff.stdin.close()
    ff.wait()
    audio = mix_audio(r)
    out = f"{ROOT}/out/{r.slug}.mp4"
    # master: CRF 19 con tetto a 6 Mbit/s (la neve e il fuoco altrimenti gonfiano il file); preset medium perché il file resta
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "19", "-maxrate", "6M", "-bufsize", "12M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    # versione leggera per la galleria e per guardarla dal telefono: 720 x 1280, sotto i 15 MB
    os.makedirs(f"{ROOT}/out/web", exist_ok=True)
    web = f"{ROOT}/out/web/{r.slug}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a", "-vf", "scale=720:1280:flags=lanczos",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "24", "-maxrate", "2.4M", "-bufsize", "4.8M", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-shortest", "-movflags", "+faststart", web], check=True)
    print("ok", out, round(r.dur, 2), "s", f"(master {os.path.getsize(out) / 1e6:.1f} MB, web {os.path.getsize(web) / 1e6:.1f} MB)", flush=True)


def _load_audio(path, sr=48000):
    a = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(a, np.float32).reshape(-1, 2).astype(np.float64)


def _level_db(x, sr=48000, win=0.4, hop=0.1):
    """Livello RMS in dB (finestre di 0,4 s ogni 0,1 s), su un segnale filtrato sopra i 100 Hz come la pesatura K."""
    from scipy.signal import butter, sosfilt
    mono = sosfilt(butter(2, 100, "high", fs=sr, output="sos"), x.mean(axis=1))
    w, h = int(win * sr), int(hop * sr)
    n = max(1, (len(mono) - w) // h + 1)
    idx = np.arange(w)[None, :] + h * np.arange(n)[:, None]
    return 10 * np.log10((mono[idx] ** 2).mean(axis=1) + 1e-12)


def prepare_music(r):
    """Musica livellata automaticamente: sotto la voce resta circa 14 dB più bassa, sul cartello finale sale.
    Conserva una parte della dinamica del brano (keep), così crescendo e culmine si sentono ancora."""
    m = r.m
    cfg = m["music_auto"]
    sr = 48000
    mus = _load_audio(m["music"])[int(m.get("music_start", 0) * sr):]
    md = m.get("music_delay", 0.0)
    mus = np.vstack([np.zeros((int(md * sr), 2)), mus])
    n = int(r.dur * sr)
    mus = mus[:n] if len(mus) >= n else np.vstack([mus, np.zeros((n - len(mus), 2))])
    vo = _level_db(_load_audio(m["voice"]))
    v_ref = np.percentile(vo[vo > vo.max() - 30], 60)               # livello tipico del parlato
    lv = _level_db(mus)
    # media mobile su 3 s (in potenza)
    k = 30
    lv = 10 * np.log10(np.convolve(10 ** (lv / 10), np.ones(k) / k, mode="same") + 1e-12)
    t = np.arange(len(lv)) * 0.1 + 0.2
    under = v_ref + cfg.get("under_db", -14.0)
    endt = v_ref + cfg.get("end_db", -7.0)
    keep = cfg.get("keep", 0.4)
    active = lv > lv.max() - 40
    ref = np.median(lv[active & (t < r.t_voice_end)]) if np.any(active & (t < r.t_voice_end)) else lv.max()
    t1 = r.t_voice_end + 0.15
    w_end = np.clip((t - t1) / 0.9, 0, 1)
    target = (1 - w_end) * under + w_end * endt + keep * (lv - ref)
    gain = np.where(active, target - lv, 0.0)
    gain = np.clip(gain, -40, cfg.get("max_boost", 12.0))
    for sc in r.scenes:                                              # sotto una registrazione d'epoca la musica quasi sparisce
        if isinstance(sc, VoiceScene):
            a0, a1 = sc.t_rec - 0.4, sc.t_rec + r.rec_dur + 0.4
            gain -= cfg.get("rec_duck_db", 10.0) * np.clip(np.minimum((t - a0) / 0.4, (a1 - t) / 0.4), 0, 1)
    for x in cfg.get("points", []):                                 # ritocchi a mano: [secondo, dB in più]
        gain += x[1] * np.exp(-((t - x[0]) / x[2] if len(x) > 2 else (t - x[0]) / 1.5) ** 2)
    g = np.interp(np.arange(n) / sr, t, gain)
    out = mus * (10 ** (g / 20))[:, None]
    fi, fo = int(0.6 * sr), int(2.2 * sr)
    out[:fi] *= np.linspace(0, 1, fi)[:, None]
    out[n - fo:] *= np.linspace(1, 0, fo)[:, None]
    path = f"{ROOT}/work/{r.slug}/music_auto.wav"
    from scipy.io import wavfile
    wavfile.write(path, sr, out.astype(np.float32))
    return path


def mix_audio(r):
    m = r.m
    W = f"{ROOT}/work/{r.slug}"
    dur = r.dur
    inputs = ["-i", m["voice"], "-i", m["music"]]
    if r.voice_cut:
        cut, shift = r.voice_cut
        d2 = int((VO + cut + shift) * 1000)
        vfilt = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[va][vb];"
                 f"[va]atrim=0:{cut:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={cut - 0.05:.3f}:d=0.05,adelay={int(VO * 1000)}|{int(VO * 1000)},apad=whole_dur={dur:.3f}[v1];"
                 f"[vb]atrim=start={cut:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.05,adelay={d2}|{d2},apad=whole_dur={dur:.3f}[v2];"
                 f"[v1][v2]amix=inputs=2:normalize=0:duration=longest[v]")
    voice_delay = int(VO * 1000)
    # musica bassa sotto la voce, poi sale di 6 dB sotto il cartello finale
    g1 = 10 ** (m.get("music_gain_db", -21) / 20)
    g2 = 10 ** ((m.get("music_gain_db", -21) + m.get("music_lift_db", 6)) / 20)
    t1 = r.t_voice_end + 0.15
    vol = f"volume='{g1:.5f}+({g2:.5f}-{g1:.5f})*min(max((t-{t1:.3f})/0.9,0),1)':eval=frame"
    md = m.get("music_delay", 0.0)
    if m.get("music_env"):
        # curva di volume a punti (tempo del video, dB), interpolata in dB: la musica si adatta al racconto
        pts = [(tv - md, g) for tv, g in m["music_env"]]
        expr = f"{pts[-1][1]}"
        for (ta, ga), (tb, gb) in reversed(list(zip(pts, pts[1:]))):
            expr = f"if(lt(t,{tb:.3f}),{ga}+({gb}-({ga}))*max(t-{ta:.3f},0)/{max(tb - ta, 0.001):.3f},{expr})"
        vol = f"volume='pow(10,({expr})/20)':eval=frame"
    dm = int(md * 1000)
    if m.get("music_auto"):
        inputs[3] = prepare_music(r)                                 # musica già livellata, ritardata e sfumata
        mus_chain = f"[1:a]aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={dur:.3f},atrim=0:{dur:.3f}[mu]"
    else:
        mus_chain = (f"[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={m.get('music_start', 0)},asetpts=PTS-STARTPTS,{vol},"
                     f"afade=t=in:st=0:d=0.6,afade=t=out:st={dur - md - 2.2:.3f}:d=2.2,adelay={dm}|{dm},apad=whole_dur={dur:.3f},atrim=0:{dur:.3f}[mu]")
    fc = [vfilt if r.voice_cut else f"[0:a]aresample=48000,aformat=channel_layouts=stereo,adelay={voice_delay}|{voice_delay},apad=whole_dur={dur:.3f}[v]",
          mus_chain]
    mix = ["[v]", "[mu]"]
    if m.get("recording"):
        rec = m["recording"]
        vs = [s for s in r.scenes if isinstance(s, VoiceScene)][0]
        d = int(vs.t_rec * 1000)
        inputs += ["-i", rec["file"]]
        fc.append(f"[2:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={rec.get('start', 0)}:duration={rec.get('dur', 5.0)},asetpts=PTS-STARTPTS,"
                  f"highpass=f=120,volume={rec.get('gain_db', 0)}dB,afade=t=in:st=0:d=0.15,afade=t=out:st={rec.get('dur', 5.0) - 0.5}:d=0.5,"
                  f"adelay={d}|{d},apad=whole_dur={dur:.3f}[rec]")
        mix.append("[rec]")
    for k, x in enumerate(r.sfx):
        n = len(inputs) // 2
        inputs += ["-i", x["file"]]
        d = int(x["at"] * 1000)
        ch = f"[{n}:a]aresample=48000,aformat=channel_layouts=stereo"
        if x.get("dur"):
            ch += f",atrim=0:{x['dur']:.3f}"
        ch += f",asetpts=PTS-STARTPTS,volume={x.get('gain_db', 0)}dB"
        if x.get("fade_in"):
            ch += f",afade=t=in:st=0:d={x['fade_in']}"
        if x.get("fade_out") and x.get("dur"):
            ch += f",afade=t=out:st={x['dur'] - x['fade_out']:.3f}:d={x['fade_out']}"
        fc.append(ch + f",adelay={d}|{d},apad=whole_dur={dur:.3f}[fx{k}]")
        mix.append(f"[fx{k}]")
    fc.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{dur:.3f}[mx]")
    pre = f"{W}/mix_pre.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[mx]", "-ar", "48000", pre], check=True)
    # loudness a −14 LUFS, picco vero ≤ −1,5 dBTP (due passaggi)
    meas = subprocess.run(["ffmpeg", "-hide_banner", "-i", pre, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                          capture_output=True, text=True).stderr
    js = json.loads(meas[meas.rfind("{"):meas.rfind("}") + 1])
    out = f"{W}/mix.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pre, "-af",
                    f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
                    f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true", "-ar", "48000", out], check=True)
    return out


if __name__ == "__main__":
    cmd, mpath = sys.argv[1], sys.argv[2]
    if cmd == "preview":
        render(mpath, [float(x) for x in sys.argv[3:]])
    else:
        render(mpath)
