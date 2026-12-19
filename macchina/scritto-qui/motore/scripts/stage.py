"""Stage every photo used by the episodes for the shared warehouse (da-vicino-materiali/immagini), with its catalogue row.
  python3 -I stage.py   -> copies into magazzino-pending/immagini/ and appends to catalogo-scritto-qui.righe.csv
Photos that came from the warehouse ("repo" in chosen.json) or are already staged are skipped."""
import csv
import json
import os
import re
import shutil
import sys
import unicodedata

sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import episodes  # noqa: E402

R = "/home/claude/scritto-qui"
P = f"{R}/magazzino-pending/immagini"
LEDGER = f"{P}/catalogo-scritto-qui.righe.csv"
HOOD = {"garbatella": "Garbatella", "centocelle": "Centocelle", "primavalle": "Primavalle", "pietralata": "Pietralata",
        "trieste": "Trieste-Salario", "cassia": "Cassia", "monteverde": "Monteverde", "prati": "Prati",
        "torre": "Torre Angela", "marconi": "Marconi", "aurelio": "Aurelio", "cinecitta": "Cinecittà", "ostia": "Ostia",
        "montesacro": "Montesacro", "torrino": "Torrino"}


def slug(s, n=60):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:n].strip("-")


ch = json.load(open(f"{R}/dl/chosen.json"))
rows = list(csv.reader(open(LEDGER))) if os.path.exists(LEDGER) else []
import glob
import urllib.parse
_n = lambda u: urllib.parse.unquote(u).replace(" ", "_").strip()
have = {_n(r[3]) for r in rows if len(r) > 3}
for f in glob.glob("/home/claude/da-vicino-materiali/immagini/*.csv"):   # already in the warehouse (local copy)
    have |= {_n(r[3]) for r in csv.reader(open(f)) if len(r) > 3}
new = 0
for k, ep in episodes.EP.items():
    hood_key = ep["slug"].replace("scritto-qui-", "").split("-")[0]
    hood = HOOD.get(hood_key, hood_key)
    for key, _, _ in ep["shots"]:
        c = ch.get(key)
        src = f"{R}/dl/img/{key}.jpg"
        if not c or c.get("repo") or not os.path.exists(src) or os.path.islink(src):
            continue
        page = c.get("page") or ""
        if _n(page) in have:
            continue
        what = c.get("desc") or c.get("title", "").replace("File:", "").rsplit(".", 1)[0]
        what = re.sub(r"\s+", " ", what).strip()
        name = f"scritto-qui-{slug(hood)}-{slug(ep['place'], 25)}-{slug(what, 45)}.jpg"
        taken = {r[0] for r in rows}
        i = 2
        while name in taken:   # two photos with the same description must not overwrite each other
            name = re.sub(r"(-\d+)?\.jpg$", f"-{i}.jpg", name)
            i += 1
        shutil.copy(src, f"{P}/{name}")
        rows.append([name, hood, f"{ep['place']}: {what}", page, c.get("artist", ""), c.get("lic", "")])
        have.add(_n(page))
        new += 1
        print("in attesa:", name)
with open(LEDGER, "w", newline="") as f:
    csv.writer(f).writerows(rows)
print("nuove righe", new, "· totale", len(rows))
