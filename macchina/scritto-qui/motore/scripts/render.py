"""SCRITTO QUI v2 - "la storia, poi il libro". One template, per-episode data.

Usage: python3 -I render.py <ep> frames t1 t2 ...   -> PNG stills in work/
       python3 -I render.py <ep> render             -> out/<slug>.mp4
"""
import json
import math
import re
import subprocess
import sys
import unicodedata

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = "/home/claude/scritto-qui"
W, H, FPS = 1080, 1920, 30
SAFE_TOP, SAFE_BOT = 220, 1600
CREAM, INK, RED, GOLD = (247, 241, 227), (28, 25, 22), (196, 52, 40), (255, 205, 60)
GREY = (110, 102, 92)
LEAD, TAIL = 0.6, 2.6

FONTS = {
    "serif": f"{ROOT}/dl/DMSerifDisplay-Regular.ttf",
    "serif_i": f"{ROOT}/dl/Newsreader-Italic.ttf",
    "sans": "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
    "sans_b": "/usr/share/fonts/opentype/inter/Inter-Bold.otf",
    "sans_x": "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",
    "sans_m": "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
}
_fc = {}


def font(name, size):
    k = (name, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(FONTS[name], size)
    return _fc[k]


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]", "", s)


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def ease_out(x):
    x = min(1.0, max(0.0, x))
    return 1 - (1 - x) ** 3


def window(t, a, b, fi=0.3, fo=0.3):
    """Opacity 0..1 for an element visible in [a, b]."""
    if t < a or t > b:
        return 0.0
    return min(ease((t - a) / fi) if fi else 1.0, ease((b - t) / fo) if fo else 1.0)


# ---------------------------------------------------------------- drawing helpers
def wrap(text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if f.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def shadowed(layer, blur=14, alpha=110, dy=6):
    """Add a soft drop shadow under an RGBA layer (returns a padded layer and its padding)."""
    pad = blur * 3
    out = Image.new("RGBA", (layer.width + 2 * pad, layer.height + 2 * pad), (0, 0, 0, 0))
    a = layer.split()[3].point(lambda v: v * alpha // 255)
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 255))
    sh.putalpha(a)
    out.alpha_composite(sh, (pad, pad + dy))
    out = out.filter(ImageFilter.GaussianBlur(blur))
    out.alpha_composite(layer, (pad, pad))
    return out, pad


def card(w, h, fill=CREAM, radius=28):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=fill + (255,))
    return im


def to_np(im):
    a = np.asarray(im).astype(np.float32)
    return a[..., :3], a[..., 3:4] / 255.0


def blend(frame, layer, x, y, op=1.0):
    """Alpha-blend a (rgb, alpha) float layer onto the float frame at integer x, y."""
    if op <= 0.003:
        return
    rgb, al = layer
    h, w = rgb.shape[:2]
    x, y = int(round(x)), int(round(y))
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0:
        return
    sl = (slice(y0 - y, y1 - y), slice(x0 - x, x1 - x))
    a = al[sl] * op
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + rgb[sl] * a


