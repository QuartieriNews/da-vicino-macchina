"""Ricerca su Commons solo testuale (una richiesta per ricerca, nessuna miniatura): python3 tsearch.py <slug> "q1" "q2" ..."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wm
from commons import OK, D
slug, qs = sys.argv[1], sys.argv[2:]
os.makedirs(D, exist_ok=True)
seen, out = set(), []
for q in qs:
    for r in wm.search(q, n=25, width=330):
        if r["title"] in seen: continue
        seen.add(r["title"])
        if OK.match(r["license"]) and r["w"] >= 900:
            r["q"] = q; out.append(r)
json.dump(out, open(f"{D}/{slug}_t.json", "w"), ensure_ascii=False, indent=1)
print(f"== {slug}: {len(out)}")
for i, r in enumerate(out):
    print(f"{i:2d} {r['w']}x{r['h']} {r['license'][:12]:12s} {r['title'][5:95]} | {r['artist'][:25]}")
