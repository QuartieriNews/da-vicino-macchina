"""«I VIP del quartiere» v2 — «La storia»: un reel su misura per ogni persona.

Ogni video è una sequenza di scene (beats) che partono su una parola della voce (cue). Tipi di scena:
  map        mappa del quartiere: zoom, spillo che cade, etichetta, strade evidenziate
  photo      foto a tutto schermo con movimento di camera
  print      foto stampata (bordo, ombra, leggera rotazione) su fondo sfocato o del tema
  duo        due foto stampate con i nomi
  quote      citazione che compare parola per parola, a tempo con la voce
  kinetic    parole chiave grandi che arrivano con la voce
  counter    numero che scorre
  route      mappa del mondo con il percorso tra le tappe
  checklist  elenco che si spunta
  icon       pittogramma disegnato a tratto
  title      cartello semplice (da usare poco)
Il tema grafico (fondi, caratteri, colori) dipende dal tipo di storia; il colore del quartiere resta su etichetta,
cartellino del nome e chiusura. Materiale: v2/material/<slug>.json (scritto da v2.py).
"""
import json
import math
import os
import subprocess
import sys
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps

sys.path.insert(0, "/home/claude/vip/reels")
sys.path.insert(0, "/home/claude/rubriche/scripts")
import reelkit as rk  # noqa: E402
import davicino_style as ds  # noqa: E402
import maps  # noqa: E402
from vipreel import Timeline, Subtitles, text_block, loudness, KIT, clean  # noqa: E402
from reelkit import FPS, OW, OH, CREAM, INK, font, smooth  # noqa: E402

V2 = "/home/claude/vip/v2"
WORK, OUT = f"{V2}/work", f"{V2}/out"
os.makedirs(WORK, exist_ok=True)
os.makedirs(OUT, exist_ok=True)
FT = f"{V2}/fonts/ttf"
rk.F.update({
    "anton": f"{FT}/anton-latin-400-normal.woff2",
    "elite": f"{FT}/special-elite-latin-400-normal.woff2",
    "courier": f"{FT}/courier-prime-latin-400-normal.woff2",
    "courier_b": f"{FT}/courier-prime-latin-700-normal.woff2",
    "playfair": f"{FT}/playfair-display-latin-700-normal.woff2",
    "playfair_i": f"{FT}/playfair-display-latin-500-italic.woff2",
    "playfair_bi": f"{FT}/playfair-display-latin-800-italic.woff2",
    "playfair_black": f"{FT}/playfair-display-latin-900-normal.woff2",
    "caveat": f"{FT}/caveat-latin-600-normal.woff2",
    "caveat_b": f"{FT}/caveat-latin-700-normal.woff2",
})
GOLD = (242, 193, 78)
XF = 0.45            # transition length
AI_LINE = "Voce, musica e montaggio realizzati con l'IA da fonti aperte"
SR = 48000

THEMES = {
    "spettacolo": dict(ground="stage", base=(96, 18, 28), ink=CREAM, accent=(244, 198, 88), display="anton", serif="playfair_bi",
                       quote="playfair_i", hand="caveat_b", grain=7),
    "calcio": dict(ground="pitch", base=(30, 92, 50), ink=CREAM, accent=(246, 196, 60), display="anton", serif="playfair_bi",
                   quote="playfair_i", hand="caveat_b", grain=6),
    "sport": dict(ground="court", base=(176, 84, 48), ink=CREAM, accent=(228, 238, 82), display="anton", serif="playfair_bi",
                  quote="playfair_i", hand="caveat_b", grain=6),
    "storia": dict(ground="paper", base=(234, 223, 199), ink=(40, 33, 28), accent=(152, 36, 32), display="playfair_black",
                   serif="playfair_bi", quote="elite", hand="caveat_b", grain=9),
    "scienza": dict(ground="blueprint", base=(20, 46, 80), ink=CREAM, accent=(126, 214, 232), display="anton", serif="playfair_bi",
                    quote="courier", hand="caveat_b", grain=6),
    "musica": dict(ground="vinyl", base=(20, 19, 24), ink=CREAM, accent=(240, 128, 76), display="anton", serif="playfair_bi",
                   quote="playfair_i", hand="caveat_b", grain=7),
    "arte": dict(ground="canvas", base=(233, 223, 204), ink=(42, 35, 30), accent=(168, 62, 48), display="playfair_black",
                 serif="playfair_bi", quote="playfair_i", hand="caveat_b", grain=8),
    "impresa": dict(ground="slate", base=(32, 39, 48), ink=CREAM, accent=(242, 193, 78), display="anton", serif="playfair_bi",
                    quote="courier", hand="caveat_b", grain=6),
}


# ------------------------------------------------------------------ grounds --
def _noise(rng, w, h, scale):
    n = rng.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
    return np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255.0


def make_ground(theme, w, h, seed=1):
    th = THEMES[theme]
    rng = np.random.default_rng(seed)
    base = np.array(th["base"], np.float32)
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    kind = th["ground"]
    if kind == "stage":
        folds = 0.5 + 0.5 * np.sin(x / w * 2 * np.pi * 6.5 + np.sin(y / h * 2.6) * 0.9)
        folds = folds ** 1.7
        spot = np.exp(-(((x - w * 0.5) / (w * 0.62)) ** 2 + ((y - h * 0.30) / (h * 0.52)) ** 2))
        img = base * (0.50 + 0.50 * folds[..., None]) * (0.42 + 0.95 * spot[..., None])
        img += (_noise(rng, w, h, 3)[..., None] - 0.5) * 10
    elif kind == "court":
        n1, n2 = _noise(rng, w, h, 2), _noise(rng, w, h, 40)
        img = base * (0.86 + 0.10 * n1[..., None] + 0.12 * n2[..., None])
        vig = np.clip(1 - (((x - w / 2) / w) ** 2 + ((y - h / 2) / h) ** 2) * 0.9, 0.55, 1)
        img *= vig[..., None]
    elif kind == "pitch":
        stripe = ((x // 135).astype(int) % 2).astype(np.float32)
        img = base * (0.88 + 0.12 * stripe[..., None] + 0.06 * _noise(rng, w, h, 3)[..., None])
        vig = np.clip(1 - (((x - w / 2) / w) ** 2 + ((y - h / 2) / h) ** 2) * 0.9, 0.55, 1)
        img *= vig[..., None]
        r = np.hypot(x - w / 2, y - h * 0.5)
        ring = (np.abs(r - w * 0.36) < 3.5) | (np.abs(y - h * 0.5) < 3.5)
        img = img * (1 - 0.35 * ring[..., None]) + ring[..., None] * 0.35 * np.array([235, 240, 235], np.float32)
    elif kind == "paper":
        n1, n2, n3 = _noise(rng, w, h, 2), _noise(rng, w, h, 30), _noise(rng, w, h, 140)
        img = base * (0.93 + 0.05 * n1[..., None] + 0.06 * n2[..., None] + 0.05 * n3[..., None])
        vig = np.clip(1 - (((x - w / 2) / w) ** 2 + ((y - h / 2) / h) ** 2) * 0.55, 0.7, 1)
        img *= vig[..., None]
    elif kind == "blueprint":
        img = base * (0.92 + 0.10 * _noise(rng, w, h, 60)[..., None])
        grid = ((x % 48) < 2) | ((y % 48) < 2)
        big = ((x % 240) < 3) | ((y % 240) < 3)
        img = img + grid[..., None] * 14 + big[..., None] * 22
    elif kind == "vinyl":
        r = np.hypot(x - w * 0.5, y - h * 1.02)
        groove = 0.5 + 0.5 * np.sin(r * 0.9)
        glow = np.exp(-(((x - w * 0.5) / (w * 0.7)) ** 2 + ((y - h * 0.25) / (h * 0.5)) ** 2))
        img = base * (0.9 + 0.12 * groove[..., None]) + glow[..., None] * np.array([46, 30, 22], np.float32)
    elif kind == "canvas":
        weave = 0.5 + 0.25 * np.sin(x * 1.3) + 0.25 * np.sin(y * 1.3)
        img = base * (0.92 + 0.05 * weave[..., None] + 0.06 * _noise(rng, w, h, 50)[..., None])
        vig = np.clip(1 - (((x - w / 2) / w) ** 2 + ((y - h / 2) / h) ** 2) * 0.5, 0.72, 1)
        img *= vig[..., None]
    else:  # slate
        diag = ((x + y) % 26) < 2
        img = base * (0.9 + 0.2 * (1 - y / h)[..., None]) + diag[..., None] * 6
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))


