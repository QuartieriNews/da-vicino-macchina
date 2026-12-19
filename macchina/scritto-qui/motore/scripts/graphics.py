"""Graphic scenes drawn by code, for moments with no true photo (guidelines: «dove manca la foto giusta, usa una scena grafica»).
  python3 -I graphics.py [name ...]   -> dl/img/g_<name>.jpg, 1440x2560, flat illustration in the series palette
No real person, logo or artwork is reproduced: only generic objects."""
import math
import random
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

R = "/home/claude/scritto-qui"
W, H = 1440, 2560
CREAM, INK, RED, GOLD = (247, 241, 227), (28, 25, 22), (196, 52, 40), (255, 205, 60)


def finish(im, name, grain=7, vign=0.35):
    a = np.asarray(im).astype(np.float32)
    rng = np.random.default_rng(3)
    a += rng.normal(0, grain, a.shape[:2])[..., None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - vign * (((xx - W / 2) / (W * 0.75)) ** 2 + ((yy - H / 2) / (H * 0.75)) ** 2)
    a *= np.clip(v, 0.55, 1)[..., None]
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f"{R}/dl/img/g_{name}.jpg", quality=92)
    print("ok", name)


def vgrad(d, box, c0, c1):
    x0, y0, x1, y1 = box
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0)
        d.line((x0, y, x1, y), fill=tuple(int(c0[i] + (c1[i] - c0[i]) * t) for i in range(3)))


# ------------------------------------------------------------------ coat hooks with packs and rifles (Montesacro 1)
def attaccapanni():
    im = Image.new("RGB", (W, H), (226, 220, 200))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1500), (232, 226, 206), (214, 207, 186))
    vgrad(d, (0, 1500, W, H), (120, 146, 118), (92, 116, 92))   # green wainscot of an old classroom
    d.rectangle((0, 1490, W, 1512), fill=(70, 88, 66))
    # wooden rail
    d.rectangle((60, 760, W - 60, 840), fill=(126, 84, 48))
    d.rectangle((60, 760, W - 60, 772), fill=(160, 112, 70))
    d.rectangle((60, 832, W - 60, 840), fill=(88, 56, 30))
    xs = [190 + i * 212 for i in range(6)]
    for i, x in enumerate(xs):
        # little name card above each hook (left blank: the names are not ours to invent)
        d.rounded_rectangle((x - 62, 640, x + 62, 712), 8, fill=(250, 246, 236), outline=(150, 140, 120), width=3)
        d.line((x - 40, 664, x + 40, 664), fill=(190, 182, 166), width=4)
        d.line((x - 40, 688, x + 20, 688), fill=(190, 182, 166), width=4)
        # hook
        d.ellipse((x - 16, 786, x + 16, 818), fill=(70, 70, 72))
        d.arc((x - 22, 800, x + 30, 900), 200, 20, fill=(70, 70, 72), width=12)
        if i % 2 == 0:  # military pack hanging from the hook
            olive = (96, 98, 58)
            d.line((x - 10, 860, x - 70, 980), fill=(70, 66, 40), width=14)
            d.line((x + 10, 860, x + 70, 980), fill=(70, 66, 40), width=14)
            d.rounded_rectangle((x - 105, 960, x + 105, 1260), 34, fill=olive)
            d.rounded_rectangle((x - 80, 1010, x + 80, 1130), 22, fill=(110, 112, 68))
            d.rectangle((x - 18, 1100, x + 18, 1140), fill=(150, 130, 70))
            d.line((x - 105, 1180, x + 105, 1180), fill=(76, 78, 44), width=8)
        else:  # rifle hanging by its sling
            d.line((x, 860, x - 30, 1460), fill=(84, 60, 36), width=10)            # sling
            d.line((x + 30, 880, x + 30, 1180), fill=(46, 46, 50), width=18)       # barrel
            d.polygon([(x + 18, 1160), (x + 46, 1160), (x + 62, 1420), (x + 10, 1440), (x + 4, 1320)], fill=(112, 72, 40))
            d.rectangle((x + 20, 1230, x + 44, 1260), fill=(46, 46, 50))
    # small chairs of the children in front, out of focus
    blur = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blur)
    for cx in (300, 900):
        bd.rectangle((cx - 170, 1900, cx + 170, 1950), fill=(150, 110, 70, 255))
        bd.rectangle((cx - 160, 1950, cx - 130, 2350), fill=(120, 86, 52, 255))
        bd.rectangle((cx + 130, 1950, cx + 160, 2350), fill=(120, 86, 52, 255))
        bd.rectangle((cx - 170, 1600, cx + 170, 1650), fill=(150, 110, 70, 255))
        bd.rectangle((cx - 160, 1650, cx - 130, 1900), fill=(120, 86, 52, 255))
        bd.rectangle((cx + 130, 1650, cx + 160, 1900), fill=(120, 86, 52, 255))
    im = Image.alpha_composite(im.convert("RGBA"), blur.filter(ImageFilter.GaussianBlur(14))).convert("RGB")
    # a beam of window light
    light = Image.new("L", (W, H), 0)
    ImageDraw.Draw(light).polygon([(W, 0), (W, 900), (200, 2560), (-400, 2560)], fill=40)
    im = Image.composite(Image.new("RGB", (W, H), (255, 246, 220)), im, light.filter(ImageFilter.GaussianBlur(60)))
    finish(im, "attaccapanni")


# ------------------------------------------------------------------ a dragon's tail out of a window of a long block (Marconi 2)
def drago():
    im = Image.new("RGB", (W, H), (200, 214, 226))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 700), (150, 186, 220), (214, 226, 234))
    # facade of a long concrete block: a regular grid of windows and loggias
    d.rectangle((0, 520, W, H), fill=(178, 174, 166))
    for y in range(560, H, 300):
        d.rectangle((0, y + 230, W, y + 250), fill=(150, 146, 138))
        for x in range(40, W, 240):
            d.rectangle((x, y, x + 170, y + 200), fill=(84, 92, 104))
            d.rectangle((x + 8, y + 8, x + 162, y + 192), fill=(118, 134, 150))
            d.line((x + 85, y + 8, x + 85, y + 192), fill=(84, 92, 104), width=6)
    # the bathroom window, small, centre: the tail comes out of it
    bx, by = 640, 1160
    d.rectangle((bx, by, bx + 160, by + 120), fill=(40, 44, 50))
    pts = []
    for i in range(80):
        t = i / 79
        x = bx + 80 + 420 * math.sin(t * 2.6) * (0.3 + t)
        y = by + 100 + 1100 * t
        pts.append((x, y))
    for i, (x, y) in enumerate(pts):
        r = 70 * (1 - i / 95)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(52, 128, 76))
    for i, (x, y) in enumerate(pts[::4]):   # spikes along the back
        r = 70 * (1 - 4 * i / 95)
        d.polygon([(x - r * 0.5, y - r * 0.6), (x + r * 0.2, y - r * 1.6), (x + r * 0.6, y - r * 0.5)], fill=(214, 168, 40))
    for i, (x, y) in enumerate(pts[2::5]):  # belly scales
        r = 60 * (1 - 5 * i / 95)
        d.arc((x - r * 0.7, y - r * 0.2, x + r * 0.7, y + r * 0.9), 20, 160, fill=(36, 96, 56), width=6)
    x, y = pts[-1]
    d.polygon([(x - 50, y), (x + 60, y + 30), (x - 10, y + 150)], fill=(214, 168, 40))  # tip
    finish(im, "drago", grain=6, vign=0.25)


# ------------------------------------------------------------------ one umbrella floating above the crowded beach (Ostia 1)
def ombrellone():
    random.seed(5)
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1500), (118, 178, 228), (200, 226, 240))
    vgrad(d, (0, 1500, W, 1660), (40, 120, 170), (70, 150, 190))
    vgrad(d, (0, 1660, W, H), (236, 214, 168), (220, 192, 140))
    cols = [RED, GOLD, (40, 120, 190), (60, 160, 110), (240, 240, 240), (230, 120, 40)]
    for row in range(9):  # rows of umbrellas, smaller far away
        y = 1700 + row * 100 + row * row * 6
        s = 0.45 + row * 0.12
        for x in range(-40 + (row % 2) * 70, W + 100, int(150 * s + 20)):
            c = random.choice(cols)
            d.line((x, y, x, y + 120 * s), fill=(90, 80, 70), width=max(2, int(5 * s)))
            d.chord((x - 85 * s, y - 50 * s, x + 85 * s, y + 50 * s), 180, 360, fill=c)
            d.line((x - 85 * s, y, x + 85 * s, y), fill=(0, 0, 0), width=1)
    # the flying one: umbrella, deckchair, a reader
    ux, uy = 860, 520
    d.line((ux, uy, ux, uy + 330), fill=(80, 70, 60), width=10)
    d.chord((ux - 230, uy - 130, ux + 230, uy + 130), 180, 360, fill=RED)
    for k in range(-2, 3):
        d.line((ux, uy - 128, ux + k * 92, uy), fill=(150, 30, 24), width=5)
    d.polygon([(ux - 150, uy + 330), (ux + 40, uy + 330), (ux + 120, uy + 260), (ux - 60, uy + 250)], fill=(40, 110, 170))
    d.line((ux - 150, uy + 330, ux - 170, uy + 400), fill=(120, 90, 60), width=8)
    d.line((ux + 40, uy + 330, ux + 60, uy + 400), fill=(120, 90, 60), width=8)
    d.ellipse((ux - 40, uy + 170, ux + 10, uy + 220), fill=(200, 150, 110))           # head
    d.rounded_rectangle((ux - 50, uy + 215, ux + 30, uy + 300), 18, fill=(240, 240, 240))
    d.rectangle((ux + 20, uy + 220, ux + 90, uy + 270), fill=(250, 246, 236))          # open book
    d.line((ux + 55, uy + 220, ux + 55, uy + 270), fill=(120, 110, 100), width=3)
    for k in range(3):  # little motion lines: it is rising
        d.line((ux - 260 + k * 30, uy + 420 + k * 40, ux - 260 + k * 30, uy + 520 + k * 40), fill=(255, 255, 255), width=5)
    finish(im, "ombrellone", grain=5, vign=0.2)


