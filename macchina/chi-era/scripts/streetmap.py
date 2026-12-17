#!/usr/bin/env python3
"""Mappa della via per «Chi era?» (formato 3): la targa sta sopra la via vera, disegnata dal codice con i dati OpenStreetMap.

  python3 streetmap.py <chiave> "<Via X>" <colore> [--lat L --lon L] [--zoom-out 2.4] [--poi "Nome|lat|lon" ...]

Scrive data/maps/<chiave>.png (1350 x 2400; la scena la mostra con uno zoom tra 1,12 e 1,18). La via è in oro e cade a circa
1060 px dall'alto del fotogramma, sotto la targa. Dati: © OpenStreetMap contributors (ODbL), dall'API di OpenStreetMap
(una richiesta per area, divisa in quattro solo se ha troppi nodi), tenuti in data/osm_geo/ per non scaricarli due volte.
"""
import argparse, json, math, os, sys, time, urllib.error, urllib.request, urllib.parse
import xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = "/home/claude/davicino"
UA = __import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip()
W, H = 1350, 2400          # 1,25 volte il fotogramma 1080 x 1920
STREET_Y = 1050 * 1.25     # dove cade il centro della via
GOLD, CREAM = (242, 193, 78), (251, 246, 236)
INTER = "/usr/share/fonts/opentype/inter/Inter-{}.otf"


def osm_get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for k in range(4):
        try:
            data = urllib.request.urlopen(req, timeout=180).read()
            time.sleep(1.0)
            return data
        except urllib.error.HTTPError as e:
            if e.code == 400:
                raise
            print("  OSM, riprovo:", e, flush=True); time.sleep(10 * (k + 1))
        except Exception as e:
            print("  OSM, riprovo:", e, flush=True); time.sleep(10 * (k + 1))
    raise SystemExit("OSM non risponde")


def tiles(s, w, n, e):
    """API OSM /map: se l'area ha troppi nodi la divide in quattro."""
    u = f"https://api.openstreetmap.org/api/0.6/map?bbox={w:.5f},{s:.5f},{e:.5f},{n:.5f}"
    try:
        return [osm_get(u)]
    except urllib.error.HTTPError:
        lm, om = (s + n) / 2, (w + e) / 2
        out = []
        for a, b, c, d in ((s, w, lm, om), (s, om, lm, e), (lm, w, n, om), (lm, om, n, e)):
            out += tiles(a, b, c, d)
        return out


def load_area(key, s, w, n, e):
    """Strade, acque, parchi e binari dell'area, da OpenStreetMap; tenuti in data/osm_geo/<chiave>.json."""
    cache = f"{ROOT}/data/osm_geo/{key}.json"
    if os.path.exists(cache):
        return json.load(open(cache))
    nodes, ways, rels = {}, {}, []
    for x in tiles(s, w, n, e):
        root = ET.fromstring(x)
        for nd in root.iter("node"):
            nodes[nd.get("id")] = (float(nd.get("lat")), float(nd.get("lon")))
        for wy in root.iter("way"):
            t = {k.get("k"): k.get("v") for k in wy.iter("tag")}
            keep = t.get("highway") or t.get("railway") in ("rail", "subway", "light_rail", "tram") or t.get("waterway") in ("river", "canal") \
                or t.get("natural") == "water" or t.get("leisure") in ("park", "garden", "pitch", "nature_reserve") \
                or t.get("landuse") in ("grass", "forest", "meadow", "recreation_ground", "cemetery", "farmland", "village_green")
            ways[wy.get("id")] = (t if keep else None, [nd.get("ref") for nd in wy.iter("nd")])
        for r in root.iter("relation"):
            t = {k.get("k"): k.get("v") for k in r.iter("tag")}
            if t.get("natural") == "water" or t.get("leisure") in ("park", "nature_reserve"):
                rels.append((t, [m.get("ref") for m in r.iter("member") if m.get("type") == "way" and m.get("role") == "outer"]))
    els = []
    for wid, (t, refs) in ways.items():
        if t is None:
            continue
        g = [nodes[r] for r in refs if r in nodes]
        if len(g) >= 2:
            els.append({"tags": t, "g": g})
    for t, refs in rels:
        for r in refs:
            if r in ways:
                g = [nodes[x] for x in ways[r][1] if x in nodes]
                if len(g) >= 2:
                    els.append({"tags": dict(t, _outer="1"), "g": g})
    json.dump(els, open(cache, "w"))
    return els


