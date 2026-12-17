"""Sostituisce in episodes34_specs.py la scheda di una puntata con il testo di v34/new/<slug>.py (dal commento ---- al successivo)."""
import re, sys
P = "/home/claude/davicino/v34/episodes34_specs.py"
t = open(P).read()
for slug in sys.argv[1:]:
    new = open(f"/home/claude/davicino/v34/new/{slug}.py").read().strip("\n") + "\n"
    blocks = re.split(r"(?m)^(?=# -{20,})", t)
    hit = [i for i, b in enumerate(blocks) if re.search(rf'(?m)^s = "{slug}"$', b)]
    assert len(hit) == 1, (slug, hit)
    blocks[hit[0]] = new + "\n"
    t = "".join(blocks)
    print("sostituita", slug)
open(P, "w").write(t)
