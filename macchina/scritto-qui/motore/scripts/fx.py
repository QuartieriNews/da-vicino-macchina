# Motion elements for SCRITTO QUI. This file is exec'd inside render.py's namespace (it uses its helpers).
FONTS.update({
    "mono": "/usr/share/texmf/fonts/opentype/public/lm/lmmono10-regular.otf",
    "mono_b": "/usr/share/texmf/fonts/opentype/public/lm/lmmonolt10-bold.otf",
    "disp_i": f"{ROOT}/dl/PlayfairDisplay-Italic.ttf",
    "hand": f"{ROOT}/dl/Newsreader-Italic.ttf",
})
_rng = np.random.default_rng(7)


def paper(w, h, radius=10, tone=(246, 239, 222)):
    """A sheet of paper with a soft fibre texture (RGBA)."""
    n1 = cv2.GaussianBlur(_rng.standard_normal((h, w)).astype(np.float32), (0, 0), 9) * 22
    n2 = _rng.standard_normal((h, w)).astype(np.float32) * 3.2
    a = np.clip(np.array(tone, np.float32)[None, None] + (n1 + n2)[..., None] * np.array([1, 1, 1.15], np.float32), 0, 255)
    im = Image.fromarray(a.astype(np.uint8)).convert("RGBA")
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius, fill=255)
    im.putalpha(m)
    return im


def rotated(im, deg):
    return im.rotate(deg, expand=True, resample=Image.BICUBIC)


def blend_scaled(frame, layer, cx, cy, sx=1.0, sy=1.0, op=1.0):
    """Blend a layer centred at cx, cy with independent x/y scale (for flips and pops)."""
    rgb, al = layer
    h, w = rgb.shape[:2]
    nw, nh = max(2, int(round(w * sx))), max(2, int(round(h * sy)))
    if (nw, nh) != (w, h):
        rgb = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_AREA if sx * sy < 1 else cv2.INTER_LINEAR)
        al = cv2.resize(al, (nw, nh), interpolation=cv2.INTER_AREA if sx * sy < 1 else cv2.INTER_LINEAR)[..., None]
    blend(frame, (rgb, al), cx - nw / 2, cy - nh / 2, op)


def ease_back(x, s=1.7):
    x = min(1.0, max(0.0, x)) - 1
    return 1 + x * x * ((s + 1) * x + s)


class FX:
    pre = False  # True: runs right after the background, before scrims and captions
    mute = None  # (t0, t1) window in which the normal captions are hidden

    def draw(self, f, t):
        pass


class TramLine(FX):
    """A tram route drawing itself to the terminus."""

    def __init__(self, t0, t1, label="CAPOLINEA", y=1430):
        self.t0, self.t1, self.label, self.y = t0, t1, label, y
        self.f = font("sans_x", 30)

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.25, 0.4)
        if o <= 0:
            return
        hh = 240
        im = Image.new("RGBA", (W, hh), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        p = ease((t - self.t0) / 1.5)
        x0, x1, yy = 110, 930, 150
        xe = x0 + (x1 - x0) * p
        d.line((x0, yy + 4, xe, yy + 4), fill=(0, 0, 0, 150), width=14)
        d.line((x0, yy, xe, yy), fill=CREAM + (255,), width=9)
        for i in range(5):
            sx = x0 + (x1 - x0) * i / 4
            if sx <= xe + 1:
                r = 15 if i < 4 else 26
                d.ellipse((sx - r - 3, yy - r + 1, sx + r + 3, yy + r + 7), fill=(0, 0, 0, 150))
                d.ellipse((sx - r, yy - r, sx + r, yy + r), fill=CREAM + (255,))
                d.ellipse((sx - r + 6, yy - r + 6, sx + r - 6, yy + r - 6), fill=(RED if i == 4 else INK) + (255,))
        # the tram
        d.rounded_rectangle((xe - 46, yy - 62, xe + 46, yy - 20), 12, fill=GOLD + (255,), outline=INK + (255,), width=4)
        for wx in (-30, -8, 14):
            d.rounded_rectangle((xe + wx, yy - 54, xe + wx + 16, yy - 36), 3, fill=INK + (255,))
        if p >= 1:
            q = (t - self.t0 - 1.5)
            pulse = (q * 1.4) % 1.0
            r = 26 + 46 * pulse
            d.ellipse((x1 - r, yy - r, x1 + r, yy + r), outline=RED + (int(230 * (1 - pulse)),), width=6)
            a = int(255 * ease(q / 0.3))
            tw = sum(self.f.getlength(c) + 5 for c in self.label)
            bx = x1 + 30 - tw - 56
            d.rounded_rectangle((bx, 14, x1 + 30, 70), 28, fill=RED + (a,))
            x = bx + 28
            for c in self.label:
                d.text((x, 24), c, font=self.f, fill=(255, 255, 255, a))
                x += self.f.getlength(c) + 5
        blend(f, to_np(im), 0, self.y - 150, o)


class PaperNote(FX):
    """A sheet of paper that slides in; the words write themselves as they are spoken."""

    def __init__(self, t0, t1, lines, cy=1000, deg=-3.0, size=132):
        self.t0, self.t1, self.lines, self.cy, self.deg = t0, t1, lines, cy, deg
        self.mute = (t0 - 0.15, t1 + 0.3)
        self.f = font("disp_i", size)
        self.lh = int(size * 1.22)
        w = int(max(self.f.getlength(l[0]) for l in lines)) + 150
        h = self.lh * len(lines) + 150
        self.base = paper(w, h)
        d = ImageDraw.Draw(self.base)
        d.line((60, 46, w - 60, 46), fill=RED + (200,), width=4)
        d.line((60, h - 44, w - 60, h - 44), fill=(200, 186, 160, 255), width=3)
        self.w, self.h = w, h

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.01, 0.35)
        if o <= 0:
            return
        im = self.base.copy()
        tx = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(tx)
        m = Image.new("L", im.size, 0)
        dm = ImageDraw.Draw(m)
        strikes = []
        for i, ln in enumerate(self.lines):
            txt, a, b = ln[:3]
            y = 70 + i * self.lh
            x = (self.w - self.f.getlength(txt)) / 2
            d.text((x, y), txt, font=self.f, fill=INK + (255,))
            p = min(1.0, max(0.0, (t - a) / max(0.2, b - a)))
            if p > 0:
                dm.rectangle((0, y - 10, x + self.f.getlength(txt) * p + 14, y + self.lh + 6), fill=255)
            if len(ln) > 3 and t >= ln[3]:
                q = ease((t - ln[3]) / 0.3)
                strikes.append((x - 10, y + self.lh * 0.52, x - 10 + (self.f.getlength(txt) + 20) * q))
        tx.putalpha(Image.composite(tx.split()[3], Image.new("L", im.size, 0), m))
        im.alpha_composite(tx)
        ds = ImageDraw.Draw(im)
        for x0, yy, x1 in strikes:
            ds.line((x0, yy + 6, x1, yy - 4), fill=RED + (255,), width=9)
        k = ease_out((t - self.t0) / 0.5)
        out = (self.t1 - t) < 0.35
        sh, pad = shadowed(rotated(im, self.deg + (1 - k) * 5), blur=22, alpha=140, dy=14)
        x = (W - sh.width) / 2 + (1 - k) * 760 - (ease((0.35 - (self.t1 - t)) / 0.35) * 500 if out else 0)
        blend(f, to_np(sh), x, self.cy - sh.height / 2, o)


class PrintFrame(FX):
    """The photo as a print on a table of paper, with a hand-written caption."""
    pre = True

    def __init__(self, t0, t1, key, caption, cx=0.5, cy=0.5, deg=2.2, grade=None):
        self.t0, self.t1, self.deg = t0, t1, deg
        src = Image.open(f"{ROOT}/dl/img/{key}.jpg").convert("RGB")
        pw, ph = 800, 960
        s = max(pw / src.width, ph / src.height) * 1.12
        im = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)
        x = int(min(max(cx * im.width - pw / 2, 0), im.width - pw))
        y = int(min(max(cy * im.height - ph / 2, 0), im.height - ph))
        ph_im = im.crop((x, y, x + pw, y + ph))
        pr = paper(pw + 70, ph + 190, radius=6, tone=(250, 247, 240))
        pr.paste(ph_im, (35, 35))
        d = ImageDraw.Draw(pr)
        fh = font("hand", 62)
        d.text(((pr.width - fh.getlength(caption)) / 2, ph + 62), caption, font=fh, fill=(52, 46, 40, 255))
        self.pr = pr
        bg = np.asarray(paper(W, H, radius=0, tone=(58, 50, 44)).convert("RGB")).astype(np.float32)
        yy = np.linspace(-1, 1, H, dtype=np.float32)[:, None]
        xx = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
        self.bg = bg * (1 - 0.35 * (xx ** 2 + yy ** 2))[..., None]
        self.cache = {}

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.4, 0.4)
        if o <= 0:
            return
        f[:] = f * (1 - o) + self.bg * o
        p = (t - self.t0) / (self.t1 - self.t0)
        k = ease_back((t - self.t0) / 0.6, 1.2)
        deg = round(self.deg + (1 - k) * -7 + p * 0.8, 1)
        if deg not in self.cache:
            sh, pad = shadowed(rotated(self.pr, deg), blur=30, alpha=170, dy=22)
            self.cache = {deg: to_np(sh)}
        sc = 0.9 + 0.1 * k + 0.035 * p
        blend_scaled(f, self.cache[deg], W / 2, 900 + (1 - k) * 260, sc, sc, o)


