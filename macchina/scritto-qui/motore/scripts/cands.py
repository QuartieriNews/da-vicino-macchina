"""Search Commons and download 1600px thumbnails of candidates (project client: signature, login, 1 req/s, Retry-After).
  python3 -I cands.py <folder> <max_per_query> "query" ...   -> dl/cand/<folder>/NN.jpg + cands.json"""
import json, os, sys, time
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import wm
folder, per, qs = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
C = f"/home/claude/scritto-qui/dl/cand/{folder}"
os.makedirs(C, exist_ok=True)
J = f"{C}/cands.json"
allr = json.load(open(J)) if os.path.exists(J) else {}
have = {x["title"] for q in allr for x in allr[q] if x.get("file")}
n = max([int(x["file"][:2]) for q in allr for x in allr[q] if x.get("file")] + [0])
try:
    for q in qs:
        if q not in allr:
            allr[q] = wm.search(q, 30)
        k = 0
        for x in allr[q]:
            if k >= per or x["title"] in have or not x["thumb"] or max(x["w"], x["h"]) < 1400:
                continue
            time.sleep(4.0)  # thumbnails: slower pace, upload.wikimedia.org limits bursts
            b = wm.get(x["thumb"], raw=True)
            n += 1; k += 1
            x["file"] = f"{n:02d}.jpg"
            open(f"{C}/{x['file']}", "wb").write(b)
            have.add(x["title"])
        print(q, len(allr[q]), "scaricate", k, flush=True)
except wm.Blocked as e:
    print("BLOCCO: riprendere tra", e.wait, "s")
json.dump(allr, open(J, "w"), ensure_ascii=False)
for q in qs:
    for x in allr.get(q, []):
        if x.get("file"):
            print(x["file"], "|", x["title"][5:70], "|", x["license"], "|", x["artist"][:28], "|", x["desc"][:60])
