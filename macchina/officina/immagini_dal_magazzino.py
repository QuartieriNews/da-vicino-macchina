"""Prepara data/img e credits.json di Chi era? con le immagini già nel magazzino, senza scaricare niente da Wikimedia.

  python3 immagini_dal_magazzino.py specs/<slug>.json
Cerca ogni «File:…» della scheda in immagini/catalogo-chi-era.csv; stampa MANCA per quelle da prendere con getimg.py.
"""
import csv, glob, hashlib, json, os, re, shutil, sys, urllib.parse
from PIL import Image
M = "/home/claude/da-vicino-materiali/immagini/"
D = "/home/claude/davicino/data/img/"
DB = D + "credits.json"
by = {}
# prima il catalogo di Chi era?, poi gli altri (stessa foto già presa per un'altra rubrica); le foto ritagliate
# («… (ritaglio)») si trovano dalla descrizione, perché la pagina di Commons è quella dell'originale
for cat in [M + "catalogo-chi-era.csv"] + sorted(set(glob.glob(M + "catalogo-*.csv")) - {M + "catalogo-chi-era.csv"}):
    for r in csv.reader(open(cat)):
        if len(r) < 6:
            continue
        m = re.search(r"wiki/(File:.*)", r[3])
        if m:
            by.setdefault(urllib.parse.unquote(m.group(1)).replace("_", " "), r)
        by.setdefault("DESC:" + r[2].strip(), r)
os.makedirs(D, exist_ok=True)
db = json.load(open(DB)) if os.path.exists(DB) else {}
testo = json.dumps(json.load(open(sys.argv[1])), ensure_ascii=False)
for t in sorted(set(re.findall(r'"file": "(File:[^"]+)"', testo))):
    r = by.get(t) or by.get("DESC:" + os.path.splitext(t[5:])[0])
    if not r:
        if t in db and os.path.exists(db[t]["path"]):
            print("ok (registro)", t); continue
        print("MANCA", t); continue
    p = D + hashlib.md5(t.encode()).hexdigest()[:10] + os.path.splitext(r[0])[1]
    if not (os.path.exists(p) and os.path.samefile(M + r[0], p)):
        if os.path.islink(p):
            os.remove(p)
        shutil.copy(M + r[0], p)
    w, h = Image.open(p).size
    db[t] = dict(title=t, path=p, w=w, h=h, license=r[5], artist=r[4], date="", desc="", page=r[3])
    print("ok", t, w, h)
json.dump(db, open(DB, "w"), ensure_ascii=False, indent=1)