class Ticket(FX):
    """A ticket flipping in (cinema by default; tram, bus... with other words)."""

    def __init__(self, t0, t1, cx=660, cy=1420, deg=-7, title="CINEMA", line="INGRESSO · POSTO UNICO",
                 place="Garbatella", num="0427", corner="SERALE", tone=(244, 222, 150)):
        self.t0, self.t1, self.cx, self.cy = t0, t1, cx, cy
        w, h = 640, 290
        im = paper(w, h, radius=18, tone=tone)
        d = ImageDraw.Draw(im)
        for yy in (0, h):  # notches
            d.ellipse((430 - 26, yy - 26, 430 + 26, yy + 26), fill=(0, 0, 0, 0))
        for y in range(34, h - 30, 22):
            d.line((430, y, 430, y + 11), fill=(120, 96, 40, 255), width=3)
        d.rounded_rectangle((18, 18, w - 18, h - 18), 10, outline=(120, 96, 40, 255), width=3)
        d.text((48, 44), title, font=font("serif", 96), fill=INK + (255,))
        fs = font("sans_x", 26)
        x = 52
        for c in line:
            d.text((x, 168), c, font=fs, fill=(90, 70, 30, 255))
            x += fs.getlength(c) + 4
        d.text((52, 214), place, font=font("hand", 44), fill=(90, 70, 30, 255))
        d.text((462, 60), "N°", font=font("mono_b", 44), fill=RED + (255,))
        d.text((462, 112), num, font=font("mono_b", 60), fill=RED + (255,))
        d.text((466, 200), corner, font=font("sans_x", 24), fill=(90, 70, 30, 255))
        sh, _ = shadowed(rotated(im, deg), blur=20, alpha=160, dy=14)
        self.layer = to_np(sh)

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.05, 0.3)
        if o <= 0:
            return
        k = ease_back((t - self.t0) / 0.55, 2.2)
        wob = 1 + 0.012 * math.sin((t - self.t0) * 2.4)
        blend_scaled(f, self.layer, self.cx, self.cy + (1 - min(1, k)) * 60, wob, max(0.04, k) * wob, o)


class Neon(FX):
    """A neon sign that flickers on (additive light)."""

    def __init__(self, t0, t1, text="BAR", cx=540, cy=520, size=300, color=(255, 70, 110)):
        self.t0, self.t1 = t0, t1
        ft = font("sans_x", size)
        tw = int(sum(ft.getlength(c) + 34 for c in text)) + 200
        th = size + 220
        tube = Image.new("L", (tw, th), 0)
        d = ImageDraw.Draw(tube)
        x = 100
        for c in text:
            d.text((x, 90), c, font=ft, fill=0, stroke_width=9, stroke_fill=255)
            d.text((x, 90), c, font=ft, fill=0)
            x += ft.getlength(c) + 34
        d.rounded_rectangle((40, 40, tw - 40, th - 40), 46, outline=255, width=8)
        core = np.asarray(tube).astype(np.float32) / 255
        g1 = cv2.GaussianBlur(core, (0, 0), 10)
        g2 = cv2.GaussianBlur(core, (0, 0), 46)
        col = np.array(color, np.float32)
        self.light = (core[..., None] * np.array([255, 235, 240], np.float32) * 0.9 + g1[..., None] * col * 1.5
                      + g2[..., None] * col * 2.2)
        self.x, self.y = int(cx - tw / 2), int(cy - th / 2)

    def draw(self, f, t):
        if t < self.t0 or t > self.t1 + 0.4:
            return
        q = t - self.t0
        pat = [(0.00, 0.0), (0.05, 1.0), (0.12, 0.1), (0.22, 0.9), (0.30, 0.25), (0.42, 1.0)]
        k = 1.0
        for a, v in pat:
            if q >= a:
                k = v
        if q > 0.42:
            k = 0.93 + 0.07 * math.sin(q * 37) * math.sin(q * 5.1)
        k *= 1 - ease((t - self.t1) / 0.4)
        h, w = self.light.shape[:2]
        x0, y0, x1, y1 = max(0, self.x), max(0, self.y), min(W, self.x + w), min(H, self.y + h)
        sl = (slice(y0 - self.y, y1 - self.y), slice(x0 - self.x, x1 - self.x))
        f[y0:y1, x0:x1] = f[y0:y1, x0:x1] * (1 - 0.25 * k) + self.light[sl] * k
        f *= (1 - 0.12 * k)  # the street gets darker when the sign is the light
        f[y0:y1, x0:x1] += self.light[sl] * 0.12 * k


class BigWord(FX):
    """A phrase set large in italic serif, with an underline that draws itself."""

    def __init__(self, t0, t1, text, color=CREAM, line=GOLD, cy=1040, size=170, flash=None):
        self.t0, self.t1, self.cy, self.flash = t0, t1, cy, flash
        self.mute = (t0 - 0.1, t1 + 0.1)
        ft = font("disp_i", size)
        lines = wrap(text, ft, 940)
        lh = int(size * 1.12)
        w, h = W, lh * len(lines) + 160
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        st = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d, ds = ImageDraw.Draw(im), ImageDraw.Draw(st)
        for i, ln in enumerate(lines):
            x = (w - ft.getlength(ln)) / 2
            ds.text((x, 40 + i * lh), ln, font=ft, fill=(0, 0, 0, 255), stroke_width=12, stroke_fill=(0, 0, 0, 255))
            d.text((x, 40 + i * lh), ln, font=ft, fill=tuple(color) + (255,))
        st = st.filter(ImageFilter.GaussianBlur(14))
        st.putalpha(st.split()[3].point(lambda v: int(v * 0.8)))
        st.alpha_composite(im)
        self.layer = to_np(st)
        lw = ft.getlength(lines[-1])
        self.ul = ((w - lw) / 2, 40 + len(lines) * lh + 26, lw)
        self.line, self.h = line, h

    def draw(self, f, t):
        if self.flash is not None:
            k = max(0.0, 1 - (t - self.flash) / 0.9) if t >= self.flash else 0.0
            if k > 0:
                f[:] = f * (1 - 0.5 * k) + np.array([150, 14, 10], np.float32) * 0.5 * k
        o = window(t, self.t0, self.t1, 0.18, 0.3)
        if o <= 0:
            return
        k = ease_out((t - self.t0) / 0.45)
        sc = 0.9 + 0.1 * k
        blend_scaled(f, self.layer, W / 2, self.cy, sc, sc, o)
        p = ease((t - self.t0 - 0.35) / 0.6)
        if p > 0:
            x, y, lw = self.ul
            yy = int(self.cy - self.h / 2 + y)
            x0, x1 = int(x), int(x + lw * p)
            f[yy + 6:yy + 26, x0 + 4:x1 + 4] *= (1 - 0.6 * o)
            f[yy:yy + 18, x0:x1] = f[yy:yy + 18, x0:x1] * (1 - o) + np.array(self.line, np.float32) * o


class FileCard(FX):
    """A typed case file: each row types itself when the narrator says it."""

    def __init__(self, t0, t1, title, rows, y=310, deg=-1.6):
        self.t0, self.t1, self.rows, self.y, self.deg = t0, t1, rows, y, deg
        self.fl, self.fv = font("sans_x", 26), font("mono_b", 60)
        w, h = 900, 140 + 112 * len(rows) + 24
        im = paper(w, h, radius=8, tone=(238, 226, 200))
        d = ImageDraw.Draw(im)
        d.rectangle((0, 0, w, 86), fill=(196, 52, 40, 255))
        x = 44
        for c in title:
            d.text((x, 27), c, font=font("sans_x", 30), fill=(255, 255, 255, 255))
            x += font("sans_x", 30).getlength(c) + 6
        for hx in (w - 150, w - 90):
            d.ellipse((hx, 26, hx + 34, 60), fill=(120, 28, 20, 255))
        for i, (lab, val, tt) in enumerate(rows):
            yy = 118 + i * 112
            x = 44
            for c in lab:
                d.text((x, yy), c, font=self.fl, fill=(150, 120, 80, 255))
                x += self.fl.getlength(c) + 4
            d.line((44, yy + 100, w - 44, yy + 100), fill=(205, 188, 150, 255), width=2)
        self.base, self.w, self.h = im, w, h

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.01, 0.35)
        if o <= 0:
            return
        im = self.base.copy()
        d = ImageDraw.Draw(im)
        for i, (lab, val, tt) in enumerate(self.rows):
            n = int(max(0, (t - tt) * 26))
            if n <= 0:
                continue
            s = val[:n]
            yy = 118 + i * 112 + 30
            d.text((44, yy), s, font=self.fv, fill=INK + (255,))
            if n <= len(val) + 8 and int(t * 6) % 2 == 0:
                cx = 44 + self.fv.getlength(s) + 6
                d.rectangle((cx, yy + 6, cx + 24, yy + 56), fill=RED + (255,))
        k = ease_out((t - self.t0) / 0.5)
        sh, _ = shadowed(rotated(im, self.deg), blur=22, alpha=150, dy=14)
        blend(f, to_np(sh), (W - sh.width) / 2, self.y - 40 - (1 - k) * 700, o)


class Fog(FX):
    """Memory loss: the picture blurs and loses colour."""
    pre = True

    def __init__(self, t0, t_full, t_clear):
        self.t0, self.t_full, self.t_clear = t0, t_full, t_clear

    def draw(self, f, t):
        k = ease((t - self.t0) / max(0.3, self.t_full - self.t0)) * (1 - ease((t - self.t_clear) / 0.5))
        if k <= 0.01:
            return
        b = cv2.GaussianBlur(f, (0, 0), 3 + 22 * k)
        g = b.mean(axis=2, keepdims=True)
        f[:] = b * (1 - 0.85 * k) + (g * 0.9 + 14) * 0.85 * k


