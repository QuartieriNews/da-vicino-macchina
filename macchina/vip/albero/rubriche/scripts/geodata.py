"""Open-data access shared by the photo-free rubriche (Chi era?, Dall'alto).

Here (Claude workspace) OpenStreetMap data comes from the OSM API map call in small tiles;
in production (GitHub Actions) set OSM_BACKEND=overpass to use Overpass instead.
"""
import json
import math
import os
import time
import xml.etree.ElementTree as ET

import requests

UA = "DaVicinoBot/1.0 (Quartieri News; Riccardo Benvenuti; info@quartierinews.it) reel di quartiere"
S = requests.Session()
S.headers["User-Agent"] = UA
CACHE = "/home/claude/rubriche/material/cache"
os.makedirs(CACHE, exist_ok=True)
_last = {}


def _pace(key, gap):
    t = time.time() - _last.get(key, 0)
    if t < gap:
        time.sleep(gap - t)
    _last[key] = time.time()


def get(url, params=None, key="web", gap=1.1, tries=5, cache=None, binary=False):
    """GET with pacing, retries on 429/5xx and an optional file cache."""
    if cache:
        p = os.path.join(CACHE, cache)
        if os.path.exists(p):
            mode = "rb" if binary else "r"
            with open(p, mode) as f:
                return f.read()
    for i in range(tries):
        _pace(key, gap)
        r = S.get(url, params=params, timeout=90)
        if r.status_code == 200:
            data = r.content if binary else r.text
            if cache:
                with open(os.path.join(CACHE, cache), "wb" if binary else "w") as f:
                    f.write(data)
            return data
        if r.status_code in (429, 500, 502, 503, 504):
            ra = r.headers.get("Retry-After")
            time.sleep(min(float(ra), 60) if ra and ra.isdigit() else 6 * (i + 1))
            continue
        r.raise_for_status()
    raise RuntimeError(f"GET failed {url} {params}")


# ------------------------------------------------------------- nominatim --
def area(query, cache_key):
    """Polygon and bbox of a named area (neighbourhood) from Nominatim."""
    txt = get("https://nominatim.openstreetmap.org/search", key="nominatim", gap=1.2,
              params={"q": query, "format": "jsonv2", "polygon_geojson": 1, "limit": 5, "countrycodes": "it"},
              cache=f"nominatim_{cache_key}.json")
    res = json.loads(txt)
    # prefer polygons (areas) over points
    res = [r for r in res if r.get("geojson", {}).get("type") in ("Polygon", "MultiPolygon")] or res
    return res[0] if res else None


def geocode(query, cache_key):
    txt = get("https://nominatim.openstreetmap.org/search", key="nominatim", gap=1.2,
              params={"q": query, "format": "jsonv2", "limit": 3, "countrycodes": "it"},
              cache=f"geocode_{cache_key}.json")
    res = json.loads(txt)
    return res[0] if res else None


# ------------------------------------------------------------------- osm --
def _tiles(s, w, n, e, step):
    lat = s
    while lat < n:
        lon = w
        while lon < e:
            yield (lat, lon, min(lat + step, n), min(lon + step, e))
            lon += step
        lat += step


def osm_map(bbox, cache_key, step=0.008):
    """All OSM nodes/ways in bbox (s, w, n, e), merged from small OSM API tiles.

    Returns {"nodes": {id: (lat, lon)}, "ways": {id: {"nodes": [...], "tags": {...}}},
             "rels": {id: {"members": [...], "tags": {...}}}}.
    """
    p = os.path.join(CACHE, f"osm_{cache_key}.json")
    if os.path.exists(p):
        d = json.load(open(p))
        d["nodes"] = {int(k): tuple(v) for k, v in d["nodes"].items()}
        d["ways"] = {int(k): v for k, v in d["ways"].items()}
        d["rels"] = {int(k): v for k, v in d["rels"].items()}
        return d
    if os.environ.get("OSM_BACKEND") == "overpass":
        d = _overpass_map(bbox)
    else:
        nodes, ways, rels = {}, {}, {}
        s, w, n, e = bbox

        def fetch_tile(ts, tw, tn, te, depth=0):
            try:
                return [get("https://api.openstreetmap.org/api/0.6/map", key="osmapi", gap=1.5,
                            params={"bbox": f"{tw:.6f},{ts:.6f},{te:.6f},{tn:.6f}"})]
            except requests.HTTPError as err:  # too many nodes: split the tile in four
                if err.response is not None and err.response.status_code == 400 and depth < 3:
                    ms, mw = (ts + tn) / 2, (tw + te) / 2
                    out = []
                    for q in ((ts, tw, ms, mw), (ts, mw, ms, te), (ms, tw, tn, mw), (ms, mw, tn, te)):
                        out += fetch_tile(*q, depth=depth + 1)
                    return out
                raise

        xmls = []
        for (ts, tw, tn, te) in _tiles(s, w, n, e, step):
            xmls += fetch_tile(ts, tw, tn, te)
        for xml in xmls:
            root = ET.fromstring(xml)
            for el in root:
                if el.tag == "node":
                    nodes[int(el.get("id"))] = (float(el.get("lat")), float(el.get("lon")))
                elif el.tag == "way":
                    ways[int(el.get("id"))] = {
                        "nodes": [int(nd.get("ref")) for nd in el.findall("nd")],
                        "tags": {t.get("k"): t.get("v") for t in el.findall("tag")}}
                elif el.tag == "relation":
                    rels[int(el.get("id"))] = {
                        "members": [{"type": m.get("type"), "ref": int(m.get("ref")), "role": m.get("role")}
                                    for m in el.findall("member")],
                        "tags": {t.get("k"): t.get("v") for t in el.findall("tag")}}
        d = {"nodes": nodes, "ways": ways, "rels": rels}
    json.dump({"nodes": {str(k): v for k, v in d["nodes"].items()},
               "ways": {str(k): v for k, v in d["ways"].items()},
               "rels": {str(k): v for k, v in d["rels"].items()}}, open(p, "w"))
    return d