def street_center(name):
    z = json.load(open(f"{ROOT}/data/zones.json"))[name]
    g = z.get("geojson") or {}
    c = g.get("coordinates") or [[z["lon"], z["lat"]]]
    pts = c if g.get("type") == "LineString" else [p for line in c for p in line] if g.get("type") in ("MultiLineString", "Polygon") else [[z["lon"], z["lat"]]]
    if g.get("type") == "Point":
        pts = [c]
    la = [p[1] for p in pts]; lo = [p[0] for p in pts]
    return (min(la) + max(la)) / 2, (min(lo) + max(lo)) / 2, la, lo


def area(lat0, lon0, mpp, key):
    hw, hh = W * mpp / 2 / 1.1, H * mpp / 2 / 1.1      # la scena mostra la mappa con uno zoom tra 1,12 e 1,18
    dlat, dlon = hh / 111200, hw / (111200 * math.cos(math.radians(lat0)))
    cy = lat0 - (STREET_Y - H / 2) * mpp / 111200
    return load_area(key, cy - dlat, lon0 - dlon, cy + dlat, lon0 + dlon)


def mix(a, b, t):
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


ROADS = {"motorway": (15, 150), "trunk": (14, 150), "primary": (13, 145), "secondary": (11, 128), "tertiary": (10, 118),
         "motorway_link": (8, 110), "trunk_link": (8, 110), "primary_link": (8, 110), "secondary_link": (7, 100), "tertiary_link": (7, 100),
         "residential": (7, 98), "unclassified": (7, 95), "living_street": (6, 90), "pedestrian": (6, 80), "service": (3, 55),
         "track": (2, 40), "footway": (2, 40), "path": (2, 38), "cycleway": (2, 40), "steps": (2, 35)}