class Magnifier(FX):
    """A magnifying glass searching the picture."""
    pre = True

    def __init__(self, t0, t1, path, r=215, zoom=1.75):
        self.t0, self.t1, self.path, self.r, self.zoom = t0, t1, path, r, zoom
        r2 = r + 60
        ring = Image.new("RGBA", (2 * r2 + 240, 2 * r2 + 240), (0, 0, 0, 0))
        d = ImageDraw.Draw(ring)
        c = r2
        d.line((c + r * 0.72, c + r * 0.72, c + r + 150, c + r + 150), fill=(40, 30, 22, 255), width=46)
        d.line((c + r * 0.72, c + r * 0.72, c + r + 150, c + r + 150), fill=(120, 84, 48, 255), width=30)
        d.ellipse((c - r - 16, c - r - 16, c + r + 16, c + r + 16), outline=(30, 26, 22, 255), width=26)
        d.ellipse((c - r - 10, c - r - 10, c + r + 10, c + r + 10), outline=(214, 180, 96, 255), width=14)
        sh, self.pad = shadowed(ring, blur=18, alpha=150, dy=12)
        self.ring, self.r2 = to_np(sh), r2
        yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32)
        dd = np.sqrt(xx ** 2 + yy ** 2)
        self.mask = np.clip((r - dd) / 2.0, 0, 1)[..., None]
        self.glint = (np.exp(-(((xx + r * 0.35) / (r * 0.5)) ** 2 + ((yy + r * 0.45) / (r * 0.28)) ** 2)) * 46)[..., None]

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.3, 0.35)
        if o <= 0:
            return
        p = (t - self.t0) / (self.t1 - self.t0) * (len(self.path) - 1)
        i = min(len(self.path) - 2, int(p))
        e = ease(p - i)
        cx = self.path[i][0] + (self.path[i + 1][0] - self.path[i][0]) * e
        cy = self.path[i][1] + (self.path[i + 1][1] - self.path[i][1]) * e
        cx, cy, r = int(cx), int(cy), self.r
        s = int(r / self.zoom)
        src = f[cy - s:cy + s, cx - s:cx + s]
        big = cv2.resize(src, (2 * r, 2 * r), interpolation=cv2.INTER_CUBIC) * 1.06 + self.glint
        m = self.mask * o
        f[cy - r:cy + r, cx - r:cx + r] = f[cy - r:cy + r, cx - r:cx + r] * (1 - m) + big * m
        blend(f, self.ring, cx - self.r2 - self.pad, cy - self.r2 - self.pad, o)


class Tiles(FX):
    """Memory coming back: the picture is in scattered grey pieces that fall into place and regain colour."""
    pre = True

    def __init__(self, t0, ta, tb, cols=3, rows=5):
        self.t0, self.ta, self.tb = t0, ta, tb
        self.cols, self.rows = cols, rows
        r = np.random.default_rng(11)
        n = cols * rows
        self.off = np.stack([r.uniform(-170, 170, n), r.uniform(-210, 210, n)], 1)
        order = r.permutation(n)
        self.delay = order / n * 0.62
        self.bg = np.array([22, 20, 18], np.float32)

    def draw(self, f, t):
        if t < self.t0 or t > self.tb + 0.7:
            return
        src = f.copy()
        fade = ease((t - self.t0) / 0.3)
        p = (t - self.ta) / (self.tb - self.ta)
        canvas = np.empty_like(f)
        canvas[:] = self.bg
        tw, th = W // self.cols, H // self.rows
        for idx in range(self.cols * self.rows):
            c, rr = idx % self.cols, idx // self.cols
            e = ease_out((p - self.delay[idx]) / 0.38)
            x0, y0 = c * tw, rr * th
            x1 = W if c == self.cols - 1 else x0 + tw
            y1 = H if rr == self.rows - 1 else y0 + th
            tile = src[y0:y1, x0:x1]
            g = tile.mean(axis=2, keepdims=True) * 0.82
            tile = g * (1 - e) + tile * e
            gap = int(round(9 * (1 - e)))
            dx, dy = int(self.off[idx, 0] * (1 - e)), int(self.off[idx, 1] * (1 - e))
            tx0, ty0 = x0 + dx + gap, y0 + dy + gap
            hh, ww = (y1 - y0) - 2 * gap, (x1 - x0) - 2 * gap
            sx0, sy0 = max(0, -tx0), max(0, -ty0)
            ex, ey = min(ww, W - tx0), min(hh, H - ty0)
            if ex <= sx0 or ey <= sy0:
                continue
            canvas[ty0 + sy0:ty0 + ey, tx0 + sx0:tx0 + ex] = tile[gap + sy0:gap + ey, gap + sx0:gap + ex]
        f[:] = src * (1 - fade) + canvas * fade


class Finish:
    """Film grain and a soft vignette on every frame."""

    def __init__(self):
        yy = np.linspace(-1, 1, H, dtype=np.float32)[:, None]
        xx = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
        self.vig = (1 - 0.2 * np.clip(xx ** 2 * 0.7 + yy ** 2 * 0.8, 0, 1) ** 1.3)[..., None]
        r = np.random.default_rng(3)
        self.grain = [cv2.GaussianBlur(r.standard_normal((H, W)).astype(np.float32), (0, 0), 0.8)[..., None] * 7.5
                      for _ in range(5)]

    def apply(self, f, t):
        f *= self.vig
        f += self.grain[int(t * 15) % 5]


class Rain(FX):
    """Rain: two layers of falling streaks over a colder, darker picture; optional lightning flashes."""

    def __init__(self, t0, t1, flashes=(), density=1.0):
        self.t0, self.t1, self.flashes = t0, t1, list(flashes)
        r = np.random.default_rng(5)
        self.layers = []
        h2 = H * 2
        for n, ln, wid, speed, amp in ((int(1500 * density), 38, 1, 1700, 0.5), (int(420 * density), 86, 2, 2700, 0.75)):
            im = Image.new("L", (W, h2), 0)
            d = ImageDraw.Draw(im)
            for x, y, v in zip(r.uniform(-120, W + 60, n), r.uniform(0, h2, n), r.uniform(80, 255, n)):
                for yy in (y, y - h2):  # drawn twice so the texture wraps without a seam
                    d.line((x, yy, x - ln * 0.16, yy + ln), fill=int(v), width=wid)
            a = cv2.GaussianBlur(np.asarray(im).astype(np.float32) / 255, (0, 0), 0.8) * amp
            self.layers.append((a, speed))
        self.tint = np.array([0.80, 0.86, 0.97], np.float32)
        self.col = np.array([205, 216, 236], np.float32)

    def draw(self, f, t):
        k = window(t, self.t0, self.t1, 0.9, 0.9)
        if k > 0:
            lum = f.mean(axis=2, keepdims=True)
            f[:] = (f * (1 - 0.35 * k) + lum * self.tint * 0.35 * k) * (1 - 0.14 * k)
            for a, speed in self.layers:
                h2 = a.shape[0]
                s = int((-(t - self.t0) * speed) % h2)
                win = a[s:s + H] if s + H <= h2 else np.concatenate([a[s:], a[:s + H - h2]])
                f += win[..., None] * self.col * (0.55 * k)
        for tf in self.flashes:
            q = t - tf
            if 0 <= q < 0.6:
                v = max(0.0, 1 - q / 0.1) * 0.85 + max(0.0, 1 - abs(q - 0.24) / 0.07) * 0.55
                if v > 0:
                    f[:] = f * (1 - 0.6 * v) + np.array([236, 242, 255], np.float32) * 0.6 * v


class Sign(FX):
    """A painted inn sign hanging from two chains: it drops in and swings until it settles."""

    def __init__(self, t0, t1, top="OSTERIA", sub="", cy=560):
        self.t0, self.t1, self.cy = t0, t1, cy
        bw, bh = 800, 250 if sub else 200
        board = paper(bw, bh, radius=22, tone=(112, 30, 24))
        d = ImageDraw.Draw(board)
        d.rounded_rectangle((14, 14, bw - 15, bh - 15), 16, outline=(226, 186, 92, 255), width=5)
        d.rounded_rectangle((26, 26, bw - 27, bh - 27), 12, outline=(150, 64, 40, 255), width=2)
        ft = font("serif", 118)
        x = (bw - sum(ft.getlength(c) + 14 for c in top) + 14) / 2
        for c in top:  # letter-spaced capitals, gold with a dark edge
            d.text((x + 3, 30 + 4), c, font=ft, fill=(40, 10, 8, 200))
            d.text((x, 30), c, font=ft, fill=(240, 202, 112, 255))
            x += ft.getlength(c) + 14
        if sub:
            fs = font("disp_i", 58)
            d.text(((bw - fs.getlength(sub)) / 2, 160), sub, font=fs, fill=(247, 236, 214, 255))
        top_y = 150
        cw, ch = bw + 160, bh + top_y + 120
        can = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        dc = ImageDraw.Draw(can)
        for ax, bx in ((cw / 2 - 250, 80 + 90), (cw / 2 + 250, 80 + bw - 90)):
            n = 9
            for i in range(n + 1):  # chain links
                px = ax + (bx - ax) * i / n
                py = top_y * i / n
                dc.ellipse((px - 7, py - 10, px + 7, py + 10), outline=(34, 30, 26, 255), width=4)
        can.alpha_composite(board, (80, top_y))
        sh, self.pad = shadowed(can, blur=20, alpha=150, dy=14)
        self.base, self.cache = sh, {}

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.05, 0.35)
        if o <= 0:
            return
        q = t - self.t0
        ang = round(7.5 * math.exp(-q / 1.5) * math.sin(2 * math.pi * q / 1.35), 1)
        if ang not in self.cache:
            if len(self.cache) > 60:
                self.cache = {}
            im = self.base.rotate(ang, resample=Image.BICUBIC, center=(self.base.width / 2, self.pad))
            self.cache[ang] = to_np(im)
        drop = (1 - ease_out(q / 0.55)) * -620
        blend(f, self.cache[ang], (W - self.base.width) / 2, self.cy - self.base.height / 2 + drop, o)


