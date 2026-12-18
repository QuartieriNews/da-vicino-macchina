"""Mappe dei VIP per HyperFrames: disegna le immagini con il codice dei VIP (reels/maps.py) e dà le coordinate in pixel.

  python3 mappe.py <scheda.json> <cartella assets>

Per ogni scena «map» (strade di OpenStreetMap, API ufficiale con la firma del progetto, in cache) e «route» (mondo di
Natural Earth) scrive assets/img/mappa-<n>.jpg e aggiorna la scheda con "map_img": {"file", "w", "h", "pin": [x, y],
"stops": [[x, y], …], "paths": [[[x, y], …], …]}. HyperFrames poi fa solo il movimento: inquadratura, puntina, percorso.
Serve l'impianto dei VIP in /home/claude (vip/v2/ripristino.py impianto).
"""
import json
import os
import sys

sys.path.insert(0, "/home/claude/vip/reels")
sys.path.insert(0, "/home/claude/rubriche/scripts")
import maps  # noqa: E402


def rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def main():
    path, assets = sys.argv[1], sys.argv[2]
    s = json.load(open(path))
    os.makedirs(f"{assets}/img", exist_ok=True)
    accent = rgb(s.get("color", "#B04E37"))
    for n, b in enumerate(s["beats"]):
        if b["kind"] == "map":
            sm = maps.StreetMap(b["lat"], b["lon"], b.get("half_km", 0.6), 2400, accent, f"hf_{s['id']}_{n}")
            img = sm.img.convert("RGB")
            if b.get("streets"):
                from PIL import ImageDraw
                d = ImageDraw.Draw(img)
                for pts in sm.street_names(set(b["streets"])):
                    if len(pts) >= 2:
                        d.line(pts, fill=(242, 193, 78), width=16, joint="curve")
            f = f"{assets}/img/mappa-{n}.jpg"
            img.save(f, quality=88)
            b["map_img"] = {"file": f"assets/img/mappa-{n}.jpg", "w": img.width, "h": img.height,
                            "pin": [round(v, 1) for v in sm.xy(b["lat"], b["lon"])]}
        elif b["kind"] == "route":
            st = b["stops"]
            lats, lons = [x["lat"] for x in st], [x["lon"] for x in st]
            pad_lo = max(6.0, (max(lons) - min(lons)) * 0.35)
            pad_la = max(5.0, (max(lats) - min(lats)) * 0.45)
            wm = maps.WorldMap(min(lons) - pad_lo, max(lons) + pad_lo, max(-70, min(lats) - pad_la), min(78, max(lats) + pad_la),
                               b.get("px", 3000), accent, min_aspect=1920 / 1080 * 1.06)
            img = wm.img.convert("RGB")
            f = f"{assets}/img/mappa-{n}.jpg"
            img.save(f, quality=88)
            pts = [[round(v, 1) for v in wm.xy(x["lat"], x["lon"])] for x in st]
            paths = [[[round(v, 1) for v in wm.xy(la, lo)] for la, lo in maps.great_circle((st[i]["lat"], st[i]["lon"]),
                                                                                              (st[i + 1]["lat"], st[i + 1]["lon"]), 60)]
                     for i in range(len(st) - 1)]
            b["map_img"] = {"file": f"assets/img/mappa-{n}.jpg", "w": img.width, "h": img.height, "stops": pts, "paths": paths}
    json.dump(s, open(path, "w"), ensure_ascii=False, indent=1)
    print("mappe:", sum(1 for b in s["beats"] if "map_img" in b))


if __name__ == "__main__":
    main()
