"""Coordinate degli indirizzi RomaToday con Nominatim (1 richiesta al secondo)."""
import json, time, requests
def cerca(q):
    for t in range(3):
        try:
            r = requests.get("https://nominatim.openstreetmap.org/search", params={"q": f"{q}, Roma", "format": "json", "limit": 1,
                             "viewbox": "12.23,42.05,12.86,41.65", "bounded": 1}, headers=UA, timeout=30)
            time.sleep(1.2)
            return r.json() if r.ok else []
        except Exception:
            time.sleep(5)
    return []
UA = {"User-Agent": (__import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip())}
D = json.load(open("rt-dettagli.json"))
for u, e in D.items():
    if "lat" in e: continue
    q = (e.get("indirizzo") or "").strip() or e.get("luogo", "")
    e["lat"] = e["lon"] = None
    if not q: continue
    j = cerca(q)
    if not j and e.get("luogo") and q != e["luogo"]:
        j = cerca(e["luogo"])
    if j: e["lat"], e["lon"] = float(j[0]["lat"]), float(j[0]["lon"])
json.dump(D, open("rt-dettagli.json", "w"), ensure_ascii=False, indent=1)
print(sum(1 for e in D.values() if e.get("lat")), "su", len(D))
