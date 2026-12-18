"""Mappe disegnate per i reel «I VIP del quartiere»: strade del quartiere (OpenStreetMap) e mondo (Natural Earth)."""
import json
import math
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, "/home/claude/rubriche/scripts")
import davicino_style as ds  # noqa: E402
import geodata  # noqa: E402

GEO = "/home/claude/vip/geo"

ROAD_W = {"motorway": 13, "trunk": 13, "primary": 11, "secondary": 9, "tertiary": 8, "unclassified": 6, "residential": 6,
          "living_street": 5, "pedestrian": 5, "service": 3, "footway": 2, "path": 2, "cycleway": 2, "steps": 2}


class StreetMap:
    """Raster of the streets around a point, with a lat/lon -> pixel projection."""

    def __init__(self, lat, lon, half_km, px, color, key):
        self.lat, self.lon, self.px = lat, lon, px
        dlat = half_km / 110.574
        dlon = half_km / (111.320 * math.cos(math.radians(lat)))
        self.bbox = (lat - dlat, lon - dlon, lat + dlat, lon + dlon)
        self.d = geodata.osm_map(self.bbox, key, step=0.006)
        self.kx = px / (2 * dlon)
        self.ky = px / (2 * dlat)
        base = ds.shade(color, -0.10, 0.9)
        self.img = Image.new("RGB", (px, px), base)
        self.color = color
        self.draw()

    def xy(self, lat, lon):
        s, w, n, e = self.bbox
        return ((lon - w) * self.kx, (n - lat) * self.ky)

    def way_pts(self, way):
        nodes = self.d["nodes"]
        return [self.xy(*nodes[n]) for n in way["nodes"] if n in nodes]

    def draw(self):
        d = ImageDraw.Draw(self.img, "RGBA")
        k = self.px / 2400  # line widths are tuned for a 2400 px raster
        park = ds.shade(self.color, -0.02, 0.75) + (255,)
        water = ds.shade((70, 120, 160), -0.05, 0.7) + (255,)
        bld = ds.shade(self.color, -0.16, 0.8) + (150,)
        for w in self.d["ways"].values():
            t = w["tags"]
            pts = self.way_pts(w)
            if len(pts) < 3 or w["nodes"][0] != w["nodes"][-1]:
                continue
            if t.get("leisure") in ("park", "garden", "pitch") or t.get("landuse") in ("grass", "forest", "meadow", "recreation_ground") \
                    or t.get("natural") in ("wood", "scrub"):
                d.polygon(pts, fill=park)
            elif t.get("natural") == "water" or t.get("waterway") == "riverbank" or t.get("landuse") == "basin":
                d.polygon(pts, fill=water)
        for w in self.d["ways"].values():
            if "building" in w["tags"]:
                pts = self.way_pts(w)
                if len(pts) >= 3:
                    d.polygon(pts, fill=bld)
        for w in self.d["ways"].values():
            t = w["tags"]
            if t.get("waterway") == "river":
                pts = self.way_pts(w)
                if len(pts) >= 2:
                    d.line(pts, fill=water, width=int(26 * k), joint="curve")
        cream = (251, 246, 236)
        order = sorted(self.d["ways"].values(), key=lambda w: ROAD_W.get(w["tags"].get("highway"), 0))
        for w in order:
            hw = w["tags"].get("highway")
            if hw not in ROAD_W:
                continue
            pts = self.way_pts(w)
            if len(pts) < 2:
                continue
            width = max(1, int(ROAD_W[hw] * k * 1.6))
            alpha = 235 if ROAD_W[hw] >= 6 else 150
            d.line(pts, fill=cream + (alpha,), width=width, joint="curve")
        for w in self.d["ways"].values():
            if w["tags"].get("railway") in ("rail", "subway", "light_rail", "tram") and w["tags"].get("tunnel") != "yes":
                pts = self.way_pts(w)
                if len(pts) >= 2:
                    d.line(pts, fill=(30, 30, 40, 120), width=max(1, int(4 * k)))

    def street_names(self, names):
        """Pixel polylines of the named streets (for highlighting)."""
        out = []
        for w in self.d["ways"].values():
            if w["tags"].get("name") in names and "highway" in w["tags"]:
                out.append(self.way_pts(w))
        return out