def _overpass_map(bbox):
    """Production path: same structure from Overpass (not reachable from the Claude workspace)."""
    s, w, n, e = bbox
    q = f"[out:json][timeout:120];(way({s},{w},{n},{e});relation({s},{w},{n},{e}););(._;>;);out body;"
    txt = get("https://overpass-api.de/api/interpreter", params={"data": q}, key="overpass", gap=2)
    js = json.loads(txt)
    nodes, ways, rels = {}, {}, {}
    for el in js["elements"]:
        if el["type"] == "node":
            nodes[el["id"]] = (el["lat"], el["lon"])
        elif el["type"] == "way":
            ways[el["id"]] = {"nodes": el["nodes"], "tags": el.get("tags", {})}
        elif el["type"] == "relation":
            rels[el["id"]] = {"members": el["members"], "tags": el.get("tags", {})}
    return {"nodes": nodes, "ways": ways, "rels": rels}


# -------------------------------------------------------------- wikidata --
def sparql(query, cache_key=None):
    txt = get("https://query.wikidata.org/sparql", key="wdqs", gap=1.0,
              params={"query": query, "format": "json"}, cache=cache_key and f"wdqs_{cache_key}.json")
    return json.loads(txt)["results"]["bindings"]


def wd_entities(qids, cache_key=None):
    """Raw entity JSON for a list of QIDs (labels, descriptions, claims, sitelinks)."""
    out = {}
    qids = list(dict.fromkeys(qids))
    for i in range(0, len(qids), 45):
        chunk = qids[i:i + 45]
        ck = cache_key and f"wdent_{cache_key}_{i}.json"
        txt = get("https://www.wikidata.org/w/api.php", key="wdapi", gap=1.0, cache=ck,
                  params={"action": "wbgetentities", "ids": "|".join(chunk), "format": "json",
                          "props": "labels|descriptions|claims|sitelinks", "languages": "it|en"})
        out.update(json.loads(txt).get("entities", {}))
    return out


def wd_labels(qids, cache_key=None):
    """Italian (fallback English) labels via SPARQL — gentler than wbgetentities."""
    out = {}
    qids = sorted(set(qids))
    for i in range(0, len(qids), 150):
        chunk = qids[i:i + 150]
        vals = " ".join("wd:" + q for q in chunk)
        q = f"""SELECT ?item ?l ?lang WHERE {{ VALUES ?item {{ {vals} }}
  ?item rdfs:label ?l . BIND(LANG(?l) AS ?lang) FILTER(?lang IN ("it", "en")) }}"""
        rows = sparql(q, cache_key=cache_key and f"{cache_key}_{i}")
        best = {}
        for r in rows:
            qid = r["item"]["value"].rsplit("/", 1)[-1]
            if r["lang"]["value"] == "it" or qid not in best:
                best[qid] = r["l"]["value"]
        out.update(best)
    return out


def itwiki_summary(title, cache_key):
    txt = get("https://it.wikipedia.org/api/rest_v1/page/summary/" + requests.utils.quote(title.replace(" ", "_")),
              key="itwiki", gap=2.0, cache=f"itwiki_{cache_key}.json")
    return json.loads(txt)


# --------------------------------------------------------------- geometry --
def proj(lat0, lon0):
    """Local equirectangular projection in metres around (lat0, lon0); y grows northwards."""
    kx = 111320.0 * math.cos(math.radians(lat0))
    ky = 110574.0

    def f(lat, lon):
        return ((lon - lon0) * kx, (lat - lat0) * ky)
    return f
