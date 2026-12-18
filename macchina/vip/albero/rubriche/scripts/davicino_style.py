"""Visual identity shared by the "<Quartiere> da vicino" accounts: account colour, pointillist ground, end card."""
import colorsys
import math
import random

from PIL import Image, ImageDraw, ImageFilter

import reelkit as rk


def hex2rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def shade(rgb, dl=0.0, ds=1.0):
    h, l, s = colorsys.rgb_to_hls(*(c / 255 for c in rgb))
    return tuple(int(round(c * 255)) for c in colorsys.hls_to_rgb(h, min(max(l + dl, 0), 1), min(max(s * ds, 0), 1)))


def dotted_ground(w, h, rgb, seed=1, density=1.35, rmin=3.5, rmax=8.5, vignette=0.16):
    """Pointillist ground in the account colour (same recipe as the profile pictures)."""
    rnd = random.Random(seed)
    img = Image.new("RGB", (w, h), rgb)
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    hh, ll, ss = colorsys.rgb_to_hls(*(c / 255 for c in rgb))
    n = int(w * h / (math.pi * ((rmin + rmax) / 2) ** 2) * density)
    for _ in range(n):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h)
        r = rnd.uniform(rmin, rmax)
        if rnd.random() < 0.03:
            dh, dl, ds = rnd.choice((-1, 1)) * rnd.uniform(0.05, 0.08), rnd.uniform(0.05, 0.10), 1.12
            a = 150
        else:
            dh, dl, ds = rnd.uniform(-0.025, 0.025), rnd.uniform(-0.075, 0.075), rnd.uniform(0.85, 1.12)
            a = 165
        c = colorsys.hls_to_rgb((hh + dh) % 1, min(max(ll + dl, 0), 1), min(max(ss * ds, 0), 1))
        d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(v * 255) for v in c) + (a,))
    img = Image.alpha_composite(img.convert("RGBA"), layer)
    if vignette:
        vig = rk.vignette(w, h, strength=1.0)
        dark = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dark.putalpha(vig.point(lambda v: int((255 - v) * vignette)))
        img = Image.alpha_composite(img, dark)
    return img.convert("RGB")


def end_card(account, rubric_line, sources_line, ai_line="Video realizzato con l'IA da fonti aperte"):
    """Brand end card: '<Quartiere>' + 'da vicino', rubric/day, sources, AI disclosure. RGBA, 1080 wide."""
    name = account.replace(" da vicino", "")
    W, H = rk.OW, 760
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    size = 190
    while rk.font("bebas", size).getlength(name.upper()) > 900 and size > 90:
        size -= 4
    fb = rk.font("bebas", size)
    d.text((W / 2, 230), name.upper(), font=fb, fill=rk.CREAM + (255,), anchor="ms")
    d.text((W / 2, 350), "da vicino", font=rk.font("serif_i", 120), fill=rk.CREAM + (255,), anchor="ms")
    d.line([(W / 2 - 120, 420), (W / 2 + 120, 420)], fill=rk.CREAM + (150,), width=3)
    d.text((W / 2, 492), rubric_line, font=rk.font("inter_semibold", 40), fill=rk.CREAM + (255,), anchor="ms")
    d.text((W / 2, 600), sources_line, font=rk.font("inter_medium", 28), fill=rk.CREAM + (215,), anchor="ms")
    d.text((W / 2, 648), ai_line, font=rk.font("inter_medium", 28), fill=rk.CREAM + (215,), anchor="ms")
    return rk.shadowed(im, blur=8, alpha=120, offset=(0, 3))
