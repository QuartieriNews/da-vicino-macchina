"""Shared tools for the neighbourhood reels: text, cards, camera, encoding, audio."""
import json
import os
import subprocess

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = "/home/claude/rubriche"
FPS, OW, OH = 30, 1080, 1920
F = {
    "serif": f"{ROOT}/fonts/InstrumentSerif-Regular.ttf",
    "serif_i": f"{ROOT}/fonts/InstrumentSerif-Italic.ttf",
    "book": f"{ROOT}/fonts/CrimsonText-Regular.ttf",
    "book_i": f"{ROOT}/fonts/CrimsonText-Italic.ttf",
    "book_b": f"{ROOT}/fonts/CrimsonText-SemiBold.ttf",
    "bebas": f"{ROOT}/fonts/BebasNeue-Regular.ttf",
    "deco": f"{ROOT}/fonts/Limelight-Regular.ttf",
    "poiret": f"{ROOT}/fonts/PoiretOne-Regular.ttf",
}
for w in ("Regular", "Medium", "SemiBold", "Bold", "ExtraBold", "Black"):
    F["inter_" + w.lower()] = f"/usr/share/fonts/opentype/inter/Inter-{w}.otf"

CREAM = (251, 246, 236)
INK = (29, 37, 48)
_fcache = {}


def font(name, size):
    k = (name, size)
    if k not in _fcache:
        _fcache[k] = ImageFont.truetype(F.get(name, name), size)
    return _fcache[k]


# ---------------------------------------------------------------- timing --
def clamp01(x):
    return max(0.0, min(1.0, x))


def smooth(x):
    x = clamp01(x)
    return x * x * (3 - 2 * x)


