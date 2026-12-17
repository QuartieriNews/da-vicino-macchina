"""Riuso delle immagini del magazzino comune (QuartieriNews/da-vicino-materiali, cartella immagini):
le copia nell'archivio delle foto (data/img) con i crediti del loro catalogo, invece di riscaricarle da Commons.
  python3 ep2/reuse.py            (elenco in ep2/picks.py, REUSE)"""
import csv, glob, hashlib, json, os, shutil, sys, urllib.parse
from PIL import Image
sys.path.insert(0, "/home/claude/davicino/ep2")
from picks import REUSE
REPO = "/home/claude/da-vicino-materiali/immagini"
D = "/home/claude/davicino/data/img"
DB = f"{D}/credits.json"
rows = {}
for f in glob.glob(f"{REPO}/catalogo-*.csv"):
    for r in csv.DictReader(open(f)):
        rows[r["file"]] = dict(r, catalogo=os.path.basename(f))
db = json.load(open(DB))
for name in REUSE:
    r = rows[name]
    url = r["fonte"]
    title = urllib.parse.unquote(url.rsplit("/wiki/", 1)[1]).replace("_", " ")
    if title in db and os.path.exists(db[title]["path"]):
        print("già in archivio:", title); continue
    path = f"{D}/{hashlib.md5(title.encode()).hexdigest()[:10]}.jpg"
    shutil.copy(f"{REPO}/{name}", path)
    w, h = Image.open(path).size
    db[title] = {"title": title, "path": path, "w": w, "h": h, "license": r["licenza"], "artist": r["autore"], "date": "",
                 "desc": r["soggetto"], "page": url, "magazzino": f"immagini/{name} ({r['catalogo']})"}
    print(f"riuso {name} -> {title} | {r['autore'][:30]} | {r['licenza']} | {w}x{h}")
json.dump(db, open(DB, "w"), ensure_ascii=False, indent=1)
