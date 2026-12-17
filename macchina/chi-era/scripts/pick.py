"""python3 pick.py <slug> i j k ...  -> scarica i file scelti (getimg) e stampa i titoli esatti"""
import json, subprocess, sys
slug, idx = sys.argv[1], [int(x) for x in sys.argv[2:]]
recs = json.load(open(f"/home/claude/davicino/data/commons/{slug}_t.json"))
titles = [recs[i]["title"] for i in idx]
for t in titles: print(repr(t))
subprocess.run(["python3", "/home/claude/davicino/scripts/getimg.py"] + titles)