# ---------------------------------------------------------------- background shots
class Shot:
    def __init__(self, key, cx=0.5, cy=0.5, z0=1.0, z1=1.1, dx=0.0, dy=0.0, grade=None):
        im = Image.open(f"{ROOT}/dl/img/{key}.jpg").convert("RGB")
        self.key = key
        src = np.asarray(im).astype(np.float32)
        src = self.grade(src, grade)
        self.src = src
        self.sh, self.sw = src.shape[:2]
        # base crop: largest 9:16 window
        self.bw = min(self.sw, self.sh * W / H)
        self.bh = self.bw * H / W
        self.cx, self.cy, self.z0, self.z1, self.dx, self.dy = cx, cy, z0, z1, dx, dy
        self.blur = None

    @staticmethod
    def grade(a, g):
        a = (a - 128) * 1.06 + 128 + 2  # gentle contrast
        if g == "dusk":
            lum = a.mean(axis=2, keepdims=True)
            a = lum * 0.35 + a * 0.65
            a = a * np.array([0.62, 0.68, 0.92], np.float32)
            h, w = a.shape[:2]
            yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
            glow = np.exp(-(((xx - w * 0.5) / (w * 0.42)) ** 2 + ((yy - h * 0.62) / (h * 0.22)) ** 2))
            a = a + glow[..., None] * np.array([110, 62, 18], np.float32) * (lum / 255.0 + 0.3)
        elif g == "warm":
            a = a * np.array([1.04, 1.0, 0.94], np.float32)
        elif g == "rain":  # wet, grey, cold light
            lum = a.mean(axis=2, keepdims=True)
            a = (lum * 0.55 + a * 0.45) * np.array([0.74, 0.80, 0.9], np.float32) + np.array([6, 10, 18], np.float32)
        elif g == "night":  # evening: darker and blue, warm lights kept
            lum = a.mean(axis=2, keepdims=True)
            hi = np.clip((lum - 235) / 20, 0, 1)
            a = a * np.array([0.42, 0.5, 0.72], np.float32) * (1 - hi) + a * np.array([1.0, 0.86, 0.6], np.float32) * hi
        elif g == "old":  # faded print of the Fifties
            lum = a.mean(axis=2, keepdims=True)
            a = (lum * 0.7 + a * 0.3) * np.array([1.06, 0.98, 0.84], np.float32) * 0.92 + np.array([18, 14, 8], np.float32)
        return np.clip(a, 0, 255)

    def frame(self, p):
        """p in 0..1 across the shot's life."""
        z = self.z0 + (self.z1 - self.z0) * p
        cw, chh = self.bw / z, self.bh / z
        cx = self.cx * self.sw + self.dx * self.sw * (p - 0.5)
        cy = self.cy * self.sh + self.dy * self.sh * (p - 0.5)
        x0 = min(max(cx - cw / 2, 0), self.sw - cw)
        y0 = min(max(cy - chh / 2, 0), self.sh - chh)
        s = W / cw
        M = np.array([[s, 0, -x0 * s], [0, s, -y0 * s]], np.float32)
        return cv2.warpAffine(self.src, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)

    def blurred(self):
        if self.blur is None:
            f = self.frame(1.0)
            f = cv2.GaussianBlur(f, (0, 0), 18)
            self.blur = f * 0.72 + np.array([14, 11, 9], np.float32)
        return self.blur


def vgrad(y0, y1, a0, a1):
    """Black vertical gradient layer covering the full width between y0 and y1."""
    h = y1 - y0
    al = np.linspace(a0, a1, h, dtype=np.float32)[:, None, None] * np.ones((1, W, 1), np.float32)
    return (np.zeros((h, W, 3), np.float32), al), y0


# ---------------------------------------------------------------- captions
class Captions:
    """Big word-synced subtitles. `chunks` is a list of strings (use | for a line break)."""

    def __init__(self, chunks, times, size=82, y=1040):
        self.f = font("sans_x", size)
        self.lh = int(size * 1.24)
        self.y = y
        self.items = []
        i = 0
        for ch in chunks:
            lines = []
            for ln in ch.split("|"):                       # split in two balanced lines any line too wide for 1080 px
                ws = ln.split()
                if len(ws) > 1 and self.f.getlength(ln) > 1000:
                    j = min(range(1, len(ws)), key=lambda j: max(self.f.getlength(" ".join(ws[:j])),
                                                                 self.f.getlength(" ".join(ws[j:]))))
                    lines += [ws[:j], ws[j:]]
                else:
                    lines.append(ws)
            n = sum(len(l) for l in lines)
            self.items.append({"lines": lines, "i0": i, "i1": i + n, "t0": times[i][0], "t1": times[i + n - 1][1]})
            i += n
        assert i == len(times), (i, len(times))
        for a, b in zip(self.items, self.items[1:]):
            a["t_out"] = b["t0"]
        self.items[-1]["t_out"] = self.items[-1]["t1"] + 0.5
        self.times = times
        self.cache = {}

    def render(self, it, active):
        k = (it["i0"], active)
        if k in self.cache:
            return self.cache[k]
        pad = 40
        widths = [self.f.getlength(" ".join(l)) for l in it["lines"]]
        bw, bh = int(max(widths)) + 2 * pad, self.lh * len(it["lines"]) + 2 * pad
        im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        st = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        d, ds = ImageDraw.Draw(im), ImageDraw.Draw(st)
        sp = self.f.getlength(" ")
        wi = it["i0"]
        for li, line in enumerate(it["lines"]):
            x = (bw - widths[li]) / 2
            y = pad + li * self.lh
            for w in line:
                if wi < active:
                    col = (255, 255, 255, 255)
                elif wi == active:
                    col = GOLD + (255,)
                else:
                    col = (255, 255, 255, 120)
                ds.text((x, y), w, font=self.f, fill=(0, 0, 0, 235), stroke_width=9, stroke_fill=(0, 0, 0, 235))
                d.text((x, y), w, font=self.f, fill=col)
                x += self.f.getlength(w) + sp
                wi += 1
        st = st.filter(ImageFilter.GaussianBlur(5))
        soft = st.copy()
        soft.putalpha(st.split()[3].point(lambda v: min(255, int(v * 0.85))))
        soft.alpha_composite(im)
        self.cache[k] = (to_np(soft), bw, bh)
        return self.cache[k]

    def draw(self, frame, t, t_hide):
        if t >= t_hide + 0.25 or any(a <= t < b for a, b in getattr(self, "mutes", [])):
            return
        for it in self.items:
            if it["t0"] - 0.12 <= t < it["t_out"] - 0.02:
                active = it["i0"] - 1
                for wi in range(it["i0"], it["i1"]):
                    if t >= self.times[wi][0] - 0.03:
                        active = wi
                if t > self.times[it["i1"] - 1][1] + 0.12:
                    active = it["i1"]  # all spoken
                layer, bw, bh = self.render(it, active)
                op = ease((t - (it["t0"] - 0.12)) / 0.12) * (1 - ease((t - t_hide) / 0.25))
                blend(frame, layer, (W - bw) / 2, self.y - bh / 2, op)
                return


