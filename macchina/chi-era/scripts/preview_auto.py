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
