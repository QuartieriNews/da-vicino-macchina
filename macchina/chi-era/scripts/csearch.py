"""Ricerca su Commons con il client del progetto e foglio di provini per scegliere.
  python3 csearch.py <slug> "ricerca 1" "ricerca 2" ...
Una richiesta per ricerca (titoli, licenza, autore e miniatura insieme), poi le miniature piccole del foglio.
Regole in claude/wikimedia-accesso.md: firma con contatto, una richiesta al secondo, Retry-After.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wm
from commons import sheet, OK, D

if __name__ == "__main__":
    slug, queries = sys.argv[1], sys.argv[2:]
    seen, recs = set(), []
    for q in queries:
        for r in wm.search(q, n=20, width=330):
            if r["title"] in seen:
                continue
            seen.add(r["title"])
            r.update(free=bool(OK.match(r["license"])), mime="image/jpeg", credit="", date="", q=q)
            if r["free"] and r["w"] >= 900:
                recs.append(r)
    json.dump(recs, open(f"{D}/{slug}.json", "w"), ensure_ascii=False, indent=1)
    sheet(recs[:30], f"{D}/{slug}.png")
    print(slug, len(seen), "trovate,", len(recs), "libere e grandi", flush=True)
