"""Mette al loro posto, dal magazzino, i materiali di una puntata di Chi era? (formato 3) già scritta.

  python3 dal_magazzino.py <material/<slug>.json>

Il materiale del vecchio motore nomina file locali di /home/claude/davicino (data/img/<hash>.jpg, data/maps/<slug>.png,
music/<nome>.mp3, work/<slug>/voice.wav e words.json) che una sessione nuova non ha. Qui si ritrovano nel magazzino:
- foto: dal registro data/img/credits.json (percorso → pagina di Commons) alla riga di immagini/catalogo-chi-era.csv con
  la stessa fonte; il file locale diventa un collegamento al file del magazzino;
- mappa della targa: la riga «Mappa di <via>» dello stesso quartiere;
- musica: i nomi brevi delle schede (antica_3, otto_1, …) come in officina/ambiente.sh;
- voce: l'ultima versione in voci/catalogo-chi-era.csv per «<Pagina> · <via>», convertita in wav; i tempi delle parole
  si ricalcolano gratis con faster-whisper (align_words.py) se mancano.
Nel magazzino clonato in modo sparso aggiunge i file che servono al checkout. Nessuna spesa.
"""
import csv
import json
import os
import re
import subprocess
import sys
import unicodedata
import urllib.parse

ROOT = "/home/claude/davicino"
MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
MUSICA = {**{f"antica_{n}": f"chi-era-roma-antica-0{n}" for n in range(1, 5)},
          **{f"rinasc_{n}": f"chi-era-rinascimento-seicento-0{n}" for n in range(1, 5)},
          **{f"otto_{n}": f"chi-era-ottocento-0{n}" for n in range(1, 5)},
          "antica": "chi-era-roma-antica-01", "rinasc": "chi-era-rinascimento-seicento-01", "otto": "chi-era-ottocento-01",
          "medievale_a": "chi-era-medioevo-canossa-02", "medievale_b": "chi-era-medioevo-canossa-01",
          "caffe_1": "chi-era-racconto-caffe-romano-01", "caffe_2": "chi-era-racconto-caffe-romano-02"}
EFFETTI = {"battle": "chi-era-battaglia-nella-nebbia-01.mp3", "applause": "chi-era-applausi-all-opera-01.mp3",
           "sea": "chi-era-mare-e-gabbiani-01.mp3"}   # nomi del vecchio motore → effetti/ del magazzino


def chiave(u):
    u = urllib.parse.unquote(u or "").replace(" ", "_")
    u = u.split("File:")[-1]
    return unicodedata.normalize("NFC", u).lower()


def assicura(rel):
    if os.path.exists(f"{MAG}/{rel}"):
        return True
    sc = f"{MAG}/.git/info/sparse-checkout"
    if os.path.exists(sc):
        open(sc, "a").write(f"/{rel}\n")
        subprocess.run(["git", "-C", MAG, "read-tree", "-mu", "HEAD"], check=True)
    return os.path.exists(f"{MAG}/{rel}")


def collega(dest, rel):
    if not assicura(rel):
        raise SystemExit(f"manca nel magazzino: {rel}")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    if os.path.lexists(dest):
        os.remove(dest)
    os.symlink(f"{MAG}/{rel}", dest)


