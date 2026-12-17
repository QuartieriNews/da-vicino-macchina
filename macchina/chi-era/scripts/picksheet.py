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
