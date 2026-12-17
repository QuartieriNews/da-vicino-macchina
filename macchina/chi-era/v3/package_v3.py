#!/usr/bin/env python3
"""Materiali del formato 3 di «Chi era?» nel magazzino comune (repository QuartieriNews/da-vicino-materiali).

  python3 v3/package_v3.py slug1 slug2 ...

Per ogni puntata: la voce nuova (voci/, «-v3»), la mappa della via disegnata dal codice con i dati OpenStreetMap (immagini/),
e le immagini di Commons usate per la prima volta (immagini/), con le righe del catalogo-chi-era.csv di ogni cartella.
Musiche ed effetti sono riusati (già nel magazzino). Si ferma se un nome esiste già con un contenuto diverso.
"""
import csv, hashlib, json, os, re, shutil, subprocess, sys, unicodedata

ROOT = "/home/claude/davicino"
DEST = "/home/claude/da-vicino-materiali"
DATE = "2026-11-12"
sys.path.insert(0, f"{ROOT}/scripts")
import build_materials as bm  # noqa: E402

PERSON = {"prati": "cola-di-rienzo", "prati_2": "pietro-della-valle", "montesacro_2": "jacopo-sannazaro", "pietralata": "galla-placidia",
          "pietralata_2": "mozart", "centocelle_2": "domenico-panaroli", "torreangela": "amico-aspertini", "torreangela_2": "jacopo-torriti",
          "cinecitta_2": "spartaco", "garbatella": "benedetto-brin", "garbatella_2": "antonio-pigafetta", "torrino": "battista-spagnoli",
          "torrino_2": "andrea-corsini", "ostia_2": "giuliano-della-rovere", "marconi": "oderisi-da-gubbio", "marconi_2": "bartolomeo-cristofori",
          "primavalle_2": "giuseppe-mezzofanti", "monteverde_2": "edward-jenner", "aurelio_2": "maria-malibran", "cassia_2": "gaio-flaminio",
          # terze e quarte puntate (12 novembre)
          "trieste_3": "priscilla", "trieste_4": "costantina", "prati_3": "crescenzio", "prati_4": "cavour", "montesacro_3": "sacco-pastore",
          "montesacro_4": "pier-carlo-talenti", "pietralata_3": "scipione-rebiba", "pietralata_4": "casal-de-pazzi", "centocelle_3": "gordiani",
          "centocelle_4": "san-marcellino", "torreangela_3": "tor-bella-monaca", "torreangela_4": "duilio-cambellotti", "cinecitta_3": "appio-claudio",
          "cinecitta_4": "torre-del-fiscale", "garbatella_3": "sant-adautto", "garbatella_4": "alvaro-amici", "torrino_3": "guglielmo-marconi",
          "torrino_4": "enrico-mattei", "ostia_3": "paolo-orlando", "ostia_4": "santa-monica", "aurelio_3": "pio-v",
          "marconi_3": "quirino-majorana", "marconi_4": "santa-passera", "monteverde_3": "camillo-de-lellis", "monteverde_4": "francesco-daverio",
          "aurelio_4": "pio-xi", "primavalle_3": "pietro-bembo", "primavalle_4": "sacchetti", "cassia_3": "livia", "cassia_4": "fausta"}


def slug(s, n=60):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:n].rstrip("-")


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def put(src, folder, name, convert=None):
    dst, tmp = f"{DEST}/{folder}/{name}", f"{DEST}/{folder}/.tmp-{name}"
    if convert:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, *convert, tmp], check=True)
    else:
        shutil.copyfile(src, tmp)
    if os.path.exists(dst) and md5(dst) != md5(tmp):
        os.remove(tmp)
        raise SystemExit(f"STOP: {folder}/{name} esiste già con un contenuto diverso")
    os.replace(tmp, dst)
    return dst


def add_rows(folder, header, rows):
    path = f"{DEST}/{folder}/catalogo-chi-era.csv"
    old = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            old[r["file"]] = r
    for r in rows:
        old[r["file"]] = r
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        for k in sorted(old):
            w.writerow({h: old[k].get(h, "") for h in header})


def repo_sources():
    """Le fonti (URL Commons) già nel catalogo immagini di tutte le rubriche."""
    seen = set()
    for fn in os.listdir(f"{DEST}/immagini"):
        if fn.startswith("catalogo-") and fn.endswith(".csv"):
            with open(f"{DEST}/immagini/{fn}", newline="", encoding="utf-8") as f:
                for r in csv.DictReader(f):
                    seen.add(r.get("fonte", "").replace("%27", "'"))
    return seen


