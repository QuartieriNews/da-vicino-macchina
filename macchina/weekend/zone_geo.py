"""Coordinate delle zone di ogni account (dati/account.yaml) con Nominatim (OpenStreetMap), una richiesta al secondo."""
import json, time, yaml, requests
UA = {"User-Agent": (__import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip())}
A = yaml.safe_load(open("../dati/account.yaml"))
try: Z = json.load(open("zone-geo.json"))
except Exception: Z = {}
for acc, a in A.items():
    for z in a["zone"]:
        k = f"{acc}|{z}"
        if k in Z: continue
        q = z.replace("(viale Libia)", "").replace("solo al confine", "").strip()
        r = requests.get("https://nominatim.openstreetmap.org/search", params={"q": f"{q}, Roma", "format": "json", "limit": 1,
                         "viewbox": "12.23,42.05,12.86,41.65", "bounded": 1}, headers=UA, timeout=30)
        time.sleep(1.1)
        j = r.json() if r.ok else []
        Z[k] = {"acc": acc, "zona": z, "lat": float(j[0]["lat"]) if j else None, "lon": float(j[0]["lon"]) if j else None,
                "nome": j[0]["display_name"][:90] if j else None}
        print(k, Z[k]["lat"], Z[k]["lon"], (Z[k]["nome"] or "")[:60], flush=True)
json.dump(Z, open("zone-geo.json", "w"), ensure_ascii=False, indent=1)
