"""Unused candidates from all past hunts matching keywords -> contact sheet + json (for picking).
  python3 -I pool.py name kw1 [kw2 ...]   -> work/pool/<name>.jpg/.json"""
import glob, json, os, sys
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import hunt
W = "/home/claude/scritto-qui/work"
used = {v.get("title") for v in json.load(open("/home/claude/scritto-qui/dl/chosen.json")).values()}
name, kws = sys.argv[1], [k.lower() for k in sys.argv[2:]]
seen, out = set(), []
for f in sorted(glob.glob(f"{W}/hunt*/*.json")):
    try:
        L = json.load(open(f))
    except Exception:
        continue
    if not isinstance(L, list):
        continue
    for c in L:
        t = c.get("title", "")
        blob = (t + " " + c.get("desc", "")).lower()
        if t in used or t in seen or not any(k in blob for k in kws):
            continue
        seen.add(t); out.append(c)
out = out[:21]
os.makedirs(f"{W}/pool", exist_ok=True)
json.dump(out, open(f"{W}/pool/{name}.json", "w"), ensure_ascii=False)
if out:
    hunt.sheet(name, out, f"{W}/pool")
print(name, len(out))