class Rings(FX):
    """Two gold wedding rings that pop in, linked, with a glint."""

    def __init__(self, t0, t1, cy=640):
        self.t0, self.t1, self.cy = t0, t1, cy
        r, th = 118, 30
        cw, ch = 2 * r + 2 * 92 + 120, 2 * r + 120
        can = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
        d = ImageDraw.Draw(can)
        c1, c2 = (cw / 2 - 92, ch / 2), (cw / 2 + 92, ch / 2)

        def ring(c, part=None):
            box = lambda k: (c[0] - r + k, c[1] - r + k, c[0] + r - k, c[1] + r - k)
            if part is None:
                d.ellipse(box(0), outline=(150, 98, 16, 255), width=th)
                d.ellipse(box(5), outline=(226, 176, 66, 255), width=th - 12)
                d.arc(box(9), 200, 300, fill=(255, 240, 180, 255), width=6)
            else:
                d.arc(box(0), part[0], part[1], fill=(150, 98, 16, 255), width=th)
                d.arc(box(5), part[0], part[1], fill=(226, 176, 66, 255), width=th - 12)
        ring(c1)
        ring(c2)
        ring(c1, (330, 30))  # the left ring passes over the right one here: the two look linked
        sh, _ = shadowed(can, blur=18, alpha=160, dy=12)
        self.layer = to_np(sh)
        st = Image.new("RGBA", (90, 90), (0, 0, 0, 0))
        ds = ImageDraw.Draw(st)
        ds.polygon([(45, 0), (52, 38), (90, 45), (52, 52), (45, 90), (38, 52), (0, 45), (38, 38)], fill=(255, 250, 225, 255))
        self.star = to_np(st.filter(ImageFilter.GaussianBlur(1.2)))
        self.sx, self.sy = W / 2 + 92 + 70, cy - 95

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.05, 0.3)
        if o <= 0:
            return
        q = t - self.t0
        k = max(0.04, ease_back(q / 0.5, 2.0))
        blend_scaled(f, self.layer, W / 2, self.cy + (1 - min(1.0, k)) * 40, k, k, o)
        g = q - 0.55
        if 0 < g < 0.6:
            s = math.sin(math.pi * g / 0.6)
            blend_scaled(f, self.star, self.sx, self.sy, 0.3 + 0.9 * s, 0.3 + 0.9 * s, o * s)


class Whisper(FX):
    """A secret said in a low voice: the picture goes dark and the words surface one by one."""

    def __init__(self, t0, t1, words, cy=1000, size=104, hot=()):
        self.t0, self.t1 = t0, t1
        self.mute = (t0 - 0.1, t1 + 0.15)
        ft = font("disp_i", size)
        lh = int(size * 1.25)
        sp = ft.getlength(" ")
        lines, cur, wcur = [], [], 0
        for txt, ts_ in words:  # wrap
            wl = ft.getlength(txt)
            if cur and wcur + sp + wl > 900:
                lines.append((cur, wcur))
                cur, wcur = [], 0
            cur.append((txt, ts_, wl))
            wcur += (sp if wcur else 0) + wl
        lines.append((cur, wcur))
        self.words = []
        y = cy - lh * len(lines) / 2
        for ln, lw in lines:
            x = (W - lw) / 2
            for txt, ts_, wl in ln:
                im = Image.new("RGBA", (int(wl) + 60, lh + 60), (0, 0, 0, 0))
                ImageDraw.Draw(im).text((30, 22), txt, font=ft,
                                        fill=((236, 84, 66) if norm(txt) in [norm(h) for h in hot] else CREAM) + (255,))
                sh, pad = shadowed(im, blur=12, alpha=200, dy=4)
                self.words.append((to_np(sh), x - 30 - pad, y - 22 - pad, ts_))
                x += wl + sp
            y += lh
        yy = np.linspace(-1, 1, H, dtype=np.float32)[:, None]
        xx = np.linspace(-1, 1, W, dtype=np.float32)[None, :]
        cyn = cy / H * 2 - 1
        self.dark = (0.42 + 0.5 * np.clip(xx ** 2 * 0.8 + ((yy - cyn) * 1.5) ** 2, 0, 1))[..., None]

    def draw(self, f, t):
        k = window(t, self.t0, self.t1, 0.35, 0.4)
        if k <= 0:
            return
        f *= 1 - self.dark * k
        for layer, x, y, ts_ in self.words:
            p = ease((t - ts_ + 0.08) / 0.32)
            if p > 0:
                blend(f, layer, x, y + (1 - p) * 16, p * k)


class Bang(FX):
    """Comic-strip noises with a jolt of the whole picture: a door slammed, things thrown."""

    def __init__(self, hits):
        self.hits = []
        for t0, text, x, y, deg, size in hits:
            ft = font("sans_x", size)
            w = int(ft.getlength(text)) + 80
            im = Image.new("RGBA", (w, size + 80), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.text((44, 34), text, font=ft, fill=RED + (255,), stroke_width=12, stroke_fill=RED + (255,))
            d.text((36, 26), text, font=ft, fill=GOLD + (255,), stroke_width=10, stroke_fill=INK + (255,))
            self.hits.append((t0, to_np(rotated(im, deg)), x, y))

    def draw(self, f, t):
        amp, q0 = 0.0, 0.0
        for t0, _, _, _ in self.hits:
            q = t - t0
            if 0 <= q < 0.4:
                amp += 26 * (1 - q / 0.4) ** 2
                q0 = q
        if amp > 0.6:
            dx, dy = amp * math.sin(q0 * 95), amp * math.cos(q0 * 71)
            M = np.array([[1.035, 0, -W * 0.0175 + dx], [0, 1.035, -H * 0.0175 + dy]], np.float32)
            f[:] = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        for t0, layer, x, y in self.hits:
            q = t - t0
            if 0 <= q < 0.8:
                s = max(0.05, ease_back(q / 0.22, 2.8))
                blend_scaled(f, layer, x, y, s, s, 1 - ease((q - 0.55) / 0.25))


class Wall(FX):
    """A thin wall drawn between two flats, a label on each side; sound waves cross it, muffled."""
    pre = False

    def __init__(self, t0, t1, left, right, tl, tr, waves=None, x=540, y0=600, y1=1460):
        self.t0, self.t1, self.tl, self.tr, self.waves = t0, t1, tl, tr, waves
        self.x, self.y0, self.y1 = x, y0, y1
        fl = font("sans_x", 30)

        def pill(txt):
            tw = sum(fl.getlength(c) + 5 for c in txt) - 5
            im = Image.new("RGBA", (int(tw) + 48, 60), (0, 0, 0, 0))
            d = ImageDraw.Draw(im)
            d.rounded_rectangle((0, 0, im.width - 1, 59), 30, fill=CREAM + (255,))
            xx = 24
            for c in txt:
                d.text((xx, 13), c, font=fl, fill=INK + (255,))
                xx += fl.getlength(c) + 5
            sh, pad = shadowed(im, blur=10, alpha=150, dy=5)
            return to_np(sh), sh.width, pad
        self.left, self.right = pill(left), pill(right)

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.2, 0.4)
        if o <= 0:
            return
        p = ease((t - self.t0) / 0.7)
        ye = int(self.y0 + (self.y1 - self.y0) * p)
        x = self.x
        f[self.y0:ye, x - 13:x + 17] *= 1 - 0.45 * o  # shadow
        f[self.y0:ye, x - 9:x + 9] = f[self.y0:ye, x - 9:x + 9] * (1 - 0.92 * o) + np.array(CREAM, np.float32) * 0.92 * o
        for i in range(self.y0 + 30, ye, 64):  # bricks
            f[i:i + 3, x - 9:x + 9] *= 1 - 0.35 * o
        for (layer, w, pad), tt, side in ((self.left, self.tl, -1), (self.right, self.tr, 1)):
            a = ease_out((t - tt) / 0.35) * o
            if a > 0:
                lx = x - 36 - w + pad if side < 0 else x + 36 - pad
                blend(f, layer, lx + side * (1 - a) * 40, self.y0 - 96 - pad, a)
        if self.waves and self.waves[0] <= t <= self.waves[1] + 0.8:
            cx, cy = x + 250, (self.y0 + self.y1) // 2
            lay = np.zeros((H, W), np.float32)
            for i in range(3):
                ph = ((t - self.waves[0]) * 0.85 + i / 3) % 1.0
                if t > self.waves[1] and ph < 0.2:
                    continue
                rr = int(50 + 620 * ph)
                cv2.circle(lay, (cx, cy), rr, float(1 - ph), 9, lineType=cv2.LINE_AA)
            lay[:, :x - 12] *= 0.4  # through the wall the sound arrives muffled
            lay[:self.y0] = 0
            lay[self.y1:] = 0
            f += lay[..., None] * np.array([255, 236, 190], np.float32) * (0.75 * o)


class Night(FX):
    """Evening falls: the picture darkens and turns blue, then the light comes back."""
    pre = True

    def __init__(self, t0, t1):
        self.t0, self.t1 = t0, t1
        self.tint = np.array([0.55, 0.62, 0.86], np.float32)

    def draw(self, f, t):
        k = ease((t - self.t0) / 1.0) * (1 - ease((t - self.t1) / 0.6))
        if k > 0.01:
            f[:] = f * (1 - k) + f * self.tint * 0.72 * k


class Blast(FX):
    """A bomb: white flash, the picture shakes, then stays grey and dusty."""
    pre = True

    def __init__(self, t0, t1):
        self.t0, self.t1 = t0, t1

    def draw(self, f, t):
        q = t - self.t0
        if q < 0 or t > self.t1 + 0.6:
            return
        amp = 30 * max(0.0, 1 - q / 0.6) ** 2
        if amp > 0.5:
            dx, dy = amp * math.sin(q * 90), amp * math.cos(q * 67)
            M = np.array([[1.04, 0, -W * 0.02 + dx], [0, 1.04, -H * 0.02 + dy]], np.float32)
            f[:] = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        k = ease(q / 0.5) * (1 - ease((t - self.t1) / 0.6))
        if k > 0:
            g = f.mean(axis=2, keepdims=True)
            f[:] = f * (1 - 0.85 * k) + (g * np.array([1.02, 0.97, 0.88], np.float32) + 10) * 0.85 * k
        fl = max(0.0, 1 - q / 0.3) ** 0.7
        if fl > 0:
            f[:] = f * (1 - fl) + np.array([255, 250, 240], np.float32) * fl


