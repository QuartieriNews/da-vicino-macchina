"""Pagine dei reel v2: registro dei caricamenti e i file JSON delle pagine.

Le pagine 1 (prod/gallery) e 2 (prod/gallery2) hanno esaurito lo spazio per i file (1 GB ciascuna): poi si è riempita anche la pagina 3 (prod/gallery3): dal 15 novembre i caricamenti nuovi vanno nella pagina 4 (prod/gallery4).

  python3 gallery2.py add <slug> <url_video> <url_poster> [pagina]   registra un caricamento (pagina predefinita: 4)
  python3 gallery2.py todo                                           elenca le consegne nuove o rifatte da caricare
  python3 gallery2.py build                                          scrive v2.json di tutte le pagine e gli elenchi incrociati (altra.json, con il numero di pagina)
"""
import json
import os
import sys
import time

V2 = "/home/claude/vip/v2"
GAL = {1: "/home/claude/vip/prod/gallery", 2: "/home/claude/vip/prod/gallery2", 3: "/home/claude/vip/prod/gallery3", 4: "/home/claude/vip/prod/gallery4"}
REG = {1: f"{V2}/uploads.json", 2: f"{V2}/uploads2.json", 3: f"{V2}/uploads3.json", 4: f"{V2}/uploads4.json"}
PAGES = tuple(sorted(GAL))


def load(page):
    try:
        return json.load(open(REG[page]))
    except FileNotFoundError:
        return {}


def add(slug, video, poster, page="4"):
    page = int(page)
    up = load(page)
    f = f"{V2}/deliver/{slug}.mp4"
    first = up.get(slug, {}).get("first") or load(1).get(slug, {}).get("first") or time.time()
    up[slug] = dict(video=video, poster=poster, mtime=os.path.getmtime(f), size=os.path.getsize(f), first=first)
    json.dump(up, open(REG[page], "w"), indent=1)


def latest():
    """slug -> (page, record) for the most recent upload of each reel."""
    out = {}
    for page in PAGES:
        for slug, u in load(page).items():
            if slug not in out or u["mtime"] > out[slug][1]["mtime"]:
                out[slug] = (page, u)
    return out


def todo():
    lat = latest()
    out = []
    for fn in sorted(os.listdir(f"{V2}/deliver")):
        if not fn.endswith(".mp4"):
            continue
        slug = fn[:-4]
        f = f"{V2}/deliver/{fn}"
        u = lat.get(slug, (None, None))[1]
        if not u or abs(u["mtime"] - os.path.getmtime(f)) > 1 or u.get("size") != os.path.getsize(f):
            out.append(slug)
    return out


def build():
    lat = latest()
    cat = {c["slug"]: c for c in json.load(open(f"{V2}/catalog.json"))}
    old = {v["slug"]: v for v in json.load(open(f"{GAL[1]}/videos.json"))}
    try:
        extra = json.load(open(f"{V2}/tutti_extra.json"))
    except FileNotFoundError:
        extra = {}
    rows = {p: [] for p in PAGES}
    for slug, (page, u) in sorted(lat.items(), key=lambda kv: kv[1][1]["first"]):
        c = cat.get(slug)
        if not c or extra.get(slug, {}).get("escluso"):      # i reel tolti dopo la revisione restano solo nella pagina unica, segnati
            continue
        o = old.get(slug) if page == 1 else None      # pages 2 and 3 cannot reach page 1's files
        rows[page].append(dict(slug=slug, area=c["area"], name=c["name"], sub=c["sub"], dur=c["durata"], video=u["video"], poster=u["poster"],
                               caption=c["caption"], fonti=c["fonti"], old=dict(video=o["video"], poster=o["poster"]) if o else None))
    for page in PAGES:
        os.makedirs(GAL[page], exist_ok=True)
        json.dump(rows[page], open(f"{GAL[page]}/v2.json", "w"), ensure_ascii=False, indent=1)
        brief = [dict(slug=r["slug"], area=r["area"], name=r["name"], page=q) for q in PAGES if q != page for r in rows[q]]
        json.dump(brief, open(f"{GAL[page]}/altra.json", "w"), ensure_ascii=False, indent=1)
        print(f"pagina {page}: {len(rows[page])} reel")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "add":
        add(*sys.argv[2:6])
    elif cmd == "todo":
        print("\n".join(todo()) or "niente da caricare")
    elif cmd == "build":
        build()
