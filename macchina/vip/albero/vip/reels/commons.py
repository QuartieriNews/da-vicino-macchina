"""Foto di luoghi da Wikimedia Commons, solo con licenze libere per uso commerciale (PD, CC0, CC BY, CC BY-SA).

Uso: python3 commons.py "query" [n]        stampa i risultati e scarica le anteprime in work/img/
"""
import hashlib
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

sys.path.insert(0, "/home/claude/vip")
import wm  # noqa: E402  client Wikimedia del progetto (firma, 1 richiesta/s, Retry-After)

UA = wm.UA
IMG = "/home/claude/vip/reels/work/img"
os.makedirs(IMG, exist_ok=True)
OK = re.compile(r"^(public domain|pd|cc0|cc[- ]by(-sa)?[- ]?\d(\.\d)?.*|cc[- ]by(-sa)?$|attribution.*)", re.I)


def get(url):
    return wm.request(url, raw=True)


def strip(html):
    return re.sub(r"<[^>]+>", "", html or "").strip()


def search(q, n=12, width=1280):
    p = {"action": "query", "format": "json", "generator": "search", "gsrsearch": q, "gsrnamespace": 6, "gsrlimit": n,
         "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": width}
    js = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)))
    out = []
    for pg in sorted(js.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 0)):
        ii = (pg.get("imageinfo") or [{}])[0]
        if ii.get("mime") not in ("image/jpeg", "image/png"):
            continue
        em = ii.get("extmetadata", {})
        lic = strip(em.get("LicenseShortName", {}).get("value", ""))
        if not OK.match(lic):
            continue
        out.append(dict(title=pg["title"], license=lic, artist=strip(em.get("Artist", {}).get("value", ""))[:80],
                        thumb=ii.get("thumburl"), page=ii.get("descriptionurl"), w=ii.get("width"), h=ii.get("height"),
                        desc=strip(em.get("ImageDescription", {}).get("value", ""))[:160]))
    return out


def fetch(item):
    ext = ".png" if item["thumb"].lower().endswith(".png") else ".jpg"
    f = f"{IMG}/{hashlib.sha1(item['title'].encode()).hexdigest()[:12]}{ext}"
    if not os.path.exists(f):
        open(f, "wb").write(get(item["thumb"]))
        time.sleep(0.5)
    return f


if __name__ == "__main__":
    q = sys.argv[1]
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    for it in search(q, n):
        f = fetch(it)
        print(f"{f} | {it['w']}x{it['h']} | {it['license']} | {it['artist']} | {it['title']} | {it['desc'][:90]}")
