"""Riscarica da Commons (miniature standard, client wm.py) le foto che mancano a uno o più reel.

  python3 fix/manca_foto.py <slug> [...] [--elenco]     --elenco: solo dice che cosa manca
"""
import json, os, sys
sys.path.insert(0, "/home/claude/vip/v2")
import pics  # noqa: E402
import v2  # noqa: E402

for slug in [a for a in sys.argv[1:] if not a.startswith("--")]:
    spec = json.load(open(f"/home/claude/vip/v2/specs/{slug}.json"))
    keys = set()
    for b in spec["beats"]:
        for k in ([b.get("pic")] + [b.get("portrait")] + [it.get("pic") for it in b.get("pics", [])]):
            if k:
                keys.add(str(k))
    for k in sorted(keys):
        p = v2.pic(k)
        if os.path.exists(p["file"]):
            continue
        print(slug, k, p["title"][5:70], "| manca", flush=True)
        if "--elenco" in sys.argv:
            continue
        os.makedirs(os.path.dirname(p["file"]), exist_ok=True)
        open(p["file"], "wb").write(pics.fetch_thumb(p))
        print("   scaricata", os.path.getsize(p["file"]) // 1024, "kB", flush=True)
