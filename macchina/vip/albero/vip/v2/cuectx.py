import json, sys
sys.path.insert(0, "/home/claude/vip/v2")
from v2 import clean
for slug in sys.argv[1:]:
    s = json.load(open(f"/home/claude/vip/v2/specs/{slug}.json"))
    toks = s["voice"].split()
    ct = [clean(w) for w in toks]
    def pos(c):
        w, n = (c if isinstance(c, list) else [c, 1])
        idx = [i for i, t in enumerate(ct) if t == clean(w)]
        return idx[n - 1] if len(idx) >= n else None
    print("==", slug)
    cues = [("namecard", s.get("namecard", {}).get("cue"))] + [(b["kind"], b.get("cue")) for b in s["beats"]]
    for k, c in cues:
        if c is None: continue
        p = pos(c)
        print(f"  {k:9s} {str(c):22s} -> {' '.join(toks[max(0,p-3):p+4]) if p is not None else '??'}")