# ------------------------------------------------------------------ twelve hours: a clock (Pietralata 2, «In dodici ore»)
def orologio():
    im = Image.new("RGB", (W, H), (30, 28, 34))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (46, 40, 52), (18, 16, 22))
    cx, cy, r = W // 2, 1180, 560
    d.ellipse((cx - r - 30, cy - r - 30, cx + r + 30, cy + r + 30), fill=(70, 66, 74))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=CREAM)
    d.pieslice((cx - r + 190, cy - r + 190, cx + r - 190, cy + r - 190), -90, 255, fill=(236, 196, 186))  # time running out
    d.ellipse((cx - r + 300, cy - r + 300, cx + r - 300, cy + r - 300), fill=CREAM)
    from PIL import ImageFont
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 120)
    for h in range(1, 13):
        a = math.radians(h * 30 - 90)
        x, y = cx + math.cos(a) * (r - 120), cy + math.sin(a) * (r - 120)
        s = str(h)
        d.text((x - f.getlength(s) / 2, y - 70), s, font=f, fill=RED if h == 12 else INK)
    for m in range(60):
        a = math.radians(m * 6 - 90)
        r0 = r - (40 if m % 5 == 0 else 22)
        d.line((cx + math.cos(a) * r0, cy + math.sin(a) * r0, cx + math.cos(a) * (r - 8), cy + math.sin(a) * (r - 8)),
               fill=INK, width=8 if m % 5 == 0 else 3)
    d.line((cx, cy, cx + math.cos(math.radians(255)) * (r - 90), cy + math.sin(math.radians(255)) * (r - 90)), fill=RED, width=16)
    d.line((cx, cy, cx, cy - (r - 190)), fill=INK, width=26)
    d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=INK)
    finish(im, "orologio", grain=5, vign=0.3)


# ------------------------------------------------------------------ the back of a picture frame with a handwritten line (Centocelle 1)
def cornice():
    random.seed(11)
    im = Image.new("RGB", (W, H), (70, 52, 38))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (84, 62, 44), (52, 38, 28))           # wooden table
    for i in range(60):                                           # wood grain
        y = random.randint(0, H)
        d.line((0, y, W, y + random.randint(-40, 40)), fill=(96, 72, 52), width=random.randint(1, 4))
    x0, y0, x1, y1 = 170, 520, 1270, 2000                         # the frame, seen from behind
    d.rectangle((x0 - 60, y0 - 60, x1 + 60, y1 + 60), fill=(122, 86, 50))
    d.rectangle((x0 - 60, y0 - 60, x1 + 60, y0 - 40), fill=(150, 110, 68))
    d.rectangle((x0, y0, x1, y1), fill=(186, 160, 118))           # brown card backing
    for i in range(14):                                           # metal tabs
        for (tx, ty) in ((x0 + 60 + i * 80, y0 - 6), (x0 + 60 + i * 80, y1 - 14)):
            d.rectangle((tx, ty, tx + 26, ty + 20), fill=(150, 150, 150))
    d.rectangle((x0 + 440, y0 + 120, x1 - 440, y0 + 150), fill=(120, 110, 96))   # hanger
    d.line((x0 + 470, y0 + 135, (x0 + x1) / 2, y0 + 60, x1 - 470, y0 + 135), fill=(60, 56, 50), width=5)
    # a few handwritten lines in ink, deliberately illegible: the real dedication is the book's
    ink = (36, 40, 70)

    def word(x, base, n):
        pts = []
        for _ in range(n):
            kind = random.random()
            h = 70 if kind < 0.22 else (-45 if kind < 0.32 else random.randint(26, 36))
            wdt = random.randint(24, 34)
            for t in np.linspace(0, 1, 14):
                yy = base - h * math.sin(math.pi * t) if h > 0 else base - 30 * math.sin(math.pi * t) + (-h) * math.sin(math.pi * t) * (t > 0.5)
                xx = x + wdt * t - 10 * math.sin(2 * math.pi * t) * (h > 50)
                pts.append((xx + 0.32 * (base - yy), yy))
            x += wdt
        d.line(pts, fill=ink, width=6, joint="curve")
        return x

    for ly, words in ((1080, (5, 3, 7)), (1190, (4, 6, 2, 5)), (1330, (2, 4))):
        x = x0 + 150 + random.randint(0, 40)
        for n in words:
            x = word(x, ly + random.randint(-6, 6), n) + random.randint(30, 50)
    d.line((x0 + 520, 1400, x0 + 820, 1392), fill=ink, width=5)   # underline of the date
    light = Image.new("L", (W, H), 0)
    ImageDraw.Draw(light).ellipse((-200, 300, 1500, 2200), fill=60)
    im = Image.composite(Image.new("RGB", (W, H), (255, 236, 200)), im, light.filter(ImageFilter.GaussianBlur(120)))
    finish(im, "cornice", grain=6, vign=0.4)


# ------------------------------------------------------------------ police tape at night, in front of a lowered shutter (Centocelle 1: «durante una rapina»)
def nastro():
    from PIL import ImageFont
    random.seed(4)
    im = Image.new("RGB", (W, H), (20, 22, 30))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (26, 28, 40), (12, 12, 18))
    d.rectangle((120, 600, 1320, 1900), fill=(72, 74, 80))                 # a lowered shutter of a bar
    for y in range(600, 1900, 34):
        d.line((120, y, 1320, y), fill=(52, 54, 60), width=6)
    d.rectangle((90, 560, 1350, 610), fill=(40, 40, 46))
    d.rectangle((0, 1900, W, H), fill=(34, 34, 38))                         # pavement
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for _ in range(18):                                                      # blue lights of the cars, out of focus
        x, y, r = random.randint(-100, W + 100), random.randint(1700, 2500), random.randint(40, 120)
        gd.ellipse((x - r, y - r, x + r, y + r), fill=(40, 90, 255) if random.random() < 0.6 else (255, 255, 255))
    im = Image.blend(im, Image.composite(glow, im, glow.convert("L").point(lambda v: min(255, v))).filter(ImageFilter.GaussianBlur(40)), 0.55)
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf", 64)
    for (y0, y1) in ((820, 1060), (1120, 880)):                           # two tapes across the shutter
        tape = Image.new("RGBA", (2200, 120), (0, 0, 0, 0))
        td = ImageDraw.Draw(tape)
        for x in range(0, 2200, 120):
            td.polygon([(x, 0), (x + 60, 0), (x + 120, 120), (x + 60, 120)], fill=(220, 30, 30, 255))
            td.polygon([(x + 60, 0), (x + 120, 0), (x + 180, 120), (x + 120, 120)], fill=(245, 245, 245, 255))
        for x in range(80, 2200, 560):
            td.rounded_rectangle((x - 10, 24, x + 330, 96), 6, fill=(245, 245, 245, 255))
            td.text((x + 10, 22), "POLIZIA", font=f, fill=(200, 20, 20, 255))
        ang = math.degrees(math.atan2(y1 - y0, W))
        tape = tape.rotate(-ang, expand=True, resample=Image.BICUBIC)
        im.paste(tape, (int(W / 2 - tape.width / 2), int((y0 + y1) / 2 - tape.height / 2)), tape)
    finish(im, "nastro", grain=8, vign=0.45)


# ------------------------------------------------------------------ an open old book under a lamp (Trieste 2: «leggere più piano»)
def libro():
    random.seed(8)
    im = Image.new("RGB", (W, H), (40, 30, 22))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (58, 42, 30), (26, 18, 12))
    for i in range(50):
        y = random.randint(1500, H)
        d.line((0, y, W, y + random.randint(-20, 20)), fill=(70, 50, 34), width=random.randint(1, 3))
    # the open book, seen from above at a slight angle
    pg = (236, 226, 200)
    d.polygon([(130, 760), (715, 820), (715, 1880), (160, 1800)], fill=pg)
    d.polygon([(725, 820), (1310, 760), (1280, 1800), (725, 1880)], fill=(240, 232, 208))
    d.line((720, 820, 720, 1880), fill=(170, 150, 120), width=6)
    for side, x0, x1 in ((0, 210, 650), (1, 790, 1230)):
        for k in range(26):
            y = 880 + k * 36
            ln = random.randint(int((x1 - x0) * 0.6), x1 - x0) if k % 7 != 6 else random.randint(120, 260)
            d.line((x0, y, x0 + ln, y), fill=(120, 108, 90), width=9)
    d.polygon([(130, 760), (160, 1800), (150, 1830), (118, 780)], fill=(120, 40, 30))  # covers
    d.polygon([(1310, 760), (1280, 1800), (1294, 1830), (1324, 780)], fill=(120, 40, 30))
    light = Image.new("L", (W, H), 0)
    ImageDraw.Draw(light).ellipse((-300, 200, 1500, 2100), fill=90)
    im = Image.composite(Image.new("RGB", (W, H), (255, 220, 160)), im, light.filter(ImageFilter.GaussianBlur(160)))
    finish(im, "libro", grain=6, vign=0.5)


