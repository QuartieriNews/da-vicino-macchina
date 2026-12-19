"""Image hunt on Wikimedia Commons, for many needs at once (API only, project signature, 1 request/s).
  python3 -I hunt.py needs.tsv out_dir      (lines: need_id<TAB>search text, or need_id<TAB>cat:Category name)
For each need: up to 14 JPEG candidates with a free licence, a contact sheet <out_dir>/<need>.jpg (numbered thumbnails
with licence, author, size, short description) and <out_dir>/<need>.json (titles and metadata to pick from)."""
import io
import json
import os
import re
import sys
import urllib.parse

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import wm  # noqa: E402

FREE = re.compile(r"^(CC BY(-SA)? [\d.]+( [a-z]+)?|CC0|Public domain|PD.*|Pubblico dominio|Attribution|GFDL.*|FAL)$", re.I)


def clean(s):
    return re.sub("<[^>]+>", "", s or "").strip()


def query(spec, n=int(os.environ.get("HUNT_N", "18"))):
    base = {"prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 330, "format": "json"}
    if spec.startswith("cat:"):
        p = {"action": "query", "generator": "categorymembers", "gcmtitle": "Category:" + spec[4:], "gcmtype": "file",
             "gcmlimit": n, **base}
    else:
        p = {"action": "query", "generator": "search", "gsrnamespace": 6, "gsrlimit": n, "gsrsearch": spec, **base}
    d = wm.get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p))
    out = []
    pages = sorted((d.get("query", {}).get("pages", {}) or {}).values(), key=lambda p: p.get("index", 0))
    for p in pages:
        if "imageinfo" not in p:
            continue
        ii = p["imageinfo"][0]
        m = ii.get("extmetadata", {})
        lic = clean(m.get("LicenseShortName", {}).get("value"))
        if ii.get("mime") != "image/jpeg" or not FREE.match(lic) or "NC" in lic or "ND" in lic:
            continue
        if min(ii["width"], ii["height"]) < 900:
            continue
        out.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": ii.get("thumburl"),
                    "page": ii.get("descriptionurl"), "license": lic, "artist": clean(m.get("Artist", {}).get("value"))[:50],
                    "date": clean(m.get("DateTimeOriginal", {}).get("value"))[:10],
                    "desc": clean(m.get("ImageDescription", {}).get("value"))[:120]})
    used = {v.get("title") for v in json.load(open("/home/claude/scritto-qui/dl/chosen.json")).values()}
    out = [c for c in out if c["title"] not in used]          # never the same photo twice in the rubric
    return out[:int(os.environ.get("HUNT_MAX", "8"))]


def sheet(need, cands, out):
    W, H = 330, 330
    cols = 7
    rows = max(1, (len(cands) + cols - 1) // cols)
    im = Image.new("RGB", (W * cols, (H + 70) * rows), "white")
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 15)
    for i, c in enumerate(cands):
        x, y = (i % cols) * W, (i // cols) * (H + 70)
        try:
            t = Image.open(io.BytesIO(wm.get(c["thumb"], raw=True))).convert("RGB")
            t.thumbnail((W - 6, H - 6))
            im.paste(t, (x + 3, y + 3))
        except Exception as e:  # noqa: BLE001
            d.text((x + 6, y + 40), f"err {e}"[:40], fill="red", font=f)
        d.text((x + 4, y + H + 2), f"{i} {c['w']}x{c['h']} {c['license'][:14]} {c['date']}", fill="black", font=f)
        d.text((x + 4, y + H + 20), c["artist"][:38], fill="black", font=f)
        d.text((x + 4, y + H + 38), c["title"][5:45], fill=(90, 90, 90), font=f)
    im.save(f"{out}/{need}.jpg", quality=78)


if __name__ == "__main__":
    wm.login()
    out = sys.argv[2]
    os.makedirs(out, exist_ok=True)
    for line in open(sys.argv[1]):
        if not line.strip() or line.startswith("#"):
            continue
        need, spec = line.rstrip("\n").split("\t", 1)
        if os.path.exists(f"{out}/{need}.json"):
            continue
        try:
            cands = query(spec)
        except Exception as e:  # noqa: BLE001
            print("ERR", need, e, flush=True)
            continue
        json.dump(cands, open(f"{out}/{need}.json", "w"), ensure_ascii=False, indent=0)
        if cands:
            sheet(need, cands, out)
        print(need, len(cands), flush=True)
