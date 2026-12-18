"""Aiuti per le correzioni dopo la revisione: carica la scheda, la salva (draft.save + drafts/<slug>.py), registra nota e spezzoni."""
import json, os, sys
sys.path.insert(0, "/home/claude/vip/v2")
V2 = "/home/claude/vip/v2"
EXTRA = f"{V2}/tutti_extra.json"
LOG = "/home/claude/vip/fix/registro.md"


def load(slug):
    return json.load(open(f"{V2}/specs/{slug}.json"))


def save(spec):
    import draft
    ok = draft.save(spec, queue=True)
    if ok:
        body = json.dumps(spec, ensure_ascii=False, indent=1)
        open(f"{V2}/drafts/{spec['slug']}.py", "w").write(
            "import json\nfrom draft import save\nsave(json.loads(r'''" + body + "'''))\n")
    return ok


def beat(spec, kind=None, cue=None, idx=None):
    if idx is not None:
        return spec["beats"][idx]
    for b in spec["beats"]:
        if (kind is None or b["kind"] == kind) and (cue is None or b.get("cue") == cue):
            return b
    raise KeyError((kind, cue))


def note(slug, text, spezzoni=None, escluso=None):
    ex = json.load(open(EXTRA)) if os.path.exists(EXTRA) else {}
    e = ex.setdefault(slug, {})
    e["note"] = text
    if spezzoni is not None:
        e["spezzoni"] = spezzoni
    if escluso is not None:
        e["escluso"] = escluso
    json.dump(ex, open(EXTRA, "w"), ensure_ascii=False, indent=1)
    with open(LOG, "a") as f:
        f.write(f"- {slug}: {text}\n")


def spezzoni(slug):
    """Tempi nel reel montato degli spezzoni (beat «clip»), dalla voce già generata: [{"da", "a", "audio": False}]."""
    import storia
    s = load(slug)
    m = json.load(open(f"{V2}/material/{slug}.json"))

    class T(storia.Storia):
        def __init__(self):
            self.slug, self.m = slug, m
            words = [w for w in json.load(open(m["words_file"]))["words"] if w.get("type", "word") == "word"]
            self.tl = storia.Timeline(words, self.VO)
            self.t_voice_end = self.tl.end(len(words) - 1)
            self.t_end = self.t_voice_end + self.TAIL
    r = T()
    bs = s["beats"]
    ts = [0.0 if i == 0 else r.cue_t(b["cue"], b.get("lead", 0.25)) for i, b in enumerate(bs)] + [r.t_end]
    return [{"da": round(ts[i], 1), "a": round(ts[i + 1], 1), "audio": False} for i, b in enumerate(bs) if b["kind"] == "clip"]
