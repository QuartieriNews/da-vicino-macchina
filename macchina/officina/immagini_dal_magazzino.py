"""Prepara data/img e credits.json di Chi era? con le immagini già nel magazzino, senza scaricare niente da Wikimedia.

  python3 immagini_dal_magazzino.py specs/<slug>.json
Cerca ogni «File:…» della scheda in immagini/catalogo-chi-era.csv; stampa MANCA per quelle da prendere con getimg.py.
"""
import csv, hashlib, json, os, re, shutil, sys, urllib.parse
from PIL import Image
M = "/home/claude/da-vicino-materiali/immagini/"
D = "/home/claude/davicino/data/img/"
DB = D + "credits.json"
by = {}
for r in csv.reader(open(M + "catalogo-chi-era.csv")):
    m = re.search(r"wiki/(File:.*)", r[3]) if len(r) > 5 else None
    if m:
        by[urllib.parse.unquote(m.group(1)).replace("_", " ")] = r
os.makedirs(D, exist_ok=True)
db = json.load(open(DB)) if os.path.exists(DB) else {}
testo = json.dumps(json.load(open(sys.argv[1])), ensure_ascii=False)
for t in sorted(set(re.findall(r'"file": "(File:[^"]+)"', testo))):
    r = by.get(t)
    if not r:
        print("MANCA", t); continue
    p = D + hashlib.md5(t.encode()).hexdigest()[:10] + os.path.splitext(r[0])[1]
    shutil.copy(M + r[0], p)
    w, h = Image.open(p).size
    db[t] = dict(title=t, path=p, w=w, h=h, license=r[5], artist=r[4], date="", desc="", page=r[3])
    print("ok", t, w, h)
json.dump(db, open(DB, "w"), ensure_ascii=False, indent=1)