# ---------------------------------------------------------------- static layers
def label_layer(place):
    f, f2 = font("sans_x", 30), font("sans_b", 30)
    wid = 40 + sum(f.getlength(c) + 5 for c in "SCRITTO QUI") + 40 + sum(f2.getlength(c) + 4 for c in place.upper()) + 20
    im = Image.new("RGBA", (int(max(700, wid)), 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 16, 22, 38), 5, fill=RED + (255,))
    x = 40
    for ch in "SCRITTO QUI":
        d.text((x, 9), ch, font=f, fill=(255, 255, 255, 255))
        x += f.getlength(ch) + 5
    if not place:
        return shadowed(im, blur=8, alpha=190, dy=2)
    x += 14
    d.text((x, 9), "·", font=f2, fill=(255, 255, 255, 200))
    x += 26
    for ch in place.upper():
        d.text((x, 9), ch, font=f2, fill=(255, 255, 255, 215))
        x += f2.getlength(ch) + 4
    return shadowed(im, blur=8, alpha=190, dy=2)


def hook_layer(headline, sub, small):
    f, fb, fs = font("serif", 104), font("sans_b", 42), font("sans_m", 28)
    lines = wrap(headline, f, 850)
    subs = wrap(sub, fb, 850)
    h = 40 + 112 * len(lines) + 16 + 54 * len(subs) + 14 + 40 + 36
    im = card(960, h)
    d = ImageDraw.Draw(im)
    y = 34
    for ln in lines:
        d.text((52, y), ln, font=f, fill=INK + (255,))
        y += 112
    y += 16
    for ln in subs:
        d.text((54, y), ln, font=fb, fill=INK + (255,))
        y += 54
    d.text((54, y + 12), small, font=fs, fill=GREY + (255,))
    return shadowed(im, blur=22, alpha=120, dy=10)


def pin_layer(title, sub):
    ft, fs = font("sans_b", 38), font("sans_m", 28)
    w = int(max(ft.getlength(title), fs.getlength(sub))) + 120
    im = card(w, 116, fill=GOLD, radius=22)
    d = ImageDraw.Draw(im)
    # pin glyph
    d.ellipse((30, 30, 66, 66), fill=INK + (255,))
    d.polygon([(34, 58), (62, 58), (48, 88)], fill=INK + (255,))
    d.ellipse((41, 41, 55, 55), fill=GOLD + (255,))
    d.text((88, 18), title, font=ft, fill=INK + (255,))
    d.text((88, 66), sub, font=fs, fill=(60, 50, 30, 255))
    return shadowed(im, blur=14, alpha=120, dy=6)