class Stamp(FX):
    """A rubber stamp slammed on the picture (for example FALSO over a document)."""

    def __init__(self, t0, t1, text="FALSO", cx=540, cy=470, deg=-14, size=150, color=(206, 38, 30)):
        self.t0, self.t1, self.cx, self.cy = t0, t1, cx, cy
        ft = font("sans_x", size)
        tw = int(sum(ft.getlength(c) + 10 for c in text)) + 90
        th = size + 90
        im = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((8, 8, tw - 9, th - 9), 18, outline=color + (255,), width=12)
        x = 45
        for c in text:
            d.text((x, 30), c, font=ft, fill=color + (255,))
            x += ft.getlength(c) + 10
        a = np.asarray(im).astype(np.float32)
        r = np.random.default_rng(9)
        n = cv2.GaussianBlur(r.standard_normal(a.shape[:2]).astype(np.float32), (0, 0), 1.6)
        a[..., 3] *= np.clip(0.78 + n * 0.9, 0, 1)  # worn ink
        im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
        self.layer = to_np(rotated(im, deg))

    def draw(self, f, t):
        q = t - self.t0
        if q < 0 or t > self.t1 + 0.3:
            return
        o = 1 - ease((t - self.t1) / 0.3)
        k = ease_out(q / 0.16)
        sc = 1.7 - 0.7 * k
        if 0.14 < q < 0.5:
            amp = 14 * (1 - (q - 0.14) / 0.36)
            M = np.array([[1, 0, amp * math.sin(q * 80)], [0, 1, amp * math.cos(q * 70)]], np.float32)
            f[:] = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        blend_scaled(f, self.layer, self.cx, self.cy, sc, sc, min(1.0, k * 1.3) * 0.92 * o)


class Countdown(FX):
    """A digital clock that counts the hours left, ticking fast."""

    def __init__(self, t0, t1, start="12:00:00", label="ALLA PARTENZA", cy=560, speed=37.0):
        self.t0, self.t1, self.cy, self.speed = t0, t1, cy, speed
        h, m, s_ = [int(x) for x in start.split(":")]
        self.secs = h * 3600 + m * 60 + s_
        self.fd, self.fl = font("mono_b", 150), font("sans_x", 30)
        self.label = label
        w, hh = 760, 300
        box = Image.new("RGBA", (w, hh), (0, 0, 0, 0))
        d = ImageDraw.Draw(box)
        d.rounded_rectangle((0, 0, w - 1, hh - 1), 26, fill=(12, 12, 10, 235), outline=(255, 196, 40, 255), width=4)
        x = (w - sum(self.fl.getlength(c) + 6 for c in label)) / 2
        for c in label:
            d.text((x, 30), c, font=self.fl, fill=(255, 196, 40, 255))
            x += self.fl.getlength(c) + 6
        sh, self.pad = shadowed(box, blur=18, alpha=170, dy=10)
        self.box, self.w, self.h = sh, w, hh

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.15, 0.3)
        if o <= 0:
            return
        left = max(0, self.secs - int((t - self.t0) * self.speed))
        txt = f"{left // 3600:02d}:{left % 3600 // 60:02d}:{left % 60:02d}"
        im = self.box.copy()
        g = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(g)
        x = (im.width - self.fd.getlength(txt)) / 2
        d.text((x, self.pad + 86), txt, font=self.fd, fill=(255, 205, 60, 255))
        glow = g.filter(ImageFilter.GaussianBlur(10))
        im.alpha_composite(glow)
        im.alpha_composite(g)
        k = ease_back((t - self.t0) / 0.45, 1.6)
        blend_scaled(f, to_np(im), W / 2, self.cy, max(0.05, k), max(0.05, k), o)


class Planks(FX):
    """Two planks nailed across the picture: the house is barricaded."""

    def __init__(self, t0, t1, hits=None):
        self.t0, self.t1 = t0, t1
        self.hits = hits or [(t0, 640, -11), (t0 + 0.35, 1430, 8)]
        self.layers = []
        for i, (tt, y, deg) in enumerate(self.hits):
            pw, ph = 1500, 150
            pl = paper(pw, ph, radius=6, tone=(132, 90, 52))
            d = ImageDraw.Draw(pl)
            r = np.random.default_rng(20 + i)
            for yy in r.uniform(18, ph - 18, 9):  # grain of the wood
                d.line((0, yy, pw, yy + r.uniform(-6, 6)), fill=(96, 62, 34, 120), width=2)
            d.rectangle((0, 0, pw - 1, ph - 1), outline=(70, 44, 24, 255), width=5)
            for nx in (330, 760, 1170):
                d.ellipse((nx - 13, ph / 2 - 13, nx + 13, ph / 2 + 13), fill=(48, 44, 40, 255))
                d.ellipse((nx - 6, ph / 2 - 8, nx + 2, ph / 2 - 1), fill=(150, 146, 140, 255))
            sh, _ = shadowed(rotated(pl, deg), blur=20, alpha=180, dy=16)
            self.layers.append((tt, y, to_np(sh)))

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.01, 0.35)
        if o <= 0:
            return
        amp = 0.0
        for tt, _, _ in self.layers:
            q = t - tt
            if 0 <= q < 0.35:
                amp += 18 * (1 - q / 0.35) ** 2
        if amp > 0.5:
            M = np.array([[1.03, 0, -W * 0.015 + amp * math.sin(t * 90)], [0, 1.03, -H * 0.015 + amp * math.cos(t * 75)]],
                         np.float32)
            f[:] = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        for tt, y, layer in self.layers:
            q = t - tt
            if q < 0:
                continue
            k = ease_out(q / 0.18)
            sc = 1.25 - 0.25 * k
            blend_scaled(f, layer, W / 2, y, sc, sc, min(1.0, k * 1.5) * o)


class Invite(FX):
    """An elegant invitation card that pops in."""

    def __init__(self, t0, t1, top="SEI INVITATO", mid="La festa", low="VILLA ADA · STASERA", cy=600, deg=-4):
        self.t0, self.t1, self.cy = t0, t1, cy
        w, h = 760, 430
        im = paper(w, h, radius=14, tone=(250, 244, 230))
        d = ImageDraw.Draw(im)
        d.rectangle((18, 18, w - 19, h - 19), outline=(176, 132, 40, 255), width=4)
        d.rectangle((30, 30, w - 31, h - 31), outline=(176, 132, 40, 255), width=2)
        fl = font("sans_x", 28)
        for txt, y in ((top, 66), (low, 330)):
            tw = sum(fl.getlength(c) + 8 for c in txt) - 8
            x = (w - tw) / 2
            for c in txt:
                d.text((x, y), c, font=fl, fill=(140, 100, 26, 255))
                x += fl.getlength(c) + 8
        fm = font("disp_i", 120)
        d.text(((w - fm.getlength(mid)) / 2, 120), mid, font=fm, fill=INK + (255,))
        sh, _ = shadowed(rotated(im, deg), blur=22, alpha=160, dy=14)
        self.layer = to_np(sh)

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.05, 0.3)
        if o <= 0:
            return
        k = max(0.05, ease_back((t - self.t0) / 0.5, 1.8))
        blend_scaled(f, self.layer, W / 2, self.cy + (1 - min(1.0, k)) * 80, k, k, o)


class Binoculars(FX):
    """The picture seen through binoculars, sweeping slowly."""
    pre = True

    def __init__(self, t0, t1):
        self.t0, self.t1 = t0, t1
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        r = 390
        m1 = np.clip((r - np.sqrt((xx - 360) ** 2 + (yy - 960) ** 2)) / 6, 0, 1)
        m2 = np.clip((r - np.sqrt((xx - 720) ** 2 + (yy - 960) ** 2)) / 6, 0, 1)
        self.mask = np.maximum(m1, m2)[..., None]

    def draw(self, f, t):
        k = window(t, self.t0, self.t1, 0.25, 0.3)
        if k <= 0:
            return
        q = t - self.t0
        dx = 60 * math.sin(q * 1.3)
        M = np.array([[1.35, 0, -W * 0.175 + dx], [0, 1.35, -H * 0.175]], np.float32)
        z = cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        view = z * self.mask + np.array([6, 6, 6], np.float32) * (1 - self.mask)
        f[:] = f * (1 - k) + view * k


class Torch(FX):
    """Darkness underground: a torch light moves along the picture."""
    pre = True

    def __init__(self, t0, t1, path=((300, 1300), (760, 900), (420, 700), (620, 1100)), r=440):
        self.t0, self.t1, self.path, self.r = t0, t1, path, r
        yy, xx = np.mgrid[-r:r, -r:r].astype(np.float32)
        self.spot = np.clip(1 - np.sqrt(xx ** 2 + yy ** 2) / r, 0, 1) ** 1.6

    def draw(self, f, t):
        k = window(t, self.t0, self.t1, 0.5, 0.5)
        if k <= 0:
            return
        p = min(0.999, max(0.0, (t - self.t0) / max(0.5, self.t1 - self.t0))) * (len(self.path) - 1)
        i = int(p)
        e = ease(p - i)
        cx = int(self.path[i][0] + (self.path[i + 1][0] - self.path[i][0]) * e)
        cy = int(self.path[i][1] + (self.path[i + 1][1] - self.path[i][1]) * e)
        light = np.zeros((H, W), np.float32)
        r = self.r
        x0, y0, x1, y1 = max(0, cx - r), max(0, cy - r), min(W, cx + r), min(H, cy + r)
        light[y0:y1, x0:x1] = self.spot[y0 - (cy - r):y1 - (cy - r), x0 - (cx - r):x1 - (cx - r)]
        flick = 0.92 + 0.08 * math.sin(t * 23) * math.sin(t * 7.3)
        lit = (0.2 + 0.85 * light * flick)[..., None]
        f[:] = f * (1 - k) + (f * lit * np.array([1.08, 0.95, 0.78], np.float32)) * k