def cam(img, z=1.0, cx=0.5, cy=0.5):
    """Camera on a ground or composite that is 160 px bigger than the frame: z = 1 shows the centre at 1:1."""
    W, H = img.size
    cw, ch = OW / z, OH / z
    x0, y0 = (W - cw) * cx, (H - ch) * cy
    if abs(z - 1.0) < 1e-4 and cx == 0.5 and cy == 0.5:
        return img.crop((int(x0), int(y0), int(x0) + OW, int(y0) + OH))
    return img.resize((OW, OH), Image.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))


def label_dark(text, accent, sub, ink):
    """Series label for light grounds (paper, canvas): ink text instead of cream."""
    im = Image.new("RGBA", (900, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 14
    d.rounded_rectangle([x - 6, 22, x + 16, 42], 5, fill=accent)
    x += 30
    x = rk.tracked(d, (x, 15), text, font("inter_bold", 28), ink + (255,), 5)
    rk.tracked(d, (x + 14, 15), "·  " + sub, font("inter_semibold", 28), ink + (200,), 3)
    return im


def lum(rgb):
    return 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]


# ------------------------------------------------------------------ helpers --
def fit_font(name, text, maxw, start, minimum=40):
    s = start
    while s > minimum and font(name, s).getlength(text) > maxw:
        s -= 4
    return font(name, s)


def ease_out_back(x, k=1.6):
    x = min(max(x, 0.0), 1.0) - 1
    return 1 + (k + 1) * x ** 3 + k * x ** 2


def cover(img, w, h):
    k = max(w / img.width, h / img.height)
    im = img.resize((max(w, int(img.width * k + 0.5)), max(h, int(img.height * k + 0.5))), Image.LANCZOS)
    return im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))


def is_bw(img):
    a = np.asarray(img.convert("RGB").resize((64, 64)), np.float32)
    return float(np.mean(np.max(a, axis=2) - np.min(a, axis=2))) < 12


def archival(img):
    """Black-and-white photos: a touch of warm tone, gentle contrast."""
    g = ImageOps.autocontrast(img.convert("L"), cutoff=1)
    return ImageOps.colorize(g, (24, 20, 18), (246, 238, 222), mid=(132, 122, 108))


def print_layer(img, maxw, maxh, angle, border=18, bottom=None):
    """A photo as a printed photograph: paper border, slight rotation, soft shadow (RGBA)."""
    k = min(maxw / img.width, maxh / img.height)
    ph = img.resize((max(1, int(img.width * k)), max(1, int(img.height * k))), Image.LANCZOS)
    b2 = border if bottom is None else bottom
    card = Image.new("RGBA", (ph.width + 2 * border, ph.height + border + b2), (250, 247, 240, 255))
    card.paste(ph, (border, border))
    card = card.rotate(angle, resample=Image.BICUBIC, expand=True)
    pad = Image.new("RGBA", (card.width + 100, card.height + 100), (0, 0, 0, 0))
    pad.alpha_composite(card, (50, 50))
    return rk.shadowed(pad, blur=22, alpha=150, offset=(0, 14), color=(5, 5, 8))


def chip(text, fnt, fg=INK, bg=CREAM, padx=26, h=64, alpha=246):
    tw = fnt.getlength(text)
    im = Image.new("RGBA", (int(tw + 2 * padx + 30), h + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([15, 15, 15 + tw + 2 * padx, 15 + h], h // 2, fill=bg + (alpha,))
    d.text((15 + padx + tw / 2, 15 + h / 2 + 1), text, font=fnt, fill=fg + (255,), anchor="mm")
    return rk.shadowed(im, blur=8, alpha=110, offset=(0, 3))


# ------------------------------------------------------------------ sound --
def _env(n, a, r):
    e = np.ones(n, np.float32)
    na, nr = max(1, int(a * n)), max(1, int(r * n))
    e[:na] = np.linspace(0, 1, na) ** 2
    e[-nr:] = np.linspace(1, 0, nr) ** 2
    return e


def _band(x, lo, hi):
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x)).astype(np.float32)


def sfx(kind, rng):
    if kind == "whoosh":
        n = int(0.42 * SR)
        lo, hi = _band(rng.standard_normal(n), 250, 1400), _band(rng.standard_normal(n), 1400, 5200)
        mix = np.linspace(0, 1, n) ** 1.5
        s = lo * (1 - mix) + hi * mix * 0.7
        return s / (np.abs(s).max() + 1e-9) * _env(n, 0.65, 0.35) * 0.45
    if kind == "pop":
        n = int(0.10 * SR)
        t = np.arange(n) / SR
        f = 820 * np.exp(-t * 26) + 260
        s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 38)
        return s.astype(np.float32) * 0.5
    if kind == "tick":
        n = int(0.025 * SR)
        s = _band(rng.standard_normal(n), 2500, 9000) * np.exp(-np.arange(n) / SR * 260)
        return s / (np.abs(s).max() + 1e-9) * 0.22
    if kind == "type":
        n = int(0.06 * SR)
        t = np.arange(n) / SR
        s = _band(rng.standard_normal(n), 1200, 6000) * np.exp(-t * 140) + np.sin(2 * np.pi * 140 * t) * np.exp(-t * 60) * 0.4
        return (s / (np.abs(s).max() + 1e-9) * 0.30).astype(np.float32)
    if kind == "shutter":
        a, b = sfx("tick", rng) * 1.6, sfx("tick", rng) * 1.2
        s = np.zeros(int(0.12 * SR), np.float32)
        s[:len(a)] += a
        s[int(0.055 * SR):int(0.055 * SR) + len(b)] += b
        return s
    if kind == "ding":
        n = int(0.7 * SR)
        t = np.arange(n) / SR
        s = (np.sin(2 * np.pi * 1318 * t) + 0.4 * np.sin(2 * np.pi * 2636 * t)) * np.exp(-t * 6)
        return (s * 0.16).astype(np.float32)
    if kind == "thud":
        n = int(0.25 * SR)
        t = np.arange(n) / SR
        s = np.sin(2 * np.pi * (90 * np.exp(-t * 8) + 40) * t) * np.exp(-t * 16)
        return (s * 0.55).astype(np.float32)
    raise KeyError(kind)


# ------------------------------------------------------------------ the reel --
def box_text(text, size, accent, upper=False, maxw=920):
    """Riquadro scuro con testo chiaro (scritta d'apertura e domanda finale)."""
    f = font("inter_bold", size)
    words = (text.upper() if upper else text).split()
    lines, cur = [], ""
    for w in words:
        c = (cur + " " + w).strip()
        if f.getlength(c) > maxw - 70 and cur:
            lines.append(cur)
            cur = w
        else:
            cur = c
    if cur:
        lines.append(cur)
    lh = int(size * 1.22)
    W = int(max(f.getlength(x) for x in lines)) + 70
    H = lh * len(lines) + 46
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 24, fill=INK + (236,))
    d.rounded_rectangle([0, 16, 8, H - 16], 4, fill=tuple(accent) + (255,))
    for i, x in enumerate(lines):
        d.text((W / 2 + 4, 23 + i * lh + size * 0.93), x, font=f, fill=CREAM + (255,), anchor="ms")
    return im


