"""Officina: porta nel magazzino (da-vicino-materiali) voce, mappa e immagini di una puntata nuova di Chi era?, con le righe di catalogo.

  python3 magazzino_chi_era.py <slug> <Quartiere> "<titolo puntata>"
"""
import csv, json, os, re, shutil, subprocess, sys, unicodedata, datetime
ROOT = "/home/claude/davicino"; MAG = "/home/claude/da-vicino-materiali"
slug, quart, titolo = sys.argv[1:4]
m = json.load(open(f"{ROOT}/material/{slug}.json"))
cred = json.load(open(f"{ROOT}/data/img/credits.json")); per_path = {v["path"]: (k, v) for k, v in cred.items()}
def sl(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:70]
pag = sl(quart)
via = sl(f"{m['street']['kind']} {m['street']['name']}")
def riga(cat, r, campi):
    new = not os.path.exists(cat)
    with open(cat, "a", newline="") as f:
        w = csv.writer(f)
        if new: w.writerow(campi)
        w.writerow(r)
# voce
v = f"chi-era-{pag}-{via}-v1.mp3"
if not os.path.exists(f"{MAG}/voci/{v}"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", m["voice"], "-b:a", "128k", f"{MAG}/voci/{v}"], check=True)
    meta = json.load(open(f"{ROOT}/work/{slug}/voice_meta.json")) if os.path.exists(f"{ROOT}/work/{slug}/voice_meta.json") else {}
    riga(f"{MAG}/voci/catalogo-chi-era.csv", [v, "Chi era?", f"{quart} · {titolo}", meta.get("voice", ""), meta.get("model", "gemini-3.1-flash-tts-preview"), datetime.date.today().isoformat()],
         ["file", "rubrica", "puntata", "voce", "modello", "data"])
# mappa e immagini
fatti = set()
def file_scene():
    for k in ("opening",):
        yield m[k].get("file")
    for s in m["scenes"]:
        yield s.get("file")
    yield m["closing"].get("file")
for p in file_scene():
    if not p or p in fatti: continue
    fatti.add(p)
    if "/data/maps/" in p:
        nome = f"chi-era-{pag}-mappa-{via}.jpg"
        if not os.path.exists(f"{MAG}/immagini/{nome}"):
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-q:v", "3", f"{MAG}/immagini/{nome}"], check=True)
            riga(f"{MAG}/immagini/catalogo-chi-era.csv", [nome, quart, f"Mappa di {m['street']['kind']} {m['street']['name']}", "https://www.openstreetmap.org/copyright", "OpenStreetMap contributors", "ODbL"],
                 ["file", "quartiere", "soggetto", "fonte", "autore", "licenza"])
        continue
    if p.startswith(MAG): continue          # già nel magazzino
    t, r = per_path[p]
    nome = f"chi-era-{pag}-{sl(t[5:].rsplit('.', 1)[0])}.jpg"
    if not os.path.exists(f"{MAG}/immagini/{nome}"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", p, "-q:v", "3", f"{MAG}/immagini/{nome}"], check=True)
        url = "https://commons.wikimedia.org/wiki/" + t.replace(" ", "_")
        riga(f"{MAG}/immagini/catalogo-chi-era.csv", [nome, quart, t[5:].rsplit(".", 1)[0], url, re.sub(r"\s+", " ", r.get("artist") or "")[:80], r.get("license") or ""],
             ["file", "quartiere", "soggetto", "fonte", "autore", "licenza"])
print(slug, "nel magazzino:", v, len(fatti), "immagini/mappe")