# ------------------------------------------------------------------ a landing with two doors (Primavalle 2: «un pianerottolo, due porte»)
def pianerottolo():
    from PIL import ImageFont
    im = Image.new("RGB", (W, H), (214, 200, 170))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1900), (222, 208, 176), (196, 180, 148))      # plastered wall of a council block
    d.rectangle((0, 1300, W, 1900), fill=(150, 132, 104))             # lower painted band
    d.rectangle((0, 1290, W, 1306), fill=(110, 96, 76))
    vgrad(d, (0, 1900, W, H), (120, 112, 104), (90, 84, 78))          # terrazzo floor
    random.seed(2)
    for _ in range(900):
        x, y = random.randint(0, W), random.randint(1900, H)
        d.point((x, y), fill=random.choice([(160, 150, 140), (70, 64, 60), (190, 180, 168)]))
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 46)
    for cx, num in ((330, "7"), (1110, "8")):
        d.rectangle((cx - 230, 560, cx + 230, 1910), fill=(92, 60, 36))       # door frame
        d.rectangle((cx - 200, 590, cx + 200, 1900), fill=(122, 82, 50))      # door
        for py in (650, 1260):
            d.rectangle((cx - 160, py, cx + 160, py + 540), outline=(96, 64, 38), width=10)
        d.ellipse((cx + 120, 1220, cx + 156, 1256), fill=(200, 170, 90))    # knob
        d.rectangle((cx - 40, 900, cx + 40, 930), fill=(200, 170, 90))       # name plate (blank)
        d.rounded_rectangle((cx - 50, 470, cx + 50, 540), 8, fill=(240, 236, 226))
        d.text((cx - f.getlength(num) / 2, 474), num, font=f, fill=(60, 56, 50))
        d.rectangle((cx - 190, 1915, cx + 190, 2010), fill=(96, 70, 52))    # doormat
    d.rectangle((640, 300, 800, 380), fill=(240, 236, 226))                 # light switch box / lamp
    d.ellipse((660, 160, 780, 260), fill=(255, 246, 210))
    light = Image.new("L", (W, H), 0)
    ImageDraw.Draw(light).ellipse((200, -200, 1240, 1200), fill=70)
    im = Image.composite(Image.new("RGB", (W, H), (255, 244, 214)), im, light.filter(ImageFilter.GaussianBlur(150)))
    finish(im, "pianerottolo", grain=7, vign=0.4)


# ------------------------------------------------------------------ handwritten letters tied together (Cassia 2: «lettere scritte a mano, tutte per una donna»)
def lettere():
    from PIL import ImageFont
    random.seed(21)
    im = Image.new("RGB", (W, H), (60, 48, 40))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (72, 58, 48), (34, 28, 24))
    fi = ImageFont.truetype(f"{R}/dl/Newsreader-Italic.ttf", 96)
    for k in range(7):                                                       # a pile of envelopes and sheets
        lw, lh = 980, 640
        sheet = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
        sd = ImageDraw.Draw(sheet)
        sd.rectangle((0, 0, lw - 1, lh - 1), fill=(236, 226, 204, 255), outline=(190, 176, 150, 255), width=3)
        if k < 6:
            for j in range(9):
                y = 90 + j * 56
                sd.line((70, y, 70 + random.randint(560, 840), y), fill=(70, 70, 110, 255), width=5)
        else:                                                                # the top envelope: «Per Angela»
            sd.polygon([(0, 0), (lw / 2, lh * 0.45), (lw, 0)], outline=(190, 176, 150, 255), width=4)
            sd.text((300, 360), "Per Angela", font=fi, fill=(40, 40, 90, 255))
        sheet = sheet.rotate(random.uniform(-14, 14), expand=True, resample=Image.BICUBIC)
        im.paste(sheet, (int(W / 2 - sheet.width / 2 + random.randint(-120, 120)), int(1100 - sheet.height / 2 + random.randint(-260, 260))), sheet)
    d = ImageDraw.Draw(im)
    light = Image.new("L", (W, H), 0)
    ImageDraw.Draw(light).ellipse((-100, 300, 1540, 2000), fill=70)
    im = Image.composite(Image.new("RGB", (W, H), (255, 230, 190)), im, light.filter(ImageFilter.GaussianBlur(160)))
    finish(im, "lettere", grain=6, vign=0.45)


# ------------------------------------------------------------------ an old school wall cracking, dust in the air (Monteverde 1: «la scuola crolla»)
def crollo():
    random.seed(13)
    im = Image.new("RGB", (W, H), (190, 170, 140))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (200, 182, 150), (150, 132, 108))
    for row in range(0, H, 90):                                     # old plaster over bricks
        for col in range(-(row // 90 % 2) * 90, W, 180):
            if random.random() < 0.25:
                d.rectangle((col, row, col + 170, row + 80), fill=(170, 110, 80))
    for wx in (220, 860):                                           # two tall windows of a Thirties school
        d.rectangle((wx, 500, wx + 360, 1300), fill=(60, 64, 70))
        d.rectangle((wx + 20, 520, wx + 340, 1280), fill=(96, 104, 112))
        d.line((wx + 180, 520, wx + 180, 1280), fill=(60, 64, 70), width=14)
        d.line((wx + 20, 900, wx + 340, 900), fill=(60, 64, 70), width=14)
    pts, x, y = [], 760, 0                                          # the crack, top to bottom
    while y < H:
        pts.append((x, y))
        x += random.randint(-70, 70)
        y += random.randint(60, 140)
    d.line(pts, fill=(40, 30, 24), width=26, joint="curve")
    for (px, py) in pts[2::3]:
        d.line((px, py, px + random.randint(-200, 200), py + random.randint(40, 160)), fill=(50, 38, 30), width=10)
    dust = Image.new("L", (W, H), 0)
    dd = ImageDraw.Draw(dust)
    for _ in range(260):
        cx, cy, r = random.randint(0, W), random.randint(1300, H), random.randint(30, 160)
        dd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=random.randint(40, 120))
    im = Image.composite(Image.new("RGB", (W, H), (226, 214, 196)), im, dust.filter(ImageFilter.GaussianBlur(60)))
    finish(im, "crollo", grain=9, vign=0.5)


# ------------------------------------------------------------------ a downpour at a school gate, a boy with a helmet walking up (Torre Angela 2)
def pioggia():
    random.seed(17)
    im = Image.new("RGB", (W, H), (110, 118, 126))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1200), (96, 104, 114), (140, 146, 150))
    d.rectangle((0, 1150, W, 1500), fill=(196, 186, 160))                  # the school, low, far away
    for x in range(60, W, 220):
        d.rectangle((x, 1220, x + 140, 1330), fill=(90, 100, 110))
    vgrad(d, (0, 1500, W, H), (120, 112, 80), (90, 84, 62))               # the yellowed lawn
    d.rectangle((640, 1500, 800, H), fill=(110, 110, 112))                 # the path up from the gate
    for x in range(0, W, 46):                                               # gate bars in front
        d.rectangle((x, 1900, x + 12, H), fill=(40, 44, 48))
    d.rectangle((0, 1890, W, 1916), fill=(40, 44, 48))
    px, py = 720, 1560                                                      # the boy, small, a helmet at the elbow
    d.rounded_rectangle((px - 30, py, px + 30, py + 150), 20, fill=(40, 46, 60))
    d.ellipse((px - 24, py - 50, px + 24, py - 2), fill=(70, 50, 40))
    d.ellipse((px + 26, py + 60, px + 66, py + 100), fill=(180, 30, 30))
    d.line((px - 14, py + 150, px - 18, py + 230), fill=(40, 46, 60), width=18)
    d.line((px + 14, py + 150, px + 18, py + 230), fill=(40, 46, 60), width=18)
    rain = Image.new("L", (W, H), 0)
    rd = ImageDraw.Draw(rain)
    for _ in range(2600):                                                   # the downpour
        x, y, ln = random.randint(-200, W), random.randint(-100, H), random.randint(40, 140)
        rd.line((x, y, x + ln * 0.18, y + ln), fill=random.randint(90, 200), width=random.choice((2, 3, 4)))
    im = Image.composite(Image.new("RGB", (W, H), (226, 232, 238)), im, rain.filter(ImageFilter.GaussianBlur(1.2)))
    finish(im, "pioggia", grain=8, vign=0.4)