class Gauge(FX):
    """A fuel gauge: the needle falls to empty and the E blinks."""

    def __init__(self, t0, t1, cy=620):
        self.t0, self.t1, self.cy = t0, t1, cy
        w, h = 620, 380
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 36, fill=(18, 18, 20, 235), outline=(200, 200, 205, 255), width=5)
        cx, cy, r = w / 2, h - 70, 230
        for i in range(9):
            a = math.radians(200 - i * 27.5)
            l = 34 if i % 2 == 0 else 18
            d.line((cx + (r - l) * math.cos(a), cy - (r - l) * math.sin(a), cx + r * math.cos(a), cy - r * math.sin(a)),
                   fill=(235, 235, 235, 255), width=6)
        fl = font("sans_x", 54)
        d.text((cx - r - 6, cy - 70), "E", font=fl, fill=(235, 235, 235, 255))
        d.text((cx + r - 34, cy - 70), "F", font=fl, fill=(235, 235, 235, 255))
        sh, self.pad = shadowed(im, blur=18, alpha=160, dy=10)
        self.base, self.c, self.r = sh, (cx + self.pad, cy + self.pad), r
        self.fe = fl

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.15, 0.3)
        if o <= 0:
            return
        q = t - self.t0
        p = ease_out(q / 1.1)
        ang = 160 - 135 * p + 4 * math.sin(q * 18) * (1 - p)  # degrees from F (20°) down to E (160°)
        ang = 20 + (ang - 20)
        val = 160 - 140 * p
        im = self.base.copy()
        d = ImageDraw.Draw(im)
        a = math.radians(180 - val)
        cx, cy = self.c
        d.line((cx, cy, cx + (self.r - 40) * math.cos(a), cy - (self.r - 40) * math.sin(a)), fill=(232, 64, 48, 255), width=10)
        d.ellipse((cx - 20, cy - 20, cx + 20, cy + 20), fill=(220, 220, 220, 255))
        if q > 1.0 and int(q * 3) % 2 == 0:
            d.text((cx - self.r - 6, cy - 70), "E", font=self.fe, fill=(255, 70, 50, 255))
        blend(f, to_np(im), (W - im.width) / 2, self.cy - im.height / 2, o)


def _padlock(scale=1.0, open_=False, body=(200, 160, 60)):
    w, h = int(220 * scale), int(300 * scale)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    sw = int(26 * scale)
    lift = int(46 * scale) if open_ else 0
    d.arc((int(45 * scale), int(20 * scale) - lift, int(175 * scale), int(170 * scale) - lift), 180, 360,
          fill=(170, 170, 178, 255), width=sw)
    d.line((int(45 * scale) + sw // 2, int(95 * scale) - lift, int(45 * scale) + sw // 2, int(150 * scale)),
           fill=(170, 170, 178, 255), width=sw)
    d.line((int(175 * scale) - sw // 2, int(95 * scale) - lift, int(175 * scale) - sw // 2, int(130 * scale)),
           fill=(170, 170, 178, 255), width=sw)
    d.rounded_rectangle((int(14 * scale), int(130 * scale), w - int(14 * scale), h - int(8 * scale)), int(26 * scale),
                        fill=body + (255,), outline=tuple(int(c * 0.6) for c in body) + (255,), width=max(2, int(5 * scale)))
    d.ellipse((w / 2 - 16 * scale, 190 * scale, w / 2 + 16 * scale, 222 * scale), fill=(40, 30, 20, 255))
    d.rectangle((w / 2 - 6 * scale, 210 * scale, w / 2 + 6 * scale, 250 * scale), fill=(40, 30, 20, 255))
    return im


class Lock(FX):
    """A padlock snaps shut; then its key flies away towards the river."""

    def __init__(self, t0, t1, t_close, t_key, cx=540, cy=620):
        self.t0, self.t1, self.tc, self.tk, self.cx, self.cy = t0, t1, t_close, t_key, cx, cy
        self.open = to_np(shadowed(_padlock(1.5, True), blur=16, alpha=150, dy=10)[0])
        self.shut = to_np(shadowed(_padlock(1.5, False), blur=16, alpha=150, dy=10)[0])
        k = Image.new("RGBA", (190, 70), (0, 0, 0, 0))
        d = ImageDraw.Draw(k)
        d.ellipse((0, 5, 60, 65), outline=(214, 178, 80, 255), width=14)
        d.rectangle((52, 28, 180, 42), fill=(214, 178, 80, 255))
        d.rectangle((140, 42, 152, 62), fill=(214, 178, 80, 255))
        d.rectangle((165, 42, 177, 58), fill=(214, 178, 80, 255))
        self.key = k

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.1, 0.3)
        if o <= 0:
            return
        k = max(0.05, ease_back((t - self.t0) / 0.45, 1.6))
        layer = self.shut if t >= self.tc else self.open
        bump = 1 + 0.06 * max(0.0, 1 - (t - self.tc) / 0.2) if t >= self.tc else 1.0
        blend_scaled(f, layer, self.cx, self.cy, k * bump, k * bump, o)
        q = t - self.tk
        if 0 <= q < 1.4:
            x = self.cx + 40 + 520 * q
            y = self.cy + 120 - 420 * q + 520 * q * q
            ang = q * 540
            kk = to_np(self.key.rotate(ang, expand=True, resample=Image.BICUBIC))
            blend(f, kk, x - kk[0].shape[1] / 2, y - kk[0].shape[0] / 2, o * (1 - ease((q - 1.0) / 0.4)))


class Locks(FX):
    """Padlocks of every colour multiply across the picture."""

    def __init__(self, t0, t1, n=46):
        self.t0, self.t1 = t0, t1
        r = np.random.default_rng(13)
        cols = [(200, 160, 60), (204, 60, 56), (60, 120, 200), (90, 170, 90), (230, 120, 170), (240, 200, 70), (150, 90, 200)]
        self.items = []
        for i in range(n):
            sc = r.uniform(0.28, 0.5)
            im = rotated(_padlock(sc, False, cols[i % len(cols)]), r.uniform(-25, 25))
            self.items.append((to_np(im), r.uniform(60, W - 60), r.uniform(330, 1620), i / n * 2.2))

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.05, 0.4)
        if o <= 0:
            return
        for layer, x, y, dl in self.items:
            q = t - self.t0 - dl
            if q > 0:
                k = max(0.05, ease_back(q / 0.3, 2.0))
                blend_scaled(f, layer, x, y, k, k, o)