def main(slugs):
    db = json.load(open(f"{ROOT}/data/img/credits.json"))
    have = repo_sources()
    voc, img = [], []
    for s in slugs:
        e = bm.EP[s]
        q = e["account"].lower().replace(" ", "").replace("-salario", "").replace("à", "a")
        q = {"torreangela": "torreangela", "trieste": "trieste"}.get(q, q)
        # voce
        meta = json.load(open(f"{ROOT}/work/{s}/voice_meta.json"))
        name = f"chi-era-{q}-{PERSON[s]}-v3.mp3"
        put(f"{ROOT}/work/{s}/voice.wav", "voci", name, convert=["-ac", "1", "-b:a", "128k", "-f", "mp3"])
        voc.append({"file": name, "rubrica": "Chi era?", "puntata": f"{e['account']} · {e['street']['kind']} {e['street']['name']} (formato 3, {DATE})",
                    "voce": meta.get("voice", "Umbriel"), "modello": meta.get("model", "gemini-3.1-flash-tts-preview"), "data": DATE})
        # mappa
        mname = f"chi-era-{q}-mappa-{slug(e['street']['kind'] + ' ' + e['street']['name'])}.jpg"
        put(f"{ROOT}/data/maps/{s}.png", "immagini", mname, convert=["-q:v", "3"])
        img.append({"file": mname, "quartiere": e["account"], "soggetto": f"Mappa di {e['street']['kind'].lower()} {e['street']['name']} (via in oro), per la targa di Chi era?",
                    "fonte": "https://www.openstreetmap.org/copyright", "autore": "OpenStreetMap contributors (dati); disegno Quartieri News con il codice di Chi era?",
                    "licenza": "ODbL 1.0 (dati © OpenStreetMap contributors)"})
        # mappe in più disegnate per le scene (per esempio l'ingresso delle catacombe)
        for sp in [e["hook3"]] + e["scenes"] + [e["closing"]]:
            f = sp.get("file", "")
            if "/data/maps/" in f and os.path.basename(f) != f"{s}.png":
                xname = f"chi-era-{q}-mappa-{slug(os.path.basename(f)[:-4].replace('_', '-'))}.jpg"
                put(f, "immagini", xname, convert=["-q:v", "3"])
                img.append({"file": xname, "quartiere": e["account"], "soggetto": f"Mappa per una scena di Chi era? ({sp.get('chip', {}).get('text', '') if isinstance(sp.get('chip'), dict) else ''})",
                            "fonte": "https://www.openstreetmap.org/copyright", "autore": "OpenStreetMap contributors (dati); disegno Quartieri News con il codice di Chi era?",
                            "licenza": "ODbL 1.0 (dati © OpenStreetMap contributors)"})
        # immagini di Commons non ancora nel magazzino
        for sp in [e["hook3"]] + e["scenes"] + [e["closing"]]:
            t = sp.get("img")
            if not t or t not in db:
                continue
            url = "https://commons.wikimedia.org/wiki/" + t.replace(" ", "_")
            if url in have or url.replace("_", " ") in {x.replace("_", " ") for x in have}:
                continue
            rec = db[t]
            author, lic = rec.get("artist", ""), rec.get("license", "")
            if not author or author.lower() in ("sconosciuto", "unknown", "anonymous"):
                if re.search(r"public domain|pubblico dominio|cc0", lic, re.I):
                    author = "autore sconosciuto (opera in pubblico dominio)"
                else:
                    print("  fuori (autore non indicato):", t)
                    continue
            iname = f"chi-era-{q}-{slug(t[5:].rsplit('.', 1)[0])}.jpg"
            if os.path.exists(f"{DEST}/immagini/{iname}") and md5(f"{DEST}/immagini/{iname}") != md5(rec["path"]):
                # due titoli di Commons diversi che danno lo stesso nome (per esempio «PARCO … 1» e «PARCO …. 1»)
                iname = iname[:-4] + "-" + hashlib.md5(t.encode()).hexdigest()[:6] + ".jpg"
            put(rec["path"], "immagini", iname)
            img.append({"file": iname, "quartiere": e["account"], "soggetto": t[5:].rsplit(".", 1)[0] + " (Chi era?, formato 3)", "fonte": url, "autore": author, "licenza": lic})
            have.add(url)
    add_rows("voci", ["file", "rubrica", "puntata", "voce", "modello", "data"], voc)
    add_rows("immagini", ["file", "quartiere", "soggetto", "fonte", "autore", "licenza"], img)
    print(len(voc), "voci,", len(img), "immagini:", ", ".join(r["file"] for r in img))


if __name__ == "__main__":
    main(sys.argv[1:])