def render(key, name, color, lat0, lon0, mpp, target, out, pois=(), label_target=False):
    acc = tuple(int(color[i:i + 2], 16) for i in (1, 3, 5))
    base = mix(acc, (12, 16, 24), 0.70)
    park = mix(mix(acc, (64, 112, 74), 0.6), base, 0.35)
    water = mix((48, 104, 140), base, 0.25)
    k = 111200 * math.cos(math.radians(lat0))
    cx, cy = W / 2, STREET_Y

    def P(lat, lon):
        return (cx + (lon - lon0) * k / mpp, cy - (lat - lat0) * 111200 / mpp)

    els = area(lat0, lon0, mpp, key)
    img = Image.new("RGB", (W, H), base)
    dr = ImageDraw.Draw(img, "RGBA")
    for el in els:
        t = el["tags"]
        pts = [P(a, b) for a, b in el["g"]]
        closed = len(pts) >= 4 and el["g"][0] == el["g"][-1]
        if not closed:
            continue
        if t.get("leisure") or t.get("landuse"):
            dr.polygon(pts, fill=park + (255,))
    for el in els:
        t = el["tags"]
        pts = [P(a, b) for a, b in el["g"]]
        if t.get("natural") == "water" and len(pts) >= 4 and el["g"][0] == el["g"][-1]:
            dr.polygon(pts, fill=water + (255,))
        if t.get("waterway") in ("river", "canal"):
            dr.line(pts, fill=water + (255,), width=max(10, int(42 / mpp)), joint="curve")
    for el in els:
        t = el["tags"]
        if t.get("railway") and t.get("tunnel") != "yes":
            dr.line([P(a, b) for a, b in el["g"]], fill=CREAM + (60,), width=3)
    hw = sorted([el for el in els if el["tags"].get("highway") in ROADS], key=lambda el: ROADS[el["tags"]["highway"]][0])
    scale = min(1.0, 1.25 / mpp) ** 0.6
    for el in hw:      # colori pieni: con la trasparenza gli incroci farebbero puntini
        if el["tags"].get("tunnel") == "yes":
            continue
        wdt, alpha = ROADS[el["tags"]["highway"]]
        dr.line([P(a, b) for a, b in el["g"]], fill=mix(base, CREAM, alpha / 255 * 0.85) + (255,), width=max(2, int(wdt * scale)), joint="curve")
    # nomi di qualche strada grande vicina, nella fascia visibile tra la targa e i sottotitoli
    band = (1150, 1530)          # in coordinate della mappa: è la fascia del fotogramma tra la targa e i sottotitoli (zoom 1,12-1,18)
    xmin, xmax = 140, W - 140    # parte visibile in larghezza
    f2 = ImageFont.truetype(INTER.format("SemiBold"), 34)
    named = {}
    for el in els:
        t = el["tags"]
        if t.get("highway") in ("trunk", "primary", "secondary", "tertiary") and t.get("name") and t.get("name") != name:
            named.setdefault(t["name"], []).extend([P(a, b) for a, b in el["g"]])
    labels, boxes = [], []
    for nm, pts in sorted(named.items(), key=lambda kv: -len(kv[1])):
        inb = [q for q in pts if band[0] < q[1] < band[1] and xmin + 60 < q[0] < xmax - 60]
        if len(inb) < 2:
            continue
        x, y = inb[len(inb) // 2]
        tl = dr.textlength(nm, font=f2)
        bx = (min(max(x - tl / 2, xmin), xmax - tl), y - 52)
        box = (bx[0] - 10, bx[1] - 6, bx[0] + tl + 10, bx[1] + 46)
        if any(not (box[2] < b[0] or box[0] > b[2] or box[3] < b[1] or box[1] > b[3]) for b in boxes):
            continue
        boxes.append(box)
        labels.append((nm, bx))
        if len(labels) == 3:
            break

    if not target:
        target = [el["g"] for el in els if el["tags"].get("name") == name]
    # la via del racconto, in oro con un alone
    glow = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(glow)
    tw = max(12, int(18 * scale))
    for way in target:
        pts = [P(a, b) for a, b in way]
        if len(pts) == 1:
            x, y = pts[0]
            gd.ellipse([x - 40, y - 40, x + 40, y + 40], fill=255)
        else:
            gd.line(pts, fill=255, width=tw * 4, joint="curve")
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    img.paste(Image.new("RGB", (W, H), GOLD), (0, 0), glow.point(lambda v: int(v * 0.45)))
    dr = ImageDraw.Draw(img, "RGBA")
    for way in target:
        pts = [P(a, b) for a, b in way]
        if len(pts) == 1:
            x, y = pts[0]
            dr.ellipse([x - 26, y - 26, x + 26, y + 26], fill=GOLD + (255,), outline=(29, 37, 48, 255), width=5)
        else:
            dr.line(pts, fill=(29, 37, 48, 255), width=tw + 6, joint="curve")
            dr.line(pts, fill=GOLD + (255,), width=tw, joint="curve")
    f = ImageFont.truetype(INTER.format("SemiBold"), 40)
    for text, la, lo in pois:
        x, y = P(la, lo)
        dr.ellipse([x - 11, y - 11, x + 11, y + 11], fill=CREAM + (255,), outline=(29, 37, 48, 255), width=4)
        tl = dr.textlength(text, font=f)
        tx = min(max(x - tl / 2, 40), W - 40 - tl)
        for dx, dy in ((2, 2), (-2, 2), (2, -2), (-2, -2), (0, 3)):
            dr.text((tx + dx, y + 20 + dy), text, font=f, fill=(10, 14, 22, 200))
        dr.text((tx, y + 20), text, font=f, fill=CREAM + (255,))
    for nm, (tx, ty) in labels:
        for dx, dy in ((2, 2), (-2, 2), (2, -2), (-2, -2), (0, 3), (3, 0), (-3, 0)):
            dr.text((tx + dx, ty + dy), nm, font=f2, fill=base + (230,))
        dr.text((tx, ty), nm, font=f2, fill=CREAM + (215,))
    img.save(out, quality=94)
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("key"); ap.add_argument("name"); ap.add_argument("color")
    ap.add_argument("--lat", type=float); ap.add_argument("--lon", type=float)
    ap.add_argument("--mpp", type=float, default=None)
    ap.add_argument("--poi", action="append", default=[])
    ap.add_argument("--center", default=None, help="lat,lon: centro della mappa per le vie lunghe (per esempio la Flaminia a Ponte Milvio)")
    a = ap.parse_args()
    os.makedirs(f"{ROOT}/data/osm_geo", exist_ok=True)
    os.makedirs(f"{ROOT}/data/maps", exist_ok=True)
    if a.lat is None:
        z = json.load(open(f"{ROOT}/data/zones.json"))[a.name]
        a.lat, a.lon = z["lat"], z["lon"]
    lat0, lon0, la, lo = street_center(a.name)
    if a.center:
        lat0, lon0 = map(float, a.center.split(","))
        la, lo = [lat0], [lon0]
    ex = (max(lo) - min(lo)) * 111200 * math.cos(math.radians(lat0))
    ey = (max(la) - min(la)) * 111200
    mpp = a.mpp or min(3.0, max(0.75, ex / 700, ey / 430)) if not a.center else (a.mpp or 1.5)
    pois = [(t, float(x), float(y)) for t, x, y in (s.split("|") for s in a.poi)]
    render(a.key, a.name, a.color, lat0, lon0, round(mpp, 2), [], f"{ROOT}/data/maps/{a.key}.png", pois)
    json.dump({"name": a.name, "lat": lat0, "lon": lon0, "mpp": round(mpp, 2), "extent_m": [round(ex), round(ey)]},
              open(f"{ROOT}/data/maps/{a.key}.json", "w"))
    print(a.key, a.name, f"mpp {mpp:.2f}", f"estensione {ex:.0f} x {ey:.0f} m", flush=True)


if __name__ == "__main__":
    main()
