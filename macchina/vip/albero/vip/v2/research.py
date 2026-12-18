"""Materiale di partenza per un reel v2: fonti (testo completo) e immagini candidate con provino.

  python3 research.py <slug> ["ricerca extra" ...]
Scrive v2/pics/<pool>.json (pool = parte finale dello slug), il provino e prod/sources/<slug>.txt.
"""
import json
import re
import subprocess
import sys
import urllib.parse

sys.path.insert(0, "/home/claude/vip/v2")
sys.path.insert(0, "/home/claude/vip/reels")
import pics  # noqa: E402
from commons import get  # noqa: E402

PROD = "/home/claude/vip/prod"
Q = {q["slug"]: q for q in json.load(open(f"{PROD}/queue.json"))}


def qid_of(e):
    title = None
    for u in e["fonti"]:
        if "it.wikipedia.org" in u:
            p = urllib.parse.urlparse(u)
            qs = urllib.parse.parse_qs(p.query)
            title = qs["title"][0] if "title" in qs else (p.path.split("/wiki/", 1)[1] if "/wiki/" in p.path else None)
            if title:
                title = urllib.parse.unquote(title).replace("_", " ")
                break
    title = title or re.sub(r"\(.*?\)|«.*?»", "", e["nome"]).strip()
    js = json.loads(get("https://it.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "format": "json", "formatversion": 2, "prop": "pageprops", "titles": title, "redirects": 1})))
    return js["query"]["pages"][0].get("pageprops", {}).get("wikibase_item"), title


def main():
    slug = sys.argv[1]
    extra = sys.argv[2:]
    e = Q[slug]
    pool = slug.split("-", 2)[2]
    subprocess.run(["python3", f"{PROD}/facts.py", slug, "--max", "200"], capture_output=True, cwd=PROD)
    qid, title = qid_of(e)
    print(slug, "·", title, "·", qid)
    if qid:
        try:
            pics.wikidata(pool, qid)
        except Exception as ex:  # noqa: BLE001
            print("  wikidata:", ex)
    name = re.sub(r"\(.*?\)|«.*?»", "", e["nome"]).strip()
    pics.search(pool, [f'"{name}"'] + extra, 6)
    pics.sheet(pool)


if __name__ == "__main__":
    main()