class Storia:
    VO = 0.7
    TAIL = 0.35        # linee guida del 12 novembre: dopo l'ultima parola al massimo 3 secondi (0,35 + 2,3)
    END = 2.3

    def __init__(self, slug):
        self.slug = slug
        self.m = json.load(open(f"{V2}/material/{slug}.json"))
        self.area = self.m["area"]
        k = KIT[self.area]
        self.account = k["title"]
        self.accent = ds.hex2rgb(k["color"])
        self.th = THEMES[self.m["theme"]]
        self.rng = np.random.default_rng(abs(hash(slug)) % 2 ** 31)
        words = [w for w in json.load(open(self.m["words_file"]))["words"] if w.get("type", "word") == "word"]
        self.tl = Timeline(words, self.VO)
        self.t_voice_end = self.tl.end(len(words) - 1)
        self.t_end = self.t_voice_end + self.TAIL
        # linee guida: reel VIP di almeno 50 s, coda dopo l'ultima parola al massimo 3 s: se manca poco, il cartello finale si allunga
        self.dur = self.t_end + min(3.0 - self.TAIL, max(self.END, 50.15 - self.t_end))
        self.lab, self.lab_pos = rk.label("I VIP DEL QUARTIERE", GOLD, sub=self.area)
        self.light = lum(THEMES[self.m["theme"]]["base"]) > 150
        self.lab_dark = label_dark("I VIP DEL QUARTIERE", self.accent, self.area, THEMES[self.m["theme"]]["ink"]) if self.light else None
        self.endcard = ds.end_card(self.account, "I VIP del quartiere", self.m["sources_line"], ai_line=AI_LINE)
        hk, q = self.m.get("hook"), self.m.get("question")
        self.hook = box_text(hk["text"], hk.get("size", 62), self.accent, upper=True) if hk else None   # quartiere e promessa nei primi 2 s
        self.hook_dur = hk.get("dur", 2.8) if hk else 0.0
        self.question = box_text(q["text"], q.get("size", 52), self.accent) if q else None            # domanda finale, detta e scritta
        self.ground = make_ground(self.m["theme"], OW + 160, OH + 160, seed=3)
        self.events = []          # (time, sfx kind, gain dB)
        gw = np.random.default_rng(5)
        self.grain = [np.repeat(np.repeat((gw.standard_normal((OH // 2, OW // 2)) * self.th["grain"]).astype(np.int16), 2, 0), 2, 1)[..., None]
                      for _ in range(6)]
        self.setup()

    # ---------------------------------------------------------------- timing
    def cue_t(self, c, lead=0.25):
        c = c if isinstance(c, list) else [c, 1]
        return self.tl.at(c[0], c[1], lead=lead)

    def sound(self, t, kind, db=0.0):
        self.events.append((t, kind, db))

    def setup(self):
        self.t_name = self.cue_t(self.m["namecard"]["cue"], 0.15)
        self.beats = []
        for i, b in enumerate(self.m["beats"]):
            b = dict(b)
            b["t0"] = 0.0 if i == 0 else self.cue_t(b["cue"], b.get("lead", 0.25))
            self.beats.append(b)
        for i, b in enumerate(self.beats):
            b["t1"] = self.beats[i + 1]["t0"] if i + 1 < len(self.beats) else self.t_end
            if b["t1"] - b["t0"] < 1.2:
                print(f"  attenzione: scena {i} ({b['kind']}) dura solo {b['t1'] - b['t0']:.2f} s", flush=True)
            getattr(self, "prep_" + b["kind"])(b)
            if i > 0:
                tr = b.get("in", "fade")
                if tr in ("push", "zoom", "wipe"):
                    self.sound(b["t0"] - 0.08, "whoosh", -4)
        nc = self.m["namecard"]
        self.namecard = self.make_namecard(nc["title"], nc["sub"])
        cur = self.m.get("curious")
        self.t_cur = self.cue_t(cur["cue"], 0.2) if cur else None
        self.cur_chip = rk.pill(cur.get("text", "IL FATTO CURIOSO") if cur else "", font("inter_bold", 30), fg=INK, bg=GOLD,
                                bg_alpha=255, tracking=3) if cur else None
        self.subs = Subtitles(self.tl, y=1470, size=50, maxc=30)
        q = self.m.get("question")
        self.t_q = (self.cue_t(q["cue"], 0.1) if q.get("cue") else self.t_voice_end - 2.5) if q else None

    def make_namecard(self, title, sub):
        st, ss = 104, 36
        while st > 60 and font("anton", st).getlength(title) > OW - 240:
            st -= 4
        while ss > 26 and font("inter_semibold", ss).getlength(sub) > OW - 240:
            ss -= 2
        ft, fs = font("anton", st), font("inter_semibold", ss)
        w = int(min(max(ft.getlength(title), fs.getlength(sub)) + 120, OW - 100))
        h = 200
        im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([20, 20, 20 + w, 20 + h], 24, fill=CREAM + (250,))
        d.rectangle([20, 20, 38, 20 + h], fill=self.accent + (255,))
        d.text((20 + 62, 20 + 118), title, font=ft, fill=INK + (255,), anchor="ls")
        d.text((20 + 64, 20 + 170), sub, font=fs, fill=(88, 94, 104, 255), anchor="ls")
        return rk.shadowed(im, blur=12, alpha=120, offset=(0, 5))

    def credit_layer(self, text):
        f = font("inter_medium", 24)
        maxw = OW - 120
        lines = rk.wrap(ImageDraw.Draw(Image.new("RGBA", (8, 8))), text, f, maxw) if f.getlength(text) > maxw else [text]
        w = int(max(f.getlength(x) for x in lines)) + 30
        im = Image.new("RGBA", (w, 14 + 30 * len(lines)), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for i, ln in enumerate(lines):
            d.text((w - 10, 30 + 30 * i), ln, font=f, fill=CREAM + (230,), anchor="rs")
        return rk.shadowed(im, blur=5, alpha=180, offset=(0, 2))

    def load_pic(self, p, bw=None):
        img = Image.open(p["file"]).convert("RGB")
        if bw is True or (bw is None and is_bw(img)):
            img = archival(img)
        return img

    def bg_from(self, img, blur=26, dark=0.42):
        bg = cover(img, OW + 160, OH + 160)
        if blur:
            bg = bg.filter(ImageFilter.GaussianBlur(blur))
        return Image.blend(Image.new("RGB", bg.size, (8, 8, 10)), bg, dark)

    # ---------------------------------------------------------------- map
    def prep_map(self, b):
        b["nopin"] = b.get("pin", True) is False
        sm = maps.StreetMap(b["lat"], b["lon"], b.get("half_km", 0.6), 2400, self.accent, f"v2_{self.slug}_{b['t0']:.1f}")
        img = sm.img.convert("RGB")
        if b.get("streets"):
            d = ImageDraw.Draw(img)
            for pts in sm.street_names(set(b["streets"])):
                if len(pts) >= 2:
                    d.line(pts, fill=GOLD, width=16, joint="curve")
        b["img"] = rk.grade(img, sat=0.95, bright=0.9)
        b["pin"] = sm.xy(b["lat"], b["lon"])
        b["chip"] = chip(b["label"], font("inter_bold", 34))
        b["credit"] = self.credit_layer("Mappa © OpenStreetMap")
        self.sound(b["t0"] + 0.55, "pop", -6)
        if b["nopin"]:
            # follow the highlighted street instead of a point
            b["pin"] = (b["img"].width / 2, b["img"].height / 2)

    def draw_map(self, b, t):
        lt = t - b["t0"]
        W = b["img"].width
        zi = rk.ease_io(min(1.0, lt / 1.6))
        cw = min(W / (1.45 + 1.05 * zi + 0.04 * max(0.0, lt - 1.6)), W * OW / OH * 0.999)
        ch = cw * OH / OW
        cx = min(max(b["pin"][0], cw / 2), W - cw / 2)
        cy = min(max(b["pin"][1] + ch * 0.06, ch / 2), W - ch / 2)
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        fr = b["img"].resize((OW, OH), Image.BICUBIC, box=box)
        px = (b["pin"][0] - box[0]) / cw * OW
        py = (b["pin"][1] - box[1]) / ch * OH
        if b["nopin"]:
            a = smooth((lt - 0.5) / 0.35)
            rk.paste_layer(fr, b["chip"], (OW / 2 - b["chip"].width / 2, OH * 0.40), a, dy=(1 - a) * 20)
            return fr
        drop = ease_out_back(min(1.0, max(0.0, (lt - 0.35) / 0.4)), 2.2)
        lay = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        if lt > 0.35:
            yy = py - (1 - drop) * 260
            if lt > 0.75:
                r = 22 + ((lt - 0.75) % 1.4) / 1.4 * 70
                al = int(150 * (1 - ((lt - 0.75) % 1.4) / 1.4))
                d.ellipse([px - r, py - r, px + r, py + r], outline=GOLD + (al,), width=6)
            d.ellipse([px - 20, yy - 20, px + 20, yy + 20], fill=GOLD + (255,), outline=INK + (255,), width=5)
        fr.paste(lay.convert("RGB"), (0, 0), lay.getchannel("A"))
        rk.paste_layer(fr, b["chip"], (px - b["chip"].width / 2, py - 120), smooth((lt - 0.7) / 0.35), dy=(1 - smooth((lt - 0.7) / 0.35)) * 20)
        return fr

    # ---------------------------------------------------------------- photo
    def prep_photo(self, b):
        p = self.m["pics"][str(b["pic"])]
        img = self.load_pic(p, b.get("bw"))
        k = max(OW * 1.28 / img.width, OH * 1.28 / img.height)
        if k > 1:
            img = img.resize((int(img.width * k), int(img.height * k)), Image.LANCZOS)
        b["img"] = rk.grade(img, sat=0.94, contrast=1.04, bright=0.97)
        b["credit"] = self.credit_layer(p["credit"])
        if b.get("tag"):
            b["tagl"] = chip(b["tag"], font("inter_bold", 32))

    def draw_photo(self, b, t):
        lt = t - b["t0"]
        p = min(1.0, lt / max(1.0, b["t1"] - b["t0"] + XF))
        z0, z1 = b.get("zoom", (1.0, 1.12))
        fx0, fy0 = b.get("from", (0.5, 0.5))
        fx1, fy1 = b.get("to", (fx0, fy0))
        q = rk.ease_io(p)
        fr = rk.view(b["img"], fx0 + (fx1 - fx0) * q, fy0 + (fy1 - fy0) * q, z0 + (z1 - z0) * q)
        if b.get("tagl") is not None:
            a = smooth((lt - 0.5) / 0.35)
            rk.paste_layer(fr, b["tagl"], (OW / 2 - b["tagl"].width / 2, b.get("tag_y", 560)), a, dy=(1 - a) * 16)
        return fr

    # ---------------------------------------------------------------- print
    def prep_print(self, b):
        p = self.m["pics"][str(b["pic"])]
        img = self.load_pic(p, b.get("bw"))
        b["bg"] = self.bg_from(img) if b.get("bg", "blur") == "blur" else self.ground
        ang = b.get("angle", float(self.rng.uniform(-2.6, 2.6)))
        cap = b.get("caption")
        named = b["t0"] - 0.5 <= self.t_name < b["t1"]      # the name card sits on the top left: keep the print below it
        b.setdefault("y", 1010 if named else 900)
        mw, mh = b.get("w", 820 if named else 860), b.get("h", 700 if named else 860)
        bottom = None
        if cap:
            # handwritten caption on the bottom margin: it must fit the width of the print (one line, or two)
            aw = img.width * min(mw / img.width, mh / img.height) - 16
            f = fit_font(self.th["hand"], cap, aw, 58, minimum=42)
            lines = [cap]
            if f.getlength(cap) > aw:
                f = fit_font(self.th["hand"], cap, aw * 2 - 60, 50, minimum=34)
                lines = rk.wrap(ImageDraw.Draw(Image.new("RGBA", (8, 8))), cap, f, aw)
                while len(lines) > 2 and f.size > 30:
                    f = font(self.th["hand"], f.size - 3)
                    lines = rk.wrap(ImageDraw.Draw(Image.new("RGBA", (8, 8))), cap, f, aw)
            lh = int(f.size * 1.15)
            bottom = 96 if len(lines) == 1 else 40 + lh * len(lines)
            cw = int(max(f.getlength(x) for x in lines)) + 40
            cl = Image.new("RGBA", (cw, 30 + lh * len(lines)), (0, 0, 0, 0))
            dd = ImageDraw.Draw(cl)
            for i, ln in enumerate(lines):
                dd.text((cw / 2, 12 + f.size + i * lh), ln, font=f, fill=(40, 36, 34, 255), anchor="ms")
            b["cap"] = cl.rotate(ang, resample=Image.BICUBIC, expand=True)
        b["bottom"] = bottom or 96
        b["pl"] = print_layer(img, mw, mh, ang, bottom=bottom)
        b["pos"] = (OW / 2 - b["pl"].width / 2 + b.get("dx", 0), b.get("y", 960) - b["pl"].height / 2)
        comp = b["bg"].copy()
        comp.paste(b["pl"], (int(b["pos"][0] + 80), int(b["pos"][1] + 80)), b["pl"])
        if cap:
            comp.paste(b["cap"], (int(OW / 2 - b["cap"].width / 2 + 80 + b.get("dx", 0)),
                                  int(b["pos"][1] + b["pl"].height - 50 - b["bottom"] + 80 + (b["bottom"] - b["cap"].height) / 2 + 6)), b["cap"])
        b["comp"] = comp
        b["credit"] = self.credit_layer(p["credit"])
        self.sound(b["t0"] + 0.12, "shutter", -8)

    def draw_print(self, b, t):
        lt = t - b["t0"]
        p = min(1.0, lt / max(1.0, b["t1"] - b["t0"] + XF))
        if lt >= 0.65:
            return cam(b["comp"], 1.0 + 0.045 * rk.ease_io(p))
        fr = cam(b["bg"], 1.0)
        e = ease_out_back(lt / 0.65, 1.3)
        s = 1.18 - 0.18 * e
        pl = b["pl"]
        pw, ph = int(pl.width * s), int(pl.height * s)
        layer = pl.resize((pw, ph), Image.BILINEAR)
        x = b["pos"][0] + pl.width / 2 - pw / 2
        y = b["pos"][1] + pl.height / 2 - ph / 2 - (1 - e) * 40
        rk.paste_layer(fr, layer, (x, y), smooth(lt / 0.2))
        return fr

    # ---------------------------------------------------------------- duo
    def prep_duo(self, b):
        b["items"] = []
        for k, it in enumerate(b["pics"]):
            p = self.m["pics"][str(it["pic"])]
            img = self.load_pic(p, it.get("bw"))
            ang = it.get("angle", -3.2 if k == 0 else 2.8)
            pl = print_layer(img, it.get("w", 660), it.get("h", 640), ang)
            cx, cy = it.get("at", (340, 700) if k == 0 else (740, 1110))
            name = chip(it["name"], font("inter_bold", 34))
            t_in = b["t0"] if k == 0 else self.cue_t(it["cue"], 0.2)
            b["items"].append(dict(pl=pl, pos=(cx - pl.width / 2, cy - pl.height / 2), name=name, cy=cy, cx=cx, t_in=t_in,
                                   credit=p["credit"]))
            self.sound(t_in + 0.1, "shutter", -9)
        b["bgimg"] = self.ground
        b["credit"] = self.credit_layer(" · ".join(dict.fromkeys(i["credit"] for i in b["items"])))

    def draw_duo(self, b, t):
        fr = cam(b["bgimg"], 1.0 + 0.03 * smooth((t - b["t0"]) / 6))
        for it in b["items"]:
            lt = t - it["t_in"]
            if lt < 0:
                continue
            e = ease_out_back(min(1.0, lt / 0.55), 1.3)
            s = 1.16 - 0.16 * e
            pl = it["pl"]
            layer = pl.resize((int(pl.width * s), int(pl.height * s)), Image.BILINEAR) if s != 1 else pl
            x = it["pos"][0] + pl.width / 2 - layer.width / 2
            y = it["pos"][1] + pl.height / 2 - layer.height / 2 - (1 - e) * 30
            rk.paste_layer(fr, layer, (x, y), smooth(lt / 0.2))
        for it in b["items"]:          # names on top of every print
            lt = t - it["t_in"]
            a = smooth((lt - 0.45) / 0.3)
            if a > 0:
                rk.paste_layer(fr, it["name"], (it["cx"] - it["name"].width / 2, it["pos"][1] + it["pl"].height - 70), a, dy=(1 - a) * 14)
        return fr

    def sharp_bg(self, b):
        """«sharp»: foto di sfondo nitida (solo scurita) con credito a schermo; «tag»: nome del luogo (16 nov, revisione)."""
        if b.get("pic") and b.get("sharp"):
            p = self.m["pics"][str(b["pic"])]
            b["bgimg"] = self.bg_from(self.load_pic(p), blur=0, dark=b.get("dark", 0.6))
            b["credit"] = self.credit_layer(p["credit"])
        b["tagl"] = chip(b["tag"], font("inter_bold", 32)) if b.get("tag") else None

    def draw_tag(self, fr, b, t):
        if b.get("tagl") is not None:
            a = smooth((t - b["t0"] - 0.5) / 0.35)
            rk.paste_layer(fr, b["tagl"], (OW / 2 - b["tagl"].width / 2, b.get("tag_y", 330)), a, dy=(1 - a) * 16)

    # ---------------------------------------------------------------- quote
    def prep_quote(self, b):
        th = self.th
        paper = b.get("paper", th["ground"] in ("paper", "canvas"))
        b["bgimg"] = self.ground if not b.get("pic") else self.bg_from(self.load_pic(self.m["pics"][str(b["pic"])]), dark=0.3)
        self.sharp_bg(b)
        b["ink"] = th["ink"] if b["bgimg"] is self.ground else CREAM
        fname = b.get("font", th["quote"])
        text = b["text"]
        size = b.get("size", 76)
        maxw = 880
        tmp = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        while True:
            f = font(fname, size)
            lines = rk.wrap(tmp, text, f, maxw)
            asc, desc = f.getmetrics()
            lh = int((asc + desc) * 1.18)
            if len(lines) * lh < 820 or size <= 40:
                break
            size -= 4
        b["f"], b["lh"] = f, lh
        # word boxes, line by line, centred
        boxes = []
        y0 = b.get("y", 960) - len(lines) * lh / 2 + asc
        for li, ln in enumerate(lines):
            ws = ln.split(" ")
            tw = f.getlength(ln)
            x = OW / 2 - tw / 2
            for w in ws:
                boxes.append([w, x, y0 + li * lh])
                x += f.getlength(w + " ")
        b["boxes"], b["fname"] = boxes, fname
        # reveal times: follow the voice when the quote is read aloud, else a steady typing pace
        times = []
        if b.get("sync", True):
            i = self.tl.idx(*(b["cue"] if isinstance(b["cue"], list) else [b["cue"], 1]))
            j = i
            for w, _, _ in boxes:
                k = next((jj for jj in range(j, min(j + 6, len(self.tl.words))) if clean(self.tl.words[jj]["text"]) == clean(w)), None)
                if k is not None:
                    times.append(self.tl.start(k))
                    j = k + 1
                else:
                    times.append(None)
            last = b["t0"] + 0.2
            for n, tt in enumerate(times):
                if tt is None:
                    nxt = next((x for x in times[n + 1:] if x is not None), last + 0.25)
                    times[n] = last + min(0.25, max(0.05, (nxt - last) / 2))
                last = times[n]
        else:
            start = b["t0"] + 0.35
            times = [start + n * b.get("pace", 0.16) for n in range(len(boxes))]
        b["times"] = times
        if fname in ("elite", "courier", "courier_b"):
            for tt in times:
                self.sound(tt, "type", -10)
        if b.get("portrait"):
            pp = self.m["pics"][str(b["portrait"])]
            b["port"] = print_layer(self.load_pic(pp, None), 470, 560, b.get("angle", -2.0))
            b["credit"] = self.credit_layer(pp["credit"])
            self.sound(b["t0"] + 0.1, "shutter", -9)
        who = b.get("who", "")
        b["who"] = text_block(who, font("inter_semibold", 34), (b["ink"] if paper else CREAM) + (230,), 860, align="center") if who else None
        b["mark"] = font(th["serif"], 330)

    def draw_quote(self, b, t):
        lt = t - b["t0"]
        fr = cam(b["bgimg"], 1.0 + 0.03 * smooth(lt / 8))
        if b.get("port") is not None:
            pl = b["port"]
            e = ease_out_back(min(1.0, lt / 0.55), 1.3)
            sc = 1.14 - 0.14 * e
            layer = pl.resize((int(pl.width * sc), int(pl.height * sc)), Image.BILINEAR) if sc > 1.001 else pl
            rk.paste_layer(fr, layer, (OW / 2 - layer.width / 2, b.get("port_y", 620) - layer.height / 2 - (1 - e) * 30), smooth(lt / 0.2))
        d = ImageDraw.Draw(fr, "RGBA")
        ma = smooth(lt / 0.4)
        if not b["text"].lstrip().startswith("«"):
            d.text((92, b["boxes"][0][2] - 150), "«", font=b["mark"], fill=self.th["accent"] + (int(235 * ma),), anchor="ls")
        last_x = None
        for (w, x, y), tt in zip(b["boxes"], b["times"]):
            a = smooth((t - tt) / 0.12)
            if a <= 0:
                continue
            d.text((x, y), w, font=b["f"], fill=b["ink"] + (int(255 * a),), anchor="ls")
            last_x = (x + b["f"].getlength(w) + 6, y)
        if last_x and b["fname"] == "elite" and (int(lt * 2.4) % 2 == 0) and t < b["times"][-1] + 0.6:
            d.rectangle([last_x[0], last_x[1] - b["f"].size * 0.75, last_x[0] + 6, last_x[1] + 6], fill=self.th["accent"] + (220,))
        if b["who"] is not None:
            a = smooth((t - b["times"][-1] - 0.25) / 0.4)
            rk.paste_layer(fr, b["who"], (OW / 2 - b["who"].width / 2, b["boxes"][-1][2] + 70), a, dy=(1 - a) * 12)
        self.draw_tag(fr, b, t)
        return fr

    # ---------------------------------------------------------------- kinetic
    def prep_kinetic(self, b):
        th = self.th
        b["bgimg"] = self.ground if not b.get("pic") else self.bg_from(self.load_pic(self.m["pics"][str(b["pic"])]), dark=0.34)
        self.sharp_bg(b)
        lines = []
        n = len(b["lines"])
        sizes = []
        for k, ln in enumerate(b["lines"]):
            f = fit_font(ln.get("font", th["display"]), ln["text"], ln.get("maxw", 940), ln.get("size", 210))
            sizes.append(f)
        asc = [f.getmetrics()[0] + f.getmetrics()[1] for f in sizes]
        total = sum(int(a * 1.02) for a in asc)
        y = b.get("y", 900) - total / 2
        for k, (ln, f) in enumerate(zip(b["lines"], sizes)):
            col = ln.get("color")
            col = th["accent"] if col == "accent" or (col is None and k % 2 == 1) else (th["ink"] if b["bgimg"] is self.ground else CREAM)
            w = int(f.getlength(ln["text"])) + 60
            h = asc[k] + 40
            im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
            ImageDraw.Draw(im).text((30, 20), ln["text"], font=f, fill=col + (255,), anchor="la")
            im = im.rotate(ln.get("rot", float(self.rng.uniform(-2.5, 2.5))), resample=Image.BICUBIC, expand=True)
            if b["bgimg"] is not self.ground or lum(col) > 140:
                im = rk.shadowed(im, blur=10, alpha=120, offset=(0, 6))
            t_in = b["t0"] + 0.05 if k == 0 and ln.get("cue") is None else self.cue_t(ln["cue"], 0.05)
            t_strike = self.cue_t(ln["strike_cue"], 0.05) if ln.get("strike_cue") else None
            lines.append(dict(im=im, y=y, t_in=t_in, t_strike=t_strike, tw=f.getlength(ln["text"]), h=asc[k]))
            self.sound(t_in, "pop", -7)
            if t_strike is not None:
                self.sound(t_strike, "whoosh", -12)
            y += int(asc[k] * 1.02)
        b["lines_l"] = lines

    def draw_kinetic(self, b, t):
        fr = cam(b["bgimg"], 1.0 + 0.04 * smooth((t - b["t0"]) / 5))
        for ln in b["lines_l"]:
            lt = t - ln["t_in"]
            if lt < 0:
                continue
            e = rk.ease_out(min(1.0, lt / 0.22), 3)
            s = 1.55 - 0.55 * e
            im = ln["im"]
            layer = im.resize((int(im.width * s), int(im.height * s)), Image.BILINEAR) if s > 1.001 else im
            rk.paste_layer(fr, layer, (OW / 2 - layer.width / 2, ln["y"] + im.height / 2 - layer.height / 2), smooth(lt / 0.08))
            if ln["t_strike"] is not None and t > ln["t_strike"]:
                q = rk.ease_out(min(1.0, (t - ln["t_strike"]) / 0.3), 2)
                x0 = OW / 2 - ln["tw"] / 2 - 20
                yy = ln["y"] + im.height / 2
                ImageDraw.Draw(fr).line([(x0, yy + 6), (x0 + (ln["tw"] + 40) * q, yy - 6)], fill=self.th["accent"], width=18)
        self.draw_tag(fr, b, t)
        return fr

    # ---------------------------------------------------------------- counter
    def prep_counter(self, b):
        b["bgimg"] = self.ground
        self.t_count = None
        t_c = b["t0"] + b.get("delay", 0.3)
        dur = b.get("count", 1.3)
        b["tc"], b["dc"] = t_c, dur
        k = 0
        while k * 0.07 < dur:
            self.sound(t_c + k * 0.07, "tick", -12)
            k += 1
        self.sound(t_c + dur, "thud", -6)
        ink = self.th["ink"]
        b["top"] = text_block(b.get("above", ""), font(self.th["serif"], 70), ink + (255,), 900, align="center") if b.get("above") else None
        b["bot"] = text_block(b.get("below", ""), font(self.th["serif"], 64), ink + (255,), 900, align="center") if b.get("below") else None

    def draw_counter(self, b, t):
        lt = t - b["t0"]
        fr = cam(b["bgimg"], 1.0 + 0.03 * smooth(lt / 6))
        a, z = b["from"], b["to"]
        q = rk.ease_out(min(1.0, max(0.0, (t - b["tc"]) / b["dc"])), 3)
        v = a + (z - a) * q
        dec = b.get("dec", 0)

        def it_num(x):            # Italian style: 1.234 and 96,7
            if dec:
                return f"{x:,.{dec}f}".replace(",", "_").replace(".", ",").replace("_", ".")
            return f"{int(round(x)):,}".replace(",", ".")
        num = it_num(v)
        txt = b.get("fmt", "{n}").replace("{n}", num)
        f = fit_font(self.th["display"], b.get("fmt", "{n}").replace("{n}", it_num(z)), 960, b.get("size", 380))
        d = ImageDraw.Draw(fr, "RGBA")
        y = b.get("y", 960)
        col = self.th["accent"]
        d.text((OW / 2 + 4, y + 8), txt, font=f, fill=(0, 0, 0, 90), anchor="mm")
        d.text((OW / 2, y), txt, font=f, fill=col + (255,), anchor="mm")
        if b["top"] is not None:
            rk.paste_layer(fr, b["top"], (OW / 2 - b["top"].width / 2, y - f.size * 0.62 - b["top"].height), smooth(lt / 0.35))
        if b["bot"] is not None:
            a2 = smooth((t - b["tc"] - b["dc"] + 0.1) / 0.35)
            rk.paste_layer(fr, b["bot"], (OW / 2 - b["bot"].width / 2, y + f.size * 0.52), a2, dy=(1 - a2) * 16)
        return fr

    # ---------------------------------------------------------------- route
    def prep_route(self, b):
        stops = b["stops"]
        lats, lons = [s["lat"] for s in stops], [s["lon"] for s in stops]
        pad_lo = max(6.0, (max(lons) - min(lons)) * 0.35)
        pad_la = max(5.0, (max(lats) - min(lats)) * 0.45)
        wm = maps.WorldMap(min(lons) - pad_lo, max(lons) + pad_lo, max(-70, min(lats) - pad_la), min(78, max(lats) + pad_la),
                           b.get("px", 3000), self.accent, min_aspect=OH / OW * 1.06)
        b["wm"] = wm
        b["img"] = rk.grade(wm.img, sat=0.95, bright=0.95)
        b["pts"] = [wm.xy(s["lat"], s["lon"]) for s in stops]
        b["paths"] = [[wm.xy(la, lo) for la, lo in maps.great_circle((stops[i]["lat"], stops[i]["lon"]),
                                                                     (stops[i + 1]["lat"], stops[i + 1]["lon"]), 90)]
                      for i in range(len(stops) - 1)]
        b["arrive"] = [b["t0"] + 0.3] + [self.cue_t(s["cue"], 0.1) for s in stops[1:]]
        b["chips"] = [chip(s["label"], font("inter_bold", 36)) for s in stops]
        for ta in b["arrive"]:
            self.sound(ta, "pop", -6)
        xs, ys = [p[0] for p in b["pts"]], [p[1] for p in b["pts"]]
        cw = max((max(xs) - min(xs)) * 1.5, (max(ys) - min(ys)) * 1.5 * OW / OH, b["img"].width * 0.25)
        W, H = b["img"].size
        cw = min(cw, W, H * OW / OH)
        b["cam"] = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, cw)
        b["credit"] = self.credit_layer("Mappa: Natural Earth")

    def draw_route(self, b, t):
        lt = t - b["t0"]
        cx, cy, cw = b["cam"]
        W, H = b["img"].size
        cw = min(cw * (1.08 - 0.08 * rk.ease_io(min(1.0, lt / 6))), W, H * OW / OH)
        ch = cw * OH / OW
        cx = min(max(cx, cw / 2), W - cw / 2)
        cy = min(max(cy, ch / 2), H - ch / 2)
        box = (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)
        fr = b["img"].resize((OW, OH), Image.BICUBIC, box=box)
        sx, sy = OW / cw, OH / ch

        def P(p):
            return ((p[0] - box[0]) * sx, (p[1] - box[1]) * sy)
        d = ImageDraw.Draw(fr, "RGBA")
        for i, path in enumerate(b["paths"]):
            ta, tb = b["arrive"][i] + 0.2, b["arrive"][i + 1]
            if t <= ta:
                continue
            q = rk.ease_io(min(1.0, (t - ta) / max(0.4, tb - ta)))
            n = max(2, int(len(path) * q))
            pts = [P(p) for p in path[:n]]
            d.line(pts, fill=GOLD + (255,), width=9, joint="curve")
            if q < 1:
                hx, hy = pts[-1]
                d.ellipse([hx - 14, hy - 14, hx + 14, hy + 14], fill=CREAM + (255,), outline=INK + (255,), width=4)
        for i, (p, c) in enumerate(zip(b["pts"], b["chips"])):
            a = smooth((t - b["arrive"][i]) / 0.3)
            if a <= 0:
                continue
            x, y = P(p)
            d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=GOLD + (int(255 * a),), outline=INK + (int(255 * a),), width=4)
            above = b["stops"][i].get("below") is not True
            rk.paste_layer(fr, c, (x - c.width / 2, y - 100 if above else y + 20), a, dy=(1 - a) * 12)
        return fr

    # ---------------------------------------------------------------- checklist
    def prep_checklist(self, b):
        b["bgimg"] = self.ground
        th = self.th
        if b.get("head"):
            # the longest single word must fit the width (a long word cannot wrap)
            longest = max(b["head"].split(), key=lambda w_: font(th["display"], 100).getlength(w_))
            hf = fit_font(th["display"], longest, 930, b.get("head_size", 230))
            b["head"] = text_block(b["head"], hf, th["accent"] + (255,), 960, align="center")
        else:
            b["head"] = None
        b["rows"] = []
        for it in b["items"]:
            f = fit_font(th["display"], it["text"], 760, 92)
            t_in = self.cue_t(it["cue"], 0.1)
            b["rows"].append(dict(text=it["text"], f=f, t_in=t_in))
            self.sound(t_in + 0.25, "ding", -8)

    def draw_checklist(self, b, t):
        lt = t - b["t0"]
        fr = cam(b["bgimg"], 1.0 + 0.03 * smooth(lt / 6))
        th = self.th
        ink = th["ink"]
        if b["head"] is not None:
            a = smooth(lt / 0.35)
            rk.paste_layer(fr, b["head"], (OW / 2 - b["head"].width / 2, b.get("head_y", 360)), a, dy=(1 - a) * 20)
        d = ImageDraw.Draw(fr, "RGBA")
        y0 = b.get("y", 820)
        for k, r in enumerate(b["rows"]):
            rt = t - r["t_in"]
            if rt < 0:
                continue
            a = smooth(rt / 0.25)
            y = y0 + k * 170
            x = 110 - (1 - a) * 60
            d.rounded_rectangle([x, y - 50, x + 100, y + 50], 18, outline=ink + (int(255 * a),), width=7)
            q = min(1.0, max(0.0, (rt - 0.2) / 0.3))
            if q > 0:
                p1, p2, p3 = (x + 22, y + 2), (x + 44, y + 28), (x + 86, y - 34)
                if q < 0.4:
                    e = q / 0.4
                    d.line([p1, (p1[0] + (p2[0] - p1[0]) * e, p1[1] + (p2[1] - p1[1]) * e)], fill=th["accent"] + (255,), width=14)
                else:
                    e = (q - 0.4) / 0.6
                    d.line([p1, p2, (p2[0] + (p3[0] - p2[0]) * e, p2[1] + (p3[1] - p2[1]) * e)], fill=th["accent"] + (255,), width=14,
                           joint="curve")
            d.text((x + 140, y + 4), r["text"], font=r["f"], fill=ink + (int(255 * a),), anchor="lm")
        return fr

    # ---------------------------------------------------------------- icon
    def prep_icon(self, b):
        from svgpathtools import svg2paths
        paths, attrs = svg2paths(f"{V2}/icons/package/icons/outline/{b['icon']}.svg")
        polys = []
        for pth, at in zip(paths, attrs):
            if at.get("stroke") == "none":
                continue
            L = pth.length()
            n = max(8, int(L * 6))
            pts = [pth.point(i / n) for i in range(n + 1)]
            polys.append([(p.real, p.imag) for p in pts])
        size = b.get("size", 520)
        k = size / 24.0
        ox, oy = OW / 2 - size / 2, b.get("y", 680) - size / 2
        b["polys"] = [[(ox + x * k, oy + y * k) for x, y in poly] for poly in polys]
        b["total"] = sum(len(p) for p in b["polys"])
        b["bgimg"] = self.ground
        th = self.th
        b["big"] = text_block(b.get("text", ""), fit_font(th["display"], b.get("text", " "), 960, 150), th["ink"] + (255,), 980,
                              align="center") if b.get("text") else None
        b["small"] = text_block(b.get("small", ""), font(th["serif"], 56), th["ink"] + (235,), 940, align="center") if b.get("small") else None
        self.sound(b["t0"] + 0.1, "whoosh", -10)

    def draw_icon(self, b, t):
        lt = t - b["t0"]
        fr = cam(b["bgimg"], 1.0 + 0.03 * smooth(lt / 6))
        d = ImageDraw.Draw(fr, "RGBA")
        q = rk.ease_io(min(1.0, lt / b.get("draw", 1.1)))
        budget = int(b["total"] * q)
        width = int(b.get("size", 520) / 24 * 2)
        for poly in b["polys"]:
            if budget <= 1:
                break
            seg = poly[:budget]
            budget -= len(poly)
            d.line(seg, fill=self.th["accent"] + (255,), width=width, joint="curve")
            for p in (seg[0], seg[-1]):
                d.ellipse([p[0] - width / 2, p[1] - width / 2, p[0] + width / 2, p[1] + width / 2], fill=self.th["accent"] + (255,))
        y = b.get("y", 680) + b.get("size", 520) / 2 + 30
        if b["big"] is not None:
            a = smooth((lt - 0.5) / 0.35)
            rk.paste_layer(fr, b["big"], (OW / 2 - b["big"].width / 2, y), a, dy=(1 - a) * 20)
            y += b["big"].height
        if b["small"] is not None:
            a = smooth((lt - 0.8) / 0.35)
            rk.paste_layer(fr, b["small"], (OW / 2 - b["small"].width / 2, y), a)
        return fr


    # ---------------------------------------------------------------- clip (YouTube excerpt)
    def prep_clip(self, b):
        src = f"{V2}/yt/{b['clip']}.mp4"
        need = (b["t1"] - b["t0"]) + XF + 0.2
        crop = b.get("crop")          # [x, y, w, h] in source pixels: cuts away channel badges or logos burnt into the video
        d = f"{WORK}/clip_{self.slug}_{b['clip']}_{b.get('start', 0)}" + ("_c" + "-".join(str(int(v)) for v in crop) if crop else "")
        os.makedirs(d, exist_ok=True)
        if not os.path.exists(f"{d}/0001.jpg"):
            vf = (f"crop={int(crop[2])}:{int(crop[3])}:{int(crop[0])}:{int(crop[1])}," if crop else "") + f"fps={FPS},scale=1000:-2:flags=lanczos"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(b.get("start", 0)), "-i", src, "-t", f"{need:.2f}",
                            "-vf", vf, "-q:v", "3", f"{d}/%04d.jpg"], check=True)
        b["frames"] = sorted(f"{d}/{x}" for x in os.listdir(d) if x.endswith(".jpg"))
        mid = Image.open(b["frames"][len(b["frames"]) // 2]).convert("RGB")
        b["bgimg"] = self.bg_from(mid, blur=30, dark=0.38)
        b["credit"] = self.credit_layer(self.m["clips"][b["clip"]]["credit"])
        if b.get("tag"):
            b["tagl"] = chip(b["tag"], font("inter_bold", 32))

    def draw_clip(self, b, t):
        lt = t - b["t0"]
        i = min(len(b["frames"]) - 1, max(0, int(lt * FPS)))
        im = Image.open(b["frames"][i]).convert("RGB")
        if b.get("style", "tv") == "full":
            return rk.view(im, 0.5, 0.5, b.get("zoom", 1.0))
        fr = cam(b["bgimg"], 1.0 + 0.03 * smooth(lt / 6))
        k = min(b.get("w", 1000) / im.width, 900 / im.height)     # "w": smaller frame for low-resolution archive footage
        if abs(k - 1) > 0.01:
            im = im.resize((int(im.width * k), int(im.height * k)), Image.BICUBIC)
        mask = Image.new("L", im.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, im.width - 1, im.height - 1], 22, fill=255)
        lay = Image.new("RGBA", (im.width + 60, im.height + 60), (0, 0, 0, 0))
        lay.paste(im, (30, 30), mask)
        lay = rk.shadowed(lay, blur=18, alpha=150, offset=(0, 10), color=(0, 0, 0))
        e = rk.ease_out(min(1.0, lt / 0.4), 3)
        y = b.get("y", 880) - lay.height / 2 + (1 - e) * 30
        rk.paste_layer(fr, lay, (OW / 2 - lay.width / 2, y), smooth(lt / 0.2))
        if b.get("tagl") is not None:
            a = smooth((lt - 0.5) / 0.35)
            rk.paste_layer(fr, b["tagl"], (OW / 2 - b["tagl"].width / 2, y - 40), a, dy=(1 - a) * 12)
        return fr

    # ---------------------------------------------------------------- title
    def prep_title(self, b):
        th = self.th
        b["bgimg"] = self.ground
        b["big"] = text_block(b["big"], fit_font(th["display"], b["big"], 960, b.get("size", 260)), th["accent"] + (255,), 980,
                              align="center")
        b["small"] = text_block(b.get("small", ""), font(th["serif"], 62), th["ink"] + (240,), 900, align="center") if b.get("small") else None

    def draw_title(self, b, t):
        lt = t - b["t0"]
        fr = cam(b["bgimg"], 1.0 + 0.04 * smooth(lt / 6))
        a = smooth((lt - 0.1) / 0.35)
        rk.paste_layer(fr, b["big"], (OW / 2 - b["big"].width / 2, b.get("y", 640)), a, dy=(1 - a) * 30)
        if b["small"] is not None:
            a2 = smooth((lt - 0.45) / 0.35)
            rk.paste_layer(fr, b["small"], (OW / 2 - b["small"].width / 2, b.get("y", 640) + b["big"].height + 10), a2)
        return fr

    # ---------------------------------------------------------------- frame
    def draw(self, b, t):
        return getattr(self, "draw_" + b["kind"])(b, t)

    def transition(self, old, new, a, kind):
        e = rk.ease_io(a)
        if kind == "push":
            fr = Image.new("RGB", (OW, OH))
            fr.paste(old, (int(-OW * 0.35 * e), 0))
            fr.paste(new, (int(OW * (1 - e)), 0))
            return fr
        if kind == "zoom":
            nz = rk.view(new, 0.5, 0.5, 1.18 - 0.18 * e, w=OW, h=OH) if e < 0.999 else new
            return Image.blend(old, nz, smooth(a * 1.3))
        if kind == "wipe":
            fr = old.copy()
            x = int(OW * e)
            fr.paste(new.crop((0, 0, x, OH)), (0, 0))
            if 0 < x < OW:
                ImageDraw.Draw(fr).rectangle([x - 10, 0, x, OH], fill=GOLD)
            return fr
        if kind == "cut":
            return new
        return Image.blend(old, new, a)

    def frame(self, t):
        act = [b for b in self.beats if b["t0"] <= t < b["t1"] + XF] or [self.beats[-1]]
        fr = self.draw(act[0], t)
        main = act[0]
        for b in act[1:]:
            a = min(1.0, max(0.0, (t - b["t0"]) / XF))
            fr = self.transition(fr, self.draw(b, t), a, b.get("in", "fade"))
            if a > 0.5:
                main = b
        # film grain
        g = self.grain[int(t * FPS) % len(self.grain)]
        fr = Image.fromarray(np.clip(np.asarray(fr, np.int16) + g, 0, 255).astype(np.uint8))
        if main.get("credit") is not None and t < self.t_end:
            c = main["credit"]
            rk.paste_layer(fr, c, (OW - c.width - 30, 1400), 0.95)
        on_ground = main["kind"] in ("kinetic", "quote", "counter", "checklist", "icon", "title", "duo") and \
            main.get("bgimg") is self.ground
        lab = self.lab_dark if (self.light and on_ground) else self.lab
        rk.paste_layer(fr, lab, self.lab_pos, smooth((t - 0.1) / 0.4))
        if self.t_name <= t < self.t_name + 3.9:
            a = smooth((t - self.t_name) / 0.35) * (1 - smooth((t - self.t_name - 3.5) / 0.4))
            rk.paste_layer(fr, self.namecard, (50, 330), a, dx=(1 - a) * -60)
        if self.t_cur is not None and self.t_cur <= t < self.t_end:
            a = smooth((t - self.t_cur) / 0.35)
            rk.paste_layer(fr, self.cur_chip, (OW / 2 - self.cur_chip.width / 2, 1380), a)
        if main.get("subs", "on") != "off":
            self.subs.y = main.get("subs_y", 1470)
            self.subs.paste(fr, t)
        fr = self.end_frame(fr, t)
        if self.hook is not None and t < self.hook_dur:
            a = smooth(t / 0.2 + 0.4) * (1 - smooth((t - self.hook_dur + 0.4) / 0.4))
            rk.paste_layer(fr, self.hook, (OW / 2 - self.hook.width / 2, self.m["hook"].get("y", 760) - self.hook.height / 2), a)
        if self.question is not None and t >= self.t_q:
            a = smooth((t - self.t_q) / 0.35)
            rk.paste_layer(fr, self.question, (OW / 2 - self.question.width / 2, 290), a, dx=(1 - a) * 40)
        return fr

    def end_frame(self, frame, t):
        if t < self.t_end:
            return frame
        a = smooth((t - self.t_end) / 0.45)
        if not hasattr(self, "_endbg"):
            self._endbg = ds.dotted_ground(OW, OH, self.accent, seed=99)
        frame = Image.blend(frame, self._endbg, a)
        rk.paste_layer(frame, self.endcard, (0, 560), a)
        return frame

    # ---------------------------------------------------------------- sound + render
    def sfx_track(self, path):
        n = int((self.dur + 1) * SR)
        buf = np.zeros(n, np.float32)
        for t, kind, db in self.events:
            s = sfx(kind, self.rng) * (10 ** (db / 20))
            i = int(max(0.0, t) * SR)
            j = min(n, i + len(s))
            buf[i:j] += s[:j - i]
        pk = np.abs(buf).max()
        if pk > 0.95:
            buf *= 0.95 / pk
        with wave.open(path, "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((buf * 32767).astype(np.int16).tobytes())

    def mix(self, out):
        sfxw = f"{WORK}/{self.slug}_sfx.wav"
        self.sfx_track(sfxw)
        dur = self.dur
        mdb = self.m.get("music_db", -14.0)
        fc = (f"[0:a]atrim=0:{dur + 0.5},asetpts=PTS-STARTPTS,aresample={SR},aformat=channel_layouts=stereo,volume={mdb}dB,"
              f"afade=t=in:st=0:d=0.4,afade=t=out:st={dur - 2.0}:d=2.0[m];"
              f"[1:a]aresample={SR},aformat=channel_layouts=stereo,adelay={int(self.VO * 1000)}|{int(self.VO * 1000)},apad,asplit=2[v1][v2];"
              f"[m][v2]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=420:makeup=1[md];"
              f"[2:a]aresample={SR},aformat=channel_layouts=stereo,volume=-3dB[s];"
              f"[md][v1][s]amix=inputs=3:duration=first:dropout_transition=0:normalize=0,"
              f"loudnorm=I=-14:TP=-2.0:LRA=11,alimiter=limit=0.70:level=false:attack=3:release=60,aresample={SR}[a]")
        tmp = out[:-4] + ".part.m4a"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", self.m["music_file"], "-i", self.m["voice_file"], "-i", sfxw,
                        "-filter_complex", fc, "-map", "[a]", "-t", f"{dur:.3f}", "-c:a", "aac", "-b:a", "192k", tmp], check=True)
        os.replace(tmp, out)

    def render(self, preview=None):
        if preview:
            for t in preview:
                self.frame(t).save(f"{WORK}/{self.slug}_{t:05.2f}.jpg", quality=88)
            return
        n = int(round(self.dur * FPS))
        ok = rk.run_frames(self.slug, n, self.frame, out_dir=WORK)
        assert ok, "video failed"
        self.mix(f"{WORK}/{self.slug}_audio.m4a")
        out = f"{OUT}/{self.slug}.mp4"
        rk.mux(f"{WORK}/{self.slug}_video.mp4", f"{WORK}/{self.slug}_audio.m4a", out)
        i, tp = loudness(out)
        print(f"done {self.slug} {self.dur:.2f}s  {i:.1f} LUFS  TP {tp:.1f} dBTP", flush=True)


if __name__ == "__main__":
    r = Storia(sys.argv[1])
    if len(sys.argv) > 2:
        r.render(preview=[float(x) for x in sys.argv[2:]])
    else:
        r.render()
