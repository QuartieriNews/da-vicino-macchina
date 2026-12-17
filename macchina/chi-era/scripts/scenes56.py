"""python3 scenes56.py slug ...: scene con inizio e durata (dopo build_materials)"""
import sys, subprocess, json
sys.path.insert(0, "/home/claude/davicino/scripts")
import reel
for s in sys.argv[1:]:
    subprocess.run(["python3", "/home/claude/davicino/scripts/build_materials.py", s], capture_output=True, check=True)
    r = reel.Reel(f"/home/claude/davicino/material/{s}.json")
    rep = reel.check(r)
    print(s, rep["durata"], rep["problemi"])
    t = 0
    for i, x in enumerate(rep["scene"]):
        flag = " <<" if (x["durata"] > 8 or ("Date" in x["scena"] and x["durata"] > 3)) else ""
        print(f"   {i:2d} {x['scena']:12s} {x.get('inizio', t):6.2f} {x['durata']:5.2f}{flag}")
        t += x["durata"]