class Bird(FX):
    """A swallow crossing the picture, flapping."""

    def __init__(self, t0, t1, path=((-120, 760), (420, 620), (760, 820), (1220, 560))):
        self.t0, self.t1, self.path = t0, t1, path

    def draw(self, f, t):
        if t < self.t0 or t > self.t1:
            return
        p = (t - self.t0) / (self.t1 - self.t0) * (len(self.path) - 1)
        i = min(len(self.path) - 2, int(p))
        e = p - i
        x = self.path[i][0] + (self.path[i + 1][0] - self.path[i][0]) * e
        y = self.path[i][1] + (self.path[i + 1][1] - self.path[i][1]) * e
        fl = math.sin(t * 14)
        im = Image.new("RGBA", (300, 220), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        cx, cy = 150, 110
        wy = 70 * fl
        col = (24, 22, 30, 255)
        d.polygon([(cx - 10, cy), (cx - 135, cy - wy - 10), (cx - 60, cy - wy * 0.4 + 12)], fill=col)
        d.polygon([(cx + 10, cy), (cx + 135, cy - wy - 10), (cx + 60, cy - wy * 0.4 + 12)], fill=col)
        d.ellipse((cx - 22, cy - 16, cx + 34, cy + 16), fill=col)
        d.polygon([(cx - 18, cy), (cx - 70, cy + 34), (cx - 40, cy + 4), (cx - 72, cy - 26)], fill=col)
        sh = to_np(im)
        blend(f, sh, x - 150, y - 110, 1.0)


class Collapse(FX):
    """The picture breaks into pieces that fall away (a building giving way)."""
    pre = True

    def __init__(self, t0, t1, cols=4, rows=6):
        self.t0, self.t1, self.cols, self.rows = t0, t1, cols, rows
        r = np.random.default_rng(17)
        n = cols * rows
        self.delay = r.uniform(0, 0.35, n)
        self.spin = r.uniform(-1, 1, n)
        self.bg = np.array([30, 27, 24], np.float32)

    def draw(self, f, t):
        q = t - self.t0
        if q < 0 or t > self.t1 + 0.6:
            return
        out = 1 - ease((t - self.t1) / 0.6)
        src = f.copy()
        canvas = np.empty_like(f)
        canvas[:] = self.bg
        tw, th = W // self.cols, H // self.rows
        amp = 16 * max(0.0, 1 - q / 0.5)
        for idx in range(self.cols * self.rows):
            c, rr = idx % self.cols, idx // self.cols
            qq = max(0.0, q - 0.25 - self.delay[idx] - (self.rows - rr) * 0.04)
            dy = int(2400 * qq * qq)
            dx = int(self.spin[idx] * 120 * qq + (amp * math.sin(t * 80) if qq == 0 else 0))
            x0, y0 = c * tw, rr * th
            x1 = W if c == self.cols - 1 else x0 + tw
            y1 = H if rr == self.rows - 1 else y0 + th
            tx0, ty0 = x0 + dx, y0 + dy
            if ty0 >= H:
                continue
            sx0, sy0 = max(0, -tx0), max(0, -ty0)
            ex, ey = min(x1 - x0, W - tx0), min(y1 - y0, H - ty0)
            if ex > sx0 and ey > sy0:
                canvas[ty0 + sy0:ty0 + ey, tx0 + sx0:tx0 + ex] = src[y0 + sy0:y0 + ey, x0 + sx0:x0 + ex]
        f[:] = src * (1 - out) + canvas * out


class Curtain(FX):
    """A fitting-room curtain: it slides closed, then opens on the picture."""

    def __init__(self, t0, t_open, t1):
        self.t0, self.to, self.t1 = t0, t_open, t1
        xx = np.arange(W // 2, dtype=np.float32)
        folds = 0.72 + 0.28 * np.cos(xx / 34.0) ** 2
        panel = np.ones((H, W // 2, 3), np.float32) * np.array([128, 22, 30], np.float32) * folds[None, :, None]
        self.panel = panel

    def draw(self, f, t):
        if t < self.t0 or t > self.t1:
            return
        if t < self.to:
            p = ease_out((t - self.t0) / 0.5)
        else:
            p = 1 - ease((t - self.to) / 0.7)
        if p <= 0.002:
            return
        w = int(W // 2 * p)
        if w > 0:
            f[:, :w] = self.panel[:, W // 2 - w:]
            f[:, W - w:] = self.panel[:, :w][:, ::-1]
            f[:, w - 8:w] *= 0.6
            f[:, W - w:W - w + 8] *= 0.6


class Footprints(FX):
    """Shoe prints appear one after the other across the picture (the cobbler's eye)."""

    def __init__(self, t0, t1, n=7):
        self.t0, self.t1, self.n = t0, t1, n
        im = Image.new("RGBA", (90, 210), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse((6, 0, 84, 120), fill=(244, 236, 218, 215))
        d.rounded_rectangle((16, 140, 74, 205), 22, fill=(244, 236, 218, 215))
        self.left = im
        self.right = im.transpose(Image.FLIP_LEFT_RIGHT)
        self.steps = []
        for i in range(n):
            x = 260 + i * 95 + (40 if i % 2 else -40)
            y = 1500 - i * 150
            self.steps.append((x, y, i % 2))

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.05, 0.4)
        if o <= 0:
            return
        dt = (self.t1 - self.t0 - 0.4) / self.n
        for i, (x, y, side) in enumerate(self.steps):
            q = t - self.t0 - i * dt
            if q > 0:
                a = ease(q / 0.2) * o
                im = (self.right if side else self.left).rotate(-18, expand=True, resample=Image.BICUBIC)
                blend(f, to_np(im), x - im.width / 2, y - im.height / 2, a)


class Disc(FX):
    """A huge dark round thing hanging still over the rooftops (the 'flying saucer' of the Trullo)."""
    pre = True

    def __init__(self, t0, t1, cx=560, cy=560, w=820, h=250):
        self.t0, self.t1, self.cx, self.cy = t0, t1, cx, cy
        pw, ph = w + 160, h + 260
        yy, xx = np.mgrid[0:ph, 0:pw].astype(np.float32)
        nx, ny = (xx - pw / 2) / (w / 2), (yy - ph / 2 + 30) / (h / 2)
        r = np.sqrt(nx ** 2 + ny ** 2)
        body = np.clip((1.0 - r) / 0.035, 0, 1)                       # crisp but anti-aliased rim
        shade = 0.55 + 0.45 * np.clip(-ny, -1, 1) * 0.5 + 0.25 * (1 - r)
        base = np.array([54, 40, 34], np.float32)                     # dark, a little brown
        rgb = base[None, None] * shade[..., None]
        rim = np.exp(-((r - 0.93) / 0.03) ** 2) * np.clip(-ny, 0, 1)   # light catching the top edge
        rgb += rim[..., None] * np.array([120, 104, 92], np.float32)
        band = np.exp(-((ny - 0.25) / 0.08) ** 2) * body              # a darker belt around the side
        rgb *= (1 - 0.35 * band[..., None])
        # soft shadow cast on the sky below
        sh = np.exp(-((nx / 1.05) ** 2 + ((ny - 1.25) / 0.55) ** 2) * 2.2) * 0.45
        a = np.maximum(body, sh * (1 - body))
        rgb = rgb * body[..., None] + np.zeros(3, np.float32) * (1 - body[..., None])
        self.layer = (np.clip(rgb, 0, 255), a[..., None])

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 1.2, 0.6)
        if o <= 0:
            return
        f *= (1 - 0.18 * o)                                           # the morning gets darker under it
        bob = 7 * math.sin((t - self.t0) * 1.3)
        sc = 0.94 + 0.06 * ease((t - self.t0) / 2.5)
        blend_scaled(f, self.layer, self.cx, self.cy + bob, sc, sc, o)


class Detour(FX):
    """A trolleybus route on a small map: the planned line, then the real one wandering off into the fields."""

    def __init__(self, t0, t1, t_off, t_hill, t_road, t_field, cy=470):
        self.t0, self.t1, self.cy = t0, t1, cy
        self.tt = (t_off, t_hill, t_road, t_field)
        self.f, self.fs = font("sans_x", 36), font("sans_b", 32)
        self.w, self.h = 940, 640
        # nodes in card coordinates
        self.A, self.T, self.B = (300, 540), (580, 480), (850, 360)      # Monteverde Vecchio, Trastevere, piazza Fiume
        self.G, self.R, self.P = (340, 320), (170, 230), (120, 140)       # Gianicolo, Aurelia Antica, the meadows
        base = paper(self.w, self.h, radius=18, tone=(240, 232, 212))
        d = ImageDraw.Draw(base)
        d.rectangle((0, 0, self.w, 70), fill=INK + (255,))
        x = 34
        for c in "FILOBUS 75":
            d.text((x, 14), c, font=self.f, fill=GOLD + (255,))
            x += self.f.getlength(c) + 5
        self.base = base

    def _label(self, d, xy, text, col=INK, dx=26, dy=-14, anchor="l"):
        x, y = xy
        if anchor == "r":
            x -= dx + self.fs.getlength(text)
        else:
            x += dx
        d.text((x, y + dy), text, font=self.fs, fill=col + (255,))

    @staticmethod
    def _pt(a, b, p):
        return (a[0] + (b[0] - a[0]) * p, a[1] + (b[1] - a[1]) * p)

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.3, 0.4)
        if o <= 0:
            return
        im = self.base.copy()
        d = ImageDraw.Draw(im)
        t_off, t_hill, t_road, t_field = self.tt
        off = t >= t_off
        # planned route, dashed (grey once the bus has gone astray)
        col = (150, 140, 125) if off else (60, 90, 160)
        for a, b in ((self.A, self.T), (self.T, self.B)):
            n = 14
            for i in range(n):
                if i % 2 == 0:
                    d.line((*self._pt(a, b, i / n), *self._pt(a, b, (i + 1) / n)), fill=col + (255,), width=8)
        for n_ in (self.T, self.B):
            d.ellipse((n_[0] - 12, n_[1] - 12, n_[0] + 12, n_[1] + 12), fill=col + (255,))
        self._label(d, self.T, "TRASTEVERE", col, dx=0, dy=22)
        self._label(d, self.B, "PIAZZA FIUME", col, dx=0, dy=24, anchor="r")
        # the real route
        legs = [(self.A, self.G, t_off, t_hill), (self.G, self.R, t_hill, t_road), (self.R, self.P, t_road, t_field)]
        bus = self.A
        for a, b, ta, tb in legs:
            if t <= ta:
                break
            p = ease((t - ta) / max(0.3, tb - ta))
            e = self._pt(a, b, p)
            d.line((*a, *e), fill=RED + (255,), width=12)
            bus = e
        if t >= t_hill - 0.1:
            self._label(d, self.G, "GIANICOLO", RED)
        if t >= t_road - 0.1:
            self._label(d, self.R, "AURELIA ANTICA", RED, dx=56, dy=-34)
        if t >= t_field - 0.2:
            k = ease((t - t_field + 0.2) / 0.5)
            for i, (gx, gy) in enumerate(((70, 190), (130, 110), (190, 170), (240, 120), (60, 125))):
                rr = 16 * k
                d.ellipse((gx - rr, gy - rr, gx + rr, gy + rr), fill=(96, 150, 70, 255))
            self._label(d, self.P, "CAMPAGNA", (60, 120, 50), dx=150, dy=-30)
        d.ellipse((self.A[0] - 16, self.A[1] - 16, self.A[0] + 16, self.A[1] + 16), fill=INK + (255,))
        self._label(d, self.A, "MONTEVERDE VECCHIO", INK, dx=0, dy=26)
        # the trolleybus
        bx, by = bus
        d.rounded_rectangle((bx - 40, by - 26, bx + 40, by + 18), 10, fill=GOLD + (255,), outline=INK + (255,), width=4)
        for wx in (-28, -8, 12):
            d.rectangle((bx + wx, by - 18, bx + wx + 14, by - 4), fill=INK + (255,))
        d.line((bx - 18, by - 26, bx - 30, by - 52), fill=INK + (255,), width=3)
        d.line((bx - 6, by - 26, bx - 18, by - 52), fill=INK + (255,), width=3)
        k = ease_out((t - self.t0) / 0.5)
        sh, _ = shadowed(rotated(im, -1.2), blur=20, alpha=140, dy=12)
        blend(f, to_np(sh), (W - sh.width) / 2, self.cy - sh.height / 2 - (1 - k) * 600, o)


class Umbrella(FX):
    """A beach umbrella that opens on the sand, rises above all the others, a deckchair follows, then a book falls."""

    def __init__(self, t0, t_rise, t_chair, t_drop, t1):
        self.t0, self.tr, self.tc, self.td, self.t1 = t0, t_rise, t_chair, t_drop, t1
        u = Image.new("RGBA", (520, 420), (0, 0, 0, 0))
        d = ImageDraw.Draw(u)
        cx, top = 260, 30
        cols = [(214, 52, 44), (246, 240, 228)]
        n = 8
        for i in range(n):                                   # striped canopy (a fan of triangles)
            a0, a1 = math.pi + i * math.pi / n, math.pi + (i + 1) * math.pi / n
            pts = [(cx, top + 150)] + [(cx + 250 * math.cos(a0 + (a1 - a0) * j / 6), top + 150 + 150 * math.sin(a0 + (a1 - a0) * j / 6))
                                        for j in range(7)]
            d.polygon(pts, fill=cols[i % 2] + (255,))
        for j in range(9):                                   # scalloped edge
            x = cx - 250 + j * 62.5
            d.ellipse((x - 31, top + 132, x + 31, top + 168), fill=cols[j % 2] + (255,))
        d.rectangle((cx - 6, top + 150, cx + 6, 410), fill=(90, 70, 52, 255))
        d.ellipse((cx - 12, top - 6, cx + 12, top + 14), fill=(90, 70, 52, 255))
        self.u = to_np(u)
        c = Image.new("RGBA", (300, 210), (0, 0, 0, 0))
        d = ImageDraw.Draw(c)
        d.line((40, 200, 200, 40), fill=(150, 112, 70, 255), width=12)
        d.line((120, 200, 260, 90), fill=(150, 112, 70, 255), width=12)
        d.line((40, 200, 260, 200), fill=(150, 112, 70, 255), width=10)
        for k in range(5):                                   # striped fabric
            d.polygon([(70 + k * 30, 170 - k * 26), (100 + k * 30, 144 - k * 26), (170 + k * 18, 160 - k * 14), (140 + k * 18, 186 - k * 14)],
                      fill=((40, 90, 170) if k % 2 else (246, 240, 228)) + (255,))
        self.c = to_np(c)
        b = Image.new("RGBA", (110, 80), (0, 0, 0, 0))
        d = ImageDraw.Draw(b)
        d.rectangle((6, 6, 104, 74), fill=(120, 40, 36, 255), outline=(40, 20, 18, 255), width=4)
        d.rectangle((52, 6, 58, 74), fill=(240, 232, 212, 255))
        self.b = to_np(b)

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.3, 0.5)
        if o <= 0:
            return
        k_open = ease_out((t - self.t0) / 0.5)
        rise = ease((t - self.tr) / 1.8)
        y = 1330 - (1330 - 560) * rise + 10 * math.sin(t * 1.7) * rise
        x = 540 + 14 * math.sin(t * 1.1) * rise
        if t >= self.tc - 0.1:                               # the deckchair joins it in the air
            kc = ease((t - self.tc) / 1.4)
            yc = 1900 - (1900 - (y + 300)) * kc
            blend_scaled(f, self.c, x + 40, yc, 0.9, 0.9, o)
        blend_scaled(f, self.u, x, y, max(0.15, k_open), 1.0, o)
        if t >= self.td:                                     # the book falls
            p = min(1.0, (t - self.td) / 1.1)
            by = y + 280 + p * p * 1400
            if by < 2000:
                rot = Image.fromarray(np.uint8(np.dstack([self.b[0], self.b[1][..., 0] * 255])), "RGBA").rotate(p * 300, expand=True)
                blend_scaled(f, to_np(rot), x + 60 + p * 80, by, 1.0, 1.0, o)


class Quieter(FX):
    """A volume meter that goes down, one step for each 'più piano'."""

    def __init__(self, times, t1, cy=560):
        self.times, self.t0, self.t1, self.cy = times, times[0] - 0.4, t1, cy

    def draw(self, f, t):
        o = window(t, self.t0, self.t1, 0.3, 0.4)
        if o <= 0:
            return
        lit = 5 - [2, 3, 4][sum(t >= x for x in self.times) - 1] if any(t >= x for x in self.times) else 5
        im = paper(560, 260, radius=24, tone=(240, 232, 212))
        d = ImageDraw.Draw(im)
        d.polygon([(60, 105), (100, 105), (150, 60), (150, 200), (100, 155), (60, 155)], fill=INK + (255,))
        for i in range(5):
            h = 40 + i * 30
            x = 200 + i * 66
            col = (RED if i == 0 else INK) if i < lit else (200, 190, 172)
            d.rounded_rectangle((x, 200 - h, x + 44, 200), 8, fill=col + (255,))
        sh, _ = shadowed(rotated(im, -2), blur=18, alpha=130, dy=10)
        k = ease_out((t - self.t0) / 0.4)
        blend(f, to_np(sh), (W - sh.width) / 2, self.cy - sh.height / 2 - (1 - k) * 300, o)


def ribbon_layer(length=138, w=46):
    im = Image.new("RGBA", (w, length), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (w, 0), (w, length), (w / 2, length - 30), (0, length)], fill=(176, 36, 30, 255))
    d.line((w - 10, 0, w - 10, length - 12), fill=(140, 24, 20, 255), width=5)
    return to_np(im)


def build_fx(ep, spec):
    """Turn the per-episode list of dicts into FX objects. Times come from the spoken words."""
    ts, te = ep.ts, ep.te
    out = []
    for s in spec:
        k = s["type"]
        a = ts(*s["from"]) + s.get("lead", -0.2) if "from" in s else None
        b = te(*s["to"]) + s.get("hold", 0.3) if "to" in s else None
        if k == "tram":
            out.append(TramLine(a, b))
        elif k == "note":
            out.append(PaperNote(a, b, [(ln[0], ts(*ln[1]), te(*ln[2])) + ((ts(*ln[3]),) if len(ln) > 3 else ())
                                        for ln in s["lines"]],
                                 cy=s.get("cy", 1000), size=s.get("size", 132)))
        elif k == "invite":
            out.append(Invite(a, b, s.get("top", "SEI INVITATO"), s.get("mid", "La festa"), s.get("low", "VILLA ADA · STASERA"),
                              s.get("cy", 600)))
        elif k == "binoculars":
            out.append(Binoculars(a, b))
        elif k == "torch":
            out.append(Torch(a, b, s.get("path", ((300, 1300), (760, 900), (420, 700), (620, 1100)))))
        elif k == "gauge":
            out.append(Gauge(a, b, s.get("cy", 620)))
        elif k == "lock":
            out.append(Lock(a, b, ts(*s["close"]), ts(*s["key"]), cy=s.get("cy", 620)))
        elif k == "locks":
            out.append(Locks(a, b, s.get("n", 46)))
        elif k == "bird":
            out.append(Bird(a, b))
        elif k == "collapse":
            out.append(Collapse(a, b))
        elif k == "curtain":
            out.append(Curtain(a, ts(*s["open"]), b))
        elif k == "steps":
            out.append(Footprints(a, b, s.get("n", 7)))
        elif k == "blast":
            out.append(Blast(a, b))
        elif k == "stamp":
            out.append(Stamp(a, b, s.get("text", "FALSO"), s.get("cx", 540), s.get("cy", 470), s.get("deg", -14),
                             s.get("size", 150)))
        elif k == "countdown":
            out.append(Countdown(a, b, s.get("start", "12:00:00"), s.get("label", "ALLA PARTENZA"), s.get("cy", 560),
                                 s.get("speed", 37.0)))
        elif k == "planks":
            out.append(Planks(a, b, [(ts(*h[0]) + h[1], h[2], h[3]) for h in s["hits"]] if "hits" in s else None))
        elif k == "night":
            out.append(Night(a, b))
        elif k == "rain":
            out.append(Rain(a, b, [ts(*w) for w in s.get("flashes", [])], s.get("density", 1.0)))
        elif k == "sign":
            out.append(Sign(a, b, s.get("top", "OSTERIA"), s.get("sub", ""), s.get("cy", 560)))
        elif k == "rings":
            out.append(Rings(a, b, s.get("cy", 640)))
        elif k == "whisper":
            out.append(Whisper(a, b, [(w, ts(*tw)) for w, tw in s["words"]], s.get("cy", 1000), s.get("size", 104),
                               s.get("hot", ())))
        elif k == "bang":
            out.append(Bang([(ts(*h["at"]) + h.get("lead", 0.0), h["text"], h["x"], h["y"], h.get("deg", 0),
                              h.get("size", 150)) for h in s["hits"]]))
        elif k == "wall":
            out.append(Wall(a, b, s["left"], s["right"], ts(*s["tl"]), ts(*s["tr"]),
                            (ts(*s["waves"][0]), te(*s["waves"][1])) if "waves" in s else None))
        elif k == "print":
            out.append(PrintFrame(a, ts(*s["until"]) - 0.15, s["key"], s["caption"], s.get("cx", 0.5), s.get("cy", 0.5)))
        elif k == "ticket":
            kw = {x: s[x] for x in ("title", "line", "place", "num", "corner", "cx", "cy", "deg") if x in s}
            out.append(Ticket(a, ts(*s["until"]) - 0.25 if "until" in s else b, **kw))
        elif k == "neon":
            out.append(Neon(a, b if b is not None else ep.t_rev - 0.1, s.get("text", "BAR"), cy=s.get("cy", 520),
                            size=s.get("size", 300)))
        elif k == "big":
            fl = ts(*s["flash"]) if "flash" in s else None
            out.append(BigWord(a, b, s["text"], s.get("color", CREAM), s.get("line", GOLD), size=s.get("size", 170), flash=fl))
        elif k == "file":
            rows = [(l, v, ts(*w)) for l, v, w in s["rows"]]
            # keep the card up until the last row is typed and readable (it typed out just as the card left)
            last = max(tt + len(v) / 26 for _, v, tt in rows) + 1.2
            out.append(FileCard(a, max(b, last), s["title"], rows))
        elif k == "fog":
            out.append(Fog(a, te(*s["full"]), ts(*s["clear"]) - 0.35))
        elif k == "lens":
            out.append(Magnifier(a, b, s["path"]))
        elif k == "disc":
            out.append(Disc(a, b, s.get("cx", 560), s.get("cy", 560), s.get("w", 820), s.get("h", 250)))
        elif k == "detour":
            out.append(Detour(a, b, ts(*s["off"]), ts(*s["hill"]), ts(*s["road"]), te(*s["field"]), s.get("cy", 470)))
        elif k == "umbrella":
            out.append(Umbrella(a, ts(*s["rise"]), ts(*s["chair"]), ts(*s["drop"]), b))
        elif k == "quieter":
            out.append(Quieter([ts(*x) for x in s["at"]], b, s.get("cy", 560)))
        elif k == "tiles":
            out.append(Tiles(a, ts(*s["start"]) - 0.1, te(*s["end"]) + 0.15))
    return out
