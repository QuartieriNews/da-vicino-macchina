"""Print each caption chunk of an episode with its time in the reel (to plan where images change).
  python3 -I chunks.py <ep> [ep ...]"""
import sys
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import episodes  # noqa: E402
import audit  # noqa: E402,F401
from render import Episode  # noqa: E402

for k in sys.argv[1:]:
    e = dict(episodes.EP[k])
    e["shots"] = [(e["shots"][0][0] if e["shots"] else "g_studi", None, {})]
    ep = Episode(e, light=True)
    print(f"== {k} {e['slug'][12:]}  card {ep.t_card:.1f}  dur {ep.dur}")
    i = 0
    for ch in e["chunks"]:
        n = len(ch.replace("|", " ").split())
        print(f"   {ep.times[i][0]:5.1f}  {ch.replace('|', ' ')}")
        i += n
