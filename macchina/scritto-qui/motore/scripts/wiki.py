"""Italian Wikipedia plots through the API (project signature, 1 request/s, Retry-After honoured via wm.get).
  python3 -I wiki.py "query" ...   -> ricerca/wiki/<title>.txt (plain text of the page)"""
import json, re, sys, urllib.parse
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import wm
API = "https://it.wikipedia.org/w/api.php?"
for q in sys.argv[1:]:
    if q.startswith("="):
        hits = [q[1:]]
    else:
        r = wm.get(API + urllib.parse.urlencode({"action": "query", "list": "search", "srsearch": q, "srlimit": 3, "format": "json"}))
        hits = [h["title"] for h in r["query"]["search"]]
    if not hits:
        print("##", q, "-> nessun risultato"); continue
    t = hits[0]
    p = wm.get(API + urllib.parse.urlencode({"action": "query", "prop": "extracts", "explaintext": 1, "titles": t,
                                             "format": "json", "redirects": 1}))
    page = list(p["query"]["pages"].values())[0]
    txt = page.get("extract", "")
    fn = "/home/claude/scritto-qui/ricerca/wiki/" + re.sub(r"[^\w]+", "_", t) + ".txt"
    open(fn, "w").write(txt)
    print("##", q, "->", t, "|", len(txt), "caratteri |", fn, "| altri:", hits[1:])