def book_layers(b):
    """Catalogue-style card. Returns (base card, title block overlay, height)."""
    cw = 940
    ft = None
    for size in (104, 96, 88, 80, 72, 66, 60):
        ft = font("serif", size)
        tl = wrap(b["title"], ft, cw - 190)
        if len(tl) <= 2 and all(ft.getlength(l) <= cw - 190 for l in tl):
            break
    tlh = int(ft.size * 1.08)
    fa = font("serif_i", 56)
    fh, fm, fg = font("sans_x", 28), font("sans", 36), font("sans_x", 26)
    top = 150
    h = top + tlh * len(tl) + 28 + 70 + 44 + 2 + 36 + 50 + 46
    base = card(cw, h)
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((0, 0, 26, h - 1), 0, fill=RED + (255,))  # spine
    d.rounded_rectangle((0, 0, 60, h - 1), 28, fill=RED + (255,))
    d.rectangle((26, 0, 60, h), fill=CREAM + (255,))
    x = 78
    for ch in "QUESTA STORIA È IN UN LIBRO":
        d.text((x, 58), ch, font=fh, fill=RED + (255,))
        x += fh.getlength(ch) + 4
    d.line((78, 112, cw - 60, 112), fill=(205, 192, 170, 255), width=3)
    over = Image.new("RGBA", (cw, h), (0, 0, 0, 0))
    o = ImageDraw.Draw(over)
    y = top
    for ln in tl:
        o.text((78, y), ln, font=ft, fill=INK + (255,))
        y += tlh
    y += 22
    o.text((78, y), "di " + b["author"], font=fa, fill=(60, 52, 44, 255))
    y += 70 + 40
    o.line((78, y, cw - 60, y), fill=(205, 192, 170, 255), width=3)
    y += 34
    o.text((78, y), f'{b["publisher"]} · {b["year"]}', font=fm, fill=GREY + (255,))
    gw = int(fg.getlength(b["genre"].upper()) + len(b["genre"]) * 3) + 44
    o.rounded_rectangle((cw - 60 - gw, y - 6, cw - 60, y + 50), 26, outline=RED + (255,), width=3)
    gx = cw - 60 - gw + 22
    for ch in b["genre"].upper():
        o.text((gx, y + 5), ch, font=fg, fill=RED + (255,))
        gx += fg.getlength(ch) + 3
    return shadowed(base, blur=26, alpha=130, dy=12), over, h


def where_layer(text):
    f = font("sans_b", 36)
    w = int(f.getlength(text)) + 120
    im = Image.new("RGBA", (w, 84), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, 83), 42, fill=(20, 18, 16, 215), outline=(255, 255, 255, 90), width=2)
    # tiny book glyph
    d.rounded_rectangle((34, 24, 62, 60), 4, outline=GOLD + (255,), width=4)
    d.line((48, 24, 48, 60), fill=GOLD + (255,), width=3)
    d.text((82, 19), text, font=f, fill=(255, 255, 255, 255))
    return im, w


def question_layer(q, size=70, cta="Scrivilo nei commenti ↓"):
    f = font("serif", size)
    lines = wrap(q, f, 840)
    fc = font("sans_b", 34)
    lh = int(size * 1.14)
    h = 50 + lh * len(lines) + 26 + 62 + 46
    im = card(940, h)
    d = ImageDraw.Draw(im)
    y = 44
    for ln in lines:
        d.text((50, y), ln, font=f, fill=INK + (255,))
        y += lh
    y += 22
    cw = int(fc.getlength(cta)) + 44
    d.rounded_rectangle((50, y, 50 + cw, y + 62), 14, fill=GOLD + (255,))
    d.text((72, y + 10), cta, font=fc, fill=INK + (255,))
    return shadowed(im, blur=22, alpha=120, dy=10), h


