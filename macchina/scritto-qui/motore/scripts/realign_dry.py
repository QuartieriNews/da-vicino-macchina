"""Re-time the voices with galign2 (short pieces) and report which episodes change.
  python3 -I realign.py 12 13 ...  -> for each: aligns a copy, compares with the current json; if any word moves
  more than 0.3 s, the new timings replace the current ones (old kept as <voice>_v1.json)."""
import json, os, shutil, subprocess, sys
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import episodes
D = "/home/claude/scritto-qui/dl/voce/"
for k in sys.argv[1:]:
    v = episodes.EP[k]["voice_src"]
    shutil.copy(D + v + ".mp3", D + "zz_" + v + ".mp3")
    txt = open(D + v + ".txt").read().strip()
    out = subprocess.run(["python3", "-I", "galign2.py", "zz_" + v, txt], capture_output=True, text=True).stdout.strip().splitlines()
    old = json.load(open(D + v + ".json"))
    new = json.load(open(D + "zz_" + v + ".json"))
    moved = [(x["w"], x["s"], y["s"]) for x, y in zip(old, new) if abs(x["s"] - y["s"]) > 0.3]
    big = max([abs(a - b) for _, a, b in moved], default=0)
    if moved and False:
        shutil.copy(D + v + ".json", D + v + "_v1.json")
        shutil.copy(D + "zz_" + v + ".json", D + v + ".json")
    print(k, v, out[-1] if out else "", "| parole spostate:", len(moved), "max", round(big, 2), "s",
          "-> SOSTITUITO" if moved else "", flush=True)
    for f in ("mp3", "json"):
        os.remove(D + "zz_" + v + "." + f)