# ------------------------------------------------------------------ a classroom turned into a dormitory: desks pushed aside, straw sacks on the floor (Montesacro 1)
def aula():
    random.seed(23)
    im = Image.new("RGB", (W, H), (210, 200, 176))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1350), (226, 216, 190), (200, 190, 166))          # wall
    d.rectangle((0, 1050, W, 1350), fill=(120, 140, 116))                  # green wainscot
    d.rectangle((300, 260, 1140, 760), fill=(40, 54, 46))                   # blackboard
    d.rectangle((280, 240, 1160, 260), fill=(110, 80, 50))
    vgrad(d, (0, 1350, W, H), (150, 120, 84), (110, 86, 60))               # wooden floor
    for y in range(1350, H, 70):
        d.line((0, y, W, y), fill=(120, 94, 66), width=3)
    for bx in (40, 1120):                                                    # desks piled at the sides
        for j in range(3):
            y = 1150 - j * 120
            d.rectangle((bx, y, bx + 300, y + 40), fill=(126, 88, 54))
            d.rectangle((bx + 20, y + 40, bx + 40, y + 120), fill=(70, 54, 40))
            d.rectangle((bx + 260, y + 40, bx + 280, y + 120), fill=(70, 54, 40))
    for r, (cx, cy) in enumerate(((420, 1700), (1000, 1720), (430, 2120), (1010, 2140), (720, 1920))):
        w, h = 470, 230                                                      # straw sacks with a grey blanket
        d.rounded_rectangle((cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2), 60, fill=(206, 176, 104))
        for _ in range(60):
            x0 = random.randint(cx - w // 2 + 20, cx + w // 2 - 40)
            y0 = random.randint(cy - h // 2 + 20, cy + h // 2 - 20)
            d.line((x0, y0, x0 + random.randint(10, 40), y0 + random.randint(-8, 8)), fill=(170, 140, 70), width=3)
        d.rectangle((cx - w // 2 + 40, cy - h // 2 + 10, cx + 30, cy + h // 2 - 10), fill=(108, 110, 104))
    light = Image.new("L", (W, H), 0)
    ImageDraw.Draw(light).polygon([(W, 0), (W, 700), (300, H), (-300, H)], fill=50)
    im = Image.composite(Image.new("RGB", (W, H), (255, 244, 214)), im, light.filter(ImageFilter.GaussianBlur(80)))
    finish(im, "aula", grain=7, vign=0.4)


# ------------------------------------------------------------------ a borgata street under water at night: a stopped bus, rain, the lights of a fire engine (Pietralata 3)
def allagata():
    random.seed(31)
    im = Image.new("RGB", (W, H), (20, 24, 34))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1250), (14, 18, 28), (36, 42, 56))                 # night sky
    for x0, w, h in ((0, 380, 420), (420, 300, 300), (760, 420, 520), (1210, 260, 360)):   # low houses and shacks
        d.rectangle((x0, 1250 - h, x0 + w, 1250), fill=(44, 46, 54))
        for wx in range(x0 + 40, x0 + w - 60, 110):
            if random.random() < 0.45:
                d.rectangle((wx, 1250 - h + 60, wx + 46, 1250 - h + 120), fill=(196, 160, 90))
    vgrad(d, (0, 1250, W, H), (40, 50, 62), (18, 24, 32))                  # flood water to the bottom
    for _ in range(140):                                                     # ripples
        y = random.randint(1270, H); x = random.randint(-100, W)
        d.line((x, y, x + random.randint(60, 220), y), fill=(70, 84, 100), width=2)
    bx, by = 260, 1080                                                       # the bus, half under water
    d.rounded_rectangle((bx, by, bx + 820, by + 330), 40, fill=(150, 126, 60))
    for i in range(6):
        d.rectangle((bx + 40 + i * 128, by + 50, bx + 140 + i * 128, by + 150), fill=(60, 70, 80))
    d.rectangle((bx - 20, by + 230, bx + 860, by + 360), fill=(34, 44, 56))
    for i in range(5):                                                       # reflection of the bus
        d.line((bx + 40, by + 380 + i * 30, bx + 780, by + 380 + i * 30), fill=(90, 80, 50), width=6)
    glow = Image.new("L", (W, H), 0)                                         # the fire engine's lights, far right
    gd = ImageDraw.Draw(glow)
    gd.ellipse((1180, 1040, 1420, 1240), fill=200)
    im = Image.composite(Image.new("RGB", (W, H), (230, 60, 40)), im, glow.filter(ImageFilter.GaussianBlur(70)))
    rain = Image.new("L", (W, H), 0)
    rd = ImageDraw.Draw(rain)
    for _ in range(2400):
        x, y, ln = random.randint(-200, W), random.randint(-100, H), random.randint(40, 130)
        rd.line((x, y, x + ln * 0.15, y + ln), fill=random.randint(70, 170), width=random.choice((2, 3)))
    im = Image.composite(Image.new("RGB", (W, H), (200, 210, 224)), im, rain.filter(ImageFilter.GaussianBlur(1.0)))
    finish(im, "allagata", grain=8, vign=0.45)


# ------------------------------------------------------------------ a rope stretched across dark water towards a lit doorway (Pietralata 3)
def corda():
    random.seed(37)
    im = Image.new("RGB", (W, H), (16, 20, 28))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1100), (12, 16, 24), (30, 36, 48))
    d.rectangle((900, 700, 1440, 1150), fill=(48, 46, 50))                  # an isolated house, right
    d.rectangle((1040, 860, 1180, 1100), fill=(214, 172, 96))                # its lit door
    vgrad(d, (0, 1100, W, H), (34, 44, 58), (14, 18, 26))
    for _ in range(160):
        y = random.randint(1120, H); x = random.randint(-100, W)
        d.line((x, y, x + random.randint(60, 240), y), fill=(64, 78, 96), width=2)
    pts = [(-40, 2300), (300, 2020), (620, 1720), (880, 1420), (1080, 1120)]   # the rope, a long curve
    d.line(pts, fill=(222, 196, 140), width=14, joint="curve")
    d.line([(x, y + 6) for x, y in pts], fill=(150, 120, 70), width=5, joint="curve")
    finish(im, "corda", grain=8, vign=0.45)


# ------------------------------------------------------------------ big studio sheds still under scaffolding, 1937, in sepia (Cinecittà 3)
def studi():
    random.seed(41)
    im = Image.new("RGB", (W, H), (226, 210, 176))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1300), (236, 222, 190), (214, 196, 160))
    vgrad(d, (0, 1300, W, H), (184, 160, 120), (150, 126, 92))           # bare ground
    for x0, w, h in ((40, 620, 760), (720, 680, 900)):                     # two sound stages
        d.rectangle((x0, 1300 - h, x0 + w, 1300), fill=(196, 176, 140))
        d.polygon([(x0 - 20, 1300 - h), (x0 + w // 2, 1300 - h - 160), (x0 + w + 20, 1300 - h)], fill=(160, 136, 104))
        d.rectangle((x0 + w // 2 - 90, 1300 - 320, x0 + w // 2 + 90, 1300), fill=(110, 92, 70))
    for x in range(700, 1440, 70):                                         # scaffolding on the right stage
        d.line((x, 400, x, 1300), fill=(96, 74, 52), width=8)
    for y in range(440, 1300, 110):
        d.line((700, y, 1440, y), fill=(96, 74, 52), width=6)
    for i in range(7):                                                      # planks and bricks on the ground
        x = random.randint(60, 1300); y = random.randint(1500, 2300)
        d.rectangle((x, y, x + random.randint(160, 300), y + 26), fill=(128, 100, 70))
    finish(im, "studi", grain=10, vign=0.45)


# ------------------------------------------------------------------ a 1930s bar counter: espresso machine, cups, a cloth (Cinecittà 3)
def bancone():
    random.seed(43)
    im = Image.new("RGB", (W, H), (62, 46, 36))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1500), (92, 70, 52), (60, 44, 34))                 # back wall
    for y in (420, 760):                                                    # shelves with bottles
        d.rectangle((80, y, 1360, y + 22), fill=(130, 96, 60))
        for x in range(120, 1320, 90):
            hh = random.randint(150, 230)
            d.rounded_rectangle((x, y - hh, x + 50, y), 12, fill=random.choice([(70, 110, 80), (120, 60, 40), (200, 170, 100)]))
    d.rectangle((0, 1500, W, 1580), fill=(196, 170, 120))                  # marble top
    vgrad(d, (0, 1580, W, H), (120, 80, 50), (70, 46, 30))                 # wooden front
    for x in range(0, W, 240):
        d.rectangle((x + 20, 1660, x + 220, 2460), outline=(150, 104, 66), width=6)
    mx = 860                                                                # the espresso machine, a brass column
    d.rounded_rectangle((mx, 900, mx + 300, 1500), 40, fill=(196, 150, 70))
    d.ellipse((mx + 40, 820, mx + 260, 980), fill=(214, 172, 90))
    d.rectangle((mx + 120, 760, mx + 180, 830), fill=(160, 120, 60))
    for i, cx in enumerate((300, 470, 640)):                                # three small cups
        d.rounded_rectangle((cx - 60, 1400, cx + 60, 1500), 24, fill=(246, 240, 228))
        d.ellipse((cx + 50, 1420, cx + 90, 1470), outline=(246, 240, 228), width=10)
        d.ellipse((cx - 90, 1480, cx + 90, 1510), fill=(236, 230, 216))
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((400, 600, 1400, 1700), fill=90)
    im = Image.composite(Image.new("RGB", (W, H), (255, 220, 160)), im, glow.filter(ImageFilter.GaussianBlur(160)))
    finish(im, "bancone", grain=8, vign=0.45)


# ------------------------------------------------------------------ an apartment block at dusk, some windows lit (Garbatella 3)
def finestre():
    random.seed(47)
    im = Image.new("RGB", (W, H), (40, 46, 70))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (54, 62, 100), (24, 26, 40))
    d.rectangle((140, 360, 1300, H), fill=(70, 66, 74))                     # the block, front on
    for r in range(9):
        for c in range(5):
            x = 210 + c * 220; y = 460 + r * 230
            lit = random.random() < 0.45
            d.rectangle((x, y, x + 130, y + 150), fill=(244, 196, 110) if lit else (40, 42, 54))
            d.rectangle((x - 16, y + 150, x + 146, y + 168), fill=(96, 90, 96))   # small balcony ledge
    finish(im, "finestre", grain=7, vign=0.4)


# ------------------------------------------------------------------ a tall studio gate with two pillars, a small boy with a bicycle in front (Cinecittà 3)
def cancello():
    im = Image.new("RGB", (W, H), (230, 214, 182))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1700), (238, 224, 194), (218, 200, 166))
    vgrad(d, (0, 1700, W, H), (176, 154, 116), (140, 118, 86))
    for x0 in (180, 1060):                                                   # pillars
        d.rectangle((x0, 520, x0 + 200, 1760), fill=(204, 186, 150))
        d.rectangle((x0 - 30, 470, x0 + 230, 540), fill=(178, 158, 122))
    d.rectangle((380, 600, 1060, 640), fill=(150, 128, 96))                  # lintel
    for x in range(400, 1060, 46):                                           # the iron gate
        d.rectangle((x, 640, x + 12, 1760), fill=(70, 58, 44))
    d.rectangle((380, 1180, 1060, 1200), fill=(70, 58, 44))
    px, py = 720, 2000                                                        # the boy and the bicycle, small, seen from behind
    d.ellipse((px - 170, py + 40, px - 30, py + 180), outline=(60, 48, 36), width=10)
    d.ellipse((px + 40, py + 40, px + 180, py + 180), outline=(60, 48, 36), width=10)
    d.line((px - 100, py + 110, px, py + 60, px + 110, py + 110), fill=(60, 48, 36), width=10)
    d.line((px, py + 60, px - 10, py - 10), fill=(60, 48, 36), width=10)
    d.rounded_rectangle((px - 220, py - 220, px - 160, py - 20), 24, fill=(80, 70, 60))
    d.ellipse((px - 216, py - 290, px - 164, py - 238), fill=(110, 84, 60))
    d.line((px - 205, py - 20, px - 210, py + 110), fill=(80, 70, 60), width=18)
    d.line((px - 175, py - 20, px - 170, py + 110), fill=(80, 70, 60), width=18)
    finish(im, "cancello", grain=10, vign=0.45)


