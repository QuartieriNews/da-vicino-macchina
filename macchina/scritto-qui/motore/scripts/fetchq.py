"""Download a queue of Commons files politely: 1920 px thumbnails, 6 s apart, and on a long 429 wait the whole indicated time.
  python3 -I fetchq.py queue.tsv     (lines: key<TAB>File:title)"""
import json, sys, time
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import wm
R = "/home/claude/scritto-qui"
q = [l.rstrip("\n").split("\t") for l in open(sys.argv[1]) if l.strip()]
import urllib.parse
wm.login()


def info(title, width=1920):
    u = wm.API + "?" + urllib.parse.urlencode({"action": "query", "titles": title, "prop": "imageinfo",
        "iiprop": "url|extmetadata|size|mime", "iiurlwidth": width, "format": "json"})
    p = list(wm.get(u)["query"]["pages"].values())[0]
    ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
    if "/thumb/" not in (ii.get("thumburl") or "") and width > 960:
        # original narrower than the requested size: the URL would be the original file, which is limited
        # much more; ask for the largest standard thumbnail width below the original instead
        for wd in (1280, 960, 500):
            if wd < ii["width"]:
                return info(title, wd)
    cl = lambda k: __import__("re").sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip()
    return {"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": ii.get("thumburl"), "page": ii.get("descriptionurl"),
            "license": cl("LicenseShortName"), "artist": cl("Artist")[:80], "desc": cl("ImageDescription")[:110]}


for key, title in q:
    import os
    if os.path.exists(f"{R}/dl/img/{key}.jpg"):
        print("già", key, flush=True); continue
    try:
        x = info(title)
    except Exception as ex:
        print("NON TROVATA", key, title, repr(ex)[:120], flush=True); continue
    while True:
        try:
            time.sleep(10)
            b = wm.get(x["thumb"], raw=True)
            break
        except wm.Blocked as e:
            print(time.strftime("%H:%M:%S"), "attesa richiesta da Wikimedia:", e.wait, "s", flush=True)
            time.sleep(e.wait + 120)
    open(f"{R}/dl/img/{key}.jpg", "wb").write(b)
    ch = json.load(open(f"{R}/dl/chosen.json"))
    ch[key] = {"w": x["w"], "h": x["h"], "page": x["page"], "artist": x["artist"], "lic": x["license"], "desc": x["desc"], "title": x["title"]}
    json.dump(ch, open(f"{R}/dl/chosen.json", "w"), ensure_ascii=False, indent=0)
    print(time.strftime("%H:%M:%S"), "OK", key, x["license"], x["artist"][:30], flush=True)
print("FINE", flush=True)
