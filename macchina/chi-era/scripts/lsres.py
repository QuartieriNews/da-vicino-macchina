"""Elenco dei risultati di una ricerca su Commons: python3 lsres.py <slug> [da] [a]"""
import json, sys
recs = json.load(open(f"/home/claude/davicino/data/commons/{sys.argv[1]}.json"))
a = int(sys.argv[2]) if len(sys.argv) > 2 else 0
b = int(sys.argv[3]) if len(sys.argv) > 3 else len(recs)
for i, r in enumerate(recs[a:b], a):
    print(f"{i:3d} {r['w']}x{r['h']} {r['license'][:12]:12s} | {r['title'][5:95]} | {r['artist'][:25]} | q={r.get('q','')[:22]}")
