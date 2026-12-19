"""Le immagini di una o più puntate di Scritto qui prese dal magazzino (stessa pagina Commons di dl/chosen.json, colonna
«fonte» dei cataloghi), senza scaricare nulla da Wikimedia; i disegni (g_*) si rifanno con graphics.py / graphics2.py.
  MAGAZZINO=… python3 -I dal_magazzino.py <ep> [<ep> …]     -> dl/img/<chiave>.jpg; stampa quelle che mancano"""
import csv, glob, json, os, shutil, subprocess, sys, urllib.parse
R = "/home/claude/scritto-qui"
MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
sys.path.insert(0, f"{R}/scripts")
import episodes  # noqa: E402


def norm(u):
    return urllib.parse.unquote(u or "").replace(" ", "_").strip().lower()


idx = {}
for f in sorted(glob.glob(f"{MAG}/immagini/catalogo-*.csv")):
    for row in csv.reader(open(f, encoding="utf8")):
        if len(row) > 3 and row[3].startswith("http"):
            idx.setdefault(norm(row[3]), row[0])
ch = json.load(open(f"{R}/dl/chosen.json"))
keys = []
for k in sys.argv[1:]:
    e = episodes.EP[k]
    for sh in e["shots"]:
        keys.append(sh[0])
    for x in e.get("fx", []):
        for kk in ("key", "img", "image"):
            if isinstance(x.get(kk), str):
                keys.append(x[kk])
keys = list(dict.fromkeys(keys))
manca, disegni, serve = [], [], []
for k in keys:
    if os.path.exists(f"{R}/dl/img/{k}.jpg"):
        continue
    if k.startswith("g_"):
        disegni.append(k[2:]); continue
    c = ch.get(k)
    f = (c or {}).get("repo") or idx.get(norm((c or {}).get("page")))
    if not f:
        manca.append(k); continue
    serve.append((k, f))
nuovi = [f for _, f in serve if not os.path.exists(f"{MAG}/immagini/{f}")]
if nuovi:
    with open(f"{MAG}/.git/info/sparse-checkout", "a") as fh:
        fh.write("".join(f"/immagini/{f}\n" for f in nuovi))
    subprocess.run(["git", "-C", MAG, "read-tree", "-mu", "HEAD"], check=True)
for k, f in serve:
    if os.path.exists(f"{MAG}/immagini/{f}"):
        shutil.copy(f"{MAG}/immagini/{f}", f"{R}/dl/img/{k}.jpg")
    else:
        manca.append(k)
if disegni:
    subprocess.run(["python3", "-I", f"{R}/scripts/graphics.py", *disegni], cwd=f"{R}/scripts")
print(json.dumps({"dal_magazzino": len(serve), "disegni": disegni, "mancano": manca}, ensure_ascii=False))
