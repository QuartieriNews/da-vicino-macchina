# Chi era? · codice del montaggio

Codice aggiornato al 13 novembre 2026 (tutte le 60 puntate, 4 per quartiere): formato 3 secondo le «Linee guida reel · da vicino» (aggancio con il nome della zona nei primi 2 secondi, targa sopra la mappa vera della via, immagini ferme al massimo 8 secondi, cartelli di solo testo al massimo 3, chiusura con la domanda scritta e coda di 3 secondi), 20 puntate corrette in questo formato e le terze e quarte puntate. Prima: le prime 15 puntate nella versione 2 e le seconde puntate.

Formato 3, dove sta cosa: `v3/texts3.py` e `v3/episodes3.py` per le puntate 1 e 2 corrette; `v34/texts34.py` (testi, aggancio, domanda, fonti) e `v34/episodes34_specs.py` (scene, una scheda per puntata, eseguita da `v34/episodes34.py`) per le puntate 3 e 4. `streetmap.py` disegna la mappa della via dai dati OpenStreetMap (`--poi` per segnare un luogo), `fit_voice.py` porta la voce nella durata senza rigenerarla, `dry_check.py` controlla i tempi senza montare, `timeline.py` stampa le scene con le parole, `render_v3.sh` monta, `package_v3.py` porta voci, mappe e immagini nel magazzino comune con il catalogo.
Serve a rifare o correggere i reel in un'altra sessione: si copiano i file `scripts/`, `v2/` ed `ep2/` in una cartella di lavoro, si installano Pillow, numpy, scipy, ffmpeg e faster-whisper, e si seguono i passi.

Dove sta cosa:

- `build_materials.py` contiene le puntate della versione 1 (testi, scene, crediti); `v2/texts.py` e `v2/episodes.py` le sovrascrivono con i testi più ricchi, le scene nuove, la musica e gli effetti della versione 2.
- `reel.py` monta il video (scene, sottotitoli, effetti animati, missaggio).
- `render_v2.sh` fa tutto per una o più puntate: materiale, montaggio, controllo del volume.
- Le seconde puntate hanno lo slug `<quartiere>_2` (per esempio `prati_2`): testi in `ep2/texts2.py`, scene, musica ed effetti in `ep2/episodes.py`, caricate in `build_materials.py` da `ep2/episodes2_loader.py`. Immagini scelte in `ep2/picks.py` (indici dei risultati di `csearch.py`); quelle già nel magazzino comune si riusano con `ep2/reuse.py`; `ep2/package_ep2.py` carica nel magazzino voci, effetti e immagini nuove con le righe di catalogo.

Passi per una puntata:

1. `python3 build_materials.py --text <slug>` scrive il testo (quello di `v2/texts.py`).
2. `python3 voice.py <slug>` genera la voce (chiave Gemini in un file a parte, mai nel codice).
3. `python align.py <slug>` calcola i tempi delle parole: ascolta la voce a pezzi di circa 11 secondi, tagliati nelle pause, e riascolta i buchi.
4. Le immagini si scaricano da Wikimedia Commons con `getimg.py`: solo miniature di misura standard (`BIG=1` per quelle da 3840 px, utili per i quadri larghi da attraversare in verticale), e ogni foto una volta sola, con titolo, autore, licenza e pagina in `data/img/credits.json`. Tutte le richieste a Wikimedia passano da `wm.py`: firma DaVicinoBot con il contatto del progetto, una richiesta al secondo, attesa del Retry-After (oltre 90 secondi si ferma con `Blocked`), accesso con la password per bot del progetto e sessione salvata (regole nel documento `claude/wikimedia-accesso.md`; le credenziali stanno in `~/.wikimedia.env`, mai nel codice). Per scegliere le immagini: `csearch.py <sigla> "ricerca" ...` fa un foglio di provini, `lsres.py <sigla>` elenca i risultati.
5. `python3 build_materials.py <slug>` scrive scene e crediti e stampa, per ogni scena, la parola su cui entra: è il modo più rapido per accorgersi di un appiglio sbagliato.
6. `python3 preview_auto.py <slug>` fa un foglio con un fotogramma per scena; poi `scripts/render_v2.sh <slug>` monta il video (file per Instagram in `out/`, versione leggera in `out/web/`).
7. `python3 captions.py` per le didascalie.

Cose della versione 2 (in `reel.py` e in `v2/episodes.py`):

- `fx` su una scena foto o stampa: `snow` (bufera di neve), `fire` (bagliore del fuoco, fumo, scintille), `twinkle` (lumini e stelle che brillano in un riquadro), `dust` (pulviscolo in un raggio di luce). Con `cue` l'effetto entra su quella parola.
- `sfx`: suoni che partono sulla parola indicata (`cue`, eventualmente `[parola, n]` per l'n-esima volta), con `offset`, `gain_db` rispetto alla voce, `dur`, `fade_in`, `fade_out`. I file in `data/sfx/` sono normalizzati a −20 LUFS con `sfx_norm.py`.
- `music_auto`: la musica viene livellata da sola, 14 dB sotto la voce mentre si parla e 7 dB sotto sul cartello finale; Aurelio usa invece `music_delay` e `music_env` (volume a mano, punti `[secondo, dB]`).
- `scene_patch` in `v2/episodes.py` sostituisce solo alcune scene della versione 1.
- Il volume finale è −14 LUFS, picco −1,5 dBTP; il file per Instagram è H.264 CRF 19 (al massimo 6 Mbit/s), la versione leggera 720 × 1280.

Musiche (ElevenLabs Music, nel flow uAzEWzFpWbBVAgZSib6n, file in `music/`): quattro per Roma antica (`antica_1`…`antica_4`), due per il Medioevo (`medievale_a`; `medievale_b`, che è lo stesso brano di `canossa`, la musica di Aurelio), quattro per Rinascimento e Seicento (`rinasc_1`…`rinasc_4`), quattro per l'Ottocento (`otto_1`…`otto_4`).

I font: Inter (Bold, SemiBold, Medium), Instrument Serif Italic, Crimson Text SemiBold, Bebas Neue, tutti da Google Fonts.

## scripts/reel.py

```python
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
                      Placed("Ogni martedì · Chi era?", "inter_sb", 40, CREAM + (255,), 981, cx=OW / 2),
                      Placed("Fonti: " + m.get("sources_short", "Wikipedia, Wikidata, Wikimedia Commons"), "inter_m", 28, CREAM + (215,), 1098, cx=OW / 2),
                      Placed("Voce e video realizzati con l'IA da fonti aperte", "inter_m", 28, CREAM + (215,), 1146, cx=OW / 2)]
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
            if b.t0 < a0 + 1.5:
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
```

## scripts/build_materials.py

```python
#!/usr/bin/env python3
"""Materiale delle 15 puntate di «Chi era?»: testo, immagini, scene e crediti.

  python3 build_materials.py [slug ...]     scrive material/<slug>.json e controlla gli appigli (cue) nel testo
Le immagini si indicano con il titolo del file su Wikimedia Commons; il percorso locale viene da data/img/credits.json.
"""
import json, os, re, sys, unicodedata

ROOT = "/home/claude/davicino"
DB = json.load(open(f"{ROOT}/data/img/credits.json"))
REC = f"{ROOT}/data/audio/battistini_1906.ogg"


def P(title):
    if title in DB:
        return DB[title]["path"]
    # titolo lungo scritto a memoria: basta che l'inizio sia unico
    stem = title.rsplit(".", 1)[0][:60]
    hits = [k for k in DB if k.startswith(stem)]
    if len(hits) == 1:
        return DB[hits[0]]["path"]
    raise SystemExit(f"immagine non scaricata o ambigua: {title} ({len(hits)})")


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


CIAO = "Ci passi ogni giorno."
SFX = f"{ROOT}/data/sfx"
# Aurelio è il prototipo della versione 2: più tagli, dettagli sui dipinti, neve e fuoco animati, effetti sonori
AURELIO_SCENES = [
    {"type": "print", "cue": "Ildebrando", "img": "File:Gregorius VII. Gregorio VII.jpg", "credit": "G. B. de' Cavalieri, 1580 circa · pubblico dominio",
     "crop": [0.12, 0.1, 0.88, 0.8], "zoom": [1.0, 1.07],
     "namecard": {"title": "Ildebrando di Soana", "sub": "il futuro Gregorio VII", "cue": "nasce"}},
    {"type": "print", "cue": ["nel", 1], "img": "File:Exultet Rolls of Southern Italy, detail of Pope Gregory VII.jpg",
     "credit": "Rotolo dell'Exultet, 1087 circa · pubblico dominio", "zoom": [1.0, 1.07],
     "chip": {"text": "1073 · papa Gregorio VII", "cue": ["papa", 1]}},
    {"type": "print", "cue": "Vuole", "img": "File:Investiturewoodcut.png", "credit": "Da P. Van Ness Myers, 1905 · ReneeWrites, CC BY 4.0", "zoom": [1.0, 1.06],
     "chip": {"text": "La lotta per le investiture", "cue": ["papa", 2]}},
    {"type": "print", "cue": "Quando", "img": "File:Friedrich Hottenroth - Henry IV laughs about his excommunication, 1076.jpg",
     "credit": "Friedrich Hottenroth, 1875 circa · pubblico dominio", "zoom": [1.0, 1.07],
     "namecard": {"title": "Enrico IV", "sub": "re di Germania · scomunicato nel 1076", "cue": ["Enrico", 1]}},
    {"type": "photo", "cue": ["Nel", 2], "img": "File:Каносса.jpg", "credit": "Eduard Schwoiser, 1862 · pubblico dominio",
     "zoom": [1.0, 1.10], "from": [0.5, 0.40], "to": [0.42, 0.52], "fx": {"kind": "snow", "seed": 5},
     "chip": {"text": "Canossa · gennaio 1077", "cue": "1077,"}},
    {"type": "photo", "cue": ["Enrico", 2], "img": "File:Henry IV the Holy Roman Emperor waiting for 3 days in Canossa.jpg",
     "credit": "Libro dei martiri di John Foxe, 1563 · pubblico dominio", "zoom": [1.05, 1.16], "from": [0.38, 0.60], "to": [0.55, 0.58],
     "fx": {"kind": "snow", "seed": 5}, "dark": 0.5,
     "quote": {"lines": ["tre giorni", "e tre notti"], "cue": ["tre", 1], "size": 120, "pitch": 128}},
    {"type": "photo", "cue": "davanti", "img": "File:Mathilde und Hugo von Cluny als Fürsprecher Heinrichs IV. (cropped).jpg",
     "credit": "Donizone, Vita di Matilde, 1115 circa · pubblico dominio", "zoom": [1.0, 1.06], "from": [0.36, 0.55], "to": [0.62, 0.48],
     "chip": {"text": "Enrico chiede a Matilde di Canossa di intercedere", "cue": "Canossa,"}},
    {"type": "photo", "cue": ["Da", 1], "img": "File:Canossa castle - castello di Canossa.jpg", "credit": "Foto Fabiour · CC BY-SA 4.0",
     "zoom": [1.0, 1.07], "dark": 0.2, "quote": {"lines": ["«andare", "a Canossa»"], "cue": "andare", "size": 130, "pitch": 140}},
    {"type": "print", "cue": ["Ma", 2], "img": "File:Exil und Tod Gregors VII..JPG", "credit": "Cronaca di Ottone di Frisinga, XII secolo · pubblico dominio",
     "crop": [0.03, 0.03, 0.93, 0.285], "maxw": 940, "top": 470, "zoom": [1.0, 1.07],
     "chip": {"text": "1084 · Enrico IV a Roma, Gregorio in fuga", "cue": "1084"}},
    {"type": "photo", "cue": ["Gregorio", 4], "img": "File:Piranesi-16056.jpg", "credit": "G. B. Piranesi, 1754 circa · pubblico dominio",
     "zoom": [1.0, 1.08], "from": [0.40, 0.48], "to": [0.42, 0.44], "chip": {"text": "Castel Sant'Angelo", "cue": "Castel"}},
    {"type": "print", "cue": ["Lo", 2], "img": "File:Lodovico Pogliaghi - The Normans sacking Rome, 1084.png", "credit": "Lodovico Pogliaghi, 1892 · pubblico dominio",
     "zoom": [1.0, 1.08], "fx": {"kind": "fire", "cue": "saccheggiano"},
     "chip": {"text": "Il sacco dei Normanni di Roberto il Guiscardo", "cue": "Normanni,"}},
    {"type": "print", "cue": "Costretto", "img": "File:Exil und Tod Gregors VII..JPG", "credit": "Cronaca di Ottone di Frisinga, XII secolo · pubblico dominio",
     "crop": [0.03, 0.285, 0.93, 0.56], "maxw": 940, "top": 470, "zoom": [1.0, 1.07]},
    {"type": "photo", "cue": "Salerno", "img": "File:Tomb of Gregorius VII 2.jpg", "credit": "Foto Adert · CC BY-SA 4.0",
     "zoom": [1.0, 1.07], "from": [0.5, 0.55], "to": [0.5, 0.62], "chip": {"text": "Salerno · la sua tomba, in cattedrale", "cue": ["nel", 4]}},
]
AURELIO_SFX = [
    {"file": f"{SFX}/bells_toll.wav", "cue": ["papa", 1], "offset": -0.15, "gain_db": -14},
    {"file": f"{SFX}/blizzard.wav", "cue": ["Nel", 2], "offset": -0.7, "gain_db": -16.5},
    {"file": f"{SFX}/gate_reverb.wav", "cue": "chiude", "offset": 0.0, "gain_db": -7},
    {"file": f"{SFX}/fire.wav", "cue": "saccheggiano", "offset": -0.3, "gain_db": -17, "dur": 4.6, "fade_out": 1.5},
]

EP = {}

# ---------------------------------------------------------------- I · Prati
EP["prati"] = dict(
    account="Prati", color="#8E3B46", mun="I", music="bed_b",
    street={"kind": "Via", "name": "Cola di Rienzo"}, hook=CIAO,
    narration="Via Cola di Rienzo. Ci passi ogni giorno. Ma chi era? Nicola di Lorenzo nasce a Roma nel 1313, figlio di un oste e di una lavandaia. "
              "Diventa notaio e oratore brillante, e nel 1347 sale in Campidoglio e governa Roma con il titolo di tribuno. "
              "Cacciato dalla città, fugge travestito da frate. Quando torna, il popolo gli si rivolta contro: prova a scappare vestito da poveraccio, "
              "ma lo riconoscono dai braccialetti dorati, e lo uccidono. Era il 1354. Ora lo sai: nel 1889 il nuovo rione Prati gli dedicò la sua strada principale.",
    opening={"img": "File:Mercato dell' Unità - Via Cola di Rienzo - Roma.jpg", "credit": "Foto Jordiferrer · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "photo", "cue": "Nicola", "img": "File:Roma - Monumento a Cola di Rienzo.jpg", "credit": "Foto Piroetta · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.42], "to": [0.5, 0.36],
         "namecard": {"title": "Cola di Rienzo", "sub": "tribuno di Roma · 1313–1354", "cue": "Lorenzo"}},
        {"type": "print", "cue": "Diventa", "img": "File:Cola di Rienzo brings the new constitution to the Romans.jpg", "credit": "Hermann Vogel · pubblico dominio",
         "chip": {"text": "1347 · tribuno di Roma", "cue": "tribuno"}},
        {"type": "print", "cue": "Cacciato", "img": "File:Giovanni Battista Piranesi, Piazza del Campidoglio, 1774, KKSgb9860-111, Statens Museum for Kunst.jpg",
         "credit": "G. B. Piranesi, 1774 · pubblico dominio", "maxw": 1000, "crop": [0.03, 0.04, 0.97, 0.96],
         "chip": {"text": "Il Campidoglio, inciso da Piranesi", "cue": "torna"}},
        {"type": "date", "cue": ["Era", 2], "big": "1354", "small": ["8 ottobre"]},
    ],
    closing={"cue": "Ora", "img": "File:Via cola di rienzo.jpg", "credit": "Cartolina d'epoca · pubblico dominio", "from": [0.5, 0.5]},
    credits_short="Jordiferrer (CC BY-SA 4.0); Piroetta (CC BY-SA 4.0); Hermann Vogel; G. B. Piranesi, 1774; cartolina d'epoca (pubblico dominio).",
)

# ---------------------------------------------------------------- II · Trieste-Salario
EP["trieste"] = dict(
    account="Trieste-Salario", color="#2F5D8A", mun="II", music="bed_a",
    street={"kind": "Viale", "name": "Regina Margherita"}, hook=CIAO,
    narration="Viale Regina Margherita. Ci passi ogni giorno. Ma chi era? Margherita di Savoia, nata a Torino nel 1851, fu la prima regina d'Italia, moglie di Umberto Primo. "
              "Tra i tanti omaggi popolari che le furono dedicati c'è anche la pizza Margherita. Era un'alpinista esperta, cosa rara per una donna del suo tempo: "
              "nel 1893 salì di persona sul Monte Rosa per inaugurare la Capanna Margherita, ancora oggi il rifugio più alto d'Europa. "
              "E fu grazie a una borsa di studio concessa da lei che il giovane Giacomo Puccini poté studiare al Conservatorio di Milano. "
              "Ora lo sai: questo viale porta il nome della prima regina d'Italia.",
    display=[["Umberto", "Primo.", "I."]],
    opening={"img": "File:Roma - Salario - Viale Regina Margherita.jpg", "credit": "Foto Markos90 · CC BY-SA 3.0", "from": [0.5, 0.55], "to": [0.5, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Margherita", 2], "img": "File:Ritratto di S.M. Margherita di Savoia.png", "credit": "Pasquale Di Criscito, 1878 · pubblico dominio",
         "namecard": {"title": "Margherita di Savoia", "sub": "prima regina d'Italia · 1851–1926", "cue": "nata"}},
        {"type": "photo", "cue": "Tra", "img": "File:Pizza-napoletana.jpg", "credit": "Foto Fabryx98 · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "chip": {"text": "La pizza Margherita", "cue": "pizza"}},
        {"type": "print", "cue": ["Era", 2], "img": "File:16-12-30 Margherita di Savoia - Giuseppe Bertini (1890).jpg",
         "credit": "Giuseppe Bertini, 1890 · foto Bettylella, CC BY-SA 4.0", "crop": [0.21, 0.15, 0.79, 0.80]},
        {"type": "print", "cue": "1893", "img": "File:Capanna Regina Margherita from Southwest.jpg", "credit": "Foto Capricorn4049 · CC BY-SA 4.0", "maxw": 1000,
         "chip": {"text": "Monte Rosa · la Capanna Margherita", "cue": "Capanna"}},
        {"type": "date", "cue": "E", "big": "1880", "small": ["una borsa di studio della regina", "per il giovane Giacomo Puccini"]},
    ],
    closing={"cue": "Ora", "img": "File:Viale Regina Margherita (Roma) - panoramio.jpg", "credit": "Foto Antonio Buttinelli · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Markos90 (CC BY-SA 3.0); Pasquale Di Criscito, 1878 (pubblico dominio); Fabryx98, Bettylella, Capricorn4049 (CC BY-SA 4.0); Antonio Buttinelli (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- III · Montesacro
EP["montesacro"] = dict(
    account="Montesacro", color="#4F6B3A", mun="III", music="bed_b",
    street={"kind": "Piazza", "name": "Menenio Agrippa"}, hook=CIAO,
    narration="Piazza Menenio Agrippa. Ci passi ogni giorno. Ma chi era? Agrippa Menenio fu console di Roma nel 503 avanti Cristo. "
              "Nove anni dopo, secondo la tradizione, la plebe in rivolta contro i patrizi lasciò la città e si ritirò proprio qui, sul Monte Sacro. "
              "A convincerla a tornare fu lui, con un racconto: se le braccia smettono di lavorare, lo stomaco resta senza cibo, e alla fine deperisce tutto il corpo, braccia comprese. "
              "Morì poco dopo, così povero che il funerale lo pagò lo Stato, e la plebe fece una colletta per i suoi figli. "
              "Ora lo sai: questa piazza ricorda l'uomo che fece scendere la plebe dal Monte Sacro.",
    opening={"img": "File:Roma - Ponte Nomentano - 202109231154.jpg", "credit": "Foto Lolli 6207 · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "date", "cue": ["Agrippa", 2], "big": "503", "small": ["avanti Cristo"], "top": 500,
         "namecard": {"title": "Menenio Agrippa", "sub": "console di Roma · morto nel 493 a.C.", "cue": "console"}},
        {"type": "print", "cue": "Nove", "img": "File:Uprising of the plebeyans, c. 494 (First secessio plebis).jpg", "credit": "Incisione del 1872 circa · pubblico dominio", "maxw": 1000,
         "chip": {"text": "494 a.C. · la plebe sul Monte Sacro", "cue": "Sacro"}},
        {"type": "photo", "cue": ["A", 1], "img": "File:Q16 Montesacro - riserva Valle Aniene 2989.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "zoom": [1.0, 1.08], "dark": 0.25,
         "quote": {"lines": ["le braccia", "e lo stomaco"], "cue": "braccia", "size": 112}},
        {"type": "print", "cue": "Morì", "img": "File:L06 739 Mausoleum von Menenius Agrippa.jpg", "credit": "Foto Falk2 · CC BY-SA 4.0", "maxw": 1000,
         "chip": {"text": "Via Nomentana · il sepolcro detto di Menenio Agrippa", "cue": "funerale"}},
    ],
    closing={"cue": "Ora", "img": "File:Monte Sacro (Rome) from Ryanair aircraft.jpg", "credit": "Foto Luca Aless · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Lolli 6207, Falk2 (CC BY-SA 4.0); incisione del 1872 circa (pubblico dominio); Lalupa, Luca Aless (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- IV · Pietralata
EP["pietralata"] = dict(
    account="Pietralata", color="#A1462F", mun="IV", music="bed_a",
    street={"kind": "Via", "name": "Galla Placidia"}, hook=CIAO,
    narration="Via Galla Placidia. Ci passi ogni giorno. Ma chi era? Figlia dell'imperatore Teodosio, Galla Placidia nasce a Costantinopoli alla fine del quarto secolo. "
              "Ancora giovane finisce ostaggio dei Visigoti, e poi diventa la loro regina, sposando il re Ataulfo. "
              "Rimasta vedova, torna dai Romani, sposa il generale Costanzo, che diventerà imperatore, e riceve il titolo di Augusta. "
              "Quando il figlio Valentiniano sale al trono da bambino, è lei a governare l'Impero d'Occidente, per dodici anni. "
              "A Ravenna, sotto un cielo di stelle, c'è il mausoleo che porta il suo nome. Ora lo sai: questa via porta il nome di un'imperatrice.",
    opening={"img": "File:Chiesa san michele arcangelo a pietralata.JPG", "credit": "Foto Marten253 · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.5, 0.46]},
    scenes=[
        {"type": "photo", "cue": "Figlia", "img": "File:Ravenna, Mausoleo di Galla Placidia, Mosaic 008.JPG", "credit": "Foto Mattis · CC BY-SA 3.0", "zoom": [1.0, 1.08],
         "namecard": {"title": "Galla Placidia", "sub": "imperatrice · 390 circa – 450", "cue": ["Galla", 2]}},
        {"type": "print", "cue": "Ancora", "img": "File:Hermann Knackfuß - Galla Placidia with Alarich.jpg", "credit": "Hermann Knackfuß · pubblico dominio", "maxw": 1000,
         "chip": {"text": "Galla Placidia tra i Visigoti, di Hermann Knackfuß", "cue": "ostaggio"}},
        {"type": "print", "cue": "sposando", "img": "File:Athaulf's Vermählung mit Placidia - Oscar Pletsch, 1855 - Die deutsche Geschichte in Bildern, 1862.jpg",
         "credit": "Oscar Pletsch, 1855 · pubblico dominio", "maxw": 1000, "chip": {"text": "414 · le nozze con Ataulfo", "cue": "Ataulfo"}},
        {"type": "coin", "cue": "sposa", "img": "File:GallaPlacidia.JPG", "credit": "Foto Smalljim · CC BY-SA 3.0", "circle": [0.52, 0.48, 0.44],
         "chip": {"text": "Galla Placidia Augusta su un medaglione d'oro", "cue": "Augusta"}},
        {"type": "date", "cue": "Quando", "big": "12 anni", "small": ["al governo dell'Impero d'Occidente", "per il figlio Valentiniano"]},
        {"type": "photo", "cue": "Ravenna", "img": "File:Mausoleum of Galla Placidia ceiling mosaics.jpg", "credit": "Foto Petar Milošević · CC BY-SA 4.0", "zoom": [1.0, 1.09],
         "chip": {"text": "Ravenna · Mausoleo di Galla Placidia", "cue": "mausoleo"}},
    ],
    closing={"cue": "Ora", "img": "File:Chiesa san michele arcangelo a pietralata.JPG", "credit": "Foto Marten253 · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Marten253, Mattis, Smalljim (CC BY-SA 3.0); Hermann Knackfuß; Oscar Pletsch, 1855 (pubblico dominio); Petar Milošević (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- V · Centocelle
EP["centocelle"] = dict(
    account="Centocelle", color="#6A4C8C", mun="V", music="bed_b",
    street={"kind": "Piazza", "name": "San Felice da Cantalice"}, hook="Ci passi davanti alla chiesa.",
    narration="Piazza San Felice da Cantalice. Ci passi davanti alla chiesa. Ma chi era? Felice nasce nel 1515 a Cantalice, in una famiglia di contadini poveri. "
              "Fa il pastore e il bracciante fino a ventotto anni, poi entra tra i frati cappuccini. "
              "Lo mandano a Roma, e per quarant'anni gira scalzo per le strade con un sacco sulle spalle, a chiedere l'elemosina per i poveri e i malati. "
              "A chi gli dà qualcosa risponde «Deo gratias», e così lo chiamano Frate Deo gratias. Nel 1712 diventa il primo cappuccino proclamato santo. "
              "Ora lo sai: la chiesa di questa piazza è dedicata a lui.",
    opening={"img": "File:Prenestino-Centocelle - S. Felice da Cantalice 1.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "photo", "cue": ["Felice", 2], "img": "File:Cantalice - Torre del Cassero.JPG", "credit": "Foto 66colpi · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "namecard": {"title": "Felice da Cantalice", "sub": "frate cappuccino · 1515–1587", "cue": "nasce"}},
        {"type": "print", "cue": "Fa", "img": "File:Carlo Ceresa - The Vision of St Felix of Cantalice - WGA04651.jpg", "credit": "Carlo Ceresa · pubblico dominio",
         "chip": {"text": "San Felice da Cantalice, dipinto di Carlo Ceresa", "cue": "cappuccini"}},
        {"type": "print", "cue": ["Lo", 1], "img": "File:Rubens Felice da Cantalice.JPG", "credit": "Cerchia di Rubens · pubblico dominio",
         "chip": {"text": "Con il sacco del questuante", "cue": "sacco"}},
        {"type": "photo", "cue": ["chi", 2], "img": "File:Prenestino-Centocelle - S. Felice da Cantalice 3.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "zoom": [1.0, 1.07], "dark": 0.30, "from": [0.5, 0.42], "to": [0.5, 0.38],
         "quote": {"lines": ["«Deo gratias»"], "cue": "Deo", "size": 130}},
        {"type": "date", "cue": ["Nel", 2], "big": "1712", "small": ["il primo cappuccino", "proclamato santo"]},
    ],
    closing={"cue": "Ora", "img": "File:Prenestino-Centocelle - S. Felice da Cantalice 1.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Croberto68 (CC BY-SA 3.0); 66colpi (CC BY-SA 4.0); Carlo Ceresa; cerchia di Rubens (pubblico dominio).",
)

# ---------------------------------------------------------------- VI · Torre Angela
EP["torreangela"] = dict(
    account="Torre Angela", color="#A85A22", mun="VI", music="bed_a",
    street={"kind": "Via", "name": "Amico Aspertini"}, hook=CIAO,
    narration="Via Amico Aspertini. Ci passi ogni giorno. Ma chi era? Un pittore del Rinascimento, nato a Bologna intorno al 1474, figlio e fratello di pittori. "
              "Giorgio Vasari lo descrive come un tipo eccentrico, così veloce da sembrare incredibile: era ambidestro, e dipingeva il chiaro con una mano e lo scuro con l'altra, nello stesso momento. "
              "Da giovane viene a Roma con il padre, e passa le giornate tra rovine, chiese e grotte a disegnare sarcofagi e statue antiche. "
              "Tornato a Bologna, affresca l'oratorio di Santa Cecilia insieme a Francesco Francia e Lorenzo Costa. "
              "Ora lo sai: questa via porta il nome di un pittore con due mani da maestro.",
    opening={"img": "File:Station of Line C Metro in Rome Torre Angela.JPG", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "photo", "cue": "Un", "img": "File:Amico Aspertini - Saint Sebastian.jpg", "credit": "Amico Aspertini, San Sebastiano · pubblico dominio",
         "zoom": [1.0, 1.06], "from": [0.5, 0.30], "to": [0.5, 0.40],
         "namecard": {"title": "Amico Aspertini", "sub": "pittore · 1474 circa – 1552", "cue": "pittore"}},
        {"type": "photo", "cue": "Giorgio", "img": "File:Amico aspertini (attr.), adorazione dei magi con stemma vitelli, 01.jpg",
         "credit": "Amico Aspertini (attr.) · foto Francesco Bini, CC BY-SA 4.0", "zoom": [1.0, 1.08], "dark": 0.30,
         "quote": {"lines": ["il chiaro con una mano,", "lo scuro con l'altra"], "cue": "chiaro", "size": 92, "pitch": 104}},
        {"type": "print", "cue": ["Da", 2], "img": "File:Aspertini wolfegg.jpg", "credit": "Amico Aspertini, Codex Wolfegg · pubblico dominio", "maxw": 1000,
         "chip": {"text": "Disegni dall'antico, Codex Wolfegg", "cue": "sarcofagi"}},
        {"type": "print", "cue": "Tornato", "img": "File:Amico Aspertini, Oratorio di Santa Cecilia, Martyrdom of Valerian and his brother Tiburtius.jpg",
         "credit": "Amico Aspertini · pubblico dominio", "chip": {"text": "Bologna · Oratorio di Santa Cecilia", "cue": "Cecilia"}},
    ],
    closing={"cue": "Ora", "img": "File:Station of Line C Metro in Rome Torre Angela.JPG", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="Livioandronico2013 (CC BY-SA 4.0); Amico Aspertini (pubblico dominio); Francesco Bini (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- VII · Cinecittà
EP["cinecitta"] = dict(
    account="Cinecittà", color="#23434F", mun="VII", music="bed_b",
    street={"kind": "Viale", "name": "San Giovanni Bosco"}, hook="Ci passi sotto la grande cupola.",
    narration="Viale San Giovanni Bosco. Ci passi sotto la grande cupola. Ma chi era? Giovanni Bosco nasce nel 1815 a Castelnuovo d'Asti, figlio di contadini. "
              "Da ragazzo impara i giochi di prestigio e le acrobazie dei saltimbanchi: così attira i coetanei, ma prima dello spettacolo li fa pregare. "
              "Per pagarsi gli studi fa il garzone, il cameriere, lo stalliere. Diventato prete a Torino, apre l'oratorio di Valdocco, e fonda i Salesiani. "
              "Ora lo sai: la basilica consacrata qui nel 1959 porta il suo nome, e anche questo viale.",
    opening={"img": "File:Roma - Basilica di San Giovanni Bosco - 2023-10-01 01-43-14 001.JPG", "credit": "Foto Justinawind · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "photo", "cue": ["Giovanni", 2], "img": "File:Lyon 5e - Cimetière de Loyasse - Allée 6 - Tombe des Salésiens de Don Bosco - Statue (Pierre Vermare).jpg",
         "credit": "Statua di Pierre Vermare · foto Romainbehar, CC0", "zoom": [1.0, 1.07], "from": [0.5, 0.35], "to": [0.5, 0.30],
         "namecard": {"title": "Giovanni Bosco", "sub": "sacerdote · 1815–1888", "cue": "nasce"}},
        {"type": "date", "cue": "Da", "big": "SALTIMBANCO", "small": ["giochi di prestigio e acrobazie", "per portare i ragazzi a pregare"]},
        {"type": "date", "cue": "Per", "big": "GARZONE", "small": ["cameriere, stalliere:", "così si paga gli studi"]},
        {"type": "photo", "cue": "Diventato", "img": "File:StatuaSanGiovanniBoscoValdocco.JPG", "credit": "Foto Georgius LXXXIX · CC BY 3.0", "zoom": [1.0, 1.07],
         "chip": {"text": "Torino · Valdocco", "cue": "Valdocco"}},
    ],
    closing={"cue": "Ora", "img": "File:Chiesa Parrocchiale di San Giovanni Bosco (Rome) in 2022.01.jpg", "credit": "Foto CAPTAIN RAJU · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="Justinawind, CAPTAIN RAJU (CC BY-SA 4.0); statua di Pierre Vermare, foto Romainbehar (CC0); Georgius LXXXIX (CC BY 3.0).",
)

# ---------------------------------------------------------------- VIII · Garbatella
EP["garbatella"] = dict(
    account="Garbatella", color="#B04E37", mun="VIII", music="bed_a",
    street={"kind": "Piazza", "name": "Benedetto Brin"}, hook=CIAO,
    narration="Piazza Benedetto Brin. Ci passi ogni giorno. Ma chi era? Benedetto Brin, torinese, classe 1833, era un ingegnere navale. "
              "Progettò le corazzate Duilio e Dandolo, così potenti da allarmare la marina britannica. "
              "Calcolò che una corazza di ferro di cinquantacinque centimetri avrebbe resistito anche ai cannoni più grandi: "
              "le prove a La Spezia, nel 1876, gli diedero ragione davanti a ufficiali stranieri. Fu più volte ministro della Marina, e anche degli Esteri. "
              "Ora lo sai: qui, il 18 febbraio 1920, il re posò la prima pietra della Garbatella, nata per i lavoratori del porto fluviale. "
              "Per questo tante sue strade ricordano il mondo del mare.",
    opening={"img": "File:Garbatella 01633.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "photo", "cue": ["Benedetto", 2], "img": "File:Busto di Benedetto Brin, vista frontale intera, Livorno, 2022, 02.jpg", "credit": "Foto Marcxosm · CC BY 4.0",
         "zoom": [1.0, 1.07], "from": [0.5, 0.32], "to": [0.5, 0.28],
         "namecard": {"title": "Benedetto Brin", "sub": "ingegnere navale · 1833–1898", "cue": "torinese"}},
        {"type": "print", "cue": "Progettò", "img": "File:Caio Duilio - The British Navy, Volume I - 1882.png", "credit": "Eduardo de Martino, 1882 · pubblico dominio", "maxw": 1000,
         "chip": {"text": "La Duilio in un libro inglese del 1882", "cue": "britannica"}},
        {"type": "print", "cue": "Calcolò", "img": "File:Caio Duilio (ship, 1880) - Launch - L'Illustrazione Italiana.jpg", "credit": "L'Illustrazione Italiana, 1876 · pubblico dominio", "maxw": 1000,
         "chip": {"text": "1876 · il varo della Duilio a Castellammare", "cue": "Spezia"}},
        {"type": "date", "cue": "Fu", "big": "MINISTRO", "small": ["della Marina e degli Esteri"]},
    ],
    closing={"cue": "Ora", "img": "File:Garbatella 01633.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Lalupa (CC BY-SA 3.0); Marcxosm (CC BY 4.0); Eduardo de Martino, 1882; L'Illustrazione Italiana, 1876 (pubblico dominio).",
)

# ---------------------------------------------------------------- IX · Torrino
EP["torrino"] = dict(
    account="Torrino", color="#3E7A6C", mun="IX", music="bed_b",
    street={"kind": "Viale", "name": "Beato Battista Spagnoli"}, hook=CIAO,
    narration="Viale Beato Battista Spagnoli. Ci passi ogni giorno. Ma chi era? Battista Spagnoli, detto il Mantovano, nasce a Mantova nel 1448 e diventa frate carmelitano. "
              "È uno dei poeti più prolifici del suo secolo: scrive più di cinquantamila versi. "
              "Le sue ecloghe diventano un classico della scuola: Lutero ricorderà che fu il primo poeta che lesse da bambino, ed Erasmo lo chiama il Virgilio cristiano. "
              "Persino Shakespeare lo cita, in Pene d'amor perdute, come il «vecchio Mantovano». Ora lo sai: questo viale porta il nome di un poeta citato da Shakespeare.",
    opening={"img": "File:Quartiere Torrino, Roma Sud.jpg", "credit": "Foto Taliesin · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Battista", 2], "img": "File:Baptista Mantuanus (page 56 crop).jpg", "credit": "Ritratto del Mantovano · pubblico dominio",
         "namecard": {"title": "Battista Spagnoli", "sub": "il Mantovano · 1448–1516", "cue": "Mantovano"}},
        {"type": "date", "cue": ["È", 2], "big": "50.000", "small": ["versi"]},
        {"type": "coin", "cue": "Le", "img": "File:Mea, medaglia di battista spagnoli, beato, teologo e poeta carmelitano, 1500-15 ca. 01.jpg",
         "credit": "Foto Sailko · CC BY 3.0", "circle": [0.5, 0.5, 0.47], "chip": {"text": "Medaglia di Battista Spagnoli, inizio Cinquecento", "cue": "Lutero"}},
        {"type": "print", "cue": "Persino", "img": "File:First-page-first-folio-love's-labors-lost.jpg", "credit": "Foto Thedarklady154 · CC BY-SA 4.0", "maxw": 1000,
         "chip": {"text": "Love's Labour's Lost nel First Folio del 1623", "cue": "Pene"}},
    ],
    closing={"cue": "Ora", "img": "File:Quartiere Torrino, Roma Sud.jpg", "credit": "Foto Taliesin · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Taliesin (CC BY-SA 3.0); ritratto del Mantovano (pubblico dominio); Sailko (CC BY 3.0); Thedarklady154 (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- X · Ostia
OSTIA_RIVER = [[12.4702, 41.9203], [12.4743, 41.9068], [12.4636, 41.8991], [12.4718, 41.8916], [12.4796, 41.8886], [12.4699, 41.8774], [12.477, 41.863], [12.4606, 41.8554], [12.4713, 41.847], [12.4404, 41.8264], [12.4231, 41.8321], [12.4163, 41.8012], [12.4105, 41.7978], [12.3856, 41.7958], [12.3444, 41.8056], [12.3392, 41.7963], [12.3082, 41.7978], [12.2858, 41.7885], [12.2782, 41.7717], [12.2864, 41.7563], [12.254, 41.7452], [12.236, 41.741]]
OSTIA_COAST = [[12.150, 41.96], [12.196, 41.857], [12.207, 41.80], [12.218, 41.770], [12.232, 41.742], [12.255, 41.737], [12.280, 41.730], [12.310, 41.715], [12.360, 41.690], [12.42, 41.65]]
EP["ostia"] = dict(
    account="Ostia", color="#1F6E9C", mun="X", music="bed_b",
    street={"kind": "Piazza", "name": "Anco Marzio"}, hook=CIAO,
    narration="Piazza Anco Marzio. Ci passi ogni giorno. Ma chi era? Secondo la tradizione, Anco Marzio fu il quarto re di Roma, dal 641 al 616 avanti Cristo. "
              "Era nipote di Numa Pompilio, il re amante della pace. Ma lui fece la guerra ai Latini, fino a conquistare Ficana, vicino all'odierna Acilia. "
              "A Roma diede il primo ponte di legno sul Tevere, il Ponte Sublicio, e la via Ostiense, con le saline. "
              "E alla foce del Tevere fondò Ostia, la prima colonia romana: come se già sapesse che lì sarebbero arrivate le ricchezze di tutto il mondo. "
              "Ora lo sai: questa piazza porta il nome del re che fondò Ostia.",
    opening={"img": "File:Villa papagni 1.jpg", "credit": "Foto Panek · CC BY-SA 4.0", "from": [0.5, 0.55], "to": [0.46, 0.55]},
    scenes=[
        {"type": "print", "cue": "Secondo", "img": "File:Illustrivm Imagines (1606) - 039.jpg", "credit": "T. Galle, Illustrium imagines, 1606 · pubblico dominio",
         "crop": [0.08, 0.06, 0.92, 0.80], "maxh": 760,
         "namecard": {"title": "Anco Marzio", "sub": "IV re di Roma · 641–616 a.C.", "cue": ["Anco", 2]}},
        {"type": "coin", "cue": ["Era", 2], "img": "File:C. Marcius Censorinus Cr346-1b.jpg", "credit": "Foto Johny SYSEL · CC BY 4.0",
         "circle": [0.2497, 0.4932, 0.485], "chip": {"text": "Numa Pompilio e Anco Marzio su un denario romano", "cue": "Numa"}},
        {"type": "map", "cue": ["Ma", 2], "credit": "Mappa schematica",
         "bbox": [12.20, 12.52, 41.70, 41.92], "box": [30, 400, 1050, 1270],
         "sea": OSTIA_COAST + [[12.0, 41.60], [12.0, 41.96]], "coast": OSTIA_COAST, "sea_color": "#125072",
         "sea_label": {"text": "mar Tirreno", "top": 1215, "left": 60},
         "river": OSTIA_RIVER, "river_label": {"text": "Tevere", "top": 690, "left": 610},
         "places": [
             {"name": "Ficana", "sub": "vicino all'odierna Acilia", "lon": 12.3595, "lat": 41.7982, "cue": "Ficana", "side": "below"},
             {"name": "Roma", "lon": 12.4830, "lat": 41.8932, "cue": ["Roma", 2], "big": True, "side": "right"},
             {"name": "Ponte Sublicio", "lon": 12.4752, "lat": 41.8833, "cue": "Sublicio", "side": "left"},
             {"name": "Ostia", "sub": "la prima colonia romana", "lon": 12.2929, "lat": 41.7577, "cue": "Ostia", "big": True, "side": "right"}],
         "routes": [{"points": [[12.4815, 41.8765], [12.4769, 41.8587], [12.4565, 41.8375], [12.4300, 41.8090], [12.3980, 41.7900], [12.3600, 41.7905], [12.3300, 41.7740], [12.2960, 41.7577]],
                     "cue": "Ostiense", "label": "via Ostiense", "label_top": 872, "label_left": 775}]},
        {"type": "print", "cue": "come", "img": "File:55 Piazzale delle Corporazioni Ostia Antica 2006-09-08.jpg", "credit": "Foto Marie-Lan Nguyen · CC BY 2.5", "maxw": 1000,
         "chip": {"text": "Ostia antica · Piazzale delle Corporazioni", "cue": "ricchezze"}},
    ],
    closing={"cue": "Ora", "img": "File:Villa papagni 1.jpg", "credit": "Foto Panek · CC BY-SA 4.0", "from": [0.5, 0.55]},
    credits_short="Panek (CC BY-SA 4.0); T. Galle, 1606 (pubblico dominio); Johny SYSEL (CC BY 4.0); Marie-Lan Nguyen (CC BY 2.5). Mappa: OpenStreetMap.",
)

# ---------------------------------------------------------------- XI · Marconi
EP["marconi"] = dict(
    account="Marconi", color="#7E5A2E", mun="XI", music="bed_a",
    street={"kind": "Via", "name": "Oderisi da Gubbio"}, hook=CIAO,
    narration="Via Oderisi da Gubbio. Ci passi ogni giorno. Ma chi era? Un miniatore del Duecento: decorava a mano le pagine dei libri. "
              "Nasce a Gubbio intorno al 1240, vive a Bologna, e muore a Roma nel 1299. "
              "Nessun libro porta la sua firma, ma gli attribuiscono, per esempio, la Bibbia di Corradino, oggi a Baltimora. "
              "La sua fama era enorme: Dante lo incontra in Purgatorio, tra i superbi, e gli fa dire che la gloria passa in fretta: "
              "«Credette Cimabue ne la pittura tener lo campo, e ora ha Giotto il grido». Ora lo sai: questa via ricorda un artista che Dante incontrò nell'aldilà.",
    opening={"img": "File:Drinking fountain in Via Oderisi da Gubbio, Rome, Italy.jpg", "credit": "Foto Dieterdreist · CC BY 4.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "photo", "cue": "Un", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 7, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Miniature bolognesi del Duecento", "cue": "libri"}},
        {"type": "print", "cue": "Nasce", "img": "File:Gubbio palazzo dei Consoli xilografia.jpg", "credit": "Giuseppe Barberis · pubblico dominio",
         "namecard": {"title": "Oderisi da Gubbio", "sub": "miniatore · 1240 circa – 1299", "cue": ["Gubbio", 2]}},
        {"type": "photo", "cue": "Nessun", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 3, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Una Bibbia miniata a Bologna, 1250 circa", "cue": "Corradino"}},
        {"type": "print", "cue": "fama", "img": "File:Attilio Razzolini - La Divina Commedia, 1902, 048 - Purgatorio Canto XI.jpg", "credit": "Attilio Razzolini, 1902 · pubblico dominio", "maxw": 1000,
         "chip": {"text": "Purgatorio, canto XI · i superbi", "cue": "superbi"}},
        {"type": "photo", "cue": "Credette", "img": "File:Bologna, biblia sacra, 1250 circa, pluteo 6 dex 1, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.06], "dark": 0.42,
         "quote": {"lines": ["«Credette Cimabue", "ne la pittura", "tener lo campo,", "e ora ha Giotto", "il grido»"], "cue": "Credette", "size": 92, "top": 470, "pitch": 104},
         "hide_subs": True},
    ],
    closing={"cue": ["Ora", 2], "img": "File:Drinking fountain in Via Oderisi da Gubbio, Rome, Italy.jpg", "credit": "Foto Dieterdreist · CC BY 4.0", "from": [0.5, 0.5]},
    credits_short="Dieterdreist (CC BY 4.0); Sailko (CC BY 3.0); Giuseppe Barberis; Attilio Razzolini, 1902 (pubblico dominio).",
)

# ---------------------------------------------------------------- XII · Monteverde
EP["monteverde"] = dict(
    account="Monteverde", color="#2F6B45", mun="XII", music="bed_b",
    street={"kind": "Via di", "name": "Donna Olimpia"}, hook=CIAO,
    narration="Via di Donna Olimpia. Ci passi ogni giorno. Ma chi era? Olimpia Maidalchini nasce a Viterbo nel 1592. Il padre la vuole in convento, ma lei si rifiuta. "
              "Sposa giovanissima, resta presto vedova, e si risposa con un nobile romano, Pamphilio Pamphilj. "
              "Il fratello di lui diventa papa, Innocenzo Decimo, e chi vuole arrivare al papa deve passare da lei. "
              "Roma la chiama la papessa, e Pasquino non la risparmia. Morto il papa, lascia Roma: muore in esilio, di peste, nel 1657, lasciando due milioni di scudi. "
              "Ora lo sai. E se il 7 gennaio vedi passare una carrozza in fiamme, la leggenda dice che è lei.",
    display=[["Innocenzo", "Decimo,", "X,"]],
    opening={"img": "File:Casino del Bel Respiro, villa Doria Pamphilj.JPG", "credit": "Foto LPLT · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.47, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Olimpia", 2], "img": "File:Portrait of Olimpia Maidalchini Pamphilj by Diego Velázquez.jpg", "credit": "Ritratto attribuito a Velázquez · pubblico dominio",
         "namecard": {"title": "Olimpia Maidalchini", "sub": "«la papessa» · 1592–1657", "cue": "Maidalchini"}},
        {"type": "date", "cue": "Sposa", "big": "1612", "small": ["il secondo marito:", "Pamphilio Pamphilj"]},
        {"type": "print", "cue": ["Il", 2], "img": "File:La Principessa Olimpia Maidalchini a Colloquio con il Pontefice Innocenzo X.jpg", "credit": "Guglielmo De Sanctis · pubblico dominio",
         "maxw": 1000, "chip": {"text": "Olimpia e Innocenzo X, dipinto di Guglielmo De Sanctis", "cue": "Innocenzo"}},
        {"type": "photo", "cue": ["Roma", 1], "img": "File:Pasquino-Rome-May-2009.jpg", "credit": "Foto Acediscovery · CC BY 4.0", "zoom": [1.0, 1.07],
         "chip": {"text": "Pasquino, la statua parlante", "cue": "Pasquino"}},
        {"type": "photo", "cue": "Morto", "img": "File:San Martino al Cimino 2011 11 01 tomba Donna Olimpia.jpg", "credit": "Foto Blackcat · CC BY-SA 3.0", "zoom": [1.0, 1.07],
         "chip": {"text": "La sua tomba, nell'abbazia di San Martino al Cimino", "cue": "esilio"}},
    ],
    closing={"cue": "Ora", "img": "File:Ponte Sisto at night.jpg", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="LPLT, Livioandronico2013 (CC BY-SA 4.0); ritratto attribuito a Velázquez; Guglielmo De Sanctis (pubblico dominio); Acediscovery (CC BY 4.0); Blackcat (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- XIII · Aurelio
EP["aurelio"] = dict(
    account="Aurelio", color="#7F6219", mun="XIII", music="canossa",
    street={"kind": "Via", "name": "Gregorio VII"}, hook=CIAO,
    narration="Via Gregorio Settimo. Ci passi ogni giorno. Ma chi era? Ildebrando nasce intorno al 1015 a Soana, e nel 1073 diventa papa con il nome di Gregorio Settimo. "
              "Vuole che sia il papa, e non l'imperatore, a nominare i vescovi. Quando l'imperatore Enrico Quarto si ribella, Gregorio lo scomunica. "
              "Nel gennaio del 1077, sotto una bufera di neve, Enrico aspetta in ginocchio per tre giorni e tre notti davanti al castello di Canossa, per ottenere il perdono del papa. "
              "Da qui nasce il nostro «andare a Canossa». Ma Enrico si vendica: nel 1084 entra a Roma, e Gregorio si chiude in Castel Sant'Angelo. "
              "Lo liberano i Normanni, che però saccheggiano la città. Costretto a fuggire, muore in esilio a Salerno nel 1085. "
              "Ora lo sai: questa via porta il nome del papa di Canossa.",
    display=[["Gregorio", "Settimo.", "VII."], ["Enrico", "Quarto", "IV"]],
    sfx=AURELIO_SFX, music_delay=0.4,
    # musica a punti (secondi del video, dB): introduzione più presente, culmine da «andare a Canossa» più basso sotto la voce, coda sul cartello
    music_env=[[0, -10], [23.2, -10], [24.4, -16], [35.7, -16], [36.4, -20], [56.6, -20], [57.4, -14], [60.5, -14], [61.4, -4]],
    opening={"img": "File:Via San Gregorio VII (Roma).jpg", "credit": "Foto Ruthven · CC0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=AURELIO_SCENES,
    closing={"cue": "Ora", "img": "File:Via San Gregorio VII (Roma).jpg", "credit": "Foto Ruthven · CC0", "from": [0.5, 0.5]},
    credits_short="Ruthven (CC0); G. B. de' Cavalieri; rotolo dell'Exultet; F. Hottenroth; E. Schwoiser; J. Foxe; Donizone; Ottone di Frisinga; G. B. Piranesi; L. Pogliaghi (pubblico dominio); ReneeWrites (CC BY 4.0); Fabiour, Adert (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- XIV · Primavalle
EP["primavalle"] = dict(
    account="Primavalle", color="#9C3F5E", mun="XIV", music="bed_b",
    street={"kind": "Via", "name": "Mattia Battistini"}, hook="Il capolinea della metro A.",
    narration="Battistini. Per molti è solo il capolinea della metro A. Ma chi era? Mattia Battistini nasce a Roma nel 1856. "
              "Si iscrive a medicina, ma lascia gli studi per il canto, e a ventidue anni debutta al Teatro Argentina. Canta nei grandi teatri, da Buenos Aires a Londra. "
              "Dal 1892, per ventitré stagioni di fila, è la stella dell'opera in Russia, il cantante preferito dello zar: lo chiamano «il re dei baritoni e il baritono dei re». "
              "Massenet adatta per lui la parte di Werther, nata per tenore. Ascolta la sua voce: è il 1906. Ora lo sai: la metro A finisce sulla via del re dei baritoni.",
    recording={"file": REC, "start": 11.0, "dur": 5.4, "gain_db": 2.5, "after": "1906."},
    opening={"img": "File:Battistini Metro A Station in 2022.01.jpg", "credit": "Foto CAPTAIN RAJU · CC BY-SA 4.0", "from": [0.5, 0.55], "to": [0.46, 0.55]},
    scenes=[
        {"type": "photo", "cue": "Mattia", "img": "File:Busto Mattia Battistini.jpg", "credit": "Foto Ersugo · CC BY 4.0", "zoom": [1.0, 1.07], "from": [0.5, 0.4], "to": [0.5, 0.36],
         "namecard": {"title": "Mattia Battistini", "sub": "baritono · 1856–1928", "cue": "nasce"}},
        {"type": "photo", "cue": "Si", "img": "File:Roma - Museo del Teatro Argentina - 2024-09-22 09-52-14 001.jpg", "credit": "Foto Beshevl · CC BY-SA 4.0", "zoom": [1.0, 1.07],
         "chip": {"text": "1878 · debutto al Teatro Argentina, Roma", "cue": "Argentina"}},
        {"type": "print", "cue": "Canta", "img": "File:O Barytono Battistini - Diario Illustrado (14Nov1888).png", "credit": "Diario Illustrado, Lisbona 1888 · pubblico dominio", "maxh": 600,
         "chip": {"text": "Buenos Aires, Madrid, Londra, Vienna, Parigi", "cue": "Londra"}},
        {"type": "photo", "cue": "Dal", "img": "File:Санкт-Петербург, Мариинский театр, фасад (edited version).jpg", "credit": "Foto Nikolai Bulykin · CC BY-SA 4.0", "zoom": [1.0, 1.07],
         "chip": {"text": "Russia · 23 stagioni di fila, 1892–1916", "cue": "Russia"}},
        {"type": "photo", "cue": ["lo", 1], "img": "File:Teatro di Argentina Roma.jpg", "credit": "Foto Jensens · pubblico dominio", "zoom": [1.0, 1.06], "dark": 0.35,
         "quote": {"lines": ["«il re dei baritoni", "e il baritono dei re»"], "cue": "chiamano", "size": 100, "pitch": 112}},
        {"type": "print", "cue": "Massenet", "img": "File:Théâtre National de l'Opéra-Comique. Drame lyrique d'après Goethe par MM. Edouard Blau, Paul Milliet et Georges Hartmann. Werther... Musique de J. Massenet... (affiche) - btv1b90155718.jpg",
         "credit": "Manifesto di Werther, 1893 · pubblico dominio", "chip": {"text": "Werther · San Pietroburgo, 1902", "cue": "Werther"}},
        {"type": "voice", "cue": "Ascolta", "img": "File:Busto Mattia Battistini.jpg", "crop": [0.22, 0.08, 0.80, 0.62], "credit": "Registrazione Victor 92046, 1906 · pubblico dominio",
         "sub": "1906 · Verdi, Ernani: «O sommo Carlo»"},
    ],
    closing={"cue": "Ora", "img": "File:Roma metro A capolinea Battistini.jpg", "credit": "Foto Blackcat · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="CAPTAIN RAJU, Beshevl, Nikolai Bulykin, Blackcat (CC BY-SA 4.0); Ersugo (CC BY 4.0); Diario Illustrado, 1888; manifesto di Werther; Jensens; registrazione Victor 92046, 1906 (pubblico dominio).",
)

# ---------------------------------------------------------------- XV · Cassia
EP["cassia"] = dict(
    account="Cassia", color="#4B4F7A", mun="XV", music="bed_a",
    street={"kind": "Via", "name": "Vibio Mariano"}, hook=CIAO,
    narration="Via Vibio Mariano. Ci passi ogni giorno. Ma chi era? La sua tomba la conosci benissimo: è quella che tutti chiamano «Tomba di Nerone». Ma Nerone non c'entra. "
              "In quel sarcofago, nel terzo secolo, fu sepolto Publio Vibio Mariano, proconsole e governatore della Sardegna, con la moglie Regina Maxima. "
              "La leggenda di Nerone nasce nel Medioevo. E nel dicembre del 1804 la tomba entra nella storia un'altra volta: "
              "il pallone partito da Parigi per l'incoronazione di Napoleone, dopo milleseicento chilometri, ci si schianta contro. Un cattivo presagio, si disse. "
              "Ora lo sai: la Tomba di Nerone è la sua.",
    opening={"img": "File:Tomba di Nerone sulla Cassia 04.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["La", 1], "img": "File:Tomba di Nerone sulla Cassia 18.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "zoom": [1.0, 1.07], "dark": 0.2,
         "quote": {"lines": ["«Tomba di Nerone»"], "cue": ["Tomba", 2], "size": 112}},
        {"type": "print", "cue": ["Ma", 2], "img": "File:Grafmonument aan de Via Cassia, RP-P-OB-105.447.jpg", "credit": "Stampa del 1558, Rijksmuseum · CC0",
         "namecard": {"title": "Publio Vibio Mariano", "sub": "proconsole · III secolo d.C.", "cue": "Publio"}},
        {"type": "print", "cue": "leggenda", "img": "File:Grafmonument aan de Via Cassia, RP-P-2016-887-21.jpg", "credit": "Stampa del 1551, Rijksmuseum · CC0",
         "chip": {"text": "La «Tomba di Nerone» in una stampa del 1551", "cue": "Medioevo"}},
        {"type": "date", "cue": "dicembre", "big": "1804", "small": ["il pallone di Garnerin", "per l'incoronazione di Napoleone"]},
        {"type": "date", "cue": "dopo", "big": "1600 KM", "small": ["da Parigi alla Cassia", "in circa 22 ore"]},
        {"type": "photo", "cue": "Un", "img": "File:Tomba di Nerone-2020.jpg", "credit": "Foto Max1512 · CC BY-SA 4.0", "zoom": [1.0, 1.07], "dark": 0.3,
         "quote": {"lines": ["«un cattivo", "presagio»"], "cue": "cattivo", "size": 120, "pitch": 130}},
    ],
    closing={"cue": "Ora", "img": "File:Tomba di Nerone sulla Cassia 04.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="Saverio.G, Max1512 (CC BY-SA 4.0); stampe del 1551 e del 1558, Rijksmuseum (CC0).",
)


# ---------------------------------------------------------------- versione 2
# Testi, scene, musiche e suoni nuovi delle altre puntate: v2/episodes.py (Aurelio è qui sopra)
sys.path.insert(0, f"{ROOT}/v2")
from episodes import V2
for _slug, _over in ([] if os.environ.get("NO_V2") else V2.items()):     # NO_V2=1: le puntate come nella versione 1
    _over = dict(_over)
    _patch = _over.pop("scene_patch", None)
    EP[_slug].update(_over)
    if _patch:
        EP[_slug]["scenes"] = [_patch.get(i, s) for i, s in enumerate(EP[_slug]["scenes"])]

# ---------------------------------------------------------------- seconde puntate (ep2/episodes.py)
sys.path.insert(0, f"{ROOT}/ep2")
import episodes2_loader  # noqa: E402  (vedi ep2/episodes2_loader.py)
EP.update(episodes2_loader.load(EP))

# ---------------------------------------------------------------- formato 3 (v3/episodes3.py, linee guida del 12 novembre 2026)
if not os.environ.get("NO_V3"):
    sys.path.insert(0, f"{ROOT}/v3")
    import importlib.util as _ilu
    _sp = _ilu.spec_from_file_location("episodes3", f"{ROOT}/v3/episodes3.py")
    _m3 = _ilu.module_from_spec(_sp)
    _sp.loader.exec_module(_m3)
    EP.update(_m3.make(EP))
    # puntate 3 e 4 (v34/episodes34.py)
    _sp4 = _ilu.spec_from_file_location("episodes34", f"{ROOT}/v34/episodes34.py")
    _m4 = _ilu.module_from_spec(_sp4)
    _sp4.loader.exec_module(_m4)
    EP.update(_m4.make(EP))


# ---------------------------------------------------------------- controllo e scrittura
def check_cue(tokens, cue, where):
    text, nth = (cue, 1) if isinstance(cue, str) else cue
    k = 0
    for i, t in enumerate(tokens):
        if norm(t) == norm(text):
            k += 1
            if k == nth:
                return " ".join(tokens[max(0, i - 3):i]) + " [" + t + "] " + " ".join(tokens[i + 1:i + 4])
    raise SystemExit(f"{where}: appiglio non trovato {cue}")


def build(slug):
    e = json.loads(json.dumps(EP[slug]))
    m = {"slug": slug, "account": e["account"], "color": e["color"], "mun": e["mun"], "street": e["street"], "hook": e["hook"],
         "narration": e["narration"], "voice": f"{ROOT}/work/{slug}/voice.wav", "words": f"{ROOT}/work/{slug}/words.json",
         "music": f"{ROOT}/music/{e['music']}.mp3",
         "image_credits": "Immagini: " + e["credits_short"]}
    if slug == "marconi":
        m["sources_short"] = "Wikipedia, Wikisource, Wikidata, Wikimedia Commons"
    for k in ("recording", "display", "sfx", "music_gain_db", "music_start", "music_lift_db", "music_env", "music_delay", "music_auto", "question_cue"):
        if k in e:
            m[k] = e[k]
    tokens = re.sub(r"\s+", " ", e["narration"]).strip().split(" ")
    report = []

    def fix(spec, where):
        if "img" in spec:
            spec["file"] = P(spec.pop("img"))
        for key in ("cue",):
            if key in spec:
                report.append(f"  {where:>10}: {check_cue(tokens, spec[key], where)}")
        for sub in ("namecard", "chip", "quote", "fx"):
            if sub in spec and "cue" in spec[sub]:
                report.append(f"  {where + '.' + sub:>10}: {check_cue(tokens, spec[sub]['cue'], where)}")
        for pl in spec.get("places", []) + spec.get("routes", []):
            if "cue" in pl:
                report.append(f"  {'luogo':>10}: {check_cue(tokens, pl['cue'], where)}")
        return spec

    if e.get("format") == 3:
        m["format"] = 3
        m["hook3"] = fix(e["hook3"], "aggancio")
        m["subs_from"] = e["subs_from"]
        report.append(f"  {'sottotit.':>10}: {check_cue(tokens, e['subs_from'], 'sottotitoli')}")
        report.append(f"  {'domanda':>10}: {check_cue(tokens, e['closing']['q_cue'], 'domanda')}")
        m["fonti"] = e.get("fonti", "")
        e["opening"] = dict(e["hook3"])
    m["opening"] = fix(e["opening"], "apertura")
    m["scenes"] = [fix(s, f"scena{i + 1}") for i, s in enumerate(e["scenes"])]
    m["closing"] = fix(e["closing"], "chiusura")
    if "recording" in m:
        report.append(f"  {'registr.':>10}: {check_cue(tokens, m['recording']['after'], 'registrazione')}")
    for x in m.get("sfx", []):
        if x.get("cue"):
            report.append(f"  {'suono':>10}: {check_cue(tokens, x['cue'], 'suono')}  ({x['file'].rsplit('/', 1)[-1]})")
    json.dump(m, open(f"{ROOT}/material/{slug}.json", "w"), ensure_ascii=False, indent=1)
    print(f"{slug}: {len(tokens)} parole, {len(m['scenes'])} scene")
    print("\n".join(report))


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--text":
        # solo il testo, per generare le voci prima che le immagini siano pronte
        for slug in (args[1:] or list(EP)):
            path = f"{ROOT}/material/{slug}.json"
            try:
                m = json.load(open(path))
            except FileNotFoundError:
                m = {"slug": slug}
            m["narration"] = EP[slug]["narration"]
            json.dump(m, open(path, "w"), ensure_ascii=False, indent=1)
        print("testi scritti")
    else:
        for slug in (args or list(EP)):
            build(slug)
```

## v2/texts.py

```python
# Testi della versione 2 (più ricchi, voce entro i 60 secondi). Fatti controllati sulle voci di Wikipedia in italiano (data/wiki).
T = {}
T["prati"] = ("Via Cola di Rienzo. Ci passi ogni giorno. Ma chi era? Nicola di Lorenzo nasce a Roma nel 1313, figlio di un oste e di una lavandaia. "
    "Diventa notaio e oratore brillante, e passa le giornate tra le rovine a leggere le iscrizioni antiche: sogna la grandezza di Roma. "
    "Nel 1347 sale in Campidoglio e governa la città con il titolo di tribuno. Cacciato da Roma, fugge travestito da frate. "
    "Quando torna, nel 1354, il popolo gli si rivolta contro: prova a scappare vestito da poveraccio, ma lo riconoscono dai braccialetti dorati, e lo uccidono. "
    "Cinque secoli dopo, Richard Wagner gli dedica un'opera: Rienzi. Ora lo sai: nel 1889 il nuovo rione Prati gli dedicò la sua strada principale.")
T["trieste"] = ("Viale Regina Margherita. Ci passi ogni giorno. Ma chi era? Margherita di Savoia nasce a Torino nel 1851, e nel 1878 diventa la prima regina d'Italia, accanto al marito Umberto Primo. "
    "Elegante e colta, incanta anche i poeti: Giosuè Carducci le dedica un'ode. "
    "A Napoli, secondo la tradizione, un pizzaiolo le offre una pizza con i colori della bandiera: pomodoro, mozzarella e basilico. È la Margherita. "
    "Era anche un'alpinista esperta: nel 1893 sale sul Monte Rosa per inaugurare la Capanna Margherita, ancora oggi il rifugio più alto d'Europa. "
    "E grazie a una sua borsa di studio, il giovane Giacomo Puccini può studiare al Conservatorio di Milano. Ora lo sai: questo viale porta il nome della prima regina d'Italia.")
T["montesacro"] = ("Piazza Menenio Agrippa. Ci passi ogni giorno. Ma chi era? Agrippa Menenio fu console di Roma nel 503 avanti Cristo. "
    "Nove anni dopo, secondo la tradizione, la plebe, schiacciata dai debiti e dalle prepotenze dei patrizi, lascia la città e si ritira proprio qui, sul Monte Sacro. Roma resta senza braccia. "
    "A convincerla a tornare è lui, con un racconto: se le braccia smettono di lavorare, lo stomaco resta senza cibo, e alla fine deperisce tutto il corpo, braccia comprese. "
    "La plebe torna, e ottiene i suoi difensori: i tribuni della plebe. Menenio muore poco dopo, così povero che il funerale lo paga lo Stato. "
    "Ora lo sai: questa piazza ricorda l'uomo che fece scendere la plebe dal Monte Sacro.")
T["pietralata"] = ("Via Galla Placidia. Ci passi ogni giorno. Ma chi era? Figlia dell'imperatore Teodosio, Galla Placidia nasce a Costantinopoli alla fine del quarto secolo. "
    "Nel 410 i Visigoti di Alarico saccheggiano Roma e la portano via come ostaggio. Poi diventa la loro regina: il re Ataulfo la sposa vestito alla romana, "
    "e come dono di nozze le restituisce parte del bottino di Roma. Rimasta vedova, i Goti la riconsegnano ai Romani in cambio di grano. "
    "Sposa il generale Costanzo, futuro imperatore, e diventa Augusta. Quando il figlio Valentiniano sale al trono da bambino, è lei a governare l'Impero d'Occidente. "
    "A Ravenna, sotto un cielo di stelle, c'è il mausoleo che porta il suo nome. Ora lo sai: questa via porta il nome di un'imperatrice.")
T["centocelle"] = ("Piazza San Felice da Cantalice. Ci passi davanti alla chiesa. Ma chi era? Felice nasce nel 1515 a Cantalice, in una famiglia di contadini poveri. "
    "Fa il pastore e il bracciante fino a ventotto anni, poi entra tra i frati cappuccini. "
    "Lo mandano a Roma, e per quarant'anni gira a piedi nudi per le strade con un sacco sulle spalle, a chiedere l'elemosina per i poveri e i malati. "
    "A chi gli dà qualcosa risponde «Deo gratias». Un giorno, per scherzo, alcuni studenti gli mettono una moneta nel sacco: lui grida che è diventato pesantissimo, e che dentro c'è il demonio. "
    "Nel 1712 diventa il primo cappuccino proclamato santo. Ora lo sai: la chiesa di questa piazza è dedicata a lui.")
T["torreangela"] = ("Via Amico Aspertini. Ci passi ogni giorno. Ma chi era? Un pittore del Rinascimento, nato a Bologna intorno al 1474, figlio e fratello di pittori. "
    "Giorgio Vasari lo descrive come un tipo eccentrico, così veloce da sembrare incredibile: era ambidestro, e dipingeva il chiaro con una mano e lo scuro con l'altra, nello stesso momento. "
    "Da giovane viene a Roma con il padre, e riempie taccuini interi di disegni dall'antico: sarcofagi, statue, rovine. Uno di questi taccuini, il Codice Wolfegg, è arrivato fino a noi. "
    "Tornato a Bologna, affresca l'oratorio di Santa Cecilia insieme a Francesco Francia e Lorenzo Costa. "
    "Ora lo sai: questa via porta il nome di un pittore con due mani da maestro.")
T["cinecitta"] = ("Viale San Giovanni Bosco. Ci passi sotto la grande cupola. Ma chi era? Giovanni Bosco nasce nel 1815 vicino a Castelnuovo d'Asti, figlio di contadini, e a due anni perde il padre. "
    "A nove anni fa un sogno che non dimenticherà più: dedicarsi ai ragazzi. "
    "Impara i giochi di prestigio e le acrobazie dei saltimbanchi, e un giorno ne batte uno di professione: così attira i coetanei, ma prima dello spettacolo li fa pregare. "
    "Per pagarsi gli studi fa il garzone, il cameriere, lo stalliere. Diventato prete a Torino, nel 1846 trova per i ragazzi di strada una tettoia con un pezzo di prato, a Valdocco: lì nascono i Salesiani. "
    "Ora lo sai: la basilica consacrata qui nel 1959 porta il suo nome, e anche questo viale.")
T["garbatella"] = ("Piazza Benedetto Brin. Ci passi ogni giorno. Ma chi era? Benedetto Brin, torinese, classe 1833, era un ingegnere navale. "
    "Progettò le corazzate Duilio e Dandolo, armate con cannoni da cento tonnellate, così potenti da allarmare la marina britannica. "
    "Poi fu il primo al mondo a dare alle corazzate uno scafo d'acciaio. E volle le acciaierie a Terni, lontano dal mare, dove le navi nemiche non potevano colpirle. "
    "Fu più volte ministro della Marina, e anche degli Esteri. "
    "Ora lo sai: qui, il 18 febbraio 1920, il re posò la prima pietra della Garbatella, nata per i lavoratori del porto fluviale. Per questo tante sue strade ricordano il mondo del mare.")
T["torrino"] = ("Viale Beato Battista Spagnoli. Ci passi ogni giorno. Ma chi era? Battista Spagnoli, detto il Mantovano, nasce a Mantova nel 1448 e diventa frate carmelitano: nel 1513 guiderà tutto l'ordine. "
    "È amico di Mantegna e di Pico della Mirandola, e frequenta la corte di Isabella d'Este. Scrive più di cinquantamila versi in latino. "
    "Le sue ecloghe diventano un classico: Lutero ricorderà che fu il primo poeta che lesse da bambino, ed Erasmo lo chiama il Virgilio cristiano. "
    "Persino Shakespeare lo cita, in Pene d'amor perdute, come il «vecchio Mantovano»: e molti lettori hanno creduto che parlasse di Virgilio. "
    "Ora lo sai: questo viale porta il nome di un poeta citato da Shakespeare.")
T["ostia"] = ("Piazza Anco Marzio. Ci passi ogni giorno. Ma chi era? Secondo la tradizione, Anco Marzio fu il quarto re di Roma, dal 641 al 616 avanti Cristo. "
    "Era nipote di Numa Pompilio, il re amante della pace. Ma lui fece la guerra ai Latini, fino a conquistare Ficana, vicino all'odierna Acilia. "
    "A Roma fortificò il Gianicolo, costruì il primo ponte di legno sul Tevere, il Ponte Sublicio, e la prima prigione. Aprì la via Ostiense, con le saline. "
    "E alla foce del Tevere fondò Ostia, la prima colonia romana: come se già sapesse che lì sarebbero arrivate le ricchezze di tutto il mondo. "
    "Ora lo sai: questa piazza porta il nome del re che fondò Ostia.")
T["marconi"] = ("Via Oderisi da Gubbio. Ci passi ogni giorno. Ma chi era? Un miniatore del Duecento: decorava a mano, con oro e colori, le pagine dei libri. "
    "Nasce a Gubbio intorno al 1240, vive a Bologna, e muore a Roma nel 1299. Gli attribuiscono, per esempio, la Bibbia di Corradino, oggi a Baltimora. "
    "Dante lo incontra in Purgatorio, tra i superbi piegati sotto massi pesanti, e lo saluta come l'onore di Gubbio e dell'arte che a Parigi chiamano alluminare. "
    "Ma Oderisi, ormai umile, risponde che le pagine di Franco Bolognese sono più belle delle sue, e che la gloria passa in fretta: "
    "«Credette Cimabue ne la pittura tener lo campo, e ora ha Giotto il grido». Ora lo sai: questa via ricorda un artista che Dante incontrò nell'aldilà.")
T["monteverde"] = ("Via di Donna Olimpia. Ci passi ogni giorno. Ma chi era? Olimpia Maidalchini nasce a Viterbo nel 1592. Il padre la vuole in convento, ma lei si rifiuta. "
    "Resta presto vedova, e si risposa con un nobile romano, Pamphilio Pamphilj. Il fratello di lui diventa papa, Innocenzo Decimo, e chi vuole arrivare al papa deve passare da lei. "
    "Roma la chiama la papessa, o la Pimpaccia. Quando il papa muore, i Pamphilj evitano perfino di pagargli il funerale. "
    "Il nuovo papa la esilia, e lei muore di peste nel 1657, lasciando due milioni di scudi. "
    "Ora lo sai. E se il 7 gennaio vedi una carrozza in fiamme correre verso ponte Sisto, la leggenda dice che è lei.")
T["cassia"] = ("Via Vibio Mariano. Ci passi ogni giorno. Ma chi era? La sua tomba la conosci benissimo: è quella che tutti chiamano «Tomba di Nerone». Ma Nerone non c'entra. "
    "In quel sarcofago, nel terzo secolo, fu sepolto Publio Vibio Mariano, proconsole e governatore della Sardegna, con la moglie Regina Maxima. La leggenda di Nerone nasce nel Medioevo. "
    "E nel dicembre del 1804 la tomba entra nella storia un'altra volta: per l'incoronazione di Napoleone, da Notre-Dame parte un pallone con tremila lampioncini e una corona imperiale. "
    "Dopo milleseicento chilometri ci si schianta contro, perde la corona, e finisce nel lago di Bracciano. Un cattivo presagio, si disse. "
    "Ora lo sai: la Tomba di Nerone è la sua.")
```

## v2/episodes.py

```python
"""Versione 2 di «Chi era?»: per ogni puntata, i campi che sostituiscono quelli della prima versione in build_materials.py.

Musica: quattro brani per epoca (ElevenLabs, flow uAzEWzFpWbBVAgZSib6n), livellati in automatico sotto la voce (music_auto).
Suoni: data/sfx/*.wav, tutti portati a -20 LUFS: il guadagno è quindi rispetto alla voce (circa -20 LUFS).
"""
from texts import T

ROOT = "/home/claude/davicino"
SFX = f"{ROOT}/data/sfx"
AUTO = {"under_db": -14.0, "end_db": -7.0, "keep": 0.4}


def sfx(name, cue, gain, offset=0.0, **kw):
    return dict(file=f"{SFX}/{name}.wav", cue=cue, gain_db=gain, offset=offset, **kw)


V2 = {slug: {"narration": text} for slug, text in T.items()}

# ---------------------------------------------------------------- I · Prati (Medioevo)
V2["prati"].update(
    music="medievale_a", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": "Nicola", "img": "File:Cola di Rienzo tribuno di Roma.jpg", "credit": "Ritratto inciso · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Cola di Rienzo", "sub": "tribuno di Roma · 1313–1354", "cue": "nasce"}},
        {"type": "photo", "cue": "Diventa", "img": "File:Bronce de Vespasiano.jpg", "credit": "Lex de imperio Vespasiani · foto Paulusgreat, pubblico dominio",
         "zoom": [1.05, 1.16], "from": [0.5, 0.30], "to": [0.5, 0.52], "dark": 0.1,
         "chip": {"text": "La legge di Vespasiano, ritrovata da Cola in Laterano", "cue": "iscrizioni"}},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Cola di Rienzo brings the new constitution to the Romans.jpg", "credit": "Hermann Vogel · pubblico dominio",
         "zoom": [1.0, 1.07], "chip": {"text": "1347 · tribuno di Roma", "cue": "tribuno."}},
        {"type": "photo", "cue": "Cacciato", "img": "File:Campidoglio - Cola di Rienzo 1260047.JPG", "credit": "Monumento di G. Masini, 1887 · foto Lalupa, CC BY-SA 3.0",
         "zoom": [1.0, 1.10], "from": [0.5, 0.35], "to": [0.5, 0.28], "dark": 0.15},
        {"type": "print", "cue": "Quando", "img": "File:Giovanni Battista Piranesi, Piazza del Campidoglio, 1774, KKSgb9860-111, Statens Museum for Kunst.jpg",
         "credit": "G. B. Piranesi, 1774 · pubblico dominio", "maxw": 1000, "crop": [0.03, 0.04, 0.97, 0.96], "zoom": [1.0, 1.06],
         "fx": {"kind": "fire", "cue": "rivolta"}, "chip": {"text": "8 ottobre 1354 · l'assalto al Campidoglio", "cue": "1354,"}},
        {"type": "print", "cue": "Cinque", "img": "File:Illustration of the last scene of Act3 of 'Rienzi' by Wagner at the Théâtre Lyrique 1869 - Bauer 1983p31.jpg",
         "credit": "Rienzi al Théâtre Lyrique, 1869 · pubblico dominio", "maxw": 1000, "zoom": [1.0, 1.07],
         "chip": {"text": "Rienzi, l'opera di Wagner (1842)", "cue": "Rienzi."}},
    ],
    sfx=[sfx("riot", "rivolta", -12, -0.3, dur=5.5, fade_out=1.5)],
    credits_short="Jordiferrer (CC BY-SA 4.0); Paulusgreat; Hermann Vogel; G. B. Piranesi, 1774; Théâtre Lyrique, 1869; cartolina d'epoca (pubblico dominio); Lalupa (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- X · Ostia (Roma antica)
OSTIA_RIVER = [[12.4702, 41.9203], [12.4743, 41.9068], [12.4636, 41.8991], [12.4718, 41.8916], [12.4796, 41.8886], [12.4699, 41.8774], [12.477, 41.863], [12.4606, 41.8554], [12.4713, 41.847], [12.4404, 41.8264], [12.4231, 41.8321], [12.4163, 41.8012], [12.4105, 41.7978], [12.3856, 41.7958], [12.3444, 41.8056], [12.3392, 41.7963], [12.3082, 41.7978], [12.2858, 41.7885], [12.2782, 41.7717], [12.2864, 41.7563], [12.254, 41.7452], [12.236, 41.741]]
OSTIA_COAST = [[12.150, 41.96], [12.196, 41.857], [12.207, 41.80], [12.218, 41.770], [12.232, 41.742], [12.255, 41.737], [12.280, 41.730], [12.310, 41.715], [12.360, 41.690], [12.42, 41.65]]
OSTIA_MAP = {
    "sea": OSTIA_COAST + [[12.0, 41.60], [12.0, 41.96]], "coast": OSTIA_COAST, "river": OSTIA_RIVER,
    "bbox": [12.20, 12.52, 41.70, 41.92], "box": [30, 400, 1050, 1270], "credit": "Mappa schematica", "sea_color": "#125072",
    "sea_label": {"text": "mar Tirreno", "top": 1215, "left": 60}, "river_label": {"text": "Tevere", "top": 690, "left": 610},
}
V2["ostia"].update(
    music="antica_2", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": "Secondo", "img": "File:Portret van Ancus Martius, RP-P-OB-7632.jpg", "credit": "Ritratto inciso, Rijksmuseum · CC0",
         "crop": [0.08, 0.10, 0.92, 0.72], "zoom": [1.0, 1.07],
         "namecard": {"title": "Anco Marzio", "sub": "IV re di Roma · 641–616 a.C.", "cue": ["Anco", 2]}},
        {"type": "coin", "cue": ["Era", 2], "img": "File:C. Marcius Censorinus Cr346-1b.jpg", "credit": "Foto Johny SYSEL · CC BY 4.0",
         "circle": [0.2497, 0.4932, 0.485], "chip": {"text": "Numa Pompilio e Anco Marzio su un denario romano", "cue": "Numa"}},
        dict(OSTIA_MAP, type="map", cue=["Ma", 2], places=[
            {"name": "Ficana", "sub": "vicino all'odierna Acilia", "lon": 12.3595, "lat": 41.7982, "cue": "Ficana", "side": "below"},
            {"name": "Roma", "lon": 12.4830, "lat": 41.8932, "cue": ["Roma", 2], "big": True, "side": "right"},
            {"name": "Ponte Sublicio", "lon": 12.4752, "lat": 41.8833, "cue": "Sublicio", "side": "left"}], routes=[]),
        {"type": "photo", "cue": ["prima", 1], "img": "File:Italy-0567 - Mamertine Prison (5173509800).jpg", "credit": "Carcere Mamertino · foto Dennis G. Jarvis, CC BY-SA 2.0",
         "zoom": [1.0, 1.08], "dark": 0.1, "chip": {"text": "Il Tulliano, il carcere più antico di Roma", "cue": "prigione."}},
        dict(OSTIA_MAP, type="map", cue="Aprì", places=[
            {"name": "Ficana", "sub": "vicino all'odierna Acilia", "lon": 12.3595, "lat": 41.7982, "cue": "Ficana", "side": "below"},
            {"name": "Roma", "lon": 12.4830, "lat": 41.8932, "cue": ["Roma", 2], "big": True, "side": "right"},
            {"name": "Ponte Sublicio", "lon": 12.4752, "lat": 41.8833, "cue": "Sublicio", "side": "left"},
            {"name": "Ostia", "sub": "la prima colonia romana", "lon": 12.2929, "lat": 41.7577, "cue": "Ostia,", "big": True, "side": "right"}],
             routes=[{"points": [[12.4815, 41.8765], [12.4769, 41.8587], [12.4565, 41.8375], [12.4300, 41.8090], [12.3980, 41.7900], [12.3600, 41.7905], [12.3300, 41.7740], [12.2960, 41.7577]],
                      "cue": "Ostiense,", "label": "via Ostiense", "label_top": 872, "label_left": 775}]),
        {"type": "photo", "cue": "come", "img": "File:Decumano Maximus scavi di ostia antica.JPG", "credit": "Ostia antica · foto Stefano Bolognini, CC BY 3.0",
         "zoom": [1.0, 1.10], "from": [0.5, 0.55], "to": [0.5, 0.45], "chip": {"text": "Ostia antica · il Decumano Massimo", "cue": "ricchezze"}},
    ],
    sfx=[sfx("sea", "foce", -13, -0.5, dur=7.0, fade_in=0.8, fade_out=2.0)],
    credits_short="Panek (CC BY-SA 4.0); Rijksmuseum (CC0); Johny SYSEL (CC BY 4.0); Dennis G. Jarvis (CC BY-SA 2.0); Stefano Bolognini (CC BY 3.0). Mappa: OpenStreetMap.",
)

# ---------------------------------------------------------------- XV · Cassia (Roma antica)
V2["cassia"].update(
    music="antica_4", music_auto=AUTO,
    scenes=[
        {"type": "photo", "cue": ["La", 1], "img": "File:Tomba di Nerone sulla Cassia 18.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "zoom": [1.0, 1.07], "dark": 0.2,
         "quote": {"lines": ["«Tomba di Nerone»"], "cue": ["Tomba", 2], "size": 112}},
        {"type": "print", "cue": "In", "img": "File:Grafmonument aan de Via Cassia, RP-P-OB-105.447.jpg", "credit": "Stampa del 1558, Rijksmuseum · CC0", "zoom": [1.0, 1.07],
         "namecard": {"title": "Publio Vibio Mariano", "sub": "proconsole · III secolo d.C.", "cue": "Publio"}},
        {"type": "print", "cue": "leggenda", "img": "File:Grafmonument aan de Via Cassia, RP-P-2016-887-21.jpg", "credit": "Stampa del 1551, Rijksmuseum · CC0", "zoom": [1.0, 1.07],
         "chip": {"text": "La «Tomba di Nerone» in una stampa del 1551", "cue": "Medioevo."}},
        {"type": "photo", "cue": "dicembre", "img": "File:Jacques-Louis David - The Coronation of Napoleon (1805-1807).jpg", "credit": "J.-L. David, L'incoronazione di Napoleone · pubblico dominio",
         "zoom": [1.25, 1.35], "from": [0.30, 0.5], "to": [0.62, 0.5], "chip": {"text": "Notre-Dame · 2 dicembre 1804", "cue": "l'incoronazione"}},
        {"type": "photo", "cue": "parte", "img": "File:T2- d548 - Fig. 306. — Le ballon lancé le jour du couronnement de Napoléon Ier.png",
         "credit": "Louis Figuier, Les merveilles de la science · pubblico dominio", "zoom": [1.0, 1.06], "from": [0.5, 0.70], "to": [0.5, 0.30], "dark": 0.05,
         "fx": {"kind": "twinkle", "seed": 7, "n": 45, "box": [0.22, 0.12, 0.78, 0.55], "color": [255, 220, 150]}},
        {"type": "date", "cue": "Dopo", "big": "1600 KM", "small": ["da Parigi alla Cassia", "in circa 22 ore"]},
        {"type": "photo", "cue": "perde", "img": "File:Lago di Bracciano con Trevignano Romano.jpg", "credit": "Foto Tulumnes · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Il lago di Bracciano", "cue": "Bracciano."}},
        {"type": "photo", "cue": ["Un", 2], "img": "File:Tomba di Nerone-2020.jpg", "credit": "Foto Max1512 · CC BY-SA 4.0", "zoom": [1.0, 1.07], "dark": 0.3,
         "quote": {"lines": ["«un cattivo", "presagio»"], "cue": "cattivo", "size": 120, "pitch": 130}},
    ],
    sfx=[sfx("balloon", "schianta", -10, -1.2)],
    credits_short="Saverio.G, Max1512, Tulumnes (CC BY-SA 4.0); stampe del 1551 e del 1558, Rijksmuseum (CC0); J.-L. David; Louis Figuier (pubblico dominio).",
)

# ---------------------------------------------------------------- XII · Monteverde (Seicento)
V2["monteverde"].update(
    music="rinasc_1", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": ["Olimpia", 2], "img": "File:Portrait of Olimpia Maidalchini Pamphilj by Diego Velázquez.jpg", "credit": "Ritratto attribuito a Velázquez · pubblico dominio",
         "zoom": [1.0, 1.07], "namecard": {"title": "Olimpia Maidalchini", "sub": "«la papessa» · 1592–1657", "cue": "Maidalchini"}},
        {"type": "date", "cue": "Resta", "big": "1612", "small": ["il secondo marito:", "Pamphilio Pamphilj"]},
        {"type": "photo", "cue": ["Il", 2], "img": "File:Retrato del Papa Inocencio X. Roma, by Diego Velázquez.jpg", "credit": "Diego Velázquez, 1650 · pubblico dominio",
         "zoom": [1.35, 1.5], "from": [0.48, 0.28], "to": [0.48, 0.34], "chip": {"text": "Innocenzo X nel ritratto di Velázquez", "cue": "Innocenzo"}},
        {"type": "print", "cue": ["chi", 2], "img": "File:La Principessa Olimpia Maidalchini a Colloquio con il Pontefice Innocenzo X.jpg", "credit": "Guglielmo De Sanctis · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "Olimpia e Innocenzo X, dipinto di G. De Sanctis", "cue": "passare"}},
        {"type": "photo", "cue": ["Roma", 1], "img": "File:Alessandro algardi, Ritratto di Olimpia Maidalchini, 1646-1647.jpg", "credit": "Busto di Alessandro Algardi · foto Sailko, CC BY 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.40], "to": [0.5, 0.36], "dark": 0.35,
         "quote": {"lines": ["«la papessa»", "«la Pimpaccia»"], "cue": "papessa,", "size": 112, "top": 1000, "pitch": 124}},
        {"type": "print", "cue": "Quando", "img": "File:Piazza Navona Rome Italy.jpg", "credit": "Fotocromia di fine Ottocento · Snapshots Of The Past, CC BY-SA 2.0",
         "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "Piazza Navona e Palazzo Pamphilj", "cue": ["Pamphilj", 2]}},
        {"type": "photo", "cue": "nuovo", "img": "File:San Martino al Cimino 2011 11 01 tomba Donna Olimpia.jpg", "credit": "Foto Blackcat · CC BY-SA 3.0", "zoom": [1.0, 1.07],
         "chip": {"text": "1657 · la sua tomba a San Martino al Cimino", "cue": "1657,"}},
    ],
    closing={"cue": "Ora", "img": "File:Ponte Sisto at night.jpg", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5],
             "fx": {"kind": "fire", "cue": "carrozza", "seed": 13}},
    sfx=[sfx("carriage", "carrozza", -11, -0.4, fade_out=1.5, dur=5.5)],
    credits_short="LPLT, Livioandronico2013 (CC BY-SA 4.0); ritratto attribuito a Velázquez; Diego Velázquez; Guglielmo De Sanctis (pubblico dominio); Sailko (CC BY 3.0); Snapshots Of The Past (CC BY-SA 2.0); Blackcat (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- XIV · Primavalle (Ottocento): stesso testo e stessa voce, scene ritoccate
V2.pop("primavalle", None)
V2["primavalle"] = dict(
    music="otto_2", music_auto=AUTO,
    sfx=[sfx("applause", "Ora", -15, -0.6, dur=4.5, fade_in=0.3, fade_out=2.5)],
)

V2["primavalle"]["scene_patch"] = {
    2: {"type": "print", "cue": "Canta", "img": "File:Mattia Battistini (BM 1887,0312.65).jpg", "credit": "Caricatura del 1887, British Museum · pubblico dominio",
        "zoom": [1.0, 1.07], "chip": {"text": "Dall'Europa all'America, in una caricatura del 1887", "cue": "Londra."}}}
V2["primavalle"]["credits_short"] = ("CAPTAIN RAJU, Beshevl, Nikolai Bulykin, Blackcat (CC BY-SA 4.0); Ersugo (CC BY 4.0); caricatura del 1887, British Museum; "
                                     "manifesto di Werther; Jensens; registrazione Victor 92046, 1906 (pubblico dominio).")

# ---------------------------------------------------------------- III · Montesacro (Roma antica)
V2["montesacro"].update(
    music="antica_3", music_auto=AUTO,
    scenes=[
        {"type": "date", "cue": ["Agrippa", 2], "big": "503", "small": ["avanti Cristo"], "top": 500,
         "namecard": {"title": "Menenio Agrippa", "sub": "console di Roma · morto nel 493 a.C.", "cue": "console"}},
        {"type": "print", "cue": "Nove", "img": "File:Uprising of the plebeyans, c. 494 (First secessio plebis).jpg", "credit": "Incisione del 1872 circa · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.08], "chip": {"text": "494 a.C. · la plebe lascia Roma", "cue": "lascia"}},
        {"type": "photo", "cue": "proprio", "img": "File:Q16 Montesacro - riserva Valle Aniene 2989.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "zoom": [1.0, 1.08], "dark": 0.25,
         "quote": {"lines": ["Roma resta", "senza braccia"], "cue": ["senza", 1], "size": 112}},
        {"type": "print", "cue": ["A", 1], "img": "File:Wenceslas Hollar - The belly and the members 2.jpg", "credit": "Wenceslaus Hollar, Seicento · pubblico dominio",
         "maxw": 960, "zoom": [1.0, 1.08], "chip": {"text": "La favola del ventre e delle membra", "cue": "racconto:"}},
        {"type": "print", "cue": "stomaco", "img": "File:Page 73 illustration from The Fables of Æsop (Jacobs).png",
         "credit": "Richard Heighway, The Fables of Æsop · pubblico dominio", "maxw": 980, "zoom": [1.0, 1.06]},
        {"type": "print", "cue": "torna,", "img": "File:Tribuno della plebe - Vecellio Cesare - 1860.jpg", "credit": "Cesare Vecellio, Habiti antichi · pubblico dominio",
         "crop": [0.02, 0.02, 0.50, 0.98], "zoom": [1.0, 1.07], "chip": {"text": "Un tribuno della plebe, nel libro di Cesare Vecellio", "cue": "tribuni"}},
        {"type": "photo", "cue": ["Menenio", 3], "img": "File:Mausoleo di Menenio Agrippa 03.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Via Nomentana · il sepolcro detto di Menenio Agrippa", "cue": "funerale"}},
    ],
    sfx=[sfx("murmur", "lascia", -14, -0.3, dur=7.5, fade_in=0.8, fade_out=2.0)],
    credits_short="Lolli 6207, Saverio.G (CC BY-SA 4.0); incisione del 1872 circa; Wenceslaus Hollar; Richard Heighway; Cesare Vecellio (pubblico dominio); Lalupa, Luca Aless (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- IV · Pietralata (Roma antica)
V2["pietralata"].update(
    music="antica_1", music_auto=AUTO,
    scenes=[
        {"type": "coin", "cue": "Figlia", "img": "File:Galla Placidia (rechts) und ihre Kinder.jpg", "credit": "Medaglione d'oro e vetro, V secolo · pubblico dominio",
         "circle": [0.5, 0.5, 0.48], "namecard": {"title": "Galla Placidia", "sub": "imperatrice · 390 circa – 450", "cue": ["Galla", 2]}},
        {"type": "photo", "cue": ["Nel", 1], "img": "File:Visigoths sack Rome.jpg", "credit": "Joseph-Noël Sylvestre, 1890 · pubblico dominio",
         "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.38], "fx": {"kind": "fire", "cue": "saccheggiano", "seed": 21},
         "chip": {"text": "410 · i Visigoti saccheggiano Roma", "cue": "410"}},
        {"type": "photo", "cue": "Poi", "img": "File:Ataúlfo by Raimundo Madrazo.jpg", "credit": "Raimundo de Madrazo · pubblico dominio",
         "zoom": [1.05, 1.15], "from": [0.5, 0.30], "to": [0.5, 0.26], "chip": {"text": "Ataulfo, re dei Visigoti", "cue": "Ataulfo"}},
        {"type": "print", "cue": "dono", "img": "File:Athaulf's Vermählung mit Placidia - Oscar Pletsch, 1855 - Die deutsche Geschichte in Bildern, 1862.jpg",
         "credit": "Oscar Pletsch, 1855 · pubblico dominio", "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "414 · le nozze, a Narbona", "cue": "bottino"}},
        {"type": "print", "cue": "Rimasta", "img": "File:Hermann Knackfuß - Galla Placidia with Alarich.jpg", "credit": "Hermann Knackfuß · pubblico dominio", "maxw": 1000,
         "zoom": [1.0, 1.07], "chip": {"text": "Riconsegnata ai Romani in cambio di grano", "cue": "grano."}},
        {"type": "coin", "cue": ["Sposa", 2], "img": "File:GallaPlacidia.JPG", "credit": "Foto Smalljim · CC BY-SA 3.0", "circle": [0.52, 0.48, 0.44],
         "chip": {"text": "Galla Placidia Augusta su un medaglione d'oro", "cue": "Augusta."}},
        {"type": "coin", "cue": "Quando", "img": "File:Gold Solidus of Valentinian III, 426-430.jpg", "credit": "Solido d'oro, American Numismatic Society · CC0",
         "circle": [0.5, 0.5, 0.49], "chip": {"text": "Il figlio, Valentiniano III, su un solido d'oro", "cue": "Valentiniano"}},
        {"type": "photo", "cue": "Ravenna,", "img": "File:Mausoleum of Galla Placidia (Ravenna) - Dome interior.jpg", "credit": "Foto Commonists · CC BY-SA 4.0",
         "zoom": [1.0, 1.10], "from": [0.5, 0.5], "to": [0.5, 0.42], "fx": {"kind": "twinkle", "seed": 5, "n": 70, "box": [0.05, 0.08, 0.95, 0.8]},
         "chip": {"text": "Ravenna · Mausoleo di Galla Placidia", "cue": "mausoleo"}},
    ],
    sfx=[sfx("fire_n", "saccheggiano", -15, -0.3, dur=4.0, fade_out=1.5)],
    credits_short="Marten253, Smalljim (CC BY-SA 3.0); medaglione del V secolo; J.-N. Sylvestre; R. de Madrazo; Oscar Pletsch, 1855; Hermann Knackfuß (pubblico dominio); ANS (CC0); Commonists (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- V · Centocelle (Cinquecento)
V2["centocelle"].update(
    music="rinasc_3", music_auto=AUTO,
    scenes=[
        {"type": "photo", "cue": ["Felice", 2], "img": "File:Cantalice - Torre del Cassero.JPG", "credit": "Foto 66colpi · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "namecard": {"title": "Felice da Cantalice", "sub": "frate cappuccino · 1515–1587", "cue": "nasce"}},
        {"type": "print", "cue": "Fa", "img": "File:Carlo Ceresa - The Vision of St Felix of Cantalice - WGA04651.jpg", "credit": "Carlo Ceresa · pubblico dominio", "zoom": [1.0, 1.07],
         "chip": {"text": "San Felice da Cantalice, dipinto di Carlo Ceresa", "cue": "cappuccini."}},
        {"type": "print", "cue": ["Lo", 1], "img": "File:Rubens Felice da Cantalice.JPG", "credit": "Cerchia di Rubens · pubblico dominio", "zoom": [1.0, 1.07],
         "chip": {"text": "Con il sacco del questuante", "cue": "sacco"}},
        {"type": "photo", "cue": ["chi", 2], "img": "File:Prenestino-Centocelle - S. Felice da Cantalice 3.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "zoom": [1.0, 1.07],
         "dark": 0.30, "from": [0.5, 0.42], "to": [0.5, 0.38], "quote": {"lines": ["«Deo gratias»"], "cue": "Deo", "size": 130}},
        {"type": "photo", "cue": ["Un", 2], "img": "File:Rubens Felice da Cantalice.JPG", "credit": "Cerchia di Rubens · pubblico dominio",
         "zoom": [1.9, 2.1], "from": [0.60, 0.56], "to": [0.58, 0.60], "dark": 0.1, "chip": {"text": "Una moneta, per scherzo, nel sacco", "cue": "moneta"}},
        {"type": "photo", "cue": ["Nel", 3], "img": "File:San Félix Cantalicio con la Virgen y el Niño (Bartolomé Esteban Murillo).jpg",
         "credit": "Murillo, 1668 · foto Jl FilpoC, CC BY-SA 4.0", "zoom": [1.0, 1.08], "from": [0.5, 0.55], "to": [0.5, 0.45],
         "fx": {"kind": "dust", "seed": 6, "n": 60}, "chip": {"text": "1712 · il primo santo cappuccino", "cue": "santo."}},
    ],
    sfx=[sfx("coin", "moneta", -9, -0.1), sfx("bells_n", "santo.", -15, -0.2, dur=5.5, fade_out=2.0)],
    credits_short="Croberto68 (CC BY-SA 3.0); 66colpi, Jl FilpoC (CC BY-SA 4.0); Carlo Ceresa; cerchia di Rubens; Murillo (pubblico dominio).",
)

# ---------------------------------------------------------------- VI · Torre Angela (Rinascimento)
V2["torreangela"].update(
    music="rinasc_4", music_auto=AUTO,
    scenes=[
        {"type": "photo", "cue": "Un", "img": "File:Amico Aspertini - Saint Sebastian.jpg", "credit": "Amico Aspertini, San Sebastiano · pubblico dominio",
         "zoom": [1.0, 1.06], "from": [0.5, 0.30], "to": [0.5, 0.40], "namecard": {"title": "Amico Aspertini", "sub": "pittore · 1474 circa – 1552", "cue": "pittore"}},
        {"type": "photo", "cue": "Giorgio", "img": "File:Giorgio Vasari, San Luca che dipinge la Vergine (allegoria della pittura), 1570, 09 autoritratto di vasari.jpg",
         "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.05, 1.15], "from": [0.42, 0.45], "to": [0.48, 0.42],
         "chip": {"text": "Giorgio Vasari, autoritratto nei panni di san Luca", "cue": "Vasari"}},
        {"type": "photo", "cue": ["era", 2], "img": "File:Amico aspertini (attr.), adorazione dei magi con stemma vitelli, 01.jpg",
         "credit": "Amico Aspertini (attr.) · foto Francesco Bini, CC BY-SA 4.0", "zoom": [1.0, 1.10], "from": [0.45, 0.5], "to": [0.55, 0.46], "dark": 0.30,
         "quote": {"lines": ["il chiaro con una mano,", "lo scuro con l'altra"], "cue": "chiaro", "size": 92, "pitch": 104}},
        {"type": "print", "cue": ["Da", 2], "img": "File:Drawing, sketch-book (BM 1898,1123.3.39).jpg", "credit": "Taccuino di Aspertini, British Museum · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.08], "chip": {"text": "Disegni dall'antico, in un taccuino di Aspertini", "cue": "sarcofagi,"}},
        {"type": "print", "cue": ["Uno", 1], "img": "File:Aspertini wolfegg.jpg", "credit": "Amico Aspertini, Codex Wolfegg · pubblico dominio", "maxw": 1000, "zoom": [1.0, 1.07],
         "chip": {"text": "Il Codice Wolfegg", "cue": "Wolfegg,"}},
        {"type": "print", "cue": "Tornato", "img": "File:Amico Aspertini, Oratorio di Santa Cecilia, Martyrdom of Valerian and his brother Tiburtius.jpg",
         "credit": "Amico Aspertini · pubblico dominio", "zoom": [1.0, 1.07], "chip": {"text": "Bologna · Oratorio di Santa Cecilia", "cue": "Cecilia"}},
    ],
    sfx=[sfx("brush", "chiaro", -13, -0.2, dur=3.5, fade_out=1.0), sfx("quill", "taccuini", -16, 0.0, dur=4.0, fade_in=0.3, fade_out=1.2)],
    credits_short="Livioandronico2013, Francesco Bini (CC BY-SA 4.0); Sailko (CC BY 3.0); Amico Aspertini; taccuino del British Museum (pubblico dominio).",
)

# ---------------------------------------------------------------- VII · Cinecittà (Ottocento)
V2["cinecitta"].update(
    music="otto_1", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": ["Giovanni", 2], "img": "File:Castelnuovo Don Bosco - Casa natale di Don Bosco 2012.jpg", "credit": "Foto Castelnuovodonbosco · CC BY-SA 3.0",
         "maxw": 1000, "zoom": [1.0, 1.07], "fx": {"kind": "snow", "seed": 8, "amount": 0.45, "wind": 40},
         "namecard": {"title": "Giovanni Bosco", "sub": "sacerdote · 1815–1888", "cue": "nasce"}},
        {"type": "photo", "cue": "nove", "img": "File:Roncogno, chiesa di Sant'Anna - Statua san Giovanni Bosco.jpg", "credit": "Foto Syrio · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.40], "chip": {"text": "Il sogno dei nove anni: i ragazzi", "cue": "sogno"}},
        {"type": "date", "cue": "Impara", "big": "SALTIMBANCO", "small": ["giochi di prestigio e acrobazie", "per portare i ragazzi a pregare"]},
        {"type": "photo", "cue": "così", "img": "File:Bolzano, chiesa di San Giovanni Bosco - Statua don Bosco.jpg", "credit": "Foto Syrio · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.40]},
        {"type": "date", "cue": "Per", "big": "GARZONE", "small": ["cameriere, stalliere:", "così si paga gli studi"]},
        {"type": "photo", "cue": "Diventato", "img": "File:Torino - Basilica di Maria Ausiliatrice - 2025-09-21 10-54-05 001.jpeg", "credit": "Foto Monishot · CC BY-SA 4.0",
         "zoom": [1.0, 1.07], "from": [0.5, 0.45], "to": [0.5, 0.40]},
        {"type": "photo", "cue": "trova", "img": "File:Statua di San Giovanni Bosco davanti a Santa Maria Ausiliatrice a Torino.jpg", "credit": "Foto TorinoDoc · CC BY 4.0",
         "zoom": [1.12, 1.25], "from": [0.5, 0.55], "to": [0.5, 0.50], "chip": {"text": "Torino · Valdocco, dove nascono i Salesiani", "cue": "Valdocco:"}},
    ],
    sfx=[sfx("drumroll", "batte", -12, -0.6), sfx("children", ["ragazzi", 2], -15, -0.2, dur=5.5, fade_in=0.5, fade_out=2.0)],
    credits_short="Justinawind, Syrio, Monishot, CAPTAIN RAJU (CC BY-SA 4.0); Castelnuovodonbosco (CC BY-SA 3.0); TorinoDoc (CC BY 4.0).",
)

# ---------------------------------------------------------------- VIII · Garbatella (Ottocento)
V2["garbatella"].update(
    music="otto_4", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": ["Benedetto", 2], "img": "File:Benedetto Brin, ministro della marina.jpg", "credit": "Ritratto inciso · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Benedetto Brin", "sub": "ingegnere navale · 1833–1898", "cue": "torinese,"}},
        {"type": "print", "cue": "Progettò", "img": "File:Caio Duilio - The British Navy, Volume I - 1882.png", "credit": "Eduardo de Martino, 1882 · pubblico dominio", "maxw": 1000,
         "zoom": [1.0, 1.07], "chip": {"text": "La Duilio in un libro inglese del 1882", "cue": "Duilio"}},
        {"type": "print", "cue": "armate", "img": "File:Sparo del cannone da 100 sulla corazzata “Italia” (xilografia).jpg", "credit": "Xilografia da Gennaro D'Amato · CC0",
         "maxw": 1000, "zoom": [1.0, 1.08], "chip": {"text": "Lo sparo del cannone da cento tonnellate", "cue": "britannica."}},
        {"type": "photo", "cue": "Poi", "img": "File:'Italia,' first class ironclad of the Italian Navy LCCN2003672917 cropped.jpg", "credit": "Stampa a colori, Library of Congress · pubblico dominio",
         "zoom": [1.25, 1.32], "from": [0.30, 0.5], "to": [0.62, 0.5], "chip": {"text": "La corazzata Italia, con lo scafo d'acciaio", "cue": "d'acciaio."}},
        {"type": "photo", "cue": "volle", "img": "File:Orneore metelli, le acciaierie di terni, anni 1922-1938 ca., 02 m.jpg", "credit": "Orneore Metelli · foto Francesco Bini, CC BY-SA 4.0",
         "zoom": [1.20, 1.30], "from": [0.40, 0.5], "to": [0.58, 0.48], "chip": {"text": "Le acciaierie di Terni, dipinte da Orneore Metelli", "cue": "Terni,"}},
        {"type": "date", "cue": ["Fu", 2], "big": "MINISTRO", "small": ["della Marina e degli Esteri"]},
    ],
    sfx=[sfx("cannon", "tonnellate,", -8, -0.1)],
    credits_short="Lalupa (CC BY-SA 3.0); ritratto inciso; Eduardo de Martino, 1882; stampa della Library of Congress (pubblico dominio); xilografia da G. D'Amato (CC0); Francesco Bini (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- II · Trieste-Salario (Ottocento)
V2["trieste"].update(
    music="otto_3", music_auto=AUTO,
    display=[["Umberto", "Primo.", "I."]],
    scenes=[
        {"type": "print", "cue": ["Margherita", 2], "img": "File:Ritratto di S.M. Margherita di Savoia.png", "credit": "Pasquale Di Criscito, 1878 · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Margherita di Savoia", "sub": "prima regina d'Italia · 1851–1926", "cue": "nasce"}},
        {"type": "print", "cue": "Elegante", "img": "File:16-12-30 Margherita di Savoia - Giuseppe Bertini (1890).jpg",
         "credit": "Giuseppe Bertini, 1890 · foto Bettylella, CC BY-SA 4.0", "crop": [0.21, 0.15, 0.79, 0.80], "zoom": [1.0, 1.07],
         "chip": {"text": "1878 · l'ode di Carducci «Alla regina d'Italia»", "cue": "Carducci"}},
        {"type": "photo", "cue": "Napoli,", "img": "File:Pizza-napoletana.jpg", "credit": "Foto Fabryx98 · CC BY-SA 4.0", "zoom": [1.0, 1.10],
         "chip": {"text": "Pomodoro, mozzarella e basilico", "cue": "pomodoro,"}},
        {"type": "print", "cue": ["Era", 2], "img": "File:Capanna Regina Margherita from Southwest.jpg", "credit": "Foto Capricorn4049 · CC BY-SA 4.0", "maxw": 1000,
         "zoom": [1.0, 1.08], "fx": {"kind": "snow", "seed": 11, "amount": 0.7, "wind": 120},
         "chip": {"text": "Monte Rosa, 4554 metri · la Capanna Margherita", "cue": "Capanna"}},
        {"type": "date", "cue": "grazie", "big": "1880", "small": ["una borsa di studio della regina", "per il giovane Giacomo Puccini"]},
    ],
    sfx=[sfx("blizzard_n", "sale", -17, -0.3, dur=6.5, fade_in=0.8, fade_out=2.0)],
    credits_short="Markos90 (CC BY-SA 3.0); Pasquale Di Criscito, 1878 (pubblico dominio); Fabryx98, Bettylella, Capricorn4049 (CC BY-SA 4.0); Antonio Buttinelli (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- IX · Torrino (Rinascimento)
V2["torrino"].update(
    music="rinasc_2", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": ["Battista", 2], "img": "File:Baptista Mantuanus Carmelita, PA09162 (cropped).jpg", "credit": "Ritratto di Melchior Schwarzenberger · pubblico dominio",
         "zoom": [1.0, 1.07], "namecard": {"title": "Battista Spagnoli", "sub": "il Mantovano · 1448–1516", "cue": "Mantovano,"}},
        {"type": "coin", "cue": "diventa", "img": "File:Mea, medaglia di battista spagnoli, beato, teologo e poeta carmelitano, 1500-15 ca. 01.jpg",
         "credit": "Foto Sailko · CC BY 3.0", "circle": [0.5, 0.5, 0.47], "chip": {"text": "Medaglia di Battista Spagnoli, inizio Cinquecento", "cue": "carmelitano:"}},
        {"type": "print", "cue": "amico", "img": "File:Andrea Mantegna, Camera degli Sposi, 1465-74, parete della Corte.jpg", "credit": "Andrea Mantegna, Camera degli Sposi · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "Mantegna dipinge la corte dei Gonzaga", "cue": "Mantegna"}},
        {"type": "photo", "cue": "frequenta", "img": "File:Tizian - Porträt der Isabella d'Este.jpg", "credit": "Tiziano, Isabella d'Este · pubblico dominio",
         "zoom": [1.0, 1.07], "from": [0.5, 0.32], "to": [0.5, 0.28], "chip": {"text": "Isabella d'Este, ritratta da Tiziano", "cue": "Isabella"}},
        {"type": "date", "cue": "Scrive", "big": "50.000", "small": ["versi in latino"]},
        {"type": "photo", "cue": "Le", "img": "File:Martin Luther as an Augustinian Monk MET DP102205.jpg", "credit": "Lucas Cranach il Vecchio, 1520, Met Museum · CC0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.40], "to": [0.5, 0.35], "chip": {"text": "Martin Lutero, inciso da Cranach", "cue": "Lutero"}},
        {"type": "photo", "cue": "Erasmo", "img": "File:Erasmus of Rotterdam MET DP102202.jpg", "credit": "Albrecht Dürer, 1526, Met Museum · CC0",
         "zoom": [1.0, 1.08], "from": [0.55, 0.5], "to": [0.6, 0.45], "chip": {"text": "Erasmo da Rotterdam, inciso da Dürer", "cue": "Virgilio"}},
        {"type": "print", "cue": "Persino", "img": "File:Love's Labour's Lost, 1598.jpg", "credit": "University of Edinburgh Heritage Collections · CC BY 3.0", "maxw": 1000,
         "zoom": [1.0, 1.07], "chip": {"text": "Pene d'amor perdute, edizione del 1598", "cue": "Pene"}},
        {"type": "photo", "cue": "molti", "img": "File:Virgil mosaic in the Bardo National Museum (Tunis) (12241228546).jpg", "credit": "Mosaico del Bardo, Tunisi · foto Boyd Dwyer, pubblico dominio",
         "zoom": [1.05, 1.14], "from": [0.5, 0.42], "to": [0.5, 0.38], "chip": {"text": "Virgilio, l'altro Mantovano, in un mosaico romano", "cue": "creduto"}},
    ],
    sfx=[sfx("quill", "Scrive", -15, -0.2, dur=3.5, fade_in=0.3, fade_out=1.0)],
    credits_short="Taliesin (CC BY-SA 3.0); M. Schwarzenberger, Mantegna, Tiziano, mosaico del Bardo (pubblico dominio); Sailko (CC BY 3.0); Met Museum (CC0); University of Edinburgh (CC BY 3.0).",
)

# ---------------------------------------------------------------- XI · Marconi (Medioevo)
V2["marconi"].update(
    music="medievale_b", music_auto=AUTO,
    scenes=[
        {"type": "photo", "cue": "Un", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 7, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.10],
         "from": [0.5, 0.45], "to": [0.5, 0.55], "chip": {"text": "Miniature bolognesi del Duecento", "cue": "libri."}},
        {"type": "print", "cue": "Nasce", "img": "File:Gubbio palazzo dei Consoli xilografia.jpg", "credit": "Giuseppe Barberis · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Oderisi da Gubbio", "sub": "miniatore · 1240 circa – 1299", "cue": ["Gubbio", 2]}},
        {"type": "photo", "cue": "Gli", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 3, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Una Bibbia miniata a Bologna, 1250 circa", "cue": "Corradino,"}},
        {"type": "print", "cue": "Dante", "img": "File:Houghton Library Inc 4877 (B), y i verso.png", "credit": "Commedia con il commento di Landino, Houghton Library · pubblico dominio",
         "zoom": [1.0, 1.08], "chip": {"text": "«Oderisi miniatore» tra i superbi, in un'incisione del Quattrocento", "cue": "superbi"}},
        {"type": "photo", "cue": "saluta", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 7, 03.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.09],
         "from": [0.5, 0.55], "to": [0.5, 0.45], "chip": {"text": "«l'onor d'Agobbio», lo chiama Dante", "cue": ["Gubbio", 3]}},
        {"type": "print", "cue": ["Ma", 2], "img": "File:Attilio Razzolini - La Divina Commedia, 1902, 048 - Purgatorio Canto XI.jpg", "credit": "Attilio Razzolini, 1902 · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "Purgatorio, canto XI", "cue": "Franco"}},
        {"type": "photo", "cue": "«Credette", "img": "File:Cimabue 032.jpg", "credit": "Cimabue, Maestà · pubblico dominio", "zoom": [1.0, 1.08], "dark": 0.45,
         "quote": {"lines": ["«Credette Cimabue", "ne la pittura", "tener lo campo,"], "cue": "«Credette", "size": 96, "top": 520, "pitch": 108}, "hide_subs": True},
        {"type": "photo", "cue": ["ora", 1], "img": "File:Madonna di Ognissanti by Giotto.jpg", "credit": "Giotto, Madonna di Ognissanti · pubblico dominio", "zoom": [1.0, 1.08], "dark": 0.45,
         "quote": {"lines": ["e ora ha Giotto", "il grido»"], "cue": ["ora", 1], "size": 104, "top": 560, "pitch": 116}, "hide_subs": True},
    ],
    closing={"cue": ["Ora", 2], "img": "File:Drinking fountain in Via Oderisi da Gubbio, Rome, Italy.jpg", "credit": "Foto Dieterdreist · CC BY 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("quill", "decorava", -15, -0.2, dur=4.0, fade_in=0.3, fade_out=1.2)],
    credits_short="Dieterdreist (CC BY 4.0); Sailko (CC BY 3.0); Giuseppe Barberis; Houghton Library; Attilio Razzolini, 1902; Cimabue; Giotto (pubblico dominio).",
)
```

## scripts/sfx_make.py

```python
#!/usr/bin/env python3
"""Effetti sonori di «Chi era?» (versione 2).

Letti sonori sintetici (vento di bufera, fuoco) fatti di rumore filtrato, e riverbero a convoluzione
per allungare i colpi brevi generati con ElevenLabs (campane, portone).

  python3 sfx_make.py            ->  data/sfx/<nome>.wav (48 kHz, stereo, float)
"""
import subprocess

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, lfilter, sosfilt

SR = 48000
D = "/home/claude/davicino/data/sfx"


def load(path):
    a = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(a, np.float32).reshape(-1, 2).astype(np.float64)


def save(name, x, peak_db=-3.0):
    x = x / (np.abs(x).max() + 1e-12) * 10 ** (peak_db / 20)
    wavfile.write(f"{D}/{name}.wav", SR, x.astype(np.float32))
    print(f"{name}: {len(x) / SR:.2f} s")


def band(x, lo=None, hi=None, order=2):
    if lo and hi:
        sos = butter(order, [lo, hi], "band", fs=SR, output="sos")
    elif lo:
        sos = butter(order, lo, "high", fs=SR, output="sos")
    else:
        sos = butter(order, hi, "low", fs=SR, output="sos")
    return sosfilt(sos, x, axis=0)


def control(n, rate, rng, lo=0.0, hi=1.0, rough=0.0):
    """Curva lenta casuale tra lo e hi (punti a 'rate' Hz, raccordati con il coseno)."""
    k = int(n / SR * rate) + 3
    pts = rng.uniform(lo, hi, k)
    pos = np.arange(n) / SR * rate
    i = np.floor(pos).astype(int)
    f = pos - i
    f = (1 - np.cos(np.pi * f)) / 2
    c = pts[i] * (1 - f) + pts[i + 1] * f
    if rough:
        c += rough * band(rng.standard_normal(n), hi=6) * 8
    return c


def fades(x, fin, fout):
    n = len(x)
    e = np.ones(n)
    a, b = int(fin * SR), int(fout * SR)
    if a:
        e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b:
        e[n - b:] = np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x * e[:, None]


def resonator(x, freq, q):
    """Passabanda risonante con frequenza che varia nel tempo (blocchi da 256 campioni)."""
    y = np.zeros_like(x)
    zi = np.zeros(2)
    for s in range(0, len(x), 256):
        f = freq[s]
        w0 = 2 * np.pi * f / SR
        al = np.sin(w0) / (2 * q)
        b = np.array([al, 0, -al]) / (1 + al)
        a = np.array([1, -2 * np.cos(w0) / (1 + al), (1 - al) / (1 + al)])
        y[s:s + 256], zi = lfilter(b, a, x[s:s + 256], zi=zi)
    return y


# ------------------------------------------------------------------ vento di bufera
def blizzard(dur=14.0, seed=3):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    gust = control(n, 0.35, rng, 0.25, 1.0)                     # raffiche lente, uguali nei due canali
    gust = np.clip(gust + 0.18 * control(n, 1.3, rng, -1, 1), 0.05, 1.1)
    out = np.zeros((n, 2))
    for ch in range(2):
        w = rng.standard_normal(n)
        brown = lfilter([1.0], [1.0, -0.997], w)
        rumble = band(brown, hi=220) * (0.35 + 0.65 * gust)
        rumble /= np.abs(rumble).max() + 1e-12
        body = band(rng.standard_normal(n), 250, 1400) * (0.15 + 0.85 * gust ** 1.6)
        body /= np.abs(body).max() + 1e-12
        f1 = 380 + 520 * gust + 40 * np.sin(2 * np.pi * 0.11 * np.arange(n) / SR + ch)
        f2 = 900 + 700 * gust + 60 * np.sin(2 * np.pi * 0.07 * np.arange(n) / SR + 2 * ch)
        wh = resonator(rng.standard_normal(n), f1, 14) + 0.6 * resonator(rng.standard_normal(n), f2, 18)
        wh = wh / (np.abs(wh).max() + 1e-12) * np.clip(gust - 0.35, 0, None) ** 1.5 * 1.6
        hiss = band(rng.standard_normal(n), 4500, 11000) * (0.3 + 0.7 * gust)
        hiss /= np.abs(hiss).max() + 1e-12
        out[:, ch] = 0.55 * rumble + 0.75 * body + 0.5 * wh + 0.06 * hiss
    # le raffiche brevi di ElevenLabs sopra il letto, dove il vento sale
    for name, at, g in (("wind_2", 2.4, 0.55), ("wind_3", 6.6, 0.45), ("wind_1", 10.2, 0.5)):
        s = load(f"{D}/dl/{name}.mp3")
        s = s / (np.abs(s).max() + 1e-12)
        i = int(at * SR)
        out[i:i + len(s)] += g * s[:n - i]
    return fades(out, 1.6, 2.4)


# ------------------------------------------------------------------ fuoco
def fire(dur=7.0, seed=8):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    out = np.zeros((n, 2))
    lick = control(n, 1.6, rng, 0.35, 1.0)
    for ch in range(2):
        brown = lfilter([1.0], [1.0, -0.996], rng.standard_normal(n))
        roar = band(brown, 40, 260) * lick
        roar /= np.abs(roar).max() + 1e-12
        flutter = np.clip(control(n, 18, rng, 0.0, 1.0), 0, 1) ** 2
        hiss = band(rng.standard_normal(n), 1800, 7000) * (0.2 + 0.8 * flutter)
        hiss /= np.abs(hiss).max() + 1e-12
        cr = np.zeros(n)
        t = 0.0
        while True:
            t += rng.exponential(1 / 16)                          # circa 16 scoppiettii al secondo
            i = int(t * SR)
            if i >= n - 2000:
                break
            big = rng.random() < 0.12
            L = int(rng.uniform(0.002, 0.012 if not big else 0.03) * SR)
            burst = rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 4))
            lo, hi = (500, 2500) if big else (1500, 6500)
            burst = band(burst, lo, hi)
            amp = 10 ** rng.uniform(-1.6, 0) * (1.6 if big else 1.0)
            cr[i:i + L] += amp * burst
        cr /= np.abs(cr).max() + 1e-12
        out[:, ch] = 0.7 * roar + 0.18 * hiss + 0.55 * cr
    s = load(f"{D}/dl/sack_4.mp3")                               # il tumulto della città, un accento all'inizio
    s = s / (np.abs(s).max() + 1e-12)
    out[int(0.3 * SR):int(0.3 * SR) + len(s)] += 0.45 * s[:n - int(0.3 * SR)]
    return fades(out, 0.5, 1.8)


# ------------------------------------------------------------------ riverbero (risposta all'impulso sintetica)
def impulse(rt60, seed, dur=None, bright=3500, dark=1400):
    rng = np.random.default_rng(seed)
    dur = dur or rt60 * 1.1
    n = int(dur * SR)
    t = np.arange(n) / SR
    env = np.exp(-6.91 * t / rt60)
    noise = rng.standard_normal((n, 2))
    early = band(noise, hi=bright) * np.exp(-t / 0.25)[:, None]
    late = band(noise, hi=dark) * (1 - np.exp(-t / 0.25))[:, None]
    ir = (early + late) * env[:, None]
    ir[: int(0.018 * SR)] = 0                                       # piccolo ritardo iniziale
    return ir / np.sqrt((ir ** 2).sum(axis=0, keepdims=True))


def reverb(dry, ir, wet=0.55, tail=0.0):
    x = np.vstack([dry, np.zeros((int(tail * SR), 2))])
    y = np.stack([fftconvolve(x[:, c], ir[:, c])[: len(x)] for c in range(2)], axis=1)
    y *= np.abs(x).max() / (np.abs(y).max() + 1e-12)
    return (1 - wet) * x + wet * y


def bells():
    """Due rintocchi, in una grande chiesa: il colpo breve si allunga con il riverbero."""
    a = load(f"{D}/dl/bells_4.mp3")
    b = load(f"{D}/dl/bells_1.mp3")
    n = int(1.5 * SR)
    x = np.zeros((n + len(b), 2))
    x[: len(a)] += a / np.abs(a).max()
    x[n:n + len(b)] += 0.8 * b / np.abs(b).max()
    return fades(reverb(x, impulse(4.2, 21), wet=0.6, tail=3.8), 0.0, 1.2)


def gate():
    """Il portone che si chiude, in un androne di pietra."""
    a = load(f"{D}/dl/gate_2.mp3")
    return fades(reverb(a / np.abs(a).max(), impulse(2.2, 5, bright=2500, dark=900), wet=0.45, tail=2.0), 0.0, 0.6)


if __name__ == "__main__":
    save("blizzard", blizzard())
    save("fire", fire())
    save("bells_toll", bells())
    save("gate_reverb", gate())
```

## scripts/sfx_norm.py

```python
#!/usr/bin/env python3
"""Porta i suoni scelti a un livello comune (-20 LUFS integrati, picco sotto -1 dBFS): data/sfx/<nome>.wav.
  python3 sfx_norm.py dl/riot_1.mp3:riot dl/cannon_1.mp3:cannon ...
"""
import re, subprocess, sys
D = "/home/claude/davicino/data/sfx"
for arg in sys.argv[1:]:
    src, name = arg.split(":")
    src = f"{D}/{src}"
    out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1])
    g = -20.0 - I
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"volume={g:.2f}dB,alimiter=limit=0.89:level=false", "-ar", "48000", "-ac", "2", f"{D}/{name}.wav"], check=True)
    print(f"{name}: {I:.1f} LUFS -> -20 (guadagno {g:+.1f} dB)")
```

## scripts/voice.py

```python
#!/usr/bin/env python3
"""Voce narrante con Gemini TTS (Umbriel, regia «racconto tra amici»), poi file WAV pulito.

  python3 voice.py <slug> [voce] [modello]
Legge material/<slug>.json (campo "narration"), scrive work/<slug>/voice.wav e voice_meta.json.
"""
import base64, json, os, re, subprocess, sys, time, urllib.request

ROOT = "/home/claude/davicino"
KEY = open("/tmp/claude-0/-home-claude/cd476141-2087-5da5-8cea-131fbf2b8d88/scratchpad/gemini.key").read().strip()
PROMPT = ("# AUDIO PROFILE: A Roman storyteller telling a true local story to friends.\n"
          "## THE SCENE: An evening chat at a café table in Rome. Relaxed, intimate, the listeners are curious.\n"
          "## DIRECTOR'S NOTES\n"
          "Style: completely natural and conversational, like a real person talking, not an announcer, not an audiobook, not a commercial. "
          "Warm and curious, with a slight smile in the voice. Natural micro-pauses and breaths, varied rhythm, gentle emphasis on the surprising details. "
          "Read the transcript exactly as written: do not add, drop or change any word.\n"
          "Accent: native Italian from Rome, light and natural, never exaggerated.\n"
          "Pace: relaxed but lively.\n"
          "## TRANSCRIPT\n")


def tts(text, voice, model):
    body = {"contents": [{"parts": [{"text": PROMPT + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                 data=json.dumps(body).encode(), headers={"x-goog-api-key": KEY, "Content-Type": "application/json"})
    for a in range(5):
        try:
            return json.load(urllib.request.urlopen(req, timeout=300))
        except urllib.error.HTTPError as e:
            msg = e.read()[:300].decode(errors="replace")
            print("  HTTP", e.code, msg.replace(KEY, "***"), flush=True)
            if e.code in (429, 500, 503):
                time.sleep(15 * (a + 1)); continue
            raise
        except Exception as e:
            print("  errore", repr(e)[:150], flush=True); time.sleep(10 * (a + 1))
    raise RuntimeError("TTS non riuscito")


def main(slug, voice="Umbriel", model="gemini-3.1-flash-tts-preview"):
    m = json.load(open(f"{ROOT}/material/{slug}.json"))
    text = re.sub(r"\s+", " ", m["narration"]).strip()
    W = f"{ROOT}/work/{slug}"
    os.makedirs(W, exist_ok=True)
    t0 = time.time()
    for a in range(4):
        r = tts(text, voice, model)
        cand = (r.get("candidates") or [{}])[0]
        if "content" in cand:
            break
        # a volte il modello risponde senza audio: si riprova
        print(f"  {slug}: risposta senza audio (finishReason={cand.get('finishReason')}), riprovo", flush=True)
        time.sleep(5)
    part = cand["content"]["parts"][0]["inlineData"]
    raw = base64.b64decode(part["data"])
    rate = int(re.search(r"rate=(\d+)", part["mimeType"]).group(1)) if "rate=" in part["mimeType"] else 24000
    open(f"{W}/voice.pcm", "wb").write(raw)
    # silenzio iniziale e finale tolto, 48 kHz
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", f"{W}/voice.pcm",
                    "-af", "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,"
                           "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.15,areverse",
                    "-ar", "48000", f"{W}/voice.wav"], check=True)
    os.remove(f"{W}/voice.pcm")
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{W}/voice.wav"], capture_output=True, text=True).stdout)
    meta = {"model": model, "voice": voice, "usage": r.get("usageMetadata"), "seconds": round(dur, 2), "took": round(time.time() - t0, 1)}
    json.dump(meta, open(f"{W}/voice_meta.json", "w"), indent=1)
    print(f"{slug}: {dur:.1f} s di voce, {meta['usage']}", flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
```

## scripts/align.py

```python
#!/usr/bin/env python3
"""Tempi delle parole: faster-whisper sull'audio, parole dal copione (così i sottotitoli restano quelli scritti).

  stt-venv/bin/python -I align.py <slug> [<slug> ...]
Scrive work/<slug>/words.json e segnala le parole che la voce non ha detto come scritte.
"""
import difflib, json, re, sys, unicodedata, wave
import numpy as np
from faster_whisper import WhisperModel

ROOT = "/home/claude/davicino"


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


def load16k(path):
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


class W:
    def __init__(self, word, start, end):
        self.word, self.start, self.end = word, start, end


def chunks(audio, sr=16000, target=11.0, maxlen=16.0):
    """Taglia la voce nelle pause (almeno 0,25 s di quasi silenzio) in pezzi di circa 11 s:
    whisper sui pezzi brevi non salta frasi come a volte fa sul file intero."""
    hop = int(0.02 * sr)
    n = len(audio) // hop
    e = 20 * np.log10(np.sqrt((audio[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    quiet = e < e.max() - 38
    pauses, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            if j - i >= 12:
                pauses.append(((i + j) // 2) * hop)
            i = j
        else:
            i += 1
    out, start = [], 0
    for p in pauses:
        if (p - start) / sr >= target:
            out.append((start, p))
            start = p
    if (len(audio) - start) / sr > 0.5 or not out:
        out.append((start, len(audio)))
    final = []
    for c0, c1 in out:                      # pezzi troppo lunghi: si spezzano con 0,5 s di sovrapposizione
        while (c1 - c0) / sr > maxlen:
            mid = c0 + int(maxlen * 0.75 * sr)
            final.append((c0, mid + int(0.5 * sr)))
            c0 = mid
        final.append((c0, c1))
    return final


def align(model, slug):
    m = json.load(open(f"{ROOT}/material/{slug}.json"))
    script = re.sub(r"\s+", " ", m["narration"]).strip().split(" ")
    audio = load16k(f"{ROOT}/work/{slug}/voice.wav")
    heard = []
    for c0, c1 in chunks(audio):
        segs, _ = model.transcribe(audio[c0:c1], language="it", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
        off = c0 / 16000
        for s_ in segs:
            for w in s_.words:
                heard.append(W(w.word, w.start + off, w.end + off))
    a = [norm(x) for x in script]
    b = [norm(w.word) for w in heard]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    times = [None] * len(script)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            w = heard[blk.b + k]
            times[blk.a + k] = (w.start, w.end)
    # buchi lunghi (whisper a volte salta un pezzo): si riascolta solo quel tratto e si riallinea
    n = len(script)
    i = 0
    while i < n:
        if times[i] is None:
            j = i
            while j < n and times[j] is None:
                j += 1
            if j - i >= 3:
                t0 = times[i - 1][1] if i > 0 else 0.0
                t1 = times[j][0] if j < n else len(audio) / 16000
                w0, w1 = max(0.0, t0 - 0.25), min(len(audio) / 16000, t1 + 0.25)
                if w1 - w0 > 0.8:
                    sub, _ = model.transcribe(audio[int(w0 * 16000):int(w1 * 16000)], language="it", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
                    hw = [w for s_ in sub for w in s_.words]
                    sm2 = difflib.SequenceMatcher(a=a[i:j], b=[norm(w.word) for w in hw], autojunk=False)
                    got = 0
                    for blk in sm2.get_matching_blocks():
                        for k in range(blk.size):
                            w = hw[blk.b + k]
                            times[i + blk.a + k] = (w0 + w.start, w0 + w.end)
                            got += 1
                    print(f"   {slug}: buco di {j - i} parole tra {t0:.1f} e {t1:.1f} s, ritrovate {got}")
            i = j
        else:
            i += 1
    # parole non riconosciute: tempi interpolati tra i vicini, in proporzione alla lunghezza
    i = 0
    while i < n:
        if times[i] is None:
            j = i
            while j < n and times[j] is None:
                j += 1
            t0 = times[i - 1][1] if i > 0 else 0.0
            t1 = times[j][0] if j < n else len(audio) / 16000
            L = [max(1, len(script[k])) for k in range(i, j)]
            tot = sum(L)
            acc = t0
            for k, l in zip(range(i, j), L):
                d = (t1 - t0) * l / tot
                times[k] = (acc, acc + d)
                acc += d
            i = j
        else:
            i += 1
    words = [{"text": s, "start": round(t[0], 3), "end": round(t[1], 3)} for s, t in zip(script, times)]
    json.dump({"words": words}, open(f"{ROOT}/work/{slug}/words.json", "w"), ensure_ascii=False, indent=0)
    miss = [script[k] for k in range(n) if a[k] not in b]
    ratio = sm.ratio()
    print(f"{slug}: {n} parole, somiglianza {ratio:.3f}; dette diversamente o mancanti: {miss[:20]}")
    print("   sentito:", " ".join(w.word.strip() for w in heard)[:600])
    return ratio


if __name__ == "__main__":
    model = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=2)
    for slug in sys.argv[1:]:
        align(model, slug)
```

## scripts/wm.py

```python
"""Client Wikimedia: firma con contatto, 1 richiesta al secondo, rispetta Retry-After, accesso con la password per bot.

Il client di riferimento del documento di progetto «claude/wikimedia-accesso.md» (get e search sono quelli),
con tre aggiunte che seguono le stesse regole:
- un lucchetto su file, così anche due script lanciati insieme fanno una richiesta alla volta, al massimo una al secondo;
- api(), per le chiamate all'API MediaWiki di Commons, Wikipedia e Wikisource usate dagli script di Chi era?;
- l'accesso con la password per bot del progetto (bot del progetto, sola lettura). Le credenziali si leggono
  dalle variabili WIKIMEDIA_USER e WIKIMEDIA_BOT_PASSWORD, oppure da un file KEY=valore indicato da WIKIMEDIA_SECRETS_FILE:
  mai nel codice, nei documenti o nel repository. La sessione resta in un file di cookie accanto alle credenziali, così
  l'accesso si rifà solo quando scade (le chiamate all'API chiedono assert=user e, se la sessione non c'è più, si rientra).
  Senza credenziali, o se l'accesso non riesce, si continua con la sola firma.
"""
import fcntl, http.cookiejar, json, os, re, sys, time, urllib.parse, urllib.request

UA = (__import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip())
_last = [0.0]
_LOCK = "/tmp/davicino-wikimedia.lock"   # condiviso tra i processi: ora dell'ultima richiesta ed eventuale Retry-After
SECRETS = os.environ.get("WIKIMEDIA_SECRETS_FILE", os.path.expanduser("~/.wikimedia.env"))   # chmod 600, mai nel repository
COOKIES = os.path.expanduser("~/.wikimedia-cookies.txt")                                           # sessione salvata, chmod 600
_jar = http.cookiejar.LWPCookieJar(COOKIES)
try:
    _jar.load(ignore_discard=True)
except (OSError, http.cookiejar.LoadError):
    pass
_open = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(_jar)).open
_session = {}   # sito -> True se si lavora con l'accesso, False con la sola firma
LONG = 90       # oltre un minuto e mezzo di attesa richiesta, il client si ferma (regola 3 di claude/wikimedia-accesso.md)


class Blocked(RuntimeError):
    """Wikimedia chiede un'attesa lunga: fermarsi e riprendere dopo `wait` secondi, mai prima."""
    def __init__(self, wait):
        super().__init__(f"Wikimedia chiede di aspettare {wait} s: riprendere dopo, non prima"); self.wait = wait


def _state(fd):
    raw = os.read(fd, 128).decode().strip()
    try:
        s = json.loads(raw) if raw.startswith("{") else {"last": float(raw or 0)}
    except ValueError:
        s = {}
    return float(s.get("last", 0)), float(s.get("until", 0))


def _save(fd, last, until):
    os.lseek(fd, 0, 0); os.ftruncate(fd, 0); os.write(fd, json.dumps({"last": last, "until": until}).encode())


def _turn():
    """Aspetta il proprio turno: al massimo una richiesta al secondo, anche tra processi diversi,
    e nessuna richiesta finché vale un Retry-After ricevuto da uno qualsiasi degli script."""
    fd = os.open(_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    fcntl.flock(fd, fcntl.LOCK_EX)
    try:
        last, until = _state(fd)
        last = max(_last[0], last)
        if until - time.time() > LONG:            # attesa lunga chiesta da Wikimedia: ci si ferma e si riprende dopo
            raise Blocked(int(until - time.time()) + 1)
        time.sleep(max(0, 1.05 - (time.time() - last), until - time.time()))
        _last[0] = time.time()
        _save(fd, _last[0], until)
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN); os.close(fd)


def _block(seconds):
    """Annota il Retry-After nel lucchetto comune: vale per tutti gli script, non solo per questo."""
    fd = os.open(_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    fcntl.flock(fd, fcntl.LOCK_EX)
    try:
        last, until = _state(fd)
        _save(fd, last, max(until, time.time() + seconds))
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN); os.close(fd)


def get(url, raw=False, data=None):
    body = urllib.parse.urlencode(data).encode() if data else None
    for attempt in range(5):
        _turn()
        try:
            with _open(urllib.request.Request(url, data=body, headers={"User-Agent": UA}), timeout=60) as r:
                b = r.read()
                return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                w = e.headers.get("Retry-After", "")
                wait = int(w) if w.isdigit() else 20 * 2 ** attempt     # senza indicazione: 20 s, poi il doppio
                host = urllib.parse.urlsplit(url).hostname
                _block(wait)          # vale per tutti gli script: nessuno riprova prima della fine dell'attesa
                if wait > LONG:
                    print(f"  Wikimedia {e.code} ({host}): chiede {wait} s, mi fermo", file=sys.stderr, flush=True)
                    raise Blocked(wait)
                print(f"  Wikimedia {e.code} ({host}): aspetto {wait} s come richiesto", file=sys.stderr, flush=True)
                continue
            raise
    raise RuntimeError("Wikimedia: troppi 429, riprovare più tardi")


def _creds():
    user, pw = os.environ.get("WIKIMEDIA_USER", "").strip(), os.environ.get("WIKIMEDIA_BOT_PASSWORD", "").strip()
    if not (user and pw) and os.path.exists(SECRETS):
        kv = dict(l.strip().split("=", 1) for l in open(SECRETS) if "=" in l)
        user, pw = kv.get("WIKIMEDIA_USER", "").strip(), kv.get("WIKIMEDIA_BOT_PASSWORD", "").strip()
    return (user, pw) if user and pw else (None, None)


def _save_jar():
    fd = os.open(_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    fcntl.flock(fd, fcntl.LOCK_EX)
    try:
        _jar.save(ignore_discard=True)
        os.chmod(COOKIES, 0o600)
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN); os.close(fd)


def login(host="commons.wikimedia.org"):
    """Accesso con la password per bot su un sito Wikimedia: due richieste (gettone e accesso). True se riuscito."""
    user, pw = _creds()
    if not user:
        _session[host] = False
        return False
    url = f"https://{host}/w/api.php"
    tok = get(url + "?" + urllib.parse.urlencode({"action": "query", "meta": "tokens", "type": "login", "format": "json"}))
    r = get(url, data={"action": "login", "lgname": user, "lgpassword": pw,
                       "lgtoken": tok["query"]["tokens"]["logintoken"], "format": "json"}).get("login", {})
    ok = r.get("result") == "Success"
    _session[host] = ok
    if ok:
        _save_jar()
        print(f"  Wikimedia: accesso come {r.get('lgusername')} su {host}", file=sys.stderr, flush=True)
    else:
        print(f"  Wikimedia: accesso non riuscito su {host} ({r.get('result')}: {str(r.get('reason', ''))[:120]}); "
              "continuo con la sola firma", file=sys.stderr, flush=True)
    return ok


def search(q, n=40, width=1600):
    """Foto JPEG su Commons con licenza, autore e miniatura."""
    r = api({"action": "query", "generator": "search", "gsrnamespace": 6, "gsrlimit": n, "gsrsearch": q,
             "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": width})
    out = []
    for p in (r.get("query", {}).get("pages") or []):
        ii = (p.get("imageinfo") or [{}])[0]
        m = ii.get("extmetadata", {})
        if ii.get("mime") != "image/jpeg":
            continue
        clean = lambda k: re.sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip()
        out.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": ii.get("thumburl"),
                    "page": ii.get("descriptionurl"), "license": clean("LicenseShortName"),
                    "artist": clean("Artist")[:120], "desc": clean("ImageDescription")[:200]})
    return out


def api(params, host="commons.wikimedia.org"):
    """Una chiamata all'API MediaWiki (Commons, it.wikipedia, it.wikisource) con la firma e i limiti di get(),
    con l'accesso del bot quando ci sono le credenziali."""
    params = dict(params, format="json", formatversion=2, maxlag=5)
    if host not in _session:
        _session[host] = _creds()[0] is not None     # si prova con la sessione salvata; se è scaduta si rientra
    entered = False
    for attempt in range(6):
        p = dict(params, **({"assert": "user"} if _session[host] else {}))
        r = get(f"https://{host}/w/api.php?" + urllib.parse.urlencode(p))
        code = r.get("error", {}).get("code")
        if code == "maxlag":                              # server sotto carico: si aspetta e si riprova
            time.sleep(5 * (attempt + 1)); continue
        if code == "assertuserfailed":                    # sessione assente o scaduta: accesso, poi si riprova
            if entered:                                   # accesso riuscito ma la sessione non tiene: sola firma
                print(f"  Wikimedia: la sessione su {host} non tiene, continuo con la sola firma", file=sys.stderr, flush=True)
                _session[host] = False
            else:
                entered = True
                login(host)
            continue
        return r
    raise RuntimeError("Wikimedia: server sotto carico (maxlag), riprovare più tardi")
```

## scripts/commons.py

```python
"""Search Wikimedia Commons for freely licensed images, keep metadata for credits, and make contact sheets to choose from."""
import hashlib, html, json, os, re, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wm import UA, get, api as wm_api   # firma con contatto, 1 richiesta al secondo, Retry-After (claude/wikimedia-accesso.md)
D = "/home/claude/davicino/data/commons"
OK = re.compile(r"^(public domain|pd\b|pd-|cc0|cc by(-sa)? \d|cc by(-sa)?$|cc-by(-sa)?-\d)", re.I)


def api(params, host="commons.wikimedia.org"):
    return wm_api(params, host)


def clean(s):
    s = re.sub(r"<[^>]+>", "", html.unescape(s or ""))
    return re.sub(r"\s+", " ", s).strip()


def search(q, n=12):
    r = api({"action": "query", "list": "search", "srnamespace": 6, "srsearch": q, "srlimit": n})
    return [x["title"] for x in r["query"]["search"]]


def info(titles):
    out = []
    for i in range(0, len(titles), 40):
        r = api({"action": "query", "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 330, "titles": "|".join(titles[i:i + 40])})
        for p in r["query"]["pages"]:
            if "imageinfo" not in p: continue
            ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
            lic = clean(m.get("LicenseShortName", {}).get("value"))
            out.append({"title": p["title"], "w": ii.get("width"), "h": ii.get("height"), "mime": ii.get("mime"),
                        "url": ii.get("url"), "thumb": ii.get("thumburl"), "page": ii.get("descriptionurl"),
                        "license": lic, "free": bool(OK.match(lic)),
                        "artist": clean(m.get("Artist", {}).get("value"))[:120],
                        "credit": clean(m.get("Credit", {}).get("value"))[:120],
                        "desc": clean(m.get("ImageDescription", {}).get("value"))[:200],
                        "date": clean(m.get("DateTimeOriginal", {}).get("value"))[:40]})
    return out


def thumb(rec, w=320):
    os.makedirs(f"{D}/thumbs", exist_ok=True)
    k = hashlib.md5(rec["title"].encode()).hexdigest()[:12]
    p = f"{D}/thumbs/{k}.jpg"
    if not os.path.exists(p):
        if not rec.get("thumb"):
            raise RuntimeError("manca la miniatura")      # niente originali: solo miniature di misura standard
        open(p, "wb").write(get(rec["thumb"], raw=True))
    return p


def sheet(recs, out, cols=6, w=300):
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 15)
    rows = (len(recs) + cols - 1) // cols
    S = Image.new("RGB", (cols * (w + 8) + 8, rows * (w + 70) + 8), "white"); d = ImageDraw.Draw(S)
    for k, r in enumerate(recs):
        x, y = 8 + (k % cols) * (w + 8), 8 + (k // cols) * (w + 70)
        try:
            im = Image.open(thumb(r)).convert("RGB"); im.thumbnail((w, w))
            S.paste(im, (x + (w - im.width) // 2, y + (w - im.height) // 2))
        except Exception as e:
            d.text((x, y + 20), "errore " + str(e)[:30], font=f, fill="red")
        d.text((x, y + w + 4), f"{k}. {r['license'][:18]} {r['w']}x{r['h']}", font=f, fill=(0, 0, 0))
        d.text((x, y + w + 24), r["title"][5:45], font=f, fill=(60, 60, 60))
        d.text((x, y + w + 44), r["artist"][:40], font=f, fill=(110, 110, 110))
    S.save(out)


if __name__ == "__main__":
    slug, queries = sys.argv[1], sys.argv[2:]
    seen, recs = set(), []
    for q in queries:
        for t in search(q):
            if t not in seen and not t.lower().endswith((".pdf", ".djvu", ".svg", ".tif", ".tiff", ".webm", ".ogv")):
                seen.add(t)
    allrecs = info(list(seen))
    recs = [r for r in allrecs if r["free"] and (r["w"] or 0) >= 900 and r["mime"] in ("image/jpeg", "image/png")]
    json.dump(recs, open(f"{D}/{slug}.json", "w"), ensure_ascii=False, indent=1)
    sheet(recs[:36], f"{D}/{slug}.png")
    print(slug, len(allrecs), "trovate,", len(recs), "libere e grandi")
```

## scripts/getimg.py

```python
"""Download chosen Commons files as standard-size thumbnails (1920 px, BIG=1 for 3840 px) and keep their credit metadata.
  python3 getimg.py "File:A.jpg" "File:B.jpg" ...
Regole in claude/wikimedia-accesso.md: firma con contatto, 1 richiesta al secondo, Retry-After, ogni foto una volta sola, niente originali.
"""
import hashlib, json, os, sys
sys.path.insert(0, "/home/claude/davicino/scripts")
from commons import api, clean
from wm import get
D = "/home/claude/davicino/data/img"
os.makedirs(D, exist_ok=True)
DB = "/home/claude/davicino/data/img/credits.json"
db = json.load(open(DB)) if os.path.exists(DB) else {}
titles = []
for t in sys.argv[1:]:
    if t in db and os.path.exists(db[t]["path"]):
        print(f"{db[t]['path']}  | già in archivio | {db[t]['license']} | {db[t]['artist'][:60]}")   # ogni foto si scarica una volta sola
    else:
        titles.append(t)
for i in range(0, len(titles), 30):
    BIG = 3840 if os.environ.get("BIG") else 1920     # BIG=1: miniatura da 3840 px per i quadri larghi da attraversare in verticale
    r = api({"action": "query", "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": BIG, "titles": "|".join(titles[i:i + 30])})
    for p in r["query"]["pages"]:
        if "imageinfo" not in p:
            print("MANCA", p.get("title")); continue
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        # solo miniature di misura standard: gli originali su upload.wikimedia.org danno 429 (Retry-After 600)
        url = ii.get("thumburl") if ii["width"] > BIG else None
        if url is None and BIG > 1920 and ii["width"] > 1920:
            r3 = api({"action": "query", "prop": "imageinfo", "iiprop": "url", "iiurlwidth": 1920, "titles": p["title"]})
            url = r3["query"]["pages"][0]["imageinfo"][0].get("thumburl")
        if url is None:
            std = max([w for w in (500, 960, 1280) if w < ii["width"]] or [330])
            r2 = api({"action": "query", "prop": "imageinfo", "iiprop": "url", "iiurlwidth": std, "titles": p["title"]})
            url = r2["query"]["pages"][0]["imageinfo"][0].get("thumburl")
        k = hashlib.md5(p["title"].encode()).hexdigest()[:10]
        ext = ".png" if url.lower().endswith(".png") else ".jpg"
        path = f"{D}/{k}{ext}"
        if not os.path.exists(path):
            open(path, "wb").write(get(url, raw=True))
        rec = {"title": p["title"], "path": path, "w": ii["width"], "h": ii["height"], "license": clean(m.get("LicenseShortName", {}).get("value")),
               "artist": clean(m.get("Artist", {}).get("value"))[:150], "date": clean(m.get("DateTimeOriginal", {}).get("value"))[:60],
               "desc": clean(m.get("ImageDescription", {}).get("value"))[:260], "page": ii.get("descriptionurl")}
        db[p["title"]] = rec
        json.dump(db, open(DB, "w"), ensure_ascii=False, indent=1)     # salvato a ogni foto: se Wikimedia ferma il lavoro, nulla va perso
        print(f"{path}  | {rec['license']} | {rec['artist'][:60]} | {rec['date'][:30]} | {rec['desc'][:120]}")
json.dump(db, open(DB, "w"), ensure_ascii=False, indent=1)
```

## scripts/wiki_fetch.py

```python
"""Fetch full plain-text Wikipedia (it) articles with revision ids, for fact checking and citations."""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wm   # firma con contatto, 1 richiesta al secondo, Retry-After (claude/wikimedia-accesso.md)
D = "/home/claude/davicino/data/wiki"


def api(params):
    return wm.api(params, host="it.wikipedia.org")


def fetch(slug, title):
    r = api({"action": "query", "titles": title, "redirects": 1, "prop": "extracts|pageprops|revisions", "explaintext": 1, "rvprop": "ids", "ppprop": "wikibase_item"})
    p = r["query"]["pages"][0]
    if p.get("missing"):
        s = api({"action": "query", "list": "search", "srsearch": title, "srlimit": 3})
        print(f"  {slug}: '{title}' mancante; risultati: {[x['title'] for x in s['query']['search']]}"); return
    text = p.get("extract", "")
    rec = {"slug": slug, "title": p["title"], "pageid": p["pageid"], "revid": p["revisions"][0]["revid"], "wikidata": p.get("pageprops", {}).get("wikibase_item"),
           "url": "https://it.wikipedia.org/w/index.php?title=" + urllib.parse.quote(p["title"].replace(" ", "_")) + f"&oldid={p['revisions'][0]['revid']}", "text": text}
    json.dump(rec, open(f"{D}/{slug}.json", "w"), ensure_ascii=False, indent=1)
    print(f"  {slug:22s} {p['title'][:40]:40s} {len(text.split()):6d} parole  {rec['wikidata']}")


for arg in sys.argv[1:]:
    slug, title = arg.split("=", 1)
    fetch(slug, title)
```

## scripts/preview_auto.py

```python
"""Anteprime automatiche: un fotogramma per scena (dopo l'entrata di cartellini e chip) e foglio di controllo.
  python3 preview_auto.py <slug> [...]
"""
import sys, os, glob
sys.path.insert(0, "/home/claude/davicino/scripts")
import reel
from PIL import Image, ImageDraw, ImageFont

def times(r):
    ts = [0.0, 2.0]
    seq = r.seq
    for s in r.scenes:
        t1 = s.t1
        cands = [s.t0 + 0.6]
        for attr in ("t_name", "t_chip", "t_quote"):
            v = getattr(s, attr, None)
            if v is not None and v < t1:
                cands.append(v + 0.6)
        if isinstance(s, reel.VoiceScene):
            cands.append(s.t_rec + r.rec_dur * 0.6)
        if isinstance(s, reel.MapScene):
            cands.append(t1 - 0.6)
        ts.append(min(max(cands), t1 - 0.1))
    ts.append(r.closing.t0 + 1.0)
    ts.append(r.dur - 1.0)
    return ts

for slug in sys.argv[1:]:
    r = reel.Reel(f"/home/claude/davicino/material/{slug}.json")
    W = f"/home/claude/davicino/work/{slug}"
    for f in glob.glob(f"{W}/f_*.png"):
        os.remove(f)
    ts = times(r)
    w, h = 240, int(240 * 1920 / 1080)
    S = Image.new("RGB", (len(ts) * (w + 6) + 6, h + 36), "white")
    d = ImageDraw.Draw(S)
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 15)
    for k, t in enumerate(ts):
        im = r.frame(t).convert("RGB").resize((w, h), Image.LANCZOS)
        S.paste(im, (6 + k * (w + 6), 6))
        d.text((6 + k * (w + 6), h + 12), f"{t:.1f} s", font=f, fill=(0, 0, 0))
    out = f"/tmp/claude-0/-home-claude/cd476141-2087-5da5-8cea-131fbf2b8d88/scratchpad/prev_{slug}.jpg"
    S.save(out, quality=85)
    print(slug, f"durata {r.dur:.1f} s, voce fino a {r.t_voice_end:.1f} s ->", out)
```

## scripts/render_v2.sh

```bash
#!/bin/bash
# rende in fila le puntate indicate: materiale, video, controllo del volume
cd /home/claude/davicino
for s in "$@"; do
  python3 scripts/build_materials.py $s > work/build_$s.log 2>&1 || { echo "ERRORE materiale $s"; tail -3 work/build_$s.log; continue; }
  python3 scripts/reel.py render material/$s.json 2>&1 | grep -E "^ok|Error|error|Traceback|SystemExit|ordine" | tail -3
  ffmpeg -hide_banner -nostats -i out/$s.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' ' | tr '\n' ' '; echo " <- $s"
done
echo FINE_RENDER
```

## scripts/captions.py

```python
#!/usr/bin/env python3
"""Didascalie dei post: python3 captions.py  ->  out/didascalie.md e out/didascalie.json"""
import json, sys
sys.path.insert(0, "/home/claude/davicino/scripts")
from build_materials import EP

ROOT = "/home/claude/davicino"

TEASER = {
    "prati": "Via Cola di Rienzo: il figlio di un oste che sognava la Roma antica, diventò tribuno nel 1347 e fu tradito da un paio di braccialetti. Cinque secoli dopo, Wagner gli dedicò un'opera.",
    "trieste": "Viale Regina Margherita: la prima regina d'Italia. Carducci le dedicò un'ode, Napoli una pizza, il Monte Rosa il rifugio più alto d'Europa.",
    "montesacro": "Piazza Menenio Agrippa: il console che, con un racconto su braccia e stomaco, fece scendere la plebe dal Monte Sacro. Da quella trattativa nacquero i tribuni della plebe.",
    "pietralata": "Via Galla Placidia: ostaggio dei Visigoti dopo il sacco di Roma del 410, poi loro regina, poi Augusta e al governo dell'Impero d'Occidente.",
    "centocelle": "Piazza San Felice da Cantalice: il frate che per quarant'anni girò Roma a piedi nudi rispondendo «Deo gratias». E che una moneta nel sacco proprio non la voleva.",
    "torreangela": "Via Amico Aspertini: il pittore che, secondo Vasari, dipingeva con due mani insieme. E riempiva taccuini di disegni dall'antico.",
    "cinecitta": "Viale San Giovanni Bosco: il ragazzo dei giochi di prestigio che a Valdocco, sotto una tettoia, diede vita ai Salesiani.",
    "garbatella": "Piazza Benedetto Brin: l'ingegnere delle corazzate che allarmarono la marina britannica. Qui, il 18 febbraio 1920, è nata la Garbatella.",
    "torrino": "Viale Beato Battista Spagnoli: il frate poeta che Lutero lesse da bambino, che Erasmo chiamava il Virgilio cristiano e che Shakespeare cita come «vecchio Mantovano».",
    "ostia": "Piazza Anco Marzio: secondo la tradizione, il quarto re di Roma. Il primo ponte sul Tevere, la prima prigione e, alla foce del fiume, Ostia.",
    "marconi": "Via Oderisi da Gubbio: un miniatore del Duecento così famoso che Dante lo incontra in Purgatorio, a parlare della gloria che passa in fretta.",
    "monteverde": "Via di Donna Olimpia: «la papessa» della Roma del Seicento. E se il 7 gennaio vedi una carrozza in fiamme correre verso ponte Sisto, la leggenda dice che è lei.",
    "aurelio": "Via Gregorio VII: il papa di Canossa. Un imperatore in attesa nella neve per tre giorni e tre notti, poi la vendetta, il sacco di Roma e l'esilio a Salerno. Da qui il nostro «andare a Canossa».",
    "primavalle": "Battistini non è solo il capolinea della metro A: era il re dei baritoni. Alza il volume per ascoltare la sua voce, incisa nel 1906.",
    "cassia": "Via Vibio Mariano: la «Tomba di Nerone» in realtà è la sua. E nel 1804 ci si schiantò contro il pallone dell'incoronazione di Napoleone.",
}
TEASER.update({   # seconde puntate
    "prati_2": "Via Pietro della Valle: il nobile romano che nel Seicento attraversò l'Oriente, copiò per primo il cuneiforme a Persepoli e portò a Roma, per cinque anni, il corpo della moglie amata. E i primi gatti d'Angora.",
    "trieste_2": "Piazza Winckelmann: il figlio di un calzolaio che si innamorò delle statue di Roma, inventò la storia dell'arte e ispirò Canova. Morì accoltellato in una locanda di Trieste.",
    "montesacro_2": "Via Jacopo Sannazzaro: il poeta dell'Arcadia, stampata a sua insaputa mentre era in esilio. Sulla sua tomba Apollo e Minerva diventarono Davide e Giuditta.",
    "pietralata_2": "Via Mozart: a quattordici anni ascoltò in Sistina il Miserere che il papa vietava di copiare, e lo trascrisse a memoria. Niente scomunica: qualche mese dopo, lo Speron d'oro.",
    "centocelle_2": "Via Domenico Panaroli: il medico romano che nel 1643 entrò nel Colosseo, allora covo di ladri pieno di vegetazione, e ne contò le piante.",
    "torreangela_2": "Via Jacopo Torriti: il mosaicista che a San Giovanni in Laterano si ritrasse vestito da frate e firmò l'opera, e a Santa Maria Maggiore stese il suo cielo d'oro.",
    "cinecitta_2": "Viale Spartaco: il gladiatore trace che fuggì da Capua con settanta compagni e coltelli da cucina, e batté i Romani almeno nove volte.",
    "garbatella_2": "Via Pigafetta: era sulla Victoria, l'unica nave tornata dal primo giro del mondo. Al ritorno, il suo diario rivelò il giorno perduto.",
    "torrino_2": "Via Sant'Andrea Corsini: da ragazzo scapestrato a vescovo di Fiesole, mandato dal papa a mettere pace tra le fazioni di Bologna.",
    "ostia_2": "Piazza Giuliano della Rovere: prima del papato e di Michelangelo, il futuro Giulio II costruì il castello di Ostia.",
    "marconi_2": "Via Bartolomeo Cristofori: per il principe Ferdinando de' Medici inventò il fortepiano, l'antenato del pianoforte. Uno dei suoi tre strumenti rimasti è a Roma.",
    "monteverde_2": "Via Edoardo Jenner: il medico di campagna che faceva volare le mongolfiere, studiava il cuculo e nel 1796 provò il primo vaccino.",
    "aurelio_2": "Via Maria Malibran: più di tre ottave di voce, ruoli da soprano, contralto e perfino tenore. Una leggenda dell'opera, morta a ventotto anni.",
    "primavalle_2": "Via Giuseppe Mezzofanti: il figlio di un falegname bolognese che parlava settantotto lingue senza essere mai uscito dall'Italia.",
    "cassia_2": "Via Flaminia: prende il nome da Gaio Flaminio, l'uomo del popolo che la costruì e che morì nella nebbia del Trasimeno contro Annibale.",
})
WIKI = {
    "prati": ["Cola di Rienzo"], "trieste": ["Margherita di Savoia", "Capanna Regina Margherita"], "montesacro": ["Agrippa Menenio Lanato", "Monte Sacro (Roma)", "Secessio plebis"],
    "pietralata": ["Galla Placidia", "Mausoleo di Galla Placidia"], "centocelle": ["Felice da Cantalice", "Chiesa di San Felice da Cantalice"],
    "torreangela": ["Amico Aspertini"], "cinecitta": ["Giovanni Bosco", "Basilica di San Giovanni Bosco"], "garbatella": ["Benedetto Brin", "Garbatella"],
    "torrino": ["Battista Spagnoli"], "ostia": ["Anco Marzio"], "marconi": ["Oderisi da Gubbio"],
    "monteverde": ["Olimpia Maidalchini"], "aurelio": ["Papa Gregorio VII", "Umiliazione di Canossa"], "primavalle": ["Mattia Battistini"], "cassia": ["Tomba di Nerone"],
}
WIKI.update({"prati_2": ["Pietro Della Valle"], "trieste_2": ["Johann Joachim Winckelmann"], "montesacro_2": ["Jacopo Sannazaro"],
             "pietralata_2": ["Wolfgang Amadeus Mozart", "Miserere (Allegri)"], "centocelle_2": ["Domenico Panaroli"], "torreangela_2": ["Jacopo Torriti"],
             "cinecitta_2": ["Spartaco"], "garbatella_2": ["Antonio Pigafetta"], "torrino_2": ["Andrea Corsini (santo)"],
             "ostia_2": ["Papa Giulio II", "Castello di Giulio II"], "marconi_2": ["Bartolomeo Cristofori"], "monteverde_2": ["Edward Jenner"],
             "aurelio_2": ["Maria Malibran"], "primavalle_2": ["Giuseppe Gasparo Mezzofanti"], "cassia_2": ["Gaio Flaminio Nepote", "Via Flaminia"]})


TEASER3 = {   # formato 3 (12 novembre): il gancio del reel, poi la domanda
    "prati": "Lo tradirono i suoi braccialetti d'oro. Il figlio di un oste che sognava la Roma antica, tribuno nel 1347, ucciso nel 1354 mentre fuggiva travestito. Dal 1911 è la strada principale di Prati.",
    "prati_2": "Per cinque anni viaggiò con il corpo della moglie. Pietro Della Valle, nobile romano: Persepoli, il primo cuneiforme copiato da un europeo, Sitti Maani sepolta all'Aracoeli. E i primi gatti d'Angora.",
    "montesacro_2": "Sulla sua tomba Apollo è diventato Davide. Jacopo Sannazaro, il poeta dell'Arcadia, stampata a sua insaputa mentre era in esilio.",
    "pietralata": "Rapita dai Goti, ne diventò la regina. Poi Augusta, e al governo dell'Impero d'Occidente. La sua via è a Casal Bruciato.",
    "pietralata_2": "A quattordici anni copiò a memoria la musica segreta del papa, dopo averla sentita due volte. Via Mozart, al Tiburtino III.",
    "centocelle_2": "Contò le piante del Colosseo. Domenico Panaroli, medico romano: nel 1643 l'anfiteatro era un covo di ladri pieno di vegetazione.",
    "torreangela": "Dipingeva con due mani insieme, il chiaro con una e lo scuro con l'altra. Amico Aspertini, pittore bolognese del Rinascimento. La sua via è a Torre Gaia.",
    "torreangela_2": "Si è firmato dentro un mosaico, con il suo ritratto. Jacopo Torriti, mosaicista del Duecento: San Giovanni in Laterano e Santa Maria Maggiore.",
    "cinecitta_2": "Lo schiavo che fece tremare Roma. Spartaco e i suoi furono crocifissi lungo la via Appia, che oggi passa a meno di tre chilometri dal suo viale.",
    "garbatella": "La Garbatella è nata il 18 febbraio 1920, con una prima pietra posata dal re in piazza Benedetto Brin. Ecco chi era l'ingegnere delle corazzate.",
    "garbatella_2": "Fece il giro del mondo e perse un giorno. Antonio Pigafetta era sulla Victoria, l'unica nave tornata dal primo giro del mondo.",
    "torrino": "Citato da Shakespeare, ma molti pensarono a Virgilio. Battista Spagnoli, il «vecchio Mantovano» di Pene d'amor perdute.",
    "torrino_2": "Un ragazzaccio fiorentino diventato santo: vescovo controvoglia, poi paciere tra le fazioni di Bologna.",
    "ostia_2": "Da cardinale costruì il castello di Ostia, da papa chiamò Michelangelo e Raffaello. Giuliano della Rovere, Giulio II.",
    "marconi": "Dante lo incontrò in Purgatorio. E in via Oderisi da Gubbio, al numero 18, ha vissuto per oltre trent'anni Mario Brega: dal 2023 c'è una targa.",
    "marconi_2": "Inventò l'antenato del pianoforte. Bartolomeo Cristofori e la meccanica a martelletti: uno dei suoi tre fortepiani rimasti è a Roma.",
    "primavalle_2": "Parlava settantotto lingue, senza mai uscire dall'Italia. Giuseppe Mezzofanti, figlio di un falegname bolognese, cardinale.",
    "monteverde_2": "Trovò nelle mucche l'arma contro il vaiolo. Edward Jenner e la prova del 1796 su James Phipps, nove anni.",
    "aurelio_2": "Cantava perfino i ruoli da tenore. Maria Malibran: più di tre ottave, la gondola alla Fenice, la caduta da cavallo a ventotto anni.",
    "cassia_2": "La Flaminia porta il nome di un console morto nella nebbia del Trasimeno, contro Annibale. E passa ancora da Ponte Milvio.",
}
WIKI3 = {"prati": ["Cola di Rienzo", "Prati (rione di Roma)"], "pietralata": ["Galla Placidia"], "marconi": ["Oderisi da Gubbio", "Mario Brega"], "garbatella": ["Benedetto Brin", "Garbatella"],
         "ostia_2": ["Papa Giulio II", "Castello di Giulio II"]}


TEASER3.update({   # puntate 3 e 4 (12 novembre)
    "trieste_3": "Sotto questa via, una delle Madonne dipinte più antiche del mondo. Priscilla, le catacombe sulla Salaria: tredici chilometri di gallerie e una Madonna del terzo secolo con il profeta che indica la stella.",
    "trieste_4": "Una principessa diventata santa per una leggenda. Costantina, figlia di Costantino: il suo mausoleo rotondo sulla Nomentana è diventato la chiesa di Santa Costanza.",
    "prati_3": "Si fece padrone di Roma e finì assediato a Castel Sant'Angelo. Crescenzio, capo dei nobili romani, contro l'imperatore Ottone III, nel 998.",
    "prati_4": "Volle Roma capitale, ma non fece in tempo a vederla. Camillo Benso, conte di Cavour: «libera Chiesa in libero Stato», e una statua davanti al Palazzaccio.",
    "montesacro_3": "Qui hanno trovato una donna vissuta molto prima di Roma. Sacco Pastore, lungo l'Aniene: due crani di Neanderthal, tra ossa di elefanti, ippopotami e rinoceronti.",
    "montesacro_4": "La piazza di un uomo che non ha mai visto il quartiere. Pier Carlo Talenti, fratello dell'ingegnere che costruì Talenti sulle terre di famiglia.",
    "pietralata_3": "Da lui discendono quasi tutti i vescovi del mondo, papa compreso. Il cardinale Scipione Rebiba e il nome di Rebibbia.",
    "pietralata_4": "Il nome di una famiglia che Firenze provò a cancellare. I Pazzi, la congiura del 1478 contro i Medici, e il casale che a Roma porta ancora il loro nome.",
    "centocelle_3": "Imperatore a ottant'anni, regnò venti giorni. I Gordiani e la loro villa sulla Prenestina, oggi il parco di Villa Gordiani.",
    "centocelle_4": "Un quartiere che prende il nome dalle pentole. San Marcellino, le catacombe sulla Labicana e le pignatte nella cupola del mausoleo di Elena.",
    "torreangela_3": "A Tor Bella Monaca la monaca non è mai esistita. La torre del 1317, Pietro Monaca, e un nome storpiato per secoli fino alla leggenda.",
    "torreangela_4": "Invece di decorare palazzi, aprì scuole per i contadini. Duilio Cambellotti, autodidatta, artista della spiga di grano e dell'Agro romano.",
    "cinecitta_3": "Cieco, con un solo discorso fece respingere la pace con il re Pirro. Appio Claudio, il censore della via Appia e del primo acquedotto di Roma.",
    "cinecitta_4": "Una torre di trenta metri con il nome di un mestiere. Tor Fiscale, tra gli acquedotti Claudio e Marcio, e la Scuola 725 di don Roberto Sardelli.",
    "garbatella_3": "Un santo di cui nessuno conosce il nome. Adautto, «l'aggiunto», sepolto nelle catacombe di Commodilla, dove c'è la più antica scritta in volgare che conosciamo.",
    "garbatella_4": "Un milione di dischi, ma niente disco d'oro. Alvaro Amici, cresciuto alla Garbatella, e i suoi Stornelli romani del 1962.",
    "torrino_3": "Da Roma accese il Cristo di Rio. Guglielmo Marconi, il segnale del 12 ottobre 1931 e l'obelisco di Arturo Dazzi all'EUR, inaugurato solo nel 1959.",
    "torrino_4": "Scelse come simbolo un cane a sei zampe. Enrico Mattei, l'ENI e il Palazzo di vetro all'EUR: per cinquant'anni il più alto di Roma dopo San Pietro.",
    "ostia_3": "Volle fare di Roma una città di mare. Paolo Orlando, il Comitato Pro Roma Marittima, la nuova Ostia e la ferrovia che la collega alla città.",
    "ostia_4": "Il figlio la lasciò a terra con un trucco. Santa Monica, madre di Agostino: lo seguì fino a Milano, e morì a Ostia aspettando la nave.",
    "aurelio_3": "Seppe della vittoria due giorni prima. Pio V, la Lega Santa e Lepanto, 7 ottobre 1571. E no, non fu il primo papa vestito di bianco.",
    "marconi_3": "Nel 1894 scriveva già della televisione. Quirino Majorana, fisico, pioniere della telefonia senza fili e zio di Ettore Majorana.",
    "marconi_4": "La chiesa di una santa che non è mai esistita. Da Sancti Abbacyri a Santa Passera: come la lingua ha inventato una santa sul Tevere.",
    "monteverde_3": "Giocatore d'azzardo, cacciato da un ospedale, poi patrono dei malati. Camillo de Lellis e il San Camillo di Monteverde.",
    "monteverde_4": "Un ragazzo di Varese morto a due passi da qui. Francesco Daverio, guida di Garibaldi, caduto sul Gianicolo il 3 giugno 1849.",
    "aurelio_4": "Un papa che scalò il Monte Rosa da una parete mai salita prima. Achille Ratti, Pio XI, alpinista e primo sovrano della Città del Vaticano.",
    "primavalle_3": "Un cardinale che scriveva lettere d'amore a Lucrezia Borgia. Pietro Bembo e le Prose della volgar lingua.",
    "primavalle_4": "Una villa che cambiò l'architettura, poi lasciata cadere. I Sacchetti, Pietro da Cortona e il nome della Pineta Sacchetti.",
    "cassia_3": "Una villa nata da una gallina bianca caduta dal cielo. La villa di Livia a Prima Porta, l'alloro dei trionfi e l'Augusto ritrovato nel 1863.",
    "cassia_4": "Il marito contro il fratello, proprio qui. Fausta, Costantino, Massenzio e le due storie del nome Labaro.",
})
WIKI3.update({
    "trieste_3": ["Catacombe di Priscilla", "Trieste (Roma)"], "trieste_4": ["Costantina", "Mausoleo di Santa Costanza"],
    "prati_3": ["Crescenzio Nomentano"], "prati_4": ["Camillo Benso, conte di Cavour", "Piazza Cavour (Roma)"],
    "montesacro_3": ["Uomo di Saccopastore"], "montesacro_4": ["Talenti (Roma)"],
    "pietralata_3": ["Scipione Rebiba", "Rebibbia"], "pietralata_4": ["Casal de' Pazzi", "Congiura dei Pazzi"],
    "centocelle_3": ["Gordiano I", "Villa Gordiani"], "centocelle_4": ["Marcellino e Pietro", "Mausoleo di Elena", "Torpignattara"],
    "torreangela_3": ["Tor Bella Monaca", "Torre Angela"], "torreangela_4": ["Duilio Cambellotti", "Torre Angela"],
    "cinecitta_3": ["Appio Claudio Cieco", "Appio Claudio (Roma)"], "cinecitta_4": ["Tor Fiscale"],
    "garbatella_3": ["Catacombe di Commodilla", "Garbatella"], "garbatella_4": ["Alvaro Amici"],
    "torrino_3": ["Guglielmo Marconi", "Obelisco di Marconi"], "torrino_4": ["Enrico Mattei", "Palazzo ENI"],
    "ostia_3": ["Paolo Orlando"], "ostia_4": ["Santa Monica"],
    "aurelio_3": ["Papa Pio V", "Aurelio (Roma)"], "marconi_3": ["Quirino Majorana", "Marconi (zona di Roma)"], "marconi_4": ["Chiesa di Santa Passera"], "monteverde_3": ["Camillo de Lellis", "Azienda ospedaliera San Camillo-Forlanini"], "monteverde_4": ["Francesco Daverio"], "aurelio_4": ["Papa Pio XI", "Aurelio (Roma)"], "primavalle_3": ["Pietro Bembo", "Primavalle"], "primavalle_4": ["Villa del Pigneto"], "cassia_3": ["Villa di Livia", "Prima Porta"], "cassia_4": ["Fausta", "Labaro (Roma)"],
})


def wlink(t):
    return "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")


def caption(slug):
    e = EP[slug]
    if e.get("format") == 3:
        by_sa = "BY-SA" in e["credits_short"]
        tag = e["account"].replace(" ", "").replace("-", "").replace("à", "a")
        ask = " ".join(e["closing"]["question"])
        lines = [TEASER3[slug], "", ask + " Scrivilo nei commenti.", "",
                 "Fonti: " + "; ".join(f"Wikipedia, «{t}» {wlink(t)}" for t in (WIKI3[slug] if slug in WIKI3 else WIKI[slug]))
                 + ("; Wikisource, Purgatorio XI" if slug == "marconi" else "") + "; Wikidata.",
                 "Mappa: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright",
                 "Immagini da Wikimedia Commons: " + e["credits_short"].replace("mappa © OpenStreetMap; ", "").replace("; mappa © OpenStreetMap", ""),
                 "Voce, musica e video realizzati con l'IA da fonti aperte." + (" Video con licenza CC BY-SA 4.0." if by_sa else ""),
                 "", f"#ChiEra #{tag} #Roma #Municipio{e['mun']} #StoriadiRoma"]
        return "\n".join(lines)
    return caption_old(slug)


def caption_old(slug):
    e = EP[slug]
    by_sa = "BY-SA" in e["credits_short"]
    tag = e["account"].replace(" ", "").replace("-", "").replace("à", "a")
    lines = [TEASER[slug], "",
             "Fonti: Wikipedia (" + "; ".join(WIKI[slug]) + ")" + (", Wikisource (Purgatorio, canto XI)" if slug == "marconi" else "") + " e Wikidata.",
             "Immagini: " + e["credits_short"],
             "Voce, musica e video realizzati con l'IA da fonti aperte." + (" Video con licenza CC BY-SA 4.0." if by_sa else ""),
             "", f"#ChiEra #{tag} #Roma #Municipio{e['mun']} #StoriadiRoma"]
    return "\n".join(lines)


if __name__ == "__main__":
    out, md = {}, ["# Chi era? · didascalie dei reel: prime puntate (versione 2) e seconde puntate", ""]
    for slug, e in EP.items():
        c = caption(slug)
        out[slug] = {"account": e["account"], "street": f"{e['street']['kind']} {e['street']['name']}", "caption": c}
        md += [f"## {e['account']} · {e['street']['kind']} {e['street']['name']}", "", c, ""]
    json.dump(out, open(f"{ROOT}/out/didascalie.json", "w"), ensure_ascii=False, indent=1)
    open(f"{ROOT}/out/didascalie.md", "w").write("\n".join(md))
    print("\n".join(md[:12]))
```

## scripts/csearch.py

```python
"""Ricerca su Commons con il client del progetto e foglio di provini per scegliere.
  python3 csearch.py <slug> "ricerca 1" "ricerca 2" ...
Una richiesta per ricerca (titoli, licenza, autore e miniatura insieme), poi le miniature piccole del foglio.
Regole in claude/wikimedia-accesso.md: firma con contatto, una richiesta al secondo, Retry-After.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wm
from commons import sheet, OK, D

if __name__ == "__main__":
    slug, queries = sys.argv[1], sys.argv[2:]
    seen, recs = set(), []
    for q in queries:
        for r in wm.search(q, n=20, width=330):
            if r["title"] in seen:
                continue
            seen.add(r["title"])
            r.update(free=bool(OK.match(r["license"])), mime="image/jpeg", credit="", date="", q=q)
            if r["free"] and r["w"] >= 900:
                recs.append(r)
    json.dump(recs, open(f"{D}/{slug}.json", "w"), ensure_ascii=False, indent=1)
    sheet(recs[:30], f"{D}/{slug}.png")
    print(slug, len(seen), "trovate,", len(recs), "libere e grandi", flush=True)
```

## scripts/lsres.py

```python
"""Elenco dei risultati di una ricerca su Commons: python3 lsres.py <slug> [da] [a]"""
import json, sys
recs = json.load(open(f"/home/claude/davicino/data/commons/{sys.argv[1]}.json"))
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(recs)
for i, r in enumerate(recs[a:b], a):
    print(f"{i:3d} {r['w']}x{r['h']} {r['license'][:12]:12s} | {r['title'][5:95]} | {r['artist'][:25]} | q={r.get('q','')[:22]}")
```

## ep2/texts2.py

```python
"""Testi delle seconde puntate di «Chi era?» (un secondo personaggio per quartiere).
Fatti dalla voce di Wikipedia in italiano indicata accanto a ogni testo (data/wiki/<sigla>.json)."""
T2 = {}

# Prati · Pietro Della Valle (wiki: dellavalle)
T2["prati_2"] = ("Via Pietro della Valle. Ci passi ogni giorno. Ma chi era? Pietro Della Valle è un nobile romano, nato nel 1586. "
    "Nel 1614, dopo una delusione d'amore, parte per l'Oriente: Costantinopoli, il Cairo, le piramidi, Gerusalemme. "
    "A Baghdad sposa una donna cristiana, Sitti Maani, e con lei arriva in Persia. A Persepoli copia cinque segni di una scrittura misteriosa: "
    "è il primo europeo a descrivere il cuneiforme. Quando Maani muore, la fa mummificare e porta il suo corpo con sé per cinque anni, "
    "fino a Roma, dove la seppellisce all'Aracoeli. E dall'Oriente porta in Europa anche i primi gatti d'Angora. "
    "Ora lo sai: questa via ricorda un romano che attraversò l'Oriente, e tornò con una storia d'amore.")

# Trieste-Salario · Johann Joachim Winckelmann (wiki: winckelmann)
T2["trieste_2"] = ("Piazza Giovanni Winckelmann. Ci passi ogni giorno. Ma chi era? Johann Joachim Winckelmann nasce in Germania nel 1717, figlio di un calzolaio. "
    "Studia il greco quasi da solo, e nel 1755 arriva a Roma. Davanti all'Apollo del Belvedere e al Laocoonte resta incantato. "
    "Il cardinale Albani gli affida la sua biblioteca, e nel 1764 diventa soprintendente alle antichità di Roma. "
    "Per lui l'arte greca è «nobile semplicità e quieta grandezza»: un'idea che ispirerà Canova e il neoclassicismo. "
    "Nel 1768, di ritorno da Vienna con alcune medaglie d'oro avute in dono dall'imperatrice, si ferma in una locanda di Trieste, in attesa di una nave. "
    "Il vicino di camera lo accoltella per derubarlo. Ora lo sai: questa piazza ricorda un innamorato di Roma, ucciso proprio a Trieste.")

# Montesacro · Jacopo Sannazaro (wiki: sannazaro)
T2["montesacro_2"] = ("Via Jacopo Sannazzaro. Ci passi ogni giorno. Ma chi era? Jacopo Sannazaro è un poeta napoletano, nato nel 1457. "
    "Alla corte aragonese scrive l'«Arcadia»: pastori felici, boschi, amori e malinconia, tra prosa e versi. "
    "Quando il suo re, Federico, è costretto a fuggire in Francia, Sannazaro lo segue in esilio. "
    "E proprio mentre è lontano, nel 1504, a Napoli stampano l'Arcadia a sua insaputa: diventa uno dei libri più letti d'Europa, "
    "e a Roma darà il nome all'Accademia dell'Arcadia. Tornato a casa, fa costruire a Mergellina la chiesa dove riposa ancora oggi. "
    "Sulla sua tomba ci sono Apollo e Minerva: nel Settecento, per farli sembrare meno pagani, ci incidono sotto i nomi di Davide e Giuditta. "
    "Ora lo sai: questa via ricorda il poeta dell'Arcadia.")

# Pietralata · Wolfgang Amadeus Mozart (wiki: mozart, miserere)
T2["pietralata_2"] = ("Via Mozart. Ci passi ogni giorno. Ma chi era? Wolfgang Amadeus Mozart nasce a Salisburgo nel 1756. "
    "A tre anni batte i tasti del clavicembalo, a cinque compone, e prima dei sei anni suona già per le corti di Monaco e di Vienna. "
    "Nell'aprile del 1770, a quattordici anni, arriva a Roma con il padre. Nella Cappella Sistina ascolta il Miserere di Gregorio Allegri, "
    "un brano così sacro che il papa ne vieta le copie: chi lo esegue altrove rischia la scomunica. "
    "Mozart torna a casa e lo trascrive tutto a memoria. Due giorni dopo torna in Sistina solo per qualche piccola correzione. "
    "La minaccia della scomunica viene tolta, e qualche mese dopo papa Clemente Quattordicesimo lo nomina cavaliere dello Speron d'oro. "
    "Ora lo sai: questa via porta il nome del ragazzo che imparò a memoria la musica segreta del papa.")

# Centocelle · Domenico Panaroli (wiki: panaroli)
T2["centocelle_2"] = ("Via Domenico Panaroli. Ci passi ogni giorno. Ma chi era? Domenico Panaroli è un medico e botanico romano, nato nel 1587. "
    "Papa Innocenzo Decimo gli affida l'insegnamento di botanica e anatomia alla Sapienza. "
    "Scrive di medicina, e persino di come il tempo atmosferico influisce sulla salute. Ma oggi lo ricordiamo per un lavoro che lui stesso considerava minore. "
    "Nel 1643 il Colosseo è un posto ben diverso da oggi: sotto le arcate esterne ci sono case e botteghe, e dentro è un covo di ladri, pieno di vegetazione. "
    "Panaroli lo esplora e fa l'elenco delle piante che ci crescono: è il primo inventario della flora del Colosseo. "
    "Ora lo sai: questa via porta il nome dell'uomo che contò le piante del Colosseo.")

# Torre Angela · Jacopo Torriti (wiki: torriti_j)
T2["torreangela_2"] = ("Via Jacopo Torriti. Ci passi ogni giorno. Ma chi era? Jacopo Torriti è un pittore e mosaicista del Duecento. "
    "Di lui sappiamo pochissimo: forse nasce a Torrita di Siena, e a Roma lavora vicino a Pietro Cavallini. "
    "Nel 1291 papa Niccolò Quarto gli affida il mosaico dell'abside di San Giovanni in Laterano. "
    "Lì, tra apostoli e martiri, Torriti mette un piccolo autoritratto, vestito da frate francescano, e una firma: «Iacobus Torriti pictor hoc opus fecit». "
    "Pochi anni dopo crea il suo capolavoro, l'Incoronazione della Vergine, nell'abside di Santa Maria Maggiore: figure solenni su un fondo d'oro. "
    "Ora lo sai: questa via porta il nome di chi ha firmato due absidi d'oro di Roma.")

# Cinecittà · Spartaco (wiki: spartaco)
T2["cinecitta_2"] = ("Viale Spartaco. Ci passi ogni giorno. Ma chi era? Spartaco è un guerriero della Tracia, l'odierna Bulgaria, catturato dai Romani e ridotto in schiavitù. "
    "Intorno al 75 avanti Cristo viene venduto a una scuola di gladiatori di Capua. Nel 73 fugge con settanta compagni, armati di coltelli e spiedi presi alla mensa. "
    "Si rifugiano sul Vesuvio, e da lì sconfiggono le truppe mandate a catturarli. A loro si uniscono schiavi fuggitivi, pastori e contadini poveri: "
    "diventano un esercito che batte i Romani almeno nove volte. Solo nel 71 Crasso li ferma: Spartaco muore in battaglia, "
    "e moltissimi prigionieri vengono crocifissi lungo la via Appia, da Capua a Roma. Ora lo sai: questo viale ricorda lo schiavo che fece tremare Roma.")

# Garbatella · Antonio Pigafetta (wiki: pigafetta)
T2["garbatella_2"] = ("Via Francesco Antonio Pigafetta. Ci passi ogni giorno. Ma chi era? Antonio Pigafetta nasce a Vicenza intorno al 1492. "
    "Nel 1519 riesce a imbarcarsi, come passeggero, nella spedizione di Ferdinando Magellano, e annota tutto, giorno per giorno. "
    "Nelle Filippine Magellano viene ucciso in battaglia, e Pigafetta resta ferito. Nel 1522 rientra in Spagna una sola nave, la Victoria, con diciotto superstiti: "
    "è il primo giro del mondo, e Pigafetta è tra loro. Alle isole di Capo Verde scoprono che il calendario di bordo è indietro di un giorno, "
    "anche se il suo diario non ha errori. Il suo racconto, creduto perduto, viene ritrovato solo nel 1797. "
    "Ora lo sai: questa via ricorda chi raccontò il primo giro del mondo.")

# Torrino · sant'Andrea Corsini (wiki: corsini)
T2["torrino_2"] = ("Via Sant'Andrea Corsini. Ci passi ogni giorno. Ma chi era? Andrea Corsini nasce a Firenze nel 1301, in una famiglia nobile. "
    "Da ragazzo fa una vita dissoluta, poi cambia strada e diventa frate carmelitano. Studia a Parigi, vive alla corte del papa ad Avignone, "
    "e torna a Firenze come priore. Nel 1349 lo eleggono vescovo di Fiesole: non vuole, ma alla fine accetta. "
    "Secondo la leggenda, a convincerlo è la Madonna. Il papa lo manda a Bologna, a mettere pace tra le fazioni in lotta. "
    "Si ammala celebrando la messa di Natale e muore il giorno dell'Epifania del 1374. "
    "Nel 1738 un papa della sua famiglia, Clemente Dodicesimo, lo fa celebrare anche a Roma. "
    "Ora lo sai: questa via porta il nome di un santo che metteva pace tra le città.")

# Ostia · Giuliano della Rovere, papa Giulio II (wiki: giulio2, castellogiulio)
T2["ostia_2"] = ("Piazza Giuliano della Rovere. Ci passi ogni giorno. Ma chi era? Giuliano della Rovere nasce in Liguria nel 1443, nipote di papa Sisto Quarto, e diventa cardinale. "
    "Nel 1483 fa costruire il castello di Ostia, per proteggere la costa di Roma e i suoi rifornimenti di cibo. "
    "Anni dopo, quando teme per la sua vita, è proprio a Ostia che cerca rifugio. Nel 1503 diventa papa: è Giulio Secondo. "
    "Chiama Michelangelo e Raffaello, avvia la nuova basilica di San Pietro, fonda i Musei Vaticani e la Guardia Svizzera. "
    "Il suo castello, invece, ha un destino strano: nel 1557 una piena cambia il corso del Tevere, e intorno restano solo paludi. "
    "Ora lo sai: questa piazza porta il nome del papa che costruì il castello di Ostia.")

# Marconi · Bartolomeo Cristofori (wiki: cristofori)
T2["marconi_2"] = ("Via Bartolomeo Cristofori. Ci passi ogni giorno. Ma chi era? Bartolomeo Cristofori nasce a Padova nel 1655 e costruisce clavicembali. "
    "Verso il 1688 il principe Ferdinando de' Medici lo porta a Firenze, a curare la sua collezione di strumenti. "
    "E gli chiede qualcosa di nuovo: uno strumento che non pizzichi le corde, ma le percuota. "
    "Cristofori inventa una meccanica a martelletti: è il fortepiano, l'antenato del pianoforte. "
    "Nel suo unico ritratto tiene in mano proprio il disegno di quella meccanica. "
    "Dei suoi fortepiani ne sono arrivati fino a noi tre: uno, del 1722, è qui a Roma, al Museo degli strumenti musicali. "
    "Ora lo sai: questa via ricorda l'uomo da cui è nato il pianoforte.")

# Monteverde · Edward Jenner (wiki: jenner)
T2["monteverde_2"] = ("Via Edoardo Jenner. Ci passi ogni giorno. Ma chi era? Edward Jenner è un medico di campagna inglese, nato nel 1749. "
    "È curioso di tutto: fa volare mongolfiere, e per i suoi studi sul cuculo entra nella Royal Society. "
    "Ma il suo vero nemico è il vaiolo, che in Europa uccide un malato su sei. "
    "Jenner nota che chi munge le mucche e prende il vaiolo bovino, una forma leggera, poi non si ammala. "
    "Nel 1796 fa la prova: prende il pus dalla mano di una donna contagiata da una mucca e lo inietta a James Phipps, il figlio di nove anni del suo giardiniere. "
    "Nasce la vaccinazione: in dieci anni i casi di vaiolo crollano, e Napoleone la rende obbligatoria per il suo esercito. "
    "Ora lo sai: questa via ricorda l'uomo che ha introdotto il vaccino.")

# Aurelio · Maria Malibran (wiki: malibran)
T2["aurelio_2"] = ("Via Maria Malibran. Ci passi ogni giorno. Ma chi era? Maria Malibran nasce a Parigi nel 1808, figlia del tenore Manuel García. "
    "Ha una voce fuori dal comune: più di tre ottave, dal grave del contralto agli acuti del soprano. Canta perfino ruoli da tenore. "
    "In una tournée a New York conosce un banchiere di ventisette anni più vecchio, e lo sposa: da lui prende il cognome con cui diventerà famosa. "
    "A Venezia va a cantare alla Fenice in gondola, con un gondoliere vestito con un costume disegnato da lei. "
    "Nel luglio del 1836 cade da cavallo, e non guarisce più: muore a Manchester a settembre, a soli ventotto anni. "
    "Ora lo sai: questa via porta il nome di una leggenda dell'opera.")

# Primavalle · Giuseppe Mezzofanti (wiki: mezzofanti)
T2["primavalle_2"] = ("Via Giuseppe Mezzofanti. Ci passi ogni giorno. Ma chi era? Giuseppe Mezzofanti nasce a Bologna nel 1774, figlio di un falegname. "
    "Fin da bambino ha una memoria fuori dal comune. A scuola conosce dei gesuiti stranieri in esilio, e parlando con loro impara lo svedese, "
    "il tedesco, lo spagnolo e alcune lingue dei nativi d'America. Diventa prete e professore di ebraico, arabo e greco. Il cinese gli resiste quattro mesi. "
    "Lord Byron lo chiama «un mostro delle lingue»: ne parla quasi alla perfezione trentotto, e altre quaranta un po' meno, senza mai uscire dall'Italia. "
    "Nel 1833 diventa custode della Biblioteca Vaticana, e nel 1838 cardinale. "
    "Ora lo sai: questa via porta il nome dell'uomo che parlava settantotto lingue.")

# Cassia · Gaio Flaminio e la via Flaminia (wiki: flaminio, flaminia)
T2["cassia_2"] = ("Via Flaminia. Ci passi ogni giorno. Ma chi era? Flaminia viene da Flaminio: Gaio Flaminio, un politico romano del terzo secolo avanti Cristo, "
    "l'uomo del popolo contro il Senato. Nel 220 avanti Cristo, da censore, avvia la strada che porta il suo nome: da Roma, per Ponte Milvio, fino a Rimini. "
    "E a Roma costruisce il primo circo stabile, il Circo Flaminio. Nel 217 è console, mentre Annibale scende in Italia. "
    "Per non farsi trattenere dal Senato, parte di nascosto verso il suo esercito. Ma al lago Trasimeno, ostacolati dalla nebbia, "
    "i Romani cadono in una terribile imboscata, e Flaminio muore. Ora lo sai: la Flaminia porta il nome di un console caduto sul Trasimeno.")
```

## ep2/episodes.py

```python
"""Seconde puntate di «Chi era?»: un secondo personaggio per ogni quartiere.
Stessa grafica e stessi account delle prime; musica d'epoca già pagata (diversa da quella della prima puntata dello stesso account).
Immagini: Wikimedia Commons (scaricate con scripts/getimg.py) e magazzino comune QuartieriNews/da-vicino-materiali (ep2/reuse.py).
Suoni: data/sfx/*.wav a -20 LUFS (i nuovi da ElevenLabs, flow uAzEWzFpWbBVAgZSib6n; gli altri già nel magazzino)."""
import sys
sys.path.insert(0, "/home/claude/davicino/ep2")
from texts2 import T2

SFX = "/home/claude/davicino/data/sfx"
AUTO = {"under_db": -14.0, "end_db": -7.0, "keep": 0.4}
BASE = {  # slug della prima puntata, tipo e nome della via, musica
    "prati_2": ("prati", "Via", "Pietro della Valle", "rinasc_1"),
    "trieste_2": ("trieste", "Piazza", "Giovanni Winckelmann", "rinasc_2"),
    "montesacro_2": ("montesacro", "Via", "Jacopo Sannazzaro", "rinasc_3"),
    "pietralata_2": ("pietralata", "Via", "Mozart", "otto_2"),
    "centocelle_2": ("centocelle", "Via", "Domenico Panaroli", "rinasc_4"),
    "torreangela_2": ("torreangela", "Via", "Jacopo Torriti", "medievale_a"),
    "cinecitta_2": ("cinecitta", "Viale", "Spartaco", "antica_3"),
    "garbatella_2": ("garbatella", "Via", "Francesco Antonio Pigafetta", "rinasc_2"),
    "torrino_2": ("torrino", "Via", "Sant'Andrea Corsini", "medievale_b"),
    "ostia_2": ("ostia", "Piazza", "Giuliano della Rovere", "rinasc_4"),
    "marconi_2": ("marconi", "Via", "Bartolomeo Cristofori", "rinasc_1"),
    "monteverde_2": ("monteverde", "Via", "Edoardo Jenner", "otto_4"),
    "aurelio_2": ("aurelio", "Via", "Maria Malibran", "otto_3"),
    "primavalle_2": ("primavalle", "Via", "Giuseppe Mezzofanti", "otto_1"),
    "cassia_2": ("cassia", "Via", "Flaminia", "antica_1"),
}
PD = "pubblico dominio"


def sfx(name, cue, gain, offset=0.0, **kw):
    return dict(file=f"{SFX}/{name}.wav", cue=cue, gain_db=gain, offset=offset, **kw)


E = {}

# ---------------------------------------------------------------- I · Prati · Pietro Della Valle
E["prati_2"] = dict(
    opening={"img": "File:Chiesa Sacro Cuore del Suffragio Rome.jpg", "credit": "Foto acediscovery · CC BY 4.0", "from": [0.5, 0.42], "to": [0.5, 0.36]},
    scenes=[
        {"type": "print", "cue": ["Pietro", 2], "img": "File:Pietro Della Valle.jpg", "credit": f"Thomas Hirschmann, XVII secolo · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.78], "zoom": [1.0, 1.07],
         "namecard": {"title": "Pietro Della Valle", "sub": "viaggiatore romano · 1586–1652", "cue": "nobile"}},
        {"type": "date", "cue": ["Nel", 2], "big": "1614", "small": ["parte per l'Oriente", "dopo una delusione d'amore"]},
        {"type": "print", "cue": "Costantinopoli,", "img": "File:Pietro della Valle Reißbeschreibung.jpg", "credit": f"Frontespizio dei Viaggi, edizione tedesca del 1674 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "I suoi Viaggi, tradotti in tutta Europa", "cue": "piramidi,"}},
        {"type": "print", "cue": "Baghdad", "img": "File:Sitti Maani Gioerida della Valle.jpg", "credit": f"Da Jan van Hasselt, 1627 · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07],
         "namecard": {"title": "Sitti Maani", "sub": "sposa Pietro a Baghdad nel 1616", "cue": "Sitti"}},
        {"type": "photo", "cue": "Persepoli", "img": "File:Copper engraving of Persepolis.jpg", "credit": f"Persepoli in un'incisione del 1724 · {PD}",
         "zoom": [1.05, 1.18], "from": [0.35, 0.5], "to": [0.62, 0.5],
         "chip": {"text": "Il primo europeo a descrivere il cuneiforme", "cue": "primo"}},
        {"type": "print", "cue": "Quando", "img": "File:Pietro della Valle - Voyages de Pietro della Valle.jpg", "credit": f"Pietro e Maani nei Voyages de Pietro della Valle · {PD}",
         "zoom": [1.0, 1.08], "chip": {"text": "Pietro e Maani", "cue": "mummificare"}},
        {"type": "photo", "cue": "fino", "img": "File:Santa Maria in Aracoeli Rome interior.jpg", "credit": "Foto MatthiasKabel · CC BY-SA 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.62], "to": [0.5, 0.48], "chip": {"text": "Santa Maria in Aracoeli, Roma", "cue": "seppellisce"}},
        {"type": "photo", "cue": "dall'Oriente", "img": "File:Turkish Angora cat.jpg", "credit": "Foto SlowPhoton · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.42], "to": [0.5, 0.38], "chip": {"text": "Il gatto d'Angora", "cue": "gatti"}},
    ],
    closing={"cue": "Ora", "img": "File:Roma. Il nuovo quartiere dei Prati, visto dal Pincio (xilografia).jpg", "credit": "Xilografia dell'Ottocento · CC0", "from": [0.5, 0.5]},
    sfx=[sfx("caravan", "parte", -16, -0.2, dur=5.5, fade_out=1.8), sfx("quill", "copia", -16, 0.0, dur=2.6, fade_out=0.6),
         sfx("bells_n", "seppellisce", -21, -0.2, dur=3.6, fade_out=1.4)],
    credits_short="acediscovery (CC BY 4.0); Thomas Hirschmann; edizione tedesca dei Viaggi, 1674; da Jan van Hasselt; incisione di Persepoli, 1724; "
                  "Voyages de Pietro della Valle (pubblico dominio); MatthiasKabel (CC BY-SA 3.0); SlowPhoton (CC BY-SA 4.0); xilografia dell'Ottocento (CC0).",
)

# ---------------------------------------------------------------- II · Trieste-Salario · Johann Joachim Winckelmann
E["trieste_2"] = dict(
    opening={"img": "File:Arco Quartiere coppedè.jpg", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.45], "to": [0.5, 0.40]},
    scenes=[
        {"type": "print", "cue": "Johann", "img": "File:Angelika Kauffmann - Bildnis Johann Joachim Winckelmann (1764).jpg",
         "credit": f"Angelika Kauffmann, 1764 · {PD}", "crop": [0.0, 0.0, 1.0, 0.82], "zoom": [1.0, 1.07],
         "namecard": {"title": "Winckelmann", "sub": "Johann Joachim · archeologo · 1717–1768", "cue": "nasce"}},
        {"type": "date", "cue": "Studia", "big": "1755", "small": ["dalla Germania", "arriva a Roma"]},
        {"type": "photo", "cue": "Davanti", "img": "File:Belvedere Apollo Pio-Clementino Inv1015.jpg", "credit": f"Apollo del Belvedere · foto Marie-Lan Nguyen, {PD}",
         "zoom": [1.0, 1.08], "from": [0.5, 0.3], "to": [0.5, 0.36], "chip": {"text": "L'Apollo del Belvedere", "cue": "Belvedere"}},
        {"type": "photo", "cue": "Laocoonte", "img": "File:Laocoon Pio-Clementino Inv1059-1064-1067.jpg", "credit": f"Il Laocoonte, Musei Vaticani · foto Marie-Lan Nguyen, {PD}",
         "zoom": [1.05, 1.14], "from": [0.5, 0.35], "to": [0.5, 0.42]},
        {"type": "print", "cue": "cardinale", "img": "File:Johann Joachim Winckelmann (Anton von Maron 1768).jpg", "credit": f"Anton von Maron, 1767 · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "chip": {"text": "Bibliotecario del cardinale Albani", "cue": "biblioteca,"}},
        {"type": "date", "cue": ["nel", 3], "big": "1764", "small": ["soprintendente", "alle antichità di Roma"]},
        {"type": "photo", "cue": "Per", "img": "File:Laocoon Pio-Clementino Inv1059-1064-1067.jpg", "credit": f"Il Laocoonte, Musei Vaticani · foto Marie-Lan Nguyen, {PD}",
         "zoom": [1.25, 1.35], "from": [0.42, 0.3], "to": [0.45, 0.3], "dark": 0.55,
         "quote": {"lines": ["«nobile semplicità", "e quieta grandezza»"], "cue": "semplicità", "size": 96, "pitch": 112}},
        {"type": "photo", "cue": "un'idea", "img": "File:Villa Albani Roma.jpg", "credit": f"Villa Albani · foto Patafisik, {PD}",
         "zoom": [1.0, 1.08], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Villa Albani, Roma", "cue": "Canova"}},
        {"type": "date", "cue": ["Nel", 4], "big": "1768", "small": ["di ritorno da Vienna", "con medaglie d'oro in dono"]},
        {"type": "photo", "cue": "ferma", "img": "File:Das Cenotaph für Johann Joachim Winckelmann in Triest 01.jpg",
         "credit": "Il cenotafio di Winckelmann a Trieste · foto JensKunstfreund, CC BY-SA 4.0", "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.5],
         "dark": 0.2, "chip": {"text": "Trieste", "cue": "Trieste,"}},
        {"type": "photo", "cue": "vicino", "img": "File:Angelika Kauffmann - Bildnis Johann Joachim Winckelmann (1764).jpg",
         "credit": f"Angelika Kauffmann, 1764 · {PD}", "zoom": [1.15, 1.25], "from": [0.5, 0.3], "to": [0.5, 0.28], "dark": 0.6,
         "quote": {"lines": ["8 giugno", "1768"], "cue": "accoltella", "size": 120, "pitch": 128}},
    ],
    closing={"cue": "Ora", "img": "File:Mausoleo di Santa Costanza - esterno.jpg", "credit": "Foto Grosseto2 · CC BY 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("coin", "medaglie", -13, 0.1), sfx("inn", "locanda", -15, -0.2, dur=4.6, fade_out=1.5)],
    credits_short="Livioandronico2013 (CC BY-SA 4.0); Angelika Kauffmann, 1764; Marie-Lan Nguyen; Anton von Maron, 1767; Patafisik (pubblico dominio); "
                  "JensKunstfreund (CC BY-SA 4.0); Grosseto2 (CC BY 4.0).",
)

# ---------------------------------------------------------------- III · Montesacro · Jacopo Sannazaro
E["montesacro_2"] = dict(
    opening={"img": "File:Q16 Montesacro - città Giardino 2988.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Jacopo", 2], "img": "File:Titian (c. 1488-Venice 1576) - Portrait of Jacopo Sannazaro (1458-1530) - RCIN 407190 - Royal Collection.jpg",
         "credit": f"Tiziano (attribuito), 1514–18 circa · {PD}", "zoom": [1.0, 1.07],
         "namecard": {"title": "Jacopo Sannazaro", "sub": "poeta · 1457–1530", "cue": "poeta"}},
        {"type": "photo", "cue": "Alla", "img": "File:Nicolas Poussin - Et in Arcadia ego (deuxième version).jpg", "credit": f"Nicolas Poussin, Et in Arcadia ego, 1638 · {PD}",
         "zoom": [1.05, 1.14], "from": [0.3, 0.5], "to": [0.45, 0.5], "chip": {"text": "L'Arcadia: pastori, boschi e malinconia", "cue": "pastori"}},
        {"type": "photo", "cue": "amori", "img": "File:Nicolas Poussin - Et in Arcadia ego (deuxième version).jpg", "credit": f"Nicolas Poussin, Et in Arcadia ego, 1638 · {PD}",
         "zoom": [1.35, 1.45], "from": [0.45, 0.55], "to": [0.58, 0.52], "dark": 0.1},
        {"type": "date", "cue": "Quando", "big": "1501", "small": ["il re Federico fugge in Francia", "e Sannazaro lo segue"]},
        {"type": "photo", "cue": "proprio", "img": "File:Iacopo sannazzaro, arcadia, per sigismondo mayr, napoli 1504 (na., bibl. nazionale).jpg",
         "credit": "Arcadia, Napoli 1504 (Biblioteca Nazionale) · foto Sailko, CC BY-SA 4.0", "zoom": [1.05, 1.16], "from": [0.55, 0.45], "to": [0.62, 0.5],
         "chip": {"text": "Arcadia, Napoli 1504", "cue": "1504,"}},
        {"type": "photo", "cue": "diventa", "img": "File:Iacopo sannazzaro, arcadia, per sigismondo mayr, napoli 1504 (na., bibl. nazionale).jpg",
         "credit": "Arcadia, Napoli 1504 (Biblioteca Nazionale) · foto Sailko, CC BY-SA 4.0", "zoom": [1.4, 1.5], "from": [0.62, 0.4], "to": [0.64, 0.5],
         "chip": {"text": "Uno dei libri più letti d'Europa", "cue": "letti"}},
        {"type": "date", "cue": "darà", "big": "1690", "small": ["a Roma nasce", "l'Accademia dell'Arcadia"]},
        {"type": "photo", "cue": "Tornato", "img": "File:Chiesa di Santa Maria del Parto a Mergellina 2.JPG", "credit": "Foto Mentnafunangann · CC BY-SA 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.5], "to": [0.5, 0.42], "chip": {"text": "Santa Maria del Parto, Mergellina", "cue": "Mergellina"}},
        {"type": "photo", "cue": "Sulla", "img": "File:Tomba sannazaro, view.JPG", "credit": "La tomba di Sannazaro · foto Mentnafunangann, CC BY-SA 3.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.55], "to": [0.5, 0.45], "chip": {"text": "La tomba, con Apollo e Minerva", "cue": "Minerva:"}},
        {"type": "print", "cue": "incidono", "img": "File:Tomba sannazaro, minerva (giuditta) dell'ammannati.jpg", "credit": "Minerva, detta Giuditta · foto Mentnafunangann, CC BY-SA 3.0",
         "maxw": 560, "maxh": 820, "zoom": [1.0, 1.06], "chip": {"text": "Sotto Minerva, il nome IUDITH", "cue": "Giuditta."}},
    ],
    closing={"cue": "Ora", "img": "File:Roma - Chiesa dei Santi Angeli Custodi - 2023-09-30 18-59-35 001.JPG", "credit": "Foto Albarubescens · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("pasture", "pastori", -18, -0.3, dur=6.5, fade_in=0.6, fade_out=2.0), sfx("bells_n", "chiesa", -20, -0.2, dur=4.0, fade_out=1.5)],
    credits_short="Lalupa (CC BY-SA 3.0); Tiziano; Nicolas Poussin (pubblico dominio); Sailko (CC BY-SA 4.0); Mentnafunangann (CC BY-SA 3.0); Albarubescens (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- IV · Pietralata · Wolfgang Amadeus Mozart
E["pietralata_2"] = dict(
    opening={"img": "File:Pietralata 2007.JPG", "credit": "Foto MarteN253 · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "print", "cue": "Wolfgang", "img": "File:Wolfgang Amadé Mozart as a Boy.jpg", "credit": f"Mozart bambino, da C. L. Bode · {PD}", "zoom": [1.0, 1.07],
         "namecard": {"title": "Mozart", "sub": "Wolfgang Amadeus · compositore · 1756–1791", "cue": "nasce"}},
        {"type": "photo", "cue": "batte", "img": "File:Leopold Mozart and His Children Maria Anna and Wolfgang Giving a Concert in Paris MET DP872110.jpg",
         "credit": "J.-B. Delafosse da Carmontelle, 1764 · Metropolitan Museum, CC0", "zoom": [1.0, 1.12], "from": [0.5, 0.3], "to": [0.5, 0.58],
         "chip": {"text": "In concerto con il padre e la sorella", "cue": "corti"}},
        {"type": "print", "cue": "Nell'aprile", "img": "File:Portrait of Wolfgang Amadeus Mozart at the age of 13 in Verona, 1770.jpg",
         "credit": f"Ritratto di Verona, 1770 · {PD}", "zoom": [1.0, 1.07], "chip": {"text": "1770 · a quattordici anni, verso Roma", "cue": "quattordici"}},
        {"type": "photo", "cue": "Nella", "img": "File:Roma interno della Cappella Sistina nel Vaticano.jpg", "credit": f"La Cappella Sistina in un'incisione · {PD}",
         "zoom": [1.05, 1.14], "from": [0.5, 0.5], "to": [0.5, 0.4], "chip": {"text": "La Cappella Sistina", "cue": "Sistina"}},
        {"type": "photo", "cue": "brano", "img": "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (01 of 12).jpg",
         "credit": f"Il Miserere di Gregorio Allegri, copia del Settecento (BnF) · {PD}", "zoom": [1.05, 1.14], "from": [0.4, 0.4], "to": [0.45, 0.45],
         "chip": {"text": "Copiarlo era vietato", "cue": "copie:"}},
        {"type": "photo", "cue": ["Mozart", 3], "img": "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (02 of 12).jpg",
         "credit": f"Il Miserere di Gregorio Allegri, copia del Settecento (BnF) · {PD}", "zoom": [1.2, 1.3], "from": [0.5, 0.45], "to": [0.55, 0.5], "dark": 0.55,
         "quote": {"lines": ["tutto", "a memoria"], "cue": "memoria.", "size": 124, "pitch": 132}},
        {"type": "date", "cue": "Due", "big": "2 GIORNI", "small": ["dopo, torna in Sistina", "per qualche correzione"]},
        {"type": "print", "cue": "minaccia", "img": "File:Giovanni Domenico Porta – Ritratto di papa Clemente XIV (c. 1770).jpg", "credit": f"Giovanni Domenico Porta, 1770 circa · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "namecard": {"title": "Clemente XIV", "sub": "papa dal 1769 al 1774", "cue": "Clemente"}},
        {"type": "photo", "cue": "cavaliere", "img": "File:Mozart Bologna portrait copy.jpg", "credit": f"Ritratto di Bologna, 1777 (copia di A. M. Nardi) · {PD}",
         "zoom": [1.15, 1.25], "from": [0.5, 0.42], "to": [0.5, 0.5], "chip": {"text": "La croce dello Speron d'oro, nel ritratto del 1777", "cue": "Speron"}},
    ],
    closing={"cue": "Ora", "img": "File:Chiesa san michele arcangelo a pietralata.JPG", "credit": "Foto Marten253 · CC BY-SA 3.0", "from": [0.5, 0.5]},
    sfx=[sfx("harpsichord", "clavicembalo,", -17, 0.0, dur=3.8, fade_out=1.2), sfx("choir", "Miserere", -17, -0.2, dur=6.5, fade_in=0.5, fade_out=2.0),
         sfx("quill", "trascrive", -16, 0.0, dur=2.6, fade_out=0.6)],
    credits_short="MarteN253 (CC BY-SA 3.0); da C. L. Bode; J.-B. Delafosse, Metropolitan Museum (CC0); ritratto di Verona, 1770; Cappella Sistina, incisione; "
                  "manoscritto del Miserere, BnF; G. D. Porta; ritratto di Bologna, copia di A. M. Nardi (pubblico dominio); Marten253 (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- V · Centocelle · Domenico Panaroli
E["centocelle_2"] = dict(
    opening={"img": "File:Piazzadeimirti.jpg", "credit": "Foto Vermanio · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Domenico", 2], "img": "File:Sant'ivo alla sapienza, cortile 02.JPG", "credit": "Sant'Ivo alla Sapienza · foto sailko, CC BY-SA 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.4], "to": [0.5, 0.32], "dark": 0.15,
         "namecard": {"title": "Domenico Panaroli", "sub": "medico e botanico · 1587–1657", "cue": "medico"}},
        {"type": "print", "cue": "Papa", "img": "File:Retrato del Papa Inocencio X. Roma, by Diego Velázquez.jpg", "credit": f"Diego Velázquez, 1650 · {PD}",
         "crop": [0.05, 0.0, 0.95, 0.75], "zoom": [1.0, 1.07], "namecard": {"title": "Innocenzo X", "sub": "papa dal 1644 al 1655", "cue": "Innocenzo"}},
        {"type": "photo", "cue": "Scrive", "img": "File:Chiesa di Sant'Ivo alla Sapienza, before 1976 - Archivio Accademia delle Scienze Torino, MAF 0030.jpg",
         "credit": f"Sant'Ivo alla Sapienza · Archivio dell'Accademia delle Scienze di Torino, {PD}", "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.38],
         "chip": {"text": "Aerologia, 1642: l'aria e la salute", "cue": "atmosferico"}},
        {"type": "photo", "cue": ["Ma", 2], "img": "File:Colosseopiranesi.jpg", "credit": f"G. B. Piranesi, il Colosseo · {PD}",
         "zoom": [1.05, 1.15], "from": [0.4, 0.5], "to": [0.6, 0.5], "dark": 0.1},
        {"type": "date", "cue": ["Nel", 2], "big": "1643", "small": ["il Colosseo:", "case, botteghe e ladri"]},
        {"type": "photo", "cue": "sotto", "img": "File:Christoffer Wilhelm Eckersberg - View of the interior of the Colosseum - Google Art Project.jpg",
         "credit": f"C. W. Eckersberg, 1815 circa · {PD}", "zoom": [1.0, 1.1], "from": [0.5, 0.45], "to": [0.5, 0.55],
         "chip": {"text": "Il Colosseo invaso dalle piante, in un dipinto del 1815", "cue": "vegetazione."}},
        {"type": "photo", "cue": ["Panaroli", 3], "img": "File:Eckersberg, CW - Et parti af det indre af Colosseum - 1816.jpg", "credit": f"C. W. Eckersberg, 1816 · {PD}",
         "zoom": [1.05, 1.16], "from": [0.45, 0.6], "to": [0.55, 0.5], "fx": {"kind": "dust", "seed": 4, "n": 50},
         "chip": {"text": "1643 · il primo elenco delle piante del Colosseo", "cue": "primo"}},
    ],
    closing={"cue": "Ora", "img": "File:Veduta del Parco di Centocelle al tramonto.jpg", "credit": "Foto Leonardo Falcioni · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("ruinwind", "Colosseo", -19, -0.4, dur=7.0, fade_in=0.8, fade_out=2.5), sfx("quill", "l'elenco", -16, 0.0, dur=2.6, fade_out=0.6)],
    credits_short="Vermanio (CC BY-SA 4.0); sailko (CC BY-SA 3.0); Diego Velázquez; Archivio dell'Accademia delle Scienze di Torino; G. B. Piranesi; "
                  "C. W. Eckersberg (pubblico dominio); Leonardo Falcioni (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- VI · Torre Angela · Jacopo Torriti
E["torreangela_2"] = dict(
    opening={"img": "File:Station of Line C Metro in Rome Torre Angela.JPG", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.55, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Jacopo", 2], "img": "File:Sainte Lucie Jacopo Torriti Musée de Genoble 04082017 1.jpg",
         "credit": "Santa Lucia, attribuita a Jacopo Torriti · Musée de Grenoble, CC0", "zoom": [1.0, 1.07],
         "namecard": {"title": "Jacopo Torriti", "sub": "pittore e mosaicista · XIII secolo", "cue": "pittore"}},
        {"type": "photo", "cue": "Di", "img": "File:Sainte Lucie Jacopo Torriti Musée de Genoble 04082017 1.jpg", "credit": "Santa Lucia, attribuita a Jacopo Torriti · Musée de Grenoble, CC0",
         "zoom": [1.25, 1.35], "from": [0.5, 0.3], "to": [0.5, 0.34], "dark": 0.55,
         "quote": {"lines": ["di lui", "sappiamo pochissimo"], "cue": "pochissimo:", "size": 104, "pitch": 118}},
        {"type": "print", "cue": "Nel", "img": "File:Nicolaus IV in San Giovanni in Laterano apse mosaic.jpg", "credit": f"Niccolò IV nel mosaico del Laterano · {PD}",
         "maxw": 560, "maxh": 820, "zoom": [1.0, 1.06], "namecard": {"title": "Niccolò IV", "sub": "papa dal 1288 al 1292", "cue": "Niccolò"}},
        {"type": "photo", "cue": "mosaico", "img": "File:Apse decorated with mosaics, Arch Basilica of St John Lateran, Rome, Italy (46411564262).jpg",
         "credit": "San Giovanni in Laterano · foto Deb Nystrom, CC BY 2.0", "zoom": [1.0, 1.1], "from": [0.5, 0.45], "to": [0.5, 0.5],
         "chip": {"text": "L'abside di San Giovanni in Laterano", "cue": "Laterano."}},
        {"type": "photo", "cue": "Lì,", "img": "File:Detail, Apse Mosaic, St. John Lateran, Rome, Italy (46020766322).jpg", "credit": "Foto Deb Nystrom · CC BY 2.0",
         "zoom": [1.05, 1.16], "from": [0.4, 0.55], "to": [0.6, 0.55], "fx": {"kind": "twinkle", "seed": 3, "n": 40, "box": [0.05, 0.1, 0.95, 0.7], "color": [255, 220, 150]}},
        {"type": "date", "cue": "firma:", "big": "LA FIRMA", "small": ["«Iacobus Torriti pictor", "hoc opus fecit»"]},
        {"type": "photo", "cue": "Pochi", "img": "File:Apse mosaic SM Maggiore.jpg", "credit": f"Santa Maria Maggiore · foto Jastrow, {PD}",
         "zoom": [1.0, 1.1], "from": [0.5, 0.5], "to": [0.5, 0.45], "chip": {"text": "L'Incoronazione della Vergine, Santa Maria Maggiore", "cue": "l'Incoronazione"}},
        {"type": "photo", "cue": "figure", "img": "File:Jacopo Torriti, Santi e papa Niccolò IV, mosaici dell'abside di Santa Maria Maggiore a Roma.jpg",
         "credit": "Foto Fabrizio Garrisi · CC0", "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5],
         "fx": {"kind": "twinkle", "seed": 8, "n": 55, "box": [0.05, 0.05, 0.95, 0.9], "color": [255, 220, 150]}},
    ],
    closing={"cue": "Ora", "img": "File:Basilica di Santa Maria Maggiore abside a Roma.jpg", "credit": "Foto Wolfgang Moroder · CC BY-SA 3.0", "from": [0.5, 0.45]},
    sfx=[sfx("brush", "lavora", -18, 0.0, dur=2.5, fade_out=0.8), sfx("mosaic", "mosaico", -15, 0.0, dur=3.5, fade_out=1.0),
         sfx("mosaic", "fondo", -18, 0.0, dur=3.0, fade_out=1.0)],
    credits_short="Livioandronico2013 (CC BY-SA 4.0); Musée de Grenoble (CC0); mosaico del Laterano (pubblico dominio); Deb Nystrom (CC BY 2.0); "
                  "Jastrow (pubblico dominio); Fabrizio Garrisi (CC0); Wolfgang Moroder (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- VII · Cinecittà · Spartaco
CAMPANIA_COAST = [[13.56, 41.24], [13.75, 41.24], [13.88, 41.11], [13.94, 41.02], [14.03, 40.92], [14.06, 40.86], [14.08, 40.79], [14.12, 40.82],
                  [14.19, 40.80], [14.25, 40.835], [14.31, 40.83], [14.36, 40.80], [14.44, 40.75], [14.48, 40.70], [14.43, 40.65], [14.37, 40.63],
                  [14.33, 40.58], [14.42, 40.60], [14.55, 40.62], [14.70, 40.66], [14.80, 40.67]]
CAMPANIA_MAP = {
    "sea": CAMPANIA_COAST + [[14.80, 40.40], [13.40, 40.40], [13.40, 41.24]], "coast": CAMPANIA_COAST,
    "river": [[14.50, 41.20], [14.40, 41.17], [14.30, 41.12], [14.21, 41.11], [14.10, 41.06], [13.99, 41.04], [13.94, 41.02]],
    "bbox": [13.62, 14.78, 40.52, 41.32], "box": [30, 420, 1050, 1250], "credit": "Mappa schematica", "sea_color": "#125072",
    "sea_label": {"text": "mar Tirreno", "top": 1150, "left": 70}, "river_label": {"text": "Volturno", "top": 560, "left": 120},
}
E["cinecitta_2"] = dict(
    opening={"img": "File:Chiesa Parrocchiale di San Giovanni Bosco (Rome) in 2022.01.jpg", "credit": "Foto CAPTAIN RAJU · CC BY-SA 4.0", "from": [0.5, 0.45], "to": [0.5, 0.40]},
    scenes=[
        {"type": "photo", "cue": ["Spartaco", 2], "img": "File:Spartacus by Denis Foyatier 1.jpg", "credit": f"Denis Foyatier, Spartaco, 1830 · {PD}",
         "zoom": [1.0, 1.08], "from": [0.5, 0.3], "to": [0.5, 0.38],
         "namecard": {"title": "Spartaco", "sub": "gladiatore trace · morto nel 71 a.C.", "cue": "guerriero"}},
        {"type": "photo", "cue": "Intorno", "img": "File:Retiarius vs secutor from Borghese mosaic.jpg", "credit": f"Mosaico dei gladiatori, Galleria Borghese · {PD}",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Capua · una scuola di gladiatori", "cue": "Capua."}},
        {"type": "print", "cue": "Nel", "img": "File:Lodovico Pogliaghi - Escape of Spartacus and his fellowmen, revolt of Capua 73 BC asi.jpg",
         "credit": f"Lodovico Pogliaghi, 1885 circa · {PD}", "maxw": 620, "maxh": 860, "zoom": [1.0, 1.06], "chip": {"text": "73 a.C. · la fuga da Capua", "cue": "fugge"}},
        dict(CAMPANIA_MAP, type="map", cue="Si", places=[
            {"name": "Capua", "sub": "la scuola di gladiatori", "lon": 14.255, "lat": 41.083, "side": "right"},
            {"name": "Napoli", "lon": 14.25, "lat": 40.85, "side": "left"},
            {"name": "Vesuvio", "sub": "il rifugio dei ribelli", "lon": 14.426, "lat": 40.821, "cue": "Vesuvio,", "side": "right", "big": True}]),
        {"type": "photo", "cue": "uniscono", "img": "File:Spartacus-Vincenzo Vela-MAHG 1896-0007-IMG 8634.JPG", "credit": "Vincenzo Vela, Spartaco · foto Rama, CC BY-SA 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.35], "to": [0.5, 0.42], "dark": 0.15},
        {"type": "date", "cue": "diventano", "big": "9", "small": ["volte almeno", "batte gli eserciti di Roma"]},
        {"type": "print", "cue": "Solo", "img": "File:Tod des Spartacus by Hermann Vogel.jpg", "credit": f"Hermann Vogel, 1882 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "71 a.C. · la morte di Spartaco", "cue": "muore"}},
        {"type": "photo", "cue": "prigionieri", "img": "File:Via appia.jpg", "credit": "La via Appia antica · foto Kleuske, CC BY-SA 3.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.6], "to": [0.5, 0.45], "dark": 0.2, "chip": {"text": "La via Appia, da Capua a Roma", "cue": "Appia,"}},
    ],
    closing={"cue": "Ora", "img": "File:Roma - Basilica di San Giovanni Bosco - 2023-10-01 01-43-14 001.JPG", "credit": "Foto Justinawind · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("arena", "gladiatori", -19, -0.2, dur=5.0, fade_in=0.4, fade_out=1.8), sfx("drumroll", "sconfiggono", -15, -0.1),
         sfx("battle", "battaglia,", -19, -0.3, dur=3.6, fade_out=1.5)],
    credits_short="CAPTAIN RAJU (CC BY-SA 4.0); Denis Foyatier; mosaico Borghese; Lodovico Pogliaghi (pubblico dominio); Rama (CC BY-SA 3.0); Hermann Vogel (pubblico dominio); "
                  "Kleuske (CC BY-SA 3.0); Justinawind (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- VIII · Garbatella · Antonio Pigafetta
E["garbatella_2"] = dict(
    opening={"img": "File:Garbatella 1.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Antonio", 2], "img": "File:Antonio Pigafetta - panoramio.jpg", "credit": "Il monumento a Pigafetta, Vicenza · foto Aleksandr Pakhomov, CC BY 3.0",
         "zoom": [1.0, 1.1], "from": [0.42, 0.45], "to": [0.42, 0.4],
         "namecard": {"title": "Antonio Pigafetta", "sub": "navigatore e scrittore · nato verso il 1492", "cue": "nasce"}},
        {"type": "print", "cue": "Nel", "img": "File:Ferdinand Magellanus, PA04551.jpg", "credit": f"Ritratto inciso di Magellano · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.85], "zoom": [1.0, 1.07], "namecard": {"title": "Ferdinando Magellano", "sub": "navigatore portoghese", "cue": "Ferdinando"}},
        {"type": "print", "cue": "annota", "img": "File:Antonio Pigafetta Magellanstraße.jpg", "credit": f"Lo stretto di Magellano, dal racconto di Pigafetta · {PD}",
         "maxw": 960, "zoom": [1.0, 1.07], "chip": {"text": "Dal suo racconto: lo stretto di Magellano", "cue": "giorno"}},
        {"type": "date", "cue": "Nelle", "big": "1521", "small": ["nelle Filippine", "muore Magellano"]},
        {"type": "photo", "cue": ["Nel", 2], "img": "File:Ortelius - Maris Pacifici 1589.jpg", "credit": f"Abraham Ortelius, Maris Pacifici, 1589 · {PD}",
         "zoom": [1.45, 1.7], "from": [0.62, 0.6], "to": [0.65, 0.64], "chip": {"text": "La Victoria, nella carta di Ortelius (1589)", "cue": "Victoria,"}},
        {"type": "photo", "cue": "giro", "img": "File:Ortelius - Maris Pacifici 1589.jpg", "credit": f"Abraham Ortelius, Maris Pacifici, 1589 · {PD}",
         "zoom": [1.0, 1.08], "from": [0.45, 0.5], "to": [0.55, 0.5], "dark": 0.55,
         "quote": {"lines": ["il primo", "giro del mondo"], "cue": "giro", "size": 120, "pitch": 128}},
        {"type": "date", "cue": "Alle", "big": "UN GIORNO", "small": ["perso dal calendario di bordo", "alle isole di Capo Verde"]},
        {"type": "photo", "cue": "anche", "img": "File:Antonio Pigafetta - panoramio.jpg", "credit": "Il monumento a Pigafetta, Vicenza · foto Aleksandr Pakhomov, CC BY 3.0",
         "zoom": [1.3, 1.4], "from": [0.42, 0.35], "to": [0.42, 0.32], "chip": {"text": "Il suo diario era esatto", "cue": "errori."}},
        {"type": "date", "cue": ["Il", 4], "big": "1797", "small": ["ritrovato il suo racconto", "creduto perduto"]},
    ],
    closing={"cue": "Ora", "img": "File:Garbatella piazza.jpg", "credit": "Foto Torvindus · CC BY-SA 3.0", "from": [0.5, 0.5]},
    sfx=[sfx("quill", "annota", -16, 0.0, dur=2.6, fade_out=0.6), sfx("ship", "nave,", -17, -0.3, dur=6.0, fade_in=0.5, fade_out=2.0)],
    credits_short="Croberto68 (CC BY-SA 3.0); Aleksandr Pakhomov (CC BY 3.0); ritratto inciso di Magellano; mappa dal racconto di Pigafetta; Abraham Ortelius, 1589 (pubblico dominio); "
                  "Torvindus (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- IX · Torrino · sant'Andrea Corsini
E["torrino_2"] = dict(
    opening={"img": "File:Quartiere Torrino, Roma Sud.jpg", "credit": "Foto Taliesin · CC BY-SA 3.0", "from": [0.45, 0.5], "to": [0.5, 0.5]},
    scenes=[
        {"type": "print", "cue": "Andrea", "img": "File:Guido Reni (1575-1642) - Sint Andreas Corsini (1639) - Bologna Pinacoteca Nazionale - 26-04-2010 11-08-32.jpg",
         "credit": f"Guido Reni, 1639 · {PD}", "crop": [0.0, 0.0, 1.0, 0.72], "zoom": [1.0, 1.07],
         "namecard": {"title": "Andrea Corsini", "sub": "santo · 1301–1374", "cue": "nasce"}},
        {"type": "photo", "cue": "Da", "img": "File:Cappella Corsini in Santa Maria del Carmine a Firenze.jpg", "credit": "Foto Neridibicci · CC BY-SA 4.0",
         "zoom": [1.0, 1.06], "from": [0.5, 0.25], "to": [0.5, 0.6], "chip": {"text": "Santa Maria del Carmine, Firenze", "cue": "carmelitano."}},
        {"type": "photo", "cue": "Studia", "img": "File:Avignon, Palais des Papes MET DP137988.jpg", "credit": "Édouard Baldus, 1859 circa · Metropolitan Museum, CC0",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Avignone · il Palazzo dei papi", "cue": "Avignone,"}},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Fiesole Cattedrale di San Romolo.jpg", "credit": f"La cattedrale di Fiesole, 1894 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "1349 · vescovo di Fiesole", "cue": "Fiesole:"}},
        {"type": "photo", "cue": "Secondo", "img": "File:S.m. del carmine, int., cappella corsini, g.b. foggini, apparizione di maria a s.andrea corsini.JPG",
         "credit": "G. B. Foggini, cappella Corsini · foto Sailko, CC BY 3.0", "zoom": [1.0, 1.1], "from": [0.5, 0.4], "to": [0.5, 0.5],
         "chip": {"text": "La Madonna appare ad Andrea", "cue": "Madonna."}},
        {"type": "date", "cue": "manda", "big": "BOLOGNA", "small": ["a mettere pace", "tra le fazioni in lotta"]},
        {"type": "photo", "cue": "Si", "img": "File:Luca giordano, sant'Andrea Corsini assunto in paradiso, 1682, 02.JPG", "credit": "Luca Giordano, 1682 · foto Sailko, CC BY 3.0",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.45], "chip": {"text": "6 gennaio 1374", "cue": "dell'Epifania"}},
        {"type": "print", "cue": ["Nel", 3], "img": "File:Portrait of Pope Clement XII Corsini (Vatican Museums, Vatican City).jpg", "credit": f"Da Agostino Masucci · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "namecard": {"title": "Clemente XII Corsini", "sub": "papa dal 1730 al 1740", "cue": "Clemente"}},
    ],
    closing={"cue": "Ora", "img": "File:Quartiere Torrino, Roma Sud.jpg", "credit": "Foto Taliesin · CC BY-SA 3.0", "from": [0.6, 0.5]},
    sfx=[sfx("bells_toll", "Natale", -17, -0.1)],
    credits_short="Taliesin (CC BY-SA 3.0); Guido Reni; Neridibicci (CC BY-SA 4.0); Édouard Baldus (CC0); cattedrale di Fiesole, 1894 (pubblico dominio); Sailko (CC BY 3.0); "
                  "da Agostino Masucci (pubblico dominio).",
)

# ---------------------------------------------------------------- X · Ostia · Giuliano della Rovere (Giulio II)
E["ostia_2"] = dict(
    opening={"img": "File:Pontile di Lido di Ostia, Lido di Ostia Pier, March 2020.jpeg", "credit": "Foto Base SUD · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Giuliano", 2], "img": "File:Melozzo da Forlì 001.jpg", "credit": f"Melozzo da Forlì, 1477 · {PD}",
         "zoom": [1.2, 1.35], "from": [0.6, 0.58], "to": [0.55, 0.55],
         "namecard": {"title": "Giuliano della Rovere", "sub": "il futuro Giulio II · 1443–1513", "cue": "nasce"}},
        {"type": "photo", "cue": ["Nel", 2], "img": "File:Castello di Giulio II Ostia Antica.jpg", "credit": "Foto NateBergin · CC BY 4.0",
         "zoom": [1.0, 1.1], "from": [0.4, 0.5], "to": [0.55, 0.5], "chip": {"text": "1483 · il castello di Ostia", "cue": "castello"}},
        {"type": "photo", "cue": "Anni", "img": "File:Ostia antica, castello di giulio II, stemma 05 della rovere.JPG", "credit": "Foto Sailko · CC BY 3.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.4], "to": [0.5, 0.48], "chip": {"text": "La quercia dei Della Rovere, sul castello", "cue": "rifugio."}},
        {"type": "print", "cue": ["Nel", 3], "img": "File:Raffaello Sanzio - Ritratto di Papa Giulio II (National Gallery, London).jpg", "credit": f"Raffaello, 1511 · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "namecard": {"title": "Giulio II", "sub": "papa dal 1503 al 1513", "cue": "Giulio"}},
        {"type": "photo", "cue": "Chiama", "img": "File:Sistine Chapel Ceiling by Michelangelo (48466104216).jpg", "credit": f"Foto Gary Todd · {PD}",
         "zoom": [1.05, 1.16], "from": [0.4, 0.5], "to": [0.6, 0.5], "chip": {"text": "La volta della Cappella Sistina, di Michelangelo", "cue": "Michelangelo"}},
        {"type": "date", "cue": "fonda", "big": "1506", "small": ["nascono i Musei Vaticani", "e la Guardia Svizzera"]},
        {"type": "photo", "cue": "invece,", "img": "File:Rocca di Ostia.jpg", "credit": "Foto Kaga tau · CC BY-SA 4.0",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5], "dark": 0.15},
        {"type": "date", "cue": ["nel", 4], "big": "1557", "small": ["la piena del Tevere", "porta il fiume lontano"]},
    ],
    closing={"cue": "Ora", "img": "File:Castello di Giulio II ad Ostia Antica ( Roma).jpg", "credit": "Foto Giuseppe Rampolla · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("sea", "costa", -20, -0.2, dur=5.0, fade_in=0.8, fade_out=2.0), sfx("gate_reverb", "rifugio.", -8, 0.0),
         sfx("flood", "piena", -16, -0.2, dur=5.0, fade_in=0.4, fade_out=2.0)],
    credits_short="Base SUD (CC BY-SA 4.0); Melozzo da Forlì; NateBergin (CC BY 4.0); Sailko (CC BY 3.0); Raffaello; Gary Todd (pubblico dominio); "
                  "Kaga tau, Giuseppe Rampolla (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- XI · Marconi · Bartolomeo Cristofori
E["marconi_2"] = dict(
    opening={"img": "File:Ponte Marconi 1180544.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Bartolomeo", 2], "img": "File:Bartolomeo cristofori, clavicembalo d'ebano, ante 1700.jpg",
         "credit": "Clavicembalo di Cristofori, prima del 1700 · foto Francesco Bini, CC BY-SA 4.0", "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5],
         "namecard": {"title": "Bartolomeo Cristofori", "sub": "costruttore di strumenti · 1655–1732", "cue": "nasce"}},
        {"type": "print", "cue": "Verso", "img": "File:Antonio franchi, ritratto del gran principe ferdinando, 1690-95 ca..JPG", "credit": "Antonio Franchi, 1690 circa · foto Sailko, CC BY-SA 3.0",
         "crop": [0.0, 0.0, 1.0, 0.82], "zoom": [1.0, 1.07], "namecard": {"title": "Ferdinando de' Medici", "sub": "gran principe di Toscana", "cue": "Ferdinando"}},
        {"type": "photo", "cue": "chiede", "img": "File:Bartolomeo cristofori, clavicembalo d'ebano, ante 1700.jpg",
         "credit": "Clavicembalo di Cristofori, prima del 1700 · foto Francesco Bini, CC BY-SA 4.0", "zoom": [1.3, 1.4], "from": [0.5, 0.55], "to": [0.45, 0.55], "dark": 0.55,
         "quote": {"lines": ["non pizzicare", "ma percuotere"], "cue": "pizzichi", "size": 112, "pitch": 124}},
        {"type": "photo", "cue": ["Cristofori", 3], "img": "File:Piano action model Kraków.jpg", "credit": "Un modello di meccanica a martelletti · foto Yurii Bulka, CC0",
         "zoom": [1.05, 1.16], "from": [0.45, 0.5], "to": [0.55, 0.48], "chip": {"text": "La meccanica a martelletti", "cue": "martelletti:"}},
        {"type": "photo", "cue": "fortepiano,", "img": "File:Grand Piano MET DP300906.jpg", "credit": "Fortepiano di Cristofori, 1720 · Metropolitan Museum, CC0",
         "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Il fortepiano del 1720, a New York", "cue": "l'antenato"}},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Bartolomeo Cristofori.jpg", "credit": f"L'unico ritratto di Cristofori, 1726 · {PD}",
         "maxw": 660, "maxh": 860, "zoom": [1.0, 1.06], "chip": {"text": "In mano, il disegno della meccanica", "cue": "disegno"}},
        {"type": "date", "cue": "Dei", "big": "3", "small": ["fortepiani di Cristofori", "arrivati fino a noi"]},
        {"type": "photo", "cue": ["uno,", 2], "img": "File:Piano forte Cristofori 1722.JPG", "credit": "Il fortepiano del 1722 · foto LPLT, CC BY-SA 3.0",
         "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Il fortepiano del 1722, a Roma", "cue": "1722,"}},
        {"type": "photo", "cue": "Museo", "img": "File:Museo degli strumenti musicali a Roma.jpg", "credit": "Foto Carlo Dani · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.5], "to": [0.5, 0.45], "chip": {"text": "Museo nazionale degli strumenti musicali", "cue": "strumenti"}},
    ],
    closing={"cue": "Ora", "img": "File:Ponte G. Marconi visto di tre quarti.jpg", "credit": "Foto Aquila12 · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("harpsichord", "clavicembali.", -17, 0.0, dur=3.5, fade_out=1.2), sfx("harpsichord", "percuota.", -15, 0.0, dur=3.8, fade_out=1.4)],
    credits_short="Lalupa (CC BY-SA 3.0); Francesco Bini (CC BY-SA 4.0); Sailko (CC BY-SA 3.0); Yurii Bulka, Metropolitan Museum (CC0); ritratto del 1726 (pubblico dominio); "
                  "LPLT (CC BY-SA 3.0); Carlo Dani, Aquila12 (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- XII · Monteverde · Edward Jenner
E["monteverde_2"] = dict(
    opening={"img": "File:Q12 - c ne Gianicolense a Ponte Bianco P1000404.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "print", "cue": "Edward", "img": "File:Edward Jenner (par Fontaine).jpg", "credit": f"Jean Mathias Fontaine · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.75], "zoom": [1.0, 1.07], "namecard": {"title": "Edward Jenner", "sub": "medico · 1749–1823", "cue": "medico"}},
        {"type": "print", "cue": "curioso", "img": "File:Edward Jenner. Pastel by John Raphael Smith. Wellcome L0026138.jpg",
         "credit": "John Raphael Smith · Wellcome Collection, CC BY 4.0", "zoom": [1.0, 1.07], "chip": {"text": "1789 · entra nella Royal Society", "cue": "Royal"}},
        {"type": "date", "cue": "vero", "big": "1 SU 6", "small": ["i malati di vaiolo", "che morivano in Europa"]},
        {"type": "photo", "cue": ["Jenner", 3], "img": "File:A physician inspects the growth of cowpox on a milking maid's hand. Wellcome V0011690.jpg",
         "credit": "Wellcome Collection · CC BY 4.0", "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5],
         "chip": {"text": "Il vaiolo bovino, sulla mano di chi munge", "cue": "bovino,"}},
        {"type": "photo", "cue": ["Nel", 2], "img": "File:The hand of Sarah Nelmes infected with the cowpox. Wellcome L0043483.jpg", "credit": "Wellcome Collection · CC BY 4.0",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "La mano di Sarah Nelmes, 1796", "cue": "mano"}},
        {"type": "photo", "cue": "James", "img": "File:Jenner phipps 01 (cropped).jpg", "credit": f"Ernest Board, 1910 circa · {PD}",
         "zoom": [1.05, 1.15], "from": [0.4, 0.5], "to": [0.55, 0.5], "chip": {"text": "James Phipps, 9 anni", "cue": "giardiniere."}},
        {"type": "print", "cue": "Nasce", "img": "File:Jenner cartoon from 1802.jpg", "credit": f"James Gillray, 1802 · {PD}", "zoom": [1.0, 1.07],
         "chip": {"text": "1802 · la satira di Gillray sui vaccinati", "cue": "crollano,"}},
        {"type": "print", "cue": "Napoleone", "img": "File:Vaccinations-Attest Schutzblattern 1828.jpg", "credit": f"Certificato di vaccinazione, 1828 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "Un certificato di vaccinazione del 1828", "cue": "obbligatoria"}},
    ],
    closing={"cue": "Ora", "img": "File:Q12 Gianicolense - Madonnella del Divino Amore (Pz Donna Olimpia) 1.JPG", "credit": f"Foto Croberto68 · {PD}", "from": [0.5, 0.5]},
    sfx=[sfx("cows", "munge", -18, -0.1, dur=4.0, fade_out=1.5)],
    credits_short="Lalupa (CC BY-SA 3.0); Jean Mathias Fontaine (pubblico dominio); Wellcome Collection (CC BY 4.0); Ernest Board; James Gillray; certificato del 1828; "
                  "Croberto68 (pubblico dominio).",
)

# ---------------------------------------------------------------- XIII · Aurelio · Maria Malibran
E["aurelio_2"] = dict(
    opening={"img": "File:Malibran Maria-Cantante-XIII Municipio-Rm-Lazio-Capasso.jpg", "credit": "Foto Livia Capasso · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.5, 0.48]},
    scenes=[
        {"type": "print", "cue": ["Maria", 2], "img": "File:Portrait de Maria Malibran (Scheffer).jpg", "credit": f"Ary Scheffer · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "namecard": {"title": "Maria Malibran", "sub": "cantante lirica · 1808–1836", "cue": "nasce"}},
        {"type": "print", "cue": "Ha", "img": "File:La Malibran en Desdémone - François Bouchot.JPG", "credit": f"François Bouchot, 1831 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "Più di tre ottave", "cue": "ottave,"}},
        {"type": "date", "cue": "In", "big": "NEW YORK", "small": ["sposa il banchiere", "Eugène Malibran"]},
        {"type": "photo", "cue": "Venezia", "img": "File:Teatro La Fenice (Venice) - Facade.jpg", "credit": "Foto Didier Descouens · CC BY-SA 4.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.5], "to": [0.5, 0.45], "chip": {"text": "Venezia · il Teatro La Fenice", "cue": "Fenice"}},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Maria Malibran - buste - Guillaume Geefs - btv1b525259700 (1 of 5).jpg", "credit": f"Guillaume Geefs, busto di Maria Malibran (BnF) · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "1836 · muore a 28 anni", "cue": "ventotto"}},
    ],
    closing={"cue": "Ora", "img": "File:Villa Carpegna - la villa P1000740.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5]},
    sfx=[sfx("applause", ["tenore", 2], -18, 0.1, dur=4.0, fade_out=1.5), sfx("horse", "cavallo,", -15, -0.3, dur=4.5, fade_out=1.2)],
    credits_short="Livia Capasso (CC BY-SA 4.0); Ary Scheffer; François Bouchot (pubblico dominio); Didier Descouens (CC BY-SA 4.0); Guillaume Geefs (pubblico dominio); Lalupa (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- XIV · Primavalle · Giuseppe Mezzofanti
E["primavalle_2"] = dict(
    opening={"img": "File:Quartiere XXVII Primavalle, Roma, Italy - panoramio - Laci30 (12).jpg", "credit": "Foto Laci30 · CC BY 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Giuseppe", 2], "img": "File:Bust of Cardinal Mezzofanti in the University Library of Bologna.jpg",
         "credit": f"Busto di Mezzofanti, Biblioteca universitaria di Bologna · {PD}", "maxw": 620, "maxh": 860, "crop": [0.0, 0.0, 1.0, 0.78], "zoom": [1.0, 1.06],
         "namecard": {"title": "Giuseppe Mezzofanti", "sub": "cardinale e poliglotta · 1774–1849", "cue": "nasce"}},
        {"type": "photo", "cue": "Fin", "img": "File:Archiginnasio di Bologna e cortile1.jpg", "credit": "L'Archiginnasio, Bologna · foto Ugeorge, CC BY-SA 4.0",
         "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Bologna", "cue": "scuola"}},
        {"type": "photo", "cue": "parlando", "img": "File:Complutensian Polyglot Bible, open face.jpg", "credit": f"La Bibbia poliglotta complutense, 1514–17 · {PD}",
         "zoom": [1.0, 1.08], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Svedese, tedesco, spagnolo…", "cue": "svedese,"}},
        {"type": "photo", "cue": "Diventa", "img": "File:Complutensian Polyglot Bible, open face.jpg", "credit": f"La Bibbia poliglotta complutense, 1514–17 · {PD}",
         "zoom": [1.45, 1.55], "from": [0.35, 0.4], "to": [0.42, 0.45], "chip": {"text": "Ebraico, greco e latino, fianco a fianco", "cue": "ebraico,"}},
        {"type": "date", "cue": ["Il", 2], "big": "4 MESI", "small": ["per imparare", "il cinese"]},
        {"type": "photo", "cue": "Lord", "img": "File:George Gordon Byron, 6th Baron Byron by Richard Westall (2).jpg", "credit": f"Richard Westall, 1813 · {PD}",
         "zoom": [1.1, 1.2], "from": [0.5, 0.32], "to": [0.5, 0.3], "dark": 0.45,
         "quote": {"lines": ["«un mostro", "delle lingue»"], "cue": "mostro", "size": 118, "pitch": 126}},
        {"type": "date", "cue": "perfezione", "big": "38 + 40", "small": ["lingue: 38 quasi perfette", "e 40 un po' meno"]},
        {"type": "photo", "cue": ["Nel", 2], "img": "File:Roma. Biblioteca Vaticana - Anderson. LCCN91783868.jpg",
         "credit": f"La Biblioteca Vaticana, foto Anderson, 1855 circa · {PD}", "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5],
         "chip": {"text": "1833 · custode della Biblioteca Vaticana; 1838 · cardinale", "cue": "Biblioteca"}},
    ],
    closing={"cue": "Ora", "img": "File:Roma, chiesa di Santa Maria della Salute - Esterno.jpg", "credit": "Foto Pufui PcPifpef · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("babel", "parlando", -17, -0.2, dur=5.0, fade_in=0.5, fade_out=1.8)],
    credits_short="Laci30 (CC BY 3.0); busto di Mezzofanti (pubblico dominio); Ugeorge (CC BY-SA 4.0); Bibbia poliglotta complutense; Richard Westall; "
                  "foto Anderson della Biblioteca Vaticana (pubblico dominio); Pufui PcPifpef (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- XV · Cassia · Gaio Flaminio (via Flaminia)
E["cassia_2"] = dict(
    opening={"img": "File:RomaViaFlaminiaArcoMalborghetto4.jpg", "credit": f"L'arco di Malborghetto sulla Flaminia · foto MM, {PD}", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Flaminia", 2], "img": "File:Via Flaminia, Italy (44136840285).jpg", "credit": "L'antica via Flaminia · foto Carole Raddato, CC BY-SA 2.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.55], "to": [0.5, 0.45], "dark": 0.1,
         "namecard": {"title": "Gaio Flaminio", "sub": "console romano · morto nel 217 a.C.", "cue": "Gaio"}},
        {"type": "photo", "cue": "Nel", "img": "File:Ponte Milvio HD.jpg", "credit": "Ponte Milvio · foto Livioandronico2013, CC BY-SA 4.0",
         "zoom": [1.05, 1.15], "from": [0.4, 0.5], "to": [0.55, 0.5], "chip": {"text": "220 a.C. · da Roma a Rimini", "cue": "Rimini."}},
        {"type": "date", "cue": "costruisce", "big": "CIRCO", "small": ["Flaminio,", "il primo circo stabile di Roma"]},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Hannibal Barca bust from Capua photo.jpg", "credit": f"Busto detto di Annibale, da Capua · foto Fratelli Alinari, {PD}",
         "zoom": [1.0, 1.07], "namecard": {"title": "Annibale", "sub": "generale cartaginese", "cue": "Annibale"}},
        {"type": "date", "cue": ["Per", 2], "big": "217 a.C.", "small": ["il console parte di nascosto", "verso il suo esercito"]},
        {"type": "photo", "cue": ["Ma", 2], "img": "File:Lago Trasimeno visto da Tuoro sul Trasimeno.jpg", "credit": "Il lago Trasimeno da Tuoro · foto PROPOLI87, CC BY-SA 4.0",
         "zoom": [1.0, 1.1], "from": [0.4, 0.5], "to": [0.55, 0.5], "dark": 0.3, "chip": {"text": "Il lago Trasimeno", "cue": "nebbia,"}},
        {"type": "print", "cue": "cadono", "img": "File:Battaglia del lago Trasimeno (Galleria delle carte geografiche).jpg",
         "credit": f"La battaglia del Trasimeno, Galleria delle carte geografiche, 1580 circa · {PD}", "maxw": 960, "zoom": [1.0, 1.07]},
    ],
    closing={"cue": "Ora", "img": "File:Ponte Milvio Roma DSC00400.JPG", "credit": "Foto Gianni o O · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("battle", "imboscata,", -17, -0.3, dur=5.0, fade_out=2.0)],
    credits_short="MM (pubblico dominio); Carole Raddato (CC BY-SA 2.0); Livioandronico2013 (CC BY-SA 4.0); Fratelli Alinari; Galleria delle carte geografiche (pubblico dominio); "
                  "PROPOLI87, Gianni o O (CC BY-SA 4.0).",
)


def make(EP):
    out = {}
    for slug, (first, kind, name, music) in BASE.items():
        e1 = EP[first]
        out[slug] = {"account": e1["account"], "color": e1["color"], "mun": e1["mun"], "music": music, "music_auto": AUTO,
                     "street": {"kind": kind, "name": name}, "hook": "Ci passi ogni giorno.", "narration": T2[slug],
                     "scenes": [], "sfx": [], "credits_short": ""}
        out[slug].update(E.get(slug, {}))
    return out
```

## ep2/episodes2_loader.py

```python
"""Carica le seconde puntate senza confondere il modulo con v2/episodes.py (stesso nome di file)."""
import importlib.util


def load(EP):
    spec = importlib.util.spec_from_file_location("episodes_ep2", "/home/claude/davicino/ep2/episodes.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.make(EP)
```

## ep2/picks.py

```python
"""Immagini scelte per le seconde puntate: indici nei risultati delle ricerche (data/commons/e2_<slug>.json)
e immagini già nel magazzino comune (QuartieriNews/da-vicino-materiali, cartella immagini), riusate invece di riscaricarle."""
PICKS = {
    "prati": [0, 2, 4, 9, 11, 36, 65],
    "trieste": [3, 19, 28, 47, 58, 86],
    "montesacro": [14, 15, 17, 24, 25, 28, 29],
    "pietralata": [2, 3, 4, 14, 18, 19, 35, 46],
    "centocelle": [3, 7, 20, 22, 34],
    "torreangela": [0, 4, 9, 22],
    "cinecitta": [13, 29, 33, 43, 62],
    "garbatella": [0, 1, 22, 30],
    "torrino": [0, 6, 25, 33, 58, 63, 84],
    "ostia": [7, 12, 13, 24, 44, 73, 90],
    "marconi": [0, 8, 11, 28, 31, 39],
    "monteverde": [9, 20, 27, 32, 36, 41, 56],
    "aurelio": [3, 15, 18, 39, 43],
    "primavalle": [1, 0, 14, 17, 40, 53, 58],
    "cassia": [6, 22, 51, 65, 82],
    "extra": [0, 1, 10],
}
EXTRA_TITLES = ["File:Bartolomeo Cristofori.jpg"]
BIG = ["File:Ortelius - Maris Pacifici 1589.jpg"]
# file del magazzino comune (cartella immagini) usati per aperture e chiusure e per qualche scena
REUSE = [
    "dipinto-qui-prati-sacro-cuore-del-suffragio.jpg", "vip-il-nuovo-quartiere-dei-prati-visto-01.jpg",
    "dipinto-qui-trieste-salario-arco-coppede.jpg", "dipinto-qui-trieste-salario-santa-costanza.jpg",
    "vip-citta-giardino-monte-sacro-01.jpg", "dipinto-qui-montesacro-santi-angeli-custodi.jpg",
    "vip-pietralata-01.jpg", "dipinto-qui-pietralata-san-michele-arcangelo.jpg",
    "scritto-qui-centocelle-piazza-dei-mirti-crepuscolo.jpg", "scritto-qui-centocelle-parco-al-tramonto.jpg",
    "vip-la-via-appia-antica-01.jpg",
    "scritto-qui-garbatella-palazzo-rosso.jpg", "vip-garbatella-01.jpg",
    "vip-il-pontile-di-ostia-01.jpg",
    "vip-ponte-marconi-01.jpg", "vip-ponte-marconi-02.jpg",
    "scritto-qui-monteverde-ponte-bianco-circonvallazione-gianicolense.jpg", "scritto-qui-monteverde-madonnella-divino-amore-donna-olimpia.jpg",
    "vip-villa-carpegna-01.jpg",
    "vip-primavalle-una-strada-del-quartiere-01.jpg", "vip-santa-maria-della-salute-primavalle-01.jpg",
    "vip-ponte-milvio-01.jpg", "vip-ponte-milvio-02.jpg",
]
```

## ep2/reuse.py

```python
"""Riuso delle immagini del magazzino comune (QuartieriNews/da-vicino-materiali, cartella immagini):
le copia nell'archivio delle foto (data/img) con i crediti del loro catalogo, invece di riscaricarle da Commons.
  python3 ep2/reuse.py            (elenco in ep2/picks.py, REUSE)"""
import csv, glob, hashlib, json, os, shutil, sys, urllib.parse
from PIL import Image
sys.path.insert(0, "/home/claude/davicino/ep2")
from picks import REUSE
REPO = "/home/claude/da-vicino-materiali/immagini"
D = "/home/claude/davicino/data/img"
DB = f"{D}/credits.json"
rows = {}
for f in glob.glob(f"{REPO}/catalogo-*.csv"):
    for r in csv.DictReader(open(f)):
        rows[r["file"]] = dict(r, catalogo=os.path.basename(f))
db = json.load(open(DB))
for name in REUSE:
    r = rows[name]
    url = r["fonte"]
    title = urllib.parse.unquote(url.rsplit("/wiki/", 1)[1]).replace("_", " ")
    if title in db and os.path.exists(db[title]["path"]):
        print("già in archivio:", title); continue
    path = f"{D}/{hashlib.md5(title.encode()).hexdigest()[:10]}.jpg"
    shutil.copy(f"{REPO}/{name}", path)
    w, h = Image.open(path).size
    db[title] = {"title": title, "path": path, "w": w, "h": h, "license": r["licenza"], "artist": r["autore"], "date": "",
                 "desc": r["soggetto"], "page": url, "magazzino": f"immagini/{name} ({r['catalogo']})"}
    print(f"riuso {name} -> {title} | {r['autore'][:30]} | {r['licenza']} | {w}x{h}")
json.dump(db, open(DB, "w"), ensure_ascii=False, indent=1)
```

## ep2/package_ep2.py

```python
#!/usr/bin/env python3
"""Materiali delle seconde puntate di «Chi era?» nel magazzino comune (repository QuartieriNews/da-vicino-materiali).

  python3 ep2/package_ep2.py [cartella del repository]

Aggiunge a effetti/, voci/ e immagini/ i file nuovi della seconda puntata, con le righe del catalogo-chi-era.csv di ogni cartella.
Le musiche sono riusate (già nel magazzino). Le immagini prese dal magazzino non si ricaricano.
Si ferma se un nome esiste già con un contenuto diverso. Non copia reel finiti, file temporanei o chiavi.
"""
import csv, glob, hashlib, importlib.util, json, os, re, shutil, subprocess, sys, unicodedata

ROOT = "/home/claude/davicino"
DEST = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/da-vicino-materiali"
DATE = "2026-11-10"
EL_SFX = "ElevenLabs Sound Effects (eleven_text_to_sound_v2)"
spec = importlib.util.spec_from_file_location("ep2e", f"{ROOT}/ep2/episodes.py")
EPI = importlib.util.module_from_spec(spec); spec.loader.exec_module(EPI)
sys.path.insert(0, f"{ROOT}/scripts")
import build_materials as bm      # registro delle puntate (prima e seconda)


def slug(s, n=60):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:n].rstrip("-")


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout
    return f"{float(out):.1f}"


def put(src, folder, name, convert=None):
    os.makedirs(f"{DEST}/{folder}", exist_ok=True)
    dst, tmp = f"{DEST}/{folder}/{name}", f"{DEST}/{folder}/{name}.tmp"
    if convert:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, *convert, "-f", "mp3", tmp], check=True)
    else:
        shutil.copyfile(src, tmp)
    if os.path.exists(dst) and md5(dst) != md5(tmp):
        os.remove(tmp)
        raise SystemExit(f"STOP: {folder}/{name} esiste già con un contenuto diverso")
    os.replace(tmp, dst)
    assert os.path.getsize(dst) < 50 * 1024 * 1024
    return dst


def add_rows(folder, header, rows):
    path = f"{DEST}/{folder}/catalogo-chi-era.csv"
    old = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            old[r["file"]] = r
    for r in rows:
        old[r["file"]] = r
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        for k in sorted(old):
            w.writerow({h: old[k].get(h, "") for h in header})
    return len(rows)


report = {"effetti": [], "voci": [], "immagini": [], "fuori": [], "già nel magazzino": []}

# ------------------------------------------------------------------ effetti (4 varianti per suono, tutte nel magazzino)
SFX = [  # (file scaricati in data/sfx/dl2, variante usata, nome, descrizione, puntata)
    ("caravan", 1, "chi-era-carovana-nel-deserto", "Carovana di cammelli che attraversa il deserto, con campanelli", "Prati 2"),
    ("inn", 4, "chi-era-locanda-di-notte", "Una vecchia locanda di notte", "Trieste-Salario 2"),
    ("pasture", 4, "chi-era-pascolo-d-arcadia", "Pascolo tranquillo in campagna, atmosfera pastorale", "Montesacro 2"),
    ("choir", 3, "chi-era-coro-lontano-in-cappella", "Coro maschile lontano in una cappella", "Pietralata 2"),
    ("ruinwind", 1, "chi-era-vento-tra-le-rovine", "Vento che soffia tra le rovine", "Centocelle 2"),
    ("mosaic", 1, "chi-era-tessere-di-mosaico", "Piccole tessere di vetro di un mosaico che tintinnano", "Torre Angela 2"),
    ("arena", 4, "chi-era-arena-di-gladiatori", "Arena romana antica: folla di un combattimento di gladiatori", "Cinecittà 2"),
    ("ship", 1, "chi-era-nave-a-vela-nel-mare-grosso", "Vecchia nave a vela di legno nel mare grosso", "Garbatella 2"),
    ("flood", 4, "chi-era-piena-del-fiume", "Un fiume in piena che scorre impetuoso", "Ostia 2"),
    ("harpsichord", 3, "chi-era-clavicembalo-e-pianoforte", "Una nota di clavicembalo, poi un pianoforte", "Pietralata 2 e Marconi 2"),
    ("cows", 4, "chi-era-mucche-nella-stalla", "Mucche che muggiscono in una stalla di campagna", "Monteverde 2"),
    ("horse", 1, "chi-era-cavallo-al-galoppo", "Un cavallo al galoppo", "Aurelio 2"),
    ("babel", 2, "chi-era-babele-di-lingue", "Mormorio di molte persone che parlano lingue diverse", "Primavalle 2"),
    ("battle", 1, "chi-era-battaglia-nella-nebbia", "Battaglia antica nella nebbia: armi, grida, tumulto", "Cinecittà 2 e Cassia 2"),
]
sfx_rows = []
for src, used, base, desc, ep in SFX:
    for i in range(1, 5):
        name = f"{base}-{i:02d}.mp3"
        p = put(f"{ROOT}/data/sfx/dl2/{src}_{i}.mp3", "effetti", name)
        note = f" (variante {i} di 4" + (f"; usata in Chi era? {ep})" if i == used else ")")
        sfx_rows.append({"file": name, "descrizione": desc + note, "durata_secondi": dur(p), "strumento": EL_SFX, "data": DATE})
report["effetti"] = [r["file"] for r in sfx_rows]

# ------------------------------------------------------------------ voci (Gemini TTS)
PERSON = {"prati_2": "pietro-della-valle", "trieste_2": "winckelmann", "montesacro_2": "jacopo-sannazaro", "pietralata_2": "mozart",
          "centocelle_2": "domenico-panaroli", "torreangela_2": "jacopo-torriti", "cinecitta_2": "spartaco", "garbatella_2": "antonio-pigafetta",
          "torrino_2": "andrea-corsini", "ostia_2": "giuliano-della-rovere", "marconi_2": "bartolomeo-cristofori", "monteverde_2": "edward-jenner",
          "aurelio_2": "maria-malibran", "primavalle_2": "giuseppe-mezzofanti", "cassia_2": "gaio-flaminio"}
voc_rows = []
for s, who in PERSON.items():
    wav = f"{ROOT}/work/{s}/voice.wav"
    if not os.path.exists(wav):
        report["fuori"].append(f"voce {s}: non ancora generata")
        continue
    e = bm.EP[s]
    meta = json.load(open(f"{ROOT}/work/{s}/voice_meta.json"))
    name = f"chi-era-{s[:-2]}-{who}.mp3"
    put(wav, "voci", name, convert=["-ac", "1", "-b:a", "128k"])
    voc_rows.append({"file": name, "rubrica": "Chi era?", "puntata": f"{e['account']} · {e['street']['kind']} {e['street']['name']} (puntata 2)",
                     "voce": meta.get("voice", "Umbriel"), "modello": meta.get("model", "gemini-3.1-flash-tts-preview"), "data": DATE})
report["voci"] = [r["file"] for r in voc_rows]

# ------------------------------------------------------------------ immagini usate nelle seconde puntate
db = json.load(open(f"{ROOT}/data/img/credits.json"))
tracked = subprocess.run(["git", "-C", DEST, "ls-files", "immagini"], capture_output=True, text=True, check=True).stdout.split()
repo_md5 = {md5(f"{DEST}/{f}"): os.path.basename(f) for f in tracked if not f.endswith(".csv")}   # solo i file già nel magazzino (inviati)
EXCLUDE = {  # autore non indicato: il campo di Commons riporta il titolo, il soggetto o «non identificato»
    "File:Pietro della Valle Reißbeschreibung.jpg", "File:Ferdinand Magellanus, PA04551.jpg", "File:Bartolomeo Cristofori.jpg",
    "File:Italy in the nineteenth century and the making of Austria-Hungary and Germany (1898) (14759664596).jpg"}
ANON = ("unknown author", "unknown authorunknown author", "anonymous", "anonymousunknown author", "unknown", "anonimo", "incisore sconosciuto", "")
AUTHOR = {  # autore leggibile quando il campo di Commons contiene altro (titolo, caricatore, istituzione o artista dell'oggetto)
    "File:Copper engraving of Persepolis.jpg": "Philips Angel (disegno del 1652), incisione pubblicata nel 1724",
    "File:Laocoon Pio-Clementino Inv1059-1064-1067.jpg": "Marie-Lan Nguyen (foto); scultura di Agesandro, Atanodoro e Polidoro",
    "File:Giovanni Domenico Porta – Ritratto di papa Clemente XIV (c. 1770).jpg": "Giovanni Domenico Porta",
    "File:Chiesa di Sant'Ivo alla Sapienza, before 1976 - Archivio Accademia delle Scienze Torino, Millon 49 18 228.jpg": "Henry A. Millon (foto), Archivio dell'Accademia delle Scienze di Torino",
    "File:Colosseopiranesi.jpg": "Giovanni Battista Piranesi",
    "File:Basilica di Santa Maria Maggiore abside a Roma.jpg": "Wolfgang Moroder",
    "File:Grand Piano MET DP300906.jpg": "Metropolitan Museum of Art (foto); strumento di Bartolomeo Cristofori",
    "File:Edward Jenner. Pastel by John Raphael Smith. Wellcome L0026138.jpg": "John Raphael Smith (Wellcome Collection)",
    "File:Complutensian Polyglot Bible, open face.jpg": "Arnao Guillén de Brocar (stampatore), Antonio de Nebrija e altri curatori",
    "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (01 of 12).jpg": "Gregorio Allegri (musica), copia manoscritta del Settecento, Bibliothèque nationale de France",
    "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (02 of 12).jpg": "Gregorio Allegri (musica), copia manoscritta del Settecento, Bibliothèque nationale de France",
    "File:Avignon, Palais des Papes MET DP137988.jpg": "Édouard Baldus",
    "File:Roma. Biblioteca Vaticana - Anderson. LCCN91783868.jpg": "Studio Anderson, Roma (foto, 1855 circa), Library of Congress",
}


def resolve(title):
    if title in db:
        return title, db[title]
    stem = title.rsplit(".", 1)[0][:60]
    hits = [k for k in db if k.startswith(stem)]
    return (hits[0], db[hits[0]]) if len(hits) == 1 else (title, None)


used = {}
for s, e in EPI.E.items():
    for x in [e["opening"], e["closing"]] + e["scenes"]:
        if x.get("img"):
            title, rec = resolve(x["img"])
            u = used.setdefault(title, {"rec": rec, "q": set(), "chip": None})
            u["q"].add(s)
            u["chip"] = u["chip"] or (x.get("chip") or {}).get("text") or (x.get("namecard") or {}).get("title")
img_rows = []
for title, u in sorted(used.items()):
    rec = u["rec"]
    if rec is None or not os.path.exists(rec["path"]):
        report["fuori"].append(f"{title}: non nell'archivio locale"); continue
    h = md5(rec["path"])
    if rec.get("magazzino") or h in repo_md5:
        report["già nel magazzino"].append(f"{title} -> {rec.get('magazzino') or repo_md5[h]}"); continue
    lic = rec.get("license", "").strip()
    art = AUTHOR.get(title) or rec.get("artist", "").strip()
    if not lic or art.lower() in ANON or title in EXCLUDE:
        report["fuori"].append(f"{title}: autore «{art or '—'}», licenza «{lic or '—'}»"); continue
    first = sorted(u["q"])[0][:-2]
    subj = re.sub(r"\.(jpe?g|png|tiff?|gif)$", "", title[5:], flags=re.I)
    base = f"chi-era-{first}-{slug(subj, 70)}"
    m_page = re.search(r"\((\d+) of \d+\)", subj)          # pagine dello stesso manoscritto: il numero di pagina distingue i nomi
    if m_page:
        base = f"chi-era-{first}-{slug(subj, 60)}-pagina-{int(m_page.group(1)):02d}"
    name = base + os.path.splitext(rec['path'])[1].lower()
    put(rec["path"], "immagini", name)
    img_rows.append({"file": name, "quartiere": ", ".join(sorted(bm.EP[q]["account"] for q in u["q"])),
                     "soggetto": subj + (f" — {u['chip']}" if u.get("chip") else "") + " (Chi era?, puntata 2)",
                     "fonte": rec.get("page") or "https://commons.wikimedia.org/wiki/" + title.replace(" ", "_"), "autore": art, "licenza": lic})
report["immagini"] = [r["file"] for r in img_rows]

add_rows("effetti", ["file", "descrizione", "durata_secondi", "strumento", "data"], sfx_rows)
add_rows("voci", ["file", "rubrica", "puntata", "voce", "modello", "data"], voc_rows)
add_rows("immagini", ["file", "quartiere", "soggetto", "fonte", "autore", "licenza"], img_rows)
json.dump(report, open(f"{ROOT}/out/magazzino_ep2_report.json", "w"), ensure_ascii=False, indent=1)
for k, v in report.items():
    print(f"{k}: {len(v)}")
for x in report["fuori"]:
    print("  fuori:", x)
```

## scripts/make_gallery.py

```python
#!/usr/bin/env python3
"""Pagina di revisione dei reel: gallery/index.html (video in gallery/reels, copertine in gallery/poster).
  python3 make_gallery.py       prime puntate (versione 2)
  python3 make_gallery.py 2     seconde puntate: gallery2/index.html, dati in out/gallery2.json
"""
import html, json, os, subprocess, sys

ROOT = "/home/claude/davicino"
EP2 = sys.argv[1:] == ["2"]
G = f"{ROOT}/gallery2" if EP2 else f"{ROOT}/gallery"
items = json.load(open(f"{ROOT}/out/gallery2.json" if EP2 else f"{ROOT}/out/gallery.json"))
DMIN, DMAX = round(min(i["dur"] for i in items)), round(max(i["dur"] for i in items))
os.makedirs(f"{G}/poster", exist_ok=True)
for it in items:
    src = f"{ROOT}/out/web/{it['slug']}.mp4"
    poster = f"{G}/poster/{it['slug']}.jpg"
    if os.path.exists(src) and not os.path.exists(poster):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.0", "-i", src, "-frames:v", "1", "-vf", "scale=540:-2", "-q:v", "4", poster], check=True)

NOTES = {
    "primavalle": "Ascoltate l'incisione del 1906 (dopo «è il 1906»): ho scelto l'attacco di «O sommo Carlo», che nell'opera canta il baritono da solo, ma non posso sentirla.",
    "monteverde": "La foto d'apertura è il Casino del Bel Respiro di Villa Pamphili: su Commons non ci sono foto libere di via di Donna Olimpia.",
    "garbatella": "Apertura e chiusura mostrano le case della Garbatella: su Commons non c'è una foto libera di piazza Benedetto Brin.",
    "pietralata": "In apertura c'è la chiesa di San Michele Arcangelo a Pietralata: di via Galla Placidia non ci sono foto libere.",
    "montesacro": "In apertura il Ponte Nomentano: di piazza Menenio Agrippa non ci sono foto libere.",
    "torrino": "In apertura una veduta del Torrino: del viale non ci sono foto libere.",
    "cassia": "In apertura la Tomba di Nerone, sulla Cassia.",
}
NOTES2 = {
    "prati_2": "In apertura un luogo del quartiere, la chiesa del Sacro Cuore del Suffragio, non la via.",
    "trieste_2": "In apertura l'arco del quartiere Coppedè, non la piazza.",
    "montesacro_2": "In apertura la Città Giardino, non la via.",
    "pietralata_2": "In apertura una strada di Pietralata, non via Mozart.",
    "centocelle_2": "In apertura piazza dei Mirti, non la via.",
    "torreangela_2": "In apertura la stazione Torre Angela della metro C, non la via.",
    "cinecitta_2": "In apertura la basilica di San Giovanni Bosco, vicina al viale.",
    "garbatella_2": "In apertura un lotto della Garbatella, non la via.",
    "torrino_2": "In apertura e in chiusura la stessa veduta del Torrino, non la via.",
    "ostia_2": "In apertura il pontile di Ostia, non la piazza.",
    "marconi_2": "In apertura il ponte Marconi, non la via.",
    "monteverde_2": "In apertura la circonvallazione Gianicolense a Ponte Bianco, non la via.",
    "aurelio_2": "In apertura la targa di via Maria Malibran, fotografata da Livia Capasso.",
    "primavalle_2": "In apertura una strada di Primavalle, non la via.",
    "cassia_2": "In apertura l'arco di Malborghetto, sulla Flaminia.",
}
if EP2:
    NOTES = NOTES2

def card(it):
    cap = html.escape(it["caption"])
    note = NOTES.get(it["slug"])
    kind = html.escape(it["kind"].upper())
    name = html.escape(it["street"].upper())
    m, s = divmod(round(it["dur"]), 60)
    return f'''
  <article class="reel" id="{it['slug']}" style="--acc:{it['color']}">
    <header class="reel-head">
      <span class="mun">Municipio {it['mun']}</span>
      <h2 class="acct">{html.escape(it['account'])}</h2>
      <span class="dur">{m}:{s:02d}</span>
    </header>
    <div class="frame"><video src="reels/{it['slug']}.mp4" poster="poster/{it['slug']}.jpg" controls playsinline preload="none"></video></div>
    <p class="street">{html.escape(it['kind'] + ' ' + it['street'])}</p>
    <p class="who"><strong>{html.escape(it['person'])}</strong> · {html.escape(it['role'])}</p>
    {f'<p class="note">{html.escape(note)}</p>' if note else ''}
    <details class="cap">
      <summary>Didascalia del post</summary>
      <pre id="cap-{it['slug']}">{cap}</pre>
      <button type="button" class="copy" data-target="cap-{it['slug']}">Copia didascalia</button>
    </details>
  </article>'''

if EP2:
    TITLE, H1 = "Chi era? · seconde puntate", f"Chi era? · seconde puntate, {len(items)} reel"
    INTRO = (f"Un secondo personaggio per ogni quartiere, con la stessa grafica e la stessa voce delle prime puntate. Musiche d'epoca riusate dalla libreria, "
             f"14 effetti sonori nuovi, immagini da Wikimedia Commons. Durano tra {DMIN} e {DMAX} secondi.")
    CHECKS = ["Le voci: le ho controllate con il riconoscimento vocale, non all'ascolto. In Prati vanno sentiti i nomi orientali (Sitti Maani, Persepoli) e «il cuneiforme».",
              "Musica ed effetti: il volume è misurato (−14 LUFS, voce sempre sopra la musica), ma l'equilibrio va confermato in cuffia.",
              "Le foto d'apertura mostrano un luogo del quartiere e non la via (è scritto sotto ogni reel).",
              "Mancano ancora Monteverde (Edward Jenner), Aurelio (Maria Malibran) e Cassia (Gaio Flaminio): le voci si generano l'11 novembre, dopo le 9."]
    FOOT = ("Fatti da Wikipedia in italiano e Wikidata; immagini da Wikimedia Commons e dal magazzino comune, con licenze libere. Voce Gemini (Umbriel), musica ed effetti "
            "sonori ElevenLabs. I video qui sono la versione leggera; i file per Instagram sono quelli inviati in chat.")
else:
    TITLE, H1 = "Chi era? · versione 2", "Chi era? · i 15 reel, versione 2"
    INTRO = (f"Un reel per ogni quartiere, con la voce del martedì. Nella versione 2 ogni storia è più ricca: più immagini d'epoca, una musica per epoca, "
             f"effetti sonori e qualche animazione (neve, fuoco, lumini, pulviscolo). Durano tra {DMIN} e {DMAX} secondi.")
    CHECKS = ["Le voci: le ho controllate con il riconoscimento vocale, non all'ascolto. In Primavalle va sentita l'incisione del 1906.",
              "Musica ed effetti: il volume è misurato (−14 LUFS, voce sempre sopra la musica), ma l'equilibrio va confermato in cuffia.",
              "Le foto d'apertura: dove su Commons non c'era una foto libera della via, c'è un luogo del quartiere (è scritto sotto il reel).",
              "I numerali romani: la voce dice «Gregorio Settimo», i sottotitoli scrivono «Gregorio VII»."]
    FOOT = ("Fatti da Wikipedia in italiano e Wikidata; immagini e registrazione da Wikimedia Commons, con licenze libere. Voce Gemini (Umbriel), musica ed effetti sonori "
            "ElevenLabs (alcuni effetti sintetizzati). I video qui sono la versione leggera; i file per Instagram sono quelli inviati in chat.")
CHECKS_HTML = "".join(f"\n      <li>{html.escape(c)}</li>" for c in CHECKS)

page = f'''<title>{TITLE}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Crimson+Text:wght@600&family=Inter:wght@400;500;600;700&display=swap">
<style>
/* Layout: testata breve, poi una griglia di reel verticali; ogni scheda ha la targa di marmo della via, come nei video */
:root {{
  --bg: #E7EAEE; --surface: #FBFBFC; --ink: #1D2530; --muted: #5B6170; --line: #CDD2D9;
  --marble: #EFEBE4; --carve: #3A3737; --gold: #C08A12;
  --f-display: "Bebas Neue", "Oswald", Impact, sans-serif;
  --f-plaque: "Crimson Text", Georgia, "Times New Roman", serif;
  --f-body: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #11151C; --surface: #1A2029; --ink: #ECE8E1; --muted: #A2A8B3; --line: #2C3440; --gold: #F2C14E; color-scheme: dark; }} }}
:root[data-theme="dark"] {{ --bg: #11151C; --surface: #1A2029; --ink: #ECE8E1; --muted: #A2A8B3; --line: #2C3440; --gold: #F2C14E; color-scheme: dark; }}
body {{ background: var(--bg); color: var(--ink); font-family: var(--f-body); font-size: 15px; line-height: 1.5; }}
.wrap {{ max-width: 1240px; margin: 0 auto; padding-block: 28px 56px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); display: grid; gap: 28px; }}
.top {{ display: grid; gap: 10px; max-width: 68ch; }}
.eyebrow {{ font-size: 12px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); display: flex; align-items: center; gap: 8px; }}
.eyebrow::before {{ content: ""; width: 12px; height: 12px; border-radius: 3px; background: #F2C14E; }}
h1 {{ font-family: var(--f-display); font-weight: 400; font-size: clamp(44px, 7vw, 72px); line-height: .95; margin: 0; letter-spacing: .01em; text-wrap: balance; }}
.top p {{ margin: 0; color: var(--muted); }}
.checks {{ background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 16px 18px; display: grid; gap: 8px; max-width: 80ch; }}
.checks h2 {{ font-size: 13px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; margin: 0; }}
.checks ul {{ margin: 0; padding-left: 18px; display: grid; gap: 4px; }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 330px), 1fr)); gap: 22px; }}
.reel {{ background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 14px; display: grid; gap: 12px; align-content: start; min-width: 0; }}
.reel-head {{ display: grid; grid-template-columns: 1fr auto; align-items: end; row-gap: 2px; }}
.mun {{ grid-column: 1 / -1; font-size: 11px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); display: flex; gap: 7px; align-items: center; }}
.mun::before {{ content: ""; width: 10px; height: 10px; border-radius: 3px; background: var(--acc); }}
.acct {{ font-family: var(--f-display); font-weight: 400; font-size: 34px; line-height: 1; margin: 0; }}
.dur {{ font-variant-numeric: tabular-nums; font-size: 13px; color: var(--muted); }}
.frame {{ aspect-ratio: 9 / 16; max-width: 100%; background: var(--acc); border-radius: 10px; overflow: hidden; }}
.frame video {{ width: 100%; height: 100%; display: block; object-fit: cover; background: #000; }}
.plaque {{ background: var(--marble); color: var(--carve); border-radius: 8px; padding: 10px 12px; display: grid; justify-items: center; gap: 1px; font-family: var(--f-plaque); font-weight: 600; text-align: center; box-shadow: inset 0 0 0 5px var(--marble), inset 0 0 0 7px #292421; text-shadow: 0 1px 0 rgba(255,255,255,.55); }}
.plaque .spqr {{ font-size: 11px; letter-spacing: .5em; padding-left: .5em; }}
.plaque .kind {{ font-size: 12px; letter-spacing: .16em; }}
.plaque .name {{ font-size: 21px; letter-spacing: .05em; line-height: 1.15; text-wrap: balance; }}
.plaque .munl {{ font-size: 10px; letter-spacing: .15em; }}
.street {{ margin: 0; font-family: var(--f-plaque); font-weight: 600; font-size: 22px; line-height: 1.15; letter-spacing: .02em; }}
.who {{ margin: -6px 0 0; }}
.note {{ margin: 0; font-size: 13.5px; color: var(--muted); border-left: 3px solid var(--acc); padding-left: 10px; }}
.cap summary {{ cursor: pointer; font-weight: 600; font-size: 14px; }}
.cap summary:focus-visible, .copy:focus-visible {{ outline: 2px solid var(--gold); outline-offset: 2px; border-radius: 4px; }}
.cap pre {{ white-space: pre-wrap; word-wrap: break-word; font-family: var(--f-body); font-size: 13.5px; line-height: 1.5; margin: 10px 0; color: var(--ink); }}
.copy {{ font: 600 13px var(--f-body); color: var(--ink); background: transparent; border: 1px solid var(--line); border-radius: 999px; padding: 7px 14px; cursor: pointer; }}
.copy:hover {{ border-color: var(--muted); }}
footer {{ color: var(--muted); font-size: 13px; max-width: 80ch; }}
@media (prefers-reduced-motion: reduce) {{ * {{ scroll-behavior: auto; }} }}
</style>
<div class="wrap">
  <section class="top">
    <span class="eyebrow">Ogni martedì · Chi era?</span>
    <h1>{html.escape(H1)}</h1>
    <p>{html.escape(INTRO)}</p>
  </section>
  <section class="checks" aria-label="Da controllare">
    <h2>Da controllare prima di pubblicare</h2>
    <ul>{CHECKS_HTML}
    </ul>
  </section>
  <section class="grid">{''.join(card(it) for it in items)}
  </section>
  <footer>{html.escape(FOOT)}</footer>
</div>
<script>
document.querySelectorAll(".copy").forEach(function (b) {{
  b.addEventListener("click", function () {{
    var pre = document.getElementById(b.dataset.target);
    var text = pre.textContent;
    function done(msg) {{ var t = b.textContent; b.textContent = msg; setTimeout(function () {{ b.textContent = t; }}, 1600); }}
    function select() {{ var r = document.createRange(); r.selectNodeContents(pre); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r); done("Testo selezionato"); }}
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).then(function () {{ done("Copiata"); }}, select);
    }} else {{ select(); }}
  }});
}});
document.querySelectorAll("video").forEach(function (v) {{
  v.addEventListener("play", function () {{ document.querySelectorAll("video").forEach(function (o) {{ if (o !== v) o.pause(); }}); }});
}});
</script>
'''
open(f"{G}/index.html", "w").write(page)
print("ok", len(page))
```

## scripts/gallery2_data.py

```python
"""Dati della pagina delle seconde puntate: out/gallery2.json (solo le puntate già montate, con il video leggero in out/web)."""
import sys, json, os
sys.path.insert(0, "/home/claude/davicino/scripts")
import reel
from build_materials import EP
caps = json.load(open("/home/claude/davicino/out/didascalie.json"))
PERSON = {"prati_2": ("Pietro Della Valle", "viaggiatore, 1586–1652"), "trieste_2": ("Johann Joachim Winckelmann", "archeologo, 1717–1768"),
 "montesacro_2": ("Jacopo Sannazaro", "poeta, 1457–1530"), "pietralata_2": ("Wolfgang Amadeus Mozart", "compositore, 1756–1791"),
 "centocelle_2": ("Domenico Panaroli", "medico e botanico, 1587–1657"), "torreangela_2": ("Jacopo Torriti", "pittore e mosaicista, XIII secolo"),
 "cinecitta_2": ("Spartaco", "gladiatore, morto nel 71 a.C."), "garbatella_2": ("Antonio Pigafetta", "navigatore e scrittore, 1492 circa – 1531 o dopo"),
 "torrino_2": ("Andrea Corsini", "santo, 1301–1374"), "ostia_2": ("Giuliano della Rovere", "papa Giulio II, 1443–1513"),
 "marconi_2": ("Bartolomeo Cristofori", "inventore del pianoforte, 1655–1732"), "monteverde_2": ("Edward Jenner", "medico, 1749–1823"),
 "aurelio_2": ("Maria Malibran", "cantante lirica, 1808–1836"), "primavalle_2": ("Giuseppe Mezzofanti", "cardinale e poliglotta, 1774–1849"),
 "cassia_2": ("Gaio Flaminio", "console romano, morto nel 217 a.C.")}
out = []
for slug, (who, role) in PERSON.items():
    if not os.path.exists(f"/home/claude/davicino/out/web/{slug}.mp4"):
        continue
    e = EP[slug]
    r = reel.Reel(f"/home/claude/davicino/material/{slug}.json")
    out.append({"slug": slug, "account": e["account"], "mun": e["mun"], "color": e["color"], "kind": e["street"]["kind"], "street": e["street"]["name"],
                "person": who, "role": role, "dur": round(r.dur, 1), "caption": caps[slug]["caption"]})
json.dump(out, open("/home/claude/davicino/out/gallery2.json", "w"), ensure_ascii=False, indent=1)
print("gallery2.json", len(out))
```

## scripts/web720.sh

```bash
#!/bin/bash
# Copie leggere 720 × 1280 dei reel per la pagina unica (circa 5 MB al minuto): gallery_all/reels/<slug>.mp4 e la copertina in gallery_all/poster/
cd /home/claude/davicino
for s in "$@"; do
  [ -f out/$s.mp4 ] || { echo "MANCA out/$s.mp4"; continue; }
  ffmpeg -v error -y -i out/$s.mp4 -vf "scale=720:1280:flags=lanczos" -c:v libx264 -preset medium -crf 28 -maxrate 650k -bufsize 1300k \
    -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 96k -ac 2 gallery_all/reels/$s.mp4
  ffmpeg -v error -y -ss 2.0 -i gallery_all/reels/$s.mp4 -frames:v 1 -vf "scale=540:-2" -q:v 4 gallery_all/poster/$s.jpg
  echo "$s $(du -k gallery_all/reels/$s.mp4 | cut -f1) KB"
done
echo FINE_720
```

## scripts/make_gallery_all.py

```python
#!/usr/bin/env python3
"""Pagina unica di «Chi era?»: un tab per quartiere con tutte le puntate (gallery_all/index.html).

  python3 make_gallery_all.py

Video: copie leggere 720 × 1280 (scripts/web720.sh) caricate nel deposito dell'artefatto; i loro indirizzi stanno in
out/assets_720.json (slug -> url). Dati delle puntate: out/gallery.json (prime puntate, versione 2) e out/gallery2.json (seconde).
Le puntate senza video compaiono come «in arrivo».
"""
import html, json, os, sys

ROOT = "/home/claude/davicino"
G = f"{ROOT}/gallery_all"
ep1 = json.load(open(f"{ROOT}/out/gallery.json"))
ep2 = json.load(open(f"{ROOT}/out/gallery2.json"))
assets = json.load(open(f"{ROOT}/out/assets_720.json")) if os.path.exists(f"{ROOT}/out/assets_720.json") else {}
if "--local" in sys.argv:  # anteprima in locale: i video dalla cartella gallery_all/reels
    assets = {f[:-4]: f"reels/{f}" for f in os.listdir(f"{G}/reels") if f.endswith(".mp4")}
sys.path.insert(0, f"{ROOT}/scripts")
from build_materials import EP

ORDER = ["prati", "trieste", "montesacro", "pietralata", "centocelle", "torreangela", "cinecitta", "garbatella", "torrino", "ostia",
         "marconi", "monteverde", "aurelio", "primavalle", "cassia"]
PENDING2 = {"monteverde_2": ("Edward Jenner", "medico, 1749–1823"), "aurelio_2": ("Maria Malibran", "cantante lirica, 1808–1836"),
            "cassia_2": ("Gaio Flaminio", "console romano, morto nel 217 a.C.")}
NOTES = {
    "primavalle": "Ascoltate l'incisione del 1906 (dopo «è il 1906»): ho scelto l'attacco di «O sommo Carlo», che nell'opera canta il baritono da solo, ma non posso sentirla.",
    "monteverde": "La foto d'apertura è il Casino del Bel Respiro di Villa Pamphili: su Commons non ci sono foto libere di via di Donna Olimpia.",
    "garbatella": "Apertura e chiusura mostrano le case della Garbatella: su Commons non c'è una foto libera di piazza Benedetto Brin.",
    "pietralata": "In apertura c'è la chiesa di San Michele Arcangelo a Pietralata: di via Galla Placidia non ci sono foto libere.",
    "montesacro": "In apertura il Ponte Nomentano: di piazza Menenio Agrippa non ci sono foto libere.",
    "torrino": "In apertura una veduta del Torrino: del viale non ci sono foto libere.",
    "cassia": "In apertura la Tomba di Nerone, sulla Cassia.",
    "prati_2": "In apertura un luogo del quartiere, la chiesa del Sacro Cuore del Suffragio, non la via. Da sentire: Sitti Maani, Persepoli e «il cuneiforme».",
    "trieste_2": "In apertura l'arco del quartiere Coppedè, non la piazza.",
    "montesacro_2": "In apertura la Città Giardino, non la via.",
    "pietralata_2": "In apertura una strada di Pietralata, non via Mozart.",
    "centocelle_2": "In apertura piazza dei Mirti, non la via.",
    "torreangela_2": "In apertura la stazione Torre Angela della metro C, non la via.",
    "cinecitta_2": "In apertura la basilica di San Giovanni Bosco, vicina al viale.",
    "garbatella_2": "In apertura un lotto della Garbatella, non la via.",
    "torrino_2": "In apertura e in chiusura la stessa veduta del Torrino, non la via.",
    "ostia_2": "In apertura il pontile di Ostia, non la piazza.",
    "marconi_2": "In apertura il ponte Marconi, non la via.",
    "primavalle_2": "In apertura una strada di Primavalle, non la via.",
}
NOTES3 = {}   # note delle puntate nel formato 3: che cosa è nuovo o corretto (v3/notes3.json)
if os.path.exists(f"{ROOT}/v3/notes3.json"):
    NOTES3 = json.load(open(f"{ROOT}/v3/notes3.json"))
CHECKS = [
    "Le voci sono controllate con il riconoscimento vocale, non all'ascolto: vanno sentite in cuffia, insieme all'equilibrio tra voce, musica ed effetti (il volume è misurato a −14 LUFS).",
    "Dove su Commons non c'era una foto libera della via, l'apertura mostra un luogo del quartiere: è scritto sotto il reel.",
    "Primavalle 1: l'incisione del 1906 va sentita a orecchio. Aurelio 1: la voce dice «Gregorio Settimo», i sottotitoli scrivono «Gregorio VII».",
    "Terze e quarte puntate: tutte e 30 montate. Le ultime nove (Marconi 3 e 4, Monteverde 3 e 4, Aurelio 4, Primavalle 3 e 4, Cassia 3 e 4) hanno la voce del 13 novembre, dopo la ricarica del credito Gemini.",
]

by1 = {i["slug"]: i for i in ep1}
by2 = {i["slug"]: i for i in ep2}
import subprocess  # noqa: E402
import captions  # noqa: E402

PEOPLE = {i["slug"]: (i["person"], i["role"]) for i in ep1 + ep2}
PEOPLE.update(PENDING2)
P34 = f"{ROOT}/v34/people.json"            # terze e quarte puntate: persona e ruolo
if os.path.exists(P34):
    PEOPLE.update({k: tuple(v) for k, v in json.load(open(P34)).items()})
V3DONE = set(json.load(open(f"{ROOT}/out/v3_done.json"))) if os.path.exists(f"{ROOT}/out/v3_done.json") else set()
REVIEWED = {"prati", "prati_2", "montesacro_2", "pietralata", "pietralata_2", "centocelle_2", "torreangela", "torreangela_2", "cinecitta_2",
            "garbatella", "garbatella_2", "torrino", "torrino_2", "ostia_2", "marconi", "marconi_2", "primavalle_2"}


def dur_of(slug):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{ROOT}/out/{slug}.mp4"],
                         capture_output=True, text=True).stdout
    return float(out) if out.strip() else 0.0


def item(slug):
    who, role = PEOPLE.get(slug, ("", ""))
    if slug not in EP:      # puntata scelta ma non ancora montata (per esempio voce in attesa)
        base = EP[slug.rsplit("_", 1)[0]]
        return {"slug": slug, "account": base["account"], "kind": "", "street": "", "person": who, "role": role, "pending": True}
    e = EP[slug]
    if slug in V3DONE:
        return {"slug": slug, "account": e["account"], "kind": e["street"]["kind"], "street": e["street"]["name"], "person": who, "role": role,
                "dur": dur_of(slug), "caption": captions.caption(slug)}
    base = by1.get(slug) or by2.get(slug)
    if base:
        return base
    return {"slug": slug, "account": e["account"] if slug in EP else "", "kind": e["street"]["kind"] if slug in EP else "",
            "street": e["street"]["name"] if slug in EP else "", "person": who, "role": role, "pending": True}


NEW13 = {"marconi_3", "marconi_4", "monteverde_3", "monteverde_4", "aurelio_4", "primavalle_3", "primavalle_4", "cassia_3", "cassia_4"}


def episodes(q):
    out = []
    for p in (1, 2, 3, 4):
        slug = q if p == 1 else f"{q}_{p}"
        if slug not in EP and slug not in PEOPLE:
            out.append((f"Puntata {p}", {"slug": slug, "account": EP[q]["account"], "kind": "", "street": "", "person": "", "role": "", "pending": True}, ""))
            continue
        it = item(slug)
        if slug in V3DONE:
            tag = "corretta il 12 novembre" if slug in REVIEWED else ("formato nuovo" if p <= 2 else ("nuova, 13 novembre" if slug in NEW13 else "nuova, 12 novembre"))
        else:
            tag = "versione 2" if p == 1 else ""
        out.append((f"Puntata {p}", it, tag))
    return out


def fmt_dur(d):
    m, s = divmod(round(d), 60)
    return f"{m}:{s:02d}"


def card(label, it, tag):
    slug = it["slug"]
    head = f'''<div class="ep-head"><span class="ep">{html.escape(label)}</span>{f'<span class="tag">{html.escape(tag)}</span>' if tag else ''}'''
    if it.get("pending") or slug not in assets:
        return f'''
      <article class="reel pending">
        {head}<span class="dur">in arrivo</span></div>
        <div class="frame waiting"><p><strong>In arrivo</strong><br>{"In preparazione." if it.get("pending") else "Il video si sta caricando."}</p></div>
        <p class="street">{html.escape(it['kind'] + ' ' + it['street'])}</p>
        <p class="who">{f"<strong>{html.escape(it['person'])}</strong> · {html.escape(it['role'])}" if it['person'] else "Via e persona in scelta"}</p>
      </article>'''
    note = NOTES3.get(slug) if slug in V3DONE else NOTES.get(slug)
    return f'''
      <article class="reel" id="r-{slug}">
        {head}<span class="dur">{fmt_dur(it['dur'])}</span></div>
        <div class="frame"><video src="{html.escape(assets[slug])}" poster="poster/{slug}.jpg" controls playsinline preload="none"></video></div>
        <p class="street">{html.escape(it['kind'] + ' ' + it['street'])}</p>
        <p class="who"><strong>{html.escape(it['person'])}</strong> · {html.escape(it['role'])}</p>
        {f'<p class="note">{html.escape(note)}</p>' if note else ''}
        <details class="cap">
          <summary>Didascalia del post</summary>
          <pre id="cap-{slug}">{html.escape(it['caption'])}</pre>
          <button type="button" class="copy" data-target="cap-{slug}">Copia didascalia</button>
        </details>
      </article>'''


tabs, panels = [], []
n_ready = n_wait = 0
for i, q in enumerate(ORDER):
    e = EP[q]
    eps = episodes(q)
    ready = sum(1 for _, it, _ in eps if not it.get("pending") and it["slug"] in assets)
    n_ready += ready
    n_wait += len(eps) - ready
    tabs.append(f'''<button type="button" role="tab" class="tab" id="tab-{q}" aria-controls="p-{q}" aria-selected="false" data-q="{q}" style="--acc:{e['color']}">'''
                f'''<span class="dot"></span><span class="tname">{html.escape(e['account'])}</span><span class="tcount">{ready}</span></button>''')
    panels.append(f'''
    <section class="panel" role="tabpanel" id="p-{q}" aria-labelledby="tab-{q}" style="--acc:{e['color']}" hidden>
      <header class="panel-head">
        <span class="mun">Municipio {e['mun']}</span>
        <h2 class="acct">{html.escape(e['account'])} <span>da vicino</span></h2>
      </header>
      <div class="eps">{''.join(card(label, it, tag) for label, it, tag in eps)}
      </div>
    </section>''')

page = f'''<title>Chi era? · i reel</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Crimson+Text:wght@600&family=Inter:wght@400;500;600;700&display=swap">
<style>
/* Layout: testata breve, barra dei 15 quartieri (un tab per account, nel suo colore), poi le puntate del quartiere scelto affiancate */
:root {{
  --bg: #E7EAEE; --surface: #FBFBFC; --ink: #1D2530; --muted: #5B6170; --line: #CDD2D9; --gold: #C08A12; --tabbg: #F3F4F6;
  --f-display: "Bebas Neue", "Oswald", Impact, sans-serif;
  --f-plaque: "Crimson Text", Georgia, "Times New Roman", serif;
  --f-body: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #11151C; --surface: #1A2029; --ink: #ECE8E1; --muted: #A2A8B3; --line: #2C3440; --gold: #F2C14E; --tabbg: #161B23; color-scheme: dark; }} }}
:root[data-theme="dark"] {{ --bg: #11151C; --surface: #1A2029; --ink: #ECE8E1; --muted: #A2A8B3; --line: #2C3440; --gold: #F2C14E; --tabbg: #161B23; color-scheme: dark; }}
body {{ background: var(--bg); color: var(--ink); font-family: var(--f-body); font-size: 15px; line-height: 1.5; }}
.wrap {{ max-width: 1120px; margin: 0 auto; padding-block: 28px 56px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); display: grid; gap: 22px; min-width: 0; }}
.top {{ display: grid; gap: 10px; max-width: 70ch; }}
.eyebrow {{ font-size: 12px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); display: flex; align-items: center; gap: 8px; }}
.eyebrow::before {{ content: ""; width: 12px; height: 12px; border-radius: 3px; background: #F2C14E; }}
h1 {{ font-family: var(--f-display); font-weight: 400; font-size: clamp(48px, 8vw, 80px); line-height: .92; margin: 0; letter-spacing: .01em; }}
.top p {{ margin: 0; color: var(--muted); }}
.top .count {{ font-variant-numeric: tabular-nums; color: var(--ink); font-weight: 600; }}
.checks {{ background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; max-width: 86ch; }}
.checks summary {{ cursor: pointer; font-size: 13px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }}
.checks ul {{ margin: 10px 0 2px; padding-left: 18px; display: grid; gap: 4px; }}
.tabs-scroll {{ overflow-x: auto; scrollbar-width: thin; margin-inline: -4px; padding: 4px; }}
.tabs {{ display: flex; gap: 6px; width: max-content; }}
@media (min-width: 760px) {{ .tabs-scroll {{ overflow: visible; }} .tabs {{ flex-wrap: wrap; width: auto; }} }}
.tab {{ display: flex; align-items: center; gap: 8px; font: 600 14px var(--f-body); color: var(--ink); background: var(--tabbg); border: 1px solid var(--line);
  border-radius: 999px; padding: 7px 12px 7px 10px; cursor: pointer; white-space: nowrap; }}
.tab .dot {{ width: 10px; height: 10px; border-radius: 3px; background: var(--acc); flex: none; }}
.tab .tcount {{ font-variant-numeric: tabular-nums; font-size: 12px; color: var(--muted); background: var(--surface); border-radius: 999px; padding: 0 7px; border: 1px solid var(--line); }}
.tab:hover {{ border-color: var(--muted); }}
.tab[aria-selected="true"] {{ background: var(--acc); border-color: var(--acc); color: #FBF6EC; }}
.tab[aria-selected="true"] .tcount {{ background: rgba(255,255,255,.18); border-color: transparent; color: #FBF6EC; }}
.tab:focus-visible, .cap summary:focus-visible, .copy:focus-visible, .checks summary:focus-visible {{ outline: 2px solid var(--gold); outline-offset: 2px; }}
.panel {{ display: grid; gap: 16px; }}
.panel[hidden] {{ display: none; }}
.panel-head {{ display: grid; gap: 2px; border-left: 6px solid var(--acc); padding-left: 12px; }}
.mun {{ font-size: 11px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); }}
.acct {{ font-family: var(--f-display); font-weight: 400; font-size: clamp(36px, 6vw, 52px); line-height: 1; margin: 0; }}
.acct span {{ font-family: var(--f-plaque); font-style: italic; font-size: .5em; letter-spacing: .02em; color: var(--muted); }}
.eps {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 320px), 1fr)); gap: 20px; }}
.reel {{ background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 14px; display: grid; gap: 10px; align-content: start; min-width: 0; }}
.ep-head {{ display: flex; align-items: baseline; gap: 8px; }}
.ep {{ font-family: var(--f-display); font-size: 26px; line-height: 1; letter-spacing: .02em; }}
.tag {{ font-size: 11px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); border: 1px solid var(--line); border-radius: 999px; padding: 1px 8px; }}
.dur {{ margin-left: auto; font-variant-numeric: tabular-nums; font-size: 13px; color: var(--muted); }}
.frame {{ aspect-ratio: 9 / 16; max-width: 100%; background: var(--acc); border-radius: 10px; overflow: hidden; }}
.frame video {{ width: 100%; height: 100%; display: block; object-fit: cover; background: #000; }}
.frame.waiting {{ display: grid; place-items: center; text-align: center; color: #FBF6EC; padding: 24px; background: linear-gradient(160deg, var(--acc), #0A0E16); }}
.frame.waiting p {{ margin: 0; max-width: 24ch; }}
.frame.waiting strong {{ font-family: var(--f-display); font-weight: 400; font-size: 40px; letter-spacing: .03em; }}
.street {{ margin: 0; font-family: var(--f-plaque); font-weight: 600; font-size: 22px; line-height: 1.15; letter-spacing: .02em; }}
.who {{ margin: -4px 0 0; }}
.note {{ margin: 0; font-size: 13.5px; color: var(--muted); border-left: 3px solid var(--acc); padding-left: 10px; }}
.cap summary {{ cursor: pointer; font-weight: 600; font-size: 14px; }}
.cap pre {{ white-space: pre-wrap; word-wrap: break-word; font-family: var(--f-body); font-size: 13.5px; line-height: 1.5; margin: 10px 0; color: var(--ink); }}
.copy {{ font: 600 13px var(--f-body); color: var(--ink); background: transparent; border: 1px solid var(--line); border-radius: 999px; padding: 7px 14px; cursor: pointer; }}
.copy:hover {{ border-color: var(--muted); }}
footer {{ color: var(--muted); font-size: 13px; max-width: 86ch; }}
@media (prefers-reduced-motion: reduce) {{ * {{ scroll-behavior: auto; }} }}
</style>
<div class="wrap">
  <section class="top">
    <span class="eyebrow">Ogni martedì · Chi era?</span>
    <h1>Chi era?</h1>
    <p>Tutti i reel della rubrica, quartiere per quartiere, fino a quattro puntate. Le etichette dicono quali sono nuove o corrette con le linee guida del 12 novembre.</p>
    <p class="count">{n_ready} reel pronti{f", {n_wait} in arrivo" if n_wait else ""}.</p>
  </section>
  <details class="checks">
    <summary>Da controllare prima di pubblicare</summary>
    <ul>{''.join(f'<li>{html.escape(c)}</li>' for c in CHECKS)}</ul>
  </details>
  <div class="tabs-scroll"><nav class="tabs" role="tablist" aria-label="Quartieri">{''.join(tabs)}</nav></div>
  {''.join(panels)}
  <footer>Video in versione leggera 720 × 1280: i file per Instagram sono quelli inviati in chat. Fatti da Wikipedia in italiano e Wikidata; immagini da Wikimedia Commons
  e dal magazzino comune, con licenze libere. Voce Gemini (Umbriel), musica ed effetti sonori ElevenLabs.</footer>
</div>
<script>
(function () {{
  var order = {json.dumps(ORDER)};
  function show(q, focus) {{
    if (order.indexOf(q) < 0) q = order[0];
    document.querySelectorAll("video").forEach(function (v) {{ v.pause(); }});
    order.forEach(function (k) {{
      var on = k === q;
      document.getElementById("p-" + k).hidden = !on;
      var t = document.getElementById("tab-" + k);
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
      if (on) t.scrollIntoView({{ block: "nearest", inline: "nearest" }});
    }});
  }}
  document.querySelectorAll(".tab").forEach(function (t) {{
    t.addEventListener("click", function () {{ if (location.hash !== "#" + t.dataset.q) location.hash = t.dataset.q; else show(t.dataset.q); }});
    t.addEventListener("keydown", function (ev) {{
      var i = order.indexOf(t.dataset.q);
      if (ev.key === "ArrowRight" || ev.key === "ArrowLeft") {{
        ev.preventDefault();
        var n = order[(i + (ev.key === "ArrowRight" ? 1 : order.length - 1)) % order.length];
        location.hash = n; show(n, true);
      }}
    }});
  }});
  window.addEventListener("hashchange", function () {{ show(location.hash.slice(1)); }});
  show(location.hash.slice(1));
  document.querySelectorAll(".copy").forEach(function (b) {{
    b.addEventListener("click", function () {{
      var pre = document.getElementById(b.dataset.target), text = pre.textContent;
      function done(msg) {{ var t = b.textContent; b.textContent = msg; setTimeout(function () {{ b.textContent = t; }}, 1600); }}
      function select() {{ var r = document.createRange(); r.selectNodeContents(pre); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r); done("Testo selezionato"); }}
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () {{ done("Copiata"); }}, select);
      else select();
    }});
  }});
  document.querySelectorAll("video").forEach(function (v) {{
    v.addEventListener("play", function () {{ document.querySelectorAll("video").forEach(function (o) {{ if (o !== v) o.pause(); }}); }});
  }});
}})();
</script>
'''
os.makedirs(G, exist_ok=True)
open(f"{G}/index.html", "w").write(page)
print("ok", len(page), "pronti", n_ready, "in arrivo", n_wait)
```

## v3/texts3.py

```python
# Chi era?, formato 3 (linee guida del 12 novembre 2026): aggancio in apertura con il nome della zona, targa, un solo episodio,
# legame locale e domanda sul luogo in chiusura. Fatti controllati sulle voci di Wikipedia in italiano salvate in data/wiki
# (la fonte di ogni fatto nuovo è annotata in FONTI).
T3 = {}
HOOK = {}      # testo dell'aggancio a schermo (righe)
ASK = {}       # domanda finale a schermo (righe); a voce è l'ultima frase del testo
FONTI = {}

T3["prati"] = ("A Prati c'è la strada di un uomo tradito dai suoi braccialetti d'oro. È via Cola di Rienzo. Ma chi era? "
    "Nicola di Lorenzo nasce a Roma nel 1313, figlio di un oste e di una lavandaia. Diventa notaio, e passa le giornate tra le rovine a leggere le iscrizioni antiche: sogna la grandezza di Roma. "
    "Nel 1347 sale in Campidoglio e governa la città come tribuno. Cacciato, fugge travestito da frate. Quando torna, nel 1354, il popolo gli si rivolta contro. "
    "Prova a scappare vestito da poveraccio, ma lo riconoscono dai braccialetti dorati, e lo uccidono. "
    "Nel 1911 il suo nome va alla strada principale del nuovo rione Prati: oggi una delle grandi vie dei negozi di Roma. E tu, che ricordo hai di via Cola di Rienzo?")
HOOK["prati"] = ["Tradito dai suoi", "braccialetti d'oro"]
ASK["prati"] = ["Che ricordo hai di", "via Cola di Rienzo?"]
FONTI["prati"] = "1911 e «strada principale», «una delle principali vie commerciali di Roma»: voce Prati (rione di Roma) (data/wiki/prati_rione.json)."

T3["prati_2"] = ("A Prati c'è la via di un uomo che per cinque anni viaggiò con il corpo della moglie. È via Pietro della Valle. Ma chi era? "
    "Un nobile romano, nato nel 1586. Nel 1614, dopo una delusione d'amore, parte per l'Oriente: Costantinopoli, il Cairo, Gerusalemme. "
    "A Baghdad sposa una donna cristiana, Sitti Maani, e con lei arriva in Persia. A Persepoli copia cinque segni di una scrittura misteriosa: è il primo europeo a descrivere il cuneiforme. "
    "Poi Maani muore. Lui la fa mummificare, e la porta con sé per cinque anni, fino a Roma, dove la seppellisce all'Aracoeli. "
    "Dall'Oriente porta in Europa anche i primi gatti d'Angora. E tu, ne hai mai visto uno, in via Pietro della Valle?")
HOOK["prati_2"] = ["Per cinque anni viaggiò", "con il corpo della moglie"]
ASK["prati_2"] = ["Hai mai visto un gatto d'Angora", "in via Pietro della Valle?"]
FONTI["prati_2"] = "Moglie mummificata e portata con sé per cinque anni fino a Roma, gatti d'Angora: voce Pietro Della Valle (data/wiki/dellavalle.json)."

T3["montesacro_2"] = ("A Montesacro c'è la via di un poeta sulla cui tomba Apollo è diventato Davide. È via Jacopo Sannazzaro. Ma chi era? "
    "Jacopo Sannazaro nasce a Napoli nel 1457. Alla corte aragonese scrive l'«Arcadia»: pastori felici, boschi, amori e malinconia. "
    "Quando il suo re è costretto a fuggire in Francia, lui lo segue in esilio. E proprio mentre è lontano, nel 1504, a Napoli stampano l'Arcadia a sua insaputa: "
    "diventa uno dei libri più letti d'Europa. Tornato a casa, fa costruire a Mergellina la chiesa dove riposa ancora oggi. "
    "Sulla sua tomba ci sono le statue di Apollo e Minerva. Nel Settecento, per renderle meno pagane, sotto ci incidono due nomi della Bibbia: Davide e Giuditta. "
    "E tu, in quale angolo di Montesacro ti metteresti a leggere?")
HOOK["montesacro_2"] = ["Sulla sua tomba", "Apollo è diventato Davide"]
ASK["montesacro_2"] = ["In quale angolo di Montesacro", "ti metteresti a leggere?"]
FONTI["montesacro_2"] = "Nomi di David e Giuditta incisi nel XVIII secolo sotto Apollo e Minerva: voce Jacopo Sannazaro (data/wiki/sannazaro.json)."

T3["pietralata"] = ("A Casal Bruciato c'è la via di una principessa rapita dai Goti, che diventò la loro regina. È via Galla Placidia. Ma chi era? "
    "Figlia dell'imperatore Teodosio, nasce a Costantinopoli alla fine del quarto secolo. Nel 410 i Visigoti di Alarico saccheggiano Roma e la portano via come ostaggio. "
    "Poi il re Ataulfo la sposa: si veste alla romana, e come dono di nozze le restituisce parte del bottino di Roma. "
    "Rimasta vedova, i Goti la riconsegnano ai Romani in cambio di grano. Sposa il generale Costanzo, futuro imperatore, e diventa Augusta. "
    "E quando il figlio sale al trono da bambino, è lei a governare l'Impero d'Occidente. E tu, secondo te, la sua via è all'altezza di un'imperatrice?")
HOOK["pietralata"] = ["Rapita dai Goti,", "ne diventò la regina"]
ASK["pietralata"] = ["La sua via è all'altezza", "di un'imperatrice?"]
FONTI["pietralata"] = "Nozze con Ataulfo vestito alla romana, bottino restituito, riconsegna in cambio di grano: voce Galla Placidia (data/wiki/galla.json). Via a Casal Bruciato: nota della revisione e mappa OpenStreetMap."

T3["pietralata_2"] = ("Al Tiburtino Terzo c'è la via di un ragazzo che a quattordici anni copiò a memoria la musica segreta del papa. È via Mozart. Ma chi era? "
    "Wolfgang Amadeus Mozart nasce a Salisburgo nel 1756. A cinque anni compone, e prima dei sei suona già per le corti di Monaco e di Vienna. "
    "Nell'aprile del 1770 arriva a Roma con il padre. Nella Cappella Sistina ascolta il Miserere di Gregorio Allegri, un brano così sacro che il papa ne vieta le copie: "
    "chi lo esegue altrove rischia la scomunica. Mozart torna a casa e lo trascrive tutto a memoria, dopo averlo sentito appena due volte. "
    "Qualche mese dopo, il papa lo nomina cavaliere dello Speron d'oro. E tu, che musica ascolti passeggiando per via Mozart?")
HOOK["pietralata_2"] = ["A 14 anni copiò a memoria", "la musica segreta del papa"]
ASK["pietralata_2"] = ["Che musica ascolti", "passeggiando per via Mozart?"]
FONTI["pietralata_2"] = "Trascritto «a memoria dopo solo due ascolti», scomunica, Speron d'oro da Clemente XIV: voce Wolfgang Amadeus Mozart (data/wiki/mozart.json) e Miserere (data/wiki/miserere.json). Via al Tiburtino III: nota della revisione."

T3["centocelle_2"] = ("A Centocelle c'è la via dell'uomo che contò le piante del Colosseo. È via Domenico Panaroli. Ma chi era? "
    "Un medico e botanico romano, nato nel 1587. Papa Innocenzo Decimo gli affida l'insegnamento di botanica e anatomia alla Sapienza. "
    "Ma oggi lo ricordiamo per un lavoro che lui stesso considerava minore. Nel 1643 il Colosseo è un posto ben diverso da oggi: "
    "sotto le arcate ci sono case e botteghe, e dentro è un covo di ladri, pieno di vegetazione. "
    "Panaroli lo esplora e fa l'elenco delle piante che ci crescono: è il primo inventario della flora del Colosseo. "
    "E tu, quali piante sapresti riconoscere nel parco di Centocelle?")
HOOK["centocelle_2"] = ["Contò le piante", "del Colosseo"]
ASK["centocelle_2"] = ["Quali piante sapresti riconoscere", "nel parco di Centocelle?"]
FONTI["centocelle_2"] = "Lavoro considerato minore, 1643, case e botteghe, covo di ladri, primo inventario: voce Domenico Panaroli (data/wiki/panaroli.json)."

T3["torreangela"] = ("A Torre Gaia c'è la via di un pittore che dipingeva con due mani insieme. È via Amico Aspertini. Ma chi era? "
    "Un pittore del Rinascimento, nato a Bologna intorno al 1474, figlio e fratello di pittori. Giorgio Vasari lo descrive come un tipo eccentrico, così veloce da sembrare incredibile: "
    "era ambidestro, e dipingeva il chiaro con una mano e lo scuro con l'altra, nello stesso momento. "
    "Da giovane viene a Roma con il padre, e riempie taccuini interi di disegni dall'antico: sarcofagi, statue, rovine. Uno di questi taccuini, il Codice Wolfegg, è arrivato fino a noi. "
    "E tu, quale angolo di Torre Gaia faresti dipingere a un pittore come lui?")
HOOK["torreangela"] = ["Dipingeva con", "due mani insieme"]
ASK["torreangela"] = ["Quale angolo di Torre Gaia", "faresti dipingere?"]
FONTI["torreangela"] = "Ambidestro, chiaro e scuro con le due mani, viaggio a Roma con il padre, Codice Wolfegg: voce Amico Aspertini (data/wiki/aspertini.json)."

T3["torreangela_2"] = ("A Torre Gaia c'è la via di un artista che si è firmato dentro un mosaico, con il suo ritratto. È via Jacopo Torriti. Ma chi era? "
    "Un pittore e mosaicista del Duecento. Di lui sappiamo pochissimo: forse nasce a Torrita di Siena, e a Roma lavora vicino a Pietro Cavallini. "
    "Nel 1291 papa Niccolò Quarto gli affida il mosaico dell'abside di San Giovanni in Laterano. "
    "Lì, tra apostoli e martiri, mette un piccolo autoritratto e una firma: «Iacobus Torriti pictor hoc opus fecit». Da quel ritratto capiamo che era un frate francescano. "
    "Pochi anni dopo crea il suo capolavoro, l'Incoronazione della Vergine, nell'abside di Santa Maria Maggiore: figure solenni su un fondo d'oro. "
    "E tu, se Torre Gaia avesse un mosaico, che cosa ci metteresti?")
HOOK["torreangela_2"] = ["Si è firmato dentro un mosaico,", "con il suo ritratto"]
ASK["torreangela_2"] = ["Se Torre Gaia avesse un mosaico,", "che cosa ci metteresti?"]
FONTI["torreangela_2"] = "1291, Niccolò IV, autoritratto e firma nel mosaico lateranense, frate francescano, Santa Maria Maggiore: voce Jacopo Torriti (data/wiki/torriti.json)."

T3["cinecitta_2"] = ("All'Appio Claudio c'è un viale per lo schiavo che fece tremare Roma. È viale Spartaco. Ma chi era? "
    "Un guerriero della Tracia, l'odierna Bulgaria, catturato dai Romani e venduto a una scuola di gladiatori di Capua. "
    "Nel 73 avanti Cristo fugge con settanta compagni, armati di coltelli e spiedi presi alla mensa. Si rifugiano sul Vesuvio, e da lì sconfiggono le truppe mandate a catturarli. "
    "A loro si uniscono schiavi, pastori e contadini poveri: diventano un esercito che batte i Romani almeno nove volte. Solo nel 71 Crasso li ferma. "
    "Spartaco muore in battaglia, e moltissimi prigionieri vengono crocifissi lungo la via Appia, da Capua a Roma. "
    "Quella stessa Appia passa a meno di tre chilometri da qui. E tu, ci vai a camminare la domenica?")
HOOK["cinecitta_2"] = ["Lo schiavo che fece", "tremare Roma"]
ASK["cinecitta_2"] = ["Ci vai a camminare,", "la domenica, sull'Appia?"]
FONTI["cinecitta_2"] = "Crocifissioni lungo la via Appia da Capua a Roma: voce Spartaco (data/wiki/spartaco.json). Distanza viale Spartaco–Appia Antica: misurata su OpenStreetMap (2,7 km in linea d'aria)."

T3["garbatella"] = ("Garbatella. Il quartiere è nato il 18 febbraio 1920, con una prima pietra. "
    "La posò il re in questa piazza: piazza Benedetto Brin. Ma chi era? Torinese, classe 1833, era un ingegnere navale. "
    "Progettò le corazzate Duilio e Dandolo, armate con cannoni da cento tonnellate, così potenti da allarmare la marina britannica. "
    "Poi fu il primo al mondo a dare alle corazzate uno scafo d'acciaio. E volle le acciaierie a Terni, lontano dal mare, dove le navi nemiche non potevano colpirle. "
    "Fu ministro della Marina, e anche degli Esteri. La Garbatella nacque per i lavoratori di un porto sul Tevere: per questo tante sue strade ricordano il mare. "
    "E tu, qual è il tuo lotto preferito della Garbatella?")
HOOK["garbatella"] = ["Nata il 18 febbraio 1920,", "con una prima pietra"]
ASK["garbatella"] = ["Qual è il tuo lotto", "preferito della Garbatella?"]
FONTI["garbatella"] = "Prima pietra posata dal re a piazza Benedetto Brin il 18 febbraio 1920; lavoratori portuali; strade intitolate al mondo marittimo: voce Garbatella (data/wiki/garbatella.json)."

T3["garbatella_2"] = ("Alla Garbatella c'è la via dell'uomo che, facendo il giro del mondo, perse un giorno. È via Francesco Antonio Pigafetta, verso l'Ostiense. Ma chi era? "
    "Nasce a Vicenza intorno al 1492. Nel 1519 si imbarca, come passeggero, nella spedizione di Ferdinando Magellano, e annota tutto, giorno per giorno. "
    "Nelle Filippine Magellano viene ucciso in battaglia. Nel 1522 rientra in Spagna una sola nave, la Victoria, con diciotto superstiti: è il primo giro del mondo, e Pigafetta è tra loro. "
    "Al ritorno scoprono che il calendario di bordo è indietro di un giorno, anche se il suo diario non ha errori: girando la Terra verso occidente, un giorno è sparito. "
    "E tu, in quale via della Garbatella abiti, o vorresti abitare?")
HOOK["garbatella_2"] = ["Fece il giro del mondo", "e perse un giorno"]
ASK["garbatella_2"] = ["In quale via della Garbatella", "abiti, o vorresti abitare?"]
FONTI["garbatella_2"] = "Diario giorno per giorno; circumnavigando verso occidente i viaggiatori restano indietro di un giorno; diciotto superstiti: voce Antonio Pigafetta (data/wiki/pigafetta.json)."

T3["torrino"] = ("Al Torrino c'è un viale per un poeta citato da Shakespeare. Ma molti pensarono a Virgilio. È viale Beato Battista Spagnoli. Ma chi era? "
    "Battista Spagnoli, detto il Mantovano, nasce a Mantova nel 1448 e diventa frate carmelitano: nel 1513 guiderà tutto l'ordine. "
    "Scrive più di cinquantamila versi in latino. Lutero ricorderà che fu il primo poeta che lesse da bambino, ed Erasmo lo chiama il Virgilio cristiano. "
    "E in Pene d'amor perdute un personaggio di Shakespeare cita il primo verso di una sua ecloga, attribuendolo al «vecchio Mantovano». "
    "Diversi lettori hanno pensato a Virgilio, il più celebre dei mantovani. Invece era lui. E tu, che cosa cambieresti di viale Spagnoli?")
HOOK["torrino"] = ["Citato da Shakespeare.", "Tutti pensavano a Virgilio"]
ASK["torrino"] = ["Che cosa cambieresti", "di viale Spagnoli?"]
FONTI["torrino"] = "Oloferne in Love's Labour's Lost, IV, 2, cita il primo verso della prima ecloga attribuendolo all'«old Mantuan»; lettori che pensarono a Virgilio; Lutero, Erasmo, 50.000 versi: voce Battista Spagnoli (data/wiki/spagnoli.json)."

T3["torrino_2"] = ("Al Torrino c'è la via di un ragazzaccio fiorentino diventato santo. È via Sant'Andrea Corsini. Ma chi era? "
    "Andrea nasce a Firenze nel 1301, in una famiglia nobile, e da giovane fa una vita dissoluta. Poi cambia strada, e diventa frate carmelitano. "
    "Nel 1349 lo eleggono vescovo di Fiesole, e lui non vuole. Secondo la leggenda, a convincerlo è la Madonna, che gli appare e gli fa promettere di accettare. "
    "Poi il papa lo manda a Bologna, a mettere pace tra le fazioni della città in lotta tra loro. Il ragazzo dissoluto è diventato un paciere. "
    "Si ammala celebrando la messa di Natale, e muore il giorno dell'Epifania del 1374. E tu, al Torrino, chi chiameresti a mettere pace nel tuo condominio?")
HOOK["torrino_2"] = ["Un ragazzaccio fiorentino", "diventato santo"]
ASK["torrino_2"] = ["Chi chiameresti a mettere pace", "nel tuo condominio?"]
FONTI["torrino_2"] = "Giovinezza dissoluta, vescovo di Fiesole nel 1349 «seppur riluttante», leggenda della Vergine, legato a Bologna per pacificare le fazioni, morte all'Epifania del 1374: voce Andrea Corsini (data/wiki/corsini.json)."

T3["ostia_2"] = ("A Ostia c'è la piazza di un papa che, da cardinale, costruì questo castello. È piazza Giuliano della Rovere, al Lido. Ma chi era? "
    "Nasce in Liguria nel 1443, nipote di papa Sisto Quarto, e diventa cardinale. Nel 1483 fa costruire il castello di Ostia, per proteggere la costa di Roma e i suoi rifornimenti di cibo. "
    "Anni dopo, quando teme per la sua vita, è proprio a Ostia che cerca rifugio. Nel 1503 diventa papa: è Giulio Secondo. "
    "Chiama Michelangelo e Raffaello, avvia la nuova basilica di San Pietro, fonda i Musei Vaticani. "
    "Il suo castello, invece, ha un destino strano: nel 1557 una piena sposta il corso del Tevere, e intorno restano solo paludi. "
    "E tu, sei mai entrato nel castello di Ostia Antica?")
HOOK["ostia_2"] = ["Da cardinale,", "costruì questo castello"]
ASK["ostia_2"] = ["Sei mai entrato", "nel castello di Ostia Antica?"]
FONTI["ostia_2"] = "Piena del 1557 che devia il fiume e trasforma l'area in paludi: voce Castello di Giulio II (data/wiki/castellogiulio.json); il resto come nella puntata 2 (data/wiki/giulio2.json)."

T3["marconi"] = ("A Marconi c'è la via di un artista che Dante incontrò in Purgatorio. È via Oderisi da Gubbio. Ma chi era? "
    "Un miniatore del Duecento: decorava a mano, con oro e colori, le pagine dei libri. Nasce a Gubbio intorno al 1240, e muore a Roma nel 1299. "
    "Dante lo incontra tra i superbi, piegati sotto massi pesanti, e lo saluta come l'onore di Gubbio. Ma Oderisi, ormai umile, risponde che le pagine di Franco Bolognese sono più belle delle sue, "
    "e che la gloria passa in fretta: «Credette Cimabue ne la pittura tener lo campo, e ora ha Giotto il grido». "
    "In questa via, al numero 18, ha vissuto per oltre trent'anni Mario Brega: dal 2023 c'è una targa. E tu, ti sei mai fermato a leggerla?")
HOOK["marconi"] = ["Dante lo incontrò", "in Purgatorio"]
ASK["marconi"] = ["Ti sei mai fermato", "a leggere la targa?"]
FONTI["marconi"] = "Targa del 2023 al numero 18 di via Oderisi da Gubbio, dove Mario Brega visse per oltre trent'anni: voce Mario Brega (data/wiki/brega.json). Oderisi: voce Oderisi da Gubbio e Purgatorio XI."

T3["marconi_2"] = ("A Marconi c'è la via dell'uomo che inventò l'antenato del pianoforte. È via Bartolomeo Cristofori. Ma chi era? "
    "Nasce a Padova nel 1655 e costruisce clavicembali. Verso il 1688 il principe Ferdinando de' Medici lo porta a Firenze, a curare la sua collezione di strumenti. "
    "E gli chiede qualcosa di nuovo: uno strumento che non pizzichi le corde, ma le percuota. Cristofori inventa una meccanica a martelletti: è il fortepiano, l'antenato del pianoforte. "
    "Nel suo unico ritratto tiene in mano proprio il disegno di quella meccanica. Dei suoi fortepiani ne restano tre, e uno, del 1722, è qui a Roma, al Museo degli strumenti musicali. "
    "E tu, da quale finestra di Marconi hai sentito suonare un pianoforte?")
HOOK["marconi_2"] = ["Inventò l'antenato", "del pianoforte"]
ASK["marconi_2"] = ["Da quale finestra di Marconi", "hai sentito suonare un pianoforte?"]
FONTI["marconi_2"] = "Inventore del fortepiano, principale precursore del pianoforte: voce Bartolomeo Cristofori (data/wiki/cristofori.json)."

T3["primavalle_2"] = ("A Primavalle c'è la via di un uomo che parlava settantotto lingue. È via Giuseppe Mezzofanti. Ma chi era? "
    "Nasce a Bologna nel 1774, figlio di un falegname, e ha una memoria fuori dal comune. A scuola conosce dei gesuiti stranieri in esilio, e parlando con loro impara lo svedese, il tedesco, lo spagnolo, "
    "e alcune lingue dei nativi d'America. Diventa prete e professore di ebraico, arabo e greco. Il cinese gli resiste quattro mesi. "
    "Lord Byron lo chiama «un mostro delle lingue»: ne parla quasi alla perfezione trentotto, e altre quaranta un po' meno, senza mai uscire dall'Italia. Nel 1838 diventa cardinale. "
    "E tu, quante lingue senti parlare oggi, per le strade di Primavalle?")
HOOK["primavalle_2"] = ["Parlava", "settantotto lingue"]
ASK["primavalle_2"] = ["Quante lingue senti parlare", "per le strade di Primavalle?"]
FONTI["primavalle_2"] = "78 idiomi, cinese in quattro mesi, Byron «un mostro delle lingue», cardinale: voce Giuseppe Mezzofanti (data/wiki/mezzofanti.json)."

# ---------------------------------------------------------------- le tre seconde puntate ancora senza voce, già nel formato 3
T3["monteverde_2"] = ("A Monteverde c'è la via di un medico che trovò nelle mucche l'arma contro il vaiolo. È via Edoardo Jenner. Ma chi era? "
    "Edward Jenner è un medico di campagna inglese, nato nel 1749. Il suo nemico è il vaiolo. "
    "Jenner nota che i mungitori che prendono il vaiolo bovino, una forma leggera, poi non si ammalano di quello umano. "
    "Nel 1796 fa la prova: prende il pus dalla mano di una donna contagiata da una mucca e lo inietta a James Phipps, il figlio di nove anni del suo giardiniere. "
    "Poi espone il bambino al vaiolo vero: e il bambino non si ammala. È la vaccinazione. In pochi anni Napoleone la rende obbligatoria per il suo esercito. "
    "E tu, per andare dove passi da via Jenner?")
HOOK["monteverde_2"] = ["Trovò nelle mucche", "l'arma contro il vaiolo"]
ASK["monteverde_2"] = ["Per andare dove", "passi da via Jenner?"]
FONTI["monteverde_2"] = "Mungitori e vaiolo bovino, esperimento su James Phipps (1796) e successiva esposizione al vaiolo umano senza effetti, Napoleone e l'obbligo per l'esercito: voce Edward Jenner (data/wiki/jenner.json)."

T3["aurelio_2"] = ("All'Aurelio c'è la via di una cantante che cantava perfino i ruoli da tenore. È via Maria Malibran. Ma chi era? "
    "Maria Malibran nasce a Parigi nel 1808, figlia del tenore Manuel García. Ha una voce fuori dal comune: più di tre ottave, dal grave del contralto agli acuti del soprano. "
    "In una tournée a New York conosce un banchiere di ventisette anni più vecchio, e lo sposa: da lui prende il cognome con cui diventerà famosa. "
    "A Venezia va a cantare alla Fenice in gondola, con un gondoliere vestito con un costume disegnato da lei. "
    "Nel luglio del 1836 cade da cavallo. Rifiuta il medico e continua a cantare: muore a Manchester a settembre, a soli ventotto anni. "
    "E tu, che musica si dovrebbe sentire in via Malibran?")
HOOK["aurelio_2"] = ["Cantava perfino", "i ruoli da tenore"]
ASK["aurelio_2"] = ["Che musica si dovrebbe", "sentire in via Malibran?"]
FONTI["aurelio_2"] = "Oltre tre ottave e ruoli da tenore, banchiere Eugène Malibran di 27 anni più vecchio conosciuto a New York, gondola alla Fenice con il costume da lei disegnato, caduta del luglio 1836, rifiuto del medico, morte a Manchester: voce Maria Malibran (data/wiki/malibran.json)."

T3["cassia_2"] = ("A Ponte Milvio passa la strada di un console morto nella nebbia, contro Annibale. È via Flaminia. Ma chi era? "
    "Flaminia viene da Flaminio: Gaio Flaminio, un politico romano del terzo secolo avanti Cristo, l'uomo del popolo contro il Senato. "
    "Nel 220 avanti Cristo, da censore, avvia la strada che porta il suo nome: da Roma, per Ponte Milvio, fino a Rimini. "
    "Nel 217 è console, mentre Annibale scende in Italia. Per non farsi trattenere dal Senato, parte di nascosto verso il suo esercito. "
    "Ma al lago Trasimeno, ostacolati dalla nebbia, i Romani cadono in una terribile imboscata, e Flaminio muore. "
    "Più di ventidue secoli dopo, la sua strada passa ancora da Ponte Milvio. E tu, che ricordo hai di Ponte Milvio?")
HOOK["cassia_2"] = ["Un console morto", "nella nebbia, contro Annibale"]
ASK["cassia_2"] = ["Che ricordo hai", "di Ponte Milvio?"]
FONTI["cassia_2"] = "Gaio Flaminio popolare contro il Senato, partenza di nascosto, nebbia e imboscata al Trasimeno: voce Gaio Flaminio Nepote (data/wiki/flaminio.json); via avviata nel 220 a.C., da Roma per Ponte Milvio fino a Rimini: voce Via Flaminia (data/wiki/flaminia.json)."


if __name__ == "__main__":
    import re
    for k, v in T3.items():
        n = len(re.findall(r"[\wÀ-ÿ']+", v))
        print(f"{k:14s} {n:4d} parole  ~{n / 2.05:4.1f} s")
```

## v3/episodes3.py

```python
"""Chi era?, formato 3 (linee guida del 12 novembre 2026), per le puntate corrette dopo la revisione e per quelle nuove.

Ogni puntata: aggancio (immagine più forte + zona + frase, anche copertina), targa sopra la mappa della via vera con la zona,
un solo episodio con immagini al massimo di 8 secondi, chiusura sul luogo con la domanda scritta, coda di 3 secondi.
I crediti delle immagini già usate vengono dalle puntate precedenti (stesso file di Commons, stesso credito).
"""
import re
import sys
import unicodedata

sys.path.insert(0, "/home/claude/davicino/v3")
from texts3 import T3, HOOK, ASK, FONTI  # noqa: E402

ROOT = "/home/claude/davicino"
SFX = f"{ROOT}/data/sfx"
AUTO = {"under_db": -14.0, "end_db": -7.0, "keep": 0.4}
OSM = "© OpenStreetMap"


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


def C(slug, phrase):
    """Appiglio [parola, n] per la frase indicata: la parola intera del testo che contiene l'inizio della frase, e quante volte
    compare (normalizzata) fino a lì. Così «elenco» trova «l'elenco» e «Aracoeli.» trova «all'Aracoeli.»."""
    text = re.sub(r"\s+", " ", T3[slug]).strip()
    i = text.find(phrase)
    if i < 0:
        raise SystemExit(f"{slug}: frase non trovata: {phrase}")
    toks, pos = [], 0
    for t in text.split(" "):
        toks.append((pos, t))
        pos += len(t) + 1
    k = max(j for j, (p, t) in enumerate(toks) if p <= i)
    word = toks[k][1]
    n = sum(1 for p, t in toks[:k + 1] if norm(t) == norm(word))
    return [word, n]


def sfx(name, cue, gain, offset=0.0, **kw):
    return dict(file=f"{SFX}/{name}.wav", cue=cue, gain_db=gain, offset=offset, **kw)


def plaque(slug, phrase, zone, **kw):
    return dict(type="plaque", cue=C(slug, phrase), file=f"{ROOT}/data/maps/{slug}.png", zone=zone, credit=OSM, **kw)


def closing(slug, phrase, q_phrase, **kw):
    c = dict(cue=C(slug, phrase), question=ASK[slug], q_cue=C(slug, q_phrase))
    if "img" not in kw and "file" not in kw:
        c.update(file=f"{ROOT}/data/maps/{slug}.png", credit=OSM, zoom=(1.18, 1.12))
    c.update(kw)
    return c


V3 = {}

# ---------------------------------------------------------------- Prati 1 · via Cola di Rienzo
s = "prati"
V3[s] = dict(
    zone="Prati", subs_from=C(s, "È via"),
    hook3={"img": "File:Campidoglio - Cola di Rienzo 1260047.JPG", "credit": "Monumento di G. Masini, 1887 · foto Lalupa, CC BY-SA 3.0",
           "zoom": (1.0, 1.07), "from": (0.5, 0.33), "to": (0.5, 0.28), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Prati · Municipio I"),
        {"type": "print", "cue": C(s, "Nicola di"), "img": "File:Cola di Rienzo tribuno di Roma.jpg", "credit": "Ritratto inciso · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Cola di Rienzo", "sub": "tribuno di Roma · 1313–1354", "cue": C(s, "nasce")}},
        {"type": "photo", "cue": C(s, "Diventa"), "img": "File:Bronce de Vespasiano.jpg", "credit": "Lex de imperio Vespasiani · foto Paulusgreat, pubblico dominio",
         "zoom": [1.05, 1.16], "from": [0.5, 0.30], "to": [0.5, 0.52], "dark": 0.1,
         "chip": {"text": "Le iscrizioni antiche, la sua passione", "cue": C(s, "iscrizioni")}},
        {"type": "print", "cue": C(s, "Nel 1347"), "img": "File:Cola di Rienzo brings the new constitution to the Romans.jpg", "credit": "Hermann Vogel · pubblico dominio",
         "zoom": [1.0, 1.07], "chip": {"text": "1347 · tribuno di Roma", "cue": C(s, "tribuno.")}},
        {"type": "date", "cue": C(s, "Cacciato,"), "big": "IN FUGA", "small": ["travestito da frate"]},
        {"type": "print", "cue": C(s, "Quando torna"), "img": "File:Giovanni Battista Piranesi, Piazza del Campidoglio, 1774, KKSgb9860-111, Statens Museum for Kunst.jpg",
         "credit": "G. B. Piranesi, 1774 · pubblico dominio", "maxw": 1000, "crop": [0.03, 0.04, 0.97, 0.96], "zoom": [1.0, 1.06],
         "fx": {"kind": "fire", "cue": C(s, "rivolta")}, "chip": {"text": "1354 · il Campidoglio in rivolta", "cue": C(s, "rivolta")}},
        {"type": "photo", "cue": C(s, "Prova"), "img": "File:Campidoglio - Cola di Rienzo 1260047.JPG", "zoom": [1.14, 1.04], "from": [0.5, 0.30], "to": [0.5, 0.26], "dark": 0.1,
         "chip": {"text": "Ucciso al Campidoglio: qui oggi c'è il suo monumento", "cue": C(s, "riconoscono")}},
        {"type": "date", "cue": C(s, "Nel 1911"), "big": "1911", "small": ["la strada principale", "del nuovo rione Prati"]},
        {"type": "photo", "cue": C(s, "principale del"), "file": f"{ROOT}/data/maps/prati.png", "credit": OSM, "zoom": [1.25, 1.32], "chip": {"text": "Via Cola di Rienzo", "cue": C(s, "principale del")}},
    ],
    closing=closing(s, "oggi una delle", "E tu, che", img="File:Mercato dell' Unità - Via Cola di Rienzo - Roma.jpg", credit="Foto Jordiferrer · CC BY-SA 4.0",
                    zoom=(1.12, 1.0), chip="Via Cola di Rienzo, oggi"),
    sfx=[sfx("riot", "rivolta", -12, -0.3, dur=5.5, fade_out=1.5)],
    music="medievale_a",
)

# ---------------------------------------------------------------- Prati 2 · via Pietro della Valle
s = "prati_2"
V3[s] = dict(
    zone="Prati", subs_from=C(s, "È via"),
    hook3={"img": "File:Sitti Maani Gioerida della Valle.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.35), "to": (0.5, 0.32), "dark": 0.32},
    scenes=[
        plaque(s, "È via", "Prati · Municipio I"),
        {"type": "print", "cue": C(s, "Un nobile"), "img": "File:Pietro Della Valle.jpg", "namecard": {"title": "Pietro Della Valle", "sub": "viaggiatore · 1586–1652", "cue": C(s, "nobile")}},
        {"type": "print", "cue": C(s, "Nel 1614"), "img": "File:Pietro della Valle Reißbeschreibung.jpg", "chip": {"text": "1614 · parte per l'Oriente", "cue": C(s, "parte")}},
        {"type": "print", "cue": C(s, "Costantinopoli,"), "img": "File:Carte du voyage du sieur Daulier Deslandes en Perse (1661).jpg", "credit": "André Daulier Deslandes · pubblico dominio",
         "chip": {"text": "La strada per l'Oriente, in una carta del Seicento", "cue": C(s, "Costantinopoli,")}},
        {"type": "print", "cue": C(s, "A Baghdad"), "img": "File:Sitti Maani Gioerida della Valle.jpg", "zoom": [1.04, 1.0], "namecard": {"title": "Sitti Maani", "sub": "sposata a Baghdad", "cue": C(s, "Sitti")}},
        {"type": "photo", "cue": C(s, "A Persepoli"), "img": "File:Copper engraving of Persepolis.jpg", "chip": {"text": "Il primo europeo a descrivere il cuneiforme", "cue": C(s, "primo")}},
        {"type": "print", "cue": C(s, "Poi Maani"), "img": "File:Pietro della Valle - Voyages de Pietro della Valle.jpg", "chip": {"text": "Pietro e Maani", "cue": C(s, "Maani muore")}},
        {"type": "photo", "cue": C(s, "fino a Roma"), "img": "File:Santa Maria in Aracoeli Rome interior.jpg", "chip": {"text": "Santa Maria in Aracoeli, Roma", "cue": C(s, "all'Aracoeli.")}},
        {"type": "photo", "cue": C(s, "Dall'Oriente"), "img": "File:Turkish Angora cat.jpg", "chip": {"text": "Il gatto d'Angora", "cue": C(s, "gatti")}},
    ],
    closing=closing(s, "E tu, ne", "E tu, ne"),
    sfx=[sfx("caravan", C(s, "parte"), -15, -0.2, dur=4.0, fade_out=1.2), sfx("quill", C(s, "copia"), -13, 0.0), sfx("bells_n", C(s, "all'Aracoeli."), -16, 0.0, dur=4.0, fade_out=1.5)],
    music="rinasc_1",
)

# ---------------------------------------------------------------- Montesacro 2 · via Jacopo Sannazzaro
s = "montesacro_2"
V3[s] = dict(
    zone="Montesacro", subs_from=C(s, "È via"),
    hook3={"img": "File:Tomba sannazaro, view.JPG", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Monte Sacro · Municipio III"),
        {"type": "print", "cue": C(s, "Jacopo Sannazaro nasce"), "img": "File:Titian (c. 1488-Venice 1576) - Portrait of Jacopo Sannazaro (1458-1530) - RCIN 407190 - Royal Collection.jpg",
         "namecard": {"title": "Jacopo Sannazaro", "sub": "poeta · 1457–1530", "cue": C(s, "nasce")}},
        {"type": "photo", "cue": C(s, "Alla corte"), "img": "File:Nicolas Poussin - Et in Arcadia ego (deuxième version).jpg", "chip": {"text": "L'Arcadia: pastori, boschi e malinconia", "cue": C(s, "pastori")}},
        {"type": "date", "cue": C(s, "costretto"), "big": "1501", "small": ["in esilio in Francia", "con il suo re"]},
        {"type": "photo", "cue": C(s, "esilio."), "img": "File:Iacopo sannazzaro, arcadia, per sigismondo mayr, napoli 1504 (na., bibl. nazionale).jpg",
         "chip": {"text": "Arcadia, Napoli 1504: stampata a sua insaputa", "cue": C(s, "stampano")}},
        {"type": "photo", "cue": C(s, "diventa uno"), "img": "File:Arcadia. - Upper cover (c64b10).jpg", "credit": "Legatura di Pierre Roffet, XVI secolo · CC0", "zoom": [1.0, 1.06],
         "chip": {"text": "Una copia dell'Arcadia, rilegata nel Cinquecento", "cue": C(s, "diventa uno")}},
        {"type": "photo", "cue": C(s, "Tornato"), "img": "File:Chiesa di Santa Maria del Parto a Mergellina 2.JPG", "chip": {"text": "Santa Maria del Parto, Mergellina", "cue": C(s, "Mergellina")}},
        {"type": "photo", "cue": C(s, "Sulla sua tomba"), "img": "File:Tomba sannazaro, view.JPG", "zoom": [1.12, 1.0], "chip": {"text": "La tomba, con Apollo e Minerva", "cue": C(s, "Apollo")}},
        {"type": "print", "cue": C(s, "Nel Settecento"), "img": "File:Tomba sannazaro, minerva (giuditta) dell'ammannati.jpg", "chip": {"text": "Sotto Minerva, il nome IUDITH", "cue": C(s, "Giuditta.")}},
    ],
    closing=closing(s, "E tu, in", "E tu, in"),
    sfx=[sfx("pasture", C(s, "pastori"), -18, -0.3, dur=4.5, fade_out=1.5), sfx("bells_n", C(s, "Mergellina"), -17, 0.0, dur=3.5, fade_out=1.5)],
    music="rinasc_3",
)

# ---------------------------------------------------------------- Pietralata 1 · via Galla Placidia (Casal Bruciato)
s = "pietralata"
V3[s] = dict(
    zone="Casal Bruciato", subs_from=C(s, "È via"),
    hook3={"img": "File:Athaulf's Vermählung mit Placidia - Oscar Pletsch, 1855 - Die deutsche Geschichte in Bildern, 1862.jpg", "zoom": (1.0, 1.06), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Casal Bruciato · Municipio IV"),
        {"type": "coin", "cue": C(s, "Figlia"), "img": "File:GallaPlacidia.JPG", "circle": None, "namecard": {"title": "Galla Placidia", "sub": "imperatrice · 390 circa–450", "cue": C(s, "nasce")}},
        {"type": "photo", "cue": C(s, "Nel 410"), "img": "File:Visigoths sack Rome.jpg", "chip": {"text": "410 · i Visigoti saccheggiano Roma", "cue": C(s, "saccheggiano")}},
        {"type": "print", "cue": C(s, "Poi il re"), "img": "File:Ataúlfo by Raimundo Madrazo.jpg", "credit": "Raimundo de Madrazo · pubblico dominio", "namecard": {"title": "Ataulfo", "sub": "re dei Visigoti", "cue": C(s, "Ataulfo")}},
        {"type": "print", "cue": C(s, "si veste"), "img": "File:Athaulf's Vermählung mit Placidia - Oscar Pletsch, 1855 - Die deutsche Geschichte in Bildern, 1862.jpg",
         "chip": {"text": "414 · le nozze con Ataulfo, a Narbona", "cue": C(s, "sposa:")}},
        {"type": "print", "cue": C(s, "Rimasta"), "img": "File:Hermann Knackfuß - Galla Placidia with Alarich.jpg", "chip": {"text": "Riconsegnata ai Romani in cambio di grano", "cue": C(s, "grano.")}},
        {"type": "coin", "cue": C(s, "Sposa il"), "img": "File:GallaPlacidia.JPG", "circle": None, "chip": {"text": "«Galla Placidia Augusta», su un medaglione d'oro", "cue": C(s, "Augusta.")}},
        {"type": "coin", "cue": C(s, "E quando"), "img": "File:Gold Solidus of Valentinian III, 426-430.jpg", "circle": None, "chip": {"text": "Il figlio, Valentiniano III", "cue": C(s, "trono")}},
    ],
    closing=closing(s, "E tu, secondo", "E tu, secondo"),
    sfx=[sfx("fire_n", C(s, "saccheggiano"), -15, -0.2, dur=4.0, fade_out=1.5)],
    music="antica_1",
)

# ---------------------------------------------------------------- Pietralata 2 · via Mozart (Tiburtino III)
s = "pietralata_2"
V3[s] = dict(
    zone="Tiburtino III", subs_from=C(s, "È via"),
    hook3={"img": "File:Portrait of Wolfgang Amadeus Mozart at the age of 13 in Verona, 1770.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.36), "dark": 0.30},
    display=[["Tiburtino", "Terzo", "III"]],
    scenes=[
        plaque(s, "musica segreta", "Tiburtino III · Municipio IV"),
        {"type": "print", "cue": C(s, "Wolfgang"), "img": "File:Wolfgang Amadé Mozart as a Boy.jpg", "namecard": {"title": "Mozart", "sub": "compositore · 1756–1791", "cue": C(s, "nasce")}},
        {"type": "photo", "cue": C(s, "A cinque"), "img": "File:Leopold Mozart and His Children Maria Anna and Wolfgang Giving a Concert in Paris MET DP872110.jpg", "chip": {"text": "In concerto con il padre e la sorella", "cue": C(s, "suona")}},
        {"type": "print", "cue": C(s, "Nell'aprile"), "img": "File:Portrait of Wolfgang Amadeus Mozart at the age of 13 in Verona, 1770.jpg", "zoom": [1.12, 1.02], "from": [0.5, 0.36],
         "chip": {"text": "1770 · il viaggio in Italia: ritratto a Verona", "cue": C(s, "1770")}},
        {"type": "photo", "cue": C(s, "Nella Cappella"), "img": "File:Roma interno della Cappella Sistina nel Vaticano.jpg", "chip": {"text": "La Cappella Sistina", "cue": C(s, "Sistina")}},
        {"type": "photo", "cue": C(s, "un brano"), "img": "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (01 of 12).jpg",
         "chip": {"text": "Il Miserere di Allegri: copiarlo era vietato", "cue": C(s, "vieta")}},
        {"type": "photo", "cue": C(s, "Mozart torna"), "img": "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (02 of 12).jpg",
         "zoom": [1.08, 1.0], "chip": {"text": "Trascritto a memoria dopo due ascolti", "cue": C(s, "memoria,")}},
        {"type": "photo", "cue": C(s, "Qualche mese"), "img": "File:Mozart Bologna portrait copy.jpg", "chip": {"text": "La croce dello Speron d'oro, nel ritratto del 1777", "cue": C(s, "Speron")}},
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("harpsichord", C(s, "compone"), -16, 0.0), sfx("choir", C(s, "Miserere"), -14, -0.3, dur=6.0, fade_out=2.0), sfx("quill", C(s, "trascrive"), -13, 0.0)],
    music="otto_2",
)

# ---------------------------------------------------------------- Centocelle 2 · via Domenico Panaroli
s = "centocelle_2"
V3[s] = dict(
    zone="Centocelle", subs_from=C(s, "È via"),
    hook3={"img": "File:Christoffer Wilhelm Eckersberg - View of the interior of the Colosseum - Google Art Project.jpg", "zoom": (1.0, 1.06), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Centocelle · Municipio V"),
        {"type": "photo", "cue": C(s, "Un medico"), "img": "File:Sant'ivo alla sapienza, cortile 02.JPG", "chip": {"text": "La Sapienza, l'università di Roma", "cue": C(s, "medico")}},
        {"type": "print", "cue": C(s, "Papa Innocenzo"), "img": "File:Retrato del Papa Inocencio X. Roma, by Diego Velázquez.jpg", "namecard": {"title": "Innocenzo X", "sub": "ritratto di Velázquez", "cue": C(s, "Innocenzo")}},
        {"type": "photo", "cue": C(s, "Ma oggi"), "img": "File:Colosseopiranesi.jpg", "chip": {"text": "Il Colosseo inciso da Piranesi", "cue": C(s, "minore.")}},
        {"type": "print", "cue": C(s, "Nel 1643"), "img": "File:Peracvestigi157517.jpg", "credit": "Étienne Dupérac, 1575 · pubblico dominio", "chip": {"text": "Il Colosseo nel Cinquecento, inciso da Dupérac", "cue": C(s, "Nel 1643")}},
        {"type": "photo", "cue": C(s, "sotto le arcate"), "img": "File:Christoffer Wilhelm Eckersberg - View of the interior of the Colosseum - Google Art Project.jpg", "zoom": [1.1, 1.0],
         "chip": {"text": "Il Colosseo invaso dalle piante, in un dipinto del 1815", "cue": C(s, "vegetazione.")}},
        {"type": "photo", "cue": C(s, "Panaroli lo"), "img": "File:Eckersberg, CW - Et parti af det indre af Colosseum - 1816.jpg", "chip": {"text": "1643 · Panaroli elenca le piante del Colosseo", "cue": C(s, "elenco")}},
        {"type": "print", "cue": C(s, "è il primo"), "img": "File:Flora of the Colosseum of Rome by Richard Deakin.jpg", "credit": "Richard Deakin, 1855 · pubblico dominio", "zoom": [1.0, 1.06],
         "chip": {"text": "Due secoli dopo, un medico inglese ne conterà 420", "cue": C(s, "inventario")}},
    ],
    closing=closing(s, "E tu, quali", "E tu, quali", img="File:Parco archeologico di Centocelle 08.jpg", credit="Foto Saverio.G · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Il parco di Centocelle"),
    sfx=[sfx("ruinwind", C(s, "Colosseo"), -18, 0.0, dur=5.0, fade_out=2.0), sfx("quill", C(s, "elenco"), -13, 0.0)],
    music="rinasc_4",
)

# ---------------------------------------------------------------- Torre Angela 1 · via Amico Aspertini (Torre Gaia)
s = "torreangela"
V3[s] = dict(
    zone="Torre Gaia", subs_from=C(s, "È via"),
    hook3={"img": "File:Amico Aspertini - Saint Sebastian.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.3), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Torre Gaia · Municipio VI"),
        {"type": "print", "cue": C(s, "Un pittore"), "img": "File:Amico aspertini (attr.), adorazione dei magi con stemma vitelli, 01.jpg", "chip": {"text": "Adorazione dei Magi, attribuita ad Aspertini", "cue": C(s, "nato")}},
        {"type": "photo", "cue": C(s, "figlio e"), "img": "File:Amico Aspertini, Oratorio di Santa Cecilia, Martyrdom of Valerian and his brother Tiburtius.jpg", "credit": "Amico Aspertini · pubblico dominio",
         "chip": {"text": "Bologna, oratorio di Santa Cecilia: un suo affresco", "cue": C(s, "figlio e")}},
        {"type": "photo", "cue": C(s, "Giorgio"), "img": "File:Giorgio Vasari, San Luca che dipinge la Vergine (allegoria della pittura), 1570, 09 autoritratto di vasari.jpg", "chip": {"text": "Giorgio Vasari, autoritratto nei panni di san Luca", "cue": C(s, "Vasari")}},
        {"type": "photo", "cue": C(s, "era ambidestro"), "img": "File:Amico Aspertini - Saint Sebastian.jpg", "zoom": [1.12, 1.0], "chip": {"text": "Il chiaro con una mano, lo scuro con l'altra", "cue": C(s, "chiaro")}},
        {"type": "print", "cue": C(s, "Da giovane"), "img": "File:Drawing, sketch-book (BM 1898,1123.3.39).jpg", "chip": {"text": "Disegni dall'antico, in un taccuino di Aspertini", "cue": C(s, "taccuini")}},
        {"type": "print", "cue": C(s, "sarcofagi,"), "img": "File:Drawing, sketch-book (BM 1898,1123.3.20).jpg", "credit": "Amico Aspertini, British Museum · pubblico dominio",
         "chip": {"text": "Sarcofagi, statue, rovine", "cue": C(s, "sarcofagi,")}},
        {"type": "print", "cue": C(s, "Uno di"), "img": "File:Aspertini wolfegg.jpg", "chip": {"text": "Il Codice Wolfegg", "cue": C(s, "Wolfegg,")}},
    ],
    closing=closing(s, "E tu, quale", "E tu, quale"),
    sfx=[sfx("brush", C(s, "dipingeva"), -16, 0.0), sfx("quill", C(s, "taccuini"), -14, 0.0)],
    music="rinasc_4",
)

# ---------------------------------------------------------------- Torre Angela 2 · via Jacopo Torriti (Torre Gaia)
s = "torreangela_2"
V3[s] = dict(
    zone="Torre Gaia", subs_from=C(s, "È via"),
    hook3={"img": "File:Apse mosaic SM Maggiore.jpg", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Torre Gaia · Municipio VI"),
        {"type": "print", "cue": C(s, "Un pittore"), "img": "File:Sainte Lucie Jacopo Torriti Musée de Genoble 04082017 1.jpg", "chip": {"text": "Santa Lucia, dipinta da Torriti", "cue": C(s, "mosaicista")}},
        {"type": "photo", "cue": C(s, "a Roma lavora"), "img": "File:Cavallini Last Judgement 02.jpg", "credit": "Pietro Cavallini, 1290 circa · pubblico dominio",
         "chip": {"text": "Pietro Cavallini, Giudizio universale (dettaglio)", "cue": C(s, "Cavallini.")}},
        {"type": "print", "cue": C(s, "Nel 1291"), "img": "File:Nicolaus IV in San Giovanni in Laterano apse mosaic.jpg", "namecard": {"title": "Niccolò IV", "sub": "nel mosaico del Laterano", "cue": C(s, "Niccolò")}},
        {"type": "photo", "cue": C(s, "Lì, tra"), "img": "File:Apse decorated with mosaics, Arch Basilica of St John Lateran, Rome, Italy (46411564262).jpg", "chip": {"text": "L'abside di San Giovanni in Laterano", "cue": C(s, "apostoli")}},
        {"type": "photo", "cue": C(s, "«Iacobus"), "img": "File:Detail, Apse Mosaic, St. John Lateran, Rome, Italy (46020766322).jpg", "credit": "Foto Deb Nystrom · CC BY 2.0",
         "zoom": [1.18, 1.3], "from": [0.5, 0.62], "to": [0.5, 0.7], "chip": {"text": "«Iacobus Torriti pictor hoc opus fecit»", "cue": C(s, "«Iacobus")}},
        {"type": "photo", "cue": C(s, "Pochi anni"), "img": "File:Apse mosaic SM Maggiore.jpg", "zoom": [1.1, 1.0], "chip": {"text": "L'Incoronazione della Vergine, Santa Maria Maggiore", "cue": C(s, "Incoronazione")}},
        {"type": "photo", "cue": C(s, "figure solenni"), "img": "File:Jacopo Torriti, Santi e papa Niccolò IV, mosaici dell'abside di Santa Maria Maggiore a Roma.jpg"},
    ],
    closing=closing(s, "E tu, se", "E tu, se"),
    sfx=[sfx("mosaic", C(s, "mosaico"), -16, 0.0), sfx("mosaic", C(s, "Incoronazione"), -17, 0.0)],
    music="medievale_a",
)

# ---------------------------------------------------------------- Cinecittà 2 · viale Spartaco (Appio Claudio)
s = "cinecitta_2"
V3[s] = dict(
    zone="Appio Claudio", subs_from=C(s, "È viale"),
    hook3={"img": "File:Spartacus by Denis Foyatier 1.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.35), "dark": 0.28},
    scenes=[
        plaque(s, "È viale", "Appio Claudio · Municipio VII"),
        {"type": "photo", "cue": C(s, "Un guerriero"), "img": "File:Spartacus-Vincenzo Vela-MAHG 1896-0007-IMG 8634.JPG", "namecard": {"title": "Spartaco", "sub": "gladiatore · morto nel 71 a.C.", "cue": C(s, "Tracia,")}},
        {"type": "photo", "cue": C(s, "venduto"), "img": "File:Retiarius vs secutor from Borghese mosaic.jpg", "chip": {"text": "Capua · una scuola di gladiatori", "cue": C(s, "gladiatori")}},
        {"type": "print", "cue": C(s, "fugge"), "img": "File:Lodovico Pogliaghi - Escape of Spartacus and his fellowmen, revolt of Capua 73 BC asi.jpg", "chip": {"text": "73 a.C. · la fuga da Capua", "cue": C(s, "fugge")}},
        {"type": "map", "cue": C(s, "Si rifugiano")},
        {"type": "photo", "cue": C(s, "A loro"), "img": "File:Spartacus by Denis Foyatier 1.jpg", "zoom": [1.14, 1.04], "from": [0.5, 0.32], "chip": {"text": "Schiavi, pastori, contadini: un esercito", "cue": C(s, "schiavi,")}},
        {"type": "date", "cue": C(s, "almeno"), "big": "9", "small": ["vittorie sui Romani"]},
        {"type": "print", "cue": C(s, "Solo nel"), "img": "File:Tod des Spartacus by Hermann Vogel.jpg", "chip": {"text": "71 a.C. · la morte di Spartaco", "cue": C(s, "muore")}},
        {"type": "photo", "cue": C(s, "e moltissimi"), "img": "File:Via appia.jpg", "zoom": [1.1, 1.0], "chip": {"text": "La via Appia: i crocifissi da Capua a Roma", "cue": C(s, "Appia,")}},
    ],
    closing=closing(s, "stessa", "E tu, ci", chip="Viale Spartaco, a meno di tre chilometri dall'Appia"),
    sfx=[sfx("arena", C(s, "gladiatori"), -16, 0.0, dur=4.0, fade_out=1.5), sfx("battle", C(s, "esercito"), -17, 0.0, dur=4.0, fade_out=1.5)],
    music="antica_3",
)

# ---------------------------------------------------------------- Garbatella 1 · piazza Benedetto Brin
s = "garbatella"
V3[s] = dict(
    zone="Garbatella", subs_from=C(s, "La posò"),
    hook3={"img": "File:Garbatella 01633.JPG", "zoom": (1.0, 1.06), "dark": 0.30},
    scenes=[
        plaque(s, "pietra.", "Garbatella · Municipio VIII"),
        {"type": "print", "cue": C(s, "Torinese"), "img": "File:Benedetto Brin, ministro della marina.jpg", "namecard": {"title": "Benedetto Brin", "sub": "ingegnere navale · 1833–1898", "cue": C(s, "ingegnere")}},
        {"type": "print", "cue": C(s, "Progettò"), "img": "File:Caio Duilio - The British Navy, Volume I - 1882.png", "chip": {"text": "La Duilio in un libro inglese del 1882", "cue": C(s, "Duilio")}},
        {"type": "print", "cue": C(s, "armate"), "img": "File:Sparo del cannone da 100 sulla corazzata “Italia” (xilografia).jpg", "chip": {"text": "Lo sparo del cannone da cento tonnellate", "cue": C(s, "cannoni")}},
        {"type": "photo", "cue": C(s, "Poi fu"), "img": "File:'Italia,' first class ironclad of the Italian Navy LCCN2003672917 cropped.jpg", "chip": {"text": "La corazzata Italia, con lo scafo d'acciaio", "cue": C(s, "scafo")}},
        {"type": "photo", "cue": C(s, "E volle"), "img": "File:Orneore metelli, le acciaierie di terni, anni 1922-1938 ca., 02 m.jpg", "chip": {"text": "Le acciaierie di Terni, dipinte da Orneore Metelli", "cue": C(s, "Terni,")}},
        {"type": "photo", "cue": C(s, "Fu ministro"), "img": "File:Busto di Benedetto Brin, vista frontale intera, Livorno, 2022, 02.jpg", "credit": "Foto Marcxosm · CC BY 4.0", "zoom": [1.1, 1.02], "from": [0.5, 0.3],
         "chip": {"text": "Ministro della Marina e degli Esteri", "cue": C(s, "ministro")}},
        {"type": "photo", "cue": C(s, "La Garbatella nacque"), "img": "File:Garbatella - piazza sant Eurosia 01648.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "chip": {"text": "Garbatella, piazza Sant'Eurosia", "cue": C(s, "porto")}},
    ],
    closing=closing(s, "E tu, qual", "E tu, qual", img="File:Garbatella 1.JPG", zoom=(1.1, 1.0)),
    sfx=[sfx("cannon", C(s, "cannoni"), -14, 0.0)],
    music="otto_4",
)

# ---------------------------------------------------------------- Garbatella 2 · via Francesco Antonio Pigafetta
s = "garbatella_2"
V3[s] = dict(
    zone="Garbatella", subs_from=C(s, "È via"),
    hook3={"img": "File:Ortelius - Maris Pacifici 1589.jpg", "zoom": (1.0, 1.07), "from": (0.62, 0.5), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Garbatella, verso l'Ostiense · Municipio VIII"),
        {"type": "photo", "cue": C(s, "Nasce a Vicenza"), "img": "File:Antonio Pigafetta - panoramio.jpg", "namecard": {"title": "Antonio Pigafetta", "sub": "navigatore · 1492 circa–1531 circa", "cue": C(s, "Vicenza")}},
        {"type": "print", "cue": C(s, "Nel 1519"), "img": "File:Ferdinand Magellanus, PA04551.jpg", "namecard": {"title": "Ferdinando Magellano", "sub": "capo della spedizione", "cue": C(s, "Magellano,")}},
        {"type": "print", "cue": C(s, "annota"), "img": "File:Antonio Pigafetta Magellanstraße.jpg", "chip": {"text": "Dal suo racconto: lo stretto di Magellano", "cue": C(s, "giorno per")}},
        {"type": "date", "cue": C(s, "Magellano viene"), "big": "1521", "small": ["Magellano muore", "nelle Filippine"]},
        {"type": "photo", "cue": C(s, "Nel 1522"), "img": "File:Ortelius - Maris Pacifici 1589.jpg", "zoom": [1.1, 1.0], "chip": {"text": "La Victoria, nella carta di Ortelius (1589)", "cue": C(s, "Victoria,")}},
        {"type": "print", "cue": C(s, "è il primo"), "img": "File:Primera vuelta al mundo, 1519-1522.jpg", "credit": "Centro Nacional de Información Geográfica · CC BY 4.0", "zoom": [1.0, 1.06],
         "chip": {"text": "1519-1522 · il primo giro del mondo", "cue": C(s, "giro")}},
        {"type": "date", "cue": C(s, "scoprono"), "big": "UN GIORNO", "small": ["sparito dal calendario"]},
        {"type": "photo", "cue": C(s, "è indietro"), "img": "File:Antonio Pigafetta - panoramio.jpg", "zoom": [1.0, 1.1], "chip": {"text": "Il suo diario era esatto", "cue": C(s, "diario")}},
        {"type": "print", "cue": C(s, "girando"), "img": "File:Primera vuelta al mundo, 1519-1522.jpg", "zoom": [1.18, 1.08], "chip": {"text": "Verso occidente: un giorno in meno", "cue": C(s, "occidente,")}},
    ],
    closing=closing(s, "E tu, in", "E tu, in", img="File:Garbatella piazza.jpg", zoom=(1.1, 1.0)),
    sfx=[sfx("quill", C(s, "annota"), -13, 0.0), sfx("ship", C(s, "Victoria,"), -16, -0.3, dur=4.5, fade_out=1.5)],
    music="rinasc_2",
)

# ---------------------------------------------------------------- Torrino 1 · viale Beato Battista Spagnoli
s = "torrino"
V3[s] = dict(
    zone="Torrino", subs_from=C(s, "È viale"),
    hook3={"img": "File:Love's Labour's Lost, 1598.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.4), "dark": 0.28},
    scenes=[
        plaque(s, "È viale", "Torrino · Municipio IX"),
        {"type": "print", "cue": C(s, "Battista Spagnoli, detto"), "img": "File:Baptista Mantuanus Carmelita, PA09162 (cropped).jpg", "namecard": {"title": "Battista Spagnoli", "sub": "il Mantovano · 1448–1516", "cue": C(s, "Mantovano,")}},
        {"type": "photo", "cue": C(s, "nasce a Mantova"), "img": "File:Andrea Mantegna, Camera degli Sposi, 1465-74, parete della Corte.jpg", "credit": "Andrea Mantegna · pubblico dominio",
         "chip": {"text": "Mantova: la corte dei Gonzaga, dipinta da Mantegna", "cue": C(s, "nasce a Mantova")}},
        {"type": "coin", "cue": C(s, "nel 1513"), "img": "File:Mea, medaglia di battista spagnoli, beato, teologo e poeta carmelitano, 1500-15 ca. 01.jpg", "circle": None, "chip": {"text": "1513 · alla guida dei carmelitani", "cue": C(s, "ordine.")}},
        {"type": "date", "cue": C(s, "cinquantamila"), "big": "50.000", "small": ["versi in latino"]},
        {"type": "photo", "cue": C(s, "Lutero"), "img": "File:Martin Luther as an Augustinian Monk MET DP102205.jpg", "chip": {"text": "Martin Lutero, inciso da Cranach", "cue": C(s, "Lutero")}},
        {"type": "photo", "cue": C(s, "ed Erasmo"), "img": "File:Erasmus of Rotterdam MET DP102202.jpg", "chip": {"text": "Erasmo da Rotterdam, inciso da Dürer", "cue": C(s, "Erasmo")}},
        {"type": "print", "cue": C(s, "E in Pene"), "img": "File:Love's Labour's Lost, 1598.jpg", "chip": {"text": "Pene d'amor perdute, atto IV, scena 2", "cue": C(s, "Shakespeare cita")}},
        {"type": "print", "cue": C(s, "attribuendolo"), "img": "File:First-page-first-folio-love's-labors-lost.jpg", "credit": "Shakespeare, First Folio, 1623 · CC BY-SA 4.0", "zoom": [1.0, 1.06],
         "chip": {"text": "«Old Mantuan», il vecchio Mantovano", "cue": C(s, "attribuendolo")}},
        {"type": "photo", "cue": C(s, "Diversi lettori"), "img": "File:Virgil mosaic in the Bardo National Museum (Tunis) (12241228546).jpg", "chip": {"text": "Virgilio, l'altro Mantovano, in un mosaico romano", "cue": C(s, "Virgilio,")}},
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("quill", C(s, "versi"), -13, 0.0)],
    music="rinasc_2",
)

# ---------------------------------------------------------------- Torrino 2 · via Sant'Andrea Corsini (riscritta: un solo filo)
s = "torrino_2"
V3[s] = dict(
    zone="Torrino", subs_from=C(s, "È via"),
    hook3={"img": "File:Luca giordano, sant'Andrea Corsini assunto in paradiso, 1682, 02.JPG", "zoom": (1.0, 1.06), "from": (0.5, 0.4), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Torrino · Municipio IX"),
        {"type": "print", "cue": C(s, "Andrea nasce"), "img": "File:Guido Reni (1575-1642) - Sint Andreas Corsini (1639) - Bologna Pinacoteca Nazionale - 26-04-2010 11-08-32.jpg",
         "namecard": {"title": "Andrea Corsini", "sub": "ritratto di Guido Reni, 1639", "cue": C(s, "Firenze")}},
        {"type": "date", "cue": C(s, "da giovane"), "big": "SCAPESTRATO", "small": ["da ragazzo"]},
        {"type": "photo", "cue": C(s, "Poi cambia"), "img": "File:Cappella Corsini in Santa Maria del Carmine a Firenze.jpg", "chip": {"text": "Santa Maria del Carmine, Firenze: la chiesa dei carmelitani", "cue": C(s, "carmelitano.")}},
        {"type": "print", "cue": C(s, "Nel 1349"), "img": "File:Fiesole Cattedrale di San Romolo.jpg", "chip": {"text": "1349 · vescovo di Fiesole, controvoglia", "cue": C(s, "vuole.")}},
        {"type": "photo", "cue": C(s, "Secondo"), "img": "File:S.m. del carmine, int., cappella corsini, g.b. foggini, apparizione di maria a s.andrea corsini.JPG", "chip": {"text": "La Madonna appare ad Andrea", "cue": C(s, "appare")}},
        {"type": "date", "cue": C(s, "Poi il papa"), "big": "BOLOGNA", "small": ["a mettere pace", "tra le fazioni"]},
        {"type": "photo", "cue": C(s, "fazioni"), "img": "File:Due Torri - Bologna.jpg", "credit": "Foto Vanni Lazzari · CC BY-SA 4.0", "zoom": [1.0, 1.08], "chip": {"text": "Bologna", "cue": C(s, "fazioni")}},
        {"type": "photo", "cue": C(s, "Il ragazzo"), "img": "File:Luca giordano, sant'Andrea Corsini assunto in paradiso, 1682, 02.JPG", "zoom": [1.1, 1.0], "chip": {"text": "Andrea Corsini in gloria, dipinto da Luca Giordano", "cue": C(s, "paciere.")}},
        {"type": "photo", "cue": C(s, "Si ammala"), "img": "File:Fiesole Cattedrale di San Romolo.jpg", "zoom": [1.12, 1.0], "chip": {"text": "Fiesole, 6 gennaio 1374", "cue": C(s, "Epifania")}},
    ],
    closing=closing(s, "E tu, al", "E tu, al"),
    sfx=[sfx("bells_toll", C(s, "Epifania"), -17, 0.0, dur=4.0, fade_out=1.5)],
    music="medievale_b",
)

# ---------------------------------------------------------------- Ostia 2 · piazza Giuliano della Rovere
s = "ostia_2"
V3[s] = dict(
    zone="Ostia", subs_from=C(s, "È piazza"),
    hook3={"img": "File:Castello di Giulio II Ostia Antica.jpg", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È piazza", "Lido di Ostia · Municipio X"),
        {"type": "photo", "cue": C(s, "Nasce in Liguria"), "img": "File:Melozzo da Forlì 001.jpg", "namecard": {"title": "Giuliano della Rovere", "sub": "papa Giulio II · 1443–1513", "cue": C(s, "Liguria")}},
        {"type": "photo", "cue": C(s, "Nel 1483"), "img": "File:Castello di Giulio II Ostia Antica.jpg", "zoom": [1.1, 1.0], "chip": {"text": "1483 · il castello di Ostia", "cue": C(s, "castello")}},
        {"type": "photo", "cue": C(s, "Anni dopo"), "img": "File:Ostia antica, castello di giulio II, stemma 05 della rovere.JPG", "chip": {"text": "La quercia dei Della Rovere, sul castello", "cue": C(s, "rifugio.")}},
        {"type": "print", "cue": C(s, "Nel 1503"), "img": "File:Raffaello Sanzio - Ritratto di Papa Giulio II (National Gallery, London).jpg", "namecard": {"title": "Giulio II", "sub": "ritratto di Raffaello", "cue": C(s, "Giulio")}},
        {"type": "photo", "cue": C(s, "Chiama"), "img": "File:Sistine Chapel Ceiling by Michelangelo (48466104216).jpg", "chip": {"text": "La volta della Cappella Sistina, di Michelangelo", "cue": C(s, "Michelangelo")}},
        {"type": "photo", "cue": C(s, "Il suo castello"), "img": "File:Rocca di Ostia.jpg", "chip": {"text": "Il castello di Ostia Antica", "cue": C(s, "destino")}},
        {"type": "photo", "cue": C(s, "una piena"), "file": f"{ROOT}/data/maps/ostia_2_tevere.png", "credit": OSM, "zoom": [1.25, 1.3], "from": [0.45, 0.62], "to": [0.45, 0.64],
         "chip": {"text": "1557 · la piena sposta il Tevere, lontano dal castello", "cue": C(s, "Tevere,")}},
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Castello di Giulio II ad Ostia Antica ( Roma).jpg", zoom=(1.1, 1.0), chip="Il castello di Ostia Antica"),
    sfx=[sfx("gate_reverb", C(s, "rifugio."), -16, 0.0), sfx("flood", C(s, "piena"), -16, -0.2, dur=4.0, fade_out=1.5)],
    music="rinasc_4",
)

# ---------------------------------------------------------------- Marconi 1 · via Oderisi da Gubbio
s = "marconi"
V3[s] = dict(
    zone="Marconi", subs_from=C(s, "È via"),
    hook3={"img": "File:Houghton Library Inc 4877 (B), y i verso.png", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Marconi · Municipio XI"),
        {"type": "photo", "cue": C(s, "Un miniatore"), "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 7, 02.jpg", "chip": {"text": "Miniature bolognesi del Duecento", "cue": C(s, "pagine")}},
        {"type": "print", "cue": C(s, "Nasce a Gubbio"), "img": "File:Gubbio palazzo dei Consoli xilografia.jpg", "chip": {"text": "Gubbio, la sua città", "cue": C(s, "Gubbio")}},
        {"type": "print", "cue": C(s, "Dante lo"), "img": "File:Houghton Library Inc 4877 (B), y i verso.png", "zoom": [1.1, 1.0], "chip": {"text": "«Oderisi miniatore» tra i superbi, in un'incisione del Quattrocento", "cue": C(s, "superbi,")}},
        {"type": "print", "cue": C(s, "Ma Oderisi"), "img": "File:Attilio Razzolini - La Divina Commedia, 1902, 048 - Purgatorio Canto XI.jpg", "chip": {"text": "Purgatorio, canto XI", "cue": C(s, "umile,")}},
        {"type": "date", "cue": C(s, "e che la"), "big": "LA GLORIA", "small": ["passa in fretta"]},
        {"type": "photo", "cue": C(s, "«Credette"), "img": "File:Cimabue 032.jpg", "chip": {"text": "Cimabue", "cue": C(s, "Cimabue")}},
        {"type": "photo", "cue": C(s, "e ora ha"), "img": "File:Madonna di Ognissanti by Giotto.jpg", "chip": {"text": "Giotto", "cue": C(s, "Giotto")}},
        {"type": "photo", "cue": C(s, "In questa via"), "file": f"{ROOT}/data/maps/marconi.png", "credit": OSM, "zoom": [1.22, 1.3], "chip": {"text": "Qui, al numero 18, visse Mario Brega", "cue": C(s, "numero")}},
    ],
    closing=closing(s, "dal 2023", "E tu, ti", img="File:Drinking fountain in Via Oderisi da Gubbio, Rome, Italy.jpg", credit="Foto Dieterdreist · CC BY 4.0", zoom=(1.1, 1.0),
                    chip="Via Oderisi da Gubbio, oggi"),
    sfx=[sfx("quill", C(s, "decorava"), -13, 0.0)],
    music="medievale_b",
)

# ---------------------------------------------------------------- Marconi 2 · via Bartolomeo Cristofori
s = "marconi_2"
V3[s] = dict(
    zone="Marconi", subs_from=C(s, "È via"),
    hook3={"img": "File:Piano action model Kraków.jpg", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Marconi · Municipio XI"),
        {"type": "photo", "cue": C(s, "Nasce a Padova"), "img": "File:Bartolomeo cristofori, clavicembalo d'ebano, ante 1700.jpg", "chip": {"text": "Un suo clavicembalo, prima del 1700", "cue": C(s, "clavicembali.")}},
        {"type": "print", "cue": C(s, "il principe"), "img": "File:Antonio franchi, ritratto del gran principe ferdinando, 1690-95 ca..JPG", "namecard": {"title": "Ferdinando de' Medici", "sub": "il gran principe", "cue": C(s, "Ferdinando")}},
        {"type": "photo", "cue": C(s, "E gli chiede"), "img": "File:Bartolomeo cristofori, clavicembalo d'ebano, ante 1700.jpg", "zoom": [1.12, 1.0], "chip": {"text": "Il clavicembalo pizzica le corde", "cue": C(s, "pizzichi")}},
        {"type": "photo", "cue": C(s, "Cristofori inventa"), "img": "File:Piano action model Kraków.jpg", "zoom": [1.1, 1.0], "chip": {"text": "La meccanica a martelletti", "cue": C(s, "martelletti:")}},
        {"type": "print", "cue": C(s, "Nel suo"), "img": "File:Bartolomeo Cristofori.jpg", "chip": {"text": "In mano, il disegno della meccanica", "cue": C(s, "disegno")}},
        {"type": "photo", "cue": C(s, "Dei suoi"), "img": "File:Grand Piano MET DP300906.jpg", "zoom": [1.04, 1.12], "chip": {"text": "Il fortepiano del 1720, a New York", "cue": C(s, "tre,")}},
        {"type": "photo", "cue": C(s, "del 1722,"), "img": "File:Piano forte Cristofori 1722.JPG", "chip": {"text": "Il fortepiano del 1722, al Museo degli strumenti musicali di Roma", "cue": C(s, "Museo")}},
    ],
    closing=closing(s, "E tu, da", "E tu, da"),
    sfx=[sfx("harpsichord", C(s, "clavicembali."), -16, 0.0)],
    music="rinasc_1",
)

# ---------------------------------------------------------------- Primavalle 2 · via Giuseppe Mezzofanti
s = "primavalle_2"
V3[s] = dict(
    zone="Primavalle", subs_from=C(s, "È via"),
    hook3={"img": "File:Complutensian Polyglot Bible, open face.jpg", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Primavalle · Municipio XIV"),
        {"type": "print", "cue": C(s, "Nasce a Bologna"), "img": "File:Bust of Cardinal Mezzofanti in the University Library of Bologna.jpg", "namecard": {"title": "Giuseppe Mezzofanti", "sub": "cardinale e poliglotta · 1774–1849", "cue": C(s, "Bologna")}},
        {"type": "photo", "cue": C(s, "A scuola"), "img": "File:Archiginnasio di Bologna e cortile1.jpg", "chip": {"text": "Bologna, dove studiò", "cue": C(s, "gesuiti")}},
        {"type": "date", "cue": C(s, "e alcune"), "big": "SVEDESE", "small": ["tedesco, spagnolo", "e lingue dei nativi d'America"]},
        {"type": "photo", "cue": C(s, "Diventa prete"), "img": "File:Complutensian Polyglot Bible, open face.jpg", "zoom": [1.1, 1.0], "chip": {"text": "Ebraico, greco e latino, fianco a fianco", "cue": C(s, "greco.")}},
        {"type": "date", "cue": C(s, "Il cinese"), "big": "4 MESI", "small": ["per il cinese"]},
        {"type": "photo", "cue": C(s, "Lord Byron"), "img": "File:George Gordon Byron, 6th Baron Byron by Richard Westall (2).jpg", "chip": {"text": "Lord Byron: «un mostro delle lingue»", "cue": C(s, "mostro")}},
        {"type": "date", "cue": C(s, "ne parla"), "big": "38 + 40", "small": ["lingue"]},
        {"type": "print", "cue": C(s, "e altre"), "img": "File:Bust of Cardinal Mezzofanti in the University Library of Bologna.jpg", "zoom": [1.14, 1.04], "chip": {"text": "Senza mai uscire dall'Italia", "cue": C(s, "senza mai")}},
        {"type": "photo", "cue": C(s, "Nel 1838"), "img": "File:Roma. Biblioteca Vaticana - Anderson. LCCN91783868.jpg", "chip": {"text": "1838 · cardinale", "cue": C(s, "cardinale.")}},
    ],
    closing=closing(s, "E tu, quante", "E tu, quante", img="File:Quartiere XXVII Primavalle, Roma, Italy - panoramio - Laci30 (12).jpg", zoom=(1.1, 1.0)),
    sfx=[sfx("babel", C(s, "settantotto"), -18, 0.0, dur=3.0, fade_out=1.0)],
    music="otto_1",
)


def credit_line(c):
    """«Foto Lalupa · CC BY-SA 3.0» -> «Lalupa (CC BY-SA 3.0)»; «G. B. Piranesi, 1774 · pubblico dominio» -> «G. B. Piranesi, 1774»."""
    if not c:
        return ""
    if c == OSM:
        return "mappa © OpenStreetMap"
    parts = [p.strip() for p in c.split("·")]
    who, lic = parts[0], (parts[-1] if len(parts) > 1 else "")
    m = re.search(r"foto ([^,]+), (CC [^,]+|pubblico dominio)$", c)
    if m:
        who, lic = m.group(1), m.group(2)
    who = re.sub(r"^Foto ", "", who)
    return who if lic in ("", "pubblico dominio") else f"{who} ({lic})"


DISPLAY = {"centocelle_2": [["Innocenzo", "Decimo", "X"]], "torreangela_2": [["Niccolò", "Quarto", "IV"]],
           "ostia_2": [["Sisto", "Quarto,", "IV,"], ["Giulio", "Secondo.", "II."]]}


def make(EP):
    """Applica il formato 3 alle puntate elencate in V3; i crediti mancanti si prendono dalle puntate precedenti."""
    known = {}
    for e in EP.values():
        for sp in [e.get("opening", {}), e.get("closing", {})] + e.get("scenes", []):
            if sp.get("img") and sp.get("credit"):
                known.setdefault(sp["img"], sp["credit"])
    for v in V3.values():                       # e le immagini nuove già accreditate in un'altra scena del formato 3
        for sp in [v.get("hook3", {}), v.get("closing", {})] + v.get("scenes", []):
            if sp.get("img") and sp.get("credit"):
                known.setdefault(sp["img"], sp["credit"])
    out = {}
    for slug, v in V3.items():
        e = dict(EP[slug])
        e.update({k: v[k] for k in v if k not in ("zone",)})
        e["format"] = 3
        if slug in DISPLAY:
            e["display"] = DISPLAY[slug]
        e["narration"] = T3[slug]
        e["music_auto"] = AUTO
        e["hook3"] = dict(v["hook3"], zone=v["zone"], text=HOOK[slug])
        old_maps = [x for x in EP[slug].get("scenes", []) if x.get("type") == "map"]
        e["scenes"] = [dict(old_maps[0], cue=sp["cue"]) if sp.get("type") == "map" and len(sp) == 2 and old_maps else sp for sp in e["scenes"]]
        used = []
        for sp in [e["hook3"]] + e["scenes"] + [e["closing"]]:
            if sp.get("img") and not sp.get("credit"):
                sp["credit"] = known.get(sp["img"], "")
                if not sp["credit"]:
                    raise SystemExit(f"{slug}: manca il credito di {sp['img']}")
            if sp.get("type") == "coin" and sp.get("circle") is None:
                sp["type"] = "print"      # le monete già incorniciate: stampa, senza ritaglio circolare
                sp.pop("circle", None)
            cl = credit_line(sp.get("credit", ""))
            if cl and cl not in used:
                used.append(cl)
        e["credits_short"] = "; ".join(used) + "."
        e["fonti"] = FONTI.get(slug, "")
        out[slug] = e
    return out


# ---------------------------------------------------------------- le tre seconde puntate mancanti (stesse persone, formato 3)
s = "monteverde_2"
V3[s] = dict(
    zone="Monteverde", subs_from=C(s, "È via"),
    hook3={"img": "File:Jenner cartoon from 1802.jpg", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Monteverde · Municipio XII"),
        {"type": "print", "cue": C(s, "Edward Jenner è"), "img": "File:Edward Jenner (par Fontaine).jpg", "namecard": {"title": "Edward Jenner", "sub": "medico · 1749–1823", "cue": C(s, "medico")}},
        {"type": "date", "cue": C(s, "è il vaiolo"), "big": "VAIOLO", "small": ["il nemico da battere"]},
        {"type": "photo", "cue": C(s, "Jenner nota"), "img": "File:A physician inspects the growth of cowpox on a milking maid's hand. Wellcome V0011690.jpg", "chip": {"text": "Il vaiolo bovino, sulla mano di chi munge", "cue": C(s, "bovino,")}},
        {"type": "photo", "cue": C(s, "Nel 1796"), "img": "File:The hand of Sarah Nelmes infected with the cowpox. Wellcome L0043483.jpg", "chip": {"text": "1796 · la mano di Sarah Nelmes, contagiata da una mucca", "cue": C(s, "pus")}},
        {"type": "photo", "cue": C(s, "James Phipps"), "img": "File:Jenner phipps 01 (cropped).jpg", "chip": {"text": "James Phipps, nove anni", "cue": C(s, "giardiniere.")}},
        {"type": "print", "cue": C(s, "Poi espone"), "img": "File:Edward Jenner. Pastel by John Raphael Smith. Wellcome L0026138.jpg", "chip": {"text": "Il bambino non si ammala", "cue": C(s, "ammala.")}},
        {"type": "print", "cue": C(s, "È la vaccinazione"), "img": "File:Jenner cartoon from 1802.jpg", "zoom": [1.1, 1.0], "chip": {"text": "1802 · la satira di Gillray sui vaccinati", "cue": C(s, "vaccinazione.")}},
        {"type": "print", "cue": C(s, "In pochi"), "img": "File:Vaccinations-Attest Schutzblattern 1828.jpg", "chip": {"text": "Un certificato di vaccinazione del 1828", "cue": C(s, "obbligatoria")}},
    ],
    closing=closing(s, "E tu, per", "E tu, per"),
    sfx=[sfx("cows", C(s, "mungitori"), -17, 0.0, dur=3.5, fade_out=1.2)],
    music="otto_4",
)

s = "aurelio_2"
V3[s] = dict(
    zone="Aurelio", subs_from=C(s, "È via"),
    hook3={"img": "File:La Malibran en Desdémone - François Bouchot.JPG", "zoom": (1.0, 1.06), "from": (0.5, 0.35), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Aurelio · Municipio XIII"),
        {"type": "print", "cue": C(s, "Maria Malibran nasce"), "img": "File:Portrait de Maria Malibran (Scheffer).jpg", "namecard": {"title": "Maria Malibran", "sub": "cantante · 1808–1836", "cue": C(s, "Parigi")}},
        {"type": "print", "cue": C(s, "Ha una"), "img": "File:La Malibran en Desdémone - François Bouchot.JPG", "zoom": [1.1, 1.0], "chip": {"text": "Più di tre ottave: qui è Desdemona, nell'Otello", "cue": C(s, "ottave,")}},
        {"type": "date", "cue": C(s, "In una"), "big": "NEW YORK", "small": ["1825-1826"]},
        {"type": "print", "cue": C(s, "conosce"), "img": "File:City Hall Park (Manhattan), looking northeast.jpeg", "credit": "George Hayward · pubblico dominio", "zoom": [1.0, 1.08],
         "chip": {"text": "New York negli anni Venti dell'Ottocento", "cue": C(s, "conosce")}},
        {"type": "print", "cue": C(s, "e lo sposa"), "img": "File:Portrait de Maria Malibran (Scheffer).jpg", "zoom": [1.1, 1.0], "chip": {"text": "Malibran: il cognome del marito", "cue": C(s, "cognome")}},
        {"type": "photo", "cue": C(s, "A Venezia"), "img": "File:Teatro La Fenice (Venice) - Facade.jpg", "chip": {"text": "Venezia · il Teatro La Fenice", "cue": C(s, "Fenice")}},
        {"type": "print", "cue": C(s, "Nel luglio"), "img": "File:Maria Malibran - buste - Guillaume Geefs - btv1b525259700 (1 of 5).jpg", "chip": {"text": "Luglio 1836 · la caduta da cavallo", "cue": C(s, "cavallo.")}},
        {"type": "print", "cue": C(s, "muore a Manchester"), "img": "File:Autoportrait, JC 95.29.jpg", "credit": "Maria Malibran, autoritratto · CC0", "zoom": [1.3, 1.36], "from": [0.5, 0.42],
         "chip": {"text": "Settembre 1836 · muore a Manchester, a 28 anni", "cue": C(s, "Manchester")}},
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Malibran Maria-Cantante-XIII Municipio-Rm-Lazio-Capasso.jpg", credit="Foto Livia Capasso · CC BY-SA 4.0",
                    zoom=(1.1, 1.0), chip="La targa di via Maria Malibran"),
    sfx=[sfx("applause", C(s, "Fenice"), -18, 0.3, dur=3.0, fade_out=1.2), sfx("horse", C(s, "cavallo."), -16, -0.2)],
    music="otto_3",
)

s = "cassia_2"
V3[s] = dict(
    zone="Ponte Milvio", subs_from=C(s, "È via"),
    hook3={"img": "File:Battaglia del lago Trasimeno (Galleria delle carte geografiche).jpg", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Ponte Milvio · Municipio XV"),
        {"type": "photo", "cue": C(s, "Flaminia viene"), "img": "File:Via Flaminia, Italy (44136840285).jpg", "chip": {"text": "L'antica via Flaminia", "cue": C(s, "Gaio")}},
        {"type": "print", "cue": C(s, "l'uomo del"), "img": "File:Cicero Denounces Catiline in the Roman Senate by Cesare Maccari - 4.jpg", "credit": "Cesare Maccari, 1889 · pubblico dominio", "zoom": [1.0, 1.08],
         "chip": {"text": "Il Senato romano, in un affresco di Maccari", "cue": C(s, "Senato.")}},
        {"type": "photo", "cue": C(s, "Nel 220"), "img": "File:RomaViaFlaminiaArcoMalborghetto4.jpg", "chip": {"text": "220 a.C. · nasce la via Flaminia", "cue": C(s, "avvia")}},
        {"type": "photo", "cue": C(s, "da Roma,"), "img": "File:Ponte Milvio HD.jpg", "chip": {"text": "Da Roma, per Ponte Milvio, fino a Rimini", "cue": C(s, "Rimini.")}},
        {"type": "print", "cue": C(s, "Nel 217"), "img": "File:Hannibal Barca bust from Capua photo.jpg", "namecard": {"title": "Annibale", "sub": "busto da Capua", "cue": C(s, "Annibale")}},
        {"type": "date", "cue": C(s, "parte di"), "big": "217 a.C.", "small": ["parte di nascosto"]},
        {"type": "photo", "cue": C(s, "Ma al lago"), "img": "File:Lago Trasimeno visto da Tuoro sul Trasimeno.jpg", "chip": {"text": "Il lago Trasimeno", "cue": C(s, "Trasimeno,")}},
        {"type": "print", "cue": C(s, "i Romani cadono"), "img": "File:Battaglia del lago Trasimeno (Galleria delle carte geografiche).jpg", "zoom": [1.1, 1.0], "chip": {"text": "La battaglia del Trasimeno, Galleria delle carte geografiche", "cue": C(s, "imboscata,")}},
    ],
    closing=closing(s, "la sua strada", "E tu, che", img="File:Ponte Milvio Roma DSC00400.JPG", zoom=(1.1, 1.0), chip="Ponte Milvio, oggi"),
    sfx=[sfx("battle", C(s, "imboscata,"), -17, -0.2, dur=4.0, fade_out=1.5)],
    music="antica_1",
)
```

## v3/package_v3.py

```python
#!/usr/bin/env python3
"""Materiali del formato 3 di «Chi era?» nel magazzino comune (repository QuartieriNews/da-vicino-materiali).

  python3 v3/package_v3.py slug1 slug2 ...

Per ogni puntata: la voce nuova (voci/, «-v3»), la mappa della via disegnata dal codice con i dati OpenStreetMap (immagini/),
e le immagini di Commons usate per la prima volta (immagini/), con le righe del catalogo-chi-era.csv di ogni cartella.
Musiche ed effetti sono riusati (già nel magazzino). Si ferma se un nome esiste già con un contenuto diverso.
"""
import csv, hashlib, json, os, re, shutil, subprocess, sys, unicodedata

ROOT = "/home/claude/davicino"
DEST = "/home/claude/da-vicino-materiali"
DATE = "2026-11-12"
sys.path.insert(0, f"{ROOT}/scripts")
import build_materials as bm  # noqa: E402

PERSON = {"prati": "cola-di-rienzo", "prati_2": "pietro-della-valle", "montesacro_2": "jacopo-sannazaro", "pietralata": "galla-placidia",
          "pietralata_2": "mozart", "centocelle_2": "domenico-panaroli", "torreangela": "amico-aspertini", "torreangela_2": "jacopo-torriti",
          "cinecitta_2": "spartaco", "garbatella": "benedetto-brin", "garbatella_2": "antonio-pigafetta", "torrino": "battista-spagnoli",
          "torrino_2": "andrea-corsini", "ostia_2": "giuliano-della-rovere", "marconi": "oderisi-da-gubbio", "marconi_2": "bartolomeo-cristofori",
          "primavalle_2": "giuseppe-mezzofanti", "monteverde_2": "edward-jenner", "aurelio_2": "maria-malibran", "cassia_2": "gaio-flaminio",
          # terze e quarte puntate (12 novembre)
          "trieste_3": "priscilla", "trieste_4": "costantina", "prati_3": "crescenzio", "prati_4": "cavour", "montesacro_3": "sacco-pastore",
          "montesacro_4": "pier-carlo-talenti", "pietralata_3": "scipione-rebiba", "pietralata_4": "casal-de-pazzi", "centocelle_3": "gordiani",
          "centocelle_4": "san-marcellino", "torreangela_3": "tor-bella-monaca", "torreangela_4": "duilio-cambellotti", "cinecitta_3": "appio-claudio",
          "cinecitta_4": "torre-del-fiscale", "garbatella_3": "sant-adautto", "garbatella_4": "alvaro-amici", "torrino_3": "guglielmo-marconi",
          "torrino_4": "enrico-mattei", "ostia_3": "paolo-orlando", "ostia_4": "santa-monica", "aurelio_3": "pio-v",
          "marconi_3": "quirino-majorana", "marconi_4": "santa-passera", "monteverde_3": "camillo-de-lellis", "monteverde_4": "francesco-daverio",
          "aurelio_4": "pio-xi", "primavalle_3": "pietro-bembo", "primavalle_4": "sacchetti", "cassia_3": "livia", "cassia_4": "fausta"}


def slug(s, n=60):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:n].rstrip("-")


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def put(src, folder, name, convert=None):
    dst, tmp = f"{DEST}/{folder}/{name}", f"{DEST}/{folder}/.tmp-{name}"
    if convert:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, *convert, tmp], check=True)
    else:
        shutil.copyfile(src, tmp)
    if os.path.exists(dst) and md5(dst) != md5(tmp):
        os.remove(tmp)
        raise SystemExit(f"STOP: {folder}/{name} esiste già con un contenuto diverso")
    os.replace(tmp, dst)
    return dst


def add_rows(folder, header, rows):
    path = f"{DEST}/{folder}/catalogo-chi-era.csv"
    old = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            old[r["file"]] = r
    for r in rows:
        old[r["file"]] = r
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        for k in sorted(old):
            w.writerow({h: old[k].get(h, "") for h in header})


def repo_sources():
    """Le fonti (URL Commons) già nel catalogo immagini di tutte le rubriche."""
    seen = set()
    for fn in os.listdir(f"{DEST}/immagini"):
        if fn.startswith("catalogo-") and fn.endswith(".csv"):
            with open(f"{DEST}/immagini/{fn}", newline="", encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    seen.add(r.get("fonte", "").replace("%27", "'"))
    return seen


def main(slugs):
    db = json.load(open(f"{ROOT}/data/img/credits.json"))
    have = repo_sources()
    voc, img = [], []
    for s in slugs:
        e = bm.EP[s]
        q = e["account"].lower().replace(" ", "").replace("-salario", "").replace("à", "a")
        q = {"torreangela": "torreangela", "trieste": "trieste"}.get(q, q)
        # voce
        meta = json.load(open(f"{ROOT}/work/{s}/voice_meta.json"))
        name = f"chi-era-{q}-{PERSON[s]}-v3.mp3"
        put(f"{ROOT}/work/{s}/voice.wav", "voci", name, convert=["-ac", "1", "-b:a", "128k", "-f", "mp3"])
        voc.append({"file": name, "rubrica": "Chi era?", "puntata": f"{e['account']} · {e['street']['kind']} {e['street']['name']} (formato 3, {DATE})",
                    "voce": meta.get("voice", "Umbriel"), "modello": meta.get("model", "gemini-3.1-flash-tts-preview"), "data": DATE})
        # mappa
        mname = f"chi-era-{q}-mappa-{slug(e['street']['kind'] + ' ' + e['street']['name'])}.jpg"
        put(f"{ROOT}/data/maps/{s}.png", "immagini", mname, convert=["-q:v", "3"])
        img.append({"file": mname, "quartiere": e["account"], "soggetto": f"Mappa di {e['street']['kind'].lower()} {e['street']['name']} (via in oro), per la targa di Chi era?",
                    "fonte": "https://www.openstreetmap.org/copyright", "autore": "OpenStreetMap contributors (dati); disegno Quartieri News con il codice di Chi era?",
                    "licenza": "ODbL 1.0 (dati © OpenStreetMap contributors)"})
        # mappe in più disegnate per le scene (per esempio l'ingresso delle catacombe)
        for sp in [e["hook3"]] + e["scenes"] + [e["closing"]]:
            f = sp.get("file", "")
            if "/data/maps/" in f and os.path.basename(f) != f"{s}.png":
                xname = f"chi-era-{q}-mappa-{slug(os.path.basename(f)[:-4].replace('_', '-'))}.jpg"
                put(f, "immagini", xname, convert=["-q:v", "3"])
                img.append({"file": xname, "quartiere": e["account"], "soggetto": f"Mappa per una scena di Chi era? ({sp.get('chip', {}).get('text', '') if isinstance(sp.get('chip'), dict) else ''})",
                            "fonte": "https://www.openstreetmap.org/copyright", "autore": "OpenStreetMap contributors (dati); disegno Quartieri News con il codice di Chi era?",
                            "licenza": "ODbL 1.0 (dati © OpenStreetMap contributors)"})
        # immagini di Commons non ancora nel magazzino
        for sp in [e["hook3"]] + e["scenes"] + [e["closing"]]:
            t = sp.get("img")
            if not t or t not in db:
                continue
            url = "https://commons.wikimedia.org/wiki/" + t.replace(" ", "_")
            if url in have or url.replace("_", " ") in {x.replace("_", " ") for x in have}:
                continue
            rec = db[t]
            author, lic = rec.get("artist", ""), rec.get("license", "")
            if not author or author.lower() in ("sconosciuto", "unknown", "anonymous"):
                if re.search(r"public domain|pubblico dominio|cc0", lic, re.I):
                    author = "autore sconosciuto (opera in pubblico dominio)"
                else:
                    print("  fuori (autore non indicato):", t)
                    continue
            iname = f"chi-era-{q}-{slug(t[5:].rsplit('.', 1)[0])}.jpg"
            if os.path.exists(f"{DEST}/immagini/{iname}") and md5(f"{DEST}/immagini/{iname}") != md5(rec["path"]):
                # due titoli di Commons diversi che danno lo stesso nome (per esempio «PARCO … 1» e «PARCO …. 1»)
                iname = iname[:-4] + "-" + hashlib.md5(t.encode()).hexdigest()[:6] + ".jpg"
            put(rec["path"], "immagini", iname)
            img.append({"file": iname, "quartiere": e["account"], "soggetto": t[5:].rsplit(".", 1)[0] + " (Chi era?, formato 3)", "fonte": url, "autore": author, "licenza": lic})
            have.add(url)
    add_rows("voci", ["file", "rubrica", "puntata", "voce", "modello", "data"], voc)
    add_rows("immagini", ["file", "quartiere", "soggetto", "fonte", "autore", "licenza"], img)
    print(len(voc), "voci,", len(img), "immagini:", ", ".join(r["file"] for r in img))


if __name__ == "__main__":
    main(sys.argv[1:])
```

## v34/texts34.py

```python
# Chi era?, puntate 3 e 4 (formato 3, linee guida del 12 novembre 2026). Una via con un legame vero con il quartiere,
# un solo episodio con una sorpresa, domanda sul luogo in chiusura. Fatti presi dalle voci di Wikipedia in italiano salvate
# in data/wiki (citate in FONTI); la posizione delle vie da OpenStreetMap/Nominatim (data/zones.json).
T3 = {}
HOOK = {}      # testo dell'aggancio a schermo (righe)
ASK = {}       # domanda finale a schermo (righe); a voce è l'ultima frase del testo
FONTI = {}

# ---------------------------------------------------------------- Trieste-Salario
T3["trieste_3"] = ("Al Trieste, sotto una via, c'è una delle Madonne dipinte più antiche del mondo. È via di Priscilla. Ma chi era? "
    "Priscilla è una donna romana: forse la padrona del terreno, forse la fondatrice del cimitero che porta il suo nome. "
    "Un'iscrizione la lega agli Acilii, una famiglia di senatori. "
    "Dal secondo secolo, sotto i suoi campi, i cristiani scavano nel tufo tredici chilometri di gallerie: le catacombe di Priscilla, sulla via Salaria. "
    "Sulle pareti dipingono l'Adorazione dei Magi, Lazzaro che risorge, Daniele tra i leoni. "
    "E nel soffitto di una nicchia, nel terzo secolo, una Madonna seduta, con il Bambino sulle ginocchia, e un profeta che indica una stella. "
    "È una delle immagini della Natività più antiche che conosciamo. "
    "E tu, sei mai sceso nelle catacombe di Priscilla?")
HOOK["trieste_3"] = ["Sotto questa via,", "una delle Madonne più antiche"]
ASK["trieste_3"] = ["Sei mai sceso", "nelle catacombe di Priscilla?"]
FONTI["trieste_3"] = "Priscilla fondatrice o donatrice del terreno, iscrizione legata agli Acilii, scavo dal II secolo, 13 km di gallerie, affreschi, Madonna del III secolo con il profeta che indica la stella: voce Catacombe di Priscilla (data/wiki/priscilla_catac.json). Via di Priscilla presso le catacombe: voce Trieste (Roma) (data/wiki/q_trieste.json)."

T3["trieste_4"] = ("Al Trieste c'è la via di una principessa che è diventata santa per una leggenda. È via di Santa Costanza. Ma chi era? "
    "Si chiamava Costantina: figlia dell'imperatore Costantino. Sposa il cugino Annibaliano, che il padre nomina re dei re, ma resta presto vedova. "
    "Poi sposa il cesare Gallo, e muore nel 354, in viaggio, in Bitinia. "
    "Verso il 340 si era fatta costruire un mausoleo sulla Nomentana, accanto alla tomba di sant'Agnese: un edificio rotondo, con le volte coperte di mosaici. "
    "Poi nasce una leggenda: Costanza, malata senza speranza, sarebbe guarita pregando sulla tomba di Agnese. "
    "Così il suo mausoleo diventa una chiesa, Santa Costanza, e lei una santa. Il suo sarcofago di porfido, invece, oggi è ai Musei Vaticani. "
    "E tu, sei mai entrato in Santa Costanza?")
HOOK["trieste_4"] = ["Una principessa diventata santa", "per una leggenda"]
ASK["trieste_4"] = ["Sei mai entrato", "in Santa Costanza?"]
FONTI["trieste_4"] = "Figlia di Costantino, nozze con Annibaliano «re dei re» e con Gallo, morte in Bitinia nel 354, mausoleo del 340-345 presso la tomba di Agnese, leggenda della guarigione, venerazione come santa, sarcofago di porfido ai Musei Vaticani: voci Costantina (data/wiki/costantina.json) e Mausoleo di Santa Costanza (data/wiki/santacostanza.json)."

# ---------------------------------------------------------------- Prati
T3["prati_3"] = ("A Prati c'è la via di un uomo che si fece padrone di Roma, e finì assediato a Castel Sant'Angelo. È via Crescenzio. Ma chi era? "
    "Crescenzio è il capo dei nobili romani alla fine del decimo secolo. L'imperatore, Ottone Terzo, è ancora un bambino, e lui ne approfitta: "
    "si proclama patrizio dei Romani e governa la città come un sovrano. "
    "Quando l'imperatore, cresciuto, scende in Italia, Crescenzio si ribella e fa eleggere un antipapa. "
    "Nel 998 Ottone torna a Roma. L'antipapa scappa, Crescenzio si chiude dentro Castel Sant'Angelo. "
    "Resiste per settimane, ma ad aprile il castello cade: Crescenzio viene catturato e ucciso. "
    "La via che porta il suo nome finisce proprio lì, a due passi dal castello. "
    "E tu, sei mai salito in cima a Castel Sant'Angelo?")
HOOK["prati_3"] = ["Si fece padrone di Roma.", "Finì assediato in quel castello"]
ASK["prati_3"] = ["Sei mai salito in cima", "a Castel Sant'Angelo?"]
FONTI["prati_3"] = "Patricius Romanorum durante la minore età di Ottone III, rivolta e antipapa Giovanni XVI, ritorno di Ottone nel febbraio 998, assedio di Castel Sant'Angelo, espugnato a fine aprile, cattura e decapitazione: voce Crescenzio Nomentano (data/wiki/crescenzio.json). Via Crescenzio a Prati: OpenStreetMap."

T3["prati_4"] = ("A Prati c'è la piazza di un uomo che disse: Roma deve essere la capitale d'Italia. Ma non visse abbastanza per vederlo. È piazza Cavour. Ma chi era? "
    "Camillo Benso, conte di Cavour, nasce a Torino nel 1810. È lui a guidare il governo del Piemonte negli anni in cui nasce il Regno d'Italia. "
    "Il 25 marzo 1861 dice in Parlamento che la capitale deve essere Roma, che allora è ancora del papa. "
    "Due giorni dopo pronuncia il suo motto più famoso: libera Chiesa in libero Stato. "
    "Il 6 giugno 1861, a Torino, muore, ad appena cinquant'anni. "
    "A Roma la sua statua arriva molto dopo: la cominciano nel 1885 e la finiscono dieci anni più tardi, al centro di questa piazza, davanti al Palazzaccio. "
    "E tu, ti sei mai seduto nei giardini di piazza Cavour?")
HOOK["prati_4"] = ["Volle Roma capitale.", "Non fece in tempo a vederla"]
ASK["prati_4"] = ["Ti sei mai seduto", "nei giardini di piazza Cavour?"]
FONTI["prati_4"] = "Nascita a Torino nel 1810, morte a Torino il 6 giugno 1861, discorso del 25 marzo 1861 su Roma capitale, motto del 27 marzo: voce Camillo Benso, conte di Cavour (data/wiki/cavour.json). Monumento di Stefano Galletti iniziato nel 1885 e completato nel 1895, Palazzaccio sulla piazza: voce Piazza Cavour (Roma) (data/wiki/piazzacavour.json)."

# ---------------------------------------------------------------- Montesacro
T3["montesacro_3"] = ("A Montesacro c'è una via che non porta il nome di una persona. Eppure qui hanno trovato una donna vissuta molto prima di Roma. È via di Sacco Pastore. Ma chi era? "
    "Sacco Pastore è il nome di una località lungo l'Aniene. Nel 1929, in una cava di ghiaia, gli operai trovano un cranio umano. "
    "Lo portano all'antropologo Giuseppe Sergi: è un Neanderthal. "
    "Nel 1935, nella stessa cava, ne trovano un secondo, a soli tre metri di profondità. "
    "Insieme ai crani escono ossa di elefanti dalle zanne dritte, di ippopotami e di rinoceronti: qui, allora, c'era un'altra natura. "
    "Solo nel 1941 si capisce che il primo cranio era di una giovane donna. "
    "Oggi quella località è inglobata nel quartiere di Montesacro, lungo la Nomentana. "
    "E tu, sapevi che qui vivevano gli elefanti?")
HOOK["montesacro_3"] = ["Qui hanno trovato una donna", "vissuta molto prima di Roma"]
ASK["montesacro_3"] = ["Sapevi che qui", "vivevano gli elefanti?"]
FONTI["montesacro_3"] = "Cranio trovato nel 1929 nella cava di ghiaia di Sacco Pastore, portato a Giuseppe Sergi, attribuito a Neanderthal e nel 1941 a una giovane donna; secondo cranio nel 1935 a 3 metri; ossa di elefante dalle zanne dritte, ippopotamo e rinoceronte; località oggi inglobata nel quartiere Monte Sacro lungo la Nomentana: voce Uomo di Saccopastore (data/wiki/uomosacco.json)."

T3["montesacro_4"] = ("A Talenti c'è una piazza dedicata a un uomo che non ha mai visto il quartiere. È piazza Pier Carlo Talenti. Ma chi era? "
    "Pier Carlo Talenti è un ingegnere, il fratello maggiore di Achille. "
    "Nel 1925 muore giovane, in un incidente d'automobile. "
    "La sua famiglia ha una grande tenuta a nord di Montesacro: negli anni Cinquanta ci sono ancora i pastori con le pecore al pascolo. "
    "Poi, nei primi anni Sessanta, il Comune permette di costruire su quei terreni. "
    "È Achille Talenti, ingegnere e costruttore, a progettare il nuovo quartiere: palazzi di quattro o cinque piani, con i giardini a terra, e strade dedicate agli scrittori. "
    "Il quartiere prende il nome della famiglia, e la piazza principale quello del fratello scomparso quarant'anni prima. "
    "E tu, che cosa fai in piazza Talenti?")
HOOK["montesacro_4"] = ["La piazza di un uomo che", "non ha mai visto il quartiere"]
ASK["montesacro_4"] = ["Che cosa fai", "in piazza Talenti?"]
FONTI["montesacro_4"] = "Quartiere intitolato alla famiglia proprietaria della tenuta; piazza principale intitolata a Pier Carlo Talenti, ingegnere morto nel 1925 in un incidente automobilistico, fratello maggiore di Achille; pastori negli anni Cinquanta; autorizzazione nei primi anni Sessanta; palazzi di 4-5 piani con giardini; strade dedicate a letterati: voce Talenti (Roma) (data/wiki/talenti_q.json)."

# ---------------------------------------------------------------- Pietralata (Municipio IV)
T3["pietralata_3"] = ("A Rebibbia il nome viene da un uomo da cui discendono quasi tutti i vescovi del mondo. È via di Rebibbia. Ma chi era? "
    "Il nome richiama la famiglia del cardinale Scipione Rebiba, che qui, attorno a Ponte Mammolo, aveva una grande tenuta. "
    "Rebiba nasce in Sicilia nel 1504, studia legge, e a Roma entra al servizio del cardinale Carafa. "
    "Quando Carafa diventa papa, con il nome di Paolo Quarto, lo nomina governatore di Roma e poi cardinale. "
    "Ma la sorpresa arriva secoli dopo. Ogni vescovo è consacrato da un altro vescovo, in una catena che si può ricostruire. "
    "Risalendo quella catena, più del novantotto per cento dei vescovi di oggi arriva a lui, papa compreso. Oltre Rebiba, non si riesce ad andare. "
    "E tu, che cosa racconteresti di Rebibbia a chi non la conosce?")
HOOK["pietralata_3"] = ["Da lui discendono quasi", "tutti i vescovi del mondo"]
ASK["pietralata_3"] = ["Che cosa racconteresti di Rebibbia", "a chi non la conosce?"]
FONTI["pietralata_3"] = "Nome dal casato del cardinale Scipione Rebiba, proprietario della tenuta attorno a Ponte Mammolo: voce Rebibbia (data/wiki/rebibbia.json). Nascita nel 1504, studi giuridici, servizio presso il cardinale Carafa, governatore di Roma e cardinale con Paolo IV, oltre il 98% dei vescovi viventi lo ha al vertice della propria genealogia episcopale compreso il papa, impossibile risalire oltre: voce Scipione Rebiba (data/wiki/rebiba.json)."

T3["pietralata_4"] = ("A Casal de' Pazzi c'è il nome di una famiglia che Firenze provò a cancellare. È via di Casal de' Pazzi. Ma chi erano? "
    "I Pazzi sono banchieri fiorentini. Nel Quattrocento restaurano un casale qui, a nord di Pietralata: è da loro che la zona prende il nome. "
    "A Firenze però comandano i Medici, e i Pazzi organizzano una congiura. "
    "Il 26 aprile 1478 attaccano Lorenzo il Magnifico e suo fratello Giuliano: Giuliano muore, Lorenzo si salva. "
    "La vendetta è totale: i Pazzi vengono arrestati o esiliati, perdono tutti i beni. "
    "E poi la condanna della memoria: il loro nome non deve più comparire nei documenti, e i loro stemmi vengono cancellati dalla città, perfino dalle monete. "
    "Firenze li ha cancellati. Roma, invece, li ricorda ancora, su una via e su un casale. "
    "E tu, hai mai visto la torre di Casal de' Pazzi?")
HOOK["pietralata_4"] = ["Il nome di una famiglia che", "Firenze provò a cancellare"]
ASK["pietralata_4"] = ["Hai mai visto la torre", "di Casal de' Pazzi?"]
FONTI["pietralata_4"] = "Nome dal casale restaurato dalla famiglia fiorentina dei Pazzi nel XV secolo, casale-torre su via Zanardini: voce Casal de' Pazzi (data/wiki/casaldepazzi.json). 26 aprile 1478, Giuliano ucciso e Lorenzo ferito, arresti, esili, confische, divieto del nome nei documenti e stemmi cancellati anche dai fiorini: voce Congiura dei Pazzi (data/wiki/congiurapazzi.json)."

# ---------------------------------------------------------------- Centocelle (Municipio V)
T3["centocelle_3"] = ("Ai Gordiani c'è la via di un imperatore che salì al trono a ottant'anni e regnò venti giorni. È via dei Gordiani. Ma chi erano? "
    "Sono tre imperatori del terzo secolo: nonno, figlio e nipote, tutti di nome Gordiano. "
    "Il primo, Gordiano, ha già circa ottant'anni quando lo mandano a governare l'Africa. "
    "Nel 238 lì lo proclamano imperatore, insieme al figlio. Ma il figlio muore in battaglia, e il loro regno finisce dopo appena venti giorni. "
    "La famiglia aveva una villa sulla Prenestina. Gli storici antichi raccontano un portico di duecento colonne, di quattro marmi diversi, e terme tra le più belle di Roma. "
    "Oggi i suoi resti sono un parco, a due passi da Centocelle: Villa Gordiani. "
    "E tu, che cosa fai a Villa Gordiani?")
HOOK["centocelle_3"] = ["Imperatore a ottant'anni,", "durò venti giorni"]
ASK["centocelle_3"] = ["Che cosa fai", "a Villa Gordiani?"]
FONTI["centocelle_3"] = "Gordiano I proconsole in Africa a circa 80 anni, regno di soli venti giorni dopo la morte del figlio: voce Gordiano I (data/wiki/gordiano1.json). Villa sulla Prenestina attribuita ai tre Gordiani, portico di duecento colonne di quattro marmi e terme secondo la Historia Augusta, parco archeologico, borgata Gordiani: voce Villa Gordiani (data/wiki/villagordiani.json)."

T3["centocelle_4"] = ("A Tor Pignattara c'è una via che porta a un quartiere chiamato così per delle pentole. È via di San Marcellino. Ma chi era? "
    "Marcellino è un prete romano, ucciso nel 304, durante le persecuzioni di Diocleziano, insieme all'esorcista Pietro. "
    "Li seppelliscono qui, nelle catacombe sulla via Labicana, nella grande tenuta imperiale chiamata ai Due Allori, che arrivava fino a Centocelle. "
    "Sopra quelle tombe Costantino costruisce una basilica, e accanto un mausoleo: ci verrà sepolta sua madre, Elena. "
    "Per alleggerire la cupola, i costruttori mettono nel cemento delle anfore di terracotta, le pignatte. Da lì il nome: Tor Pignattara. "
    "E le reliquie dei due santi? Nel nono secolo partono per la Francia, e finiscono in un'abbazia in Germania. "
    "E tu, sei mai entrato nel mausoleo di Elena?")
HOOK["centocelle_4"] = ["Un quartiere che prende il nome", "dalle pentole"]
ASK["centocelle_4"] = ["Sei mai entrato", "nel mausoleo di Elena?"]
FONTI["centocelle_4"] = "Marcellino presbitero e Pietro esorcista martiri nel 304 sotto Diocleziano, sepolti ad Duas Lauros sulla Labicana, basilica, reliquie mandate in Francia da Gregorio IV e traslate a Seligenstadt da Eginardo (IX secolo): voce Marcellino e Pietro (data/wiki/marcellinopietro.json). Mausoleo costruito da Costantino, sepolcro di Elena, accesso da via di San Marcellino, Ad Duas Lauros fino a Centocelle: voce Mausoleo di Elena (data/wiki/mausoleoelena.json). Anfore («pignatte») nella cupola e nome Torpignattara: voce Torpignattara (data/wiki/torpignattara.json)."

# ---------------------------------------------------------------- Torre Angela (Municipio VI)
T3["torreangela_3"] = ("A Tor Bella Monaca la monaca non è mai esistita. È via di Tor Bella Monaca. Ma chi era? "
    "La zona prende il nome da una torre, citata per la prima volta nel 1317. Il proprietario? Un certo Pietro Monaca: un uomo, non una suora. "
    "Un altro della famiglia la fa chiamare torre di Paolo Monaco. "
    "Nel Cinquecento la torre passa alla basilica di Santa Maria Maggiore, e il nome comincia a cambiare: torre Pala monacha, poi, nel Seicento, Torre Bella Monica, Torre Belle Monache. "
    "Da queste parole storpiate nasce una leggenda: qui si sarebbe fermata santa Rita da Cascia, in viaggio verso Roma per il giubileo del 1450. "
    "La torre esiste ancora, su via di Torrenova. Nel Novecento l'hanno inglobata in una villa privata. "
    "E tu, la conoscevi la storia del nome di Tor Bella Monaca?")
HOOK["torreangela_3"] = ["A Tor Bella Monaca", "la monaca non è mai esistita"]
ASK["torreangela_3"] = ["La conoscevi la storia", "del nome di Tor Bella Monaca?"]
FONTI["torreangela_3"] = "Torre citata nel 1317, proprietà di Pietro Monaca, torre di Paolo Monaco, possesso di Santa Maria Maggiore nel XVI secolo, torre Pala monacha, Torre Bella Monica e Torre Belle Monache nel XVII secolo, leggenda della sosta di santa Rita per il giubileo del 1450, torre inglobata nel 1923 in una villa privata: voce Tor Bella Monaca (data/wiki/torbellamonaca.json). Torre su via di Torrenova: voce Torre Angela (data/wiki/torreangela_q.json)."

T3["torreangela_4"] = ("A Torre Angela c'è un viale per un artista che, invece di decorare palazzi, aprì scuole per i contadini. È viale Duilio Cambellotti. Ma chi era? "
    "Duilio Cambellotti nasce a Roma nel 1876. Non frequenta scuole d'arte: di sé dirà, sono un autodidatta. "
    "Disegna mobili, vetrate, manifesti, scene per il teatro. E nei suoi lavori torna sempre la stessa cosa: la spiga di grano. "
    "Perché la sua passione è la campagna: l'Agro romano, come si chiamava questa zona prima delle case. "
    "Nel 1905, con la scrittrice Sibilla Aleramo, Giovanni Cena e altri amici, apre le prime scuole per i contadini, ai margini delle paludi del Lazio. "
    "E nel 1911 porta a una grande mostra di Roma il lavoro di quelle scuole. "
    "Oggi su viale Cambellotti c'è una chiesa di Torre Angela. E tu, che cosa ci impari, nel tuo quartiere?")
HOOK["torreangela_4"] = ["Invece di decorare palazzi,", "aprì scuole per i contadini"]
ASK["torreangela_4"] = ["Che cosa ci impari,", "nel tuo quartiere?"]
FONTI["torreangela_4"] = "Autodidatta, mobili, vetrate, teatro, spiga di grano, scuole per i contadini dal 1905 con Marcucci, Cena, Balla e Sibilla Aleramo, mostra delle Scuole dell'Agro nel 1911: voce Duilio Cambellotti (data/wiki/cambellotti.json). Torre Angela zona dell'Agro romano, chiesa di Santa Maria Madre del Redentore su viale Duilio Cambellotti: voce Torre Angela (data/wiki/torreangela_q.json)."

# ---------------------------------------------------------------- Cinecittà (Municipio VII)
T3["cinecitta_3"] = ("All'Appio Claudio il quartiere porta il nome di un uomo cieco che, con un solo discorso, fermò la pace con un re. È viale Appio Claudio. Ma chi era? "
    "Appio Claudio è un politico romano del quarto secolo avanti Cristo. Da censore, nel 312, apre il Senato anche ai figli degli schiavi liberati. "
    "A lui si devono il primo acquedotto di Roma, l'Aqua Appia, e la via Appia. "
    "Da vecchio diventa cieco: la leggenda dice per l'ira degli dèi. "
    "Nel 280 avanti Cristo il re Pirro, dopo aver battuto i Romani, propone la pace. Appio Claudio si fa portare in Senato, e con un discorso la fa respingere. "
    "Secondo Cicerone, quel discorso è il primo testo latino mai trascritto e conservato. "
    "E tu, che cosa chiederesti, per l'Appio Claudio?")
HOOK["cinecitta_3"] = ["Cieco, con un solo discorso", "fermò la pace con un re"]
ASK["cinecitta_3"] = ["Che cosa chiederesti", "per l'Appio Claudio?"]
FONTI["cinecitta_3"] = "Quartiere Appio Claudio intitolato ad Appio Claudio Cieco: voce Appio Claudio (Roma) (data/wiki/q_appioclaudio.json). Censore nel 312 a.C., senato aperto ai figli di liberti, Aqua Appia, via Appia, cecità attribuita dalla leggenda all'ira degli dèi, orazione del 280 a.C. contro la pace con Pirro, primo testo letterario latino trascritto e conservato secondo Cicerone: voce Appio Claudio Cieco (data/wiki/appioclaudio_p.json)."

T3["cinecitta_4"] = ("A Tor Fiscale una torre alta trenta metri porta il nome di un mestiere. È via di Torre del Fiscale. Ma chi era il Fiscale? "
    "La torre è del Duecento, costruita da una famiglia ricca per controllare le sue terre, proprio dove si incrociano due acquedotti romani, il Claudio e il Marcio. "
    "Passa di mano in mano per secoli, finché nel Seicento la compra Filippo Foppi, tesoriere del papa. "
    "Il tesoriere, allora, si chiamava il fiscale: da quel momento la torre e la tenuta diventano del Fiscale. "
    "Duemila anni fa, qui passavano sei acquedotti. E dagli anni Trenta ai primi anni Settanta, sotto quegli archi, vivevano in baracche centinaia di famiglie venute dal Sud. "
    "Per loro, nel 1969, un prete, Roberto Sardelli, aprì una scuola dentro una baracca: la Scuola 725. "
    "E tu, sei mai passato sotto la Torre del Fiscale?")
HOOK["cinecitta_4"] = ["Una torre di trenta metri", "con il nome di un mestiere"]
ASK["cinecitta_4"] = ["Sei mai passato sotto", "la Torre del Fiscale?"]
FONTI["cinecitta_4"] = "Torre del XII-XIII secolo all'incrocio degli acquedotti Claudio e Marcio, alta circa 30 metri, costruita per il controllo dei possedimenti di una famiglia, acquistata nel Seicento da Filippo Foppi tesoriere pontificio detto «fiscale», sei acquedotti, baraccopoli dell'Acquedotto Felice (650 famiglie tra il 1936 e il 1973), Scuola 725 del 1969: voce Tor Fiscale (data/wiki/torrefiscale.json)."

# ---------------------------------------------------------------- Garbatella
T3["garbatella_3"] = ("Tra la Garbatella e San Paolo c'è la via di un santo di cui nessuno conosce il nome. È via di Sant'Adautto. Ma chi era? "
    "Una leggenda del settimo secolo racconta che, mentre il prete Felice viene ucciso, uno sconosciuto esce dalla folla e chiede di morire con lui. "
    "Di quell'uomo nessuno sa il nome: lo chiamano Adautto, dal latino adauctus, l'aggiunto. Ma un carme più antico, di papa Damaso, dice che erano fratelli, e preti tutti e due. "
    "Li seppelliscono insieme, qui vicino, nelle catacombe di Commodilla, che prendono il nome da una donna che forse donò il terreno. "
    "Nella cripta dei due santi, qualcuno graffia sul muro un avviso per i preti: non dicere ille secrita a bboce, non dire le preghiere segrete ad alta voce. "
    "È la più antica scritta che conosciamo in volgare, l'antenato dell'italiano. "
    "L'ingresso delle catacombe è nel parco di Commodilla, alla Garbatella. E tu, ci sei mai stato?")
HOOK["garbatella_3"] = ["Un santo di cui", "nessuno conosce il nome"]
ASK["garbatella_3"] = ["Sei mai stato", "nel parco di Commodilla?"]
FONTI["garbatella_3"] = "Adautto, l'«aggiunto», di cui non si conosceva il nome, unito al martirio di Felice; nome dalla fondatrice o donatrice del terreno; graffito in volgare nella cripta di Felice e Adautto, la più antica attestazione di uno scritto in volgare, «non dicere ille secrita a bboce»: voce Catacombe di Commodilla (data/wiki/commodilla.json). Ingresso nel Parco di Commodilla: voce Garbatella (data/wiki/garbatella.json)."

T3["garbatella_4"] = ("Alla Garbatella c'è il largo di un cantante che vendette un milione di dischi, ma il disco d'oro non glielo diedero mai. È largo Alvaro Amici. Ma chi era? "
    "Alvaro Amici nasce a Roma nel 1936 e passa l'infanzia alla Garbatella, negli anni della guerra. "
    "Durante l'occupazione tedesca, la sua famiglia nasconde in casa alcuni ebrei, e la sorella Wanda porta loro da mangiare. "
    "Lui comincia a lavorare già alle elementari. Poi la voce: gli stornelli, la canzone romana. "
    "Nel 1962 esce il suo primo disco, Stornelli romani: vende un milione di copie. Il disco d'oro però non gli viene consegnato, perché quei testi erano considerati troppo sboccati. "
    "Tra il 1980 e il 1982 canta anche qui, al teatro Palladium della Garbatella. "
    "E tu, quale stornello canteresti alla Garbatella?")
HOOK["garbatella_4"] = ["Un milione di dischi,", "ma niente disco d'oro"]
ASK["garbatella_4"] = ["Quale stornello canteresti", "alla Garbatella?"]
FONTI["garbatella_4"] = "Nascita a Roma nel 1936, infanzia alla Garbatella durante la guerra, famiglia che nasconde alcuni ebrei con la sorella Wanda che porta il cibo, lavoro dalle elementari, Stornelli romani del 1962 con un milione di copie e disco d'oro mai consegnato per «decoro» e «scurrilità» dei testi, spettacoli al Palladium della Garbatella tra il 1980 e il 1982: voce Alvaro Amici (data/wiki/alvaroamici.json). Largo Alvaro Amici alla Garbatella: OpenStreetMap."

# ---------------------------------------------------------------- Torrino (Municipio IX, EUR)
T3["torrino_3"] = ("All'EUR, a due passi dal Torrino, c'è la piazza di un uomo che da Roma accese il Cristo di Rio de Janeiro. È piazza Guglielmo Marconi. Ma chi era? "
    "Guglielmo Marconi nasce a Bologna nel 1874, e diventa uno dei padri delle telecomunicazioni moderne: la radio. "
    "Il 12 ottobre 1931, dalla stazione radio di Roma, manda un segnale verso Pisa, che lo rilancia in Brasile: e a Rio si accendono le luci della statua del Cristo Redentore. "
    "Marconi muore a Roma nel 1937. "
    "Due anni dopo commissionano allo scultore Arturo Dazzi un obelisco per lui, al centro del nuovo quartiere. Ma arriva la guerra e i lavori si fermano. "
    "Nel dopoguerra c'è chi lo vuole abbattere. Dazzi resiste, e l'obelisco viene inaugurato solo nel dicembre 1959. "
    "E tu, che cosa vedi passando sotto l'obelisco dell'EUR?")
HOOK["torrino_3"] = ["Da Roma accese", "il Cristo di Rio"]
ASK["torrino_3"] = ["Che cosa vedi passando", "sotto l'obelisco dell'EUR?"]
FONTI["torrino_3"] = "Nascita a Bologna nel 1874, morte a Roma nel 1937, segnale del 12 ottobre 1931 dalla stazione radio di Roma verso Pisa (Coltano) e ritrasmesso in Brasile per accendere le luci del Cristo Redentore: voce Guglielmo Marconi (data/wiki/marconi_g.json). Obelisco di Arturo Dazzi commissionato nel 1939, lavori interrotti con la guerra, ipotesi di demolizione, inaugurazione il 12 dicembre 1959: voce Obelisco di Marconi (data/wiki/obeliscomarconi.json)."

T3["torrino_4"] = ("All'EUR c'è il piazzale dell'uomo che scelse come simbolo un cane a sei zampe. È piazzale Enrico Mattei. Ma chi era? "
    "Enrico Mattei è il manager che dopo la guerra guida l'Agip, la società italiana del petrolio, e poi fonda l'ENI, l'Ente Nazionale Idrocarburi. "
    "Poi il metano: una scoperta dopo l'altra, la produzione cresce oltre ogni previsione. "
    "Nel 1952 l'Agip si dà un nuovo simbolo: il cane a sei zampe. "
    "E per la sede dell'ENI, tra il 1959 e il 1962, all'EUR si alza il Palazzo di vetro: ottantacinque metri e mezzo, ventidue piani. "
    "Per cinquant'anni, dopo San Pietro, è stato l'edificio più alto di Roma. "
    "Mattei muore nel 1962. "
    "E tu, che cosa vedi dal laghetto dell'EUR?")
HOOK["torrino_4"] = ["Scelse come simbolo", "un cane a sei zampe"]
ASK["torrino_4"] = ["Che cosa vedi", "dal laghetto dell'EUR?"]
FONTI["torrino_4"] = "Agip, metano, scoperte e produzione oltre le attese, logo del cane a sei zampe nel 1952, nascita dell'ENI: voce Enrico Mattei (data/wiki/mattei.json). Palazzo ENI in piazzale Enrico Mattei all'estremità del laghetto, costruito tra il 1959 e il 1962, alto 85,5 m, 22 piani, edificio più alto della capitale dopo San Pietro fino al 2012: voce Palazzo ENI (data/wiki/palazzoeni.json)."

# ---------------------------------------------------------------- Ostia
T3["ostia_3"] = ("A Ostia c'è il viale dell'uomo che volle fare di Roma una città di mare. È viale Paolo Orlando. Ma chi era? "
    "Paolo Orlando è un ingegnere: comincia a lavorare nei cantieri navali di famiglia, a Livorno. "
    "Dal 1907 al 1920 è assessore di Roma per l'Agro romano. E ha un'idea fissa: Roma non deve essere solo una capitale di uffici, ma anche una città di porto e di industrie, sul mare. "
    "Fonda il Comitato Pro Roma Marittima, lavora alla bonifica delle campagne e al porto di Ostia. "
    "Nel 1910 fa progettare il piano della nuova Ostia, che verrà realizzato solo in parte. "
    "È lui a fondare il moderno nucleo abitato di Ostia, e a ideare la ferrovia che la collega alla città. "
    "E tu, quante volte hai preso il trenino per Ostia?")
HOOK["ostia_3"] = ["Volle fare di Roma", "una città di mare"]
ASK["ostia_3"] = ["Quante volte hai preso", "il trenino per Ostia?"]
FONTI["ostia_3"] = "Famiglia Orlando di costruttori navali, assessore con delega all'Agro Romano dal 1907 al 1920, Comitato Pro Roma Marittima e SMIR, bonifica e porto di Ostia, piano regolatore di Ostia Nuova affidato nel 1910 e realizzato solo in parte, fondatore del moderno nucleo abitato di Ostia e ideatore della ferrovia: voce Paolo Orlando (data/wiki/paoloorlando.json)."

T3["ostia_4"] = ("A Ostia c'è la via di una madre che il figlio lasciò a terra con un trucco. È via Santa Monica. Ma chi era? "
    "Monica nasce nel 331 a Tagaste, in Africa. Il suo primo figlio è Agostino, che da giovane fa una vita disordinata. "
    "Quando Agostino decide di partire per Roma, lei vuole seguirlo. Ma lui, con uno stratagemma, la lascia a terra a Cartagine e si imbarca senza di lei. "
    "Monica passa la notte a piangere sulla tomba di san Cipriano. Lo racconta lo stesso Agostino, nelle Confessioni. "
    "Ma non si arrende: si imbarca anche lei, e lo raggiunge a Milano. Lì Agostino si converte, e nel 387 viene battezzato. "
    "Madre e figlio decidono di tornare in Africa, ma a Ostia, in attesa della nave, Monica muore. "
    "E tu, chi ti è venuto a cercare, quando sei partito?")
HOOK["ostia_4"] = ["Il figlio la lasciò a terra", "con un trucco"]
ASK["ostia_4"] = ["Chi ti è venuto a cercare,", "quando sei partito?"]
FONTI["ostia_4"] = "Nascita a Tagaste nel 331, Agostino primogenito, stratagemma per lasciarla a terra a Cartagine, notte sulla tomba di san Cipriano (Confessioni V,8,15), viaggio fino a Milano, battesimo del 387, morte a Ostia nel 387: voce Santa Monica (data/wiki/monica.json). Casa affittata a Ostia in attesa di una nave per l'Africa, malattia e morte in nove giorni: stessa voce."

# ---------------------------------------------------------------- Marconi (Municipio XI)
T3["marconi_3"] = ("A Marconi c'è il viale di uno scienziato che nel 1894 scriveva già della televisione. È viale Quirino Majorana. Ma chi era? "
    "Quirino Majorana nasce a Catania nel 1871. Ingegnere e fisico, a Roma diventa assistente del grande Pietro Blaserna. "
    "Nel 1894 pubblica un articolo sul problema della visione a distanza per mezzo dell'elettricità: un antenato della televisione. "
    "Dopo le scoperte di Marconi si mette a lavorare sulla radio, e dal 1903 fa le prime prove di telefonia senza fili. "
    "Dirige a Roma l'Istituto dei telefoni e dei telegrafi, poi insegna a Torino e a Bologna. "
    "Ed era lo zio di Ettore Majorana, il fisico scomparso nel 1938. "
    "Oggi il suo viale è la seconda strada di Marconi, quella che chiamano il Nuovo Trastevere. "
    "E tu, che cosa fai su viale Majorana?")
HOOK["marconi_3"] = ["Nel 1894 scriveva già", "della televisione"]
ASK["marconi_3"] = ["Che cosa fai", "su viale Majorana?"]
FONTI["marconi_3"] = "Nascita a Catania nel 1871, assistente di Blaserna, articolo del 1894 «Il problema della visione a distanza per mezzo dell'elettricità», radiotelefonia dal 1903 dopo Marconi, direttore dell'Istituto centrale dei telefoni e dei telegrafi di Roma, Torino e Bologna, zio di Ettore Majorana scomparso nel 1938: voce Quirino Majorana (data/wiki/majorana_q.json). Viale Quirino Majorana asse secondario di Marconi, «Nuovo Trastevere»: voce Marconi (zona di Roma) (data/wiki/marconi_q.json)."

T3["marconi_4"] = ("A Portuense c'è la chiesa di una santa che non è mai esistita. È via di Santa Passera. Ma chi era? "
    "Nessuna santa si è mai chiamata Passera. La chiesa è antichissima: nasce all'inizio del quinto secolo sulla riva del Tevere, sopra un mausoleo romano. "
    "Secondo la tradizione, proprio qui sbarcarono dall'Egitto i resti di due santi di Alessandria, Ciro e Giovanni. "
    "Per questo nei documenti del Medioevo la chiesa si chiama Sancti Abbacyri: dell'abate Ciro. "
    "Poi, nel Trecento, a forza di dirlo, Abbaciro diventa Pacera, e infine Passera. "
    "Un documento del 1317 parla già di un terreno nel luogo detto Santa Pacera. "
    "Così una santa inventata dalla lingua ha dato il nome alla chiesa e alla strada. "
    "E tu, sei mai sceso fino a Santa Passera, sul Tevere?")
HOOK["marconi_4"] = ["La chiesa di una santa", "che non è mai esistita"]
ASK["marconi_4"] = ["Sei mai sceso fino", "a Santa Passera, sul Tevere?"]
FONTI["marconi_4"] = "Chiesa dell'inizio del V secolo sui resti di un mausoleo romano, nessuna santa di nome Passera, sbarco dei resti dei santi alessandrini Ciro e Giovanni, nome Sancti Abbacyri nei documenti dell'XI-XIII secolo, Pacera o Passera nel XIV secolo, documento del 1317: voce Chiesa di Santa Passera (data/wiki/santapassera.json)."

# ---------------------------------------------------------------- Monteverde (Municipio XII)
T3["monteverde_3"] = ("A Monteverde c'è la via di un giocatore d'azzardo che fu cacciato da un ospedale, e ne diventò il patrono. È via Camillo de Lellis. Ma chi era? "
    "Camillo nasce in Abruzzo nel 1550. Da ragazzo è pigro e attaccabrighe, e il padre lo manda a fare il soldato. "
    "Una piaga al piede lo porta a Roma, all'ospedale degli Incurabili. Guarisce, lo assumono come inserviente, ma lo mandano via: lavora poco. "
    "Torna alle armi, soldato di ventura, e si gioca tutto ai dadi. "
    "Poi cambia vita. Torna negli ospedali di Roma, e fonda un ordine di religiosi che curano i malati: i Ministri degli Infermi. "
    "Muore a Roma nel 1614. Dopo la guerra, il grande ospedale di Monteverde prende il suo nome: San Camillo. "
    "E tu, che ricordo hai del San Camillo?")
HOOK["monteverde_3"] = ["Cacciato da un ospedale,", "ne diventò il patrono"]
ASK["monteverde_3"] = ["Che ricordo hai", "del San Camillo?"]
FONTI["monteverde_3"] = "Nascita a Bucchianico nel 1550, giovane pigro e rissoso, carriera militare, piaga al piede, ospedale di San Giacomo degli Incurabili, allontanato per scarsa propensione al lavoro, soldato di ventura, vizio del gioco con i dadi, Ministri degli Infermi, morte a Roma nel 1614, patrono dei malati: voce Camillo de Lellis (data/wiki/camillo.json). Ospedale del Littorio rinominato dopo la guerra «ospedale di San Camillo de Lellis», nel quartiere Gianicolense: voce Azienda ospedaliera San Camillo-Forlanini (data/wiki/sancamillo.json)."

T3["monteverde_4"] = ("A Monteverde c'è la via di un ragazzo di Varese che morì a due passi da qui, difendendo Roma. È via Francesco Daverio. Ma chi era? "
    "Francesco Daverio nasce a Varese nel 1815. Nel 1848 combatte nelle Cinque Giornate di Milano. "
    "Poi Mazzini lo manda da Garibaldi come guida, perché conosce le strade del Varesotto: è lui a guidare la ritirata verso la Svizzera. "
    "L'anno dopo è a Roma, a difendere la Repubblica Romana dai Francesi. "
    "Il 3 giugno 1849 muore sotto il fuoco nemico, sul Gianicolo, quasi nelle stesse ore in cui a Villa Corsini cade un altro varesino, Enrico Dandolo. "
    "Meno di un mese dopo, vicino a Porta San Pancrazio, muore anche il terzo, Emilio Morosini. "
    "E tu, fino a dove arrivi a piedi, da Monteverde al Gianicolo?")
HOOK["monteverde_4"] = ["Un ragazzo di Varese", "morto a due passi da qui"]
ASK["monteverde_4"] = ["Fino a dove arrivi a piedi,", "da Monteverde al Gianicolo?"]
FONTI["monteverde_4"] = "Nascita a Varese nel 1815, Cinque Giornate, mandato da Mazzini come guida a Garibaldi, ritirata verso la Svizzera, difesa della Repubblica Romana, morte il 3 giugno 1849 sul Gianicolo quasi nelle stesse ore di Enrico Dandolo a Villa Corsini, Emilio Morosini caduto meno di un mese dopo presso Porta San Pancrazio: voce Francesco Daverio (data/wiki/daverio.json). Via Francesco Daverio a Monteverde: OpenStreetMap."

# ---------------------------------------------------------------- Aurelio (Municipio XIII)
T3["aurelio_3"] = ("All'Aurelio c'è il largo di un papa che, si dice, seppe della vittoria due giorni prima della notizia. È largo San Pio Quinto. Ma chi era? "
    "Antonio Ghislieri nasce in Piemonte nel 1504, e diventa frate domenicano con il nome di Michele. Diventa papa nel 1566, con il nome di Pio Quinto. "
    "Si dice spesso che sia stato il primo papa vestito di bianco: non è vero. I papi portavano già la talare bianca. Lui ci aggiunse sotto il saio bianco del suo ordine. "
    "Contro gli Ottomani mette insieme la Lega Santa, e il 7 ottobre 1571 la sua flotta vince a Lepanto. "
    "Secondo il racconto, due giorni prima dell'annuncio ufficiale il papa sapeva già della vittoria. "
    "All'Aurelio porta il suo nome una chiesa, e una strada: via del Casale di San Pio Quinto. "
    "E tu, sei mai entrato nella chiesa di San Pio Quinto?")
HOOK["aurelio_3"] = ["Seppe della vittoria", "due giorni prima"]
ASK["aurelio_3"] = ["Sei mai entrato nella chiesa", "di San Pio Quinto?"]
FONTI["aurelio_3"] = "Michele Ghislieri domenicano, papa dal 1566, falso «primo papa in bianco» e saio domenicano sotto le vesti papali, Lega Santa, Lepanto il 7 ottobre 1571, notizia avuta «per via soprannaturale» due giorni prima dell'annuncio ufficiale: voce Papa Pio V (data/wiki/piov.json). Chiesa di San Pio V su largo San Pio V e via del Casale di San Pio V all'Aurelio: voce Aurelio (Roma) (data/wiki/q_aurelio.json)."

T3["aurelio_4"] = ("All'Aurelio c'è la piazza di un papa che, da giovane, scalò il Monte Rosa da una parete mai salita prima. È piazza Pio Undicesimo. Ma chi era? "
    "Achille Ratti nasce a Desio nel 1857. Prete e studioso, ha una passione: la montagna. "
    "Il 31 luglio 1889 è il primo a raggiungere la cima del Monte Rosa dalla parete orientale. Pochi giorni dopo sale il Cervino, e l'anno dopo il Monte Bianco, aprendo una via nuova. "
    "Scrive per il Club Alpino Italiano, e dice che l'alpinismo non è roba da scavezzacolli, ma questione di prudenza e di coraggio. "
    "Nel 1922 diventa papa. E dal 1929 è il primo sovrano di un nuovo Stato: la Città del Vaticano, il cui confine è a due passi dall'Aurelio. "
    "E tu, quale vetta vorresti scalare?")
HOOK["aurelio_4"] = ["Un papa che scalò", "il Monte Rosa"]
ASK["aurelio_4"] = ["Quale vetta", "vorresti scalare?"]
FONTI["aurelio_4"] = "Nascita a Desio nel 1857, prima salita del Monte Rosa dalla parete orientale il 31 luglio 1889, Cervino il 7 agosto 1889, Monte Bianco nel 1890 con la via Ratti-Grasselli, Club Alpino Italiano, frase sull'alpinismo, papa dal 1922, primo sovrano della Città del Vaticano dal 7 giugno 1929: voce Papa Pio XI (data/wiki/pioxi.json). Piazza Pio XI tra le vie dei papi del quartiere Aurelio: voce Aurelio (Roma) (data/wiki/q_aurelio.json)."

# ---------------------------------------------------------------- Primavalle (Municipio XIV)
T3["primavalle_3"] = ("A Primavalle c'è la via di un cardinale che scriveva lettere d'amore a Lucrezia Borgia. È via Pietro Bembo. Ma chi era? "
    "Pietro Bembo nasce a Venezia nel 1470. Poeta e studioso, vive tra le corti italiane. "
    "A Ferrara conosce Lucrezia Borgia, allora moglie del principe Alfonso d'Este. Tra loro nasce un corteggiamento appassionato, fatto di lettere: forse rimase solo platonico. "
    "Ma Bembo è ricordato per un altro amore, quello per la lingua. Nel 1525 pubblica le Prose della volgar lingua: un libro decisivo per l'italiano che parliamo e scriviamo oggi. "
    "Nel 1539 diventa cardinale, e muore a Roma nel 1547. "
    "E proprio in via Pietro Bembo sono emersi i resti delle terme di una villa romana. "
    "E tu, che cosa scriveresti in una lettera, da Primavalle?")
HOOK["primavalle_3"] = ["Scriveva lettere d'amore", "a Lucrezia Borgia"]
ASK["primavalle_3"] = ["Che cosa scriveresti", "in una lettera, da Primavalle?"]
FONTI["primavalle_3"] = "Corteggiamento epistolare con Lucrezia Borgia a Ferrara, forse una relazione rimasta platonica, Prose della volgar lingua (1525), cardinale nel 1539, morte a Roma nel 1547: voce Pietro Bembo (data/wiki/bembo.json). Struttura termale di una villa rustica in via Pietro Bembo: voce Primavalle (data/wiki/q_primavalle.json)."

T3["primavalle_4"] = ("A Primavalle c'è la via di una famiglia che aveva una villa così bella da cambiare l'architettura d'Europa. Poi la lasciò cadere. È via della Pineta Sacchetti. Ma chi erano? "
    "I Sacchetti sono marchesi. Nel Seicento chiamano l'artista Pietro da Cortona a costruire la loro villa di campagna. "
    "Nasce il casino del Pigneto, sul crinale della collina, davanti alla valle Aurelia e ai giardini del Vaticano, accanto a una folta pineta. "
    "È un'opera che anticipa il Barocco, e influenza architetti in tutta Europa. "
    "Ma nel Settecento la villa va in rovina, e nel 1747 i Sacchetti la abbandonano. "
    "Della villa oggi non resta quasi nulla. Della pineta, invece, resta il nome: Pineta Sacchetti. "
    "E tu, che cosa ci faresti, in una villa sulla collina?")
HOOK["primavalle_4"] = ["Una villa che cambiò l'architettura.", "Poi la lasciarono cadere"]
ASK["primavalle_4"] = ["Che cosa ci faresti, in una", "villa sulla collina?"]
FONTI["primavalle_4"] = "Villa del Pigneto o villa Sacchetti progettata da Pietro da Cortona per i marchesi Sacchetti, sul crinale di fronte alla valle Aurelia e ai giardini vaticani, accanto alla pineta che diede il nome Pigneto e poi Pineto, oggi Pineta Sacchetti, opera che anticipa il Barocco e influenza architetti in tutta Europa, rovina dal Settecento e abbandono nel 1747: voce Villa del Pigneto (data/wiki/pigneto_sacchetti.json)."

# ---------------------------------------------------------------- Cassia (Municipio XV)
T3["cassia_3"] = ("A Prima Porta c'è la via di una villa nata da una gallina bianca caduta dal cielo. È via della Villa di Livia. Ma chi era? "
    "Livia Drusilla è la moglie di Augusto, il primo imperatore. Qui, al nono miglio della Flaminia, ha la sua villa di campagna. "
    "La leggenda racconta che un'aquila le fece cadere in grembo una gallina bianca, con un rametto d'alloro nel becco. "
    "Gli indovini le dissero di allevare i pulcini e di piantare il rametto: nacque un bosco di alloro, da cui gli imperatori coglievano i rami per i loro trionfi. "
    "Per questo la villa si chiamava ad gallinas albas: alle galline bianche. "
    "Nel 1863, qui, è stata ritrovata la famosa statua di Augusto di Prima Porta. "
    "E le galline? Sono ancora qui: a Labaro c'è viale delle Galline Bianche. "
    "E tu, ci sei mai passato?")
HOOK["cassia_3"] = ["Una villa nata da una gallina", "bianca caduta dal cielo"]
ASK["cassia_3"] = ["Sei mai passato da", "viale delle Galline Bianche?"]
FONTI["cassia_3"] = "Villa di Livia Drusilla moglie di Augusto, statua di Augusto loricato, leggenda dell'aquila che lascia cadere in grembo a Livia una gallina con un rametto di alloro, allevamento dei pulcini, bosco di alloro per i rami dei trionfi: voce Villa di Livia (data/wiki/villalivia.json). Villa di Livia ad gallinas albas al IX miglio della Flaminia, ritrovamento dell'Augusto di Prima Porta il 20 aprile 1863: voce Prima Porta (data/wiki/q_primaporta.json). Viale delle Galline Bianche a Labaro: OpenStreetMap."

T3["cassia_4"] = ("A Labaro c'è la via di un'imperatrice che vide il marito combattere contro suo fratello, proprio qui. È via Fausta. Ma chi era? "
    "Fausta è la figlia dell'imperatore Massimiano. Nel 307 sposa Costantino, per rafforzare l'alleanza tra le due famiglie. "
    "Ma il matrimonio è messo alla prova. Nel 310 è lei a svelare un complotto di suo padre contro il marito. "
    "E nel 312, a nord di Roma, Costantino affronta suo fratello, Massenzio. Costantino vince. Massenzio muore. "
    "Fausta diventa augusta, e madre di tre futuri imperatori. Muore nel 326. "
    "E il nome Labaro? Secondo una tradizione, nella battaglia di Saxa Rubra a Costantino cadde di mano il labaro, lo stendardo con le iniziali di Cristo. "
    "Un'altra ipotesi lo fa venire dalle rocce rosse della zona. E tu, quale delle due storie preferisci?")
HOOK["cassia_4"] = ["Il marito contro il fratello,", "proprio qui"]
ASK["cassia_4"] = ["Quale delle due storie", "preferisci?"]
FONTI["cassia_4"] = "Figlia di Massimiano, nozze con Costantino nel 307, complotto di Massimiano svelato nel 310, Massenzio fratello di Fausta sconfitto a Ponte Milvio nel 312, titolo di augusta, tre figli, morte nel 326: voce Fausta (data/wiki/fausta.json). Nome Labaro dal labarum caduto di mano a Costantino nella battaglia di Saxa Rubra del 312 o dalla corruzione di Rubrae (rocce rosse): voce Labaro (Roma) (data/wiki/labaro_q.json). Via Fausta a Labaro: OpenStreetMap."

if __name__ == "__main__":
    for k, v in T3.items():
        print(f"{k:16s} {len(v.split()):4d} parole")
```

## v34/episodes34.py

```python
"""Chi era?, puntate 3 e 4 (formato 3, linee guida del 12 novembre 2026).

Stesso formato delle correzioni (v3/episodes3.py): aggancio con la zona, targa sopra la mappa vera della via, un solo episodio
con immagini di al massimo 8 secondi, chiusura sul luogo con la domanda scritta, coda di 3 secondi.
Le voci base (account, colore, municipio) vengono dalla prima puntata di ogni quartiere.
"""
import re
import sys
import unicodedata

sys.path.insert(0, "/home/claude/davicino/v34")
from texts34 import T3, HOOK, ASK, FONTI  # noqa: E402

ROOT = "/home/claude/davicino"
SFX = f"{ROOT}/data/sfx"
AUTO = {"under_db": -14.0, "end_db": -7.0, "keep": 0.4}
OSM = "© OpenStreetMap"


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


def C(slug, phrase):
    """Appiglio [parola, n]: la parola intera del testo che contiene l'inizio della frase, e quante volte compare fino a lì."""
    text = re.sub(r"\s+", " ", T3[slug]).strip()
    i = text.find(phrase)
    if i < 0:
        raise SystemExit(f"{slug}: frase non trovata: {phrase}")
    toks, pos = [], 0
    for t in text.split(" "):
        toks.append((pos, t))
        pos += len(t) + 1
    k = max(j for j, (p, t) in enumerate(toks) if p <= i)
    word = toks[k][1]
    n = sum(1 for p, t in toks[:k + 1] if norm(t) == norm(word))
    return [word, n]


def sfx(name, cue, gain, offset=0.0, **kw):
    return dict(file=f"{SFX}/{name}.wav", cue=cue, gain_db=gain, offset=offset, **kw)


def plaque(slug, phrase, zone, **kw):
    return dict(type="plaque", cue=C(slug, phrase), file=f"{ROOT}/data/maps/{slug}.png", zone=zone, credit=OSM, **kw)


def closing(slug, phrase, q_phrase, **kw):
    c = dict(cue=C(slug, phrase), question=ASK[slug], q_cue=C(slug, q_phrase))
    if "img" not in kw and "file" not in kw:
        c.update(file=f"{ROOT}/data/maps/{slug}.png", credit=OSM, zoom=(1.18, 1.12))
    c.update(kw)
    return c


def P(slug, kind, phrase, img, chip=None, chip_at=None, **kw):
    """Scena con immagine: kind photo|print, appiglio sulla frase, chip facoltativo (testo, frase dell'appiglio)."""
    d = {"type": kind, "cue": C(slug, phrase)}
    if img:
        d["img"] = img
    if chip:
        d["chip"] = {"text": chip, "cue": C(slug, chip_at or phrase)}
    d.update(kw)
    return d


def D(slug, phrase, big, *small):
    return {"type": "date", "cue": C(slug, phrase), "big": big, "small": list(small)}


V34 = {}
STREET = {}    # slug -> (tipo, nome sulla targa)
DISPLAY = {}

# le schede delle 30 puntate sono in episodes34_specs.py (scritte quartiere per quartiere)
exec(open(f"{ROOT}/v34/episodes34_specs.py").read())


def credit_line(c):
    """Come in v3/episodes3.py: «Foto Lalupa · CC BY-SA 3.0» -> «Lalupa (CC BY-SA 3.0)»."""
    if not c:
        return ""
    if c == OSM:
        return "mappa © OpenStreetMap"
    parts = [p.strip() for p in c.split("·")]
    who, lic = parts[0], (parts[-1] if len(parts) > 1 else "")
    m = re.search(r"foto ([^,]+), (CC [^,]+|pubblico dominio)$", c)
    if m:
        who, lic = m.group(1), m.group(2)
    who = re.sub(r"^Foto ", "", who)
    return who if lic in ("", "pubblico dominio") else f"{who} ({lic})"


def make(EP):
    """Voci complete delle puntate 3 e 4: base dal quartiere (prima puntata), poi la scheda."""
    known = {}
    for e in EP.values():
        for sp in [e.get("opening", {}), e.get("hook3", {}), e.get("closing", {})] + e.get("scenes", []):
            if sp.get("img") and sp.get("credit"):
                known.setdefault(sp["img"], sp["credit"])
    for v in V34.values():
        for sp in [v.get("hook3", {}), v.get("closing", {})] + v.get("scenes", []):
            if sp.get("img") and sp.get("credit"):
                known.setdefault(sp["img"], sp["credit"])
    out = {}
    for slug, v in V34.items():
        base = EP[slug.rsplit("_", 1)[0]]
        kind, name = STREET[slug]
        e = {k: base[k] for k in ("account", "color", "mun", "hook") if k in base}
        e["street"] = {"kind": kind, "name": name}
        e.update({k: v[k] for k in v if k not in ("zone",)})
        e["format"] = 3
        if slug in DISPLAY:
            e["display"] = DISPLAY[slug]
        e["narration"] = T3[slug]
        e["question_cue"] = C(slug, "Ma chi")   # «Ma chi era?» o «Ma chi erano?»: nel formato 3 serve solo a non cercare «era»
        e["music_auto"] = AUTO
        e["hook3"] = dict(v["hook3"], zone=v["zone"], text=HOOK[slug])
        e.setdefault("music", base.get("music"))
        used = []
        for sp in [e["hook3"]] + e["scenes"] + [e["closing"]]:
            if sp.get("img") and not sp.get("credit"):
                sp["credit"] = known.get(sp["img"], "")
                if not sp["credit"]:
                    raise SystemExit(f"{slug}: manca il credito di {sp['img']}")
            cl = credit_line(sp.get("credit", ""))
            if cl and cl not in used:
                used.append(cl)
        e["credits_short"] = "; ".join(used) + "."
        e["fonti"] = FONTI.get(slug, "")
        out[slug] = e
    return out
```

## v34/episodes34_specs.py

```python
# Schede delle puntate 3 e 4 (eseguite dentro episodes34.py: P, D, C, plaque, closing, sfx, V34, STREET, DISPLAY già definiti)

# ---------------------------------------------------------------- Trieste-Salario 3 · via di Priscilla
s = "trieste_3"
STREET[s] = ("Via", "di Priscilla")
V34[s] = dict(
    zone="Trieste", subs_from=C(s, "È via"), music="antica_2",
    hook3={"img": "File:Primi Presepi.jpg", "credit": "Foto KAI40 · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Trieste · Municipio II"),
        P(s, "print", "Priscilla è", "File:Consecrated Virgin, praying with Orans position, wearing dalmatic, tunic, and veil, from the Catacomb of Priscilla, 3rd century AD cropped.jpg",
          "Una donna in preghiera, dipinta nelle catacombe di Priscilla", "padrona", credit="Disegno da un affresco del III secolo · pubblico dominio"),
        P(s, "print", "forse la fondatrice", "File:Abraham chooses a spot for the sacrifice of Isaac, from the book Die Malereien der Katakomben Roms, plate 78, levels altered.jpg",
          "Un affresco del cimitero di Priscilla", "cimitero", credit="Affresco del III secolo, da Wilpert · pubblico dominio"),
        D(s, "Acilii,", "ACILII", "una famiglia di senatori"),
        P(s, "photo", "senatori.", None, "Sotto i campi di Priscilla, sulla via Salaria", "campi,", file=f"{ROOT}/data/maps/trieste_3_cat.png", credit=OSM,
          zoom=[1.15, 1.22], **{"from": [0.42, 0.52], "to": [0.42, 0.54]}),
        D(s, "tredici chilometri", "13 KM", "di gallerie nel tufo"),
        P(s, "photo", "le catacombe di", "File:Catacombe di Priscilla, Rome - Fresco of a Christian Agape feast - Fractio panis - Greek chapel - 2nd - 4th century.jpg",
          "La Cappella greca, nelle catacombe di Priscilla", "Salaria.", credit="Affresco della Cappella greca, II-IV secolo · pubblico dominio", zoom=[1.05, 1.15]),
        P(s, "print", "Sulle pareti", "File:Catacomb of Priscilla - Annunciation.jpg", "Un altro affresco di Priscilla, in un disegno dell'Ottocento", "pareti",
          credit="Disegno da un affresco del III secolo · pubblico dominio"),
        P(s, "print", "E nel soffitto", "File:Isaias predicts the birth of the Messiah from the Virgin, from the from the book Die Malereien der Katakomben Roms, plate 22.jpg",
          "Il soffitto di una nicchia, III secolo", "nicchia,", credit="Affresco del III secolo, da Wilpert · pubblico dominio",
          zoom=[1.08, 1.22], **{"from": [0.5, 0.45], "to": [0.5, 0.42]}),
        P(s, "photo", "con il Bambino", "File:Primi Presepi.jpg", "La Madonna col Bambino e il profeta che indica la stella", "stella.", zoom=[1.15, 1.3], **{"from": [0.3, 0.4], "to": [0.3, 0.3]}),
        P(s, "print", "È una delle", "File:Les catacombes de Saint Calixte 1909 (151267747).jpg",
          "«La più antica immagine della Vergine», in un libro del 1909", "Natività", credit="Libro del 1909 · pubblico dominio", zoom=[1.0, 1.08]),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei"),
    sfx=[sfx("ruinwind", C(s, "gallerie:"), -19, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Trieste-Salario 4 · via di Santa Costanza
s = "trieste_4"
STREET[s] = ("Via", "di Santa Costanza")
V34[s] = dict(
    zone="Trieste", subs_from=C(s, "È via"), music="antica_3",
    hook3={"img": "File:Mausoleo di Santa Costanza - interno.jpg", "credit": "Foto Grosseto2 · CC BY 4.0", "zoom": (1.0, 1.07), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Trieste · Municipio II"),
        P(s, "photo", "Si chiamava", "File:Colossal head of Constantine (M.C. inv. 1072), August 24, 2021.jpg", None, None,
          credit="Foto D. Benjamin Miller · pubblico dominio", namecard={"title": "Costantino", "sub": "suo padre, l'imperatore", "cue": C(s, "Costantino.")}),
        D(s, "re dei re", "RE DEI RE", "il titolo del marito,", "Annibaliano"),
        P(s, "photo", "Poi sposa", "File:Roma Costanza mosaico legge.jpg", "Un mosaico del mausoleo di Costantina", "Gallo,", credit="Foto Gaux · CC BY-SA 4.0"),
        P(s, "photo", "Verso il 340", "File:Mausoleo di Santa Costanza - esterno.jpg", "Il mausoleo, sulla Nomentana", "mausoleo", credit="Foto Grosseto2 · CC BY 4.0"),
        P(s, "print", "un edificio rotondo", "File:Mosaico della cupola di S. Costanza, 1620 - Archivio Accademia delle Scienze Torino, Millon 48 13 259.jpg",
          "I mosaici della cupola, disegnati nel 1620", "mosaici.", credit="Disegno di P. S. Bartoli · pubblico dominio"),
        P(s, "photo", "Poi nasce", "File:Sant'Agnese fuori le mura (Rome) - Inside.jpg", "Sant'Agnese fuori le mura", "Agnese.", credit="Foto Livioandronico2013 · CC BY-SA 4.0"),
        P(s, "photo", "Così il suo", "File:Mausoleo di Santa Costanza - interno.jpg", "Santa Costanza", "chiesa,", zoom=[1.15, 1.05]),
        P(s, "photo", "Il suo sarcofago", "File:Sarcophagus of Constantia, 4th cent., Vatican Museums (48759142503).jpg", "Il sarcofago di porfido, ai Musei Vaticani", "porfido,",
          credit="Foto Richard Mortel · CC BY 2.0"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:2024-05-09-Mausoleo-di-Santa-Constanza-Via-Nomentana.jpg", credit="Foto Gunnar Klack · CC BY-SA 4.0",
                    zoom=(1.1, 1.0), chip="Santa Costanza, sulla Nomentana"),
    sfx=[],
)

# ---------------------------------------------------------------- Prati 3 · via Crescenzio
s = "prati_3"
STREET[s] = ("Via", "Crescenzio")
V34[s] = dict(
    zone="Prati", subs_from=C(s, "È via"), music="medievale_b",
    hook3={"img": "File:Castel Sant'Angelo at dusk, Rome, Italy.jpg", "credit": "Foto Jebulon · CC0", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Prati · Municipio I"),
        D(s, "dei nobili", "X SECOLO", "il capo dei nobili romani"),
        P(s, "print", "L'imperatore,", "File:Meister des Evangeliars Ottos III. 001.jpg", None, None, credit="Vangelo di Ottone III, intorno al 1000 · pubblico dominio",
          namecard={"title": "Ottone III", "sub": "l'imperatore bambino", "cue": C(s, "Ottone")}),
        D(s, "patrizio dei", "PATRIZIO", "dei Romani"),
        P(s, "print", "governa la città", "File:Castel Sant'Angelo e il ponte antistante, 1549 - Archivio Accademia delle Scienze Torino, Millon 48 14 107.jpg",
          "Roma e Castel Sant'Angelo, in un'incisione del 1549", "città", credit="Incisione di Enea Vico (?), 1549 · pubblico dominio"),
        P(s, "print", "Quando l'imperatore", "File:Gregor V. krönt Otto III..jpg", "Ottone III incoronato dal papa, in una cronaca del Quattrocento", "scende",
          credit="Cronaca di Martino di Troppau, 1460 circa · pubblico dominio"),
        P(s, "photo", "Nel 998", "File:Castel Sant'Angelo in Rome (9).jpg", "998 · Crescenzio si chiude nel castello", "chiude", credit="Foto Krzysztof Golik · CC BY-SA 4.0"),
        P(s, "print", "Resiste", "File:Castel Sant'Angelo, Giovanni Battista Piranesi.jpg", "Ad aprile il castello cade", "cade:", credit="G. B. Piranesi · pubblico dominio"),
        P(s, "photo", "La via che", None, "Via Crescenzio arriva fino al castello", "castello.", file=f"{ROOT}/data/maps/prati_3.png", credit=OSM, zoom=[1.18, 1.1]),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Top of Castel Sant'Angelo.jpg", credit="Foto Livioandronico2013 · CC BY-SA 4.0", zoom=(1.1, 1.0),
                    chip="In cima a Castel Sant'Angelo"),
    sfx=[sfx("battle", C(s, "Resiste"), -18, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Prati 4 · piazza Cavour
s = "prati_4"
STREET[s] = ("Piazza", "Cavour")
V34[s] = dict(
    zone="Prati", subs_from=C(s, "È piazza"), music="otto_3",
    hook3={"img": "File:Statue Cavour front courthouse, Rome, Italy.jpg", "credit": "Foto Jebulon · CC0", "zoom": (1.0, 1.06), "dark": 0.28, "from": (0.5, 0.35)},
    scenes=[
        P(s, "photo", "d'Italia.", "File:Monument to Camillo Benso di Cavour, Rome, Italy.jpg", None, None, credit="Foto Jebulon · CC0", zoom=[1.12, 1.02]),
        plaque(s, "È piazza", "Prati · Municipio I"),
        P(s, "print", "Camillo Benso", "File:Cavour 1841 by Paolo Bozzini.jpg", None, None,
          credit="Paolo Bozzini, 1841 · pubblico dominio", namecard={"title": "Camillo Benso, conte di Cavour", "sub": "1810–1861", "cue": C(s, "Torino")}),
        P(s, "print", "È lui a guidare", "File:Dal ritratto di Camillo Cavour, dipinto da Francesco Hayez.jpg", "Guida il governo del Piemonte", "governo",
          credit="Incisione dal ritratto di Francesco Hayez · pubblico dominio"),
        D(s, "marzo 1861", "25 MARZO 1861", "«la capitale deve essere Roma»"),
        P(s, "print", "dice in Parlamento", "File:Camillo Benso Cavour di Ciseri.jpg", "Cavour nel 1861, ritratto di Antonio Ciseri", "Parlamento",
          credit="Antonio Ciseri, 1861 · pubblico dominio"),
        P(s, "print", "Due giorni dopo", "File:Ritratto del conte Camillo Benso di Cavour.jpg", "«Libera Chiesa in libero Stato»", "libera Chiesa",
          credit="Litografia di Giacinto Pin · pubblico dominio"),
        D(s, "Il 6 giugno", "6 GIUGNO 1861", "a Torino"),
        P(s, "print", "a Torino, muore", "File:Francesco Di Bartolo, ritratto di Camillo Benso conte di Cavour, acquaforte, Archivio Storico della città di Torino.jpg",
          "Muore a cinquant'anni", "cinquant'anni.", credit="Acquaforte di Francesco Di Bartolo · pubblico dominio"),
        P(s, "print", "A Roma la sua", "File:Monumento a Cavour - Roma italiana, 1870-1895 (page 445 crop).jpg", "Il monumento di Stefano Galletti", "1885",
          credit="Illustrazione da «Roma italiana, 1870-1895» · pubblico dominio"),
        P(s, "print", "e la finiscono", "File:Roma, monumento a Camillo Cavour. Xilografia.jpg", "Finito dieci anni dopo", "finiscono", credit="Xilografia d'epoca · CC0"),
        P(s, "photo", "al centro di", "File:Roma - Monumento statua Camillo Benso Conte di Cavour (42766522722).jpg", "Davanti al Palazzaccio", "Palazzaccio.",
          credit="Foto Fred Romero · CC BY 2.0"),
    ],
    closing=closing(s, "E tu, ti", "E tu, ti", img="File:Piazza Cavour Rom2.jpg", credit="Foto Rabax63 · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="I giardini di piazza Cavour"),
    sfx=[],
)

# ---------------------------------------------------------------- Montesacro 3 · via di Sacco Pastore
s = "montesacro_3"
STREET[s] = ("Via", "di Sacco Pastore")
V34[s] = dict(
    zone="Montesacro", subs_from=C(s, "È via"), music="antica_1",
    hook3={"img": "File:Homo neanderthalensis skull - National Museum of Natural History (8587341141).jpg", "credit": "Foto Adam Foster · CC BY 2.0",
           "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "Eppure", "File:Aniene da Ponte Nomentano.JPG", "L'Aniene, a Montesacro", "donna", credit="Foto Patafisik · pubblico dominio"),
        plaque(s, "È via", "Monte Sacro · Municipio III"),
        P(s, "photo", "Sacco Pastore è", None, "Sacco Pastore, lungo l'Aniene", "Aniene.", file=f"{ROOT}/data/maps/montesacro_3_wide.png", credit=OSM, zoom=[1.0, 1.1]),
        D(s, "gli operai", "1929", "un cranio nella cava di ghiaia"),
        P(s, "photo", "Lo portano", "File:National Museum of Natural History (8587341141) CROP.jpg", "È un Neanderthal", "Neanderthal.", credit="Foto Adam Foster · CC BY 2.0"),
        P(s, "photo", "Nel 1935", "File:Skull of Neanderthal from Sacopastore, Welcome to the Neandertals, Brno, 187897.jpg", "1935 · un secondo cranio, a tre metri di profondità",
          "secondo,", credit="Foto Zde · CC BY-SA 4.0"),
        P(s, "photo", "Insieme ai crani", "File:Elephas antiquus Rom (cropped).JPG", "Lo scheletro di un elefante dalle zanne dritte", "elefanti",
          credit="Foto Diagram Lajard · CC0", zoom=[1.25, 1.32], **{"from": [0.45, 0.38], "to": [0.55, 0.38]}),
        P(s, "photo", "qui, allora", "File:Straight tusked elephant Eemian landscape.jpg", "Un elefante dalle zanne dritte, ricostruito", "natura.",
          credit="Brennan Stokkermans · CC BY 4.0"),
        P(s, "photo", "Solo nel 1941", "File:Homo neanderthalensis skull - National Museum of Natural History (8587341141).jpg", "1941 · Saccopastore 1 era una giovane donna", "donna.",
          zoom=[1.2, 1.1]),
        P(s, "photo", "Oggi quella", None, "Sacco Pastore, lungo l'Aniene", "Nomentana.", file=f"{ROOT}/data/maps/montesacro_3.png", credit=OSM, zoom=[1.18, 1.1]),
    ],
    closing=closing(s, "E tu, sapevi", "E tu, sapevi", img="File:Reproducción de Palaeoloxodon antiquus.jpg", credit="Foto Jl FilpoC · CC BY-SA 4.0",
                    zoom=(1.1, 1.0), chip="Un elefante dalle zanne dritte, a grandezza naturale"),
    sfx=[],
)

# ---------------------------------------------------------------- Montesacro 4 · piazza Pier Carlo Talenti
s = "montesacro_4"
STREET[s] = ("Piazza", "Pier Carlo Talenti")
V34[s] = dict(
    zone="Talenti", subs_from=C(s, "È piazza"), music="otto_2",
    hook3={"img": "File:Roma (Q. Monte Sacro Alto) - S. Ponziano 01.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.30},
    scenes=[
        plaque(s, "È piazza", "Talenti · Municipio III"),
        D(s, "il fratello", "I TALENTI", "Pier Carlo, il maggiore,", "e Achille"),
        P(s, "photo", "Nel 1925", "File:Paris - Bonhams 2015 - Lancia Lambda Torpedo Lungo Tourer - 1925 - 001.jpg", "Un'automobile del 1925", "automobile.",
          credit="Foto Thesupermat · CC BY-SA 4.0"),
        P(s, "photo", "La sua famiglia", "File:MAPPA TALENTI.jpg", "Il quartiere Talenti, a nord di Montesacro", "tenuta", credit="Robvnec · CC0"),
        P(s, "print", "negli anni", "File:Evening in the Roman Campagna (c.1899), by Giulio Aristide Sartorio.jpg", "Pecore nella campagna romana (Sartorio, 1899 circa)", "pecore",
          credit="Giulio Aristide Sartorio · pubblico dominio"),
        D(s, "Poi, nei primi", "ANNI '60", "si comincia a costruire"),
        P(s, "photo", "il Comune", None, "Quei terreni, oggi", "terreni.", file=f"{ROOT}/data/maps/montesacro_4_wide.png", credit=OSM, zoom=[1.0, 1.1]),
        P(s, "photo", "È Achille", "File:Roma (Q. Monte Sacro Alto) - S. Liborio 01.JPG", "Talenti, oggi", "quartiere:", credit="Foto Croberto68 · CC BY-SA 3.0"),
        P(s, "photo", "palazzi di quattro", "File:Roma (Q. Monte Sacro Alto) - S. Achille 01.JPG", "Palazzi di pochi piani, a Talenti", "palazzi", credit="Foto Croberto68 · CC BY-SA 3.0"),
        P(s, "photo", "e strade dedicate", "File:Roma (Q. Monte Sacro Alto) - S. Mattia 03.JPG", "Via Corrado Alvaro: uno scrittore", "scrittori.", credit="Foto Croberto68 · CC BY-SA 3.0"),
        P(s, "photo", "Il quartiere prende", "File:Roma (Q. Monte Sacro Alto) - S. Giovanni Crisostomo 01.JPG", "Talenti", "famiglia,", credit="Foto Croberto68 · CC BY-SA 3.0"),
        P(s, "photo", "e la piazza", None, "Piazza Pier Carlo Talenti", "fratello", file=f"{ROOT}/data/maps/montesacro_4_wide.png", credit=OSM, zoom=[1.3, 1.45]),
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("pasture", C(s, "pastori"), -18, -0.2, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Pietralata 3 · via di Rebibbia
s = "pietralata_3"
STREET[s] = ("Via", "di Rebibbia")
V34[s] = dict(
    zone="Rebibbia", subs_from=C(s, "È via"), music="rinasc_2",
    hook3={"img": "File:Artista romano, sigillo del cardinale scipione rebibbia, 1556 ca..JPG", "credit": "Foto Sailko · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Rebibbia · Municipio IV"),
        P(s, "photo", "Il nome richiama", "File:Calco del sigillo del cardinale scipione rebibbia.JPG", "Il sigillo del cardinale Scipione Rebiba", "Rebiba,",
          credit="Foto Sailko · CC BY-SA 3.0"),
        P(s, "print", "che qui,", "File:Ponte Mammolo (77564098).jpg", "Ponte Mammolo, in un'incisione di Giuseppe Vasi", "Mammolo,",
          credit="Giuseppe Vasi · pubblico dominio"),
        D(s, "in Sicilia", "1504", "nasce in Sicilia"),
        P(s, "print", "studia legge", "File:Pope Paul IV – Jacopino Conte (Manner), ca. 1560.jpg", None, None,
          credit="Maniera di Jacopino del Conte · pubblico dominio", namecard={"title": "Gian Pietro Carafa", "sub": "poi papa Paolo IV", "cue": C(s, "Carafa.")}),
        P(s, "photo", "Quando Carafa", "File:Saint Peter's Basilica facade, Rome, Italy.jpg", "San Pietro: Carafa diventa papa Paolo IV", "Quarto,", credit="Foto Jebulon · CC0"),
        P(s, "photo", "lo nomina", "File:Artista romano, sigillo del cardinale scipione rebibbia, 1556 ca..JPG", "Il sigillo del cardinale Rebiba, 1556 circa", "cardinale.",
          zoom=[1.15, 1.05]),
        D(s, "Ma la sorpresa", "SECOLI DOPO", "la sorpresa"),
        P(s, "print", "Ogni vescovo", "File:Paolo Veronese - La consacrazione di San Nicola (National Gallery, London).jpg",
          "Un vescovo consacrato: «La consacrazione di san Nicola», Veronese", "consacrato", credit="Paolo Veronese · pubblico dominio", zoom=[1.0, 1.1]),
        D(s, "Risalendo", "UNA CATENA", "da vescovo a vescovo"),
        D(s, "più del", "98%", "dei vescovi di oggi", "risale a lui"),
        P(s, "photo", "arriva a lui", "File:Rome - St.Peter's Basilica - Facade - Balcony 0465a.jpg", "La loggia di San Pietro: anche il papa", "compreso.",
          credit="Foto NormanB · CC BY-SA 3.0"),
        P(s, "photo", "Oltre Rebiba", "File:Calco del sigillo del cardinale scipione rebibbia.JPG", "Oltre Rebiba, la catena si perde", "andare.", zoom=[1.2, 1.1]),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Roma Metropolitana B - Stazione Rebibbia 01.JPG", credit="Foto Croberto68 · CC BY-SA 3.0",
                    zoom=(1.1, 1.0), chip="Rebibbia, oggi"),
    sfx=[sfx("bells_n", C(s, "cardinale."), -18, 0.0, dur=3.5, fade_out=1.5)],
)

# ---------------------------------------------------------------- Pietralata 4 · via di Casal de' Pazzi
s = "pietralata_4"
STREET[s] = ("Via", "di Casal de' Pazzi")
V34[s] = dict(
    zone="Casal de' Pazzi", subs_from=C(s, "È via"), music="rinasc_3",
    hook3={"img": "File:Palazzo pazzi dell'accademia colombaria, stemma pazzi.JPG", "credit": "Foto Sailko · CC BY 2.5", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Casal de' Pazzi · Municipio IV"),
        P(s, "photo", "I Pazzi sono", "File:Palazzo pazzi della congiura 02.JPG", "Palazzo Pazzi, a Firenze", "fiorentini.", credit="Foto Sailko · CC BY-SA 3.0"),
        P(s, "photo", "Nel Quattrocento", None, "Casal de' Pazzi", "nome.", file=f"{ROOT}/data/maps/pietralata_4.png", credit=OSM, zoom=[1.25, 1.32]),
        P(s, "print", "A Firenze però", "File:Portrait of Lorenzo de' Medici, the Magnificent (1449–1492), by Giorgio Vasari - Uffizi Gallery.jpg", None, None,
          credit="Giorgio Vasari · pubblico dominio", namecard={"title": "Lorenzo de' Medici", "sub": "il Magnifico, ritratto di Vasari", "cue": C(s, "Medici,")}),
        P(s, "print", "Il 26 aprile", "File:Conrad Ermisch - Pazzi conspiracy in 1478.jpg", "26 aprile 1478 · la congiura dei Pazzi (Conrad Ermisch)", "attaccano",
          credit="Conrad Ermisch · pubblico dominio"),
        P(s, "print", "Giuliano muore", "File:Sandro Botticelli - Giuliano de' Medici (Gemäldegalerie Berlin).jpg", None, None,
          credit="Sandro Botticelli · pubblico dominio", namecard={"title": "Giuliano de' Medici", "sub": "ritratto di Botticelli", "cue": C(s, "Giuliano muore")}),
        P(s, "photo", "La vendetta", "File:To Commemorate the Pazzi Conspiracy, 1478 MET 55344.jpg", "La medaglia per ricordare la congiura, 1478", "beni.",
          credit="Bertoldo di Giovanni, Metropolitan Museum · CC0"),
        D(s, "la condanna", "CONDANNA", "della memoria"),
        P(s, "photo", "il loro nome", "File:Palazzo pazzi dell'accademia colombaria, stemma pazzi.JPG", "Lo stemma dei Pazzi, a Firenze", "stemmi", zoom=[1.12, 1.02]),
        P(s, "photo", "perfino dalle", "File:Firenze, fiorino d'oro, 1323.jpg", "Un fiorino d'oro di Firenze", "monete.", credit="Foto Sailko · CC BY 3.0"),
        P(s, "photo", "Firenze li", "File:Museo Casal de' Pazzi esterno.JPG", "Il museo di Casal de' Pazzi, a Roma", "Roma,", credit="Foto Carlomorino · CC BY-SA 3.0"),
    ],
    closing=closing(s, "E tu, hai", "E tu, hai"),
    sfx=[sfx("riot", C(s, "attaccano"), -17, -0.2, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Centocelle 3 · via dei Gordiani
s = "centocelle_3"
STREET[s] = ("Via", "dei Gordiani")
V34[s] = dict(
    zone="Gordiani", subs_from=C(s, "È via"), music="antica_4",
    hook3={"img": "File:Villa Gordiani Mausoleo e parco.jpg", "credit": "Foto Roberta G.Ma. · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Gordiani · Municipio V"),
        P(s, "photo", "Sono tre", "File:Roman Coin, Sestertius of Gordian III (FindID 576332).jpg", "Gordiano III, il nipote, su una moneta", "nipote,",
          credit="Portable Antiquities Scheme · CC BY-SA 2.0"),
        P(s, "photo", "Il primo, Gordiano", "File:Bust of Gordian I - Palazzo Nuovo - Musei Capitolini - Rome 2016 (2).jpg", None, None, credit="Foto José Luiz · CC BY-SA 4.0",
          namecard={"title": "Gordiano I", "sub": "il nonno · busto ai Musei Capitolini", "cue": C(s, "Gordiano,")}),
        P(s, "photo", "Nel 238", "File:Sesterzio in rame di Gordiano I.jpg", "238 · imperatore: una sua moneta", "imperatore,", credit="Foto CRIX · CC BY-SA 4.0"),
        P(s, "photo", "insieme al figlio", "File:Denarius of Gordian II.jpg", "Gordiano II, il figlio, su una moneta", "figlio.", credit="Foto CNG · CC BY-SA 2.5"),
        P(s, "photo", "Ma il figlio", "File:Antonine baths ruins Karthago.JPG", "Cartagine: qui il figlio muore in battaglia", "battaglia,", credit="Foto Benreis · CC BY 3.0"),
        D(s, "dopo appena", "20 GIORNI", "di regno"),
        P(s, "photo", "La famiglia aveva", "File:Villa Gordiani (Roma).jpg", "Villa Gordiani, sulla Prenestina", "Prenestina.", credit="Foto Silvio Pietrosanti · CC BY-SA 4.0"),
        P(s, "photo", "Gli storici", "File:Villa gordiani tor de schiavi 01.jpg", "I resti della villa dei Gordiani", "colonne,", credit="Foto Federico Di Iorio · CC BY-SA 3.0"),
        P(s, "photo", "e terme", "File:Villa Gordiani - Tor de' Schiavi 6.jpg", "Tor de' Schiavi, nel parco", "terme", credit="Foto Felice Zingarelli · CC BY-SA 4.0"),
        P(s, "photo", "Oggi i suoi", "File:Villa Gordiani, veduta complessiva.jpg", "Villa Gordiani, oggi un parco", "parco,", credit="Foto Lukebdb76 · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Villa Gordiani vista.jpg", credit="Foto Francesco Chiarosi · CC BY-SA 4.0", zoom=(1.1, 1.0), chip="Villa Gordiani"),
    sfx=[sfx("battle", C(s, "battaglia,"), -19, -0.3, dur=3.5, fade_out=1.5)],
)

# ---------------------------------------------------------------- Centocelle 4 · via di San Marcellino (Tor Pignattara)
s = "centocelle_4"
STREET[s] = ("Via", "di San Marcellino")
V34[s] = dict(
    zone="Tor Pignattara", subs_from=C(s, "È via"), music="antica_2",
    hook3={"img": "File:Mausoleo di Elena 2.jpg", "credit": "Foto Geosergio · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Tor Pignattara · Municipio V"),
        P(s, "print", "Marcellino è", "File:Christ between Peter and Paul, the Lamb of God between saints, Catacombs of Saints Marcellinus and Peter, from the 1903 book Die Malereien der Katakomben Roms (Tafeln) by Wilpert, Joseph.jpg",
          "Un affresco delle catacombe dei santi Marcellino e Pietro", "romano,", credit="Affresco del IV-V secolo, da Wilpert · pubblico dominio"),
        P(s, "photo", "durante le persecuzioni", "File:Bust of Diocletian, Istanbul Archaeological Museums.jpg", None, None, credit="Foto Yair-haklai · CC BY-SA 4.0",
          namecard={"title": "Diocleziano", "sub": "l'imperatore delle persecuzioni", "cue": C(s, "Diocleziano,")}),
        P(s, "print", "Li seppelliscono", "File:Catacombe dei Santi Marcellino e Pietro. Graven, GD009629.jpg", "Le catacombe dei santi Marcellino e Pietro", "Labicana,",
          credit="Diapositiva d'epoca, Università di Lovanio · pubblico dominio"),
        D(s, "chiamata ai", "AI DUE ALLORI", "la tenuta imperiale"),
        P(s, "photo", "che arrivava", None, "Fino a Centocelle", "Centocelle.", file=f"{ROOT}/data/maps/centocelle_4.png", credit=OSM, zoom=[1.0, 1.12]),
        P(s, "photo", "Sopra quelle", "File:Mausoleo di Elena WLM18 06.jpg", "Il mausoleo, accanto alla basilica", "mausoleo:", credit="Foto Saverio.G · CC BY-SA 4.0"),
        P(s, "photo", "ci verrà", "File:St. Peter's Basilica, Statue of St. Helena by Andrea Bolgi (48466447396).jpg", None, None,
          credit="Foto Gary Todd · pubblico dominio", namecard={"title": "Elena", "sub": "madre di Costantino (statua di Andrea Bolgi)", "cue": C(s, "Elena.")}),
        P(s, "photo", "Per alleggerire", "File:Mausoleo di S. Elena - particolare.JPG", "Le anfore nel cemento della cupola: le pignatte", "pignatte.",
          credit="Foto E. Ranalletta · pubblico dominio"),
        P(s, "photo", "Da lì il nome", "File:Mausoleo di Elena WLM18 52.jpg", "Il mausoleo di Elena, a Tor Pignattara", "Pignattara.", credit="Foto Saverio.G · CC BY-SA 4.0"),
        D(s, "Nel nono", "IX SECOLO", "le reliquie partono", "per la Francia"),
        P(s, "photo", "la Francia,", "File:Einhardsbasilika St. Marcellinus und Petrus (Seligenstadt).jpg", "Seligenstadt, Germania: la basilica dei santi Marcellino e Pietro", "Germania.",
          credit="Foto Freak-Line-Community · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Mausoleo di Elena WLM18 27.jpg", credit="Foto Saverio.G · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Il mausoleo di Elena"),
    sfx=[],
)

# ---------------------------------------------------------------- Torre Angela 3 · via di Tor Bella Monaca
s = "torreangela_3"
STREET[s] = ("Via", "di Tor Bella Monaca")
V34[s] = dict(
    zone="Tor Bella Monaca", subs_from=C(s, "È via"), music="medievale_a",
    hook3={"img": "File:Rita da Cascia, in volo verso l'Assoluto, illustrazione di G. Guida.jpg", "credit": "Giovanni Guida, 2020 · CC BY 3.0", "zoom": (1.0, 1.07), "dark": 0.38},
    scenes=[
        plaque(s, "È via", "Tor Bella Monaca · Municipio VI"),
        P(s, "photo", "citata per", "File:TORBELLAM25A.jpg", "1317 · la prima notizia della torre", "1317.", credit="Foto indeciso42, 1988 · CC BY-SA 4.0"),
        D(s, "un uomo,", "UN UOMO", "non una suora"),
        P(s, "photo", "Un altro della", "File:TORBELLAM15A.jpg", "Via di Tor Bella Monaca, 1988", "Monaco.", credit="Foto indeciso42 · CC BY-SA 4.0"),
        P(s, "print", "Nel Cinquecento", "File:Exterieur van de Basiliek van Santa Maria Maggiore met links een Mariabeeld op een zuil Roma - Basilica di Santa Maria Maggiore - Facciata (IV secolo) (Restaurata piu volte) (titel op object), RP-F-F01141-EJ.jpg",
          "La torre passa a Santa Maria Maggiore", "Maggiore,", credit="Fotografia del 1900 circa, Rijksmuseum · CC0"),
        D(s, "monacha,", "PALA MONACHA", "nel Cinquecento"),
        D(s, "Bella Monica,", "BELLA MONICA", "Belle Monache, nel Seicento"),
        P(s, "photo", "Monache.", "File:Rita da Cascia, in volo verso l'Assoluto, illustrazione di G. Guida.jpg", "Santa Rita da Cascia (illustrazione di Giovanni Guida)", "Rita",
          zoom=[1.12, 1.02]),
        P(s, "photo", "in viaggio", "File:Santa Rita da Cascia alle Vergini (Cupola).jpg", "Santa Rita da Cascia alle Vergini, a Roma", "Roma",
          credit="Foto Castro Pretorio · CC BY-SA 4.0"),
        P(s, "photo", "La torre esiste", None, "Via di Torrenova", "Torrenova.", file=f"{ROOT}/data/maps/torreangela_3_torrenova.png", credit=OSM, zoom=[1.0, 1.12]),
        P(s, "photo", "Nel Novecento", "File:TORBELLAM30A.jpg", "Tor Bella Monaca nel Novecento (1988)", "Novecento", credit="Foto indeciso42 · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, la", "E tu, la", img="File:Tor Bella Monaca (27150988A).jpg", credit="Foto indeciso42, 1988 · CC BY-SA 4.0", zoom=(1.1, 1.0),
                    chip="Tor Bella Monaca"),
    sfx=[sfx("bells_n", C(s, "Maggiore,"), -18, 0.0, dur=3.5, fade_out=1.5)],
)

# ---------------------------------------------------------------- Torre Angela 4 · viale Duilio Cambellotti
s = "torreangela_4"
STREET[s] = ("Viale", "Duilio Cambellotti")
V34[s] = dict(
    zone="Torre Angela", subs_from=C(s, "È viale"), music="otto_4",
    hook3={"img": "File:Duilio cambellotti, il buttero, 1924, in bucchero.jpg", "credit": "Opera di Duilio Cambellotti, foto Sailko · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "invece di", "File:“Civette” di Duilio Cambellotti.jpg", None, None, credit="Opera di Duilio Cambellotti, foto Giulio09445 · CC BY-SA 4.0"),
        plaque(s, "È viale", "Torre Angela · Municipio VI"),
        D(s, "Roma nel", "1876", "nasce a Roma"),
        P(s, "photo", "Non frequenta", "File:Duilio cambellotti, veilleuse delle civette, 1924.jpg", "Lampada con le civette, 1924", "autodidatta.",
          credit="Opera di Duilio Cambellotti, foto Sailko · CC BY-SA 4.0"),
        P(s, "photo", "Disegna mobili", "File:MBAM 2004.143, lectern by Duilio Cambellotti.JPG", "Un suo leggio, 1923", "mobili,",
          credit="Opera di Duilio Cambellotti, foto Sandstein · CC BY-SA 4.0"),
        P(s, "photo", "manifesti, scene", "File:Plastico di Duilio Cambellotti per l'Edipo a Colono (1936).jpg", "Una sua scena per il teatro (1936)", "teatro.",
          credit="Da «Le vie d'Italia», 1936, foto Davide Mauro · CC BY-SA 4.0"),
        P(s, "photo", "E nei suoi", "File:Duilio cambellotti, vaso con i corvi, 1927, bucchero.jpg", "Vaso con i corvi, 1927", "lavori",
          credit="Opera di Duilio Cambellotti, foto Sailko · CC BY-SA 4.0"),
        D(s, "la spiga", "LA SPIGA", "di grano"),
        P(s, "photo", "Perché la sua", "File:Duilio cambellotti, mandria, 1915 (roma, archivio d. cambellotti) 01.jpg", "La mandria, 1915: la campagna nelle sue opere", "campagna:",
          credit="Opera di Duilio Cambellotti, foto Sailko · CC BY-SA 4.0"),
        D(s, "Nel 1905", "1905", "con Sibilla Aleramo e Giovanni Cena"),
        P(s, "photo", "Sibilla", "File:Duilio cambellotti, mattonella della capanna (villaggio), 1910-12 (roma, archivio cambellotti).jpg",
          "Le capanne dell'Agro: una sua mattonella, 1910-12", "contadini,", credit="Opera di Duilio Cambellotti, foto Francesco Bini · CC BY-SA 4.0"),
        P(s, "print", "ai margini", "File:Shepherdesses with shepherd dog crossing a ford in the Roman Campagna (1883), by András Markó (cropped).jpg",
          "La campagna romana, dipinta nel 1883", "paludi", credit="András Markó · pubblico dominio"),
        P(s, "print", "E nel 1911", "File:Esposizione Roma 1911 1.jpg", "Roma, l'Esposizione del 1911", "mostra", credit="Rivista del 1911 · pubblico dominio"),
        P(s, "photo", "Oggi su viale", "File:Roma - Chiesa di Santa Maria Madre del Redentore - 2023-09-18 15-18-20 001.jpg", "Santa Maria Madre del Redentore, su viale Cambellotti",
          "chiesa", credit="Foto GiovanniQRoma · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("pasture", C(s, "campagna:"), -19, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Cinecittà 3 · viale Appio Claudio
s = "cinecitta_3"
STREET[s] = ("Viale", "Appio Claudio")
V34[s] = dict(
    zone="Appio Claudio", subs_from=C(s, "È viale"), music="antica_3",
    hook3={"img": "File:Appio Claudio Cieco in Senato.jpg", "credit": "Cesare Maccari · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        P(s, "print", "con un solo", "File:Appius Claudius Caecus replies to Cineas to leave Italy first and then negotiate peace (unknown date), by Giuseppe Sciuti.jpg", None, None,
          credit="Giuseppe Sciuti · pubblico dominio", zoom=[1.0, 1.06]),
        plaque(s, "È viale", "Appio Claudio · Municipio VII"),
        P(s, "photo", "Appio Claudio è", "File:Elogio di appio claudio cieco.JPG", "Il suo elogio, inciso nel marmo in età augustea", "Cristo.", credit="Foto Sailko · CC BY 2.5"),
        P(s, "photo", "Da censore", "File:Arte augustea, elogio di appio claudio cieco in bronzo con cornice non pertinente.JPG", "312 a.C. · censore: il Senato si apre ai figli dei liberti",
          "312,", credit="Foto Sailko · CC BY-SA 3.0", zoom=[1.05, 1.15]),
        P(s, "photo", "A lui si devono", "File:Rome Lazio Via Appia Antica.jpg", "La via Appia", "Appia.", credit="Foto Nicholas Hartmann · CC BY-SA 4.0"),
        P(s, "photo", "Da vecchio", "File:Appio Claudio Cieco in Senato.jpg", "Appio Claudio, cieco, accompagnato in Senato (Maccari)", "cieco:", zoom=[1.15, 1.05]),
        P(s, "photo", "Nel 280", "File:Pyrrhus MAN Napoli Inv6150 n03.jpg", None, None, credit="Foto Marie-Lan Nguyen · pubblico dominio",
          namecard={"title": "Pirro", "sub": "re dell'Epiro", "cue": C(s, "Pirro,")}),
        P(s, "print", "Appio Claudio si fa", "File:Appius Claudius Caecus replies to Cineas to leave Italy first and then negotiate peace (unknown date), by Giuseppe Sciuti.jpg",
          "Il no alla pace con Pirro (Giuseppe Sciuti)", "respingere.", zoom=[1.15, 1.05]),
        P(s, "photo", "Secondo Cicerone", "File:M. Tullius Cicero, Capitoline Museum, Rome (cropped).jpg", None, None, credit="Foto Wilfredor · CC0",
          namecard={"title": "Cicerone", "sub": "busto ai Musei Capitolini", "cue": C(s, "Cicerone,")}),
        D(s, "latino mai", "IL PRIMO", "testo latino trascritto", "e conservato"),
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("murmur", C(s, "Senato,"), -19, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Cinecittà 4 · via di Torre del Fiscale
s = "cinecitta_4"
STREET[s] = ("Via", "di Torre del Fiscale")
V34[s] = dict(
    zone="Tor Fiscale", subs_from=C(s, "È via"), music="rinasc_1",
    hook3={"img": "File:Tor Fiscale Rome 1.jpg", "credit": "Foto Flazaza · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Tor Fiscale · Municipio VII"),
        P(s, "photo", "La torre è", "File:Tor Fiscale Rome 2.jpg", "Duecento: una torre per controllare le terre", "terre,", credit="Foto Flazaza · CC BY-SA 4.0"),
        P(s, "photo", "proprio dove", "File:Acquedotto Felice e Torre del Fiscale.jpg", "La torre, sopra gli acquedotti", "Marcio.", credit="Foto Laura Spizzichino · CC BY-SA 4.0"),
        P(s, "photo", "Passa di mano", "File:PARCO TORRE DEL FISCALE. 1.jpg", "Il parco di Tor Fiscale", "secoli,", credit="Foto Frederick Sporchia · CC BY-SA 4.0"),
        D(s, "Filippo Foppi", "FILIPPO FOPPI", "tesoriere del papa"),
        P(s, "photo", "papa. Il tesoriere", "File:Tor Fiscale Rome 1.jpg", "Il tesoriere si chiamava «il fiscale»", "fiscale:", zoom=[1.15, 1.05]),
        P(s, "photo", "da quel momento", "File:Tor Fiscale Park1.JPG", "La tenuta del Fiscale, oggi un parco", "Fiscale.", credit="Autore non indicato · CC0"),
        P(s, "photo", "Duemila anni", "File:Aqua Claudia 09.jpg", "L'acquedotto Claudio", "acquedotti.", credit="Foto Chris 73 · CC BY-SA 3.0"),
        P(s, "photo", "E dagli anni", "File:Aqua Felice south of Torre del fiscale.jpg", "L'acquedotto Felice", "archi,", credit="Foto Chris 73 · CC BY-SA 3.0", zoom=[1.3, 1.4]),
        D(s, "vivevano in", "BARACCHE", "centinaia di famiglie", "venute dal Sud"),
        P(s, "photo", "Sud.", "File:PARCO TORRE DEL FISCALE 2.jpg", "Gli archi, nel parco", "loro,", credit="Foto Frederick Sporchia · CC BY-SA 4.0"),
        P(s, "photo", "un prete,", "File:PARCO TORRE DEL FISCALE 3.jpg", "Gli archi dell'acquedotto, nel parco", "Sardelli,", credit="Foto Frederick Sporchia · CC BY-SA 4.0"),
        D(s, "la Scuola 725", "SCUOLA 725", "1969 · don Roberto Sardelli"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:PARCO TORRE DEL FISCALE 1.jpg", credit="Foto Frederick Sporchia · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Il parco di Tor Fiscale"),
    sfx=[],
)

# ---------------------------------------------------------------- Garbatella 3 · via di Sant'Adautto
s = "garbatella_3"
STREET[s] = ("Via", "di Sant'Adautto")
V34[s] = dict(
    zone="Garbatella", subs_from=C(s, "È via"), music="antica_4",
    hook3={"img": "File:Carlo Innocenzo Carlone - The Glorification of St. Felix and St. Adauctus - Google Art Project.jpg",
           "credit": "Carlo Innocenzo Carlone · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "tra Garbatella e San Paolo · Municipio VIII"),
        P(s, "print", "Una leggenda", "File:Martyrium der hl. Felix und Adauctus - Carlo Carloni - Wallraf-Richartz-Museum & Fondation Corboud-7478 (without frame).jpg",
          "Il martirio di Felice e Adautto (Carlo Carlone)", "Felice", credit="Carlo Carlone, 1759 · pubblico dominio"),
        P(s, "photo", "uno sconosciuto", "File:Parrocchiale San Felice del Benaco paliotto.jpg", "Il martirio, su un altare di San Felice del Benaco", "sconosciuto",
          credit="Foto Wolfgang Moroder · CC BY-SA 4.0", zoom=[1.2, 1.3]),
        P(s, "photo", "Di quell'uomo", "File:Parrocchiale San Felice del Benaco pala del Romanino.jpg", "Felice e Adautto, nella pala del Romanino", "nome:",
          credit="Foto Wolfgang Moroder · CC BY-SA 4.0"),
        D(s, "adauctus,", "ADAUCTUS", "«l'aggiunto»"),
        P(s, "print", "Ma un carme", "File:Damasus I. Damaso I, santo e papa.jpg", None, None,
          credit="Cromolitografia dell'Ottocento · CC0", namecard={"title": "Papa Damaso", "sub": "in una cromolitografia dell'Ottocento", "cue": C(s, "Damaso,")}),
        D(s, "dice che erano", "FRATELLI", "e preti tutti e due"),
        P(s, "photo", "due. Li", None, "Le catacombe di Commodilla, qui vicino", "Commodilla,", file=f"{ROOT}/data/maps/garbatella_3_cat.png", credit=OSM,
          zoom=[1.1, 1.18]),
        P(s, "photo", "Nella cripta", "File:Parrocchiale San Felice del Benaco la gloria dei martiri.jpg", "La gloria dei due martiri, affresco di Carlone", "cripta",
          credit="Foto Wolfgang Moroder · CC BY-SA 4.0"),
        D(s, "non dicere", "NON DICERE", "ille secrita a bboce"),
        P(s, "photo", "bboce,", "File:Agnello che benedice i pani, metà del IV secolo, affresco 40x28cm catacomba di commodilla, roma.jpg",
          "Nella catacomba di Commodilla: un affresco del IV secolo", "voce.", credit="Affresco del IV secolo · pubblico dominio"),
        D(s, "in volgare,", "IN VOLGARE", "la più antica scritta", "che conosciamo"),
        P(s, "photo", "L'ingresso", None, "L'ingresso, nel parco di Commodilla", "Garbatella.", file=f"{ROOT}/data/maps/garbatella_3_cat.png", credit=OSM,
          zoom=[1.3, 1.4], **{"from": [0.45, 0.5], "to": [0.45, 0.52]}),
    ],
    closing=closing(s, "E tu, ci", "E tu, ci"),
    sfx=[sfx("quill", C(s, "graffia"), -14, 0.0)],
)

# ---------------------------------------------------------------- Garbatella 4 · largo Alvaro Amici
s = "garbatella_4"
STREET[s] = ("Largo", "Alvaro Amici")
V34[s] = dict(
    zone="Garbatella", subs_from=C(s, "È largo"), music="otto_1",
    hook3={"img": "File:Garbatella 01646.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.30},
    scenes=[
        P(s, "photo", "che vendette", "File:45 rpm Single Record.jpg", None, None, credit="Foto Erik Henning Edvardsen · CC BY-SA 4.0", zoom=[1.05, 1.18]),
        plaque(s, "È largo", "Garbatella · Municipio VIII"),
        P(s, "photo", "Alvaro Amici nasce", "File:GARBATELLA113A.jpg", "Roma, 1936", "1936", credit="Foto indeciso42 · CC BY-SA 4.0"),
        P(s, "photo", "e passa l'infanzia", "File:Garbatella 01646.JPG", "La Garbatella", "Garbatella,", zoom=[1.15, 1.05]),
        D(s, "Durante l'occupazione", "1943-44", "l'occupazione tedesca"),
        P(s, "print", "la sua famiglia", "File:Garbatella 2 giustino.jpg", "La Garbatella, in una cartolina d'epoca", "ebrei,", credit="Cartolina d'epoca · pubblico dominio"),
        P(s, "photo", "Lui comincia", "File:Roma06 flickr.jpg", "La Garbatella", "elementari.", credit="Foto mafe · CC BY-SA 2.0"),
        P(s, "print", "Poi la voce", "File:Saltarelle by Bartolomeo Pinelli.jpg", "La musica popolare romana (Bartolomeo Pinelli)", "stornelli,",
          credit="Bartolomeo Pinelli · pubblico dominio"),
        P(s, "photo", "esce il suo", "File:45 rpm Single Record.jpg", "1962 · «Stornelli romani», il primo disco", "disco,", zoom=[1.0, 1.1]),
        D(s, "vende un milione", "1.000.000", "di copie"),
        P(s, "photo", "Il disco d'oro", "File:45 rpm Single Record.jpg", "«Troppo sboccati»: niente disco d'oro", "sboccati.", zoom=[1.2, 1.1]),
        P(s, "photo", "Tra il 1980", "File:Teatro Palladium Roma.JPG", "Il teatro Palladium, alla Garbatella", "Palladium", credit="Foto LPLT · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, quale", "E tu, quale", img="File:Roma Garbatella teatro Palladium.jpg", credit="Foto Blackcat · CC BY-SA 4.0", zoom=(1.1, 1.0)),
    sfx=[sfx("applause", C(s, "Palladium"), -18, 0.3, dur=3.0, fade_out=1.2)],
)

# ---------------------------------------------------------------- Torrino 3 · piazza Guglielmo Marconi (EUR)
s = "torrino_3"
STREET[s] = ("Piazza", "Guglielmo Marconi")
V34[s] = dict(
    zone="EUR", subs_from=C(s, "È piazza"), music="otto_3",
    hook3={"img": "File:Obelisco Guglielmo Marconi.JPG", "credit": "Foto LivioAndronico · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che da Roma", "File:Brazil-00984 - Christ the Redeemer (48979386227).jpg", None, None, credit="Foto Dennis G. Jarvis · CC BY-SA 2.0", zoom=[1.0, 1.08]),
        plaque(s, "È piazza", "EUR, a due passi dal Torrino · Municipio IX"),
        D(s, "Bologna nel", "1874", "nasce a Bologna"),
        P(s, "photo", "e diventa", "File:Centro Radio di Coltano antenne 1924.jpg", "La radio: le antenne di Coltano, 1924", "radio.", credit="Foto Passiflora41 · CC BY-SA 3.0"),
        D(s, "Il 12 ottobre", "12 OTTOBRE 1931", "da Roma a Rio"),
        P(s, "photo", "dalla stazione", "File:Palazzo Marconi.jpg", "Coltano, vicino a Pisa: il centro radio", "Pisa,", credit="Foto LoneWolf1976 · CC BY-SA 3.0"),
        P(s, "photo", "che lo rilancia", "File:Brazil-00979 - Christ the Redeemer (48978647678).jpg", "Il Cristo Redentore, a Rio de Janeiro", "Redentore.",
          credit="Foto Dennis G. Jarvis · CC BY-SA 2.0"),
        D(s, "muore a Roma", "1937", "muore a Roma"),
        P(s, "photo", "Due anni", "File:EUR Obelisco Guglielmo Marconi 1.jpg", "L'obelisco di Arturo Dazzi", "Dazzi", credit="Foto Blackcat · CC BY-SA 3.0"),
        D(s, "arriva la guerra", "LA GUERRA", "i lavori si fermano"),
        P(s, "photo", "Nel dopoguerra", "File:L'Obelisco Marconi - panoramio.jpg", "C'è chi lo vuole abbattere", "abbattere.", credit="Foto trolvag · CC BY-SA 3.0"),
        P(s, "photo", "Dazzi resiste", "File:Piazza Guglielmo Marconi square at EUR, Rome.02.jpg", "Inaugurato nel dicembre 1959", "1959.", credit="Foto CAPTAIN RAJU · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Obelisco di marconi 01.JPG", credit="Foto Sailko · CC BY 3.0", zoom=(1.1, 1.0), chip="L'obelisco, all'EUR"),
    sfx=[],
)

# ---------------------------------------------------------------- Torrino 4 · piazzale Enrico Mattei (EUR)
s = "torrino_4"
STREET[s] = ("Piazzale", "Enrico Mattei")
V34[s] = dict(
    zone="EUR", subs_from=C(s, "È piazzale"), music="otto_2",
    hook3={"img": "File:Paolo Monti - Servizio fotografico (Roma, 1967) - BEIC 6364270.jpg", "credit": "Foto Paolo Monti, 1967 · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È piazzale", "EUR, a due passi dal Torrino · Municipio IX"),
        P(s, "photo", "Enrico Mattei è", "File:Pumpjack operating at an oil well in Natchez, Mississippi.jpg", "Un pozzo di petrolio", "petrolio,", credit="Foto Calstanhope · CC BY-SA 4.0"),
        D(s, "l'Ente", "ENI", "Ente Nazionale Idrocarburi"),
        P(s, "photo", "Poi il metano", "File:Cavenago d'Adda (LO) - frazione Caviaga - via Gas.jpg", "Caviaga, in Lombardia: il pozzo di metano n. 1", "metano:",
          credit="Foto Arbalete · pubblico dominio"),
        P(s, "photo", "la produzione", "File:Vista corte.JPG", "Cortemaggiore, 1949: il pozzo trova gas e petrolio", "previsione.", credit="Foto Federico Ferri · CC BY-SA 3.0"),
        D(s, "l'Agip si", "1952", "l'Agip cambia simbolo"),
        D(s, "il cane a sei zampe.", "IL CANE A SEI ZAMPE", "il nuovo simbolo"),
        P(s, "photo", "per la sede", "File:Roma Palazzo ENI EUR.jpg", "1959-1962: la sede dell'ENI", "1962,", credit="Foto Blackcat · pubblico dominio"),
        P(s, "photo", "all'EUR si alza", "File:Palazzo ENI Eur Fermi.jpg", "Il Palazzo di vetro", "vetro:", credit="Foto Kaga tau · CC BY-SA 4.0"),
        D(s, "ottantacinque", "85,5 METRI", "d'altezza"),
        P(s, "photo", "ventidue piani", "File:2019-06 Roma (107).jpg", "22 piani", "piani.", credit="Foto Marek Mróz · CC BY 4.0"),
        P(s, "photo", "Per cinquant'anni", "File:Roma Laghetto EUR e Palazzo ENI.jpg", "Dopo San Pietro, il più alto di Roma", "Roma.", credit="Foto Blackcat · CC BY-SA 3.0"),
        D(s, "Mattei muore", "1962", "muore Enrico Mattei"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Roma EUR veduta Laghetto.jpg", credit="Foto Blackcat · CC BY-SA 3.0", zoom=(1.12, 1.0), chip="Il laghetto dell'EUR"),
    sfx=[],
)

# ---------------------------------------------------------------- Ostia 3 · viale Paolo Orlando
s = "ostia_3"
STREET[s] = ("Viale", "Paolo Orlando")
V34[s] = dict(
    zone="Ostia", subs_from=C(s, "È viale"), music="otto_4",
    hook3={"img": "File:Old railcar of Rome-Ostia line (507557069).jpg", "credit": "Foto LHOON · CC BY-SA 2.0", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È viale", "Lido di Ostia · Municipio X"),
        P(s, "photo", "comincia a lavorare", "File:Livorno Cantiere Luigi orlando 04 @chesi.JPG", "Livorno: il cantiere navale Orlando", "Livorno.",
          credit="Foto Piergiuliano Chesi · CC BY 3.0"),
        D(s, "1907 al", "1907-1920", "assessore di Roma"),
        P(s, "print", "è assessore", "File:Campagna di Roma olim Latium.jpg", "L'Agro romano, in una carta antica", "l'Agro", credit="Carta del Seicento · pubblico dominio"),
        D(s, "E ha un'idea", "UN'IDEA FISSA", "Roma, città di mare"),
        P(s, "photo", "Roma non deve", "File:Villa papagni 3.jpg", "Il mare di Roma, a Ostia", "uffici,", credit="Foto Panek · CC BY-SA 4.0"),
        P(s, "print", "ma anche una", "File:Veduta della spiaggia marittima da Roma a Napoli - delineate da Luigi Giachi - btv1b53233209h.jpg",
          "La costa di Roma, in una veduta antica", "porto", credit="Luigi Giachi, BnF · pubblico dominio", zoom=[1.0, 1.0], **{"from": [0.1, 0.5], "to": [0.3, 0.5]}),
        D(s, "il Comitato", "PRO ROMA MARITTIMA", "il comitato di Paolo Orlando"),
        P(s, "photo", "lavora alla", "File:Plac marka ancjusza roma it 20.jpg", "Lido di Ostia, piazza Anco Marzio", "bonifica", credit="Foto Panek · CC BY-SA 4.0"),
        D(s, "Nel 1910", "1910", "il piano della nuova Ostia"),
        P(s, "print", "il piano della", "File:Cittàgiardinoostia.jpg", "Il piano della nuova Ostia", "piano", credit="Piano di Paolo Orlando · pubblico dominio"),
        P(s, "photo", "È lui a fondare", "File:Villa papagni piazza anco marzio.jpg", "Villa Papagni, a Lido di Ostia", "Ostia,", credit="Foto Panek · CC BY-SA 4.0"),
        P(s, "photo", "e a ideare", "File:Old railcar of Rome-Ostia line (507557069).jpg", "La ferrovia Roma-Lido", "ferrovia", zoom=[1.15, 1.05]),
    ],
    closing=closing(s, "E tu, quante", "E tu, quante", img="File:Giardino Paolo Orlando.jpg", credit="Foto Panek · CC BY-SA 4.0", zoom=(1.1, 1.0),
                    chip="Il giardino Paolo Orlando, alla stazione del Lido"),
    sfx=[sfx("sea", C(s, "mare."), -19, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Ostia 4 · via Santa Monica
s = "ostia_4"
STREET[s] = ("Via", "Santa Monica")
V34[s] = dict(
    zone="Ostia", subs_from=C(s, "È via"), music="antica_2",
    hook3={"img": "File:Scheffer, Ary - Saint Augustin et Sainte Monique - 88.45 - Musée de la Vie romantique.jpg", "credit": "Ary Scheffer · pubblico dominio",
           "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Lido di Ostia · Municipio X"),
        P(s, "print", "Monica nasce", "File:Sainte Monique.jpg", None, None, credit="Ary Scheffer · pubblico dominio",
          namecard={"title": "Monica", "sub": "nata nel 331 a Tagaste, in Africa", "cue": C(s, "Tagaste,")}),
        P(s, "print", "Il suo primo", "File:Sandro Botticelli - St Augustin dans son cabinet de travail.jpg", None, None, credit="Sandro Botticelli · pubblico dominio",
          namecard={"title": "Agostino", "sub": "il figlio (Botticelli)", "cue": C(s, "Agostino,")}),
        P(s, "photo", "Quando Agostino", "File:Ports puniques de Carthage 11.jpg", "Cartagine: il porto", "Roma,", credit="Foto Noomen9 · CC BY-SA 4.0"),
        P(s, "photo", "la lascia", "File:Wall mosaic with a Roman ship, depicting the port and the great Pharos (lighthouse) of Alexandria.jpg",
          "Si imbarca senza di lei", "lei.", credit="Foto Chappsnet · CC BY-SA 4.0"),
        P(s, "print", "Monica passa", "File:Heiliger Cyprianus.jpg", "San Cipriano, vescovo di Cartagine", "Cipriano.", credit="Maestro di Meßkirch · pubblico dominio"),
        P(s, "print", "Lo racconta", "File:Confessiones-UBU Hs. 41-f.001r-Tronende Augustinus met een hart doorboort met pijlen.jpg",
          "Le Confessioni, in un manoscritto medievale", "Confessioni.", credit="Manoscritto, Università di Utrecht · pubblico dominio"),
        P(s, "photo", "Ma non si", "File:Atrium of the Basilica of Sant'Ambrogio.jpg", "Milano, Sant'Ambrogio", "Milano.", credit="Foto Óðinn · CC BY-SA 2.5 CA"),
        P(s, "print", "Lì Agostino", "File:Juan de Valdés Leal - The Conversion and Baptism of St. Augustine by... - 1-1964 - Saint Louis Art Museum.jpg",
          "387 · il battesimo di Agostino (Valdés Leal)", "battezzato.", credit="Juan de Valdés Leal · pubblico dominio"),
        P(s, "print", "Madre e figlio", "File:Saint Augustine and Saint Monica.jpg", "A Ostia, in attesa della nave (Ary Scheffer)", "nave,", credit="Ary Scheffer · pubblico dominio"),
    ],
    closing=closing(s, "E tu, chi", "E tu, chi"),
    sfx=[sfx("sea", C(s, "nave,"), -20, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Aurelio 3 · largo San Pio V
s = "aurelio_3"
STREET[s] = ("Largo", "San Pio V")
DISPLAY[s] = [["Pio", "Quinto.", "V."], ["Pio", "Quinto,", "V,"], ["Pio", "Quinto", "V"], ["Paolo", "Quarto", "IV"]]
V34[s] = dict(
    zone="Aurelio", subs_from=C(s, "È largo"), music="rinasc_1",
    hook3={"img": "File:Bartolomeo Passarotti Pope Pius V.jpg", "credit": "Bartolomeo Passarotti, 1566 · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "print", "seppe della", "File:The Battle of Lepanto by Paolo Veronese.jpeg", None, None, credit="Paolo Veronese · pubblico dominio", zoom=[1.0, 1.06]),
        plaque(s, "È largo", "Aurelio · Municipio XIII"),
        P(s, "print", "Antonio Ghislieri", "File:Bartolomeo Passarotti Pope Pius V.jpg", None, None,
          namecard={"title": "Antonio Ghislieri", "sub": "nato nel 1504 in Piemonte", "cue": C(s, "nasce")}, zoom=[1.12, 1.02]),
        D(s, "domenicano", "FRA MICHELE", "frate domenicano"),
        P(s, "print", "Diventa papa", "File:Bust portrait of Pope Pius V MET DP836551.jpg", "1566 · papa Pio V", "1566,", credit="Mario Cartaro, 1567, Metropolitan Museum · CC0"),
        D(s, "vestito di", "IL PRIMO IN BIANCO?", "non è vero"),
        P(s, "print", "I papi", "File:August Kraus Pius V verehrt den Gekreuzigten.jpg", "Sotto, il saio bianco del suo ordine", "saio", credit="August Kraus · pubblico dominio"),
        P(s, "print", "Contro gli Ottomani", "File:Battle of Lepanto 1571.jpg", "La Lega Santa contro gli Ottomani", "Santa,", credit="Pittore ignoto, fine Cinquecento · pubblico dominio"),
        P(s, "print", "e il 7 ottobre", "File:The Battle of Lepanto by Paolo Veronese.jpeg", "Lepanto, 7 ottobre 1571 (Paolo Veronese)", "Lepanto.", zoom=[1.15, 1.03]),
        P(s, "print", "Secondo il racconto", "File:El Greco 050.jpg", "Pio V, ritratto di El Greco", "racconto,", credit="El Greco · pubblico dominio"),
        D(s, "il papa sapeva", "SAPEVA GIÀ", "due giorni prima", "dell'annuncio"),
        P(s, "photo", "All'Aurelio porta", "File:Aurelio - San Pio V 01.JPG", "La chiesa di San Pio V, all'Aurelio", "chiesa,", credit="Foto Croberto68 · pubblico dominio"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Roma, chiesa di San Pio V - Interno.jpg", credit="Foto Pufui PcPifpef · CC BY-SA 4.0", zoom=(1.1, 1.0),
                    chip="Dentro San Pio V"),
    sfx=[sfx("battle", C(s, "Lepanto."), -18, -0.2, dur=4.0, fade_out=1.5)],
)


# ---------------------------------------------------------------- Marconi 3 · viale Quirino Majorana
s = "marconi_3"
STREET[s] = ("Viale", "Quirino Majorana")
V34[s] = dict(
    zone="Marconi", subs_from=C(s, "È viale"), music="otto_4",
    hook3={"img": "File:Mechanical television receiver 1927 - Indiana State Museum.JPG", "credit": "Foto Daderot · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che nel 1894", "File:Televisore meccanico, a disco di Nipkow - Museo scienza tecnologia Milano 02201.jpg", None, None,
          credit="Museo Scienza e Tecnologia di Milano · CC BY-SA 4.0", zoom=[1.12, 1.02]),
        plaque(s, "È viale", "Marconi · Municipio XI"),
        D(s, "Catania nel", "1871", "nasce a Catania"),
        P(s, "print", "Ingegnere e fisico,", "File:Majorana, Quirino – Scarica elettrica attraverso i gas e i raggi Röntgen, 1897 – BEIC 6486808.jpg",
          "Un suo libro del 1897, con prefazione di Blaserna", "Blaserna.", credit="Libro del 1897, BEIC · pubblico dominio"),
        D(s, "1894 pubblica", "1894", "«la visione a distanza»"),
        P(s, "photo", "sul problema", "File:Disco di nipkow per televisore meccanico - Museo scienza tecnologia Milano 12148.jpg", "Il disco di un televisore meccanico", "antenato",
          credit="Museo Scienza e Tecnologia di Milano · CC BY-SA 4.0"),
        P(s, "photo", "Dopo le scoperte", "File:Titanic's Marconi appartus.jpg", "Una stazione radio Marconi, ricostruita", "radio,", credit="Foto Cliff1066 · CC BY 2.0"),
        D(s, "e dal 1903", "1903", "telefonia senza fili"),
        P(s, "photo", "prove di", "File:Telefono a chiamata magnetica a batteria locale (BL) - Museo scienza tecnologia Milano as 5604.jpg", "Un telefono degli anni Dieci", "telegrafi,",
          credit="Museo Scienza e Tecnologia di Milano · CC BY-SA 4.0"),
        D(s, "poi insegna", "TORINO E BOLOGNA", "poi insegna"),
        D(s, "lo zio", "ETTORE MAJORANA", "suo nipote"),
        D(s, "il fisico scomparso", "1938", "Ettore scompare"),
        P(s, "photo", "Oggi il suo viale", "File:Q11 l re inventori 1180547.JPG", "Marconi, il lungotevere degli Inventori", "Trastevere.", credit="Foto Lalupa · CC BY-SA 3.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Ponte Marconi.jpg", credit="Foto Aquila12 · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Il ponte Marconi"),
    sfx=[],
)

# ---------------------------------------------------------------- Marconi 4 · via di Santa Passera (Portuense)
s = "marconi_4"
STREET[s] = ("Via", "di Santa Passera")
V34[s] = dict(
    zone="Portuense", subs_from=C(s, "È via"), music="medievale_a",
    hook3={"img": "File:Q11 Portuense - S. Passera 01.JPG", "credit": "Foto Croberto68 · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che non è", "File:Q11 Portuense - S. Passera 03.JPG", None, None, credit="Foto Croberto68 · pubblico dominio", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Portuense, accanto a Marconi · Municipio XI"),
        D(s, "Nessuna santa", "NESSUNA SANTA PASSERA", ""),
        P(s, "photo", "La chiesa è", "File:Q11 Portuense - S. Passera 06.JPG", "Santa Passera, inizio del V secolo", "secolo", credit="Foto Croberto68 · pubblico dominio"),
        P(s, "print", "sulla riva", "File:Pont sur le Tibre Parc d'Artillerie (Camp de Santa Passera) - estampe - btv1b53018867x.jpg",
          "Il Tevere a Santa Passera, stampa dell'Ottocento", "Tevere,", credit="Stampa francese, BnF · pubblico dominio"),
        P(s, "photo", "Secondo la tradizione,", "File:Q11 Portuense - S. Passera 14.JPG", None, None, credit="Foto Croberto68 · pubblico dominio"),
        P(s, "print", "dall'Egitto", "File:Cyrus and John of Alexandria (Menologion of Basil II).jpeg", "Ciro e Giovanni nel Menologio di Basilio II", "Giovanni.",
          credit="Menologio di Basilio II, intorno al 1000 · pubblico dominio"),
        P(s, "photo", "Per questo nei", "File:Q11 Portuense - S. Passera 02.JPG", None, None, credit="Foto Croberto68 · pubblico dominio"),
        D(s, "Sancti Abbacyri:", "SANCTI ABBACYRI", "«dell'abate Ciro»"),
        P(s, "photo", "Ciro. Poi,", "File:Q11 Portuense - S. Passera 12.JPG", None, None, credit="Foto Croberto68 · pubblico dominio"),
        D(s, "Abbaciro diventa", "ABBACIRO, PACERA", "nel Trecento, a forza di dirlo"),
        D(s, "e infine", "PASSERA", ""),
        D(s, "1317 parla", "1317", "«nel luogo detto Santa Pacera»"),
        P(s, "photo", "luogo detto", "File:Q11 Portuense - S. Passera 07.JPG", "Santa Passera oggi", "strada.", credit="Foto Croberto68 · pubblico dominio"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Q11 Portuense - S. Passera 09.JPG", credit="Foto Croberto68 · pubblico dominio", zoom=(1.12, 1.0), chip="Santa Passera, sul Tevere"),
    sfx=[],
)

# ---------------------------------------------------------------- Monteverde 3 · via Camillo de Lellis
s = "monteverde_3"
STREET[s] = ("Via", "Camillo de Lellis")
V34[s] = dict(
    zone="Monteverde", subs_from=C(s, "È via"), music="rinasc_2",
    hook3={"img": "File:Cristóbal Lozano - Ecstasy of Saint Camillus de Lellis - Google Art Project.jpg", "credit": "Cristóbal Lozano · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che fu cacciato", "File:San Camillo Forlanini Hospital in 2020.01.jpg", None, None, credit="Foto Captain Raju · CC BY-SA 4.0", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Monteverde · Municipio XII"),
        P(s, "photo", "Camillo nasce", "File:Bucchianico e Chieti - panoramio.jpg", "Bucchianico, in Abruzzo", "1550.", credit="Foto maury3001 · CC BY 3.0"),
        D(s, "il padre", "SOLDATO", "pigro e attaccabrighe,", "il padre lo manda a fare il soldato"),
        P(s, "photo", "Una piaga", "File:Ospedale San Giacomo in Augusta, Roma - Esterno (facciata su via Canova).jpg", "L'ospedale di San Giacomo degli Incurabili", "Incurabili.",
          credit="Foto Marco Ciaramella · CC BY-SA 4.0"),
        P(s, "photo", "Guarisce,", "File:Roma, coppia di albarelli con emblema ospedale di san giacomo degli incurabili (roma), 1627.JPG",
          "Vasi dell'ospedale degli Incurabili, 1627", "inserviente,", credit="Foto Sailko · CC BY-SA 3.0"),
        P(s, "print", "Torna alle armi,", "File:Sweerts, Michael - Soldiers Playing Dice - c. 1655.jpg", "Soldati che giocano a dadi (Michiel Sweerts)", "ventura,",
          credit="Michiel Sweerts, 1655 circa · pubblico dominio"),
        D(s, "si gioca", "AI DADI", "si gioca tutto"),
        P(s, "print", "Poi cambia vita.", "File:Saint Camillus de Lellis. Engraving by G. Fabbri. Wellcome V0031765.jpg", "San Camillo, incisione di G. Fabbri", "ospedali",
          credit="Wellcome Collection · CC BY 4.0"),
        D(s, "i Ministri", "MINISTRI DEGLI INFERMI", "l'ordine di Camillo"),
        P(s, "photo", "Muore a Roma", "File:Saint Camillus de Lellis in facade of church Santa Maria Maddalena.jpg", "San Camillo sulla facciata della Maddalena, a Roma", "1614.",
          credit="Foto Livioandronico2013 · CC BY-SA 4.0"),
        P(s, "photo", "Dopo la guerra,", "File:Ospedale san camillo forlanini.jpg", "L'ospedale San Camillo", "Camillo.", credit="Foto Carlo Dani · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:San Camillo Forlanini Hospital in 2020.02.jpg", credit="Foto Captain Raju · CC BY-SA 4.0", zoom=(1.0, 1.12), chip="Il San Camillo, a Monteverde"),
    sfx=[],
)

# ---------------------------------------------------------------- Monteverde 4 · via Francesco Daverio
s = "monteverde_4"
STREET[s] = ("Via", "Francesco Daverio")
V34[s] = dict(
    zone="Monteverde", subs_from=C(s, "È via"), music="otto_1",
    hook3={"img": "File:Porta san Pancrazio, 3 giugno 1849.jpg", "credit": "Nino Costa · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che morì", "File:P za s Pietro in Montorio - targa in memoria della difesa di Roma del 1849 (1877) P1090396.jpg", None, None,
          credit="Foto Lalupa · CC BY-SA 4.0", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Monteverde · Municipio XII"),
        P(s, "photo", "Francesco Daverio nasce", "File:Sacro Monte di Varese panorama.JPG", "Varese, dal Sacro Monte", "1815.", credit="Foto Docfra · CC BY-SA 3.0"),
        D(s, "Cinque Giornate", "1848", "le Cinque Giornate di Milano"),
        D(s, "Mazzini lo manda", "GUIDA DI GARIBALDI", "mandato da Mazzini"),
        P(s, "photo", "perché conosce", "File:Gabinio.Dintorni Di Varese-Dalla Stazione Superiore Del Tram Del S.o Monte. Varese, Panorama Dal Sacro Monte Di Varese Con Il Lago 29A23.jpg",
          "Il panorama dal Sacro Monte di Varese", "Varesotto:", credit="Foto Mario Gabinio · CC BY 3.0"),
        P(s, "print", "L'anno dopo", "File:Giacomo Medici difende dal “Vascello” la Repubblica Romana.jpg", "La difesa del Vascello, 1849", "Francesi.",
          credit="Edoardo Matania, 1895 · pubblico dominio"),
        P(s, "photo", "Il 3 giugno", "File:22 Francesco Daverio.jpg", "Il busto di Daverio sul Gianicolo", "Gianicolo,", credit="pubblico dominio"),
        P(s, "print", "quasi nelle", "File:Villa Corsini a Roma nel 1849.jpg", "Villa Corsini nel 1849, disegno di Nino Costa", "Corsini", credit="Nino Costa · pubblico dominio"),
        D(s, "Enrico Dandolo.", "ENRICO DANDOLO", "un altro varesino"),
        P(s, "print", "Meno di un mese", "File:Porta San Pancrazio (77563956).jpg", "Porta San Pancrazio, stampa di Giuseppe Vasi", "Pancrazio,", credit="Giuseppe Vasi · pubblico dominio"),
        D(s, "muore anche il terzo,", "EMILIO MOROSINI", "il terzo varesino"),
    ],
    closing=closing(s, "E tu, fino", "E tu, fino", img="File:Gianicolo Parque - panoramio.jpg", credit="Foto Mister No · CC BY 3.0", zoom=(1.12, 1.0), chip="Il Gianicolo, il muro della Repubblica Romana"),
    sfx=[],
)

# ---------------------------------------------------------------- Aurelio 4 · piazza Pio XI
s = "aurelio_4"
STREET[s] = ("Piazza", "Pio XI")
DISPLAY[s] = [["Pio", "Undicesimo.", "XI."], ["Pio", "Undicesimo,", "XI,"], ["Pio", "Undicesimo", "XI"]]
V34[s] = dict(
    zone="Aurelio", subs_from=C(s, "È piazza"), music="otto_2",
    hook3={"img": "File:Monte Rosa east face.jpg", "credit": "Foto Marco Vespa · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che, da giovane,", "File:MonteRosaWestseite gesehenVomGornergrat.JPG", None, None, credit="Foto Tobias Bender · CC BY-SA 3.0", zoom=[1.12, 1.02]),
        plaque(s, "È piazza", "Aurelio · Municipio XIII"),
        P(s, "photo", "Achille Ratti", "File:Desio SS Santi Siro e Materno facciata 1.jpg", "Desio, la basilica dei Santi Siro e Materno", "1857.", credit="Foto Verylemon · CC BY-SA 3.0"),
        P(s, "print", "Prete e studioso,", "File:Philip Alexius de László (1869–1937) - Portrait of Pope Pius XI (1857–1939) - JL 501 - Bodleian Libraries.jpg",
          "Achille Ratti, poi papa Pio XI (Philip de László)", "studioso,", credit="Philip de László, 1924 · pubblico dominio"),
        P(s, "photo", "la montagna.", "File:Massif du Mont Blanc.JPG", "Le Alpi", None, credit="Foto Ymaup · CC BY-SA 3.0"),
        D(s, "Il 31 luglio", "31 LUGLIO 1889", "in cima dalla parete orientale"),
        P(s, "photo", "è il primo", "File:Aerial image of the Monte Rosa east face (view from the east).jpg", "La parete est del Monte Rosa", "orientale.", credit="Foto Carsten Steger · CC BY-SA 4.0"),
        P(s, "photo", "Pochi giorni dopo", "File:Matterhorn sunset 2016 (Unsplash).jpg", "Il Cervino", "Cervino,", credit="Foto Sam Ferrara · CC0"),
        P(s, "photo", "e l'anno dopo", "File:Le Mont-Blanc 4 696 mètres, vu depuis le glacier des Deux-Alpes 3 500 mètres.jpg", "Il Monte Bianco", "nuova.", credit="Foto Celeda · CC BY-SA 4.0"),
        P(s, "photo", "Scrive per", "File:MonteRosaWestseite gesehenVomGornergrat.JPG", "Il Monte Rosa dal Gornergrat", "Italiano,", credit="Foto Tobias Bender · CC BY-SA 3.0", zoom=[1.0, 1.12]),
        D(s, "prudenza e", "PRUDENZA E CORAGGIO", "non roba da scavezzacolli"),
        P(s, "print", "Nel 1922", "File:Philip Alexius de László (1869–1937) - Portrait of Pope Pius XI (1857–1939) - JL 501 - Bodleian Libraries.jpg",
          "Pio XI, papa dal 1922", "papa.", credit="Philip de László, 1924 · pubblico dominio", zoom=[1.15, 1.03]),
        D(s, "dal 1929", "1929", "primo sovrano di un nuovo Stato"),
        P(s, "photo", "primo sovrano", "File:Medaglia 1929 opus Attilio Silvio Motti.jpg", "Medaglia per la Conciliazione, 1929", "Vaticano,", credit="Attilio Silvio Motti · pubblico dominio"),
        P(s, "photo", "il cui confine", "File:Vaticane mura 1.jpg", "Le mura vaticane", "dall'Aurelio.", credit="Foto Vincent de Groot · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, quale", "E tu, quale", img="File:Mura vaticane - Porta Pertusa 00400.JPG", credit="Foto Lalupa · pubblico dominio", zoom=(1.0, 1.12), chip="Porta Pertusa, nelle mura vaticane"),
    sfx=[],
)

# ---------------------------------------------------------------- Primavalle 3 · via Pietro Bembo
s = "primavalle_3"
STREET[s] = ("Via", "Pietro Bembo")
V34[s] = dict(
    zone="Primavalle", subs_from=C(s, "È via"), music="rinasc_3",
    hook3={"img": "File:Titian, Cardinal Pietro Bembo, 1539-1540, NGA 41638.jpg", "credit": "Tiziano · CC0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che scriveva", "File:Lucrezia Borgia, 1502, by unknown master of Mantua, modern cast - National Museum of Finland - DSC04050.JPG", None, None,
          credit="National Museum of Finland · CC0", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Primavalle · Municipio XIV"),
        P(s, "print", "Pietro Bembo nasce", "File:Canaletto - Veduta del Canal Grande - Google Art Project.jpg", "Venezia, il Canal Grande (Canaletto)", "1470.", credit="Canaletto · pubblico dominio"),
        P(s, "print", "Poeta e studioso,", "File:Raffaello Sanzio - Pietro Bembo HIRES.jpg", "Bembo giovane, ritratto di Raffaello", "italiane.", credit="Raffaello · pubblico dominio"),
        P(s, "photo", "A Ferrara", "File:Ferrara Castello Estense 28mar06 01.jpg", "Ferrara, il Castello Estense", "conosce", credit="Foto Marcok · CC BY-SA 2.5"),
        P(s, "print", "allora moglie", "File:Coin of Lucrezia Borgia Duchess of Ferrara.jpg", "Lucrezia Borgia su una medaglia", "d'Este.", credit="Medaglista ignoto, Cinquecento · pubblico dominio"),
        D(s, "fatto di lettere:", "LETTERE D'AMORE", "forse solo platoniche"),
        P(s, "print", "solo platonico.", "File:-Prose di M. Pietro Bembo nelle quali si ragiona della volgar lingua ... diuise in tre libri.- -Author- Pietro BEMBO, Cardinal. -Contributor- Benedetto VARCHI -Publication Details- Firenze - - Upper cover (72c9).jpg",
          None, None, credit="British Library · CC0"),
        D(s, "Nel 1525", "1525", "Prose della volgar lingua"),
        P(s, "print", "le Prose", "File:-Prose di M. Pietro Bembo nelle quali si ragiona della volgar lingua ... diuise in tre libri.- -Author- Pietro BEMBO, Cardinal. -Contributor- Benedetto VARCHI -Publication Details- Firenze - - Upper and lower cover and spine (72c9).jpg",
          "Le Prose, in una copia antica", "oggi.", credit="British Library · CC0"),
        P(s, "print", "Nel 1539", "File:Titian, Cardinal Pietro Bembo, 1539-1540, NGA 41638.jpg", "Il cardinale Bembo, ritratto di Tiziano", "1547.", credit="Tiziano · CC0"),
        P(s, "photo", "E proprio in", "File:Quartiere XXVII Primavalle, Roma, Italy - panoramio - Laci30 (1).jpg", "Primavalle", "Bembo", credit="Foto Laci30 · CC BY 3.0"),
        D(s, "delle terme", "TERME ROMANE", "in via Pietro Bembo"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Roma Primavalle cortile casa popolare.jpg", credit="Foto Blackcat · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Primavalle, il cortile di una casa popolare"),
    sfx=[],
)

# ---------------------------------------------------------------- Primavalle 4 · via della Pineta Sacchetti
s = "primavalle_4"
STREET[s] = ("Via", "della Pineta Sacchetti")
V34[s] = dict(
    zone="Primavalle", subs_from=C(s, "È via"), music="rinasc_1",
    hook3={"img": "File:Villa Sacchetti.jpg", "credit": "Gaspar van Wittel · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "print", "che aveva", "File:Detail van verlorengegane plafondschildering in de Villa del Pigneto, RP-P-H-OB-207.742.jpg", None, None, credit="Rijksmuseum, 1668 · CC0", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Primavalle · Municipio XIV"),
        P(s, "print", "I Sacchetti", "File:Rome Villa Borghese 2020 P04 Cardinal Giulio Sacchetti by Pietro da Cortona.jpg", "Il cardinale Giulio Sacchetti, di Pietro da Cortona", "marchesi.",
          credit="Pietro da Cortona · CC BY-SA 4.0"),
        D(s, "l'artista", "PIETRO DA CORTONA", "l'artista della villa"),
        P(s, "print", "a costruire", "File:Pietro da cortona, veduta di villa sacchetti a castelfusano, 01.jpg", "Villa Sacchetti a Castel Fusano, dipinta da Pietro da Cortona", "campagna.",
          credit="Pietro da Cortona, foto Francesco Bini · CC BY-SA 4.0"),
        P(s, "print", "Nasce il casino", "File:Palazzo del Pigneto – Etching by Alessandro Specchi.jpg", "Il casino del Pigneto, incisione di Alessandro Specchi", "Pigneto,",
          credit="Alessandro Specchi · pubblico dominio"),
        P(s, "print", "accanto a una", "File:Villa Sacchetti.jpg", "La villa e la pineta, di Gaspar van Wittel", "pineta.", credit="Gaspar van Wittel · pubblico dominio"),
        P(s, "print", "È un'opera", "File:Casino al Pigneto del Marchese Sacchetti. G. V. dis. ed. Inc. 183. (to accompany) Delle magnificenze di Roma antica e moderna - (IA dr casino-al-pigneto-del-marchese-sacchetti-g-v-dis-ed-inc-183-to-acco-13008636).jpg",
          "Il casino del Pigneto, stampa di Giuseppe Vasi", "Barocco,", credit="Giuseppe Vasi · pubblico dominio"),
        P(s, "print", "e influenza", "File:Detail van verlorengegane plafondschildering in de Villa del Pigneto, RP-P-H-OB-207.743.jpg", "Un soffitto della villa, oggi perduto", "Europa.",
          credit="Rijksmuseum, 1668 · CC0"),
        D(s, "i Sacchetti la", "1747", "la villa è abbandonata"),
        P(s, "photo", "Della villa oggi", "File:PinetoRegionalPark1.jpg", "Il Parco del Pineto", "nulla.", credit="Foto Notafly · CC BY-SA 3.0"),
        P(s, "photo", "Della pineta,", "File:Pineta Sacchetti Panorama.jpg", "La Pineta Sacchetti", "nome:", credit="Foto Jaspar74 · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Murales Primavalle Pinetasacchetti.jpg", credit="Foto Jaspar74 · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Un murale alla Pineta Sacchetti"),
    sfx=[],
)

# ---------------------------------------------------------------- Cassia 3 · via della Villa di Livia (Prima Porta)
s = "cassia_3"
STREET[s] = ("Via", "della Villa di Livia")
V34[s] = dict(
    zone="Prima Porta", subs_from=C(s, "È via"), music="antica_1",
    hook3={"img": "File:Gallina bianca 2.JPG", "credit": "Foto Syrio · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "print", "nata da", "File:Villa of Livia - Garden fresco 001.jpg", None, None, credit="Foto Gleb Simonov · pubblico dominio", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Prima Porta · Municipio XV"),
        P(s, "photo", "Livia Drusilla", "File:Livia Drusilla, wife of Emperor Augustus, Basalt, ca. 31 BC, Louvre Museum (21772917122).jpg", "Livia Drusilla, Louvre", "imperatore.",
          credit="Foto Carole Raddato · CC BY-SA 2.0"),
        P(s, "photo", "Qui, al nono", "File:Villa di Livia Underground garden room 360 panorama.jpg", "La villa di Livia, la sala del giardino", "campagna.", credit="Foto Matthias Kabel · CC BY-SA 4.0"),
        P(s, "photo", "La leggenda", "File:Gallina bianca 2.JPG", "Una gallina bianca", "becco.", credit="Foto Syrio · CC BY-SA 4.0"),
        P(s, "photo", "Gli indovini", "File:Bay Leaves.JPG", "Foglie di alloro", "alloro,", credit="Foto Miansari66 · pubblico dominio"),
        P(s, "print", "da cui gli", "File:Villa of Livia - Garden fresco 004.jpg", "Il giardino dipinto della villa di Livia", "trionfi.", credit="Foto Gleb Simonov · CC0"),
        D(s, "albas:", "AD GALLINAS ALBAS", "alle galline bianche"),
        P(s, "print", "Nel 1863,", "File:Ritrovamento della statue di cesare augusto a prima porta - Le scienze e le arti sotto il pontificato di Pio IX bw.jpg",
          "Il ritrovamento della statua, 1863", "ritrovata", credit="Incisione del 1865 · pubblico dominio"),
        P(s, "photo", "la famosa statua", "File:Augustus from Prima Porta.jpg", "L'Augusto di Prima Porta, Musei Vaticani", "Porta.", credit="Foto Pablordas · CC BY-SA 4.0"),
        D(s, "c'è viale", "VIALE DELLE GALLINE BIANCHE", "a Labaro"),
    ],
    closing=closing(s, "E tu, ci", "E tu, ci", img="File:Z58 Prima Porta - il fosso di Prima Porta dalla stazione P1020009.JPG", credit="Foto Lalupa · CC BY-SA 3.0", zoom=(1.12, 1.0), chip="Prima Porta"),
    sfx=[],
)

# ---------------------------------------------------------------- Cassia 4 · via Fausta (Labaro)
s = "cassia_4"
STREET[s] = ("Via", "Fausta")
V34[s] = dict(
    zone="Labaro", subs_from=C(s, "È via"), music="antica_3",
    hook3={"img": "File:Giulio Romano - The Battle of the Milvian Bridge.jpg", "credit": "Giulio Romano · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "print", "che vide", "File:Battle at Pons Milvius detail 01.jpg", None, None, credit="Giulio Romano · pubblico dominio", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Labaro · Municipio XV"),
        P(s, "print", "Fausta è la", "File:Roman coin, Nummus of Fausta (FindID 660554).jpg", "Fausta su una moneta romana", "Massimiano.", credit="Salisbury Museum, PAS · CC BY 2.0"),
        P(s, "photo", "Nel 307", "File:Head Constantine Musei Capitolini MC1072.jpg", "Costantino, Musei Capitolini", "Costantino,", credit="Musei Capitolini · pubblico dominio"),
        P(s, "print", "Ma il matrimonio", "File:Roman coin, nummus of Fausta (FindID 1000378).jpg", None, None, credit="Portable Antiquities Scheme · CC BY 2.0"),
        D(s, "un complotto", "310", "Fausta svela un complotto del padre"),
        P(s, "print", "E nel 312,", "File:Battle at Pons Milvius detail 02.jpg", "Costantino contro Massenzio, Stanze di Raffaello", "Massenzio.", credit="Giulio Romano · pubblico dominio"),
        D(s, "Massenzio muore.", "312", "Costantino vince, Massenzio muore"),
        P(s, "print", "Fausta diventa", "File:COIN (FindID 1030708).jpg", "Una moneta di Fausta del 326", "326.", credit="Portable Antiquities Scheme · CC BY 2.0"),
        P(s, "print", "E il nome Labaro?", "File:SIR PETER PAUL RUBENS SIEGEN 1577 - 1640 ANTWERP CONSTANTINE PRESENTING THE LABARUM TO HIS TROOPS.jpg", "Costantino e il labaro, di Rubens", "tradizione,",
          credit="Pieter Paul Rubens · pubblico dominio"),
        P(s, "photo", "il labaro,", "File:Labarum visto por Constantino I o Grande.jpg", "Il monogramma di Cristo su un sarcofago", "Cristo.", credit="Foto Principado de São Estevão · CC BY-SA 4.0"),
        D(s, "dalle rocce", "SAXA RUBRA", "le rocce rosse"),
    ],
    closing=closing(s, "E tu, quale", "E tu, quale", img="File:Z57 Labaro - stazione P1020018.JPG", credit="Foto Lalupa · CC BY-SA 3.0", zoom=(1.12, 1.0), chip="Labaro"),
    sfx=[],
)
```

## v34/replace_block.py

```python
"""Sostituisce in episodes34_specs.py la scheda di una puntata con il testo di v34/new/<slug>.py (dal commento ---- al successivo)."""
import re, sys
P = "/home/claude/davicino/v34/episodes34_specs.py"
t = open(P).read()
for slug in sys.argv[1:]:
    new = open(f"/home/claude/davicino/v34/new/{slug}.py").read().strip("\n") + "\n"
    blocks = re.split(r"(?m)^(?=# -{20,})", t)
    hit = [i for i, b in enumerate(blocks) if re.search(rf'(?m)^s = "{slug}"$', b)]
    assert len(hit) == 1, (slug, hit)
    blocks[hit[0]] = new + "\n"
    t = "".join(blocks)
    print("sostituita", slug)
open(P, "w").write(t)
```

## scripts/streetmap.py

```python
#!/usr/bin/env python3
"""Mappa della via per «Chi era?» (formato 3): la targa sta sopra la via vera, disegnata dal codice con i dati OpenStreetMap.

  python3 streetmap.py <chiave> "<Via X>" <colore> [--lat L --lon L] [--zoom-out 2.4] [--poi "Nome|lat|lon" ...]

Scrive data/maps/<chiave>.png (1350 x 2400; la scena la mostra con uno zoom tra 1,12 e 1,18). La via è in oro e cade a circa
1060 px dall'alto del fotogramma, sotto la targa. Dati: © OpenStreetMap contributors (ODbL), dall'API di OpenStreetMap
(una richiesta per area, divisa in quattro solo se ha troppi nodi), tenuti in data/osm_geo/ per non scaricarli due volte.
"""
import argparse, json, math, os, sys, time, urllib.error, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = "/home/claude/davicino"
UA = (__import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip())
W, H = 1350, 2400          # 1,25 volte il fotogramma 1080 x 1920
STREET_Y = 1050 * 1.25     # dove cade il centro della via
GOLD, CREAM = (242, 193, 78), (251, 246, 236)
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"


def osm_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for k in range(4):
        try:
            data = urllib.request.urlopen(req, timeout=180).read()
            time.sleep(1.0)
            return data
        except urllib.error.HTTPError as e:
            if e.code == 400:
                raise
            print("  OSM, riprovo:", e, flush=True); time.sleep(10 * (k + 1))
        except Exception as e:
            print("  OSM, riprovo:", e, flush=True); time.sleep(10 * (k + 1))
    raise SystemExit("OSM non risponde")


def tiles(s, w, n, e):
    """API OSM /map: se l'area ha troppi nodi la divide in quattro."""
    u = f"https://api.openstreetmap.org/api/0.6/map?bbox={w:.5f},{s:.5f},{e:.5f},{n:.5f}"
    try:
        return [osm_get(u)]
    except urllib.error.HTTPError:
        lm, om = (s + n) / 2, (w + e) / 2
        out = []
        for a, b, c, d in ((s, w, lm, om), (s, om, lm, e), (lm, w, n, om), (lm, om, n, e)):
            out += tiles(a, b, c, d)
        return out


def load_area(key, s, w, n, e):
    """Strade, acque, parchi e binari dell'area, da OpenStreetMap; tenuti in data/osm_geo/<chiave>.json."""
    cache = f"{ROOT}/data/osm_geo/{key}.json"
    if os.path.exists(cache):
        return json.load(open(cache))
    nodes, ways, rels = {}, {}, []
    for x in tiles(s, w, n, e):
        root = ET.fromstring(x)
        for nd in root.iter("node"):
            nodes[nd.get("id")] = (float(nd.get("lat")), float(nd.get("lon")))
        for wy in root.iter("way"):
            t = {k.get("k"): k.get("v") for k in wy.iter("tag")}
            keep = t.get("highway") or t.get("railway") in ("rail", "subway", "light_rail", "tram") or t.get("waterway") in ("river", "canal") \
                or t.get("natural") == "water" or t.get("leisure") in ("park", "garden", "pitch", "nature_reserve") \
                or t.get("landuse") in ("grass", "forest", "meadow", "recreation_ground", "cemetery", "farmland", "village_green")
            ways[wy.get("id")] = (t if keep else None, [nd.get("ref") for nd in wy.iter("nd")])
        for r in root.iter("relation"):
            t = {k.get("k"): k.get("v") for k in r.iter("tag")}
            if t.get("natural") == "water" or t.get("leisure") in ("park", "nature_reserve"):
                rels.append((t, [m.get("ref") for m in r.iter("member") if m.get("type") == "way" and m.get("role") == "outer"]))
    els = []
    for wid, (t, refs) in ways.items():
        if t is None:
            continue
        g = [nodes[r] for r in refs if r in nodes]
        if len(g) >= 2:
            els.append({"tags": t, "g": g})
    for t, refs in rels:
        for r in refs:
            if r in ways:
                g = [nodes[x] for x in ways[r][1] if x in nodes]
                if len(g) >= 2:
                    els.append({"tags": dict(t, _outer="1"), "g": g})
    json.dump(els, open(cache, "w"))
    return els


def street_center(name):
    z = json.load(open(f"{ROOT}/data/zones.json"))[name]
    g = z.get("geojson") or {}
    c = g.get("coordinates") or [[z["lon"], z["lat"]]]
    pts = c if g.get("type") == "LineString" else [p for line in c for p in line] if g.get("type") in ("MultiLineString", "Polygon") else [[z["lon"], z["lat"]]]
    if g.get("type") == "Point":
        pts = [c]
    la = [p[1] for p in pts]; lo = [p[0] for p in pts]
    return (min(la) + max(la)) / 2, (min(lo) + max(lo)) / 2, la, lo


def area(lat0, lon0, mpp, key):
    hw, hh = W * mpp / 2 / 1.1, H * mpp / 2 / 1.1      # la scena mostra la mappa con uno zoom tra 1,12 e 1,18
    dlat, dlon = hh / 111200, hw / (111200 * math.cos(math.radians(lat0)))
    cy = lat0 - (STREET_Y - H / 2) * mpp / 111200
    return load_area(key, cy - dlat, lon0 - dlon, cy + dlat, lon0 + dlon)


def mix(a, b, t):
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


ROADS = {"motorway": (15, 150), "trunk": (14, 150), "primary": (13, 145), "secondary": (11, 128), "tertiary": (10, 118),
         "motorway_link": (8, 110), "trunk_link": (8, 110), "primary_link": (8, 110), "secondary_link": (7, 100), "tertiary_link": (7, 100),
         "residential": (7, 98), "unclassified": (7, 95), "living_street": (6, 90), "pedestrian": (6, 80), "service": (3, 55),
         "track": (2, 40), "footway": (2, 40), "path": (2, 38), "cycleway": (2, 40), "steps": (2, 35)}


def render(key, name, color, lat0, lon0, mpp, target, out, pois=(), label_target=False):
    acc = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))
    base = mix(acc, (12, 16, 24), 0.70)
    park = mix(mix(acc, (64, 112, 74), 0.6), base, 0.35)
    water = mix((48, 104, 140), base, 0.25)
    k = 111200 * math.cos(math.radians(lat0))
    cx, cy = W / 2, STREET_Y

    def P(lat, lon):
        return (cx + (lon - lon0) * k / mpp, cy - (lat - lat0) * 111200 / mpp)

    els = area(lat0, lon0, mpp, key)
    img = Image.new("RGB", (W, H), base)
    dr = ImageDraw.Draw(img, "RGBA")
    for el in els:
        t = el["tags"]
        pts = [P(a, b) for a, b in el["g"]]
        closed = len(pts) >= 4 and el["g"][0] == el["g"][-1]
        if not closed:
            continue
        if t.get("leisure") or t.get("landuse"):
            dr.polygon(pts, fill=park + (255,))
    for el in els:
        t = el["tags"]
        pts = [P(a, b) for a, b in el["g"]]
        if t.get("natural") == "water" and len(pts) >= 4 and el["g"][0] == el["g"][-1]:
            dr.polygon(pts, fill=water + (255,))
        if t.get("waterway") in ("river", "canal"):
            dr.line(pts, fill=water + (255,), width=max(10, int(42 / mpp)), joint="curve")
    for el in els:
        t = el["tags"]
        if t.get("railway") and t.get("tunnel") != "yes":
            dr.line([P(a, b) for a, b in el["g"]], fill=CREAM + (60,), width=3)
    hw = sorted([el for el in els if el["tags"].get("highway") in ROADS], key=lambda el: ROADS[el["tags"]["highway"]][0])
    scale = min(1.0, 1.25 / mpp) ** 0.6
    for el in hw:      # colori pieni: con la trasparenza gli incroci farebbero puntini
        if el["tags"].get("tunnel") == "yes":
            continue
        wdt, alpha = ROADS[el["tags"]["highway"]]
        dr.line([P(a, b) for a, b in el["g"]], fill=mix(base, CREAM, alpha / 255 * 0.85) + (255,), width=max(2, int(wdt * scale)), joint="curve")
    # nomi di qualche strada grande vicina, nella fascia visibile tra la targa e i sottotitoli
    band = (1150, 1530)          # in coordinate della mappa: è la fascia del fotogramma tra la targa e i sottotitoli (zoom 1,12-1,18)
    xmin, xmax = 140, W - 140    # parte visibile in larghezza
    f2 = ImageFont.truetype(INTER.format("SemiBold"), 34)
    named = {}
    for el in els:
        t = el["tags"]
        if t.get("highway") in ("trunk", "primary", "secondary", "tertiary") and t.get("name") and t.get("name") != name:
            named.setdefault(t["name"], []).extend([P(a, b) for a, b in el["g"]])
    labels, boxes = [], []
    for nm, pts in sorted(named.items(), key=lambda kv: -len(kv[1])):
        inb = [q for q in pts if band[0] < q[1] < band[1] and xmin + 60 < q[0] < xmax - 60]
        if len(inb) < 2:
            continue
        x, y = inb[len(inb) // 2]
        tl = dr.textlength(nm, font=f2)
        bx = (min(max(x - tl / 2, xmin), xmax - tl), y - 52)
        box = (bx[0] - 10, bx[1] - 6, bx[0] + tl + 10, bx[1] + 46)
        if any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in boxes):
            continue
        boxes.append(box)
        labels.append((nm, bx))
        if len(labels) == 3:
            break

    if not target:
        target = [el["g"] for el in els if el["tags"].get("name") == name]
    # la via del racconto, in oro con un alone
    glow = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    tw = max(12, int(18 * scale))
    for way in target:
        pts = [P(a, b) for a, b in way]
        if len(pts) == 1:
            x, y = pts[0]
            gd.ellipse([x - 40, y - 40, x + 40, y + 40], fill=255)
        else:
            gd.line(pts, fill=255, width=tw * 4, joint="curve")
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    img.paste(Image.new("RGB", (W, H), GOLD), (0, 0), glow.point(lambda v: int(v * 0.45)))
    dr = ImageDraw.Draw(img, "RGBA")
    for way in target:
        pts = [P(a, b) for a, b in way]
        if len(pts) == 1:
            x, y = pts[0]
            dr.ellipse([x - 26, y - 26, x + 26, y + 26], fill=GOLD + (255,), outline=(29, 37, 48, 255), width=5)
        else:
            dr.line(pts, fill=(29, 37, 48, 255), width=tw + 6, joint="curve")
            dr.line(pts, fill=GOLD + (255,), width=tw, joint="curve")
    f = ImageFont.truetype(INTER.format("SemiBold"), 40)
    for text, la, lo in pois:
        x, y = P(la, lo)
        dr.ellipse([x - 11, y - 11, x + 11, y + 11], fill=CREAM + (255,), outline=(29, 37, 48, 255), width=4)
        tl = dr.textlength(text, font=f)
        tx = min(max(x - tl / 2, 40), W - 40 - tl)
        for dx, dy in ((2, 2), (-2, 2), (2, -2), (-2, -2), (0, 3)):
            dr.text((tx + dx, y + 20 + dy), text, font=f, fill=(10, 14, 22, 200))
        dr.text((tx, y + 20), text, font=f, fill=CREAM + (255,))
    for nm, (tx, ty) in labels:
        for dx, dy in ((2, 2), (-2, 2), (2, -2), (-2, -2), (0, 3), (3, 0), (-3, 0)):
            dr.text((tx + dx, ty + dy), nm, font=f2, fill=base + (230,))
        dr.text((tx, ty), nm, font=f2, fill=CREAM + (215,))
    img.save(out, quality=94)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("key"); ap.add_argument("name"); ap.add_argument("color")
    ap.add_argument("--lat", type=float); ap.add_argument("--lon", type=float)
    ap.add_argument("--mpp", type=float, default=None)
    ap.add_argument("--poi", action="append", default=[])
    ap.add_argument("--center", default=None, help="lat,lon: centro della mappa per le vie lunghe (per esempio la Flaminia a Ponte Milvio)")
    a = ap.parse_args()
    os.makedirs(f"{ROOT}/data/osm_geo", exist_ok=True)
    os.makedirs(f"{ROOT}/data/maps", exist_ok=True)
    if a.lat is None:
        z = json.load(open(f"{ROOT}/data/zones.json"))[a.name]
        a.lat, a.lon = z["lat"], z["lon"]
    lat0, lon0, la, lo = street_center(a.name)
    if a.center:
        lat0, lon0 = map(float, a.center.split(","))
        la, lo = [lat0], [lon0]
    ex = (max(lo) - min(lo)) * 111200 * math.cos(math.radians(lat0))
    ey = (max(la) - min(la)) * 111200
    mpp = a.mpp or min(3.0, max(0.75, ex / 700, ey / 430)) if not a.center else (a.mpp or 1.5)
    pois = [(t, float(x), float(y)) for t, x, y in (s.split("|") for s in a.poi)]
    render(a.key, a.name, a.color, lat0, lon0, round(mpp, 2), [], f"{ROOT}/data/maps/{a.key}.png", pois)
    json.dump({"name": a.name, "lat": lat0, "lon": lon0, "mpp": round(mpp, 2), "extent_m": [round(ex), round(ey)]},
              open(f"{ROOT}/data/maps/{a.key}.json", "w"))
    print(a.key, a.name, f"mpp {mpp:.2f}", f"estensione {ex:.0f} x {ey:.0f} m", flush=True)


if __name__ == "__main__":
    main()
```

## scripts/zone.py

```python
"""Zona di ogni via (Nominatim, con i dettagli dell'indirizzo): python3 zone.py "Via X" "Piazza Y" ...  -> data/zones.json"""
import json, os, sys, time, urllib.request, urllib.parse
UA = (__import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip())
P = "/home/claude/davicino/data/zones.json"
out = json.load(open(P)) if os.path.exists(P) else {}
for q in sys.argv[1:]:
    if q in out:
        continue
    u = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q + ", Roma", "format": "json", "limit": 3, "addressdetails": 1, "polygon_geojson": 1})
    for k in range(3):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=60).read())
            break
        except Exception as e:
            print("  riprovo:", e); time.sleep(5)
    else:
        continue
    time.sleep(1.1)
    r = [x for x in r if x.get("address", {}).get("city") in ("Roma", "Roma Capitale") or "Roma" in x.get("display_name", "")]
    if not r:
        print(f"{q:42s} -> NON TROVATA"); continue
    a = r[0]["address"]
    out[q] = {"lat": float(r[0]["lat"]), "lon": float(r[0]["lon"]), "address": a, "bbox": r[0].get("boundingbox"), "geojson": r[0].get("geojson")}
    keys = [k for k in ("road", "neighbourhood", "quarter", "suburb", "city_district", "borough") if k in a]
    print(f"{q:42s} -> " + " | ".join(f"{k}={a[k]}" for k in keys))
    json.dump(out, open(P, "w"), ensure_ascii=False, indent=1)
json.dump(out, open(P, "w"), ensure_ascii=False, indent=1)
```

## scripts/fit_voice.py

```python
#!/usr/bin/env python3
"""Porta la voce nella durata della rubrica senza rigenerarla (gratis): accorcia le pause troppo lunghe e, se serve, ne
aggiunge di naturali tra le frasi.

  python3 fit_voice.py <slug> [voce minima, s] [voce massima, s]      (default 51.8 e 66.6: reel di 55-70 s con 0,3 s di attacco e 3 s di coda)

1. ogni pausa tra due parole più lunga di 0,75 s scende a 0,6 s (le linee guida chiedono «nessuna pausa lunga»);
2. se la voce è ancora corta, aggiunge fino a 0,45 s dopo le parole che chiudono una frase (. ? ! :);
3. se è ancora lunga, accorcia a 0,4 s le pause tra le frasi.
Lavora su voice_raw.wav e words_raw.json (copiati la prima volta) e riscrive voice.wav e words.json con i tempi spostati.
"""
import json, os, re, shutil, subprocess, sys
import numpy as np

ROOT = "/home/claude/davicino"
SR = 24000


def main(slug, vmin=51.8, vmax=66.6):
    d = f"{ROOT}/work/{slug}"
    if not os.path.exists(f"{d}/voice_raw.wav"):
        shutil.copy(f"{d}/voice.wav", f"{d}/voice_raw.wav")
        shutil.copy(f"{d}/words.json", f"{d}/words_raw.json")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{d}/voice_raw.wav", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16)
    full = json.load(open(f"{d}/words_raw.json"))
    W = full["words"]
    dur0 = W[-1]["end"]          # conta fin dove finisce l'ultima parola: il reel dura 0,3 s + questo + 3 s di coda
    # pause tra parole: (indice della parola prima, inizio, fine)
    gaps = [(i, W[i]["end"], W[i + 1]["start"]) for i in range(len(W) - 1)]
    ends = {i for i in range(len(W) - 1) if re.search(r"[.?!:][»”\"]?$", W[i]["text"])}
    change = {}   # indice -> nuova durata della pausa
    for i, s, e in gaps:
        if e - s > 0.75:
            change[i] = 0.6
    dur = dur0 - sum((e - s) - change[i] for i, s, e in gaps if i in change)
    if dur < vmin:
        extra = min(float(os.environ.get("PAD_MAX", "0.45")), (vmin - dur) / max(1, len(ends)))
        for i, s, e in gaps:
            if i in ends:
                change[i] = change.get(i, e - s) + extra
        dur = dur0 + sum(change[i] - (e - s) for i, s, e in gaps if i in change)
    if dur < vmin:               # ancora corta: piccole pause anche dopo le virgole (al massimo 0,3 s ciascuna)
        commas = [i for i in range(len(W) - 1) if re.search(r"[,;][»”\"]?$", W[i]["text"]) and i not in ends]
        extra = min(0.3, (vmin - dur) / max(1, len(commas)))
        for i, s, e in gaps:
            if i in commas:
                change[i] = change.get(i, e - s) + extra
        dur = dur0 + sum(change[i] - (e - s) for i, s, e in gaps if i in change)
    if dur > vmax:
        for i, s, e in gaps:
            if i in ends and change.get(i, e - s) > 0.4:
                change[i] = 0.4
        dur = dur0 + sum(change[i] - (e - s) for i, s, e in gaps if i in change)
    if not change:
        shutil.copy(f"{d}/voice_raw.wav", f"{d}/voice.wav")
        shutil.copy(f"{d}/words_raw.json", f"{d}/words.json")
        print(slug, f"{dur0:.1f} s: niente da cambiare")
        return
    # ricostruisce l'audio: ogni pausa cambiata è tagliata (o allungata) nel mezzo, con un silenzio della durata nuova
    pieces, prev, shift, out = [], 0, 0.0, []
    for i, w in enumerate(W):
        w = dict(w)
        w["start"] += shift
        w["end"] += shift
        out.append(w)
        if i in change:
            s, e = W[i]["end"], W[i + 1]["start"]
            old = e - s
            new = change[i]
            keep = min(old, new) / 2                     # mezzo silenzio vero da ogni lato
            k0, k1 = int((s + keep) * SR), int((e - keep) * SR)
            pieces.append(a[prev:k0])
            pieces.append(np.zeros(max(0, int((new - 2 * keep) * SR)), np.int16))
            prev = k1
            shift += new - old
    pieces.append(a[prev:])
    b = np.concatenate(pieces)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", f"{d}/voice.wav"], input=b.tobytes(), check=True)
    full["words"] = out
    json.dump(full, open(f"{d}/words.json", "w"), ensure_ascii=False, indent=0)
    longs = sum(1 for i, s, e in gaps if e - s > 0.75)
    print(slug, f"{dur0:.1f} -> {out[-1]['end']:.1f} s di parlato ({longs} pause lunghe accorciate, {len(change)} pause cambiate); reel circa {out[-1]['end'] + 3.3:.1f} s")


if __name__ == "__main__":
    main(sys.argv[1], *(float(x) for x in sys.argv[2:4]))
```

## scripts/dry_check.py

```python
#!/usr/bin/env python3
"""Solo il controllo dei tempi (niente video): python3 dry_check.py slug ...  -> stampa durata, coda, problemi e le scene lunghe."""
import sys, subprocess
sys.path.insert(0, "/home/claude/davicino/scripts")
import reel
for s in sys.argv[1:]:
    subprocess.run(["python3", "/home/claude/davicino/scripts/build_materials.py", s], capture_output=True, check=True)
    r = reel.Reel(f"/home/claude/davicino/material/{s}.json")
    rep = reel.check(r)
    long = [f"{x['scena']}:{x['durata']}" for x in rep["scene"] if x["durata"] > 6.5]
    print(f"{s:14s} {rep['durata']:5.1f} s  coda {rep['coda']:.2f}  problemi: {rep['problemi'] or 'nessuno'}  lunghe: {long}", flush=True)
```

## scripts/timeline.py

```python
#!/usr/bin/env python3
"""Scene di una puntata con i tempi e le parole dette in ciascuna: python3 timeline.py slug [soglia]  (mostra il testo solo delle scene oltre la soglia, default 0)."""
import json, sys
sys.path.insert(0, "/home/claude/davicino/scripts")
import reel
s = sys.argv[1]; th = float(sys.argv[2]) if len(sys.argv) > 2 else 0
r = reel.Reel(f"/home/claude/davicino/material/{s}.json")
W = json.load(open(f"/home/claude/davicino/work/{s}/words.json"))["words"]
seq = r.seq
for i, sc in enumerate(seq):
    t0 = getattr(sc, "t0", 0.0); t1 = r.t_end if sc is r.closing else seq[i + 1].t0
    spec = getattr(sc, "spec", {}) or {}
    name = (spec.get("img") or spec.get("file") or spec.get("big") or "").split("/")[-1][:60]
    flag = " <<<" if (t1 - t0) > 8.05 and type(sc).__name__ not in ("PlaqueScene",) or (type(sc).__name__ == "DateScene" and t1 - t0 > 3.05) else ""
    print(f"{i:2d} {type(sc).__name__:11s} {t0:6.2f}-{t1:6.2f} ({t1-t0:5.2f}) {name}{flag}")
    if t1 - t0 > th or flag:
        print("      " + " ".join(f"{w['text']}[{w['start']:.1f}]" for w in W if t0 - 0.05 <= w["start"] < t1))
```

## scripts/picksheet.py

```python
#!/usr/bin/env python3
"""Foglio di provini delle immagini scelte: python3 picksheet.py picks.txt out.jpg [colonne] [lato]"""
import json, sys
from PIL import Image, ImageDraw
db = json.load(open("/home/claude/davicino/data/img/credits.json"))
T = [l.strip() for l in open(sys.argv[1]) if l.strip()]
W = int(sys.argv[3]) if len(sys.argv) > 3 else 6
S = int(sys.argv[4]) if len(sys.argv) > 4 else 220
rows = (len(T) + W - 1) // W
sheet = Image.new("RGB", (W * S, rows * (S + 16)), "white")
d = ImageDraw.Draw(sheet)
for i, t in enumerate(T):
    r = db.get(t)
    x, y = (i % W) * S, (i // W) * (S + 16)
    if not r:
        d.text((x + 3, y + 3), "MANCA " + t[5:30], fill="red"); continue
    im = Image.open(r["path"]).convert("RGB"); im.thumbnail((S - 4, S - 4))
    sheet.paste(im, (x + 2, y + 2))
    d.text((x + 3, y + S + 2), f"{i} {t[5:34]}", fill="black")
sheet.save(sys.argv[2], quality=80)
```

## scripts/render_v3.sh

```bash
#!/bin/bash
# rende in fila le puntate indicate: materiale, video, controllo del volume
cd /home/claude/davicino
for s in "$@"; do
  python3 scripts/build_materials.py $s > work/build_$s.log 2>&1 || { echo "ERRORE materiale $s"; tail -3 work/build_$s.log; continue; }
  python3 scripts/reel.py render material/$s.json 2>&1 | grep -E "^ok|durata|Error|error|Traceback|SystemExit|ordine" | tail -3
  ffmpeg -hide_banner -nostats -i out/$s.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' ' | tr '\n' ' '; echo " <- $s"
done
echo FINE_RENDER
```

## v34/people.json

```json
{
 "trieste_3": [
  "Priscilla",
  "il cimitero sotterraneo della Salaria"
 ],
 "trieste_4": [
  "Costantina",
  "figlia di Costantino, santa per leggenda"
 ],
 "prati_3": [
  "Crescenzio",
  "padrone di Roma, assediato a Castel Sant'Angelo"
 ],
 "prati_4": [
  "Camillo Benso, conte di Cavour",
  "volle Roma capitale"
 ],
 "montesacro_3": [
  "Sacco Pastore",
  "il luogo dei crani di Neanderthal"
 ],
 "montesacro_4": [
  "Pier Carlo Talenti",
  "il nome della piazza di Talenti"
 ],
 "pietralata_3": [
  "Scipione Rebiba",
  "il cardinale di Rebibbia"
 ],
 "pietralata_4": [
  "I Pazzi",
  "la famiglia che Firenze provò a cancellare"
 ],
 "centocelle_3": [
  "I Gordiani",
  "tre imperatori e una villa sulla Prenestina"
 ],
 "centocelle_4": [
  "San Marcellino",
  "le catacombe e le pignatte di Tor Pignattara"
 ],
 "torreangela_3": [
  "La «bella monaca»",
  "un nome storpiato per secoli"
 ],
 "torreangela_4": [
  "Duilio Cambellotti",
  "artista delle scuole per i contadini"
 ],
 "cinecitta_3": [
  "Appio Claudio",
  "il censore cieco della via Appia"
 ],
 "cinecitta_4": [
  "Il Fiscale",
  "il tesoriere del papa e la sua torre"
 ],
 "garbatella_3": [
  "Sant'Adautto",
  "il santo senza nome di Commodilla"
 ],
 "garbatella_4": [
  "Alvaro Amici",
  "cantante di stornelli della Garbatella"
 ],
 "torrino_3": [
  "Guglielmo Marconi",
  "da Roma accese il Cristo di Rio"
 ],
 "torrino_4": [
  "Enrico Mattei",
  "fondatore dell'ENI"
 ],
 "ostia_3": [
  "Paolo Orlando",
  "fondatore della nuova Ostia"
 ],
 "ostia_4": [
  "Santa Monica",
  "madre di Agostino, morta a Ostia"
 ],
 "aurelio_3": [
  "Pio V",
  "il papa di Lepanto"
 ],
 "aurelio_4": [
  "Pio XI",
  "il papa alpinista"
 ],
 "marconi_3": [
  "Quirino Majorana",
  "fisico, scriveva della televisione nel 1894"
 ],
 "marconi_4": [
  "Santa Passera",
  "una santa mai esistita"
 ],
 "monteverde_3": [
  "Camillo de Lellis",
  "patrono degli ospedali"
 ],
 "monteverde_4": [
  "Francesco Daverio",
  "caduto nel 1849 al Gianicolo"
 ],
 "primavalle_3": [
  "Pietro Bembo",
  "lettere d'amore a Lucrezia Borgia"
 ],
 "primavalle_4": [
  "Villa del Pigneto",
  "la villa che cambiò l'architettura"
 ],
 "cassia_3": [
  "Livia",
  "la villa della gallina bianca"
 ],
 "cassia_4": [
  "Fausta",
  "moglie di Costantino, sorella di Massenzio"
 ]
}
```

## v34/maps34.txt

```text
trieste_3|Via di Priscilla|#2F5D8A
trieste_4|Via di Santa Costanza|#2F5D8A
prati_3|Via Crescenzio|#8E3B46
prati_4|Piazza Cavour|#8E3B46
montesacro_3|Via di Sacco Pastore|#4F6B3A
montesacro_4|Piazza Pier Carlo Talenti|#4F6B3A
pietralata_3|Via di Rebibbia|#A1462F
pietralata_4|Via di Casal dei Pazzi|#A1462F
centocelle_3|Via dei Gordiani|#6A4C8C
centocelle_4|Via di San Marcellino|#6A4C8C
torreangela_3|Via di Tor Bella Monaca|#A85A22
torreangela_4|Viale Duilio Cambellotti|#A85A22
cinecitta_3|Viale Appio Claudio|#23434F
cinecitta_4|Via di Torre del Fiscale|#23434F
garbatella_3|Via di Sant'Adautto|#B04E37
garbatella_4|Largo Alvaro Amici|#B04E37
torrino_3|Piazza Guglielmo Marconi|#3E7A6C
torrino_4|Piazzale Enrico Mattei|#3E7A6C
ostia_3|Viale Paolo Orlando|#1F6E9C
ostia_4|Via Santa Monica|#1F6E9C
marconi_3|Viale Quirino Majorana|#7E5A2E
marconi_4|Via di Santa Passera|#7E5A2E
monteverde_3|Via Camillo de Lellis|#2F6B45
monteverde_4|Via Francesco Daverio|#2F6B45
aurelio_3|Largo San Pio Quinto|#7F6219
aurelio_4|Piazza Pio Undicesimo|#7F6219
primavalle_3|Via Pietro Bembo|#9C3F5E
primavalle_4|Via della Pineta Sacchetti|#9C3F5E
cassia_3|Via della Villa di Livia|#4B4F7A
cassia_4|Via Fausta|#4B4F7A
```

## v3/notes3.json

```json
{
 "prati": "Corretta il 12 novembre: apre con i braccialetti d'oro; tolto «1889» (la via è intitolata nel 1911, voce Prati); cartellino del Campidoglio «dove fu ucciso»; targa sulla mappa, domanda finale.",
 "prati_2": "Corretta: apre con il corpo della moglie portato per cinque anni; chiude sulla mappa della via in Prati, non più su piazza del Popolo; domanda finale.",
 "montesacro_2": "Corretta: apre con Apollo diventato Davide, un solo filo (l'Arcadia stampata a sua insaputa e la tomba); chiude sulla mappa della via con una domanda.",
 "pietralata": "Corretta: tolto il medaglione del III secolo, resta solo quello di Galla Placidia Augusta; via scritta a Casal Bruciato; niente più chiesa di Pietralata; coda di 3 secondi.",
 "pietralata_2": "Corretta: apre con la musica segreta del papa copiata a memoria; via scritta al Tiburtino III; chiude sulla mappa, non più sulla chiesa della puntata 1.",
 "centocelle_2": "Corretta: apre sul Colosseo invaso dalle piante; chiude sul parco di Centocelle (viale di cipressi, foto verificata) con una domanda.",
 "torreangela": "Corretta: apre con le due mani insieme; via scritta a Torre Gaia; domanda finale.",
 "torreangela_2": "Corretta: niente più «vestito da frate» su san Francesco (l'autoritratto non ha una foto libera, lo dice solo la voce); apre sull'abside d'oro di Santa Maria Maggiore, non sulla foto della puntata 1.",
 "cinecitta_2": "Corretta: apre sulla statua di Spartaco e chiude sull'Appia Antica (a meno di 3 km, misurati su OpenStreetMap) con una domanda; niente più basilica di Don Bosco.",
 "garbatella": "Corretta: la nascita della Garbatella (18 febbraio 1920) in apertura; «in questa piazza» detto sopra la mappa di piazza Brin.",
 "garbatella_2": "Corretta: apre con il giorno perso nel giro del mondo; cartelli di testo sotto i 3 secondi; via scritta «verso l'Ostiense».",
 "torrino": "Corretta: apre con Shakespeare e Virgilio; tolti Mantegna, Pico e Isabella d'Este.",
 "torrino_2": "Riscritta (era bocciata): un solo filo, da ragazzo scapestrato a vescovo controvoglia a paciere di Bologna; apre su un dipinto del santo, non sulla foto della puntata 1.",
 "ostia_2": "Corretta: apre sul castello di Giulio II, non sul pontile; niente più cartello «1557» fermo, c'è la rocca; piazza scritta al Lido di Ostia.",
 "marconi": "Corretta: chiude con il legame locale, la targa di Mario Brega al numero 18 (voce Mario Brega); tolta la Bibbia sbagliata.",
 "marconi_2": "Corretta: apre sui martelletti; niente più ponte dietro il canneto.",
 "primavalle_2": "Corretta: «settantotto lingue» in apertura; cartellino della Bibbia poliglotta corretto (ebraico, greco e latino).",
 "monteverde_2": "Nuova, già nel formato delle linee guida. Tolto «un malato su sei», che la voce di Wikipedia non riporta.",
 "aurelio_2": "Nuova, già nel formato delle linee guida. Chiude sulla foto della targa vera di via Maria Malibran.",
 "cassia_2": "Nuova, già nel formato delle linee guida. Legame locale: la Flaminia passa da Ponte Milvio.",
 "trieste_3": "Nuova (12 novembre): le catacombe di Priscilla sotto la via; mappa con l'ingresso sulla Salaria, affreschi della Cappella greca e la Madonna del III secolo.",
 "trieste_4": "Nuova: Costantina e il mausoleo di Santa Costanza sulla Nomentana; chiude sulla chiesa con la domanda.",
 "prati_3": "Nuova: Crescenzio e l'assedio di Castel Sant'Angelo nel 998; la via sulla mappa arriva al castello.",
 "prati_4": "Nuova: Cavour e «Roma capitale»; monumento di Galletti davanti al Palazzaccio, chiude sui giardini della piazza.",
 "montesacro_3": "Nuova: i Neanderthal di Saccopastore lungo l'Aniene, con gli elefanti dalle zanne dritte.",
 "montesacro_4": "Nuova: Pier Carlo Talenti e il quartiere nato sulle terre di famiglia. Su Commons ci sono poche foto di Talenti: le scene usano chiese e mappe del quartiere.",
 "pietralata_3": "Nuova: il cardinale Rebiba, da cui discende il 98% dei vescovi; Ponte Mammolo inciso da Vasi.",
 "pietralata_4": "Nuova: i Pazzi, la congiura del 1478 e il nome rimasto a Casal de' Pazzi. Della torre non c'è una foto libera: la domanda chiude sulla mappa.",
 "centocelle_3": "Nuova: i Gordiani, venti giorni di regno, e Villa Gordiani sulla Prenestina.",
 "centocelle_4": "Nuova: san Marcellino, il mausoleo di Elena e le pignatte che danno il nome a Tor Pignattara (foto delle anfore nella cupola).",
 "torreangela_3": "Nuova: il nome di Tor Bella Monaca, dalla torre del 1317 alla leggenda di santa Rita. Della torre non c'è una foto libera: compare via di Torrenova sulla mappa.",
 "torreangela_4": "Nuova: Duilio Cambellotti e le scuole per i contadini dell'Agro; chiude sulla chiesa di viale Cambellotti.",
 "cinecitta_3": "Nuova: Appio Claudio Cieco, la via Appia e il discorso contro Pirro.",
 "cinecitta_4": "Nuova: la Torre del Fiscale, gli acquedotti e la Scuola 725 di don Roberto Sardelli.",
 "garbatella_3": "Nuova: sant'Adautto, il santo senza nome, e il graffito in volgare delle catacombe di Commodilla (mappa con l'ingresso).",
 "garbatella_4": "Nuova: Alvaro Amici, un milione di dischi e niente disco d'oro; chiude sul Palladium.",
 "torrino_3": "Nuova: Marconi accende il Cristo di Rio da Roma (Coltano, 1931) e l'obelisco di Dazzi all'EUR.",
 "torrino_4": "Nuova: Enrico Mattei, il metano di Caviaga e Cortemaggiore, il Palazzo di vetro dell'ENI. Il logo del cane a sei zampe non compare: è un marchio.",
 "ostia_3": "Nuova: Paolo Orlando e la Roma marittima: cantiere di Livorno, piano della nuova Ostia, ferrovia Roma-Lido.",
 "ostia_4": "Nuova: santa Monica, il viaggio dietro ad Agostino e la morte a Ostia (dipinti di Ary Scheffer).",
 "aurelio_3": "Nuova: Pio V e Lepanto; non fu il primo papa in bianco. Chiude dentro la chiesa di San Pio V all'Aurelio.",
 "marconi_3": "Nuova: Quirino Majorana, la «visione a distanza» del 1894 e la telefonia senza fili. Chiude sul ponte Marconi.",
 "marconi_4": "Nuova: la santa che non è mai esistita, da Sancti Abbacyri a Passera. Chiude sulla chiesa, sul Tevere.",
 "monteverde_3": "Nuova: Camillo de Lellis, soldato e giocatore, cacciato dagli Incurabili e patrono dei malati. Chiude sul San Camillo.",
 "monteverde_4": "Nuova: Francesco Daverio e i tre varesini caduti nel 1849. Chiude sul Gianicolo.",
 "aurelio_4": "Nuova: Pio XI alpinista, Monte Rosa, Cervino e Monte Bianco; poi la Città del Vaticano. Chiude sulle mura vaticane.",
 "primavalle_3": "Nuova: Pietro Bembo, le lettere a Lucrezia Borgia e le Prose della volgar lingua; le terme romane in via Bembo.",
 "primavalle_4": "Nuova: la villa del Pigneto dei Sacchetti, opera di Pietro da Cortona, e il nome della pineta. Chiude su un murale della Pineta Sacchetti.",
 "cassia_3": "Nuova: la villa di Livia «alle galline bianche» e l'Augusto di Prima Porta. Chiude su Prima Porta.",
 "cassia_4": "Nuova: Fausta tra Costantino e Massenzio, e le due storie del nome Labaro. Chiude sulla stazione di Labaro."
}
```
