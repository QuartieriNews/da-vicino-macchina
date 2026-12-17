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
