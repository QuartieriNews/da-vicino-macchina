import sys, urllib.parse
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import wm
PLACES = sys.argv[2:]
auth = sys.argv[1]
for pl in PLACES:
    p = {"action": "query", "list": "search", "srsearch": f'"{pl}" "{auth}"', "srnamespace": 0, "srlimit": 30, "format": "json"}
    d = wm.get("https://it.wikisource.org/w/api.php?" + urllib.parse.urlencode(p))
    hits = [h["title"] for h in d.get("query", {}).get("search", [])]
    print(pl, "|", "; ".join(hits), flush=True)
