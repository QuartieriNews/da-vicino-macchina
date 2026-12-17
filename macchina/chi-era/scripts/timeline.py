#!/usr/bin/env python3
"""Scene di una puntata con i tempi e le parole dette in ciascuna: python3 timeline.py slug [soglia]  (mostra il testo solo delle scene oltre la soglia, default 0)."""
import json, sys
sys.path.insert(0, "/home/claude/davicino/scripts")
import reel
s = sys.argv[1]; th = float(sys.argv[2]) if len(sys.argv) > 2 else 0
r = reel.Reel(f"/home/claude/davicino/material/{s}.json")
W = json.load(open(f"/home/claude/davicino/work/{s}/words.json"))["words"]
seq = r.seq
for i, sc in enumerate(seq):
    t0 = getattr(sc, "t0", 0.0); t1 = r.t_end if sc is r.closing else seq[i + 1].t0
    spec = getattr(sc, "spec", {}) or {}
    name = (spec.get("img") or spec.get("file") or spec.get("big") or "").split("/")[-1][:60]
    flag = " <<<" if (t1 - t0) > 8.05 and type(sc).__name__ not in ("PlaqueScene",) or (type(sc).__name__ == "DateScene" and t1 - t0 > 3.05) else ""
    print(f"{i:2d} {type(sc).__name__:11s} {t0:6.2f}-{t1:6.2f} ({t1-t0:5.2f}) {name}{flag}")
    if t1 - t0 > th or flag:
        print("      " + " ".join(f"{w['text']}[{w['start']:.1f}]" for w in W if t0 - 0.05 <= w["start"] < t1))
