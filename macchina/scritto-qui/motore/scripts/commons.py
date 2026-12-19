import json, re, sys, time, urllib.parse, urllib.request

UA = "QN-davicino/0.1 (hyperlocal news video; contact riccardobenvenuti) python-urllib"
ROOT = "/home/claude/scritto-qui/"


def api(p):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(p)
    for k in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=30) as r:
                return json.load(r)
        except Exception:
            time.sleep(4 + 4 * k)
    return {}


def strip(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()


out = {}
for q in sys.argv[1:]:
    d = api({"action": "query", "generator": "search", "gsrsearch": q + " filetype:bitmap", "gsrnamespace": 6,
             "gsrlimit": 40, "prop": "imageinfo", "iiprop": "url|size|extmetadata",
             "iiextmetadatafilter": "Artist|LicenseShortName|ImageDescription|DateTimeOriginal", "format": "json"})
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = p["imageinfo"][0]
        em = ii.get("extmetadata", {})
        if ii["width"] < 1400:
            continue
        out[p["title"]] = {"w": ii["width"], "h": ii["height"], "url": ii["url"], "page": ii["descriptionurl"],
                           "artist": strip(em.get("Artist", {}).get("value"))[:60],
                           "lic": em.get("LicenseShortName", {}).get("value"),
                           "desc": strip(em.get("ImageDescription", {}).get("value"))[:110],
                           "date": strip(em.get("DateTimeOriginal", {}).get("value"))[:12], "q": q}
    time.sleep(1.5)
json.dump(out, open(ROOT + "dl/commons.json", "w"), ensure_ascii=False, indent=1)
for i, (t, v) in enumerate(out.items()):
    print(i, t[5:70], "|", v["w"], "x", v["h"], "|", v["lic"], "|", v["artist"][:25], "|", v["desc"][:70])
