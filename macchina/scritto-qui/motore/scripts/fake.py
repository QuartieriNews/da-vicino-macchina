"""Placeholder word timings, only to check pictures and effects before the real voice exists.
  python3 -I fake.py <ep> [<ep> ...]   -> dl/voce/<voice>.json with plausible times, and the name added to _finte.txt
The real timings (galign.py on the Gemini reading) overwrite these files before any montage."""
import json
import sys

sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import episodes  # noqa: E402

R = "/home/claude/scritto-qui/dl/voce"
for k in sys.argv[1:]:
    e = episodes.EP[k]
    toks = " ".join(c.replace("|", " ") for c in e["chunks"]).split()
    t, out = 0.1, []
    for w in toks:
        d = 0.12 + 0.065 * len(w)
        out.append({"w": w, "s": round(t, 2), "e": round(t + d, 2)})
        t += d + (0.45 if w[-1] in ".:?!" else 0.22 if w[-1] in ",;»" else 0.04)
    json.dump(out, open(f"{R}/{e['voice']}.json", "w"), ensure_ascii=False)
    names = set(open(f"{R}/_finte.txt").read().split()) if __import__("os").path.exists(f"{R}/_finte.txt") else set()
    names.add(e["voice"])
    open(f"{R}/_finte.txt", "w").write("\n".join(sorted(names)) + "\n")
    print(k, e["voice"], "finta", round(t, 1), "s")
