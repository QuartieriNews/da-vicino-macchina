"""Provino di controllo dei reel v2: un fotogramma a metà di ogni scena (+ cartellino del nome e chiusura).

  python3 qa2.py out.jpg <slug> [<slug> ...]      dal materiale (senza video), una riga per reel
"""
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, "/home/claude/vip/v2")
from storia import Storia  # noqa: E402

TW, TH = 216, 384


def strip(slug):
    r = Storia(slug)
    ts = []
    for b in r.beats:
        ts.append(min(b["t0"] + 1.4, (b["t0"] + b["t1"]) / 2 + 0.2))
    ts.append(r.t_name + 1.0)
    ts.append(r.dur - 1.0)
    ts = sorted(set(round(t, 2) for t in ts))
    tiles = []
    for t in ts:
        im = r.frame(t).resize((TW, TH), Image.LANCZOS)
        d = ImageDraw.Draw(im)
        d.rectangle([0, TH - 18, 60, TH], fill=(0, 0, 0))
        d.text((4, TH - 16), f"{t:.1f}s", fill=(255, 255, 255), font=ImageFont.load_default())
        tiles.append(im)
    return tiles, r.dur


if __name__ == "__main__":
    out = sys.argv[1]
    rows = []
    for s in sys.argv[2:]:
        tiles, dur = strip(s)
        rows.append(tiles)
        print(s, f"{dur:.1f}s", len(tiles), "fotogrammi", flush=True)
    cols = max(len(r) for r in rows)
    sheet = Image.new("RGB", (cols * TW, len(rows) * TH), (30, 30, 30))
    for i, r in enumerate(rows):
        for j, im in enumerate(r):
            sheet.paste(im, (j * TW, i * TH))
    sheet.save(out, quality=86)
    print(out)
