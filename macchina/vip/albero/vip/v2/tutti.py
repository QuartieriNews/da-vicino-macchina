"""Pagina unica con tutti i reel v2 in anteprima leggera (prod/tutti).

  python3 tutti.py reg < risultato_caricamento.txt   registra le anteprime caricate (righe «…/media/<slug>.mp4 … → "/_blob/<id>"»)
  python3 tutti.py todo                               elenca le anteprime pronte e non ancora caricate
  python3 tutti.py build                              scrive prod/tutti/tutti.json

I campi «note» (che cosa è stato corretto), «escluso» (true per i reel tolti) e «spezzoni» ([{"da": 44, "a": 48, "audio": false}], uno per spezzone YouTube) chiesti
dal revisore si scrivono in v2/tutti_extra.json ({slug: {"note": ..., "spezzoni": [...]}}): build li aggiunge alle righe.
"""
import json
import os
import re
import sys

sys.path.insert(0, "/home/claude/vip/v2")
import gallery2  # noqa: E402

V2 = "/home/claude/vip/v2"
OUT = "/home/claude/vip/prod/tutti"
MEDIA = f"{OUT}/media"
REG = f"{V2}/uploads_tutti.json"
PAGE_URL = {1: "https://claude.ai/artifact/UVQgdWkzuRhTh9uNM2KbYa",
            2: "https://claude.ai/artifact/Dw9wEpgEeLjVX7uPAvTiKy",
            3: "https://claude.ai/artifact/MuwY8woxLeLSM4i3DyS8qQ",
            4: "https://claude.ai/artifact/7CeDPTaJziqJTfohe8FLoA"}


def load():
    try:
        return json.load(open(REG))
    except FileNotFoundError:
        return {}


def reg():
    up = load()
    n = 0
    for line in sys.stdin:
        m = re.search(r'media/([a-z0-9-]+)\.(mp4|jpg)".*?"(/_blob/[0-9a-f]{32})"', line)
        if not m:
            continue
        slug, ext, url = m.groups()
        rec = up.setdefault(slug, {})
        rec["video" if ext == "mp4" else "poster"] = url
        f = f"{MEDIA}/{slug}.{ext}"
        rec["mtime_" + ext] = os.path.getmtime(f)
        n += 1
    json.dump(up, open(REG, "w"), indent=1)
    print(n, "file registrati;", sum(1 for r in up.values() if r.get("video") and r.get("poster")), "reel completi")


def todo():
    up = load()
    out = []
    for slug in sorted(gallery2.latest()):
        for ext in ("mp4", "jpg"):
            f = f"{MEDIA}/{slug}.{ext}"
            if not os.path.exists(f):
                continue
            r = up.get(slug, {})
            if not r.get("video" if ext == "mp4" else "poster") or abs(r.get("mtime_" + ext, 0) - os.path.getmtime(f)) > 1:
                out.append(f)
    return out


def build():
    up = load()
    cat = {c["slug"]: c for c in json.load(open(f"{V2}/catalog.json"))}
    try:
        extra = json.load(open(f"{V2}/tutti_extra.json"))
    except FileNotFoundError:
        extra = {}
    try:   # reel corretti ma non ancora ripubblicati: la nota si mostra solo quando il video nuovo è nelle pagine
        pending = {l.strip() for l in open(f"{V2}/tutti_pending.txt") if l.strip()}
    except FileNotFoundError:
        pending = set()
    rows = []
    for slug, (page, u) in sorted(gallery2.latest().items(), key=lambda kv: kv[1][1]["first"]):
        c, r = cat.get(slug), up.get(slug, {})
        if not c or not r.get("video") or not r.get("poster"):
            continue
        row = dict(slug=slug, area=c["area"], name=c["name"], sub=c["sub"], dur=c["durata"], video=r["video"], poster=r["poster"],
                   caption=c["caption"], fonti=c["fonti"], page=page, page_url=PAGE_URL[page])
        for k in ("note", "spezzoni", "escluso"):
            if slug in pending and k != "escluso":
                continue
            if extra.get(slug, {}).get(k) is not None:
                row[k] = extra[slug][k]
        rows.append(row)
    os.makedirs(OUT, exist_ok=True)
    json.dump(rows, open(f"{OUT}/tutti.json", "w"), ensure_ascii=False, indent=1)
    print(len(rows), "reel nella pagina unica")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "reg":
        reg()
    elif cmd == "todo":
        print("\n".join(todo()) or "niente da caricare")
    elif cmd == "build":
        build()