def _fog(im, amount=110, seed=5):
    random.seed(seed)
    f = Image.new("L", (W, H), 0)
    fd = ImageDraw.Draw(f)
    for _ in range(40):
        x, y, r = random.randint(-200, W), random.randint(0, H), random.randint(200, 600)
        fd.ellipse((x - r, y - r // 2, x + r, y + r // 2), fill=random.randint(30, amount))
    return Image.composite(Image.new("RGB", (W, H), (214, 214, 206)), im, f.filter(ImageFilter.GaussianBlur(90)))


# ------------------------------------------------------------------ a milk cart galloping into the fog, cans bouncing (Montesacro 4)
def carretto():
    im = Image.new("RGB", (W, H), (150, 152, 148))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1500), (170, 172, 166), (140, 142, 136))
    vgrad(d, (0, 1500, W, H), (96, 92, 82), (70, 66, 58))
    for x in (60, 1260):                                                      # tall trees of the viale
        d.rectangle((x, 300, x + 60, 1560), fill=(80, 78, 72))
        d.ellipse((x - 200, 120, x + 260, 600), fill=(96, 100, 92))
    cx, cy = 560, 1700                                                        # the cart
    d.rectangle((cx, cy, cx + 520, cy + 140), fill=(110, 76, 48))
    for i in range(4):                                                        # milk cans
        x = cx + 40 + i * 120
        d.rounded_rectangle((x, cy - 170 - (i % 2) * 40, x + 80, cy - (i % 2) * 40), 16, fill=(196, 196, 190))
    d.ellipse((cx + 40, cy + 80, cx + 260, cy + 300), outline=(50, 40, 30), width=16)
    d.ellipse((cx + 300, cy + 80, cx + 520, cy + 300), outline=(50, 40, 30), width=16)
    d.line((cx, cy + 60, cx - 260, cy + 10), fill=(60, 46, 34), width=14)       # shafts
    hx, hy = 120, 1560                                                        # the horse, a dark galloping shape
    d.ellipse((hx, hy, hx + 330, hy + 180), fill=(54, 40, 32))
    d.polygon([(hx + 280, hy + 20), (hx + 420, hy - 120), (hx + 470, hy - 80), (hx + 340, hy + 70)], fill=(54, 40, 32))
    for a, b in ((hx + 40, hy + 160), (hx + 120, hy + 170), (hx + 230, hy + 160), (hx + 290, hy + 150)):
        d.line((a, b, a - 60 + (b % 3) * 40, b + 230), fill=(54, 40, 32), width=22)
    im = _fog(im, 140, 9)
    finish(im, "carretto", grain=9, vign=0.45)


# ------------------------------------------------------------------ a window at night: stars, pines and cypresses beyond (Trieste 4)
def stelle():
    random.seed(53)
    im = Image.new("RGB", (W, H), (12, 16, 34))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (10, 14, 36), (30, 36, 64))
    for _ in range(420):
        x, y = random.randint(0, W), random.randint(0, 1700)
        r = random.choice((1, 1, 2, 3))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(240, 236, 210))
    for x0, y0, w in ((200, 1500, 520), (820, 1420, 600)):                     # umbrella pines
        d.rectangle((x0 + w // 2 - 18, y0, x0 + w // 2 + 18, 2000), fill=(8, 10, 16))
        d.ellipse((x0, y0 - 180, x0 + w, y0 + 120), fill=(8, 10, 16))
    for x in (640, 700, 1300):                                                # cypresses
        d.polygon([(x, 1300), (x - 50, 2000), (x + 50, 2000)], fill=(6, 8, 14))
    d.rectangle((0, 2000, W, H), fill=(20, 18, 22))                           # the window frame, from inside
    d.rectangle((0, 0, 70, H), fill=(28, 24, 26)); d.rectangle((W - 70, 0, W, H), fill=(28, 24, 26))
    d.rectangle((W // 2 - 20, 0, W // 2 + 20, 2000), fill=(28, 24, 26))
    finish(im, "stelle", grain=6, vign=0.5)


# ------------------------------------------------------------------ a scooter's round mirror at night, two headlights in it (Primavalle 3)
def specchietto():
    im = Image.new("RGB", (W, H), (10, 12, 18))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (14, 16, 26), (4, 6, 10))
    d.line((720, 2560, 720, 1500), fill=(120, 124, 130), width=30)            # the stem
    d.ellipse((260, 640, 1180, 1560), fill=(150, 154, 160))                    # chrome rim
    d.ellipse((300, 680, 1140, 1520), fill=(20, 24, 34))
    glow = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    for x in (600, 860):
        gd.ellipse((x - 70, 1020, x + 70, 1160), fill=255)
    im = Image.composite(Image.new("RGB", (W, H), (255, 246, 210)), im, glow.filter(ImageFilter.GaussianBlur(26)))
    d = ImageDraw.Draw(im)
    for x in (600, 860):
        d.ellipse((x - 34, 1056, x + 34, 1124), fill=(255, 255, 240))
    finish(im, "specchietto", grain=8, vign=0.5)


# ------------------------------------------------------------------ three steps at a building door, a little girl at the top (Ostia 2)
def gradini():
    im = Image.new("RGB", (W, H), (222, 206, 176))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1600), (230, 214, 182), (206, 190, 160))
    d.rectangle((420, 300, 1020, 1600), fill=(120, 92, 66))                    # the doorway
    d.rectangle((470, 360, 970, 1600), fill=(70, 54, 40))
    for i in range(3):                                                         # three steps
        y = 1600 + i * 150
        d.rectangle((300 - i * 80, y, 1140 + i * 80, y + 150), fill=(196 - i * 12, 186 - i * 12, 164 - i * 12))
        d.line((300 - i * 80, y, 1140 + i * 80, y), fill=(150, 140, 120), width=6)
    vgrad(d, (0, 2050, W, H), (180, 166, 140), (150, 138, 116))
    px, py = 720, 1420                                                         # the girl, small, skirt and bob
    d.polygon([(px - 70, py + 160), (px + 70, py + 160), (px + 40, py)], fill=(170, 60, 50))
    d.polygon([(px - 70, py + 160), (px - 40, py), (px + 40, py)], fill=(170, 60, 50))
    d.ellipse((px - 40, py - 90, px + 40, py - 10), fill=(110, 76, 52))
    d.line((px - 25, py + 160, px - 30, py + 260), fill=(110, 76, 52), width=14)
    d.line((px + 25, py + 160, px + 30, py + 260), fill=(110, 76, 52), width=14)
    finish(im, "gradini", grain=9, vign=0.45)


# ------------------------------------------------------------------ an emerald ring on a car dashboard (Torrino 2)
def anello():
    im = Image.new("RGB", (W, H), (36, 32, 34))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (54, 48, 50), (20, 18, 20))
    d.ellipse((420, 1180, 1020, 1620), outline=(212, 176, 92), width=46)        # the band, seen at an angle
    d.ellipse((450, 1210, 990, 1590), outline=(170, 136, 64), width=8)
    d.polygon([(720, 960), (860, 1080), (720, 1220), (580, 1080)], fill=(30, 150, 96))   # the emerald
    d.polygon([(720, 960), (860, 1080), (720, 1080)], fill=(60, 190, 130))
    d.polygon([(580, 1080), (720, 1080), (720, 1220)], fill=(16, 110, 70))
    glow = Image.new("L", (W, H), 0)
    ImageDraw.Draw(glow).ellipse((560, 900, 880, 1240), fill=120)
    im = Image.composite(Image.new("RGB", (W, H), (120, 255, 190)), im, glow.filter(ImageFilter.GaussianBlur(80)))
    finish(im, "anello", grain=7, vign=0.5)


# ------------------------------------------------------------------ a shack by the river, a bucket of water thrown at the door (Pietralata 4)
def baracca():
    random.seed(59)
    im = Image.new("RGB", (W, H), (200, 196, 180))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1300), (214, 214, 204), (190, 186, 170))
    vgrad(d, (0, 1300, W, H), (150, 130, 96), (110, 94, 66))
    d.polygon([(200, 900), (1240, 840), (1300, 1000), (160, 1060)], fill=(110, 104, 98))   # corrugated roof
    for x in range(200, 1260, 60):
        d.line((x, 900 - (x - 200) * 0.06, x - 30, 1050 - (x - 200) * 0.06), fill=(90, 86, 80), width=6)
    d.rectangle((240, 1040, 1200, 1700), fill=(140, 116, 84))                   # planks
    for x in range(240, 1200, 70):
        d.line((x, 1040, x, 1700), fill=(118, 96, 68), width=5)
    d.rectangle((620, 1260, 860, 1700), fill=(70, 56, 42))                      # door
    for _ in range(90):                                                          # the splash on the ground
        x = random.randint(420, 1080); y = random.randint(1720, 1980)
        d.ellipse((x, y, x + random.randint(10, 60), y + random.randint(6, 20)), fill=(170, 186, 196))
    d.rounded_rectangle((1000, 1640, 1120, 1760), 16, fill=(180, 184, 188))      # the empty bucket on its side
    finish(im, "baracca", grain=9, vign=0.45)


# ------------------------------------------------------------------ a top hat pulled over a sleeping face, on a coach box (Prati 4)
def tuba():
    im = Image.new("RGB", (W, H), (236, 222, 180))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (244, 230, 188), (214, 196, 150))                    # August glare
    d.rectangle((0, 1700, W, H), fill=(36, 32, 34))                             # the black hearse box
    d.ellipse((470, 1100, 970, 1720), fill=(214, 186, 150))                      # head, tilted
    d.rectangle((420, 520, 1020, 1180), fill=(26, 24, 26))                       # the top hat over the face
    d.rectangle((300, 1150, 1140, 1230), fill=(26, 24, 26))
    d.rectangle((420, 1040, 1020, 1090), fill=(70, 64, 60))
    d.ellipse((560, 1420, 640, 1460), fill=(196, 60, 50))                        # the red nose
    finish(im, "tuba", grain=8, vign=0.4)