def ease_io(x):
    x = clamp01(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_out(x, p=3):
    x = clamp01(x)
    return 1 - (1 - x) ** p


def ease_out_back(x, k=1.7):
    x = clamp01(x)
    return 1 + (k + 1) * (x - 1) ** 3 + k * (x - 1) ** 2


def window(t, t0, t1, fin=0.3, fout=0.25):
    if t < t0 or t > t1:
        return 0.0
    a = smooth((t - t0) / fin) if fin else 1.0
    b = smooth((t1 - t) / fout) if fout else 1.0
    return min(a, b)


def beats_of(path, analysis):
    a = json.load(open(analysis))
    for k, v in a.items():
        if os.path.basename(k) == os.path.basename(path):
            b = list(v["beats"])
            step = float(np.median(np.diff(b)))
            while len(b) < 200:
                b.append(b[-1] + step)
            return np.array(b)
    raise KeyError(path)


# ------------------------------------------------------------------ text --
def wrap(draw, text, fnt, maxw):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split(" "):
            t = (cur + " " + w).strip()
            if draw.textlength(t, font=fnt) <= maxw or not cur:
                cur = t
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def tracked(draw, xy, text, fnt, fill, tracking=0):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking
    return x


def tracked_width(text, fnt, tracking):
    d = ImageDraw.Draw(Image.new("L", (4, 4)))
    return sum(d.textlength(c, font=fnt) + tracking for c in text) - tracking


def shadowed(layer, blur=10, alpha=110, offset=(0, 3), color=(8, 20, 40)):
    a = layer.getchannel("A")
    sh = Image.new("RGBA", layer.size, color + (0,))
    sh.putalpha(a.point(lambda v: v * alpha // 255).filter(ImageFilter.GaussianBlur(blur)))
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.alpha_composite(sh, offset)
    out.alpha_composite(layer)
    return out


def card(w, h, fill=CREAM, alpha=244, radius=34, shadow=True, pad=40):
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("L", im.size, 0)
        ImageDraw.Draw(sh).rounded_rectangle([pad, pad + 10, pad + w, pad + h + 10], radius, fill=75)
        sh = sh.filter(ImageFilter.GaussianBlur(18))
        im = Image.new("RGBA", im.size, (10, 20, 40, 0))
        im.putalpha(sh)
    ImageDraw.Draw(im).rounded_rectangle([pad, pad, pad + w, pad + h], radius, fill=fill + (alpha,))
    return im, pad


def pill(text, fnt, fg=CREAM, bg=INK, bg_alpha=225, tracking=3, padx=24, h=None):
    tw = tracked_width(text, fnt, tracking)
    bb = fnt.getbbox("Hg")
    h = h or (bb[3] - bb[1]) + 26
    im = Image.new("RGBA", (int(tw) + 2 * padx, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, h - 1], h // 2, fill=bg + (bg_alpha,))
    tracked(d, (padx, (h - (bb[3] - bb[1])) // 2 - bb[1]), text, fnt, fg + (255,), tracking)
    return im


def paste_layer(frame, layer, pos, opacity=1.0, dx=0, dy=0, scale=1.0):
    if opacity <= 0.003:
        return
    if scale != 1.0:
        w, h = layer.size
        nw, nh = max(1, int(w * scale)), max(1, int(h * scale))
        layer = layer.resize((nw, nh), Image.BICUBIC)
        pos = (pos[0] + (w - nw) / 2, pos[1] + (h - nh) / 2)
    a = layer.getchannel("A")
    if opacity < 0.997:
        a = a.point(lambda v, o=opacity: int(v * o + 0.5))
    frame.paste(layer.convert("RGB"), (int(round(pos[0] + dx)), int(round(pos[1] + dy))), a)


def label(text, accent, sub=None):
    """Series label, top left: accent mark + tracked name (+ episode)."""
    im = Image.new("RGBA", (900, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 14
    if isinstance(accent, list):
        for i, c in enumerate(accent):
            d.ellipse([x + i * 19 - 7, 25, x + i * 19 + 7, 39], fill=c)
        x += (len(accent) - 1) * 19 + 26
    else:
        d.rounded_rectangle([x - 6, 22, x + 16, 42], 5, fill=accent)
        x += 30
    x = tracked(d, (x, 15), text, font("inter_bold", 28), CREAM + (255,), 5)
    if sub:
        tracked(d, (x + 14, 15), "·  " + sub, font("inter_semibold", 28), CREAM + (195,), 3)
    return shadowed(im, blur=6, alpha=160, offset=(0, 2)), (58, 240)


# ----------------------------------------------------------------- image --
def load(path):
    return ImageOps.exif_transpose(Image.open(path)).convert("RGB")


def cover(img, w, h, fx=0.5, fy=0.5):
    """Crop img to the aspect w:h around (fx, fy) and resize to w x h."""
    W, H = img.size
    if W / H > w / h:
        cw, ch = H * w / h, H
    else:
        cw, ch = W, W * h / w
    x0 = (W - cw) * fx
    y0 = (H - ch) * fy
    return img.resize((w, h), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))


def view(img, cx, cy, zoom, w=OW, h=OH, resample=Image.BICUBIC):
    """Camera on a big image: centre (fractions) and zoom (1 = full cover)."""
    W, H = img.size
    if W / H > w / h:
        bw, bh = H * w / h, H
    else:
        bw, bh = W, W * h / w
    cw, ch = bw / zoom, bh / zoom
    x0 = min(max(cx * W - cw / 2, 0), W - cw)
    y0 = min(max(cy * H - ch / 2, 0), H - ch)
    return img.resize((w, h), resample, box=(x0, y0, x0 + cw, y0 + ch))


def grade(img, sat=1.0, contrast=1.0, bright=1.0, warm=0.0):
    a = np.asarray(img).astype(np.float32) / 255
    m = a.mean(axis=2, keepdims=True)
    a = m + (a - m) * sat
    a = (a - 0.5) * contrast + 0.5
    a = a * bright
    a[..., 0] += warm * 0.04
    a[..., 2] -= warm * 0.04
    return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))


def vignette(w=OW, h=OH, strength=0.45):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2)) / 1.414
    v = 1 - strength * np.clip(r, 0, 1) ** 2.2
    return Image.fromarray((v * 255).astype(np.uint8))


def darken_band(frame, y0, y1, strength=0.55, feather=160, top=True):
    """Soft dark gradient to make text readable on photos."""
    m = np.zeros((OH,), np.float32)
    ys = np.arange(OH)
    m = np.clip(1 - np.maximum(y0 - ys, ys - y1) / feather, 0, 1)
    m = (m * strength * 255).astype(np.uint8)
    mask = Image.fromarray(np.repeat(m[:, None], OW, axis=1))
    black = Image.new("RGB", (OW, OH), (6, 10, 18))
    return Image.composite(black, frame, mask)


# ---------------------------------------------------------------- encode --
class Writer:
    def __init__(self, path):
        self.path = path
        self.tmp = path[:-4] + ".part.mp4"
        self.p = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}",
             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
             *(os.environ.get("RK_X264_ARGS", "-crf 18").split()), "-pix_fmt", "yuv420p",
             "-r", str(FPS), "-movflags", "+faststart", self.tmp], stdin=subprocess.PIPE)
        self.n = 0

    def write(self, img):
        if img.mode != "RGB":
            img = img.convert("RGB")
        self.p.stdin.write(img.tobytes())
        self.n += 1

    def close(self):
        self.p.stdin.close()
        ok = self.p.wait() == 0
        if ok:
            os.replace(self.tmp, self.path)
        return ok


