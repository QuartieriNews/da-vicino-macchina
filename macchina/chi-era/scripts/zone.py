"""Zona di ogni via (Nominatim, con i dettagli dell'indirizzo): python3 zone.py "Via X" "Piazza Y" ...  -> data/zones.json"""
import json, os, sys, time, urllib.request, urllib.parse
UA = __import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip()
P = "/home/claude/davicino/data/zones.json"
out = json.load(open(P)) if os.path.exists(P) else {}
for q in sys.argv[1:]:
    if q in out:
        continue
    u = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode({"q": q + ", Roma", "format": "json", "limit": 3, "addressdetails": 1, "polygon_geojson": 1})
    for k in range(3):
        try:
            r = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=60).read())
            break
        except Exception as e:
            print("  riprovo:", e); time.sleep(5)
    else:
        continue
    time.sleep(1.1)
    r = [x for x in r if x.get("address", {}).get("city") in ("Roma", "Roma Capitale") or "Roma" in x.get("display_name", "")]
    if not r:
        print(f"{q:42s} -> NON TROVATA"); continue
    a = r[0]["address"]
    out[q] = {"lat": float(r[0]["lat"]), "lon": float(r[0]["lon"]), "address": a, "bbox": r[0].get("boundingbox"), "geojson": r[0].get("geojson")}
    keys = [k for k in ("road", "neighbourhood", "quarter", "suburb", "city_district", "borough") if k in a]
    print(f"{q:42s} -> " + " | ".join(f"{k}={a[k]}" for k in keys))
    json.dump(out, open(P, "w"), ensure_ascii=False, indent=1)
json.dump(out, open(P, "w"), ensure_ascii=False, indent=1)