# ------------------------------------------------------------------ Roman countryside, a low hill with an old tower and young pines (Centocelle 4)
def tenuta():
    im = Image.new("RGB", (W, H), (220, 222, 210))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1450), (232, 230, 222), (206, 208, 198))           # milky sky after rain
    d.ellipse((-300, 1150, 1100, 1900), fill=(120, 140, 84))                # the low grassy hill
    vgrad(d, (0, 1500, W, H), (124, 146, 86), (90, 110, 62))
    d.rectangle((420, 760, 560, 1260), fill=(70, 62, 56))                    # the dark tower
    d.rectangle((400, 740, 580, 790), fill=(60, 54, 48))
    for x in (640, 760, 880):                                                # young pines
        d.rectangle((x, 1120, x + 16, 1300), fill=(70, 56, 44))
        d.ellipse((x - 90, 1040, x + 110, 1150), fill=(60, 84, 54))
    for x in range(0, W, 120):                                               # a wooden fence in front
        d.rectangle((x, 1900, x + 18, 2160), fill=(110, 86, 60))
    d.rectangle((0, 1960, W, 1984), fill=(110, 86, 60)); d.rectangle((0, 2060, W, 2084), fill=(110, 86, 60))
    finish(im, "tenuta", grain=8, vign=0.4)


# ------------------------------------------------------------------ a tent with laid tables in the open country (Centocelle 4)
def tenda():
    im = Image.new("RGB", (W, H), (214, 216, 204))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1300), (228, 228, 218), (204, 206, 194))
    vgrad(d, (0, 1300, W, H), (126, 146, 88), (92, 110, 64))
    d.polygon([(220, 1500), (720, 820), (1220, 1500)], fill=(236, 230, 214))   # the tent
    d.polygon([(720, 820), (1220, 1500), (1100, 1500)], fill=(210, 204, 186))
    d.rectangle((300, 1500, 1140, 1540), fill=(200, 194, 176))
    for y in (1650, 1900):                                                    # long tables with white cloths
        d.rectangle((160, y, 1280, y + 70), fill=(246, 244, 236))
        for x in range(220, 1260, 140):
            d.ellipse((x, y + 10, x + 50, y + 40), fill=(190, 190, 196))
    finish(im, "tenda", grain=8, vign=0.4)


# ------------------------------------------------------------------ a closed yellow cart for the hounds, the back door open, dogs jumping out (Centocelle 4)
def carrozzone():
    random.seed(61)
    im = Image.new("RGB", (W, H), (214, 216, 204))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1200), (226, 226, 216), (204, 206, 194))
    vgrad(d, (0, 1200, W, H), (120, 140, 84), (86, 104, 60))
    d.rectangle((300, 820, 1140, 1460), fill=(222, 182, 56))                  # the yellow box
    for x in range(330, 1120, 80):
        d.rectangle((x, 840, x + 20, 900), fill=(120, 96, 40))                # bars on top
    d.polygon([(1140, 1460), (1140, 1000), (1400, 1540)], fill=(196, 160, 50))  # the back door down as a ramp
    for wx in (420, 980):
        d.ellipse((wx - 110, 1380, wx + 110, 1600), outline=(60, 46, 30), width=18)
    for i in range(9):                                                         # hounds, white with tan patches
        x = 1050 + random.randint(-500, 300); y = 1700 + random.randint(0, 600)
        d.ellipse((x, y, x + 180, y + 80), fill=(240, 236, 226))
        d.ellipse((x + 40, y + 10, x + 100, y + 50), fill=(170, 110, 50))
        d.ellipse((x + 150, y - 40, x + 220, y + 30), fill=(240, 236, 226))
        for lx in (x + 20, x + 60, x + 120, x + 160):
            d.line((lx, y + 70, lx, y + 140), fill=(230, 226, 214), width=12)
    finish(im, "carrozzone", grain=8, vign=0.4)


# ------------------------------------------------------------------ a black 1940s car at night, its tail lights (Centocelle 3)
def auto():
    im = Image.new("RGB", (W, H), (20, 22, 28))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (30, 32, 40), (10, 10, 14))
    d.rectangle((0, 1700, W, H), fill=(26, 26, 30))
    d.rounded_rectangle((220, 1180, 1220, 1600), 120, fill=(8, 8, 10))       # body
    d.rounded_rectangle((420, 960, 1020, 1260), 100, fill=(8, 8, 10))         # cabin
    d.rectangle((480, 1020, 960, 1180), fill=(40, 44, 54))                    # rear window
    for wx in (400, 1040):
        d.ellipse((wx - 120, 1500, wx + 120, 1740), fill=(4, 4, 6))
    glow = Image.new("L", (W, H), 0)
    for x in (300, 1140):
        ImageDraw.Draw(glow).ellipse((x - 50, 1340, x + 50, 1420), fill=255)
    im = Image.composite(Image.new("RGB", (W, H), (230, 40, 30)), im, glow.filter(ImageFilter.GaussianBlur(30)))
    finish(im, "auto", grain=8, vign=0.5)


# ------------------------------------------------------------------ a girl's bicycle against a wall, a folded note in the basket (Centocelle 3)
def staffetta():
    im = Image.new("RGB", (W, H), (200, 186, 160))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1800), (214, 198, 170), (186, 170, 144))               # plaster wall
    d.rectangle((0, 1800, W, H), fill=(120, 110, 98))
    bx, by = 300, 1500
    d.ellipse((bx, by, bx + 380, by + 380), outline=(30, 30, 32), width=18)
    d.ellipse((bx + 560, by, bx + 940, by + 380), outline=(30, 30, 32), width=18)
    d.line((bx + 190, by + 190, bx + 440, by - 40, bx + 750, by + 190), fill=(110, 30, 30), width=20)
    d.line((bx + 440, by - 40, bx + 380, by - 180), fill=(110, 30, 30), width=18)
    d.line((bx + 750, by + 190, bx + 700, by - 120), fill=(110, 30, 30), width=18)
    d.rectangle((bx + 600, by - 260, bx + 860, by - 120), outline=(90, 70, 40), width=12)   # basket
    d.polygon([(bx + 660, by - 250), (bx + 800, by - 270), (bx + 790, by - 190), (bx + 650, by - 180)], fill=(244, 240, 228))
    finish(im, "staffetta", grain=9, vign=0.45)


# ------------------------------------------------------------------ a 1970s kitchen: a wooden high chair, a red record player (Montesacro 3)
def seggiolone():
    im = Image.new("RGB", (W, H), (236, 214, 160))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1700), (240, 218, 150), (226, 196, 130))             # yellow 70s wall
    for x in range(0, W, 160):                                                # tiles
        for y in range(900, 1500, 160):
            d.rectangle((x + 4, y + 4, x + 156, y + 156), outline=(214, 170, 96), width=4)
    d.rectangle((0, 1700, W, H), fill=(150, 98, 62))                          # floor
    d.rectangle((900, 1180, 1400, 1260), fill=(120, 80, 50))                  # counter with the record player
    d.rectangle((960, 1060, 1300, 1180), fill=(200, 40, 34))                  # red lid player
    d.ellipse((1010, 1080, 1170, 1160), fill=(20, 20, 22))
    d.line((1250, 1080, 1150, 1130), fill=(220, 220, 220), width=8)
    cx = 520                                                                  # the high chair
    d.rectangle((cx - 200, 1500, cx + 200, 1560), fill=(150, 104, 60))       # tray
    d.rectangle((cx - 160, 1240, cx + 160, 1500), fill=(170, 120, 72))       # back
    for lx in (cx - 180, cx + 160):
        d.line((lx, 1560, lx - 40 if lx < cx else lx + 40, 2400), fill=(150, 104, 60), width=26)
    d.ellipse((cx - 70, 1300, cx + 70, 1440), fill=(236, 196, 160))           # baby's head
    d.ellipse((cx - 20, 1390, cx + 20, 1425), fill=(150, 60, 50))             # open mouth
    finish(im, "seggiolone", grain=8, vign=0.4)


# ------------------------------------------------------------------ an open door seen from a blue carpet: three women in bright dresses (Montesacro 3)
def vicine():
    im = Image.new("RGB", (W, H), (226, 214, 190))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1800), (232, 220, 196), (210, 196, 170))
    d.rectangle((0, 1800, W, H), fill=(52, 82, 160))                          # blue moquette
    d.rectangle((300, 380, 1140, 1820), fill=(90, 66, 46))                    # door frame
    d.rectangle((340, 420, 1100, 1820), fill=(250, 240, 214))                 # bright landing
    for i, (col, x) in enumerate((((214, 60, 120), 470), ((60, 150, 200), 720), ((240, 170, 40), 970))):
        d.ellipse((x - 60, 820, x + 60, 950), fill=(214, 170, 130))           # heads
        d.ellipse((x - 80, 780, x + 80, 880), fill=(70, 46, 30) if i != 1 else (200, 160, 80))   # hair
        d.polygon([(x - 50, 960), (x + 50, 960), (x + 140, 1700), (x - 140, 1700)], fill=col)   # dresses
    finish(im, "vicine", grain=8, vign=0.4)


# ------------------------------------------------------------------ early morning: a tie laid out on a chair, a cat's bowl (Trieste 3)
def mattina():
    im = Image.new("RGB", (W, H), (214, 200, 176))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1600), (226, 212, 186), (200, 186, 160))
    d.rectangle((900, 300, 1300, 1000), fill=(250, 226, 170))                 # window with first light
    d.line((1100, 300, 1100, 1000), fill=(170, 150, 120), width=12)
    d.rectangle((0, 1600, W, H), fill=(120, 92, 66))
    d.rectangle((260, 1200, 760, 1260), fill=(110, 74, 46))                   # chair seat
    d.rectangle((300, 700, 360, 1260), fill=(110, 74, 46)); d.rectangle((660, 700, 720, 1260), fill=(110, 74, 46))
    d.polygon([(500, 760), (560, 760), (600, 1500), (530, 1580), (460, 1500)], fill=(160, 30, 40))   # the tie over the chair
    d.ellipse((900, 2000, 1200, 2080), fill=(200, 200, 206))                  # cat bowl
    d.ellipse((960, 1820, 1160, 2000), fill=(40, 36, 34))                     # the cat, a dark shape
    d.polygon([(980, 1840), (1000, 1760), (1030, 1830)], fill=(40, 36, 34)); d.polygon([(1090, 1830), (1120, 1760), (1140, 1840)], fill=(40, 36, 34))
    finish(im, "mattina", grain=8, vign=0.45)