def credits_layer(lines):
    f = font("sans_m", 23)
    im = Image.new("RGBA", (W, 34 * len(lines) + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        fl = f
        while fl.getlength(ln) > W - 120:
            fl = font("sans_m", fl.size - 1)
        w = fl.getlength(ln)
        d.text(((W - w) / 2, i * 34), ln, font=fl, fill=(255, 255, 255, 205))
    return im


exec(open(f"{ROOT}/scripts/fx.py").read())


# ---------------------------------------------------------------- episode
class Episode:
    def __init__(self, cfg, light=False):
        """light=True: timings only (no images, no layers), for the checks in audit.py."""
        self.c = cfg
        raw = json.load(open(f"{ROOT}/dl/voce/{cfg['voice']}.json"))
        sc = cfg.get("tscale", 1.0)
        # map my tokens onto whisper tokens (greedy by normalised length)
        toks = " ".join(ch.replace("|", " ") for ch in cfg["chunks"]).split()
        times, j = [], 0
        for tk in toks:
            n = len(norm(tk))
            s, acc = raw[j]["s"], norm(raw[j]["w"])
            e = raw[j]["e"]
            j += 1
            while len(acc) < n - 1 and j < len(raw):
                acc += norm(raw[j]["w"])
                e = raw[j]["e"]
                j += 1
            times.append((s * sc + LEAD, e * sc + LEAD))
        assert j == len(raw), (j, len(raw), toks[-3:])
        self.toks, self.times = toks, times

        def at(word, nth=0):
            idx = [i for i, t in enumerate(toks) if norm(t) == norm(word)][nth]
            return times[idx][0]

        def at_end(word, nth=0):
            idx = [i for i, t in enumerate(toks) if norm(t) == norm(word)][nth]
            return times[idx][1]

        self.ts, self.te = at, at_end
        self.t_story = at(cfg["story_first"]) - 0.25
        ilib = [i for i, t in enumerate(toks) if t in ("libro:", "fumetto:", "romanzo:")][0]
        self.t_rev = times[ilib - cfg["rev_back"]][0] - 0.25
        self.t_title = times[ilib + 1][0] - 0.15
        self.t_pin_out = self.t_rev + 0.1
        iclose = [i for i, t in enumerate(toks) if t == cfg["close_after"]][-1]
        self.t_close = times[iclose][1] + 0.2
        self.t_q = times[iclose + 1][0] - 0.25
        self.dur = round(times[-1][1] + TAIL, 2)
        self.t_where = self.t_close
        self.v3 = cfg.get("ending", "v3") == "v3"
        if self.v3:
            # Guidelines of 12 Nov: book card and question appear together and stay 5-6 s; tail at most 3 s.
            # The title and author are still said over the last story image, with captions.
            t_card = self.t_q
            q_span = times[-1][1] - t_card
            tail = cfg.get("tail", min(2.8, max(1.4, 5.7 - q_span)))
            self.dur = round(times[-1][1] + tail, 2)
            self.t_rev, self.t_title = t_card, t_card + 0.3
            self.t_close, self.t_where, self.t_q = t_card - 0.1, t_card + 0.35, t_card + 0.2
            self.t_pin_out = t_card
        self.t_card = self.t_rev
        self.tail = round(self.dur - times[-1][1], 2)
        # shots: (key, start_time, kwargs)
        starts = []
        self.tags = []  # what the top label says over each image: the place only on photos of that place
        for key, start, kw in cfg["shots"]:
            t0 = 0.0 if start is None else at(*start) - 0.3 if isinstance(start, tuple) else float(start)
            kw = dict(kw)
            self.tags.append(kw.pop("tag", cfg["place"]))
            starts.append((key, t0, kw))
        ends = [b[1] for b in starts[1:]] + [self.t_rev]
        self.spans = [(key, round(t0, 2), round(t1, 2)) for (key, t0, _), t1 in zip(starts, ends)]
        if light:
            return
        self.caps = Captions(cfg["chunks"], times)
        self.shots = [[Shot(key, **kw), t0, t1] for (key, t0, kw), t1 in zip(starts, ends)]
        self.shots[-1][2] = self.t_rev + 0.6
        self.scrim_top = vgrad(0, 460, 0.62, 0.0)
        self.scrim_mid = vgrad(1200, 1700, 0.0, 0.22)
        self.scrim_bot = vgrad(1700, 1920, 0.22, 0.4)
        self.labels = {}
        for tg in set(self.tags):
            lb, self.label_pad = label_layer(tg)
            self.labels[tg] = to_np(lb)
        hk, self.hook_pad = hook_layer(cfg["hook"], cfg["sub"], cfg["small"])
        self.hook = to_np(hk)
        self.pin = None
        self.fx = build_fx(self, cfg.get("fx", []))
        self.caps.mutes = [x.mute for x in self.fx if x.mute]
        self.finish = Finish()
        self.ribbon = ribbon_layer()
        (bb, self.book_pad), over, self.book_h = book_layers(cfg["book"])
        self.book, self.book_over = to_np(bb), to_np(over)
        wl, self.where_w = where_layer("Cercalo in libreria o nelle Biblioteche di Roma")
        self.where = to_np(wl)
        self.book_y = 300
        self.where_y = self.book_y + self.book_h + 40
        self.q_y = self.where_y + 84 + 36
        self.cred_y = SAFE_BOT - (34 * len(cfg["credits"]) + 10) - 6
        for size in (70, 64, 58, 52):
            (ql, self.q_pad), self.q_h = question_layer(cfg["question"], size)
            if self.q_y + self.q_h < self.cred_y - 24:
                break
        self.q = to_np(ql)
        self.cred = to_np(credits_layer(cfg["credits"]))
        self.n_cred = len(cfg["credits"])
        # vertical layout of the closing block
        assert self.q_y + self.q_h < self.cred_y - 10, (self.q_y + self.q_h, self.cred_y)

    def bg(self, t):
        cur = None
        for i, (sh, t0, t1) in enumerate(self.shots):
            if t0 <= t < t1 or (i == len(self.shots) - 1 and t >= t0):
                cur = i
        sh, t0, t1 = self.shots[cur]
        life = (t1 + 0.5) - t0
        f = sh.frame(min(1.0, (t - t0) / life))
        if cur > 0 and t - t0 < 0.5:  # crossfade from the previous shot
            psh, pt0, pt1 = self.shots[cur - 1]
            pf = psh.frame(min(1.0, (t - pt0) / ((pt1 + 0.5) - pt0)))
            a = ease((t - t0) / 0.5)
            f = pf * (1 - a) + f * a
        k = ease((t - self.t_rev) / 0.6)
        if k > 0:
            f = f * (1 - k) + self.shots[-1][0].blurred() * k
        return f

    def frame(self, t):
        f = self.bg(t)
        for x in self.fx:
            if x.pre:
                x.draw(f, t)
        k = ease((t - self.t_rev) / 0.6)
        for (layer, y), op in ((self.scrim_top, 1.0), (self.scrim_mid, 1 - k), (self.scrim_bot, 1 - k)):
            blend(f, layer, 0, y, op)
        cur = max(i for i, (_, t0, _) in enumerate(self.shots) if t <= 0 or t0 <= t)
        lab = self.labels[self.tags[cur]]
        a = ease((t - self.shots[cur][1]) / 0.4) if cur > 0 and self.tags[cur] != self.tags[cur - 1] else 1.0
        if a < 1.0:
            blend(f, self.labels[self.tags[cur - 1]], 60 - self.label_pad, 232 - self.label_pad, 1 - a)
        blend(f, lab, 60 - self.label_pad, 232 - self.label_pad, a)
        # hook card, then the place pin
        o = window(t, 0.0, self.t_story + 0.15, fi=0.0, fo=0.35)
        blend(f, self.hook, 60 - self.hook_pad, 312 - self.hook_pad - (1 - o) * 30, o)
        o = window(t, self.t_story + 0.35, self.t_pin_out, fi=0.35, fo=0.3)
        if self.pin is not None:
            blend(f, self.pin, 60 - self.pin_pad - (1 - o) * 30, 312 - self.pin_pad, o)
        for x in self.fx:
            if not x.pre:
                x.draw(f, t)
        # captions
        self.caps.draw(f, t, self.t_close)
        # book card
        o = ease_out((t - self.t_rev) / 0.5)
        if o > 0:
            y = self.book_y + (1 - o) * 70
            bh_, bw_ = self.book[0].shape[:2]
            sx = max(0.04, ease_back((t - self.t_rev) / 0.6, 1.3))
            blend_scaled(f, self.book, 70 - self.book_pad + bw_ / 2, y - self.book_pad + bh_ / 2, sx, 1.0, o)
            rl = int(self.ribbon[0].shape[0] * ease_out((t - self.t_rev - 0.55) / 0.55))
            if rl > 4:
                blend(f, (self.ribbon[0][-rl:], self.ribbon[1][-rl:]), 70 + bw_ - 2 * self.book_pad - 104, y - 6)
            blend(f, self.book_over, 70, y, ease((t - self.t_title) / 0.45))
        o = ease_out((t - self.t_where) / 0.4)
        blend(f, self.where, (W - self.where_w) / 2, self.where_y + (1 - o) * 24, o)
        o = ease_out((t - self.t_q) / 0.45)
        blend(f, self.q, 70 - self.q_pad, self.q_y - self.q_pad + (1 - o) * 40, o)
        blend(f, self.cred, 0, self.cred_y, ease((t - self.t_where - 0.2) / 0.5))
        self.finish.apply(f, t)
        return np.clip(f, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- audio
def pad_music(dur, chord, path, sr=44100):
    """A very plain synthetic pad: a held chord with slow movement."""
    t = np.arange(int(dur * sr)) / sr
    out = np.zeros((len(t), 2), np.float32)
    rng = np.random.default_rng(7)
    for i, fq in enumerate(chord):
        for det, pan in ((-0.18, 0.3), (0.21, 0.7)):
            ph = rng.uniform(0, 6.28)
            lfo = 0.6 + 0.4 * np.sin(2 * math.pi * (0.05 + 0.017 * i) * t + ph)
            s = (np.sin(2 * math.pi * (fq + det) * t + ph) + 0.28 * np.sin(2 * math.pi * 2 * (fq + det) * t)
                 + 0.1 * np.sin(2 * math.pi * 3 * (fq + det) * t)) * lfo / (1 + i * 0.35)
            out[:, 0] += s * (1 - pan)
            out[:, 1] += s * pan
    env = np.minimum(1, t / 1.5) * np.minimum(1, (dur - t) / 2.2)
    out *= env[:, None]
    out /= np.abs(out).max() + 1e-9
    pcm = (out * 0.5 * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(sr), "-ac", "2", "-i", "-", path],
                   input=pcm.tobytes(), check=True)


def render(ep):
    c = ep.c
    n = int(round(ep.dur * FPS))
    silent = f"{ROOT}/work/{c['slug']}_silent.mp4"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(ep.frame(i / FPS).tobytes())
        if i % 150 == 0:
            print("frame", i, n, flush=True)
    p.stdin.close()
    p.wait()
    mus = f"{ROOT}/dl/music/{c['music']}.mp3"
    out = f"{ROOT}/out/{c['slug']}.mp4"
    tempo = f"atempo={1 / c.get('tscale', 1.0):.4f}," if c.get("tscale", 1.0) != 1.0 else ""
    fc = (f"[1:a]{tempo}adelay={int(LEAD * 1000)}:all=1,volume={c.get('vgain', 1.0)}[v];"
          f"[2:a]atrim=0:{ep.dur},volume={c.get('mgain', 0.2)},afade=t=in:d=0.6,afade=t=out:st={ep.dur - 2.0}:d=2.0[m];[v][m]amix=inputs=2:duration=longest:normalize=0,"
          f"alimiter=limit=0.8,apad=whole_dur={ep.dur}[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", f"{ROOT}/dl/voce/{c['voice_src']}.mp3", "-i", mus,
                    "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-t", str(ep.dur), "-movflags", "+faststart", out], check=True)
    print("OUT", out, ep.dur)


if __name__ == "__main__":
    sys.path.insert(0, f"{ROOT}/scripts")
    import episodes
    ep = Episode(episodes.EP[sys.argv[1]])
    print("dur", ep.dur, "story", round(ep.t_story, 2), "rev", round(ep.t_rev, 2), "title", round(ep.t_title, 2),
          "close", round(ep.t_close, 2), "q", round(ep.t_q, 2), "shots", [(s.key, round(a, 2)) for s, a, b in ep.shots])
    if sys.argv[2] == "frames":
        ims = [Image.fromarray(ep.frame(float(t))).resize((432, 768)) for t in sys.argv[3:]]
        sheet = Image.new("RGB", (432 * len(ims), 768))
        for i, im in enumerate(ims):
            sheet.paste(im, (432 * i, 0))
        sheet.save(f"{ROOT}/work/{sys.argv[1]}_stills.jpg", quality=88)
    else:
        render(ep)
