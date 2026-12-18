"""Render step of CHI ERA?: reads material/chiera_<slug>.json (with "script") and writes out/chi-era-<slug>.mp4."""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import davicino_style as ds  # noqa: E402
import reelkit as rk  # noqa: E402
from reelkit import CREAM, INK, OW, OH, FPS, font, ease_out, ease_io, smooth, clamp01  # noqa: E402

ROOT = rk.ROOT
MUSIC = f"{ROOT}/dl/music/quiz_3.mp3"
GOLD = (242, 193, 78)
MARBLE = (241, 238, 231)
ENGRAVE = (58, 58, 60)


# ------------------------------------------------------------------ plaque --
def marble_texture(w, h, seed):
    rng = np.random.default_rng(seed)

    def noise(scale):
        small = rng.random((max(2, h // scale), max(2, w // scale))).astype(np.float32)
        return np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC),
                          np.float32) / 255
    n = 0.55 * noise(90) + 0.3 * noise(40) + 0.15 * noise(14)
    veins = np.exp(-((n - 0.5) * 26) ** 2)  # thin bands where the noise crosses 0.5
    veins2 = np.exp(-((noise(60) - 0.5) * 40) ** 2) * 0.5
    grain = rng.normal(0, 2.2, (h, w)).astype(np.float32)
    base = np.array(MARBLE, np.float32)[None, None, :]
    shade = (1 - 0.028 * veins - 0.014 * veins2 - 0.02 * (n - 0.5))[..., None]
    a = base * shade + grain[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def engraved_text(img, xy, text, fnt, tracking=0, anchor_center=True):
    """Text cut into marble: light lip below, dark fill above."""
    d = ImageDraw.Draw(img)
    width = rk.tracked_width(text, fnt, tracking)
    x = xy[0] - width / 2 if anchor_center else xy[0]
    y = xy[1]
    rk.tracked(d, (x, y + 2), text, fnt, (255, 255, 255, 170), tracking)
    rk.tracked(d, (x, y - 1), text, fnt, (20, 20, 22, 90), tracking)
    rk.tracked(d, (x, y), text, fnt, ENGRAVE + (255,), tracking)


def plaque(odonym, name, bottom, seed=3, W=920):
    fs = 108
    fn = font("book_b", fs)
    while rk.tracked_width(name, fn, 5) > W - 150 and fs > 54:
        fs -= 2
        fn = font("book_b", fs)
    fo = font("book_b", int(fs * 0.62))
    fsm = font("book_b", 40)
    bb_n = fn.getbbox("HM")
    cap_n = bb_n[3] - bb_n[1]
    H = 120 + 44 + 24 + int(fs * 0.62 * 0.72) + 26 + cap_n + 36 + 34 + 76
    img = marble_texture(W, H, seed).convert("RGBA")
    d = ImageDraw.Draw(img)
    # incised frame: dark line + light lip
    for inset, col in ((26, (40, 40, 42, 170)), (29, (255, 255, 255, 150))):
        d.rounded_rectangle([inset, inset, W - inset, H - inset], 6, outline=col, width=3)
    y = 66
    engraved_text(img, (W / 2, y), "S · P · Q · R", fsm, tracking=6)
    y += 44 + 34
    engraved_text(img, (W / 2, y), odonym, fo, tracking=8)
    y += int(fs * 0.62 * 0.95) + 22
    engraved_text(img, (W / 2, y - bb_n[1] * 0.0), name, fn, tracking=5)
    y += int(fs * 1.02) + 22
    engraved_text(img, (W / 2, y), bottom, font("book_b", 34), tracking=7)
    # soft edge shading so it reads as a slab
    edge = Image.new("L", (W, H), 0)
    ImageDraw.Draw(edge).rounded_rectangle([0, 0, W - 1, H - 1], 10, fill=255)
    inner = edge.filter(ImageFilter.GaussianBlur(14))
    shade = Image.new("RGBA", (W, H), (60, 55, 50, 0))
    shade.putalpha(Image.eval(inner, lambda v: int((255 - v) * 0.35)))
    img = Image.alpha_composite(img, shade)
    img.putalpha(edge)
    # drop shadow
    pad = 60
    out = Image.new("RGBA", (W + 2 * pad, H + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", out.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([pad + 6, pad + 18, pad + W + 6, pad + H + 18], 12, fill=150)
    sh = sh.filter(ImageFilter.GaussianBlur(20))
    shadow = Image.new("RGBA", out.size, (8, 10, 20, 0))
    shadow.putalpha(sh)
    out.alpha_composite(shadow)
    out.alpha_composite(img, (pad, pad))
    return out, pad


def sheen(layer, pos):
    """Diagonal light band across the plaque; pos 0..1."""
    w, h = layer.size
    band = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w]
    cx = -0.3 * w + pos * 1.6 * w
    dist = (xx - cx) + (yy - h / 2) * 0.45
    band = np.exp(-(dist / 70.0) ** 2) * 0.55
    a = np.asarray(layer.getchannel("A"), np.float32) / 255
    light = Image.fromarray((band * a * 255).astype(np.uint8))
    white = Image.new("RGBA", (w, h), (255, 255, 255, 0))
    white.putalpha(light)
    out = layer.copy()
    out.alpha_composite(white)
    return out


# -------------------------------------------------------------------- card --
def text_block(d, xy, text, fnt, fill, maxw, line_h, align="left"):
    lines = rk.wrap(d, text, fnt, maxw)
    x, y = xy
    for ln in lines:
        if align == "center":
            d.text((x, y), ln, font=fnt, fill=fill, anchor="ms")
        else:
            d.text((x, y), ln, font=fnt, fill=fill, anchor="ls")
        y += line_h
    return y, len(lines)


def build_card(sc, accent):
    """Card with all elements; returns (image, element boxes) so elements can be revealed one at a time."""
    W = 936
    pad = 56
    tmp = Image.new("RGBA", (W, 2000), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    els = []  # (name, y0, y1)
    y = pad + 92
    fd = font("bebas", 104)
    d.text((pad, y), sc["dates"], font=fd, fill=INK + (255,), anchor="ls")
    els.append(("dates", 0, y + 16))
    y += 96
    d.text((pad, y), sc["name"], font=font("serif", 84), fill=INK + (255,), anchor="ls")
    els.append(("name", els[-1][2], y + 22))
    y += 34
    # role pill in the account colour
    pill = rk.pill(sc["role"], font("inter_bold", 32), fg=CREAM, bg=accent, bg_alpha=255, tracking=4, padx=26)
    tmp.alpha_composite(pill, (pad, y))
    y += pill.height + 52
    d.text((pad, y), sc["places"], font=font("inter_medium", 36), fill=(88, 94, 104, 255), anchor="ls")
    els.append(("role", els[-1][2], y + 20))
    y += 46
    d.line([(pad, y), (W - pad, y)], fill=INK + (60,), width=2)
    y += 70
    ff = font("book", 46)
    for i, fact in enumerate(sc["facts"]):
        y0 = y - 50
        d.rectangle([pad, y - 30, pad + 16, y - 14], fill=accent + (255,))
        y, n = text_block(d, (pad + 40, y), fact, ff, INK + (255,), W - 2 * pad - 40, 58)
        els.append((f"fact{i}", y0, y - 40))
        y += 30
    H = y - 30 + pad - 10
    bg, p = rk.card(W, H, fill=CREAM, alpha=250, radius=34)
    bg.alpha_composite(tmp.crop((0, 0, W, H)), (p, p))
    els = [(n, a + p, b + p) for (n, a, b) in els]
    return bg, p, els


_plain = {}


def reveal_mask(card, els, prog, p=40):
    """The card with each element shown by its own progress (0..1), fading in and sliding up a little."""
    w, h = card.size
    if card.size not in _plain:
        _plain[card.size] = rk.card(w - 2 * p, h - 2 * p, fill=CREAM, alpha=250, radius=34)[0]
    out = _plain[card.size].copy()
    x0, x1 = p + 12, w - p - 12
    for name, y0, y1 in els:
        a = prog.get(name, 0.0)
        if a <= 0:
            continue
        strip = card.crop((x0, y0, x1, y1))
        dy = int((1 - ease_out(a)) * 26)
        al = strip.getchannel("A").point(lambda v, a=a: int(v * smooth(a)))
        strip.putalpha(al)
        out.alpha_composite(strip, (x0, y0 + dy))
    return out


# ------------------------------------------------------------------ render --
def render(slug, preview=None):
    m = json.load(open(f"{ROOT}/material/chiera_{slug}.json"))
    sc = m["script"]
    accent = ds.hex2rgb(m["color"])
    beats = rk.beats_of(MUSIC, f"{ROOT}/work/music_analysis.json")

    def snap(t):
        return float(beats[np.argmin(np.abs(beats - t))])

    T_REVEAL = snap(4.6)
    T_DATES = T_REVEAL + 0.75
    T_ROLE = snap(T_DATES + 1.3)
    T_F0 = snap(T_ROLE + 1.6)
    T_F1 = snap(T_F0 + 2.4)
    T_OUT = snap(T_F1 + 5.2)
    DUR = T_OUT + 4.1

    ground = ds.dotted_ground(int(OW * 1.08), int(OH * 1.08), accent, seed=sum(map(ord, slug)))
    pl, ppad = plaque(sc["plaque"]["odonym"], sc["plaque"]["name"], sc["plaque"]["bottom"], seed=7)
    card, cpad, els = build_card(sc, accent)
    lab, labpos = rk.label("CHI ERA?", GOLD, sub=m["account"])
    endc = ds.end_card(m["account"], "Ogni martedì · Chi era?", "Fonti: Wikipedia, Wikidata, OpenStreetMap")

    # hook texts (pre-rendered layers)
    hook = Image.new("RGBA", (OW, 420), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hook)
    yb, n = text_block(hd, (OW / 2, 80), sc["hook_small"], font("inter_semibold", 46), CREAM + (255,), 900, 58,
                       align="center")
    hook_small = rk.shadowed(hook, blur=8, alpha=120)
    big = Image.new("RGBA", (OW, 220), (0, 0, 0, 0))
    ImageDraw.Draw(big).text((OW / 2, 150), sc["hook_big"], font=font("serif_i", 156), fill=CREAM + (255,),
                             anchor="ms")
    big = rk.shadowed(big, blur=10, alpha=130)
    hook_h = yb - 80  # height used by the small hook
    cta = Image.new("RGBA", (OW, 80), (0, 0, 0, 0))
    ImageDraw.Draw(cta).text((OW / 2, 56), sc["cta"], font=font("inter_semibold", 40), fill=CREAM + (255,),
                             anchor="ms")
    cta = rk.shadowed(cta, blur=8, alpha=120)
    closing = Image.new("RGBA", (OW, 260), (0, 0, 0, 0))
    text_block(ImageDraw.Draw(closing), (OW / 2, 90), sc["closing"], font("serif_i", 70), CREAM + (255,), 900, 84,
               align="center")
    closing = rk.shadowed(closing, blur=8, alpha=120)

    plw, plh = pl.size
    small_y = 450
    big_y = small_y + hook_h + 10
    pl_cy0 = big_y + 205 + (plh - 2 * ppad) / 2 + 40
    card_y = 640

    def frame(t):
        z = 1.0 + 0.04 * t / DUR
        f = rk.view(ground, 0.5, 0.5, z * 1.0 / 1.0, resample=Image.BILINEAR).convert("RGBA")
        # ---- hook phase
        k = ease_io((t - T_REVEAL) / 0.75)  # 0 -> 1 during the transition
        out_k = ease_io((t - T_OUT) / 0.6)
        a_hook = 1 - smooth((t - T_REVEAL) / 0.35)
        if a_hook > 0:
            rk.paste_layer(f, hook_small, (0, small_y - 80), opacity=a_hook)
            bs = 0.85 + 0.15 * ease_out(t / 0.35, 3)
            rk.paste_layer(f, big, (0, big_y - 40), opacity=a_hook * smooth(t / 0.18), scale=bs)
        # plaque: pop at start, moves up and shrinks at the reveal, leaves at the outro
        s0 = 1.0 + 0.06 * (1 - ease_out(t / 0.35, 3))
        sc_pl = s0 * (1 - 0.40 * k)
        cy = pl_cy0 + (330 + 130 - pl_cy0) * k
        cy -= out_k * 900
        layer = pl
        if t < 1.1:
            layer = sheen(pl, clamp01((t - 0.1) / 0.9))
        if sc_pl != 1.0:
            layer = layer.resize((int(plw * sc_pl), int(plh * sc_pl)), Image.BICUBIC)
        lw, lh = layer.size
        rk.paste_layer(f, layer, (OW / 2 - lw / 2, cy - lh / 2), opacity=1 - out_k)
        # countdown
        if 0.9 <= t < T_REVEAL:
            u = (t - 0.9) / (T_REVEAL - 0.9)
            num = 3 - int(min(u * 3, 2.999))
            local = (u * 3) % 1
            cdl = Image.new("RGBA", (260, 260), (0, 0, 0, 0))
            cd = ImageDraw.Draw(cdl)
            cd.ellipse([30, 30, 230, 230], outline=CREAM + (80,), width=12)
            cd.arc([30, 30, 230, 230], -90, -90 + 360 * (1 - local), fill=GOLD + (255,), width=12)
            cd.text((130, 128), str(num), font=font("bebas", 130), fill=CREAM + (255,), anchor="mm")
            cdl = rk.shadowed(cdl, blur=8, alpha=110)
            a = smooth((t - 0.9) / 0.3) * (1 - smooth((t - T_REVEAL + 0.2) / 0.2))
            pop = 1 + 0.12 * (1 - ease_out(local / 0.25, 3)) if local < 0.25 else 1
            ycd = pl_cy0 + (plh - 2 * ppad) / 2 + 40
            rk.paste_layer(f, cdl, (OW / 2 - 130, ycd), opacity=a, scale=pop)
            rk.paste_layer(f, cta, (0, ycd + 262), opacity=a)
        # card
        if t >= T_REVEAL + 0.25 and out_k < 1:
            prog = {"dates": clamp01((t - T_DATES) / 0.45), "name": clamp01((t - T_DATES - 0.18) / 0.45),
                    "role": clamp01((t - T_ROLE) / 0.45), "fact0": clamp01((t - T_F0) / 0.5),
                    "fact1": clamp01((t - T_F1) / 0.5)}
            cl = reveal_mask(card, els, prog)
            rise = (1 - ease_out((t - T_REVEAL - 0.25) / 0.6, 3)) * 260
            rk.paste_layer(f, cl, (OW / 2 - cl.width / 2, card_y - cpad + rise - out_k * 120),
                           opacity=smooth((t - T_REVEAL - 0.25) / 0.4) * (1 - out_k))
        # outro
        if t >= T_OUT:
            a = smooth((t - T_OUT - 0.2) / 0.5)
            rk.paste_layer(f, closing, (0, 420 - (1 - a) * 30), opacity=a)
            a2 = smooth((t - T_OUT - 0.7) / 0.5)
            rk.paste_layer(f, endc, (0, 720 + (1 - a2) * 40), opacity=a2)
        rk.paste_layer(f, lab, labpos, opacity=1.0)
        return f.convert("RGB")

    print("times: reveal", round(T_REVEAL, 2), "dates", round(T_DATES, 2), "role", round(T_ROLE, 2),
          "f0", round(T_F0, 2), "f1", round(T_F1, 2), "out", round(T_OUT, 2), "dur", round(DUR, 2))
    if preview:
        for tt in preview:
            frame(tt).save(f"{ROOT}/work/chiera/{slug}_{tt:05.2f}.png")
        return
    name = f"chi-era-{slug}"
    n = int(round(DUR * FPS))
    ok = rk.run_frames(name, n, frame)
    assert ok
    audio = f"{ROOT}/work/{name}_audio.m4a"
    rk.mix_audio(audio, DUR, MUSIC, music_start=0.0, fade_out=1.4)
    rk.mux(f"{ROOT}/work/{name}_video.mp4", audio, f"{ROOT}/out/{name}.mp4")
    print("done", name, round(DUR, 2), "s;", "reveal", round(T_REVEAL, 2), "outro", round(T_OUT, 2))


if __name__ == "__main__":
    slug = sys.argv[1]
    if len(sys.argv) > 2 and sys.argv[2] == "preview":
        render(slug, preview=[float(x) for x in sys.argv[3:]])
    else:
        render(slug)
