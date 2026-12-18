"""Carica testi e schede delle puntate 3 e 4 di Chi era? dal documento del codice (v34), senza il motore dei reel."""
import re, unicodedata
exec(open('/home/claude/macchina/storie/texts34.py').read())
ROOT = "/home/claude/davicino"; OSM = "© OpenStreetMap"; SFX = ""
def norm(w):
    w = unicodedata.normalize("NFD", w.lower()); w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)
def C(slug, phrase):
    return phrase
def sfx(*a, **k): return {}
def plaque(slug, phrase, zone, **kw): return dict(type="plaque", cue=phrase, file=f"{ROOT}/data/maps/{slug}.png", zone=zone, credit=OSM, **kw)
def closing(slug, phrase, q_phrase, **kw):
    c = dict(cue=phrase, question=ASK[slug])
    if "img" not in kw and "file" not in kw: c.update(file=f"{ROOT}/data/maps/{slug}.png", credit=OSM)
    c.update(kw); return c
def P(slug, kind, phrase, img, chip=None, chip_at=None, **kw):
    d = {"type": kind, "cue": phrase}
    if img: d["img"] = img
    if chip: d["chip"] = {"text": chip, "cue": chip_at or phrase}
    d.update(kw); return d
def D(slug, phrase, big, *small): return {"type": "date", "cue": phrase, "big": big, "small": list(small)}
V34 = {}; STREET = {}; DISPLAY = {}
exec(open('/home/claude/macchina/storie/specs34.py').read())
