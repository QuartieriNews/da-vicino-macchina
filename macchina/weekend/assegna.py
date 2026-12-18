"""Assegna gli eventi agli account: zona più vicina entro una soglia (km)."""
import json, math
Z = [z for z in json.load(open("zone-geo.json")).values() if z["lat"]]
def km(a, b, c, d):
    p = math.pi / 180
    x = (d - b) * p * math.cos((a + c) / 2 * p); y = (c - a) * p
    return 6371 * math.hypot(x, y)
def account(lat, lon, soglia=1.3):
    best = min(Z, key=lambda z: km(lat, lon, z["lat"], z["lon"]))
    d = km(lat, lon, best["lat"], best["lon"])
    return (best["acc"], best["zona"], round(d, 2)) if d <= soglia else (None, best["zona"], round(d, 2))
