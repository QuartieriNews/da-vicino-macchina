"""Download the wikitext of all pages linked from a Wikisource index page (API, project signature) and grep places.
  python3 -I wsgrab.py "Novelle per un anno" outdir"""
import json, os, sys, urllib.parse
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import wm
API = "https://it.wikisource.org/w/api.php?"
idx, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
links, cont = [], {}
while True:
    d = wm.get(API + urllib.parse.urlencode({"action": "query", "prop": "links", "titles": idx, "pllimit": 500,
                                            "plnamespace": 0, "format": "json", **cont}))
    for p in d["query"]["pages"].values():
        links += [l["title"] for l in p.get("links", [])]
    if "continue" not in d:
        break
    cont = d["continue"]
print(len(links), "pagine", flush=True)
for i in range(0, len(links), 50):
    chunk = links[i:i + 50]
    d = wm.get(API + urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                                            "titles": "|".join(chunk), "format": "json"}))
    for p in d["query"]["pages"].values():
        if "revisions" not in p:
            continue
        txt = p["revisions"][0]["slots"]["main"]["*"]
        fn = p["title"].replace("/", "__")[:150]
        open(f"{out}/{fn}.txt", "w").write(txt)
    print(i + len(chunk), flush=True)
