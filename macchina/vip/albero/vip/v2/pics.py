"""Archivio immagini per i reel v2 (una cartella per persona): Commons (PD, CC0, CC BY, CC BY-SA) e file locali
di it.wikipedia di pubblico dominio in Italia (fotografie semplici). Niente NC/ND, niente fair use.

  python3 pics.py search <slug> "query" ["query" ...] [--n 6]
  python3 pics.py cat    <slug> "Category:Nome" [--n 20]
  python3 pics.py wd     <slug> Q1234                    immagine P18 e categoria Commons della voce Wikidata
  python3 pics.py file   <slug> "File:Nome.jpg" [...]    file precisi (Commons o, se manca, it.wikipedia)
  python3 pics.py sheet  <slug> [da_id]                  provino numerato
  python3 pics.py ok     <slug> <id>:<didascalia> [...]  approva, con la didascalia del credito
  python3 pics.py show   <slug>                          elenco con licenze
"""
import json
import os
import re
import sys
import time
import urllib.parse

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, "/home/claude/vip/reels")
from commons import get, strip  # noqa: E402

D = "/home/claude/vip/v2/pics"
os.makedirs(D, exist_ok=True)
LIC = re.compile(r"^(public domain|pd.*|cc0.*|cc[- ]by(-sa)?[- ]?\d(\.\d)?.*|cc[- ]by(-sa)?$|attribution.*|"
                 r"pubblico dominio.*|pd-italia.*)$", re.I)
BAD = re.compile(r"\b(nc|nd|non[- ]commercial|no derivatives|fair use)\b", re.I)


def pool(slug):
    f = f"{D}/{slug}.json"
    return json.load(open(f)) if os.path.exists(f) else []


def save(slug, items):
    json.dump(items, open(f"{D}/{slug}.json", "w"), ensure_ascii=False, indent=1)


def clean_artist(a):
    a = re.sub(r"\s+", " ", strip(a))
    a = re.sub(r"\b(own work|opera propria|travail personnel|eigenes werk)\b", "", a, flags=re.I)
    a = re.sub(r"\(talk\)|\(discussione\)|[Uu]ser:|[Uu]tente:", "", a)
    return a.strip(" ,;-·") or "autore su Commons"


def info(titles, site="commons.wikimedia.org", width=1280):
    p = {"action": "query", "format": "json", "formatversion": 2, "titles": "|".join(titles), "prop": "imageinfo",
         "iiprop": "url|extmetadata|size|mime", "iiurlwidth": width}
    js = json.loads(get(f"https://{site}/w/api.php?" + urllib.parse.urlencode(p)))
    return js.get("query", {}).get("pages", [])


def item_of(pg, site, query):
    ii = (pg.get("imageinfo") or [{}])[0]
    if ii.get("mime") not in ("image/jpeg", "image/png", "image/tiff") or not ii.get("thumburl"):
        return None
    em = ii.get("extmetadata", {})
    lic = strip(em.get("LicenseShortName", {}).get("value", ""))
    if not LIC.match(lic) or BAD.search(lic):
        return None
    return dict(title=pg["title"], license=lic, artist=clean_artist(em.get("Artist", {}).get("value", ""))[:70],
                thumb=ii["thumburl"], orig=ii.get("url"), page=ii.get("descriptionurl"), w=ii.get("width"), h=ii.get("height"),
                desc=strip(em.get("ImageDescription", {}).get("value", ""))[:240],
                date=strip(em.get("DateTimeOriginal", {}).get("value", ""))[:40], site=site, query=query)


def thumb_url(orig, width):
    """Standard-size thumbnail of an upload.wikimedia.org original (originals are rate limited)."""
    orig = orig.split("?")[0].replace("//upload.wikimedia.org/", "//thumb.wikimedia.org/")
    head, name = orig.rsplit("/", 1)
    for site in ("/wikipedia/commons/", "/wikipedia/it/"):
        if site in head:
            head = head.replace(site, site + "thumb/", 1)
            break
    ext = ".png" if name.lower().endswith((".tif", ".tiff")) else ""
    return f"{head}/{name}/{width}px-{name}{ext}"


def fetch_thumb(it):
    """Solo miniature di misura standard (regola Wikimedia del progetto): mai l'originale."""
    if "thumb" in it["thumb"] and "/thumb/" in it["thumb"]:
        cands = [it["thumb"]]
    else:
        orig = it.get("orig") or it["thumb"]
        cands = [thumb_url(orig, wd) for wd in (1920, 1280, 960, 500, 330) if wd < (it.get("w") or 0)]
    for u in cands:
        try:
            return get(u)
        except Exception:  # noqa: BLE001
            pass
    raise RuntimeError("nessuna miniatura standard scaricabile")


def add(slug, found):
    items = pool(slug)
    seen = {i["title"] for i in items}
    n = max([i["id"] for i in items], default=0)
    new = []
    for it in found:
        if not it or it["title"] in seen:
            continue
        seen.add(it["title"])
        ext = ".png" if it["thumb"].lower().endswith(".png") else ".jpg"
        n += 1
        f = f"{D}/{slug}_{n:03d}{ext}"
        try:
            open(f, "wb").write(fetch_thumb(it))
            Image.open(f).convert("RGB")
        except Exception as e:  # noqa: BLE001
            print("  skip", it["title"][:60], str(e)[:60])
            n -= 1
            if os.path.exists(f):
                os.remove(f)
            continue
        it["id"], it["file"] = n, f
        items.append(it)
        new.append(it)
        time.sleep(0.3)
    save(slug, items)
    for it in new:
        print(f"  #{it['id']} {it['w']}x{it['h']} {it['license']} | {it['artist'][:30]} | {it['title'][5:70]}")
    print(len(new), "nuove; totale", len(items))


