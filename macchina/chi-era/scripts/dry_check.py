#!/usr/bin/env python3
"""Solo il controllo dei tempi (niente video): python3 dry_check.py slug ...  -> stampa durata, coda, problemi e le scene lunghe."""
import sys, subprocess
sys.path.insert(0, "/home/claude/davicino/scripts")
import reel
for s in sys.argv[1:]:
    subprocess.run(["python3", "/home/claude/davicino/scripts/build_materials.py", s], capture_output=True, check=True)
    r = reel.Reel(f"/home/claude/davicino/material/{s}.json")
    rep = reel.check(r)
    long = [f"{x['scena']}:{x['durata']}" for x in rep["scene"] if x["durata"] > 6.5]
    print(f"{s:14s} {rep['durata']:5.1f} s  coda {rep['coda']:.2f}  problemi: {rep['problemi'] or 'nessuno'}  lunghe: {long}", flush=True)
