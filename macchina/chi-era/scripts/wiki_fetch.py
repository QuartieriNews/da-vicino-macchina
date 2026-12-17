"""Fetch full plain-text Wikipedia (it) articles with revision ids, for fact checking and citations."""
import json, os, re, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wm   # firma con contatto, 1 richiesta al secondo, Retry-After (claude/wikimedia-accesso.md)
D = "/home/claude/davicino/data/wiki"


def api(params):
    return wm.api(params, host="it.wikipedia.org")


def fetch(slug, title):
    r = api({"action": "query", "titles": title, "redirects": 1, "prop": "extracts|pageprops|revisions", "explaintext": 1, "rvprop": "ids", "ppprop": "wikibase_item"})
    p = r["query"]["pages"][0]
    if p.get("missing"):
        s = api({"action": "query", "list": "search", "srsearch": title, "srlimit": 3})
        print(f"  {slug}: '{title}' mancante; risultati: {[x['title'] for x in s['query']['search']]}"); return
    text = p.get("extract", "")
    rec = {"slug": slug, "title": p["title"], "pageid": p["pageid"], "revid": p["revisions"][0]["revid"], "wikidata": p.get("pageprops", {}).get("wikibase_item"),
           "url": "https://it.wikipedia.org/w/index.php?title=" + urllib.parse.quote(p["title"].replace(" ", "_")) + f"&oldid={p['revisions'][0]['revid']}", "text": text}
    json.dump(rec, open(f"{D}/{slug}.json", "w"), ensure_ascii=False, indent=1)
    print(f"  {slug:22s} {p['title'][:40]:40s} {len(text.split()):6d} parole  {rec['wikidata']}")


for arg in sys.argv[1:]:
    slug, title = arg.split("=", 1)
    fetch(slug, title)
