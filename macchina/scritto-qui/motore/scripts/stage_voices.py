"""Stage the final voice of each episode for the shared warehouse (da-vicino-materiali/voci), with its catalogue row.
  python3 -I stage_voices.py 16 7 8 ...   -> copies dl/voce/<voice>.mp3 into magazzino-pending/voci/ and updates the ledger
A voice already staged under the same file name is replaced (the row too), so a re-done reading wins."""
import csv
import os
import re
import shutil
import sys
import time

sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import episodes  # noqa: E402

R = "/home/claude/scritto-qui"
P = f"{R}/magazzino-pending/voci"
LEDGER = f"{P}/catalogo-scritto-qui.righe.csv"
HOOD = {"garbatella": "Garbatella", "centocelle": "Centocelle", "primavalle": "Primavalle", "pietralata": "Pietralata",
        "trieste": "Trieste-Salario", "cassia": "Cassia", "monteverde": "Monteverde", "prati": "Prati",
        "torre-angela": "Torre Angela", "marconi": "Marconi", "aurelio": "Aurelio", "cinecitta": "Cinecittà",
        "ostia": "Ostia", "montesacro": "Montesacro", "torrino": "Torrino"}

rows = [r for r in csv.reader(open(LEDGER))] if os.path.exists(LEDGER) else []
by_name = {r[0]: i for i, r in enumerate(rows)}
for k in sys.argv[1:]:
    e = episodes.EP[k]
    m = re.match(r"scritto-qui-([a-z-]+?)-(\d)-(.+)", e["slug"])
    hood, n, rest = m.group(1), int(m.group(2)), m.group(3)
    vname = e.get("voice_name", "Umbriel")
    name = f"scritto-qui-{hood}-{n:02d}-{rest}-{vname.lower()}.mp3"
    src = f"{R}/dl/voce/{e['voice_src']}.mp3"
    shutil.copy(src, f"{P}/{name}")
    b = e["book"]
    what = f"{HOOD.get(hood, hood)} {n} · {b['title']} ({b['author'].split()[-1]})"
    if e["voice_src"].endswith("c"):
        what += " · pause accorciate"
    row = [name, "Scritto qui", what, vname, "gemini-3.1-flash-tts-preview", time.strftime("%Y-%m-%d")]
    if name in by_name:
        rows[by_name[name]] = row
    else:
        by_name[name] = len(rows)
        rows.append(row)
    print("in attesa:", name)
with open(LEDGER, "w", newline="") as f:
    csv.writer(f).writerows(rows)
print("righe", len(rows))
