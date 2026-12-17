"""Download chosen Commons files as standard-size thumbnails (1920 px, BIG=1 for 3840 px) and keep their credit metadata.
  python3 getimg.py "File:A.jpg" "File:B.jpg" ...
Regole in claude/wikimedia-accesso.md: firma con contatto, 1 richiesta al secondo, Retry-After, ogni foto una volta sola, niente originali.
"""
import hashlib, json, os, sys
sys.path.insert(0, "/home/claude/davicino/scripts")
from commons import api, clean
from wm import get
D = "/home/claude/davicino/data/img"
os.makedirs(D, exist_ok=True)
DB = "/home/claude/davicino/data/img/credits.json"
db = json.load(open(DB)) if os.path.exists(DB) else {}
titles = []
for t in sys.argv[1:]:
    if t in db and os.path.exists(db[t]["path"]):
        print(f"{db[t]['path']}  | già in archivio | {db[t]['license']} | {db[t]['artist'][:60]}")   # ogni foto si scarica una volta sola
    else:
        titles.append(t)
for i in range(0, len(titles), 30):
    BIG = 3840 if os.environ.get("BIG") else 1920     # BIG=1: miniatura da 3840 px per i quadri larghi da attraversare in verticale
    r = api({"action": "query", "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": BIG, "titles": "|".join(titles[i:i + 30])})
    for p in r["query"]["pages"]:
        if "imageinfo" not in p:
            print("MANCA", p.get("title")); continue
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        # solo miniature di misura standard: gli originali su upload.wikimedia.org danno 429 (Retry-After 600)
        url = ii.get("thumburl") if ii["width"] > BIG else None
        if url is None and BIG > 1920 and ii["width"] > 1920:
            r3 = api({"action": "query", "prop": "imageinfo", "iiprop": "url", "iiurlwidth": 1920, "titles": p["title"]})
            url = r3["query"]["pages"][0]["imageinfo"][0].get("thumburl")
        if url is None:
            std = max([w for w in (500, 960, 1280) if w < ii["width"]] or [330])
            r2 = api({"action": "query", "prop": "imageinfo", "iiprop": "url", "iiurlwidth": std, "titles": p["title"]})
            url = r2["query"]["pages"][0]["imageinfo"][0].get("thumburl")
        k = hashlib.md5(p["title"].encode()).hexdigest()[:10]
        ext = ".png" if url.lower().endswith(".png") else ".jpg"
        path = f"{D}/{k}{ext}"
        if not os.path.exists(path):
            open(path, "wb").write(get(url, raw=True))
        rec = {"title": p["title"], "path": path, "w": ii["width"], "h": ii["height"], "license": clean(m.get("LicenseShortName", {}).get("value")),
               "artist": clean(m.get("Artist", {}).get("value"))[:150], "date": clean(m.get("DateTimeOriginal", {}).get("value"))[:60],
               "desc": clean(m.get("ImageDescription", {}).get("value"))[:260], "page": ii.get("descriptionurl")}
        db[p["title"]] = rec
        json.dump(db, open(DB, "w"), ensure_ascii=False, indent=1)     # salvato a ogni foto: se Wikimedia ferma il lavoro, nulla va perso
        print(f"{path}  | {rec['license']} | {rec['artist'][:60]} | {rec['date'][:30]} | {rec['desc'][:120]}")
json.dump(db, open(DB, "w"), ensure_ascii=False, indent=1)