# ------------------------------------------------------------------ a white orchid in a florist's wrap with a small card (Trieste 3)
def orchidea():
    im = Image.new("RGB", (W, H), (40, 44, 40))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (54, 62, 54), (24, 26, 24))
    d.polygon([(420, 2300), (1020, 2300), (1180, 1300), (260, 1300)], fill=(232, 226, 210))   # paper wrap
    d.line((720, 2300, 720, 900), fill=(70, 110, 60), width=18)
    for cx, cy in ((720, 860), (600, 1040), (840, 1120), (660, 1240)):
        for a in range(5):
            ang = a * 2 * math.pi / 5
            x, y = cx + 70 * math.cos(ang), cy + 70 * math.sin(ang)
            d.ellipse((x - 60, y - 45, x + 60, y + 45), fill=(250, 246, 250))
        d.ellipse((cx - 25, cy - 25, cx + 25, cy + 25), fill=(220, 160, 200))
    d.rectangle((820, 1500, 1120, 1680), fill=(250, 248, 240), outline=(180, 170, 150), width=4)   # the small card
    finish(im, "orchidea", grain=7, vign=0.45)


# ------------------------------------------------------------------ a big rat on a pavement at dawn, staring (Trieste 3)
def topo():
    im = Image.new("RGB", (W, H), (150, 150, 156))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1400), (190, 186, 196), (150, 150, 158))
    vgrad(d, (0, 1400, W, H), (120, 118, 122), (80, 80, 84))
    for y in range(1500, H, 160):                                             # paving
        d.line((0, y, W, y), fill=(100, 100, 104), width=4)
    d.ellipse((380, 1500, 980, 1860), fill=(70, 62, 58))                      # body
    d.polygon([(940, 1600), (1160, 1700), (940, 1780)], fill=(70, 62, 58))    # head
    d.ellipse((960, 1560, 1040, 1640), fill=(90, 80, 76))                     # ear
    d.ellipse((1040, 1660, 1070, 1690), fill=(250, 240, 220))                 # eye
    d.line((400, 1760, 120, 2000, 60, 2300), fill=(140, 110, 110), width=14, joint="curve")   # tail
    finish(im, "topo", grain=8, vign=0.45)


# ------------------------------------------------------------------ a small bar, a TV high on the wall showing a news channel (Marconi 3)
def bartv():
    im = Image.new("RGB", (W, H), (60, 52, 46))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1600), (86, 74, 62), (56, 48, 42))
    d.rectangle((300, 300, 1140, 820), fill=(20, 20, 24))                     # TV
    d.rectangle((340, 340, 1100, 780), fill=(40, 70, 110))
    d.rectangle((340, 700, 1100, 780), fill=(200, 160, 40))                   # news ticker band
    d.rectangle((0, 1600, W, 1680), fill=(170, 150, 120)); vgrad(d, (0, 1680, W, H), (100, 76, 54), (60, 46, 34))
    for x in (200, 420, 640):                                                  # small glasses of tea
        d.rectangle((x, 1480, x + 90, 1600), fill=(200, 120, 60))
    finish(im, "bartv", grain=8, vign=0.45)


# ------------------------------------------------------------------ a man's long shadow on a road, a cart wheel rolling over it (Cassia 3)
def ombra():
    im = Image.new("RGB", (W, H), (214, 196, 160))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (226, 208, 170), (190, 170, 134))
    d.polygon([(560, 600), (760, 600), (1000, 2560), (380, 2560)], fill=(70, 58, 50))   # the shadow, stretched
    d.ellipse((560, 420, 760, 640), fill=(70, 58, 50))
    d.ellipse((900, 1500, 1500, 2100), outline=(70, 50, 34), width=34)        # a wheel passing on it
    for a in range(8):
        ang = a * math.pi / 4
        d.line((1200, 1800, 1200 + 280 * math.cos(ang), 1800 + 280 * math.sin(ang)), fill=(70, 50, 34), width=16)
    finish(im, "ombra", grain=9, vign=0.4)


# ------------------------------------------------------------------ wet glasses on a school desk, a sheet of blotting paper (Torre Angela 3)
def occhiali():
    random.seed(67)
    im = Image.new("RGB", (W, H), (120, 128, 136))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (140, 148, 156), (90, 96, 104))
    d.rectangle((120, 1200, 1320, 2200), fill=(176, 150, 112))                # desk
    d.rectangle((260, 1400, 900, 1900), fill=(236, 220, 226))                 # pink blotting paper
    for cx in (520, 880):                                                     # heavy glasses
        d.ellipse((cx - 170, 1450, cx + 170, 1720), outline=(30, 28, 30), width=26)
    d.line((690, 1560, 710, 1560), fill=(30, 28, 30), width=26)
    for _ in range(40):                                                        # drops
        x, y = random.randint(300, 1100), random.randint(1400, 1900)
        d.ellipse((x, y, x + 18, y + 26), fill=(200, 220, 236))
    finish(im, "occhiali", grain=8, vign=0.45)


# ------------------------------------------------------------------ a portable typewriter on a man's knees, a café table (Cinecittà 4)
def macchina():
    im = Image.new("RGB", (W, H), (70, 56, 44))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (96, 76, 58), (50, 40, 32))
    d.rectangle((0, 1700, W, H), fill=(40, 40, 46))                           # trousers, the knees
    d.rounded_rectangle((300, 1180, 1140, 1720), 40, fill=(30, 30, 32))       # typewriter body
    for r in range(4):
        for c in range(10):
            d.ellipse((380 + c * 70, 1420 + r * 70, 430 + c * 70, 1470 + r * 70), fill=(220, 214, 200))
    d.rectangle((360, 1080, 1080, 1200), fill=(60, 60, 62))                   # carriage
    d.rectangle((460, 760, 980, 1110), fill=(248, 244, 232))                  # the sheet
    for y in range(820, 1080, 40):
        d.line((500, y, 940 - (y % 120), y), fill=(80, 80, 84), width=6)
    finish(im, "macchina", grain=8, vign=0.45)


# ------------------------------------------------------------------ a pale green 1950s scooter parked by a café, seen from the side (Cinecittà 4)
def vespa():
    im = Image.new("RGB", (W, H), (226, 214, 190))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1700), (236, 226, 204), (214, 200, 176))
    d.rectangle((0, 1700, W, H), fill=(170, 160, 144))
    d.ellipse((260, 1500, 520, 1760), fill=(30, 30, 32)); d.ellipse((960, 1500, 1220, 1760), fill=(30, 30, 32))
    d.chord((620, 1200, 1260, 1760), 180, 360, fill=(150, 196, 168))          # rear body
    d.rectangle((420, 1500, 900, 1580), fill=(150, 196, 168))                 # floorboard
    d.polygon([(380, 1600), (440, 1060), (520, 1060), (500, 1600)], fill=(150, 196, 168))   # leg shield
    d.line((470, 1060, 470, 860), fill=(120, 120, 124), width=20); d.line((360, 860, 600, 860), fill=(120, 120, 124), width=20)
    d.ellipse((440, 900, 520, 980), fill=(250, 240, 200))                     # headlamp
    d.rounded_rectangle((760, 1140, 1100, 1220), 30, fill=(110, 70, 50))     # saddle
    finish(im, "vespa", grain=8, vign=0.4)


# ------------------------------------------------------------------ an open bottle of cheap wine and two glasses, rain on the window (Ostia 3)
def vino():
    random.seed(71)
    im = Image.new("RGB", (W, H), (34, 36, 46))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1500), (46, 52, 70), (30, 32, 42))
    d.rectangle((0, 1500, W, H), fill=(90, 66, 50))
    d.rounded_rectangle((620, 760, 820, 1600), 60, fill=(40, 70, 46))         # bottle
    d.rectangle((680, 560, 760, 800), fill=(40, 70, 46))
    d.rectangle((640, 1100, 800, 1300), fill=(226, 214, 190))                 # plain label
    for gx in (300, 1040):
        d.polygon([(gx, 1250), (gx + 160, 1250), (gx + 120, 1450), (gx + 40, 1450)], fill=(200, 206, 214))
        d.line((gx + 80, 1450, gx + 80, 1580), fill=(200, 206, 214), width=10)
    for _ in range(300):
        x, y = random.randint(0, W), random.randint(0, 1450)
        d.line((x, y, x + 3, y + random.randint(20, 60)), fill=(110, 120, 140), width=2)
    finish(im, "vino", grain=8, vign=0.45)


# ------------------------------------------------------------------ a barred gate, gardens and a long colonnade at dusk (Monteverde 4)
def colonnato():
    im = Image.new("RGB", (W, H), (200, 170, 150))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1300), (226, 160, 120), (190, 150, 140))             # sunset sky
    d.rectangle((0, 900, W, 1350), fill=(214, 200, 176))                     # the long building
    for x in range(40, W, 110):
        d.rectangle((x, 940, x + 40, 1350), fill=(236, 226, 204))
    d.rectangle((0, 880, W, 940), fill=(196, 180, 156))
    vgrad(d, (0, 1350, W, H), (90, 120, 70), (60, 84, 50))                   # gardens
    for x in range(0, W, 52):                                                # the barred gate in front
        d.rectangle((x, 1500, x + 16, H), fill=(30, 30, 32))
    d.rectangle((0, 1560, W, 1590), fill=(30, 30, 32)); d.rectangle((0, 2300, W, 2330), fill=(30, 30, 32))
    finish(im, "colonnato", grain=8, vign=0.45)


