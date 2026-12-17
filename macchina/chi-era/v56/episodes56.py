"""Chi era?, puntate 5 e 6 (17 novembre 2026): stesso formato delle puntate 3 e 4 (v34/episodes34.py), voce Vindemiatrix.

Stesso formato delle correzioni (v3/episodes3.py): aggancio con la zona, targa sopra la mappa vera della via, un solo episodio
con immagini di al massimo 8 secondi, chiusura sul luogo con la domanda scritta, coda di 3 secondi.
Le voci base (account, colore, municipio) vengono dalla prima puntata di ogni quartiere.
"""
import re
import sys
import unicodedata

sys.path.insert(0, "/home/claude/davicino/v56")
from texts56 import T3, HOOK, ASK, FONTI  # noqa: E402

ROOT = "/home/claude/davicino"
SFX = f"{ROOT}/data/sfx"
AUTO = {"under_db": -14.0, "end_db": -7.0, "keep": 0.4}
OSM = "© OpenStreetMap"


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


def C(slug, phrase):
    """Appiglio [parola, n]: la parola intera del testo che contiene l'inizio della frase, e quante volte compare fino a lì."""
    text = re.sub(r"\s+", " ", T3[slug]).strip()
    i = text.find(phrase)
    if i < 0:
        raise SystemExit(f"{slug}: frase non trovata: {phrase}")
    toks, pos = [], 0
    for t in text.split(" "):
        toks.append((pos, t))
        pos += len(t) + 1
    k = max(j for j, (p, t) in enumerate(toks) if p <= i)
    word = toks[k][1]
    n = sum(1 for p, t in toks[:k + 1] if norm(t) == norm(word))
    return [word, n]


def sfx(name, cue, gain, offset=0.0, **kw):
    return dict(file=f"{SFX}/{name}.wav", cue=cue, gain_db=gain, offset=offset, **kw)


def plaque(slug, phrase, zone, **kw):
    return dict(type="plaque", cue=C(slug, phrase), file=f"{ROOT}/data/maps/{slug}.png", zone=zone, credit=OSM, **kw)


def closing(slug, phrase, q_phrase, **kw):
    c = dict(cue=C(slug, phrase), question=ASK[slug], q_cue=C(slug, q_phrase))
    if "img" not in kw and "file" not in kw:
        c.update(file=f"{ROOT}/data/maps/{slug}.png", credit=OSM, zoom=(1.18, 1.12))
    c.update(kw)
    return c


def P(slug, kind, phrase, img, chip=None, chip_at=None, **kw):
    """Scena con immagine: kind photo|print, appiglio sulla frase, chip facoltativo (testo, frase dell'appiglio)."""
    d = {"type": kind, "cue": C(slug, phrase)}
    if img:
        d["img"] = img
    if chip:
        d["chip"] = {"text": chip, "cue": C(slug, chip_at or phrase)}
    d.update(kw)
    return d


def D(slug, phrase, big, *small):
    return {"type": "date", "cue": C(slug, phrase), "big": big, "small": list(small)}


V56 = {}
STREET = {}    # slug -> (tipo, nome sulla targa)
DISPLAY = {}

# le schede delle 30 puntate sono in episodes34_specs.py (scritte quartiere per quartiere)
exec(open(f"{ROOT}/v56/episodes56_specs.py").read())


def _auto_dates(slug, scenes, closing_cue):
    """Cartelli di solo testo al massimo di circa 2,9 s: se la scena dopo arriva tardi, il cartello parte più tardi
    (la scena prima resta al massimo 7,9 s). Usa i tempi delle parole già allineati (work/<slug>/words.json)."""
    import json as _j, os as _o
    p = f"{ROOT}/work/{slug}/words.json"
    if not _o.path.exists(p):
        return
    W = _j.load(open(p))["words"]

    def t(cue, lead):
        text, nth = (cue, 1) if isinstance(cue, str) else cue
        k = 0
        for w in W:
            if norm(w["text"]) == norm(text):
                k += 1
                if k == nth:
                    return w["start"] - lead
        raise SystemExit(f"{slug}: appiglio non trovato {cue}")
    starts = [t(sc["cue"], sc.get("lead", 0.08)) for sc in scenes] + [t(closing_cue, 0.08)]
    for i, sc in enumerate(scenes):
        if sc.get("type") != "date" or i == 0:
            continue
        gap = starts[i + 1] - starts[i]
        if gap <= 2.9:
            continue
        prev = starts[i] - starts[i - 1]
        room = (2.9 if scenes[i - 1].get("type") == "date" else 7.95) - prev
        shift = max(0.0, min(gap - 2.8, room))
        sc["lead"] = round(sc.get("lead", 0.08) - shift, 2)
        starts[i] += shift


def credit_line(c):
    """Come in v3/episodes3.py: «Foto Lalupa · CC BY-SA 3.0» -> «Lalupa (CC BY-SA 3.0)»."""
    if not c:
        return ""
    if c == OSM:
        return "mappa © OpenStreetMap"
    parts = [p.strip() for p in c.split("·")]
    who, lic = parts[0], (parts[-1] if len(parts) > 1 else "")
    m = re.search(r"foto ([^,]+), (CC [^,]+|pubblico dominio)$", c)
    if m:
        who, lic = m.group(1), m.group(2)
    who = re.sub(r"^Foto ", "", who)
    return who if lic in ("", "pubblico dominio") else f"{who} ({lic})"


def make(EP):
    """Voci complete delle puntate 3 e 4: base dal quartiere (prima puntata), poi la scheda."""
    known = {}
    for e in EP.values():
        for sp in [e.get("opening", {}), e.get("hook3", {}), e.get("closing", {})] + e.get("scenes", []):
            if sp.get("img") and sp.get("credit"):
                known.setdefault(sp["img"], sp["credit"])
    for v in V56.values():
        for sp in [v.get("hook3", {}), v.get("closing", {})] + v.get("scenes", []):
            if sp.get("img") and sp.get("credit"):
                known.setdefault(sp["img"], sp["credit"])
    out = {}
    for slug, v in V56.items():
        base = EP[slug.rsplit("_", 1)[0]]
        kind, name = STREET[slug]
        e = {k: base[k] for k in ("account", "color", "mun", "hook") if k in base}
        e["street"] = {"kind": kind, "name": name}
        e.update({k: v[k] for k in v if k not in ("zone",)})
        e["format"] = 3
        if slug in DISPLAY:
            e["display"] = DISPLAY[slug]
        e["narration"] = T3[slug]
        e["question_cue"] = C(slug, next(q for q in ("Ma chi", "Ma che", "Ma da", "Ma quali") if q in T3[slug]))   # «Ma chi era?» o «Ma chi erano?»: nel formato 3 serve solo a non cercare «era»
        e["music_auto"] = AUTO
        e["hook3"] = dict(v["hook3"], zone=v["zone"], text=HOOK[slug])
        _auto_dates(slug, e["scenes"], e["closing"]["cue"])
        e.setdefault("music", base.get("music"))
        used = []
        for sp in [e["hook3"]] + e["scenes"] + [e["closing"]]:
            if sp.get("img") and not sp.get("credit"):
                sp["credit"] = known.get(sp["img"], "")
                if not sp["credit"]:
                    raise SystemExit(f"{slug}: manca il credito di {sp['img']}")
            cl = credit_line(sp.get("credit", ""))
            if cl and cl not in used:
                used.append(cl)
        e["credits_short"] = "; ".join(used) + "."
        e["fonti"] = FONTI.get(slug, "")
        out[slug] = e
    return out
