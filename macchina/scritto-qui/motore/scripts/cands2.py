"""Commons candidates without downloading (API only), then download only the chosen ones.
  python3 -I cands2.py find "<query>" [n]          -> list: title | size | licence | author | description
  python3 -I cands2.py cat "<Category name>" [n]   -> files of a category (no subcategories)
  python3 -I cands2.py get <key> "<File:title>"    -> dl/img/<key>.jpg (1600 px) + metadata in dl/chosen.json"""
import json, sys, time, urllib.parse
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import wm
R = "/home/claude/scritto-qui"
mode = sys.argv[1]


def info(titles):
    u = wm.API + "?" + urllib.parse.urlencode({"action": "query", "titles": "|".join(titles), "prop": "imageinfo",
        "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1920, "format": "json"})
    out = []
    for p in (wm.get(u).get("query", {}).get("pages", {}) or {}).values():
        if "imageinfo" not in p:
            continue
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        cl = lambda k: __import__("re").sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip()
        out.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": ii.get("thumburl"), "mime": ii.get("mime"),
                    "page": ii.get("descriptionurl"), "license": cl("LicenseShortName"), "artist": cl("Artist")[:80],
                    "desc": cl("ImageDescription")[:110]})
    return out


wm.login()
if mode in ("find", "cat"):
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 30
    if mode == "find":
        res = wm.search(sys.argv[2], n)
    else:
        u = wm.API + "?" + urllib.parse.urlencode({"action": "query", "list": "categorymembers", "cmtitle": "Category:" + sys.argv[2],
                                                   "cmtype": "file", "cmlimit": n, "format": "json"})
        titles = [x["title"] for x in wm.get(u)["query"]["categorymembers"]]
        res = []
        for i in range(0, len(titles), 25):
            res += info(titles[i:i + 25])
    for x in res:
        if x.get("mime", "image/jpeg") != "image/jpeg":
            continue
        print(x['title'][5:] + ' | ' + str(x['w']) + 'x' + str(x['h']) + ' | ' + x['license'] + ' | ' + x['artist'][:30] + ' | ' + x['desc'][:80])
elif mode == "get":
    key, title = sys.argv[2], sys.argv[3]
    x = info([title])[0]
    time.sleep(3)
    b = wm.get(x["thumb"], raw=True)
    open(f"{R}/dl/img/{key}.jpg", "wb").write(b)
    ch = json.load(open(f"{R}/dl/chosen.json"))
    ch[key] = {"w": x["w"], "h": x["h"], "page": x["page"], "artist": x["artist"], "lic": x["license"], "desc": x["desc"], "title": x["title"]}
    json.dump(ch, open(f"{R}/dl/chosen.json", "w"), ensure_ascii=False, indent=0)
    print("OK", key, x["w"], x["h"], x["license"], x["artist"][:40])