# ------------------------------------------------------------------ a worn suitcase by a rainy window, a letter on it (Monteverde 3)
def valigia():
    random.seed(83)
    im = Image.new("RGB", (W, H), (60, 66, 78))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1400), (120, 130, 146), (80, 88, 102))                # grey sky through the window
    d.rectangle((0, 1400, W, H), fill=(70, 56, 46))                          # floor
    d.rectangle((180, 260, 1260, 1380), outline=(40, 36, 34), width=40)      # window frame
    d.line((720, 260, 720, 1380), fill=(40, 36, 34), width=30)
    for _ in range(260):
        x, y = random.randint(200, 1240), random.randint(280, 1360)
        d.line((x, y, x + 2, y + random.randint(20, 50)), fill=(160, 170, 186), width=2)
    d.rounded_rectangle((330, 1640, 1110, 2200), 40, fill=(130, 84, 52))      # the suitcase
    d.rectangle((330, 1820, 1110, 1850), fill=(96, 60, 36))
    d.rounded_rectangle((620, 1540, 820, 1650), 30, outline=(80, 52, 32), width=26)
    d.polygon([(560, 1700), (900, 1680), (920, 1800), (580, 1820)], fill=(236, 230, 214))   # a letter
    d.line((600, 1740, 880, 1725), fill=(150, 140, 120), width=6)
    d.line((605, 1770, 860, 1758), fill=(150, 140, 120), width=6)
    finish(im, "valigia", grain=8, vign=0.45)


# ------------------------------------------------------------------ a small theatre at night, two figures by the lit door (Monteverde 3)
def teatrosera():
    random.seed(89)
    im = Image.new("RGB", (W, H), (24, 26, 40))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1500), (20, 24, 44), (50, 46, 70))                    # October night
    d.rectangle((0, 1900, W, H), fill=(52, 50, 56))                          # pavement
    d.rectangle((160, 700, 1280, 1900), fill=(150, 120, 96))                 # facade
    d.polygon([(120, 720), (720, 420), (1320, 720)], fill=(130, 102, 82))
    for x in (260, 1040):
        d.rectangle((x, 900, x + 140, 1160), fill=(236, 200, 120))           # lit windows
    d.rectangle((560, 1300, 880, 1900), fill=(248, 214, 140))                # the open lit door
    for fx, h in ((420, 520), (1000, 480)):                                   # two figures
        d.ellipse((fx - 45, 1900 - h - 90, fx + 45, 1900 - h), fill=(28, 24, 30))
        d.rounded_rectangle((fx - 70, 1900 - h, fx + 70, 1900), 40, fill=(28, 24, 30))
    for x in (90, 1350):                                                      # street lamps
        d.rectangle((x - 8, 1100, x + 8, 1900), fill=(30, 30, 34))
        d.ellipse((x - 40, 1060, x + 40, 1140), fill=(255, 220, 150))
    finish(im, "teatrosera", grain=8, vign=0.5)


# ------------------------------------------------------------------ the long shadow on the road, a little dog sniffing it (Cassia 3)
def ombracane():
    im = Image.new("RGB", (W, H), (214, 196, 160))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (226, 208, 170), (190, 170, 134))
    d.polygon([(560, 600), (760, 600), (1000, 2560), (380, 2560)], fill=(70, 58, 50))
    d.ellipse((560, 420, 760, 640), fill=(70, 58, 50))
    c = (40, 32, 28)                                                         # the dog, side view, leg raised
    d.ellipse((900, 1900, 1220, 2040), fill=c)                               # body
    d.ellipse((1180, 1820, 1320, 1940), fill=c)                              # head
    d.polygon([(1270, 1830), (1300, 1760), (1320, 1840)], fill=c)            # ear
    d.polygon([(1300, 1880), (1380, 1900), (1300, 1920)], fill=c)            # snout
    for x in (950, 1150):
        d.line((x, 2010, x, 2160), fill=c, width=26)
    d.line((930, 1990, 820, 1920), fill=c, width=24)                         # raised hind leg
    d.line((910, 1930, 860, 1840), fill=c, width=16)                         # tail
    finish(im, "ombracane", grain=9, vign=0.4)


# ------------------------------------------------------------------ a windscreen in the rain, red tail lights in the evening traffic (Ostia 3)
def parabrezza():
    random.seed(97)
    im = Image.new("RGB", (W, H), (20, 22, 30))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1600), (34, 38, 54), (60, 58, 70))                   # evening sky and road
    vgrad(d, (0, 1600, W, H), (30, 30, 34), (14, 14, 18))                   # dashboard
    for i, (x, y) in enumerate(((300, 1250), (560, 1180), (900, 1210), (1150, 1290))):   # tail lights
        r = 40 - i * 3
        for dx in (-90, 90):
            d.ellipse((x + dx - r, y - r, x + dx + r, y + r), fill=(230, 40, 40))
    im = im.filter(ImageFilter.GaussianBlur(18))
    d = ImageDraw.Draw(im)
    for _ in range(700):                                                      # drops on the glass
        x, y = random.randint(0, W), random.randint(0, 1600)
        r = random.randint(4, 14)
        d.ellipse((x - r, y - r, x + r, y + r), fill=(150, 160, 180))
    d.line((200, 1600, 900, 520), fill=(10, 10, 12), width=26)                 # the wiper
    d.rectangle((0, 1600, W, 1680), fill=(10, 10, 12))
    finish(im, "parabrezza", grain=8, vign=0.5)


# ------------------------------------------------------------------ a school door in the rain, a tall thin figure dripping (Torre Angela 3)
def scuola():
    random.seed(101)
    im = Image.new("RGB", (W, H), (110, 116, 124))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1100), (130, 136, 146), (100, 106, 116))
    d.rectangle((0, 600, W, 2000), fill=(196, 170, 130))                      # school facade
    for x in (120, 1080):
        for y in (720, 1060):
            d.rectangle((x, y, x + 240, y + 220), fill=(70, 84, 96))
    d.rectangle((480, 1100, 960, 2000), fill=(60, 50, 44))                    # the main door, opening
    d.rectangle((480, 1100, 720, 2000), fill=(230, 206, 150))                 # light from inside
    d.rectangle((0, 2000, W, H), fill=(80, 80, 86))
    c = (36, 36, 44)                                                          # tall thin young man
    d.ellipse((835, 1260, 925, 1360), fill=c)
    d.rounded_rectangle((830, 1360, 930, 1760), 30, fill=c)
    d.line((850, 1760, 845, 2000), fill=c, width=34); d.line((910, 1760, 915, 2000), fill=c, width=34)
    d.ellipse((845, 1295, 875, 1315), outline=(220, 220, 220), width=5); d.ellipse((885, 1295, 915, 1315), outline=(220, 220, 220), width=5)
    for _ in range(500):
        x, y = random.randint(0, W), random.randint(0, H)
        d.line((x, y, x + 4, y + random.randint(30, 70)), fill=(170, 178, 190), width=2)
    finish(im, "scuola", grain=8, vign=0.45)


# ------------------------------------------------------------------ new council blocks with pitched roofs and balconies, a field in front (Pietralata 4)
def palazzine():
    random.seed(103)
    im = Image.new("RGB", (W, H), (200, 210, 220))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, 1200), (150, 190, 226), (210, 220, 228))
    cols = [(214, 150, 110), (226, 196, 140), (200, 120, 96), (230, 214, 180)]
    for i, (x, w, h) in enumerate(((40, 420, 900), (500, 380, 1100), (920, 480, 820))):
        top = 1900 - h
        d.rectangle((x, top, x + w, 1900), fill=cols[i])
        d.polygon([(x - 30, top), (x + w // 2, top - 160), (x + w + 30, top)], fill=(150, 80, 60))
        for yy in range(top + 80, 1840, 170):
            for xx in range(x + 40, x + w - 80, 120):
                d.rectangle((xx, yy, xx + 60, yy + 90), fill=(70, 70, 80))
            d.rectangle((x + 20, yy + 90, x + w - 20, yy + 104), fill=(240, 236, 226))
    vgrad(d, (0, 1900, W, H), (150, 140, 90), (110, 100, 64))                 # bare field
    finish(im, "palazzine", grain=8, vign=0.4)


# ------------------------------------------------------------------ a home hairdresser's corner: mirror, scissors, a veiled figure (Marconi 3)
def parrucchiera():
    im = Image.new("RGB", (W, H), (200, 176, 160))
    d = ImageDraw.Draw(im)
    vgrad(d, (0, 0, W, H), (214, 190, 172), (170, 146, 132))
    d.rounded_rectangle((300, 400, 1140, 1500), 80, fill=(120, 110, 104))    # mirror frame
    d.rounded_rectangle((340, 440, 1100, 1460), 60, fill=(196, 210, 220))    # glass
    c = (60, 50, 70)                                                          # veiled woman, seen in the mirror
    d.ellipse((600, 700, 840, 960), fill=(222, 190, 160))
    d.chord((560, 640, 880, 1000), 180, 360, fill=c)
    d.polygon([(560, 820), (600, 1460), (840, 1460), (880, 820), (840, 960), (600, 960)], fill=c)
    d.rectangle((0, 1700, W, H), fill=(110, 84, 70))                          # shelf
    d.ellipse((380, 1760, 480, 1860), outline=(40, 40, 44), width=18)         # scissors
    d.ellipse((500, 1760, 600, 1860), outline=(40, 40, 44), width=18)
    d.polygon([(470, 1780), (520, 1780), (760, 1580), (740, 1560)], fill=(150, 150, 156))
    d.polygon([(500, 1780), (540, 1790), (800, 1640), (790, 1610)], fill=(150, 150, 156))
    d.rounded_rectangle((900, 1600, 1200, 1720), 50, fill=(220, 80, 90))     # hair dryer
    d.rectangle((1000, 1720, 1060, 1900), fill=(220, 80, 90))
    finish(im, "parrucchiera", grain=8, vign=0.4)


if __name__ == "__main__":
    names = sys.argv[1:] or ["attaccapanni", "drago", "ombrellone", "orologio"]
    for n in names:
        globals()[n]()