def search(slug, queries, n):
    found = []
    for q in queries:
        p = {"action": "query", "format": "json", "formatversion": 2, "generator": "search", "gsrsearch": q, "gsrnamespace": 6,
             "gsrlimit": max(n * 3, 10), "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1920}
        js = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)))
        pages = sorted(js.get("query", {}).get("pages", []), key=lambda x: x.get("index", 0))
        got = [x for x in (item_of(pg, "commons.wikimedia.org", q) for pg in pages) if x][:n]
        print(f"{q}: {len(got)}")
        found += got
        time.sleep(0.3)
    add(slug, found)


def category(slug, cat, n):
    p = {"action": "query", "format": "json", "formatversion": 2, "generator": "categorymembers", "gcmtitle": cat, "gcmtype": "file",
         "gcmlimit": min(n * 2, 100), "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1920}
    js = json.loads(get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)))
    got = [x for x in (item_of(pg, "commons.wikimedia.org", cat) for pg in js.get("query", {}).get("pages", [])) if x][:n]
    print(f"{cat}: {len(got)}")
    add(slug, got)


def wikidata(slug, qid):
    js = json.loads(get(f"https://www.wikidata.org/wiki/Special:EntityData/{qid}.json"))
    ent = js["entities"][qid]["claims"]
    imgs = [c["mainsnak"]["datavalue"]["value"] for c in ent.get("P18", []) if "datavalue" in c["mainsnak"]]
    cats = [c["mainsnak"]["datavalue"]["value"] for c in ent.get("P373", []) if "datavalue" in c["mainsnak"]]
    print("P18:", imgs, "· categoria:", cats)
    if imgs:
        files(slug, ["File:" + i for i in imgs])
    for c in cats:
        category(slug, "Category:" + c, 30)


def files(slug, titles):
    got = []
    for pg in info(titles):
        if pg.get("missing") or "imageinfo" not in pg:
            # not on Commons: try the local it.wikipedia file (public domain in Italy)
            for p2 in info([pg["title"]], site="it.wikipedia.org"):
                got.append(item_of(p2, "it.wikipedia.org", "file"))
        else:
            got.append(item_of(pg, "commons.wikimedia.org", "file"))
    for t, g in zip(titles, got):
        if not g:
            print("  non usabile o licenza non libera:", t)
    add(slug, [g for g in got if g])


def sheet(slug, start=1):
    items = [i for i in pool(slug) if i["id"] >= start]
    cols, tw, th = 5, 216, 230
    for page in range(0, len(items), 20):
        sub = items[page:page + 20]
        rows = (len(sub) + cols - 1) // cols
        im = Image.new("RGB", (cols * tw, rows * (th + 22)), (20, 20, 20))
        d = ImageDraw.Draw(im)
        f = ImageFont.load_default()
        for k, it in enumerate(sub):
            x, y = (k % cols) * tw, (k // cols) * (th + 22)
            t = Image.open(it["file"]).convert("RGB")
            t.thumbnail((tw - 6, th - 6))
            im.paste(t, (x + (tw - t.width) // 2, y + (th - t.height) // 2))
            d.rectangle([x + 2, y + th, x + tw - 2, y + th + 20], fill=(0, 0, 0))
            lic = "SA " if "sa" in it["license"].lower() else ""
            d.text((x + 6, y + th + 4), f"#{it['id']} {lic}{it['w']}x{it['h']}", fill=(255, 255, 255), font=f)
        out = f"{D}/{slug}_sheet_{start}_{page // 20 + 1}.jpg"
        im.save(out, quality=84)
        print(out, len(sub))


def ok(slug, pairs):
    items = pool(slug)
    by = {i["id"]: i for i in items}
    for p in pairs:
        i, lab = p.split(":", 1)
        by[int(i)]["ok"] = lab.strip()
    save(slug, items)
    print(sum(1 for i in items if i.get("ok")), "approvate per", slug)


def show(slug):
    for i in pool(slug):
        print(f"#{i['id']} {'OK ' if i.get('ok') else '   '}{i['w']}x{i['h']} {i['license']} | {i['artist'][:28]} | {i['title'][5:70]} | {i['desc'][:90]}")


if __name__ == "__main__":
    a = sys.argv[1:]
    n = 6
    if "--n" in a:
        k = a.index("--n")
        n = int(a[k + 1])
        a = a[:k] + a[k + 2:]
    cmd, slug = a[0], a[1]
    if cmd == "search":
        search(slug, a[2:], n)
    elif cmd == "cat":
        category(slug, a[2], n if "--n" in sys.argv else 20)
    elif cmd == "wd":
        wikidata(slug, a[2])
    elif cmd == "file":
        files(slug, a[2:])
    elif cmd == "sheet":
        sheet(slug, int(a[2]) if len(a) > 2 else 1)
    elif cmd == "ok":
        ok(slug, a[2:])
    elif cmd == "show":
        show(slug)