class WorldMap:
    """Mercator raster of a lon/lat window with land from Natural Earth 1:50m."""

    def __init__(self, lon0, lon1, lat0, lat1, width, color, land_rgb=None, outline=True, min_aspect=1.25):
        self.lon0, self.lon1 = lon0, lon1
        # make the raster at least min_aspect times taller than wide (in Mercator units), for portrait framing
        need = (lon1 - lon0) * min_aspect
        y0, y1 = self.merc(lat0), self.merc(lat1)
        while (y1 - y0) < need and (lat0 > -78 or lat1 < 82):
            lat0, lat1 = max(-78, lat0 - 1), min(82, lat1 + 1)
            y0, y1 = self.merc(lat0), self.merc(lat1)
        self.ytop, self.ybot = self.merc(lat1), self.merc(lat0)
        self.k = width / (lon1 - lon0)
        self.w = width
        self.h = int((self.ytop - self.ybot) * self.k)
        flat = Image.new("RGB", (self.w, self.h), ds.shade(color, -0.04, 0.95))
        grain = ds.dotted_ground(self.w, self.h, color, seed=7, rmin=1.6, rmax=3.2, density=0.9, vignette=0)
        self.img = Image.blend(flat, grain, 0.45)
        land = land_rgb or ds.shade(color, 0.28, 0.55)
        mask = Image.new("L", (self.w, self.h), 0)
        dm = ImageDraw.Draw(mask)
        gj = json.load(open(f"{GEO}/land50.geojson"))
        for feat in gj["features"]:
            g = feat["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            for poly in polys:
                for ri, ring in enumerate(poly):
                    pts = [self.xy(lat, lon) for lon, lat in ring]
                    dm.polygon(pts, fill=255 if ri == 0 else 0)
        land_img = Image.new("RGB", (self.w, self.h), land)
        self.img.paste(land_img, (0, 0), mask)
        if outline:
            edge = mask.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 40 else 0)
            edge = edge.filter(ImageFilter.MaxFilter(3))
            ImageDraw.Draw(edge).rectangle([0, 0, self.w - 1, self.h - 1], outline=0, width=6)   # no outline along the raster border
            self.img.paste(Image.new("RGB", (self.w, self.h), ds.shade(color, -0.18, 0.9)), (0, 0), edge)
        # borders of countries, faint
        cj = json.load(open(f"{GEO}/countries50.geojson"))
        d = ImageDraw.Draw(self.img, "RGBA")
        for feat in cj["features"]:
            g = feat["geometry"]
            if not g:
                continue
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            for poly in polys:
                pts = [self.xy(lat, lon) for lon, lat in poly[0]]
                if len(pts) > 2:
                    d.line(pts + [pts[0]], fill=ds.shade(color, -0.05, 0.6) + (110,), width=2)

    @staticmethod
    def merc(lat):
        return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))

    def xy(self, lat, lon):
        return ((lon - self.lon0) * self.k, (self.ytop - self.merc(lat)) * self.k)


def great_circle(a, b, n=80):
    """Points along the great circle from a=(lat, lon) to b."""
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    v1 = (math.cos(la1) * math.cos(lo1), math.cos(la1) * math.sin(lo1), math.sin(la1))
    v2 = (math.cos(la2) * math.cos(lo2), math.cos(la2) * math.sin(lo2), math.sin(la2))
    dot = max(-1, min(1, sum(x * y for x, y in zip(v1, v2))))
    om = math.acos(dot)
    pts = []
    for i in range(n + 1):
        t = i / n
        if om < 1e-9:
            v = v1
        else:
            s1, s2 = math.sin((1 - t) * om) / math.sin(om), math.sin(t * om) / math.sin(om)
            v = tuple(s1 * x + s2 * y for x, y in zip(v1, v2))
        pts.append((math.degrees(math.atan2(v[2], math.hypot(v[0], v[1]))), math.degrees(math.atan2(v[1], v[0]))))
    return pts
