"""Write docs/scritto-qui-codice.md: a copy of all the code, to rebuild the work if the environment is lost.
Refuses to write if any file contains a credential-looking string."""
import re
import time

R = "/home/claude/scritto-qui"
import glob, os
FILES = sorted(f"scripts/{os.path.basename(p)}" for p in glob.glob(f"{R}/scripts/*.py") if not re.search(r"_v\d+\.py$", p)) + \
        ["web/build.py", "web/addasset.py"]
DATA = ["dl/chosen.json", "web/assets.json"]
_OLD = ["scripts/render.py", "scripts/fx.py", "scripts/episodes.py", "scripts/batch.py", "scripts/morning.py",
         "scripts/finalize.py", "scripts/gvoice.py", "scripts/galign.py", "scripts/galign2.py", "scripts/realign.py",
         "scripts/tighten.py", "scripts/fake.py", "scripts/stills.py", "scripts/sheet.py", "scripts/stage.py",
         "scripts/stage_voices.py", "scripts/fetchq.py", "scripts/wm.py", "scripts/cands2.py", "scripts/copioni.py",
         "scripts/backup_doc.py", "web/build.py", "web/addasset.py"]
BAD = re.compile(r"AIza[0-9A-Za-z_-]{20,}|BOT_PASSWORD\s*=\s*\S{8,}|[a-z0-9]{32}\b(?<!_blob/)")
out = ["# Scritto qui · copia del codice", "",
       f"Copia di sicurezza del {time.strftime('%d/%m/%Y alle %H:%M')} (ora di Roma), da usare solo se l'ambiente di lavoro della chat va perso.", "",
       "Come ricostruire: ogni blocco qui sotto va salvato nel file indicato dentro `/home/claude/scritto-qui/`. Servono anche: "
       "la musica `dl/music/racconto.mp3` (nel magazzino `da-vicino-materiali`, cartella musica), i font `dl/*.ttf` "
       "(Google Fonts: DM Serif Display, Newsreader, Playfair Display, Fraunces), le foto (si riscaricano con `fetchq.py` "
       "dai titoli Commons in `dl/chosen.json`, campo `title`), e il file locale delle credenziali Wikimedia (mai scritto qui). "
       "`wm.py` legge le credenziali da `~/.wikimedia.env` o dalle variabili d'ambiente; `gvoice.py` legge la chiave Gemini da un file locale.", "",
       "Novità dell'11 novembre: `galign2.py` (tempi delle parole calcolati su pezzi brevi, tagliati nelle pause: corregge le scritte "
       "fuori tempo), `realign.py` (ricontrolla le voci già fatte), `sheet.py` (provino dei fotogrammi di un reel finito), "
       "`stage_voices.py` (voci pronte per il magazzino), `morning.py` (voci e montaggi in fila), `web/addasset.py`.", "",
       "Aggiornata il 13 novembre: tutti gli script attuali (episodi 29-52 in `episodes2.py`, disegni in `graphics.py`, "
       "controllo in 10 punti `check10.py`, `audit.py`, `hunt.py`, `pool.py`, `voicepad.py`), più i dati `dl/chosen.json` "
       "(fonte, autore e licenza di ogni immagine) e `web/assets.json` (video caricati nella galleria).", ""]
for f in FILES:
    src = open(f"{R}/{f}").read()
    hits = [m.group(0) for m in BAD.finditer(src) if not re.fullmatch(r"[0-9a-f]{32}", m.group(0))]
    if hits:
        raise SystemExit(f"STOP: {f} contiene qualcosa che sembra una credenziale: {hits[:2]}")
    out += [f"## `{f}`", "", "```python", src.rstrip("\n"), "```", ""]
for f in DATA:
    out += [f"## `{f}`", "", "```json", open(f"{R}/{f}").read().rstrip("\n"), "```", ""]
open(f"{R}/docs/scritto-qui-codice.md", "w").write("\n".join(out))
print("ok", len(FILES), "file")