def mix_audio(out, dur, music, music_start=0.0, voice=None, voice_at=0.0, bed_db=-21.0, fade_in=0.0, fade_out=1.2,
              lufs=-14.0):
    """Music (+ optional voice with the music ducked under it) cut to dur, faded, normalised."""
    tmp = out[:-4] + ".part.m4a"
    if voice:
        fc = (f"[0:a]atrim=start={music_start}:duration={dur},asetpts=PTS-STARTPTS,volume={bed_db}dB[m];"
              f"[1:a]adelay={int(voice_at * 1000)}|{int(voice_at * 1000)},apad[v];"
              f"[m][v]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,"
              f"afade=t=in:st=0:d={max(fade_in, 0.02)},afade=t=out:st={dur - fade_out}:d={fade_out},"
              f"acompressor=threshold=-24dB:ratio=2.5:attack=8:release=250:makeup=3,"
              f"loudnorm=I={lufs}:TP=-2:LRA=11,alimiter=limit=0.82:level=false,aresample=48000[a]")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", music, "-i", voice, "-filter_complex", fc, "-map", "[a]",
               "-t", f"{dur:.3f}", "-c:a", "aac", "-b:a", "192k", tmp]
    else:
        fc = (f"atrim=start={music_start}:duration={dur},asetpts=PTS-STARTPTS,"
              f"afade=t=in:st=0:d={max(fade_in, 0.02)},afade=t=out:st={dur - fade_out}:d={fade_out},"
              f"acompressor=threshold=-30dB:ratio=4:attack=5:release=300:makeup=8,"
              f"loudnorm=I={lufs}:TP=-2:LRA=7,alimiter=limit=0.82:level=false,aresample=48000")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", music, "-af", fc, "-t", f"{dur:.3f}", "-c:a", "aac",
               "-b:a", "192k", tmp]
    r = subprocess.run(cmd)
    if r.returncode == 0:
        os.replace(tmp, out)
    return r.returncode == 0


def mux(video, audio, out):
    tmp = out[:-4] + ".part.mp4"
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", tmp])
    if r.returncode == 0:
        os.replace(tmp, out)
    return r.returncode == 0


def run_frames(name, n_frames, frame_fn, out_dir=f"{ROOT}/work"):
    w = Writer(f"{out_dir}/{name}_video.mp4")
    for i in range(n_frames):
        w.write(frame_fn(i / FPS))
    return w.close()