def main(mpath):
    m = json.load(open(mpath))
    assicura("immagini/catalogo-chi-era.csv")
    assicura("voci/catalogo-chi-era.csv")
    cat = list(csv.DictReader(open(f"{MAG}/immagini/catalogo-chi-era.csv", encoding="utf-8")))
    per_fonte = {chiave(r["fonte"]): r["file"] for r in cat if "commons" in r["fonte"] or "wikipedia" in r["fonte"]}
    cred = json.load(open(f"{ROOT}/data/img/credits.json"))
    per_percorso = {v["path"]: v for v in cred.values() if v.get("path")}
    fatto, manca = [], []

    def file_(o):
        if isinstance(o, dict):
            for v in o.values():
                yield from file_(v)
        elif isinstance(o, list):
            for v in o:
                yield from file_(v)
        elif isinstance(o, str) and (o.startswith(f"{ROOT}/data/") or "/da-vicino-materiali/" in o) and o.lower().endswith((".jpg", ".jpeg", ".png")):
            yield o

    for p in dict.fromkeys(file_(m)):
        if os.path.exists(p):
            continue
        if "/da-vicino-materiali/" in p:                  # file già del magazzino: basta il checkout
            rel = p.split("/da-vicino-materiali/", 1)[1]
            (fatto if assicura(rel) else manca).append(rel)
            continue
        if "/data/maps/" in p:
            via = f"{m['street']['kind']} {m['street']['name']}".lower()
            per_nome = f"chi-era-mappa-{os.path.basename(p)}"          # chi-era-mappa-<slug>[_wide].png, come la disegna il motore
            if any(r["file"] == per_nome for r in cat):
                collega(p, f"immagini/{per_nome}")
                fatto.append(os.path.basename(p))
                continue
            stessa = [r for r in cat if r["quartiere"].lower() == m["account"].lower()]
            r = next((r for r in stessa if r["soggetto"].lower() == f"mappa di {via}"), None) or \
                next((r for r in stessa if r["soggetto"].lower().startswith(f"mappa di {via} (")), None)   # «(via in oro…)»
        else:
            c = per_percorso.get(p)
            nome = per_fonte.get(chiave(c.get("page") or c.get("title"))) if c else None
            r = {"file": nome} if nome else None
        if r:
            collega(p, f"immagini/{r['file']}")
            fatto.append(os.path.basename(p))
        else:
            manca.append(p)
    # musica
    mu = m.get("music", "")
    if mu and not os.path.exists(mu):
        nome = os.path.splitext(os.path.basename(mu))[0]
        collega(mu, f"musica/{MUSICA.get(nome, nome)}.mp3")
        fatto.append(os.path.basename(mu))
    # effetti del vecchio motore (data/sfx/<nome>.wav) → magazzino effetti/ (dal 19/12)
    for x in m.get("sfx", []):
        f = x.get("file", "")
        if f and not os.path.exists(f):
            nome = os.path.splitext(os.path.basename(f))[0]
            if nome not in EFFETTI:
                manca.append(f)
                continue
            collega(f, f"effetti/{EFFETTI[nome]}")
            fatto.append(f"effetto {EFFETTI[nome]}")
    # voce e tempi
    if not os.path.exists(m["voice"]):
        via = f"{m['street']['kind']} {m['street']['name']}"
        righe = [r for r in csv.DictReader(open(f"{MAG}/voci/catalogo-chi-era.csv", encoding="utf-8"))
                 if re.sub(r"\s+", " ", r.get("puntata") or r.get("soggetto") or "").lower().startswith(f"{m['account']} · {via}".lower())]
        if not righe:   # righe più nuove: «Prati · Chi era? Prati 10, viale Giulio Cesare» → si cerca dal nome del file
            pagina = re.sub(r"_\d+\w*$", "", m.get("slug", "")).replace("_", "-")
            sv = unicodedata.normalize("NFD", via.lower())
            sv = re.sub(r"[^a-z0-9]+", "-", "".join(c for c in sv if unicodedata.category(c) != "Mn")).strip("-")
            righe = [r for r in csv.DictReader(open(f"{MAG}/voci/catalogo-chi-era.csv", encoding="utf-8"))
                     if pagina and re.fullmatch(rf"chi-era-{re.escape(pagina)}-{re.escape(sv)}(-v\d+)?\.mp3", r["file"])]
        if not righe:
            raise SystemExit(f"voce non trovata nel catalogo per «{m['account']} · {via}»")
        r = sorted(righe, key=lambda r: (r.get("data", ""), r["file"]))[-1]
        assicura(f"voci/{r['file']}")
        os.makedirs(os.path.dirname(m["voice"]), exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{MAG}/voci/{r['file']}", "-ar", "48000", "-ac", "1", m["voice"]], check=True)
        fatto.append(f"voce {r['file']}")
    if not os.path.exists(m["words"]):
        testo = m["words"].replace(".json", ".txt")
        open(testo, "w").write(m["narration"])
        subprocess.run(["python3", f"{ROOT}/align_words.py", m["voice"], testo, m["words"]], check=True)
        fatto.append("tempi delle parole (faster-whisper)")
    print(json.dumps({"collegati": fatto, "mancano": manca}, ensure_ascii=False, indent=1))
    if manca:
        raise SystemExit(f"{len(manca)} file non trovati nel magazzino")


if __name__ == "__main__":
    main(sys.argv[1])
